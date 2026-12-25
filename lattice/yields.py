"""
How many imperfect chips work? Monte Carlo over fabrication scatter for a square lattice of
qubits with a tunable coupler on every edge.

A coupler works if its two qubits differ by an amount inside the usable window, which comes
from the exact three-body model (scripts/window.py). Qubits only interact with their direct
neighbours in this model.
"""
from math import erfc

import numpy as np


def coupler_failure(step, sigma, window):
    """Exact probability that one coupler fails. The difference of two qubits scatters by sqrt(2) sigma."""
    s = 2 * sigma
    below = 0.5 * (erfc((step - window[0]) / s) - erfc((step + window[0]) / s))
    above = 0.5 * (erfc((window[1] - step) / s) + erfc((window[1] + step) / s))
    return below + above


def edges(n):
    """Neighbour pairs of an n x n lattice, as two index arrays."""
    i = np.arange(n * n).reshape(n, n)
    return (np.r_[i[:, :-1].ravel(), i[:-1].ravel()], np.r_[i[:, 1:].ravel(), i[1:].ravel()])


def checkerboard(n, step):
    """Two frequencies in a chess pattern, step apart, as offsets from the mean."""
    r, c = np.indices((n, n))
    return (((r + c) % 2) - 0.5).ravel() * step


def bad_couplers(plan, sigma, window, chips, rng, n):
    """Number of couplers that cannot be switched off, for each simulated chip. Frequencies in GHz."""
    a, b = edges(n)
    f = plan + sigma * rng.standard_normal((chips, n * n))
    d = np.abs(f[:, a] - f[:, b])
    return ((d < window[0]) | (d > window[1])).sum(1)


def interval(k, n, z=1.96):
    """95% Wilson interval of a proportion."""
    p = k / n
    m = (p + z * z / 2 / n) / (1 + z * z / n)
    h = z * np.sqrt(p * (1 - p) / n + z * z / 4 / n / n) / (1 + z * z / n)
    return m - h, m + h
