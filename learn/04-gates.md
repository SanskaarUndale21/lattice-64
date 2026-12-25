# 4. Gates

**In this lesson:** how to change a qubit on purpose, and your first quantum program.

A **gate** turns the arrow. Nothing more. In numbers, it is a small table from lesson 2.

![Three gates on the sphere](images/gates.png)

| Gate | What it does | Table |
|---|---|---|
| **X** | Flips 0 and 1 | `[[0, 1], [1, 0]]` |
| **Z** | Turns the sign of 1 | `[[1, 0], [0, -1]]` |
| **H** | Makes half and half | `0.707 x [[1, 1], [1, -1]]` |

## Do it by hand once

Start with 0, which is `[1, 0]`, and apply H:

    0.707 x [1x1 + 1x0,  1x1 - 1x0] = [0.707, 0.707]      half and half

Apply H **again**:

    first number:  0.707 x (0.707 + 0.707) = 1
    second number: 0.707 x (0.707 - 0.707) = 0            it cancelled!

We are back at a sure 0. Toss a coin twice and it is still random. Do H twice and the randomness is **gone**, because the two ways to reach 1 cancelled like the waves in lesson 3.

Now put a Z in between: H, Z, H. The Z turns one sign, so now the 0 cancels and you surely get 1. One hidden sign changed the whole answer.

## Drawing a program

Time runs left to right. Each line is a qubit.

```
0 ---[ H ]---[ Z ]---[ H ]---( look )     always gives 1
```

This is a **quantum circuit**. No electric current flows along these lines. It is more like sheet music.

## Try it

Run `python learn/code/1_coin.py`. Then build circuits by dragging blocks in [Quirk](https://algassert.com/quirk), in your browser, nothing to install.

## Check yourself

1. What does X do to `[0.6, 0.8]`?
2. What do you get from X, then X again?
3. Apply Z to `[1, 0]`. What changes?

<details><summary>Answers</summary>

1. `[0.8, 0.6]`.
2. The state you started with.
3. Nothing. Z only touches the amplitude of 1, and that is 0.
</details>

Next: [5. Two qubits and entanglement](05-entanglement.md)
