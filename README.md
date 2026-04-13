# Statistical Arbitrage via Cointegration & Dynamic Hedge Estimation

## Overview

We aim to identify whether **statistically detectable relationships** between assets could be exploited for profit.

Specifically by identify pairs of assets whose prices move together over larger amounts of time, and construct a **mean-reverting spread** that generates trading signals when it deviates from equilibrium (using the pairs relationship as a normalization).

---

## Problem Statement

Prices of assets are typically:
- non-stationary
- noisy
- difficult to model directly

However, pairs of (uncorrelated by definition) assets may exhibit a **stable long-term relationship**.

We aim to:
1. Identify such pairs using statistical tests (testing for cointegration via the Engle Granger Test)
https://en.wikipedia.org/wiki/Cointegration
https://www.statisticshowto.com/engle-granger-test/
2. Construct a spread that's roughly stationary
3. Trade deviations from equilibrium

---

## Methodology

### 1. Cointegration

We test whether two price series $ X_t $ and $ Y_t $ satisfy:

$$
Y_t = \beta X_t + \epsilon_t
$$

If the residual $ \epsilon_t $ is stationary, the pair is cointegrated.

This is tested using the **Engle–Granger cointegration test**.

---

### 2. Spread Construction

$$
\text{spread}_t = Y_t - \beta X_t
$$

This spread should be mean-reverting if the pair is cointegrated.

---

### 3. Signal Generation

We standardise the spread:

$$
z_t = \frac{\text{spread}_t - \mu}{\sigma}
$$

Trading rules:
- $ z_t > +2 $: short spread
- $ z_t < -2 $: long spread
- exit when $ z_t \to 0 $

---

### 4. Dynamic Hedge Ratio (Kalman Filter)

Instead of assuming a constant $ \beta $, we model:

$$
\beta_t = \beta_{t-1} + \eta_t
$$

This allows the relationship between assets to evolve over time.

---

### 5. Backtesting

The strategy is evaluated using:
- cumulative PnL
- Sharpe ratio
- maximum drawdown

Realistic assumptions:
- transaction costs
- no lookahead bias
- out-of-sample validation

---

## Goals

- Determine whether cointegration-based signals produce consistent returns
- Compare static vs dynamic hedge ratios
- Evaluate robustness under realistic trading constraints
- Understand how noise and regime changes affect performance

---

## Expected Insights

- Mean-reversion signals degrade out-of-sample
- Transaction costs significantly reduce profitability
- Dynamic models improve fit but increase turnover
- Statistical relationships are unstable over time
---


