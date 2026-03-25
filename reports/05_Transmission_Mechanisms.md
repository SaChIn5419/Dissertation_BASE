# Research Note 05: Transmission Mechanisms and Amplification Spread

## Abstract
Identifying that risk exports exist is insufficient; a robust analysis must establish *how* the contagion propagates. This note details the dual transmission mechanisms identified in our framework: the role of macroeconomic energy support (Brent Volatility) and the "Amplification Spread" (Crypsis) that acts as the contagion magnifier.

## 1. The Energy Nexus Canvas
Financial markets do not operate in a vacuum. The propagation of a shock from the EUA (Carbon) to the Global South requires a transmission medium. In our empirical setup, **Brent Crude Parkinson Volatility** acts as the overarching macroeconomic "canvas".

### Empirical Finding:
We observe that extreme systemic connectivity ($TCI_{0.05} > 95\%$) almost exclusively coincides with periods where Brent Volatility breaches its trailing threshold. This proves that high-energy volatility effectively "lubricates" the transmission channels. When energy markets are unstable, the fundamental input costs for global trade are unknown, causing risk vectors to violently align.

## 2. The Amplification Spread (Tail vs. Baseline Delta)
To isolate the exact contagion mechanic, we calculated the "Amplification Spread". This is defined strictly as the mathematical difference between the network's connectedness during a crisis (the left tail) and its connectedness during normal operations (the median).

$$ Spread_t = TCI_{0.05, t} - TCI_{0.50, t} $$

### 2.1 Why the Spread Matters
If $TCI_{0.05}$ equaled $TCI_{0.50}$, it would mean the system behaves exactly the same regardless of whether the market is crashing or trending sideways. Our results show the exact opposite.

During the Ukraine War and CBAM adoption, the Amplification Spread peaks at roughly **~30 percentage points**. This confirms the existence of a highly non-linear transmission mechanism.

### 2.2 Systemic Crypsis
This 30-point spread implies that under normal conditions, certain cross-cluster correlations appear low or non-existent (Crypto and Commodity, Fiat and Carbon). They exhibit "Crypsis" — they look like diversified, safe-haven assets. 
However, the moment a deep systemic shock hits, these hidden correlations activate. The 30-point spread is the empirical measurement of those dormant transmission lines waking up and dragging the entire global market into a unified downward trajectory.
