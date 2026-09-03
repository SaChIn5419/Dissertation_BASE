"""Build bloc5 observable FA-QVAR panel: 5 factors, K=5, W=250 free.
F1 North 7: EUR,GBP,JPY,AUD,CAD,CHF,SEK
F2 South 7: BRL,MXN,ZAR,TRY,KRW,INR,PLN
F3 Energy 2: Brent, EUA
F4 Policy 2: EPU, GCPU (mean)
F5 GMB 1: ICLN - XLE (single Green-Minus-Brown)
All from z-scored GB21 + ext2010, re-zscored.
"""
import pandas as pd, numpy as np, json, hashlib
from pathlib import Path

# Load GB21 (has ICLN,XLE, and 14 FX + Brent,EUA,VIX) and ext2010 for GCPU/EPU
gb = pd.read_parquet("data/processed/qvar_log_returns_GB21.parquet")
# gb has Date + 21 cols
ext = pd.read_parquet("data/processed/qvar_log_returns_ext2010.parquet")
# ext has Date + 38 cols with GCPU,EPU, etc
# Align dates
gb = gb.set_index("Date")
ext = ext.set_index("Date")
# Ensure Date index is string -> datetime
gb.index = pd.to_datetime(gb.index)
ext.index = pd.to_datetime(ext.index)
common_idx = gb.index.intersection(ext.index)
print(f"Common dates {len(common_idx)} {common_idx.min().date()}->{common_idx.max().date()}")
gb = gb.loc[common_idx]
ext = ext.loc[common_idx]

# Define blocs
F1_cols = ["EUR","GBP","JPY","AUD","CAD","CHF","SEK"]
F2_cols = ["BRL","MXN","ZAR","TRY","KRW","INR","PLN"]
F3_cols = ["Brent","EUA"]
F4_cols = ["EPU","GCPU"]  # from ext
F5_cols = ["ICLN","XLE"]  # for GMB

# Verify cols exist
for name, cols in [("F1",F1_cols),("F2",F2_cols),("F3",F3_cols),("F4",F4_cols),("F5",F5_cols)]:
    missing = [c for c in cols if c not in gb.columns and c not in ext.columns]
    if missing: print(f"WARNING {name} missing {missing}")

# Build factors as rowMeans of z-scored series (already z-scored, so mean preserves scale)
# Re-zscore after mean to make GFEVD scale-consistent
def bloc_mean(cols):
    # gather from gb or ext
    df = pd.DataFrame(index=common_idx)
    for c in cols:
        if c in gb.columns:
            df[c] = gb[c]
        elif c in ext.columns:
            df[c] = ext[c]
        else:
            raise KeyError(c)
    m = df.mean(axis=1)
    # re-zscore
    m = (m - m.mean())/m.std()
    return m

F1 = bloc_mean(F1_cols)
F2 = bloc_mean(F2_cols)
F3 = bloc_mean(F3_cols)
F4 = bloc_mean(F4_cols)
# GMB = ICLN - XLE, then zscore
gmb_raw = gb["ICLN"] - gb["XLE"]
F5 = (gmb_raw - gmb_raw.mean())/gmb_raw.std()

bloc = pd.DataFrame({"North":F1,"South":F2,"Energy":F3,"Policy":F4,"GMB":F5}, index=common_idx)
# verify stationarity quickly via ADF? will be done later
bloc = bloc.dropna()
print(f"Bloc5 panel {bloc.shape} {bloc.index.min().date()}->{bloc.index.max().date()}")
print(bloc.head(2).to_string())
print(bloc.describe().to_string())

# Save
out = bloc.copy()
out.insert(0,"Date",out.index.strftime("%Y-%m-%d"))
out_parquet = "data/processed/qvar_log_returns_bloc5.parquet"
out.to_parquet(out_parquet)
out.to_csv("data/processed/qvar_log_returns_bloc5.csv", index=False)
print(f"Saved {out_parquet} {out.shape}")

# Manifest
h = hashlib.sha256(open(out_parquet,"rb").read()).hexdigest()
manifest = {
    "snapshot_date": pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S"),
    "file": out_parquet,
    "sha256": h,
    "K": 5,
    "factors": ["North","South","Energy","Policy","GMB"],
    "blocs": {"F1_North":F1_cols,"F2_South":F2_cols,"F3_Energy":F3_cols,"F4_Policy":F4_cols,"F5_GMB":["ICLN-XLE"]},
    "common_T": len(common_idx),
    "note": "Bloc5 observable FA-QVAR, free K/W, climate-policy centric (Policy=GCP U+EPU, GMB, Energy=Brent+EUA), z-scored"
}
Path("data/processed/bloc5_snapshot_manifest.json").write_text(json.dumps(manifest,indent=2))
print(f"Manifest {h[:16]}")
# CSV for R
bloc.to_csv("data/processed/qvar_log_returns_bloc5_R.csv")
print("Also saved qvar_log_returns_bloc5_R.csv for R (no Date col)")
