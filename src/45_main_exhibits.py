"""Phase A: main-paper + appendix exhibits for the Bloc7 manuscript.

Reads verified result CSVs, asserts headline values, writes vector PDF + PNG
to results/publication_main/. Truncation (toward zero, 2dp) matches the
manuscript's display convention; calculations/plots use full precision.

Sources:
  smile      results/quantile_smile_bloc7.csv / _bloc5.csv
  wedges     results/wedge_bloc7_summary.csv
  bootstrap  results/bootstrap_bloc7.csv
  rolling ts results/bloc7_bloc7_t<TAU>_h20.csv  (tci column, window index)
  kernel ts  results/kernel_bloc7_one_bloc7_kernel_t<TAU>_h20_one.csv
  horizon    record values (comprehensive_master_results.md:64, manuscript 8.2)
  K=38       record values (92.56 observed / 88.88 permuted / benchmark 97.37)
"""
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

plt.rcParams.update({
    "font.family": "serif", "font.size": 10, "axes.titlesize": 11,
    "axes.labelsize": 10, "xtick.labelsize": 9, "ytick.labelsize": 9,
    "legend.fontsize": 9, "axes.grid": True, "grid.alpha": 0.25,
    "figure.dpi": 300, "savefig.bbox": "tight",
})
OUT = Path("results/publication_main")
OUT.mkdir(parents=True, exist_ok=True)

C_OBS = "#1F4E79"    # dark blue: observed
C_PERM = "#7FA8C9"   # mid blue: permutation benchmark
C_UNI = "#D9D9D9"    # light gray: uniform-share benchmark
C_TAIL = "#1F4E79"
C_MED = "#808080"
C_POS = "#1F4E79"
C_NEG = "#B03A2E"


def trunc2(x):
    return math.trunc(x * 100) / 100


def save(fig, name):
    fig.savefig(OUT / f"{name}.pdf")
    fig.savefig(OUT / f"{name}.png", dpi=300)
    plt.close(fig)
    print("wrote", name)


# ---- data with assertions ----
smile = pd.read_csv("results/quantile_smile_bloc7.csv")
s = dict(zip(smile["tau"], smile["bloc7_mean_TCI"]))
assert abs(s[0.05] - 78.16) < 0.01 and abs(s[0.50] - 28.79) < 0.01 and abs(s[0.95] - 77.12) < 0.01, s
TAUS = [0.05, 0.10, 0.15, 0.25, 0.50, 0.75, 0.85, 0.90, 0.95]
SMILE = [s[t] for t in TAUS]

smile5 = pd.read_csv("results/quantile_smile_bloc5.csv")
K5_OBS = float(smile5.loc[smile5["tau"] == 0.05, "bloc5_mean_TCI"].iloc[0])
assert abs(K5_OBS - 68.99) < 0.01, K5_OBS

w = pd.read_csv("results/wedge_bloc7_summary.csv").set_index("transmitter")
ORDER = ["ICLN", "XLE", "Brent", "EUA", "North", "Policy"]
for tr, m in [("ICLN", 2.30), ("XLE", 1.94), ("Brent", 0.80),
              ("North", -0.97), ("Policy", -1.97), ("EUA", -0.28)]:
    assert abs(trunc2(w.loc[tr, "mean_full"]) - m) < 1e-9, (tr, w.loc[tr, "mean_full"])

boot = pd.read_csv("results/bootstrap_bloc7.csv")["spread"].dropna().to_numpy()
S_MEAN, S_SD = boot.mean(), boot.std(ddof=1)
S_LO, S_HI = np.percentile(boot, [2.5, 97.5])
assert abs(S_MEAN - 49.239) < 0.05 and abs(S_LO - 46.22) < 0.15 and abs(S_HI - 51.99) < 0.15

roll05 = pd.read_csv("results/bloc7_bloc7_t0.05_h20.csv")["tci"].to_numpy()
roll50 = pd.read_csv("results/bloc7_bloc7_t0.5_h20.csv")["tci"].to_numpy()
ker05 = pd.read_csv("results/kernel_bloc7_one_bloc7_kernel_t0.05_h20_one.csv")["tci"].to_numpy()
ONE05, ONE50 = 78.19, 30.16  # record: one-sided kernel means (manuscript 8.1)
assert abs(roll05.mean() - 78.16) < 0.05 and abs(roll50.mean() - 28.78) < 0.05
assert abs(ker05.mean() - ONE05) < 0.10, ker05.mean()

H_GRID = [(1, 76.00), (5, 78.07), (10, 78.11), (20, 78.16), (30, 78.12)]

# ---- schematic (unnumbered) ----
fig, ax = plt.subplots(figsize=(8, 2.4))
ax.axis("off")
boxes = [("TCI", "system-wide\nconnectedness"),
         ("W(A→South)", "directional\nasymmetry"),
         ("TCIobs−TCIperm", "empirical dependence\nbenchmark"),
         ("100(1−1/K)", "uniform-share\nbenchmark")]
for i, (t, d) in enumerate(boxes):
    xc = 0.125 + i * 0.25
    ax.text(xc, 0.62, t, ha="center", va="center", fontsize=10,
            weight="bold", bbox=dict(boxstyle="round,pad=0.35", fc="white", ec="#333333"))
    ax.text(xc, 0.25, d, ha="center", va="center", fontsize=9, style="italic")
fig.suptitle("Four distinct objects", fontsize=11)
save(fig, "FigS_schematic")

# ---- Fig 1: smile ----
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(TAUS, SMILE, marker="o", color=C_TAIL, lw=2)
for t, v in zip(TAUS, SMILE):
    if t in (0.05, 0.50, 0.95):
        ax.plot(t, v, marker="o", ms=9, mfc="white", mec=C_TAIL, mew=2, zorder=5)
        ax.annotate(f"{trunc2(v):.2f}", (t, v), textcoords="offset points",
                    xytext=(0, 12), ha="center", fontsize=9)
ax.set_xlabel("Quantile τ")
ax.set_ylabel("TCI (%)")
ax.set_title("Connectedness smile: Bloc7 K=7, W=250")
ax.set_xticks(TAUS)
save(fig, "Fig1_smile")

# ---- Fig 2: levels (A) + spread (B) ----
fig, (a, b) = plt.subplots(1, 2, figsize=(7, 3.4), gridspec_kw={"width_ratios": [1.4, 1]})
lv = [("Median\nτ=.50", s[0.50]), ("Lower tail\nτ=.05", s[0.05]), ("Upper tail\nτ=.95", s[0.95])]
a.scatter([v for _, v in lv], range(len(lv)), s=60, color=C_TAIL, zorder=5)
for i, (lab, v) in enumerate(lv):
    a.annotate(f"{trunc2(v):.2f}", (v, i), xytext=(6, 0), textcoords="offset points", va="center", fontsize=9)
a.set_xlim(25, 92)
a.set_yticks(range(len(lv)), [lab for lab, _ in lv])
a.set_xlabel("TCI (%)")
a.set_title("(A) TCI levels")
S_OBS = s[0.05] - s[0.50]
assert abs(trunc2(S_OBS) - 49.37) < 1e-9, S_OBS
b.errorbar([0], [S_OBS], yerr=[[(S_OBS - S_LO)], [(S_HI - S_OBS)]],
           fmt="o", color=C_TAIL, ecolor="black", elinewidth=1.5, capsize=5)
b.set_ylim(45.1, 52.6)
b.text(0, 46.0, f"dot = observed {trunc2(S_OBS):.2f}", ha="center", fontsize=8)
b.text(0, 45.7, f"bootstrap mean {S_MEAN:.3f}", ha="center", fontsize=8)
b.text(0, 45.4, f"95% CI [{trunc2(S_LO):.2f}, {trunc2(S_HI):.2f}]", ha="center", fontsize=8)
b.set_xlim(-1, 1)
b.set_xticks([])
b.set_ylabel("Spread (pp)")
b.set_title("(B) Lower-tail–median spread")
save(fig, "Fig2_levels_spread")

# ---- Fig 3: wedges ----
fig, ax = plt.subplots(figsize=(7, 3.6))
ys = np.arange(len(ORDER))
for i, tr in enumerate(ORDER):
    m, lo, hi = w.loc[tr, "mean_full"], w.loc[tr, "ci_lo"], w.loc[tr, "ci_hi"]
    crosses = lo <= 0 <= hi
    ax.errorbar([m], [i], xerr=[[(m - lo)], [(hi - m)]], fmt="o" if not crosses else "s",
                mfc="white" if crosses else C_POS if m > 0 else C_NEG,
                mec="black", ecolor="black", elinewidth=1.2, capsize=4)
    ax.annotate(f"{trunc2(m):+.2f}", (hi, i), xytext=(6, 0),
                textcoords="offset points", va="center", fontsize=9)
ax.axvline(0, color="black", lw=1)
ax.set_yticks(ys, ORDER)
ax.invert_yaxis()
ax.set_xlabel("Wedge to South (pp)")
ax.set_title("Lower-tail directional wedges, τ=0.05")
save(fig, "Fig3_wedges")

# ---- Fig 4: dimensionality ----
fig, ax = plt.subplots(figsize=(7, 4))
cats = ["K=5", "K=7", "K=38"]
obs = [K5_OBS, s[0.05], 92.56]
perm = [np.nan, 60.0, 88.88]     # K=5 permutation NOT computed
uni = [80.00, 85.71, 97.37]
x = np.arange(len(cats))
wd = 0.22
ax.bar(x - wd, obs, wd, label="Observed TCI", color=C_OBS)
ax.bar(x, perm, wd, label="Column-permuted benchmark", color=C_PERM)
ax.bar(x + wd, uni, wd, label="Uniform-share benchmark", color=C_UNI, edgecolor="#333333")
ax.bar(x[0], 8, wd, color="none", edgecolor="#333333", hatch="///", label="Not computed")
ax.annotate("Not\ncomputed", (x[0], 8), ha="center", va="bottom", fontsize=8)
ax.set_xticks(x, cats)
ax.set_ylabel("TCI (%)")
ax.set_ylim(0, 100)
ax.set_title("Observed TCI and dimension-specific benchmarks")
ax.legend(frameon=True)
for i in range(len(cats)):
    ax.annotate(f"{obs[i]:.2f}", (x[i] - wd, obs[i]), ha="center", va="bottom", fontsize=8)
save(fig, "Fig4_dimension")

# ---- Fig 5: one-sided (A) + horizon (B) ----
fig, (a, b) = plt.subplots(1, 2, figsize=(7, 3.4))
xa = np.arange(2)
a.bar(xa - 0.2, [s[0.05], s[0.50]], 0.4, label="Rolling", color=C_OBS)
a.bar(xa + 0.2, [ONE05, ONE50], 0.4, label="One-sided", color=C_PERM, edgecolor="#333333")
a.set_xticks(xa, ["τ=.05", "τ=.50"])
a.set_ylabel("TCI (%)")
a.set_title("(A) Localization")
a.legend(frameon=True)
for i, (r, o) in enumerate([(s[0.05], ONE05), (s[0.50], ONE50)]):
    a.annotate(f"{trunc2(r):.2f}", (i - 0.2, r), ha="center", va="bottom", fontsize=8)
    a.annotate(f"{trunc2(o):.2f}", (i + 0.2, o), ha="center", va="bottom", fontsize=8)
hb, hv = zip(*H_GRID)
b.plot(hb, hv, marker="o", color=C_TAIL)
b.set_xlabel("Horizon H")
b.set_ylabel("TCI (%)")
b.set_title("(B) Horizon grid")
save(fig, "Fig5_robustness")

# ---- App A1: rolling TCI through time ----
fig, ax = plt.subplots(figsize=(7, 3.4))
for tau, col, ls in [(0.05, C_TAIL, "-"), (0.50, C_MED, "--"), (0.95, "#E69F00", ":")]:
    f = f"results/bloc7_bloc7_t{tau}_h20.csv"
    try:
        y = pd.read_csv(f)["tci"].to_numpy()
    except FileNotFoundError:
        f = f"results/bloc7_bloc7_t{tau:.2f}_h20.csv"
        y = pd.read_csv(f)["tci"].to_numpy()
    ax.plot(y, lw=1.2, ls=ls, color=col, label=f"τ={tau}")
ax.set_xlabel("Rolling window (step 5 business days; 2010-01-05–2025-10-31)")
ax.set_ylabel("TCI (%)")
ax.set_title("Rolling TCI through time (visualization, not a test)")
ax.legend(frameon=True)
save(fig, "FigA1_tci_time")

# ---- App A2: one-sided vs rolling through time ----
fig, ax = plt.subplots(figsize=(7, 3.4))
ax.plot(roll05, lw=1.2, color=C_OBS, label="Rolling (776 windows)")
ax.plot(np.linspace(0, len(roll05) - 1, len(ker05)), ker05, lw=1.0,
        color=C_PERM, label="One-sided (839 evaluation dates)")
ax.set_xlabel("Evaluation index (grids differ: 776 vs 839)")
ax.set_ylabel("TCI at τ=.05 (%)")
ax.set_title("One-sided vs rolling through time")
ax.legend(frameon=True)
save(fig, "FigA2_one_vs_rolling_time")

print("ALL EXHIBITS DONE")
