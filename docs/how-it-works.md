# How it works

This page follows the project from the first drawing to the final table. Words in **bold** are explained in [A to Z](../learn/17-a-to-z.md).

```mermaid
flowchart TD
  A["1. Draw the chip<br>layout.py"] --> B["2. Solve the electric field<br>em.py"]
  B --> C["3. Capacitances<br>cell.py"]
  C --> D["4. Two qubits and a coupler<br>hamiltonian.py"]
  C --> E["5. Qubits without a coupler<br>stray.py"]
  D --> F["6. Rules for the frequencies"]
  E --> F
  F --> G["7. Simulate 20,000 chips<br>yields.py"]
```

## 1. Draw the chip

`lattice/layout.py` makes 64 crosses, 0.4 mm apart, and 112 bars. The bars alternate between lying and standing so that two never meet in one corner.

![Labelled centre](../learn/images/layout-zoom.png)

`check()` stops the program if two islands come closer than 20 µm, or if an island does not have exactly one junction to ground.

**Placeholders:** junctions are drawn 10 µm wide so you can see them; real ones are about 0.2 µm. Couplers have one junction in the drawing, but need two in a loop to be tunable.

## 2. Solve the electric field

Simulating the whole chip would be too large. A piece from the centre is enough, because far parts hardly matter: two neighbouring qubits, the seven couplers that touch them, and the six qubits around. That is 15 metal islands. `gmsh` cuts the space into small pieces and `Palace` solves the field.

## 3. Capacitances

The result is a table of 15 x 15 capacitances. It is computed with four mesh sizes, and the finest three are extended to an endlessly fine mesh. The largest mismatch is 0.14 fF, against about 80 fF for one qubit.

## 4. Two qubits and a coupler

`lattice/hamiltonian.py` calculates the exact energy levels of two qubits and their coupler. For each pair of qubit frequencies, the program looks for the coupler setting where the unwanted push (**ZZ**) is zero.

![ZZ against coupler frequency](../learn/images/coupler.png)

If the qubits are too far apart in frequency, there is no such setting. If they are too close, they share their energy even when ZZ is zero.

## 5. Qubits without a coupler

Diagonal neighbours have no coupler, but still feel each other a little, through everything between them. `lattice/stray.py` puts all 15 parts in one quantum model and measures how strongly.

## 6. The rules

We allow each qubit to share at most **1%** of an excitation with another. This gives a smallest distance in frequency for each kind of pair, listed in [results](results.md).

## 7. Simulate many chips

For each factory error, `lattice/yields.py` first searches for good repeating patterns of 2 x 2, 3 x 3 and 4 x 4 frequencies. Then it makes 20,000 random chips and counts those that keep all 306 rules.

## How do we know the code is right?

| Check | Result |
|---|---|
| Random chips against an exact formula for the average number of broken rules | agree, tested on every change |
| Model with 15 parts against the exact one, for one pair | 14.05 against 14.07 MHz |
| Simple classical model for the stray links | failed this test, was wrong by several times, and was replaced |
| Factory file read back and its area compared | agrees within 0.01% |

These checks compare calculations with calculations. Only a real chip can test the predictions themselves.

## Files

| File | What it holds |
|---|---|
| `lattice/` | the models described above |
| `scripts/extract_cluster.py` | steps 2 and 3, needs Palace and gmsh |
| `scripts/window.py` | step 4 |
| `scripts/stray_coupling.py` | step 5 |
| `scripts/yield_study.py` | step 7 |
| `scripts/draw_chip.py` | checks the drawing, writes the GDS file and the picture |
| `results/` | every number, as files |

The results of step 3 are saved in `results/`, so everything from step 4 on runs without Palace.
