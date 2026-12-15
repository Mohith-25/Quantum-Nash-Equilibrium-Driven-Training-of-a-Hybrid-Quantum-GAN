"""Download daily adjusted close prices from Yahoo Finance and cache them.

  python scripts/fetch_data.py                       # tickers/dates from configs/finance.yaml
  python scripts/fetch_data.py --tickers SPY TLT GLD --start 2008-01-01

Writes data/prices.csv (date index, one column per ticker). If you cannot reach
Yahoo, put a CSV with the same layout at that path and skip this step.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from qnegan.config import load_config  # noqa: E402


def main():
    cfg = load_config()["data"]
    p = argparse.ArgumentParser()
    p.add_argument("--tickers", nargs="+", default=cfg["tickers"])
    p.add_argument("--start", default=cfg["start"])
    p.add_argument("--end", default=cfg["end"])
    p.add_argument("--out", default=cfg["prices_path"])
    a = p.parse_args()

    import yfinance as yf
    df = yf.download(a.tickers, start=a.start, end=a.end, auto_adjust=True, progress=False)["Close"]
    df = df[a.tickers].dropna(how="any")
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    df.to_csv(a.out)
    print(f"saved {df.shape[0]} days x {df.shape[1]} tickers "
          f"({df.index.min().date()} .. {df.index.max().date()}) to {a.out}")


if __name__ == "__main__":
    main()
