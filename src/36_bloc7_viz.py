import pandas as pd, numpy as np, matplotlib.pyplot as plt, seaborn as sns
from pathlib import Path
plt.rcParams.update({"font.family":"serif","font.size":11,"axes.titlesize":13,"axes.titleweight":"bold","axes.grid":True,"grid.alpha":0.3,"figure.dpi":300,"savefig.bbox":"tight"})
OUT=Path("results/publication_bloc7"); OUT.mkdir(parents=True,exist_ok=True)
taus=[0.05,0.10,0.15,0.25,0.5,0.75,0.85,0.90,0.95]
means=[]
for t in taus:
    f=f"results/bloc7_bloc7_t{t}_h20.csv"
    # handle 0.5 vs 0.05 naming
    import os
    if not os.path.exists(f):
        f=f"results/bloc7_bloc7_t{t:.2f}_h20.csv".replace("0.50","0.5")
    df=pd.read_csv(f)
    means.append(df.tci.mean())
    print(t, df.tci.mean(), df.tci.std())
# Smile
plt.figure(figsize=(8,5))
plt.plot(taus, means, marker="o", color="#2E7D32", lw=2.5, label="Bloc7 K=7 W=250 ESS/K2.71 (North,South,Brent,EUA,Policy,ICLN,XLE)")
try:
    old=pd.read_csv("results/quantile_smile_ext2010.csv")
    plt.plot(old["tau"], old["obs_mean_step5"], marker="s", color="#1E88E5", ls="--", lw=1.8, alpha=0.8, label="Old K38 W250 0.50 thin")
    bloc5=pd.read_csv("results/quantile_smile_bloc5.csv")
    plt.plot(bloc5["tau"], bloc5["bloc5_mean_TCI"], marker="^", color="#D81B60", ls=":", lw=1.8, label="Bloc5 K5 W250 3.8")
except: pass
plt.xlabel("τ"); plt.ylabel("TCI (%)"); plt.title("Quantile Smile: Bloc7 (K=7, climate-centric split) vs Bloc5 vs K38")
plt.legend(); sns.despine()
plt.savefig(OUT/"Fig1_smile_bloc7.png",dpi=300); plt.savefig(OUT/"Fig1_smile_bloc7.pdf")
plt.close()
print("smile",list(zip(taus,means)))
# TCI time series
k05=pd.read_csv("results/bloc7_bloc7_t0.05_h20.csv")
k50=pd.read_csv("results/bloc7_bloc7_t0.5_h20.csv")
# try parse dates
try:
    import pandas as pd
    # k05 has start column not date, use index
    k05["date"]=pd.to_datetime(pd.read_parquet("data/processed/qvar_log_returns_bloc7.parquet")["Date"].iloc[k05["start"]-1].values)
    k50["date"]=pd.to_datetime(pd.read_parquet("data/processed/qvar_log_returns_bloc7.parquet")["Date"].iloc[k50["start"]-1].values)
    x5=k05["date"]; x50=k50["date"]
except:
    x5=k05["start"]; x50=k50["start"]
plt.figure(figsize=(14,5))
plt.plot(x5, k05.tci, color="#2E7D32", lw=2, label=f"Bloc7 τ0.05 mean {means[0]:.1f}")
plt.plot(x50, k50.tci, color="#1E88E5", lw=1.6, ls="--", label=f"Bloc7 τ0.50 mean {means[4]:.1f}")
plt.fill_between(x5, k50.tci, k05.tci, color="#A5D6A7", alpha=0.3, label=f"Spread {means[0]-means[4]:.1f}pp")
plt.title("Bloc7 FA-QVAR K=7: Tail vs Median (Brent vs EUA vs ICLN vs XLE split, climate-centric)")
plt.ylabel("TCI (%)"); plt.legend(ncols=2, loc="upper center", bbox_to_anchor=(0.5,-0.15))
plt.gcf().autofmt_xdate()
sns.despine()
plt.savefig(OUT/"Fig2_TCI_bloc7.png",dpi=300); plt.savefig(OUT/"Fig2_TCI_bloc7.pdf")
plt.close()
print("Fig2 done")
# Spread
spread=k05.tci.values - k50.tci.values
plt.figure(figsize=(14,3.5))
plt.plot(x5, spread, color="#1B5E20", lw=1.8)
plt.axhline(spread.mean(), color="black", ls="--", label=f"Mean {spread.mean():.1f}pp")
plt.title("Bloc7 Tail Amplification (0.05-0.50) K=7")
plt.ylabel("Spread (pp)"); plt.legend()
plt.gcf().autofmt_xdate()
sns.despine()
plt.savefig(OUT/"Fig3_spread_bloc7.png",dpi=300); plt.savefig(OUT/"Fig3_spread_bloc7.pdf")
plt.close()
print("spread",spread.mean())
# Save smile csv
pd.DataFrame({"tau":taus,"bloc7_mean_TCI":means}).to_csv("results/quantile_smile_bloc7.csv",index=False)
print(pd.DataFrame({"tau":taus,"bloc7":means}).to_string(index=False))
print(f"All in {OUT.resolve()}")
