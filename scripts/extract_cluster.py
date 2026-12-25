#!/usr/bin/env python3
"""usage: extract_cluster.py h [h ...]     Solve the cluster at each edge mesh size (um); append to results/cluster_capacitance.json."""
import json
import os
import sys
import time

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, ROOT)
import numpy as np  # noqa: E402

from lattice import em  # noqa: E402

path = os.path.join(ROOT, "results", "cluster_capacitance.json")
names, shapes, etch, owner = em.cluster()
for h in map(float, sys.argv[1:]):
    d = os.path.join(ROOT, "build", f"cluster_h{h}")
    os.makedirs(d, exist_ok=True)
    t = time.time()
    n = em.build_mesh(shapes, etch, os.path.join(d, "chip.msh"), h=h)
    print(f"h={h} um: {n} tetrahedra, meshed in {time.time() - t:.0f} s", flush=True)
    C = em.run_palace(os.path.join(d, "chip.msh"), d, len(names))
    data = json.load(open(path)) if os.path.exists(path) else dict(order=names, owner=owner, unit="fF", runs=[])
    data["runs"] = sorted([r for r in data["runs"] if r["h"] != h] + [dict(h=h, tets=n, C=C.tolist())], key=lambda r: -r["h"])
    json.dump(data, open(path, "w"), indent=1)
    out = [-C[owner[k], 3 + k] for k in range(6)]
    print(f"  {time.time() - t:.0f} s   qubits {C[0, 0]:.2f} {C[1, 1]:.2f}  coupler {C[2, 2]:.2f}  qubit-coupler {-C[0, 2]:.3f} {-C[1, 2]:.3f}"
          f"  qubit-qubit {-C[0, 1]:.4f}\n  outer couplers to their qubit {np.round(out, 3)}", flush=True)
