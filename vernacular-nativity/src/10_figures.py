"""Static figures for the report (PNG, light surface)."""
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

RES = os.environ.get("RES_DIR", "results")
FIG = os.path.join(RES, "figures")
os.makedirs(FIG, exist_ok=True)

TEXT, TEXT2, GRID, SURF = "#191919", "#666666", "#e6e6e6", "#ffffff"
FISH, PLANT = "#257de0", "#f47230"          # categorical slots 1 and 2
NATIVE, INTRO = "#257de0", "#f47230"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "text.color": TEXT, "axes.labelcolor": TEXT2,
    "axes.edgecolor": GRID, "xtick.color": TEXT2, "ytick.color": TEXT2, "axes.grid": True,
    "grid.color": GRID, "grid.linewidth": 0.8, "axes.spines.top": False, "axes.spines.right": False,
    "axes.spines.left": False, "figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.dpi": 200,
    "axes.titleweight": "bold", "axes.titlesize": 11, "axes.titlelocation": "left",
})


def save(fig, name):
    fig.savefig(os.path.join(FIG, name), bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------- Fig 1: raw vs within-species
def raw_diff(path):
    d = pd.read_csv(path).set_index("status")
    p1, n1 = d.loc["native", "rate"], d.loc["native", "rows"]
    p0, n0 = d.loc["introduced", "rate"], d.loc["introduced", "rows"]
    se = np.sqrt(p1 * (1 - p1) / n1 + p0 * (1 - p0) / n0)
    return p1 - p0, se


fr = pd.read_csv(f"{RES}/fish_results_raw.csv")
pr = pd.read_csv(f"{RES}/plant_results_raw.csv")
w_f = fr[(fr.hypothesis == "H1") & (fr.model == "two-way FE LPM (all present rows)")].iloc[0]
w_p = pr[(pr.hypothesis == "H1") & (pr.model == "two-way FE LPM (all present rows)")].iloc[0]
rf, sf = raw_diff(f"{RES}/fish_descriptives_present.csv")
rp, sp = raw_diff(f"{RES}/plant_descriptives_present.csv")
rows = [("Fishes & aquatic animals", "Raw comparison", rf, rf - 1.96 * sf, rf + 1.96 * sf, FISH),
        ("Fishes & aquatic animals", "Same species compared\nacross languages", w_f.estimate, w_f.ci_low,
         w_f.ci_high, FISH),
        ("Vascular plants", "Raw comparison", rp, rp - 1.96 * sp, rp + 1.96 * sp, PLANT),
        ("Vascular plants", "Same species compared\nacross languages", w_p.estimate, w_p.ci_low,
         w_p.ci_high, PLANT)]
fig, ax = plt.subplots(figsize=(7.2, 3.4))
ys = [3.6, 2.8, 1.2, 0.4]
for y, (study, lab, e, lo, hi, c) in zip(ys, rows):
    ax.plot([lo * 100, hi * 100], [y, y], color=c, lw=2, solid_capstyle="round")
    ax.plot(e * 100, y, "o", ms=8, color=c, mec=SURF, mew=2, zorder=3)
    ax.text(e * 100 + (1.2 if e > 0 else -1.2), y + 0.22, f"{e * 100:+.1f} pp", ha="left" if e > 0 else "right",
            va="bottom", fontsize=9, color=TEXT)
ax.set_yticks(ys, [r[1] for r in rows])
ax.axvline(0, color=TEXT2, lw=1)
ax.text(-31, 4.25, "Fishes & aquatic animals (FishBase + SeaLifeBase, 164 languages)", fontsize=9.5,
        color=TEXT, weight="bold")
ax.text(-31, 1.85, "Vascular plants (WCVP + Wikidata, 114 languages)", fontsize=9.5, color=TEXT, weight="bold")
ax.set_xlim(-31, 31)
ax.set_ylim(0, 4.6)
ax.grid(axis="y", visible=False)
ax.set_xlabel("Native minus introduced: difference in probability that the language has a name (percentage points)")
ax.set_title("Raw rates favour introduced species; within the same species, nativity wins")
save(fig, "fig1_raw_vs_within_species.png")

# ---------------------------------------------------------------- Fig 2: example species
ex = pd.read_csv(f"{RES}/fish_example_species.csv")
ex = ex[ex.sid.str.startswith("FB:")].head(16).iloc[::-1]          # ray-finned & cartilaginous fishes only
fig, ax = plt.subplots(figsize=(7.2, 5.2))
y = np.arange(len(ex))
for yi, (a, b) in enumerate(zip(ex.mean_introduced, ex.mean_native)):
    ax.plot([a * 100, b * 100], [yi, yi], color=GRID, lw=2, zorder=1)
ax.scatter(ex.mean_native * 100, y, s=64, color=NATIVE, edgecolor=SURF, lw=2, zorder=3,
           label="Languages of homelands where the species is native")
ax.scatter(ex.mean_introduced * 100, y, s=64, color=INTRO, edgecolor=SURF, lw=2, zorder=3,
           label="Languages of homelands where it was introduced")
ax.set_yticks(y, [f"{b}  ({int(n)} lang.)" for b, n in zip(ex.binomial, ex.n)], style="italic")
ax.set_xlim(-2, 102)
ax.set_xlabel("Share of languages with a vernacular name (%)")
ax.grid(axis="y", visible=False)
ax.legend(loc="lower center", bbox_to_anchor=(0.4, 1.0), frameon=False, ncol=1, fontsize=9)
ax.set_title("Same fish, different status: named far more often where it is native", pad=44)
save(fig, "fig2_example_species.png")

# ---------------------------------------------------------------- Fig 3: hypothesis odds ratios
S = pd.read_csv(f"{RES}/hypothesis_summary.csv")
S = S[S.scale == "odds ratio"].copy()
order = ["H1", "H2", "H3", "H4a", "H4b", "H5a", "H5b", "H6", "H8", "H9a", "H9b", "H9c", "H10a", "H10b"]
S["ord"] = S.hypothesis.map({h: i for i, h in enumerate(order)})
S = S.sort_values(["ord", "study"]).reset_index(drop=True)
fig, ax = plt.subplots(figsize=(7.6, 7.2))
ypos, labels, yv = [], [], 0
for h, d in S.groupby("ord", sort=True):
    for _, r in d.iterrows():
        c = FISH if r.study == "fish" else PLANT
        ax.plot([r.ci_low, r.ci_high], [yv, yv], color=c, lw=2, solid_capstyle="round")
        ax.plot(r.estimate, yv, "o", ms=7, color=c, mec=SURF, mew=1.5, zorder=3)
        ax.text(max(r.ci_high, r.estimate) * 1.12, yv, f"{r.estimate:.2f}", va="center", fontsize=8, color=TEXT)
        ypos.append(yv)
        labels.append(f"{r.hypothesis} {r.prediction}")
        yv -= 1
    yv -= 0.4
ax.set_xscale("log")
ticks = [0.3, 0.5, 1, 2, 5, 10, 20]
ax.set_xticks(ticks, [f"{t:g}" for t in ticks])
ax.minorticks_off()
ax.axvline(1, color=TEXT2, lw=1)
ax.set_yticks(ypos, labels, fontsize=8.5)
ax.grid(axis="y", visible=False)
ax.set_xlabel("Odds ratio (95% CI, log scale); 1 = no effect")
ax.plot([], [], "o", color=FISH, label="Fishes & aquatic animals")
ax.plot([], [], "o", color=PLANT, label="Vascular plants")
ax.legend(loc="lower center", bbox_to_anchor=(0.3, 1.0), frameon=False, ncol=2, fontsize=9)
ax.set_title("Pre-registered hypotheses: estimates and 95% intervals", pad=26)
save(fig, "fig3_hypotheses_forest.png")

# ---------------------------------------------------------------- Fig 4: residence time
era = pd.read_csv(f"{RES}/fish_H3_named_by_introduction_era.csv")
fig, ax = plt.subplots(figsize=(6.0, 3.4))
x = np.arange(len(era))
ax.bar(x, era["mean"] * 100, width=0.6, color=FISH, zorder=2)
for xi, (m, n) in enumerate(zip(era["mean"], era["size"])):
    ax.text(xi, m * 100 + 1, f"{m * 100:.0f}%\n(n = {n})", ha="center", va="bottom", fontsize=8.5, color=TEXT)
ax.set_xticks(x, era.era)
ax.set_ylim(0, 58)
ax.grid(axis="x", visible=False)
ax.set_ylabel("Introduced fish with a name in\nthe recipient language (%)")
ax.set_xlabel("Period of first recorded introduction into the homeland")
ax.set_title("Residence time: older introductions are more often named")
save(fig, "fig4_residence_time.png")

# ---------------------------------------------------------------- Fig 5: permutation nulls
fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.8), sharey=False)
for ax, study, c, res in [(axes[0], "fish", FISH, fr), (axes[1], "plant", PLANT, pr)]:
    null = pd.read_csv(f"{RES}/{study}_H1_permutation_null.csv")["null"] * 100
    obs = res[res.model.str.startswith("within-species permutation")].iloc[0].estimate * 100
    ax.hist(null, bins=30, color="#9c9c9c", zorder=2)
    ax.axvline(obs, color=c, lw=2)
    ax.text(obs - 0.02 * obs, ax.get_ylim()[1] * 0.9, f"observed\n{obs:+.1f} pp ", color=TEXT, fontsize=8.5,
            ha="right", va="top")
    ax.text(null.quantile(0.5), ax.get_ylim()[1] * 0.98, "null", color=TEXT2, fontsize=8.5, ha="center", va="top")
    ax.set_xlim(min(null.min(), 0) - 1, obs * 1.15)
    ax.set_title("Fishes & aquatic animals" if study == "fish" else "Vascular plants", fontsize=10)
    ax.set_xlabel("Within-species native effect (pp)")
    ax.grid(axis="x", visible=False)
axes[0].set_ylabel("Permutations")
fig.suptitle("2,000 within-species permutations of native/introduced labels never approach the observed effect",
             x=0.0, ha="left", fontsize=10.5, weight="bold", y=1.04)
save(fig, "fig5_permutation_null.png")
print("figures written to", FIG)
