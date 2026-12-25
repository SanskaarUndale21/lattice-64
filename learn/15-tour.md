# 15. A tour of this project

**In this lesson:** everything from lessons 1 to 14, found again in real files.

![The whole chip](../docs/images/chip.png)

## Follow one qubit through the code

| Step | Lesson | File | What comes out |
|---|---|---|---|
| Draw 64 crosses and 112 bars | 13 | `lattice/layout.py` | shapes, checked |
| Solve the field in the middle | 13 | `lattice/em.py`, `scripts/extract_cluster.py` | a table of 15 x 15 capacitances |
| Go to endlessly fine mesh | 13 | `lattice/cell.py` | qubit 79.6 fF, coupler 58.1 fF |
| Junction for the right note | 8 | `lattice/hamiltonian.py` | EJ about 14.6 GHz |
| Where is the coupler "off"? | 11 | `scripts/window.py` | 28 to 255 MHz for neighbours |
| Do far qubits feel each other? | 11 | `lattice/stray.py` | 12 MHz and 1.3 MHz rules |
| Roll the dice | 12 | `lattice/yields.py`, `scripts/yield_study.py` | the yield table |
| Write the factory file | 13 | `scripts/draw_chip.py` | `results/lattice64.gds` |

## Read your first real code

Open `lattice/yields.py` and find this:

```python
f = plan + sigma * rng.standard_normal((chips, len(plan)))
d = np.abs(f[:, a] - f[:, b])
return ((d < lo) | (d > hi)).sum(1)
```

In words:

1. The real frequencies are the plan plus a random miss, for many chips at once.
2. `d` is how far apart each pair is.
3. Count pairs that are too close (`< lo`) or too far apart (`> hi`).

You understand the heart of the study.

## What is finished and what is not

**Finished:** the qubit drawing, the field simulation, the rules, the yield study.

**Not finished:** the second chip with the wires, the two-junction loops of the couplers, factory errors in the couplers. And nothing has been built, so all numbers are predictions.

Next: [16. Exercises](16-exercises.md)
