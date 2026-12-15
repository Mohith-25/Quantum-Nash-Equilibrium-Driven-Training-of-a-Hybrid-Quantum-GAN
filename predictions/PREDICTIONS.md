# Daily next-day forecasts: 8-ETF portfolio

Model **QNE-GAN (Nash mixture) (calibrated)** (run `classical_qne_s0`) · equal-weight SPY, QQQ, IWM, EFA, EEM, TLT, HYG, GLD · prices through **2026-12-14** · updated 2026-12-15T03:52:21+00:00 UTC

Each forecast is made after a US close, for the next trading day, using only prices up to that close. It is a *risk* forecast (a range and a loss limit), not a price or direction call.

**Right or wrong?** ✅ the portfolio landed inside the predicted 90% range with no VaR breach · 🔼 it rose more than the 95th percentile (a miss, but on the safe side) · ⚠️ the loss exceeded the 95% VaR · ❌ the loss exceeded the 99% VaR. A well-calibrated model is still expected to miss the 90% range on about 1 day in 10 and the 95% VaR on about 1 day in 20.

## 🔮 Next forecast: 2026-12-15 (made after the 2026-12-14 close)

| Measure | Value |
|---|---|
| 90% range for the portfolio | -2.16% to +3.06% |
| Median return | +0.23% |
| Chance the portfolio is up | 56% |
| VaR 95% / VaR 99% (max loss) | 2.16% / 3.16% |
| Expected shortfall 97.5% | 3.16% |
| Regime | 20-day vol 22.2% ann. · 5-day return -2.15% · avg corr 0.52 |

| ETF | 5th pct | Median | 95th pct | VaR 99% |
|---|---|---|---|---|
| SPY | -3.72% | +0.16% | +4.01% | 5.63% |
| QQQ | -3.89% | +0.82% | +11.03% | 5.74% |
| IWM | -3.38% | +0.30% | +8.34% | 5.96% |
| EFA | -2.72% | +0.35% | +2.97% | 4.18% |
| EEM | -3.97% | +1.10% | +6.40% | 6.54% |
| TLT | -2.46% | +0.45% | +2.19% | 2.66% |
| HYG | -0.35% | -0.00% | +0.39% | 0.56% |
| GLD | -6.29% | -2.26% | +1.37% | 7.23% |

![forecast](charts/2026-12-14_open.png)

## 📊 Track record

278 scored days: 14 issued live, 264 backfilled (replayed after the job was set up, each using only prices up to the previous close). These are risk forecasts, not trading signals or investment advice.

| Check | Result | Expected if calibrated |
|---|---|---|
| Right (inside range or safe-side miss) | 98.6% | ~95% |
| Inside the 90% range | 96.8% | 90% |
| Loss beyond VaR 95% | 4 days (1.4%) | 5% |
| Loss beyond VaR 99% | 1 days (0.4%) | 1% |
| ETFs inside their own 90% range | 92.5% | 90% |
| Direction (up/down) | 48.2% | ~50% (not a direction model) |

## 🗓️ Daily log (newest first, click a day to expand)

<details>
<summary>✅ <b>2026-12-14</b>: actual -0.84% · range -2.20% to +3.22% · VaR99 3.25% · live</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-12-11 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.87% to +4.15% | -1.11% | ✅ |
| QQQ | -4.08% to +11.63% | -1.37% | ✅ |
| IWM | -3.42% to +8.57% | -0.89% | ✅ |
| EFA | -2.83% to +3.04% | -0.92% | ✅ |
| EEM | -4.04% to +6.55% | -1.47% | ✅ |
| TLT | -2.50% to +2.12% | +0.68% | ✅ |
| HYG | -0.40% to +0.39% | -0.03% | ✅ |
| GLD | -6.18% to +1.50% | -1.59% | ✅ |

![2026-12-14](charts/2026-12-11_scored.png)

</details>

<details>
<summary>✅ <b>2026-12-11</b>: actual +0.37% · range -2.45% to +3.45% · VaR99 3.70% · live</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-12-10 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -4.45% to +4.73% | +0.25% | ✅ |
| QQQ | -4.24% to +12.05% | +1.26% | ✅ |
| IWM | -4.29% to +9.47% | -0.33% | ✅ |
| EFA | -3.22% to +3.48% | -0.06% | ✅ |
| EEM | -4.48% to +7.24% | +0.53% | ✅ |
| TLT | -2.64% to +2.39% | +0.28% | ✅ |
| HYG | -0.41% to +0.40% | +0.22% | ✅ |
| GLD | -7.10% to +1.58% | +0.78% | ✅ |

![2026-12-11](charts/2026-12-10_scored.png)

</details>

<details>
<summary>✅ <b>2026-12-10</b>: actual -2.49% · range -2.77% to +2.86% · VaR99 3.62% · live</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-12-09 close. 6/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.91% to +3.46% | -2.93% | ✅ |
| QQQ | -5.81% to +11.59% | -3.23% | ✅ |
| IWM | -3.60% to +6.26% | -3.05% | ✅ |
| EFA | -2.88% to +1.41% | -3.24% | ❌ |
| EEM | -5.12% to +6.57% | -3.39% | ✅ |
| TLT | -2.15% to +1.93% | +0.59% | ✅ |
| HYG | -0.47% to +0.21% | -0.51% | ❌ |
| GLD | -4.75% to +1.28% | -4.13% | ✅ |

![2026-12-10](charts/2026-12-09_scored.png)

</details>

<details>
<summary>✅ <b>2026-12-09</b>: actual +0.75% · range -2.99% to +3.06% · VaR99 3.81% · live</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-12-08 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -4.51% to +3.63% | +0.05% | ✅ |
| QQQ | -6.48% to +11.75% | +0.61% | ✅ |
| IWM | -3.93% to +6.49% | +0.72% | ✅ |
| EFA | -3.15% to +1.61% | +0.25% | ✅ |
| EEM | -5.68% to +7.87% | +0.99% | ✅ |
| TLT | -2.01% to +2.04% | +0.86% | ✅ |
| HYG | -0.58% to +0.23% | +0.17% | ✅ |
| GLD | -4.83% to +1.32% | +2.35% | ❌ |

![2026-12-09](charts/2026-12-08_scored.png)

</details>

<details>
<summary>✅ <b>2026-12-08</b>: actual +0.11% · range -3.06% to +3.24% · VaR99 3.89% · live</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-12-07 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -4.66% to +3.82% | +0.45% | ✅ |
| QQQ | -6.65% to +12.39% | +0.86% | ✅ |
| IWM | -3.96% to +6.81% | -0.35% | ✅ |
| EFA | -3.23% to +1.64% | +0.03% | ✅ |
| EEM | -5.58% to +7.96% | +0.67% | ✅ |
| TLT | -2.00% to +2.04% | -0.31% | ✅ |
| HYG | -0.58% to +0.26% | +0.07% | ✅ |
| GLD | -4.95% to +1.29% | -0.51% | ✅ |

![2026-12-08](charts/2026-12-07_scored.png)

</details>

<details>
<summary>✅ <b>2026-12-07</b>: actual -0.78% · range -3.44% to +3.15% · VaR99 4.38% · live</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-12-04 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -5.01% to +4.06% | -0.95% | ✅ |
| QQQ | -7.23% to +13.07% | -1.57% | ✅ |
| IWM | -4.31% to +6.05% | -1.58% | ✅ |
| EFA | -3.74% to +1.16% | -0.04% | ✅ |
| EEM | -5.98% to +7.72% | -1.86% | ✅ |
| TLT | -1.95% to +1.91% | +0.15% | ✅ |
| HYG | -0.63% to +0.19% | -0.25% | ✅ |
| GLD | -4.74% to +1.21% | -0.15% | ✅ |

![2026-12-07](charts/2026-12-04_scored.png)

</details>

<details>
<summary>✅ <b>2026-12-04</b>: actual -0.65% · range -3.36% to +2.91% · VaR99 4.23% · live</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-12-03 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -4.47% to +4.57% | -1.50% | ✅ |
| QQQ | -6.35% to +14.24% | -2.64% | ✅ |
| IWM | -4.61% to +5.93% | -0.33% | ✅ |
| EFA | -3.91% to +0.72% | -0.44% | ✅ |
| EEM | -5.62% to +6.45% | -2.35% | ✅ |
| TLT | -2.41% to +1.95% | +0.80% | ✅ |
| HYG | -0.64% to +0.22% | +0.03% | ✅ |
| GLD | -4.78% to +0.77% | +1.19% | ❌ |

![2026-12-04](charts/2026-12-03_scored.png)

</details>

<details>
<summary>✅ <b>2026-12-03</b>: actual +0.53% · range -3.50% to +3.13% · VaR99 4.46% · live</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-12-02 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -4.96% to +4.65% | +0.04% | ✅ |
| QQQ | -6.82% to +14.51% | +0.89% | ✅ |
| IWM | -4.69% to +6.31% | -0.09% | ✅ |
| EFA | -4.09% to +0.84% | +0.15% | ✅ |
| EEM | -5.89% to +6.71% | +0.98% | ✅ |
| TLT | -2.29% to +2.03% | +0.09% | ✅ |
| HYG | -0.65% to +0.24% | +0.00% | ✅ |
| GLD | -4.54% to +0.92% | +2.21% | ❌ |

![2026-12-03](charts/2026-12-02_scored.png)

</details>

<details>
<summary>✅ <b>2026-12-01</b>: actual +0.26% · range -2.60% to +3.78% · VaR99 3.46% · live</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-11-30 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.56% to +5.63% | +0.84% | ✅ |
| QQQ | -4.63% to +19.78% | +1.80% | ✅ |
| IWM | -3.48% to +7.49% | +0.70% | ✅ |
| EFA | -2.75% to +1.47% | +0.57% | ✅ |
| EEM | -4.62% to +6.04% | +1.10% | ✅ |
| TLT | -2.82% to +2.08% | -2.00% | ✅ |
| HYG | -0.50% to +0.31% | -0.50% | ✅ |
| GLD | -4.55% to +0.73% | -0.46% | ✅ |

![2026-12-01](charts/2026-11-30_scored.png)

</details>

<details>
<summary>✅ <b>2026-11-30</b>: actual +0.51% · range -2.57% to +4.63% · VaR99 3.50% · live</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-11-27 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -4.22% to +5.94% | +0.63% | ✅ |
| QQQ | -5.29% to +19.28% | +1.10% | ✅ |
| IWM | -3.18% to +10.04% | -0.07% | ✅ |
| EFA | -2.67% to +2.50% | -0.09% | ✅ |
| EEM | -4.73% to +6.59% | +2.86% | ✅ |
| TLT | -2.97% to +2.24% | +0.30% | ✅ |
| HYG | -0.25% to +0.35% | +0.01% | ✅ |
| GLD | -5.21% to +1.20% | -0.67% | ✅ |

![2026-11-30](charts/2026-11-27_scored.png)

</details>

<details>
<summary>✅ <b>2026-11-27</b>: actual +1.45% · range -2.40% to +4.78% · VaR99 3.73% · live</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-11-25 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -4.59% to +6.05% | +1.62% | ✅ |
| QQQ | -4.49% to +18.11% | +2.69% | ✅ |
| IWM | -3.62% to +11.25% | +1.83% | ✅ |
| EFA | -2.64% to +3.51% | +1.35% | ✅ |
| EEM | -4.31% to +7.81% | +3.01% | ✅ |
| TLT | -2.82% to +2.22% | -1.18% | ✅ |
| HYG | -0.24% to +0.37% | +0.12% | ✅ |
| GLD | -6.15% to +1.28% | +2.12% | ❌ |

![2026-11-27](charts/2026-11-25_scored.png)

</details>

<details>
<summary>✅ <b>2026-11-24</b>: actual -0.80% · range -2.74% to +5.57% · VaR99 4.53% · live</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-11-23 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -5.49% to +7.27% | -0.49% | ✅ |
| QQQ | -4.96% to +20.58% | -1.99% | ✅ |
| IWM | -4.44% to +12.79% | +0.53% | ✅ |
| EFA | -3.02% to +4.11% | +0.12% | ✅ |
| EEM | -4.85% to +8.77% | -1.97% | ✅ |
| TLT | -2.91% to +2.22% | -0.24% | ✅ |
| HYG | -0.28% to +0.42% | -0.12% | ✅ |
| GLD | -6.28% to +1.44% | -2.27% | ✅ |

![2026-11-24](charts/2026-11-23_scored.png)

</details>

<details>
<summary>✅ <b>2026-11-23</b>: actual +3.64% · range -3.48% to +4.29% · VaR99 5.44% · live</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-11-20 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -7.42% to +7.20% | +4.71% | ✅ |
| QQQ | -4.48% to +13.73% | +7.00% | ✅ |
| IWM | -8.52% to +12.69% | +3.56% | ✅ |
| EFA | -4.88% to +5.44% | +2.73% | ✅ |
| EEM | -6.32% to +9.31% | +7.41% | ✅ |
| TLT | -3.23% to +4.09% | +0.29% | ✅ |
| HYG | -0.54% to +0.39% | +0.25% | ✅ |
| GLD | -11.14% to +1.83% | +3.14% | ❌ |

![2026-11-23](charts/2026-11-20_scored.png)

</details>

<details>
<summary>✅ <b>2026-11-20</b>: actual -2.82% · range -2.98% to +3.33% · VaR99 4.28% · live</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-11-19 close. 6/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -5.29% to +4.72% | -3.64% | ✅ |
| QQQ | -5.11% to +10.67% | -5.67% | ❌ |
| IWM | -5.73% to +9.90% | -2.88% | ✅ |
| EFA | -3.93% to +3.34% | -2.67% | ✅ |
| EEM | -5.08% to +7.94% | -5.13% | ❌ |
| TLT | -2.44% to +2.56% | +1.37% | ✅ |
| HYG | -0.73% to +0.29% | -0.26% | ✅ |
| GLD | -7.56% to +1.70% | -3.67% | ✅ |

![2026-11-20](charts/2026-11-19_scored.png)

</details>

<details>
<summary>✅ <b>2026-11-19</b>: actual -1.44% · range -3.05% to +3.23% · VaR99 4.03% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-11-18 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -5.09% to +4.39% | -1.96% | ✅ |
| QQQ | -5.57% to +10.66% | -2.19% | ✅ |
| IWM | -5.46% to +9.21% | -2.18% | ✅ |
| EFA | -4.08% to +3.12% | -1.48% | ✅ |
| EEM | -5.13% to +7.99% | -1.95% | ✅ |
| TLT | -2.46% to +2.42% | +0.16% | ✅ |
| HYG | -0.82% to +0.27% | -0.16% | ✅ |
| GLD | -7.20% to +2.02% | -1.76% | ✅ |

![2026-11-19](charts/2026-11-18_scored.png)

</details>

<details>
<summary>✅ <b>2026-11-18</b>: actual -0.45% · range -2.87% to +3.50% · VaR99 3.82% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-11-17 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -4.92% to +4.45% | -0.31% | ✅ |
| QQQ | -5.31% to +11.91% | +0.39% | ✅ |
| IWM | -5.18% to +9.41% | +0.40% | ✅ |
| EFA | -3.62% to +2.96% | -1.08% | ✅ |
| EEM | -4.99% to +7.01% | -0.67% | ✅ |
| TLT | -2.47% to +2.27% | +0.84% | ✅ |
| HYG | -0.65% to +0.39% | +0.03% | ✅ |
| GLD | -5.48% to +1.45% | -3.20% | ✅ |

![2026-11-18](charts/2026-11-17_scored.png)

</details>

<details>
<summary>✅ <b>2026-11-17</b>: actual -0.69% · range -2.93% to +3.61% · VaR99 4.00% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-11-16 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -5.09% to +4.70% | -1.01% | ✅ |
| QQQ | -5.38% to +12.51% | -0.73% | ✅ |
| IWM | -5.31% to +9.61% | -1.43% | ✅ |
| EFA | -3.70% to +3.02% | -1.26% | ✅ |
| EEM | -5.15% to +7.12% | -1.05% | ✅ |
| TLT | -2.61% to +2.32% | +0.21% | ✅ |
| HYG | -0.69% to +0.41% | -0.13% | ✅ |
| GLD | -5.68% to +1.61% | -0.13% | ✅ |

![2026-11-17](charts/2026-11-16_scored.png)

</details>

<details>
<summary>✅ <b>2026-11-16</b>: actual -1.50% · range -2.50% to +3.32% · VaR99 3.30% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-11-13 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.85% to +4.30% | -1.91% | ✅ |
| QQQ | -5.14% to +13.66% | -2.67% | ✅ |
| IWM | -3.75% to +8.37% | -1.66% | ✅ |
| EFA | -2.96% to +2.03% | -1.47% | ✅ |
| EEM | -4.08% to +4.93% | -3.33% | ✅ |
| TLT | -2.77% to +2.10% | +0.00% | ✅ |
| HYG | -0.51% to +0.40% | -0.27% | ✅ |
| GLD | -4.54% to +1.15% | -0.71% | ✅ |

![2026-11-16](charts/2026-11-13_scored.png)

</details>

<details>
<summary>✅ <b>2026-11-13</b>: actual -0.30% · range -2.71% to +3.43% · VaR99 3.50% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-11-12 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -4.10% to +4.58% | -0.36% | ✅ |
| QQQ | -5.33% to +14.41% | -1.20% | ✅ |
| IWM | -3.95% to +8.42% | -0.32% | ✅ |
| EFA | -3.26% to +1.82% | +0.15% | ✅ |
| EEM | -4.18% to +4.77% | -0.36% | ✅ |
| TLT | -2.80% to +2.08% | -0.43% | ✅ |
| HYG | -0.55% to +0.42% | -0.05% | ✅ |
| GLD | -4.59% to +1.10% | +0.16% | ✅ |

![2026-11-13](charts/2026-11-12_scored.png)

</details>

<details>
<summary>✅ <b>2026-11-12</b>: actual -1.15% · range -2.47% to +3.95% · VaR99 3.54% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-11-11 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -4.16% to +5.07% | -0.35% | ✅ |
| QQQ | -4.86% to +15.23% | -0.32% | ✅ |
| IWM | -3.82% to +9.75% | -1.64% | ✅ |
| EFA | -2.99% to +2.91% | -0.62% | ✅ |
| EEM | -3.90% to +5.44% | -1.45% | ✅ |
| TLT | -2.90% to +1.99% | -1.48% | ✅ |
| HYG | -0.38% to +0.48% | -0.48% | ❌ |
| GLD | -4.53% to +1.34% | -2.82% | ✅ |

![2026-11-12](charts/2026-11-11_scored.png)

</details>

<details>
<summary>✅ <b>2026-11-11</b>: actual +0.80% · range -2.50% to +4.00% · VaR99 3.59% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-11-10 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -4.21% to +5.18% | +1.32% | ✅ |
| QQQ | -4.92% to +15.74% | +2.31% | ✅ |
| IWM | -3.84% to +9.96% | +0.89% | ✅ |
| EFA | -3.04% to +2.84% | +0.29% | ✅ |
| EEM | -3.92% to +5.09% | +2.43% | ✅ |
| TLT | -2.95% to +2.04% | +0.05% | ✅ |
| HYG | -0.37% to +0.48% | +0.22% | ✅ |
| GLD | -4.68% to +1.14% | -1.13% | ✅ |

![2026-11-11](charts/2026-11-10_scored.png)

</details>

<details>
<summary>✅ <b>2026-11-10</b>: actual -0.93% · range -2.57% to +4.17% · VaR99 3.69% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-11-09 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -4.30% to +5.51% | -0.37% | ✅ |
| QQQ | -5.04% to +16.87% | -0.68% | ✅ |
| IWM | -3.91% to +9.85% | -0.68% | ✅ |
| EFA | -3.18% to +2.63% | -0.57% | ✅ |
| EEM | -4.07% to +4.96% | -0.75% | ✅ |
| TLT | -2.79% to +1.94% | -1.32% | ✅ |
| HYG | -0.33% to +0.44% | -0.43% | ❌ |
| GLD | -4.10% to +1.10% | -2.68% | ✅ |

![2026-11-10](charts/2026-11-09_scored.png)

</details>

<details>
<summary>✅ <b>2026-11-09</b>: actual +2.16% · range -2.35% to +3.84% · VaR99 3.49% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-11-06 close. 6/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -4.29% to +5.09% | +2.37% | ✅ |
| QQQ | -4.75% to +14.44% | +3.54% | ✅ |
| IWM | -3.57% to +9.28% | +3.23% | ✅ |
| EFA | -2.61% to +2.92% | +3.01% | ❌ |
| EEM | -3.90% to +5.82% | +2.87% | ✅ |
| TLT | -2.60% to +1.93% | +0.05% | ✅ |
| HYG | -0.41% to +0.48% | +0.36% | ✅ |
| GLD | -4.66% to +1.16% | +1.88% | ❌ |

![2026-11-09](charts/2026-11-06_scored.png)

</details>

<details>
<summary>✅ <b>2026-11-06</b>: actual +0.41% · range -2.66% to +4.12% · VaR99 4.07% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-11-05 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -5.45% to +5.97% | +0.31% | ✅ |
| QQQ | -4.47% to +14.54% | +1.40% | ✅ |
| IWM | -5.51% to +10.68% | +0.99% | ✅ |
| EFA | -3.15% to +3.84% | -0.79% | ✅ |
| EEM | -4.42% to +6.44% | +2.21% | ✅ |
| TLT | -2.86% to +2.48% | -0.01% | ✅ |
| HYG | -0.46% to +0.55% | -0.06% | ✅ |
| GLD | -6.00% to +1.57% | -0.79% | ✅ |

![2026-11-06](charts/2026-11-05_scored.png)

</details>

<details>
<summary>❌ <b>2026-11-05</b>: actual -2.93% · range -2.02% to +2.05% · VaR99 2.69% · backfill</summary>

**Wrong: loss exceeded the 99% VaR.** Forecast made after the 2026-11-04 close. 3/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.98% to +3.12% | -4.41% | ❌ |
| QQQ | -3.92% to +9.30% | -6.49% | ❌ |
| IWM | -2.77% to +5.28% | -4.59% | ❌ |
| EFA | -2.69% to +1.93% | -2.86% | ❌ |
| EEM | -3.03% to +3.48% | -5.79% | ❌ |
| TLT | -2.80% to +1.91% | +0.21% | ✅ |
| HYG | -0.66% to +0.43% | -0.31% | ✅ |
| GLD | -4.64% to +1.34% | +0.81% | ✅ |

![2026-11-05](charts/2026-11-04_scored.png)

</details>

<details>
<summary>✅ <b>2026-11-04</b>: actual +1.59% · range -1.86% to +1.99% · VaR99 2.37% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-11-03 close. 5/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.69% to +2.69% | +1.65% | ✅ |
| QQQ | -4.34% to +8.85% | +0.97% | ✅ |
| IWM | -2.87% to +4.98% | +1.51% | ✅ |
| EFA | -1.85% to +1.57% | +2.56% | ❌ |
| EEM | -3.26% to +4.35% | +0.85% | ✅ |
| TLT | -2.53% to +1.91% | +0.80% | ✅ |
| HYG | -0.59% to +0.29% | +0.70% | ❌ |
| GLD | -4.44% to +1.33% | +3.68% | ❌ |

![2026-11-04](charts/2026-11-03_scored.png)

</details>

<details>
<summary>✅ <b>2026-11-03</b>: actual -0.10% · range -1.98% to +2.11% · VaR99 2.51% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-11-02 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.76% to +2.79% | +0.30% | ✅ |
| QQQ | -4.58% to +9.68% | +0.62% | ✅ |
| IWM | -2.81% to +5.00% | +0.23% | ✅ |
| EFA | -1.79% to +1.42% | -0.60% | ✅ |
| EEM | -3.42% to +4.18% | -0.02% | ✅ |
| TLT | -2.53% to +1.89% | -0.76% | ✅ |
| HYG | -0.58% to +0.31% | +0.12% | ✅ |
| GLD | -4.27% to +1.26% | -0.66% | ✅ |

![2026-11-03](charts/2026-11-02_scored.png)

</details>

<details>
<summary>✅ <b>2026-11-02</b>: actual +0.04% · range -2.09% to +2.23% · VaR99 2.63% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-10-30 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.88% to +2.97% | -0.48% | ✅ |
| QQQ | -4.63% to +10.28% | -1.36% | ✅ |
| IWM | -2.95% to +5.26% | -0.07% | ✅ |
| EFA | -1.88% to +1.36% | +0.32% | ✅ |
| EEM | -3.59% to +4.23% | +0.11% | ✅ |
| TLT | -2.66% to +1.93% | +0.29% | ✅ |
| HYG | -0.59% to +0.32% | -0.18% | ✅ |
| GLD | -4.17% to +1.03% | +1.65% | ❌ |

![2026-11-02](charts/2026-10-30_scored.png)

</details>

<details>
<summary>✅ <b>2026-10-30</b>: actual -1.72% · range -2.13% to +1.58% · VaR99 2.58% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-10-29 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.37% to +2.39% | -1.77% | ✅ |
| QQQ | -4.02% to +8.28% | -3.47% | ✅ |
| IWM | -3.56% to +3.95% | -1.65% | ✅ |
| EFA | -2.24% to +0.53% | -0.94% | ✅ |
| EEM | -3.51% to +4.02% | -2.68% | ✅ |
| TLT | -2.74% to +1.60% | +0.43% | ✅ |
| HYG | -0.91% to +0.15% | -0.19% | ✅ |
| GLD | -3.61% to +0.93% | -3.47% | ✅ |

![2026-10-30](charts/2026-10-29_scored.png)

</details>

<details>
<summary>✅ <b>2026-10-29</b>: actual -0.27% · range -1.90% to +1.66% · VaR99 2.35% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-10-28 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.30% to +2.39% | -0.38% | ✅ |
| QQQ | -3.74% to +7.97% | -1.42% | ✅ |
| IWM | -3.03% to +4.28% | +0.97% | ✅ |
| EFA | -1.91% to +0.95% | +0.65% | ✅ |
| EEM | -3.34% to +3.65% | -1.26% | ✅ |
| TLT | -2.76% to +1.79% | +0.62% | ✅ |
| HYG | -0.76% to +0.28% | -0.01% | ✅ |
| GLD | -3.40% to +1.01% | -1.32% | ✅ |

![2026-10-29](charts/2026-10-28_scored.png)

</details>

<details>
<summary>✅ <b>2026-10-28</b>: actual +0.32% · range -2.07% to +1.77% · VaR99 2.48% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-10-27 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.53% to +2.60% | +0.34% | ✅ |
| QQQ | -4.10% to +8.61% | +0.60% | ✅ |
| IWM | -3.28% to +4.54% | +0.40% | ✅ |
| EFA | -2.09% to +0.92% | +0.09% | ✅ |
| EEM | -3.38% to +3.56% | +1.60% | ✅ |
| TLT | -2.81% to +1.73% | -0.78% | ✅ |
| HYG | -0.87% to +0.26% | -0.01% | ✅ |
| GLD | -3.46% to +1.03% | +0.33% | ✅ |

![2026-10-28](charts/2026-10-27_scored.png)

</details>

<details>
<summary>✅ <b>2026-10-27</b>: actual +0.81% · range -2.08% to +1.83% · VaR99 2.54% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-10-26 close. 6/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.61% to +2.65% | +0.56% | ✅ |
| QQQ | -4.24% to +8.56% | +1.27% | ✅ |
| IWM | -3.28% to +4.54% | +1.15% | ✅ |
| EFA | -2.10% to +1.06% | +0.66% | ✅ |
| EEM | -3.49% to +3.91% | +1.13% | ✅ |
| TLT | -2.77% to +1.71% | -0.06% | ✅ |
| HYG | -0.76% to +0.15% | +0.52% | ❌ |
| GLD | -3.60% to +1.03% | +1.21% | ❌ |

![2026-10-27](charts/2026-10-26_scored.png)

</details>

<details>
<summary>✅ <b>2026-10-26</b>: actual +0.40% · range -2.15% to +1.91% · VaR99 2.67% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-10-23 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.61% to +2.59% | +0.71% | ✅ |
| QQQ | -4.39% to +8.51% | +1.11% | ✅ |
| IWM | -3.41% to +4.73% | +0.45% | ✅ |
| EFA | -2.20% to +1.19% | +0.27% | ✅ |
| EEM | -3.74% to +4.35% | -0.31% | ✅ |
| TLT | -2.66% to +1.82% | +0.42% | ✅ |
| HYG | -0.76% to +0.16% | +0.19% | ❌ |
| GLD | -3.77% to +1.07% | +0.33% | ✅ |

![2026-10-26](charts/2026-10-23_scored.png)

</details>

<details>
<summary>✅ <b>2026-10-23</b>: actual -0.26% · range -2.22% to +2.06% · VaR99 2.75% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-10-22 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.81% to +2.73% | -0.52% | ✅ |
| QQQ | -4.72% to +9.04% | -0.01% | ✅ |
| IWM | -3.58% to +5.27% | -0.33% | ✅ |
| EFA | -2.27% to +1.42% | -0.50% | ✅ |
| EEM | -3.95% to +4.36% | +0.47% | ✅ |
| TLT | -2.84% to +2.02% | -0.49% | ✅ |
| HYG | -0.78% to +0.21% | -0.06% | ✅ |
| GLD | -3.96% to +1.20% | -0.65% | ✅ |

![2026-10-23](charts/2026-10-22_scored.png)

</details>

<details>
<summary>✅ <b>2026-10-22</b>: actual -1.04% · range -2.20% to +1.66% · VaR99 2.67% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-10-21 close. 6/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.49% to +2.58% | -1.18% | ✅ |
| QQQ | -3.96% to +8.05% | -2.86% | ✅ |
| IWM | -4.03% to +5.03% | +0.07% | ✅ |
| EFA | -2.45% to +0.64% | -0.87% | ✅ |
| EEM | -3.35% to +3.12% | -2.91% | ✅ |
| TLT | -2.76% to +1.56% | +1.87% | ❌ |
| HYG | -0.93% to +0.14% | +0.16% | ❌ |
| GLD | -3.41% to +0.84% | -2.63% | ✅ |

![2026-10-22](charts/2026-10-21_scored.png)

</details>

<details>
<summary>✅ <b>2026-10-21</b>: actual +0.41% · range -2.13% to +1.86% · VaR99 2.65% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-10-20 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.54% to +2.50% | +0.53% | ✅ |
| QQQ | -3.95% to +7.66% | +1.05% | ✅ |
| IWM | -3.98% to +5.91% | +0.25% | ✅ |
| EFA | -2.38% to +1.30% | +0.36% | ✅ |
| EEM | -3.40% to +3.50% | +0.39% | ✅ |
| TLT | -2.73% to +1.74% | +0.14% | ✅ |
| HYG | -0.84% to +0.21% | +0.20% | ✅ |
| GLD | -3.65% to +1.15% | +0.34% | ✅ |

![2026-10-21](charts/2026-10-20_scored.png)

</details>

<details>
<summary>✅ <b>2026-10-20</b>: actual +0.38% · range -2.22% to +1.95% · VaR99 2.68% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-10-19 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.76% to +2.68% | +0.34% | ✅ |
| QQQ | -4.30% to +8.06% | -0.10% | ✅ |
| IWM | -3.88% to +5.70% | +1.66% | ✅ |
| EFA | -2.40% to +1.40% | +0.80% | ✅ |
| EEM | -3.74% to +3.94% | +0.02% | ✅ |
| TLT | -2.69% to +1.79% | +0.84% | ✅ |
| HYG | -0.92% to +0.20% | +0.00% | ✅ |
| GLD | -3.93% to +1.26% | -0.54% | ✅ |

![2026-10-20](charts/2026-10-19_scored.png)

</details>

<details>
<summary>✅ <b>2026-10-19</b>: actual +0.08% · range -2.26% to +2.03% · VaR99 2.77% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-10-16 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.87% to +2.78% | +0.42% | ✅ |
| QQQ | -4.30% to +8.01% | +1.21% | ✅ |
| IWM | -4.09% to +6.14% | +0.31% | ✅ |
| EFA | -2.50% to +1.49% | -0.66% | ✅ |
| EEM | -3.84% to +4.26% | +0.73% | ✅ |
| TLT | -2.67% to +1.85% | -0.74% | ✅ |
| HYG | -0.98% to +0.20% | -0.04% | ✅ |
| GLD | -4.12% to +1.32% | -0.61% | ✅ |

![2026-10-19](charts/2026-10-16_scored.png)

</details>

<details>
<summary>✅ <b>2026-10-16</b>: actual -0.95% · range -2.14% to +1.56% · VaR99 2.59% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-10-15 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.44% to +2.38% | -1.11% | ✅ |
| QQQ | -3.42% to +6.60% | -2.50% | ✅ |
| IWM | -3.75% to +5.09% | -1.69% | ✅ |
| EFA | -2.63% to +1.05% | -0.12% | ✅ |
| EEM | -3.69% to +3.44% | -1.74% | ✅ |
| TLT | -2.71% to +1.78% | +0.10% | ✅ |
| HYG | -0.94% to +0.19% | -0.35% | ✅ |
| GLD | -3.80% to +1.10% | -0.18% | ✅ |

![2026-10-16](charts/2026-10-15_scored.png)

</details>

<details>
<summary>✅ <b>2026-10-15</b>: actual +0.67% · range -2.21% to +1.72% · VaR99 2.71% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-10-14 close. 6/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.69% to +2.52% | +0.28% | ✅ |
| QQQ | -3.81% to +6.77% | -0.13% | ✅ |
| IWM | -3.76% to +5.09% | +1.37% | ✅ |
| EFA | -2.65% to +1.27% | +0.90% | ✅ |
| EEM | -3.87% to +4.10% | -0.67% | ✅ |
| TLT | -2.43% to +1.60% | +1.37% | ✅ |
| HYG | -0.94% to +0.12% | +0.42% | ❌ |
| GLD | -3.93% to +1.29% | +1.79% | ❌ |

![2026-10-15](charts/2026-10-14_scored.png)

</details>

<details>
<summary>✅ <b>2026-10-14</b>: actual -1.11% · range -2.02% to +1.34% · VaR99 2.46% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-10-13 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.34% to +2.20% | -1.08% | ✅ |
| QQQ | -3.19% to +5.67% | -1.97% | ✅ |
| IWM | -3.24% to +4.00% | -1.93% | ✅ |
| EFA | -2.78% to +1.06% | -0.70% | ✅ |
| EEM | -3.64% to +3.68% | -2.05% | ✅ |
| TLT | -2.46% to +1.52% | +0.66% | ✅ |
| HYG | -0.94% to +0.04% | -0.36% | ✅ |
| GLD | -3.81% to +1.40% | -1.49% | ✅ |

![2026-10-14](charts/2026-10-13_scored.png)

</details>

<details>
<summary>✅ <b>2026-10-13</b>: actual -0.12% · range -2.12% to +1.36% · VaR99 2.51% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-10-12 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.40% to +2.31% | -0.01% | ✅ |
| QQQ | -3.32% to +5.92% | -0.33% | ✅ |
| IWM | -3.31% to +4.03% | -0.43% | ✅ |
| EFA | -2.84% to +1.01% | +0.41% | ✅ |
| EEM | -3.85% to +3.67% | -0.62% | ✅ |
| TLT | -2.49% to +1.51% | +0.41% | ✅ |
| HYG | -0.90% to +0.07% | -0.26% | ✅ |
| GLD | -3.80% to +1.33% | -0.13% | ✅ |

![2026-10-13](charts/2026-10-12_scored.png)

</details>

<details>
<summary>✅ <b>2026-10-12</b>: actual -0.36% · range -2.14% to +1.31% · VaR99 2.53% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-10-09 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.42% to +2.38% | -0.06% | ✅ |
| QQQ | -3.26% to +6.09% | -0.70% | ✅ |
| IWM | -3.28% to +3.94% | -0.37% | ✅ |
| EFA | -2.93% to +0.77% | -0.34% | ✅ |
| EEM | -3.68% to +3.40% | -0.97% | ✅ |
| TLT | -2.59% to +1.53% | +0.09% | ✅ |
| HYG | -0.88% to +0.10% | +0.08% | ✅ |
| GLD | -3.78% to +1.14% | -0.63% | ✅ |

![2026-10-12](charts/2026-10-09_scored.png)

</details>

<details>
<summary>✅ <b>2026-10-09</b>: actual +0.64% · range -2.17% to +1.39% · VaR99 2.66% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-10-08 close. 6/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.40% to +2.34% | +0.60% | ✅ |
| QQQ | -3.42% to +6.23% | +0.49% | ✅ |
| IWM | -3.31% to +4.00% | +0.49% | ✅ |
| EFA | -2.96% to +0.84% | +0.68% | ✅ |
| EEM | -3.83% to +3.76% | +1.06% | ✅ |
| TLT | -2.55% to +1.56% | +0.14% | ✅ |
| HYG | -0.94% to +0.10% | +0.12% | ❌ |
| GLD | -3.76% to +1.14% | +1.57% | ❌ |

![2026-10-09](charts/2026-10-08_scored.png)

</details>

<details>
<summary>✅ <b>2026-10-08</b>: actual -0.31% · range -2.23% to +1.26% · VaR99 2.68% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-10-07 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.47% to +2.38% | -0.42% | ✅ |
| QQQ | -3.21% to +5.85% | -1.34% | ✅ |
| IWM | -3.60% to +4.05% | -0.05% | ✅ |
| EFA | -3.16% to +0.63% | -0.39% | ✅ |
| EEM | -3.64% to +3.31% | -1.89% | ✅ |
| TLT | -2.52% to +1.50% | +0.93% | ✅ |
| HYG | -1.00% to +0.09% | -0.05% | ✅ |
| GLD | -3.75% to +1.02% | +0.73% | ✅ |

![2026-10-08](charts/2026-10-07_scored.png)

</details>

<details>
<summary>✅ <b>2026-10-07</b>: actual -0.77% · range -2.33% to +1.15% · VaR99 2.69% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-10-06 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.65% to +2.59% | -0.24% | ✅ |
| QQQ | -3.41% to +6.32% | -0.25% | ✅ |
| IWM | -3.66% to +3.62% | -1.29% | ✅ |
| EFA | -3.24% to +0.28% | -1.07% | ✅ |
| EEM | -3.70% to +3.54% | -1.32% | ✅ |
| TLT | -2.69% to +1.33% | -0.17% | ✅ |
| HYG | -1.19% to +0.01% | -0.12% | ✅ |
| GLD | -4.03% to +1.16% | -1.67% | ✅ |

![2026-10-07](charts/2026-10-06_scored.png)

</details>

<details>
<summary>✅ <b>2026-10-06</b>: actual +0.14% · range -2.41% to +1.24% · VaR99 2.85% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-10-05 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.71% to +2.71% | +0.55% | ✅ |
| QQQ | -3.63% to +6.64% | +0.46% | ✅ |
| IWM | -3.70% to +3.72% | -0.72% | ✅ |
| EFA | -3.45% to +0.26% | +0.18% | ✅ |
| EEM | -3.84% to +3.67% | -0.67% | ✅ |
| TLT | -2.74% to +1.43% | +0.22% | ✅ |
| HYG | -1.14% to -0.02% | +0.38% | ❌ |
| GLD | -4.12% to +1.15% | +0.72% | ✅ |

![2026-10-06](charts/2026-10-05_scored.png)

</details>

<details>
<summary>✅ <b>2026-10-05</b>: actual +0.41% · range -2.21% to +1.45% · VaR99 2.68% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-10-02 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.64% to +2.62% | +0.67% | ✅ |
| QQQ | -3.54% to +6.42% | +0.88% | ✅ |
| IWM | -3.31% to +4.34% | +0.66% | ✅ |
| EFA | -3.29% to +1.28% | +0.07% | ✅ |
| EEM | -3.76% to +3.37% | +1.57% | ✅ |
| TLT | -2.80% to +1.70% | -0.48% | ✅ |
| HYG | -0.99% to +0.09% | +0.09% | ✅ |
| GLD | -4.21% to +1.48% | -0.16% | ✅ |

![2026-10-05](charts/2026-10-02_scored.png)

</details>

<details>
<summary>✅ <b>2026-10-02</b>: actual +0.51% · range -2.28% to +1.40% · VaR99 2.75% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-10-01 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.65% to +2.54% | +0.74% | ✅ |
| QQQ | -3.64% to +6.34% | +1.02% | ✅ |
| IWM | -3.36% to +4.31% | +0.90% | ✅ |
| EFA | -3.25% to +1.22% | +1.11% | ✅ |
| EEM | -3.87% to +3.44% | +1.29% | ✅ |
| TLT | -2.81% to +1.75% | -0.30% | ✅ |
| HYG | -1.10% to +0.08% | +0.01% | ✅ |
| GLD | -4.36% to +1.52% | -0.68% | ✅ |

![2026-10-02](charts/2026-10-01_scored.png)

</details>

<details>
<summary>✅ <b>2026-10-01</b>: actual +0.09% · range -2.36% to +1.48% · VaR99 2.89% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-09-30 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.93% to +2.68% | +0.18% | ✅ |
| QQQ | -3.82% to +6.61% | +0.31% | ✅ |
| IWM | -3.58% to +4.53% | +0.41% | ✅ |
| EFA | -3.25% to +1.29% | -1.03% | ✅ |
| EEM | -4.08% to +3.75% | +0.03% | ✅ |
| TLT | -2.88% to +1.85% | +0.31% | ✅ |
| HYG | -1.17% to +0.08% | +0.04% | ✅ |
| GLD | -4.60% to +1.58% | +0.50% | ✅ |

![2026-10-01](charts/2026-09-30_scored.png)

</details>

<details>
<summary>✅ <b>2026-09-30</b>: actual -0.40% · range -2.33% to +1.66% · VaR99 2.91% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-09-29 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.04% to +2.94% | -0.21% | ✅ |
| QQQ | -3.78% to +7.11% | +0.25% | ✅ |
| IWM | -3.66% to +5.20% | -0.40% | ✅ |
| EFA | -3.21% to +1.72% | -0.62% | ✅ |
| EEM | -4.23% to +4.11% | -0.91% | ✅ |
| TLT | -3.21% to +2.08% | -0.58% | ✅ |
| HYG | -1.15% to +0.17% | -0.19% | ✅ |
| GLD | -5.11% to +1.85% | -0.54% | ✅ |

![2026-09-30](charts/2026-09-29_scored.png)

</details>

<details>
<summary>✅ <b>2026-09-29</b>: actual +0.01% · range -2.38% to +1.76% · VaR99 2.96% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-09-28 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.18% to +3.14% | -0.18% | ✅ |
| QQQ | -3.95% to +7.60% | +0.19% | ✅ |
| IWM | -3.62% to +5.34% | -0.36% | ✅ |
| EFA | -3.26% to +1.67% | -0.48% | ✅ |
| EEM | -4.44% to +4.13% | +0.30% | ✅ |
| TLT | -3.29% to +2.12% | -0.50% | ✅ |
| HYG | -1.14% to +0.18% | -0.23% | ✅ |
| GLD | -5.04% to +1.81% | +1.32% | ✅ |

![2026-09-29](charts/2026-09-28_scored.png)

</details>

<details>
<summary>✅ <b>2026-09-28</b>: actual -1.17% · range -2.20% to +1.64% · VaR99 2.67% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-09-25 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.74% to +2.89% | -0.74% | ✅ |
| QQQ | -3.62% to +7.70% | -1.07% | ✅ |
| IWM | -3.24% to +4.61% | -0.69% | ✅ |
| EFA | -3.04% to +1.07% | -0.49% | ✅ |
| EEM | -4.04% to +3.31% | -1.15% | ✅ |
| TLT | -3.17% to +1.89% | -0.88% | ✅ |
| HYG | -0.94% to +0.25% | -0.41% | ✅ |
| GLD | -3.67% to +1.17% | -3.94% | ❌ |

![2026-09-28](charts/2026-09-25_scored.png)

</details>

<details>
<summary>✅ <b>2026-09-25</b>: actual +0.44% · range -2.35% to +1.74% · VaR99 2.77% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-09-24 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.90% to +2.93% | +0.54% | ✅ |
| QQQ | -4.04% to +7.88% | +0.46% | ✅ |
| IWM | -3.39% to +4.91% | +0.11% | ✅ |
| EFA | -3.05% to +1.23% | +1.01% | ✅ |
| EEM | -4.12% to +3.53% | +1.09% | ✅ |
| TLT | -3.16% to +1.90% | -0.13% | ✅ |
| HYG | -1.03% to +0.26% | -0.04% | ✅ |
| GLD | -3.88% to +1.20% | +0.44% | ✅ |

![2026-09-25](charts/2026-09-24_scored.png)

</details>

<details>
<summary>✅ <b>2026-09-24</b>: actual -0.38% · range -2.26% to +1.76% · VaR99 2.72% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-09-23 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.74% to +3.05% | -0.08% | ✅ |
| QQQ | -3.70% to +8.80% | -0.01% | ✅ |
| IWM | -3.24% to +4.81% | -0.09% | ✅ |
| EFA | -2.99% to +0.83% | -0.29% | ✅ |
| EEM | -3.78% to +3.30% | -0.68% | ✅ |
| TLT | -3.18% to +1.84% | -1.29% | ✅ |
| HYG | -0.91% to +0.31% | -0.27% | ✅ |
| GLD | -3.76% to +0.96% | -0.30% | ✅ |

![2026-09-24](charts/2026-09-23_scored.png)

</details>

<details>
<summary>✅ <b>2026-09-23</b>: actual -1.39% · range -2.14% to +1.51% · VaR99 2.61% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-09-22 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.67% to +3.16% | -0.72% | ✅ |
| QQQ | -3.62% to +9.48% | -0.84% | ✅ |
| IWM | -2.97% to +3.43% | -1.84% | ✅ |
| EFA | -2.75% to +0.21% | -1.60% | ✅ |
| EEM | -3.46% to +3.25% | -2.01% | ✅ |
| TLT | -3.05% to +1.47% | -1.58% | ✅ |
| HYG | -0.75% to +0.17% | -0.72% | ✅ |
| GLD | -3.93% to +0.81% | -1.80% | ✅ |

![2026-09-23](charts/2026-09-22_scored.png)

</details>

<details>
<summary>✅ <b>2026-09-22</b>: actual +0.31% · range -2.19% to +1.64% · VaR99 2.68% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-09-21 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.89% to +3.25% | -0.02% | ✅ |
| QQQ | -3.81% to +9.37% | +0.81% | ✅ |
| IWM | -2.89% to +3.62% | +0.57% | ✅ |
| EFA | -2.79% to +0.43% | +0.35% | ✅ |
| EEM | -3.71% to +3.36% | +0.39% | ✅ |
| TLT | -2.94% to +1.55% | -0.06% | ✅ |
| HYG | -0.73% to +0.19% | -0.01% | ✅ |
| GLD | -3.84% to +0.85% | +0.42% | ✅ |

![2026-09-22](charts/2026-09-21_scored.png)

</details>

<details>
<summary>✅ <b>2026-09-21</b>: actual +1.11% · range -2.08% to +1.41% · VaR99 2.52% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-09-18 close. 6/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.56% to +2.60% | +1.55% | ✅ |
| QQQ | -3.21% to +6.27% | +2.88% | ✅ |
| IWM | -3.06% to +4.04% | +0.52% | ✅ |
| EFA | -2.69% to +1.08% | +1.11% | ❌ |
| EEM | -3.64% to +3.36% | +2.69% | ✅ |
| TLT | -2.64% to +1.60% | +0.68% | ✅ |
| HYG | -0.83% to +0.18% | +0.19% | ❌ |
| GLD | -3.94% to +1.27% | -0.70% | ✅ |

![2026-09-21](charts/2026-09-18_scored.png)

</details>

<details>
<summary>✅ <b>2026-09-18</b>: actual -0.09% · range -1.99% to +1.39% · VaR99 2.50% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-09-17 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.57% to +2.67% | +0.13% | ✅ |
| QQQ | -3.06% to +6.59% | +0.63% | ✅ |
| IWM | -2.91% to +3.99% | -0.47% | ✅ |
| EFA | -2.49% to +0.85% | -1.01% | ✅ |
| EEM | -3.57% to +3.32% | +0.18% | ✅ |
| TLT | -2.69% to +1.59% | -0.65% | ✅ |
| HYG | -0.73% to +0.22% | -0.24% | ✅ |
| GLD | -3.93% to +1.24% | +0.71% | ✅ |

![2026-09-18](charts/2026-09-17_scored.png)

</details>

<details>
<summary>✅ <b>2026-09-17</b>: actual +1.17% · range -1.97% to +1.41% · VaR99 2.42% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-09-16 close. 6/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.54% to +2.39% | +1.13% | ✅ |
| QQQ | -2.88% to +5.17% | +1.73% | ✅ |
| IWM | -3.26% to +4.56% | +0.53% | ✅ |
| EFA | -2.56% to +1.55% | +0.97% | ✅ |
| EEM | -3.81% to +4.05% | +1.81% | ✅ |
| TLT | -2.44% to +1.65% | +1.11% | ✅ |
| HYG | -0.74% to +0.15% | +0.38% | ❌ |
| GLD | -4.58% to +1.61% | +1.69% | ❌ |

![2026-09-17](charts/2026-09-16_scored.png)

</details>

<details>
<summary>✅ <b>2026-09-16</b>: actual -0.20% · range -1.97% to +1.50% · VaR99 2.53% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-09-15 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.58% to +2.43% | -0.44% | ✅ |
| QQQ | -2.95% to +5.39% | +0.03% | ✅ |
| IWM | -3.41% to +4.80% | -0.43% | ✅ |
| EFA | -2.58% to +1.67% | -0.36% | ✅ |
| EEM | -3.97% to +4.38% | -0.06% | ✅ |
| TLT | -2.49% to +1.78% | +0.21% | ✅ |
| HYG | -0.73% to +0.18% | +0.05% | ✅ |
| GLD | -4.79% to +1.85% | -0.61% | ✅ |

![2026-09-16](charts/2026-09-15_scored.png)

</details>

<details>
<summary>✅ <b>2026-09-15</b>: actual -0.34% · range -2.04% to +1.53% · VaR99 2.64% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-09-14 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.64% to +2.52% | -0.46% | ✅ |
| QQQ | -2.98% to +5.56% | -0.65% | ✅ |
| IWM | -3.37% to +4.89% | -0.70% | ✅ |
| EFA | -2.67% to +1.71% | -0.43% | ✅ |
| EEM | -4.11% to +4.57% | -0.35% | ✅ |
| TLT | -2.56% to +1.70% | -0.27% | ✅ |
| HYG | -0.76% to +0.17% | -0.19% | ✅ |
| GLD | -4.96% to +1.87% | +0.33% | ✅ |

![2026-09-15](charts/2026-09-14_scored.png)

</details>

<details>
<summary>✅ <b>2026-09-14</b>: actual -0.83% · range -2.07% to +1.40% · VaR99 2.52% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-09-11 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.66% to +2.52% | -0.45% | ✅ |
| QQQ | -3.08% to +5.63% | -0.80% | ✅ |
| IWM | -3.53% to +4.67% | -0.34% | ✅ |
| EFA | -2.71% to +1.40% | -0.80% | ✅ |
| EEM | -3.59% to +3.46% | -2.73% | ✅ |
| TLT | -2.57% to +1.67% | +0.07% | ✅ |
| HYG | -0.78% to +0.17% | -0.09% | ✅ |
| GLD | -4.47% to +1.76% | -1.49% | ✅ |

![2026-09-14](charts/2026-09-11_scored.png)

</details>

<details>
<summary>✅ <b>2026-09-11</b>: actual +0.63% · range -1.95% to +1.37% · VaR99 2.46% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-09-10 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.37% to +2.33% | +0.85% | ✅ |
| QQQ | -2.89% to +5.59% | +0.87% | ✅ |
| IWM | -3.42% to +4.78% | +0.41% | ✅ |
| EFA | -2.44% to +1.36% | +0.98% | ✅ |
| EEM | -3.41% to +3.46% | +1.25% | ✅ |
| TLT | -2.59% to +1.64% | +0.11% | ✅ |
| HYG | -0.77% to +0.21% | -0.03% | ✅ |
| GLD | -4.55% to +1.63% | +0.61% | ✅ |

![2026-09-11](charts/2026-09-10_scored.png)

</details>

<details>
<summary>✅ <b>2026-09-10</b>: actual -1.13% · range -1.99% to +1.11% · VaR99 2.37% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-09-09 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.29% to +2.37% | -0.60% | ✅ |
| QQQ | -2.75% to +5.72% | -1.06% | ✅ |
| IWM | -3.50% to +4.06% | -1.01% | ✅ |
| EFA | -2.55% to +0.62% | -0.84% | ✅ |
| EEM | -2.96% to +2.86% | -2.16% | ✅ |
| TLT | -2.59% to +1.38% | -1.16% | ✅ |
| HYG | -0.67% to +0.14% | -0.46% | ✅ |
| GLD | -4.36% to +1.44% | -1.73% | ✅ |

![2026-09-10](charts/2026-09-09_scored.png)

</details>

<details>
<summary>✅ <b>2026-09-09</b>: actual -0.45% · range -1.82% to +1.19% · VaR99 2.34% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-09-08 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.29% to +2.39% | -0.46% | ✅ |
| QQQ | -2.73% to +5.92% | -0.29% | ✅ |
| IWM | -3.06% to +4.00% | -1.37% | ✅ |
| EFA | -2.15% to +0.84% | -1.11% | ✅ |
| EEM | -2.96% to +2.89% | -0.51% | ✅ |
| TLT | -2.61% to +1.47% | -0.57% | ✅ |
| HYG | -0.59% to +0.18% | -0.18% | ✅ |
| GLD | -4.33% to +1.52% | +0.91% | ✅ |

![2026-09-09](charts/2026-09-08_scored.png)

</details>

<details>
<summary>✅ <b>2026-09-08</b>: actual -0.40% · range -2.06% to +1.29% · VaR99 2.47% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-09-04 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.47% to +2.68% | -0.55% | ✅ |
| QQQ | -3.14% to +6.69% | -0.08% | ✅ |
| IWM | -3.45% to +4.35% | -0.45% | ✅ |
| EFA | -2.44% to +0.65% | -0.54% | ✅ |
| EEM | -3.34% to +2.86% | +0.19% | ✅ |
| TLT | -2.87% to +1.46% | -0.01% | ✅ |
| HYG | -0.71% to +0.13% | -0.05% | ✅ |
| GLD | -4.29% to +1.43% | -1.73% | ✅ |

![2026-09-08](charts/2026-09-04_scored.png)

</details>

<details>
<summary>✅ <b>2026-09-04</b>: actual +0.16% · range -2.12% to +1.41% · VaR99 2.60% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-09-03 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.67% to +2.75% | -0.39% | ✅ |
| QQQ | -3.45% to +6.81% | +0.18% | ✅ |
| IWM | -3.65% to +4.95% | +0.28% | ✅ |
| EFA | -2.57% to +1.04% | +0.13% | ✅ |
| EEM | -3.30% to +2.73% | +1.82% | ✅ |
| TLT | -2.89% to +1.59% | +0.17% | ✅ |
| HYG | -0.72% to +0.13% | -0.06% | ✅ |
| GLD | -4.63% to +1.67% | -0.84% | ✅ |

![2026-09-04](charts/2026-09-03_scored.png)

</details>

<details>
<summary>✅ <b>2026-09-03</b>: actual +0.79% · range -2.10% to +1.38% · VaR99 2.57% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-09-02 close. 6/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.36% to +2.42% | +1.05% | ✅ |
| QQQ | -3.43% to +6.44% | +1.19% | ✅ |
| IWM | -3.81% to +5.14% | +0.40% | ✅ |
| EFA | -2.42% to +1.08% | +1.07% | ✅ |
| EEM | -3.41% to +3.06% | +0.48% | ✅ |
| TLT | -2.85% to +1.61% | +0.15% | ✅ |
| HYG | -0.79% to +0.11% | +0.13% | ❌ |
| GLD | -4.81% to +1.78% | +1.85% | ❌ |

![2026-09-03](charts/2026-09-02_scored.png)

</details>

<details>
<summary>✅ <b>2026-09-02</b>: actual +0.57% · range -2.25% to +1.47% · VaR99 2.69% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-09-01 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.60% to +2.53% | +0.44% | ✅ |
| QQQ | -3.80% to +6.62% | +0.23% | ✅ |
| IWM | -4.03% to +5.15% | +1.18% | ✅ |
| EFA | -2.53% to +1.27% | +0.54% | ✅ |
| EEM | -3.88% to +3.73% | +0.57% | ✅ |
| TLT | -2.82% to +1.72% | +0.10% | ✅ |
| HYG | -0.89% to +0.05% | +0.01% | ✅ |
| GLD | -5.25% to +2.05% | +1.52% | ✅ |

![2026-09-02](charts/2026-09-01_scored.png)

</details>

<details>
<summary>✅ <b>2026-09-01</b>: actual -1.00% · range -2.25% to +1.33% · VaR99 2.65% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-08-31 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.43% to +2.44% | -0.69% | ✅ |
| QQQ | -3.70% to +6.82% | -1.27% | ✅ |
| IWM | -3.94% to +4.63% | -1.14% | ✅ |
| EFA | -2.57% to +0.61% | -0.89% | ✅ |
| EEM | -3.90% to +3.08% | -0.37% | ✅ |
| TLT | -2.98% to +1.62% | -0.41% | ✅ |
| HYG | -0.81% to +0.03% | -0.35% | ✅ |
| GLD | -4.32% to +1.63% | -2.86% | ✅ |

![2026-09-01](charts/2026-08-31_scored.png)

</details>

<details>
<summary>✅ <b>2026-08-31</b>: actual -0.22% · range -2.29% to +1.39% · VaR99 2.78% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-08-28 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.49% to +2.50% | -0.30% | ✅ |
| QQQ | -3.81% to +7.12% | +0.05% | ✅ |
| IWM | -3.96% to +4.71% | -0.62% | ✅ |
| EFA | -2.64% to +0.66% | -0.25% | ✅ |
| EEM | -4.11% to +3.22% | -0.18% | ✅ |
| TLT | -2.98% to +1.61% | -0.43% | ✅ |
| HYG | -0.82% to +0.05% | +0.09% | ❌ |
| GLD | -4.49% to +1.64% | -0.11% | ✅ |

![2026-08-31](charts/2026-08-28_scored.png)

</details>

<details>
<summary>✅ <b>2026-08-28</b>: actual -0.86% · range -2.29% to +1.30% · VaR99 2.69% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-08-27 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.47% to +2.74% | -0.23% | ✅ |
| QQQ | -3.71% to +7.97% | -0.65% | ✅ |
| IWM | -3.74% to +3.92% | -1.35% | ✅ |
| EFA | -2.76% to +0.11% | -0.28% | ✅ |
| EEM | -4.00% to +3.32% | -0.70% | ✅ |
| TLT | -3.33% to +1.50% | -0.30% | ✅ |
| HYG | -0.87% to +0.01% | -0.16% | ✅ |
| GLD | -4.19% to +1.18% | -3.24% | ✅ |

![2026-08-28](charts/2026-08-27_scored.png)

</details>

<details>
<summary>✅ <b>2026-08-27</b>: actual +0.35% · range -2.36% to +1.34% · VaR99 2.76% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-08-26 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.45% to +2.56% | +0.66% | ✅ |
| QQQ | -3.72% to +7.16% | +1.37% | ✅ |
| IWM | -3.80% to +4.27% | +0.29% | ✅ |
| EFA | -2.92% to +0.39% | -0.23% | ✅ |
| EEM | -4.21% to +3.37% | +0.66% | ✅ |
| TLT | -3.13% to +1.60% | -0.20% | ✅ |
| HYG | -0.83% to +0.02% | -0.04% | ✅ |
| GLD | -4.11% to +1.41% | +0.30% | ✅ |

![2026-08-27](charts/2026-08-26_scored.png)

</details>

<details>
<summary>✅ <b>2026-08-26</b>: actual -0.30% · range -2.29% to +1.35% · VaR99 2.76% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-08-25 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.43% to +2.67% | +0.02% | ✅ |
| QQQ | -3.51% to +7.99% | +0.09% | ✅ |
| IWM | -3.73% to +4.26% | -0.10% | ✅ |
| EFA | -2.86% to +0.13% | -0.50% | ✅ |
| EEM | -4.05% to +3.36% | -0.12% | ✅ |
| TLT | -3.43% to +1.71% | -0.20% | ✅ |
| HYG | -0.77% to +0.10% | -0.03% | ✅ |
| GLD | -4.11% to +1.18% | -1.58% | ✅ |

![2026-08-26](charts/2026-08-25_scored.png)

</details>

<details>
<summary>✅ <b>2026-08-25</b>: actual +0.69% · range -2.29% to +1.60% · VaR99 2.75% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-08-24 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.62% to +2.68% | +0.32% | ✅ |
| QQQ | -3.80% to +7.69% | +0.62% | ✅ |
| IWM | -3.68% to +5.01% | +0.42% | ✅ |
| EFA | -2.71% to +0.83% | +0.72% | ✅ |
| EEM | -4.15% to +3.40% | +1.72% | ✅ |
| TLT | -3.14% to +1.77% | +1.10% | ✅ |
| HYG | -0.67% to +0.14% | +0.28% | ❌ |
| GLD | -4.21% to +1.49% | +0.32% | ✅ |

![2026-08-25](charts/2026-08-24_scored.png)

</details>

<details>
<summary>✅ <b>2026-08-24</b>: actual -0.27% · range -2.37% to +1.62% · VaR99 2.84% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-08-21 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.77% to +2.85% | -0.29% | ✅ |
| QQQ | -3.84% to +7.95% | -1.00% | ✅ |
| IWM | -3.84% to +5.07% | -0.66% | ✅ |
| EFA | -2.89% to +0.78% | -0.19% | ✅ |
| EEM | -4.29% to +3.35% | -1.50% | ✅ |
| TLT | -3.22% to +1.78% | +0.62% | ✅ |
| HYG | -0.68% to +0.13% | +0.11% | ✅ |
| GLD | -4.33% to +1.54% | +0.79% | ✅ |

![2026-08-24](charts/2026-08-21_scored.png)

</details>

<details>
<summary>✅ <b>2026-08-21</b>: actual +0.60% · range -2.48% to +1.72% · VaR99 2.95% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-08-20 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.95% to +2.95% | +0.41% | ✅ |
| QQQ | -4.19% to +8.05% | +0.35% | ✅ |
| IWM | -3.97% to +5.23% | +0.77% | ✅ |
| EFA | -2.92% to +0.90% | +0.83% | ✅ |
| EEM | -4.59% to +3.62% | +0.75% | ✅ |
| TLT | -3.14% to +1.76% | -0.35% | ✅ |
| HYG | -0.75% to +0.10% | +0.06% | ✅ |
| GLD | -4.36% to +1.70% | +1.95% | ❌ |

![2026-08-21](charts/2026-08-20_scored.png)

</details>

<details>
<summary>✅ <b>2026-08-20</b>: actual -0.39% · range -2.45% to +1.68% · VaR99 2.93% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-08-19 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.75% to +2.81% | -0.84% | ✅ |
| QQQ | -4.26% to +8.55% | -0.72% | ✅ |
| IWM | -3.71% to +4.77% | -1.34% | ✅ |
| EFA | -2.97% to +0.71% | -0.29% | ✅ |
| EEM | -4.58% to +3.59% | +0.77% | ✅ |
| TLT | -3.16% to +1.71% | -0.82% | ✅ |
| HYG | -0.72% to +0.09% | -0.19% | ✅ |
| GLD | -4.28% to +1.53% | +0.34% | ✅ |

![2026-08-20](charts/2026-08-19_scored.png)

</details>

<details>
<summary>✅ <b>2026-08-19</b>: actual +0.97% · range -2.62% to +1.89% · VaR99 3.07% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-08-18 close. 5/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.03% to +2.96% | +0.21% | ✅ |
| QQQ | -4.74% to +8.77% | -0.20% | ✅ |
| IWM | -3.97% to +4.85% | +0.50% | ✅ |
| EFA | -3.18% to +0.81% | +0.36% | ✅ |
| EEM | -4.88% to +3.96% | +1.18% | ✅ |
| TLT | -2.67% to +1.54% | +1.67% | ❌ |
| HYG | -0.77% to +0.07% | +0.23% | ❌ |
| GLD | -3.87% to +1.41% | +3.84% | ❌ |

![2026-08-19](charts/2026-08-18_scored.png)

</details>

<details>
<summary>✅ <b>2026-08-18</b>: actual -1.14% · range -2.79% to +1.56% · VaR99 3.22% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-08-17 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.14% to +3.19% | -0.68% | ✅ |
| QQQ | -4.79% to +8.86% | -1.69% | ✅ |
| IWM | -4.59% to +4.13% | -1.26% | ✅ |
| EFA | -3.53% to -0.07% | -1.09% | ✅ |
| EEM | -4.46% to +4.14% | -2.94% | ✅ |
| TLT | -2.84% to +1.21% | +0.38% | ✅ |
| HYG | -1.01% to -0.05% | -0.10% | ✅ |
| GLD | -4.51% to +1.23% | -1.71% | ✅ |

![2026-08-18](charts/2026-08-17_scored.png)

</details>

<details>
<summary>✅ <b>2026-08-17</b>: actual -0.01% · range -2.83% to +1.71% · VaR99 3.30% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-08-14 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.27% to +3.35% | -0.47% | ✅ |
| QQQ | -5.10% to +9.37% | -0.16% | ✅ |
| IWM | -4.59% to +4.42% | -0.34% | ✅ |
| EFA | -3.65% to +0.04% | -0.17% | ✅ |
| EEM | -4.50% to +3.84% | +1.07% | ✅ |
| TLT | -2.77% to +1.17% | -0.84% | ✅ |
| HYG | -1.02% to -0.05% | -0.13% | ✅ |
| GLD | -4.23% to +1.32% | +1.00% | ✅ |

![2026-08-17](charts/2026-08-14_scored.png)

</details>

<details>
<summary>✅ <b>2026-08-14</b>: actual -0.01% · range -2.81% to +1.85% · VaR99 3.33% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-08-13 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.26% to +3.52% | -0.20% | ✅ |
| QQQ | -4.92% to +10.52% | -0.14% | ✅ |
| IWM | -4.33% to +4.53% | +0.52% | ✅ |
| EFA | -3.61% to -0.04% | -0.05% | ✅ |
| EEM | -4.45% to +3.55% | -0.10% | ✅ |
| TLT | -2.98% to +1.35% | -0.67% | ✅ |
| HYG | -0.89% to +0.02% | -0.10% | ✅ |
| GLD | -4.11% to +0.90% | +0.63% | ✅ |

![2026-08-14](charts/2026-08-13_scored.png)

</details>

<details>
<summary>✅ <b>2026-08-13</b>: actual +0.25% · range -2.84% to +1.98% · VaR99 3.36% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-08-12 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.28% to +3.43% | +0.70% | ✅ |
| QQQ | -5.07% to +10.30% | +1.16% | ✅ |
| IWM | -4.37% to +4.89% | +0.26% | ✅ |
| EFA | -3.64% to +0.25% | +0.18% | ✅ |
| EEM | -4.69% to +3.67% | +0.33% | ✅ |
| TLT | -2.83% to +1.41% | +0.58% | ✅ |
| HYG | -0.84% to +0.05% | +0.23% | ❌ |
| GLD | -3.89% to +1.10% | -1.47% | ✅ |

![2026-08-13](charts/2026-08-12_scored.png)

</details>

<details>
<summary>✅ <b>2026-08-12</b>: actual +0.57% · range -3.08% to +2.09% · VaR99 3.56% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-08-11 close. 6/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.64% to +3.72% | +0.25% | ✅ |
| QQQ | -5.63% to +10.70% | +0.73% | ✅ |
| IWM | -4.69% to +5.11% | +0.57% | ✅ |
| EFA | -4.02% to +0.25% | +0.38% | ❌ |
| EEM | -5.04% to +3.69% | +1.57% | ✅ |
| TLT | -2.83% to +1.41% | -0.10% | ✅ |
| HYG | -0.91% to +0.01% | +0.13% | ❌ |
| GLD | -4.02% to +1.21% | +0.99% | ✅ |

![2026-08-12](charts/2026-08-11_scored.png)

</details>

<details>
<summary>✅ <b>2026-08-11</b>: actual -0.01% · range -2.77% to +2.24% · VaR99 3.38% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-08-10 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.31% to +3.97% | -0.32% | ✅ |
| QQQ | -4.88% to +12.40% | -0.34% | ✅ |
| IWM | -4.13% to +5.32% | +0.34% | ✅ |
| EFA | -3.64% to +0.08% | +0.07% | ✅ |
| EEM | -4.40% to +3.55% | +0.40% | ✅ |
| TLT | -3.21% to +1.57% | +0.16% | ✅ |
| HYG | -0.75% to +0.12% | +0.04% | ✅ |
| GLD | -4.21% to +0.88% | -0.39% | ✅ |

![2026-08-11](charts/2026-08-10_scored.png)

</details>

<details>
<summary>✅ <b>2026-08-10</b>: actual -0.26% · range -2.92% to +2.33% · VaR99 3.46% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-08-07 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.44% to +4.34% | -0.03% | ✅ |
| QQQ | -4.95% to +14.01% | -0.30% | ✅ |
| IWM | -4.37% to +5.33% | -0.52% | ✅ |
| EFA | -3.84% to -0.17% | -0.50% | ✅ |
| EEM | -4.48% to +3.68% | -0.72% | ✅ |
| TLT | -3.38% to +1.53% | -0.85% | ✅ |
| HYG | -0.78% to +0.12% | -0.16% | ✅ |
| GLD | -4.41% to +0.69% | +1.02% | ❌ |

![2026-08-10](charts/2026-08-07_scored.png)

</details>

<details>
<summary>✅ <b>2026-08-07</b>: actual +0.96% · range -3.02% to +2.50% · VaR99 3.64% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-08-06 close. 5/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.72% to +4.34% | +0.61% | ✅ |
| QQQ | -5.48% to +13.42% | +1.17% | ✅ |
| IWM | -4.31% to +5.49% | +1.11% | ✅ |
| EFA | -3.81% to +0.06% | +1.11% | ❌ |
| EEM | -4.89% to +3.90% | +0.95% | ✅ |
| TLT | -3.13% to +1.54% | +0.29% | ✅ |
| HYG | -0.77% to +0.11% | +0.19% | ❌ |
| GLD | -4.10% to +0.80% | +2.26% | ❌ |

![2026-08-07](charts/2026-08-06_scored.png)

</details>

<details>
<summary>✅ <b>2026-08-06</b>: actual -0.35% · range -2.82% to +2.59% · VaR99 3.57% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-08-05 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.45% to +4.90% | -0.16% | ✅ |
| QQQ | -4.68% to +16.49% | -0.37% | ✅ |
| IWM | -4.11% to +5.37% | -0.51% | ✅ |
| EFA | -3.57% to -0.03% | -0.07% | ✅ |
| EEM | -4.43% to +3.73% | -1.07% | ✅ |
| TLT | -3.61% to +1.63% | -0.58% | ✅ |
| HYG | -0.75% to +0.17% | -0.08% | ✅ |
| GLD | -4.63% to +0.48% | +0.01% | ✅ |

![2026-08-06](charts/2026-08-05_scored.png)

</details>

<details>
<summary>✅ <b>2026-08-05</b>: actual +0.28% · range -2.82% to +3.06% · VaR99 3.47% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-08-04 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.79% to +5.25% | -0.20% | ✅ |
| QQQ | -5.09% to +16.25% | -0.90% | ✅ |
| IWM | -3.93% to +6.32% | -0.64% | ✅ |
| EFA | -3.59% to +0.21% | +0.10% | ✅ |
| EEM | -4.75% to +3.90% | -0.42% | ✅ |
| TLT | -3.55% to +1.74% | +0.22% | ✅ |
| HYG | -0.68% to +0.19% | -0.04% | ✅ |
| GLD | -3.56% to +0.60% | +4.14% | ❌ |

![2026-08-05](charts/2026-08-04_scored.png)

</details>

<details>
<summary>✅ <b>2026-08-04</b>: actual +1.58% · range -2.95% to +2.70% · VaR99 3.64% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-08-03 close. 6/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.93% to +4.35% | +1.80% | ✅ |
| QQQ | -5.38% to +12.36% | +3.40% | ✅ |
| IWM | -3.93% to +5.96% | +1.85% | ✅ |
| EFA | -3.87% to +0.93% | +1.23% | ❌ |
| EEM | -5.28% to +4.16% | +2.61% | ✅ |
| TLT | -3.02% to +1.74% | +0.77% | ✅ |
| HYG | -0.68% to +0.14% | +0.30% | ❌ |
| GLD | -3.80% to +0.92% | +0.66% | ✅ |

![2026-08-04](charts/2026-08-03_scored.png)

</details>

<details>
<summary>✅ <b>2026-08-03</b>: actual +0.79% · range -2.99% to +2.66% · VaR99 3.65% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-07-31 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.75% to +4.10% | +1.42% | ✅ |
| QQQ | -5.59% to +12.17% | +1.76% | ✅ |
| IWM | -3.61% to +5.53% | +1.72% | ✅ |
| EFA | -4.11% to +1.08% | +0.42% | ✅ |
| EEM | -5.68% to +4.59% | +0.36% | ✅ |
| TLT | -2.98% to +1.77% | +0.33% | ✅ |
| HYG | -0.71% to +0.13% | +0.27% | ❌ |
| GLD | -3.94% to +1.03% | +0.05% | ✅ |

![2026-08-03](charts/2026-07-31_scored.png)

</details>

<details>
<summary>✅ <b>2026-07-31</b>: actual -0.14% · range -3.17% to +2.85% · VaR99 3.81% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-07-30 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.94% to +4.28% | +0.72% | ✅ |
| QQQ | -5.98% to +13.01% | +0.65% | ✅ |
| IWM | -3.80% to +5.86% | -0.48% | ✅ |
| EFA | -4.38% to +1.19% | -0.62% | ✅ |
| EEM | -6.11% to +4.82% | +0.79% | ✅ |
| TLT | -3.02% to +1.74% | -0.66% | ✅ |
| HYG | -0.76% to +0.12% | +0.01% | ✅ |
| GLD | -3.90% to +1.10% | -1.49% | ✅ |

![2026-07-31](charts/2026-07-30_scored.png)

</details>

<details>
<summary>✅ <b>2026-07-30</b>: actual +1.89% · range -3.11% to +2.53% · VaR99 3.67% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-07-29 close. 5/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -4.02% to +3.88% | +1.68% | ✅ |
| QQQ | -5.75% to +10.02% | +3.30% | ✅ |
| IWM | -4.44% to +6.06% | +1.39% | ✅ |
| EFA | -3.50% to +1.47% | +2.78% | ❌ |
| EEM | -6.35% to +6.13% | +4.13% | ✅ |
| TLT | -2.88% to +1.90% | -0.06% | ✅ |
| HYG | -1.00% to -0.05% | +0.29% | ❌ |
| GLD | -4.66% to +1.48% | +1.64% | ❌ |

![2026-07-30](charts/2026-07-29_scored.png)

</details>

<details>
<summary>✅ <b>2026-07-29</b>: actual -1.15% · range -2.98% to +2.14% · VaR99 3.50% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-07-28 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.21% to +3.08% | -1.54% | ✅ |
| QQQ | -5.55% to +9.21% | -2.04% | ✅ |
| IWM | -4.09% to +4.92% | -1.64% | ✅ |
| EFA | -3.79% to +1.09% | -0.50% | ✅ |
| EEM | -6.29% to +5.37% | -2.07% | ✅ |
| TLT | -2.44% to +1.50% | -1.65% | ✅ |
| HYG | -1.04% to -0.09% | -0.23% | ✅ |
| GLD | -4.37% to +1.52% | +0.46% | ✅ |

![2026-07-29](charts/2026-07-28_scored.png)

</details>

<details>
<summary>✅ <b>2026-07-28</b>: actual -0.40% · range -2.83% to +2.13% · VaR99 3.30% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-07-27 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.04% to +3.15% | +0.24% | ✅ |
| QQQ | -5.21% to +9.99% | -0.97% | ✅ |
| IWM | -3.65% to +4.92% | +0.16% | ✅ |
| EFA | -3.56% to +0.79% | -0.02% | ✅ |
| EEM | -5.53% to +4.20% | -1.98% | ✅ |
| TLT | -2.60% to +1.45% | +0.59% | ✅ |
| HYG | -0.83% to +0.02% | +0.19% | ❌ |
| GLD | -4.05% to +1.06% | -1.40% | ✅ |

![2026-07-28](charts/2026-07-27_scored.png)

</details>

<details>
<summary>✅ <b>2026-07-27</b>: actual +0.33% · range -2.98% to +2.27% · VaR99 3.60% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-07-24 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.29% to +3.31% | +0.02% | ✅ |
| QQQ | -5.57% to +10.37% | -0.31% | ✅ |
| IWM | -3.82% to +5.09% | +0.60% | ✅ |
| EFA | -3.77% to +0.99% | +0.48% | ✅ |
| EEM | -5.90% to +4.57% | +0.46% | ✅ |
| TLT | -2.53% to +1.50% | +0.60% | ✅ |
| HYG | -0.87% to +0.04% | +0.05% | ❌ |
| GLD | -4.28% to +1.16% | +0.73% | ✅ |

![2026-07-27](charts/2026-07-24_scored.png)

</details>

<details>
<summary>✅ <b>2026-07-24</b>: actual -0.33% · range -3.04% to +2.37% · VaR99 3.64% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-07-23 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.51% to +3.56% | +0.10% | ✅ |
| QQQ | -5.69% to +10.72% | -1.12% | ✅ |
| IWM | -3.98% to +5.36% | -0.31% | ✅ |
| EFA | -3.89% to +1.10% | +0.50% | ✅ |
| EEM | -5.90% to +4.58% | -1.97% | ✅ |
| TLT | -2.60% to +1.52% | +0.10% | ✅ |
| HYG | -0.91% to +0.02% | +0.00% | ✅ |
| GLD | -4.38% to +1.31% | +0.10% | ✅ |

![2026-07-24](charts/2026-07-23_scored.png)

</details>

<details>
<summary>✅ <b>2026-07-23</b>: actual -1.04% · range -2.92% to +2.26% · VaR99 3.48% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-07-22 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.07% to +3.14% | -1.23% | ✅ |
| QQQ | -5.31% to +10.24% | -1.90% | ✅ |
| IWM | -4.04% to +5.41% | -0.58% | ✅ |
| EFA | -3.70% to +0.96% | -1.29% | ✅ |
| EEM | -6.12% to +4.57% | -0.60% | ✅ |
| TLT | -2.69% to +1.48% | -0.32% | ✅ |
| HYG | -0.81% to +0.01% | -0.36% | ✅ |
| GLD | -4.22% to +1.27% | -2.00% | ✅ |

![2026-07-23](charts/2026-07-22_scored.png)

</details>

<details>
<summary>✅ <b>2026-07-22</b>: actual -0.15% · range -3.07% to +2.35% · VaR99 3.71% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-07-21 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.24% to +3.29% | -0.12% | ✅ |
| QQQ | -5.72% to +10.80% | -0.51% | ✅ |
| IWM | -4.04% to +5.33% | -0.93% | ✅ |
| EFA | -3.98% to +0.87% | +0.18% | ✅ |
| EEM | -6.41% to +4.72% | -0.54% | ✅ |
| TLT | -2.69% to +1.48% | -0.26% | ✅ |
| HYG | -0.75% to +0.04% | -0.16% | ✅ |
| GLD | -4.25% to +1.22% | +1.15% | ✅ |

![2026-07-22](charts/2026-07-21_scored.png)

</details>

<details>
<summary>✅ <b>2026-07-21</b>: actual +1.25% · range -3.12% to +2.23% · VaR99 3.61% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-07-20 close. 5/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.32% to +3.24% | +0.83% | ✅ |
| QQQ | -5.90% to +10.20% | +1.85% | ✅ |
| IWM | -3.96% to +4.86% | +1.45% | ✅ |
| EFA | -3.82% to +0.86% | +1.45% | ❌ |
| EEM | -6.51% to +4.98% | +2.80% | ✅ |
| TLT | -2.59% to +1.47% | -0.27% | ✅ |
| HYG | -0.89% to -0.04% | -0.04% | ❌ |
| GLD | -4.28% to +1.23% | +1.96% | ❌ |

![2026-07-21](charts/2026-07-20_scored.png)

</details>

<details>
<summary>✅ <b>2026-07-20</b>: actual -0.24% · range -3.05% to +2.53% · VaR99 3.69% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-07-17 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.46% to +3.52% | -0.16% | ✅ |
| QQQ | -5.76% to +11.05% | +0.10% | ✅ |
| IWM | -3.88% to +5.56% | -0.59% | ✅ |
| EFA | -3.63% to +1.39% | -0.74% | ✅ |
| EEM | -6.73% to +5.73% | +0.43% | ✅ |
| TLT | -2.78% to +1.67% | -0.75% | ✅ |
| HYG | -0.83% to +0.03% | +0.04% | ❌ |
| GLD | -4.64% to +1.54% | -0.22% | ✅ |

![2026-07-20](charts/2026-07-17_scored.png)

</details>

<details>
<summary>✅ <b>2026-07-17</b>: actual -0.47% · range -3.08% to +2.49% · VaR99 3.74% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-07-16 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.26% to +3.30% | -0.99% | ✅ |
| QQQ | -5.78% to +11.23% | -1.50% | ✅ |
| IWM | -3.95% to +5.57% | -0.52% | ✅ |
| EFA | -3.80% to +1.24% | -0.46% | ✅ |
| EEM | -6.83% to +5.41% | -1.40% | ✅ |
| TLT | -2.81% to +1.62% | +0.37% | ✅ |
| HYG | -0.83% to +0.02% | -0.19% | ✅ |
| GLD | -4.59% to +1.51% | +0.95% | ✅ |

![2026-07-17](charts/2026-07-16_scored.png)

</details>

<details>
<summary>✅ <b>2026-07-16</b>: actual -0.90% · range -3.08% to +2.37% · VaR99 3.58% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-07-15 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.12% to +3.33% | -0.54% | ✅ |
| QQQ | -5.60% to +11.34% | -1.64% | ✅ |
| IWM | -3.94% to +5.35% | -0.06% | ✅ |
| EFA | -3.86% to +0.68% | -0.80% | ✅ |
| EEM | -6.36% to +4.63% | -2.10% | ✅ |
| TLT | -2.89% to +1.52% | -0.04% | ✅ |
| HYG | -0.83% to +0.02% | -0.01% | ✅ |
| GLD | -4.08% to +1.20% | -1.98% | ✅ |

![2026-07-16](charts/2026-07-15_scored.png)

</details>

<details>
<summary>✅ <b>2026-07-15</b>: actual +0.18% · range -3.22% to +2.56% · VaR99 3.81% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-07-14 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.30% to +3.49% | +0.40% | ✅ |
| QQQ | -5.97% to +12.01% | -0.27% | ✅ |
| IWM | -4.11% to +5.71% | +0.43% | ✅ |
| EFA | -3.92% to +0.85% | +0.66% | ✅ |
| EEM | -6.88% to +5.00% | -0.15% | ✅ |
| TLT | -2.92% to +1.59% | +0.19% | ✅ |
| HYG | -0.83% to +0.03% | +0.16% | ❌ |
| GLD | -4.38% to +1.30% | +0.05% | ✅ |

![2026-07-15](charts/2026-07-14_scored.png)

</details>

<details>
<summary>✅ <b>2026-07-14</b>: actual +0.75% · range -3.31% to +2.86% · VaR99 4.22% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-07-13 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.67% to +3.77% | +0.36% | ✅ |
| QQQ | -6.18% to +12.18% | +1.12% | ✅ |
| IWM | -4.44% to +6.56% | +0.35% | ✅ |
| EFA | -4.07% to +1.55% | +0.70% | ✅ |
| EEM | -7.53% to +6.29% | +1.81% | ✅ |
| TLT | -3.04% to +1.83% | +0.13% | ✅ |
| HYG | -0.85% to +0.03% | +0.20% | ❌ |
| GLD | -4.85% to +1.72% | +1.37% | ✅ |

![2026-07-14](charts/2026-07-13_scored.png)

</details>

<details>
<summary>✅ <b>2026-07-13</b>: actual -1.45% · range -3.09% to +2.49% · VaR99 3.71% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-07-10 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.33% to +3.50% | -0.77% | ✅ |
| QQQ | -5.81% to +11.90% | -1.90% | ✅ |
| IWM | -4.18% to +5.71% | -0.85% | ✅ |
| EFA | -4.02% to +0.65% | -1.04% | ✅ |
| EEM | -6.02% to +4.44% | -3.59% | ✅ |
| TLT | -2.91% to +1.64% | -0.59% | ✅ |
| HYG | -0.73% to +0.05% | -0.24% | ✅ |
| GLD | -4.15% to +1.18% | -2.62% | ✅ |

![2026-07-13](charts/2026-07-10_scored.png)

</details>

<details>
<summary>✅ <b>2026-07-10</b>: actual +0.06% · range -3.26% to +2.66% · VaR99 3.97% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-07-09 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.46% to +3.64% | +0.43% | ✅ |
| QQQ | -6.20% to +12.67% | +0.31% | ✅ |
| IWM | -4.31% to +6.00% | -0.42% | ✅ |
| EFA | -4.29% to +0.70% | +0.39% | ✅ |
| EEM | -6.45% to +4.66% | +0.18% | ✅ |
| TLT | -2.96% to +1.65% | -0.02% | ✅ |
| HYG | -0.76% to +0.05% | -0.05% | ✅ |
| GLD | -4.27% to +1.32% | -0.31% | ✅ |

![2026-07-10](charts/2026-07-09_scored.png)

</details>

<details>
<summary>✅ <b>2026-07-09</b>: actual +0.80% · range -3.42% to +2.78% · VaR99 4.08% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-07-08 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.67% to +3.67% | +0.85% | ✅ |
| QQQ | -6.56% to +12.36% | +1.66% | ✅ |
| IWM | -4.39% to +6.21% | +1.28% | ✅ |
| EFA | -4.49% to +1.26% | +0.54% | ✅ |
| EEM | -7.23% to +5.73% | +0.83% | ✅ |
| TLT | -2.97% to +1.78% | +0.15% | ✅ |
| HYG | -0.80% to +0.02% | +0.11% | ❌ |
| GLD | -4.58% to +1.57% | +1.00% | ✅ |

![2026-07-09](charts/2026-07-08_scored.png)

</details>

<details>
<summary>✅ <b>2026-07-08</b>: actual -0.26% · range -3.43% to +2.85% · VaR99 4.09% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-07-07 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.70% to +3.79% | -0.31% | ✅ |
| QQQ | -6.66% to +13.24% | +0.28% | ✅ |
| IWM | -4.21% to +6.02% | -0.91% | ✅ |
| EFA | -4.46% to +1.06% | -0.77% | ✅ |
| EEM | -7.12% to +5.51% | +0.78% | ✅ |
| TLT | -3.01% to +1.76% | -0.22% | ✅ |
| HYG | -0.79% to +0.05% | -0.13% | ✅ |
| GLD | -4.48% to +1.55% | -0.81% | ✅ |

![2026-07-08](charts/2026-07-07_scored.png)

</details>

<details>
<summary>✅ <b>2026-07-07</b>: actual -1.20% · range -3.50% to +2.60% · VaR99 4.08% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-07-06 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.75% to +3.82% | -0.48% | ✅ |
| QQQ | -6.53% to +13.21% | -1.85% | ✅ |
| IWM | -4.40% to +5.32% | -0.91% | ✅ |
| EFA | -4.64% to +0.15% | -1.23% | ✅ |
| EEM | -6.61% to +4.87% | -2.74% | ✅ |
| TLT | -2.81% to +1.55% | -1.05% | ✅ |
| HYG | -0.81% to +0.06% | -0.14% | ✅ |
| GLD | -4.32% to +1.17% | -1.21% | ✅ |

![2026-07-07](charts/2026-07-06_scored.png)

</details>

<details>
<summary>✅ <b>2026-07-06</b>: actual +0.98% · range -3.73% to +2.72% · VaR99 4.40% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-07-02 close. 6/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -4.08% to +3.88% | +0.87% | ✅ |
| QQQ | -7.33% to +12.97% | +1.43% | ✅ |
| IWM | -4.92% to +5.73% | +0.44% | ✅ |
| EFA | -4.87% to +0.52% | +1.04% | ❌ |
| EEM | -7.08% to +5.32% | +2.85% | ✅ |
| TLT | -2.65% to +1.55% | -0.07% | ✅ |
| HYG | -0.91% to -0.01% | +0.20% | ❌ |
| GLD | -4.53% to +1.55% | +1.06% | ✅ |

![2026-07-06](charts/2026-07-02_scored.png)

</details>

<details>
<summary>✅ <b>2026-07-02</b>: actual -0.02% · range -3.85% to +2.80% · VaR99 4.52% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-07-01 close. 5/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -4.35% to +4.19% | -0.13% | ✅ |
| QQQ | -7.41% to +13.49% | -1.73% | ✅ |
| IWM | -5.02% to +5.89% | -0.58% | ✅ |
| EFA | -4.76% to +0.27% | +1.31% | ❌ |
| EEM | -7.38% to +5.23% | -1.17% | ✅ |
| TLT | -2.81% to +1.66% | -0.01% | ✅ |
| HYG | -0.89% to -0.00% | +0.15% | ❌ |
| GLD | -4.41% to +1.33% | +2.03% | ❌ |

![2026-07-02](charts/2026-07-01_scored.png)

</details>

<details>
<summary>✅ <b>2026-07-01</b>: actual -0.72% · range -4.06% to +2.76% · VaR99 4.76% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-06-30 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -4.72% to +4.52% | -0.14% | ✅ |
| QQQ | -7.69% to +13.89% | -1.52% | ✅ |
| IWM | -5.65% to +5.79% | -0.38% | ✅ |
| EFA | -5.11% to -0.22% | -0.83% | ✅ |
| EEM | -7.19% to +5.15% | -2.82% | ✅ |
| TLT | -2.79% to +1.51% | -0.68% | ✅ |
| HYG | -1.03% to -0.02% | -0.01% | ❌ |
| GLD | -4.52% to +1.27% | +0.60% | ✅ |

![2026-07-01](charts/2026-06-30_scored.png)

</details>

<details>
<summary>✅ <b>2026-06-30</b>: actual +0.45% · range -3.69% to +3.39% · VaR99 4.55% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-06-29 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -4.73% to +4.91% | +0.78% | ✅ |
| QQQ | -6.96% to +14.56% | +1.70% | ✅ |
| IWM | -4.95% to +7.65% | +0.50% | ✅ |
| EFA | -4.54% to +1.40% | +0.42% | ✅ |
| EEM | -7.34% to +6.01% | +1.45% | ✅ |
| TLT | -3.02% to +1.76% | -1.18% | ✅ |
| HYG | -0.81% to +0.10% | -0.05% | ✅ |
| GLD | -4.93% to +1.95% | -0.05% | ✅ |

![2026-06-30](charts/2026-06-29_scored.png)

</details>

<details>
<summary>✅ <b>2026-06-29</b>: actual +0.51% · range -3.82% to +3.41% · VaR99 4.69% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-06-26 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -4.38% to +4.46% | +1.65% | ✅ |
| QQQ | -6.84% to +14.06% | +2.49% | ✅ |
| IWM | -5.43% to +8.28% | -0.29% | ✅ |
| EFA | -4.60% to +1.57% | +0.89% | ✅ |
| EEM | -8.00% to +6.80% | +0.36% | ✅ |
| TLT | -3.09% to +1.83% | +0.10% | ✅ |
| HYG | -0.87% to +0.06% | +0.23% | ❌ |
| GLD | -5.39% to +2.04% | -1.35% | ✅ |

![2026-06-29](charts/2026-06-26_scored.png)

</details>

<details>
<summary>✅ <b>2026-06-26</b>: actual -0.30% · range -3.72% to +3.45% · VaR99 4.65% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-06-25 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -4.20% to +4.53% | -0.72% | ✅ |
| QQQ | -6.79% to +14.85% | -1.38% | ✅ |
| IWM | -5.24% to +8.28% | +0.31% | ✅ |
| EFA | -4.69% to +1.18% | -0.59% | ✅ |
| EEM | -7.81% to +5.95% | -1.13% | ✅ |
| TLT | -3.19% to +1.80% | +0.01% | ✅ |
| HYG | -0.80% to +0.10% | -0.06% | ✅ |
| GLD | -5.06% to +1.83% | +1.13% | ✅ |

![2026-06-26](charts/2026-06-25_scored.png)

</details>

<details>
<summary>✅ <b>2026-06-25</b>: actual +0.58% · range -3.81% to +3.80% · VaR99 4.68% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-06-24 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -4.58% to +4.87% | +0.14% | ✅ |
| QQQ | -6.79% to +15.34% | +0.81% | ✅ |
| IWM | -5.46% to +9.03% | +0.75% | ✅ |
| EFA | -4.56% to +1.75% | +0.87% | ✅ |
| EEM | -8.29% to +7.30% | +1.06% | ✅ |
| TLT | -3.26% to +1.94% | -0.03% | ✅ |
| HYG | -0.82% to +0.13% | +0.04% | ✅ |
| GLD | -5.54% to +2.06% | +0.97% | ✅ |

![2026-06-25](charts/2026-06-24_scored.png)

</details>

<details>
<summary>✅ <b>2026-06-24</b>: actual -0.22% · range -4.06% to +4.15% · VaR99 5.06% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-06-23 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -4.96% to +5.19% | -0.05% | ✅ |
| QQQ | -7.21% to +16.28% | -0.42% | ✅ |
| IWM | -5.77% to +9.58% | +0.46% | ✅ |
| EFA | -4.91% to +1.99% | -0.20% | ✅ |
| EEM | -8.88% to +8.00% | +0.12% | ✅ |
| TLT | -3.02% to +1.85% | +1.37% | ✅ |
| HYG | -0.89% to +0.17% | -0.03% | ✅ |
| GLD | -5.14% to +2.08% | -3.02% | ✅ |

![2026-06-24](charts/2026-06-23_scored.png)

</details>

<details>
<summary>✅ <b>2026-06-23</b>: actual -1.91% · range -3.77% to +3.36% · VaR99 4.60% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-06-22 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -4.34% to +5.03% | -1.45% | ✅ |
| QQQ | -6.59% to +15.70% | -3.29% | ✅ |
| IWM | -5.89% to +8.47% | -0.96% | ✅ |
| EFA | -4.59% to +0.27% | -2.03% | ✅ |
| EEM | -6.50% to +4.59% | -5.67% | ✅ |
| TLT | -3.18% to +1.65% | +0.13% | ✅ |
| HYG | -0.94% to +0.11% | -0.09% | ✅ |
| GLD | -4.63% to +1.22% | -1.89% | ✅ |

![2026-06-23](charts/2026-06-22_scored.png)

</details>

<details>
<summary>✅ <b>2026-06-22</b>: actual -0.05% · range -3.96% to +3.56% · VaR99 4.68% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-06-18 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -4.64% to +5.36% | -0.31% | ✅ |
| QQQ | -6.95% to +16.99% | -0.25% | ✅ |
| IWM | -6.08% to +8.64% | +0.88% | ✅ |
| EFA | -4.83% to +0.14% | +0.16% | ❌ |
| EEM | -6.86% to +4.75% | +0.59% | ✅ |
| TLT | -3.17% to +1.57% | -0.76% | ✅ |
| HYG | -1.02% to +0.11% | -0.09% | ✅ |
| GLD | -4.85% to +1.19% | -0.65% | ✅ |

![2026-06-22](charts/2026-06-18_scored.png)

</details>

<details>
<summary>✅ <b>2026-06-18</b>: actual +1.23% · range -3.39% to +3.47% · VaR99 4.23% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-06-17 close. 6/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -4.02% to +5.58% | +1.04% | ✅ |
| QQQ | -5.62% to +17.44% | +2.51% | ✅ |
| IWM | -4.99% to +8.43% | +1.97% | ✅ |
| EFA | -4.32% to +0.00% | +0.61% | ❌ |
| EEM | -5.65% to +4.32% | +3.25% | ✅ |
| TLT | -3.43% to +1.69% | +0.49% | ✅ |
| HYG | -0.91% to +0.19% | +0.35% | ❌ |
| GLD | -5.05% to +0.80% | -0.38% | ✅ |

![2026-06-18](charts/2026-06-17_scored.png)

</details>

<details>
<summary>✅ <b>2026-06-17</b>: actual -0.76% · range -3.48% to +3.73% · VaR99 4.44% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-06-16 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -4.02% to +5.37% | -1.25% | ✅ |
| QQQ | -5.94% to +17.97% | -1.01% | ✅ |
| IWM | -5.12% to +9.02% | -0.75% | ✅ |
| EFA | -4.49% to +0.44% | -0.51% | ✅ |
| EEM | -6.15% to +4.56% | -0.12% | ✅ |
| TLT | -3.44% to +1.73% | +0.16% | ✅ |
| HYG | -0.76% to +0.20% | -0.37% | ✅ |
| GLD | -4.84% to +1.14% | -2.27% | ✅ |

![2026-06-17](charts/2026-06-16_scored.png)

</details>

<details>
<summary>✅ <b>2026-06-16</b>: actual -0.49% · range -3.69% to +3.91% · VaR99 4.68% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-06-15 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -4.43% to +5.97% | -0.60% | ✅ |
| QQQ | -6.17% to +18.93% | -1.90% | ✅ |
| IWM | -5.54% to +9.55% | -0.87% | ✅ |
| EFA | -5.00% to +0.23% | +0.22% | ✅ |
| EEM | -6.37% to +4.69% | -1.59% | ✅ |
| TLT | -3.59% to +1.72% | +0.55% | ✅ |
| HYG | -0.87% to +0.20% | -0.01% | ✅ |
| GLD | -4.95% to +1.05% | +0.27% | ✅ |

![2026-06-16](charts/2026-06-15_scored.png)

</details>

<details>
<summary>✅ <b>2026-06-15</b>: actual +1.54% · range -3.74% to +3.67% · VaR99 4.59% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-06-12 close. 6/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -4.29% to +5.20% | +1.76% | ✅ |
| QQQ | -6.14% to +16.25% | +3.14% | ✅ |
| IWM | -5.92% to +9.92% | +0.82% | ✅ |
| EFA | -5.33% to +0.62% | +0.67% | ❌ |
| EEM | -6.65% to +4.71% | +3.29% | ✅ |
| TLT | -3.37% to +1.81% | -0.06% | ✅ |
| HYG | -0.90% to +0.17% | +0.13% | ✅ |
| GLD | -4.96% to +1.13% | +2.59% | ❌ |

![2026-06-15](charts/2026-06-12_scored.png)

</details>

<details>
<summary>✅ <b>2026-06-12</b>: actual +0.33% · range -3.87% to +4.64% · VaR99 5.16% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-06-11 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -4.87% to +5.92% | +0.54% | ✅ |
| QQQ | -5.97% to +17.28% | +0.59% | ✅ |
| IWM | -6.36% to +12.61% | +0.87% | ✅ |
| EFA | -5.20% to +2.57% | +0.28% | ✅ |
| EEM | -7.40% to +7.11% | +0.56% | ✅ |
| TLT | -3.67% to +2.03% | -0.24% | ✅ |
| HYG | -0.87% to +0.27% | +0.00% | ✅ |
| GLD | -5.65% to +2.09% | +0.06% | ✅ |

![2026-06-12](charts/2026-06-11_scored.png)

</details>

<details>
<summary>✅ <b>2026-06-11</b>: actual +2.57% · range -3.81% to +4.10% · VaR99 5.18% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-06-10 close. 5/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -5.15% to +5.41% | +1.70% | ✅ |
| QQQ | -5.32% to +14.25% | +3.38% | ✅ |
| IWM | -7.01% to +11.56% | +2.96% | ✅ |
| EFA | -4.32% to +2.72% | +3.11% | ❌ |
| EEM | -8.04% to +8.07% | +4.39% | ✅ |
| TLT | -3.26% to +2.22% | +1.30% | ✅ |
| HYG | -0.84% to +0.21% | +0.59% | ❌ |
| GLD | -6.37% to +2.08% | +3.13% | ❌ |

![2026-06-11](charts/2026-06-10_scored.png)

</details>

<details>
<summary>✅ <b>2026-06-10</b>: actual -1.54% · range -3.73% to +4.06% · VaR99 5.06% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-06-09 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -4.63% to +4.91% | -1.58% | ✅ |
| QQQ | -5.62% to +14.29% | -2.00% | ✅ |
| IWM | -6.97% to +11.42% | -1.04% | ✅ |
| EFA | -4.31% to +2.32% | -1.29% | ✅ |
| EEM | -8.23% to +7.59% | -1.76% | ✅ |
| TLT | -3.34% to +2.16% | -0.28% | ✅ |
| HYG | -0.91% to +0.20% | -0.19% | ✅ |
| GLD | -5.08% to +1.77% | -4.15% | ✅ |

![2026-06-10](charts/2026-06-09_scored.png)

</details>

<details>
<summary>✅ <b>2026-06-09</b>: actual -0.24% · range -3.85% to +4.28% · VaR99 5.01% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-06-08 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -4.76% to +5.25% | -0.29% | ✅ |
| QQQ | -6.05% to +15.09% | -1.15% | ✅ |
| IWM | -6.86% to +11.79% | +0.32% | ✅ |
| EFA | -4.53% to +2.25% | +0.02% | ✅ |
| EEM | -8.44% to +7.54% | +0.11% | ✅ |
| TLT | -3.32% to +1.93% | +0.59% | ✅ |
| HYG | -0.95% to +0.20% | +0.10% | ✅ |
| GLD | -4.87% to +1.80% | -1.63% | ✅ |

![2026-06-09](charts/2026-06-08_scored.png)

</details>

<details>
<summary>✅ <b>2026-06-08</b>: actual +0.62% · range -4.05% to +4.52% · VaR99 5.51% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-06-05 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -5.24% to +5.70% | +0.23% | ✅ |
| QQQ | -6.16% to +15.43% | +1.56% | ✅ |
| IWM | -7.42% to +12.58% | +0.87% | ✅ |
| EFA | -4.73% to +2.48% | +0.61% | ✅ |
| EEM | -9.01% to +8.18% | +1.80% | ✅ |
| TLT | -3.33% to +2.07% | -0.52% | ✅ |
| HYG | -1.00% to +0.20% | +0.14% | ✅ |
| GLD | -5.11% to +1.80% | +0.26% | ✅ |

![2026-06-08](charts/2026-06-05_scored.png)

</details>

<details>
<summary>✅ <b>2026-06-05</b>: actual -3.09% · range -3.13% to +1.77% · VaR99 3.57% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-06-04 close. 5/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.95% to +3.07% | -2.58% | ✅ |
| QQQ | -4.02% to +7.19% | -4.80% | ❌ |
| IWM | -6.39% to +6.85% | -3.55% | ✅ |
| EFA | -4.48% to +0.10% | -2.56% | ✅ |
| EEM | -5.57% to +3.69% | -6.53% | ❌ |
| TLT | -2.98% to +1.24% | -0.51% | ✅ |
| HYG | -1.28% to -0.14% | -0.50% | ✅ |
| GLD | -3.56% to +1.13% | -3.65% | ❌ |

![2026-06-05](charts/2026-06-04_scored.png)

</details>

<details>
<summary>✅ <b>2026-06-04</b>: actual +0.28% · range -3.14% to +1.77% · VaR99 3.62% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-06-03 close. 6/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.99% to +3.05% | +0.38% | ✅ |
| QQQ | -4.14% to +7.34% | -0.48% | ✅ |
| IWM | -6.07% to +6.55% | +1.51% | ✅ |
| EFA | -4.56% to +0.05% | +0.80% | ❌ |
| EEM | -5.72% to +3.68% | -1.17% | ✅ |
| TLT | -2.94% to +1.32% | +0.22% | ✅ |
| HYG | -1.22% to -0.11% | +0.19% | ❌ |
| GLD | -3.51% to +1.16% | +0.83% | ✅ |

![2026-06-04](charts/2026-06-03_scored.png)

</details>

<details>
<summary>✅ <b>2026-06-03</b>: actual -0.76% · range -3.27% to +1.70% · VaR99 3.77% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-06-02 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.91% to +3.04% | -0.70% | ✅ |
| QQQ | -4.40% to +8.01% | -0.26% | ✅ |
| IWM | -6.49% to +6.10% | -1.37% | ✅ |
| EFA | -4.78% to -0.42% | -0.86% | ✅ |
| EEM | -5.94% to +4.26% | -1.24% | ✅ |
| TLT | -3.07% to +1.21% | -0.40% | ✅ |
| HYG | -1.36% to -0.13% | -0.28% | ✅ |
| GLD | -3.89% to +1.00% | -0.99% | ✅ |

![2026-06-03](charts/2026-06-02_scored.png)

</details>

<details>
<summary>✅ <b>2026-06-02</b>: actual +0.44% · range -3.03% to +1.76% · VaR99 3.51% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-06-01 close. 6/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.77% to +3.03% | +0.14% | ✅ |
| QQQ | -4.00% to +8.47% | +0.46% | ✅ |
| IWM | -5.67% to +6.22% | +0.93% | ✅ |
| EFA | -4.40% to -0.31% | +0.56% | ❌ |
| EEM | -5.48% to +3.79% | +1.03% | ✅ |
| TLT | -3.23% to +1.38% | +0.21% | ✅ |
| HYG | -1.15% to -0.02% | +0.08% | ❌ |
| GLD | -3.69% to +0.81% | +0.17% | ✅ |

![2026-06-02](charts/2026-06-01_scored.png)

</details>

<details>
<summary>✅ <b>2026-06-01</b>: actual +0.09% · range -3.13% to +1.83% · VaR99 3.63% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-05-29 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.90% to +3.23% | +0.27% | ✅ |
| QQQ | -4.21% to +8.93% | +0.60% | ✅ |
| IWM | -6.03% to +6.55% | -0.50% | ✅ |
| EFA | -4.65% to -0.35% | -0.34% | ❌ |
| EEM | -5.36% to +3.76% | +2.16% | ✅ |
| TLT | -3.36% to +1.39% | +0.05% | ✅ |
| HYG | -1.22% to -0.05% | -0.08% | ✅ |
| GLD | -3.65% to +0.88% | -1.40% | ✅ |

![2026-06-01](charts/2026-05-29_scored.png)

</details>

<details>
<summary>✅ <b>2026-05-29</b>: actual +0.17% · range -3.21% to +1.92% · VaR99 3.75% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-05-28 close. 5/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.98% to +3.35% | +0.25% | ✅ |
| QQQ | -4.26% to +9.35% | +0.37% | ✅ |
| IWM | -6.10% to +6.75% | -0.55% | ✅ |
| EFA | -4.86% to -0.41% | +0.11% | ❌ |
| EEM | -5.48% to +3.90% | -0.01% | ✅ |
| TLT | -3.40% to +1.44% | +0.02% | ✅ |
| HYG | -1.24% to -0.03% | +0.10% | ❌ |
| GLD | -3.76% to +0.73% | +1.05% | ❌ |

![2026-05-29](charts/2026-05-28_scored.png)

</details>

<details>
<summary>✅ <b>2026-05-28</b>: actual +0.49% · range -3.09% to +1.98% · VaR99 3.64% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-05-27 close. 5/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.78% to +3.42% | +0.55% | ✅ |
| QQQ | -3.92% to +10.08% | +0.84% | ✅ |
| IWM | -5.82% to +7.08% | +0.57% | ✅ |
| EFA | -4.71% to -0.47% | -0.08% | ❌ |
| EEM | -5.33% to +3.93% | +0.32% | ✅ |
| TLT | -3.68% to +1.50% | +0.52% | ✅ |
| HYG | -1.13% to +0.06% | +0.12% | ❌ |
| GLD | -3.79% to +0.64% | +1.05% | ❌ |

![2026-05-28](charts/2026-05-27_scored.png)

</details>

<details>
<summary>✅ <b>2026-05-27</b>: actual -0.21% · range -3.12% to +2.20% · VaR99 3.71% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-05-26 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.93% to +3.56% | -0.02% | ✅ |
| QQQ | -4.08% to +10.31% | -0.11% | ✅ |
| IWM | -5.83% to +7.76% | -0.05% | ✅ |
| EFA | -4.80% to -0.16% | -0.34% | ✅ |
| EEM | -5.44% to +3.92% | -0.01% | ✅ |
| TLT | -3.66% to +1.67% | +0.24% | ✅ |
| HYG | -1.13% to +0.10% | -0.06% | ✅ |
| GLD | -3.67% to +0.73% | -1.33% | ✅ |

![2026-05-27](charts/2026-05-26_scored.png)

</details>

<details>
<summary>✅ <b>2026-05-26</b>: actual +1.27% · range -3.14% to +2.06% · VaR99 3.70% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-05-22 close. 5/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.18% to +3.40% | +0.66% | ✅ |
| QQQ | -4.15% to +8.72% | +1.78% | ✅ |
| IWM | -5.85% to +7.39% | +1.89% | ✅ |
| EFA | -5.00% to +0.31% | +1.11% | ❌ |
| EEM | -5.14% to +3.55% | +3.83% | ❌ |
| TLT | -3.31% to +1.63% | +0.50% | ✅ |
| HYG | -1.16% to +0.04% | +0.34% | ❌ |
| GLD | -3.81% to +1.04% | +0.04% | ✅ |

![2026-05-26](charts/2026-05-22_scored.png)

</details>

<details>
<summary>✅ <b>2026-05-22</b>: actual +0.14% · range -3.06% to +2.49% · VaR99 3.85% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-05-21 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.28% to +3.61% | +0.39% | ✅ |
| QQQ | -4.16% to +8.98% | +0.42% | ✅ |
| IWM | -5.66% to +8.80% | +0.93% | ✅ |
| EFA | -4.87% to +1.51% | -0.20% | ✅ |
| EEM | -5.55% to +4.16% | -0.23% | ✅ |
| TLT | -3.48% to +1.84% | +0.55% | ✅ |
| HYG | -1.12% to +0.18% | +0.01% | ✅ |
| GLD | -4.20% to +1.43% | -0.76% | ✅ |

![2026-05-22](charts/2026-05-21_scored.png)

</details>

<details>
<summary>✅ <b>2026-05-21</b>: actual +0.38% · range -3.16% to +2.66% · VaR99 3.82% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-05-20 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.49% to +3.85% | +0.20% | ✅ |
| QQQ | -4.27% to +9.42% | +0.19% | ✅ |
| IWM | -5.77% to +9.13% | +0.94% | ✅ |
| EFA | -4.93% to +1.69% | +0.55% | ✅ |
| EEM | -5.78% to +4.51% | +0.87% | ✅ |
| TLT | -3.50% to +1.90% | +0.37% | ✅ |
| HYG | -1.17% to +0.17% | +0.05% | ✅ |
| GLD | -4.32% to +1.54% | -0.10% | ✅ |

![2026-05-21](charts/2026-05-20_scored.png)

</details>

<details>
<summary>✅ <b>2026-05-20</b>: actual +1.49% · range -3.14% to +2.46% · VaR99 3.92% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-05-19 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.48% to +3.57% | +1.02% | ✅ |
| QQQ | -4.26% to +8.47% | +1.66% | ✅ |
| IWM | -5.39% to +8.04% | +2.52% | ✅ |
| EFA | -4.86% to +1.91% | +1.67% | ✅ |
| EEM | -6.31% to +5.14% | +1.87% | ✅ |
| TLT | -3.19% to +2.00% | +1.07% | ✅ |
| HYG | -1.06% to +0.09% | +0.64% | ❌ |
| GLD | -4.67% to +1.73% | +1.43% | ✅ |

![2026-05-20](charts/2026-05-19_scored.png)

</details>

<details>
<summary>✅ <b>2026-05-19</b>: actual -0.84% · range -3.15% to +2.53% · VaR99 3.81% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-05-18 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.45% to +3.56% | -0.67% | ✅ |
| QQQ | -4.41% to +8.72% | -0.62% | ✅ |
| IWM | -5.39% to +8.07% | -1.08% | ✅ |
| EFA | -4.99% to +2.05% | -0.72% | ✅ |
| EEM | -6.26% to +5.30% | -1.09% | ✅ |
| TLT | -3.21% to +1.87% | -0.65% | ✅ |
| HYG | -1.03% to +0.12% | -0.24% | ✅ |
| GLD | -4.64% to +1.77% | -1.66% | ✅ |

![2026-05-19](charts/2026-05-18_scored.png)

</details>

<details>
<summary>✅ <b>2026-05-18</b>: actual -0.01% · range -3.27% to +2.66% · VaR99 4.10% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-05-15 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.72% to +3.79% | -0.07% | ✅ |
| QQQ | -4.50% to +9.18% | -0.43% | ✅ |
| IWM | -5.59% to +8.36% | -0.59% | ✅ |
| EFA | -5.10% to +2.06% | +0.92% | ✅ |
| EEM | -6.53% to +5.53% | -0.15% | ✅ |
| TLT | -3.26% to +1.92% | -0.12% | ✅ |
| HYG | -1.08% to +0.10% | +0.10% | ❌ |
| GLD | -4.64% to +1.87% | +0.27% | ✅ |

![2026-05-18](charts/2026-05-15_scored.png)

</details>

<details>
<summary>✅ <b>2026-05-15</b>: actual -1.82% · range -3.05% to +1.94% · VaR99 3.69% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-05-14 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.09% to +3.22% | -1.20% | ✅ |
| QQQ | -4.41% to +8.94% | -1.51% | ✅ |
| IWM | -4.74% to +5.65% | -2.41% | ✅ |
| EFA | -5.16% to +0.45% | -1.68% | ✅ |
| EEM | -5.33% to +3.85% | -3.43% | ✅ |
| TLT | -2.83% to +1.42% | -1.48% | ✅ |
| HYG | -0.96% to +0.07% | -0.49% | ✅ |
| GLD | -3.92% to +1.16% | -2.32% | ✅ |

![2026-05-15](charts/2026-05-14_scored.png)

</details>

<details>
<summary>✅ <b>2026-05-14</b>: actual +0.17% · range -3.07% to +2.15% · VaR99 3.69% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-05-13 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.03% to +3.16% | +0.79% | ✅ |
| QQQ | -4.55% to +9.11% | +0.71% | ✅ |
| IWM | -4.79% to +6.26% | +0.63% | ✅ |
| EFA | -5.29% to +1.08% | -0.36% | ✅ |
| EEM | -5.73% to +4.14% | +0.25% | ✅ |
| TLT | -2.89% to +1.51% | +0.14% | ✅ |
| HYG | -0.97% to +0.07% | -0.08% | ✅ |
| GLD | -4.01% to +1.42% | -0.76% | ✅ |

![2026-05-14](charts/2026-05-13_scored.png)

</details>

<details>
<summary>✅ <b>2026-05-13</b>: actual +0.46% · range -2.81% to +2.16% · VaR99 3.49% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-05-12 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.74% to +3.18% | +0.56% | ✅ |
| QQQ | -4.03% to +9.84% | +1.06% | ✅ |
| IWM | -4.33% to +6.50% | +0.04% | ✅ |
| EFA | -4.83% to +0.78% | +0.67% | ✅ |
| EEM | -4.96% to +3.82% | +2.11% | ✅ |
| TLT | -3.14% to +1.67% | -0.22% | ✅ |
| HYG | -0.81% to +0.19% | +0.05% | ✅ |
| GLD | -4.08% to +1.08% | -0.56% | ✅ |

![2026-05-13](charts/2026-05-12_scored.png)

</details>

<details>
<summary>✅ <b>2026-05-12</b>: actual -0.85% · range -2.72% to +1.96% · VaR99 3.30% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-05-11 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.68% to +3.56% | -0.15% | ✅ |
| QQQ | -3.64% to +11.31% | -0.85% | ✅ |
| IWM | -4.37% to +6.15% | -0.97% | ✅ |
| EFA | -4.90% to -0.10% | -0.58% | ✅ |
| EEM | -3.99% to +3.27% | -3.05% | ✅ |
| TLT | -3.48% to +1.54% | -0.67% | ✅ |
| HYG | -0.87% to +0.20% | -0.14% | ✅ |
| GLD | -4.25% to +0.70% | -0.40% | ✅ |

![2026-05-12](charts/2026-05-11_scored.png)

</details>

<details>
<summary>✅ <b>2026-05-11</b>: actual +0.00% · range -2.74% to +2.17% · VaR99 3.38% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-05-08 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.78% to +3.61% | +0.23% | ✅ |
| QQQ | -3.80% to +11.42% | +0.29% | ✅ |
| IWM | -4.32% to +6.51% | +0.41% | ✅ |
| EFA | -4.99% to +0.34% | -0.21% | ✅ |
| EEM | -4.20% to +3.44% | -0.07% | ✅ |
| TLT | -3.35% to +1.56% | -0.60% | ✅ |
| HYG | -0.81% to +0.22% | -0.20% | ✅ |
| GLD | -4.16% to +0.89% | +0.20% | ✅ |

![2026-05-11](charts/2026-05-08_scored.png)

</details>

<details>
<summary>✅ <b>2026-05-08</b>: actual +1.03% · range -2.81% to +2.06% · VaR99 3.40% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-05-07 close. 6/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.86% to +3.46% | +0.83% | ✅ |
| QQQ | -3.54% to +9.32% | +2.34% | ✅ |
| IWM | -4.55% to +6.81% | +0.68% | ✅ |
| EFA | -5.23% to +0.72% | +1.04% | ❌ |
| EEM | -4.28% to +3.50% | +2.03% | ✅ |
| TLT | -3.13% to +1.61% | +0.50% | ✅ |
| HYG | -0.79% to +0.22% | +0.35% | ❌ |
| GLD | -4.38% to +1.09% | +0.48% | ✅ |

![2026-05-08](charts/2026-05-07_scored.png)

</details>

<details>
<summary>✅ <b>2026-05-07</b>: actual -0.74% · range -2.68% to +1.87% · VaR99 3.26% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-05-06 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.69% to +3.86% | -0.31% | ✅ |
| QQQ | -3.18% to +11.26% | -0.12% | ✅ |
| IWM | -4.30% to +6.04% | -1.58% | ✅ |
| EFA | -4.82% to -0.17% | -1.83% | ✅ |
| EEM | -3.97% to +3.28% | -1.33% | ✅ |
| TLT | -3.55% to +1.50% | -0.50% | ✅ |
| HYG | -0.80% to +0.21% | -0.37% | ✅ |
| GLD | -4.67% to +0.62% | +0.17% | ✅ |

![2026-05-07](charts/2026-05-06_scored.png)

</details>

<details>
<summary>🔼 <b>2026-05-06</b>: actual +1.87% · range -2.68% to +1.80% · VaR99 3.27% · backfill</summary>

**Wrong side up: gained more than the 95th percentile (no loss risk).** Forecast made after the 2026-05-05 close. 5/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.76% to +3.06% | +1.39% | ✅ |
| QQQ | -3.52% to +8.39% | +2.08% | ✅ |
| IWM | -4.63% to +6.12% | +1.50% | ✅ |
| EFA | -4.61% to +0.56% | +2.71% | ❌ |
| EEM | -4.04% to +3.21% | +3.20% | ✅ |
| TLT | -2.96% to +1.53% | +0.76% | ✅ |
| HYG | -0.81% to +0.19% | +0.30% | ❌ |
| GLD | -4.28% to +1.20% | +3.03% | ❌ |

![2026-05-06](charts/2026-05-05_scored.png)

</details>

<details>
<summary>✅ <b>2026-05-05</b>: actual +1.09% · range -2.78% to +1.88% · VaR99 3.35% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-05-04 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.96% to +3.01% | +0.80% | ✅ |
| QQQ | -3.88% to +7.56% | +1.30% | ✅ |
| IWM | -4.60% to +6.29% | +1.68% | ✅ |
| EFA | -4.83% to +1.42% | +1.33% | ✅ |
| EEM | -4.32% to +3.38% | +2.03% | ✅ |
| TLT | -2.74% to +1.52% | +0.55% | ✅ |
| HYG | -0.93% to +0.12% | +0.15% | ❌ |
| GLD | -4.45% to +1.62% | +0.86% | ✅ |

![2026-05-05](charts/2026-05-04_scored.png)

</details>

<details>
<summary>✅ <b>2026-05-04</b>: actual -0.69% · range -2.79% to +1.91% · VaR99 3.36% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-05-01 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.01% to +3.09% | -0.37% | ✅ |
| QQQ | -3.95% to +8.02% | -0.19% | ✅ |
| IWM | -4.73% to +6.21% | -0.50% | ✅ |
| EFA | -4.74% to +1.07% | -1.37% | ✅ |
| EEM | -4.35% to +3.41% | -0.05% | ✅ |
| TLT | -2.71% to +1.48% | -0.76% | ✅ |
| HYG | -0.90% to +0.16% | -0.32% | ✅ |
| GLD | -4.25% to +1.52% | -2.00% | ✅ |

![2026-05-04](charts/2026-05-01_scored.png)

</details>

<details>
<summary>✅ <b>2026-05-01</b>: actual +0.26% · range -2.82% to +1.96% · VaR99 3.45% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-04-30 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.08% to +3.25% | +0.28% | ✅ |
| QQQ | -3.84% to +8.35% | +0.96% | ✅ |
| IWM | -4.70% to +6.40% | +0.47% | ✅ |
| EFA | -4.82% to +0.97% | -0.22% | ✅ |
| EEM | -4.51% to +3.53% | +0.22% | ✅ |
| TLT | -2.80% to +1.53% | +0.36% | ✅ |
| HYG | -0.84% to +0.19% | +0.12% | ✅ |
| GLD | -4.43% to +1.34% | -0.11% | ✅ |

![2026-05-01](charts/2026-04-30_scored.png)

</details>

<details>
<summary>✅ <b>2026-04-30</b>: actual +1.28% · range -2.77% to +1.94% · VaR99 3.35% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-04-29 close. 6/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.17% to +3.04% | +0.99% | ✅ |
| QQQ | -4.30% to +7.72% | +0.93% | ✅ |
| IWM | -4.50% to +5.91% | +2.16% | ✅ |
| EFA | -4.30% to +1.57% | +2.39% | ❌ |
| EEM | -4.69% to +4.11% | +2.07% | ✅ |
| TLT | -2.54% to +1.52% | -0.09% | ✅ |
| HYG | -0.97% to +0.08% | +0.31% | ❌ |
| GLD | -4.80% to +1.81% | +1.50% | ✅ |

![2026-04-30](charts/2026-04-29_scored.png)

</details>

<details>
<summary>✅ <b>2026-04-29</b>: actual -0.47% · range -2.74% to +1.93% · VaR99 3.38% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-04-28 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.11% to +3.03% | -0.02% | ✅ |
| QQQ | -4.16% to +8.18% | +0.61% | ✅ |
| IWM | -4.25% to +5.70% | -0.67% | ✅ |
| EFA | -4.08% to +1.10% | -1.02% | ✅ |
| EEM | -4.50% to +3.73% | -0.48% | ✅ |
| TLT | -2.51% to +1.53% | -0.78% | ✅ |
| HYG | -0.76% to +0.18% | -0.34% | ✅ |
| GLD | -4.51% to +1.58% | -1.07% | ✅ |

![2026-04-29](charts/2026-04-28_scored.png)

</details>

<details>
<summary>✅ <b>2026-04-28</b>: actual -0.75% · range -2.63% to +2.03% · VaR99 3.33% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-04-27 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.17% to +3.18% | -0.49% | ✅ |
| QQQ | -4.00% to +8.41% | -1.01% | ✅ |
| IWM | -4.05% to +5.97% | -1.17% | ✅ |
| EFA | -4.13% to +1.44% | -0.41% | ✅ |
| EEM | -4.55% to +3.89% | -1.02% | ✅ |
| TLT | -2.68% to +1.61% | +0.10% | ✅ |
| HYG | -0.74% to +0.24% | -0.14% | ✅ |
| GLD | -4.49% to +1.76% | -1.86% | ✅ |

![2026-04-28](charts/2026-04-27_scored.png)

</details>

<details>
<summary>✅ <b>2026-04-27</b>: actual -0.17% · range -2.85% to +2.19% · VaR99 3.50% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-04-24 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.47% to +3.43% | +0.17% | ✅ |
| QQQ | -4.38% to +8.90% | +0.05% | ✅ |
| IWM | -4.42% to +6.25% | +0.18% | ✅ |
| EFA | -4.47% to +1.52% | -0.38% | ✅ |
| EEM | -4.90% to +4.09% | -0.16% | ✅ |
| TLT | -2.69% to +1.65% | -0.50% | ✅ |
| HYG | -0.80% to +0.22% | +0.04% | ✅ |
| GLD | -4.75% to +1.82% | -0.78% | ✅ |

![2026-04-27](charts/2026-04-24_scored.png)

</details>

<details>
<summary>✅ <b>2026-04-24</b>: actual +0.84% · range -2.57% to +2.11% · VaR99 3.22% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-04-23 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.15% to +3.28% | +0.77% | ✅ |
| QQQ | -3.61% to +8.21% | +1.91% | ✅ |
| IWM | -3.97% to +6.50% | +0.41% | ✅ |
| EFA | -4.24% to +1.57% | +0.52% | ✅ |
| EEM | -4.19% to +3.93% | +2.23% | ✅ |
| TLT | -2.67% to +1.70% | +0.18% | ✅ |
| HYG | -0.67% to +0.29% | +0.14% | ✅ |
| GLD | -4.78% to +1.74% | +0.51% | ✅ |

![2026-04-24](charts/2026-04-23_scored.png)

</details>

<details>
<summary>✅ <b>2026-04-23</b>: actual -0.62% · range -2.70% to +2.11% · VaR99 3.39% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-04-22 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.36% to +3.45% | -0.39% | ✅ |
| QQQ | -3.78% to +8.71% | -0.56% | ✅ |
| IWM | -4.31% to +6.50% | -0.35% | ✅ |
| EFA | -4.50% to +1.26% | -0.72% | ✅ |
| EEM | -4.17% to +3.71% | -1.63% | ✅ |
| TLT | -2.76% to +1.67% | -0.22% | ✅ |
| HYG | -0.70% to +0.31% | -0.16% | ✅ |
| GLD | -4.71% to +1.65% | -0.97% | ✅ |

![2026-04-23](charts/2026-04-22_scored.png)

</details>

<details>
<summary>✅ <b>2026-04-22</b>: actual +0.90% · range -2.83% to +2.16% · VaR99 3.48% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-04-21 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.46% to +3.39% | +1.01% | ✅ |
| QQQ | -3.84% to +7.99% | +1.67% | ✅ |
| IWM | -4.52% to +6.84% | +0.72% | ✅ |
| EFA | -4.86% to +1.64% | +0.33% | ✅ |
| EEM | -4.41% to +4.00% | +1.82% | ✅ |
| TLT | -2.63% to +1.78% | +0.20% | ✅ |
| HYG | -0.82% to +0.27% | +0.16% | ✅ |
| GLD | -4.97% to +1.74% | +1.32% | ✅ |

![2026-04-22](charts/2026-04-21_scored.png)

</details>

<details>
<summary>✅ <b>2026-04-21</b>: actual -1.17% · range -2.87% to +1.88% · VaR99 3.47% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-04-20 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.29% to +3.69% | -0.65% | ✅ |
| QQQ | -3.63% to +9.38% | -0.38% | ✅ |
| IWM | -4.79% to +6.09% | -1.02% | ✅ |
| EFA | -4.46% to +0.36% | -2.19% | ✅ |
| EEM | -4.18% to +3.68% | -1.47% | ✅ |
| TLT | -2.99% to +1.64% | -0.55% | ✅ |
| HYG | -0.82% to +0.28% | -0.26% | ✅ |
| GLD | -4.73% to +1.28% | -2.83% | ✅ |

![2026-04-21](charts/2026-04-20_scored.png)

</details>

<details>
<summary>✅ <b>2026-04-20</b>: actual -0.25% · range -2.87% to +1.81% · VaR99 3.52% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-04-17 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.32% to +4.08% | -0.20% | ✅ |
| QQQ | -3.59% to +10.40% | -0.32% | ✅ |
| IWM | -4.93% to +6.06% | +0.57% | ✅ |
| EFA | -4.64% to +0.26% | -0.39% | ✅ |
| EEM | -4.10% to +3.68% | -0.72% | ✅ |
| TLT | -3.16% to +1.61% | -0.02% | ✅ |
| HYG | -0.89% to +0.28% | -0.09% | ✅ |
| GLD | -5.04% to +1.04% | -0.86% | ✅ |

![2026-04-20](charts/2026-04-17_scored.png)

</details>

<details>
<summary>✅ <b>2026-04-17</b>: actual +1.31% · range -3.15% to +1.91% · VaR99 3.78% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-04-16 close. 5/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.64% to +3.78% | +1.21% | ✅ |
| QQQ | -4.18% to +9.21% | +1.31% | ✅ |
| IWM | -4.94% to +5.76% | +2.16% | ✅ |
| EFA | -5.03% to +0.30% | +1.27% | ❌ |
| EEM | -4.52% to +4.09% | +1.91% | ✅ |
| TLT | -2.66% to +1.57% | +0.92% | ✅ |
| HYG | -0.97% to +0.24% | +0.37% | ❌ |
| GLD | -4.92% to +1.30% | +1.33% | ❌ |

![2026-04-17](charts/2026-04-16_scored.png)

</details>

<details>
<summary>✅ <b>2026-04-16</b>: actual +0.02% · range -3.27% to +1.98% · VaR99 3.92% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-04-15 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.87% to +4.05% | +0.25% | ✅ |
| QQQ | -4.31% to +9.79% | +0.48% | ✅ |
| IWM | -5.14% to +6.02% | +0.21% | ✅ |
| EFA | -5.31% to +0.27% | -0.29% | ✅ |
| EEM | -4.59% to +4.28% | +0.40% | ✅ |
| TLT | -2.69% to +1.53% | -0.63% | ✅ |
| HYG | -1.02% to +0.25% | -0.14% | ✅ |
| GLD | -5.11% to +1.20% | -0.09% | ✅ |

![2026-04-16](charts/2026-04-15_scored.png)

</details>

<details>
<summary>✅ <b>2026-04-15</b>: actual +0.07% · range -2.62% to +1.91% · VaR99 3.36% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-04-14 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.94% to +4.30% | +0.79% | ✅ |
| QQQ | -3.00% to +11.79% | +1.40% | ✅ |
| IWM | -4.25% to +6.04% | +0.25% | ✅ |
| EFA | -4.19% to +0.55% | -0.32% | ✅ |
| EEM | -3.92% to +3.62% | -0.06% | ✅ |
| TLT | -3.25% to +1.65% | -0.44% | ✅ |
| HYG | -0.93% to +0.40% | -0.05% | ✅ |
| GLD | -5.17% to +0.85% | -1.04% | ✅ |

![2026-04-15](charts/2026-04-14_scored.png)

</details>

<details>
<summary>✅ <b>2026-04-14</b>: actual +1.27% · range -2.72% to +2.08% · VaR99 3.54% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-04-13 close. 6/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.19% to +4.12% | +1.22% | ✅ |
| QQQ | -3.19% to +10.44% | +1.82% | ✅ |
| IWM | -4.26% to +6.59% | +1.38% | ✅ |
| EFA | -4.49% to +0.70% | +0.81% | ❌ |
| EEM | -4.11% to +3.97% | +1.92% | ✅ |
| TLT | -2.97% to +1.74% | +0.53% | ✅ |
| HYG | -0.88% to +0.40% | +0.30% | ✅ |
| GLD | -5.12% to +1.06% | +2.23% | ❌ |

![2026-04-14](charts/2026-04-13_scored.png)

</details>

<details>
<summary>✅ <b>2026-04-13</b>: actual +0.65% · range -2.78% to +2.19% · VaR99 3.60% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-04-10 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.24% to +4.14% | +0.98% | ✅ |
| QQQ | -3.36% to +10.31% | +1.03% | ✅ |
| IWM | -4.19% to +6.67% | +1.44% | ✅ |
| EFA | -4.63% to +0.87% | +0.62% | ✅ |
| EEM | -4.33% to +4.33% | +0.84% | ✅ |
| TLT | -2.89% to +1.82% | +0.30% | ✅ |
| HYG | -0.86% to +0.41% | +0.38% | ✅ |
| GLD | -5.07% to +1.05% | -0.40% | ✅ |

![2026-04-13](charts/2026-04-10_scored.png)

</details>

<details>
<summary>✅ <b>2026-04-10</b>: actual -0.04% · range -2.86% to +2.40% · VaR99 3.65% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-04-09 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.45% to +4.40% | -0.07% | ✅ |
| QQQ | -3.51% to +10.83% | +0.14% | ✅ |
| IWM | -4.29% to +7.25% | -0.25% | ✅ |
| EFA | -4.89% to +0.90% | +0.23% | ✅ |
| EEM | -4.36% to +4.53% | +0.46% | ✅ |
| TLT | -2.95% to +1.79% | -0.24% | ✅ |
| HYG | -0.84% to +0.44% | -0.40% | ✅ |
| GLD | -5.22% to +1.29% | -0.18% | ✅ |

![2026-04-10](charts/2026-04-09_scored.png)

</details>

<details>
<summary>✅ <b>2026-04-09</b>: actual +0.25% · range -3.04% to +2.43% · VaR99 3.89% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-04-08 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.62% to +4.75% | +0.58% | ✅ |
| QQQ | -3.59% to +11.80% | +0.68% | ✅ |
| IWM | -4.56% to +7.33% | +0.57% | ✅ |
| EFA | -5.14% to +0.76% | -0.23% | ✅ |
| EEM | -4.78% to +4.53% | -0.26% | ✅ |
| TLT | -3.05% to +1.88% | -0.25% | ✅ |
| HYG | -0.94% to +0.45% | +0.11% | ✅ |
| GLD | -5.48% to +1.15% | +0.78% | ✅ |

![2026-04-09](charts/2026-04-08_scored.png)

</details>

<details>
<summary>🔼 <b>2026-04-08</b>: actual +2.43% · range -2.43% to +1.87% · VaR99 3.19% · backfill</summary>

**Wrong side up: gained more than the 95th percentile (no loss risk).** Forecast made after the 2026-04-07 close. 5/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.79% to +3.78% | +2.55% | ✅ |
| QQQ | -2.92% to +9.80% | +2.97% | ✅ |
| IWM | -3.66% to +6.37% | +2.99% | ✅ |
| EFA | -3.66% to +0.90% | +3.90% | ❌ |
| EEM | -3.55% to +3.64% | +5.46% | ❌ |
| TLT | -2.96% to +1.93% | +0.32% | ✅ |
| HYG | -0.92% to +0.43% | +0.59% | ❌ |
| GLD | -5.76% to +0.87% | +0.63% | ✅ |

![2026-04-08](charts/2026-04-07_scored.png)

</details>

<details>
<summary>✅ <b>2026-04-07</b>: actual +0.18% · range -2.50% to +2.10% · VaR99 3.17% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-04-06 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.96% to +3.96% | +0.04% | ✅ |
| QQQ | -3.07% to +10.06% | +0.02% | ✅ |
| IWM | -3.76% to +6.85% | +0.22% | ✅ |
| EFA | -3.72% to +0.85% | -0.14% | ✅ |
| EEM | -3.58% to +3.82% | +0.35% | ✅ |
| TLT | -2.95% to +1.95% | -0.01% | ✅ |
| HYG | -0.92% to +0.47% | +0.03% | ✅ |
| GLD | -5.71% to +0.96% | +0.97% | ❌ |

![2026-04-07](charts/2026-04-06_scored.png)

</details>

<details>
<summary>✅ <b>2026-04-06</b>: actual +0.32% · range -2.62% to +2.41% · VaR99 3.50% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-04-02 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.35% to +4.09% | +0.47% | ✅ |
| QQQ | -3.43% to +10.19% | +0.60% | ✅ |
| IWM | -3.84% to +7.58% | +0.43% | ✅ |
| EFA | -3.99% to +1.40% | +0.50% | ✅ |
| EEM | -3.98% to +4.08% | +0.92% | ✅ |
| TLT | -2.91% to +2.13% | -0.16% | ✅ |
| HYG | -0.86% to +0.54% | +0.18% | ✅ |
| GLD | -6.07% to +1.15% | -0.41% | ✅ |

![2026-04-06](charts/2026-04-02_scored.png)

</details>

<details>
<summary>✅ <b>2026-04-02</b>: actual -0.24% · range -2.52% to +2.98% · VaR99 3.38% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-04-01 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.54% to +4.46% | +0.09% | ✅ |
| QQQ | -3.59% to +10.77% | +0.11% | ✅ |
| IWM | -3.65% to +9.16% | +0.69% | ✅ |
| EFA | -3.89% to +2.72% | -0.62% | ✅ |
| EEM | -3.87% to +4.80% | -1.12% | ✅ |
| TLT | -3.09% to +2.19% | +0.61% | ✅ |
| HYG | -0.69% to +0.64% | +0.24% | ✅ |
| GLD | -6.52% to +1.75% | -1.92% | ✅ |

![2026-04-02](charts/2026-04-01_scored.png)

</details>

<details>
<summary>✅ <b>2026-04-01</b>: actual +0.85% · range -2.72% to +3.09% · VaR99 3.57% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-03-31 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.81% to +4.72% | +0.75% | ✅ |
| QQQ | -3.78% to +11.19% | +1.24% | ✅ |
| IWM | -3.91% to +9.54% | +0.63% | ✅ |
| EFA | -3.90% to +2.62% | +1.52% | ✅ |
| EEM | -4.29% to +4.90% | +0.77% | ✅ |
| TLT | -3.14% to +2.25% | -0.10% | ✅ |
| HYG | -0.70% to +0.64% | +0.25% | ✅ |
| GLD | -6.64% to +1.56% | +1.75% | ❌ |

![2026-04-01](charts/2026-03-31_scored.png)

</details>

<details>
<summary>🔼 <b>2026-03-31</b>: actual +2.68% · range -2.41% to +2.39% · VaR99 3.48% · backfill</summary>

**Wrong side up: gained more than the 95th percentile (no loss risk).** Forecast made after the 2026-03-30 close. 5/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.43% to +3.37% | +2.91% | ✅ |
| QQQ | -3.19% to +7.68% | +3.39% | ✅ |
| IWM | -4.08% to +8.34% | +3.50% | ✅ |
| EFA | -3.73% to +3.20% | +3.25% | ❌ |
| EEM | -4.25% to +5.98% | +3.73% | ✅ |
| TLT | -2.77% to +2.34% | -0.10% | ✅ |
| HYG | -0.81% to +0.61% | +0.95% | ❌ |
| GLD | -7.74% to +1.77% | +3.79% | ❌ |

![2026-03-31](charts/2026-03-30_scored.png)

</details>

<details>
<summary>✅ <b>2026-03-30</b>: actual -0.21% · range -2.51% to +2.56% · VaR99 3.31% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-03-27 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.37% to +3.70% | -0.33% | ✅ |
| QQQ | -3.42% to +8.55% | -0.76% | ✅ |
| IWM | -3.47% to +8.13% | -1.44% | ✅ |
| EFA | -3.61% to +2.96% | +0.29% | ✅ |
| EEM | -4.43% to +5.84% | -0.82% | ✅ |
| TLT | -2.74% to +2.17% | +1.33% | ✅ |
| HYG | -0.81% to +0.59% | +0.11% | ✅ |
| GLD | -7.45% to +1.47% | -0.03% | ✅ |

![2026-03-30](charts/2026-03-27_scored.png)

</details>

<details>
<summary>✅ <b>2026-03-27</b>: actual -0.51% · range -2.23% to +2.53% · VaR99 3.37% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-03-26 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.17% to +3.46% | -1.71% | ✅ |
| QQQ | -2.63% to +7.70% | -1.95% | ✅ |
| IWM | -3.87% to +8.67% | -1.75% | ✅ |
| EFA | -3.87% to +3.89% | -0.91% | ✅ |
| EEM | -4.27% to +6.39% | -0.49% | ✅ |
| TLT | -2.98% to +2.38% | -0.55% | ✅ |
| HYG | -0.79% to +0.72% | -0.25% | ✅ |
| GLD | -7.85% to +1.98% | +3.51% | ❌ |

![2026-03-27](charts/2026-03-26_scored.png)

</details>

<details>
<summary>✅ <b>2026-03-26</b>: actual -2.08% · range -2.23% to +2.11% · VaR99 3.11% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-03-25 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.60% to +2.76% | -1.79% | ✅ |
| QQQ | -2.69% to +6.57% | -2.39% | ✅ |
| IWM | -3.44% to +7.44% | -1.74% | ✅ |
| EFA | -3.79% to +3.00% | -2.07% | ✅ |
| EEM | -4.13% to +5.27% | -3.40% | ✅ |
| TLT | -2.87% to +2.13% | -0.84% | ✅ |
| HYG | -0.74% to +0.63% | -0.63% | ✅ |
| GLD | -6.67% to +1.78% | -3.76% | ✅ |

![2026-03-26](charts/2026-03-25_scored.png)

</details>

<details>
<summary>✅ <b>2026-03-25</b>: actual +1.22% · range -2.27% to +2.21% · VaR99 3.48% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-03-24 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.96% to +3.03% | +0.56% | ✅ |
| QQQ | -2.33% to +6.14% | +0.66% | ✅ |
| IWM | -4.50% to +8.41% | +1.22% | ✅ |
| EFA | -4.00% to +4.21% | +1.46% | ✅ |
| EEM | -4.40% to +6.28% | +1.59% | ✅ |
| TLT | -2.93% to +2.50% | +0.97% | ✅ |
| HYG | -0.84% to +0.77% | +0.32% | ✅ |
| GLD | -8.35% to +2.21% | +3.01% | ❌ |

![2026-03-25](charts/2026-03-24_scored.png)

</details>

<details>
<summary>✅ <b>2026-03-24</b>: actual -0.40% · range -2.25% to +2.35% · VaR99 3.32% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-03-23 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.97% to +3.13% | -0.34% | ✅ |
| QQQ | -2.45% to +6.52% | -0.68% | ✅ |
| IWM | -4.17% to +8.54% | +0.54% | ✅ |
| EFA | -3.93% to +4.11% | -0.59% | ✅ |
| EEM | -4.38% to +6.27% | -1.38% | ✅ |
| TLT | -2.92% to +2.36% | -0.44% | ✅ |
| HYG | -0.85% to +0.79% | -0.34% | ✅ |
| GLD | -7.83% to +2.02% | +0.02% | ✅ |

![2026-03-24](charts/2026-03-23_scored.png)

</details>

<details>
<summary>✅ <b>2026-03-23</b>: actual +1.10% · range -2.10% to +2.21% · VaR99 3.05% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-03-20 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.91% to +3.10% | +1.05% | ✅ |
| QQQ | -2.33% to +6.43% | +1.15% | ✅ |
| IWM | -3.95% to +7.95% | +2.16% | ✅ |
| EFA | -3.56% to +3.95% | +2.40% | ✅ |
| EEM | -3.93% to +6.04% | +3.00% | ✅ |
| TLT | -2.88% to +2.39% | +0.65% | ✅ |
| HYG | -0.79% to +0.80% | +0.66% | ✅ |
| GLD | -8.03% to +1.83% | -2.26% | ✅ |

![2026-03-23](charts/2026-03-20_scored.png)

</details>

<details>
<summary>⚠️ <b>2026-03-20</b>: actual -2.23% · range -2.04% to +1.77% · VaR99 2.67% · backfill</summary>

**Wrong: loss exceeded the 95% VaR.** Forecast made after the 2026-03-19 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.66% to +2.52% | -1.43% | ✅ |
| QQQ | -2.56% to +5.67% | -1.85% | ✅ |
| IWM | -3.21% to +6.13% | -2.18% | ✅ |
| EFA | -3.11% to +2.66% | -3.04% | ✅ |
| EEM | -3.63% to +4.98% | -3.44% | ✅ |
| TLT | -2.27% to +1.80% | -1.90% | ✅ |
| HYG | -0.71% to +0.52% | -0.93% | ❌ |
| GLD | -6.58% to +2.11% | -3.06% | ✅ |

![2026-03-20](charts/2026-03-19_scored.png)

</details>

<details>
<summary>✅ <b>2026-03-19</b>: actual -0.40% · range -1.99% to +2.01% · VaR99 2.80% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-03-18 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.87% to +2.83% | -0.25% | ✅ |
| QQQ | -2.31% to +5.90% | -0.32% | ✅ |
| IWM | -3.68% to +6.96% | +0.65% | ✅ |
| EFA | -3.21% to +3.32% | -0.18% | ✅ |
| EEM | -3.86% to +5.40% | +0.10% | ✅ |
| TLT | -2.51% to +1.93% | +0.61% | ✅ |
| HYG | -0.65% to +0.60% | +0.33% | ✅ |
| GLD | -6.89% to +2.14% | -4.12% | ✅ |

![2026-03-19](charts/2026-03-18_scored.png)

</details>

<details>
<summary>✅ <b>2026-03-18</b>: actual -1.55% · range -1.99% to +1.82% · VaR99 2.67% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-03-17 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.49% to +2.40% | -1.40% | ✅ |
| QQQ | -2.59% to +5.70% | -1.39% | ✅ |
| IWM | -3.22% to +6.01% | -1.61% | ✅ |
| EFA | -3.09% to +2.68% | -1.71% | ✅ |
| EEM | -3.78% to +5.00% | -2.03% | ✅ |
| TLT | -2.39% to +1.79% | -0.56% | ✅ |
| HYG | -0.64% to +0.52% | -0.51% | ✅ |
| GLD | -5.69% to +1.95% | -3.16% | ✅ |

![2026-03-18](charts/2026-03-17_scored.png)

</details>

<details>
<summary>✅ <b>2026-03-17</b>: actual +0.35% · range -2.08% to +1.92% · VaR99 2.80% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-03-16 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.70% to +2.56% | +0.26% | ✅ |
| QQQ | -2.74% to +5.87% | +0.49% | ✅ |
| IWM | -3.40% to +6.40% | +0.63% | ✅ |
| EFA | -3.37% to +2.92% | +0.28% | ✅ |
| EEM | -4.00% to +5.34% | +0.63% | ✅ |
| TLT | -2.42% to +1.81% | +0.28% | ✅ |
| HYG | -0.65% to +0.51% | +0.45% | ✅ |
| GLD | -6.14% to +2.14% | -0.25% | ✅ |

![2026-03-17](charts/2026-03-16_scored.png)

</details>

<details>
<summary>✅ <b>2026-03-16</b>: actual +1.09% · range -2.02% to +1.84% · VaR99 2.78% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-03-13 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.74% to +2.49% | +1.02% | ✅ |
| QQQ | -2.67% to +5.63% | +1.12% | ✅ |
| IWM | -3.60% to +6.45% | +0.94% | ✅ |
| EFA | -3.26% to +2.88% | +1.87% | ✅ |
| EEM | -3.89% to +5.24% | +2.78% | ✅ |
| TLT | -2.31% to +1.91% | +0.77% | ✅ |
| HYG | -0.70% to +0.53% | +0.32% | ✅ |
| GLD | -6.52% to +2.23% | -0.09% | ✅ |

![2026-03-16](charts/2026-03-13_scored.png)

</details>

<details>
<summary>✅ <b>2026-03-13</b>: actual -0.62% · range -2.06% to +1.92% · VaR99 2.85% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-03-12 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.81% to +2.52% | -0.57% | ✅ |
| QQQ | -2.71% to +5.81% | -0.59% | ✅ |
| IWM | -3.87% to +6.77% | -0.33% | ✅ |
| EFA | -3.27% to +2.94% | -1.19% | ✅ |
| EEM | -4.02% to +5.44% | -0.26% | ✅ |
| TLT | -2.36% to +1.97% | -0.49% | ✅ |
| HYG | -0.66% to +0.57% | -0.19% | ✅ |
| GLD | -6.65% to +2.52% | -1.29% | ✅ |

![2026-03-13](charts/2026-03-12_scored.png)

</details>

<details>
<summary>✅ <b>2026-03-12</b>: actual -1.62% · range -1.90% to +1.64% · VaR99 2.49% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-03-11 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.25% to +2.17% | -1.52% | ✅ |
| QQQ | -2.57% to +5.38% | -1.72% | ✅ |
| IWM | -3.45% to +5.87% | -2.15% | ✅ |
| EFA | -3.12% to +2.69% | -1.57% | ✅ |
| EEM | -3.41% to +4.82% | -3.20% | ✅ |
| TLT | -2.42% to +1.76% | -0.20% | ✅ |
| HYG | -0.63% to +0.44% | -0.64% | ❌ |
| GLD | -6.23% to +2.66% | -1.97% | ✅ |

![2026-03-12](charts/2026-03-11_scored.png)

</details>

<details>
<summary>✅ <b>2026-03-11</b>: actual -0.27% · range -1.97% to +1.70% · VaR99 2.57% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-03-10 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.23% to +2.21% | -0.13% | ✅ |
| QQQ | -2.58% to +5.88% | -0.01% | ✅ |
| IWM | -3.24% to +5.85% | -0.20% | ✅ |
| EFA | -3.08% to +2.48% | -0.21% | ✅ |
| EEM | -3.44% to +4.56% | +0.26% | ✅ |
| TLT | -2.30% to +1.55% | -1.29% | ✅ |
| HYG | -0.55% to +0.47% | -0.22% | ✅ |
| GLD | -5.90% to +2.28% | -0.34% | ✅ |

![2026-03-11](charts/2026-03-10_scored.png)

</details>

<details>
<summary>✅ <b>2026-03-10</b>: actual +0.03% · range -1.87% to +1.98% · VaR99 2.71% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-03-09 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.44% to +2.54% | -0.16% | ✅ |
| QQQ | -2.32% to +6.07% | +0.00% | ✅ |
| IWM | -3.77% to +7.49% | -0.10% | ✅ |
| EFA | -3.18% to +3.72% | +0.23% | ✅ |
| EEM | -3.49% to +5.27% | +0.39% | ✅ |
| TLT | -2.57% to +1.77% | -1.06% | ✅ |
| HYG | -0.51% to +0.63% | -0.16% | ✅ |
| GLD | -7.80% to +3.00% | +1.13% | ✅ |

![2026-03-10](charts/2026-03-09_scored.png)

</details>

<details>
<summary>✅ <b>2026-03-09</b>: actual +0.91% · range -1.86% to +1.89% · VaR99 2.96% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-03-06 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.63% to +2.55% | +0.88% | ✅ |
| QQQ | -2.28% to +5.53% | +1.34% | ✅ |
| IWM | -4.30% to +7.94% | +1.09% | ✅ |
| EFA | -3.71% to +4.15% | +0.72% | ✅ |
| EEM | -3.53% to +5.58% | +1.97% | ✅ |
| TLT | -2.47% to +1.99% | +0.87% | ✅ |
| HYG | -0.49% to +0.54% | +0.60% | ❌ |
| GLD | -9.34% to +3.34% | -0.21% | ✅ |

![2026-03-09](charts/2026-03-06_scored.png)

</details>

<details>
<summary>✅ <b>2026-03-06</b>: actual -0.73% · range -1.87% to +1.77% · VaR99 2.92% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-03-05 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.26% to +2.13% | -1.31% | ✅ |
| QQQ | -2.22% to +5.30% | -1.50% | ✅ |
| IWM | -3.92% to +6.99% | -2.29% | ✅ |
| EFA | -3.76% to +4.05% | -0.89% | ✅ |
| EEM | -3.75% to +5.66% | -0.54% | ✅ |
| TLT | -2.46% to +1.91% | -0.37% | ✅ |
| HYG | -0.40% to +0.45% | -0.49% | ❌ |
| GLD | -8.69% to +3.59% | +1.58% | ✅ |

![2026-03-06](charts/2026-03-05_scored.png)

</details>

<details>
<summary>✅ <b>2026-03-05</b>: actual -1.17% · range -1.79% to +1.70% · VaR99 2.54% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-03-04 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.26% to +2.07% | -0.56% | ✅ |
| QQQ | -2.46% to +5.69% | -0.30% | ✅ |
| IWM | -3.17% to +6.06% | -1.91% | ✅ |
| EFA | -3.47% to +3.40% | -2.19% | ✅ |
| EEM | -3.53% to +5.29% | -2.40% | ✅ |
| TLT | -2.41% to +1.74% | -0.40% | ✅ |
| HYG | -0.33% to +0.39% | -0.40% | ❌ |
| GLD | -7.71% to +3.64% | -1.20% | ✅ |

![2026-03-05](charts/2026-03-04_scored.png)

</details>

<details>
<summary>✅ <b>2026-03-04</b>: actual +0.80% · range -1.80% to +1.62% · VaR99 2.55% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-03-03 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.17% to +2.05% | +0.71% | ✅ |
| QQQ | -2.29% to +5.20% | +1.52% | ✅ |
| IWM | -3.35% to +6.14% | +0.97% | ✅ |
| EFA | -3.30% to +3.43% | +1.29% | ✅ |
| EEM | -3.60% to +5.55% | +1.08% | ✅ |
| TLT | -2.37% to +1.75% | -0.31% | ✅ |
| HYG | -0.31% to +0.32% | +0.35% | ❌ |
| GLD | -8.11% to +3.70% | +0.78% | ✅ |

![2026-03-04](charts/2026-03-03_scored.png)

</details>

<details>
<summary>⚠️ <b>2026-03-03</b>: actual -2.08% · range -1.90% to +0.96% · VaR99 2.40% · backfill</summary>

**Wrong: loss exceeded the 95% VaR.** Forecast made after the 2026-03-02 close. 6/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.21% to +2.11% | -0.88% | ✅ |
| QQQ | -2.69% to +5.51% | -1.07% | ✅ |
| IWM | -3.69% to +4.42% | -1.73% | ✅ |
| EFA | -2.69% to +1.25% | -3.11% | ❌ |
| EEM | -2.56% to +3.53% | -5.01% | ❌ |
| TLT | -2.30% to +1.36% | -0.20% | ✅ |
| HYG | -0.45% to +0.18% | -0.20% | ✅ |
| GLD | -7.57% to +2.87% | -4.46% | ✅ |

![2026-03-03](charts/2026-03-02_scored.png)

</details>

<details>
<summary>✅ <b>2026-03-02</b>: actual -0.30% · range -1.93% to +1.02% · VaR99 2.41% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-02-27 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.44% to +2.22% | +0.06% | ✅ |
| QQQ | -2.94% to +5.99% | +0.13% | ✅ |
| IWM | -3.80% to +4.66% | +0.92% | ✅ |
| EFA | -2.28% to +0.95% | -1.97% | ✅ |
| EEM | -2.39% to +3.38% | -1.73% | ✅ |
| TLT | -2.15% to +1.29% | -1.00% | ✅ |
| HYG | -0.45% to +0.19% | -0.06% | ✅ |
| GLD | -7.40% to +3.15% | +1.29% | ✅ |

![2026-03-02](charts/2026-02-27_scored.png)

</details>

<details>
<summary>✅ <b>2026-02-27</b>: actual -0.14% · range -1.96% to +0.92% · VaR99 2.44% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-02-26 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.30% to +2.22% | -0.48% | ✅ |
| QQQ | -2.86% to +6.46% | -0.32% | ✅ |
| IWM | -3.42% to +3.96% | -1.72% | ✅ |
| EFA | -2.25% to +0.72% | -0.18% | ✅ |
| EEM | -2.49% to +2.98% | -0.21% | ✅ |
| TLT | -2.22% to +1.33% | +0.61% | ✅ |
| HYG | -0.39% to +0.20% | -0.16% | ✅ |
| GLD | -7.16% to +2.60% | +1.31% | ✅ |

![2026-02-27](charts/2026-02-26_scored.png)

</details>

<details>
<summary>✅ <b>2026-02-26</b>: actual -0.14% · range -2.02% to +0.90% · VaR99 2.49% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-02-25 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.40% to +2.31% | -0.56% | ✅ |
| QQQ | -2.81% to +6.43% | -1.21% | ✅ |
| IWM | -3.64% to +4.06% | +0.53% | ✅ |
| EFA | -2.39% to +0.72% | -0.09% | ✅ |
| EEM | -2.47% to +2.96% | -0.95% | ✅ |
| TLT | -2.28% to +1.32% | +0.40% | ✅ |
| HYG | -0.41% to +0.19% | -0.09% | ✅ |
| GLD | -7.42% to +2.66% | +0.86% | ✅ |

![2026-02-26](charts/2026-02-25_scored.png)

</details>

<details>
<summary>✅ <b>2026-02-25</b>: actual +0.59% · range -2.04% to +0.89% · VaR99 2.47% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-02-24 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.36% to +2.32% | +0.84% | ✅ |
| QQQ | -2.67% to +6.17% | +1.45% | ✅ |
| IWM | -3.72% to +4.30% | +0.47% | ✅ |
| EFA | -2.33% to +0.68% | +0.96% | ❌ |
| EEM | -2.54% to +3.07% | +1.10% | ✅ |
| TLT | -2.31% to +1.32% | +0.01% | ✅ |
| HYG | -0.41% to +0.18% | +0.14% | ✅ |
| GLD | -7.65% to +2.74% | -0.25% | ✅ |

![2026-02-25](charts/2026-02-24_scored.png)

</details>

<details>
<summary>✅ <b>2026-02-24</b>: actual +0.42% · range -1.95% to +1.10% · VaR99 2.43% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-02-23 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.47% to +2.35% | +0.73% | ✅ |
| QQQ | -2.80% to +6.05% | +1.07% | ✅ |
| IWM | -3.57% to +4.77% | +1.09% | ✅ |
| EFA | -2.43% to +1.05% | +0.18% | ✅ |
| EEM | -2.41% to +3.20% | +1.57% | ✅ |
| TLT | -2.24% to +1.41% | +0.18% | ✅ |
| HYG | -0.40% to +0.19% | -0.07% | ✅ |
| GLD | -7.05% to +3.09% | -1.39% | ✅ |

![2026-02-24](charts/2026-02-23_scored.png)

</details>

<details>
<summary>✅ <b>2026-02-23</b>: actual -0.30% · range -1.98% to +0.87% · VaR99 2.47% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-02-20 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.17% to +2.25% | -1.02% | ✅ |
| QQQ | -2.57% to +6.25% | -1.22% | ✅ |
| IWM | -3.48% to +4.27% | -1.56% | ✅ |
| EFA | -2.42% to +0.70% | -0.41% | ✅ |
| EEM | -2.39% to +2.96% | -1.11% | ✅ |
| TLT | -2.45% to +1.42% | +0.37% | ✅ |
| HYG | -0.39% to +0.19% | -0.16% | ✅ |
| GLD | -7.53% to +2.76% | +2.70% | ✅ |

![2026-02-23](charts/2026-02-20_scored.png)

</details>

<details>
<summary>✅ <b>2026-02-20</b>: actual +0.80% · range -1.88% to +1.19% · VaR99 2.36% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-02-19 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.41% to +2.18% | +0.72% | ✅ |
| QQQ | -2.82% to +5.82% | +0.88% | ✅ |
| IWM | -3.51% to +5.43% | +0.00% | ✅ |
| EFA | -2.44% to +1.56% | +0.82% | ✅ |
| EEM | -2.29% to +2.80% | +2.13% | ✅ |
| TLT | -2.34% to +1.57% | -0.23% | ✅ |
| HYG | -0.35% to +0.23% | +0.07% | ✅ |
| GLD | -7.13% to +3.43% | +1.97% | ✅ |

![2026-02-20](charts/2026-02-19_scored.png)

</details>

<details>
<summary>✅ <b>2026-02-19</b>: actual -0.07% · range -1.89% to +1.25% · VaR99 2.40% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-02-18 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.41% to +2.26% | -0.26% | ✅ |
| QQQ | -2.82% to +6.11% | -0.38% | ✅ |
| IWM | -3.47% to +5.53% | +0.23% | ✅ |
| EFA | -2.37% to +1.49% | -0.28% | ✅ |
| EEM | -2.25% to +2.81% | -0.25% | ✅ |
| TLT | -2.37% to +1.59% | +0.10% | ✅ |
| HYG | -0.34% to +0.25% | +0.04% | ✅ |
| GLD | -7.21% to +3.44% | +0.28% | ✅ |

![2026-02-19](charts/2026-02-18_scored.png)

</details>

<details>
<summary>✅ <b>2026-02-18</b>: actual +0.53% · range -2.05% to +1.34% · VaR99 2.62% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-02-17 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.78% to +2.37% | +0.50% | ✅ |
| QQQ | -3.11% to +6.22% | +0.75% | ✅ |
| IWM | -3.97% to +6.05% | +0.36% | ✅ |
| EFA | -2.76% to +1.74% | +0.12% | ✅ |
| EEM | -2.51% to +3.13% | +0.53% | ✅ |
| TLT | -2.34% to +1.67% | -0.38% | ✅ |
| HYG | -0.38% to +0.24% | +0.12% | ✅ |
| GLD | -7.57% to +3.74% | +2.25% | ✅ |

![2026-02-18](charts/2026-02-17_scored.png)

</details>

<details>
<summary>✅ <b>2026-02-17</b>: actual -0.42% · range -2.05% to +1.38% · VaR99 2.68% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-02-13 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.53% to +2.53% | +0.16% | ✅ |
| QQQ | -2.93% to +6.77% | -0.10% | ✅ |
| IWM | -3.71% to +5.79% | +0.03% | ✅ |
| EFA | -2.58% to +1.45% | -0.02% | ✅ |
| EEM | -2.38% to +2.98% | -0.41% | ✅ |
| TLT | -2.46% to +1.68% | +0.17% | ✅ |
| HYG | -0.31% to +0.25% | -0.05% | ✅ |
| GLD | -7.06% to +3.10% | -3.12% | ✅ |

![2026-02-17](charts/2026-02-13_scored.png)

</details>

<details>
<summary>✅ <b>2026-02-13</b>: actual +0.65% · range -1.87% to +1.35% · VaR99 2.40% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-02-12 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.21% to +2.57% | +0.07% | ✅ |
| QQQ | -2.45% to +7.66% | +0.21% | ✅ |
| IWM | -3.26% to +5.67% | +1.32% | ✅ |
| EFA | -2.10% to +1.24% | +0.09% | ✅ |
| EEM | -2.04% to +2.61% | +0.43% | ✅ |
| TLT | -2.74% to +1.72% | +0.55% | ✅ |
| HYG | -0.22% to +0.28% | +0.07% | ✅ |
| GLD | -6.97% to +2.60% | +2.49% | ✅ |

![2026-02-13](charts/2026-02-12_scored.png)

</details>

<details>
<summary>✅ <b>2026-02-12</b>: actual -1.21% · range -1.86% to +1.17% · VaR99 2.40% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-02-11 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.01% to +2.38% | -1.54% | ✅ |
| QQQ | -2.25% to +7.30% | -2.03% | ✅ |
| IWM | -3.12% to +5.26% | -2.04% | ✅ |
| EFA | -2.32% to +1.09% | -0.75% | ✅ |
| EEM | -2.14% to +2.57% | -1.14% | ✅ |
| TLT | -2.73% to +1.58% | +1.33% | ✅ |
| HYG | -0.25% to +0.28% | -0.05% | ✅ |
| GLD | -6.94% to +2.22% | -3.47% | ✅ |

![2026-02-12](charts/2026-02-11_scored.png)

</details>

<details>
<summary>✅ <b>2026-02-11</b>: actual +0.33% · range -2.18% to +1.47% · VaR99 2.78% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-02-10 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.47% to +2.70% | -0.02% | ✅ |
| QQQ | -2.82% to +7.44% | +0.27% | ✅ |
| IWM | -3.66% to +6.09% | -0.45% | ✅ |
| EFA | -2.73% to +1.40% | +0.67% | ✅ |
| EEM | -2.45% to +2.58% | +1.58% | ✅ |
| TLT | -2.63% to +1.66% | -0.53% | ✅ |
| HYG | -0.30% to +0.29% | -0.01% | ✅ |
| GLD | -7.17% to +2.43% | +1.13% | ✅ |

![2026-02-11](charts/2026-02-10_scored.png)

</details>

<details>
<summary>✅ <b>2026-02-10</b>: actual -0.07% · range -2.17% to +1.50% · VaR99 2.82% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-02-09 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.43% to +2.86% | -0.26% | ✅ |
| QQQ | -2.68% to +8.28% | -0.46% | ✅ |
| IWM | -3.59% to +6.26% | -0.27% | ✅ |
| EFA | -2.73% to +1.19% | +0.24% | ✅ |
| EEM | -2.40% to +2.67% | +0.15% | ✅ |
| TLT | -2.61% to +1.56% | +1.15% | ✅ |
| HYG | -0.30% to +0.29% | -0.10% | ✅ |
| GLD | -7.32% to +2.37% | -0.99% | ✅ |

![2026-02-10](charts/2026-02-09_scored.png)

</details>

<details>
<summary>✅ <b>2026-02-09</b>: actual +0.84% · range -2.23% to +1.71% · VaR99 2.86% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-02-06 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.71% to +2.97% | +0.48% | ✅ |
| QQQ | -3.00% to +7.93% | +0.77% | ✅ |
| IWM | -3.81% to +6.79% | +0.70% | ✅ |
| EFA | -2.59% to +1.59% | +1.34% | ✅ |
| EEM | -2.54% to +2.89% | +0.73% | ✅ |
| TLT | -2.43% to +1.53% | -0.02% | ✅ |
| HYG | -0.32% to +0.29% | +0.14% | ✅ |
| GLD | -7.64% to +2.91% | +2.54% | ✅ |

![2026-02-09](charts/2026-02-06_scored.png)

</details>

<details>
<summary>🔼 <b>2026-02-06</b>: actual +2.00% · range -1.87% to +1.12% · VaR99 2.62% · backfill</summary>

**Wrong side up: gained more than the 95th percentile (no loss risk).** Forecast made after the 2026-02-05 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.67% to +2.59% | +1.92% | ✅ |
| QQQ | -2.74% to +6.24% | +2.11% | ✅ |
| IWM | -3.71% to +6.28% | +3.59% | ✅ |
| EFA | -2.49% to +2.53% | +2.27% | ✅ |
| EEM | -2.55% to +3.37% | +2.63% | ✅ |
| TLT | -2.59% to +1.96% | +0.07% | ✅ |
| HYG | -0.37% to +0.30% | +0.35% | ❌ |
| GLD | -11.46% to +4.20% | +3.07% | ✅ |

![2026-02-06](charts/2026-02-05_scored.png)

</details>

<details>
<summary>✅ <b>2026-02-05</b>: actual -1.01% · range -1.86% to +1.08% · VaR99 2.54% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-02-04 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.26% to +2.19% | -1.25% | ✅ |
| QQQ | -2.84% to +6.34% | -1.44% | ✅ |
| IWM | -3.18% to +5.35% | -1.80% | ✅ |
| EFA | -2.26% to +2.02% | -1.42% | ✅ |
| EEM | -2.60% to +3.35% | -0.46% | ✅ |
| TLT | -2.40% to +1.69% | +1.09% | ✅ |
| HYG | -0.39% to +0.28% | -0.11% | ✅ |
| GLD | -10.10% to +4.08% | -2.66% | ✅ |

![2026-02-05](charts/2026-02-04_scored.png)

</details>

<details>
<summary>✅ <b>2026-02-04</b>: actual -0.57% · range -1.84% to +1.06% · VaR99 2.29% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-02-03 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.10% to +2.18% | -0.48% | ✅ |
| QQQ | -2.55% to +5.84% | -1.75% | ✅ |
| IWM | -2.69% to +5.05% | -0.86% | ✅ |
| EFA | -2.13% to +1.95% | +0.33% | ✅ |
| EEM | -2.37% to +3.06% | -1.34% | ✅ |
| TLT | -2.41% to +1.59% | -0.25% | ✅ |
| HYG | -0.32% to +0.27% | -0.12% | ✅ |
| GLD | -9.45% to +3.88% | -0.07% | ✅ |

![2026-02-04](charts/2026-02-03_scored.png)

</details>

<details>
<summary>✅ <b>2026-02-03</b>: actual +0.62% · range -1.79% to +1.06% · VaR99 2.38% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-02-02 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.03% to +2.04% | -0.85% | ✅ |
| QQQ | -2.30% to +5.30% | -1.54% | ✅ |
| IWM | -2.90% to +5.17% | +0.23% | ✅ |
| EFA | -2.25% to +1.94% | +0.05% | ✅ |
| EEM | -2.55% to +3.08% | +0.54% | ✅ |
| TLT | -2.39% to +1.64% | +0.24% | ✅ |
| HYG | -0.33% to +0.27% | -0.06% | ✅ |
| GLD | -8.60% to +3.34% | +6.36% | ❌ |

![2026-02-03](charts/2026-02-02_scored.png)

</details>

<details>
<summary>✅ <b>2026-02-02</b>: actual -0.14% · range -1.81% to +1.13% · VaR99 2.40% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-01-30 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -1.97% to +2.07% | +0.50% | ✅ |
| QQQ | -2.34% to +5.57% | +0.69% | ✅ |
| IWM | -2.77% to +5.09% | +0.97% | ✅ |
| EFA | -2.25% to +1.79% | +0.66% | ✅ |
| EEM | -2.49% to +3.00% | +0.30% | ✅ |
| TLT | -2.41% to +1.62% | -0.29% | ✅ |
| HYG | -0.32% to +0.27% | +0.06% | ✅ |
| GLD | -8.01% to +2.98% | -4.00% | ✅ |

![2026-02-02](charts/2026-01-30_scored.png)

</details>

<details>
<summary>⚠️ <b>2026-01-30</b>: actual -2.10% · range -1.88% to +0.56% · VaR99 2.24% · backfill</summary>

**Wrong: loss exceeded the 95% VaR.** Forecast made after the 2026-01-29 close. 6/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.11% to +2.29% | -0.30% | ✅ |
| QQQ | -2.32% to +5.35% | -1.20% | ✅ |
| IWM | -3.66% to +3.23% | -1.41% | ✅ |
| EFA | -2.64% to +0.34% | -0.93% | ✅ |
| EEM | -2.47% to +2.13% | -2.22% | ✅ |
| TLT | -2.55% to +1.11% | -0.56% | ✅ |
| HYG | -0.62% to +0.10% | +0.11% | ❌ |
| GLD | -6.11% to +1.38% | -10.27% | ❌ |

![2026-01-30](charts/2026-01-29_scored.png)

</details>

<details>
<summary>✅ <b>2026-01-29</b>: actual -0.04% · range -1.90% to +0.38% · VaR99 2.32% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-01-28 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.06% to +2.42% | -0.20% | ✅ |
| QQQ | -2.14% to +5.45% | -0.60% | ✅ |
| IWM | -3.86% to +2.95% | +0.03% | ✅ |
| EFA | -2.63% to +0.25% | +0.67% | ❌ |
| EEM | -2.43% to +1.86% | -0.51% | ✅ |
| TLT | -2.58% to +1.05% | +0.02% | ✅ |
| HYG | -0.65% to +0.09% | -0.01% | ✅ |
| GLD | -6.67% to +1.39% | +0.27% | ✅ |

![2026-01-29](charts/2026-01-28_scored.png)

</details>

<details>
<summary>✅ <b>2026-01-28</b>: actual +0.36% · range -1.74% to +0.49% · VaR99 2.16% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-01-27 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -1.94% to +2.49% | -0.01% | ✅ |
| QQQ | -1.94% to +6.15% | +0.33% | ✅ |
| IWM | -3.52% to +2.84% | -0.54% | ✅ |
| EFA | -2.30% to +0.22% | -1.06% | ✅ |
| EEM | -2.18% to +1.71% | +0.68% | ✅ |
| TLT | -2.65% to +1.19% | -0.23% | ✅ |
| HYG | -0.54% to +0.13% | -0.16% | ✅ |
| GLD | -5.49% to +0.89% | +3.88% | ❌ |

![2026-01-28](charts/2026-01-27_scored.png)

</details>

<details>
<summary>✅ <b>2026-01-27</b>: actual +0.87% · range -1.65% to +1.07% · VaR99 2.06% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-01-26 close. 6/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.23% to +2.77% | +0.40% | ✅ |
| QQQ | -2.25% to +6.41% | +0.91% | ✅ |
| IWM | -3.34% to +4.27% | +0.28% | ✅ |
| EFA | -1.92% to +0.53% | +1.61% | ❌ |
| EEM | -2.00% to +2.05% | +1.98% | ✅ |
| TLT | -2.81% to +1.36% | -0.62% | ✅ |
| HYG | -0.47% to +0.22% | -0.01% | ✅ |
| GLD | -4.37% to +1.06% | +2.45% | ❌ |

![2026-01-27](charts/2026-01-26_scored.png)

</details>

<details>
<summary>✅ <b>2026-01-26</b>: actual +0.41% · range -1.72% to +1.25% · VaR99 2.19% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-01-23 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.41% to +2.91% | +0.51% | ✅ |
| QQQ | -2.46% to +6.51% | +0.44% | ✅ |
| IWM | -3.57% to +4.69% | -0.31% | ✅ |
| EFA | -2.00% to +0.73% | +0.50% | ✅ |
| EEM | -2.11% to +2.31% | +0.17% | ✅ |
| TLT | -2.78% to +1.38% | +0.48% | ✅ |
| HYG | -0.49% to +0.23% | +0.05% | ✅ |
| GLD | -4.23% to +1.19% | +1.46% | ❌ |

![2026-01-26](charts/2026-01-23_scored.png)

</details>

<details>
<summary>✅ <b>2026-01-23</b>: actual +0.16% · range -1.70% to +1.26% · VaR99 2.17% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-01-22 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.56% to +3.10% | +0.04% | ✅ |
| QQQ | -2.52% to +6.82% | +0.32% | ✅ |
| IWM | -3.19% to +4.27% | -1.85% | ✅ |
| EFA | -2.04% to +0.77% | +0.55% | ✅ |
| EEM | -2.15% to +2.38% | +0.63% | ✅ |
| TLT | -2.84% to +1.39% | +0.27% | ✅ |
| HYG | -0.48% to +0.24% | -0.05% | ✅ |
| GLD | -4.38% to +1.25% | +1.37% | ❌ |

![2026-01-23](charts/2026-01-22_scored.png)

</details>

<details>
<summary>✅ <b>2026-01-22</b>: actual +0.69% · range -1.76% to +1.35% · VaR99 2.17% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-01-21 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.76% to +3.25% | +0.52% | ✅ |
| QQQ | -2.69% to +6.79% | +0.73% | ✅ |
| IWM | -3.32% to +4.44% | +0.75% | ✅ |
| EFA | -2.13% to +0.91% | +0.39% | ✅ |
| EEM | -2.20% to +2.50% | +0.76% | ✅ |
| TLT | -2.77% to +1.45% | +0.44% | ✅ |
| HYG | -0.51% to +0.26% | +0.07% | ✅ |
| GLD | -4.27% to +1.47% | +1.85% | ❌ |

![2026-01-22](charts/2026-01-21_scored.png)

</details>

<details>
<summary>✅ <b>2026-01-21</b>: actual +1.21% · range -1.88% to +1.35% · VaR99 2.32% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-01-20 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.08% to +3.25% | +1.15% | ✅ |
| QQQ | -3.06% to +6.04% | +1.35% | ✅ |
| IWM | -3.48% to +4.13% | +1.98% | ✅ |
| EFA | -2.34% to +1.35% | +1.03% | ✅ |
| EEM | -2.34% to +3.11% | +1.66% | ✅ |
| TLT | -2.47% to +1.33% | +0.76% | ✅ |
| HYG | -0.63% to +0.13% | +0.30% | ❌ |
| GLD | -5.03% to +1.84% | +1.46% | ✅ |

![2026-01-21](charts/2026-01-20_scored.png)

</details>

<details>
<summary>✅ <b>2026-01-20</b>: actual -0.70% · range -1.56% to +0.68% · VaR99 1.93% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-01-16 close. 6/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -1.68% to +1.81% | -2.04% | ❌ |
| QQQ | -2.15% to +4.36% | -2.12% | ✅ |
| IWM | -3.47% to +3.29% | -1.20% | ✅ |
| EFA | -1.88% to +0.46% | -1.52% | ✅ |
| EEM | -2.27% to +2.35% | -0.97% | ✅ |
| TLT | -2.36% to +1.00% | -1.31% | ✅ |
| HYG | -0.60% to +0.08% | -0.26% | ✅ |
| GLD | -4.61% to +1.39% | +3.78% | ❌ |

![2026-01-20](charts/2026-01-16_scored.png)

</details>

<details>
<summary>✅ <b>2026-01-16</b>: actual -0.15% · range -1.51% to +0.59% · VaR99 1.88% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-01-15 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -1.64% to +1.78% | -0.08% | ✅ |
| QQQ | -2.04% to +4.56% | -0.08% | ✅ |
| IWM | -3.35% to +3.09% | +0.09% | ✅ |
| EFA | -1.84% to +0.38% | +0.27% | ✅ |
| EEM | -2.18% to +2.08% | -0.38% | ✅ |
| TLT | -2.34% to +1.02% | -0.58% | ✅ |
| HYG | -0.54% to +0.11% | +0.06% | ✅ |
| GLD | -4.69% to +1.20% | -0.48% | ✅ |

![2026-01-16](charts/2026-01-15_scored.png)

</details>

<details>
<summary>✅ <b>2026-01-15</b>: actual +0.18% · range -1.70% to +0.69% · VaR99 2.03% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-01-14 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -1.82% to +1.94% | +0.27% | ✅ |
| QQQ | -2.29% to +4.92% | +0.36% | ✅ |
| IWM | -3.57% to +3.27% | +0.88% | ✅ |
| EFA | -2.07% to +0.35% | -0.04% | ✅ |
| EEM | -2.38% to +2.24% | +0.59% | ✅ |
| TLT | -2.43% to +1.09% | -0.02% | ✅ |
| HYG | -0.58% to +0.10% | +0.00% | ✅ |
| GLD | -4.70% to +1.26% | -0.61% | ✅ |

![2026-01-15](charts/2026-01-14_scored.png)

</details>

<details>
<summary>✅ <b>2026-01-14</b>: actual +0.20% · range -1.61% to +0.82% · VaR99 2.00% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-01-13 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -1.79% to +1.94% | -0.49% | ✅ |
| QQQ | -2.18% to +4.68% | -1.07% | ✅ |
| IWM | -3.38% to +3.54% | +0.70% | ✅ |
| EFA | -2.06% to +0.55% | +0.47% | ✅ |
| EEM | -2.42% to +2.53% | +0.42% | ✅ |
| TLT | -2.38% to +1.11% | +0.58% | ✅ |
| HYG | -0.56% to +0.13% | +0.00% | ✅ |
| GLD | -4.36% to +1.39% | +1.02% | ✅ |

![2026-01-14](charts/2026-01-13_scored.png)

</details>

<details>
<summary>✅ <b>2026-01-13</b>: actual -0.21% · range -1.58% to +0.65% · VaR99 1.91% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-01-12 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -1.65% to +1.81% | -0.20% | ✅ |
| QQQ | -1.99% to +4.71% | -0.15% | ✅ |
| IWM | -3.35% to +3.24% | -0.06% | ✅ |
| EFA | -1.92% to +0.42% | -0.57% | ✅ |
| EEM | -2.24% to +2.18% | -0.74% | ✅ |
| TLT | -2.36% to +1.08% | +0.17% | ✅ |
| HYG | -0.53% to +0.15% | +0.00% | ✅ |
| GLD | -4.69% to +1.30% | -0.14% | ✅ |

![2026-01-13](charts/2026-01-12_scored.png)

</details>

<details>
<summary>✅ <b>2026-01-12</b>: actual +0.55% · range -1.45% to +0.64% · VaR99 1.82% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-01-09 close. 6/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -1.56% to +1.84% | +0.16% | ✅ |
| QQQ | -1.81% to +5.15% | +0.08% | ✅ |
| IWM | -3.15% to +3.19% | +0.49% | ✅ |
| EFA | -1.69% to +0.40% | +0.61% | ❌ |
| EEM | -1.92% to +1.86% | +1.40% | ✅ |
| TLT | -2.46% to +1.15% | -0.30% | ✅ |
| HYG | -0.47% to +0.18% | +0.05% | ✅ |
| GLD | -4.38% to +1.01% | +1.87% | ❌ |

![2026-01-12](charts/2026-01-09_scored.png)

</details>

<details>
<summary>🔼 <b>2026-01-09</b>: actual +0.66% · range -1.45% to +0.58% · VaR99 1.77% · backfill</summary>

**Wrong side up: gained more than the 95th percentile (no loss risk).** Forecast made after the 2026-01-08 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -1.49% to +1.71% | +0.66% | ✅ |
| QQQ | -1.74% to +4.82% | +1.00% | ✅ |
| IWM | -3.19% to +3.17% | +0.76% | ✅ |
| EFA | -1.61% to +0.43% | +0.89% | ❌ |
| EEM | -2.05% to +1.87% | +0.47% | ✅ |
| TLT | -2.39% to +1.15% | +0.66% | ✅ |
| HYG | -0.46% to +0.20% | +0.07% | ✅ |
| GLD | -4.45% to +1.04% | +0.72% | ✅ |

![2026-01-09](charts/2026-01-08_scored.png)

</details>

<details>
<summary>✅ <b>2026-01-08</b>: actual +0.09% · range -1.50% to +0.93% · VaR99 1.86% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-01-07 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -1.69% to +2.03% | -0.01% | ✅ |
| QQQ | -1.93% to +5.29% | -0.57% | ✅ |
| IWM | -3.09% to +3.85% | +1.09% | ✅ |
| EFA | -1.69% to +0.59% | +0.01% | ✅ |
| EEM | -2.21% to +2.38% | +0.04% | ✅ |
| TLT | -2.51% to +1.22% | -0.50% | ✅ |
| HYG | -0.45% to +0.22% | +0.07% | ✅ |
| GLD | -4.17% to +1.11% | +0.55% | ✅ |

![2026-01-08](charts/2026-01-07_scored.png)

</details>

<details>
<summary>✅ <b>2026-01-07</b>: actual -0.25% · range -1.45% to +0.83% · VaR99 1.80% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-01-06 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -1.65% to +1.90% | -0.32% | ✅ |
| QQQ | -1.86% to +5.22% | +0.10% | ✅ |
| IWM | -3.04% to +3.71% | -0.23% | ✅ |
| EFA | -1.65% to +0.60% | -0.38% | ✅ |
| EEM | -2.07% to +2.19% | -0.75% | ✅ |
| TLT | -2.43% to +1.22% | +0.58% | ✅ |
| HYG | -0.42% to +0.25% | -0.02% | ✅ |
| GLD | -4.43% to +1.16% | -0.96% | ✅ |

![2026-01-07](charts/2026-01-06_scored.png)

</details>

<details>
<summary>✅ <b>2026-01-06</b>: actual +0.57% · range -1.47% to +1.15% · VaR99 1.86% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-01-05 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -1.80% to +2.11% | +0.59% | ✅ |
| QQQ | -2.04% to +5.21% | +0.88% | ✅ |
| IWM | -3.00% to +4.35% | +1.33% | ✅ |
| EFA | -1.79% to +1.20% | +0.15% | ✅ |
| EEM | -2.25% to +2.82% | +0.74% | ✅ |
| TLT | -2.51% to +1.27% | -0.21% | ✅ |
| HYG | -0.43% to +0.28% | +0.02% | ✅ |
| GLD | -4.32% to +1.44% | +1.08% | ✅ |

![2026-01-06](charts/2026-01-05_scored.png)

</details>

<details>
<summary>✅ <b>2026-01-05</b>: actual +1.09% · range -1.44% to +1.19% · VaR99 1.86% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2026-01-02 close. 6/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -1.86% to +2.11% | +0.67% | ✅ |
| QQQ | -2.23% to +4.94% | +0.79% | ✅ |
| IWM | -3.00% to +4.17% | +1.59% | ✅ |
| EFA | -1.66% to +1.35% | +1.14% | ✅ |
| EEM | -2.37% to +3.28% | +1.10% | ✅ |
| TLT | -2.34% to +1.27% | +0.49% | ✅ |
| HYG | -0.47% to +0.23% | +0.26% | ❌ |
| GLD | -4.39% to +1.76% | +2.63% | ❌ |

![2026-01-05](charts/2026-01-02_scored.png)

</details>

<details>
<summary>✅ <b>2026-01-02</b>: actual +0.66% · range -1.50% to +1.11% · VaR99 1.87% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-12-31 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.16% to +2.30% | +0.18% | ✅ |
| QQQ | -2.56% to +5.09% | -0.19% | ✅ |
| IWM | -3.33% to +4.28% | +1.06% | ✅ |
| EFA | -1.72% to +1.31% | +1.05% | ✅ |
| EEM | -1.77% to +2.48% | +2.80% | ❌ |
| TLT | -2.30% to +1.29% | -0.15% | ✅ |
| HYG | -0.58% to +0.19% | +0.05% | ✅ |
| GLD | -4.77% to +2.00% | +0.50% | ✅ |

![2026-01-02](charts/2025-12-31_scored.png)

</details>

<details>
<summary>✅ <b>2025-12-31</b>: actual -0.57% · range -1.44% to +0.91% · VaR99 1.81% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-12-30 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -1.87% to +2.09% | -0.74% | ✅ |
| QQQ | -2.36% to +5.02% | -0.83% | ✅ |
| IWM | -3.15% to +3.83% | -0.75% | ✅ |
| EFA | -1.62% to +0.96% | -0.43% | ✅ |
| EEM | -1.75% to +2.18% | -0.31% | ✅ |
| TLT | -2.31% to +1.20% | -0.80% | ✅ |
| HYG | -0.54% to +0.20% | -0.10% | ✅ |
| GLD | -4.87% to +1.71% | -0.65% | ✅ |

![2025-12-31](charts/2025-12-30_scored.png)

</details>

<details>
<summary>✅ <b>2025-12-30</b>: actual -0.07% · range -1.38% to +0.83% · VaR99 1.75% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-12-29 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -1.78% to +2.07% | -0.12% | ✅ |
| QQQ | -2.16% to +5.20% | -0.23% | ✅ |
| IWM | -2.92% to +3.56% | -0.74% | ✅ |
| EFA | -1.50% to +0.76% | +0.17% | ✅ |
| EEM | -1.62% to +1.91% | +0.40% | ✅ |
| TLT | -2.37% to +1.19% | -0.24% | ✅ |
| HYG | -0.50% to +0.23% | +0.10% | ✅ |
| GLD | -4.83% to +1.46% | +0.07% | ✅ |

![2025-12-30](charts/2025-12-29_scored.png)

</details>

<details>
<summary>✅ <b>2025-12-29</b>: actual -0.74% · range -1.42% to +0.47% · VaR99 1.74% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-12-26 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -1.54% to +2.10% | -0.36% | ✅ |
| QQQ | -1.82% to +5.11% | -0.48% | ✅ |
| IWM | -3.64% to +2.82% | -0.61% | ✅ |
| EFA | -1.53% to +0.32% | -0.30% | ✅ |
| EEM | -1.70% to +1.45% | -0.26% | ✅ |
| TLT | -2.36% to +0.76% | +0.38% | ✅ |
| HYG | -0.64% to +0.08% | +0.04% | ✅ |
| GLD | -4.43% to +0.96% | -4.35% | ✅ |

![2025-12-29](charts/2025-12-26_scored.png)

</details>

<details>
<summary>✅ <b>2025-12-26</b>: actual +0.14% · range -1.42% to +0.48% · VaR99 1.82% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-12-24 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -1.54% to +2.32% | -0.01% | ✅ |
| QQQ | -1.78% to +5.54% | -0.01% | ✅ |
| IWM | -3.80% to +2.80% | -0.51% | ✅ |
| EFA | -1.54% to +0.29% | +0.17% | ✅ |
| EEM | -1.65% to +1.43% | +0.70% | ✅ |
| TLT | -2.38% to +0.71% | -0.33% | ✅ |
| HYG | -0.67% to +0.07% | -0.05% | ✅ |
| GLD | -4.43% to +0.95% | +1.17% | ❌ |

![2025-12-26](charts/2025-12-24_scored.png)

</details>

<details>
<summary>✅ <b>2025-12-24</b>: actual +0.20% · range -1.36% to +0.86% · VaR99 1.74% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-12-23 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -1.78% to +2.17% | +0.35% | ✅ |
| QQQ | -2.08% to +6.01% | +0.29% | ✅ |
| IWM | -3.07% to +3.34% | +0.25% | ✅ |
| EFA | -1.53% to +0.59% | +0.12% | ✅ |
| EEM | -1.58% to +1.60% | +0.20% | ✅ |
| TLT | -2.40% to +1.10% | +0.61% | ✅ |
| HYG | -0.47% to +0.24% | +0.19% | ✅ |
| GLD | -3.75% to +0.95% | -0.41% | ✅ |

![2025-12-24](charts/2025-12-23_scored.png)

</details>

<details>
<summary>✅ <b>2025-12-23</b>: actual +0.38% · range -1.49% to +1.11% · VaR99 1.92% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-12-22 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.10% to +2.34% | +0.46% | ✅ |
| QQQ | -2.55% to +6.39% | +0.47% | ✅ |
| IWM | -3.35% to +3.87% | -0.59% | ✅ |
| EFA | -1.71% to +0.71% | +0.62% | ✅ |
| EEM | -1.73% to +1.87% | +0.56% | ✅ |
| TLT | -2.44% to +1.22% | +0.16% | ✅ |
| HYG | -0.49% to +0.26% | +0.07% | ✅ |
| GLD | -3.55% to +0.97% | +1.33% | ❌ |

![2025-12-23](charts/2025-12-22_scored.png)

</details>

<details>
<summary>✅ <b>2025-12-22</b>: actual +0.65% · range -1.57% to +1.43% · VaR99 1.97% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-12-19 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.22% to +2.53% | +0.62% | ✅ |
| QQQ | -2.89% to +6.72% | +0.48% | ✅ |
| IWM | -3.32% to +4.31% | +1.11% | ✅ |
| EFA | -1.84% to +1.03% | +0.25% | ✅ |
| EEM | -1.85% to +2.32% | +0.54% | ✅ |
| TLT | -2.38% to +1.25% | -0.22% | ✅ |
| HYG | -0.54% to +0.26% | +0.09% | ✅ |
| GLD | -3.15% to +1.06% | +2.31% | ❌ |

![2025-12-22](charts/2025-12-19_scored.png)

</details>

<details>
<summary>✅ <b>2025-12-19</b>: actual +0.55% · range -1.58% to +1.61% · VaR99 2.05% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-12-18 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.36% to +2.42% | +0.91% | ✅ |
| QQQ | -3.03% to +6.29% | +1.30% | ✅ |
| IWM | -3.56% to +5.05% | +0.84% | ✅ |
| EFA | -2.00% to +1.62% | +0.67% | ✅ |
| EEM | -1.93% to +2.56% | +0.98% | ✅ |
| TLT | -2.23% to +1.42% | -0.37% | ✅ |
| HYG | -0.53% to +0.27% | -0.05% | ✅ |
| GLD | -3.12% to +1.30% | +0.11% | ✅ |

![2025-12-19](charts/2025-12-18_scored.png)

</details>

<details>
<summary>✅ <b>2025-12-18</b>: actual +0.65% · range -1.65% to +1.61% · VaR99 2.10% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-12-17 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.49% to +2.46% | +0.76% | ✅ |
| QQQ | -3.15% to +6.03% | +1.45% | ✅ |
| IWM | -3.83% to +5.38% | +0.59% | ✅ |
| EFA | -2.13% to +1.69% | +0.71% | ✅ |
| EEM | -1.85% to +2.73% | +1.14% | ✅ |
| TLT | -2.14% to +1.39% | +0.48% | ✅ |
| HYG | -0.57% to +0.21% | +0.27% | ❌ |
| GLD | -3.46% to +1.50% | -0.18% | ✅ |

![2025-12-18](charts/2025-12-17_scored.png)

</details>

<details>
<summary>✅ <b>2025-12-17</b>: actual -0.61% · range -1.51% to +1.35% · VaR99 1.86% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-12-16 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.01% to +2.11% | -1.10% | ✅ |
| QQQ | -2.53% to +5.52% | -1.85% | ✅ |
| IWM | -3.57% to +4.86% | -1.06% | ✅ |
| EFA | -1.93% to +1.24% | -0.81% | ✅ |
| EEM | -1.78% to +2.31% | -0.72% | ✅ |
| TLT | -2.36% to +1.34% | -0.09% | ✅ |
| HYG | -0.52% to +0.25% | -0.12% | ✅ |
| GLD | -3.18% to +1.22% | +0.86% | ✅ |

![2025-12-17](charts/2025-12-16_scored.png)

</details>

<details>
<summary>✅ <b>2025-12-16</b>: actual -0.13% · range -1.54% to +1.37% · VaR99 1.93% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-12-15 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.04% to +2.18% | -0.27% | ✅ |
| QQQ | -2.57% to +5.80% | +0.20% | ✅ |
| IWM | -3.66% to +4.97% | -0.47% | ✅ |
| EFA | -1.93% to +1.17% | -0.46% | ✅ |
| EEM | -1.73% to +2.27% | -0.63% | ✅ |
| TLT | -2.34% to +1.35% | +0.55% | ✅ |
| HYG | -0.51% to +0.26% | +0.06% | ✅ |
| GLD | -3.25% to +1.23% | +0.02% | ✅ |

![2025-12-16](charts/2025-12-15_scored.png)

</details>

<details>
<summary>✅ <b>2025-12-15</b>: actual -0.11% · range -1.58% to +1.46% · VaR99 2.04% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-12-12 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.14% to +2.30% | -0.15% | ✅ |
| QQQ | -2.71% to +5.99% | -0.50% | ✅ |
| IWM | -3.73% to +5.19% | -0.76% | ✅ |
| EFA | -1.95% to +1.26% | +0.61% | ✅ |
| EEM | -1.77% to +2.40% | -0.29% | ✅ |
| TLT | -2.36% to +1.36% | +0.07% | ✅ |
| HYG | -0.54% to +0.28% | +0.05% | ✅ |
| GLD | -3.29% to +1.24% | +0.09% | ✅ |

![2025-12-15](charts/2025-12-12_scored.png)

</details>

<details>
<summary>✅ <b>2025-12-12</b>: actual -0.85% · range -1.55% to +0.84% · VaR99 1.95% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-12-11 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -1.82% to +1.81% | -1.08% | ✅ |
| QQQ | -2.14% to +4.52% | -1.91% | ✅ |
| IWM | -3.95% to +4.15% | -1.53% | ✅ |
| EFA | -2.13% to +0.74% | -0.53% | ✅ |
| EEM | -1.67% to +1.95% | -1.17% | ✅ |
| TLT | -2.17% to +1.14% | -0.96% | ✅ |
| HYG | -0.61% to +0.21% | -0.19% | ✅ |
| GLD | -3.81% to +1.18% | +0.56% | ✅ |

![2025-12-12](charts/2025-12-11_scored.png)

</details>

<details>
<summary>✅ <b>2025-12-11</b>: actual +0.27% · range -1.63% to +0.97% · VaR99 1.98% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-12-10 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -1.99% to +1.99% | +0.23% | ✅ |
| QQQ | -2.34% to +4.79% | -0.32% | ✅ |
| IWM | -4.06% to +4.37% | +1.17% | ✅ |
| EFA | -2.22% to +0.83% | +0.59% | ✅ |
| EEM | -1.71% to +2.06% | -0.47% | ✅ |
| TLT | -2.22% to +1.18% | -0.14% | ✅ |
| HYG | -0.64% to +0.22% | -0.01% | ✅ |
| GLD | -3.77% to +1.34% | +1.08% | ✅ |

![2025-12-11](charts/2025-12-10_scored.png)

</details>

<details>
<summary>✅ <b>2025-12-10</b>: actual +0.73% · range -1.72% to +0.88% · VaR99 2.09% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-12-09 close. 6/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.10% to +1.99% | +0.66% | ✅ |
| QQQ | -2.60% to +4.68% | +0.41% | ✅ |
| IWM | -4.48% to +4.38% | +1.36% | ✅ |
| EFA | -2.30% to +0.68% | +1.11% | ❌ |
| EEM | -1.73% to +2.16% | +1.12% | ✅ |
| TLT | -2.18% to +1.10% | +0.39% | ✅ |
| HYG | -0.70% to +0.11% | +0.34% | ❌ |
| GLD | -4.46% to +1.56% | +0.43% | ✅ |

![2025-12-10](charts/2025-12-09_scored.png)

</details>

<details>
<summary>✅ <b>2025-12-09</b>: actual +0.06% · range -1.84% to +0.96% · VaR99 2.23% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-12-08 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.22% to +2.07% | -0.09% | ✅ |
| QQQ | -2.78% to +4.99% | +0.12% | ✅ |
| IWM | -4.76% to +4.66% | +0.21% | ✅ |
| EFA | -2.43% to +0.68% | -0.14% | ✅ |
| EEM | -1.80% to +2.29% | -0.16% | ✅ |
| TLT | -2.17% to +1.15% | +0.10% | ✅ |
| HYG | -0.71% to +0.12% | -0.11% | ✅ |
| GLD | -4.51% to +1.57% | +0.51% | ✅ |

![2025-12-09](charts/2025-12-08_scored.png)

</details>

<details>
<summary>✅ <b>2025-12-08</b>: actual -0.23% · range -1.76% to +1.20% · VaR99 2.14% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-12-05 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.28% to +2.21% | -0.30% | ✅ |
| QQQ | -2.89% to +5.53% | -0.19% | ✅ |
| IWM | -4.53% to +5.13% | +0.04% | ✅ |
| EFA | -2.40% to +0.95% | -0.31% | ✅ |
| EEM | -1.74% to +2.38% | -0.22% | ✅ |
| TLT | -2.22% to +1.30% | -0.33% | ✅ |
| HYG | -0.61% to +0.18% | -0.25% | ✅ |
| GLD | -4.17% to +1.67% | -0.26% | ✅ |

![2025-12-08](charts/2025-12-05_scored.png)

</details>

<details>
<summary>✅ <b>2025-12-05</b>: actual +0.04% · range -1.84% to +1.24% · VaR99 2.22% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-12-04 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.38% to +2.33% | +0.19% | ✅ |
| QQQ | -2.94% to +5.89% | +0.41% | ✅ |
| IWM | -4.59% to +5.22% | -0.42% | ✅ |
| EFA | -2.50% to +0.88% | +0.00% | ✅ |
| EEM | -1.74% to +2.22% | +0.75% | ✅ |
| TLT | -2.28% to +1.27% | -0.46% | ✅ |
| HYG | -0.59% to +0.20% | +0.00% | ✅ |
| GLD | -4.13% to +1.63% | -0.18% | ✅ |

![2025-12-05](charts/2025-12-04_scored.png)

</details>

<details>
<summary>✅ <b>2025-12-04</b>: actual +0.09% · range -1.78% to +1.18% · VaR99 2.25% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-12-03 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.30% to +2.30% | +0.07% | ✅ |
| QQQ | -2.81% to +6.28% | -0.09% | ✅ |
| IWM | -4.43% to +4.97% | +0.88% | ✅ |
| EFA | -2.34% to +0.84% | +0.27% | ✅ |
| EEM | -1.67% to +1.98% | -0.02% | ✅ |
| TLT | -2.31% to +1.28% | -0.54% | ✅ |
| HYG | -0.54% to +0.23% | +0.07% | ✅ |
| GLD | -3.96% to +1.31% | +0.06% | ✅ |

![2025-12-04](charts/2025-12-03_scored.png)

</details>

<details>
<summary>✅ <b>2025-12-03</b>: actual +0.41% · range -1.76% to +1.21% · VaR99 2.18% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-12-02 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.34% to +2.34% | +0.35% | ✅ |
| QQQ | -2.83% to +6.71% | +0.24% | ✅ |
| IWM | -4.13% to +4.75% | +1.82% | ✅ |
| EFA | -2.35% to +0.83% | +0.54% | ✅ |
| EEM | -1.64% to +1.96% | +0.07% | ✅ |
| TLT | -2.29% to +1.35% | +0.28% | ✅ |
| HYG | -0.51% to +0.26% | +0.09% | ✅ |
| GLD | -3.85% to +1.31% | -0.09% | ✅ |

![2025-12-03](charts/2025-12-02_scored.png)

</details>

<details>
<summary>✅ <b>2025-12-02</b>: actual +0.09% · range -1.62% to +1.10% · VaR99 2.15% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-12-01 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.08% to +2.38% | +0.19% | ✅ |
| QQQ | -2.33% to +7.26% | +0.78% | ✅ |
| IWM | -3.82% to +4.46% | -0.18% | ✅ |
| EFA | -2.08% to +0.68% | +0.34% | ✅ |
| EEM | -1.49% to +1.65% | +0.04% | ✅ |
| TLT | -2.48% to +1.33% | +0.05% | ✅ |
| HYG | -0.41% to +0.28% | +0.19% | ✅ |
| GLD | -3.98% to +1.08% | -0.64% | ✅ |

![2025-12-02](charts/2025-12-01_scored.png)

</details>

<details>
<summary>✅ <b>2025-12-01</b>: actual -0.45% · range -1.73% to +0.81% · VaR99 2.19% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-11-28 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -1.88% to +2.98% | -0.46% | ✅ |
| QQQ | -1.96% to +7.79% | -0.34% | ✅ |
| IWM | -4.63% to +3.75% | -1.26% | ✅ |
| EFA | -2.17% to +0.44% | -0.49% | ✅ |
| EEM | -1.62% to +1.69% | -0.07% | ✅ |
| TLT | -2.23% to +0.95% | -1.24% | ✅ |
| HYG | -0.59% to +0.18% | -0.18% | ✅ |
| GLD | -4.75% to +0.84% | +0.48% | ✅ |

![2025-12-01](charts/2025-11-28_scored.png)

</details>

<details>
<summary>✅ <b>2025-11-28</b>: actual +0.41% · range -1.60% to +1.49% · VaR99 2.16% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-11-26 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.21% to +2.63% | +0.55% | ✅ |
| QQQ | -2.48% to +8.34% | +0.81% | ✅ |
| IWM | -3.68% to +5.31% | +0.59% | ✅ |
| EFA | -2.04% to +1.04% | +0.34% | ✅ |
| EEM | -1.54% to +1.96% | +0.15% | ✅ |
| TLT | -2.43% to +1.37% | -0.47% | ✅ |
| HYG | -0.34% to +0.36% | +0.05% | ✅ |
| GLD | -3.74% to +1.04% | +1.24% | ❌ |

![2025-11-28](charts/2025-11-26_scored.png)

</details>

<details>
<summary>✅ <b>2025-11-26</b>: actual +0.70% · range -1.74% to +1.76% · VaR99 2.31% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-11-25 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.47% to +2.86% | +0.69% | ✅ |
| QQQ | -2.84% to +8.46% | +0.88% | ✅ |
| IWM | -3.90% to +6.07% | +0.89% | ✅ |
| EFA | -2.12% to +1.09% | +1.10% | ❌ |
| EEM | -1.66% to +2.15% | +0.72% | ✅ |
| TLT | -2.39% to +1.35% | +0.44% | ✅ |
| HYG | -0.38% to +0.38% | +0.10% | ✅ |
| GLD | -3.80% to +1.01% | +0.80% | ✅ |

![2025-11-26](charts/2025-11-25_scored.png)

</details>

<details>
<summary>✅ <b>2025-11-25</b>: actual +0.73% · range -1.77% to +1.96% · VaR99 2.26% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-11-24 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.77% to +2.97% | +0.94% | ✅ |
| QQQ | -3.25% to +8.31% | +0.62% | ✅ |
| IWM | -3.67% to +6.32% | +2.18% | ✅ |
| EFA | -2.15% to +1.55% | +1.20% | ✅ |
| EEM | -1.87% to +2.55% | +0.35% | ✅ |
| TLT | -2.21% to +1.42% | +0.26% | ✅ |
| HYG | -0.38% to +0.36% | +0.35% | ✅ |
| GLD | -3.80% to +1.41% | -0.03% | ✅ |

![2025-11-25](charts/2025-11-24_scored.png)

</details>

<details>
<summary>✅ <b>2025-11-24</b>: actual +1.18% · range -1.78% to +1.97% · VaR99 2.46% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-11-21 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.92% to +2.91% | +1.47% | ✅ |
| QQQ | -3.17% to +6.65% | +2.56% | ✅ |
| IWM | -4.21% to +7.05% | +1.83% | ✅ |
| EFA | -2.51% to +2.46% | +0.09% | ✅ |
| EEM | -1.97% to +2.88% | +1.05% | ✅ |
| TLT | -2.11% to +1.54% | +0.57% | ✅ |
| HYG | -0.49% to +0.34% | +0.27% | ✅ |
| GLD | -4.51% to +1.90% | +1.58% | ✅ |

![2025-11-24](charts/2025-11-21_scored.png)

</details>

<details>
<summary>✅ <b>2025-11-21</b>: actual +0.82% · range -2.04% to +1.90% · VaR99 2.66% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-11-20 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.46% to +3.05% | +1.00% | ✅ |
| QQQ | -3.90% to +6.68% | +0.75% | ✅ |
| IWM | -4.51% to +6.49% | +2.83% | ✅ |
| EFA | -2.67% to +2.38% | +1.55% | ✅ |
| EEM | -2.47% to +3.63% | -0.02% | ✅ |
| TLT | -2.04% to +1.68% | +0.30% | ✅ |
| HYG | -0.57% to +0.27% | +0.34% | ❌ |
| GLD | -5.40% to +2.27% | -0.15% | ✅ |

![2025-11-21](charts/2025-11-20_scored.png)

</details>

<details>
<summary>✅ <b>2025-11-20</b>: actual -1.02% · range -1.71% to +1.64% · VaR99 2.34% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-11-19 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.91% to +2.78% | -1.52% | ✅ |
| QQQ | -3.06% to +5.71% | -2.37% | ✅ |
| IWM | -4.16% to +6.32% | -1.85% | ✅ |
| EFA | -2.39% to +2.31% | -1.38% | ✅ |
| EEM | -2.16% to +3.26% | -1.37% | ✅ |
| TLT | -2.28% to +1.76% | +0.39% | ✅ |
| HYG | -0.55% to +0.35% | -0.06% | ✅ |
| GLD | -5.66% to +2.41% | -0.03% | ✅ |

![2025-11-20](charts/2025-11-19_scored.png)

</details>

<details>
<summary>✅ <b>2025-11-19</b>: actual +0.04% · range -1.79% to +1.71% · VaR99 2.39% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-11-18 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.04% to +2.84% | +0.39% | ✅ |
| QQQ | -3.18% to +6.00% | +0.60% | ✅ |
| IWM | -4.36% to +6.57% | -0.02% | ✅ |
| EFA | -2.45% to +2.39% | -0.30% | ✅ |
| EEM | -2.27% to +3.28% | -0.35% | ✅ |
| TLT | -2.29% to +1.73% | -0.20% | ✅ |
| HYG | -0.54% to +0.38% | +0.05% | ✅ |
| GLD | -5.64% to +2.44% | +0.16% | ✅ |

![2025-11-19](charts/2025-11-18_scored.png)

</details>

<details>
<summary>✅ <b>2025-11-18</b>: actual -0.35% · range -1.80% to +1.76% · VaR99 2.42% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-11-17 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -3.02% to +2.83% | -0.84% | ✅ |
| QQQ | -3.18% to +6.24% | -1.22% | ✅ |
| IWM | -4.20% to +6.81% | +0.31% | ✅ |
| EFA | -2.24% to +2.06% | -1.30% | ✅ |
| EEM | -2.32% to +3.18% | -0.50% | ✅ |
| TLT | -2.33% to +1.64% | -0.03% | ✅ |
| HYG | -0.54% to +0.36% | +0.02% | ✅ |
| GLD | -5.31% to +2.25% | +0.73% | ✅ |

![2025-11-18](charts/2025-11-17_scored.png)

</details>

<details>
<summary>✅ <b>2025-11-17</b>: actual -0.91% · range -1.67% to +1.61% · VaR99 2.21% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-11-14 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.58% to +2.63% | -0.93% | ✅ |
| QQQ | -3.00% to +7.09% | -0.85% | ✅ |
| IWM | -3.36% to +5.67% | -1.99% | ✅ |
| EFA | -1.73% to +1.28% | -1.30% | ✅ |
| EEM | -2.05% to +2.53% | -1.18% | ✅ |
| TLT | -2.41% to +1.59% | +0.25% | ✅ |
| HYG | -0.42% to +0.35% | -0.16% | ✅ |
| GLD | -4.29% to +1.57% | -1.15% | ✅ |

![2025-11-17](charts/2025-11-14_scored.png)

</details>

<details>
<summary>✅ <b>2025-11-14</b>: actual -0.28% · range -1.72% to +1.71% · VaR99 2.26% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-11-13 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.72% to +2.85% | -0.02% | ✅ |
| QQQ | -3.06% to +7.70% | +0.08% | ✅ |
| IWM | -3.47% to +5.80% | +0.29% | ✅ |
| EFA | -1.79% to +1.20% | -0.28% | ✅ |
| EEM | -2.07% to +2.60% | +0.05% | ✅ |
| TLT | -2.47% to +1.58% | -0.57% | ✅ |
| HYG | -0.44% to +0.38% | +0.02% | ✅ |
| GLD | -4.24% to +1.57% | -1.80% | ✅ |

![2025-11-14](charts/2025-11-13_scored.png)

</details>

<details>
<summary>✅ <b>2025-11-13</b>: actual -1.35% · range -1.58% to +1.13% · VaR99 1.99% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-11-12 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.14% to +2.34% | -1.66% | ✅ |
| QQQ | -2.66% to +7.01% | -2.04% | ✅ |
| IWM | -3.03% to +4.01% | -2.81% | ✅ |
| EFA | -1.64% to +0.78% | -1.07% | ✅ |
| EEM | -1.98% to +2.35% | -1.17% | ✅ |
| TLT | -2.55% to +1.40% | -0.82% | ✅ |
| HYG | -0.43% to +0.31% | -0.41% | ✅ |
| GLD | -4.87% to +1.57% | -0.81% | ✅ |

![2025-11-13](charts/2025-11-12_scored.png)

</details>

<details>
<summary>✅ <b>2025-11-12</b>: actual +0.24% · range -1.56% to +1.20% · VaR99 1.94% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-11-11 close. 7/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.08% to +2.45% | +0.06% | ✅ |
| QQQ | -2.61% to +7.48% | -0.08% | ✅ |
| IWM | -2.98% to +4.06% | -0.25% | ✅ |
| EFA | -1.52% to +0.77% | +0.59% | ✅ |
| EEM | -1.90% to +2.42% | +0.02% | ✅ |
| TLT | -2.56% to +1.40% | +0.18% | ✅ |
| HYG | -0.41% to +0.31% | -0.20% | ✅ |
| GLD | -4.75% to +1.45% | +1.61% | ❌ |

![2025-11-12](charts/2025-11-11_scored.png)

</details>

<details>
<summary>✅ <b>2025-11-11</b>: actual +0.23% · range -1.60% to +1.60% · VaR99 2.09% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-11-10 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.54% to +2.75% | +0.23% | ✅ |
| QQQ | -3.09% to +7.66% | -0.27% | ✅ |
| IWM | -3.01% to +5.12% | +0.09% | ✅ |
| EFA | -1.62% to +1.30% | +0.73% | ✅ |
| EEM | -2.11% to +2.86% | +0.11% | ✅ |
| TLT | -2.57% to +1.54% | +0.46% | ✅ |
| HYG | -0.37% to +0.36% | +0.11% | ✅ |
| GLD | -4.65% to +1.95% | +0.39% | ✅ |

![2025-11-11](charts/2025-11-10_scored.png)

</details>

<details>
<summary>✅ <b>2025-11-10</b>: actual +1.33% · range -1.59% to +1.48% · VaR99 2.08% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-11-07 close. 6/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.48% to +2.28% | +1.56% | ✅ |
| QQQ | -3.16% to +6.23% | +2.21% | ✅ |
| IWM | -3.53% to +5.51% | +1.00% | ✅ |
| EFA | -1.74% to +1.44% | +1.05% | ✅ |
| EEM | -2.19% to +3.10% | +1.76% | ✅ |
| TLT | -2.33% to +1.60% | -0.02% | ✅ |
| HYG | -0.46% to +0.31% | +0.34% | ❌ |
| GLD | -4.92% to +2.30% | +2.73% | ❌ |

![2025-11-10](charts/2025-11-07_scored.png)

</details>

<details>
<summary>✅ <b>2025-11-07</b>: actual +0.11% · range -1.67% to +1.58% · VaR99 2.17% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-11-06 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.63% to +2.34% | +0.10% | ✅ |
| QQQ | -3.33% to +6.53% | -0.32% | ✅ |
| IWM | -3.67% to +5.81% | +0.52% | ✅ |
| EFA | -1.75% to +1.45% | +0.37% | ✅ |
| EEM | -2.34% to +3.22% | -0.29% | ✅ |
| TLT | -2.28% to +1.69% | -0.21% | ✅ |
| HYG | -0.47% to +0.31% | +0.09% | ✅ |
| GLD | -4.97% to +2.36% | +0.61% | ✅ |

![2025-11-07](charts/2025-11-06_scored.png)

</details>

<details>
<summary>✅ <b>2025-11-06</b>: actual -0.61% · range -1.64% to +1.49% · VaR99 2.15% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-11-05 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.45% to +2.24% | -1.07% | ✅ |
| QQQ | -3.07% to +6.21% | -1.86% | ✅ |
| IWM | -3.56% to +5.50% | -1.77% | ✅ |
| EFA | -1.86% to +1.43% | -0.22% | ✅ |
| EEM | -2.37% to +3.27% | -0.74% | ✅ |
| TLT | -2.29% to +1.59% | +0.90% | ✅ |
| HYG | -0.50% to +0.30% | +0.04% | ✅ |
| GLD | -4.94% to +2.63% | -0.12% | ✅ |

![2025-11-06](charts/2025-11-05_scored.png)

</details>

<details>
<summary>✅ <b>2025-11-05</b>: actual +0.52% · range -1.85% to +1.56% · VaR99 2.35% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-11-04 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.92% to +2.47% | +0.35% | ✅ |
| QQQ | -3.51% to +6.33% | +0.65% | ✅ |
| IWM | -3.85% to +5.65% | +1.44% | ✅ |
| EFA | -2.10% to +1.54% | +0.64% | ✅ |
| EEM | -2.63% to +3.73% | +0.90% | ✅ |
| TLT | -2.10% to +1.55% | -1.09% | ✅ |
| HYG | -0.61% to +0.29% | +0.10% | ✅ |
| GLD | -5.61% to +2.75% | +1.16% | ✅ |

![2025-11-05](charts/2025-11-04_scored.png)

</details>

<details>
<summary>✅ <b>2025-11-04</b>: actual -1.16% · range -1.97% to +1.17% · VaR99 2.44% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-11-03 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.67% to +2.40% | -1.19% | ✅ |
| QQQ | -3.40% to +5.82% | -2.03% | ✅ |
| IWM | -4.35% to +4.87% | -1.73% | ✅ |
| EFA | -2.09% to +0.92% | -1.03% | ✅ |
| EEM | -2.60% to +3.88% | -1.83% | ✅ |
| TLT | -2.13% to +1.32% | +0.22% | ✅ |
| HYG | -0.88% to +0.14% | +0.01% | ✅ |
| GLD | -6.66% to +2.82% | -1.75% | ✅ |

![2025-11-04](charts/2025-11-03_scored.png)

</details>

<details>
<summary>✅ <b>2025-11-03</b>: actual +0.08% · range -1.96% to +1.28% · VaR99 2.42% · backfill</summary>

**Right: inside the predicted 90% range, no VaR breach.** Forecast made after the 2025-10-31 close. 8/8 ETFs landed inside their own 90% range.

| ETF | Predicted 90% range | Actual | Inside? |
|---|---|---|---|
| SPY | -2.74% to +2.47% | +0.19% | ✅ |
| QQQ | -3.32% to +6.15% | +0.48% | ✅ |
| IWM | -4.10% to +4.94% | -0.32% | ✅ |
| EFA | -2.07% to +0.97% | +0.04% | ✅ |
| EEM | -2.55% to +3.70% | +0.63% | ✅ |
| TLT | -2.16% to +1.31% | -0.25% | ✅ |
| HYG | -0.74% to +0.18% | -0.31% | ✅ |
| GLD | -6.07% to +2.57% | +0.18% | ✅ |

![2025-11-03](charts/2025-10-31_scored.png)

</details>
