"""Summaries for the addendum: one estimate per India hypothesis (I1-I12) with BH-FDR within
each India study, and for every hypothesis of both pre-registrations the G4 equivalence test
(TOST), the G5 BIC-approximate Bayes factor and the G14 Holm-adjusted p-value.

Writes results/india_hypothesis_summary.csv and results/hypothesis_summary_extended.csv.
"""
import os

import numpy as np
import pandas as pd
from scipy.stats import norm
from statsmodels.stats.multitest import multipletests

RES = os.environ.get("RES_DIR", "results")
OUT = os.environ.get("OUT_DIR", "results")
ir = pd.read_csv(f"{RES}/india_results_raw.csv")
ex = pd.read_csv(f"{RES}/extra_tests_raw.csv")


def pick(df, study, hyp, prefix, term, col="hypothesis"):
    r = df[(df.study == study) & (df[col] == hyp) & df.model.str.startswith(prefix) & (df.term == term)]
    if r.empty:
        return None
    r = r.iloc[0]
    return r.estimate, r.ci_low, r.ci_high, r.p, r.n, r.scale


LPM2 = "two-way FE LPM, SE two-way clustered"
spec = []
for tx in ["fish", "plant"]:
    st = f"India {tx}"
    spec += [
        (st, "I1", "Native to the state > not native to the state", +1, pick(ir, st, "I1", LPM2, "NS")),
        (st, "I2", "Native to the state > introduced in the state", +1, pick(ir, st, "I2", "two-way FE LPM", "NS")),
        (st, "I3", "Native and recorded in the state > native elsewhere in India", +1,
         pick(ir, st, "I3", "two-way FE LPM", "NS")),
        (st, "I4", "Introduced and recorded in the state > introduced elsewhere in India", +1,
         pick(ir, st, "I4", "two-way FE LPM", "IS")),
        (st, "I5a", "More records in the state -> more often named (per log record)", +1,
         pick(ir, st, "I5a", "FE LPM within NS", "lrec")),
        (st, "I5b", "Farther from the nearest record -> less often named (per log km)", -1,
         pick(ir, st, "I5b", "FE LPM within NE", "ldist")),
        (st, "I6", "Placebo homeland: effect declines with distance to the placebo state", -1,
         pick(ir, st, "I6", "placebo homelands", "log_distance")),
        (st, "I9", "Introduced species' names carry foreignness markers more often", +1,
         pick(ir, st, "I9", "LPM among named rows", "intro")),
        (st, "I12", "Global within-species native effect > 0 for Indian languages", +1,
         pick(ex, st, "I12", "REML", "pooled", col="test")),
    ]
    if tx == "fish":
        spec += [(st, "I7", "Local-occurrence effect differs for commercial fishes (pred. smaller)", -1,
                  pick(ir, st, "I7", "NS x commercial", "NS_comm")),
                 (st, "I8", "Local-occurrence effect differs for dangerous fishes (two-sided)", 0,
                  pick(ir, st, "I8", "NS x dangerous", "NS_dang"))]
    else:
        spec += [(st, "I10", "American-origin introductions less often named", -1,
                  pick(ir, st, "I10", "LPM among species introduced", "american_only")),
                 (st, "I11", "Introduced species' labels more often transliterated binomials", +1,
                  pick(ir, st, "I11", "logit among labelled rows", "intro"))]

rows = []
for study, hid, desc, sign, t in spec:
    if t is None:
        rows.append(dict(study=study, hypothesis=hid, prediction=desc, predicted_sign=sign,
                         verdict="not estimable (no species with both classes)"))
        continue
    est, lo, hi, p, n, scale = t
    scale = {"I5a": "risk difference per log(1 + records)", "I5b": "risk difference per log km"}.get(hid, scale)
    rows.append(dict(study=study, hypothesis=hid, prediction=desc, estimate=est, ci_low=lo, ci_high=hi,
                     scale=scale, p=p, n=n, predicted_sign=sign))
India = pd.DataFrame(rows)
India["p_adj"] = India.p
for study in India.study.unique():
    sec = (India.study == study) & (India.hypothesis != "I1") & India.p.notna()
    India.loc[sec, "p_adj"] = multipletests(India.loc[sec, "p"].clip(lower=1e-300), method="fdr_bh")[1]


def verdict(r):
    if pd.isna(r.get("p")):
        return r.get("verdict", "not estimable")
    if r.p_adj >= 0.05:
        return "H0 not rejected"
    null = 1.0 if r.scale == "odds ratio" else 0.0
    s = np.sign(r.estimate - null)
    if r.predicted_sign == 0:
        return "H0 rejected (two-sided)"
    return "H0 rejected: supports H1" if s == r.predicted_sign else "H0 rejected, opposite to prediction"


India["verdict"] = India.apply(verdict, axis=1)

# ------------------------------------------------------------------ extended table: TOST, BF, Holm
main = pd.read_csv(f"{RES}/hypothesis_summary.csv")
glmm_n = {}
for tx in ["fish", "plant"]:
    f = f"{OUT}/{tx}_present_glmm.csv"
    if os.path.exists(f):
        glmm_n[tx] = sum(1 for _ in open(f)) - 1
main["n"] = [n if pd.notna(n) else glmm_n.get(s, np.nan) for n, s in zip(main.n, main.study)]
E = pd.concat([main, India[main.columns.intersection(India.columns)]], ignore_index=True)


def se_t(r):
    if r.scale == "odds ratio":
        return np.log(r.estimate), (np.log(r.ci_high) - np.log(r.ci_low)) / (2 * 1.96), np.log(1.25)
    if r.scale == "risk difference":
        return r.estimate, (r.ci_high - r.ci_low) / (2 * 1.96), 0.02
    return r.estimate, (r.ci_high - r.ci_low) / (2 * 1.96), np.nan


out = []
for _, r in E.iterrows():
    if pd.isna(r.get("estimate")) or pd.isna(r.get("ci_low")):
        out.append(dict(z=np.nan, log10_BF10=np.nan, p_TOST=np.nan, SESOI=np.nan))
        continue
    t, se, d = se_t(r)
    z = t / se
    n = r.n if pd.notna(r.n) and r.n > 0 else np.nan
    lbf = (z ** 2 - np.log(n)) / 2 / np.log(10) if pd.notna(n) else np.nan
    # G4: TOST only for secondary hypotheses whose H0 was not rejected; no margin was
    # pre-registered for slopes (per log unit), so those get none.
    secondary = r.hypothesis not in ("H1", "I1")
    pt = (max(norm.sf((t + d) / se), norm.cdf((t - d) / se))
          if pd.notna(d) and secondary and r.verdict == "H0 not rejected" else np.nan)
    out.append(dict(z=z, log10_BF10=lbf, p_TOST=pt,
                    SESOI=("" if pd.isna(pt) else "OR 0.80-1.25" if r.scale == "odds ratio" else "+/-2 points")))
E = pd.concat([E.reset_index(drop=True), pd.DataFrame(out)], axis=1)
E["p_holm"] = E.p
for study in E.study.unique():
    m = (E.study == study) & E.p.notna()
    E.loc[m, "p_holm"] = multipletests(E.loc[m, "p"].clip(lower=1e-300), method="holm")[1]
E["BF_reading"] = pd.cut(E.log10_BF10, [-np.inf, -1, -0.5, 0.5, 1, np.inf],
                         labels=["strong for H0", "moderate for H0", "inconclusive", "moderate for H1",
                                 "strong for H1"]).astype(str)
E["equivalence"] = np.where(E.p_TOST < 0.05, "equivalent to no effect (TOST p<.05)",
                            np.where(E.p_TOST.notna(), "not shown equivalent", "not tested"))
E["verdict_holm"] = [("H0 not rejected" if ph >= 0.05 else v) if pd.notna(ph) else v
                     for ph, v in zip(E.p_holm, E.verdict)]
India.to_csv(f"{RES}/india_hypothesis_summary.csv", index=False)
E.to_csv(f"{RES}/hypothesis_summary_extended.csv", index=False)
pd.set_option("display.width", 260)
pd.set_option("display.max_colwidth", 60)
print(India[["study", "hypothesis", "prediction", "estimate", "ci_low", "ci_high", "scale", "p_adj", "verdict"]]
      .round(4).to_string())
print(E[["study", "hypothesis", "estimate", "p_adj", "p_holm", "log10_BF10", "BF_reading", "p_TOST",
         "equivalence", "verdict_holm"]].round(4).to_string())
