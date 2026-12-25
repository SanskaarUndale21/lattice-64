# Lattice 64

**A design for a 64-qubit quantum computer chip, and a study of how precise a factory must be for it to work.**

[![ci](https://github.com/SanskaarUndale21/lattice-64/actions/workflows/ci.yml/badge.svg)](https://github.com/SanskaarUndale21/lattice-64/actions/workflows/ci.yml)

![The chip](docs/images/chip.png)

> **New to all this?** Start with the [course](learn/README.md). It begins at "what is a bit" and ends at this chip, with pictures, small programs and exercises. No physics or programming needed.

> This is a design study on a computer. Nothing has been built.

## In plain words

A quantum chip is like a choir. Each of the 64 **qubits** (blue crosses) has its own note, its frequency. Between neighbours sits a **coupler** (orange bar), a volume knob that links them for a calculation and separates them afterwards.

If two nearby qubits have almost the same note, they disturb each other and the knob cannot stop it. So the notes must be planned well. And the factory must hit them, which is hard: a 1% error in one tiny part shifts the note by 26 MHz.

**The question: how large may the factory's error be before a 64-qubit chip stops working?**

## The answer

![Yield](docs/images/yield.png)

| Typical factory error | 2 notes, chess pattern (2 x 2) | 16 notes, 4 x 4 pattern |
|---|---|---|
| 5 MHz | 0% good chips | **99.5%** |
| 7.5 MHz | 0% | 72% |
| 10 MHz | 0.1% | 30% |
| 15 MHz | 1% | 2% |

- **The pattern of notes decides.** With a simple pattern, diagonal neighbours clash and almost no chip works, however good the factory is.
- **About 5 MHz precision is needed.** One published laser-tuning method reached [14.5 MHz](https://arxiv.org/abs/2009.00781), a later one [4.7 MHz](https://arxiv.org/abs/2012.08475).

All numbers, methods and limits: [docs/results.md](docs/results.md).

## Where to go

| You want to | Go to |
|---|---|
| learn quantum computing and chip making from zero | [learn/](learn/README.md) |
| understand how this project works | [docs/how-it-works.md](docs/how-it-works.md) |
| see every result and its limits | [docs/results.md](docs/results.md) |
| open the chip drawing | [`results/lattice64.gds`](results/lattice64.gds), with the free program KLayout |

## Run it

```bash
git clone https://github.com/SanskaarUndale21/lattice-64
cd lattice-64
pip install numpy scipy shapely gdstk matplotlib pytest

python learn/code/6_chip_factory.py     # quick taste: 2,000 chips in a second or two
python scripts/yield_study.py           # the full study
python scripts/draw_chip.py             # draw and check the chip
pytest -q tests                         # all checks
```

## Status

| Part | State |
|---|---|
| Qubit chip drawing, checked for gaps and shorts | first version done |
| Field simulation and rules between qubits | done |
| Yield study | done |
| Course from zero | done |
| Couplers with two junctions in a loop, so they can be tuned | next (drawn with one junction as a placeholder) |
| Second chip with control wires, readout and ground connections | next |
| Factory errors in the couplers | planned |
| Paper-style write-up | planned |

## Correction

The first version of this page reported 99.7% good chips at 20 MHz. That was wrong: it only looked at direct neighbours. With all nearby qubits included it is under 2%. The table above replaces it.

## License

MIT for code and text. Photos in `learn/images` keep [their own licences](learn/README.md#pictures).
