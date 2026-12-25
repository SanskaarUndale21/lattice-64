"""
From a capacitance matrix to a three-mode transmon Hamiltonian.

    H = sum_i [4 EC_i n_i^2 - EJ_i cos(phi_i)] + sum_{i<j} E_ij n_i n_j

with EC_i = e^2/2 [C^-1]_ii and E_ij = 4 e^2 [C^-1]_ij. Inverting the full matrix
keeps the indirect capacitive path through the coupler, which matters here
because it is of the same size as the direct qubit-qubit capacitance.

Each transmon is solved exactly in the charge basis, truncated to its lowest
levels, and the coupled problem is diagonalised numerically (no rotating-wave
or perturbative approximation). Energies are in GHz (E/h), times in ns.
"""
import numpy as np
from scipy.constants import e, h
from scipy.optimize import brentq, minimize_scalar

NCUT = 20
MODES = ("q1", "c", "q2")


def charging(C_fF, cj_fF=3.0):
    """EC (GHz) of each mode and the coupling matrix E_ij (GHz) from a Maxwell matrix.

    C_fF rows: q1, c, q2, then readout claws, which are held at fixed voltage by
    their resonators here and therefore only add to the diagonal. cj is the
    junction's own capacitance to ground.
    """
    C = np.array(C_fF, float)[:3, :3]
    C = 0.5 * (C + C.T) + np.eye(3) * cj_fF
    inv = np.linalg.inv(C * 1e-15)
    EC = e**2 / 2 * np.diag(inv) / h / 1e9
    E = 4 * e**2 * inv / h / 1e9
    np.fill_diagonal(E, 0.0)
    return EC, E


def transmon(EC, EJ, levels):
    """Lowest eigenstates of one transmon: energies (from 0), charge and cos(phi) matrices."""
    n = np.arange(-NCUT, NCUT + 1)
    cos = 0.5 * (np.eye(2 * NCUT + 1, k=1) + np.eye(2 * NCUT + 1, k=-1))
    w, v = np.linalg.eigh(np.diag(4.0 * EC * n**2) - EJ * cos)
    v = v[:, :levels]
    return w[:levels] - w[0], v.T @ (n[:, None] * v), v.T @ cos @ v


def f01(EC, EJ):
    w, _, _ = transmon(EC, EJ, 2)
    return w[1]


def ej_for(EC, freq):
    """Junction energy that gives a 0-1 frequency."""
    return brentq(lambda x: f01(EC, x) - freq, EC, 400 * EC)


def _embed(ops):
    out = ops[0]
    for o in ops[1:]:
        out = np.kron(out, o)
    return out


class Chip:
    """Two qubits and a tunable coupler. Mode order in every tensor product: q1, c, q2."""

    def __init__(self, C_fF, f1, f2, levels=(5, 6, 5), cj_fF=3.0):
        self.EC, self.E = charging(C_fF, cj_fF)
        self.levels = levels
        self.EJ1, self.EJ2 = ej_for(self.EC[0], f1), ej_for(self.EC[2], f2)

    def hamiltonian(self, fc, parts=False):
        """Full Hamiltonian with the coupler's bare frequency set to fc."""
        EJ = (self.EJ1, ej_for(self.EC[1], fc), self.EJ2)
        w, n = [], []
        for i in range(3):
            wi, ni, _ = transmon(self.EC[i], EJ[i], self.levels[i])
            w.append(np.diag(wi))
            n.append(ni)
        I = [np.eye(k) for k in self.levels]
        H0 = sum(_embed([w[i] if k == i else I[k] for k in range(3)]) for i in range(3))
        V = sum(self.E[i, j] * _embed([n[k] if k in (i, j) else I[k] for k in range(3)])
                for i, j in ((0, 1), (1, 2), (0, 2)))
        return (H0, V) if parts else H0 + V

    def index(self, a, c, b):
        """Position of the product state |q1=a, coupler=c, q2=b>."""
        return (a * self.levels[1] + c) * self.levels[2] + b

    def dressed(self, fc, labels=((0, 0, 0), (1, 0, 0), (0, 0, 1), (1, 0, 1))):
        """Energies and eigenvectors adiabatically connected to the given product states."""
        w, v = np.linalg.eigh(self.hamiltonian(fc))
        weight = np.abs(v) ** 2
        taken, idx = set(), []
        for lab in labels:
            order = np.argsort(-weight[self.index(*lab)])
            k = next(k for k in order if k not in taken)
            taken.add(k)
            idx.append(k)
        return w[idx], v[:, idx]

    def zz(self, fc):
        """ZZ interaction (GHz): how much one qubit's frequency depends on the other's state."""
        E, _ = self.dressed(fc)
        return E[3] - E[1] - E[2] + E[0]

    def g_eff(self, fc):
        """Effective exchange coupling (GHz): half the avoided crossing with the qubits resonant."""
        f = 0.5 * (f01(self.EC[0], self.EJ1) + f01(self.EC[2], self.EJ2))
        keep = self.EJ1, self.EJ2
        self.EJ1 = ej_for(self.EC[0], f)

        def split(f2):
            self.EJ2 = ej_for(self.EC[2], f2)
            E, _ = self._pair(fc)
            return E

        r = minimize_scalar(split, bounds=(f - 0.08, f + 0.08), method="bounded", options=dict(xatol=1e-6))
        self.EJ1, self.EJ2 = keep
        return r.fun / 2

    def _pair(self, fc):
        w, v = np.linalg.eigh(self.hamiltonian(fc))
        weight = np.abs(v[self.index(1, 0, 0)]) ** 2 + np.abs(v[self.index(0, 0, 1)]) ** 2
        a, b = np.sort(np.argsort(-weight)[:2])
        return w[b] - w[a], v[:, [a, b]]

    def idle_point(self, lo=6.2, hi=8.5, step=0.05):
        """Highest coupler frequency in [lo, hi] at which the ZZ interaction crosses zero.

        There can be two crossings. The upper one is preferred because the exchange
        coupling almost vanishes there as well.
        """
        grid = np.arange(lo, hi, step)
        zz = [self.zz(f) for f in grid]
        for k in range(len(grid) - 1, 0, -1):
            if zz[k] * zz[k - 1] < 0:
                return brentq(self.zz, grid[k - 1], grid[k], xtol=1e-6)
        raise ValueError("ZZ does not cross zero in this range")
