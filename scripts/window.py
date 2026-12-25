#!/usr/bin/env python3
"""Fine scan of the detuning at three mean frequencies: the edges of the usable window. Writes results/window.json."""
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path[:0] = [ROOT, os.path.join(ROOT, "scripts")]
import numpy as np  # noqa: E402
import pair_map  # noqa: E402

MEANS = (4.8, 5.0, 5.2)
DELTA = np.r_[0.0005, 0.001, 0.002, 0.003, 0.005, 0.0075, 0.01, 0.015, np.arange(0.02, 0.08, 0.005), np.arange(0.08, 0.18, 0.02), np.arange(0.18, 0.2801, 0.005)]
MIXING_LIMIT = 0.01


def one(a):
    mean, d = a
    pair_map.F = np.array([mean - d / 2, mean + d / 2])
    return pair_map.pair((0, 1))[2:5]


def main():
    out = []
    with ProcessPoolExecutor(2) as pool:
        for mean in MEANS:
            r = np.array(list(pool.map(one, [(mean, d) for d in DELTA])))
            good = ~np.isnan(r[:, 0]) & (r[:, 1] < MIXING_LIMIT)
            # window: the unbroken run of good points around 0.1 GHz
            k = int(np.argmin(abs(DELTA - 0.1)))
            lo = hi = k
            while lo > 0 and good[lo - 1]:
                lo -= 1
            while hi < len(DELTA) - 1 and good[hi + 1]:
                hi += 1
            out.append(dict(mean=mean, lo=float(DELTA[lo]), hi=float(DELTA[hi]), idle_max=float(np.nanmax(r[lo:hi + 1, 0])),
                            delta=DELTA.tolist(), idle=r[:, 0].tolist(), mixing=r[:, 1].tolist()))
            print(f"mean {mean} GHz: usable detuning {1000 * DELTA[lo]:.1f} to {1000 * DELTA[hi]:.0f} MHz, idle up to {np.nanmax(r[lo:hi + 1, 0]):.2f} GHz")
    json.dump(dict(mixing_limit=MIXING_LIMIT, scans=out), open(os.path.join(ROOT, "results", "window.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
