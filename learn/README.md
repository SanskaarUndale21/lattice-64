# Learn quantum computers and quantum chips, from zero

You need no physics and no programming. If you can multiply and take a square root, start at lesson 1.

![From the fridge to the junction](images/zoom.png)

## The road

**Part 1: the ideas**

| | Lesson | You will be able to |
|---|---|---|
| 1 | [The big picture](01-the-big-picture.md) | say what a quantum computer is and is not |
| 2 | [The maths you need](02-the-maths.md) | use the six tools the rest needs |
| 3 | [The qubit](03-the-qubit.md) | explain "0 and 1 at once" correctly |
| 4 | [Gates](04-gates.md) | work out a small program by hand |
| 5 | [Two qubits and entanglement](05-entanglement.md) | make a linked pair |
| 6 | [A real quantum program](06-algorithms.md) | follow Grover's search number by number |

**Part 2: one qubit made of metal**

| | Lesson | You will be able to |
|---|---|---|
| 7 | [Electricity from zero](07-electricity.md) | see a circuit as a swing |
| 8 | [The transmon](08-transmon.md) | choose sizes for a qubit |
| 9 | [Talking to a qubit](09-control-and-readout.md) | explain a gate and a readout |
| 10 | [Cold, noise and errors](10-cold-and-errors.md) | say why it needs a fridge and copies |

**Part 3: a whole chip**

| | Lesson | You will be able to |
|---|---|---|
| 11 | [Two qubits and a coupler](11-couplers.md) | switch a link on and off |
| 12 | [Frequencies and factory luck](12-factory-luck.md) | understand the question of this project |
| 13 | [Drawing and simulating](13-draw-and-simulate.md) | read a chip drawing |
| 14 | [Making the chip](14-making-the-chip.md) | describe every factory step |
| 15 | [A tour of this project](15-tour.md) | find it all in the code |

**Tools**

| | |
|---|---|
| 16 | [Exercises with answers](16-exercises.md) |
| 17 | [Every word, A to Z](17-a-to-z.md) |
| 18 | [Courses, papers and a 12-week plan](18-courses.md) |

## How to use it

- **One lesson a day.** Most take 10 to 20 minutes.
- **Do the questions** at the end before opening the answers.
- **Stuck?** Go back one lesson, or look the word up in [A to Z](17-a-to-z.md).
- **Short on time?** Read 1, 3, 8, 11 and 12.

## Run the examples

Six small programs, each about 30 lines. They only need numpy.

```bash
git clone https://github.com/SanskaarUndale21/lattice-64
cd lattice-64
pip install numpy
python learn/code/1_coin.py
```

| Program | Shows |
|---|---|
| `1_coin.py` | gates, and why a qubit is not a coin |
| `2_entangle.py` | a linked pair |
| `3_grover.py` | quantum search |
| `4_transmon.py` | from capacitor and junction to frequency |
| `5_pulse.py` | a microwave pulse turning a qubit |
| `6_chip_factory.py` | 2,000 imperfect chips |

## Pictures

The graphs are calculated by `make_images.py`; run it to draw them again. Some drawings explain an idea and are not to scale. Photos and renderings are from Wikimedia Commons and keep their own licences:

| File | Author | Licence |
|---|---|---|
| [`photo-fridge.jpg`](https://commons.wikimedia.org/wiki/File:Helium_dilution_cryostat.jpg) | Wiso | public domain |
| [`photo-24-qubit-chip.jpg`](https://commons.wikimedia.org/wiki/File:24_Transmon_Qubits_Patterned_by_Direct_Write_LASER_Lithography_002.jpg) | OJB Quantum | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| [`photo-levitation.jpg`](https://commons.wikimedia.org/wiki/File:Levitation_of_a_magnet_on_top_of_a_superconductor_2.jpg) | Julien Bobroff, Frederic Bouquet, Jeffrey Quilliam, LPS Orsay | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) |
| [`fridge-labelled.png`](https://commons.wikimedia.org/wiki/File:Dilution_Fridge_in_English.png) | OJB Quantum | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| [`render-packaged-chip.jpg`](https://commons.wikimedia.org/wiki/File:Wire_Bonded_Superconducting_Quantum_Chip_with_6_Transmons_001.png) | OJB Quantum | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |

They were made smaller; nothing else was changed.
