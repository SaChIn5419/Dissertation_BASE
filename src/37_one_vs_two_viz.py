import pandas as pd, numpy as np, matplotlib.pyplot as plt, seaborn as sns
from pathlib import Path
plt.rcParams.update({"font.family":"serif","font.size":11,"axes.titlesize":13,"axes.titleweight":"bold","axes.grid":True,"grid.alpha":0.3,"figure.dpi":300,"savefig.bbox":"tight"})
OUT=Path("results/publication_bloc7"); OUT.mkdir(parents=True, exist_ok=True)
# Load: two-sided bloc7 rolling 78.16 (776 windows W250), one-sided kernel 839 windows, rolling 776
two = pd.read_csv("results/bloc7_bloc7_t0.05_h20.csv")
one = pd.read_csv("results/kernel_bloc7_one_bloc7_kernel_t0.05_h20_one.csv")
roll = pd.read_csv("results/bloc7_bloc7_t0.05_h20.csv") # same as two (rolling)
# For one-sided, need dates: use bloc7 dates
try:
    dates_two = pd.to_datetime(pd.read_parquet("data/processed/qvar_log_returns_bloc7.parquet")["Date"].iloc[two["start"]-1].values)
    dates_one = pd.to_datetime(pd.read_parquet("data/processed/qvar_log_returns_bloc7.parquet")["Date"].iloc[one["start"]-1].values)
except:
    dates_two = two["start"]; dates_one = one["start"]
plt.figure(figsize=(14,5))
plt.plot(dates_two, two.tci, color="#1E88E5", lw=1.8, label=f"Two-sided Rolling W250 K=7 78.16 (W250)")
# one-sided kernel has 839 vs 776, plot
plt.plot(dates_one, one.tci, color="#D81B60", lw=1.8, ls="--", label=f"One-sided Kernel h150 K=7 {one.tci.mean():.1f} (no look-ahead)")
plt.title("Bloc7 K=7: One-sided (primary, real-time) vs Two-sided (look-ahead) vs Rolling W250 - tau 0.05")
plt.ylabel("TCI (%)"); plt.legend()
plt.gcf().autofmt_xdate()
sns.despine()
plt.savefig(OUT/"Fig_one_vs_two_vs_rolling_bloc7.png",dpi=300); plt.savefig(OUT/"Fig_one_vs_two_vs_rolling_bloc7.pdf")
plt.close()
print(f"Two mean {two.tci.mean():.2f} One mean {one.tci.mean():.2f} diff {two.tci.mean()-one.tci.mean():.2f}")
# also compare 0.50
try:
    two50 = pd.read_csv("results/bloc7_bloc7_t0.5_h20.csv")
    one50 = pd.read_csv("results/kernel_bloc7_one_bloc7_kernel_t0.5_h20_one.csv")
    print(f"0.50 two {two50.tci.mean():.2f} one {one50.tci.mean():.2f} diff {two50.tci.mean()-one50.tci.mean():.2f}")
except Exception as e: print(e)
print(f"Saved to {OUT}")
