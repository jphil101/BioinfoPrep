"""India state-level models (PREREGISTRATION_ADDENDUM.md, Part A: I1-I11 and sensitivities).

Usage: python 13_india_models.py     (reads $OUT_DIR/india_{fish,plant}.parquet)
Writes $RES_DIR/india_results_raw.csv, india_languages.csv, india_placebo_states.csv,
       india_distance_bins.csv, india_marker_examples.csv
"""
import os
import re
import sys
import warnings

import numpy as np
import pandas as pd
import pyfixest as pf
import statsmodels.formula.api as smf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stats_utils import exact_clogit, permutation_within, wild_cluster_boot  # noqa: E402

warnings.filterwarnings("ignore")
OUT = os.environ.get("OUT_DIR", "results")
RES = os.environ.get("RES_DIR", "results")
N_PERM = int(os.environ.get("N_PERM", 2000))
MIN_NAMED = int(os.environ.get("MIN_NAMED", 20))
HERE = os.path.dirname(os.path.abspath(__file__))

cfg = pd.read_csv(os.path.join(HERE, "..", "config", "india_language_states.csv"))
ROLE = cfg.set_index("code").role.to_dict()
HOME = {r.code: r.states.split(";") for r in cfg.itertuples() if isinstance(r.states, str)}
HOME_L3 = {r.code: set(r.wcvp_l3.split(";")) for r in cfg.itertuples() if isinstance(r.wcvp_l3, str)}
sdist = pd.read_csv(f"{OUT}/india_state_dist.csv", header=[0, 1], index_col=0)
cdist = sdist["centroid_km"]
L3_OF = {**{s: "IND" for s in "AP BR CH CT DH DL GA GJ HR JH KA KL MP MH OR PB PY RJ TN TG UP WB".split()},
         **{s: "ASS" for s in "AS MN ML MZ NL TR".split()}, **{s: "EHM" for s in "AR SK".split()},
         **{s: "WHM" for s in "HP JK LA UT".split()}, "AN": "AND", "LD": "LDV"}

results = []


def add(study, hyp, model, term, est, se=None, lo=None, hi=None, p=None, n=None, scale="", note=""):
    if se is not None and lo is None:
        lo, hi = est - 1.96 * se, est + 1.96 * se
    results.append(dict(study=study, hypothesis=hyp, model=model, term=term, estimate=est, se=se,
                        ci_low=lo, ci_high=hi, p=p, n=n, scale=scale, note=note))
    print(f"[{study} {hyp}] {model} {term}: {est:.4f} [{lo if lo is None else round(lo, 4)}, "
          f"{hi if hi is None else round(hi, 4)}] p={p if p is None else f'{p:.3g}'} n={n} {note}", flush=True)


def feols(study, hyp, model, fml, data, term, vcov=None, note=""):
    m = pf.feols(fml, data=data, vcov=vcov or {"CRV1": "sid+Language"})
    t = m.tidy().loc[term]
    add(study, hyp, model, term, t["Estimate"], t["Std. Error"], t["2.5%"], t["97.5%"], t["Pr(>|t|)"],
        int(m._N), "risk difference", note)
    return m


def classes(d):
    nat = d.status_home == "native"
    intro = d.status_home == "introduced"
    d["NS"] = (nat & (d.rec == 1)).astype(int)
    d["IS"] = (intro & (d.rec == 1)).astype(int)
    d["NE"] = ((nat & (d.rec == 0)) | (d.status_home == "native_elsewhere")).astype(int)
    d["IE"] = ((intro & (d.rec == 0)) | (d.status_home == "introduced_elsewhere")).astype(int)
    assert (d[["NS", "IS", "NE", "IE"]].sum(1) == 1).all()
    d["cls"] = np.select([d.NS == 1, d.IS == 1, d.NE == 1], ["NS", "IS", "NE"], "IE")
    return d


def load(taxon):
    d = pd.read_parquet(f"{OUT}/india_{taxon}.parquet")
    d["sid"] = d.sid.astype(str)
    d["role"] = d.Language.map(ROLE)
    named = d.groupby("Language").y.sum()
    d["n_named_lang"] = d.Language.map(named)
    return classes(d)


def select(d, roles=("state", "regional", "link"), min_named=MIN_NAMED, drop=()):
    keep = d.role.isin(roles) & (d.n_named_lang >= min_named) & ~d.Language.isin(drop)
    return d[keep].copy()


lang_rows = []
for taxon in ["fish", "plant"]:
    D0 = load(taxon)
    D = select(D0)
    study = f"India {taxon}"
    print(f"\n=========== {study}: {D.Language.nunique()} languages, {D.sid.nunique()} species, {len(D)} rows")
    print(sorted(D.Language.unique()))
    lt = D.groupby("Language").agg(n_named=("y", "sum"), n_NS=("NS", "sum"), n_IS=("IS", "sum"),
                                   n_NE=("NE", "sum"), n_IE=("IE", "sum")).reset_index()
    for c in ["NS", "IS", "NE", "IE"]:
        lt[f"rate_{c}"] = lt.Language.map(D[D[c] == 1].groupby("Language").y.mean())
    lt["taxon"] = taxon
    lt["role"] = lt.Language.map(ROLE)
    lang_rows.append(lt)
    desc = D.groupby("cls").y.agg(rows="size", named="sum", rate="mean")
    print(desc)
    for c, r in desc.iterrows():
        add(study, "descriptive", f"raw naming rate, class {c}", "rate", r.rate, n=int(r.rows), scale="proportion")

    # ---------------------------------------------------------------- I1 (primary)
    feols(study, "I1", "two-way FE LPM, SE two-way clustered (species, language)", "y ~ NS | sid + Language", D, "NS")
    feols(study, "I1", "two-way FE LPM, SE clustered by species", "y ~ NS | sid + Language", D, "NS",
          vcov={"CRV1": "sid"})
    feols(study, "I1", "two-way FE LPM, SE clustered by language", "y ~ NS | sid + Language", D, "NS",
          vcov={"CRV1": "Language"})
    for hyp_, sub_ in [("I1", D), ("I3", D[(D.NS == 1) | (D.NE == 1)])]:
        tb, pb, nb = wild_cluster_boot(sub_, "y", "NS", ["sid", "Language"], "Language",
                                       reps=int(os.environ.get("N_WILD", 1999)), seed=11)
        add(study, hyp_, f"wild cluster restricted bootstrap-t by language (Webb weights, {nb} draws)", "NS",
            tb, None, None, None, pb, len(sub_), "t statistic",
            f"{sub_.Language.nunique()} language clusters; few-cluster-robust p-value")
    vary = D.groupby("sid").NS.transform("nunique") > 1
    S = D[vary]
    obs, null, pperm = permutation_within(S, "y", "NS", "sid", "Language", n_perm=N_PERM, seed=7)
    add(study, "I1", f"within-species permutation ({N_PERM}), FE LPM on species whose NS status varies", "NS",
        obs, None, float(np.quantile(null, .025)), float(np.quantile(null, .975)), pperm, len(S),
        "risk difference", "CI = permutation null 95% range")
    try:
        cl = exact_clogit(S, "y", ["NS"], "sid", lang_fe="Language")
        r = cl.set_index("term").loc["NS"]
        add(study, "I1", "exact conditional logit (species strata) + language FE", "NS", r.OR, None, r.OR_low,
            r.OR_high, r.p, cl.attrs["n"], "odds ratio", f"{cl.attrs['n_strata']} informative strata")
    except Exception as e:  # pragma: no cover
        print("clogit failed", e)
    m = pf.feglm("y ~ NS | sid + Language", data=D, family="logit", vcov={"CRV1": "sid"})
    t = m.tidy().loc["NS"]
    add(study, "I1", "FE logit (species + language), SE clustered by species", "NS", np.exp(t["Estimate"]),
        None, np.exp(t["2.5%"]), np.exp(t["97.5%"]), t["Pr(>|t|)"], int(m._N), "odds ratio")

    # per-language within-species NS effects (species FE shared across Indian languages)
    m = pf.feols("y ~ i(Language, NS) | sid + Language", data=D, vcov={"CRV1": "sid"})
    t = m.tidy()
    t = t[t.index.str.contains("Language::")]
    pe = pd.DataFrame({"Language": t.index.str.extract(r"Language::(.+):NS")[0].values,
                       "NS_effect": t.Estimate.values, "NS_lo": t["2.5%"].values, "NS_hi": t["97.5%"].values,
                       "NS_p": t["Pr(>|t|)"].values})
    lang_rows[-1] = lang_rows[-1].merge(pe, on="Language", how="left")

    # ---------------------------------------------------------------- I2-I4
    for hyp, a, b in [("I2", "NS", "IS"), ("I3", "NS", "NE"), ("I4", "IS", "IE")]:
        sub = D[(D[a] == 1) | (D[b] == 1)]
        if sub[a].sum() == 0 or sub[b].sum() == 0:
            continue
        nv = (sub.groupby("sid")[a].transform("nunique") > 1).groupby(sub.sid).first().sum()
        try:
            feols(study, hyp, f"two-way FE LPM on {a} + {b} rows", f"y ~ {a} | sid + Language", sub, a,
                  note=f"{nv} species with both classes")
        except Exception as e:
            print(hyp, "failed", e)

    # ---------------------------------------------------------------- I5 dose-response and distance
    NS = D[D.NS == 1].assign(lrec=lambda x: np.log1p(x.n_rec))
    feols(study, "I5a", "FE LPM within NS rows: log(1 + records in homeland)", "y ~ lrec | sid + Language", NS, "lrec")
    NE = D[(D.NE == 1) & D.dist_km.notna()].copy()
    NE["ldist"] = np.log(NE.dist_km.clip(lower=1))
    feols(study, "I5b", "FE LPM within NE rows: log distance (km) to the nearest record", "y ~ ldist | sid + Language",
          NE, "ldist")
    # descriptive distance gradient over all native rows
    N = D[(D.NS == 1) | (D.NE == 1)].copy()
    # NE rows at distance 0 have their nearest record in an adjacent state placed by
    # stateProvince text (state-to-state edge distance); they belong to "<100", not "in state".
    N["dbin"] = pd.cut(N.dist_km.fillna(1e9), [-1, 100, 250, 500, 1000, 2000, 1e10],
                       labels=["<100", "100-250", "250-500", "500-1000", "1000-2000", ">2000 / none"])
    N["dbin"] = N.dbin.cat.add_categories(["in state"]).cat.reorder_categories(
        ["in state", "<100", "100-250", "250-500", "500-1000", "1000-2000", ">2000 / none"])
    N.loc[N.NS == 1, "dbin"] = "in state"
    db = N.groupby("dbin", observed=True).y.agg(rows="size", rate="mean").reset_index()
    db["taxon"] = taxon
    m = pf.feols("y ~ C(dbin, contr.treatment(base='>2000 / none')) | sid + Language", data=N,
                 vcov={"CRV1": "sid+Language"})
    tt = m.tidy()
    db["fe_vs_far"] = db.dbin.astype(str).map(
        {k.split("]")[0].split("T.")[-1]: v for k, v in tt.Estimate.items()}).fillna(0)
    lab_ci = {k.split("]")[0].split("T.")[-1]: (lo, hi) for k, lo, hi in zip(tt.index, tt["2.5%"], tt["97.5%"])}
    db["fe_lo"] = db.dbin.astype(str).map(lambda k: lab_ci.get(k, (0, 0))[0])
    db["fe_hi"] = db.dbin.astype(str).map(lambda k: lab_ci.get(k, (0, 0))[1])
    db.to_csv(f"{RES}/india_{taxon}_distance_bins.csv", index=False)
    print(db)

    # ---------------------------------------------------------------- I6 placebo homelands
    srec = pd.read_parquet(f"{OUT}/india_{taxon}_state.parquet")
    key = "SpecCode" if taxon == "fish" else "sid"
    srec["sid"] = ("FB:" + srec.SpecCode.astype(int).astype(str)) if taxon == "fish" else srec.sid.astype(str)
    recset = set(zip(srec.sid, srec.state))
    if taxon == "fish":
        st_nat = D.drop_duplicates("sid").set_index("sid").status_india.to_dict()
        fbst = srec.dropna(subset=["fb_state_status"]).set_index(["sid", "state"]).fb_state_status.to_dict()
    else:
        wd = pd.read_parquet(os.environ.get("DATA_DIR", "data") + "/wcvp_distributions.parquet",
                             columns=["plant_name_id", "area_code_l3", "introduced", "location_doubtful"])
        wd = wd[(wd.location_doubtful != 1) & wd.area_code_l3.isin(set(L3_OF.values()) | {"NCB"})]
        wd["sid"] = wd.plant_name_id.astype("int64").astype(str)
        natl3 = set(zip(wd.sid[wd.introduced != 1], wd.area_code_l3[wd.introduced != 1]))
    plac = []
    langs_used = sorted(D.Language.unique())
    for k in range(0, 11):
        rows = []
        for L in langs_used:
            H = HOME[L]
            if k == 0:
                states = H
                dkm = 0.0
            else:
                others = [s for s in cdist.columns if s not in H]
                dd = pd.Series({s: min(cdist.loc[h, s] for h in H) for s in others}).sort_values()
                states = [dd.index[k - 1]]
                dkm = float(dd.iloc[k - 1])
            x = D[D.Language == L][["sid", "Language", "y"]].copy()
            rec = np.array([any((s, j) in recset for j in states) for s in x.sid])
            if taxon == "fish":
                nat = np.array([(fbst.get((s, states[0])) or st_nat.get(s)) == "native" if len(states) == 1
                                else st_nat.get(s) == "native" for s in x.sid])
            else:
                l3s = {L3_OF[j] for j in states}
                nat = np.array([any((s, l) in natl3 for l in l3s) for s in x.sid])
            natind = D[D.Language == L].status_india.values == "native"
            x["NSp"] = (nat & rec).astype(int)
            x = x[(x.NSp == 1) | natind]       # natives of India: NS (placebo) vs the rest
            x["dkm"] = dkm
            rows.append(x)
        X = pd.concat(rows)
        try:
            m = pf.feols("y ~ NSp | sid + Language", data=X, vcov={"CRV1": "sid+Language"})
            t = m.tidy().loc["NSp"]
            plac.append(dict(taxon=taxon, k=k, mean_dist_km=X.groupby("Language").dkm.first().mean(),
                             estimate=t.Estimate, lo=t["2.5%"], hi=t["97.5%"], se=t["Std. Error"], n=int(m._N)))
        except Exception as e:
            print("placebo", k, e)
    pl = pd.DataFrame(plac)
    pl.to_csv(f"{RES}/india_{taxon}_placebo_states.csv", index=False)
    print(pl)
    pk = pl[pl.k > 0]
    w = 1 / pk.se ** 2
    mr = smf.wls("estimate ~ np.log(mean_dist_km)", data=pk, weights=w).fit()
    add(study, "I6", "placebo homelands: WLS of the I3-type estimate on log distance to the placebo state (k=1..10)",
        "log_distance", mr.params.iloc[1], mr.bse.iloc[1], p=mr.pvalues.iloc[1], n=len(pk), scale="risk difference per log km",
        note=f"true-homeland estimate {pl.estimate.iloc[0]:.3f}; nearest-placebo {pk.estimate.iloc[0]:.3f}")
    add(study, "I6", "true homeland minus mean placebo estimate", "difference",
        pl.estimate.iloc[0] - pk.estimate.mean(), None, None, None,
        p=None, n=len(pk), scale="risk difference")

    # ---------------------------------------------------------------- I7 / I8 (fishes)
    if taxon == "fish":
        sub = D[(D.NS == 1) | (D.NE == 1)].copy()
        sub["comm"] = (sub.commercial == "commercial").astype(int)
        sub["dang"] = (sub.danger == "dangerous").astype(int)
        sub["NS_comm"] = sub.NS * sub.comm
        sub["NS_dang"] = sub.NS * sub.dang
        feols(study, "I7", "NS x commercial interaction (NS + NE rows), species + language FE",
              "y ~ NS + NS_comm | sid + Language", sub, "NS_comm")
        feols(study, "I8", "NS x dangerous interaction (NS + NE rows), species + language FE",
              "y ~ NS + NS_dang | sid + Language", sub, "NS_dang")

    # ---------------------------------------------------------------- I10 American origin (plants)
    if taxon == "plant":
        intro = D[(D.status_india == "introduced") & (D.has_native_range == 1)].copy()
        intro["lrange"] = np.log(intro.n_l3_total)
        m = smf.ols("y ~ american_only + C(lifeform) + lrange + C(Language)", data=intro).fit(
            cov_type="cluster", cov_kwds={"groups": pd.factorize(intro.family)[0]})
        add(study, "I10", "LPM among species introduced to India: American-only native range; life form, log range, "
            "language FE; SE clustered by family", "american_only", m.params["american_only"], m.bse["american_only"],
            p=m.pvalues["american_only"], n=int(m.nobs), scale="risk difference",
            note=f"{intro[intro.american_only == 1].sid.nunique()} American vs "
                 f"{intro[intro.american_only == 0].sid.nunique()} other introduced species")
        lab = D[(D.y == 1) | (D.translit_any == 1)].copy()
        lab["intro"] = (lab.status_india == "introduced").astype(int)
        lab["intro_home"] = (lab.status_home != "native").astype(int)
        mh = smf.logit("translit_any ~ intro_home + C(Language)", data=lab).fit(
            disp=0, cov_type="cluster", cov_kwds={"groups": pd.factorize(lab.sid)[0]})
        add(study, "I11-sens", "as I11, exposure = not native to the language's own region", "intro_home",
            np.exp(mh.params["intro_home"]), None, np.exp(mh.conf_int().loc["intro_home", 0]),
            np.exp(mh.conf_int().loc["intro_home", 1]), mh.pvalues["intro_home"], int(mh.nobs), "odds ratio")
        m = smf.logit("translit_any ~ intro + C(Language)", data=lab).fit(disp=0, cov_type="cluster",
                                                                           cov_kwds={"groups": pd.factorize(lab.sid)[0]})
        add(study, "I11", "logit among labelled rows: has a transliterated-binomial label, language FE, SE by species",
            "intro", np.exp(m.params["intro"]), None, np.exp(m.conf_int().loc["intro", 0]),
            np.exp(m.conf_int().loc["intro", 1]), m.pvalues["intro"], int(m.nobs), "odds ratio",
            f"rates {lab[lab.intro == 1].translit_any.mean():.3f} (introduced) vs "
            f"{lab[lab.intro == 0].translit_any.mean():.3f} (native)")

    # ---------------------------------------------------------------- sensitivities for I1 (A4)
    sens = [("A4.1 state-role languages only", select(D0, roles=("state",)), "y", "NS"),
            ("A4.2 Hindi and Urdu dropped", select(D0, drop=("hi", "ur")), "y", "NS"),
            ("A4.3 Nepali added (homeland Sikkim)", select(D0, roles=("state", "regional", "link", "outside")),
             "y", "NS"),
            ("A4.5 outcome y_strict (no loanwords)", D, "y_strict", "NS"),
            ("A4.8 languages with >= 100 named species", select(D0, min_named=100), "y", "NS")]
    for col, lab_ in [("rec_spec", "A4.4 specimens only (no citizen science)"),
                      ("rec_coord", "A4.7 coordinates only (no stateProvince text)")] + \
            ([("rec_nofb", "A4.6 FishBase-derived GBIF datasets dropped")] if taxon == "fish" else []):
        d2 = classes(D0.assign(rec=D0[col]))
        sens.append((lab_, select(d2), "y", "NS"))
    for lab_, d2, yv, x in sens:
        try:
            feols(study, "I1-sens", lab_, f"{yv} ~ {x} | sid + Language", d2, x,
                  note=f"{d2.Language.nunique()} languages")
        except Exception as e:
            print(lab_, "failed", e)

    # ---------------------------------------------------------------- I9 foreignness markers
    MARK = {
        "vilayati": ["विलायत", "बिलायत", "বিলাত", "বিলায়ত", "বিলাহী", "ਵਲੈਤ", "ਵਿਲਾਇਤ", "વિલાયત", "ବିଲାତ", "ولایت", "ولايت"],
        "videshi": ["विदेश", "বিদেশ", "ਵਿਦੇਸ਼", "વિદેશ", "ବିଦେଶ", "விதேச", "വിദേശ", "విదేశ", "ವಿದೇಶ"],
        "seemai": ["சீமை", "ശീമ", "సీమ", "ಸೀಮೆ"],
        "parangi": ["பறங்கி", "பரங்கி", "പറങ്കി", "फिरंग", "ফিরিঙ্গ", "పరంగి", "ಪರಂಗಿ", "ਫ਼ਿਰੰਗ", "ફિરંગ"],
        "angrezi": ["अंग्रेज", "अंगरेज", "ইংরেজ", "আংরেজ", "ஆங்கில", "ഇംഗ്ലീഷ്", "ఆంగ్ల", "ಇಂಗ್ಲಿಷ್", "ਅੰਗਰੇਜ਼",
                    "અંગ્રેજ", "ଇଂରାଜୀ", "انگریز", "इंग्लिश"],
        "china": ["चीनी", "चिनी", "চীনা", "சீன", "ചൈന", "చైనా", "ಚೀನಾ", "ਚੀਨੀ", "ચીની", "ଚୀନ", "چینی"],
        "japan": ["जापान", "জাপান", "ஜப்பான", "ജപ്പാൻ", "జపాన్", "ಜಪಾನ್", "ਜਾਪਾਨ", "જાપાન", "ଜାପାନ", "جاپان"],
        "africa": ["अफ़्रीक", "अफ्रीक", "আফ্রিক", "ஆப்பிரிக்க", "ஆப்ரிக்க", "ആഫ്രിക്ക", "ఆఫ్రిక", "ಆಫ್ರಿಕ", "ਅਫ਼ਰੀਕ",
                   "આફ્રિક", "ଆଫ୍ରିକ", "افریق", "آفریق"],
        "america": ["अमेरिक", "अमरीक", "আমেরিক", "அமெரிக்க", "അമേരിക്ക", "అమెరిక", "ಅಮೆರಿಕ", "ਅਮਰੀਕ", "અમેરિક",
                    "ଆମେରିକ", "امریک"],
        "europe": ["यूरोप", "য়ুরোপ", "ইউরোপ", "ஐரோப்ப", "യൂറോപ്യ", "యూరోప", "ಯುರೋಪ", "ਯੂਰਪ", "યુરોપ", "ୟୁରୋପ", "یورپ"],
    }
    ROMAN = r"\b(vilayat\w*|bilat\w*|bilahi|videsh\w*|bidesh\w*|seemai|seema|cheemai|parangi|parangki|firang\w*|" \
            r"angrez\w*|china|chinese|cheena|japan\w*|afric\w*|americ\w*|europ\w*|thai\w*|bangkok|mozambique|" \
            r"siam\w*|kabuli)\b"
    native_pat = re.compile("|".join(re.escape(w) for ws in MARK.values() for w in ws))
    roman_pat = re.compile(ROMAN)
    named = D[D.y == 1].copy()
    if taxon == "fish":
        txt = named.roman.fillna("")
        named["marker"] = txt.map(lambda s: int(bool(roman_pat.search(s))))
    else:
        named["marker"] = [int(bool(native_pat.search(str(a))) or bool(roman_pat.search(str(b))))
                           for a, b in zip(named.label, named.roman)]
    named["intro"] = (named.status_india == "introduced").astype(int)
    named["intro_home"] = (named.status_home != "native").astype(int)
    ex = named[named.marker == 1][["Language", "sid", "status_india"] +
                                  (["roman"] if taxon == "fish" else ["label", "roman"])].head(400)
    ex.to_csv(f"{RES}/india_{taxon}_marker_examples.csv", index=False)
    rt = named.groupby("intro").marker.agg(["size", "sum", "mean"])
    print("markers:", rt)
    if named.marker.sum() >= 5 and named.intro.sum() > 0:
        m = smf.ols("marker ~ intro + C(Language)", data=named).fit(
            cov_type="cluster", cov_kwds={"groups": pd.factorize(named.sid)[0]})
        add(study, "I9", "LPM among named rows: name carries a foreignness marker, language FE, SE by species",
            "intro", m.params["intro"], m.bse["intro"], p=m.pvalues["intro"], n=int(m.nobs), scale="risk difference",
            note=f"marker rate {rt.loc[1, 'mean'] if 1 in rt.index else float('nan'):.3f} introduced vs "
                 f"{rt.loc[0, 'mean']:.3f} native ({int(named.marker.sum())} marked names)")
        m = smf.ols("marker ~ intro_home + C(Language)", data=named).fit(
            cov_type="cluster", cov_kwds={"groups": pd.factorize(named.sid)[0]})
        add(study, "I9-sens", "as I9, exposure = not native to the language's own region (homeland L3 / state)",
            "intro_home", m.params["intro_home"], m.bse["intro_home"], p=m.pvalues["intro_home"], n=int(m.nobs),
            scale="risk difference", note=f"marker rate {named[named.intro_home == 1].marker.mean():.3f} vs "
                                          f"{named[named.intro_home == 0].marker.mean():.3f}")

pd.concat(lang_rows).to_csv(f"{RES}/india_languages.csv", index=False)
pd.DataFrame(results).to_csv(f"{RES}/india_results_raw.csv", index=False)
print("written", len(results), "rows")
