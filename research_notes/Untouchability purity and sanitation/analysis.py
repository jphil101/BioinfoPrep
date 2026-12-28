"""Pre-registered analysis (see analysis_plan.md). Run: python3 -I analysis.py  (after build_dataset.py)
Writes results.md and fig_*.png in this folder."""
import itertools
import math
import os
import warnings

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pingouin as pg
import statsmodels.api as sm
from scipy import stats

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
RNG = np.random.default_rng(20261228)
W_ALL = pd.read_csv(os.path.join(HERE, "contiguity_matrix.csv"), index_col=0)
D = pd.read_csv(os.path.join(HERE, "india_regional_dataset_wide.csv"), index_col=0)
LONG = pd.read_csv(os.path.join(HERE, "india_regional_dataset.csv"))
SESOI = 0.30
ALPHA = 0.05
NPERM = 100_000
NBOOT = 10_000
out = []


def P(*a):
    out.append(" ".join(str(x) for x in a))


def rank(a):
    return stats.rankdata(a, axis=-1)


def spearman(x, y):
    return stats.spearmanr(x, y).correlation


def fisher_ci(r, n, level=0.95):
    se = math.sqrt(1.06 / (n - 3))
    z = math.atanh(max(min(r, 0.999999), -0.999999))
    q = stats.norm.ppf(0.5 + level / 2)
    return math.tanh(z - q * se), math.tanh(z + q * se)


def tost(r, n, bound=SESOI):
    se = math.sqrt(1.06 / (n - 3))
    z = math.atanh(max(min(r, 0.999999), -0.999999))
    p_low = 1 - stats.norm.cdf((z - math.atanh(-bound)) / se)
    p_up = stats.norm.cdf((z - math.atanh(bound)) / se)
    return max(p_low, p_up)


def mdr(n, alpha=ALPHA, power=0.80):
    """minimum detectable rho, one-sided, Fisher z with Spearman correction"""
    return math.tanh((stats.norm.ppf(1 - alpha) + stats.norm.ppf(power)) * math.sqrt(1.06 / (n - 3)))


def bf(r, n):
    try:
        b2 = float(pg.bayesfactor_pearson(r, n, alternative="two-sided"))
        b1 = float(pg.bayesfactor_pearson(r, n, alternative="greater"))
    except Exception:
        b2 = b1 = np.nan
    return b2, b1


def perm_state(x, y, nperm=NPERM, strata=None):
    """one-sided permutation p for Spearman (permute y across states, optionally within strata)"""
    x, y = np.asarray(x, float), np.asarray(y, float)
    rx = rank(x)
    obs = np.corrcoef(rx, rank(y))[0, 1]
    n = len(y)
    if strata is None and math.factorial(n) <= 40320:
        perms = np.array(list(itertools.permutations(range(n))))
        exact = True
    else:
        exact = False
        if strata is None:
            perms = np.array([RNG.permutation(n) for _ in range(nperm)])
        else:
            strata = np.asarray(strata)
            perms = np.tile(np.arange(n), (nperm, 1))
            for s in np.unique(strata):
                idx = np.where(strata == s)[0]
                if len(idx) > 1:
                    perms[:, idx] = idx[np.argsort(RNG.random((nperm, len(idx))), axis=1)]
    ry = rank(y)[perms]
    rxc = rx - rx.mean()
    ryc = ry - ry.mean(axis=1, keepdims=True)
    rr = (ryc @ rxc) / (np.sqrt((ryc ** 2).sum(1)) * np.sqrt((rxc ** 2).sum()))
    if exact:
        p = np.mean(rr >= obs - 1e-12)
    else:
        p = (np.sum(rr >= obs - 1e-12) + 1) / (len(rr) + 1)
    return obs, p, exact


def perm_block(units, xval, y, nmax=362_880, nrand=50_000, partial_z=None):
    """Exposure varies by unit (province). Null: permute exposure values across UNITS; states inherit.
    Returns observed (partial) Spearman and one-sided p (exact enumeration when k! <= nmax)."""
    units = np.asarray(units)
    uniq = list(dict.fromkeys(units))
    k = len(uniq)
    uval = np.array([xval[u] for u in uniq], float)
    idx = np.array([uniq.index(u) for u in units])
    y = np.asarray(y, float)

    def stat_mat(X):  # X: (B, n) exposure matrix
        rx = rank(X)
        ry = rank(y)
        if partial_z is not None:
            rz = rank(np.asarray(partial_z, float))
            Z = np.column_stack([np.ones_like(rz), rz])
            H = Z @ np.linalg.pinv(Z)
            ry = ry - H @ ry
            rx = rx - rx @ H.T
        rxc = rx - rx.mean(1, keepdims=True)
        ryc = ry - ry.mean()
        return (rxc @ ryc) / (np.sqrt((rxc ** 2).sum(1)) * np.sqrt((ryc ** 2).sum()))

    obs = stat_mat(uval[idx][None, :])[0]
    if math.factorial(k) <= nmax:
        perms = np.array(list(itertools.permutations(range(k))))
        exact = True
    else:
        perms = np.array([RNG.permutation(k) for _ in range(nrand)])
        exact = False
    res = []
    for chunk in np.array_split(perms, max(1, len(perms) // 20000)):
        X = uval[chunk][:, idx]
        res.append(stat_mat(X))
    rr = np.concatenate(res)
    rr = rr[~np.isnan(rr)]
    p = np.mean(rr >= obs - 1e-12) if exact else (np.sum(rr >= obs - 1e-12) + 1) / (len(rr) + 1)
    return obs, p, exact, k


def boot_bca(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)

    def st(a, b):
        if np.ptp(a) == 0 or np.ptp(b) == 0:
            return 0.0
        return spearman(a, b)
    try:
        r = stats.bootstrap((x, y), st, paired=True, vectorized=False, n_resamples=NBOOT, method="BCa",
                            random_state=RNG)
        lo, hi = r.confidence_interval
        if np.isnan(lo) or np.isnan(hi):
            raise ValueError
        return lo, hi, "BCa"
    except Exception:
        r = stats.bootstrap((x, y), st, paired=True, vectorized=False, n_resamples=NBOOT, method="percentile",
                            random_state=RNG)
        return r.confidence_interval.low, r.confidence_interval.high, "percentile (BCa failed)"


def boot_cluster(units, x, y):
    units = np.asarray(units)
    uniq = np.unique(units)
    vals = []
    for _ in range(NBOOT):
        pick = RNG.choice(uniq, size=len(uniq), replace=True)
        ii = np.concatenate([np.where(units == u)[0] for u in pick])
        xs, ys = np.asarray(x)[ii], np.asarray(y)[ii]
        if np.ptp(xs) == 0 or np.ptp(ys) == 0:
            continue
        vals.append(spearman(xs, ys))
    return np.percentile(vals, 2.5), np.percentile(vals, 97.5), len(vals)


def loo(x, y, names):
    rs = []
    for i in range(len(y)):
        m = np.ones(len(y), bool)
        m[i] = False
        rs.append(spearman(np.asarray(x)[m], np.asarray(y)[m]))
    rs = np.array(rs)
    base = spearman(x, y)
    j = int(np.argmax(np.abs(rs - base)))
    return rs.min(), rs.max(), names[j], rs[j]


def morans_i(vals, names, nperm=9999):
    W = W_ALL.loc[names, names].values.astype(float)
    keep = W.sum(1) > 0
    W, v, nm = W[keep][:, keep], np.asarray(vals, float)[keep], np.asarray(names)[keep]
    W = W / W.sum(1, keepdims=True)
    n = len(v)
    z = v - v.mean()
    I = (n / W.sum()) * (z @ W @ z) / (z @ z)
    sims = np.empty(nperm)
    for b in range(nperm):
        zp = RNG.permutation(z)
        sims[b] = (n / W.sum()) * (zp @ W @ zp) / (zp @ zp)
    p = (np.sum(sims >= I) + 1) / (nperm + 1)
    return I, -1 / (n - 1), p, n, [x for x, k in zip(names, keep) if not k]


summary_rows = []


def report_test(label, family, x, y, names, units=None, unit_vals=None, partial=None, strata=None):
    x, y = np.asarray(x, float), np.asarray(y, float)
    n = len(y)
    P(f"\n### {label}\n")
    P(f"- N states = {n}: {', '.join(names)}")
    rho = spearman(x, y)
    tau = stats.kendalltau(x, y, variant="b")
    if units is not None:
        obs, p, exact, k = perm_block(units, unit_vals, y)
        _, p_naive, _ = perm_state(x, y)
        lo, hi, nb = boot_cluster(units, x, y)
        P(f"- Exposure units (provinces) k = {k}; units: {', '.join(dict.fromkeys(units))}")
        P(f"- Spearman rho = {rho:.3f}; Kendall tau-b = {tau.statistic:.3f}")
        P(f"- One-sided p (province-block permutation, {'exact enumeration of ' + str(math.factorial(k)) if exact else 'random'} ) = {p:.4f}"
          f"; naive state-level permutation p = {p_naive:.4f} (for comparison only; anti-conservative)")
        P(f"- 95% cluster (province) percentile bootstrap CI = [{lo:.3f}, {hi:.3f}] ({nb} valid resamples)")
        neff = k
    else:
        obs, p, exact = perm_state(x, y)
        lo, hi, how = boot_bca(x, y)
        P(f"- Spearman rho = {rho:.3f}; Kendall tau-b = {tau.statistic:.3f} (one-sided p_tau = {stats.kendalltau(x, y, alternative='greater').pvalue:.4f})")
        P(f"- One-sided permutation p = {p:.4f} ({'exact' if exact else str(NPERM) + ' permutations'})")
        P(f"- 95% bootstrap CI ({how}) = [{lo:.3f}, {hi:.3f}]")
        neff = n
    flo, fhi = fisher_ci(rho, n)
    P(f"- Fisher-z 95% CI (n={n}, Spearman var. 1.06/(n-3)) = [{flo:.3f}, {fhi:.3f}]")
    b2, b1 = bf(rho, neff)
    P(f"- Bayes factor (Ly et al. 2016, using n = {neff}{' = effective N (provinces)' if units is not None else ''}): BF10 two-sided = {b2:.3f} (BF01 = {1/b2:.2f}); BF+0 one-sided = {b1:.3f} (BF0+ = {1/b1:.2f})")
    pt = tost(rho, neff)
    P(f"- TOST equivalence vs |rho| < {SESOI} (n = {neff}): p = {pt:.3f} -> {'equivalent (effect < SESOI)' if pt < 0.05 else 'NOT established'}")
    P(f"- Minimum detectable rho (one-sided alpha .05, power .80) at n = {neff}: {mdr(neff):.2f}")
    lmin, lmax, who, rwho = loo(x, y, names)
    P(f"- Leave-one-out rho range [{lmin:.3f}, {lmax:.3f}]; most influential: dropping {who} -> rho = {rwho:.3f}")
    if strata is not None:
        _, ps, _ = perm_state(x, y, strata=strata)
        P(f"- Within-region (zonal council) restricted permutation p = {ps:.4f}")
    summary_rows.append(dict(test=label, family=family, n=n, n_eff=neff, rho=round(rho, 3),
                             tau_b=round(tau.statistic, 3), p_one_sided=p, ci_lo=round(lo, 3), ci_hi=round(hi, 3),
                             BF10=round(b2, 3), BFplus0=round(b1, 3), tost_p=round(pt, 3), mdr=round(mdr(neff), 2)))
    return rho, p


P("# Results — regional untouchability vs historical epidemic exposure\n")
P("Generated by `analysis.py` from `india_regional_dataset_wide.csv`. Seed 20261228. All p-values one-sided (H1: rho > 0) unless stated.")
P(f"Permutations: {NPERM} (state-level, or exact enumeration); bootstrap resamples: {NBOOT}. SESOI |rho| = {SESOI}.")

# ---------------------------------------------------------------- descriptive
P("\n## 0. Data used\n")
cols = ["region_zonal_council", "ihds_untouch_pct", "ihds_untouch_pct_verification", "flu1918_province", "flu_mapping",
        "flu1918", "plague_E2a_unit", "plague_cum", "plague_1912_18", "plague_mapping", "vegetarian_share2014",
        "open_defecation_hh2011", "crude_literacy2011", "hindu_share2011", "sc_share2011",
        "ihds_sc_experienced_untouch_pct_unweighted"]
P(D[cols].to_markdown())
P("\nVerification status of the main outcome: all 15 state IHDS values are SECONDARY (no state value could be read in a "
  "primary table this session) -> the pre-registered 'VERIFIED-only' sensitivity analysis S1 is NOT POSSIBLE for the outcome; "
  "exposures (influenza, plague) are VERIFIED.")

# ---------------------------------------------------------------- H1
P("\n## 1. H1 — pathogen-avoidance hypothesis (exposure family)\n")
flu_map = LONG[LONG.variable == "flu1918_deaths_per_1000"].set_index("unit").value.to_dict()
e2a = LONG[LONG.variable == "plague_cum_1898_1918_per_1000"].set_index("unit").value.to_dict()
e2b = LONG[LONG.variable == "plague_rate_1912_1918_per_1000py"].set_index("unit").value.to_dict()

d1 = D.dropna(subset=["ihds_untouch_pct", "flu1918"])
d1 = d1[d1.flu_mapping.isin(["dominant", "mixed"])]
r_flu, p_flu = report_test("H1-E1: 1918 influenza deaths/1000 vs IHDS untouchability", "H1",
                           d1.flu1918, d1.ihds_untouch_pct, d1.index.tolist(), units=d1.flu1918_province.values,
                           unit_vals=flu_map)
d2 = D.dropna(subset=["ihds_untouch_pct", "plague_cum"])
r_pl, p_pl = report_test("H1-E2: cumulative plague deaths 1898-1918 /1000 vs IHDS untouchability", "H1",
                         d2.plague_cum, d2.ihds_untouch_pct, d2.index.tolist(), units=d2.plague_E2a_unit.values,
                         unit_vals=e2a)
P("\nE3 (cholera) and E4 (leprosy): no province-level series could be obtained and verified in this session -> not tested (NA).")

# Holm / BH within H1
fam = pd.DataFrame([r for r in summary_rows if r["family"] == "H1"])
from statsmodels.stats.multitest import multipletests
fam["p_holm"] = multipletests(fam.p_one_sided, method="holm")[1]
fam["p_bh"] = multipletests(fam.p_one_sided, method="fdr_bh")[1]
P("\n**H1 family multiplicity correction**\n")
P(fam[["test", "rho", "p_one_sided", "p_holm", "p_bh"]].to_markdown(index=False))

# partial / region checks for H1
P("\n**H1 confounding checks (province-block permutation, partial Spearman on ranks)**\n")
for lab, dd, col, um, ucol in [("E1 flu", d1, "flu1918", flu_map, "flu1918_province"),
                               ("E2 plague", d2, "plague_cum", e2a, "plague_E2a_unit")]:
    for z in ["crude_literacy2011", "hindu_share2011"]:
        o, p, ex, k = perm_block(dd[ucol].values, um, dd.ihds_untouch_pct.values, partial_z=dd[z].values)
        P(f"- {lab} | partial on {z}: rho_partial = {o:.3f}, one-sided p = {p:.4f} (k = {k})")
    # region FE: residualise both ranks on region dummies, block permutation not well defined -> report statistic only
    R = pd.get_dummies(dd.region_zonal_council, drop_first=False).values.astype(float)
    H = R @ np.linalg.pinv(R)
    rx = rank(dd[col].values); ry = rank(dd.ihds_untouch_pct.values)
    ex_, ey_ = rx - H @ rx, ry - H @ ry
    rr = np.corrcoef(ex_, ey_)[0, 1] if np.ptp(ex_) > 0 and np.ptp(ey_) > 0 else np.nan
    _, pst, _ = perm_state(dd[col].values, dd.ihds_untouch_pct.values, strata=dd.region_zonal_council.values)
    P(f"- {lab} | within-region (zonal-council FE on ranks) rho = {rr:.3f}; within-region restricted permutation p = {pst:.4f}"
      f" (regions with one state contribute nothing)")

# Sensitivity
P("\n**H1 sensitivity analyses**\n")
dS2 = d1[d1.flu_mapping == "dominant"]
o, p, ex, k = perm_block(dS2.flu1918_province.values, flu_map, dS2.ihds_untouch_pct.values)
P(f"- S2 E1, dominant-mapping states only (N = {len(dS2)}, k = {k}): rho = {o:.3f}, p = {p:.4f}")
dS2b = d2[d2.plague_mapping == "dominant"]
o, p, ex, k = perm_block(dS2b.plague_E2a_unit.values, e2a, dS2b.ihds_untouch_pct.values)
P(f"- S2 E2, dominant-mapping states only (N = {len(dS2b)}, k = {k}): rho = {o:.3f}, p = {p:.4f}")
fm3 = dict(flu_map); fm3["Bombay"] = 54.9
o, p, ex, k = perm_block(d1.flu1918_province.values, fm3, d1.ihds_untouch_pct.values)
P(f"- S3 E1 with Bombay = 54.9 (whole-epidemic figure): rho = {o:.3f}, p = {p:.4f}")
d3 = D.dropna(subset=["ihds_untouch_pct", "plague_1912_18"])
o, p, ex, k = perm_block(d3.plague_E2b_unit.values, e2b, d3.ihds_untouch_pct.values)
P(f"- E2b plague 1912-18 annual rate (1918 boundaries, Bengal and Bihar-Orissa separate; N = {len(d3)}, k = {k}): rho = {o:.3f}, p = {p:.4f}")
P("- S1 VERIFIED-only: not possible (all outcome values SECONDARY).")

# ---------------------------------------------------------------- H2, H3
P("\n## 2. H2 — persistence (historical severity index)\n")
P("NOT TESTED. A historical severity index could be coded from sources read this session for Kerala only (distance "
  "pollution documented, Cochin Census 1901). Coding other states from memory would violate the provenance rule. Deviation recorded.")

P("\n## 3. H3 — orthodoxy\n")
d4 = D.dropna(subset=["ihds_untouch_pct", "vegetarian_share2014"])
r_veg, p_veg = report_test("H3a: vegetarian share (SRS 2014) vs IHDS untouchability", "H3",
                           d4.vegetarian_share2014, d4.ihds_untouch_pct, d4.index.tolist(),
                           strata=d4.region_zonal_council.values)
P("- H3b (cow-slaughter-law strictness): NOT TESTED — legal-status coding could not be sourced this session.")

# ---------------------------------------------------------------- H4
P("\n## 4. H4 — Coffey–Spears mechanism (untouchability -> open defecation)\n")
d5 = D.dropna(subset=["ihds_untouch_pct", "open_defecation_hh2011", "crude_literacy2011"])
r_od, p_od = report_test("H4: IHDS untouchability vs open defecation (Census 2011 households)", "H4",
                         d5.ihds_untouch_pct, d5.open_defecation_hh2011, d5.index.tolist(),
                         strata=d5.region_zonal_council.values)


def partial_perm(x, y, z, nperm=NPERM):
    rx, ry, rz = rank(x), rank(y), rank(z)
    Z = np.column_stack([np.ones_like(rz), rz])
    H = Z @ np.linalg.pinv(Z)
    ex, ey = rx - H @ rx, ry - H @ ry
    obs = np.corrcoef(ex, ey)[0, 1]
    sims = np.array([np.corrcoef(ex, RNG.permutation(ey))[0, 1] for _ in range(nperm)])
    return obs, (np.sum(sims >= obs) + 1) / (nperm + 1)


for z in ["crude_literacy2011", "hindu_share2011"]:
    o, p = partial_perm(d5.ihds_untouch_pct.values, d5.open_defecation_hh2011.values, d5[z].values, nperm=20000)
    P(f"- H4 partial Spearman controlling for {z}: rho = {o:.3f}, one-sided permutation p (residual permutation, 20,000) = {p:.4f}")

P("\n**H4 OLS (HC3 robust SE; t reference with n-k df)**\n")
y = d5.open_defecation_hh2011.values
for spec in [["ihds_untouch_pct"], ["ihds_untouch_pct", "crude_literacy2011"]]:
    X = sm.add_constant(d5[spec].astype(float))
    m = sm.OLS(y, X).fit(cov_type="HC3", use_t=True)
    P(f"- OD ~ {' + '.join(spec)} (n = {int(m.nobs)}, df_resid = {int(m.df_resid)}): R2 = {m.rsquared:.3f}")
    for v in spec:
        P(f"    - b[{v}] = {m.params[v]:.3f} (HC3 SE {m.bse[v]:.3f}; 95% CI {m.conf_int().loc[v, 0]:.3f} to {m.conf_int().loc[v, 1]:.3f}; two-sided p = {m.pvalues[v]:.4f})")
    infl = sm.OLS(y, X).fit().get_influence()
    cd = infl.cooks_distance[0]
    flag = [f"{s} ({c:.2f})" for s, c in zip(d5.index, cd) if c > 4 / len(y)]
    dfb = infl.dfbetas[:, 1]
    flag2 = [f"{s} ({b:.2f})" for s, b in zip(d5.index, dfb) if abs(b) > 2 / math.sqrt(len(y))]
    P(f"    - Cook's D > 4/n: {', '.join(flag) if flag else 'none'}; |DFBETA(untouch)| > 2/sqrt(n): {', '.join(flag2) if flag2 else 'none'}")
    try:
        g = sm.GLM(y / 100, X, family=sm.families.Binomial()).fit(cov_type="HC1")
        P(f"    - fractional logit (HC1): b[ihds_untouch_pct] = {g.params['ihds_untouch_pct']:.4f} (SE {g.bse['ihds_untouch_pct']:.4f}, p = {g.pvalues['ihds_untouch_pct']:.4f})")
    except Exception as e:
        P(f"    - fractional logit failed: {e}")
    resid = m.resid
mI, eI, pI, nI, isl = morans_i(resid, d5.index.tolist())
P(f"- Moran's I of residuals (OD ~ untouch + literacy): I = {mI:.3f} (E[I] = {eI:.3f}), permutation p = {pI:.4f}, n = {nI}; islands dropped: {isl}")

# ---------------------------------------------------------------- global Holm
P("\n## 5. Multiplicity across all confirmatory tests\n")
S = pd.DataFrame(summary_rows)
S["p_holm_all"] = multipletests(S.p_one_sided, method="holm")[1]
S["p_bh_all"] = multipletests(S.p_one_sided, method="fdr_bh")[1]
P(S.to_markdown(index=False))

# ---------------------------------------------------------------- spatial
P("\n## 6. Spatial autocorrelation of the outcome\n")
dY = D.dropna(subset=["ihds_untouch_pct"])
mI, eI, pI, nI, isl = morans_i(dY.ihds_untouch_pct.values, dY.index.tolist())
P(f"- Moran's I (IHDS untouchability, contiguity, row-standardised) = {mI:.3f} (E[I] = {eI:.3f}), one-sided permutation p = {pI:.4f}, n = {nI}; islands dropped: {isl}")
dY2 = D.dropna(subset=["ihds_sc_experienced_untouch_pct_unweighted"])
mI2, eI2, pI2, nI2, isl2 = morans_i(dY2.ihds_sc_experienced_untouch_pct_unweighted.values, dY2.index.tolist())
P(f"- Moran's I (exploratory Y2, SC-reported experience) = {mI2:.3f} (E[I] = {eI2:.3f}), p = {pI2:.4f}, n = {nI2}; islands dropped: {isl2}")

# ---------------------------------------------------------------- exploratory Y2
P("\n## 7. Exploratory (UNVERIFIED data, not confirmatory): victim-reported experience of untouchability (IHDS TR4C, unweighted)\n")
dv = D.dropna(subset=["ihds_untouch_pct", "ihds_sc_experienced_untouch_pct_unweighted"])
P(f"- Convergent validity: Spearman(practice, experience) = {spearman(dv.ihds_untouch_pct, dv.ihds_sc_experienced_untouch_pct_unweighted):.3f}, N = {len(dv)}")
P("- Gap (experience minus admitted practice), large positive = possible under-admission:")
gap = (dv.ihds_sc_experienced_untouch_pct_unweighted - dv.ihds_untouch_pct).sort_values()
P("  " + "; ".join(f"{s}: {v:+.1f}" for s, v in gap.items()))
for lab, col, ucol, um in [("flu", "flu1918", "flu1918_province", flu_map), ("plague", "plague_cum", "plague_E2a_unit", e2a)]:
    dd = D.dropna(subset=["ihds_sc_experienced_untouch_pct_unweighted", col])
    dd = dd[dd[ucol].notna()]
    o, p, ex, k = perm_block(dd[ucol].values, um, dd.ihds_sc_experienced_untouch_pct_unweighted.values)
    P(f"- Y2 vs {lab}: rho = {o:.3f}, block-permutation one-sided p = {p:.4f}, N = {len(dd)}, k = {k}")

# ---------------------------------------------------------------- power table
P("\n## 8. Power: minimum detectable Spearman rho (one-sided alpha 0.05, power 0.80)\n")
P("| n | 6 | 8 | 9 | 11 | 12 | 13 | 15 | 20 | 30 | 50 |\n|---|---|---|---|---|---|---|---|---|---|---|")
P("| min rho | " + " | ".join(f"{mdr(n):.2f}" for n in [6, 8, 9, 11, 12, 13, 15, 20, 30, 50]) + " |")

# ---------------------------------------------------------------- super-spreader
P("\n## 9. 'Super-spreader' proposition — community mortality, Bombay city 1918 (SECONDARY: Phipson 1923 via Singh 2021)\n")
bc = LONG[LONG.variable == "flu1918_bombay_city_deaths_per_1000"][["unit", "value"]].copy()
bc["unit"] = bc.unit.str.replace("Bombay city: ", "")
bc["rate_ratio_vs_caste_Hindus"] = (bc.value / 18.9).round(2)
bc["rate_ratio_vs_Europeans"] = (bc.value / 8.3).round(2)
P(bc.to_markdown(index=False))
P("\nNo denominators are available, so no CIs can be computed. These are mortality rates: they measure how many people in each "
  "group died, not how much they transmitted to others. Higher mortality among low-caste Hindus is what you would expect from "
  "crowding, malnutrition, famine migration in 1918, occupational exposure (conservancy work) and poorer access to care. "
  "The data cannot show that they were sources of infection for others.")

# ---------------------------------------------------------------- figures
plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False})
fig, axes = plt.subplots(1, 3, figsize=(13, 4.2))
for ax, (dd, col, lab, r) in zip(axes, [(d1, "flu1918", "1918 influenza deaths per 1,000 (province)", r_flu),
                                       (d2, "plague_cum", "Plague deaths 1898–1918 per 1,000 (province)", r_pl),
                                       (d5, "open_defecation_hh2011", "Open defecation, % households (2011)", r_od)]):
    if col == "open_defecation_hh2011":
        ax.scatter(dd.ihds_untouch_pct, dd[col], color="#4a6fa5", s=28)
        for s, row in dd.iterrows():
            ax.annotate(s, (row.ihds_untouch_pct, row[col]), fontsize=7, xytext=(3, 2), textcoords="offset points")
        ax.set_xlabel("IHDS-II % households practising untouchability")
        ax.set_ylabel(lab)
    else:
        ax.scatter(dd[col], dd.ihds_untouch_pct, color="#4a6fa5", s=28)
        for s, row in dd.iterrows():
            ax.annotate(s, (row[col], row.ihds_untouch_pct), fontsize=7, xytext=(3, 2), textcoords="offset points")
        ax.set_xlabel(lab)
        ax.set_ylabel("IHDS-II % households practising untouchability")
    ax.set_title(f"Spearman ρ = {r:.2f}, n = {len(dd)}", fontsize=9)
fig.tight_layout()
fig.savefig(os.path.join(HERE, "fig_scatter_H1_H4.png"), dpi=150)

fig, ax = plt.subplots(figsize=(6.5, 3.6))
bcs = bc.sort_values("value")
ax.barh(bcs.unit, bcs.value, color=["#c0504d" if u == "Low-caste Hindus" else "#7f8c9a" for u in bcs.unit])
ax.set_xlabel("Influenza deaths per 1,000, Bombay city, 1918")
ax.set_title("Mortality by community, Bombay 1918 (Phipson 1923 via Singh 2021)", fontsize=9)
for i, v in enumerate(bcs.value):
    ax.text(v + 0.5, i, f"{v:.1f}", va="center", fontsize=8)
fig.tight_layout()
fig.savefig(os.path.join(HERE, "fig_bombay1918_by_community.png"), dpi=150)

fig, ax = plt.subplots(figsize=(6, 4.2))
ax.scatter(dv.ihds_untouch_pct, dv.ihds_sc_experienced_untouch_pct_unweighted, color="#4a6fa5", s=28)
for s, row in dv.iterrows():
    ax.annotate(s, (row.ihds_untouch_pct, row.ihds_sc_experienced_untouch_pct_unweighted), fontsize=7,
                xytext=(3, 2), textcoords="offset points")
ax.plot([0, 60], [0, 60], ls=":", color="grey")
ax.set_xlabel("Admitted practice (% households, NCAER)")
ax.set_ylabel("SC-reported experience (% , unweighted, UNVERIFIED)")
ax.set_title("Exploratory: admitted practice vs victim-reported experience", fontsize=9)
fig.tight_layout()
fig.savefig(os.path.join(HERE, "fig_practice_vs_experience.png"), dpi=150)

P("\n## 10. Deviations from plan\n")
P("- H2 and H3b not tested (sources insufficient). E3 cholera and E4 leprosy not obtained.")
P("- Plague operationalisation fixed after obtaining the data but before testing: E2a pools Bengal + Bihar & Orissa (the "
  "pre-1912 'Bengal' series includes Bihar & Orissa); E2b (1912–18, exact 1918 boundaries) reported as sensitivity.")
P("- S1 (VERIFIED-only) impossible for the outcome; S5 exploratory outcome uses unweighted third-party aggregation.")
P("- Region check for H1 reported as within-region restricted permutation of states (breaks province clustering; descriptive).")
P("- Urbanisation dropped as a covariate: the mirror's household totals are inflated and could not be validated.")
P("- Partial correlations for H1 use one covariate at a time (literacy; Hindu share), as pre-specified.")

open(os.path.join(HERE, "results.md"), "w").write("\n".join(out) + "\n")
print("\n".join(out))
