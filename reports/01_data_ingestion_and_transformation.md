# Report 01: Data Ingestion & Econometric Transformation
**Date:** March 11, 2026
**Project:** Climate Transition Risk & Currency Trilemma (QVAR)

## 1. Objective
To construct a globally representative, daily frequency dataset capturing 40 critical nodes in the international financial system. The primary goal is to isolate the structural exchange rate shocks driven by carbon pricing (ICE EUA Futures) and exogenous macro-regimes (EPU, CPU, GPR) without violating the strict geometric and econometric constraints of a Vector Autoregression (VAR) system. Utilizing the VIX as a Global Financial Stress Proxy natively controls for omitted variable bias during systemic shocks.

## 2. Theoretical Framework & Component Definition
The variables were partitioned into logical structural blocs:
- **Bloc A (Global North):** `EUR, GBP, JPY, CHF, AUD, CAD, NZD, SEK, NOK, DKK`. These 10 currencies represent policy-setters and advanced economies. *(Note: AUD and CAD acts as a quantitative control group as resource exporters).*
- **Bloc B (Global South):** `INR, BRL, ZAR, IDR, MXN, SAR, TRY, CNY, SGD, HKD, KRW, TWD, MYR, THB, PHP, CLP, COP, PEN, HUF, PLN, CZK, ILS`. These 22 currencies represent transition-exposed, manufacturing-heavy Emerging Markets. *(Note: The Russian Ruble, RUB, was excised and replaced with the Saudi Riyal, SAR, to prevent post-2022 sanction-induced matrix singularities).*
- **Bloc C (The Digital Frontier):** `BTC, ETH, ADA`. Cryptocurrencies added to evaluate decentralized capital flight.
- **Exogenous Drivers:** `EUA (ICE Carbon Futures Proxied via KE=F), Daily EPU (USEPUINDXD), Monthly CPU (CHINACPU), Daily GPR (GPRHIC), and the CBOE Volatility Index (VIX)`. Measures explicit climate regulatory panic and wider geopolitical shocks, using the VIX to strictly identify and filter out generic global liquidity panics from climate structural shocks natively within the Generalized Forecast Error Variance Decomposition (GFEVD) framework.

## 3. Data Ingestion Methodology (Pipeline 1)
- **Source:** Yahoo Finance API (`yfinance` library in Python).
- **Format:** OHLCV (Open, High, Low, Close, Volume) merged with independent 1D CSV pulls from FRED endpoints.
- **Sample Period:** 2010-01-01 to 2026-01-01.
- **Status:** Retrieved successfully, extracting 2,975 global trading days for all 40 assets.

## 4. Econometric Transformation (Pipeline 2)
Directly inputting OHLCV into a VAR model triggers two critical failures:
1. **The "Curse of Dimensionality" (System Collapse):** A $K=200$ system (40 assets $\times$ 5 metrics) would require estimating thousands of parameters for just a single lag ($p=1$), instantly destroying degrees of freedom and overfitting the 2,500 day sample distribution.
2. **Matrix Singularity:** Open, High, Low, and Close prices for a single asset exhibit near-perfect collinearity. This forces the Variance-Covariance matrix ($\Sigma$) to become singular and uninvertible, completely halting the calculation of the Generalized Forecast Error Variance Decomposition (GFEVD) required for the network spillover index.

To avoid this, we mathematically compressed the raw prices offline into two strict $1D$ vectors per asset:
- **Log Returns ($r_t$):** Calculated as $r_t = \ln(P_t / P_{t-1})$ using Adjusted Close. Assesses standard day-to-day conditional mean spillovers.
- **Parkinson Volatility ($V_{Parkinson}$):** Calculated as $V_t = \frac{1}{4 \ln(2)} \left( \ln\frac{H_t}{L_t} \right)^2$. Assesses extreme intraday variance without relying on OTC FX volume (which suffers from "fake volume" reporting biases).

## 5. Business-Time Alignment (Solving the Mixed-Calendar Problem)
Traditional Finance (Fiat/Carbon) trades 5 days a week, while the Digital Frontier (Crypto) trades 24/7. When evaluated on a strict 7-day calendar, fiat currencies freeze over the weekend, artificially pumping the distribution median full of absolute zeroes ($r_t = 0.00$). When fitting a Quantile VAR at the $\tau = 0.05$ tail, this artificial variance compression heavily distorts the estimation mapping.

**The Solution:**
1. **Resampling:** The dataset was forcibly downsampled to a strict **Global Business Day (5-day)** calendar (`pd.DataFrame.resample('B')`).
2. **Weekend Risk Accumulation:** Crypto weekend volatility was mathematically accumulated into the Monday return: $\ln(\text{Monday}) - \ln(\text{Friday})$.
3. **Holiday Forward-Filling:** Asynchronous regional holidays (e.g., July 4th in the US) were handled using a forward-fill mechanism ($\text{ffill}$), ensuring only the closed market experienced a zero-return conditionally. 
4. **Systemic Deep Clean:** If the absolute sum of all fiat returns on any given day was essentially zero (e.g., Global Christmas or New Years), that entire row was purged from the sample. 

## 6. Project Reorganization & Final Output
Scripts have been relocated to the `src/` directory, while transformations are stored in `data/`. Older debug scripts were removed to maintain a clean workspace. 

**Final Processed Files:**
- `data/qvar_log_returns.parquet` (2124 x 40)
- `data/qvar_log_returns.csv` (2124 x 40)
- `data/qvar_parkinson_vol.parquet` (2124 x 36)
- `data/qvar_parkinson_vol.csv` (2124 x 36)

**Next Steps:**
- Verification of time-series stationarity (ADF/KPSS testing) and configuring the QVAR equations.
