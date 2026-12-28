#!/usr/bin/env python3
"""
Pre-registered test: does pathogen stress predict caste stratification?
Implements dplace_analysis_plan.md (written before any outcome model was run).

Usage (run from outside the raw-data folder, with -I):
  python3 -I dplace_analysis.py "<path to dplace_raw/dplace-data>" "<output dir>"

Outputs (in <output dir>):
  dplace_analysis_dataset_sccs.csv, dplace_analysis_dataset_ea.csv,
  dplace_model_results.csv (every model fitted), dplace_results_raw.txt (log),
  fig1_forest.png, fig2_map.png, fig3_power.png, fig4_components.png, fig5_raw_rates.png
"""
import sys, os, re, json, warnings
import numpy as np
import pandas as pd
from scipy import stats, optimize
from scipy.special import expit
import statsmodels.api as sm
from statsmodels.miscmodels.ordinal_model import OrderedModel
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

warnings.filterwarnings("ignore")
RAW = sys.argv[1]
OUT = sys.argv[2]
RNG = np.random.default_rng(20261228)
LOG = []
ROWS = []  # every model result


def log(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    LOG.append(s)


# ----------------------------------------------------------------------------- data
def load_long(ds):
    return pd.read_csv(os.path.join(RAW, "datasets", ds, "data.csv"), low_memory=False)


def wide(df, vars_):
    s = df[df.var_id.isin(vars_)][["soc_id", "var_id", "code"]]
    s = s.assign(code=pd.to_numeric(s.code, errors="coerce"))
    return s.pivot_table(index="soc_id", columns="var_id", values="code", aggfunc="first")


ea_long = load_long("EA")
sc_long = load_long("SCCS")
env = pd.concat([load_long("ecoClimate"), load_long("MODIS")])
env = wide(env, ["AnnualMeanTemperature", "MonthlyMeanPrecipitation", "MonthlyMeanNetPrimaryProduction"])

ea_soc = pd.read_csv(os.path.join(RAW, "datasets", "EA", "societies.csv"))
sc_soc = pd.read_csv(os.path.join(RAW, "datasets", "SCCS", "societies.csv"))
sc_map = pd.read_csv(os.path.join(RAW, "datasets", "SCCS", "societies_mapping.csv"))
glot = pd.read_csv(os.path.join(RAW, "csv", "glottolog.csv"))
tdwg = json.load(open(os.path.join(RAW, "geo", "societies_tdwg.json")))

fam_of = {}
for r in glot.itertuples():
    fam_of[r.id] = (r.family_id if isinstance(r.family_id, str) and r.family_id else r.id,
                    r.family_name if isinstance(r.family_name, str) and r.family_name else "isolate:" + str(r.name))

REGION_NAMES = {"A": "Africa", "C": "Circum-Mediterranean", "E": "East Eurasia",
                "I": "Insular Pacific", "N": "North America", "S": "South America"}
SSA_TDWG = {"22", "23", "24", "25", "26", "27", "29"}
SOUTH_ASIA_TDWG = {"40"}


def sccs_region(sid):  # Murdock & White 1969 numbering
    n = int(sid.replace("SCCS", ""))
    for hi, r in [(28, "A"), (58, "C"), (90, "E"), (125, "I"), (158, "N"), (186, "S")]:
        if n <= hi:
            return r


def add_common(df, soc):
    soc = soc.set_index("id")
    df["name"] = soc.loc[df.index, "pref_name_for_society"].values
    df["lat"] = soc.loc[df.index, "Lat"].astype(float).values
    df["lon"] = soc.loc[df.index, "Long"].astype(float).values
    df["glottocode"] = soc.loc[df.index, "glottocode"].values
    df["family_id"] = [fam_of.get(g, (g, "unknown"))[0] for g in df.glottocode]
    df["family_name"] = [fam_of.get(g, (g, "unknown"))[1] for g in df.glottocode]
    df["tdwg_code"] = [str(tdwg.get(i, {}).get("code", "NA")) for i in df.index]
    df["tdwg_name"] = [tdwg.get(i, {}).get("name", "NA") for i in df.index]
    df["abs_lat"] = df.lat.abs()
    e = env.reindex(df.index)
    df["temp"] = e["AnnualMeanTemperature"].values
    df["precip"] = e["MonthlyMeanPrecipitation"].values
    df["npp"] = e["MonthlyMeanNetPrimaryProduction"].values
    df["south_asia"] = df.tdwg_code.isin(SOUTH_ASIA_TDWG).astype(int)
    df["ssa"] = df.tdwg_code.isin(SSA_TDWG).astype(int)
    return df


# --- EA
EAV = ["EA068", "EA069", "EA028", "EA030", "EA033", "EA066"]
ea = wide(ea_long, EAV).reindex(ea_soc.id)
ea.index.name = "soc_id"
ea = add_common(ea, ea_soc)
ea["region"] = [REGION_NAMES[i[0].upper()] for i in ea.index]
ea = ea.rename(columns={"EA068": "caste1", "EA069": "caste2", "EA028": "agri", "EA030": "settle",
                        "EA033": "jh", "EA066": "classs"})

# --- SCCS
SCV = ["SCCS272", "SCCS273", "SCCS232", "SCCS234", "SCCS237", "SCCS270"] + \
      [f"SCCS{i}" for i in range(1253, 1261)] + [f"SCCS{i}" for i in range(149, 159)]
sc = wide(sc_long, SCV).reindex(sc_soc.id)
sc.index.name = "soc_id"
sc = add_common(sc, sc_soc)
sc["region"] = [REGION_NAMES[sccs_region(i)] for i in sc.index]
ea_of = {}
for r in sc_map.itertuples():
    m = re.search(r"EA:[^\[]*\[([^\]]+)\]", str(r.related))
    if m:
        ea_of[r.id] = m.group(1).strip()
sc["ea_id"] = [ea_of.get(i) for i in sc.index]
for i in sc.index:  # TDWG fallback through the EA duplicate
    if sc.at[i, "tdwg_code"] == "NA" and sc.at[i, "ea_id"] in tdwg:
        sc.at[i, "tdwg_code"] = str(tdwg[sc.at[i, "ea_id"]]["code"]); sc.at[i, "tdwg_name"] = tdwg[sc.at[i, "ea_id"]]["name"]
sc["south_asia"] = sc.tdwg_code.isin(SOUTH_ASIA_TDWG).astype(int)
sc["ssa"] = sc.tdwg_code.isin(SSA_TDWG).astype(int)
sc["region_from_ea"] = [REGION_NAMES.get(str(e)[0].upper()) if e else None for e in sc.ea_id]
# Plan section 4: Murdock region from the EA identifier's first letter (via the SCCS->EA mapping);
# SCCS-numbering region kept only as a fallback (the first run wrongly used numbering ranges: see Deviations).
sc["region_numbering"] = sc["region"]
sc["region"] = sc["region_from_ea"].fillna(sc["region_numbering"])
ea["subregion"] = [i[:2].capitalize() for i in ea.index]
sc = sc.rename(columns={"SCCS272": "caste1", "SCCS273": "caste2", "SCCS232": "agri", "SCCS234": "settle",
                        "SCCS237": "jh", "SCCS270": "classs", "SCCS1260": "path_total"})
COMP = {"SCCS1253": "leishmanias", "SCCS1254": "trypanosomes", "SCCS1255": "malaria",
        "SCCS1256": "schistosomes", "SCCS1257": "filariae", "SCCS1258": "spirochetes", "SCCS1259": "leprosy"}
sc = sc.rename(columns=COMP)
sc["cc_index9"] = sc[[f"SCCS{i}" for i in range(149, 158)]].sum(axis=1, min_count=9)  # excludes SCCS158


def outcomes(df):
    c1, c2 = df.caste1, df.caste2
    df["Y1"] = np.where(c1.isna(), np.nan, (c1 >= 2).astype(float))
    df["Y2"] = np.where(c1 == 2, 1.0, np.where(c1 == 1, 0.0, np.nan))
    df["Y3"] = c1.map({1: 0, 2: 1, 3: 1, 4: 2})
    df["Y4"] = np.where(c1.isin([2, 4]), 1.0, np.where(c1 == 1, 0.0, np.nan))
    df["Y1s"] = np.where(c1.isna(), np.nan, ((c1 >= 2) | c2.isin([2, 3, 4])).astype(float))
    return df


ea = outcomes(ea)
sc = outcomes(sc)

log("=== DATA ===")
log("D-PLACE dplace-data at", RAW)
log("SCCS societies:", len(sc), " with caste1:", sc.caste1.notna().sum(), " EA:", len(ea), " with caste1:", ea.caste1.notna().sum())
log("SCCS region (numbering) vs region via EA id mismatches:",
    int(((sc.region != sc.region_from_ea) & sc.region_from_ea.notna()).sum()))
log("SCCS caste1 counts:", sc.caste1.value_counts().sort_index().to_dict())
log("EA caste1 counts:", ea.caste1.value_counts().sort_index().to_dict())


# ----------------------------------------------------------------------------- geography helpers
def haversine_matrix(lat1, lon1, lat2, lon2):
    R = 6371.0
    p1, p2 = np.radians(lat1)[:, None], np.radians(lat2)[None, :]
    dphi = p2 - p1
    dl = np.radians(lon2)[None, :] - np.radians(lon1)[:, None]
    a = np.sin(dphi / 2) ** 2 + np.cos(p1) * np.cos(p2) * np.sin(dl / 2) ** 2
    return 2 * R * np.arcsin(np.sqrt(np.clip(a, 0, 1)))


def spatial_lag(target, source, ycol, exclude_ids, k=10):
    """mean of source[ycol] among k nearest source societies (excluding the target's own id/duplicate)."""
    src = source[source[ycol].notna()]
    D = haversine_matrix(target.lat.values, target.lon.values, src.lat.values, src.lon.values)
    out = []
    for i, tid in enumerate(target.index):
        ex = set(exclude_ids.get(tid, [])) | {tid}
        mask = ~src.index.isin(list(ex))
        d = np.where(mask, D[i], np.inf)
        nn = np.argsort(d)[:k]
        out.append(src[ycol].values[nn].mean())
    return np.array(out)


def family_lag(target, source, ycol, exclude_ids):
    src = source[source[ycol].notna()]
    gm = src[ycol].mean()
    lag, alone = [], []
    for tid, fam in zip(target.index, target.family_id):
        ex = set(exclude_ids.get(tid, [])) | {tid}
        s = src[(src.family_id == fam) & (~src.index.isin(list(ex)))][ycol]
        if len(s):
            lag.append(s.mean()); alone.append(0)
        else:
            lag.append(gm); alone.append(1)
    return np.array(lag), np.array(alone)


sc_excl = {sid: [e] for sid, e in sc.ea_id.items() if e}
ea_excl = {}
for ycol in ["Y1", "Y2"]:
    sc[f"slag_{ycol}"] = spatial_lag(sc, ea, ycol, sc_excl)
    ea[f"slag_{ycol}"] = spatial_lag(ea, ea, ycol, ea_excl)
    sc[f"flag_{ycol}"], sc[f"falone_{ycol}"] = family_lag(sc, ea, ycol, sc_excl)
    ea[f"flag_{ycol}"], ea[f"falone_{ycol}"] = family_lag(ea, ea, ycol, ea_excl)


# ----------------------------------------------------------------------------- Firth logistic
def _firth_core(X, y, beta0, free, maxiter=300, tol=1e-9):
    beta = beta0.copy()

    def pll(b):
        p = np.clip(expit(X @ b), 1e-12, 1 - 1e-12)
        W = p * (1 - p)
        I = X.T @ (W[:, None] * X)
        sign, ld = np.linalg.slogdet(I)
        return np.sum(y * np.log(p) + (1 - y) * np.log(1 - p)) + 0.5 * ld

    cur = pll(beta)
    for it in range(maxiter):
        p = expit(X @ beta)
        W = p * (1 - p)
        I = X.T @ (W[:, None] * X)
        Iinv = np.linalg.pinv(I)
        h = W * np.sum((X @ Iinv) * X, axis=1)
        U = X.T @ (y - p + h * (0.5 - p))
        If = I[np.ix_(free, free)]
        step = np.zeros_like(beta)
        step[free] = np.linalg.solve(If, U[free])
        mx = np.max(np.abs(step))
        if mx > 5:
            step *= 5 / mx
        t = 1.0
        while t > 1e-6:
            nb = beta + t * step
            nv = pll(nb)
            if nv >= cur - 1e-12:
                break
            t /= 2
        beta, old = nb, cur
        cur = nv
        if np.max(np.abs(t * step)) < tol and abs(cur - old) < tol:
            break
    return beta, cur


def firth(X, y, names, test_idx):
    X = np.asarray(X, float); y = np.asarray(y, float)
    k = X.shape[1]
    allfree = np.arange(k)
    b, llf = _firth_core(X, y, np.zeros(k), allfree)
    # restricted (beta_j = 0) for penalised LRT
    free = np.array([i for i in range(k) if i != test_idx])
    b0 = b.copy(); b0[test_idx] = 0
    _, ll0 = _firth_core(X, y, b0, free)
    plr = 2 * (llf - ll0)
    p = stats.chi2.sf(max(plr, 0), 1)
    # profile penalised likelihood CI
    crit = stats.chi2.ppf(0.95, 1) / 2

    def prof(val):
        bb = b.copy(); bb[test_idx] = val
        _, l = _firth_core(X, y, bb, free)
        return llf - l - crit

    p_ = expit(X @ b); W = p_ * (1 - p_)
    se = np.sqrt(np.diag(np.linalg.pinv(X.T @ (W[:, None] * X))))[test_idx]
    lo = hi = np.nan
    try:
        a = b[test_idx] - 0.5 * se
        lb = b[test_idx] - 3 * se
        while prof(lb) < 0 and lb > b[test_idx] - 60:
            lb -= 3 * se
        lo = optimize.brentq(prof, lb, b[test_idx])
        ub = b[test_idx] + 3 * se
        while prof(ub) < 0 and ub < b[test_idx] + 60:
            ub += 3 * se
        hi = optimize.brentq(prof, b[test_idx], ub)
    except Exception as e:
        log("  profile CI failed:", e)
    ame = np.mean(b[test_idx] * p_ * (1 - p_))
    return dict(beta=b[test_idx], lo=lo, hi=hi, p=p, plr=plr, ame=ame, se_wald=se, coefs=dict(zip(names, b)))


# ----------------------------------------------------------------------------- model runner
def zs(s):
    return (s - s.mean()) / s.std(ddof=0)


def run_logit(df, ycol, pred, covars, label, dataset, firth_force=False, extra_note=""):
    """Fit logit; report model-based, cluster(family), cluster(region) results for `pred`."""
    cols = [ycol, pred] + [c for c in covars if not c.startswith("C(")]
    fe = [c[2:-1] for c in covars if c.startswith("C(")]
    d = df.dropna(subset=cols + fe).copy()
    n, ev = len(d), int(d[ycol].sum())
    if ev < 2 or ev > n - 2:
        log(f"[{label}] skipped: n={n} events={ev}")
        return None
    for c in [pred] + [c for c in covars if not c.startswith("C(") and not c.startswith("falone")]:
        if d[c].std() > 0:
            d[c] = zs(d[c])
    Xcols = [pred] + [c for c in covars if not c.startswith("C(")]
    X = d[Xcols].astype(float)
    for f in fe:
        dummies = pd.get_dummies(d[f], prefix=f, drop_first=True, dtype=float)
        X = pd.concat([X, dummies], axis=1)
    X = sm.add_constant(X, has_constant="add")
    y = d[ycol].astype(float)
    res = dict(dataset=dataset, model=label, outcome=ycol, predictor=pred, covariates="+".join(covars),
               n=n, events=ev, note=extra_note)
    # separation diagnostics
    sep = False
    for f in fe:
        tab = pd.crosstab(d[f], d[ycol])
        if (tab == 0).any(axis=None):
            sep = True
    fit_ok = False
    if not sep and not firth_force:
        try:
            m = sm.Logit(y, X)
            r0 = m.fit(disp=0, maxiter=200)
            if (not r0.mle_retvals.get("converged", True)) or np.max(np.abs(r0.params)) > 10:
                sep = True
            else:
                fit_ok = True
        except Exception as e:
            sep = True
            log(f"[{label}] ML failed ({e}); switching to Firth")
    if fit_ok:
        b = r0.params[pred]
        res.update(OR=np.exp(b), beta=b)
        ci = r0.conf_int().loc[pred]
        res.update(OR_lo_model=np.exp(ci[0]), OR_hi_model=np.exp(ci[1]), p_model=r0.pvalues[pred])
        rf = m.fit(disp=0, maxiter=200, cov_type="cluster", cov_kwds={"groups": pd.factorize(d.family_id)[0]})
        rr = m.fit(disp=0, maxiter=200, cov_type="cluster", cov_kwds={"groups": pd.factorize(d.tdwg_code)[0]})
        se_f = rf.bse[pred]
        res.update(OR_lo=np.exp(b - 1.959964 * se_f), OR_hi=np.exp(b + 1.959964 * se_f), p=rf.pvalues[pred],
                   OR_lo90=np.exp(b - 1.644854 * se_f), OR_hi90=np.exp(b + 1.644854 * se_f),
                   p_cl_region=rr.pvalues[pred],
                   OR_lo_region=np.exp(b - 1.959964 * rr.bse[pred]), OR_hi_region=np.exp(b + 1.959964 * rr.bse[pred]),
                   n_fam_clusters=d.family_id.nunique(), n_region_clusters=d.tdwg_code.nunique())
        try:
            me = rf.get_margeff(at="overall")
            j = list(me.summary_frame().index).index(pred)
            sf = me.summary_frame()
            res.update(AME=sf.iloc[j, 0], AME_lo=sf.iloc[j, 4], AME_hi=sf.iloc[j, 5])
        except Exception as e:
            log("  margeff failed", e)
        # LRT and BIC-BF
        Xr = X.drop(columns=[pred])
        rnull = sm.Logit(y, Xr).fit(disp=0, maxiter=200)
        lr = 2 * (r0.llf - rnull.llf)
        res.update(LR=lr, p_LRT=stats.chi2.sf(lr, 1), BF01=np.exp((r0.bic - rnull.bic) / 2), method="ML logit")
        # TOST: 90% CI (family-clustered) within [1/1.5, 1.5]
        res["TOST_equivalent"] = bool(res["OR_lo90"] > 1 / 1.5 and res["OR_hi90"] < 1.5)
    else:
        f = firth(X.values, y.values, list(X.columns), list(X.columns).index(pred))
        res.update(OR=np.exp(f["beta"]), beta=f["beta"], OR_lo=np.exp(f["lo"]), OR_hi=np.exp(f["hi"]), p=f["p"],
                   p_LRT=f["p"], LR=f["plr"], AME=f["ame"], method="Firth penalised logit (PLR p, profile CI)",
                   n_fam_clusters=d.family_id.nunique(), n_region_clusters=d.tdwg_code.nunique())
        # penalised-likelihood BIC-type BF is not standard; compute ML-free approximation from PLR
        res["BF01"] = np.exp((np.log(n) - f["plr"]) / 2)
        res["TOST_equivalent"] = np.nan
    ROWS.append(res)
    log(f"[{dataset} | {label} | {ycol}] n={n} ev={ev} OR={res['OR']:.3f} "
        f"95%CI({res.get('OR_lo', np.nan):.3f},{res.get('OR_hi', np.nan):.3f}) p={res['p']:.4g} "
        f"p_LRT={res.get('p_LRT', np.nan):.4g} BF01={res.get('BF01', np.nan):.3g} AME={res.get('AME', np.nan):.4f} "
        f"[{res['method']}]")
    return res


# ============================================================================= 1. SCCS
log("\n=== SCCS: descriptive (non-outcome) ===")
log("path_total summary:", sc.path_total.describe().round(2).to_dict())
log("Spearman path_total vs jh:", stats.spearmanr(sc.path_total, sc.jh, nan_policy="omit"))
log("Spearman path_total vs agri:", stats.spearmanr(sc.path_total, sc.agri, nan_policy="omit"))
log("Spearman path_total vs cc_index9:", stats.spearmanr(sc.path_total, sc.cc_index9, nan_policy="omit"))

# ---- power analysis (before outcome models; uses realised covariates + marginal prevalence only)
log("\n=== POWER (simulation, 1000 reps) ===")
POWER = []
for ycol in ["Y1", "Y2"]:
    d = sc.dropna(subset=[ycol, "path_total", "jh", "agri"]).copy()
    prev = d[ycol].mean()
    Xp = sm.add_constant(pd.DataFrame({c: zs(d[c]) for c in ["path_total", "jh", "agri"]}))
    for OR in [1.25, 1.5, 2.0, 2.5, 3.0]:
        b1 = np.log(OR)
        # calibrate intercept to observed prevalence
        a = optimize.brentq(lambda a: expit(a + b1 * Xp.path_total.values).mean() - prev, -15, 15)
        hits = 0; reps = 1000
        for _ in range(reps):
            ysim = RNG.binomial(1, expit(a + b1 * Xp.path_total.values))
            try:
                r = sm.Logit(ysim, Xp).fit(disp=0, maxiter=100)
                hits += r.pvalues["path_total"] < 0.05
            except Exception:
                pass
        POWER.append(dict(outcome=ycol, n=len(d), prevalence=prev, OR=OR, power=hits / reps))
        log(f"power {ycol} n={len(d)} prev={prev:.3f} OR={OR}: {hits / reps:.3f}")
pd.DataFrame(POWER).to_csv(os.path.join(OUT, "dplace_power.csv"), index=False)

# ---- confirmatory + secondary models
log("\n=== SCCS MODELS ===")
M1 = ["jh", "agri"]
conf = {}
for ycol in ["Y1", "Y2"]:
    run_logit(sc, ycol, "path_total", [], "M0 unadjusted", "SCCS")
    conf[ycol] = run_logit(sc, ycol, "path_total", M1, "M1 primary", "SCCS")
    run_logit(sc, ycol, "path_total", M1 + ["C(region)"], "M2 +region FE", "SCCS")
    run_logit(sc, ycol, "path_total", M1 + ["C(region)"], "M2 +region FE (Firth, as planned)", "SCCS", firth_force=True)
    run_logit(sc, ycol, "path_total", M1 + ["settle", "classs"], "M3 +settlement+class (overadj?)", "SCCS")
    run_logit(sc, ycol, "path_total", ["cc_index9"], "M4 complexity index (9 scales)", "SCCS")
    run_logit(sc, ycol, "path_total", M1 + ["abs_lat", f"slag_{ycol}"], "M5 +abs lat +spatial lag", "SCCS")
    run_logit(sc, ycol, "path_total", M1 + [f"flag_{ycol}", f"falone_{ycol}"], "M6 +language-family lag", "SCCS")
    run_logit(sc, ycol, "path_total", M1, "M1 Firth (check)", "SCCS", firth_force=True)

# Holm on confirmatory family
ps = [conf["Y1"]["p"], conf["Y2"]["p"]]
holm = sm.stats.multipletests(ps, method="holm")[1]
conf["Y1"]["p_holm"], conf["Y2"]["p_holm"] = holm
log(f"Holm-adjusted confirmatory p: H1a(Y1)={holm[0]:.4g}  H1b(Y2)={holm[1]:.4g}")

# ---- ordinal + multinomial (secondary)
log("\n=== SCCS ordinal / multinomial ===")
for dname, df in [("SCCS", sc), ("EA", ea)]:
    pred = "path_total" if dname == "SCCS" else "path_proxy"
    if pred not in df:
        continue
for dname, df, pred in [("SCCS", sc, "path_total")]:
    d = df.dropna(subset=["Y3", pred, "jh", "agri"]).copy()
    for c in [pred, "jh", "agri"]:
        d[c] = zs(d[c])
    try:
        om = OrderedModel(d.Y3.astype(int), d[[pred, "jh", "agri"]], distr="logit")
        ro = om.fit(method="bfgs", disp=0, maxiter=1000)
        b, se = ro.params[pred], ro.bse[pred]
        try:
            roc = om.fit(method="bfgs", disp=0, maxiter=1000, cov_type="cluster",
                         cov_kwds={"groups": pd.factorize(d.family_id)[0]})
            se_c, p_c = roc.bse[pred], roc.pvalues[pred]
        except Exception as e:
            se_c, p_c = np.nan, np.nan
            log("ordinal cluster SE failed:", e)
        ROWS.append(dict(dataset=dname, model="Ordinal (prop. odds) M1", outcome="Y3", predictor=pred, n=len(d),
                         events=int((d.Y3 > 0).sum()), OR=np.exp(b), OR_lo_model=np.exp(b - 1.96 * se),
                         OR_hi_model=np.exp(b + 1.96 * se), p_model=ro.pvalues[pred],
                         OR_lo=np.exp(b - 1.96 * se_c), OR_hi=np.exp(b + 1.96 * se_c), p=p_c, method="OrderedModel logit"))
        log(f"[{dname} ordinal Y3] n={len(d)} OR={np.exp(b):.3f} p_model={ro.pvalues[pred]:.4g} p_cluster={p_c:.4g}")
    except Exception as e:
        log("ordinal failed:", e)
    # PO check: cumulative splits as binary logits
    for lab, yy in [(">=1 vs 0", (d.Y3 >= 1).astype(float)), ("2 vs <=1", (d.Y3 == 2).astype(float))]:
        try:
            r = sm.Logit(yy, sm.add_constant(d[[pred, "jh", "agri"]])).fit(disp=0)
            log(f"  PO split {lab}: OR={np.exp(r.params[pred]):.3f} ({np.exp(r.conf_int().loc[pred, 0]):.3f},"
                f"{np.exp(r.conf_int().loc[pred, 1]):.3f}) events={int(yy.sum())}")
        except Exception as e:
            log(f"  PO split {lab} failed: {e}")
    try:
        d4 = df.dropna(subset=["caste1", pred, "jh", "agri"]).copy()
        for c in [pred, "jh", "agri"]:
            d4[c] = zs(d4[c])
        mn = sm.MNLogit(d4.caste1.astype(int), sm.add_constant(d4[[pred, "jh", "agri"]])).fit(disp=0, maxiter=500)
        for j, col in enumerate(mn.params.columns):
            b = mn.params.loc[pred, col]; p = mn.pvalues.loc[pred, col]
            log(f"  MNLogit caste code {col + 2 if isinstance(col, int) else col} vs 1: OR={np.exp(b):.3f} p={p:.4g}"
                f" (n events={int((d4.caste1 == j + 2).sum())})")
            ROWS.append(dict(dataset=dname, model=f"MNLogit M1 (code {j + 2} vs 1)", outcome="caste1", predictor=pred,
                             n=len(d4), events=int((d4.caste1 == j + 2).sum()), OR=np.exp(b), p_model=p,
                             method="MNLogit (model-based SE; sparse cells)"))
    except Exception as e:
        log("MNLogit failed:", e)

# ---- components (14 tests, Holm)
log("\n=== SCCS pathogen components (M1), Holm across 14 ===")
comp_rows = []
for ycol in ["Y1", "Y2"]:
    for c in COMP.values():
        r = run_logit(sc, ycol, c, M1, f"Component {c}", "SCCS")
        if r:
            comp_rows.append(r)
ph = sm.stats.multipletests([r["p"] for r in comp_rows], method="holm")[1]
for r, p in zip(comp_rows, ph):
    r["p_holm"] = p
    log(f"  {r['outcome']} {r['predictor']}: OR={r['OR']:.3f} p={r['p']:.4g} p_holm={p:.4g}")

# ---- sensitivity
log("\n=== SCCS sensitivity ===")
for ycol in ["Y1", "Y2"]:
    run_logit(sc[sc.south_asia == 0], ycol, "path_total", M1, "S1 excl South Asia", "SCCS")
    run_logit(sc[sc.ssa == 0], ycol, "path_total", M1, "S2 excl sub-Saharan Africa", "SCCS")
    run_logit(sc[(sc.ssa == 0) & (sc.south_asia == 0)], ycol, "path_total", M1, "S3 excl both", "SCCS")
run_logit(sc, "Y1s", "path_total", M1, "S4 Y1 incl. secondary caste", "SCCS")
run_logit(sc, "Y4", "path_total", M1, "S5 occupational caste (2,4)", "SCCS")


# ---- Moran's I
def morans_I(z, W, nperm=9999):
    z = z - z.mean()
    n = len(z)
    S0 = W.sum()
    I = n / S0 * (z @ W @ z) / (z @ z)
    perms = np.array([RNG.permutation(z) for _ in range(nperm)])
    num = np.sum((perms @ W) * perms, axis=1)
    Ip = n / S0 * num / (z @ z)
    p = (np.sum(np.abs(Ip - Ip.mean()) >= abs(I - Ip.mean())) + 1) / (nperm + 1)
    return I, Ip.mean(), p


def weights(lat, lon, kind):
    D = haversine_matrix(lat, lon, lat, lon)
    np.fill_diagonal(D, np.inf)
    if kind == "invdist":
        W = 1 / np.maximum(D, 1.0)
    else:
        W = np.zeros_like(D)
        nn = np.argsort(D, axis=1)[:, :10]
        for i in range(len(D)):
            W[i, nn[i]] = 1
    W[np.isinf(W)] = 0
    return W / W.sum(axis=1, keepdims=True)


MORAN = []


def moran_block(df, ycol, pred, covars, dname):
    d = df.dropna(subset=[ycol, pred] + covars).copy()
    for c in [pred] + covars:
        d[c] = zs(d[c])
    r = sm.Logit(d[ycol], sm.add_constant(d[[pred] + covars])).fit(disp=0)
    resid = r.resid_pearson.values
    for kind in ["invdist", "knn10"]:
        W = weights(d.lat.values, d.lon.values, kind)
        for lab, v in [("M1 Pearson residuals", resid), ("raw outcome", d[ycol].values.astype(float)),
                       ("pathogen predictor", d[pred].values)]:
            I, EI, p = morans_I(v.astype(float), W)
            MORAN.append(dict(dataset=dname, outcome=ycol, weights=kind, variable=lab, I=I, E_I_perm=EI, p_perm=p, n=len(d)))
            log(f"Moran {dname} {ycol} {kind} {lab}: I={I:.4f} E[I]={EI:.4f} p={p:.4g}")


log("\n=== Moran's I ===")
for ycol in ["Y1", "Y2"]:
    moran_block(sc, ycol, "path_total", M1, "SCCS")

# ============================================================================= 2. EA (climate proxy)
log("\n=== EA: proxy calibration on SCCS (no outcome used) ===")
PX = ["temp", "precip", "npp", "abs_lat"]
cal = sc.dropna(subset=["path_total"] + PX).copy()
mu, sd = cal[PX].mean(), cal[PX].std(ddof=0)
Xc = sm.add_constant((cal[PX] - mu) / sd)
ols = sm.OLS(cal.path_total, Xc).fit()
log(ols.summary().tables[1].as_text())
log(f"in-sample R2={ols.rsquared:.3f}  adj R2={ols.rsquared_adj:.3f}")
idx = RNG.permutation(len(cal)); folds = np.array_split(idx, 10)
pred_cv = np.zeros(len(cal))
for f in folds:
    tr = np.setdiff1d(idx, f)
    o = sm.OLS(cal.path_total.values[tr], Xc.values[tr]).fit()
    pred_cv[f] = Xc.values[f] @ o.params
cv_r2 = 1 - np.sum((cal.path_total.values - pred_cv) ** 2) / np.sum((cal.path_total.values - cal.path_total.mean()) ** 2)
log(f"10-fold CV R2 = {cv_r2:.3f}")
for v in PX:
    log(f"  Spearman path_total vs {v}: rho={stats.spearmanr(cal.path_total, cal[v])[0]:.3f}")
ea["path_proxy"] = sm.add_constant((ea[PX] - mu) / sd, has_constant="add") @ ols.params.values
ea["neg_abs_lat"] = -ea.abs_lat
sc["path_proxy"] = sm.add_constant((sc[PX] - mu) / sd, has_constant="add") @ ols.params.values

log("\n=== EA MODELS ===")
for ycol in ["Y1", "Y2"]:
    run_logit(ea, ycol, "path_proxy", [], "EA M0 proxy unadjusted", "EA")
    run_logit(ea, ycol, "path_proxy", M1, "EA M1 proxy", "EA")
    run_logit(ea, ycol, "path_proxy", M1 + ["C(region)"], "EA M2 proxy +region FE", "EA")
    run_logit(ea, ycol, "temp", M1, "EA M1 temperature only", "EA")
    run_logit(ea, ycol, "neg_abs_lat", M1, "EA M1 -|latitude| only", "EA")
    run_logit(ea, ycol, "path_proxy", M1 + [f"slag_{ycol}"], "EA M5 +spatial lag", "EA")
    run_logit(ea, ycol, "path_proxy", M1 + [f"flag_{ycol}", f"falone_{ycol}"], "EA M6 +family lag", "EA")
    run_logit(ea[ea.south_asia == 0], ycol, "path_proxy", M1, "EA S1 excl South Asia", "EA")
    run_logit(ea[ea.ssa == 0], ycol, "path_proxy", M1, "EA S2 excl SSA", "EA")
    run_logit(ea[(ea.ssa == 0) & (ea.south_asia == 0)], ycol, "path_proxy", M1, "EA S3 excl both", "EA")
run_logit(ea, "Y1s", "path_proxy", M1, "EA S4 Y1 incl secondary", "EA")
run_logit(ea, "Y4", "path_proxy", M1, "EA S5 occupational caste", "EA")
# SCCS: proxy vs measured index in the same sample (post hoc diagnostic of proxy behaviour)
for ycol in ["Y1", "Y2"]:
    run_logit(sc, ycol, "path_proxy", M1, "SCCS M1 with climate proxy (diagnostic)", "SCCS")

# ordinal in EA
d = ea.dropna(subset=["Y3", "path_proxy", "jh", "agri"]).copy()
for c in ["path_proxy", "jh", "agri"]:
    d[c] = zs(d[c])
try:
    om = OrderedModel(d.Y3.astype(int), d[["path_proxy", "jh", "agri"]], distr="logit")
    ro = om.fit(method="bfgs", disp=0, maxiter=1000)
    try:
        roc = om.fit(method="bfgs", disp=0, maxiter=1000, cov_type="cluster",
                     cov_kwds={"groups": pd.factorize(d.family_id)[0]})
        pc, sec = roc.pvalues["path_proxy"], roc.bse["path_proxy"]
    except Exception:
        pc, sec = np.nan, np.nan
    b = ro.params["path_proxy"]
    ROWS.append(dict(dataset="EA", model="EA Ordinal (prop. odds) M1", outcome="Y3", predictor="path_proxy", n=len(d),
                     events=int((d.Y3 > 0).sum()), OR=np.exp(b), p_model=ro.pvalues["path_proxy"], p=pc,
                     OR_lo=np.exp(b - 1.96 * sec), OR_hi=np.exp(b + 1.96 * sec), method="OrderedModel logit"))
    log(f"[EA ordinal Y3] n={len(d)} OR={np.exp(b):.3f} p_model={ro.pvalues['path_proxy']:.4g} p_cluster={pc:.4g}")
except Exception as e:
    log("EA ordinal failed", e)

log("\n=== EA Moran's I ===")
for ycol in ["Y1", "Y2"]:
    moran_block(ea, ycol, "path_proxy", M1, "EA")

# one-society-per-family resampling
log("\n=== EA one-per-family resampling (1000 draws) ===")
RES = []
for ycol in ["Y1", "Y2"]:
    d = ea.dropna(subset=[ycol, "path_proxy", "jh", "agri"]).copy()
    ors, sig = [], 0
    for it in range(1000):
        s = d.sample(frac=1, random_state=int(RNG.integers(1e9))).drop_duplicates("family_id")
        if s[ycol].sum() < 5:
            continue
        X = sm.add_constant(pd.DataFrame({c: zs(s[c]) for c in ["path_proxy", "jh", "agri"]}))
        try:
            r = sm.Logit(s[ycol], X).fit(disp=0, maxiter=100)
            if np.max(np.abs(r.params)) > 10:
                continue
            ors.append(np.exp(r.params["path_proxy"])); sig += r.pvalues["path_proxy"] < 0.05
        except Exception:
            pass
    ors = np.array(ors)
    RES.append(dict(outcome=ycol, draws_ok=len(ors), n_per_draw=d.family_id.nunique(), OR_median=np.median(ors),
                    OR_2_5=np.percentile(ors, 2.5), OR_97_5=np.percentile(ors, 97.5), share_OR_gt1=np.mean(ors > 1),
                    share_p_lt_05=sig / max(len(ors), 1)))
    log(RES[-1])
pd.DataFrame(RES).to_csv(os.path.join(OUT, "dplace_family_resampling.csv"), index=False)

# ============================================================================= POST HOC (added after seeing results)
log("\n=== POST HOC (not pre-registered) ===")
for ycol in ["Y1", "Y2"]:
    run_logit(sc, ycol, "schistosomes", M1 + ["C(region)"], "POSTHOC schistosomes +region FE", "SCCS")
    run_logit(sc[sc.ssa == 0], ycol, "schistosomes", M1, "POSTHOC schistosomes excl SSA", "SCCS")
    run_logit(sc, ycol, "leprosy", M1 + ["C(region)"], "POSTHOC leprosy +region FE", "SCCS")
    run_logit(ea, ycol, "path_proxy", M1 + ["C(subregion)"], "POSTHOC EA proxy +Murdock subregion FE", "EA")
    run_logit(ea[ea.region != "Africa"], ycol, "path_proxy", M1, "POSTHOC EA excl all Murdock-Africa", "EA")
    run_logit(ea[~ea.region.isin(["Africa", "Circum-Mediterranean"])], ycol, "path_proxy", M1,
              "POSTHOC EA excl Africa + Circum-Med", "EA")
    run_logit(sc, ycol, "path_total", M1 + ["C(region)", "abs_lat"], "POSTHOC M2 + abs lat", "SCCS")
log("EA proxy coefficients: proxy = const + b*z(temp,precip,npp,abs_lat); see calibration table above")

# ============================================================================= save
res_df = pd.DataFrame(ROWS)
res_df.to_csv(os.path.join(OUT, "dplace_model_results.csv"), index=False)
pd.DataFrame(MORAN).to_csv(os.path.join(OUT, "dplace_moran.csv"), index=False)
keep = ["name", "glottocode", "family_id", "family_name", "region", "tdwg_code", "tdwg_name", "lat", "lon", "abs_lat",
        "caste1", "caste2", "Y1", "Y2", "Y3", "Y4", "Y1s", "jh", "agri", "settle", "classs", "temp", "precip", "npp",
        "path_proxy", "south_asia", "ssa", "slag_Y1", "slag_Y2", "flag_Y1", "flag_Y2"]
sc[keep + ["region_numbering", "ea_id", "path_total", *COMP.values(), "cc_index9"]].to_csv(os.path.join(OUT, "dplace_analysis_dataset_sccs.csv"))
ea[keep + ["subregion"]].to_csv(os.path.join(OUT, "dplace_analysis_dataset_ea.csv"))
open(os.path.join(OUT, "dplace_results_raw.txt"), "w").write("\n".join(LOG))

# ============================================================================= figures
BLUE, ORANGE, AQUA, INK, INK2 = "#257de0", "#f47230", "#00b894", "#191919", "#666666"
plt.rcParams.update({"font.size": 9, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False})

# Fig 1 forest
sel = res_df[res_df.predictor.isin(["path_total", "path_proxy"]) & res_df.outcome.isin(["Y1", "Y2"]) &
             res_df.OR_lo.notna()].copy()
sel["lab"] = sel.dataset + " | " + sel.model
fig, axes = plt.subplots(1, 2, figsize=(11, max(4, 0.28 * len(sel) / 2 + 1.5)), sharey=False)
for ax, ycol, col, title in [(axes[0], "Y1", BLUE, "Y1: any caste (EA068 = 2/3/4 vs 1)"),
                             (axes[1], "Y2", ORANGE, "Y2: despised occupational groups (2 vs 1)")]:
    s = sel[sel.outcome == ycol].reset_index(drop=True)
    yy = np.arange(len(s))[::-1]
    ax.axvspan(1 / 1.5, 1.5, color="#efefef", zorder=0, label="SESOI band OR 0.67-1.5")
    ax.axvline(1, color=INK2, lw=1)
    ax.hlines(yy, s.OR_lo.clip(0.02, 50), s.OR_hi.clip(0.02, 50), color=col, lw=2)
    ax.plot(s.OR, yy, "o", color=col, ms=6, mec="white", mew=1.5)
    ax.set_yticks(yy); ax.set_yticklabels(s.lab, fontsize=7)
    ax.set_xscale("log"); ax.set_xlim(0.02, 25)
    ax.set_xlabel("OR per 1 SD pathogen stress (log), 95% CI")
    ax.set_title(title, fontsize=9, color=INK, loc="left")
axes[0].legend(loc="lower right", fontsize=7, frameon=False)
fig.suptitle("Pathogen stress vs caste stratification: every SCCS (Low 1994 index) and EA (climate proxy) model",
             fontsize=10, color=INK, x=0.01, ha="left")
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig1_forest.png"), dpi=200); plt.close(fig)

# Fig 2 map
fig, ax = plt.subplots(figsize=(11, 5.2))
e = ea.dropna(subset=["caste1"])
ax.scatter(e[e.caste1 == 1].lon, e[e.caste1 == 1].lat, s=9, color="#cccccc", label="EA: caste absent (1)", lw=0)
ax.scatter(e[e.caste1 == 2].lon, e[e.caste1 == 2].lat, s=22, color=ORANGE, label="EA: despised occupational groups (2)",
           edgecolor="white", lw=0.6)
ax.scatter(e[e.caste1 == 3].lon, e[e.caste1 == 3].lat, s=22, color=AQUA, label="EA: ethnic stratification (3)",
           edgecolor="white", lw=0.6)
ax.scatter(e[e.caste1 == 4].lon, e[e.caste1 == 4].lat, s=22, color=BLUE, label="EA: complex caste (4)", edgecolor="white",
           lw=0.6)
ax.set_xlabel("Longitude"); ax.set_ylabel("Latitude"); ax.set_xlim(-180, 180); ax.set_ylim(-60, 80)
ax.legend(loc="lower left", fontsize=7, frameon=False)
ax.set_title("Ethnographic Atlas: caste differentiation (EA068), n = %d societies" % len(e), loc="left", fontsize=10, color=INK)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig2_map.png"), dpi=200); plt.close(fig)

# Fig 3 power
pw = pd.DataFrame(POWER)
fig, ax = plt.subplots(figsize=(5.5, 3.6))
for ycol, col in [("Y1", BLUE), ("Y2", ORANGE)]:
    s = pw[pw.outcome == ycol]
    ax.plot(s.OR, s.power, "-o", color=col, lw=2, ms=6, mec="white")
    ax.annotate(f"{ycol} (n={s.n.iloc[0]}, events={int(round(s.prevalence.iloc[0] * s.n.iloc[0]))})",
                (s.OR.iloc[-1], s.power.iloc[-1]), xytext=(5, 0), textcoords="offset points", fontsize=7, color=INK)
ax.axhline(0.8, color=INK2, lw=1, ls="--")
ax.set_xlabel("True OR per 1 SD of pathogen stress"); ax.set_ylabel("Power (alpha = .05, M1)")
ax.set_ylim(0, 1); ax.set_xlim(1.2, 3.8)
ax.set_title("Simulated power of the SCCS primary model", loc="left", fontsize=10, color=INK)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig3_power.png"), dpi=200); plt.close(fig)

# Fig 4 components
cr = pd.DataFrame(comp_rows)
fig, ax = plt.subplots(figsize=(7, 4))
for k, (ycol, col) in enumerate([("Y1", BLUE), ("Y2", ORANGE)]):
    s = cr[cr.outcome == ycol].reset_index(drop=True)
    yy = np.arange(len(s)) * 1.0 + (0.18 if ycol == "Y1" else -0.18)
    ax.hlines(yy, s.OR_lo, s.OR_hi, color=col, lw=2)
    ax.plot(s.OR, yy, "o", color=col, ms=6, mec="white", label=ycol)
ax.set_yticks(np.arange(len(COMP))); ax.set_yticklabels(list(COMP.values()))
ax.axvline(1, color=INK2, lw=1); ax.set_xscale("log")
ax.set_xlabel("OR per 1 SD (M1, family-clustered 95% CI)")
ax.legend(frameon=False, fontsize=8)
ax.set_title("Low (1994) pathogen classes, one at a time (SCCS)", loc="left", fontsize=10, color=INK)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig4_components.png"), dpi=200); plt.close(fig)

# Fig 5 raw rates by pathogen tertile and region group
d = sc.dropna(subset=["Y1", "path_total"]).copy()
d["tert"] = pd.qcut(d.path_total, 3, labels=["low", "mid", "high"])
tab = d.groupby("tert", observed=True).Y1.agg(["mean", "sum", "count"])
fig, ax = plt.subplots(figsize=(5, 3.4))
ax.bar(range(3), tab["mean"], color=BLUE, width=0.6)
for i, (m, s_, c) in enumerate(tab.values):
    ax.text(i, m + 0.01, f"{int(s_)}/{int(c)}", ha="center", fontsize=8, color=INK)
ax.set_xticks(range(3)); ax.set_xticklabels([f"{t} pathogen stress" for t in tab.index])
ax.set_ylabel("Share with any caste (Y1)")
ax.set_title("SCCS: raw caste prevalence by Low index tertile (unadjusted)", loc="left", fontsize=9, color=INK)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig5_raw_rates.png"), dpi=200); plt.close(fig)
log("done")
open(os.path.join(OUT, "dplace_results_raw.txt"), "w").write("\n".join(LOG))
