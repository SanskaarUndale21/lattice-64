"""Lesson 5: two qubits need four numbers. H, then CNOT, makes a pair whose answers always agree."""
import numpy as np

rng = np.random.default_rng(0)
H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
CNOT = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]])   # flips the second qubit if the first is 1

state = np.array([1.0, 0, 0, 0])                # both qubits 0. Order: 00, 01, 10, 11
state = np.kron(H, np.eye(2)) @ state           # H on the first qubit only
print("after H   ", state.round(3))
state = CNOT @ state
print("after CNOT", state.round(3))
seen = rng.multinomial(1000, state**2)
for name, n in zip(("00", "01", "10", "11"), seen):
    print(name, "#" * (n // 20), n)
