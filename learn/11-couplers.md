# 11. Two qubits and a coupler

**In this lesson:** how qubits talk to each other, and how to make them stop.

## Two swings on one rope

Hang two swings from the same rope and push one. If both have the same rhythm, the second starts to move and the first stops. Then it comes back. If their rhythms differ, almost nothing passes over.

![Energy moving between two qubits](images/swap.png)

Qubits do this too. Their metal crosses are close, so they form a small capacitor, and energy leaks across. How strongly they are linked is called **g**.

- **Same frequency:** energy moves over completely.
- **Far apart in frequency:** it stays home.

## We want both

- During a two-qubit gate: strong link.
- The rest of the time: **no link at all.** Otherwise every qubit slowly spoils its neighbours.

## The coupler: a volume knob

Put a third circuit between the two, the **tunable coupler**. It is built like a qubit, but we never store data in it. Now there are two paths:

```
qubit A -------- direct path -------- qubit B
       \------- through coupler -----/
```

The two paths can have **opposite signs**. Tune the coupler until they are equally strong and they cancel. Waves again, as in lesson 3! This idea comes from [a 2018 paper](https://arxiv.org/abs/1803.09813).

![Leftover push against coupler frequency](images/coupler.png)

*Calculated for two qubits in the middle of our chip, at 4.95 and 5.05 GHz.*

**ZZ** is the unwanted push: how much qubit A's frequency moves when B is 1. At 7.00 GHz it passes through zero. Off. Lower the coupler towards the qubits and the push grows large. On. The gate that uses it is called **CZ**: it turns the sign if both qubits are 1. With a few H gates it becomes a CNOT.

## How do you tune a coupler?

Use **two junctions side by side in a loop** (a SQUID) in place of one. A little magnetic field through the loop, made by a current in a nearby wire (the flux line), makes the pair act like a weaker junction. Lower EJ, lower frequency.

> **Honest note.** The current drawing of our chip shows only one junction per coupler, as a placeholder. The loop and the flux lines still have to be drawn.

## When it does not work

The trick fails if the two qubit frequencies are **too close** or **too far apart**. For our chip, neighbours must be between 28 and 255 MHz apart. The next lesson shows how much trouble that makes.

## Check yourself

1. Why do we need a coupler at all? Why not put the qubits closer?
2. What does "ZZ = 0" mean in plain words?

<details><summary>Answers</summary>

1. Closer means always linked. We need a link that can be switched off.
2. Qubit A does not notice whether qubit B is 0 or 1.
</details>

Next: [12. Frequencies and factory luck](12-factory-luck.md)
