#!/usr/bin/env python3
"""
Exchange coupling of qubit a to the other qubits of the cluster, all couplers at their idle point.

Other qubits are parked away from the pair being measured, at two different places, to show that they do
not disturb the result. Writes results/stray.json.
"""
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, ROOT)
import numpy as np  # noqa: E402

from lattice import cell, em  # noqa: E402
from lattice.hamiltonian import Chip  # noqa: E402
from lattice.stray import Cluster, separation  # noqa: E402

F, LIMIT = 5.0, 0.01


def one(job):
    q, park, idle, most = job
    freq = np.full(15, idle)
    freq[[0, 1, *range(9, 15)]] = park
    freq[[0, q]] = F
    return Cluster(cell.load()[0], most).coupling(freq, 0, q)


def main():
    C, _, data = cell.load()
    shapes = em.cluster()[1]
    idle = Chip(cell.pair(C), F - 0.06, F + 0.06).idle_point(5.7, 9.0)
    qubits, parks = [1, *range(9, 15)], (5.3, 4.7)
    with ProcessPoolExecutor(3) as pool:
        g = np.array(list(pool.map(one, [(q, p, idle, 3) for q in qubits for p in parks]))).reshape(-1, 2)
    print(f"couplers idle at {idle:.3f} GHz\nfrom qubit a to   distance   coupling, bystanders high / low   keep apart by")
    worst = {}
    for q, pair in zip(qubits, g):
        d = round(shapes[0].centroid.distance(shapes[q].centroid))
        worst[d] = max(worst.get(d, 0), pair.max())
        print(f"  {data['order'][q]:12s} {d:8d} um   {1e6 * pair[0]:8.1f} / {1e6 * pair[1]:.1f} kHz          {1000 * separation(pair.max(), LIMIT):6.1f} MHz")
    json.dump(dict(limit=LIMIT, idle=idle, neighbour=dict(g=worst[400], separation=separation(worst[400], LIMIT)),
                   diagonal=dict(g=worst[566], separation=separation(worst[566], LIMIT)),
                   straight=dict(g=worst[800], separation=separation(worst[800], LIMIT))),
              open(os.path.join(ROOT, "results", "stray.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
