"""Lessons 2 to 4: a qubit is two numbers, a gate is a small table, and looking gives a random answer."""
import numpy as np

rng = np.random.default_rng(0)
zero = np.array([1.0, 0.0])                     # amplitude of 0, amplitude of 1
X = np.array([[0, 1], [1, 0]])                  # flip
Z = np.array([[1, 0], [0, -1]])                 # turn the sign of 1
H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)    # half and half


def look(state, times=1000):
    """Measure many fresh copies of the same qubit."""
    ones = int((rng.random(times) < state[1] ** 2).sum())
    return f"0 came {times - ones} times, 1 came {ones} times"


print("start          ", look(zero))
print("after X        ", look(X @ zero))
print("after H        ", look(H @ zero))
print("after H, H     ", look(H @ H @ zero), "  <- a real coin tossed twice is still random, a qubit is not")
print("after H, Z, H  ", look(H @ Z @ H @ zero), "  <- the hidden minus sign changed the answer")
