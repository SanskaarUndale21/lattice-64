# 5. Two qubits and entanglement

**In this lesson:** why many qubits are powerful, and what "linked" qubits are.

## The list doubles every time

Two qubits can come out as 00, 01, 10 or 11. So they need **four** amplitudes. Three need eight.

| Qubits | Amplitudes |
|---|---|
| 1 | 2 |
| 2 | 4 |
| 10 | 1,024 |
| 30 | about 1 billion |
| 64, like our chip | about 18 billion billion |

Writing down 64 qubits takes about 300 billion gigabytes. No computer has that. This is why quantum computers are hard to imitate.

## A gate for two

**CNOT:** if the first qubit is 1, flip the second. If not, do nothing.

    00 stays 00      01 stays 01      10 becomes 11      11 becomes 10

## Making a linked pair

```
first  0 ---[ H ]---(if 1)---
                      |
second 0 -----------[flip]---
```

1. Start: 00.
2. H on the first: half 00, half 10.
3. CNOT turns 10 into 11: **half 00, half 11.**

Now 01 and 10 can never come out:

![Separate and entangled qubits](images/entangle.png)

Look at one: random. Look at the other: always the same. The pair is **entangled**. There is no list of two numbers for the first qubit alone. Only the pair has a description.

## Is it like two gloves in two boxes?

Open one box, see a left glove, and you know the other. Entanglement looks like that but is stronger. The gloves were decided from the start. Experiments (Bell tests, Nobel Prize 2022) show that no plan of that kind, fixed in advance and local, explains the results for qubits.

And no, you cannot send messages faster than light with it. Each side only sees random answers. The pattern shows up when you compare them later.

## Try it

```bash
python learn/code/2_entangle.py
```

## Check yourself

1. How many amplitudes do 5 qubits need?
2. Start with 10 and apply CNOT twice. What do you get?

<details><summary>Answers</summary>

1. 2 x 2 x 2 x 2 x 2 = 32.
2. 10 again: it becomes 11, then the flip is undone.
</details>

Next: [6. A real quantum program](06-algorithms.md)
