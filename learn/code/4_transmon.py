"""Lesson 8: from the size of a capacitor and a junction to the frequency of a qubit."""
import numpy as np

e, h = 1.602176634e-19, 6.62607015e-34
C = 82.6e-15                                    # capacitance of one cross of this chip, farad
critical_current = 29.5e-9                      # what the junction can carry, ampere. Try other values

EC = e**2 / (2 * C) / h / 1e9                   # energy to add one electron, in GHz
EJ = critical_current / (4 * np.pi * e) / 1e9   # strength of the junction, in GHz

n = np.arange(-20, 21)                          # number of electron pairs that crossed the junction
energy = np.diag(4 * EC * n**2) - EJ / 2 * (np.eye(41, k=1) + np.eye(41, k=-1))
level = np.linalg.eigvalsh(energy)
first, second = level[1] - level[0], level[2] - level[1]
print(f"EC = {1000 * EC:.0f} MHz, EJ = {EJ:.1f} GHz, EJ / EC = {EJ / EC:.0f}")
print(f"step 0 to 1: {first:.3f} GHz   <- the note this qubit listens to")
print(f"step 1 to 2: {second:.3f} GHz   <- {1000 * (first - second):.0f} MHz lower, so the pulse does not climb further")
