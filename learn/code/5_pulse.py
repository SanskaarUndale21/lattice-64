"""Lesson 9: push a qubit with a microwave pulse and watch it turn. Solved in small time steps."""
import numpy as np

strength = 0.020                                # 20 MHz: one full turn takes 50 ns
off_tune = 0.0                                  # GHz between pulse and qubit. Try 0.02
dt = 0.01                                       # nanoseconds
push = np.pi * np.array([[off_tune, strength], [strength, -off_tune]])
w, v = np.linalg.eigh(push)
step = v @ np.diag(np.exp(-1j * w * dt)) @ v.T  # what dt of pulse does to the two amplitudes

state = np.array([1.0 + 0j, 0])
for k in range(6001):
    if k % 500 == 0:
        p = abs(state[1]) ** 2
        print(f"{k * dt:4.0f} ns  chance of 1: {100 * p:5.1f}%  " + "#" * int(round(40 * p)))
    state = step @ state
