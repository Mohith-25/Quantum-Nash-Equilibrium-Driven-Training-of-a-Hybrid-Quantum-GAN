# QNE-GAN v2: Equilibrium-Certified Hybrid Quantum GAN for Market-Risk Scenario Generation

> Title for the course: **Quantum Nash Equilibrium-Driven Optimized Training of GANs**
> Subtitle: *applied to Value-at-Risk and Expected-Shortfall forecasting for a multi-asset portfolio.*

This guide supersedes the v1 guide for the project framing. The v1 toy
experiments (8-Gaussian ring, 8×8 digits, see `PROJECT_GUIDE.md` and
`results/RESULTS.md`) become the **method-validation chapter** of the report.

## What changed in v3 (read this first)

The v2 seed-0 runs showed that the pipeline worked but every GAN failed the 99% VaR backtest
(2.3–26% exceptions against a 1% target), and they exposed several bugs. v3 fixes the causes:

| Problem found in v2 | v3 change | Where |
|---|---|---|
| The generator had to learn volatility scaling from 3 market-wide features | Per-asset **GARCH(1,1) filter** (fitted on train, info ≤ t−1); the GAN generates standardised innovations, and scenarios are rescaled by each asset's volatility forecast | `qnegan/finance/volatility.py`, `data.py` |
| Thin regime description | Five conditions: 5- and 20-day vol, 5-day return, 60-day average correlation, 60-day drawdown | `data.py` |
| The last checkpoint was used, even when training had drifted | Every 250 steps the generator is scored on **validation FZ0**; the best checkpoint is kept | `pipeline.train` |
| One diverged best response poisoned the Nash mixture (Wasserstein ≈ 4e17) | PSRO payoffs on held-out data, gradient clipping, and a **sanity gate** on typical and stressed days | `psro.py` |
| FZ0 exploded (≈1e5) when a forecast ES ≤ 0 | Forecast sanitising plus an `invalid_forecasts` count | `risk.py` |
| 6 qubits gave only a 6-dimensional latent for 8 assets, so some assets were under-dispersed (per-asset exception rates up to 17%) | **8 qubits** by default; 6 qubits kept as an ablation | `configs/finance.yaml` |
| Portfolio-only checks hid per-asset mistakes | **Per-asset 99% backtests** and a champion rule that requires them | `risk.asset_backtest`, `registry.py` |
| No significance testing | **Diebold–Mariano** tests against FHS; 95% t-intervals across seeds | `risk.py`, `grid.py` |
| Training speed | Closed-form first quantum layer and a view-based RY layer: quantum training about 1.8× faster | `quantum.py` |

Selection discipline: validation (2018–2019) is used for checkpoint selection, calibration and
the champion. The test period (2020–2025) is used only for reporting.

---

## 1. The real-world problem

Every bank and asset manager must forecast tomorrow's possible losses: **Value-at-Risk (VaR)** and, under
Basel FRTB, **Expected Shortfall (ES 97.5%)**. Models are judged by **regulatory backtests**; too many
exceptions push the bank into the Basel "yellow" or "red" zone and raise capital requirements.

The industry workhorses each have a known weakness:

| Method | Weakness |
|---|---|
| Historical simulation (250 days) | Slow to react; under-estimates risk at the start of a crisis |
| Parametric normal / EWMA RiskMetrics | Thin tails; misses crash correlation |
| Filtered historical simulation | Strong, but only re-scales *past* shapes and cannot imagine new joint moves |

**Generative scenario models** can produce new, regime-consistent *joint* scenarios for any portfolio from
one model. GANs are the natural tool, but GAN training is an unstable game. Quantum finance work
(Woerner & Egger 2019; Stamatopoulos et al. 2020) needs a **quantum-loaded distribution**, which is exactly
what a quantum generator provides, before quantum amplitude estimation can price risk.

## 2. Research gap and contributions

**Gaps**
1. Quantum GANs for finance (Zoufal et al. 2019) learn *unconditional*, low-dimensional distributions,
   are trained with plain gradient descent, and are never evaluated with regulatory backtests.
2. GAN-for-finance papers (Takahashi 2019; Wiese 2020, Quant GANs) report stylised facts, not
   Basel-style VaR/ES backtests against industry baselines.
3. No QGAN work certifies how close training got to a **Nash equilibrium**.

**Contributions** (what you claim in the report)
- **C1. Regime-conditioned hybrid quantum generator.** A parameterised quantum circuit acts as a learned
  latent prior. Market-regime conditions are re-uploaded into the circuit, and a classical head decodes
  an 8-asset joint return scenario.
- **C2. Two-level Nash-equilibrium training.**
  - *In-loop:* Nash-seeking game dynamics (extragradient + consensus optimisation).
  - *Population-level:* PSRO / double oracle. The final generator is the **exact mixed-strategy Nash
    equilibrium** of a population meta-game, solved by linear programming, with exploitability (NashConv)
    reported as an equilibrium certificate.
- **C3. Regulatory-grade evaluation.** Out-of-sample 2020–2025 (COVID crash, 2022 rate shock): Kupiec,
  Christoffersen, Basel traffic light, Acerbi–Szekely ES test, and proper scoring rules (pinball, FZ0).
  Comparison against four industry baselines and a parameter-matched classical ablation.
- **C4. Production engineering.** Config-driven pipeline, experiment tracking, unit and end-to-end
  tests, CI, REST API, Docker, and an interactive risk dashboard.

> Novelty check: search Google Scholar for "conditional quantum GAN value at risk", "quantum GAN PSRO",
> and "quantum generative model backtesting" before finalising. Soften the claim if you find close work.

## 3. Reading list (additions to the v1 list)

**Quantum finance**
- Zoufal, Lucchi & Woerner, *Quantum GANs for learning and loading random distributions*, npj QI 5, 103 (2019).
- Woerner & Egger, *Quantum risk analysis*, npj QI 5, 15 (2019).
- Stamatopoulos et al., *Option pricing using quantum computers*, Quantum 4, 291 (2020).
- Herman et al., *Quantum computing for finance*, Nature Reviews Physics (2023). A survey for the intro.
- Rudolph et al., *Generation of high-resolution handwritten digits with an ion-trap quantum computer*,
  PRX (2022). The quantum-latent-prior idea behind C1 (verify the citation).

**GANs for finance**
- Takahashi, Chen & Tanaka-Ishii, *Modeling financial time-series with GANs*, Physica A (2019).
- Wiese, Knobloch, Korn & Kretschmer, *Quant GANs: deep generation of financial time series*, Quantitative Finance (2020).

**Game theory / equilibrium**
- Lanctot et al., *A Unified Game-Theoretic Approach to Multiagent RL*, NeurIPS 2017 (PSRO).
- McMahan, Gordon & Blum, *Planning in the presence of cost functions controlled by an adversary*, ICML 2003 (double oracle).
- Arora et al., *Generalization and Equilibrium in GANs*, ICML 2017 (MIX+GAN).
- Plus the v1 list: Mescheder 2017, Gidel 2019, Daskalakis 2018, Grnarova 2019.

**Risk management**
- Kupiec, *Techniques for verifying the accuracy of risk measurement models*, J. Derivatives (1995).
- Christoffersen, *Evaluating interval forecasts*, International Economic Review (1998).
- Acerbi & Szekely, *Backtesting expected shortfall*, Risk (2014).
- Patton, Ziegel & Chen, *Dynamic semiparametric models for expected shortfall (and VaR)*, J. Econometrics (2019). Source of the FZ0 loss.
- Barone-Adesi, Giannopoulos & Vosper, *VaR without correlations…*, J. Futures Markets (1999). Source of FHS.
- J.P. Morgan, *RiskMetrics Technical Document* (1996); Basel Committee, *Minimum capital requirements for market risk* (FRTB, 2019).

## 4. Data

- **Assets (8 ETFs):** SPY, QQQ, IWM (US equity), EFA, EEM (international and emerging equity),
  TLT (rates), HYG (credit), GLD (gold). Daily adjusted closes from Yahoo Finance, 2008–2025.
- **Leakage-free splits:**

  | Split | Dates | Trading days | Includes |
  |---|---|---|---|
  | Train | 2008–2017 | 2,497 | Global financial crisis |
  | Validation | 2018–2019 | 503 | Q4-2018 sell-off |
  | Test | 2020–Oct 2025 | 1,467 | COVID crash, 2022 rate shock |

- **Volatility filter:** per-asset GARCH(1,1), fitted by quasi-maximum likelihood on the training split and
  applied causally (the forecast for day t uses returns up to t−1). Verified in `tests/test_accuracy.py`.
- **Conditions (known at t−1):** log 5-day and 20-day realised volatility, 5-day return and 60-day drawdown of
  the equal-weight market factor, and the 60-day average pairwise correlation. All scaling uses training
  statistics only (verified in `tests/test_finance.py`).

## 5. Architecture

```
 market history ──► regime features c_t (vol5, vol20, ret5; info ≤ t-1)
                          │
     latent z ~ U(-π,π)^8 │
            ┌─────────────▼───────────────────────────────┐
            │ QUANTUM LATENT PRIOR (8 qubits × 4 layers)  │
            │  per layer: RY(z + θ_l + W_l c) on each      │
            │  qubit, then a CZ entangling chain           │
            │  readout <Z_i>, <Z_i Z_i+1>  (15 features)   │
            │  [+ optional shot noise / depolarising]      │
            └─────────────┬───────────────────────────────┘
                          ▼
            classical head MLP([features, c]) → 8 innovations ε̂_t
                          │   × GARCH volatility σ_t (per asset, info ≤ t−1)
                          ▼
                     8 joint returns r̂_t = σ_t ⊙ ε̂_t
                          │
            conditional discriminator D(r, c)
                          │
   ┌──────────────────────▼──────────────────────────────────┐
   │ LEVEL 1: Nash-seeking dynamics (extragradient +          │
   │          consensus), duality gap monitored               │
   │ LEVEL 2: PSRO — population of checkpoints + best         │
   │          responses → payoff matrix → LP → mixed Nash σ_G │
   │          exploitability (NashConv) = equilibrium cert.   │
   └──────────────────────┬──────────────────────────────────┘
                          ▼
   2,000 scenarios / day → portfolio P&L → VaR95, VaR99, ES97.5
                          ▼
   backtests vs HS, Normal, EWMA, FHS  →  dashboard / REST API
```

## 6. Code map

| Path | Role |
|---|---|
| `configs/finance.yaml` | Every hyperparameter; override any key with `--set key=value` |
| `scripts/fetch_data.py` | Download and cache prices |
| `qnegan/finance/data.py` | Returns, conditions, time splits, scalers |
| `qnegan/finance/volatility.py` | GARCH(1,1) / EWMA volatility filter |
| `qnegan/pipeline.py`, `grid.py`, `registry.py`, `report.py`, `bundle.py`, `cli.py` | One run, the grid, champion selection, HTML report, import/export, the `qnegan` command |
| `qnegan/finance/models.py` | Hybrid quantum generator, classical ablation, conditional discriminator |
| `qnegan/nash.py` | Nash-seeking optimisers (v1, now condition-aware) |
| `qnegan/finance/psro.py` | LP Nash solver, mixture generator, PSRO loop, exploitability |
| `qnegan/finance/risk.py` | VaR/ES, Kupiec, Christoffersen, traffic light, Z2, pinball, FZ0, baselines |
| `scripts/run_finance.py` | One end-to-end run → `results/finance/<run>/` |
| `scripts/run_finance_grid.py` | The main comparison (4 configs × seeds) → `comparison_test.md` |
| `qnegan/finance/service.py` | Inference layer shared by the API and dashboard |
| `app/api.py`, `app/dashboard.py` | FastAPI service and Streamlit dashboard |
| `tests/` | 39 tests: Nash solver, backtests, GARCH, no-leakage, PSRO gate, config schema, champion rule, bundles, end-to-end API |
| `Dockerfile`, `.github/workflows/ci.yml` | Container and CI |

## 7. Evaluation protocol (report all on the test split; tune only on validation)

| Question | Metric | Pass / better |
|---|---|---|
| Right number of VaR exceptions? | Exception rate, Kupiec POF p-value | ≈1% (99%), p > 0.05 |
| Exceptions not clustered? | Christoffersen conditional-coverage p | p > 0.05 |
| Regulator view | Basel traffic light, max exceptions per 250 days | Green (≤ 4) |
| ES calibrated? | Acerbi–Szekely Z2 | ≈ 0 (> 0 means ES too small) |
| Which model forecasts best overall? | FZ0 joint VaR/ES loss, pinball loss | Lower is better |
| Capital cost | Mean VaR99 | Lower, *given* the backtests pass |
| Realistic scenarios? | Wasserstein-1, kurtosis error, correlation error | Lower is better |
| Equilibrium reached? | Duality gap, PSRO exploitability | Decreasing toward 0 |

Ablations that make the study rigorous:
1. Quantum vs classical prior with the identical head (isolates the quantum circuit).
2. QNE vs Alt-GDA (isolates the Nash machinery).
3. Single generator vs Nash mixture (isolates PSRO).
4. Shot noise and depolarising noise (hardware realism): `--set model.shots=1000` or `model.noise_p=0.01`.
5. Three seeds for everything you put in a table.

## 8. 2–3 week plan

| Days | Work |
|---|---|
| 1–2 | Read the risk-management and PSRO papers; run `pytest`; run the pipeline once; open the dashboard |
| 3–5 | Main grid with 3 seeds (`run_finance_grid.py --seeds 0 1 2`); tune γ / steps on **validation only** |
| 6–7 | Ablations: noise/shots, PSRO iterations, circuit depth |
| 8–10 | Write the report: problem → gap → method → validation (v1 toys) → finance results → limitations |
| 11–12 | Slides plus a live dashboard demo; rehearse |
| 13–15 | Buffer; optional PennyLane port of the circuit or an IBM Quantum noise-model run |

## 9. Presentation outline (15 minutes)

1. **Hook:** March 2020. Historical-simulation VaR breached day after day (show the backtest chart).
2. Problem: VaR/ES, Basel backtesting, and why the standard models fail in crises.
3. Why generative scenarios, and why GAN training is a game.
4. Nash equilibrium in one slide: GDA rotates; extragradient and consensus damp the rotation.
5. Quantum generator: the circuit diagram, and the Born rule as a mixed strategy.
6. PSRO: payoff matrix → LP → equilibrium mixture, with the exploitability curve.
7. Architecture diagram (Section 5).
8. Method validation on toys (v1): stability and duality gap.
9. **Main result:** backtest table against HS / Normal / EWMA / FHS.
10. Ablations: quantum vs classical, QNE vs GDA, mixture vs single, noise.
11. **Live demo:** dashboard stress lab. Set the regime to "COVID crash" and watch VaR and correlations jump.
12. Engineering: tests, CI, API, Docker, tracking.
13. Limitations and honest claims (below).
14. Future work: real hardware, amplitude-estimation VaR, multi-day horizons.

**Honest claims to make**
- No quantum advantage is claimed. The circuit is simulated exactly, and the classical ablation is reported side by side.
- What *is* claimed: a working, equilibrium-certified training procedure for hybrid quantum generators,
  evaluated with the same tests a bank's model-validation team would use.
