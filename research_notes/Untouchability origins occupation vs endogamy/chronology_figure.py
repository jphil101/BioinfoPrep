"""Chronology figure + ordering-robustness check for candala_chronology.csv.

Added at report-writing time (2026-12-30). Not part of the pre-registered textual plan:
it re-plots Dataset B and asks how robust the order "impurity rules before occupation
assignment" is when every text's date is drawn independently and uniformly from its
[date_lower, date_upper] interval in the CSV.

Usage: python3 -I chronology_figure.py      (writes figures/fig3_candala_chronology.png,
                                              prints the Monte-Carlo result; seed 20261230)
"""
import os
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

D = os.path.dirname(os.path.abspath(__file__))
C = pd.read_csv(os.path.join(D, "candala_chronology.csv"), dtype=str).set_index("attestation_id")

# ---------------------------------------------------------------- Monte-Carlo ordering check
rng = np.random.default_rng(20261230)
N = 2_000_000
def draw(aid):
    lo, hi = float(C.loc[aid, "date_lower"]), float(C.loc[aid, "date_upper"])
    return rng.uniform(lo, hi, N)
# earliest impurity/avoidance rules: Gautama 14.30 (C12), Apastamba 2.2.8-9 (C09),
# Baudhayana 1.9.5-7 (C14), Vasistha 23.33-34 (C20); first occupation assignment: Manu 10.55-56 (C25)
imp = np.vstack([draw(a) for a in ("C12", "C09", "C14", "C20")])
manu = draw("C25")
chu = draw("C02")
earliest_imp = imp.min(axis=0)
print(f"P(Manu 10.55-56 corpse/execution assignment earlier than the earliest Dharmasutra impurity rule) = {np.mean(manu < earliest_imp):.6f}")
print(f"median gap (Manu minus earliest impurity rule) = {np.median(manu - earliest_imp):.0f} years; "
      f"5th-95th percentile {np.percentile(manu - earliest_imp, 5):.0f} to {np.percentile(manu - earliest_imp, 95):.0f}")
print(f"P(Manu assignment earlier than Chandogya 5.10.7 birth statement) = {np.mean(manu < chu):.6f}")
print(f"P(Manu assignment earlier than at least one of the four Dharmasutra impurity texts) = {np.mean(manu < imp.max(axis=0)):.3f}")

# ---------------------------------------------------------------- figure
rows = [  # (attestation_id, label, feature)
    ("C02", "Chāndogya Up. 5.10.7: 'caṇḍāla womb' (karmic birth)", "Birth status"),
    ("C06", "AN 4.85: caṇḍāla-kula, a hereditary 'low family'", "Birth status"),
    ("C08", "Āpastamba 2.2.6–7: sinful Brahmin reborn a Caṇḍāla", "Birth status"),
    ("C11", "Gautama 4.17: Śūdra × Brahmin woman (pratiloma)", "Birth status"),
    ("C23", "Manu 10.12: 'lowest of men' in the parentage verse", "Birth status"),
    ("C12", "Gautama 14.30, 15.24, 16.19: touch → bath; sight spoils rites", "Impurity / avoidance rule"),
    ("C09", "Āpastamba 2.2.8–9: sin to touch, speak to or look at", "Impurity / avoidance rule"),
    ("C14", "Baudhāyana 1.9.5–7: touch → bath; objects purified by wind", "Impurity / avoidance rule"),
    ("C20", "Vasiṣṭha 23.33–34: touch → bath; hearing → 3-day fast", "Impurity / avoidance rule"),
    ("C21", "Arthaśāstra 2.4.23: live at the cremation-ground edge", "Residence segregation"),
    ("C24", "Manu 10.51–54: dwell outside the village, apapātra", "Residence segregation"),
    ("C25", "Manu 10.55–56: carry unclaimed corpses, execute criminals", "Assigned occupation"),
    ("C37", "Viṣṇu 16.11: livelihood is executing criminals", "Assigned occupation"),
]
colors = {"Birth status": "#257de0", "Impurity / avoidance rule": "#f47230",
          "Residence segregation": "#00b894", "Assigned occupation": "#f2a600"}
TEXT, TEXT2, GRID = "#191919", "#666666", "#e6e6e6"

fig, ax = plt.subplots(figsize=(12, 6.4), dpi=150)
y = np.arange(len(rows))[::-1]
labels = []
for yi, (aid, lab, feat) in zip(y, rows):
    lo, hi = float(C.loc[aid, "date_lower"]), float(C.loc[aid, "date_upper"])
    ax.plot([lo, hi], [yi, yi], color=colors[feat], lw=7, solid_capstyle="round", zorder=3)
    ver = C.loc[aid, "verification_status"].split()[0]
    tag = "" if ver.startswith("VERIFIED") else "  [Kane]"
    labels.append((yi, lab + tag))
ax.set_xlim(-760, 950)
ax.set_ylim(-0.8, len(rows) - 0.2)
ax.set_yticks([l[0] for l in labels])
ax.set_yticklabels([l[1] for l in labels], fontsize=8.5, color=TEXT)
ax.tick_params(axis="y", length=0)
ax.axvline(0, color=GRID, lw=1, zorder=1)
for x in range(-700, 901, 100):
    ax.axvline(x, color=GRID, lw=0.6, zorder=0)
ax.set_xticks(range(-600, 901, 200))
ax.set_xticklabels([f"{-x} BCE" if x < 0 else ("0" if x == 0 else f"{x} CE") for x in range(-600, 901, 200)],
                   fontsize=8, color=TEXT2)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(TEXT2)
ax.tick_params(axis="x", colors=TEXT2, length=3)
handles = [plt.Line2D([0], [0], color=c, lw=7, solid_capstyle="round") for c in colors.values()]
ax.legend(handles, list(colors.keys()), loc="upper right", frameon=False, fontsize=8.5, labelcolor=TEXT)
ax.set_title("Caṇḍāla attestations by kind of definition: each bar spans the text's date range in candala_chronology.csv\n"
             "Birth and contact rules are attested before any text assigns corpse or execution work",
             fontsize=10, color=TEXT, loc="left")
fig.text(0.01, 0.01, "Bars = scholarly date ranges (lower = Kane/conventional, upper = Olivelle or conventional). "
         "UNVERIFIED rows (Faxian, Xuanzang, Mātaṅga Jātaka) omitted.",
         fontsize=7.5, color=TEXT2)
fig.tight_layout(rect=(0, 0.03, 1, 1))
os.makedirs(os.path.join(D, "figures"), exist_ok=True)
out = os.path.join(D, "figures", "fig3_candala_chronology.png")
fig.savefig(out)
print("[written]", out)
