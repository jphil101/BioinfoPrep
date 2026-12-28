"""Build the India state-level panels (PREREGISTRATION_ADDENDUM.md, Part A).

Inputs:  $OUT_DIR/gbif_india/part-*.parquet (from 11_gbif_india.py), FishBase tables,
         WCVP, Wikidata labels, Natural Earth admin-1 polygons ($DATA_DIR/geo), and
         config/india_language_states.csv
Outputs: $OUT_DIR/india_fish.parquet, india_plant.parquet   (species x Indian language rows)
         $OUT_DIR/india_fish_state.parquet, india_plant_state.parquet (species x state records)
         $OUT_DIR/india_state_dist.csv  (state-to-state distances, km)
         $OUT_DIR/india_plant_labels.parquet (classified Indian-language labels)
"""
import glob
import json
import os
import re
import sys

import duckdb
import numpy as np
import pandas as pd
import shapely
from rapidfuzz import fuzz
from shapely.geometry import shape
from unidecode import unidecode

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from translit import classify, label_keys, latin_key, romanise, sim  # noqa: E402

DATA = os.environ.get("DATA_DIR", "data")
OUT = os.environ.get("OUT_DIR", "results")
HERE = os.path.dirname(os.path.abspath(__file__))
con = duckdb.connect()
con.execute("SET threads TO 8")
KM_PER_DEG = 111.0

# ------------------------------------------------------------------ states
ne = json.load(open(f"{DATA}/geo/ne_10m_admin_1_states_provinces.geojson"))
feats = [f for f in ne["features"] if f["properties"]["adm0_a3"] == "IND"]
STATES = [f["properties"]["iso_3166_2"].split("-")[1] for f in feats]
SNAME = dict(zip(STATES, [f["properties"]["name"] for f in feats]))
GEOM = [shapely.make_valid(shape(f["geometry"])).simplify(0.01) for f in feats]
tree = shapely.STRtree(GEOM)
L3_OF = {**{s: "IND" for s in "AP BR CH CT DH DL GA GJ HR JH KA KL MP MH OR PB PY RJ TN TG UP WB".split()},
         **{s: "ASS" for s in "AS MN ML MZ NL TR".split()}, **{s: "EHM" for s in "AR SK".split()},
         **{s: "WHM" for s in "HP JK LA UT".split()}, "AN": "AND", "LD": "LDV"}
INDIA_L3 = {"IND", "ASS", "EHM", "WHM", "AND", "NCB", "LDV"}  # NCB = Nicobar (NIC is Nicaragua)

cent = np.array([[g.representative_point().x, g.representative_point().y] for g in GEOM])
sd = [[shapely.distance(a, b) * KM_PER_DEG for b in GEOM] for a in GEOM]
state_dist = pd.DataFrame(sd, index=STATES, columns=STATES)
cd = np.sqrt(((cent[:, None, :] - cent[None, :, :]) ** 2).sum(-1)) * KM_PER_DEG
state_cdist = pd.DataFrame(cd, index=STATES, columns=STATES)
pd.concat({"edge_km": state_dist, "centroid_km": state_cdist}, axis=1).to_csv(f"{OUT}/india_state_dist.csv")

ALIASES = {"orissa": "OR", "odisha": "OR", "pondicherry": "PY", "puducherry": "PY", "uttaranchal": "UT",
           "uttarakhand": "UT", "madras": "TN", "tamilnadu": "TN", "tamil nadu": "TN", "kerela": "KL",
           "jammu & kashmir": "JK", "jammu and kashmir": "JK", "kashmir": "JK", "new delhi": "DL",
           "delhi": "DL", "nct of delhi": "DL", "bombay": "MH", "mysore": "KA", "telengana": "TG",
           "chattisgarh": "CT", "chhatisgarh": "CT", "andaman and nicobar islands": "AN",
           "andaman & nicobar islands": "AN", "andaman islands": "AN", "nicobar islands": "AN",
           "andaman": "AN", "dadra and nagar haveli": "DH", "daman and diu": "DH",
           "arunachal": "AR", "laccadive islands": "LD"}
for c, n in SNAME.items():
    ALIASES[n.lower()] = c


def norm_sp(s):
    s = re.sub(r"\(.*?\)", " ", str(s).lower())
    s = re.sub(r"\b(state|province|union territory|ut|pradesh state)\b", " ", s)
    s = re.sub(r"[^a-z& ]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def text_state(s):
    if not isinstance(s, str) or not s.strip():
        return None
    n = norm_sp(s)
    if n in ALIASES:
        return ALIASES[n]
    for k, v in ALIASES.items():       # "kerala, india", "manipur state" ...
        if len(k) >= 4 and re.search(rf"\b{re.escape(k)}\b", n):
            return v
    return None


# ------------------------------------------------------------------ GBIF records -> states
g = pd.concat([pd.read_parquet(f) for f in sorted(glob.glob(f"{OUT}/gbif_india/part-*.parquet"))])
g = g[~g.basisofrecord.isin(["FOSSIL_SPECIMEN", "LIVING_SPECIMEN"])]
g = g[g.occurrencestatus.fillna("DETECTED") != "NOT_DETECTED"]
g = g[~g.establishmentmeans.fillna("").str.lower().isin(["managed", "cultivated", "captive"])]
g["taxon"] = np.where(g.kingdom == "Plantae", "plant", "fish")
good = g.lat.notna() & g.lon.notna() & (g.unc_km.isna() | (g.unc_km <= 50)) & ~((g.lat == 0) & (g.lon == 0))
g["good"] = good
pts = g.loc[good, ["lat", "lon"]].drop_duplicates().reset_index(drop=True)
P = shapely.points(pts.lon.values, pts.lat.values)
pi, gi = tree.query(P, predicate="within")
pts["state"] = None
pts.loc[pi, "state"] = np.array(STATES)[gi]
miss = pts.state.isna().values
q, qd = tree.query_nearest(P[miss], max_distance=1.0, return_distance=True)
near = pd.DataFrame({"i": np.where(miss)[0][q[0]], "state_near": np.array(STATES)[q[1]], "d_deg": qd})
near = near.sort_values("d_deg").drop_duplicates("i")
pts["state_near"], pts["d_near_km"] = None, np.nan
pts.loc[near.i.values, "state_near"] = near.state_near.values
pts.loc[near.i.values, "d_near_km"] = near.d_deg.values * KM_PER_DEG
g = g.merge(pts, on=["lat", "lon"], how="left")
good = g.good.values
g.loc[~good, ["state", "state_near"]] = None
# plants: allow 10 km slack for coastline generalisation; fishes: 100 km offshore
slack = np.where(g.taxon == "plant", 10, 100)
use_near = g.state.isna() & g.state_near.notna() & (g.d_near_km <= slack)
g["state_final"] = np.where(g.state.notna(), g.state, np.where(use_near, g.state_near, None))
g["via"] = np.where(g.state.notna(), "point", np.where(use_near, "near", None))
nocoord = g.state_final.isna() & ~good
tmap = {v: text_state(v) for v in g.loc[nocoord, "stateprovince"].dropna().unique()}
g.loc[nocoord, "state_final"] = g.loc[nocoord, "stateprovince"].map(tmap)
g.loc[nocoord & g.state_final.notna(), "via"] = "text"
print("GBIF rows:", len(g), "assigned:", g.state_final.notna().mean().round(3),
      g.groupby("via", dropna=False).n.sum().to_dict())
g = g[g.state_final.notna()].copy()
g["specimen"] = g.basisofrecord.isin(["PRESERVED_SPECIMEN", "MATERIAL_SAMPLE", "MATERIAL_CITATION"])

# ------------------------------------------------------------------ languages
langs = pd.read_csv(os.path.join(HERE, "..", "config", "india_language_states.csv"))
langs = langs[langs.states.notna()].copy()
HOME = {r.code: r.states.split(";") for r in langs.itertuples()}
HOME_L3 = {r.code: set(r.wcvp_l3.split(";")) for r in langs.itertuples()}
HGEOM = {c: shapely.union_all([GEOM[STATES.index(s)] for s in H]) for c, H in HOME.items()}

# ------------------------------------------------------------------ helpers shared by both taxa


def state_records(gg, key):
    """species x state record table, with specimen-only and coordinate-only counts."""
    gg = gg.assign(n_spec=gg.n * gg.specimen, n_coord=gg.n * (gg.via != "text"))
    return gg.groupby([key, "state_final"])[["n", "n_spec", "n_coord"]].sum().reset_index().rename(
        columns={"state_final": "state", "n": "n_rec"})


def nearest_distance(gg, key):
    """km from each language homeland to the nearest record of each species (0 inside)."""
    cells = gg.assign(cx=(gg.lon / 0.1).round() * 0.1, cy=(gg.lat / 0.1).round() * 0.1)
    pc = cells[cells.via != "text"][[key, "cx", "cy"]].dropna().drop_duplicates()
    uc = pc[["cx", "cy"]].drop_duplicates().reset_index(drop=True)
    UP = shapely.points(uc.cx.values, uc.cy.values)
    out = []
    for c, hg in HGEOM.items():
        uc["d"] = shapely.distance(hg, UP) * KM_PER_DEG
        d1 = pc.merge(uc, on=["cx", "cy"]).groupby(key).d.min()
        # text-only records: distance from the homeland to that state's polygon
        tx = gg[gg.via == "text"][[key, "state_final"]].drop_duplicates()
        dv = {s: 0.0 if s in HOME[c] else min(state_dist.loc[h, s] for h in HOME[c]) for s in STATES}
        tx["d"] = tx.state_final.map(dv)
        d2 = tx.groupby(key).d.min()
        d = pd.concat([d1, d2]).groupby(level=0).min()
        out.append(pd.DataFrame({key: d.index, "Language": c, "dist_km": d.values}))
    return pd.concat(out, ignore_index=True)


def home_records(srec, key):
    rows = []
    for c, H in HOME.items():
        x = srec[srec.state.isin(H)].groupby(key)[["n_rec", "n_spec", "n_coord"]].sum().reset_index()
        x["Language"] = c
        rows.append(x)
    return pd.concat(rows, ignore_index=True)


# ================================================================== FISHES
def fb(t):
    return f"{DATA}/fb/{t}.parquet"


spc = con.execute(f"select SpecCode, Genus, Species from '{fb('species')}'").df()
spc["binomial"] = spc.Genus.str.strip() + " " + spc.Species.str.strip()
syn = con.execute(f"select SpecCode, SynGenus, SynSpecies from '{fb('synonyms')}'").df()
syn["binomial"] = syn.SynGenus.str.strip() + " " + syn.SynSpecies.str.strip()
b2c = pd.concat([spc[["binomial", "SpecCode"]], syn[["binomial", "SpecCode"]]]).drop_duplicates()
nc = b2c.groupby("binomial").SpecCode.nunique()
b2c = b2c[b2c.binomial.isin(nc[nc == 1].index)].drop_duplicates("binomial")
# accepted binomial wins over a synonym spelled the same
b2c = pd.concat([spc[["binomial", "SpecCode"]], b2c]).drop_duplicates("binomial")

STATUS_MAP = {"native": "native", "endemic": "native", "reintroduced": "native", "extirpated": "native",
              "introduced": "introduced", "established": "introduced"}
cst = con.execute(f"""select SpecCode, lower(trim(Status)) st from '{fb('country')}'
                      where trim(C_Code) = '356'""").df()
cst["status"] = cst.st.map(STATUS_MAP)
cst = cst.dropna(subset=["status"])
cst = cst.sort_values("status", ascending=False).drop_duplicates("SpecCode")   # native wins
fish_univ = cst[["SpecCode", "status"]].rename(columns={"status": "status_india"})

gf = g[g.taxon == "fish"].merge(b2c, left_on="species", right_on="binomial", how="inner")
# FishBase's own occurrences republished in GBIF: datasets whose points mostly coincide with them
occ = con.execute(f"""select SpecCode, round(LatitudeDec, 2) la, round(LongitudeDec, 2) lo
                      from '{fb('occurrence')}' where LatitudeDec is not null""").df().dropna()
occk = set(zip(occ.SpecCode.astype(int), occ.la, occ.lo))
gf["fbmatch"] = [(int(s), round(a, 2), round(o, 2)) in occk if pd.notna(a) else False
                 for s, a, o in zip(gf.SpecCode, gf.lat, gf.lon)]
dsm = gf.groupby("datasetkey").agg(m=("fbmatch", "mean"), k=("fbmatch", "sum"))
FB_DATASETS = set(dsm[(dsm.m > 0.5) & (dsm.k >= 20)].index)
print("FishBase-derived GBIF datasets:", FB_DATASETS)
gf["fb_derived"] = gf.datasetkey.isin(FB_DATASETS)

# FishBase sub-national data: countrysub and river basins mapped to states
CSUB = {"KI": "KL", "UL": "UT", "DD": "DH", "DN": "DH"}
cs = con.execute(f"""select SpecCode, trim(CSub_Code) c, lower(trim(Status)) st from '{fb('countrysub')}'
                     where trim(C_Code) = '356'""").df()
cs["state"] = cs.c.str.split("-").str[1].map(lambda s: CSUB.get(s, s))
ECO = {211: ["OR"], 41: ["AS", "AR"], 314: ["MH", "KA", "TG", "AP"], 312: ["KA", "TN"],
       78: ["MH", "TG", "AP", "CT"], 52: ["UT", "UP", "BR", "WB"], 952: ["WB"], 951: ["WB"],
       950: ["WB"], 941: ["UT"], 943: ["UT"], 944: ["UT"], 332: ["KL"], 315: ["TN"], 331: ["KL"],
       34: ["JK", "LA", "PB", "HP"]}
ec = con.execute(f"""select Speccode SpecCode, E_CODE, lower(trim(Status)) st from '{fb('ecosystemcountry')}'
                     where trim(C_Code) = '356'""").df()
ec = ec[ec.E_CODE.isin(ECO)]
ec = ec.assign(state=ec.E_CODE.map(ECO)).explode("state")
fbsub = pd.concat([cs[["SpecCode", "state", "st"]], ec[["SpecCode", "state", "st"]]])
fbsub = fbsub[fbsub.st.isin(["native", "endemic", "introduced"])]
intro_state = fbsub.groupby(["SpecCode", "state"]).st.agg(
    lambda x: "introduced" if (x == "introduced").all() else "native").reset_index()

fbs = intro_state.assign(n_fbsub=1)[["SpecCode", "state", "n_fbsub"]]


def with_fbsub(sr):
    sr = sr.merge(fbs, on=["SpecCode", "state"], how="outer")
    sr[["n_rec", "n_spec", "n_coord", "n_fbsub"]] = sr[["n_rec", "n_spec", "n_coord", "n_fbsub"]].fillna(0)
    sr["n_rec"] = sr.n_rec + sr.n_fbsub        # a FishBase basin/state record counts as one record
    return sr


srec_f = with_fbsub(state_records(gf, "SpecCode"))
srec_f = srec_f.merge(intro_state.rename(columns={"st": "fb_state_status"}), on=["SpecCode", "state"], how="left")
srec_f.to_parquet(f"{OUT}/india_fish_state.parquet")
hr = home_records(srec_f, "SpecCode")
hr_nofb = home_records(with_fbsub(state_records(gf[~gf.fb_derived], "SpecCode")), "SpecCode") \
    .rename(columns={"n_rec": "n_rec_nofb"})[["SpecCode", "Language", "n_rec_nofb"]]
# FishBase sub-national presence also counts for the distance (as a state-level "text" record)
pseudo = fbs.rename(columns={"state": "state_final"}).assign(via="text", n=1, lat=np.nan, lon=np.nan)
dist_f = nearest_distance(pd.concat([gf, pseudo], ignore_index=True), "SpecCode")

# names
cn = con.execute(f"""select SpecCode, trim(Language) Language, ComName, Transliteration, trim(C_Code) C_Code
                     from '{fb('comnames')}' where lower(trim(NameType)) = 'vernacular'""").df()
FBL = {r.fishbase_language: r.code for r in langs.itertuples() if isinstance(r.fishbase_language, str)}
en = cn[cn.Language == "English"].groupby("SpecCode").ComName.apply(list)
cn = cn[cn.Language.isin(FBL)].copy()
cn["Language"] = cn.Language.map(FBL)
bino = spc.set_index("SpecCode").binomial.to_dict()


def toks(s):
    return [t for t in re.sub(r"[^a-z ]", " ", unidecode(str(s)).lower()).split() if len(t) >= 4]


def fish_loan(name, tr, code):
    src = toks(bino.get(code, "")) + [t for n in en.get(code, []) for t in toks(n)]
    tk = toks(tr if isinstance(tr, str) and tr.strip() else name)
    if not tk or not src:
        return 0.0
    return max(fuzz.ratio(a, b) for a in tk for b in src) / 100


cn["loan_score"] = [fish_loan(a, b, c) for a, b, c in zip(cn.ComName, cn.Transliteration, cn.SpecCode)]
cn["roman"] = [unidecode(str(t if isinstance(t, str) and t.strip() else a)).lower()
               for a, t in zip(cn.ComName, cn.Transliteration)]
cn.to_parquet(f"{OUT}/india_fish_names.parquet")
Yf = cn.groupby(["SpecCode", "Language"]).agg(
    n_names=("ComName", "nunique"), loan_all=("loan_score", lambda x: (x >= 0.75).all()),
    roman=("roman", lambda x: " | ".join(sorted(set(x))))).reset_index()

fp = pd.read_parquet(f"{OUT}/fish_present.parquet")
ftr = fp[fp.sid.str.startswith("FB:")].drop_duplicates("sid")[
    ["SpecCode", "binomial", "Family", "ord", "commercial", "danger", "aquaculture", "aquarium", "game",
     "freshwater", "deep", "log_length"]]
ftr["SpecCode"] = ftr.SpecCode.astype(int)
# species missing from the global present panel (named in no focal language): pull traits again
miss_t = set(fish_univ.SpecCode) - set(ftr.SpecCode)
print("fish universe:", len(fish_univ), "without global traits:", len(miss_t))

rows = pd.MultiIndex.from_product([fish_univ.SpecCode, list(HOME)], names=["SpecCode", "Language"]).to_frame(index=False)
F = rows.merge(fish_univ, on="SpecCode").merge(hr, on=["SpecCode", "Language"], how="left") \
    .merge(hr_nofb, on=["SpecCode", "Language"], how="left").merge(dist_f, on=["SpecCode", "Language"], how="left")
for c in ["n_rec", "n_spec", "n_coord", "n_rec_nofb"]:
    F[c] = F[c].fillna(0)
# state-level override: introduced in every homeland state where FishBase gives a sub-national status
ov = []
for c, H in HOME.items():
    x = intro_state[intro_state.state.isin(H)].groupby("SpecCode").st.agg(
        lambda s: "introduced" if (s == "introduced").all() else "native")
    ov.append(pd.DataFrame({"SpecCode": x.index, "Language": c, "fb_home_status": x.values}))
F = F.merge(pd.concat(ov), on=["SpecCode", "Language"], how="left")
F["status_home"] = F.fb_home_status.fillna(F.status_india)
F["rec"] = (F.n_rec > 0).astype(int)
F["rec_spec"] = (F.n_spec > 0).astype(int)
F["rec_coord"] = (F.n_coord > 0).astype(int)
F["rec_nofb"] = (F.n_rec_nofb > 0).astype(int)
F = F.merge(Yf, on=["SpecCode", "Language"], how="left")
F["y"] = F.n_names.notna().astype(int)
F["y_strict"] = ((F.y == 1) & (F.loan_all == False)).astype(int)  # noqa: E712
F["n_names"] = F.n_names.fillna(0).astype(int)
F = F.merge(ftr, on="SpecCode", how="left")
F["sid"] = "FB:" + F.SpecCode.astype(str)
F["taxon"] = "fish"
F.to_parquet(f"{OUT}/india_fish.parquet")
print("fish rows:", len(F), F.groupby(["status_home", "rec"]).y.agg(["size", "mean"]))

# ================================================================== PLANTS
names = pd.read_parquet(f"{DATA}/wcvp_names.parquet",
                        columns=["plant_name_id", "taxon_rank", "taxon_status", "family", "genus", "species",
                                 "accepted_plant_name_id", "lifeform_description"])
sp = names[names.taxon_rank == "Species"].copy()
sp["binomial"] = sp.genus.str.strip() + " " + sp.species.str.strip()
acc = sp[sp.taxon_status == "Accepted"].copy()
acc["sid"] = acc.plant_name_id.astype("int64")
synp = sp.dropna(subset=["accepted_plant_name_id"]).copy()
synp["sid"] = synp.accepted_plant_name_id.astype("int64")
synp = synp[synp.sid.isin(acc.sid)]
b2s = synp.groupby("binomial").sid.unique()
b2s = b2s[b2s.map(len) == 1].map(lambda a: int(a[0]))
binom = pd.DataFrame({"binomial": b2s.index, "sid": b2s.values})

dist = pd.read_parquet(f"{DATA}/wcvp_distributions.parquet",
                       columns=["plant_name_id", "continent_code_l1", "area_code_l3", "introduced",
                                "location_doubtful"])
dist = dist[(dist.location_doubtful != 1) & dist.area_code_l3.notna()]
dist["sid"] = dist.plant_name_id.astype("int64")
dist = dist[dist.sid.isin(acc.sid)]
dist["status"] = np.where(dist.introduced == 1, "introduced", "native")
dI = dist[dist.area_code_l3.isin(INDIA_L3)]
plant_univ = dI.sid.unique()
nat_l3 = dI[dI.status == "native"].groupby("sid").area_code_l3.apply(set)
int_l3 = dI[dI.status == "introduced"].groupby("sid").area_code_l3.apply(set)
natcont = dist[dist.status == "native"].groupby("sid").continent_code_l1.apply(lambda x: set(x.dropna().astype(int)))
n_range = dist.groupby("sid").size().rename("n_l3_total")
n_native_l3 = dist[dist.status == "native"].groupby("sid").size().rename("n_native_l3")


def lifeform(s):
    s = str(s).lower()
    for k, v in (("tree", "tree"), ("shrub", "shrub"), ("climber", "climber"), ("liana", "climber"),
                 ("epiphyt", "epiphyte"), ("lithophyt", "epiphyte")):
        if k in s:
            return v
    if any(k in s for k in ("annual", "biennial", "perennial", "geophyte", "hemicryptophyte", "hydro",
                            "helophyte", "therophyte", "chamaephyte", "herb")):
        return "herb"
    return "other/unknown"


ptr = acc[acc.sid.isin(plant_univ)][["sid", "family", "genus", "species", "binomial", "lifeform_description"]].copy()
ptr["lifeform"] = ptr.lifeform_description.map(lifeform)
ptr = ptr.drop(columns="lifeform_description").merge(n_range, on="sid", how="left").merge(
    n_native_l3, on="sid", how="left")
ptr["n_native_l3"] = ptr.n_native_l3.fillna(1)
ptr["american_only"] = ptr.sid.map(lambda s: int(bool(natcont.get(s)) and natcont.get(s) <= {7, 8}))
ptr["has_native_range"] = ptr.sid.map(lambda s: int(bool(natcont.get(s))))

gp = g[g.taxon == "plant"].merge(binom, left_on="species", right_on="binomial", how="inner")
gp = gp[gp.sid.isin(plant_univ)]
srec_p = state_records(gp, "sid")
srec_p.to_parquet(f"{OUT}/india_plant_state.parquet")
hrp = home_records(srec_p, "sid")
dist_p = nearest_distance(gp, "sid")

# ---- Indian-language labels: QIDs of India-universe species via the binomial label
con.register("binom_i", binom[binom.sid.isin(plant_univ)])
LATIN = ["en", "la", "ceb", "sv", "nl", "de", "fr", "es", "vi", "pt", "it", "pl", "war", "id", "ms", "ca",
         "eu", "hu", "cs", "fi", "nb", "da", "ro", "tr", "af", "sq", "ast", "gl", "oc", "lb", "sk", "sl"]
lf = [f for l in LATIN for f in sorted(glob.glob(f"{DATA}/wdl/{l}__label-*.parquet"))]
QCACHE = f"{OUT}/india_qmap_raw.parquet"
if os.path.exists(QCACHE):
    qmap = pd.read_parquet(QCACHE)
else:
    qmap = con.execute(f"""select distinct l.wikidata_id qid, b.sid from read_parquet({lf!r}) l
                           join binom_i b on l.label = b.binomial""").df()
    qmap.to_parquet(QCACHE)
qmap = qmap[qmap.sid.isin(set(plant_univ))]
qn = qmap.groupby("qid").sid.nunique()
qmap = qmap[qmap.qid.isin(qn[qn == 1].index)]
con.register("qmap", qmap)
print("India plant QIDs:", qmap.qid.nunique(), "species:", qmap.sid.nunique(), "of", len(plant_univ))
binset = set(sp.binomial.str.lower())
con.register("allbin", pd.DataFrame({"b": sorted(binset)}))
lab = []
for c in HOME:
    code = langs.set_index("code").wikidata_code.get(c)
    fl = sorted(glob.glob(f"{DATA}/wdl/{code}__label-*.parquet")) if isinstance(code, str) else []
    if not fl:
        continue
    x = con.execute(f"""select distinct q.sid, l.label from read_parquet({fl!r}) l join qmap q on l.wikidata_id = q.qid
                        where lower(trim(replace(l.label, '×', ' '))) not in (select b from allbin)""").df()
    x["Language"] = c
    lab.append(x)
lab = pd.concat(lab, ignore_index=True).merge(ptr[["sid", "genus", "species"]], on="sid", how="left")
lab["cls"] = [classify(l, gn, e) for l, gn, e in zip(lab.label, lab.genus, lab.species)]
# Latin-script labels that start with the genus are scientific too (as in the main study)
lat = lab.label.map(lambda s: bool(re.match(r"^[A-Za-z]", str(s))))
lab.loc[lat & np.array([str(l).lower().startswith(str(gn).lower() + " ") for l, gn in zip(lab.label, lab.genus)]), "cls"] = \
    "translit_binomial"
en_lab = pd.read_parquet(f"{OUT}/plant_names.parquet", columns=["sid", "Language", "label"])
en_lab = en_lab[en_lab.Language == "en"].groupby("sid").label.apply(list)


def en_loan(label, s):
    k = "".join(label_keys(label))
    return max([sim(k, "".join(latin_key(w) for w in re.findall(r"[A-Za-z]+", e))) for e in en_lab.get(s, [])] + [0])


lab["en_loan"] = [en_loan(l, s) >= 0.8 for l, s in zip(lab.label, lab.sid)]
lab["roman"] = lab.label.map(romanise)
lab.to_parquet(f"{OUT}/india_plant_labels.parquet")
print(lab.groupby("Language").cls.value_counts().unstack().fillna(0).astype(int))
vern = lab[lab.cls != "translit_binomial"]
Yp = vern.groupby(["sid", "Language"]).agg(
    n_names=("label", "nunique"), strict=("cls", lambda x: ((x == "other") & ~vern.loc[x.index, "en_loan"]).any()),
    loan_all=("cls", lambda x: ((x == "genus_loan") | vern.loc[x.index, "en_loan"]).all()),
    roman=("roman", lambda x: " | ".join(sorted(set(x)))), label=("label", lambda x: " | ".join(sorted(set(x))))
).reset_index()
Tp = lab.groupby(["sid", "Language"]).cls.apply(lambda x: int((x == "translit_binomial").any())).rename(
    "translit_any").reset_index()

rows = pd.MultiIndex.from_product([plant_univ, list(HOME)], names=["sid", "Language"]).to_frame(index=False)
Pn = rows.merge(hrp, on=["sid", "Language"], how="left").merge(dist_p, on=["sid", "Language"], how="left")
for c in ["n_rec", "n_spec", "n_coord"]:
    Pn[c] = Pn[c].fillna(0)


def home_status(s, c):
    if nat_l3.get(s, set()) & HOME_L3[c]:
        return "native"
    if int_l3.get(s, set()) & HOME_L3[c]:
        return "introduced"
    return "native_elsewhere" if nat_l3.get(s) else "introduced_elsewhere"


Pn["status_home"] = [home_status(s, c) for s, c in zip(Pn.sid, Pn.Language)]
Pn["status_india"] = np.where(Pn.sid.isin(nat_l3.index), "native", "introduced")
Pn["rec"] = (Pn.n_rec > 0).astype(int)
Pn["rec_spec"] = (Pn.n_spec > 0).astype(int)
Pn["rec_coord"] = (Pn.n_coord > 0).astype(int)
Pn = Pn.merge(Yp, on=["sid", "Language"], how="left").merge(Tp, on=["sid", "Language"], how="left")
Pn["y"] = Pn.n_names.notna().astype(int)
Pn["y_strict"] = Pn.strict.fillna(False).astype(int)
Pn["n_names"] = Pn.n_names.fillna(0).astype(int)
Pn["translit_any"] = Pn.translit_any.fillna(0).astype(int)
Pn["has_qid"] = Pn.sid.isin(qmap.sid).astype(int)
Pn = Pn.merge(ptr, on="sid", how="left")
Pn["taxon"] = "plant"
Pn.to_parquet(f"{OUT}/india_plant.parquet")
print("plant rows:", len(Pn), Pn.groupby(["status_home", "rec"]).y.agg(["size", "mean"]))
