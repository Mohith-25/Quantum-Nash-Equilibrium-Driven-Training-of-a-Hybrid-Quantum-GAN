"""Market data pipeline: log returns, volatility filter, regime conditions and leakage-free splits.

For each trading day t the model sees a condition vector c_t built ONLY from
returns up to t-1 and must generate the joint vector of standardised innovations
eps_t = r_t / sigma_t, where sigma_t is a per-asset volatility forecast (also
info <= t-1, fitted on the training split only, see volatility.py).

Conditions (equal-weight market factor and cross-section, all shifted by one day):
  log_vol_5d     log 5-day realised volatility
  log_vol_vw     log realised volatility over `vol_window` days (default 20)
  ret_5d         5-day cumulative return
  avg_corr       average pairwise correlation of the assets over `corr_window` days
  drawdown       drawdown of the market factor from its `corr_window`-day high
All conditions are standardised with training-period statistics.
"""
import hashlib
from dataclasses import dataclass

import numpy as np
import pandas as pd
import torch

from qnegan.finance.volatility import VolFilter

COND_NAMES = ["log_vol_5d", "log_vol_vw", "ret_5d", "avg_corr", "drawdown"]
COND_LABELS = {"log_vol_5d": "5-day vol (ann. %)", "log_vol_vw": "20-day vol (ann. %)",
               "ret_5d": "5-day return (%)", "avg_corr": "avg. correlation", "drawdown": "drawdown (%)"}


@dataclass
class Split:
    dates: pd.DatetimeIndex
    x: torch.Tensor          # (T, d) scaled innovations (model space)
    c: torch.Tensor          # (T, k) standardised conditions
    r: np.ndarray            # (T, d) raw log returns
    sigma: np.ndarray        # (T, d) volatility forecasts (info <= t-1)
    pos: np.ndarray = None   # (T,) positions of these days in the full chronological history

    def __len__(self):
        return len(self.dates)


def rolling_avg_corr(rets, window):
    """Average off-diagonal correlation over a trailing window (row t uses rows t-window+1..t)."""
    r = np.asarray(rets, float)
    T, d = r.shape
    out = np.full(T, np.nan)
    iu = np.triu_indices(d, 1)
    for t in range(window - 1, T):
        c = np.corrcoef(r[t - window + 1:t + 1].T)
        out[t] = np.nanmean(c[iu])
    return out


def file_sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


class DataChecksumError(RuntimeError):
    pass


def split_masks(index, dcfg, vcfg):
    """Boolean (train, val, test) masks over a DatetimeIndex for either validation scheme.

    The test mask (> val_end) is identical in both schemes and never overlaps train or val."""
    test = index > dcfg["val_end"]
    scheme = (vcfg or {}).get("scheme", "single")
    if scheme == "single":
        train = index <= dcfg["train_end"]
        val = (index > dcfg["train_end"]) & (index <= dcfg["val_end"])
        return train, val, test
    if scheme != "blocked_rolling":
        raise ValueError(f"unknown validation scheme {scheme!r}")
    pre = ~test
    val = np.zeros(len(index), bool)
    embargo = np.zeros(len(index), bool)
    pos = np.arange(len(index))
    k = vcfg.get("embargo_days", 60)
    for a, b in vcfg["blocks"]:
        if pd.Timestamp(b) > pd.Timestamp(dcfg["val_end"]):
            raise ValueError(f"validation block {a}..{b} reaches into the test period (> {dcfg['val_end']})")
        blk = (index >= a) & (index <= b)
        if not blk.any():
            raise ValueError(f"validation block {a}..{b} contains no trading days")
        val |= blk
        lo, hi = pos[blk].min(), pos[blk].max()
        embargo |= (pos >= lo - k) & (pos <= hi + k)
    train = pre & ~val & ~embargo
    return train, val & pre, test


class MarketData:
    def __init__(self, cfg):
        dcfg = cfg["data"]
        self.data_sha256 = file_sha256(dcfg["prices_path"])
        expected = dcfg.get("sha256")
        if expected and expected != self.data_sha256:
            raise DataChecksumError(
                f"{dcfg['prices_path']} has SHA-256 {self.data_sha256[:12]}..., but the config expects "
                f"{expected[:12]}...; the price file changed since the reported results were produced")
        prices = pd.read_csv(dcfg["prices_path"], index_col=0, parse_dates=True)[dcfg["tickers"]]
        prices = prices.loc[dcfg.get("start", None):dcfg.get("end", None)]
        rets_all = np.log(prices).diff().dropna()
        self.tickers = list(rets_all.columns)
        mkt = rets_all.mean(axis=1)

        vw, cw = dcfg.get("vol_window", 20), dcfg.get("corr_window", 60)
        cum = mkt.cumsum()
        feats_now = pd.DataFrame({
            "log_vol_5d": np.log(mkt.rolling(5).std() + 1e-8),
            "log_vol_vw": np.log(mkt.rolling(vw).std() + 1e-8),
            "ret_5d": mkt.rolling(5).sum(),
            "avg_corr": rolling_avg_corr(rets_all.values, cw),
            "drawdown": cum - cum.rolling(cw).max(),
        }, index=rets_all.index)
        feats = feats_now.shift(1)                               # information up to t-1 only

        # volatility filter: fitted on training rows only, applied causally to the whole history
        vcfg = cfg.get("validation") or {"scheme": "single"}
        train_rows = split_masks(rets_all.index, dcfg, vcfg)[0]
        self.vol_filter = VolFilter(dcfg.get("filter", "garch"), dcfg.get("ewma_lambda", 0.94))
        self.vol_filter.fit(rets_all.values[train_rows])
        sig = self.vol_filter.sigma(rets_all.values)              # (T+1, d)
        sigma_all = pd.DataFrame(sig[:-1], index=rets_all.index, columns=self.tickers)
        self.sigma_next = sig[-1]                                 # forecast for the next unseen day

        df = pd.concat([rets_all, feats], axis=1).dropna()
        rets, feats = df[self.tickers], df[COND_NAMES]
        sigma = sigma_all.loc[df.index]
        eps = rets / sigma

        train, val, test = split_masks(df.index, dcfg, vcfg)
        self.scheme = vcfg.get("scheme", "single")
        if not (train.any() and val.any() and test.any()):
            raise ValueError("train/val/test split is empty: check data.train_end, data.val_end and the price file")

        self.ret_scale = eps[train].std().values                  # training stats only
        self.cond_mu, self.cond_sd = feats[train].mean().values, feats[train].std().values

        positions = np.arange(len(df))
        self.full_r = rets.values                                 # chronological history (baselines)
        self.full_dates = rets.index

        def make(mask):
            e = eps[mask].values
            return Split(dates=rets.index[mask],
                         x=torch.tensor(e / self.ret_scale, dtype=torch.float32),
                         c=torch.tensor(self.cond(feats[mask].values), dtype=torch.float32),
                         r=rets[mask].values, sigma=sigma[mask].values, pos=positions[mask])

        self.train, self.val, self.test = make(train), make(val), make(test)
        self.dim, self.cond_dim = len(self.tickers), len(COND_NAMES)
        self.cond_frame = feats                                   # raw (unstandardised), for presets
        self.cond_next = feats_now.iloc[-1].values                # condition for the next unseen day
        self.last_date = rets_all.index[-1]
        self.sigma_frame = sigma
        w = cfg["portfolio"]["weights"]
        self.weights = np.full(self.dim, 1 / self.dim) if w == "equal" else np.asarray(w, float)
        if len(self.weights) != self.dim:
            raise ValueError("portfolio.weights must match data.tickers")

    def cond(self, raw):
        """Standardise raw condition values (N, k) with training statistics."""
        return (np.asarray(raw) - self.cond_mu) / self.cond_sd

    def to_returns(self, x, sigma):
        """Model output (..., d) in scaled-innovation space -> log returns.
        sigma: (d,) or (T, d); x: (T, n, d) or (n, d)."""
        x, sigma = np.asarray(x), np.asarray(sigma)
        if x.ndim == 3 and sigma.ndim == 2:
            sigma = sigma[:, None, :]
        return x * self.ret_scale * sigma

    def sample(self, batch, split="train", generator=None, device=None):
        s = getattr(self, split)
        idx = torch.randint(len(s), (batch,), generator=generator)
        x, c = s.x[idx], s.c[idx]
        return (x.to(device), c.to(device)) if device is not None else (x, c)

    def summary(self):
        out = {name: f"{s.dates.min().date()} .. {s.dates.max().date()} ({len(s)} days)"
               for name, s in [("train", self.train), ("val", self.val), ("test", self.test)]}
        if self.scheme != "single":
            out["validation_scheme"] = self.scheme
        return out

    def state(self):
        """Everything inference needs, as plain arrays (saved inside model.pt)."""
        return {"tickers": self.tickers, "ret_scale": self.ret_scale, "cond_mu": self.cond_mu,
                "cond_sd": self.cond_sd, "weights": self.weights, "cond_names": COND_NAMES,
                "vol_filter": self.vol_filter.to_dict(), "sigma_next": self.sigma_next,
                "cond_next": self.cond_next, "last_date": str(self.last_date.date()),
                "data_sha256": self.data_sha256}


class SplitSampler:
    """Adapter giving `.sample(batch)` -> (x, c) for one split (used by duality_gap)."""

    def __init__(self, data, split="train", device=None):
        self.data, self.split, self.device = data, split, device

    def sample(self, batch):
        return self.data.sample(batch, self.split, device=self.device)
