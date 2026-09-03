"""Build bloc7 observable FA-QVAR panel: K=7, W=250 free, ESS/K 2.71.
F1 North 7: EUR,GBP,JPY,AUD,CAD,CHF,SEK
F2 South 7: BRL,MXN,ZAR,TRY,KRW,INR,PLN
F3 Brent (Brown commodity)
F4 EUA (Green carbon)
F5 Policy 2: EPU, GCPU mean
F6 ICLN (Green equity)
F7 XLE (Brown equity)
All z-scored.
"""
import pandas as pd, numpy as np, json, hashlib
from pathlib import Path
gb = pd.read_parquet("data/processed/qvar_log_returns_GB21.parquet").set_index("Date")
ext = pd.read_parquet("data/processed/qvar_log_returns_ext2010.parquet").set_index("Date")
gb.index = pd.to_datetime(gb.index)
ext.index = pd.to_datetime(ext.index)
common_idx = gb.index.intersection(ext.index)
gb = gb.loc[common_idx]; ext = ext.loc[common_idx]
print(f"Common {len(common_idx)} {common_idx.min().date()}->{common_idx.max().date()}")
F1_cols = ["EUR","GBP","JPY","AUD","CAD","CHF","SEK"]
F2_cols = ["BRL","MXN","ZAR","TRY","KRW","INR","PLN"]
F3_col = ["Brent"]
F4_col = ["EUA"]
F5_cols = ["EPU","GCPU"]
F6_col = ["ICLN"]
F7_col = ["XLE"]
def bloc_mean(cols, src):
    df = pd.DataFrame(index=common_idx)
    for c in cols:
        if c in gb.columns: df[c]=gb[c]
        elif c in ext.columns: df[c]=ext[c]
        else: raise KeyError(c)
    m=df.mean(axis=1)
    return (m-m.mean())/m.std()
F1=bloc_mean(F1_cols, None)
F2=bloc_mean(F2_cols, None)
F3=bloc_mean(F3_col, None)
F4=bloc_mean(F4_col, None)
F5=bloc_mean(F5_cols, None)
F6=bloc_mean(F6_col, None)
F7=bloc_mean(F7_col, None)
bloc=pd.DataFrame({"North":F1,"South":F2,"Brent":F3,"EUA":F4,"Policy":F5,"ICLN":F6,"XLE":F7}, index=common_idx)
bloc=bloc.dropna()
print(bloc.head(2).to_string())
print(bloc.describe().to_string())
out=bloc.copy()
out.insert(0,"Date",out.index.strftime("%Y-%m-%d"))
out_parquet="data/processed/qvar_log_returns_bloc7.parquet"
out.to_parquet(out_parquet)
out.to_csv("data/processed/qvar_log_returns_bloc7.csv",index=False)
print(f"Saved {out_parquet} {out.shape}")
h=hashlib.sha256(open(out_parquet,"rb").read()).hexdigest()
manifest={"snapshot_date":pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S"),"file":out_parquet,"sha256":h,"K":7,"factors":["North","South","Brent","EUA","Policy","ICLN","XLE"],"blocs":{"F1_North":F1_cols,"F2_South":F2_cols,"F3_Brent":F3_col,"F4_EUA":F4_col,"F5_Policy":F5_cols,"F6_ICLN":F6_col,"F7_XLE":F7_col},"common_T":len(common_idx)}
Path("data/processed/bloc7_snapshot_manifest.json").write_text(json.dumps(manifest,indent=2))
print(f"Manifest {h[:16]}")
bloc.to_csv("data/processed/qvar_log_returns_bloc7_R.csv")
