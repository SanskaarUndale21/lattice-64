# 2. The maths you need

**In this lesson:** six small tools. If you can add, multiply and use a square root, you are ready. Come back here whenever a later lesson looks strange.

## 1. Very big and very small

| Name | Means | Example |
|---|---|---|
| kilo (k) | 1,000 | 1 kHz = 1,000 wiggles a second |
| mega (M) | 1,000,000 | 1 MHz |
| giga (G) | 1,000,000,000 | our qubits: 5 GHz |
| milli (m) | a thousandth | 1 mm |
| micro (µ) | a millionth | a hair is about 70 µm wide |
| nano (n) | a billionth | one gate takes about 25 ns |
| femto (f) | a millionth of a billionth | our qubit: 80 fF |

## 2. Frequency

Frequency means **how many times per second**. Push a swing once a second: 1 hertz (Hz). Our qubits swing 5 billion times a second: 5 GHz.

1 GHz = 1000 MHz. So 5.00 GHz and 5.03 GHz are 30 MHz apart. **You will need this one a lot.**

## 3. Chance

A fair coin gives heads half the time: 50%, also written 0.5. All chances together make 1. Two coins both heads: 0.5 x 0.5 = 0.25.

Now a big one. A chip has 112 couplers. Each works with a chance of 99%. Will the whole chip work?

    0.99 x 0.99 x 0.99 ... (112 times) = 0.32

Only 32%. **Many good parts can still make a bad chip.** Lesson 12 is all about this.

## 4. Squares and roots

3 squared is 3 x 3 = 9. The square root goes back: the root of 9 is 3. One root appears everywhere in quantum:

    1 / root of 2 = 0.707      and      0.707 x 0.707 = 0.5

And a minus sign disappears when squared: (-0.707) x (-0.707) = 0.5 as well. Remember this. It is half of the quantum trick.

## 5. Lists of numbers and tables

A **vector** is a list of numbers, like `[1, 0]`. A **matrix** is a small table that turns one list into another. Take each row of the table, multiply it with the list number by number, and add up:

    [0 1]   [1]     [0x1 + 1x0]     [0]
    [1 0] x [0]  =  [1x1 + 0x0]  =  [1]

This table swaps the two numbers. You just did your first quantum gate.

## 6. Spread

A factory aims for 5.000 GHz. Real qubits come out at 5.004, 4.997, 5.011. The typical miss is the **standard deviation** (or scatter). With a scatter of 5 MHz, about 2 of 3 qubits land within 5 MHz of the target and about 19 of 20 within 10 MHz.

## Check yourself

1. How many MHz are between 4.95 GHz and 5.10 GHz?
2. Each part works 99.9% of the time. A chip has 112 parts. Chance that all work?
3. Multiply the swap table with `[0.6, 0.8]`.

<details><summary>Answers</summary>

1. 150 MHz.
2. 0.999 multiplied 112 times = 0.89, so 89%.
3. `[0.8, 0.6]`. It swaps them.
</details>

Want more? 3Blue1Brown's [linear algebra videos](https://www.3blue1brown.com/topics/linear-algebra) show matrices as moving pictures.

Next: [3. The qubit](03-the-qubit.md)
