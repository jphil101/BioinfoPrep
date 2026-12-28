"""Figures for the addendum (India design and additional tests). Same style as 10_figures.py."""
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
FISH, PLANT, HILITE, MUTED = "#257de0", "#f47230", "#191919", "#b3b3b3"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "text.color": TEXT, "axes.labelcolor": TEXT2,
    "axes.edgecolor": GRID, "xtick.color": TEXT2, "ytick.color": TEXT2, "axes.grid": True,
    "grid.color": GRID, "grid.linewidth": 0.8, "axes.spines.top": False, "axes.spines.right": False,
    "axes.spines.left": False, "figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.dpi": 200,
    "axes.titleweight": "bold", "axes.titlesize": 11, "axes.titlelocation": "left",
})
COL = {"fish": FISH, "plant": PLANT}
NAME = {"fish": "Fishes", "plant": "Plants"}


def save(fig, name):
    fig.savefig(os.path.join(FIG, name), bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------- Fig 6: India distance gradient
fig, ax = plt.subplots(figsize=(8.4, 3.8))
for tx in ["fish", "plant"]:
    d = pd.read_csv(f"{RES}/india_{tx}_distance_bins.csv")
    x = np.arange(len(d))
    ax.plot(x, d.rate * 100, "-", color=COL[tx], lw=2, zorder=2)
    ax.plot(x, d.rate * 100, "o", color=COL[tx], ms=8, mec=SURF, mew=2, zorder=3)
    ax.text(x[0] + 0.15, d.rate.iloc[0] * 100, f"{NAME[tx]}: {d.rate.iloc[0] * 100:.1f}% named",
            va="center", ha="left", fontsize=9, color=TEXT)
    ax.text(x[-1] + 0.15, d.rate.iloc[-1] * 100, f"{d.rate.iloc[-1] * 100:.2f}%", va="center", fontsize=9,
            color=TEXT)
ax.set_yscale("log")
ax.set_yticks([0.05, 0.1, 0.5, 1, 5, 10, 25], ["0.05", "0.1", "0.5", "1", "5", "10", "25"])
NICE = {"in state": "Recorded\nin the state", "<100": "<100\nkm", "100-250": "100–\n250", "250-500": "250–\n500",
        "500-1000": "500–\n1,000", "1000-2000": "1,000–\n2,000", ">2000 / none": ">2,000 km\nor none"}
ax.set_xticks(x, [NICE.get(b, b) for b in d.dbin])
ax.set_ylabel("Named in the state's language (%, log scale)")
ax.set_xlim(-0.3, len(x) - 0.2)
ax.set_title("Species native to India, by distance from the language's state to the nearest record",
             loc="left", fontsize=10)
save(fig, "fig6_india_distance_gradient.png")

# ---------------------------------------------------------------- Fig 7: placebo homelands
fig, axes = plt.subplots(1, 2, figsize=(9.6, 3.6), sharey=False)
for ax, (title, frames) in zip(axes, [
        ("India: k-th nearest other state as homeland",
         {tx: pd.read_csv(f"{RES}/india_{tx}_placebo_states.csv") for tx in ["fish", "plant"]}),
        ("Global: k-th nearest other unit as homeland",
         {tx: g for tx, g in pd.read_csv(f"{RES}/G8_placebo_homelands.csv").groupby("study")})]):
    for i, (tx, d) in enumerate(frames.items()):
        d = d.sort_values("k")
        x = np.arange(len(d)) + (i - 0.5) * 0.3
        ax.plot([x, x], [d.lo * 100, d.hi * 100], color=COL[tx], lw=2, solid_capstyle="round")
        ax.plot(x, d.estimate * 100, "o", color=COL[tx], ms=7, mec=SURF, mew=2, zorder=3, label=NAME[tx])
    ax.axhline(0, color=TEXT2, lw=1)
    ax.set_xticks(np.arange(len(d)), ["true"] + [str(k) for k in d.k.iloc[1:]])
    ax.set_xlabel("k (rank of the placebo unit by distance)")
    ax.set_title(title, fontsize=10)
axes[0].set_ylabel("Native effect (points), within species")
axes[0].legend(frameon=False, loc="upper right")
save(fig, "fig7_placebo_homelands.png")

# ---------------------------------------------------------------- Fig 8: per-language effects
CODE = {"as": "Assamese", "bn": "Bengali", "gu": "Gujarati", "hi": "Hindi", "kn": "Kannada", "ml": "Malayalam",
        "mr": "Marathi", "ne": "Nepali", "or": "Odia", "pa": "Punjabi", "sa": "Sanskrit", "sd": "Sindhi",
        "ta": "Tamil", "te": "Telugu", "ur": "Urdu", "Oriya": "Odia"}
pl = pd.read_csv(f"{RES}/per_language_effects.csv")
pl["name"] = pl.Language.map(lambda x: CODE.get(x, x))
names = sorted(set(pl[pl.indian == 1].name))
fig, axes = plt.subplots(1, 2, figsize=(9.2, 4.6), sharey=True)
for ax, tx in zip(axes, ["fish", "plant"]):
    d = pl[pl.study == tx]
    oth = d[d.indian == 0].estimate * 100
    q10, q50, q90 = np.percentile(oth, [10, 50, 90])
    ax.axvspan(q10, q90, color=GRID, alpha=0.7, lw=0, zorder=0)
    ax.axvline(q50, color=TEXT2, lw=1, ls=(0, (3, 2)), zorder=1)
    ind = d[d.indian == 1].set_index("name")
    for i, nm in enumerate(names):
        if nm not in ind.index:
            ax.text(0.5, i, "not in panel", fontsize=8, color=TEXT2, va="center")
            continue
        r = ind.loc[nm]
        ax.plot([(r.estimate - 1.96 * r.se) * 100, (r.estimate + 1.96 * r.se) * 100], [i, i], color=COL[tx], lw=2,
                solid_capstyle="round")
        ax.plot(r.estimate * 100, i, "o", ms=7, color=COL[tx], mec=SURF, mew=2, zorder=3)
    ax.axvline(0, color=TEXT2, lw=1)
    ax.set_title(f"{NAME[tx]}", fontsize=10)
    ax.set_xlabel("Native − introduced, within species (points)")
    ax.text(q50, len(names) - 0.2, f"other languages:\nmedian {q50:.0f}, 10th–90th pct band", fontsize=8,
            color=TEXT2, ha="center", va="bottom")
axes[0].set_yticks(range(len(names)), names)
axes[0].set_ylim(-0.7, len(names) + 0.9)
fig.suptitle("Indian languages in the global design (homeland = country)", x=0.02, ha="left",
             fontweight="bold", fontsize=11)
save(fig, "fig8_per_language_effects.png")

# ---------------------------------------------------------------- Fig 9: specification curve
sc = pd.read_csv(f"{RES}/G13_specification_curve.csv")
sc = sc[sc.estimator == "LPM"]
fig, axes = plt.subplots(1, 2, figsize=(9.6, 3.4))
for ax, tx in zip(axes, ["fish", "plant"]):
    d = sc[sc.study == tx].sort_values("estimate").reset_index(drop=True)
    x = np.arange(len(d))
    ax.vlines(x, d.lo * 100, d.hi * 100, color=COL[tx], lw=1.5, alpha=0.6)
    ax.plot(x, d.estimate * 100, "o", ms=5, color=COL[tx], mec=SURF, mew=1)
    ax.axhline(0, color=TEXT2, lw=1)
    ax.set_xticks([])
    sig = ((d.p < .05) & (d.estimate > 0)).mean()
    ax.set_xlabel(f"{len(d)} specifications, sorted ({sig:.0%} positive, p<.05)")
    ax.set_title(f"{NAME[tx]}: H1 under every analytic choice", fontsize=10)
axes[0].set_ylabel("Native − introduced (points)")
save(fig, "fig9_specification_curve.png")

# ---------------------------------------------------------------- Fig 10: India hypotheses forest
s = pd.read_csv(f"{RES}/india_hypothesis_summary.csv")
s = s[s.hypothesis.isin(["I1", "I2", "I3", "I4"]) & s.estimate.notna()]
lab = {"I1": "I1  native to the state vs not", "I2": "I2  native vs introduced in the state",
       "I3": "I3  native & recorded in the state\n      vs native elsewhere in India",
       "I4": "I4  introduced & recorded in the state\n      vs introduced elsewhere"}
fig, ax = plt.subplots(figsize=(7.4, 3.6))
hyps = ["I1", "I2", "I3", "I4"]
for i, tx in enumerate(["fish", "plant"]):
    d = s[s.study == f"India {tx}"].set_index("hypothesis")
    for j, h in enumerate(hyps):
        if h not in d.index:
            continue
        y = len(hyps) - j + (0.15 if i == 0 else -0.15)
        r = d.loc[h]
        ax.plot([r.ci_low * 100, r.ci_high * 100], [y, y], color=COL[tx], lw=2, solid_capstyle="round")
        ax.plot(r.estimate * 100, y, "o", ms=7, color=COL[tx], mec=SURF, mew=2, zorder=3,
                label=NAME[tx] if j == 0 else None)
ax.axvline(0, color=TEXT2, lw=1)
ax.text(0.6, len(hyps) - 1 + 0.15, "fishes: not estimable (no species both native and introduced in states)",
        fontsize=8, color=TEXT2, va="center")
ax.set_yticks([len(hyps) - j for j in range(len(hyps))], [lab[h] for h in hyps])
ax.set_xlabel("Within-species difference in P(named), points (95% CI, two-way clustered)")
ax.legend(frameon=False, loc="lower right")
ax.set_title("Indian languages, state homelands", fontsize=10)
save(fig, "fig10_india_hypotheses.png")
print("figures written to", FIG)
