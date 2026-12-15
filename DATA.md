# Data

All finance experiments use **real historical market data**. No synthetic data is used in
any finance experiment. The synthetic ring and digits problems (`results/ring`,
`results/digits`) exist only to test the optimisers.

## Source and files

| File | Contents | Used for |
|---|---|---|
| `data/prices.csv` | Daily adjusted closes of SPY, QQQ, IWM, EFA, EEM, TLT, HYG and GLD, 2008-01-02 to 2025-10-31, 4,488 rows | Every training, validation and test result |
| `data/prices_live.csv` | The same eight tickers from 2008 onward, extended by `qnegan predict` after every US close | Post-cut-off forecasts only |
| `tests/fixtures/prices_fixture.csv` | `prices.csv` cut at 2020-12-31 and rounded to four decimals | CI smoke tests only, never reported |

- **Source:** Yahoo Finance through `yfinance` (`auto_adjust=True`), downloaded with `qnegan fetch-data`.
- **Checksum:** SHA-256 of `data/prices.csv` is
  `89f6f9414eb4eca5e8471ede750ee5b0dabc960a61b0d7ec2b1aefd7844962aa`. It is stored as
  `data.sha256` in `configs/finance.yaml`, and every run stops if the file differs.
  `qnegan verify-data` checks it by hand. The daily job checks that the champion's training
  file is unchanged before it forecasts.

## Cleaning

1. Adjusted closes, so splits and dividends are folded into the price.
2. Rows where any of the eight tickers is missing are dropped at download time.
3. Log returns are computed: 4,487 return days.
4. The first 60 return days are dropped because the 60-day correlation and drawdown features
   need a warm-up. That leaves 4,427 modelled days.
5. Nothing else is done: no outlier removal and no winsorising. Crisis days stay in the data.

## Splits

| Split | Dates | Days | Used for |
|---|---|---|---|
| Train | 2008-04-01 to 2017-12-29 | 2,457 | GARCH filter, scalers, GAN weights |
| Validation | 2018-01-02 to 2019-12-31 | 503 | checkpoint, calibration factor, champion |
| Test | 2020-01-02 to 2025-10-31 | 1,467 | reporting only |
| Forward | 2025-11-03 onward | growing | daily forecasts, each labelled `live` or `backfill` |

`validation.scheme=blocked_rolling` replaces the validation period with three stress-inclusive
blocks: Jul to Dec 2011, Aug 2015 to Feb 2016, and 2018 to 2019. Training then excludes 60 trading
days on each side of every block. The test split is identical in both schemes.

**The test period is not untouched evidence for v3/v4.** It was never used to fit or select a model. However, the
v2 to v3 design changes (volatility filter, PSRO sanity gate, per-asset champion rule) were made after v2 failed on it.
The forward period after 2025-10-31 is the cleaner out-of-sample check.

## Limitations

- Adjusted closes are not tradable prices. Yahoo revises its adjustment factors when new dividends arrive, so
  re-downloading history can change old prices (the checksum detects this).
- US-listed ETFs only; one equal-weight, long-only portfolio; one-day horizon.
- No transaction costs, liquidity or intraday information.
