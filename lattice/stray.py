"""
Stray exchange coupling between qubits that have no coupler of their own.

The whole cluster is diagonalised as a set of transmons that hold at most a few excitations in
total. Charge operators change the excitation number by an odd amount, so states with an odd
number form their own block, which contains everything a single excitation can do. Terms that
create or destroy pairs are kept: near a cancellation point they matter.

A classical linear model was tried first. It misses the anharmonicity and was wrong by a factor
of several at the point where a coupler is switched off.
"""
import itertools

import numpy as np
from scipy.optimize import minimize_scalar
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh

from .cell import CJ
from .hamiltonian import e, ej_for, h, transmon


class Cluster:
    def __init__(self, C, most=3, modes=None):
        """C: capacitance matrix in fF. most: largest total number of excitations. modes: islands kept as quantum modes."""
        inv = np.linalg.inv((np.asarray(C) + CJ * np.eye(len(C))) * 1e-15)
        self.modes = list(range(len(C))) if modes is None else list(modes)
        inv = inv[np.ix_(self.modes, self.modes)]
        self.EC = e**2 / 2 * np.diag(inv) / h / 1e9
        self.E = 4 * e**2 * inv / h / 1e9
        self.most, m = most, len(self.modes)
        states = []
        for k in range(1, most + 1, 2):
            for combo in itertools.combinations_with_replacement(range(m), k):
                states.append(tuple(np.bincount(combo, minlength=m)))
        self.states, self.where = np.array(states), {s: i for i, s in enumerate(states)}
        # every way two modes can exchange, gain or lose excitations: (row, column, i, j, from i, to i, from j, to j)
        rows = []
        for s, col in self.where.items():
            for i, j in itertools.combinations(range(m), 2):
                for x in range(s[i] % 2 ^ 1, most + 1, 2):
                    for y in range(s[j] % 2 ^ 1, most + 1, 2):
                        row = self.where.get(s[:i] + (x,) + s[i + 1:j] + (y,) + s[j + 1:])
                        if row is not None:
                            rows.append((row, col, i, j, s[i], x, s[j], y))
        self.hops = np.array(rows).T

    def hamiltonian(self, freq):
        """freq: 0-1 frequency (GHz) of every kept mode."""
        w, n = zip(*[transmon(ec, ej_for(ec, f), self.most + 1)[:2] for ec, f in zip(self.EC, freq)])
        w, n = np.array(w), np.array(n)
        row, col, i, j, a, x, b, y = self.hops
        energy = w[np.arange(len(w))[None], self.states].sum(1)
        size = len(self.states)
        return coo_matrix((self.E[i, j] * n[i, x, a] * n[j, y, b], (row, col)), (size, size)).tocsr() + diags(energy)

    def gap(self, freq, a, b):
        """Distance between the two eigenstates that carry an excitation of modes a and b."""
        H = self.hamiltonian(freq)
        ia, ib = (self.where[tuple(np.eye(len(self.modes), dtype=int)[k])] for k in (a, b))
        if H.shape[0] < 1500:
            w, v = np.linalg.eigh(H.toarray())
        else:
            w, v = eigsh(H, k=len(self.modes) + 4, sigma=0.5 * (freq[a] + freq[b]))
        weight = v[ia] ** 2 + v[ib] ** 2
        p, q = np.argsort(-weight)[:2]
        return abs(w[p] - w[q])

    def coupling(self, freq, a, b, span=0.12):
        """
        Exchange coupling (GHz): half the smallest gap while mode b is swept through mode a.

        The sweep is wide because couplers push a qubit's frequency down, by an amount that depends
        on how many it has. Raises if the smallest gap lies at the end of the sweep.
        """
        freq = np.array(freq, float)

        def gap(f):
            x = freq.copy()
            x[b] = f
            return self.gap(x, a, b)

        grid = np.linspace(freq[a] - span, freq[a] + span, 25)
        k = int(np.argmin([gap(f) for f in grid]))
        if k in (0, len(grid) - 1):
            raise ValueError("the two modes never cross in this sweep")
        step = grid[1] - grid[0]
        r = minimize_scalar(gap, bounds=(grid[k] - step, grid[k] + step), method="bounded", options=dict(xatol=1e-7))
        return r.fun / 2


def separation(g, limit):
    """Smallest frequency difference that keeps the shared part of an excitation below the limit."""
    return 2 * abs(g) * float(np.sqrt(1 / limit - 1))
