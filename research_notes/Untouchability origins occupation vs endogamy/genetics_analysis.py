#!/usr/bin/env python3
"""Analysis of published group-level genetic statistics vs theories of untouchability's origin.

Pre-registered in genetics_analysis_plan.md (written before this file).
Run:  python3 -I genetics_analysis.py
Input: genetic_groups.csv  (+ genetics_raw/arunkumar_table2_raw.tsv)
Output: genetics_results_raw.txt, fig_g1_ani_by_caste.png, fig_g2_timing.png, fig_g4_sexbias.png

NOTE ON INTERPRETATION: allele-frequency differences between caste groups record marriage rules,
not biology of rank. Nothing here supports any biological basis for caste, purity or pollution.
"""
import os, sys, csv
import numpy as np, pandas as pd
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
RNG = np.random.default_rng(42)
NPERM, NBOOT = 10000, 10000
out_lines = []
def say(*a):
    s = " ".join(str(x) for x in a)
    print(s); out_lines.append(s)

df = pd.read_csv(os.path.join(HERE, "genetic_groups.csv"))
for c in ["ani_pct","ani_se","min_fst_raw","min_fst_inbr_corrected","drift_D","wrights_F",
          "ibd_score_vs_finns","ibd_rank","fst_rank","drift_rank","census_size","sample_n",
          "y_fst_to_europeans","mtdna_fst_to_europeans","auto_dsw_to_europeans","pathogen_contact_class"]:
    df[c] = pd.to_numeric(df[c], errors="coerce")

say("="*78); say("DATASET"); say("="*78)
say(f"rows: {len(df)}   papers: {df.source_paper.nunique()}")
say(df.groupby("caste_category").size().to_string())
say("\nrows with ANI%:", df.ani_pct.notna().sum(), "| with IBD score:", df.ibd_score_vs_finns.notna().sum(),
    "| with Y+mtDNA:", df.y_fst_to_europeans.notna().sum())

# ----------------------------------------------------------------------------- G1
say("\n"+"="*78); say("G1  SEPARATE-ORIGIN TEST (Risley T3) — |ΔANI%| within- vs between-region"); say("="*78)
a = df[df.ani_pct.notna() & (df.source_paper.str.startswith("Reich"))].copy()
a = a[~a.region_state.str.contains("Pakistan|Sindh", na=False)]          # keep India only
say(f"groups with ANI%: {len(a)}  states: {a.region_state.nunique()}")

pairs = []
idx = a.index.tolist()
for i in range(len(idx)):
    for j in range(i+1, len(idx)):
        r1, r2 = a.loc[idx[i]], a.loc[idx[j]]
        pairs.append(dict(g1=r1.group_label, g2=r2.group_label,
                          same_region=int(r1.region_state == r2.region_state),
                          cat1=r1.caste_category, cat2=r2.caste_category,
                          d=abs(r1.ani_pct - r2.ani_pct)))
P = pd.DataFrame(pairs)
P["sc_sc"]   = ((P.cat1=="sc_dalit") & (P.cat2=="sc_dalit")).astype(int)
P["sc_non"]  = (((P.cat1=="sc_dalit") ^ (P.cat2=="sc_dalit"))).astype(int)

wi = P[P.same_region==1].d; be = P[P.same_region==0].d
say(f"  within-region pairs n={len(wi)} mean|dANI|={wi.mean():.2f}  "
    f"between-region pairs n={len(be)} mean|dANI|={be.mean():.2f}")
obs_region = be.mean() - wi.mean()

# permutation: shuffle the region label across GROUPS (groups are the exchangeable unit)
regions = a.region_state.values.copy()
perm = np.empty(NPERM)
vals = a.ani_pct.values
for k in range(NPERM):
    rp = RNG.permutation(regions)
    dw, db = [], []
    for i in range(len(vals)):
        for j in range(i+1, len(vals)):
            (dw if rp[i]==rp[j] else db).append(abs(vals[i]-vals[j]))
    perm[k] = (np.mean(db) if db else np.nan) - (np.mean(dw) if dw else np.nan)
p_region = (np.sum(np.abs(perm[~np.isnan(perm)]) >= abs(obs_region)) + 1) / (np.sum(~np.isnan(perm)) + 1)
say(f"  observed (between - within) = {obs_region:+.2f} ANI points;  permutation p = {p_region:.4f}")
say("  -> positive means groups from the SAME state are more similar in ancestry than groups from different states")

# SC-SC between-region vs SC-nonSC within-region (the direct Risley contrast)
scsc_be = P[(P.sc_sc==1) & (P.same_region==0)].d
scno_wi = P[(P.sc_non==1) & (P.same_region==1)].d
say(f"\n  Risley contrast: SC-SC across regions n={len(scsc_be)} mean={scsc_be.mean() if len(scsc_be) else float('nan'):.2f}"
    f"  vs  SC-nonSC same region n={len(scno_wi)} mean={scno_wi.mean() if len(scno_wi) else float('nan'):.2f}")
if len(scsc_be) and len(scno_wi):
    diff = scsc_be.mean() - scno_wi.mean()
    u = stats.mannwhitneyu(scsc_be, scno_wi, alternative="two-sided")
    say(f"  difference = {diff:+.2f} ANI points (T3 predicts strongly NEGATIVE);  Mann-Whitney p = {u.pvalue:.4f}")
    from math import comb
    minp = 2.0/comb(len(scsc_be)+len(scno_wi), min(len(scsc_be),len(scno_wi)))
    say(f"  !! n1={len(scsc_be)}, n2={len(scno_wi)} — smallest two-sided p a rank test could ever return "
        f"with these n is {minp:.3f}; treat as DESCRIPTIVE ONLY")
else:
    diff, u = float("nan"), None
    say("  not estimable")

# ANI% by caste category (reproduces Reich's P=0.0025 claim qualitatively)
say("\n  ANI% by caste category (Reich 2009 Table 2 groups):")
for cat, grp in a.groupby("caste_category"):
    say(f"    {cat:<12} n={len(grp):2d}  mean ANI = {grp.ani_pct.mean():.1f}%  range {grp.ani_pct.min():.1f}-{grp.ani_pct.max():.1f}")
upper = a[a.caste_category.isin(["brahmin","other_upper"])].ani_pct
lower = a[a.caste_category.isin(["sc_dalit","middle_obc"])].ani_pct
if len(upper) > 1 and len(lower) > 1:
    uu = stats.mannwhitneyu(upper, lower, alternative="greater")
    say(f"    upper (n={len(upper)}, mean {upper.mean():.1f}%) vs middle+SC (n={len(lower)}, mean {lower.mean():.1f}%): "
        f"one-sided Mann-Whitney p = {uu.pvalue:.4f}")
    p_g1b = uu.pvalue
else:
    p_g1b = np.nan

# ----------------------------------------------------------------------------- G2
say("\n"+"="*78); say("G2  TIMING OF ENDOGAMY ONSET vs TEXTUAL CODIFICATION"); say("="*78)
NSIM = 200000
gen_time = RNG.uniform(25, 32, NSIM)                      # years per generation, declared assumption
gens     = 70 * (1 + RNG.normal(0, 0.15, NSIM))           # Basu 2016: ~70 generations; +-15% ASSUMED SE
years_bp = gens * gen_time                                # before present (sampling ~2010s)
cal      = 2010 - years_bp                                # negative = BCE
q = np.percentile(cal, [2.5, 25, 50, 75, 97.5])
say(f"  Basu et al. 2016 endogamy onset = 70 generations before present")
say(f"  Monte-Carlo calendar date (g~U[25,32] y, 70 gens +-15%): median {q[2]:.0f} CE "
    f"(50% CI {q[1]:.0f} to {q[3]:.0f}; 95% CI {q[0]:.0f} to {q[4]:.0f})   [negative = BCE]")
anchors = {"Dharmasutras c.300 BCE": -300, "Manusmrti c.150 CE": 150, "Faxian's eyewitness report c.400 CE": 400}
for name, yr in anchors.items():
    say(f"    P(onset BEFORE {name}) = {np.mean(cal < yr):.3f}    P(after) = {np.mean(cal >= yr):.3f}")
say("  Moorjani et al. 2013 ANI-ASI admixture range: 1,900-4,200 years ago = 110 BCE to 2190 BCE (sampling ~2010)")
say("  Arunkumar et al. 2012 (Tamil Nadu, Y-chromosome BATWING): stratification 6-4 kya; no detectable")
say("    admixture across groups in the last ~3 kya")
say("  Narasimhan et al. 2019: Kalash ANI admixture 110 +- 12 generations (DATES)")
say("  NOTE: 70 generations is an onset of ENDOGAMY (cessation of mixing); 1,900-4,200 ya is the")
say("    ANI-ASI MIXTURE epoch. They are different events: mixing happened, then stopped.")

# ----------------------------------------------------------------------------- G3
say("\n"+"="*78); say("G3  FOUNDER-EVENT (IBD) STRENGTH BY CASTE CATEGORY / PATHOGEN CONTACT"); say("="*78)
n = df[df.ibd_score_vs_finns.notna()].copy()
say(f"  N groups with IBD score = {len(n)}  (Nakatsuka 2017 Table 1)")
say("  !! SELECTION: Table 1 lists ONLY groups with census >1M AND IBD score above both Finns and")
say("     Ashkenazi Jews. Conditioning on a high IBD score makes this NOT a valid test of whether")
say("     founder-event strength differs by caste. Full 263-group list (Supp. Table 5) unavailable.")
sc  = n[n.caste_category=="sc_dalit"].ibd_score_vs_finns
non = n[n.caste_category!="sc_dalit"].ibd_score_vs_finns
say(f"  SC-Dalit groups in Table 1: {len(sc)}  ({', '.join(n[n.caste_category=='sc_dalit'].group_label)})")
if len(sc) >= 1:
    say(f"    SC median {np.median(sc):.2f}  vs non-SC median {np.median(non):.2f} (n={len(non)})")
if len(sc) >= 3:
    p_g3a = stats.mannwhitneyu(sc, non, alternative="two-sided").pvalue
    say(f"    Mann-Whitney p = {p_g3a:.4f}")
else:
    p_g3a = np.nan
    from math import comb
    say(f"    NOT ESTIMABLE: with n1={len(sc)}, n2={len(non)} the smallest two-sided p a rank test could return is "
        f"{2.0/comb(len(n), max(1,len(sc))):.3f}; no test performed (pre-registered rule).")
pc = n[n.pathogen_contact_class.notna()]
hi = pc[pc.pathogen_contact_class >= 1].ibd_score_vs_finns; lo = pc[pc.pathogen_contact_class == 0].ibd_score_vs_finns
say(f"  pathogen-contact >=1: n={len(hi)}   contact 0: n={len(lo)}")
p_g3b = stats.mannwhitneyu(hi, lo, alternative="two-sided").pvalue if len(hi) >= 3 and len(lo) >= 3 else np.nan
say(f"    {'Mann-Whitney p = %.4f' % p_g3b if not np.isnan(p_g3b) else 'NOT ESTIMABLE (pre-registered rule: need n>=3 per arm)'}")
say("  Minimum detectable effect: with n1=1-2 vs n2=12-13, even a 10-fold difference in IBD score")
say("    cannot reach p<0.05 in a rank test. Any null result here is a statement about the data, not the world.")
# Reich-based proxy: group-specific drift D and Wright's F by caste category (all 18 Cline groups)
say("\n  PROXY (better powered): group-specific drift D from Reich 2009 Table 2, all Cline groups")
dd = df[df.drift_D.notna() & df.source_paper.str.startswith("Reich")]
for cat, grp in dd.groupby("caste_category"):
    say(f"    {cat:<12} n={len(grp):2d}  median D = {np.median(grp.drift_D):.4f}")
sc_d  = dd[dd.caste_category=="sc_dalit"].drift_D; non_d = dd[dd.caste_category!="sc_dalit"].drift_D
p_g3c = stats.mannwhitneyu(sc_d, non_d, alternative="two-sided").pvalue if len(sc_d) >= 3 else np.nan
say(f"    SC (n={len(sc_d)}) vs rest (n={len(non_d)}): "
    f"{'p = %.4f' % p_g3c if not np.isnan(p_g3c) else 'not estimable, n<3'}")

# ----------------------------------------------------------------------------- G4
say("\n"+"="*78); say("G4  SEX-BIASED GENE FLOW (anuloma hypergamy)"); say("="*78)
w = df[df.y_fst_to_europeans.notna()].copy()
say(f"  N rank-aggregated units = {len(w)} (Watkins 2008 Table 6; POOLED units, not jatis)")
say(w[["group_label","region_state","caste_category","y_fst_to_europeans","mtdna_fst_to_europeans",
       "auto_dsw_to_europeans"]].to_string(index=False))
rank_map = {"brahmin":1,"other_upper":1,"middle_obc":2,"sc_dalit":3}
w["rank"] = w.caste_category.map(rank_map)
for col, lab in [("y_fst_to_europeans","Y"),("mtdna_fst_to_europeans","mtDNA"),("auto_dsw_to_europeans","autosomal")]:
    rho, p = stats.spearmanr(w["rank"], w[col])
    say(f"  Spearman(rank, distance to Europeans) on {lab:<10} rho = {rho:+.3f}  p = {p:.4f}  (n={len(w)})")
say("  (positive rho = lower-ranked groups are genetically further from West Eurasians)")
# within-state lower/upper ratio
say("\n  Lower-vs-upper distance ratio within each state:")
for st, tag in [("Tamil Nadu","Tamil"), ("Andhra Pradesh","Andhra")]:
    sub = w[w.group_label.str.startswith(tag)]
    up = sub[sub["rank"]==1]; lw = sub[sub["rank"]==3]
    if len(up) and len(lw):
        say(f"    {tag}: Y lower/upper = {lw.y_fst_to_europeans.mean()/up.y_fst_to_europeans.mean():.2f}x   "
            f"mtDNA = {lw.mtdna_fst_to_europeans.mean()/up.mtdna_fst_to_europeans.mean():.2f}x   "
            f"autosomal = {lw.auto_dsw_to_europeans.mean()/up.auto_dsw_to_europeans.mean():.2f}x")
try:
    wil = stats.wilcoxon(w.y_fst_to_europeans, w.mtdna_fst_to_europeans)
    p_g4 = wil.pvalue
    say(f"\n  Wilcoxon signed-rank, Y vs mtDNA distance to Europeans across the 7 units: p = {p_g4:.4f}")
    say(f"    mean Y = {w.y_fst_to_europeans.mean():.3f}  mean mtDNA = {w.mtdna_fst_to_europeans.mean():.3f}")
except Exception as e:
    p_g4 = np.nan; say("  Wilcoxon failed:", e)
say("  CONFOUND (pre-declared): Y effective population size is ~1/4 of autosomal, so Y FST is inflated by drift")
say("    regardless of any social process. Only the DIRECTION of the rank correlation is interpretable.")
say("  Published values quoted for context (Watkins Table 9, Spearman rho of distance with caste rank,")
say("    Tamil-speaking castes): Y = 0.26, mtDNA = 0.10, 45 autosomal STRs = 0.06 (all p<0.01).")
say("  Watkins Table 7 AMOVA among-caste variance: Y 5.06%, mtDNA 2.41%, autosomal STRs 0.85%.")

# ----------------------------------------------------------------------------- multiple testing
say("\n"+"="*78); say("MULTIPLE TESTING (Holm-Bonferroni over the pre-registered primary family)"); say("="*78)
fam = {"G1 region permutation": p_region, "G1b upper-vs-lower ANI": p_g1b,
       "G3a IBD by caste": p_g3a, "G3b IBD by pathogen contact": p_g3b, "G4 Y vs mtDNA": p_g4}
ok = {k: v for k, v in fam.items() if v is not None and not (isinstance(v, float) and np.isnan(v))}
m = len(ok)
for i, (k, v) in enumerate(sorted(ok.items(), key=lambda kv: kv[1])):
    adj = min(1.0, v * (m - i))
    say(f"  {k:<32} raw p = {v:.4f}   Holm-adjusted = {adj:.4f}   {'SIGNIFICANT' if adj < 0.05 else 'n.s.'}")
for k, v in fam.items():
    if k not in ok: say(f"  {k:<32} NOT ESTIMABLE (reported as a data gap, not as a null result)")

# ----------------------------------------------------------------------------- figures
fig, ax = plt.subplots(1, 2, figsize=(11, 4.4))
order = ["brahmin","other_upper","middle_obc","sc_dalit","st_tribal"]
dat = [a[a.caste_category==c].ani_pct.dropna().values for c in order]
ax[0].boxplot([d for d in dat if len(d)], tick_labels=[c for c, d in zip(order, dat) if len(d)], widths=.55)
for i, (c, d) in enumerate([(c, d) for c, d in zip(order, dat) if len(d)]):
    ax[0].scatter(np.full(len(d), i+1) + RNG.normal(0, .05, len(d)), d, s=22, zorder=3)
ax[0].set_ylabel("ANI ancestry (%)"); ax[0].set_title("ANI ancestry by caste category\n(Reich 2009 Table 2, n=" + str(len(a)) + " groups)")
ax[0].tick_params(axis="x", rotation=25)
for st, mk in [("Andhra Pradesh","o"), ("Uttar Pradesh","s")]:
    s = a[a.region_state==st]
    ax[1].scatter(s.caste_category.map({"brahmin":1,"other_upper":1.1,"middle_obc":2,"sc_dalit":3,"st_tribal":4}),
                  s.ani_pct, marker=mk, s=60, label=st)
ax[1].set_xticks([1.05,2,3,4]); ax[1].set_xticklabels(["upper","middle/OBC","SC","ST"])
ax[1].set_ylabel("ANI ancestry (%)"); ax[1].legend(fontsize=8)
ax[1].set_title("Within-state gradient\n(region, not rank, sets the baseline)")
fig.tight_layout(); fig.savefig(os.path.join(HERE, "fig_g1_ani_by_caste.png"), dpi=140); plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 4))
ax.hist(cal, bins=120, color="#4C78A8", alpha=.85)
for name, yr in anchors.items():
    ax.axvline(yr, color="#B6462A", ls="--", lw=1.3)
    ax.text(yr, ax.get_ylim()[1]*.92, " "+name.split(" c.")[0], rotation=90, fontsize=7, va="top", color="#B6462A")
ax.set_xlabel("calendar year (negative = BCE)"); ax.set_ylabel("Monte-Carlo draws")
ax.set_title("Endogamy onset: 70 generations (Basu 2016) with generation-time uncertainty propagated")
fig.tight_layout(); fig.savefig(os.path.join(HERE, "fig_g2_timing.png"), dpi=140); plt.close(fig)

fig, ax = plt.subplots(figsize=(7, 4.2))
x = np.arange(len(w)); ww = .27
ax.bar(x-ww, w.y_fst_to_europeans, ww, label="Y (paternal)")
ax.bar(x,    w.mtdna_fst_to_europeans, ww, label="mtDNA (maternal)")
ax.bar(x+ww, w.auto_dsw_to_europeans*40, ww, label="autosomal STR (DSW x40)")
ax.set_xticks(x); ax.set_xticklabels(w.group_label, rotation=30, ha="right", fontsize=8)
ax.set_ylabel("genetic distance to Europeans"); ax.legend(fontsize=8)
ax.set_title("Sex-biased gene flow by caste rank (Watkins 2008 Table 6; pooled rank units)")
fig.tight_layout(); fig.savefig(os.path.join(HERE, "fig_g4_sexbias.png"), dpi=140); plt.close(fig)

with open(os.path.join(HERE, "genetics_results_raw.txt"), "w") as f:
    f.write("\n".join(out_lines) + "\n")
print("\n[written] genetics_results_raw.txt + 3 figures")
