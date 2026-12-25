# Lattice 64

**Design of a 64-qubit superconducting quantum chip with 112 tunable couplers, and a study of how much fabrication error it survives.**

![chip](docs/images/chip.png)

> Work in progress. This is a design study in simulation. Nothing has been fabricated.

## The question

Every pair of neighbouring qubits is joined by a tunable coupler that must be able to switch their interaction off. Whether it can depends on the two qubit frequencies, and fabrication never hits those exactly. How much scatter can a 64-qubit chip take before some pair cannot be switched off?

## Results so far

The electric field of the lattice centre was solved in 3D: two qubits, the seven couplers touching them and the six qubits around. A quantum model of all fifteen elements then gives the rules a chip must keep:

| Qubits | Rule | Reason |
|---|---|---|
| Direct neighbours | 28 to 255 MHz apart | above this, the coupler cannot switch the interaction off |
| Diagonal neighbours | at least 12 MHz apart | stray coupling of 0.59 MHz |
| Two sites apart in a line | at least 1.3 MHz apart | stray coupling of 0.06 MHz |

The lower limits keep each qubit from sharing more than 1% of an excitation with another.

Share of simulated chips that keep every rule, 20,000 chips per entry, best frequencies found for each repeating pattern:

| Frequency scatter (standard deviation) | 2 x 2 pattern | 3 x 3 pattern | 4 x 4 pattern |
|---|---|---|---|
| 2 MHz | 0.0% | 100.0% | 100.0% |
| 5 MHz | 0.0% | 98.1% | 99.5% |
| 7.5 MHz | 0.0% | 36.3% | 72.5% |
| 10 MHz | 0.1% | 4.8% | 30.1% |
| 15 MHz | 1.0% | 0.1% | 2.1% |
| 20 MHz | 1.3% | 0.0% | 0.6% |
| 30 MHz | 0.0% | 0.0% | 0.0% |

![yield](docs/images/yield.png)

**Qubits without a coupler between them decide the yield.** With a simple alternating pattern, diagonal neighbours share a frequency and almost no chip keeps all the rules, however small the scatter.

### Correction

The first version of this page reported 99.7% good chips at 20 MHz scatter. That model used a chip with only two qubits and looked at direct neighbours alone. The table above replaces it.

### Limits

- The 1% limit is a choice. A looser one gives higher yield.
- The best patterns come from a random search and may not be the best possible.
- The couplers have no scatter yet, and all of them are assumed idle.
- Lower limits come from the piece of lattice around one pair, whose outer qubits have only one coupler each.

## Status

| Part | State |
|---|---|
| Physics of one pair, usable window | done |
| Yield model, tested against the exact formula | done |
| Qubit layer layout and GDS, checked for spacing and shorts | done, first version |
| Capacitances of a qubit surrounded by four couplers | done |
| Stray coupling of qubits up to two sites apart | done |
| Coupler scatter in the yield model | planned |
| Second chip with control lines, readout and ground connections | next |
| Paper-style write-up and a from-zero course | planned |

The ground metal of the qubit layer is cut into 50 separate pieces. They must be joined by the bumps of the second chip.

## Files

| File | What it holds |
|---|---|
| `lattice/hamiltonian.py` | Exact model of two qubits and a coupler, from [tunable-coupler-chip](https://github.com/SanskaarUndale21/tunable-coupler-chip) |
| `lattice/em.py`, `lattice/cell.py` | Field simulation of the lattice centre, reduced to one pair |
| `lattice/stray.py` | Quantum model of all fifteen elements |
| `lattice/yields.py` | Monte Carlo and exact failure probability |
| `lattice/layout.py` | The chip as polygons, with its checks |
| `scripts/` | `extract_cluster.py` (needs Palace), `window.py`, `stray_coupling.py`, `yield_study.py`, `draw_chip.py` |
| `results/lattice64.gds` | The layout |

```bash
pip install numpy scipy shapely gdstk matplotlib pytest
pytest -q tests
python scripts/window.py && python scripts/stray_coupling.py && python scripts/yield_study.py && python scripts/draw_chip.py
```

## License

MIT
