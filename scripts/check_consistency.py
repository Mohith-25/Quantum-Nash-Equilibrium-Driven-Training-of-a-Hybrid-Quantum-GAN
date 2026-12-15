"""Consistency check between paper/main.tex, the generated fragments and the stored results.

  python scripts/check_consistency.py            (exit code 1 if anything fails)

Checks
 1. every \\input{generated/...} fragment exists and every \\Num... macro used is defined;
 2. the fragments are current: re-running `qnegan summarize` into a temporary copy changes nothing
    (skipped with --no-regen);
 3. every decimal number written by hand in the text (outside macros and fragments) is either a
    design constant listed below, a value that occurs in a generated fragment or macro, or one of
    the explicit claims recomputed here from stored files (GARCH kurtosis, v2 exception rates);
 4. lists the open \\todo{} placeholders.
"""
import glob
import os
import re
import sys

import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
PAPER = os.path.join(ROOT, "paper", "main.tex")
GEN = os.path.join(ROOT, "paper", "generated")

# design constants and textbook values that are not results (levels, sizes, hyper-parameters, dates)
CONSTANTS = {"0.975", "0.99", "0.95", "0.94", "0.5", "0.999", "0.1", "0.01", "0.05", "1.386", "2.33", "1.8", "0.025",
             "0.15", "0.31", "1.37", "1.39", "4.9", "2.7", "12.0", "0.017", "6.2", "15", "97.5", "-2.5"}


def claimed_numbers(text):
    body = re.sub(r"\\Num[A-Za-z]+", " ", text)
    body = re.sub(r"\\(?:tab)?input\{[^}]*\}", " ", body)
    body = re.sub(r"\\(includegraphics|label|ref|cite)\{[^}]*\}", " ", body)
    body = body.split("\\begin{thebibliography}")[0]
    return set(re.findall(r"(?<![\w.])-?\d+\.\d+(?![\w.])", body))


def generated_values():
    vals = set()
    for p in glob.glob(os.path.join(GEN, "*.tex")):
        vals |= set(re.findall(r"-?\d+\.\d+", open(p, encoding="utf-8").read()))
    return vals | {v.lstrip("-") for v in vals} | {"-" + v for v in vals}


def recomputed_claims():
    """Numbers in the prose that are recomputed here from stored data."""
    from scipy import stats

    from qnegan.config import load_config, resolve_path
    from qnegan.finance.data import MarketData
    out = set()
    cfg = load_config()
    cfg["data"]["prices_path"] = resolve_path(cfg["data"]["prices_path"])
    d = MarketData(cfg)
    r = np.concatenate([d.train.r, d.val.r, d.test.r])
    s = np.concatenate([d.train.sigma, d.val.sigma, d.test.sigma])
    for t in ("SPY", "HYG", "EEM"):
        i = d.tickers.index(t)
        out |= {f"{stats.kurtosis(r[:, i]):.1f}", f"{stats.kurtosis(r[:, i] / s[:, i]):.1f}"}
    v2 = pd.read_csv(os.path.join(ROOT, "results", "finance_v2", "comparison_test.csv"), index_col=0)
    for m in v2.index:
        if "QNE" not in m and "altgd" not in m and "qne" not in m:
            continue
        out.add(f"{100 * v2.loc[m, 'exc_rate_99']:.1f}")
    v3 = pd.read_csv(os.path.join(ROOT, "results", "finance_v3_dev", "classical_qne_s0", "backtest_test.csv"), index_col=0)
    out |= {f"{100 * x:.2f}" for x in v3["exc_rate_99"]} | {f"{100 * x:.2f}" for x in v3["mean_var_99"]}
    out |= {f"{x:.3f}" for x in v3["fz0"]}
    return out


def main(argv):
    text = open(PAPER, encoding="utf-8").read()
    problems = []
    for frag in re.findall(r"\\(?:tab)?input\{(generated/[^}]+)\}", text):
        path = os.path.join(ROOT, "paper", frag + ("" if frag.endswith(".tex") else ".tex"))
        if not os.path.exists(path):
            problems.append(f"missing fragment {frag}")
    defined = set(re.findall(r"\\newcommand\{\\(Num[A-Za-z]+)\}", open(os.path.join(GEN, "numbers.tex"), encoding="utf-8").read()))
    used = set(re.findall(r"\\(Num[A-Za-z]+)", text))
    problems += [f"undefined macro \\{m}" for m in sorted(used - defined)]

    if "--no-regen" not in argv:
        import shutil
        import tempfile

        from qnegan import summaries
        before = {p: open(p, encoding="utf-8").read().split("\n", 1)[1] for p in glob.glob(os.path.join(GEN, "tab_*.tex"))}
        tmp = tempfile.mkdtemp()
        shutil.copytree(GEN, os.path.join(tmp, "generated"))
        summaries.summarize(log=lambda m: None)
        for p, old in before.items():
            new = open(p, encoding="utf-8").read().split("\n", 1)[1]
            if new != old:
                problems.append(f"{os.path.basename(p)} was stale (regenerated now)")

    allowed = CONSTANTS | generated_values() | recomputed_claims()
    unmatched = sorted(n for n in claimed_numbers(text) if n not in allowed and n.lstrip("-") not in allowed)
    problems += [f"hand-written number {n} not found in generated results, claims or constants" for n in unmatched]

    todos = re.findall(r"\\todo\{([^}]*(?:\{[^}]*\}[^}]*)*)\}", text)
    print(f"{len(used)} macros used, {len(defined)} defined; {len(todos)} open \\todo placeholders")
    for t in todos:
        print(f"  TODO: {t[:110]}")
    for p in problems:
        print(f"  FAIL: {p}")
    print("consistency check:", "passed" if not problems else f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
