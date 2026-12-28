"""Build the species x language panel for Study 1 (FishBase + SeaLifeBase).

Inputs: parquet tables from the rOpenSci FishBase mirror (see 00_download.sh),
in $DATA_DIR/fb and $DATA_DIR/slb.
Outputs (in $OUT_DIR):
  fish_languages.csv      focal languages, homelands, type, naming stats
  fish_present.parquet    rows: species x language where species is present in homeland
  fish_all.parquet        rows: species x language for every species named in >=1 focal
                          language (the risk set for H2), absent rows included
  fish_names.parquet      the vernacular names behind Y=1, with loanword scores
"""
import os
import re
import sys

import duckdb
import numpy as np
import pandas as pd
from rapidfuzz import fuzz
from unidecode import unidecode

DATA = os.environ.get("DATA_DIR", "data")
OUT = os.environ.get("OUT_DIR", "results")
MIN_SPECIES = int(os.environ.get("MIN_SPECIES", 50))
os.makedirs(OUT, exist_ok=True)
con = duckdb.connect()


def q(sql):
    return con.execute(sql).df()


# ---------------------------------------------------------------- species traits
COMMERCIAL = {"highly commercial", "commercial", "minor commercial", "subsistence fisheries"}
NONCOMMERCIAL = {"of no interest", "of no interest\\", "of potential interest", "bycatch"}
DANGEROUS = {"venomous", "traumatogenic", "poisonous to eat", "reports of ciguatera poisoning"}


def load_species(db):
    s = q(f"""select SpecCode, Genus, Species, FamCode, GenCode, Fresh, Brack, Saltwater,
                     DemersPelag, DepthRangeShallow, Length, Importance, UsedforAquaculture,
                     Aquarium, GameFish, Dangerous
              from '{DATA}/{db}/species.parquet'""")
    fam = q(f"select FamCode, Family, \"Order\" as ord, Class from '{DATA}/{db}/families.parquet'")
    s = s.merge(fam, on="FamCode", how="left")
    s["db"] = db.upper()
    s["sid"] = s["db"] + ":" + s["SpecCode"].astype(str)
    imp = s["Importance"].fillna("").str.strip().str.lower()
    s["commercial"] = np.where(imp.isin(COMMERCIAL), "commercial",
                               np.where(imp.isin(NONCOMMERCIAL), "noncommercial", "unknown"))
    dang = s["Dangerous"].fillna("").str.strip().str.lower()
    s["danger"] = np.where(dang.isin(DANGEROUS), "dangerous",
                           np.where(dang == "potential pest", "pest",
                                    np.where(dang == "harmless", "harmless", "unknown")))
    s["aquaculture"] = s["UsedforAquaculture"].fillna("").str.lower().isin(
        {"commercial", "experimental"}).astype(int)
    s["aquarium"] = s["Aquarium"].fillna("").str.lower().isin(
        {"commercial", "highly commercial"}).astype(int)
    s["game"] = (pd.to_numeric(s["GameFish"], errors="coerce").fillna(0) != 0).astype(int)
    s["freshwater"] = (pd.to_numeric(s["Fresh"], errors="coerce").fillna(0) != 0).astype(int)
    dp = s["DemersPelag"].fillna("").str.lower()
    shallow = pd.to_numeric(s["DepthRangeShallow"], errors="coerce").astype(float)
    s["deep"] = (dp.str.startswith("bathy").to_numpy(dtype=bool) |
                 (shallow.fillna(0).to_numpy() >= 200)).astype(int)
    s["log_length"] = np.log10(pd.to_numeric(s["Length"], errors="coerce").astype(float).clip(lower=0.1))
    s["binomial"] = (s["Genus"].fillna("") + " " + s["Species"].fillna("")).str.strip()
    keep = ["sid", "db", "SpecCode", "binomial", "Genus", "Family", "ord", "Class", "commercial",
            "danger", "aquaculture", "aquarium", "game", "freshwater", "deep", "log_length"]
    return s[keep]


species = pd.concat([load_species("fb"), load_species("slb")], ignore_index=True)

# ---------------------------------------------------------------- country status
STATUS_MAP = {"native": "native", "endemic": "native", "extirpated": "native",
              "reintroduced": "native", "introduced": "introduced", "established": "introduced"}


def load_status(db):
    c = q(f"""select SpecCode, trim(C_Code) C_Code, lower(trim(Status)) st, CountryRefNo,
                     lower(trim(Importance)) cimp
              from '{DATA}/{db}/country.parquet'""")
    c["sid"] = db.upper() + ":" + c["SpecCode"].astype(str)
    c["endemic"] = (c["st"] == "endemic").astype(int)
    c["status"] = c["st"].map(STATUS_MAP)
    c["comm_local"] = c["cimp"].isin(COMMERCIAL).astype(int)
    return c.dropna(subset=["status"])


status = pd.concat([load_status("fb"), load_status("slb")], ignore_index=True)

# ---------------------------------------------------------------- names
def load_names(db):
    n = q(f"""select SpecCode, trim(C_Code) C_Code, trim(Language) Language, ComName,
                     Transliteration, ComNamesRefNo, lower(trim(NameType)) nt
              from '{DATA}/{db}/comnames.parquet'""")
    n["sid"] = db.upper() + ":" + n["SpecCode"].astype(str)
    return n


names_all = pd.concat([load_names("fb"), load_names("slb")], ignore_index=True)
names_all["Language"] = names_all["Language"].replace({"Farsi": "Persian"})
names = names_all[names_all["nt"] == "vernacular"].copy()

# ---------------------------------------------------------------- language homelands
lang = q(f"""select l.LanguageName Language, trim(lc.C_Code) C_Code, lc.LangCountryRank rk
             from '{DATA}/fb/languagecountry.parquet' lc
             join '{DATA}/fb/language.parquet' l using(LangCode)""")
lang["Language"] = lang["Language"].replace({"Farsi": "Persian"})

# Historical (c. 1500 CE) homelands of languages that spread by colonisation or recent
# migration; everything else uses FishBase's own language-country table.
OVERRIDE = {
    "English": ["826", "826A", "826B", "826C", "372", "833", "830"],
    "Spanish": ["724"],
    "Portuguese": ["620", "620A", "620B"],
    "French": ["250", "056", "756", "442", "492"],
    "Dutch": ["528", "056"],
    "Danish": ["208"],
    "Tamil": ["356", "144"],
    "Cantonese": ["156", "344", "446"],
}
COLONIAL = {"English", "Spanish", "Portuguese", "French", "Dutch"}
CREOLE_SETTLER = {"Afrikaans", "Creole, French", "Creole, Portuguese", "Creole, English",
                  "Papiamentu", "Sranan", "Djuka", "Saramaccan", "Chavacano"}
EXCLUDE_LANG = {"Not specified", "Other", "Unknown"}

nm_counts = names.groupby("Language")["sid"].nunique()
focal = sorted(l for l, n in nm_counts.items() if n >= MIN_SPECIES and l not in EXCLUDE_LANG)
name_ctry = names.groupby(["Language", "C_Code"]).size().rename("n").reset_index()

homes, rows = {}, []
for L in focal:
    if L in OVERRIDE and os.environ.get("HOMELAND", "historical") == "historical":
        H, rule = set(OVERRIDE[L]), "historical override"
    else:
        r12 = set(lang.loc[(lang.Language == L) & (lang.rk <= 2), "C_Code"])
        r3 = set(lang.loc[(lang.Language == L) & (lang.rk == 3), "C_Code"])
        nc = name_ctry[name_ctry.Language == L]
        N = set(nc.C_Code)
        if r12:
            H, rule = r12, "rank 1-2"
        elif r3 & N:
            H, rule = r3 & N, "rank 3 where names recorded"
        else:
            tot = nc.n.sum()
            H, rule = set(nc.loc[nc.n >= 0.1 * tot, "C_Code"]), "name-record countries (>=10%)"
    homes[L] = H
    ltype = "colonial" if L in COLONIAL else "creole/settler" if L in CREOLE_SETTLER else "regional/national"
    rows.append(dict(Language=L, homeland=";".join(sorted(H)), n_homeland=len(H), rule=rule,
                     type=ltype, n_named_species=int(nm_counts[L])))
langs = pd.DataFrame(rows)

# ---------------------------------------------------------------- status per species x language
home_long = pd.DataFrame([(L, c) for L, H in homes.items() for c in H], columns=["Language", "C_Code"])
st = status.merge(home_long, on="C_Code")
agg = st.groupby(["sid", "Language"]).agg(
    any_native=("status", lambda x: (x == "native").any()),
    any_intro=("status", lambda x: (x == "introduced").any()),
    endemic=("endemic", "max"),
    comm_local=("comm_local", "max"),
    status_refs=("CountryRefNo", lambda x: set(pd.to_numeric(x, errors="coerce").dropna().astype(int))),
).reset_index()
agg["status"] = np.where(agg.any_native, "native", np.where(agg.any_intro, "introduced", None))
agg = agg.dropna(subset=["status"])

# introduction year (earliest recorded introduction into any homeland country) and harm
intr = pd.concat([
    q(f"""select SpecCode, trim(C_Code_To) C_Code, try_cast(Year as int) yr,
                 lower(coalesce(EcolEffType,'')) eff, Invasive from '{DATA}/{db}/intrcase.parquet'""")
    .assign(sid=lambda d, db=db: db.upper() + ":" + d.SpecCode.astype(str))
    for db in ("fb", "slb")])
intr = intr.merge(home_long, on="C_Code")
intr["harm"] = ((intr.eff == "adverse") | (pd.to_numeric(intr.Invasive, errors="coerce") == -1)).astype(int)
intr_agg = intr.groupby(["sid", "Language"]).agg(intro_year=("yr", "min"), harm=("harm", "max")).reset_index()
gisd = q(f"""select Speccode SpecCode from '{DATA}/fb/alieninvasive.parquet'
             where NameofDatabase in ('GISD','CABI','NOBANIS','DAISIE','ISC')""")
gisd_sids = set("FB:" + gisd.SpecCode.astype(str))

# ---------------------------------------------------------------- outcomes
nl = names[names.Language.isin(focal)]
Y = nl.groupby(["sid", "Language"]).agg(
    n_names=("ComName", "nunique"),
    name_refs=("ComNamesRefNo", lambda x: set(pd.to_numeric(x, errors="coerce").dropna().astype(int))),
    name_ctrys=("C_Code", lambda x: set(x)),
).reset_index()

# ---------------------------------------------------------------- loanword scoring (H8)
eng = names_all[names_all.Language == "English"].groupby("sid")["ComName"].apply(list)


def norm(s):
    return re.sub(r"[^a-z ]", " ", unidecode(str(s)).lower()).split()


def loan_score(row):
    src = norm(row.binomial) + [t for n in eng.get(row.sid, []) for t in norm(n)]
    src = [t for t in src if len(t) >= 4]
    toks = [t for t in norm(row.translit if isinstance(row.translit, str) and row.translit.strip() else row.ComName)
            if len(t) >= 4]
    if not toks or not src:
        return 0.0
    return max(fuzz.ratio(a, b) for a in toks for b in src) / 100


nl = nl.merge(species[["sid", "binomial"]], on="sid", how="left")
nl["translit"] = nl["Transliteration"]
nl = nl[nl.Language != "English"].copy()
nl["loan_score"] = [loan_score(r) for r in nl.itertuples()]
nl["loanword"] = (nl.loan_score >= 0.75).astype(int)
nl[["sid", "Language", "C_Code", "ComName", "Transliteration", "binomial", "loan_score", "loanword"]] \
    .to_parquet(f"{OUT}/fish_names.parquet")
loan = nl.groupby(["sid", "Language"]).agg(loan_any=("loanword", "max"), loan_all=("loanword", "min")).reset_index()

# ---------------------------------------------------------------- assemble
def finish(df):
    df = df.merge(Y, on=["sid", "Language"], how="left")
    df["y"] = df["n_names"].notna().astype(int)
    df["n_names"] = df["n_names"].fillna(0).astype(int)
    hl = {L: H for L, H in homes.items()}
    df["y_home"] = [int(isinstance(c, set) and bool(c & hl[L])) for c, L in zip(df.name_ctrys, df.Language)]
    # circularity-robust outcome: drop names whose only references are the status references
    df["y_indep"] = [int(isinstance(nr, set) and bool(nr - (sr if isinstance(sr, set) else set())))
                     for nr, sr in zip(df.name_refs, df.status_refs)]
    df = df.merge(species, on="sid", how="left").merge(langs[["Language", "type"]], on="Language")
    df = df.merge(intr_agg, on=["sid", "Language"], how="left").merge(loan, on=["sid", "Language"], how="left")
    df["gisd"] = df.sid.isin(gisd_sids).astype(int)
    return df.drop(columns=["name_refs", "name_ctrys", "status_refs", "any_native", "any_intro"],
                   errors="ignore")


present = finish(agg.copy())
present.to_parquet(f"{OUT}/fish_present.parquet")

# H2 risk set: every species named in >=1 focal language, crossed with all focal languages
named_sids = Y.sid.unique()
grid = pd.MultiIndex.from_product([named_sids, focal], names=["sid", "Language"]).to_frame(index=False)
allrows = grid.merge(agg, on=["sid", "Language"], how="left")
allrows["status"] = allrows["status"].fillna("absent")
allrows = finish(allrows)
allrows.to_parquet(f"{OUT}/fish_all.parquet")

# language-level summary
lsum = present.groupby("Language").agg(n_present=("sid", "size"),
                                       n_native=("status", lambda x: (x == "native").sum()),
                                       n_intro=("status", lambda x: (x == "introduced").sum()))
absent_named = allrows[(allrows.status == "absent") & (allrows.y == 1)].groupby("Language").size()
langs = langs.merge(lsum, on="Language", how="left")
langs["share_named_absent"] = langs.Language.map(absent_named).fillna(0) / langs.n_named_species
langs.to_csv(f"{OUT}/fish_languages.csv", index=False)

print("focal languages:", len(focal))
print("present rows:", len(present), present.status.value_counts().to_dict())
print("all rows:", len(allrows), allrows.status.value_counts().to_dict())
print(present.groupby("status").y.mean())
print(allrows.groupby("status").y.mean())
