# 3. The qubit

**In this lesson:** what "0 and 1 at the same time" really means.

## Start with waves

Throw two stones into a pond. Where two hills meet, the water goes higher. Where a hill meets a valley, the water stays flat. This is **interference**.

![Waves adding and cancelling](images/waves.png)

Balls and coins never cancel. Waves do. Tiny things like electrons behave like waves, and a quantum computer is a machine for making wrong answers cancel and right answers add up.

## Two numbers

A qubit is described by two numbers called **amplitudes**, one for 0 and one for 1:

    [amplitude of 0, amplitude of 1]

The rule for what you see: **chance = amplitude squared.** The two chances must add up to 1.

| Qubit | Amplitudes | Chance of 0 | Chance of 1 |
|---|---|---|---|
| Surely 0 | [1, 0] | 100% | 0% |
| Surely 1 | [0, 1] | 0% | 100% |
| Half and half | [0.707, 0.707] | 50% | 50% |
| Lopsided | [0.6, 0.8] | 36% | 64% |

A mix like the last two is called **superposition**.

## The minus sign: why it is not just a coin

An amplitude can be negative. `[0.707, 0.707]` and `[0.707, -0.707]` give the same 50/50 if you look. But they are different. One more step, the H gate from lesson 4, tells them apart perfectly:

![Two states that look the same but are not](images/amplitudes.png)

A coin has no hidden sign. A qubit does. That sign is what lets answers cancel.

## A picture: the arrow on a ball

![A switch and a sphere](images/bit-qubit.png)

A bit is a switch with two positions. A qubit is an arrow from the middle of a ball (the **Bloch sphere**):

- Up is 0, down is 1.
- Sideways is half and half.
- **Which way** sideways is the hidden part, called **phase**. Front and back are the plus and minus from above.

(In full, amplitudes can be complex numbers. That is how an arrow can also point left and right. You do not need them for this course.)

## Looking changes it

When you **measure** a qubit you get 0 or 1, never "a bit of both". After that, the qubit is what you saw. The mix is gone. So we run the same program many times and count.

## Common mistakes

- *"A qubit stores endless information, because the arrow can point anywhere."* You only ever get one 0 or 1 out.
- *"It tries all answers at once and picks the best."* It does hold many amplitudes, but looking gives one random answer. You need interference to make the right one likely.

## Try it

```bash
python learn/code/1_coin.py
```

## Check yourself

1. Amplitudes `[0.8, 0.6]`. Chance of seeing 1?
2. Can `[0.9, 0.9]` be a qubit?
3. You measure half and half and see 1. You measure again. What do you see?

<details><summary>Answers</summary>

1. 0.6 x 0.6 = 0.36, so 36%.
2. No. 0.81 + 0.81 = 1.62, and it must be 1.
3. 1 again. The first look fixed it.
</details>

Next: [4. Gates](04-gates.md)
