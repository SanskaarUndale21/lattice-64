#!/usr/bin/env python3
"""
For a grid of qubit frequency pairs: can the coupler switch the ZZ interaction off, and where?

Writes results/pair_map.npz with, for every (f1, f2):
  idle   coupler frequency (GHz) at which ZZ crosses zero, NaN if it never does
  mixing share of the neighbour's excitation in the "isolated" qubit state at that point
  slope  d ZZ / d fc there (dimensionless), how precisely the coupler must be held
  zz_min smallest |ZZ| (GHz) found on the scan, for pairs without a crossing
"""
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, ROOT)
import numpy as np  # noqa: E402
from scipy.optimize import brentq  # noqa: E402

from lattice import cell  # noqa: E402
from lattice.hamiltonian import Chip  # noqa: E402

F = np.round(np.arange(4.60, 5.4001, 0.05), 3)
CAP = cell.pair(cell.load()[0])                 # a pair inside the lattice, not on its own


def pair(args):
    i, j = args
    chip = Chip(CAP, F[i], F[j], levels=(4, 5, 4))
    fc = np.arange(max(F[i], F[j]) + 0.5, 8.6, 0.1)
    zz = np.array([chip.zz(f) for f in fc])
    idle = mixing = slope = np.nan
    for k in range(len(fc) - 1, 0, -1):
        if zz[k] * zz[k - 1] < 0:
            root = brentq(chip.zz, fc[k - 1], fc[k], xtol=1e-5)
            if abs(chip.zz(root)) < 1e-6:                  # a real zero, not a jump at a level crossing
                idle = root
                slope = (chip.zz(root + 0.01) - chip.zz(root - 0.01)) / 0.02
                _, v = chip.dressed(root)
                mixing = abs(v[chip.index(0, 0, 1), 1]) ** 2
                break
    return i, j, idle, mixing, slope, float(np.abs(zz).min())


def main():
    n = len(F)
    out = {k: np.full((n, n), np.nan) for k in ("idle", "mixing", "slope", "zz_min")}
    jobs = [(i, j) for i in range(n) for j in range(i, n)]     # the cell is mirror symmetric
    t = time.time()
    with ProcessPoolExecutor(2) as pool:
        for i, j, *vals in pool.map(pair, jobs, chunksize=4):
            for k, v in zip(out, vals):
                out[k][i, j] = out[k][j, i] = v
    np.savez(os.path.join(ROOT, "results", "pair_map.npz"), f=F, **out)
    print(f"{len(jobs)} pairs in {time.time() - t:.0f} s")
    d = {}
    for i, j in jobs:
        d.setdefault(round(F[j] - F[i], 3), []).append((out["idle"][i, j], out["mixing"][i, j], out["slope"][i, j]))
    print("detuning  with idle point   idle range (GHz)   worst mixing   worst |slope|")
    for k, v in d.items():
        v = np.array(v)
        ok = ~np.isnan(v[:, 0])
        if ok.any():
            print(f"{k:6.2f}   {ok.sum():3d} / {len(v):<3d}        {np.nanmin(v[:, 0]):.2f} - {np.nanmax(v[:, 0]):.2f}        "
                  f"{np.nanmax(v[:, 1]):.1e}       {np.nanmax(abs(v[:, 2])):.1e}")
        else:
            print(f"{k:6.2f}   {0:3d} / {len(v):<3d}")


if __name__ == "__main__":
    main()
