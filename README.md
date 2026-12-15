# QNE-GAN v4: Hybrid Quantum GAN Scenarios for Market Risk

## Real-world problem

Banks and funds hold capital against market losses. Under Basel FRTB that capital rests on Expected Shortfall (ES)
at 97.5%, and the model is backtested by counting days on which losses exceed the 99% Value-at-Risk (VaR). Too many
exceptions raise the capital charge, and over-cautious forecasts lock up capital. Historical simulation reacts
slowly, parametric models have thin tails, and filtered historical simulation (FHS) can only replay shapes it has
already seen.

This project tests whether a **regime-conditioned hybrid quantum-classical GAN** produces one-day VaR/ES forecasts
for an eight-ETF portfolio that survive regulatory-style backtests, and whether the Nash-seeking optimiser or the
quantum prior is responsible for any gain. It makes no claim of quantum advantage.

**QNE** means a hybrid quantum generator trained with **classical** Nash-seeking dynamics: extragradient with a
consensus term, then a PSRO meta-game solved exactly by linear programming. It does not mean equilibria of quantum
games. In the config it is `train.method=qne`.

## Data provenance

All finance experiments use **real daily adjusted closes** of SPY, QQQ, IWM, EFA, EEM, TLT, HYG and GLD from Yahoo
Finance, January 2008 to October 2025, plus a forward period extended daily. No synthetic data is used in any finance
experiment. The price file is pinned by its SHA-256 checksum. See [DATA.md](DATA.md) for cleaning, splits and
limitations, and [MODEL_CARD.md](MODEL_CARD.md) for intended use and known failure modes.

| Split | Dates | Days | Used for |
|---|---|---|---|
| Train | 2008-04-01 to 2017-12-29 | 2,457 | GARCH filter, scalers, GAN |
| Validation | 2018-01-02 to 2019-12-31 | 503 | checkpoint, calibration, champion |
| Test | 2020-01-02 to 2025-10-31 | 1,467 | reporting only (but it informed the v3 design; see DATA.md) |
| Forward | 2025-11-03 onward | growing | daily forecasts labelled `live` or `backfill` |

## Quickstart

```bash
pip install -r requirements.lock && pip install -e . --no-deps   # pinned versions (or requirements.txt)
qnegan verify-data                    # checks data/prices.csv against the configured SHA-256
python -m pytest -q                   # unit, system and end-to-end tests
qnegan train                          # one run with configs/finance.yaml (6-qubit QNE)
qnegan dashboard                      # http://localhost:8501
qnegan api                            # http://localhost:8000/docs
```

## Reproducing the paper

| Step | Command | Time (8-core laptop CPU) |
|---|---|---|
| Data | `qnegan verify-data` (or `qnegan fetch-data`, which changes the checksum) | seconds |
| All v4 market-data experiments, in priority order, resumable | `qnegan grid --plan v4 --seeds 0 1 2 3 4 --out results/finance_v4 --threads 2 --workers 4` | about 6 to 8 h |
| Synthetic sanity checks (10 seeds) | `python run_experiments.py --exp ring --seeds 0 1 2 3 4 5 6 7 8 9 --skip-existing` then the same with `--exp digits --gens quantum` | about 1 h |
| Tables, registry, champion | `qnegan collect --out results/finance_v4` | minutes |
| CSV summaries and LaTeX fragments | `qnegan summarize --out results/finance_v4` | minutes |
| Figures | `python paper/make_figures.py` | minutes |
| Paper and consistency check | `cd paper && latexmk -pdf main.tex`, then `python scripts/check_consistency.py` | minutes |

`make all` runs these steps in order. On Windows without `make`, run the commands above. Each grid section can be
run on its own: `v4_optimizers`, `v4_controls`, `v4_validation`, `v4_psro`, `v4_ablations`. Add `--dry-run` to list
the remaining runs with a time estimate. Interrupted grids resume and skip finished runs.

## Command line

| Command | What it does |
|---|---|
| `qnegan fetch-data` / `qnegan verify-data` | Download prices / check their checksum |
| `qnegan train [--set k=v ...]` | One end-to-end run |
| `qnegan grid --plan PLAN --seeds ...` | Parallel, resumable grid with retries (`--background` detaches) |
| `qnegan collect` | Comparison tables, registry, champion (rule v4.0) and HTML report |
| `qnegan summarize` | `results/<dir>/summary/*.csv` and `paper/generated/*.tex` from stored runs |
| `qnegan reevaluate [run ...]` | Re-score finished runs without retraining |
| `qnegan predict [--backfill-from DATE]` | Score yesterday and forecast the next trading day (live mode) |
| `qnegan export` / `qnegan import-results` / `qnegan package-project` | Bundles for Kaggle / Colab |
| `qnegan api`, `qnegan dashboard`, `qnegan benchmark` | Serving and throughput |

Key configuration switches in `configs/finance.yaml` (all validated):

| Key | Values |
|---|---|
| `train.method` | `alt_gda`, `sim_gda`, `optimistic`, `extragradient`, `qne` |
| `model.generator`, `model.n_qubits`, `model.latent_dim`, `model.match_params` | quantum 6 or 8 qubits; classical latent 6 or 11, parameter-matched |
| `psro.payoff` | `gan_value` or `fz0` (tail-sensitive meta-game over validation blocks) |
| `validation.scheme` | `single` (2018-2019) or `blocked_rolling` (stress-inclusive blocks with embargo) |
| `risk.exception_level`, `risk.score_level` | 0.99 for exceptions, 0.975 for FZ0 / Z2 / calibration / champion |
| `runtime.deterministic`, `runtime.threads` | deterministic kernels and seeded RNGs; thread count recorded per run |

## Results summary

Every number below comes from stored results. The paper's tables are generated by `qnegan summarize`.

- **The volatility filter** made the system workable. v2 without it failed every 99% backtest (2.3% to 26% exceptions).
- **v3, one run per generator, 2020-2025:** the best single generators matched FHS on FZ0. The classical single
  generator passed every coverage test. The champion (classical Nash mixture, calibrated on validation) passed
  coverage but was significantly worse than FHS on FZ0 (DM p = 0.017).
- **The quantum prior did not help:** the six-qubit single generator failed Kupiec and under-covered single assets
  in every v3 run.
- **v4 five-seed experiments** (optimisers, matched controls, stress-inclusive validation, FZ0 meta-game,
  ablations): see `results/finance_v4/summary/` and Sections 8.5 to 8.9 of the paper.
- **After the cut-off,** most scored days were backfilled and only a few were issued live. The 95% VaR and the
  90% range were far too wide. The 99% VaR had one breach, a test with little power. See `predictions/PREDICTIONS.md`.

## Limitations

The study covers one equal-weight long-only portfolio of eight US-listed ETFs at a one-day horizon. It uses adjusted
closes and exact simulation of the circuit; no hardware was used. The 2020-2025 test period informed the v3 design,
and the live forward track is short. Results are bit-reproducible only for a fixed seed and thread count. Outputs
are risk forecasts, **not trading signals or investment advice**.

## Compute requirements

CPU only; no GPU is needed. A six-qubit QNE run takes about 16 min with 3 threads, or 20 to 25 min with 2 threads
when four runs share 8 cores. Classical runs take 3 to 11 min. Peak memory is under 2 GB per run and is recorded in
each manifest. The full v4 grid has 90 runs. Disk use is about 5 MB per run with `model.pt`.

## REST API

| Route | Purpose |
|---|---|
| `GET /v1/health`, `GET /v1/ready` | Liveness / readiness |
| `GET /v1/models`, `GET /v1/presets` | Registry and champion; stored regimes |
| `POST /v1/risk`, `POST /v1/scenarios` | VaR 95/99, ES 97.5 and scenarios; weights must be non-negative and sum to 1 |
| `GET /v1/backtests/{run}`, `GET /v1/backtests/{run}/assets` | Portfolio and per-asset backtests |
| `GET /v1/comparisons/optimizers`, `GET /v1/comparisons/controls` | v4 comparison summaries |
| `GET /v1/report` | HTML report |

Risk responses include `run_id`, `levels`, `regime_vector`, `generated_at` and `mode`. Set `QNE_API_KEY` to require
`X-API-Key`.

## Dashboard

Eight pages: Risk Overview · Data and Method · Forecast Track Record · Backtest Results · VaR Backtest Paths ·
Stress Lab · Equilibrium Diagnostics · Reports and Runs.

## Docker

```bash
docker compose up --build          # API on :8000, dashboard on :8501
```

## Layout

```
configs/finance.yaml        validated settings
qnegan/                     config, quantum simulator, Nash optimisers + registry, grid, registry, summaries, CLI
qnegan/finance/             data (splits, blocked validation), volatility, models (generator factory), psro,
                            risk (backtests, Z2 p-value), live (forecast provenance), assets, service
app/api.py · app/dashboard.py
paper/main.tex · paper/generated/ · paper/make_figures.py · scripts/check_consistency.py
tests/                      unit, system and end-to-end tests; tests/fixtures for CI only
```

See [CHANGELOG.md](CHANGELOG.md) for the changes from v3 to v4.
