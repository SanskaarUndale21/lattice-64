# Results and limits

New here? Read [how it works](how-it-works.md) or the [course](../learn/README.md) first.

## The chip

| | |
|---|---|
| Qubits | 64, in an 8 x 8 grid, 0.4 mm apart |
| Tunable couplers | 112 |
| Smallest gap between metal islands | 40 µm |
| Planned qubit frequencies | 4.85 to 5.15 GHz |
| Qubit capacitance | 79.6 fF |
| Coupler capacitance | 58.1 fF |
| **Anharmonicity** | about -267 MHz |
| Coupler frequency when switched off | about 7.0 GHz |

## The rules

| Qubits | Must be apart by | Link strength g |
|---|---|---|
| Direct neighbours | 28 to 255 MHz | 1.39 MHz with the coupler off |
| Diagonal neighbours | at least 12 MHz | 0.59 MHz |
| Two sites apart in a line | at least 1.3 MHz | 0.06 MHz |

The lower limits keep each qubit from sharing more than 1% of an excitation with another. Above 255 MHz, the coupler cannot switch the interaction off.

## Good chips

Share of 20,000 simulated chips that keep every rule. The best pattern found was used for each entry.

| Factory error (standard deviation) | 2 x 2 pattern | 3 x 3 pattern | 4 x 4 pattern |
|---|---|---|---|
| 2 MHz | 0.0% | 100.0% | 100.0% |
| 5 MHz | 0.0% | 98.1% | 99.5% |
| 7.5 MHz | 0.0% | 36.3% | 72.5% |
| 10 MHz | 0.1% | 4.8% | 30.1% |
| 15 MHz | 1.0% | 0.1% | 2.1% |
| 20 MHz | 1.3% | 0.0% | 0.6% |
| 30 MHz | 0.0% | 0.0% | 0.0% |

The 2 x 2 pattern gets slightly *better* with more error because its diagonal neighbours start with the same frequency, and scatter pushes some of them apart.

The random error of each entry is below 0.7 percentage points (95% interval in `results/yield.json`).

## What to be careful about

**Makes the real yield lower**

- The couplers are assumed perfect. They will have errors too.
- All couplers are assumed to be switched off. Gates put more demands on the frequencies.
- Broken junctions and other defects are not counted.

**Could make it higher**

- The 1% limit is a choice. A looser one gives more good chips.
- The patterns come from a random search. Better ones may exist.
- A chip with one bad pair may still be useful. Here it counts as bad.

**Unknown direction**

- The rules come from the centre of the chip and are used everywhere, also at the edge.
- The outer qubits in the simulated piece have only one coupler each, not up to four.
- The second chip will sit close above and change the capacitances.
