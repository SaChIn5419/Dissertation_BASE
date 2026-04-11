# Research Note 03: Methodological Architecture — QVAR and Tail-Risk Identification

## Abstract
Traditional macroeconomic models, particularly standard Vector Autoregressions (VAR) and ordinary least squares (OLS) connectedness metrics, intrinsically assume that financial returns follow a Gaussian (normal) distribution. This assumption critically fails during systemic climate and geopolitical shocks, where tail events dominate the distribution. This note documents the theoretical justification and implementation of the Quantile Vector Autoregression (QVAR) framework utilized in this dissertation.

## 1. The Gaussian Failure in Climate Finance
During calm periods, climate, commodity, and currency markets may appear relatively disconnected. However, during exogenous shocks (e.g., the Ukraine War or the adoption of the EU CBAM), these markets tightly couple. A standard VAR model, operating at the conditional mean ($\mu$), averages out these extreme correlations, resulting in a fundamentally flawed "smooth" view of connectivity. It fails to capture the "heat" of the moment.

## 2. Quantile Vector Autoregression (QVAR)
To isolate crisis-state behavior, we implemented a QVAR framework. Instead of evaluating the mean, QVAR evaluates the dependencies between variables at specific quantiles ($\tau$) of their conditional distributions.

### 2.1 The Baseline vs. The Tail
The core innovation of our methodology relies on the comparative delta between two specific quantiles:
*   **The Median Baseline ($\tau = 0.50$)**: This captures the "normal" functioning of the global system. It represents the standard, everyday interactions between carbon prices, energy, and fiat currencies.
*   **The Extreme Left Tail ($\tau = 0.05$)**: This captures the 5% worst-case downside shocks (massive negative returns / high stress). This is where contagion occurs.

By estimating the network at $\tau = 0.05$, we force the model to answer: *When one market crashes, how much does it drag the rest of the network down with it?*

## 3. The Total Connectedness Index (TCI)
Using the variance decompositions generated from the QVAR model, we construct the Total Connectedness Index (TCI). 

$$ TCI_{\tau} = \frac{\sum_{i \neq j} \theta_{ij}(\tau)}{\sum_{i,j} \theta_{ij}(\tau)} \times 100 $$

Where $\theta_{ij}(\tau)$ represents the cross-variance share (the percentage of forecast error variance in asset $i$ explained by shocks to asset $j$ at quantile $\tau$). 

Because we calculate the TCI dynamically over a rolling window, we obtain a time-varying index of global systemic fragility. When $TCI_{0.05}$ approaches 100%, it indicates "System Saturation" — a state where no asset acts as a safe haven, and the entire global financial-climate network moves as a single, synchronized unit.
