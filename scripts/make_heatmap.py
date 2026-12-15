"""Rebuild assets/risk-heat-map.png from Northstar_NIST_CSF_Risk_Register.csv.

Usage (from the repo folder):  python scripts/make_heatmap.py
Needs: Python 3 and matplotlib  (pip install matplotlib)
Edit a risk's scores in the CSV, run this, and the heat map updates.
"""
import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

ROOT = Path(__file__).resolve().parent.parent
CSV = ROOT / "Northstar_NIST_CSF_Risk_Register.csv"
OUT = ROOT / "assets" / "risk-heat-map.png"

# Scoring rules (same as the README's Scoring method section)
CRITICAL, HIGH, MODERATE = 20, 15, 8
FLOOR_IMPACT = 5          # impact-5 floor: never rated below Moderate

def rating(score, impact):
    if score >= CRITICAL: r = "Critical"
    elif score >= HIGH: r = "High"
    elif score >= MODERATE: r = "Moderate"
    else: r = "Low"
    floored = impact >= FLOOR_IMPACT and r == "Low"
    return ("Moderate" if floored else r), floored

FILL = {"Critical": "#f1c4c4", "High": "#f8d8cc", "Moderate": "#fdebc4", "Low": "#d8eed6"}
EDGE = {"Critical": "#c62828", "High": "#d9603b", "Moderate": "#c98a00", "Low": "#2e8b2e"}
LIK = ["Rare", "Unlikely", "Moderate", "Likely", "Almost\ncertain"]
IMP = ["Negligible", "Minor", "Moderate", "Major", "Severe"]

with open(CSV, encoding="utf-8") as f:
    risks = list(csv.DictReader(f))

if "Inter" in {f.name for f in matplotlib.font_manager.fontManager.ttflist}:
    plt.rcParams["font.family"] = "Inter"

fig, axes = plt.subplots(1, 2, figsize=(18.5, 9.4))

def panel(ax, lcol, icol, title, show_floor):
    for L in range(1, 6):
        for I in range(1, 6):
            s = L * I
            r, fl = rating(s, I)
            ax.add_patch(Rectangle((L - 0.5, I - 0.5), 0.96, 0.96, facecolor=FILL[r], edgecolor="white", lw=0))
            ax.text(L + 0.4, I - 0.4, str(s), ha="right", va="bottom", fontsize=11, color="#555")
            if fl and show_floor:
                ax.text(L - 0.44, I - 0.4, "floor", ha="left", va="bottom", fontsize=9, color="#8a6d00", style="italic")
    cells = {}
    for r in risks:
        cells.setdefault((int(r[lcol]), int(r[icol])), []).append(r)
    for (L, I), rs in cells.items():
        n = len(rs)
        step = 0.25 if n < 3 else 0.22
        start = (n - 1) * step / 2 + 0.08
        for k, r in enumerate(rs):
            rt, _ = rating(L * I, I)
            ax.text(L - 0.02, I + start - k * step, r["Risk ID"], ha="center", va="center",
                    fontsize=12.5 if n < 3 else 11.5, fontweight="bold", color="#1a1a1a",
                    bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=EDGE[rt], lw=1.8))
    ax.set_xlim(0.45, 5.5); ax.set_ylim(0.45, 5.5); ax.set_aspect("equal")
    ax.set_xticks(range(1, 6)); ax.set_xticklabels([f"{i}\n{l}" for i, l in zip(range(1, 6), LIK)], fontsize=12, color="#444")
    ax.set_yticks(range(1, 6)); ax.set_yticklabels([f"{i} {l}" for i, l in zip(range(1, 6), IMP)], fontsize=12, color="#444")
    ax.tick_params(length=0)
    for sp in ax.spines.values(): sp.set_visible(False)
    ax.set_xlabel("Likelihood", fontsize=14, labelpad=10); ax.set_ylabel("Impact", fontsize=14, labelpad=10)
    ax.set_title(title, fontsize=17, fontweight="bold", pad=12)

panel(axes[0], "Likelihood", "Impact", "Inherent risk (today)", False)
panel(axes[1], "Target Residual Likelihood", "Target Residual Impact", "Target residual risk (after treatment)", True)
fig.suptitle("Northstar Medical Group: risk heat map (score = likelihood × impact)", fontsize=19, x=0.03, ha="left", y=0.985)
handles = [Rectangle((0, 0), 1, 1, fc=FILL[k], ec=EDGE[k], lw=1.6) for k in FILL]
labels = ["Critical (20–25)", "High (15–19)", "Moderate (8–14; impact-5 risks never rate lower)", "Low (1–7)"]
fig.legend(handles, labels, loc="lower center", ncol=4, frameon=False, fontsize=13.5, bbox_to_anchor=(0.5, 0.0))
plt.tight_layout(rect=(0, 0.085, 1, 0.95))
OUT.parent.mkdir(exist_ok=True)
fig.savefig(OUT, dpi=110, facecolor="white")
print(f"Saved {OUT}")
