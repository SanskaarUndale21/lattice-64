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


def second_neighbours(n):
    """(diagonal pairs, pairs two sites apart in a straight line), each as two index arrays."""
    i = np.arange(n * n).reshape(n, n)
    diagonal = (np.r_[i[:-1, :-1].ravel(), i[:-1, 1:].ravel()], np.r_[i[1:, 1:].ravel(), i[1:, :-1].ravel()])
    straight = (np.r_[i[:, :-2].ravel(), i[:-2].ravel()], np.r_[i[:, 2:].ravel(), i[2:].ravel()])
    return diagonal, straight


def rules(n, window, diagonal, straight):
    """Every constraint of the chip: pairs a, b with the smallest and largest allowed frequency difference."""
    out = []
    for (a, b), lo, hi in ((edges(n), *window), (second_neighbours(n)[0], diagonal, np.inf), (second_neighbours(n)[1], straight, np.inf)):
        out.append((a, b, np.full(len(a), lo), np.full(len(a), hi)))
    return [np.concatenate(x) for x in zip(*out)]


def violations(plan, sigma, rule, chips, rng):
    """Broken rules on each simulated chip."""
    a, b, lo, hi = rule
    f = plan + sigma * rng.standard_normal((chips, len(plan)))
    d = np.abs(f[:, a] - f[:, b])
    return ((d < lo) | (d > hi)).sum(1)


def expected_violations(plan, sigma, rule):
    """Exact mean number of broken rules. Also works on many plans at once (first axis)."""
    from scipy.special import erfc as verfc
    a, b, lo, hi = rule
    d, s = np.abs(plan[..., a] - plan[..., b]), 2 * sigma
    below = 0.5 * (verfc((d - lo) / s) - verfc((d + lo) / s))
    return (below + 0.5 * (verfc((hi - d) / s) + verfc((hi + d) / s))).sum(-1)


def tile(values, n):
    """Repeat a square tile of frequencies over the lattice."""
    k = int(round(len(values) ** 0.5))
    r, c = np.indices((n, n))
    return np.asarray(values)[((r % k) * k + c % k).ravel()]


def best_tile(k, sigma, rule, n, rng, starts=6, span=0.3):
    """Search a k x k tile of frequencies: coordinate descent on a 2 MHz grid from random starts."""
    grid = np.arange(-span / 2, span / 2 + 1e-9, 0.002)
    best, best_cost = None, np.inf
    for _ in range(starts):
        v = rng.choice(grid, k * k)
        cost = np.inf
        while True:
            for q in rng.permutation(k * k):
                trial = np.repeat(v[None], len(grid), 0)
                trial[:, q] = grid
                e = expected_violations(np.array([tile(t, n) for t in trial]), sigma, rule)
                v[q] = grid[int(np.argmin(e))]
            if e.min() > cost - 1e-6:
                break
            cost = float(e.min())
        if cost < best_cost:
            best, best_cost = v.copy(), cost
    return best, best_cost
