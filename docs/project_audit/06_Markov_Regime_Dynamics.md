# Research Note 06: Markov Regime Dynamics and Persistence

## Abstract
To determine whether the Amplification Spread described in Note 05 is a series of random, one-off events or a structurally sustained "state" of the system, we applied a Markov Regime-Switching econometric model. This note outlines the logic behind using regime analysis to prove the persistence of high-contagion states.

## 1. The Non-Linearity Problem
Standard time-series models assume parameters (means, variances, autocorrelations) are constant over time. If we modeled our Tail Asymmetry Gap ($TCI_{0.05} - TCI_{0.50}$) with an OLS regression, the model would produce a single averaged coefficient. This would fail to capture the reality that financial systems experience volatile, discrete "breaks" in behavior.

## 2. The Markov-Switching Architecture
We utilized a 2-State Markov-Switching Dynamic Regression model on the Tail Asymmetry Gap. 
The model endogenously (without user-defined dates) scans the data and separates it into two states based on distinct means ($\mu$) and variances ($\sigma^2$):

*   **Regime 0 (The Tranquil Regime)**: Characterized by a low mean asymmetry. The gap between tail-risk and baseline risk is small. The network is relaxed.
*   **Regime 1 (The Crisis Regime)**: Characterized by a highly elevated mean asymmetry ($\mu \approx 18.28$ in our sample) and extreme variance. The network is tightly coupled and hyper-reactive.

## 3. Transition Probabilities and the "Hotel California" Effect
The most critical output of the Markov model is not the identification of the regimes, but the **Transition Matrix**—the mathematical probability of moving from one regime to another.

In our findings, the persistence probability of the Crisis Regime (the chance that if you are in a crisis today, you will still be in a crisis tomorrow) is roughly:
$$ P(S_t=1 | S_{t-1}=1) \approx 0.997 $$

### The Implication for Policy
This near-100% persistence is catastrophic for emerging markets (the Global South). It proves the "Hotel California" effect in systemic risk: entering a crisis state is easy, but leaving it is incredibly difficult. Once a massive climate-policy shock aligns the global system into a high-contagion state, the system tends to lock into that state for an extended duration. It is not a fleeting anomaly; it is a persistent phase shift.
