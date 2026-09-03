import pandas as pd, numpy as np, matplotlib.pyplot as plt, seaborn as sns
from pathlib import Path
plt.rcParams.update({"font.family":"serif","font.size":11,"axes.titlesize":13,"axes.titleweight":"bold","axes.grid":True,"grid.alpha":0.3,"figure.dpi":300,"savefig.bbox":"tight"})
OUT=Path("results/publication_bloc5"); OUT.mkdir(parents=True,exist_ok=True)
# Load bloc5 9 taus
taus=[0.05,0.10,0.15,0.25,0.5,0.75,0.85,0.90,0.95]
means=[]
for t in taus:
    # file naming: t0.5 vs t0.05
    f=f"results/bloc5_bloc5_t{t}_h20.csv" if t!=0.95 else "results/bloc5_bloc5_t0.95_h20.csv"
    # handle 0.5 vs 0.50
    import os
    if not os.path.exists(f):
        f=f"results/bloc5_bloc5_t{t:.2f}_h20.csv".replace("0.50","0.5")
    df=pd.read_csv(f)
    means.append(df.tci.mean())
    print(t, df.tci.mean(), df.tci.std())
# Smile
plt.figure(figsize=(8,5))
plt.plot(taus, means, marker="o", color="#D81B60", lw=2.5, label="Bloc5 FA-QVAR (K=5, W=250, ESS/K 3.8)")
# overlay old K38 rolling for comparison
try:
    old=pd.read_csv("results/quantile_smile_ext2010.csv")
    plt.plot(old["tau"], old["obs_mean_step5"], marker="s", color="#1E88E5", ls="--", lw=1.8, alpha=0.8, label="Old K38 rolling (K=38, W=250, ESS/K 0.5 thin)")
except: pass
plt.xlabel("τ"); plt.ylabel("TCI (%)"); plt.title("Quantile Smile: Bloc5 (observable, climate-centric) vs Old K38 (thin tail)")
plt.legend(); sns.despine()
plt.savefig(OUT/"Fig1_smile_bloc5_vs_K38.png",dpi=300); plt.savefig(OUT/"Fig1_smile_bloc5_vs_K38.pdf")
plt.close()
print("Fig1 smile done", list(zip(taus,means)))
# Time series 0.05 vs 0.50
k05=pd.read_csv("results/bloc5_bloc5_t0.05_h20.csv", parse_dates=["start_date"])
k50=pd.read_csv("results/bloc5_bloc5_t0.5_h20.csv", parse_dates=["start_date"])
plt.figure(figsize=(14,5))
plt.plot(k05.start_date, k05.tci, color="#D81B60", lw=2, label="Bloc5 τ=0.05 (North/South/Energy/Policy/GMB) mean 68.99")
plt.plot(k50.start_date, k50.tci, color="#1E88E5", lw=1.6, ls="--", label="Bloc5 τ=0.50 mean 17.03")
plt.fill_between(k05.start_date, k50.tci, k05.tci, color="#F8BBD0", alpha=0.3, label=f"Tail amplification +{means[0]-means[4]:.1f}pp")
plt.title("Bloc5 FA-QVAR: Tail vs Median Connectedness (W=250, K=5, ESS/K 3.8) - Climate Policy Centric")
plt.ylabel("TCI (%)"); plt.legend(ncols=2, loc="upper center", bbox_to_anchor=(0.5,-0.15))
plt.gcf().autofmt_xdate()
sns.despine()
plt.savefig(OUT/"Fig2_TCI_bloc5_tail_vs_median.png",dpi=300); plt.savefig(OUT/"Fig2_TCI_bloc5_tail_vs_median.pdf")
plt.close()
print("Fig2 TCI done")
# Spread
spread=k05.tci.values - k50.tci.values
plt.figure(figsize=(14,3.5))
plt.plot(k05.start_date, spread, color="#C2185B", lw=1.8)
plt.axhline(spread.mean(), color="black", ls="--", label=f"Mean spread {spread.mean():.1f}pp (vs K38 30.9)")
plt.title("Bloc5 Tail Amplification (0.05-0.50) : Free K/W, Green/Brown Policy Transmission")
plt.ylabel("Spread (pp)"); plt.legend()
plt.gcf().autofmt_xdate()
sns.despine()
plt.savefig(OUT/"Fig3_spread_bloc5.png",dpi=300); plt.savefig(OUT/"Fig3_spread_bloc5.pdf")
plt.close()
print("Fig3 spread",spread.mean(), spread.std())
# Distribution
plt.figure(figsize=(7,4))
plt.hist(k05.tci, bins=25, alpha=0.6, color="#D81B60", label=f"τ0.05 μ68.99 σ{pd.Series(k05.tci).std():.1f}", density=True)
plt.hist(k50.tci, bins=25, alpha=0.6, color="#1E88E5", label=f"τ0.50 μ17.03", density=True)
plt.xlabel("TCI (%)"); plt.ylabel("Density"); plt.title("Bloc5 Distribution: Tail Hyper-Connected vs Median Decoupled")
plt.legend(); sns.despine()
plt.savefig(OUT/"Fig4_dist_bloc5.png",dpi=300); plt.savefig(OUT/"Fig4_dist_bloc5.pdf")
plt.close()
print("All bloc5 figs in",OUT.resolve())
# Save smile csv for paper
import pandas as pd
smile=pd.DataFrame({"tau":taus,"bloc5_mean_TCI":means})
smile.to_csv("results/quantile_smile_bloc5.csv",index=False)
print(smile.to_string(index=False))
