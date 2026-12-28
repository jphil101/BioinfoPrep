"""Additional statistical tests on the global panels (PREREGISTRATION_ADDENDUM.md, Part B),
plus I12 (Indian languages inside the global design).

Usage: python 14_extra_tests.py [test ...]     (default: all)
Tests: G1 G2 G6 G7 G8 G9 G10 G11 G12 G13
Writes $RES_DIR/extra_tests_raw.csv (appends per run) and per-test CSVs.
G3 (random slopes) is in 15_random_slopes.R; G4, G5, G14 are computed by 16_summarise_extra.py.
"""
import json
import os
import sys
import warnings

import numpy as np
import pandas as pd
import pyfixest as pf
import shapely
import statsmodels.formula.api as smf
from scipy.stats import binom, binomtest
from shapely.geometry import shape
from statsmodels.stats.contingency_tables import StratifiedTable

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stats_utils import exact_clogit, meta  # noqa: E402
from translit import classify  # noqa: E402

warnings.filterwarnings("ignore")
OUT = os.environ.get("OUT_DIR", "results")
OUT_CUR = os.environ.get("OUT_CURRENT", OUT + "_current")
DATA = os.environ.get("DATA_DIR", "data")
RES = os.environ.get("RES_DIR", "results")
SEED = 20261228
TESTS = sys.argv[1:] or ["G1", "G2", "G6", "G7", "G8", "G9", "G10", "G11", "G12", "G13"]
results = []

INDIAN_FISH = ["Malayalam", "Tamil", "Telugu", "Kannada", "Marathi", "Bengali", "Gujarati", "Oriya", "Assamese",
               "Hindi", "Konkani", "Meitei", "Punjabi", "Kashmiri", "Khasi", "Urdu", "Sindhi", "Nepali"]
INDIAN_PLANT = ["ml", "ta", "te", "kn", "mr", "bn", "gu", "or", "as", "hi", "pa", "ur", "sa", "mni", "ne", "sd",
                "ks", "gom", "tcy", "sat", "mai"]


def add(study, test, model, term, est, se=None, lo=None, hi=None, p=None, n=None, scale="", note=""):
    if se is not None and lo is None:
        lo, hi = est - 1.96 * se, est + 1.96 * se
    results.append(dict(study=study, test=test, model=model, term=term, estimate=est, se=se, ci_low=lo,
                        ci_high=hi, p=p, n=n, scale=scale, note=note))
    f = lambda v: "NA" if v is None or (isinstance(v, float) and np.isnan(v)) else f"{v:.4g}"
    print(f"[{study} {test}] {model} {term}: {f(est)} [{f(lo)}, {f(hi)}] p={f(p)} n={n} {note}", flush=True)


# ------------------------------------------------------------------ data
def fish_present(out=OUT):
    P = pd.read_parquet(f"{out}/fish_present.parquet")
    P["nat"] = (P.status == "native").astype(int)
    return P


def plant_present():
    langs = pd.read_csv(f"{OUT}/plant_languages.csv")
    focal = set(langs.loc[langs.n_named_species >= 50, "Language"])
    P = pd.read_parquet(f"{OUT}/plant_present.parquet")
    P = P[P.Language.isin(focal)].copy()
    P["nat"] = (P.status == "native").astype(int)
    P["sid"] = P.sid.astype(str)
    return P, langs


DATASETS = {}


def get(name):
    if name not in DATASETS:
        DATASETS[name] = fish_present() if name == "fish" else plant_present()[0]
    return DATASETS[name]


def fe(fml, d, term, vcov=None):
    m = pf.feols(fml, data=d, vcov=vcov or {"CRV1": "sid+Language"})
    t = m.tidy().loc[term]
    return t, m


# ------------------------------------------------------------------ G1 Cochran-Mantel-Haenszel
def g1():
    for study in ["fish", "plant"]:
        P = get(study)
        v = P[P.groupby("sid").nat.transform("nunique") > 1]
        tabs = []
        for _, g in v.groupby("sid"):
            a = ((g.nat == 1) & (g.y == 1)).sum(); b = ((g.nat == 1) & (g.y == 0)).sum()
            c = ((g.nat == 0) & (g.y == 1)).sum(); d = ((g.nat == 0) & (g.y == 0)).sum()
            if (a + c) and (b + d):     # strata with outcome variation
                tabs.append(np.array([[a, b], [c, d]], float))
        st = StratifiedTable(tabs)
        lo, hi = st.oddsratio_pooled_confint()
        cmh = st.test_null_odds(correction=True)
        add(study, "G1", "Mantel-Haenszel common OR over species strata (native vs introduced)", "nat",
            st.oddsratio_pooled, None, lo, hi, cmh.pvalue, int(sum(t.sum() for t in tabs)), "odds ratio",
            f"{len(tabs)} informative strata; CMH chi2 = {cmh.statistic:.1f}")
        bd = st.test_equal_odds(adjust=True)
        add(study, "G1", "Breslow-Day test of a common OR (Tarone-adjusted)", "heterogeneity", bd.statistic,
            None, None, None, bd.pvalue, len(tabs), "chi2", "p < 0.05 means the OR differs across species")


# ------------------------------------------------------------------ G2 per-language effects + meta-analysis
def per_language(P, study):
    m = pf.feols("y ~ i(Language, nat) | sid + Language", data=P, vcov={"CRV1": "sid"})
    t = m.tidy()
    t = t[t.index.str.contains("Language::")]
    t["Language"] = t.index.str.extract(r"Language::(.+):nat")[0].values
    cnt = P.groupby("Language").agg(n_nat=("nat", "sum"), n=("nat", "size"))
    t = t.merge(cnt, left_on="Language", right_index=True)
    t["n_intro"] = t.n - t.n_nat
    t = t[(t.n_intro >= 5) & (t.n_nat >= 5) & t["Std. Error"].notna() & (t["Std. Error"] > 0)]
    out = t[["Language", "Estimate", "Std. Error", "Pr(>|t|)", "n_nat", "n_intro"]].rename(
        columns={"Estimate": "estimate", "Std. Error": "se", "Pr(>|t|)": "p"})
    out["study"] = study
    return out


def g2():
    allpl = []
    for study in ["fish", "plant"]:
        P = get(study)
        pl = per_language(P, study)
        # language traits
        if study == "fish":
            lg = pd.read_csv(f"{OUT}/fish_languages.csv")
            lg["colonial"] = (lg.type == "colonial").astype(int)
            lg["n_home"] = lg.n_homeland
            nm = pd.read_parquet(f"{OUT}/fish_names.parquet", columns=["Language", "ComName"])
            lg = lg.rename(columns={"n_named_species": "n_named"})
        else:
            lg = pd.read_csv(f"{OUT}/plant_languages.csv")
            lg["colonial"] = (lg.language_type == "colonial").astype(int)
            lg["n_home"] = lg.homeland_l3.str.count(";") + 1
            nm = pd.read_parquet(f"{OUT}/plant_names.parquet", columns=["Language", "label"]).rename(
                columns={"label": "ComName"})
            lg = lg.rename(columns={"n_named_species": "n_named"})
        lat = nm.assign(latin=nm.ComName.astype(str).str.match(r"^[A-Za-zÀ-ÿĀ-ž'\"\-]")).groupby("Language").latin.mean()
        lg["latin_script"] = (lg.Language.map(lat) > 0.5).astype(int)
        pl = pl.merge(lg[["Language", "colonial", "n_home", "n_named", "latin_script"]], on="Language", how="left")
        pl["indian"] = pl.Language.isin(INDIAN_FISH if study == "fish" else INDIAN_PLANT).astype(int)
        allpl.append(pl)
        r = meta(pl.estimate, pl.se)
        add(study, "G2", "REML random-effects meta-analysis of per-language within-species effects", "pooled",
            r["mu"], r["se"], p=r["p"], n=r["k"], scale="risk difference",
            note=f"tau={np.sqrt(r['tau2']):.3f}; I2={r['I2']:.2f}; Q={r['Q']:.0f} (p={r['pQ']:.2g}); "
                 f"95% prediction interval [{r['pi_lo']:.3f}, {r['pi_hi']:.3f}]")
        add(study, "G2", "heterogeneity across languages (Cochran Q)", "Q", r["Q"], p=r["pQ"], n=r["k"], scale="chi2",
            note=f"I2 = {r['I2']:.2f}")
        pos = int((pl.estimate > 0).sum())
        bt = binomtest(pos, len(pl), 0.5, alternative="two-sided")
        add(study, "G2", "sign test: share of languages with a positive native effect", "share_positive",
            pos / len(pl), None, *bt.proportion_ci(), bt.pvalue, len(pl), "proportion",
            f"{pos}/{len(pl)} positive; {int(((pl.estimate > 0) & (pl.p < .05)).sum())} positive and p<.05; "
            f"{int(((pl.estimate < 0) & (pl.p < .05)).sum())} negative and p<.05")
        w = 1 / (pl.se ** 2 + r["tau2"])
        pl["lnamed"] = np.log(pl.n_named)
        pl["lhome"] = np.log(pl.n_home)
        mr = smf.wls("estimate ~ colonial + lnamed + latin_script + lhome", data=pl, weights=w).fit()
        for term in ["colonial", "lnamed", "latin_script", "lhome"]:
            add(study, "G2", "meta-regression of per-language effects (weights 1/(se^2+tau^2))", term,
                mr.params[term], mr.bse[term], p=mr.pvalues[term], n=len(pl), scale="risk difference")
        # I12: Indian languages
        ind = pl[pl.indian == 1]
        if len(ind) >= 2:
            ri = meta(ind.estimate, ind.se)
            add(f"India {study}", "I12", "REML meta-analysis of the global within-species effect, Indian languages",
                "pooled", ri["mu"], ri["se"], p=ri["p"], n=ri["k"], scale="risk difference",
                note=", ".join(f"{a} {b:+.3f}" for a, b in zip(ind.Language, ind.estimate)) +
                     f"; tau={np.sqrt(ri['tau2']):.3f}")
    pd.concat(allpl).to_csv(f"{RES}/per_language_effects.csv", index=False)


# ------------------------------------------------------------------ G6 E-values
def evalue(rr):
    rr = max(rr, 1 / rr)
    return rr + np.sqrt(rr * (rr - 1))


def g6():
    for study in ["fish", "plant"]:
        P = get(study)
        S = P[P.groupby("sid").nat.transform("nunique") > 1]
        t, _ = fe("y ~ nat | sid + Language", S, "nat")
        p0 = S[S.nat == 0].y.mean()
        rr = (p0 + t.Estimate) / p0
        rr_lo = (p0 + t["2.5%"]) / p0
        add(study, "G6", "E-value, RR from FE LPM (p0 = naming rate of introduced rows, status-varying species)",
            "E-value", evalue(rr), None, evalue(rr_lo), None, None, len(S), "E-value",
            f"RR={rr:.2f} (CI-limit RR {rr_lo:.2f}); 'ci_low' holds the E-value of the CI limit")
        cl = pd.read_csv(f"{RES}/{study}_clogit_H1.csv")
        r = cl[cl.term == "nat"].iloc[0]
        rr2, rr2lo = np.sqrt(r.OR), np.sqrt(r.OR_low)
        add(study, "G6", "E-value, conditional-logit OR converted with RR ~ sqrt(OR) (common outcome)", "E-value",
            evalue(rr2), None, evalue(rr2lo), None, None, None, "E-value", f"OR={r.OR:.2f} -> RR~{rr2:.2f}")


# ------------------------------------------------------------------ G7 Rosenbaum bounds
def gamma_star(T, D, alpha=0.05):
    if D == 0 or binom.sf(T - 1, D, 0.5) > alpha:
        return 1.0
    lo, hi = 1.0, 1000.0
    for _ in range(60):
        mid = np.sqrt(lo * hi)
        p = binom.sf(T - 1, D, mid / (1 + mid))
        lo, hi = (mid, hi) if p < alpha else (lo, mid)
    return lo


def g7(n_draw=200):
    rng = np.random.default_rng(SEED)
    for study in ["fish", "plant"]:
        P = get(study)
        S = P[P.groupby("sid").nat.transform("nunique") > 1][["sid", "nat", "y"]]
        groups = [(g.y[g.nat == 1].to_numpy(), g.y[g.nat == 0].to_numpy()) for _, g in S.groupby("sid")]
        gs, Ts, Ds = [], [], []
        for _ in range(n_draw):
            T = D = 0
            for yn, yi in groups:
                m = min(len(yn), len(yi))
                a, b = rng.permutation(yn)[:m], rng.permutation(yi)[:m]
                T += int(((a == 1) & (b == 0)).sum()); D += int((a != b).sum())
            Ts.append(T); Ds.append(D); gs.append(gamma_star(T, D))
        i = int(np.argsort(gs)[len(gs) // 2])
        add(study, "G7", f"Rosenbaum bound: Gamma at which the upper-bound p reaches 0.05 (1:1 within-species pairs, "
            f"median of {n_draw} random pairings)", "Gamma", float(np.median(gs)), None,
            float(np.quantile(gs, .025)), float(np.quantile(gs, .975)), None, Ds[i], "Gamma",
            f"discordant pairs {Ds[i]}, native-named {Ts[i]} ({Ts[i] / Ds[i]:.2f})")


# ------------------------------------------------------------------ G8 geographic falsification
def hav(lat1, lon1, lat2, lon2):
    r = np.pi / 180
    a = np.sin((lat2 - lat1) * r / 2) ** 2 + np.cos(lat1 * r) * np.cos(lat2 * r) * np.sin((lon2 - lon1) * r / 2) ** 2
    return 6371 * 2 * np.arcsin(np.sqrt(a))


def placebo_gradient(study, status, names, homes, coords, ks=(0, 1, 2, 3, 5, 10, 20, 50, 100)):
    """status: DataFrame sid, unit, nat; names: set of (sid, Language); homes: {Language: [units]}."""
    units = [u for u in coords if u in set(status.unit)]
    by_unit = {u: g for u, g in status.groupby("unit")}
    rank = {}
    for L, H in homes.items():
        H = [h for h in H if h in coords]
        if not H:
            continue
        d = {u: min(hav(*coords[h], *coords[u]) for h in H) for u in units if u not in H}
        rank[L] = sorted(d.items(), key=lambda x: x[1])
    rows = []
    for k in ks:
        parts = []
        for L, r in rank.items():
            if k == 0:
                us, dk = [h for h in homes[L] if h in by_unit], 0.0
            else:
                if k > len(r):
                    continue
                us, dk = [r[k - 1][0]], r[k - 1][1]
            st = pd.concat([by_unit[u] for u in us])
            st = st.groupby("sid").nat.max().reset_index()
            st["Language"] = L
            st["dkm"] = dk
            parts.append(st)
        X = pd.concat(parts, ignore_index=True)
        X["y"] = [int((s, L) in names) for s, L in zip(X.sid, X.Language)]
        m = pf.feols("y ~ nat | sid + Language", data=X, vcov={"CRV1": "sid+Language"})
        t = m.tidy().loc["nat"]
        rows.append(dict(study=study, k=k, median_dist_km=X.groupby("Language").dkm.first().median(),
                         estimate=t.Estimate, lo=t["2.5%"], hi=t["97.5%"], se=t["Std. Error"], n=int(m._N),
                         n_lang=X.Language.nunique()))
        print(rows[-1], flush=True)
    return pd.DataFrame(rows)


def g8():
    out = []
    # fishes: FishBase country status, centres from countref
    STATUS_MAP = {"native": 1, "endemic": 1, "extirpated": 1, "reintroduced": 1, "introduced": 0, "established": 0}
    st = []
    for db in ["fb", "slb"]:
        c = pd.read_parquet(f"{DATA}/{db}/country.parquet", columns=["SpecCode", "C_Code", "Status"])
        c["unit"] = c.C_Code.astype(str).str.strip()
        c["nat"] = c.Status.astype(str).str.strip().str.lower().map(STATUS_MAP)
        c["sid"] = db.upper() + ":" + c.SpecCode.astype(str)
        st.append(c.dropna(subset=["nat"])[["sid", "unit", "nat"]])
    st = pd.concat(st).groupby(["sid", "unit"]).nat.max().reset_index()
    cr = pd.read_parquet(f"{DATA}/fb/countref.parquet")
    cr = cr.dropna(subset=["LatDeg", "LongDeg"])
    lat = (cr.LatDeg + cr.LatMin.fillna(0) / 60) * np.where(cr.NorthSouth.astype(str).str.upper().str.startswith("S"), -1, 1)
    lon = (cr.LongDeg + cr.LongMin.fillna(0) / 60) * np.where(cr.EastWest.astype(str).str.upper().str.startswith("W"), -1, 1)
    coords = dict(zip(cr.C_Code.astype(str).str.strip(), zip(lat, lon)))
    lg = pd.read_csv(f"{OUT}/fish_languages.csv", dtype={"homeland": str})
    P = get("fish")
    homes = {r.Language: str(r.homeland).split(";") for r in lg.itertuples() if r.Language in set(P.Language)}
    nm = pd.read_parquet(f"{OUT}/fish_names.parquet", columns=["sid", "Language"])
    out.append(placebo_gradient("fish", st, set(zip(nm.sid, nm.Language)), homes, coords))
    # plants: WCVP L3 status, centres = representative points of TDWG L3 polygons
    gj = json.load(open(f"{DATA}/geo/level3.geojson"))
    coords = {}
    for f in gj["features"]:
        pt = shapely.make_valid(shape(f["geometry"])).representative_point()
        coords[f["properties"]["LEVEL3_COD"]] = (pt.y, pt.x)
    d = pd.read_parquet(f"{DATA}/wcvp_distributions.parquet",
                        columns=["plant_name_id", "area_code_l3", "introduced", "location_doubtful"])
    d = d[(d.location_doubtful != 1) & d.area_code_l3.notna()]
    d["sid"] = d.plant_name_id.astype("int64").astype(str)
    d["nat"] = (d.introduced != 1).astype(int)
    d = d.rename(columns={"area_code_l3": "unit"}).groupby(["sid", "unit"]).nat.max().reset_index()
    Pp, langs = plant_present()
    d = d[d.sid.isin(set(Pp.sid))]          # species universe of the plant panel
    homes = {r.Language: r.homeland_l3.split(";") for r in langs.itertuples() if r.Language in set(Pp.Language)}
    nm = pd.read_parquet(f"{OUT}/plant_names.parquet", columns=["sid", "Language"])
    out.append(placebo_gradient("plant", d, set(zip(nm.sid.astype(str), nm.Language)), homes, coords))
    G = pd.concat(out)
    G.to_csv(f"{RES}/G8_placebo_homelands.csv", index=False)
    for study, g in G.groupby("study"):
        pk = g[g.k > 0]
        mr = smf.wls("estimate ~ np.log(median_dist_km)", data=pk, weights=1 / pk.se ** 2).fit()
        add(study, "G8", "WLS of the H1 estimate on log median distance to the placebo homeland (k=1..100)",
            "log_distance", mr.params.iloc[1], mr.bse.iloc[1], p=mr.pvalues.iloc[1], n=len(pk),
            scale="risk difference per log km",
            note=f"true homeland {g.estimate.iloc[0]:.3f}; k=1 {pk.estimate.iloc[0]:.3f}; k=100 {pk.estimate.iloc[-1]:.3f}")


# ------------------------------------------------------------------ G9 lexical elaboration (fishes)
def g9():
    P = get("fish")
    N = P[P.y == 1]
    m = pf.fepois("n_names ~ nat | sid + Language", data=N, vcov={"CRV1": "sid+Language"})
    t = m.tidy().loc["nat"]
    add("fish", "G9", "Poisson FE (species + language) among named rows: number of distinct names", "nat",
        np.exp(t.Estimate), None, np.exp(t["2.5%"]), np.exp(t["97.5%"]), t["Pr(>|t|)"], int(m._N),
        "incidence-rate ratio", f"mean names: native {N[N.nat == 1].n_names.mean():.2f}, "
                                f"introduced {N[N.nat == 0].n_names.mean():.2f}")
    N = N.assign(multi=(N.n_names > 1).astype(int))
    t, m = fe("multi ~ nat | sid + Language", N, "nat")
    add("fish", "G9", "FE LPM among named rows: more than one name", "nat", t.Estimate, t["Std. Error"],
        t["2.5%"], t["97.5%"], t["Pr(>|t|)"], int(m._N), "risk difference")


# ------------------------------------------------------------------ G10 Zipf's law of abbreviation
def g10():
    nm = pd.read_parquet(f"{OUT}/fish_names.parquet", columns=["sid", "Language", "ComName"])
    nm["len"] = nm.ComName.astype(str).str.strip().str.len()
    nm["words"] = nm.ComName.astype(str).str.strip().str.split(r"[\s\-]+").str.len()
    nm = nm[nm.len > 0]                       # a few FishBase records hold an empty name
    a = nm.groupby(["sid", "Language"]).agg(minlen=("len", "min"), minwords=("words", "min")).reset_index()
    P = get("fish").merge(a, on=["sid", "Language"])
    lab_names = {"fish": P}
    pn = pd.read_parquet(f"{OUT}/plant_names.parquet", columns=["sid", "Language", "label"])
    pn["sid"] = pn.sid.astype(str)
    cls = pd.read_parquet(f"{OUT}/plant_names_classified.parquet") if os.path.exists(
        f"{OUT}/plant_names_classified.parquet") else None
    if cls is not None:
        pn = pn.merge(cls[["sid", "Language", "label", "tcls"]], on=["sid", "Language", "label"], how="left")
        pn = pn[pn.tcls != "translit_binomial"]
    pn["len"] = pn.label.astype(str).str.strip().str.len()
    pn["words"] = pn.label.astype(str).str.strip().str.split(r"[\s\-]+").str.len()
    pn = pn[pn.len > 0]
    a = pn.groupby(["sid", "Language"]).agg(minlen=("len", "min"), minwords=("words", "min")).reset_index()
    lab_names["plant"] = get("plant").merge(a, on=["sid", "Language"])
    for study, D in lab_names.items():
        D = D.assign(loglen=np.log(D.minlen), multiword=(D.minwords > 1).astype(int))
        for yv, lab in [("loglen", "log length (characters) of the shortest name"),
                        ("multiword", "shortest name has more than one word")]:
            t, m = fe(f"{yv} ~ nat | sid + Language", D, "nat")
            add(study, "G10", f"FE LPM among named rows: {lab}", "nat", t.Estimate, t["Std. Error"], t["2.5%"],
                t["97.5%"], t["Pr(>|t|)"], int(m._N), "log points" if yv == "loglen" else "risk difference",
                f"means: native {D[D.nat == 1][yv].mean():.3f}, introduced {D[D.nat == 0][yv].mean():.3f}")


# ------------------------------------------------------------------ G11 transliteration-filtered plant H1
def g11():
    pn = pd.read_parquet(f"{OUT}/plant_names.parquet")
    pn["sid"] = pn.sid.astype(str)
    w = pd.read_parquet(f"{DATA}/wcvp_names.parquet", columns=["plant_name_id", "genus", "species"])
    w["sid"] = w.plant_name_id.astype("int64").astype(str)
    pn = pn.merge(w[["sid", "genus", "species"]], on="sid", how="left")
    pn["tcls"] = [classify(l, g, e) for l, g, e in zip(pn.label, pn.genus, pn.species)]
    pn[["sid", "Language", "label", "tcls"]].to_parquet(f"{OUT}/plant_names_classified.parquet")
    share = pn.groupby("Language").tcls.apply(lambda x: (x == "translit_binomial").mean()).rename("share_translit")
    share.reset_index().to_csv(f"{RES}/G11_translit_share_by_language.csv", index=False)
    keep = pn[pn.tcls != "translit_binomial"][["sid", "Language"]].drop_duplicates().assign(y_clean=1)
    P = get("plant").merge(keep, on=["sid", "Language"], how="left")
    P["y_clean"] = P.y_clean.fillna(0).astype(int)
    print("labels classified translit_binomial:", (pn.tcls == "translit_binomial").mean().round(4),
          "named rows lost:", int(P.y.sum() - P.y_clean.sum()))
    t, m = fe("y_clean ~ nat | sid + Language", P, "nat")
    add("plant", "G11", "H1 FE LPM, outcome without transliterated binomials", "nat", t.Estimate, t["Std. Error"],
        t["2.5%"], t["97.5%"], t["Pr(>|t|)"], int(m._N), "risk difference",
        f"{(pn.tcls == 'translit_binomial').mean():.1%} of labels removed; named rate native "
        f"{P[P.nat == 1].y_clean.mean():.3f} vs introduced {P[P.nat == 0].y_clean.mean():.3f}")
    S = P[P.groupby("sid").nat.transform("nunique") > 1]
    cl = exact_clogit(S, "y_clean", ["nat"], "sid", lang_fe="Language")
    r = cl.set_index("term").loc["nat"]
    add("plant", "G11", "H1 exact conditional logit, outcome without transliterated binomials", "nat", r.OR, None,
        r.OR_low, r.OR_high, r.p, cl.attrs["n"], "odds ratio", f"{cl.attrs['n_strata']} strata")
    DATASETS["plant"] = P


# ------------------------------------------------------------------ G12 American origin (plants)
def g12():
    P, langs = plant_present()
    d = pd.read_parquet(f"{DATA}/wcvp_distributions.parquet",
                        columns=["plant_name_id", "continent_code_l1", "area_code_l3", "introduced", "location_doubtful"])
    d = d[(d.location_doubtful != 1)]
    d["sid"] = d.plant_name_id.astype("int64").astype(str)
    nc = d[d.introduced != 1].groupby("sid").continent_code_l1.apply(lambda x: set(x.dropna().astype(int)))
    am = {s: int(bool(c) and c <= {7, 8}) for s, c in nc.items()}
    anyam = {s: int(bool(c & {7, 8})) for s, c in nc.items()}
    l3c = d.dropna(subset=["continent_code_l1"]).drop_duplicates("area_code_l3").set_index("area_code_l3") \
        .continent_code_l1.astype(int).to_dict()
    home_am = {r.Language: int(all(l3c.get(u) in (7, 8) for u in r.homeland_l3.split(";"))) for r in langs.itertuples()}
    I = P[(P.nat == 0) & P.sid.isin(nc.index)].copy()
    I["american_only"] = I.sid.map(am)
    I["any_american"] = I.sid.map(anyam)
    I["home_americas"] = I.Language.map(home_am)
    I["lrange"] = np.log(I.n_native_l3)
    print(I.groupby(["home_americas", "american_only"]).y.agg(["size", "mean"]))
    ow = I[I.home_americas == 0]
    m = smf.ols("y ~ american_only + C(lifeform) + lrange + C(Language)", data=ow).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(ow.family)[0]})
    add("plant", "G12", "Old-World homelands, introduced rows: LPM on American-only origin (+ life form, log native "
        "range, language FE; SE by family)", "american_only", m.params["american_only"], m.bse["american_only"],
        p=m.pvalues["american_only"], n=int(m.nobs), scale="risk difference",
        note=f"raw rates {ow[ow.american_only == 1].y.mean():.3f} (American) vs {ow[ow.american_only == 0].y.mean():.3f}")
    m = smf.ols("y ~ american_only * home_americas + C(lifeform) + lrange + C(Language)", data=I).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(I.family)[0]})
    term = "american_only:home_americas"
    add("plant", "G12", "interaction: American origin x New-World homeland (introduced rows)", term,
        m.params[term], m.bse[term], p=m.pvalues[term], n=int(m.nobs), scale="risk difference",
        note=f"{I[I.home_americas == 1].Language.nunique()} New-World-homeland languages")
    ex = ow[(ow.any_american == 0) | (ow.american_only == 1)]
    m = smf.ols("y ~ american_only + C(lifeform) + lrange + C(Language)", data=ex).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(ex.family)[0]})
    add("plant", "G12", "sensitivity: species native both in and outside the Americas dropped", "american_only",
        m.params["american_only"], m.bse["american_only"], p=m.pvalues["american_only"], n=int(m.nobs),
        scale="risk difference")


# ------------------------------------------------------------------ G13 specification curve
def g13():
    rows = []

    def run(study, spec, d, yv, est):
        try:
            if est == "LPM":
                t, m = fe(f"{yv} ~ nat | sid + Language", d, "nat")
                rows.append(dict(study=study, **spec, outcome=yv, estimator=est, estimate=t.Estimate, lo=t["2.5%"],
                                 hi=t["97.5%"], p=t["Pr(>|t|)"], n=int(m._N)))
            else:
                m = pf.feglm(f"{yv} ~ nat | sid + Language", data=d, family="logit", vcov={"CRV1": "sid+Language"})
                t = m.tidy().loc["nat"]
                rows.append(dict(study=study, **spec, outcome=yv, estimator=est, estimate=t.Estimate, lo=t["2.5%"],
                                 hi=t["97.5%"], p=t["Pr(>|t|)"], n=int(m._N)))
            print(rows[-1], flush=True)
        except Exception as e:
            print("spec failed", study, spec, yv, est, e)

    for homeland, out in [("historical", OUT), ("current", OUT_CUR)]:
        if not os.path.exists(f"{out}/fish_present.parquet"):
            continue
        P = fish_present(out)
        named = P.groupby("Language").y.sum()
        for thr in [50, 200, 500]:
            d = P[P.Language.map(named) >= thr]
            for yv in ["y", "y_home", "y_indep"]:
                for est in ["LPM", "logit"]:
                    run("fish", dict(homeland=homeland, min_named=thr), d, yv, est)
    P = get("plant")
    if "y_clean" not in P:
        cls = pd.read_parquet(f"{OUT}/plant_names_classified.parquet")
        keep = cls[cls.tcls != "translit_binomial"][["sid", "Language"]].drop_duplicates().assign(y_clean=1)
        P = P.merge(keep, on=["sid", "Language"], how="left")
        P["y_clean"] = P.y_clean.fillna(0).astype(int)
    P["y_noloan"] = ((P.y == 1) & (P.loan_any.fillna(0) == 0)).astype(int)
    named = P.groupby("Language").y.sum()
    for sample in ["all species", "species with a Wikidata item"]:
        base = P if sample == "all species" else P[P.has_qid == 1]
        for thr in [50, 200, 500]:
            d = base[base.Language.map(named) >= thr]
            for yv in ["y", "y_clean", "y_noloan"]:
                for est in ["LPM", "logit"]:
                    run("plant", dict(homeland=sample, min_named=thr), d, yv, est)
    R = pd.DataFrame(rows)
    R.to_csv(f"{RES}/G13_specification_curve.csv", index=False)
    for study, g in R.groupby("study"):
        sig = ((g.p < 0.05) & (g.estimate > 0)).mean()
        for est, gg in g.groupby("estimator"):
            add(study, "G13", f"specification curve ({len(gg)} {est} specifications)", "median estimate",
                float(gg.estimate.median()), None, float(gg.estimate.min()), float(gg.estimate.max()), None, len(gg),
                "risk difference" if est == "LPM" else "log odds",
                f"{((gg.p < .05) & (gg.estimate > 0)).mean():.0%} positive and p<.05; range in CI columns")
        print(study, "share significant positive", sig)


FUN = dict(G1=g1, G2=g2, G6=g6, G7=g7, G8=g8, G9=g9, G10=g10, G11=g11, G12=g12, G13=g13)
for t in TESTS:
    print(f"\n######## {t}", flush=True)
    FUN[t]()
    fn = f"{RES}/extra_tests_raw.csv"
    new = pd.DataFrame(results)
    if os.path.exists(fn):
        old = pd.read_csv(fn)
        old = old[~old.test.isin(new.test.unique()) | ~old.study.isin(new.study.unique())]
        new = pd.concat([old, new], ignore_index=True)
    new.to_csv(fn, index=False)
    results.clear()
