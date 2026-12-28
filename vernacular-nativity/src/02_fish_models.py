"""Study 1 models: H1-H9 and robustness checks on the FishBase/SeaLifeBase panel."""
import json
import os
import sys
import warnings

import numpy as np
import pandas as pd
import pyfixest as pf
import statsmodels.formula.api as smf
from statsmodels.stats.multitest import multipletests

sys.path.insert(0, os.path.dirname(__file__))
from stats_utils import cluster_bootstrap, permutation_within  # noqa: E402

warnings.filterwarnings("ignore")
OUT = os.environ.get("OUT_DIR", "results")
RES = os.environ.get("RES_DIR", "results")
N_PERM = int(os.environ.get("N_PERM", 2000))
N_BOOT = int(os.environ.get("N_BOOT", 500))
os.makedirs(RES, exist_ok=True)

P = pd.read_parquet(f"{OUT}/fish_present.parquet")
P["nat"] = (P.status == "native").astype(int)
P["intro"] = 1 - P["nat"]
langs = pd.read_csv(f"{OUT}/fish_languages.csv")
results = []


def add(hyp, model, term, est, se=None, lo=None, hi=None, p=None, n=None, scale="", note=""):
    if se is not None and lo is None:
        lo, hi = est - 1.96 * se, est + 1.96 * se
    results.append(dict(hypothesis=hyp, model=model, term=term, estimate=est, se=se, ci_low=lo,
                        ci_high=hi, p=p, n=n, scale=scale, note=note))
    print(f"[{hyp}] {model} {term}: {est:.4f} [{lo if lo is None else round(lo,4)}, "
          f"{hi if hi is None else round(hi,4)}] p={p} n={n} {note}", flush=True)


def feols(fml, data, term, hyp, model, vcov=None, note=""):
    m = pf.feols(fml, data=data, vcov=vcov or {"CRV1": "Language"})
    t = m.tidy().loc[term]
    add(hyp, model, term, t["Estimate"], t["Std. Error"], t["2.5%"], t["97.5%"], t["Pr(>|t|)"],
        int(m._N), "risk difference", note)
    return m


def fe_logit(fml, data, term, hyp, model, note=""):
    m = pf.feglm(fml, data=data, family="logit", vcov={"CRV1": "Language"})
    t = m.tidy().loc[term]
    add(hyp, model, term, np.exp(t["Estimate"]), None, np.exp(t["2.5%"]), np.exp(t["97.5%"]),
        t["Pr(>|t|)"], int(m._N), "odds ratio", note)
    return m


# ------------------------------------------------------------------ descriptives
desc = (P.groupby(["status"]).agg(rows=("y", "size"), named=("y", "sum"), rate=("y", "mean"))
        .reset_index())
desc.to_csv(f"{RES}/fish_descriptives_present.csv", index=False)
print(desc)

# ------------------------------------------------------------------ H1 primary
vary = P.groupby("sid").nat.transform("nunique") > 1
S = P[vary].copy()                       # species native in one homeland, introduced in another
print("status-varying species:", S.sid.nunique(), "rows:", len(S))

feols("y ~ nat | sid + Language", P, "nat", "H1", "two-way FE LPM (all present rows)")
feols("y ~ nat | sid + Language", P, "nat", "H1", "two-way FE LPM, two-way clustered SE",
      vcov={"CRV1": "sid+Language"})
S[["sid", "Language", "y", "nat"]].to_csv(f"{OUT}/fish_clogit_H1.csv", index=False)  # -> 05_clogit.R
obs, null, pperm = permutation_within(S, "y", "nat", "sid", "Language", n_perm=N_PERM)
add("H1", f"within-species permutation ({N_PERM} perms), FE LPM on status-varying species", "nat",
    obs, None, float(np.quantile(null, .025)), float(np.quantile(null, .975)), pperm, len(S),
    "risk difference", "CI = permutation null 95% range")
boot = cluster_bootstrap(S, "y", ["nat"], ["sid", "Language"], "Language", n_boot=N_BOOT)
add("H1", f"language-cluster bootstrap ({N_BOOT}), FE LPM on status-varying species", "nat",
    obs, float(boot[:, 0].std()), float(np.quantile(boot[:, 0], .025)),
    float(np.quantile(boot[:, 0], .975)), None, len(S), "risk difference")
pd.DataFrame({"null": null}).to_csv(f"{RES}/fish_H1_permutation_null.csv", index=False)

# leave-one-language-out
loo = []
for L in S.Language.unique():
    d = S[S.Language != L]
    if d.groupby("sid").nat.nunique().max() < 2:
        continue
    m = pf.feols("y ~ nat | sid + Language", data=d, vcov="iid")
    loo.append((L, m.coef()["nat"]))
loo = pd.DataFrame(loo, columns=["dropped_language", "estimate"])
loo.to_csv(f"{RES}/fish_H1_leave_one_language_out.csv", index=False)
add("H1", "leave-one-language-out range (FE LPM, status-varying species)", "nat",
    float(loo.estimate.median()), None, float(loo.estimate.min()), float(loo.estimate.max()), None,
    len(loo), "risk difference", "CI = min/max across drops")

# ------------------------------------------------------------------ H1 robustness
coined = set(langs.loc[langs.share_named_absent > 0.5, "Language"])
big = set(langs.loc[langs.n_named_species >= 200, "Language"])
rob = {
    "R1 circularity: names with a reference other than the status reference": (P, "y_indep"),
    "R2 name recorded inside the homeland": (P, "y_home"),
    "R3 languages with >=200 named species": (P[P.Language.isin(big)], "y"),
    "R4 excluding coined-list languages (>50% of named spp absent from homeland)":
        (P[~P.Language.isin(coined)], "y"),
    "R5 freshwater species only": (P[P.freshwater == 1], "y"),
    "R6 FishBase only (fishes)": (P[P.db == "FB"], "y"),
    "R7 SeaLifeBase only (other aquatic animals)": (P[P.db == "SLB"], "y"),
}
for k, (d, yv) in rob.items():
    if d[d.groupby("sid").nat.transform("nunique") > 1].empty:
        continue
    feols(f"{yv} ~ nat | sid + Language", d, "nat", "H1-robust", k)
json.dump(sorted(coined), open(f"{RES}/fish_coined_list_languages.json", "w"), indent=1)

# ------------------------------------------------------------------ H2 (exposure: introduced vs absent)
A = pd.read_parquet(f"{OUT}/fish_all.parquet",
                    columns=["sid", "Language", "status", "y", "db"])
A["nat"] = (A.status == "native").astype(int)
A["intro"] = (A.status == "introduced").astype(int)
feols("y ~ intro + nat | sid + Language", A, "intro", "H2", "two-way FE LPM, all rows (ref = absent)")
feols("y ~ intro + nat | sid + Language", A, "nat", "H2-aux", "two-way FE LPM, all rows (ref = absent)")
Ai = A[A.groupby("sid").intro.transform("max") == 1]
Ai[["sid", "Language", "y", "intro", "nat"]].to_csv(f"{OUT}/fish_clogit_H2.csv", index=False)  # -> 05_clogit.R
del A

# ------------------------------------------------------------------ H7 language type moderation
P["colonial"] = (P.type == "colonial").astype(int)
P["creole"] = (P.type == "creole/settler").astype(int)
P["nat_x_colonial"] = P.nat * P.colonial
P["nat_x_creole"] = P.nat * P.creole
m = feols("y ~ nat + nat_x_colonial + nat_x_creole | sid + Language", P, "nat_x_colonial", "H7",
          "two-way FE LPM: native x colonial-language")
t = m.tidy().loc["nat"]
add("H7-aux", "two-way FE LPM: native effect in regional/national languages", "nat", t["Estimate"],
    t["Std. Error"], t["2.5%"], t["97.5%"], t["Pr(>|t|)"], int(m._N), "risk difference")

# ------------------------------------------------------------------ H4b / H5b within-species interactions
P["comm"] = (P.commercial == "commercial").astype(int)
P["dang"] = (P.danger == "dangerous").astype(int)
P["nat_x_comm_local"] = P.nat * P.comm_local
feols("y ~ nat + comm_local + nat_x_comm_local | sid + Language", P, "nat_x_comm_local", "H4b-local",
      "two-way FE LPM: native x commercial-in-homeland")
feols("y ~ nat + comm_local + nat_x_comm_local | sid + Language", P, "comm_local", "H4a-local",
      "two-way FE LPM: commercial-in-homeland main effect")

# ------------------------------------------------------------------ H3 residence time / H6 harm (introduced rows)
I = P[P.status == "introduced"].copy()
I["years_since"] = 2025 - I.intro_year
I["log_years"] = np.log10(I.years_since.clip(lower=1))
Iy = I.dropna(subset=["log_years"])
Iy = Iy[(Iy.intro_year >= 1500) & (Iy.intro_year <= 2025)]
covs = "comm + aquaculture + game + aquarium + freshwater"
Iy["comm"] = (Iy.commercial == "commercial").astype(int)
I["comm"] = (I.commercial == "commercial").astype(int)
fe_logit(f"y ~ log_years + {covs} | Language", Iy, "log_years", "H3",
         "logit, introduced rows, language FE + use covariates", note="per 10-fold more years")
feols(f"y ~ log_years + {covs} | Language", Iy, "log_years", "H3", "LPM, introduced rows, language FE")
Iy["era"] = pd.cut(Iy.intro_year, [1499, 1900, 1950, 1975, 2025], labels=["<1900", "1900-49", "1950-74", "1975+"])
era = Iy.groupby("era", observed=True).y.agg(["mean", "size"]).reset_index()
era.to_csv(f"{RES}/fish_H3_named_by_introduction_era.csv", index=False)
print(era)

I["harm_f"] = I.harm.fillna(0)
fe_logit(f"y ~ harm_f + {covs} | Language", I, "harm_f", "H6",
         "logit, introduced rows: adverse ecological effect or flagged invasive in homeland")
fe_logit(f"y ~ gisd + {covs} | Language", I[I.db == "FB"], "gisd", "H6",
         "logit, introduced rows: species listed in invasive-species databases (GISD/CABI/NOBANIS/ISC)")

# ------------------------------------------------------------------ H8 loanwords (named rows, non-English)
N = P[(P.y == 1) & (P.Language != "English") & P.loan_any.notna()].copy()
N["intro"] = (N.status == "introduced").astype(int)
fe_logit("loan_any ~ intro | Language", N, "intro", "H8",
         "logit, named rows: P(any name is a loanword) introduced vs native, language FE")
feols("loan_any ~ intro | sid + Language", N, "intro", "H8", "two-way FE LPM (within species)")
lw = N.groupby("status").loan_any.agg(["mean", "size"]).reset_index()
lw.to_csv(f"{RES}/fish_H8_loanword_rates.csv", index=False)
print(lw)

# ------------------------------------------------------------------ per-language heterogeneity
het = []
for L, d in P.groupby("Language"):
    if d.intro.sum() < 10 or d.nat.sum() < 10:
        continue
    m = smf.ols("y ~ nat", data=d).fit(cov_type="HC1")
    het.append(dict(Language=L, n_native=int(d.nat.sum()), n_intro=int(d.intro.sum()),
                    rate_native=d[d.nat == 1].y.mean(), rate_intro=d[d.intro == 1].y.mean(),
                    diff=m.params["nat"], se=m.bse["nat"]))
pd.DataFrame(het).merge(langs[["Language", "type"]], on="Language").to_csv(
    f"{RES}/fish_per_language_raw_difference.csv", index=False)

# ------------------------------------------------------------------ export for GLMM (R)
cols = ["sid", "Language", "y", "nat", "commercial", "danger", "aquaculture", "aquarium", "game",
        "freshwater", "deep", "log_length", "Family", "Genus", "db", "type", "endemic"]
P[cols].to_csv(f"{OUT}/fish_present_glmm.csv", index=False)

# ------------------------------------------------------------------ multiplicity
R = pd.DataFrame(results)
R.to_csv(f"{RES}/fish_results_raw.csv", index=False)
print("done")
