# Model Card: QNE-GAN market-risk scenario generator

## Model

- **Type:** a conditional GAN. The generator is a hybrid: a 6-qubit, 4-layer parameterised circuit, simulated
  exactly, feeds a 2-layer MLP head with 5,936 parameters. The critic is a spectrally normalised MLP. Both sit on a
  per-asset GARCH(1,1) volatility filter. Classical controls replace the circuit with a Gaussian latent of 6 or
  11 dimensions and have matched parameter counts.
- **Training:** QNE means a hybrid quantum generator trained with **classical** Nash-seeking dynamics: extragradient
  with consensus (gamma = 0.1), then a PSRO meta-game over checkpoints solved exactly by linear programming. It does
  not mean equilibria of quantum games.
- **Inputs:** five regime features (5-day and 20-day market volatility, 5-day return, 60-day average correlation,
  60-day drawdown) and per-asset GARCH volatility, all computed from information up to the previous close.
- **Outputs:** joint next-day log-return scenarios for SPY, QQQ, IWM, EFA, EEM, TLT, HYG and GLD, and from them
  VaR 95/99%, ES 97.5% and per-asset VaR 99%.
- **Served model:** the champion chosen on validation data only (rule version stored in `champion.json`). The daily
  forecast job uses the v3 champion `classical_qne_s0 · QNE-GAN (Nash mixture) (calibrated)` so that its forward
  track record stays comparable.

## Intended use

Research and teaching: studying how GAN training dynamics, quantum latent priors and model selection affect VaR/ES
backtests on a small multi-asset portfolio.

## Not intended for

- **Trading.** The outputs are risk forecasts (loss ranges and limits), not trading signals, price targets or
  investment advice. Direction accuracy after the cut-off is at chance (about 48%).
- **Regulatory capital or production risk management.** The model has not been validated for that.
- Portfolios other than long-only weights on the eight ETFs, horizons other than one day, or other markets.

## Evaluation

The backtests run on 2020-2025 (1,467 days) against historical simulation, parametric normal, EWMA and filtered
historical simulation (FHS). They cover Kupiec, Christoffersen, Basel traffic light, Acerbi-Szekely Z2 with a Monte
Carlo p-value, FZ0, Diebold-Mariano against FHS, and per-asset coverage. Exceptions are counted at VaR 99%; scores
use (VaR 97.5%, ES 97.5%). See `paper/main.tex` and `results/finance_v4/summary/`.

## Known failure modes

1. **The 2022 joint equity-bond sell-off.** In 2022 equities and long Treasuries fell together. The six-qubit
   quantum generator put too little weight on that joint move. It had 11 exceptions in 2022 and red-zone windows
   ending December 2022 to May 2023.
2. **Per-asset under-coverage.** Portfolio coverage can look fine while single assets are badly under-covered. Every
   v3 six-qubit run under-covered at least one ETF, with worst-asset 99% exception rates of 7% to 28%. Always read
   the per-asset backtest (`GET /v1/backtests/{run}/assets`).
3. **Calibration shift between calm and stress periods.** Calibration factors fitted on the calm 2018-2019 validation
   period were below one for single generators. They made forecasts less cautious in 2020-2025 and cost the Kupiec
   pass. The champion's factor of 1.72 made its post-cut-off 95% VaR and 90% range far too wide (96.6% of returns
   inside the 90% range).
4. **Over-reaction after a crash.** In March 2020 the champion's VaR rose above 15%, far beyond realised losses, and
   its FZ0 was significantly worse than FHS.
5. **Unreliable equilibrium mixtures.** Mixture exception rates ranged from 0.14% to 31% across v3 runs.
6. **First-day blindness.** All inputs are lagged one day, so no version can anticipate the first day of a crash.
7. **Reproducibility.** Results are bit-identical for a fixed seed and thread count but change with the thread count.

## Ethical and practical notes

Under-stated risk can lead to excessive exposure; over-stated risk locks up capital. Use with independent
validation, and never as the sole input to a financial decision.
