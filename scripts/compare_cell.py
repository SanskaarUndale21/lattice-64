#!/usr/bin/env python3
"""One pair alone against the same pair inside the lattice."""
import json
import os
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, ROOT)
import numpy as np  # noqa: E402

from lattice import cell  # noqa: E402
from lattice.hamiltonian import Chip, transmon  # noqa: E402

C, residual, data = cell.load()
print(f"mesh sizes used {[r['h'] for r in data['runs'][-3:]]}, largest fit residual {residual:.3f} fF")
alone = np.array(json.load(open(os.path.join(ROOT, "results", "pair_capacitance.json")))["C"])[:3, :3]
for name, m in (("alone", alone), ("lattice", cell.pair(C))):
    chip = Chip(m, 4.937, 5.063)
    w, _, _ = transmon(chip.EC[0], chip.EJ1, 3)
    fc = np.arange(5.7, 9.0, 0.1)
    zz = 1e6 * np.array([chip.zz(f) for f in fc])
    try:
        idle = f"{chip.idle_point(5.7, 9.0):.3f} GHz"
    except ValueError:
        idle = "none"
    print(f"{name:8s} Cq {m[0, 0]:.2f} Cc {m[1, 1]:.2f} Cqc {-m[0, 1]:.3f} Cqq {-m[0, 2]:.4f} fF   ratio Cqq Cc / Cqc^2 = {m[0, 2] * m[1, 1] / m[0, 1] ** 2 * -1:.2f}"
          f"   anharmonicity {1000 * (w[2] - 2 * w[1]):.0f} MHz   ZZ off at {idle}   smallest |ZZ| {abs(zz).min():.1f} kHz")
i = np.linalg.inv(C + cell.CJ * np.eye(len(C)))
n = np.abs(i[:9, :]) / np.sqrt(np.outer(np.diag(i)[:9], np.diag(i)))
print("strongest unwanted relative couplings of qubit a:")
owner = data["owner"]
wanted = {0, 1, 2} | {3 + k for k in range(6) if owner[k] == 0} | {9 + k for k in range(6) if owner[k] == 0}
for k in sorted((k for k in range(15) if k not in wanted), key=lambda k: -n[0, k])[:4]:
    print(f"  to {data['order'][k]}: {n[0, k]:.5f}   (qubit-qubit direct {n[0, 1]:.5f}, qubit-coupler {n[0, 2]:.5f})")
