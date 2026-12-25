import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from lattice.yields import bad_couplers, checkerboard, coupler_failure, edges, interval  # noqa: E402

W = (0.01, 0.2)


def test_lattice_has_112_couplers_and_four_neighbours_inside():
    a, b = edges(8)
    assert len(a) == 112
    assert sorted(np.bincount(np.r_[a, b])) == [2] * 4 + [3] * 24 + [4] * 36


def test_checkerboard_neighbours_always_differ_by_the_step():
    a, b = edges(8)
    p = checkerboard(8, 0.1)
    assert np.allclose(abs(p[a] - p[b]), 0.1)


def test_perfect_fabrication_gives_perfect_chips():
    assert bad_couplers(checkerboard(8, 0.1), 0, W, 10, np.random.default_rng(0), 8).sum() == 0
    assert (bad_couplers(checkerboard(8, 0.3), 0, W, 10, np.random.default_rng(0), 8) == 112).all()


def test_mean_failures_match_the_exact_formula():
    s, d = 0.05, 0.1
    got = bad_couplers(checkerboard(8, d), s, W, 20000, np.random.default_rng(1), 8).mean()
    assert abs(got - 112 * coupler_failure(d, s, W)) < 0.15


def test_interval_contains_the_estimate():
    lo, hi = interval(30, 100)
    assert lo < 0.3 < hi
