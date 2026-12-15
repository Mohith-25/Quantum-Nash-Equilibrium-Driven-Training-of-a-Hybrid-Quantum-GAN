# Changelog

## v4.0 (2026-11-28): v3 to v4

### Experiments
- Real-data optimiser comparison (`--plan v4_optimizers`): alt_gda, optimistic, extragradient and qne for the
  6-qubit quantum and 11-latent classical generators, 5 seeds each, all under the v3 protocol.
- Matched controls (`v4_controls`): 8-qubit quantum and a parameter-matched 6-latent classical generator. With the
  6-qubit quantum and 11-latent classical runs above, this gives four models under one protocol.
- Stress-inclusive validation (`v4_validation`): a blocked hold-out of 2011 H2, Aug 2015 to Feb 2016 and 2018-2019,
  with a 60-day embargo. The test period is unchanged.
- Tail-sensitive PSRO (`v4_psro`): the meta-game payoff is each generator's FZ0 on validation blocks.
- Ablations re-run with 5 seeds (`v4_ablations`): EWMA filter, 6 layers, depolarising noise, no filter.
- Synthetic sanity checks extended to 10 seeds, with bootstrap CIs and a Brown-Forsythe test of the seed spread.

### Code
- Optimiser registry `qnegan.nash.OPTIMIZERS` / `resolve_optimizer`. v3 names still work, and the toy trainer
  accepts the registry names.
- Generator factory `qnegan.finance.models.build_generator`: quantum `n_qubits`; classical `latent_dim` and
  `match_params`. Parameter counts are stored in every manifest.
- `psro.payoff` (`gan_value` | `fz0`), `psro.fz0_blocks`.
- `validation.scheme` (`single` | `blocked_rolling`), `validation.blocks`, `validation.embargo_days`. Baselines are
  computed on the full history and indexed by date, so both schemes give identical baselines.
- Explicit levels `risk.exception_level` (0.99) and `risk.score_level` (0.975). `risk.es_alpha` is kept as an alias.
- Monte Carlo p-value for the Acerbi-Szekely Z2 test (`risk.z2_sims`, column `es_z2_p`).
- Champion rule v4.0: compares only runs with the same validation scheme and uses runs under 1,000 steps only when no full-length run exists. The
  version is stored in `champion.json` and `registry.json`, and v3 results give the same champion as before.
- Deterministic mode (`runtime.deterministic`); the manifest records threads, peak memory, optimiser, validation
  scheme, payoff and levels.
- `data.sha256`: the price-file checksum is verified at the start of every run. New `qnegan verify-data`.
- Grid runner: fixed the v3 crash ("forrtl: error (200) ... window-CLOSE event", exit 0xC000013A, caused by the
  Intel Fortran console handler, not by memory). Children now start with no console and with
  `FOR_DISABLE_CONSOLE_CTRL_HANDLER=1`. Retries are added, stale "running" runs restart, attempts append to the log,
  and new `--threads`, `--retries` and `--dry-run` flags print a wall-clock estimate.
- Forecast job: every record has `issued_at` and `mode` (`live` | `backfill`). Backfilled records can never become
  live (`check_provenance`). The scorecard reports live and backfilled days separately. Downloads are retried 3
  times, and the champion's training-price checksum is verified.
- `qnegan summarize` (`qnegan/summaries.py`) writes CSV summaries, LaTeX table fragments, number macros and a source
  manifest from stored results. `scripts/check_consistency.py` cross-checks the paper.
- `paper/make_figures.py` adds the v4 optimiser and control figures and marks live days in the forward-track figure.
- API (additive, `/v1`): responses gain `run_id`, `levels`, `regime_vector`, `generated_at`, `mode` and a
  disclaimer. Weights must be non-negative and sum to 1. New routes: `/v1/backtests/{run}/assets`,
  `/v1/comparisons/optimizers`, `/v1/comparisons/controls`. The default results folder is the newest one with a
  champion.
- Dashboard: eight pages with statement-style titles. A new Data and Method page; the Forecast Track Record page
  shows live and backfilled days separately; Backtest Results shows the v4 summaries. Every page carries the
  "not a trading signal or investment advice" notice, and calibration caveats are shown.
- Tests: from 39 to 59. New tests cover parameter matching, the optimiser registry, the FZ0 payoff, leakage-free
  blocked validation, the Z2 p-value, live/backfill provenance, API weights, determinism and the dashboard titles.
- CI: lint, tests, a tiny v4 smoke grid and the end-to-end API test, all on `tests/fixtures/prices_fixture.csv`.
- Reproducibility: `requirements.lock`, `Makefile`, `psutil` dependency, pinned torch in Docker and CI.
- Docs: rewritten README, new MODEL_CARD.md, DATA.md and this changelog.

### Paper
- New problem statement and Research Gap (with literature search), a Data subsection, the QNE definition, an honest
  account of the test period, the post-cut-off track promoted with live and backfilled days separated, explicit
  VaR/ES levels with Z2 p-values, the toy problems moved to an appendix, five new v4 results subsections, and a
  Summary of Findings table.
- Every table and quoted result is read from `paper/generated/`.
- Corrections found by the consistency check: SPY filtered kurtosis is 2.2 (paper said 2.1) and HYG is 6.2 (paper
  said 6.1). Two DM p-values in Table 3 differ in the third decimal (0.425 and 0.412; the paper said 0.426 and
  0.413). The track record now includes the forecasts scored since the v3 paper (267 days, 3 issued live).

### Not done in this release
- The LaTeX PDF was not compiled: no TeX distribution is installed on the build machine.
- The Docker image was not rebuilt: Docker is not installed on the build machine.
- No release tag: the project folder is not a git repository.
- `qnegan.__version__` was raised to 4.0.0 only after the v4 grid finished, so v4 run manifests record
  `code_version` 3.0.0.
