# Lattice 64

**Design of a 64-qubit superconducting quantum chip with 112 tunable couplers, and a study of how much fabrication error it survives.**

![chip](docs/images/chip.png)

> Work in progress. This is a design study in simulation. Nothing has been fabricated.

## The question

Every pair of neighbouring qubits is joined by a tunable coupler that must be able to switch their interaction off. Whether it can depends on the two qubit frequencies, and fabrication never hits those exactly. How much scatter can a 64-qubit chip take before some pair cannot be switched off?

## First results

An exact three-body model of one pair shows that switching off works when the two qubits differ by 7.5 to 245 MHz. Closer, they share their excitation. Further apart, no coupler setting cancels the interaction.

20,000 simulated chips per row, frequencies in a chess pattern with the best step for each scatter:

| Frequency scatter (standard deviation) | Chips with all 112 couplers usable | Unusable couplers, average |
|---|---|---|
| 15 MHz or less | 100% (above 99.98%) | 0.00 |
| 20 MHz | 99.7% | 0.00 |
| 30 MHz | 66% | 0.47 |
| 50 MHz | 0.6% | 5.7 |

**These yields are optimistic.** They use capacitances simulated for a chip with only two qubits, assume perfect couplers, and ignore qubits that are not direct neighbours.

## Status

| Part | State |
|---|---|
| Physics of one pair, usable window | done |
| Yield model, tested against the exact formula | done, first version |
| Qubit layer layout and GDS, checked for spacing and shorts | done, first version |
| Capacitances of a qubit surrounded by four couplers | next |
| Coupler scatter and next-nearest neighbours in the yield model | planned |
| Second chip with control lines, readout and ground connections | planned |
| Paper-style write-up and a from-zero course | planned |

The ground metal of the qubit layer is cut into 50 separate pieces. They must be joined by the bumps of the second chip.

## Files

| File | What it holds |
|---|---|
| `lattice/hamiltonian.py` | Exact model of two qubits and a coupler, from [tunable-coupler-chip](https://github.com/SanskaarUndale21/tunable-coupler-chip) |
| `lattice/yields.py` | Monte Carlo and exact failure probability |
| `lattice/layout.py` | The chip as polygons, with its checks |
| `scripts/` | `pair_map.py`, `window.py`, `yield_study.py`, `draw_chip.py`: run in this order |
| `results/lattice64.gds` | The layout |

```bash
pip install numpy scipy shapely gdstk matplotlib pytest
pytest -q tests
python scripts/window.py && python scripts/yield_study.py && python scripts/draw_chip.py
```

## License

MIT
