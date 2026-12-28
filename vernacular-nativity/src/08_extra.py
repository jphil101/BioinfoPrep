"""Exploratory checks (not pre-registered as confirmatory) and figure data.

E1  H3 within species: residence time among introduced rows with species FE.
E2  Current (post-colonial) homelands: H1 re-estimated on the panel built with HOMELAND=current.
E3  Example species for the figure: naming rate where native vs where introduced.
E4  H2 restricted to species that are native somewhere and introduced elsewhere.
"""
import os
import warnings

import numpy as np
import pandas as pd
import pyfixest as pf

warnings.filterwarnings("ignore")
OUT = os.environ.get("OUT_DIR", "results")
OUT_CUR = os.environ.get("OUT_CURRENT", OUT + "_current")
RES = os.environ.get("RES_DIR", "results")
rows = []


def rec(name, m, term, scale="risk difference"):
    t = m.tidy().loc[term]
    est, lo, hi = t["Estimate"], t["2.5%"], t["97.5%"]
    if scale == "odds ratio":
        est, lo, hi = np.exp(est), np.exp(lo), np.exp(hi)
    rows.append(dict(check=name, term=term, estimate=est, ci_low=lo, ci_high=hi, p=t["Pr(>|t|)"],
                     n=int(m._N), scale=scale))
    print(rows[-1], flush=True)


P = pd.read_parquet(f"{OUT}/fish_present.parquet")
P["nat"] = (P.status == "native").astype(int)

# E1
I = P[(P.status == "introduced") & P.intro_year.between(1500, 2025)].copy()
I["log_years"] = np.log10((2025 - I.intro_year).clip(lower=1))
rec("E1 residence time, introduced rows, species + language FE (LPM)",
    pf.feols("y ~ log_years | sid + Language", I, vcov={"CRV1": "Language"}), "log_years")

# E2
if os.path.exists(f"{OUT_CUR}/fish_present.parquet"):
    C = pd.read_parquet(f"{OUT_CUR}/fish_present.parquet")
    C["nat"] = (C.status == "native").astype(int)
    rec("E2 H1 with current homelands (colonial ranges included)",
        pf.feols("y ~ nat | sid + Language", C, vcov={"CRV1": "Language"}), "nat")
    C["colonial"] = (C.type == "colonial").astype(int)
    C["nat_x_colonial"] = C.nat * C.colonial
    rec("E2 H7 with current homelands",
        pf.feols("y ~ nat + nat_x_colonial | sid + Language", C, vcov={"CRV1": "Language"}),
        "nat_x_colonial")

# E3
S = P[P.groupby("sid").nat.transform("nunique") > 1]
ex = (S.groupby(["sid", "binomial", "nat"]).y.agg(["mean", "size"]).unstack("nat"))
ex.columns = [f"{a}_{'native' if b else 'introduced'}" for a, b in ex.columns]
ex = ex.dropna()
ex = ex[(ex.size_native >= 5) & (ex.size_introduced >= 5)]
ex["n"] = ex.size_native + ex.size_introduced
ex.sort_values("n", ascending=False).reset_index().to_csv(f"{RES}/fish_example_species.csv", index=False)

# E4
A = pd.read_parquet(f"{OUT}/fish_all.parquet", columns=["sid", "Language", "status", "y"])
vary = set(S.sid)
A = A[A.sid.isin(vary)]
A["nat"] = (A.status == "native").astype(int)
A["intro"] = (A.status == "introduced").astype(int)
m = pf.feols("y ~ nat + intro | sid + Language", A, vcov={"CRV1": "Language"})
rec("E4 all rows, status-varying species only: native vs absent", m, "nat")
rec("E4 all rows, status-varying species only: introduced vs absent", m, "intro")

pd.DataFrame(rows).to_csv(f"{RES}/exploratory_checks.csv", index=False)
