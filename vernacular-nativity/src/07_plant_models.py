"""Study 2 models (WCVP plants x Wikidata labels): H1, H2, H7, H8 + robustness;
exports data for the plant GLMM (H10) and the exact conditional logit."""
import os
import sys
import warnings

import numpy as np
import pandas as pd
import pyfixest as pf
import statsmodels.formula.api as smf

sys.path.insert(0, os.path.dirname(__file__))
from stats_utils import cluster_bootstrap, permutation_within  # noqa: E402

warnings.filterwarnings("ignore")
OUT = os.environ.get("OUT_DIR", "results")
RES = os.environ.get("RES_DIR", "results")
N_PERM = int(os.environ.get("N_PERM", 2000))
N_BOOT = int(os.environ.get("N_BOOT", 500))
MIN_SPECIES = int(os.environ.get("MIN_SPECIES", 50))
SEED = 20261228

langs = pd.read_csv(f"{OUT}/plant_languages.csv")
focal = set(langs.loc[langs.n_named_species >= MIN_SPECIES, "Language"])
langs["focal"] = langs.Language.isin(focal)
langs.to_csv(f"{RES}/plant_languages.csv", index=False)
print("focal plant languages:", len(focal))

P = pd.read_parquet(f"{OUT}/plant_present.parquet")
P = P[P.Language.isin(focal)].copy()
P["nat"] = (P.status == "native").astype(int)
P["intro"] = 1 - P.nat
results = []


def add(hyp, model, term, est, se=None, lo=None, hi=None, p=None, n=None, scale="", note=""):
    if se is not None and lo is None:
        lo, hi = est - 1.96 * se, est + 1.96 * se
    results.append(dict(hypothesis=hyp, model=model, term=term, estimate=est, se=se, ci_low=lo,
                        ci_high=hi, p=p, n=n, scale=scale, note=note))
    print(f"[{hyp}] {model} {term}: {est:.4f} [{lo}, {hi}] p={p} n={n} {note}", flush=True)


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


P.groupby("status").y.agg(rows="size", named="sum", rate="mean").reset_index() \
    .to_csv(f"{RES}/plant_descriptives_present.csv", index=False)
print(P.groupby("status").y.agg(["size", "sum", "mean"]))

# ------------------------------------------------------------------ H1
feols("y ~ nat | sid + Language", P, "nat", "H1", "two-way FE LPM (all present rows)")
feols("y ~ nat | sid + Language", P, "nat", "H1", "two-way FE LPM, two-way clustered SE",
      vcov={"CRV1": "sid+Language"})
vary = P.groupby("sid").nat.transform("nunique") > 1
S = P[vary].copy()
print("status-varying species:", S.sid.nunique(), "rows:", len(S))
S[["sid", "Language", "y", "nat"]].to_parquet(f"{OUT}/plant_clogit_H1.parquet")
obs, null, pperm = permutation_within(S, "y", "nat", "sid", "Language", n_perm=N_PERM)
add("H1", f"within-species permutation ({N_PERM} perms), FE LPM on status-varying species", "nat",
    obs, None, float(np.quantile(null, .025)), float(np.quantile(null, .975)), pperm, len(S),
    "risk difference", "CI = permutation null 95% range")
boot = cluster_bootstrap(S, "y", ["nat"], ["sid", "Language"], "Language", n_boot=N_BOOT)
add("H1", f"language-cluster bootstrap ({N_BOOT}), FE LPM on status-varying species", "nat", obs,
    float(boot[:, 0].std()), float(np.quantile(boot[:, 0], .025)), float(np.quantile(boot[:, 0], .975)),
    None, len(S), "risk difference")
pd.DataFrame({"null": null}).to_csv(f"{RES}/plant_H1_permutation_null.csv", index=False)
loo = []
for L in sorted(S.Language.unique()):
    m = pf.feols("y ~ nat | sid + Language", data=S[S.Language != L], vcov="iid")
    loo.append((L, m.coef()["nat"]))
loo = pd.DataFrame(loo, columns=["dropped_language", "estimate"])
loo.to_csv(f"{RES}/plant_H1_leave_one_language_out.csv", index=False)
add("H1", "leave-one-language-out range (FE LPM, status-varying species)", "nat",
    float(loo.estimate.median()), None, float(loo.estimate.min()), float(loo.estimate.max()), None,
    len(loo), "risk difference", "CI = min/max across drops")

encyclopedic = set(langs.loc[langs.focal & (langs.share_named_absent > 0.5), "Language"])
big = set(langs.loc[langs.n_named_species >= 200, "Language"])
single = set(langs.loc[~langs.homeland_l3.str.contains(";"), "Language"])
rob = {
    "R3 languages with >=200 named species": P[P.Language.isin(big)],
    "R4 excluding encyclopedic-label languages (>50% of named spp absent from homeland)":
        P[~P.Language.isin(encyclopedic)],
    "R8 single-unit homelands only": P[P.Language.isin(single)],
    "R9 indigenous + regional languages only": P[P.language_type.isin(["indigenous", "regional"])],
    "R10 trees and shrubs only": P[P.lifeform.isin(["tree", "shrub"])],
    "R11 herbs only": P[P.lifeform == "herb"],
}
for k, d in rob.items():
    if (d.groupby("sid").nat.nunique() > 1).sum() < 10:
        continue
    feols("y ~ nat | sid + Language", d, "nat", "H1-robust", k)

# ------------------------------------------------------------------ H2
A = pd.read_parquet(f"{OUT}/plant_all.parquet")
A = A[A.Language.isin(focal)]
A["nat"] = (A.status == "native").astype(np.int8)
A["intro"] = (A.status == "introduced").astype(np.int8)
feols("y ~ intro + nat | sid + Language", A, "intro", "H2", "two-way FE LPM, all rows (ref = absent)")
feols("y ~ intro + nat | sid + Language", A, "nat", "H2-aux", "two-way FE LPM, all rows (ref = absent)")
Ai = A[A.groupby("sid").intro.transform("max") == 1]
fe_logit("y ~ intro + nat | sid + Language", Ai, "intro", "H2",
         "FE logit, species ever introduced (T = all languages, ref = absent)")
del A, Ai

# ------------------------------------------------------------------ H7
P["colonial"] = (P.language_type == "colonial").astype(int)
P["nat_x_colonial"] = P.nat * P.colonial
P["nat_x_indig"] = P.nat * (P.language_type == "indigenous").astype(int)
m = feols("y ~ nat + nat_x_colonial | sid + Language", P, "nat_x_colonial", "H7",
          "two-way FE LPM: native x colonial-language")
t = m.tidy().loc["nat"]
add("H7-aux", "two-way FE LPM: native effect in non-colonial languages", "nat", t["Estimate"],
    t["Std. Error"], t["2.5%"], t["97.5%"], t["Pr(>|t|)"], int(m._N), "risk difference")

# ------------------------------------------------------------------ H8 loanwords
N = P[(P.y == 1) & (P.Language != "en") & P.loan_any.notna()].copy()
fe_logit("loan_any ~ intro | Language", N, "intro", "H8",
         "logit, named rows: P(label is a loanword/transliteration) introduced vs native, language FE")
feols("loan_any ~ intro | sid + Language", N, "intro", "H8", "two-way FE LPM (within species)")
N.groupby("status").loan_any.agg(["mean", "size"]).reset_index() \
    .to_csv(f"{RES}/plant_H8_loanword_rates.csv", index=False)

# ------------------------------------------------------------------ per-language raw differences
het = []
for L, d in P.groupby("Language"):
    if d.intro.sum() < 10 or d.nat.sum() < 10:
        continue
    m = smf.ols("y ~ nat", data=d).fit(cov_type="HC1")
    het.append(dict(Language=L, n_native=int(d.nat.sum()), n_intro=int(d.intro.sum()),
                    rate_native=d[d.nat == 1].y.mean(), rate_intro=d[d.intro == 1].y.mean(),
                    diff=m.params["nat"], se=m.bse["nat"]))
pd.DataFrame(het).merge(langs[["Language", "language", "language_type"]], on="Language") \
    .to_csv(f"{RES}/plant_per_language_raw_difference.csv", index=False)

# ------------------------------------------------------------------ GLMM export (30% species sample)
rng = np.random.default_rng(SEED)
sids = P.sid.unique()
keep = set(rng.choice(sids, size=int(0.3 * len(sids)), replace=False))
G = P[P.sid.isin(keep)][["sid", "Language", "y", "nat", "lifeform", "family", "n_native_l3"]]
G.to_csv(f"{OUT}/plant_present_glmm.csv", index=False)
print("GLMM sample rows:", len(G), "species:", G.sid.nunique())

pd.DataFrame(results).to_csv(f"{RES}/plant_results_raw.csv", index=False)
print("done")
