"""New kernel-fixed viz: uses validated R br/fn results (2026-08-29) vs rolling.
Generates publication-ready figures for the extended paper.
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from matplotlib.ticker import MaxNLocator

plt.rcParams.update({
    "font.family": "serif", "font.size": 11, "axes.labelsize": 12, "axes.titlesize": 14,
    "axes.titleweight": "bold", "xtick.labelsize": 10, "ytick.labelsize": 10,
    "legend.fontsize": 10, "axes.grid": True, "grid.alpha": 0.3, "grid.linestyle": "--",
    "axes.edgecolor": "#263238", "axes.linewidth": 1.2, "figure.dpi": 300, "savefig.bbox": "tight",
})
COLORS = {"k05":"#D81B60","r05":"#1E88E5","k50":"#F48FB1","r50":"#90CAF9","spread_k":"#C2185B","spread_r":"#1565C0"}
OUT = Path("results/publication_fixed")
OUT.mkdir(parents=True, exist_ok=True)

# Load
k05 = pd.read_csv("results/kernel_r_fixed_results_t0.05_h20.csv", parse_dates=["start_time"])
k50 = pd.read_csv("results/kernel_r_fixed_results_t0.5_h20.csv", parse_dates=["start_time"])
r05 = pd.read_csv("results/qvar_ext2010_rolling_t0.05_results_t5_h20.csv")
r50 = pd.read_csv("results/qvar_ext2010_rolling_t0.50_results_t50_h20.csv")
# rolling Window -> date via kernel alignment approximation: use k05 dates for first 789
r05["date"] = k05["start_time"].iloc[:len(r05)].values
r50["date"] = k05["start_time"].iloc[:len(r50)].values
r05["date"] = pd.to_datetime(r05["date"])
r50["date"] = pd.to_datetime(r50["date"])

# 1. TCI comparison
fig, ax = plt.subplots(figsize=(14,6))
ax.plot(k05["start_time"], k05["tci"], color=COLORS["k05"], lw=2.2, label="Kernel TCI τ=0.05 (fixed R br/fn, bw150)")
ax.plot(r05["date"], r05["TCI"], color=COLORS["r05"], lw=1.8, alpha=0.9, label="Rolling TCI τ=0.05 (250d)")
ax.plot(k50["start_time"], k50["tci"], color=COLORS["k50"], lw=1.6, ls="--", label="Kernel τ=0.50")
ax.plot(r50["date"], r50["TCI"], color=COLORS["r50"], lw=1.4, ls="--", alpha=0.9, label="Rolling τ=0.50")
ax.set_title("Kernel (Gaussian, bw150, validated) vs Rolling (250d): Total Connectedness", pad=12)
ax.set_ylabel("TCI (%)"); ax.set_xlabel("Date")
ax.legend(ncols=2, loc="upper center", bbox_to_anchor=(0.5,-0.18), frameon=True)
ax.xaxis.set_major_locator(MaxNLocator(8))
sns.despine()
plt.savefig(OUT/"Fig1_TCI_kernel_vs_rolling_fixed.png", dpi=300)
plt.savefig(OUT/"Fig1_TCI_kernel_vs_rolling_fixed.pdf")
plt.close()
print("Fig1 done: mean k05",k05.tci.mean(),"r05",r05.TCI.mean(),"k50",k50.tci.mean(),"r50",r50.TCI.mean())

# 2. Spread (tail amplification)
k_spread = k05["tci"].values - k50["tci"].values
r_spread = r05["TCI"].values - r50["TCI"].values
fig, ax = plt.subplots(figsize=(14,4.5))
ax.plot(k05["start_time"], k_spread, color=COLORS["spread_k"], lw=2, label=f"Kernel spread mean {k_spread.mean():.1f}pp")
ax.plot(r05["date"], r_spread, color=COLORS["spread_r"], lw=1.6, alpha=0.85, label=f"Rolling spread mean {r_spread.mean():.1f}pp")
ax.axhline(0,color="black",lw=0.8,ls=":")
ax.set_title("Tail Amplification (TCI 0.05 - TCI 0.50): Kernel vs Rolling")
ax.set_ylabel("Spread (pp)"); ax.legend()
ax.xaxis.set_major_locator(MaxNLocator(8))
sns.despine()
plt.savefig(OUT/"Fig2_spread_fixed.png", dpi=300)
plt.savefig(OUT/"Fig2_spread_fixed.pdf")
plt.close()
print("Fig2 spread done kernel mean",k_spread.mean(),"rolling",r_spread.mean())

# 3. Quantile smile update (use existing smile + overlay kernel means)
try:
    smile = pd.read_csv("results/quantile_smile_ext2010.csv")
    # kernel means at 0.05 and 0.50 already; rolling smile has 9 quantiles
    fig, ax = plt.subplots(figsize=(8,5))
    ax.plot(smile["tau"], smile["obs_mean_step5"], marker="o", color=COLORS["r05"], label="Rolling obs (step5)")
    # overlay kernel
    ax.scatter([0.05,0.50],[k05.tci.mean(), k50.tci.mean()], color=COLORS["k05"], s=100, zorder=5, label="Kernel fixed (new)")
    ax.annotate(f"Kern 0.05 {k05.tci.mean():.1f}",(0.05,k05.tci.mean()),textcoords="offset points",xytext=(10,10),fontsize=9,color=COLORS["k05"])
    ax.annotate(f"Kern 0.50 {k50.tci.mean():.1f}",(0.50,k50.tci.mean()),textcoords="offset points",xytext=(10,-15),fontsize=9,color=COLORS["k50"])
    ax.set_xlabel("τ"); ax.set_ylabel("TCI (%)"); ax.set_title("Quantile Smile: Rolling vs New Kernel (validated)")
    ax.legend(); sns.despine()
    plt.savefig(OUT/"Fig3_smile_fixed.png",dpi=300)
    plt.savefig(OUT/"Fig3_smile_fixed.pdf")
    plt.close()
    print("Fig3 smile done")
except Exception as e: print("smile viz skipped",e)

# 4. ESS and validation
fig, axes = plt.subplots(1,2, figsize=(12,4), sharex=False)
axes[0].plot(k05["start_time"], k05["ess"], color="#2E7D32", lw=1.5)
axes[0].axhline(250,color="grey",ls="--",label="Rolling window 250")
axes[0].set_title("Kernel ESS (effective obs)"); axes[0].set_ylabel("ESS"); axes[0].legend()
axes[0].xaxis.set_major_locator(MaxNLocator(6))
# validation: old ADMM vs new
try:
    old = pd.read_csv("results/kernel_ext2010_t05_results_t5_h20.csv")
    axes[1].plot(k05["start_time"][:len(old)], old["TCI"] if "TCI" in old.columns else old["tci"], color="grey", ls="--", lw=1.4, label="Old ADMM (superseded, ~71)")
    axes[1].plot(k05["start_time"], k05["tci"], color=COLORS["k05"], lw=1.8, label="New R br/fn (91.21 w0)")
    axes[1].set_title("Validation: Old ADMM vs New Fixed"); axes[1].legend(); axes[1].set_ylabel("TCI t05")
    axes[1].xaxis.set_major_locator(MaxNLocator(6))
except Exception as e: print("old compare skipped",e)
sns.despine()
plt.tight_layout()
plt.savefig(OUT/"Fig4_ESS_validation_fixed.png",dpi=300)
plt.savefig(OUT/"Fig4_ESS_validation_fixed.pdf")
plt.close()
print("Fig4 done")

# 5. Distribution comparison
fig, ax = plt.subplots(figsize=(7,5))
ax.hist(r05["TCI"], bins=25, alpha=0.5, color=COLORS["r05"], label=f"Rolling t05 μ={r05.TCI.mean():.1f} σ={r05.TCI.std():.1f}", density=True)
ax.hist(k05["tci"], bins=25, alpha=0.5, color=COLORS["k05"], label=f"Kernel t05 μ={k05.tci.mean():.1f} σ={k05.tci.std():.1f}", density=True)
ax.set_xlabel("TCI (%)"); ax.set_ylabel("Density"); ax.set_title("Distribution: Kernel vs Rolling τ=0.05")
ax.legend(); sns.despine()
plt.savefig(OUT/"Fig5_dist_fixed.png",dpi=300)
plt.savefig(OUT/"Fig5_dist_fixed.pdf")
plt.close()
print("Fig5 dist done")

print(f"All fixed figs in {OUT.resolve()}")
