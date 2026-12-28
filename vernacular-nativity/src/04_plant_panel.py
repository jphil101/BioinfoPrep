"""Build the species x language panel for Study 2 (WCVP plants x Wikidata labels).

Inputs:  $DATA_DIR/wcvp_names.parquet, $DATA_DIR/wcvp_distributions.parquet (from rWCVPdata),
         $DATA_DIR/wdl/<lang>__label-*.parquet (Wikidata entity labels, one file set per language),
         config/plant_language_homelands.csv
Outputs: $OUT_DIR/plant_present.parquet, plant_all.parquet, plant_languages.csv, plant_names.parquet
"""
import glob
import os
import re

import duckdb
import numpy as np
import pandas as pd
from rapidfuzz import fuzz
from unidecode import unidecode

DATA = os.environ.get("DATA_DIR", "data")
OUT = os.environ.get("OUT_DIR", "results")
HERE = os.path.dirname(os.path.abspath(__file__))
con = duckdb.connect()
con.execute("SET threads TO 8")

# ------------------------------------------------------------------ WCVP species and status
names = pd.read_parquet(f"{DATA}/wcvp_names.parquet",
                        columns=["plant_name_id", "taxon_rank", "taxon_status", "family", "genus",
                                 "species", "species_hybrid", "accepted_plant_name_id",
                                 "lifeform_description"])
sp = names[(names.taxon_rank == "Species")].copy()
sp["binomial"] = (sp.genus.str.strip() + " " + sp.species.str.strip())
acc = sp[sp.taxon_status == "Accepted"].copy()
acc["sid"] = acc.plant_name_id.astype("int64")


def lifeform(s):
    s = str(s).lower()
    if "tree" in s:
        return "tree"
    if "shrub" in s:
        return "shrub"
    if "climber" in s or "liana" in s:
        return "climber"
    if "epiphyt" in s or "lithophyt" in s:
        return "epiphyte"
    if any(k in s for k in ("annual", "biennial", "perennial", "geophyte", "hemicryptophyte",
                            "hydro", "helophyte", "therophyte", "chamaephyte", "herb")):
        return "herb"
    return "other/unknown"


acc["lifeform"] = acc.lifeform_description.map(lifeform)

# binomial -> accepted species id (synonyms included); drop names pointing at >1 accepted species
syn = sp.dropna(subset=["accepted_plant_name_id"]).copy()
syn["sid"] = syn.accepted_plant_name_id.astype("int64")
syn = syn[syn.sid.isin(acc.sid)]
b2s = syn.groupby("binomial").sid.unique()
b2s = b2s[b2s.map(len) == 1].map(lambda a: int(a[0]))
binom = pd.DataFrame({"binomial": b2s.index, "sid": b2s.values})
print("unambiguous binomials:", len(binom), "accepted species:", len(acc))

dist = pd.read_parquet(f"{DATA}/wcvp_distributions.parquet",
                       columns=["plant_name_id", "area_code_l3", "introduced", "extinct", "location_doubtful"])
dist = dist[(dist.location_doubtful != 1) & dist.area_code_l3.notna()]
dist["sid"] = dist.plant_name_id.astype("int64")
dist = dist[dist.sid.isin(acc.sid)]
dist["status"] = np.where(dist.introduced == 1, "introduced", "native")
n_native_l3 = dist[dist.status == "native"].groupby("sid").size().rename("n_native_l3")

# ------------------------------------------------------------------ languages
langs = pd.read_csv(os.path.join(HERE, "..", "config", "plant_language_homelands.csv"))
VARIANTS = {"zh": ["zh", "zh-hans", "zh-hant", "zh-cn", "zh-tw", "zh-hk"], "nb": ["nb", "no"],
            "sr": ["sr", "sr-el", "sr-ec"]}
homes = {r.wikidata_code: set(r.homeland_l3.split(";")) for r in langs.itertuples()}
home_long = pd.DataFrame([(L, a) for L, H in homes.items() for a in H], columns=["Language", "area_code_l3"])


def files(code):
    return sorted(glob.glob(f"{DATA}/wdl/{code}__label-*.parquet"))


# ------------------------------------------------------------------ pass 1: QID -> species
con.register("binom", binom)
all_files = sorted(glob.glob(f"{DATA}/wdl/*.parquet"))
qmap = con.execute(f"""
    select distinct l.wikidata_id qid, b.sid
    from read_parquet({all_files!r}) l join binom b on l.label = b.binomial
""").df()
qn = qmap.groupby("qid").sid.nunique()
qmap = qmap[qmap.qid.isin(qn[qn == 1].index)]
print("QIDs mapped to one accepted species:", qmap.qid.nunique(), "species:", qmap.sid.nunique())
con.register("qmap", qmap)

# ------------------------------------------------------------------ pass 2: labels per study language
binset = set(sp.binomial.str.lower())
genus_of = acc.set_index("sid").genus.str.lower().to_dict()
binom_of = acc.set_index("sid").binomial.to_dict()


def norm_label(s):
    return re.sub(r"\s+", " ", str(s).replace("×", " ").strip().lower())


def is_scientific(label, sid):
    n = norm_label(label)
    if n in binset:
        return True
    g = genus_of.get(sid, "")
    return bool(g) and unidecode(n).startswith(g + " ")


con.register("allbin", pd.DataFrame({"b": sorted(binset)}))
rows = []
for code in langs.wikidata_code:
    fl = [f for v in VARIANTS.get(code, [code]) for f in files(v)]
    if not fl:
        print("no label files for", code)
        continue
    lab = con.execute(f"""
        select distinct q.sid, l.label from read_parquet({fl!r}) l join qmap q on l.wikidata_id = q.qid
        where lower(trim(replace(l.label, '×', ' '))) not in (select b from allbin)
    """).df()
    lab["Language"] = code
    rows.append(lab)
lab = pd.concat(rows, ignore_index=True)
lab["scientific"] = [is_scientific(l, s) for l, s in zip(lab.label, lab.sid)]
vern = lab[~lab.scientific].copy()
print("labels:", len(lab), "vernacular:", len(vern))

# loanword / transliteration score against the binomial and English vernacular labels
en_names = vern[vern.Language == "en"].groupby("sid").label.apply(list)


def toks(s):
    return [t for t in re.sub(r"[^a-z ]", " ", unidecode(str(s)).lower()).split() if len(t) >= 4]


def loan_score(label, sid):
    src = toks(binom_of.get(sid, "")) + [t for n in en_names.get(sid, []) for t in toks(n)]
    tk = toks(label)
    if not tk or not src:
        return 0.0
    return max(fuzz.ratio(a, b) for a in tk for b in src) / 100


vern = vern[vern.Language != "en"].assign(loan_score=lambda d: [loan_score(l, s) for l, s in zip(d.label, d.sid)])
vern = pd.concat([vern, lab[(lab.Language == "en") & ~lab.scientific].assign(loan_score=np.nan)])
vern["loanword"] = (vern.loan_score >= 0.75).astype(float)
vern.loc[vern.Language == "en", "loanword"] = np.nan
vern.to_parquet(f"{OUT}/plant_names.parquet")
Y = vern.groupby(["sid", "Language"]).agg(n_names=("label", "nunique"), loan_any=("loanword", "max")).reset_index()

# ------------------------------------------------------------------ panel
st = dist.merge(home_long, on="area_code_l3")
agg = st.groupby(["sid", "Language"]).status.agg(
    lambda x: "native" if (x == "native").any() else "introduced").rename("status").reset_index()
traits = acc[["sid", "family", "genus", "binomial", "lifeform"]].merge(n_native_l3, on="sid", how="left")
traits["n_native_l3"] = traits.n_native_l3.fillna(1)
traits["has_qid"] = traits.sid.isin(qmap.sid).astype(int)
lt = langs[["wikidata_code", "language", "language_type"]].rename(columns={"wikidata_code": "Language"})


def finish(df):
    df = df.merge(Y, on=["sid", "Language"], how="left")
    df["y"] = df.n_names.notna().astype(int)
    df["n_names"] = df.n_names.fillna(0).astype(int)
    return df.merge(traits, on="sid", how="left").merge(lt, on="Language", how="left")


present = finish(agg)
present.to_parquet(f"{OUT}/plant_present.parquet")

# H2 risk set (species named in >=1 study language x every study language), built in duckdb
con.register("Yt", Y[["sid", "Language"]])
con.register("aggt", agg)
con.register("lt", lt)
con.execute(f"""
    copy (select g.sid, l.Language, coalesce(a.status, 'absent') status,
                 (y.sid is not null)::int y, l.language_type
          from (select distinct sid from Yt) g cross join lt l
          left join aggt a on a.sid = g.sid and a.Language = l.Language
          left join Yt y on y.sid = g.sid and y.Language = l.Language)
    to '{OUT}/plant_all.parquet' (format parquet)""")
allrows = con.execute(f"select status, y from '{OUT}/plant_all.parquet'").df()

ls = present.groupby("Language").agg(n_present=("sid", "size"),
                                     n_native=("status", lambda x: (x == "native").sum()),
                                     n_intro=("status", lambda x: (x == "introduced").sum()),
                                     n_named_present=("y", "sum"))
nn = Y.groupby("Language").sid.nunique().rename("n_named_species")
na = con.execute(f"""select Language, count(*) n_named_absent from '{OUT}/plant_all.parquet'
                     where status = 'absent' and y = 1 group by 1""").df().set_index("Language").n_named_absent
langs = langs.rename(columns={"wikidata_code": "Language"}).merge(ls, on="Language", how="left") \
    .merge(nn, on="Language", how="left").merge(na, on="Language", how="left")
langs["share_named_absent"] = langs.n_named_absent / langs.n_named_species
langs.to_csv(f"{OUT}/plant_languages.csv", index=False)
print("present rows:", len(present), present.status.value_counts().to_dict())
print(present.groupby("status").y.mean())
print("all rows:", len(allrows), allrows.status.value_counts().to_dict())
print(allrows.groupby("status").y.mean())
