"""Inference service shared by the REST API and the dashboard.

Loads a trained run (`model.pt`) and answers: "given a market regime, what do N
plausible next-day scenarios look like, and what are VaR / ES for this portfolio?"
for any portfolio, without refitting.

Regimes come either from a stored preset (a real date, with its own per-asset
volatility forecast) or from user inputs in human units. For user inputs the
per-asset volatility is the latest forecast rescaled by the ratio of the requested
20-day market volatility to the latest one, so a "40% vol" request really is stressed.
"""
import glob
import os
import threading
from collections import OrderedDict

import numpy as np
import torch

from qnegan.finance import risk
from qnegan.finance.models import generate

ANN = np.sqrt(252) * 100
HUMAN_FIELDS = ["vol5_ann_pct", "vol20_ann_pct", "ret5_pct", "avg_corr", "drawdown_pct"]


def list_runs(root="results/finance"):
    return sorted(os.path.dirname(p) for p in glob.glob(os.path.join(root, "*", "model.pt")))


class ScenarioService:
    def __init__(self, run_dir):
        self.run_dir = run_dir
        # whole-module checkpoint written by our own pipeline (trusted local file)
        ck = torch.load(os.path.join(run_dir, "model.pt"), weights_only=False, map_location="cpu")
        self.ckpt, self.format = ck, ck.get("format", 2)
        self.tickers = ck["tickers"]
        self.generators = ck["generators"]
        for g in self.generators.values():
            g.eval()
        self.calibration = ck.get("calibration", {})
        self.cond_names = ck.get("cond_names", ["log_vol_5d", "log_vol_vw", "ret_5d"])
        self.sigma_next = np.asarray(ck.get("sigma_next", np.ones(len(self.tickers))), float)
        raw_presets = ck.get("presets", {})
        self.presets = {k: (v if isinstance(v, dict) else {"cond": list(v), "sigma": None, "date": None})
                        for k, v in raw_presets.items()}
        self.cond_next = np.asarray(ck.get("cond_next", next(iter(self.presets.values()))["cond"]), float)
        self.last_date = ck.get("last_date")
        self._lock = threading.Lock()

    # ---- model names (base generators + calibrated variants) ---------------------------------
    @property
    def models(self):
        names = list(self.generators)
        return names + [f"{n} (calibrated)" for n in names if n in self.calibration]

    def _resolve(self, model):
        model = model or self.default_model
        base = model.replace(" (calibrated)", "")
        if base not in self.generators or (model.endswith("(calibrated)") and base not in self.calibration):
            raise KeyError(model)
        return model, base, (self.calibration[base] if model.endswith("(calibrated)") else 1.0)

    @property
    def default_model(self):
        try:
            from qnegan.registry import load_champion
            c = load_champion(os.path.dirname(self.run_dir))
            if c and os.path.normcase(os.path.abspath(c["run_dir"])) == os.path.normcase(os.path.abspath(self.run_dir)) \
                    and c["model"] in self.models:
                return c["model"]
        except Exception:
            pass
        names = list(self.generators)
        return next((n for n in names if "mixture" in n.lower()), names[0])

    # ---- regimes --------------------------------------------------------------------------------
    def standardise(self, raw):
        """Raw condition values -> the standardised vector the generator sees (training statistics)."""
        return (np.asarray(raw, float) - self.ckpt["cond_mu"]) / self.ckpt["cond_sd"]

    def human_condition(self, raw):
        raw = list(raw)
        out = {"vol5_ann_pct": float(np.exp(raw[0]) * ANN), "vol20_ann_pct": float(np.exp(raw[1]) * ANN),
               "ret5_pct": float(raw[2] * 100)}
        if len(raw) >= 5:
            out.update({"avg_corr": float(raw[3]), "drawdown_pct": float(raw[4] * 100)})
        return out

    def raw_condition(self, vol5_ann_pct, vol20_ann_pct, ret5_pct, avg_corr=None, drawdown_pct=None):
        raw = [np.log(vol5_ann_pct / ANN), np.log(vol20_ann_pct / ANN), ret5_pct / 100]
        if len(self.cond_names) >= 5:
            raw += [self.cond_next[3] if avg_corr is None else avg_corr,
                    self.cond_next[4] if drawdown_pct is None else drawdown_pct / 100]
        return raw

    def sigma_for(self, raw, preset=None):
        if preset is not None and self.presets[preset].get("sigma") is not None:
            return np.asarray(self.presets[preset]["sigma"], float)
        if self.format < 3:
            return np.ones(len(self.tickers))
        ratio = float(np.exp(raw[1] - self.cond_next[1]))            # requested / latest 20-day vol
        return self.sigma_next * ratio

    # ---- scenarios and risk --------------------------------------------------------------------
    def scenarios(self, raw_cond, n=5000, model=None, seed=0, sigma=None):
        """-> (n, d) next-day log-return scenarios."""
        _, base, _ = self._resolve(model)
        G = self.generators[base]
        c = (np.asarray(raw_cond, float) - self.ckpt["cond_mu"]) / self.ckpt["cond_sd"]
        sigma = self.sigma_for(raw_cond) if sigma is None else np.asarray(sigma, float)
        with self._lock:                                               # torch RNG is global
            torch.manual_seed(seed)
            std = bool(((self.ckpt.get("cfg") or {}).get("risk") or {}).get("standardize", False))
            x = generate(G, torch.tensor(c, dtype=torch.float32)[None], n, standardize=std)[0].numpy()
        return x * self.ckpt["ret_scale"] * sigma

    def risk_report(self, raw_cond, weights=None, n=5000, model=None, alphas=(0.95, 0.99), es_alpha=0.975,
                    preset=None, seed=0):
        name, _, k = self._resolve(model)
        w = np.full(len(self.tickers), 1 / len(self.tickers)) if weights is None else np.asarray(weights, float)
        scen = self.scenarios(raw_cond, n, name, seed=seed, sigma=self.sigma_for(raw_cond, preset))
        losses = risk.portfolio_losses(scen, w)
        out = {f"VaR_{int(round(a * 100))}": float(k * np.quantile(losses, a)) for a in alphas}
        out[f"ES_{es_alpha * 100:g}"] = float(k * risk.var_es_from_scenarios(losses[None], es_alpha)[1][0])
        ka = np.full(len(self.tickers), k)
        tail = (self.ckpt.get("calibration_tail") or {}).get(name.replace(" (calibrated)", "")) \
            if name.endswith("(calibrated)") else None
        xl = ((self.ckpt.get("cfg") or {}).get("risk") or {}).get("exception_level", 0.99)
        if tail:                                     # exception-level VaR uses its own validation-fitted scale
            ka = np.asarray(tail["k_assets"], float)
            if xl in alphas:
                tag = f"VaR_{int(round(xl * 100))}"
                lower = [out[f"VaR_{int(round(a * 100))}"] for a in alphas if a < xl]
                out[tag] = float(max([tail["k"] * np.quantile(losses, xl)] + lower))
            out["calibration_factor_tail"] = tail["k"]
        out["asset_VaR_99"] = {t: float(ka[i] * np.quantile(-np.expm1(scen[:, i]), 0.99)) for i, t in enumerate(self.tickers)}
        out["calibration_factor"] = k
        return out, scen, losses


class ServiceCache:
    """Thread-safe LRU cache of loaded runs (models load once per process)."""

    def __init__(self, size=4):
        self.size, self._lock, self._items = size, threading.Lock(), OrderedDict()

    def get(self, run_dir):
        key = os.path.normcase(os.path.abspath(run_dir))
        with self._lock:
            if key in self._items:
                self._items.move_to_end(key)
                return self._items[key]
        svc = ScenarioService(run_dir)
        with self._lock:
            self._items[key] = svc
            while len(self._items) > self.size:
                self._items.popitem(last=False)
        return svc
