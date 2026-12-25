# 6. A real quantum program

**In this lesson:** a complete search algorithm, step by step, with every number shown.

## The game

Eight closed boxes. One holds a prize. Opening them one at a time takes about 4 tries on average.

**Grover's algorithm** does it in 2 rounds, with a 95% chance of being right.

![Grover's algorithm on 8 boxes](images/grover.png)

Three qubits have 8 outcomes: one per box.

1. **Start equal.** H on every qubit. Every box gets amplitude 0.354, a chance of 12.5%.
2. **Mark.** Turn the sign of the right box. The chances do not change yet. The mark is hidden.
3. **Flip around the average.** The seven others are near the average and shrink. The marked one is far below, so it jumps far above.
4. **Repeat** steps 2 and 3. Then look.

After one round: 78%. After two: 95%.

### Check step 3 yourself

The average is (7 x 0.354 - 0.354) / 8 = 0.265. Flipping means *twice the average minus the old value*:

- marked box: 2 x 0.265 - (-0.354) = **0.884**, chance 78%
- the others: 2 x 0.265 - 0.354 = **0.177**, chance 3% each

## Is that cheating? Who marks the box?

Good question. The mark step is a circuit that can **check** an answer without knowing it beforehand. Think of a Sudoku: checking a finished one is easy, finding it is hard. Grover turns a fast checker into a faster finder.

## How much faster?

It needs about 0.8 x the square root of the number of boxes:

| Boxes | One by one (average) | Grover |
|---|---|---|
| 8 | 4 | 2 |
| 64 | 32 | 6 |
| 1,000,000 | 500,000 | 785 |

Do too many rounds and it gets **worse** again: the arrow turns past the target.

## Other famous ones

| Name | Job | Gain |
|---|---|---|
| Shor | Split a big number into its factors (breaks some secret codes) | gigantic |
| Quantum simulation | Work out how molecules behave | gigantic for some |
| Grover | Search | square root |

## Try it

```bash
python learn/code/3_grover.py 64
python learn/code/3_grover.py 1000
```

Then watch 3Blue1Brown's [lesson on Grover](https://www.3blue1brown.com/lessons/grover/) (36 minutes), which shows the same thing as a turning arrow.

## Check yourself

1. Four boxes. All amplitudes start at 0.5. Do one round by hand. What is the chance of the right box?

<details><summary>Answer</summary>

Average after marking: (3 x 0.5 - 0.5) / 4 = 0.25. Right box: 2 x 0.25 + 0.5 = 1. So **100%** after one round. The others: 2 x 0.25 - 0.5 = 0.
</details>

**You now know the ideas. Next we build the thing.**

Next: [7. Electricity from zero](07-electricity.md)
