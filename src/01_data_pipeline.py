"""
==============================================================================
MODULE 1: DATA PIPELINE
==============================================================================
Consolidates: data_pipeline.py, macro_loader.py, process_qvar_data.py,
              stitch_results.py, validate_stationarity.py

Usage:
    python 01_data_pipeline.py ingest      # Download raw data via yfinance
    python 01_data_pipeline.py transform   # Log returns + Parkinson volatility
    python 01_data_pipeline.py stitch      # Merge tau=0.05 and tau=0.50 TCI
    python 01_data_pipeline.py validate    # ADF stationarity tests (full diagnostics)
    python 01_data_pipeline.py all         # Run full pipeline

Output Files:
    results/adf_test_log_returns.csv       # Full ADF diagnostic table
    results/adf_test_parkinson_vol.csv     # Full ADF diagnostic table
    results/data_quality_report.txt        # Sample metrics + missingness audit
==============================================================================
"""
import sys
import os
import pandas as pd
import numpy as np

# ============================================================================
# SECTION A: MACRO LOADERS (from macro_loader.py)
# ============================================================================

def load_cci():
    path = "data/raw/CCI.xlsx"
    if not os.path.exists(path): return pd.DataFrame()
    df = pd.read_excel(path)
    def parse_m(s):
        if not isinstance(s, str) or 'm' not in s: return pd.to_datetime(s)
        return pd.to_datetime(s.replace('m', '-') + '-01')
    dates = df.iloc[:, 0].apply(parse_m)
    df = df.iloc[:, 1:]
    df.index = pd.to_datetime(dates)
    df.index.name = 'date'
    df = df[[df.columns[0]]].rename(columns={df.columns[0]: 'CCI_Index'})
    return df.sort_index()

def load_gcpu():
    path = "data/raw/GCPU.xlsx"
    if not os.path.exists(path): return pd.DataFrame()
    df = pd.read_excel(path)
    df.iloc[:, 0] = pd.to_datetime(df.iloc[:, 0])
    df = df.set_index(df.columns[0])
    df = df[[df.columns[1]]].rename(columns={df.columns[1]: 'GCPU_Index'})
    return df.sort_index()

def load_epu():
    path = "data/raw/Global_Policy_Uncertainty_Data.xlsx"
    if not os.path.exists(path): return pd.DataFrame()
    df = pd.read_excel(path)
    if 'Year' in df.columns and 'Month' in df.columns:
        df['Year'] = pd.to_numeric(df['Year'], errors='coerce')
        df['Month'] = pd.to_numeric(df['Month'], errors='coerce')
        df = df.dropna(subset=['Year', 'Month'])
        df['date'] = pd.to_datetime({'year': df['Year'].astype(int),
                                     'month': df['Month'].astype(int),
                                     'day': 1})
        df = df.set_index('date')
        col = 'GEPU_current' if 'GEPU_current' in df.columns else df.columns[2]
        df = df[[col]].rename(columns={col: 'EPU_Index'})
        return df.sort_index()
    return pd.DataFrame()

def load_gpr():
    path = "data/raw/data_gpr_export.xls"
    if not os.path.exists(path): return pd.DataFrame()
    df = pd.read_excel(path)
    df.iloc[:, 0] = pd.to_datetime(df.iloc[:, 0])
    df = df.set_index(df.columns[0])
    df = df[['GPR']].rename(columns={'GPR': 'GPR_Index'})
    return df.sort_index()

def prepare_macro_block():
    print(">> Processing Industrial Macro Block (CCI, GCPU, EPU, GPR)...")
    cci = load_cci()
    gcpu = load_gcpu()
    epu = load_epu()
    gpr = load_gpr()
    indices = {"CCI": cci, "GCPU": gcpu, "EPU": epu, "GPR": gpr}
    valid_dfs = [df for df in indices.values() if not df.empty]
    if not valid_dfs:
        print("CRITICAL: All macro loads failed.")
        return pd.DataFrame()
    combined = pd.concat(valid_dfs, axis=1)
    macro_daily = combined.resample("B").ffill()
    processed = (macro_daily - macro_daily.mean()) / macro_daily.std()
    print(f">> Macro block localized: {processed.shape}")
    return processed

# ============================================================================
# SECTION B: RAW DATA INGESTION (from data_pipeline.py)
# ============================================================================

BLOC_A = ['EUR', 'GBP', 'JPY', 'CHF', 'AUD', 'CAD', 'NZD', 'SEK', 'NOK', 'DKK']
BLOC_B = ['INR', 'BRL', 'ZAR', 'IDR', 'MXN', 'SAR', 'TRY', 'CNY',
          'SGD', 'HKD', 'KRW', 'TWD', 'MYR', 'THB', 'PHP', 'CLP',
          'COP', 'PEN', 'HUF', 'PLN', 'CZK', 'ILS']
BLOC_C = ['BTC-USD', 'ETH-USD', 'ADA-USD']
BLOC_D = ['BZ=F', 'NG=F']

def build_trilemma_matrix(start_date="2010-01-01", end_date="2026-03-14"):
    import yfinance as yf
    fiat_tickers = [f"{c}USD=X" for c in BLOC_A + BLOC_B]
    all_endogenous_tickers = fiat_tickers + BLOC_C + BLOC_D
    exogenous_tickers = ['KE=F', '^VIX']
    master_ticker_list = all_endogenous_tickers + exogenous_tickers
    print(f"Initializing extraction for {len(master_ticker_list)} assets...")
    df_raw = yf.download(master_ticker_list, start=start_date, end=end_date, auto_adjust=False)
    col_dict = {}
    prices = [p for p in ['Open', 'High', 'Low', 'Close', 'Adj Close', 'Volume'] if p in df_raw.columns.levels[0]]
    for price_type in prices:
        for ticker in df_raw.columns.levels[1]:
            ticker_str = str(ticker)
            clean_ticker = ticker_str.replace('USD=X', '').replace('-USD', '').replace('=F', '')
            if clean_ticker == 'KE': clean_ticker = 'EUA'
            elif clean_ticker == '^VIX': clean_ticker = 'VIX'
            elif clean_ticker == 'BZ': clean_ticker = 'Brent'
            elif clean_ticker == 'NG': clean_ticker = 'NatGas'
            col_name = f"{clean_ticker}_{price_type.replace(' ', '')}"
            try:
                col_dict[col_name] = df_raw[(price_type, ticker)]
            except KeyError:
                col_dict[col_name] = pd.Series(np.nan, index=df_raw.index)
    final_df = pd.DataFrame(col_dict, index=df_raw.index)
    macro_block = prepare_macro_block()
    final_df = final_df.join(macro_block, how='inner')
    final_df = final_df.dropna(axis=1, how='all')
    aligned_data = final_df.ffill().dropna()
    return aligned_data

# ============================================================================
# SECTION C: ECONOMETRIC TRANSFORMS (from process_qvar_data.py)
# ============================================================================

def process_qvar_data(input_file="data/processed/trilemma_qvar_returns.parquet"):
    print(f"Loading local dataset: {input_file}")
    df = pd.read_parquet(input_file)
    df_bday = df.resample('B').last()
    df_clean = df_bday.ffill()
    columns = df_clean.columns
    tickers = sorted(list(set([col.split('_')[0] for col in columns if '_' in col])))
    print(f"Found {len(tickers)} unique assets. Processing mathematical transformations...")
    returns_dict = {}
    parkinson_dict = {}
    for ticker in tickers:
        high_col = f"{ticker}_High"
        low_col = f"{ticker}_Low"
        close_col = f"{ticker}_Close"
        adj_close_col = f"{ticker}_AdjClose"
        if ticker in ['EPU', 'CPU', 'GPR', 'VIX', 'CCI', 'GCPU']:
            col_name_match = [c for c in df_clean.columns if c.startswith(ticker)]
            if col_name_match:
                target_col = col_name_match[0]
                if ticker in ['VIX']:
                    price_series = df_clean[target_col].replace(0, np.nan)
                    returns_dict[ticker] = np.log(price_series / price_series.shift(1))
                else:
                    returns_dict[ticker] = df_clean[target_col]
            continue
        if adj_close_col in df_clean.columns and not df_clean[adj_close_col].isna().all():
            price_series = df_clean[adj_close_col]
        elif close_col in df_clean.columns:
            price_series = df_clean[close_col]
        else:
            continue
        price_series = price_series.replace(0, np.nan)
        returns_dict[ticker] = np.log(price_series / price_series.shift(1))
        if high_col in df_clean.columns and low_col in df_clean.columns:
            h = df_clean[high_col].replace(0, np.nan)
            l = df_clean[low_col].replace(0, np.nan)
            valid_mask = (h >= l) & (l > 0)
            vol_series = pd.Series(np.nan, index=df_clean.index)
            vol_series[valid_mask] = np.sqrt((1 / (4 * np.log(2))) * (np.log(h[valid_mask] / l[valid_mask]))**2)
            parkinson_dict[ticker] = vol_series
    returns_df = pd.DataFrame(returns_dict, index=df_clean.index)
    parkinson_df = pd.DataFrame(parkinson_dict, index=df_clean.index)
    fiat_cols = [c for c in returns_df.columns if c not in ['BTC', 'ETH', 'ADA']]
    is_dead_day = returns_df[fiat_cols].abs().sum(axis=1) == 0
    threshold = int(0.9 * len(returns_df.columns))
    final_returns_df = returns_df[~is_dead_day].dropna(thresh=threshold)
    final_parkinson_df = parkinson_df[~is_dead_day].dropna(thresh=threshold)
    final_returns_df.to_csv("data/processed/qvar_log_returns.csv")
    final_returns_df.to_parquet("data/processed/qvar_log_returns.parquet")
    final_parkinson_df.to_csv("data/processed/qvar_parkinson_vol.csv")
    final_parkinson_df.to_parquet("data/processed/qvar_parkinson_vol.parquet")
    print(f"\n--- Econometric Transformation Complete ---")
    print(f"Log Returns Dimensions (T x K): {final_returns_df.shape}")
    print(f"Parkinson Volatility Dimensions (T x K): {final_parkinson_df.shape}")

# ============================================================================
# SECTION D: TCI STITCHING (from stitch_results.py)
# ============================================================================

def stitch_tci_results():
    print("Stitching 0.05 and 0.50 TCI results...")
    df_05 = pd.read_csv("qvar_engine/qvar_tci_results_05.csv")
    df_05 = df_05.rename(columns={"TCI": "TCI_Crisis_05"})
    df_50 = pd.read_csv("qvar_engine/qvar_tci_results_50.csv")
    final_df = pd.merge(df_05, df_50, on="Window")
    final_df.to_csv("qvar_engine/qvar_tci_results.csv", index=False)
    print(f"Successfully stitched {len(final_df)} rows into `qvar_engine/qvar_tci_results.csv`.")

# ============================================================================
# SECTION E: STATIONARITY VALIDATION — FULL DIAGNOSTICS (from validate_stationarity.py)
# ============================================================================

def validate_stationarity(returns_matrix, dataset_name, significance_level=0.05):
    """
    Full ADF diagnostic table with:
      - Optimal lag (AIC)
      - Test statistic
      - p-value
      - 1%, 5%, 10% critical values
      - T (usable observations)
      - Verdict
    """
    from statsmodels.tsa.stattools import adfuller
    print(f"\n{'='*70}")
    print(f"AUGMENTED DICKEY-FULLER TESTS: {dataset_name}")
    print(f"{'='*70}")
    print(f"H₀: Series contains a unit root (non-stationary)")
    print(f"H₁: Series is stationary")
    print(f"Lag selection: AIC (automatic)")
    print(f"Significance level: α = {significance_level}")
    print(f"Variables: K = {returns_matrix.shape[1]}")
    print(f"Sample size: T = {returns_matrix.shape[0]}")
    print(f"{'='*70}\n")

    adf_results = []
    failed_variables = []
    for column in returns_matrix.columns:
        series = returns_matrix[column].dropna()
        result = adfuller(series, autolag='AIC')
        test_statistic = result[0]
        p_value = result[1]
        lags_used = result[2]
        n_obs = result[3]
        critical_values = result[4]
        is_stationary = p_value < significance_level
        if not is_stationary:
            failed_variables.append(column)
        adf_results.append({
            'Variable': column,
            'ADF_Statistic': round(test_statistic, 4),
            'p_value': round(p_value, 6),
            'Lags_AIC': lags_used,
            'N_obs': n_obs,
            'CV_1pct': round(critical_values['1%'], 4),
            'CV_5pct': round(critical_values['5%'], 4),
            'CV_10pct': round(critical_values['10%'], 4),
            'Stationary_at_5pct': is_stationary,
            'Reject_H0': is_stationary
        })

    results_df = pd.DataFrame(adf_results).set_index('Variable')

    # Print full table
    print(f"{'Variable':<10} {'ADF Stat':>10} {'p-value':>10} {'Lags':>5} {'N':>6} "
          f"{'CV 1%':>8} {'CV 5%':>8} {'CV 10%':>8} {'Reject H₀':>10}")
    print("-" * 90)
    for _, row in results_df.iterrows():
        verdict = "YES ***" if row['p_value'] < 0.01 else "YES **" if row['p_value'] < 0.05 else "YES *" if row['p_value'] < 0.10 else "NO"
        print(f"{row.name:<10} {row['ADF_Statistic']:>10.4f} {row['p_value']:>10.6f} {row['Lags_AIC']:>5} "
              f"{row['N_obs']:>6.0f} {row['CV_1pct']:>8.4f} {row['CV_5pct']:>8.4f} {row['CV_10pct']:>8.4f} {verdict:>10}")

    print(f"\n{'='*70}")
    n_pass = len(results_df) - len(failed_variables)
    print(f"SUMMARY: {n_pass}/{len(results_df)} variables reject H₀ at α = {significance_level}")
    if len(failed_variables) == 0:
        print(f"VERDICT: ALL VARIABLES ARE STATIONARY I(0). Data is suitable for QVAR estimation.")
    else:
        print(f"WARNING: {len(failed_variables)} non-stationary variables detected: {failed_variables}")
        print(f"ACTION REQUIRED: Consider differencing or removing these variables.")
    print(f"{'='*70}")

    return results_df

def _data_quality_report(returns_df, parkinson_df):
    """Generate a complete data quality report."""
    os.makedirs("results", exist_ok=True)
    with open("results/data_quality_report.txt", "w") as f:
        f.write("=" * 70 + "\n")
        f.write("DATA QUALITY REPORT\n")
        f.write("=" * 70 + "\n\n")

        f.write("1. SAMPLE SPECIFICATION\n")
        f.write(f"   Log Returns: T = {returns_df.shape[0]}, K = {returns_df.shape[1]}\n")
        f.write(f"   Parkinson Vol: T = {parkinson_df.shape[0]}, K = {parkinson_df.shape[1]}\n")
        f.write(f"   Date Range: {returns_df.index.min().date()} to {returns_df.index.max().date()}\n")
        f.write(f"   Frequency: Business-day (5-day)\n\n")

        f.write("2. MISSINGNESS AUDIT\n")
        miss_ret = returns_df.isna().sum()
        miss_vol = parkinson_df.isna().sum()
        f.write(f"   Log Returns — Max missing: {miss_ret.max()} ({miss_ret.idxmax()})\n")
        f.write(f"   Log Returns — Total missing cells: {returns_df.isna().sum().sum()} / {returns_df.size}\n")
        f.write(f"   Parkinson Vol — Max missing: {miss_vol.max()} ({miss_vol.idxmax()})\n")
        f.write(f"   Parkinson Vol — Total missing cells: {parkinson_df.isna().sum().sum()} / {parkinson_df.size}\n\n")

        f.write("3. DESCRIPTIVE STATISTICS (Log Returns)\n")
        f.write(f"   {'Variable':<10} {'Mean':>12} {'Std':>12} {'Skew':>10} {'Kurt':>10} {'Min':>12} {'Max':>12}\n")
        f.write("   " + "-" * 80 + "\n")
        for col in returns_df.columns:
            s = returns_df[col].dropna()
            f.write(f"   {col:<10} {s.mean():>12.6f} {s.std():>12.6f} {s.skew():>10.4f} "
                    f"{s.kurtosis():>10.4f} {s.min():>12.6f} {s.max():>12.6f}\n")

        f.write(f"\n4. ZERO-RETURN DAYS (Dead Market Detection)\n")
        fiat_cols = [c for c in returns_df.columns if c not in ['BTC', 'ETH', 'ADA']]
        zero_days = (returns_df[fiat_cols].abs().sum(axis=1) == 0).sum()
        f.write(f"   Days where all fiat returns = 0: {zero_days}\n")
        f.write(f"   These days are EXCLUDED from the final sample.\n")

    print(f">> Saved: results/data_quality_report.txt")

def run_validation():
    returns_path = "data/processed/qvar_log_returns.parquet"
    parkinson_path = "data/processed/qvar_parkinson_vol.parquet"
    if os.path.exists(returns_path):
        df_returns = pd.read_parquet(returns_path)
    else:
        print(f"ERROR: {returns_path} not found."); return
    if os.path.exists(parkinson_path):
        df_parkinson = pd.read_parquet(parkinson_path)
    else:
        print(f"ERROR: {parkinson_path} not found."); return

    # Full diagnostic tables
    adf_returns = validate_stationarity(df_returns, "Log Returns")
    adf_returns.to_csv("results/adf_test_log_returns.csv")

    adf_parkinson = validate_stationarity(df_parkinson, "Parkinson Volatility")
    adf_parkinson.to_csv("results/adf_test_parkinson_vol.csv")

    # Data quality report
    _data_quality_report(df_returns, df_parkinson)

    print("\nADF diagnostic tables and data quality report saved to results/.")

# ============================================================================
# CLI ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    os.makedirs("results", exist_ok=True)
    os.makedirs("data/processed", exist_ok=True)
    stage = sys.argv[1] if len(sys.argv) > 1 else "all"

    if stage in ("ingest", "all"):
        print("=" * 60)
        print("STAGE 1: RAW DATA INGESTION")
        print("=" * 60)
        trilemma_matrix = build_trilemma_matrix()
        trilemma_matrix.to_csv("data/processed/trilemma_qvar_returns.csv")
        trilemma_matrix.to_parquet("data/processed/trilemma_qvar_returns.parquet")
        print(f"System Dimensions (T x K): {trilemma_matrix.shape}")

    if stage in ("transform", "all"):
        print("=" * 60)
        print("STAGE 2: ECONOMETRIC TRANSFORMATION")
        print("=" * 60)
        process_qvar_data()

    if stage in ("stitch", "all"):
        print("=" * 60)
        print("STAGE 3: TCI STITCHING")
        print("=" * 60)
        stitch_tci_results()

    if stage in ("validate", "all"):
        print("=" * 60)
        print("STAGE 4: STATIONARITY VALIDATION & DATA QUALITY")
        print("=" * 60)
        run_validation()

    print("\n>> Pipeline module complete.")
