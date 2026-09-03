"""
GB21 Panel Builder: K=21, W=750 target. Hybrid A+B: keep intention, fix math.
7 North +7 South +4 Nexus +3 Green/Brown proxies =21.
- North 7: EUR,GBP,JPY,AUD,CAD,CHF,SEK (BIS top, free-float)
- South 7: BRL,MXN,ZAR,TRY,KRW,INR,PLN (LatAm2 EMEA3 Asia2 EE1)
- Nexus 4: Brent(BZ=F), EUA(KE=F), VIX(^VIX), EPU(macro)
- Proxies 3: ICLN, XLE, ^TNX (GMB spread = ICLN-XLE derived, TNX funding)
No ffill artifact for monthly - EPU only, resampled B but will be MIDAS later.
All z-scored, log-returns.
"""
import pandas as pd, numpy as np, json, hashlib, os
EXT_START="2010-01-01"
EXT_END="2026-01-30"

def load_epu():
    df=pd.read_excel("data/raw/Global_Policy_Uncertainty_Data.xlsx")
    if 'Year' in df.columns:
        df['Year']=pd.to_numeric(df['Year'],errors='coerce')
        df['Month']=pd.to_numeric(df['Month'],errors='coerce')
        df=df.dropna(subset=['Year','Month'])
        df['date']=pd.to_datetime({'year':df['Year'].astype(int),'month':df['Month'].astype(int),'day':1})
        df=df.set_index('date')
        col='GEPU_current' if 'GEPU_current' in df.columns else df.columns[2]
        df=df[[col]].rename(columns={col:'EPU_Index'})
        return df.sort_index()
    return pd.DataFrame()

def prepare_macro():
    epu=load_epu()
    combined=epu
    macro_daily=combined.resample("B").ffill()
    print(f"Macro EPU daily ffill: {macro_daily.shape} {macro_daily.index.min().date()}->{macro_daily.index.max().date()}")
    return macro_daily

def logdiff(x, shift=1.0):
    s=pd.to_numeric(x,errors='coerce')
    if s.dropna().empty: return s
    if s.dropna().min() < -shift:
        shift=-s.dropna().min()+1e-6
    return np.log(s+shift).diff()

def zscore(df): return (df-df.mean())/df.std()

def build_raw():
    import yfinance as yf
    fiat = ["EUR","GBP","JPY","AUD","CAD","CHF","SEK","BRL","MXN","ZAR","TRY","KRW","INR","PLN"]
    fiat_tickers=[f"{c}USD=X" for c in fiat]
    # proxies and nexus
    tickers = fiat_tickers + ['BZ=F','KE=F','^VIX','ICLN','XLE','^TNX']
    print(f"Downloading {len(tickers)} tickers: {tickers}")
    df_raw=yf.download(tickers, start=EXT_START, end=EXT_END, progress=False, auto_adjust=False)
    col_dict={}
    prices=[p for p in ['Open','High','Low','Close','Adj Close'] if p in df_raw.columns.levels[0]]
    for price_type in prices:
        for ticker in df_raw.columns.levels[1]:
            t=str(ticker)
            clean=t.replace('USD=X','').replace('=F','').replace('^','')
            if clean=='KE': clean='EUA'
            elif clean=='VIX': clean='VIX'
            elif clean=='BZ': clean='Brent'
            elif clean=='TNX': clean='TNX'
            col=f"{clean}_{price_type.replace(' ','')}"
            try:
                col_dict[col]=df_raw[(price_type,ticker)]
            except: col_dict[col]=pd.Series(np.nan,index=df_raw.index)
    final=pd.DataFrame(col_dict,index=df_raw.index)
    macro=prepare_macro()
    final=final.join(macro,how='inner')
    final=final.dropna(axis=1,how='all')
    aligned=final.ffill().dropna()
    print(f"Raw aligned {aligned.shape} {aligned.index.min().date()}->{aligned.index.max().date()}")
    return aligned

def process_extended(raw_df):
    df_clean=raw_df.resample('B').last().ffill()
    tickers=sorted({col.split('_')[0] for col in df_clean.columns if '_' in col})
    macro_names=['EPU']
    print(f"Found {len(tickers)} series; transforming...")
    returns_dict={}
    for t in tickers:
        if t in macro_names:
            m=[c for c in df_clean.columns if c.startswith(t)]
            if m: returns_dict[t]=logdiff(df_clean[m[0]])
            continue
        adj=f"{t}_AdjClose"
        close=f"{t}_Close"
        if adj in df_clean.columns and not df_clean[adj].isna().all():
            price=df_clean[adj]
        elif close in df_clean.columns:
            price=df_clean[close]
        else: continue
        # TNX is yield*10, handle: use Close/10
        if t=='TNX':
            price=price/10.0
        price=price.replace(0,np.nan)
        returns_dict[t]=np.log(price/price.shift(1))
    returns=pd.DataFrame(returns_dict,index=df_clean.index)
    # standardise
    returns_z=zscore(returns.dropna(thresh=int(0.9*len(returns.columns))))
    returns_z=returns_z.dropna(how="any")
    price_cols=[c for c in returns_z.columns if c not in macro_names]
    dead=returns_z[price_cols].abs().sum(axis=1)==0
    returns_z=returns_z[~dead]
    returns_z=returns_z.sort_index(axis=1)
    returns_z=returns_z.reindex(columns=sorted(returns_z.columns))
    out=returns_z.copy()
    out.insert(0,"Date",out.index.strftime('%Y-%m-%d'))
    return out

def main():
    os.makedirs("data/processed",exist_ok=True)
    os.makedirs("results",exist_ok=True)
    raw,_ = build_raw(), None
    raw_path="data/processed/trilemma_qvar_GB21.parquet"
    raw.to_parquet(raw_path)
    print(f"Raw GB21 saved {raw_path} {raw.shape}")
    ret=process_extended(raw)
    # filter to K=21 exactly (drop extra cols like TNX_*, keep only base returns)
    # ret has columns Date + 21 tickers? Check
    print(f"GB21 returns {ret.shape} columns {list(ret.columns)}")
    # ensure K=21: expected 14 FX +3 energy/nex +3 proxies + EPU =21
    expected=["AUD","BRL","Brent","CAD","CHF","EPU","EUA","EUR","GBP","ICLN","INR","JPY","KRW","MXN","PLN","SEK","TRY","VIX","XLE","ZAR","TNX"]
    # TNX may be present as TNX, ensure
    cols=[c for c in ret.columns if c!="Date"]
    print(f"Actual K {len(cols)} vs expected 21")
    # filter to expected if extra
    keep=[c for c in expected if c in ret.columns]
    if len(keep)!=21:
        print(f"WARNING: keep {len(keep)} !=21, keeping all {cols}")
        keep=cols
    ret=ret[["Date"]+sorted(keep)]
    ret_parquet="data/processed/qvar_log_returns_GB21.parquet"
    ret.to_parquet(ret_parquet)
    ret.drop(columns=["Date"]).to_csv("data/processed/qvar_log_returns_GB21.csv",index=False)
    # also create with Date for R
    ret.to_csv("data/processed/qvar_log_returns_GB21_withDate.csv",index=False)
    print(f"GB21 log returns saved {ret_parquet} {ret.shape} {ret['Date'].iloc[0]}->{ret['Date'].iloc[-1]}")
    # manifest
    h=hashlib.sha256(open(ret_parquet,'rb').read()).hexdigest()
    manifest={"snapshot_date":pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S'),"download_window":f"{EXT_START}->{EXT_END}","file":ret_parquet,"sha256":h,"K":len(keep),"nodes":sorted(keep),"note":"GB21 7N+7S+4Nexus+3Proxies SEK+INR, W750 target, z-scored"}
    with open("data/processed/GB21_snapshot_manifest.json","w") as f: json.dump(manifest,f,indent=2)
    print(f"Pinned GB21 manifest {h[:16]}")
    # ADF
    try:
        from src import config_loader
        import importlib
        validate=importlib.import_module("01_data_pipeline").validate_stationarity
        r=pd.read_parquet(ret_parquet).drop(columns=["Date"])
        adf=validate(r,"GB21 Log Returns")
        adf.to_csv("results/adf_test_GB21_log_returns.csv")
        print(adf.head())
    except Exception as e: print(f"ADF skipped {e}")

if __name__=="__main__": main()
