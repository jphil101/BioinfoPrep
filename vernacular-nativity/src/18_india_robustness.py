"""Few-cluster robustness for India I1 (added after the addendum; see REPORT_ADDENDUM.md, Deviations):
leave-one-language-out, and cluster-level inference from the per-language within-species
estimates (sign test, Wilcoxon signed-rank, REML random-effects pool).

Writes results/india_I1_leave_one_language_out.csv and appends to results/india_results_raw.csv.
"""
import os
import sys

import numpy as np
import pandas as pd
import pyfixest as pf
from scipy.stats import binomtest, wilcoxon

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stats_utils import exact_clogit, meta  # noqa: E402

OUT = os.environ.get("OUT_DIR", "results")
RES = os.environ.get("RES_DIR", "results")
HERE = os.path.dirname(os.path.abspath(__file__))
cfg = pd.read_csv(os.path.join(HERE, "..", "config", "india_language_states.csv"))
ROLE = cfg.set_index("code").role.to_dict()


rows, loo, clrows = [], [], []
langs = pd.read_csv(f"{RES}/india_languages.csv")
for tx in ["fish", "plant"]:
    d = pd.read_parquet(f"{OUT}/india_{tx}.parquet")
    d["sid"] = d.sid.astype(str)
    d["role"] = d.Language.map(ROLE)
    d = d[d.role.isin(["state", "regional", "link"])]
    d = d[d.Language.map(d.groupby("Language").y.sum()) >= 20].copy()
    d["NS"] = ((d.status_home == "native") & (d.rec == 1)).astype(int)
    for L in sorted(d.Language.unique()):
        m = pf.feols("y ~ NS | sid + Language", data=d[d.Language != L], vcov={"CRV1": "sid+Language"})
        t = m.tidy().loc["NS"]
        loo.append(dict(taxon=tx, dropped=L, estimate=t.Estimate, lo=t["2.5%"], hi=t["97.5%"], p=t["Pr(>|t|)"]))
    # per-language log-odds of NS within species: exact conditional logit (species strata) with
    # language dummies and NS x language terms. On the odds scale a language that names few
    # species overall is not penalised for falling below the species' mean, as it is in the
    # additive LPM interaction (see REPORT_ADDENDUM.md, section C).
    for L in d.Language.unique():
        d[f"NS_{L}"] = d.NS * (d.Language == L)
    cols = [f"NS_{L}" for L in sorted(d.Language.unique())]
    inf = d[d.groupby("sid").y.transform("nunique") > 1]
    inf = inf[inf.groupby("sid").NS.transform("nunique") > 1]
    cl = exact_clogit(inf, "y", cols, "sid", lang_fe="Language")
    cl = cl[cl.term.isin(cols) & np.isfinite(cl.se) & (cl.se < 5)]
    for _, r_ in cl.iterrows():
        clrows.append(dict(taxon=tx, Language=r_.term[3:], log_or=r_.logodds, se=r_.se, p=r_.p))
    clt = pd.DataFrame([r for r in clrows if r["taxon"] == tx])
    rc = meta(clt.log_or, clt.se)
    pos_c = int((clt.log_or > 0).sum())
    btc = binomtest(pos_c, len(clt), 0.5)
    rows += [
        dict(study=f"India {tx}", hypothesis="I1", model="per-language conditional logit (log OR), REML pool",
             term="pooled", estimate=np.exp(rc["mu"]), ci_low=np.exp(rc["mu"] - 1.96 * rc["se"]),
             ci_high=np.exp(rc["mu"] + 1.96 * rc["se"]), p=rc["p"], n=rc["k"], scale="odds ratio",
             note=f"tau={np.sqrt(rc['tau2']):.2f} on log-OR scale, I2={rc['I2']:.2f}; "
                  f"{int(len(inf))} rows in {inf.sid.nunique()} informative species"),
        dict(study=f"India {tx}", hypothesis="I1", model="per-language conditional logit: sign test",
             term="share_positive", estimate=pos_c / len(clt), ci_low=btc.proportion_ci().low,
             ci_high=btc.proportion_ci().high, p=btc.pvalue, n=len(clt), scale="proportion",
             note=f"{pos_c}/{len(clt)} languages with log OR > 0; "
                  f"{int(((clt.log_or > 0) & (clt.p < .05)).sum())} positive and p<.05, "
                  f"{int(((clt.log_or < 0) & (clt.p < .05)).sum())} negative and p<.05"),
    ]
    print(clt.round(3).to_string())
    lt = pd.DataFrame([r for r in loo if r["taxon"] == tx])
    pl = langs[(langs.taxon == tx) & langs.NS_effect.notna()]
    se = (pl.NS_hi - pl.NS_lo) / 3.92
    r = meta(pl.NS_effect, se)
    pos = int((pl.NS_effect > 0).sum())
    bt = binomtest(pos, len(pl), 0.5)
    wx = wilcoxon(pl.NS_effect)
    study = f"India {tx}"
    rows += [
        dict(study=study, hypothesis="I1", model="leave-one-language-out: smallest estimate", term="NS",
             estimate=lt.estimate.min(), ci_low=lt.lo[lt.estimate.idxmin()], ci_high=lt.hi[lt.estimate.idxmin()],
             p=lt.p[lt.estimate.idxmin()], n=len(lt), scale="risk difference",
             note=f"dropping {lt.dropped[lt.estimate.idxmin()]}; range {lt.estimate.min():.3f} to {lt.estimate.max():.3f}; "
                  f"{int((lt.p < .05).sum())}/{len(lt)} drops keep p<.05"),
        dict(study=study, hypothesis="I1", model="cluster-level sign test over per-language within-species estimates",
             term="share_positive", estimate=pos / len(pl), ci_low=bt.proportion_ci().low,
             ci_high=bt.proportion_ci().high, p=bt.pvalue, n=len(pl), scale="proportion",
             note=f"{pos}/{len(pl)} languages positive"),
        dict(study=study, hypothesis="I1", model="cluster-level Wilcoxon signed-rank over per-language estimates",
             term="median", estimate=float(pl.NS_effect.median()), p=float(wx.pvalue), n=len(pl),
             scale="risk difference"),
        dict(study=study, hypothesis="I1", model="REML random-effects pool of per-language estimates", term="pooled",
             estimate=r["mu"], ci_low=r["mu"] - 1.96 * r["se"], ci_high=r["mu"] + 1.96 * r["se"], p=r["p"],
             n=r["k"], scale="risk difference", note=f"tau={np.sqrt(r['tau2']):.3f}, I2={r['I2']:.2f}"),
    ]
    for x in rows[-4:]:
        print(x)
pd.DataFrame(loo).to_csv(f"{RES}/india_I1_leave_one_language_out.csv", index=False)
pd.DataFrame(clrows).to_csv(f"{RES}/india_I1_per_language_clogit.csv", index=False)
raw = pd.read_csv(f"{RES}/india_results_raw.csv")
raw = raw[~(raw.model.str.startswith("leave-one-language-out") | raw.model.str.startswith("cluster-level") |
            raw.model.str.startswith("REML random-effects pool") | raw.model.str.startswith("per-language"))]
pd.concat([raw, pd.DataFrame(rows)], ignore_index=True).to_csv(f"{RES}/india_results_raw.csv", index=False)
