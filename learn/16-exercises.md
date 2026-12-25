# 16. Exercises

From easy to hard. Paper first, then the computer.

## Warm-up

1. A qubit has amplitudes `[0.28, 0.96]`. Is it valid? What is the chance of 1?
2. What does the circuit X, H do to a 0? Write both amplitudes.
3. A gate has 0.1% error. Roughly what is the chance that 500 gates in a row all work?
4. How many couplers does a 4 x 4 grid need?

## Design

5. With `learn/code/4_transmon.py`: find the critical current for 4.80 GHz.
6. Same file: halve `C` and find a current that gives 5.0 GHz again. What happened to the anharmonicity and to EJ/EC? Which one got worse?
7. With `learn/code/5_pulse.py`: with `strength = 0.020`, how far off tune must the pulse be so that the qubit never goes above 10%?

## Factory

8. In `learn/code/6_chip_factory.py`, make the chip 4 x 4 (change the 8s to 4s). How does the yield at 10 MHz change? Why?
9. Suppose the diagonal rule were 6 MHz and not 12. Change `data["diagonal"]` to 0.006. How much does the yield at 10 MHz improve?

## Bigger projects

10. Find a better 4 x 4 pattern for 10 MHz than the one in `results/yield.json`.
11. Bring in "one bad qubit is allowed". How does the yield change?
12. Draw one qubit in KLayout or Quantum Metal and export it as GDS.

<details><summary>Answers</summary>

1. 0.0784 + 0.9216 = 1, valid. Chance of 1: 92%.
2. X gives `[0, 1]`, then H gives `[0.707, -0.707]`, the minus state.
3. 0.999 multiplied 500 times = 0.61, so 61%.
4. 4 rows x 3 + 4 columns x 3 = 24.
5. About 27.3 nA.
6. About 16.3 nA. The anharmonicity roughly triples (good, faster gates are possible) but EJ/EC falls to about 17, so the qubit notices stray charge more.
7. The highest chance is strength² / (strength² + off²). For 10%: off = 3 x strength = 60 MHz.
8. It gets much better, 75% against 24% here, because there are far fewer rules (24 + 18 + 16 = 58 and not 306).
9. From 24% to about 28%.
10 to 12. No fixed answer. For 10, start from the existing pattern and change one number at a time.
</details>

Next: [17. A to Z](17-a-to-z.md)
