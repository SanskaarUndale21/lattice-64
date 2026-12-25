# 8. The transmon: turning a circuit into a qubit

**In this lesson:** the one part that makes it quantum, and how to choose its size.

## Energy comes in steps

A ball on a ramp can be at any height. A ball on **stairs** cannot be between steps. Very small, very cold things live on stairs. Our electric swing does too: it can hold 0, 1, 2, 3 ... packets of energy and nothing in between.

Idea: call step 0 "**0**" and step 1 "**1**". Done?

## The problem: equal steps

To climb one step you send in a microwave of exactly the right frequency. In an LC circuit all steps are the same height. The same wave that lifts 0 to 1 also lifts 1 to 2, and 2 to 3. You cannot stop at 1.

![Equal steps against shrinking steps](images/ladder.png)

We need stairs where **every step has a different height.** Then a 5.00 GHz wave lifts 0 to 1 and does nothing to 1, because the next step needs 4.73 GHz.

## The fix: the Josephson junction

Replace the coil by two pieces of superconductor with a skin of insulator between them, about **1 nanometre** thick. That is just a few atoms.

Current should not pass an insulator. But the electron pairs are waves, and a wave can leak through a wall that is thin enough. This is **tunnelling**. A junction acts like a coil whose strength changes with the current. That bends the energy curve, and a bent curve gives uneven stairs.

**Cross + junction = transmon**, the most used superconducting qubit. The difference between the first two steps is called **anharmonicity**. For our chip it is about 266 MHz.

## Two numbers decide everything

| Name | Set by | Our chip |
|---|---|---|
| **EC**, charging energy | size of the metal cross | 0.236 GHz |
| **EJ**, junction energy | area and thickness of the junction | 14.6 GHz |

    frequency is about: root of (8 x EJ x EC) - EC
    root of (8 x 14.6 x 0.236) - 0.236 = 5.01 GHz

## Why is the cross so big?

The junction is tiny, yet the cross is 0.3 mm wide. Reason: stray charges are always nearby, and they shift a small qubit's frequency. When EJ is much larger than EC, the curves go flat and the qubit no longer notices:

![Levels against stray charge](images/charge-noise.png)

The price is that the steps become more equal again. A ratio above about 50 is a good compromise. Ours is 62. This is the idea of the [original transmon paper](https://arxiv.org/abs/cond-mat/0703002) from 2007.

## The number to remember

If EJ is wrong by **1%**, the frequency is off by about **26 MHz**. A skin that is off by a fraction of one atom layer does more than that. Keep this in mind for lesson 12.

## Try it

```bash
python learn/code/4_transmon.py
```

Open the file and change `critical_current` and `C`. Can you hit 4.80 GHz?

## Check yourself

1. Why is a plain LC circuit a bad qubit?
2. You make the junction bigger, so EJ grows. What happens to the frequency?
3. What goes wrong when the ratio EJ/EC is 1?

<details><summary>Answers</summary>

1. Its steps are equal, so a pulse climbs past 1.
2. It goes up.
3. Stray charge moves the levels all the time, so the qubit is always out of tune.
</details>

Next: [9. Talking to a qubit](09-control-and-readout.md)
