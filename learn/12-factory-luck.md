# 12. Frequencies and factory luck

**In this lesson:** the question this whole project asks. **How precise must the factory be for a 64-qubit chip to work?**

## A choir with 64 singers

Each qubit has its own note. If two singers near each other sing almost the same note, they mix up. The computer simulation of our chip gives these rules:

| Which two qubits | Must be apart by | Why |
|---|---|---|
| Direct neighbours | 28 to 255 MHz | so the coupler can switch off |
| Diagonal neighbours | at least 12 MHz | they still feel each other a little |
| Two steps apart in a row | at least 1.3 MHz | they feel each other very weakly |

```
 A   B   A        A and B: direct neighbours
 B   C   B        A and C: diagonal
 A   B   A        A and A in a row: two steps apart
```

Altogether that is 112 + 98 + 96 = **306 rules on one chip.** Every one must hold.

## The factory never hits the note

From lesson 8: 1% error in the junction moves the qubit by 26 MHz. And the junction's skin is a few atoms thick!

![One plan, three chips](images/factory-luck.png)

*Each dot is a qubit, coloured by its frequency. Left: the plan. Middle and right: two simulated chips.*

## Try a million times, on a computer

We cannot build thousands of chips. But we can roll dice:

1. Take the plan.
2. Add a random miss to each of the 64 frequencies.
3. Check all 306 rules. One broken rule, bad chip.
4. Do it 20,000 times and count the good ones.

This is a **Monte Carlo simulation**, named after the casino. The share of good chips is the **yield**.

![Yield](../docs/images/yield.png)

## What came out

**1. The pattern matters enormously.** Two frequencies like a chess board: diagonal neighbours have the *same* note. It fails almost always, no matter how good the factory is. A repeating block of 4 x 4 different notes works.

**2. Precision matters enormously.** With the 4 x 4 pattern:

| Typical miss | Good chips |
|---|---|
| 5 MHz | 99.5% |
| 7.5 MHz | 72% |
| 10 MHz | 30% |
| 15 MHz | 2% |

**3. Can factories do it?** After making a chip, a laser can gently warm single junctions and correct them. One team reported a precision of [about 14.5 MHz](https://arxiv.org/abs/2009.00781), later work [4.7 MHz](https://arxiv.org/abs/2012.08475). So: hard, but not impossible.

## A story about being wrong

The first version of this study said 99.7% good chips at 20 MHz. It looked wonderful. It was wrong, because it only checked direct neighbours. When the middle of the chip was simulated with all neighbours, the true answer was under 2%.

The lesson is worth more than the number: **when a result looks too good, look for what you left out.** The old number is still mentioned in the project page, with the reason it was wrong.

## Try it

```bash
python learn/code/6_chip_factory.py
```

Invent your own 4 x 4 pattern of 16 numbers (in GHz around zero, between -0.15 and 0.15) and put it in place of `clever`. Can you beat it?

## Check yourself

1. Why does chess-board fail even with a perfect factory?
2. Why does a 64-qubit chip have a lower yield than a 4-qubit chip from the same factory?

<details><summary>Answers</summary>

1. Diagonal neighbours have the same frequency, but must be at least 12 MHz apart.
2. More rules, more chances for one to break. Same as the 0.99 multiplied 112 times in lesson 2.
</details>

Next: [13. Drawing and simulating a chip](13-draw-and-simulate.md)
