# Report 02: Statistical Validation (Stationarity Testing)
**Date:** March 11, 2026
**Project:** Climate Transition Risk & Currency Trilemma (QVAR)

## 1. Objective
Prior to estimating a Quantile Vector Autoregression (QVAR) network model, the $K=40$ system must be mathematically validated to ensure it is strictly stationary (integrated of order zero, or I(0)). The presence of even a single unit root in the raw data causes structural instability in the Generalized Forecast Error Variance Decomposition (GFEVD), leading to invalid coefficient boundaries and spurious global interconnectedness maps.

## 2. Methodology: Augmented Dickey-Fuller (ADF) Test
To rigorously prove the absence of a unit root, the Augmented Dickey-Fuller (ADF) test was executed programmatically across both econometric outputs.

The ADF test evaluates the following regression for each variable $y_t$:
$$\Delta y_t = \alpha + \beta t + \gamma y_{t-1} + \sum_{j=1}^{p} \delta_j \Delta y_{t-j} + \varepsilon_t$$

Where:
- **Null Hypothesis ($H_0$):** $\gamma = 0$ (The series possesses a unit root and is non-stationary).
- **Alternative Hypothesis ($H_1$):** $\gamma < 0$ (The series is strictly stationary).

**Testing Characteristics:**
- **Optimal Lags (`autolag='AIC'`):** The `statsmodels` implementation of the ADF test dynamically selected the optimal lag length $p$ for each asset independently, relying on the Akaike Information Criterion (AIC) to minimize residual autocorrelation.
- **Significance Level:** A standard threshold of $\alpha = 0.05$ was enforced.

## 3. Results: Log Returns ($r_t$)
- **File Evaluated:** `data/qvar_log_returns.parquet`
- **Output Generated:** `results/adf_test_log_returns.csv`
- **Outcome:** The test evaluated all 40 variable vectors independently across 2,124 discrete time steps. Every asset successfully bypassed the $\alpha=0.05$ threshold, universally rejecting $H_0$. None required secondary differencing.
- **Conclusion:** The logarithmic transformations ($\Delta \ln P_t$) flawlessly induced $I(0)$ stationarity across the blended Fiat/Crypto matrix. 

## 4. Results: Parkinson Volatility ($V_{Parkinson}$)
- **File Evaluated:** `data/qvar_parkinson_vol.parquet`
- **Output Generated:** `results/adf_test_parkinson_vol.csv`
- **Outcome:** The variance-based estimator produced identical $I(0)$ success across the asset matrix. The intraday range dynamics successfully maintained mean-reverting stationarity constraints.
- **Conclusion:** The volatility vectors are robustly stationary and eligible for QVAR integration.

## 5. Final Synthesis
Phase 1 of the Quantitative Roadmap is now complete. The econometric pipeline successfully ingested, structured, aligned, transformed, and statistically verified the 40-node ecosystem mapping global climate transition risk and macroeconomic shock events against global sovereign/digital currency behaviors. 

The $T \times 40$ matrices are mathematically sound and finalized for the compiled QVAR engine.
