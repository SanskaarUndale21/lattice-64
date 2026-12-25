"""
From the capacitances of the lattice centre to the numbers of one coupled pair.

All fifteen islands of the cluster carry charge, so the full matrix is inverted first. The pair and
its coupler are then picked out, with every other island left in its ground state. The result is
returned as an equivalent 3 x 3 capacitance matrix that lattice.hamiltonian.Chip accepts.
"""
import json
import os

import numpy as np

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results", "cluster_capacitance.json")
CJ = 3.0            # junction capacitance to ground, fF, as in hamiltonian.charging


def load(path=PATH):
    """(C extrapolated to an infinitely fine mesh, largest fit residual, data). Charge crowds at metal edges, so C is linear in h."""
    data = json.load(open(path))
    runs = data["runs"][-3:]
    h, C = np.array([r["h"] for r in runs]), np.array([r["C"] for r in runs])
    C = 0.5 * (C + C.transpose(0, 2, 1))
    k = np.polyfit(h, C.reshape(len(h), -1), 1)
    residual = np.abs(k[0] * h[:, None] + k[1] - C.reshape(len(h), -1)).max()
    return k[1].reshape(C.shape[1:]), float(residual), data


def reduce(C, keep):
    """Equivalent capacitance matrix of the islands in keep, the others floating behind their own junctions."""
    full = np.linalg.inv(np.asarray(C) + CJ * np.eye(len(C)))
    return np.linalg.inv(full[np.ix_(keep, keep)]) - CJ * np.eye(len(keep))


def pair(C):
    """Matrix in the order qubit, coupler, qubit."""
    return reduce(C, [0, 2, 1])
