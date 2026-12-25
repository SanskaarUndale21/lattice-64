"""Lesson 12: build 2000 simulated 64-qubit chips and count how many obey every rule of this project."""
import json
import os
import sys

import numpy as np

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
sys.path.insert(0, ROOT)
from lattice.yields import rules, tile, violations  # noqa: E402

data = json.load(open(os.path.join(ROOT, "results", "yield.json")))
rule = rules(8, data["window"], data["diagonal"], data["straight"])
rng = np.random.default_rng(0)
chess = np.array([[0, 100], [100, 0]]).ravel() / 1000                      # two frequencies, 100 MHz apart
clever = next(r["values"] for r in data["rows"] if r["tile"] == 4 and r["sigma"] == 0.005)
print("factory error   chess pattern   4 x 4 pattern")
for sigma in (2, 5, 7.5, 10, 20):
    good = [100 * (violations(tile(p, 8), sigma / 1000, rule, 2000, rng) == 0).mean() for p in (chess, clever)]
    print(f"{sigma:7.1f} MHz {good[0]:13.1f}% {good[1]:14.1f}%")
