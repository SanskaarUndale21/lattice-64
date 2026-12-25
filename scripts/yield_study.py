#!/usr/bin/env python3
"""Yield of the 64-qubit lattice against fabrication scatter, with the best frequency step for each. Writes results/yield.json."""
import json
import os
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, ROOT)
import numpy as np  # noqa: E402

from lattice.yields import bad_couplers, checkerboard, coupler_failure, interval  # noqa: E402

N, CHIPS = 8, 20000


def main():
    scans = json.load(open(os.path.join(ROOT, "results", "window.json")))["scans"]
    window = max(s["lo"] for s in scans), min(s["hi"] for s in scans)       # safe at every mean frequency
    rng = np.random.default_rng(0)
    rows = []
    print(f"window {1000 * window[0]:.1f} to {1000 * window[1]:.0f} MHz, {CHIPS} chips per point")
    for sigma in (0.005, 0.010, 0.015, 0.020, 0.030, 0.050, 0.080):
        steps = np.arange(0.0, 0.2, 0.002)
        step = float(steps[int(np.argmin([coupler_failure(s, sigma, window) for s in steps]))])
        bad = bad_couplers(checkerboard(N, step), sigma, window, CHIPS, rng, N)
        k = int((bad == 0).sum())
        lo, hi = interval(k, CHIPS)
        rows.append(dict(sigma=sigma, step=step, perfect=k / CHIPS, low=lo, high=hi, bad_mean=float(bad.mean()), at_most_2=float((bad <= 2).mean())))
        print(f"scatter {1000 * sigma:3.0f} MHz  best step {1000 * step:3.0f} MHz  perfect chips {100 * k / CHIPS:6.2f}% [{100 * lo:.2f}, {100 * hi:.2f}]"
              f"  bad couplers {bad.mean():6.2f} of 112  at most two bad {100 * (bad <= 2).mean():6.2f}%")
    json.dump(dict(n=N, chips=CHIPS, window=window, rows=rows), open(os.path.join(ROOT, "results", "yield.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
