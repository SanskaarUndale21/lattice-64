#!/usr/bin/env python3
"""
Yield of the 64-qubit lattice against fabrication scatter, for three frequency patterns.

A chip is perfect if every coupler can be switched off and no two qubits up to two sites apart
share more than 1% of an excitation. Writes results/yield.json.
"""
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, ROOT)
import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

from lattice.yields import best_tile, interval, rules, tile, violations  # noqa: E402

N, CHIPS = 8, 20000
SIGMA = (0.002, 0.005, 0.0075, 0.010, 0.015, 0.020, 0.030)


def load():
    scans = json.load(open(os.path.join(ROOT, "results", "window.json")))["scans"]
    stray = json.load(open(os.path.join(ROOT, "results", "stray.json")))
    # lower edge: the larger of the values from the lone pair and from the whole cluster
    window = max(stray["neighbour"]["separation"], *(s["lo"] for s in scans)), min(s["hi"] for s in scans)
    return window, stray["diagonal"]["separation"], stray["straight"]["separation"]


def one(job):
    k, sigma = job
    rule = rules(N, *load())
    rng = np.random.default_rng([k, int(sigma * 1e6)])
    values, _ = best_tile(k, sigma, rule, N, rng)
    bad = violations(tile(values, N), sigma, rule, CHIPS, rng)
    good = int((bad == 0).sum())
    lo, hi = interval(good, CHIPS)
    return dict(tile=k, sigma=sigma, values=values.tolist(), perfect=good / CHIPS, low=lo, high=hi, broken_mean=float(bad.mean()))


def main():
    window, diagonal, straight = load()
    print(f"neighbours {1000 * window[0]:.1f} to {1000 * window[1]:.0f} MHz apart, diagonal at least {1000 * diagonal:.1f}, two sites apart at least {1000 * straight:.1f} MHz")
    with ProcessPoolExecutor(3) as pool:
        rows = list(pool.map(one, [(k, s) for s in SIGMA for k in (2, 3, 4)]))
    for r in rows:
        print(f"scatter {1000 * r['sigma']:4.1f} MHz  {r['tile']}x{r['tile']} pattern  perfect chips {100 * r['perfect']:6.2f}% [{100 * r['low']:.2f}, {100 * r['high']:.2f}]  broken rules {r['broken_mean']:.2f}")
    fig, ax = plt.subplots(figsize=(8, 4.6))
    for k, name, colour in ((2, "2 x 2 pattern", "#9aa3b2"), (3, "3 x 3 pattern", "#e8923a"), (4, "4 x 4 pattern", "#3b76c4")):
        r = [x for x in rows if x["tile"] == k]
        x, y = [1000 * q["sigma"] for q in r], [100 * q["perfect"] for q in r]
        ax.plot(x, y, "o-", color=colour, label=name)
    ax.set(xlabel="fabrication scatter of the qubit frequency (MHz, standard deviation)", ylabel="chips that keep every rule (%)", ylim=(-3, 103))
    ax.grid(alpha=0.3)
    ax.legend(frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(ROOT, "docs", "images", "yield.png"), dpi=130)
    json.dump(dict(n=N, chips=CHIPS, window=window, diagonal=diagonal, straight=straight, rows=rows), open(os.path.join(ROOT, "results", "yield.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
