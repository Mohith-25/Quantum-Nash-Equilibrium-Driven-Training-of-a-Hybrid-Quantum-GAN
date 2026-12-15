"""Build every figure used in the paper (paper/figures/*.pdf) from the stored run outputs.

    python paper/make_figures.py            # all figures
    python paper/make_figures.py fig_psro   # one figure by function name

Style: vector PDF, Computer Modern text to match the LaTeX body, Okabe-Ito colour-blind-safe palette,
no titles inside panels (captions carry them), panel letters (a), (b), ... Figures are drawn at their
final printed width (TEXTW inches) so font sizes on the page match the 9 pt caption text.
"""
import json
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
OUT = os.path.join(ROOT, "paper", "figures")
os.makedirs(OUT, exist_ok=True)
V3 = os.path.join(ROOT, "results", "finance_v3_dev")
ABL = os.path.join(ROOT, "results", "finance")
V4 = os.path.join(ROOT, "results", "finance_v4")
TOY = {"ring": os.path.join(ROOT, "results", "ring"), "digits": os.path.join(ROOT, "results", "digits")}

TEXTW = 6.4  # inches: \linewidth of the paper (A4, 2.3 cm margins)

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["cmr10", "STIXGeneral", "DejaVu Serif"],
    "mathtext.fontset": "cm", "axes.formatter.use_mathtext": True, "axes.unicode_minus": False,
    "font.size": 8, "axes.labelsize": 8, "axes.titlesize": 8, "xtick.labelsize": 7, "ytick.labelsize": 7,
    "legend.fontsize": 7, "legend.frameon": False, "axes.linewidth": 0.6, "lines.linewidth": 1.0,
    "xtick.major.width": 0.6, "ytick.major.width": 0.6, "xtick.major.size": 2.5, "ytick.major.size": 2.5,
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": "0.9",
    "grid.linewidth": 0.5, "axes.axisbelow": True, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
    "savefig.dpi": 300, "pdf.fonttype": 42,
})

# Okabe-Ito palette
BLACK, ORANGE, SKY, GREEN, YELLOW, BLUE, VERMIL, PURPLE = ("#000000", "#E69F00", "#56B4E9", "#009E73",
                                                           "#F0E442", "#0072B2", "#D55E00", "#CC79A7")
GREY = "#7f7f7f"
QCOL, CCOL, BCOL = VERMIL, BLUE, GREY          # quantum, classical, baseline
TICKERS = ["SPY", "QQQ", "IWM", "EFA", "EEM", "TLT", "HYG", "GLD"]
SINGLE, MIX = "QNE-GAN (single)", "QNE-GAN (Nash mixture)"


def save(fig, name):
    fig.savefig(os.path.join(OUT, name))
    plt.close(fig)
    print("wrote", name)


def letter(ax, s, x=-0.14, y=1.04):
    ax.text(x, y, f"({s})", transform=ax.transAxes, fontsize=8.5, fontfamily="cmb10", va="bottom", ha="left")


def nogrid(ax):
    ax.grid(False)


# ----------------------------------------------------------------- diagram helpers
INK = "#262626"
FILL = {"data": "#EEF4FA", "gen": "#FDF1E7", "train": "#EAF6F1", "risk": "#F4EEF6", "plain": "#F5F5F5"}
EDGE = {"data": BLUE, "gen": VERMIL, "train": GREEN, "risk": PURPLE, "plain": GREY}


def node(ax, x, y, w, h, title, body="", kind="plain", fs=7.2):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.012",
                                fc=FILL[kind], ec=EDGE[kind], lw=0.9))
    if body:
        ax.text(x + w / 2, y + h * 0.68, title, ha="center", va="center", fontsize=fs + 0.3, fontfamily="cmb10",
                color=INK)
        ax.text(x + w / 2, y + h * 0.32, body, ha="center", va="center", fontsize=fs - 0.6, color="#404040",
                linespacing=1.25)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center", fontsize=fs, color=INK, linespacing=1.25)


def link(ax, p, q, color=INK, ls="-", rad=0.0, lw=0.8, label=None, lpos=0.5, loff=(0, 0.012)):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=7, color=color, lw=lw, linestyle=ls,
                                 connectionstyle=f"arc3,rad={rad}", shrinkA=0, shrinkB=0))
    if label:
        x = p[0] + (q[0] - p[0]) * lpos + loff[0]
        y = p[1] + (q[1] - p[1]) * lpos + loff[1]
        ax.text(x, y, label, fontsize=6.3, color=color, ha="center", va="bottom", style="italic")


def group(ax, x, y, w, h, label, kind):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.015", fc="none",
                                ec=EDGE[kind], lw=0.7, ls=(0, (3, 2)), alpha=0.8))
    ax.text(x + 0.008, y + h - 0.012, label, fontsize=6.6, color=EDGE[kind], va="top", ha="left", fontfamily="cmb10")


def canvas(w, h):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    return fig, ax


# ----------------------------------------------------------------- 1. system architecture
def fig_architecture():
    fig, ax = canvas(TEXTW, 4.2)
    group(ax, 0.005, 0.60, 0.235, 0.39, "1  DATA AND REGIME", "data")
    group(ax, 0.255, 0.60, 0.74, 0.39, "2  HYBRID GENERATOR AND CRITIC", "gen")
    group(ax, 0.005, 0.305, 0.99, 0.27, "3  TWO-LEVEL NASH TRAINING", "train")
    group(ax, 0.005, 0.01, 0.99, 0.27, "4  RISK ENGINE AND SERVING", "risk")
    # layer 1
    node(ax, 0.02, 0.825, 0.205, 0.12, "Prices", "8 ETFs, 2008-2025", "data")
    node(ax, 0.02, 0.625, 0.095, 0.15, "GARCH", r"$\sigma_{i,t}$, causal", "data")
    node(ax, 0.13, 0.625, 0.095, 0.15, "Regime", r"$c_t\in\mathbb{R}^5$", "data")
    link(ax, (0.0675, 0.825), (0.0675, 0.775)); link(ax, (0.1775, 0.825), (0.1775, 0.775))
    # layer 2
    node(ax, 0.27, 0.73, 0.105, 0.14, "Latent", r"$z\in[-\pi,\pi]^n$", "gen")
    node(ax, 0.40, 0.645, 0.215, 0.27, "Quantum prior", "$n$ qubits, 4 layers\n$R_Y$ re-uploading + CZ\n"
         "$2n-1$ Pauli readouts", "gen")
    node(ax, 0.64, 0.73, 0.115, 0.14, "Head", "MLP, 64-64", "gen")
    node(ax, 0.78, 0.73, 0.095, 0.14, "Rescale", r"$\sigma_t\odot\hat\varepsilon_t$", "gen")
    node(ax, 0.895, 0.73, 0.09, 0.14, "Critic", "$D(x,c)$", "gen")
    link(ax, (0.375, 0.80), (0.40, 0.80)); link(ax, (0.615, 0.80), (0.64, 0.80))
    link(ax, (0.755, 0.80), (0.78, 0.80)); link(ax, (0.875, 0.80), (0.895, 0.80))
    link(ax, (0.225, 0.675), (0.40, 0.675), color=BLUE, ls=(0, (2, 1.5)), label="$c_t$", lpos=0.5)
    # layer 3
    node(ax, 0.03, 0.335, 0.28, 0.18, "Level 1: game dynamics", "extragradient + consensus", "train")
    node(ax, 0.36, 0.335, 0.27, 0.18, "Checkpoint selection", "validation FZ0, every 250 steps", "train")
    node(ax, 0.68, 0.335, 0.30, 0.18, "Level 2: PSRO meta-game", "exact LP equilibrium, sanity gate", "train")
    link(ax, (0.31, 0.425), (0.36, 0.425)); link(ax, (0.63, 0.425), (0.68, 0.425))
    link(ax, (0.5075, 0.645), (0.17, 0.515), color=VERMIL)
    link(ax, (0.94, 0.73), (0.94, 0.515), color=VERMIL)
    # layer 4 (right to left)
    node(ax, 0.77, 0.04, 0.21, 0.18, "Scenarios", "2,000 joint draws per day", "risk")
    node(ax, 0.52, 0.04, 0.21, 0.18, "VaR and ES", "calibration $k$ on validation", "risk")
    node(ax, 0.27, 0.04, 0.21, 0.18, "Backtests", "coverage, Basel, $Z_2$, FZ0", "risk")
    node(ax, 0.02, 0.04, 0.21, 0.18, "Serving", "champion, API, daily job", "risk")
    for a, b in ((0.77, 0.73), (0.52, 0.48), (0.27, 0.23)):
        link(ax, (a, 0.13), (b, 0.13))
    link(ax, (0.875, 0.335), (0.875, 0.22), color=GREEN)
    save(fig, "fig_architecture.pdf")


# ----------------------------------------------------------------- 2. quantum circuit (standard notation)
def _meter(ax, x, y, s=0.26):
    ax.add_patch(Rectangle((x - s, y - s * 0.8), 2 * s, 1.6 * s, fc="white", ec=INK, lw=0.7, zorder=3))
    th = np.linspace(np.pi * 0.15, np.pi * 0.85, 30)
    ax.plot(x + 0.62 * s * np.cos(th), y - 0.45 * s + 0.62 * s * np.sin(th), color=INK, lw=0.6, zorder=4)
    ax.plot([x, x + 0.5 * s], [y - 0.45 * s, y + 0.55 * s], color=INK, lw=0.6, zorder=4)


def fig_circuit():
    n, L = 6, 4
    fig, ax = plt.subplots(figsize=(TEXTW, 2.55))
    ax.axis("off"); ax.grid(False)
    ys = [n - 1 - i for i in range(n)]
    x0, gw, gap = 0.9, 1.0, 0.35
    span = L * (gw + 1.15 + gap)
    xend = x0 + span + 0.4
    for i, y in enumerate(ys):
        ax.plot([0.35, xend + 0.5], [y, y], color=INK, lw=0.7, zorder=0)
        ax.text(0.28, y, f"$|0\\rangle$", ha="right", va="center", fontsize=8)
        ax.text(-0.25, y, f"$q_{i}$", ha="right", va="center", fontsize=7.5, color="#555")
    x = x0
    for layer in range(L):
        ax.add_patch(FancyBboxPatch((x - 0.15, -0.6), gw + 1.15 + 0.1, n + 0.05,
                                    boxstyle="round,pad=0,rounding_size=0.12", fc="none", ec="#bbbbbb",
                                    lw=0.6, ls=(0, (3, 2))))
        ax.text(x + (gw + 1.0) / 2, n - 0.3, f"layer $l={layer + 1}$", ha="center", fontsize=7, color="#555")
        for i, y in enumerate(ys):
            ax.add_patch(Rectangle((x, y - 0.28), gw, 0.56, fc=FILL["gen"], ec=VERMIL, lw=0.8, zorder=2))
            ax.text(x + gw / 2, y, f"$R_Y(\\phi_{{{layer + 1},{i}}})$", ha="center", va="center", fontsize=6.3,
                    zorder=3)
        for k in range(n - 1):
            cx = x + gw + 0.3 + 0.38 * (k % 2)
            ax.plot([cx, cx], [ys[k], ys[k + 1]], color=BLUE, lw=0.9, zorder=2)
            ax.plot([cx, cx], [ys[k], ys[k + 1]], "o", color=BLUE, ms=3.2, zorder=3)
        x += gw + 1.15 + gap
    for y in ys:
        _meter(ax, xend, y)
    ax.text(xend + 0.65, (n - 1) / 2, "$\\langle Z_i\\rangle$, $i=0..5$\n$\\langle Z_iZ_{i+1}\\rangle$, $i=0..4$\n"
            "$\\Rightarrow$ 11 features", ha="left", va="center", fontsize=7.2, linespacing=1.4)
    ax.text((x0 + xend) / 2, -1.05, "$\\phi_{l,i}=z_i+\\theta_{l,i}+(W_l c_t+b_l)_i$: latent angle, trainable offset "
            "and re-uploaded regime. Blue links: controlled-Z gates.", ha="center", fontsize=7, color="#404040")
    ax.set_xlim(-0.6, xend + 2.6); ax.set_ylim(-1.3, n + 0.05)
    save(fig, "fig_circuit.pdf")


# ----------------------------------------------------------------- 3. game dynamics on a bilinear game
def fig_gan_dynamics():
    """min_x max_y x*y: simultaneous GD spirals out, extragradient spirals in, consensus contracts faster."""
    eta, gam, T = 0.25, 0.5, 40

    def field(w):
        x, y = w
        return np.array([y, -x])          # (grad_x f, -grad_y f) for f = xy

    def step(w, method):
        if method == "gda":
            return w - eta * field(w)
        if method == "eg":
            return w - eta * field(w - eta * field(w))
        f = lambda v: field(v) + gam * v   # consensus: + gamma * grad(1/2 ||xi||^2) = gamma * w here
        return w - eta * f(w - eta * f(w))

    fig, axs = plt.subplots(1, 3, figsize=(TEXTW, 2.15))
    g = np.linspace(-2, 2, 17)
    X, Y = np.meshgrid(g, g)
    for ax, (m, lab, col), let in zip(axs, [("gda", "simultaneous GDA", BLACK), ("eg", "extragradient", BLUE),
                                            ("qne", "extragradient + consensus", VERMIL)], "abc"):
        U, V = -Y, X
        if m == "qne":
            U, V = -Y - gam * X, X - gam * Y
        ax.streamplot(X, Y, U, V, color="#c7c7c7", density=0.7, linewidth=0.5, arrowsize=0.6)
        w = np.array([1.2, 1.2]); path = [w]
        for _ in range(T):
            w = step(w, m); path.append(w)
        p = np.array(path)
        ax.plot(p[:, 0], p[:, 1], "-o", color=col, ms=1.8, lw=0.8)
        ax.plot(0, 0, "*", color=GREEN, ms=8, zorder=5)
        ax.plot(*p[0], "s", color=col, ms=3.5)
        ax.set_xlim(-2, 2); ax.set_ylim(-2, 2); ax.set_aspect("equal"); nogrid(ax)
        ax.set_xlabel("generator parameter $\\theta$"); ax.set_xticks([-2, 0, 2]); ax.set_yticks([-2, 0, 2])
        ax.text(0.97, 0.03, lab, transform=ax.transAxes, va="bottom", ha="right", fontsize=7, color=col, bbox=dict(fc="white", ec="none", pad=1))
        letter(ax, let, x=-0.22)
    axs[0].set_ylabel("critic parameter $\\phi$")
    fig.tight_layout(w_pad=0.6)
    save(fig, "fig_gan_dynamics.pdf")


# ----------------------------------------------------------------- 4. two-level training flow
def fig_nash_training():
    fig, ax = canvas(TEXTW, 2.9)
    group(ax, 0.005, 0.01, 0.48, 0.98, "LEVEL 1  (every step, 3,000 steps)", "train")
    group(ax, 0.515, 0.01, 0.48, 0.98, "LEVEL 2  (after training, 4 rounds)", "risk")
    l1 = [("save $w=(\\theta,\\phi)$ and Adam moments", 0.80),
          ("field $\\xi(w)$ + consensus $\\gamma\\nabla\\frac{1}{2}\\|\\xi\\|^2$", 0.635),
          ("trial step to $w_{1/2}$", 0.47),
          ("restore $w$; update with $\\tilde\\xi(w_{1/2})$", 0.305),
          ("every 250 steps: validation FZ0, keep best", 0.14)]
    l2 = [("population: 6 checkpoints (gated)", 0.80),
          ("payoff $M_{ij}$ on held-out validation", 0.635),
          ("LP: mixed Nash $(\\sigma_G,\\tau_D)$", 0.47),
          ("best responses (600 steps), NashConv", 0.305),
          ("mixture: draw $G_i$ with prob. $\\sigma_i$", 0.14)]
    for items, x0, kind in ((l1, 0.05, "train"), (l2, 0.56, "risk")):
        for t, y in items:
            node(ax, x0, y - 0.055, 0.39, 0.11, t, kind=kind, fs=7)
        for (_, a), (_, b) in zip(items[:-1], items[1:]):
            link(ax, (x0 + 0.195, a - 0.055), (x0 + 0.195, b + 0.055))
    link(ax, (0.05, 0.305), (0.05, 0.80), color=GREY, ls=(0, (2, 1.5)), rad=-0.35)
    link(ax, (0.95, 0.305), (0.95, 0.635), color=GREY, ls=(0, (2, 1.5)), rad=0.45)
    link(ax, (0.44, 0.14), (0.56, 0.80), color=INK, rad=-0.25)
    save(fig, "fig_nash_training.pdf")


# ----------------------------------------------------------------- 5. software architecture
def fig_deployment():
    fig, ax = canvas(TEXTW, 2.3)
    node(ax, 0.00, 0.62, 0.17, 0.30, "Config", "YAML + pydantic\n--set overrides", "plain")
    node(ax, 0.21, 0.62, 0.17, 0.30, "CLI / grid", "train, grid,\nsummarize, report", "data")
    node(ax, 0.42, 0.62, 0.20, 0.30, "Pipeline", "data, train, PSRO,\ncalibrate, backtest", "train")
    node(ax, 0.66, 0.62, 0.15, 0.30, "Run store", "model.pt, CSVs,\nmanifest", "gen")
    node(ax, 0.85, 0.62, 0.15, 0.30, "Registry", "champion rule\n(validation)", "gen")
    node(ax, 0.00, 0.05, 0.22, 0.30, "Paper", "tables and macros\nfrom summarize", "plain")
    node(ax, 0.26, 0.05, 0.22, 0.30, "REST API", "/v1 risk, scenarios,\nbacktests, API key", "risk")
    node(ax, 0.52, 0.05, 0.22, 0.30, "Dashboard", "Streamlit,\nstress lab", "risk")
    node(ax, 0.78, 0.05, 0.22, 0.30, "Daily job", "score, forecast,\nlive/backfill label", "risk")
    for a, b in ((0.17, 0.21), (0.38, 0.42), (0.62, 0.66), (0.81, 0.85)):
        link(ax, (a, 0.77), (b, 0.77))
    for x in (0.11, 0.37, 0.63, 0.89):
        link(ax, (0.925 if x > 0.5 else 0.735, 0.62), (x, 0.35), color=GREY, rad=0.0)
    save(fig, "fig_deployment.pdf")


# ----------------------------------------------------------------- 6. data and splits
SPLITS = [("2008-01-01", "2017-12-31", BLUE, "train"), ("2018-01-01", "2019-12-31", ORANGE, "validation"),
          ("2020-01-01", "2025-10-31", VERMIL, "test")]


def _shade(ax):
    for a, b, c, _ in SPLITS:
        ax.axvspan(pd.Timestamp(a), pd.Timestamp(b), color=c, alpha=0.07, lw=0)


def fig_data():
    px = pd.read_csv(os.path.join(ROOT, "data", "prices.csv"), index_col=0, parse_dates=True)[TICKERS]
    px = px.loc["2008-01-01":"2025-10-31"]
    fig, ax = plt.subplots(2, 1, figsize=(TEXTW, 3.6), sharex=True, gridspec_kw={"height_ratios": [1.7, 1]})
    norm = px / px.iloc[0] * 100
    cols = [BLUE, SKY, GREEN, ORANGE, VERMIL, PURPLE, BLACK, YELLOW]
    for c, t in zip(cols, TICKERS):
        ax[0].plot(norm.index, norm[t], lw=0.7, color=c if c != YELLOW else "#b8a400", label=t)
    ax[0].set_yscale("log"); ax[0].set_ylabel("growth of 100 (log)")
    r = np.log(px).diff().dropna().mean(axis=1) * 100
    ax[1].plot(r.index, r, lw=0.35, color=INK, rasterized=True)
    ax[1].set_ylabel("portfolio log\nreturn (%)")
    for a in ax:
        _shade(a)
    top = ax[0].get_ylim()[1]
    for (a, b, c, lab), xm in zip(SPLITS, ["2012-12-01", "2019-01-01", "2022-11-01"]):
        ax[0].text(pd.Timestamp(xm), top * 0.72, lab, ha="center", fontsize=7, color=c, fontfamily="cmb10")
    for d, t in [("2008-10-10", "GFC"), ("2020-03-16", "COVID"), ("2022-06-13", "rate shock"),
                 ("2025-04-04", "tariffs")]:
        ax[1].text(pd.Timestamp(d), -7.2, t, fontsize=6.3, ha="center", color=VERMIL)
    ax[1].set_ylim(-8.5, 11)
    ax[0].legend(ncol=8, loc="lower center", bbox_to_anchor=(0.5, 1.0), handlelength=1.2, columnspacing=1.0)
    letter(ax[0], "a", x=-0.09); letter(ax[1], "b", x=-0.09)
    fig.align_ylabels(ax)
    fig.tight_layout(h_pad=0.4)
    save(fig, "fig_data_splits.pdf")
    return px


def fig_garch(px):
    from scipy import stats

    from qnegan.finance.volatility import VolFilter
    r = np.log(px).diff().dropna()
    tr = r.index <= "2017-12-31"
    vf = VolFilter("garch").fit(r.values[tr])
    sig = vf.sigma(r.values)[:-1]
    i = TICKERS.index("SPY")
    eps = r.values[:, i] / sig[:, i]
    fig, ax = plt.subplots(1, 3, figsize=(TEXTW, 2.0), gridspec_kw={"width_ratios": [2.0, 2.0, 1.15]})
    ax[0].plot(r.index, r.values[:, i] * 100, lw=0.3, color=GREY, rasterized=True, label="SPY return")
    ax[0].plot(r.index, 2.33 * sig[:, i] * 100, lw=0.7, color=VERMIL, label="$\\pm2.33\\,\\sigma_t$")
    ax[0].plot(r.index, -2.33 * sig[:, i] * 100, lw=0.7, color=VERMIL)
    ax[0].set_ylabel("daily return (%)"); ax[0].legend(loc="lower left", handlelength=1.2)
    ax[1].plot(r.index, eps, lw=0.3, color=BLUE, rasterized=True)
    ax[1].set_ylabel("$\\varepsilon_t=r_t/\\sigma_t$")
    raw = r.values[:, i] / r.values[tr, i].std()
    bins = np.linspace(-8, 8, 70)
    ax[2].hist(raw, bins=bins, density=True, histtype="step", color=GREY, lw=0.9,
               label=f"raw ({stats.kurtosis(raw):.1f})")
    ax[2].hist(eps, bins=bins, density=True, histtype="step", color=BLUE, lw=0.9,
               label=f"filtered ({stats.kurtosis(eps):.1f})")
    xx = np.linspace(-8, 8, 200)
    ax[2].plot(xx, stats.norm.pdf(xx), color=BLACK, lw=0.6, ls=":", label="normal")
    ax[2].set_yscale("log"); ax[2].set_ylim(1e-4, 1); ax[2].set_xlabel("standardised value")
    ax[2].legend(title="excess kurtosis", title_fontsize=6.5, loc="upper left", bbox_to_anchor=(1.0, 1.0),
                 fontsize=6.3, handlelength=1.0)
    for a in ax[:2]:
        a.xaxis.set_major_locator(matplotlib.dates.YearLocator(4))
        a.xaxis.set_major_formatter(matplotlib.dates.DateFormatter("%Y"))
    for a, l in zip(ax, "abc"):
        letter(a, l, x=-0.2 if l != "c" else -0.28)
    fig.tight_layout(w_pad=0.5)
    save(fig, "fig_garch_filter.pdf")


# ----------------------------------------------------------------- 7. toy problems
TOY_OPTS = [("altgd_g0.0", "Alt-GDA", GREY), ("simgd_g0.0", "Sim-GDA", SKY), ("optimistic_g0.0", "Optimistic", GREEN),
            ("extragrad_g0.0", "Extragradient", BLUE), ("extragrad_g0.1", "QNE", VERMIL)]


def _toy_curves(exp, name):
    fig, ax = plt.subplots(1, 3, figsize=(TEXTW, 1.95))
    for key, lab, col in TOY_OPTS:
        runs = []
        for s in range(10):
            p = os.path.join(TOY[exp], f"{exp}_quantum_{key}_s{s}", "result.json")
            if os.path.exists(p):
                runs.append(json.load(open(p)))
        if not runs:
            continue
        steps = [e["step"] for e in runs[0]["evals"]]
        for a, k in ((ax[0], "mmd"), (ax[1], "duality_gap")):
            v = np.array([[e[k] for e in r["evals"]] for r in runs])
            a.plot(steps, v.mean(0), color=col, lw=1.0, label=lab)
            a.fill_between(steps, v.min(0), v.max(0), color=col, alpha=0.12, lw=0)
        g = np.array([[h["grad_norm2"] for h in r["history"]] for r in runs]).mean(0)
        g = pd.Series(g).rolling(50, min_periods=1).mean().values
        ax[2].plot(np.arange(1, len(g) + 1), g, color=col, lw=0.9)
    for a, lab in zip(ax, ["MMD", "duality gap", "$\\|\\xi\\|^2$ (smoothed)"]):
        a.set_yscale("log"); a.set_xlabel("step"); a.set_ylabel(lab)
    for a, l in zip(ax, "abc"):
        letter(a, l, x=-0.26)
    fig.tight_layout(w_pad=0.6)
    h, lb = ax[0].get_legend_handles_labels()
    fig.legend(h, lb, ncol=5, loc="upper center", bbox_to_anchor=(0.5, 1.09), handlelength=1.4)
    save(fig, name)


def fig_toys():
    import torch

    from train import build
    _toy_curves("ring", "fig_ring_curves.pdf")
    _toy_curves("digits", "fig_digits_curves.pdf")
    fig = plt.figure(figsize=(TEXTW, 2.35))
    gs = fig.add_gridspec(1, 6, width_ratios=[1, 1, 1, 0.05, 1, 1])
    picks = [("altgd_g0.0", "Alt-GDA"), ("optimistic_g0.0", "Optimistic GD"), ("extragrad_g0.1", "QNE")]
    for j, (key, lab) in enumerate(picks):
        ax = fig.add_subplot(gs[0, j])
        cfg = json.load(open(os.path.join(TOY["ring"], f"ring_quantum_{key}_s0", "result.json")))["config"]
        data, G, _ = build(cfg)
        G.load_state_dict(torch.load(os.path.join(TOY["ring"], f"ring_quantum_{key}_s0", "model.pt"))["G"])
        torch.manual_seed(0)
        with torch.no_grad():
            fake = G(G.sample_latent(1500)).numpy()
        real = data.sample(1500).numpy()
        ax.scatter(real[:, 0], real[:, 1], s=1.2, c="#cfcfcf", lw=0, rasterized=True)
        ax.scatter(fake[:, 0], fake[:, 1], s=1.2, c=VERMIL if key.startswith("extragrad") else BLUE, lw=0,
                   rasterized=True)
        ax.set_xlim(-1.6, 1.6); ax.set_ylim(-1.6, 1.6); ax.set_aspect("equal"); nogrid(ax)
        ax.set_xticks([]); ax.set_yticks([])
        for sp in ax.spines.values():
            sp.set_visible(True); sp.set_linewidth(0.5)
        ax.set_xlabel(lab)
        letter(ax, "abc"[j], x=0.0)
    for j, (key, lab) in enumerate([("altgd_g0.0", "Alt-GDA"), ("extragrad_g0.1", "QNE")]):
        ax = fig.add_subplot(gs[0, 4 + j])
        d = os.path.join(TOY["digits"], f"digits_quantum_{key}_s0")
        cfg = json.load(open(os.path.join(d, "result.json")))["config"]
        data, G, _ = build(cfg)
        G.load_state_dict(torch.load(os.path.join(d, "model.pt"))["G"])
        torch.manual_seed(0)
        with torch.no_grad():
            imgs = G(G.sample_latent(16)).view(16, 8, 8).numpy()
        fake = np.ones((4 * 9 - 1, 4 * 9 - 1)) * np.nan
        for k in range(16):
            r0, c0 = (k // 4) * 9, (k % 4) * 9
            fake[r0:r0 + 8, c0:c0 + 8] = imgs[k]
        ax.imshow(fake, cmap="gray_r", interpolation="nearest"); nogrid(ax)
        ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel(lab)
        letter(ax, "de"[j], x=0.0)
    fig.tight_layout(w_pad=0.3)
    save(fig, "fig_toy_samples.pdf")


# ----------------------------------------------------------------- 8. training dynamics (main quantum run)
def fig_training():
    run = "quantum_qne_s0"
    recs = [json.loads(line) for line in open(os.path.join(V3, run, "metrics.jsonl"))]

    def series(k):
        return [np.array(x) for x in zip(*[(r["step"], r[k]) for r in recs if k in r and r.get("step") is not None])]
    psro = json.load(open(os.path.join(V3, run, "psro.json")))["history"]
    fig, ax = plt.subplots(1, 4, figsize=(TEXTW, 1.75))
    s, v = series("train/val_fz0")
    ax[0].plot(s, np.clip(v, None, 10), "-o", color=BLUE, ms=2.2)
    b = int(np.argmin(v)); ax[0].plot(s[b], v[b], "*", color=VERMIL, ms=8, zorder=4)
    ax[0].annotate("selected", (s[b], v[b]), xytext=(9, -2), textcoords="offset points", fontsize=6.3,
                   color=VERMIL)
    ax[0].set_ylabel("validation FZ0"); ax[0].set_ylim(None, 11)
    s, v = series("train/duality_gap")
    ax[1].plot(s, v, "-o", color=GREEN, ms=2.2); ax[1].set_ylabel("duality gap")
    s, v = series("train/grad_norm2")
    ax[2].plot(s, pd.Series(v).rolling(5, min_periods=1).mean(), color=ORANGE, lw=0.9)
    ax[2].set_yscale("log"); ax[2].set_ylabel("$\\|\\xi\\|^2$")
    for a in ax[:3]:
        a.set_xlabel("step"); a.set_xticks([0, 1500, 3000])
    it = [h["iteration"] for h in psro]; ex = [h["exploitability"] for h in psro]
    ax[3].bar(it, ex, color=[GREEN if h["br_g_accepted"] else VERMIL for h in psro], width=0.6)
    ax[3].set_yscale("log"); ax[3].set_xticks(it); ax[3].set_xlabel("PSRO round"); ax[3].set_ylabel("NashConv")
    for a, l in zip(ax, "abcd"):
        letter(a, l, x=-0.36)
    fig.tight_layout(w_pad=0.4)
    save(fig, "fig_training_quantum.pdf")


# ----------------------------------------------------------------- 9. PSRO meta-game
def fig_psro():
    """Meta-game payoffs as deviations from the ideal value -2 log 2, with the equilibrium weights as marginals.

    One diverging colour scale (clipped at +-LIM) is shared by both runs so the panels can be compared; the
    generator weights sigma are drawn to the right of each matrix and the critic weights tau above it; the
    dashed lines separate the six initial checkpoints from the best responses PSRO added."""
    from matplotlib.colors import TwoSlopeNorm
    LIM, V0, N0 = 0.6, -2 * np.log(2), 6
    fig = plt.figure(figsize=(TEXTW, 2.55))
    outer = fig.add_gridspec(1, 3, width_ratios=[1, 1, 0.035], wspace=0.22)
    norm = TwoSlopeNorm(vmin=-LIM, vcenter=0.0, vmax=LIM)
    for k, (run, col, lab, let) in enumerate([("quantum_qne_s0", QCOL, "quantum run", "a"),
                                              ("classical_qne_s0", CCOL, "classical run", "b")]):
        M = np.load(os.path.join(V3, run, "psro_payoff.npy")) - V0
        p = json.load(open(os.path.join(V3, run, "psro.json")))
        sg, tau = np.asarray(p["sigma_G"]), np.asarray(p["tau_D"])
        g = outer[0, k].subgridspec(2, 2, width_ratios=[1, 0.22], height_ratios=[0.22, 1], wspace=0.04, hspace=0.04)
        ax = fig.add_subplot(g[1, 0]); top = fig.add_subplot(g[0, 0], sharex=ax); right = fig.add_subplot(g[1, 1], sharey=ax)
        im = ax.imshow(np.clip(M, -LIM, LIM), cmap="RdBu_r", norm=norm, aspect="auto")
        nogrid(ax)
        ax.axvline(N0 - 0.5, color=INK, lw=0.6, ls=(0, (2, 1.5))); ax.axhline(N0 - 0.5, color=INK, lw=0.6, ls=(0, (2, 1.5)))
        clipped = np.abs(M) > LIM
        for i, j in zip(*np.where(clipped)):
            ax.text(j, i, "$\\ast$", ha="center", va="center", fontsize=6, color="white")
        ax.set_xticks(range(M.shape[1])); ax.set_yticks(range(M.shape[0])); ax.tick_params(labelsize=6)
        ax.set_xlabel("critic $j$"); ax.set_ylabel("generator $i$")
        top.bar(range(len(tau)), tau, color=GREY, width=0.8); top.set_ylim(0, 1); top.set_yticks([0, 1])
        top.tick_params(labelbottom=False, labelsize=5.5); top.set_ylabel("$\\tau_j$", fontsize=7, rotation=0, labelpad=6)
        right.barh(range(len(sg)), sg, color=col, height=0.8); right.set_xlim(0, 1); right.set_xticks([0, 1])
        right.tick_params(labelleft=False, labelsize=5.5); right.set_xlabel("$\\sigma_i$", fontsize=7)
        for a in (top, right):
            a.grid(False)
        top.set_title(lab, fontsize=7.5, loc="left", pad=2)
        letter(top, let, x=-0.2, y=1.12)
    cax = fig.add_subplot(outer[0, 2])
    cb = fig.colorbar(im, cax=cax, extend="both"); cb.ax.tick_params(labelsize=6); cb.outline.set_lw(0.4)
    cb.set_label("$V(G_i,D_j)+2\\log 2$", fontsize=7)
    save(fig, "fig_psro.pdf")


# ----------------------------------------------------------------- 10. VaR backtest and traffic light
def _main_series():
    d = np.load(os.path.join(V3, "classical_qne_s0", "forecasts_test.npz"))
    q = np.load(os.path.join(V3, "quantum_qne_s0", "forecasts_test.npz"))
    dates = pd.to_datetime(d["dates"]); real = d["realized"] * 100
    series = [("FHS", d["Filtered Hist Sim|var0.99"] * 100, BLACK, "-"),
              ("historical sim.", d["Historical Sim (250d)|var0.99"] * 100, GREEN, "-"),
              ("champion (classical mixture, cal.)", d["QNE-GAN (Nash mixture) (calibrated)|var0.99"] * 100, BLUE, "-"),
              ("quantum single", q["QNE-GAN (single)|var0.99"] * 100, VERMIL, "-")]
    return dates, real, series


def fig_backtest():
    dates, real, series = _main_series()
    fig, ax = plt.subplots(2, 1, figsize=(TEXTW, 3.9), gridspec_kw={"height_ratios": [1.45, 1]})
    for a, lo, hi in [(ax[0], dates[0], dates[-1]), (ax[1], pd.Timestamp("2020-02-10"), pd.Timestamp("2020-05-15"))]:
        m = (dates >= lo) & (dates <= hi)
        a.bar(dates[m], np.clip(real[m], 0, None), width=1.0 if a is ax[0] else 0.8, color="#bdbdbd", lw=0,
              label="realised loss", rasterized=a is ax[0])
        for name, v, c, ls in series:
            exc = (real > v) & m
            a.plot(dates[m], v[m], color=c, lw=0.8, ls=ls, label=f"{name} ({int((real > v).sum())})")
            a.scatter(dates[exc], real[exc], s=7, color=c, zorder=3, lw=0)
        a.set_ylabel("daily loss (%)")
    ax[0].set_ylim(0, 18)
    ax[0].legend(ncol=3, loc="upper right", handlelength=1.4, title="99% VaR (exceptions on test)",
                 title_fontsize=6.5)
    ax[1].xaxis.set_major_formatter(matplotlib.dates.DateFormatter("%d %b"))
    letter(ax[0], "a", x=-0.07); letter(ax[1], "b", x=-0.07)
    fig.tight_layout(h_pad=0.5)
    save(fig, "fig_var_backtest.pdf")


def fig_traffic_light():
    dates, real, series = _main_series()
    fig, ax = plt.subplots(figsize=(TEXTW, 2.1))
    end = dates[249:]
    ax.axhspan(-0.5, 4.5, color=GREEN, alpha=0.10, lw=0); ax.axhspan(4.5, 9.5, color=YELLOW, alpha=0.18, lw=0)
    ax.axhspan(9.5, 16, color=VERMIL, alpha=0.10, lw=0)
    for y, t in ((2, "green"), (7, "yellow"), (12.5, "red")):
        ax.text(1.01, y, t, fontsize=6.5, color="#555", va="center", transform=ax.get_yaxis_transform())
    for name, v, c, ls in series:
        cnt = np.convolve((real > v).astype(int), np.ones(250, int), "valid")
        ax.step(end, cnt, where="post", color=c, lw=0.9, label=name)
    ax.set_ylim(-0.3, 15.5); ax.set_ylabel("exceptions in last\n250 days (99% VaR)")
    ax.legend(ncol=4, loc="upper center", bbox_to_anchor=(0.5, 1.18), handlelength=1.4)
    nogrid(ax)
    fig.tight_layout()
    save(fig, "fig_traffic_light.pdf")


# ----------------------------------------------------------------- 11. model comparison (dot plot)
def fig_comparison():
    t = pd.read_csv(os.path.join(V3, "comparison_test.csv"))
    t["model"] = (t["model"].str.replace("quantum_qne · ", "Quantum ").str.replace("classical_qne · ", "Classical ")
                  .str.replace(" (calibrated)", ", cal.").str.replace("(single)", "single")
                  .str.replace("(Nash mixture)", "mixture"))
    t = t.sort_values("fz0", ascending=False).reset_index(drop=True)
    col = [QCOL if s.startswith("Quantum") else CCOL if s.startswith("Classical") else BCOL for s in t["model"]]
    fig, ax = plt.subplots(1, 2, figsize=(TEXTW, 2.75), sharey=True)
    y = np.arange(len(t))
    ax[0].hlines(y, 0, t["exc_rate_99"] * 100, color="#d9d9d9", lw=0.8)
    ax[0].scatter(t["exc_rate_99"] * 100, y, c=col, s=16, zorder=3)
    passed = t["kupiec_p_99"] > 0.05
    ax[0].scatter(t["exc_rate_99"][passed] * 100, y[passed], s=48, facecolors="none", edgecolors=GREEN, lw=0.9,
                  zorder=4, label="passes Kupiec")
    ax[0].axvline(1.0, color=BLACK, ls=":", lw=0.8)
    ax[0].set_xlabel("99% exception rate (%)"); ax[0].legend(loc="center right")
    lo = t["fz0"].min() - 0.05
    ax[1].hlines(y, lo, t["fz0"], color="#d9d9d9", lw=0.8)
    ax[1].scatter(t["fz0"], y, c=col, s=16, zorder=3)
    fhs = t.loc[t["model"] == "Filtered Hist Sim", "fz0"].iloc[0]
    ax[1].axvline(fhs, color=BLACK, ls=":", lw=0.8); ax[1].text(fhs, len(t) - 0.4, " FHS", fontsize=6.3)
    ax[1].set_xlabel("FZ0 (lower is better)")
    ax[0].set_yticks(y); ax[0].set_yticklabels(t["model"], fontsize=6.8)
    for a in ax:
        a.grid(axis="y", visible=False)
    letter(ax[0], "a", x=-0.05); letter(ax[1], "b", x=-0.05)
    fig.tight_layout(w_pad=0.8)
    save(fig, "fig_model_comparison.pdf")


# ----------------------------------------------------------------- 12. stylised facts of generated scenarios
def fig_stylized():
    import torch

    from qnegan.config import load_config, resolve_path
    from qnegan.finance import risk
    from qnegan.finance.data import MarketData
    from qnegan.finance.models import generate
    from scipy import stats
    out = {}
    for run in ("quantum_qne_s0", "classical_qne_s0"):
        ck = torch.load(os.path.join(V3, run, "model.pt"), weights_only=False, map_location="cpu")
        cfg = ck["cfg"]
        if not os.path.exists(cfg["data"]["prices_path"]):
            cfg["data"]["prices_path"] = resolve_path(load_config()["data"]["prices_path"])
        data = MarketData(cfg)
        G = ck["generators"][SINGLE].eval()
        s = data.test
        torch.manual_seed(7)
        scen = data.to_returns(generate(G, s.c, 1).numpy(), s.sigma)[:, 0, :]
        out[run] = scen
        real = s.r
        w = data.weights
    fig = plt.figure(figsize=(TEXTW, 3.9))
    gs = fig.add_gridspec(2, 4, height_ratios=[1, 1.05], hspace=0.55, wspace=0.45)
    rp = -risk.portfolio_losses(real, w) * 100
    ax = fig.add_subplot(gs[0, 0:2])
    bins = np.linspace(-8, 8, 49)
    ax.hist(rp, bins=bins, density=True, histtype="step", color=BLACK, lw=1.0, label="real")
    for run, col, lab in (("quantum_qne_s0", QCOL, "quantum"), ("classical_qne_s0", CCOL, "classical")):
        ax.hist(-risk.portfolio_losses(out[run], w) * 100, bins=bins, density=True, histtype="step", color=col,
                lw=0.9, label=lab)
    ax.set_yscale("log"); ax.set_ylim(1e-3, 1.5); ax.set_xlabel("daily portfolio return (%)")
    ax.set_ylabel("density"); ax.legend(loc="upper left"); letter(ax, "a", x=-0.12)
    ax = fig.add_subplot(gs[0, 2:4])
    qs = np.linspace(0.001, 0.999, 300)
    rq = np.quantile(rp, qs)
    for run, col, lab in (("quantum_qne_s0", QCOL, "quantum"), ("classical_qne_s0", CCOL, "classical")):
        ax.plot(rq, np.quantile(-risk.portfolio_losses(out[run], w) * 100, qs), "o", ms=1.6, color=col, label=lab)
    lim = [rq.min() * 1.05, rq.max() * 1.05]
    ax.plot(lim, lim, color=BLACK, lw=0.6, ls=":"); ax.set_xlim(lim); ax.set_ylim(lim)
    ax.set_xlabel("real quantile (%)"); ax.set_ylabel("generated quantile (%)"); ax.legend(loc="upper left")
    letter(ax, "b", x=-0.12)
    mats = [("real", np.corrcoef(real.T)), ("quantum", np.corrcoef(out["quantum_qne_s0"].T)),
            ("classical", np.corrcoef(out["classical_qne_s0"].T))]
    for j, (lab, C) in enumerate(mats):
        ax = fig.add_subplot(gs[1, j])
        im = ax.imshow(C, cmap="RdBu_r", vmin=-1, vmax=1); nogrid(ax)
        ax.set_xticks(range(8)); ax.set_yticks(range(8))
        ax.set_xticklabels(TICKERS, rotation=90, fontsize=5.5); ax.set_yticklabels(TICKERS if j == 0 else [], fontsize=5.5)
        ax.set_xlabel(lab)
        letter(ax, "cde"[j], x=-0.08 if j else -0.3)
    ax = fig.add_subplot(gs[1, 3])
    lags = np.arange(1, 31)

    def acf(x, k):
        x = np.abs(x) - np.abs(x).mean()
        return np.sum(x[k:] * x[:-k]) / np.sum(x * x)
    ax.plot(lags, [acf(rp, k) for k in lags], color=BLACK, lw=1.0, label="real")
    for run, col, lab in (("quantum_qne_s0", QCOL, "quantum"), ("classical_qne_s0", CCOL, "classical")):
        g = -risk.portfolio_losses(out[run], w) * 100
        ax.plot(lags, [acf(g, k) for k in lags], color=col, lw=0.9, label=lab)
    ax.set_xlabel("lag (days)"); ax.set_ylabel("ACF of $|r_t|$"); ax.set_ylim(0, None)
    letter(ax, "f", x=-0.3)
    cax = fig.add_axes([0.13, 0.0, 0.42, 0.016])
    cb = fig.colorbar(im, cax=cax, orientation="horizontal"); cb.ax.tick_params(labelsize=6); cb.outline.set_lw(0.4)
    cb.set_label("correlation", fontsize=6.5)
    save(fig, "fig_stylized_facts.pdf")
    print("  kurtosis real/q/c:", round(stats.kurtosis(rp), 2),
          round(stats.kurtosis(-risk.portfolio_losses(out["quantum_qne_s0"], w)), 2),
          round(stats.kurtosis(-risk.portfolio_losses(out["classical_qne_s0"], w)), 2))


# ----------------------------------------------------------------- 13. run-to-run variability
def fig_variability():
    runs = [("A, seed 0", os.path.join(V3, "quantum_qne_s0"), QCOL), ("B, seed 0", os.path.join(ABL, "quantum_qne_6qubits_s0"), QCOL),
            ("seed 1", os.path.join(ABL, "quantum_qne_6qubits_s1"), QCOL), ("seed 2", os.path.join(ABL, "quantum_qne_6qubits_s2"), QCOL),
            ("classical", os.path.join(V3, "classical_qne_s0"), CCOL)]
    rows = [{"run": lab, "col": c, **pd.read_csv(os.path.join(d, "backtest_test.csv"), index_col=0).loc[SINGLE].to_dict()}
            for lab, d, c in runs]
    df = pd.DataFrame(rows)
    fhs = pd.read_csv(os.path.join(V3, "quantum_qne_s0", "backtest_test.csv"), index_col=0).loc["Filtered Hist Sim"]
    fig, ax = plt.subplots(1, 2, figsize=(TEXTW, 1.95))
    for a, k, lab, let in [(ax[0], "exc_rate_99", "portfolio exceptions (%)", "a"),
                           (ax[1], "asset_exc_99_max", "worst-asset exceptions (%)", "b")]:
        a.bar(range(len(df)), df[k] * 100, color=df["col"], width=0.6)
        a.axhline(1.0, color=BLACK, ls=":", lw=0.8)
        if k == "exc_rate_99":
            a.axhline(fhs[k] * 100, color=GREY, ls="--", lw=0.8); a.text(4.45, fhs[k] * 100, "FHS", fontsize=6.3,
                                                                       va="bottom", ha="right", color=GREY)
        a.set_xticks(range(len(df))); a.set_xticklabels(df["run"], fontsize=6.5); a.set_ylabel(lab)
        a.grid(axis="x", visible=False)
        letter(a, let, x=-0.13)
    fig.tight_layout(w_pad=1.0)
    save(fig, "fig_seed_variability.pdf")


# ----------------------------------------------------------------- 14. live forecast record
def fig_live():
    recs = json.load(open(os.path.join(ROOT, "predictions", "forecast_log.json")))["records"]
    recs = [r for r in recs if r.get("outcome")]
    live = np.array([r.get("mode", r.get("source")) == "live" for r in recs])
    dts = pd.to_datetime([r["target_date"] for r in recs])
    ret = np.array([r["outcome"]["port_ret"] for r in recs]) * 100
    q05 = np.array([r["q"]["5"] for r in recs]) * 100; q95 = np.array([r["q"]["95"] for r in recs]) * 100
    v99 = np.array([r["var99"] for r in recs]) * 100
    fig, ax = plt.subplots(figsize=(TEXTW, 2.1))
    ax.fill_between(dts, q05, q95, color=SKY, alpha=0.3, step="mid", lw=0, label="predicted 90% range")
    ax.step(dts, -v99, where="mid", color=VERMIL, lw=0.8, label="$-\\mathrm{VaR}_{99}$")
    ins = (ret >= q05) & (ret <= q95)
    ax.scatter(dts[ins], ret[ins], s=4, color=INK, lw=0, label="realised, inside")
    ax.scatter(dts[~ins], ret[~ins], s=9, color=ORANGE, lw=0, label="realised, outside")
    if live.any():
        ax.scatter(dts[live], ret[live], s=34, facecolors="none", edgecolors=GREEN, lw=1.0, label="issued live")
    ax.set_ylabel("portfolio return (%)")
    ax.legend(ncol=5, loc="upper center", bbox_to_anchor=(0.5, 1.2), handlelength=1.2)
    ax.xaxis.set_major_formatter(matplotlib.dates.DateFormatter("%b %Y"))
    fig.tight_layout()
    save(fig, "fig_live_track.pdf")


# ----------------------------------------------------------------- 15. five-seed experiments (v4)
def _v4_frame():
    from qnegan.registry import results_table
    t = results_table(V4, "test")
    if t.empty:
        return t
    t["config"] = t["run"].str.rsplit("_s", n=1).str[0]
    return t


def _strip(ax, xs, vals, col, clip=None, marker="o"):
    v = np.asarray(vals, float)
    shown = v if clip is None else np.minimum(v, clip)
    jitter = np.linspace(-0.09, 0.09, len(v)) if len(v) > 1 else [0]
    ax.scatter(xs + np.asarray(jitter), shown, s=13, color=col, lw=0, zorder=3, marker=marker, alpha=0.9)
    if clip is not None and (v > clip).any():
        over = v > clip
        ax.scatter(xs + np.asarray(jitter)[over], shown[over], s=22, marker="^", color=col, zorder=4)
    if len(v):
        ax.hlines(np.median(v) if clip is None else min(np.median(v), clip), xs - 0.17, xs + 0.17, color=col, lw=1.4)


def fig_v4():
    t = _v4_frame()
    fhs = t[t.model == "Filtered Hist Sim"].iloc[0]
    opts = [("alt_gda", "Alt-GDA"), ("optimistic", "Optimistic"), ("extragradient", "Extragrad."), ("qne", "QNE")]
    fig, ax = plt.subplots(1, 2, figsize=(TEXTW, 2.15))
    for gi, (gen, col, lab) in enumerate([("quantum6", QCOL, "quantum, 6 qubits"), ("classical11", CCOL, "classical, 11-dim")]):
        for oi, (o, _) in enumerate(opts):
            g = t[(t.config == f"{gen}_{o}") & (t.model == SINGLE)]
            x = oi + (gi - 0.5) * 0.36
            _strip(ax[0], x, g["exc_rate_99"] * 100, col, clip=8)
            _strip(ax[1], x, g["fz0"], col, clip=-3.0)
        ax[0].scatter([], [], color=col, s=13, label=lab)
    ax[0].axhline(1.0, color=BLACK, ls=":", lw=0.8)
    ax[0].axhline(fhs["exc_rate_99"] * 100, color=GREY, ls="--", lw=0.8)
    ax[1].axhline(fhs["fz0"], color=GREY, ls="--", lw=0.8); ax[1].text(3.55, fhs["fz0"], "FHS", fontsize=6.3,
                                                                       va="bottom", ha="right", color=GREY)
    ax[0].set_ylabel("99% exceptions (%)"); ax[1].set_ylabel("FZ0 (lower is better)")
    for a, l in zip(ax, "ab"):
        a.set_xticks(range(len(opts))); a.set_xticklabels([n for _, n in opts]); a.grid(axis="x", visible=False)
        letter(a, l, x=-0.15)
    ax[0].legend(loc="upper left")
    fig.tight_layout(w_pad=1.0)
    save(fig, "fig_optimizers.pdf")

    spec = [("quantum6_qne", "quantum\n6 qubits", QCOL), ("quantum8_qne", "quantum\n8 qubits", QCOL),
            ("classical6_qne", "classical\n6-dim", CCOL), ("classical11_qne", "classical\n11-dim", CCOL)]
    fig, ax = plt.subplots(1, 3, figsize=(TEXTW, 2.1))
    for i, (cfg, _lab, col) in enumerate(spec):
        g = t[(t.config == cfg) & (t.model == SINGLE)]
        _strip(ax[0], i, g["exc_rate_99"] * 100, col, clip=8)
        _strip(ax[1], i, g["asset_exc_99_max"] * 100, col)
        _strip(ax[2], i, g["fz0"], col, clip=-3.0)
    ax[0].axhline(1.0, color=BLACK, ls=":", lw=0.8); ax[1].axhline(1.0, color=BLACK, ls=":", lw=0.8)
    ax[2].axhline(fhs["fz0"], color=GREY, ls="--", lw=0.8)
    for a, lab, l in zip(ax, ["99% exceptions (%)", "worst-asset exceptions (%)", "FZ0"], "abc"):
        a.set_xticks(range(len(spec))); a.set_xticklabels([x[1] for x in spec], fontsize=6.3); a.set_ylabel(lab)
        a.grid(axis="x", visible=False); letter(a, l, x=-0.24)
    fig.tight_layout(w_pad=0.6)
    save(fig, "fig_controls.pdf")

    # validation scheme and meta-game payoff, one panel each
    fig, ax = plt.subplots(1, 2, figsize=(TEXTW, 2.15))
    xt = []
    for gi, (gen, col, glab) in enumerate([("quantum6", QCOL, "quantum"), ("classical11", CCOL, "classical")]):
        for si, (suf, slab) in enumerate([("", "2018-19"), ("_blocked", "blocked")]):
            g = t[(t.config == f"{gen}_qne{suf}") & (t.model == SINGLE)]
            x = gi * 2.4 + si
            _strip(ax[0], x, g["exc_rate_99"] * 100, col, clip=8, marker="o" if si == 0 else "D")
            xt.append((x, f"{glab}\n{slab}"))
    ax[0].axhline(1.0, color=BLACK, ls=":", lw=0.8)
    ax[0].set_xticks([x for x, _ in xt]); ax[0].set_xticklabels([s for _, s in xt], fontsize=6.3)
    ax[0].set_ylabel("single generator, 99% exc. (%)")
    xt = []
    for gi, (gen, col, glab) in enumerate([("quantum6", QCOL, "quantum"), ("classical11", CCOL, "classical")]):
        for si, (suf, slab) in enumerate([("", "GAN value"), ("_fz0psro", "FZ0")]):
            g = t[(t.config == f"{gen}_qne{suf}") & (t.model == f"{MIX} (calibrated)")]
            x = gi * 2.4 + si
            _strip(ax[1], x, g["exc_rate_99"] * 100, col, clip=8, marker="o" if si == 0 else "D")
            xt.append((x, f"{glab}\n{slab}"))
    ax[1].axhline(1.0, color=BLACK, ls=":", lw=0.8)
    ax[1].set_xticks([x for x, _ in xt]); ax[1].set_xticklabels([s for _, s in xt], fontsize=6.3)
    ax[1].set_ylabel("calibrated mixture, 99% exc. (%)")
    for a, l in zip(ax, "ab"):
        a.grid(axis="x", visible=False); letter(a, l, x=-0.15)
    fig.tight_layout(w_pad=1.0)
    save(fig, "fig_validation_payoff.pdf")

    spec = [("quantum6_qne", "reference"), ("quantum6_qne_ewma", "EWMA filter"), ("quantum6_qne_L6", "6 layers"),
            ("quantum6_qne_noise1pct", "noise $p{=}0.01$"), ("quantum6_qne_nofilter", "no filter")]
    fig, ax = plt.subplots(1, 2, figsize=(TEXTW, 2.0))
    for i, (cfg, _lab) in enumerate(spec):
        g = t[(t.config == cfg) & (t.model == SINGLE)]
        _strip(ax[0], i, g["exc_rate_99"] * 100, QCOL if i == 0 else PURPLE, clip=12)
        _strip(ax[1], i, g["fz0"], QCOL if i == 0 else PURPLE, clip=-1.5)
    ax[0].axhline(1.0, color=BLACK, ls=":", lw=0.8); ax[1].axhline(fhs["fz0"], color=GREY, ls="--", lw=0.8)
    for a, lab, l in zip(ax, ["99% exceptions (%)", "FZ0 (clipped at $-1.5$)"], "ab"):
        a.set_xticks(range(len(spec))); a.set_xticklabels([x[1] for x in spec], fontsize=6.5, rotation=20)
        a.set_ylabel(lab); a.grid(axis="x", visible=False); letter(a, l, x=-0.15)
    fig.tight_layout(w_pad=1.0)
    save(fig, "fig_ablations.pdf")


# ----------------------------------------------------------------- 16. single-column variants for the ACM (KDD) version
COLW = 3.33  # inches: \columnwidth of the ACM sigconf template


def fig_kdd():
    """Column-width versions of the main-body result figures for the two-column KDD submission."""
    t = _v4_frame()
    fhs = t[t.model == "Filtered Hist Sim"].iloc[0]
    opts = [("alt_gda", "Alt-GDA"), ("optimistic", "Optim."), ("extragradient", "Extragr."), ("qne", "QNE")]
    gens = [("quantum6", QCOL, "quantum, 6 qubits"), ("classical11", CCOL, "classical, 11-dim")]

    fig, ax = plt.subplots(2, 1, figsize=(COLW, 3.1), sharex=True)
    for gi, (gen, col, lab) in enumerate(gens):
        for oi, (o, _) in enumerate(opts):
            g = t[(t.config == f"{gen}_{o}") & (t.model == SINGLE)]
            x = oi + (gi - 0.5) * 0.36
            _strip(ax[0], x, g["exc_rate_99"] * 100, col, clip=8)
            _strip(ax[1], x, g["fz0"], col, clip=-3.0)
        ax[0].scatter([], [], color=col, s=13, label=lab)
    ax[0].axhline(1.0, color=BLACK, ls=":", lw=0.8); ax[0].axhline(fhs["exc_rate_99"] * 100, color=GREY, ls="--", lw=0.8)
    ax[1].axhline(fhs["fz0"], color=GREY, ls="--", lw=0.8)
    ax[1].text(3.55, fhs["fz0"], "FHS", fontsize=6, va="bottom", ha="right", color=GREY)
    ax[0].set_ylabel("99% exc. (%)"); ax[1].set_ylabel("FZ0")
    ax[1].set_xticks(range(len(opts))); ax[1].set_xticklabels([n for _, n in opts])
    ax[0].legend(loc="upper left", ncol=1, fontsize=6.3)
    for a, l in zip(ax, "ab"):
        a.grid(axis="x", visible=False); letter(a, l, x=-0.17, y=0.92)
    fig.align_ylabels(ax); fig.tight_layout(h_pad=0.3)
    save(fig, "kdd_optimizers.pdf")

    spec = [("quantum6_qne", "Q 6q", QCOL), ("quantum8_qne", "Q 8q", QCOL),
            ("classical6_qne", "C 6-dim", CCOL), ("classical11_qne", "C 11-dim", CCOL)]
    fig, ax = plt.subplots(1, 2, figsize=(COLW, 1.75))
    for i, (cfg, _lab, col) in enumerate(spec):
        g = t[(t.config == cfg) & (t.model == SINGLE)]
        _strip(ax[0], i, g["asset_exc_99_max"] * 100, col)
        _strip(ax[1], i, g["fz0"], col, clip=-3.0)
    ax[0].axhline(1.0, color=BLACK, ls=":", lw=0.8); ax[1].axhline(fhs["fz0"], color=GREY, ls="--", lw=0.8)
    for a, lab, l in zip(ax, ["worst-asset exc. (%)", "FZ0"], "ab"):
        a.set_xticks(range(len(spec))); a.set_xticklabels([x[1] for x in spec], fontsize=5.8, rotation=35)
        a.set_ylabel(lab); a.grid(axis="x", visible=False); letter(a, l, x=-0.33, y=1.0)
    fig.tight_layout(w_pad=0.4)
    save(fig, "kdd_controls.pdf")

    fig, ax = plt.subplots(1, 2, figsize=(COLW, 1.85), sharey=True)
    for panel, variants, model in ((0, [("", "2018-19"), ("_blocked", "blocked")], SINGLE),
                                   (1, [("", "GAN val."), ("_fz0psro", "FZ0")], f"{MIX} (calibrated)")):
        xt = []
        for gi, (gen, col, glab) in enumerate(gens):
            for si, (suf, slab) in enumerate(variants):
                g = t[(t.config == f"{gen}_qne{suf}") & (t.model == model)]
                x = gi * 2.3 + si
                _strip(ax[panel], x, g["exc_rate_99"] * 100, col, clip=8, marker="o" if si == 0 else "D")
                xt.append((x, slab))
        ax[panel].axhline(1.0, color=BLACK, ls=":", lw=0.8)
        ax[panel].set_xticks([x for x, _ in xt]); ax[panel].set_xticklabels([s for _, s in xt], fontsize=5.6, rotation=35)
        ax[panel].grid(axis="x", visible=False)
    ax[0].set_ylabel("99% exc. (%)")
    letter(ax[0], "a", x=-0.3, y=1.0); letter(ax[1], "b", x=-0.08, y=1.0)
    fig.tight_layout(w_pad=0.3)
    save(fig, "kdd_validation_payoff.pdf")

    dates, real, series = _main_series()
    fig, ax = plt.subplots(figsize=(COLW, 1.75))
    end = dates[249:]
    ax.axhspan(-0.5, 4.5, color=GREEN, alpha=0.10, lw=0); ax.axhspan(4.5, 9.5, color=YELLOW, alpha=0.18, lw=0)
    ax.axhspan(9.5, 16, color=VERMIL, alpha=0.10, lw=0)
    labels = {"FHS": "FHS", "historical sim.": "hist. sim.", "champion (classical mixture, cal.)": "champion",
              "quantum single": "quantum"}
    for name, v, c, ls in series:
        cnt = np.convolve((real > v).astype(int), np.ones(250, int), "valid")
        ax.step(end, cnt, where="post", color=c, lw=0.8, label=labels[name])
    ax.set_ylim(-0.3, 14); ax.set_ylabel("exceptions, last 250 d")
    ax.legend(ncol=4, loc="upper center", bbox_to_anchor=(0.5, 1.25), fontsize=6, handlelength=1.0, columnspacing=0.8)
    ax.xaxis.set_major_locator(matplotlib.dates.YearLocator(1))
    ax.xaxis.set_major_formatter(matplotlib.dates.DateFormatter("%Y"))
    nogrid(ax); fig.tight_layout()
    save(fig, "kdd_traffic_light.pdf")


ALL = ["fig_architecture", "fig_circuit", "fig_gan_dynamics", "fig_nash_training", "fig_deployment", "fig_data",
       "fig_toys", "fig_training", "fig_psro", "fig_backtest", "fig_traffic_light", "fig_comparison", "fig_stylized",
       "fig_variability", "fig_live", "fig_v4", "fig_kdd"]

if __name__ == "__main__":
    names = sys.argv[1:] or ALL
    for nm in names:
        if nm == "fig_data":
            fig_garch(fig_data())
        else:
            globals()[nm]()
