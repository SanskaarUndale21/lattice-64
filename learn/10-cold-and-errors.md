# 10. Cold, noise and errors

**In this lesson:** why the fridge, how a qubit forgets, and how to fix errors.

## Why so cold

Two reasons:

1. Aluminium is only a superconductor below 1.2 K.
2. **Heat is noise.** Warm things send out microwaves by themselves. In your room there are about 1,200 stray packets at 5 GHz at any moment. One is enough to flip a qubit.

![Temperatures, and stray packets](images/cold.png)

At 0.01 K there should be practically none. (Real chips end up a little warmer than their fridge.)

**Kelvin** counts from absolute zero, the coldest anything can be. 0 K is -273 °C.

## The dilution refrigerator

![Parts of a dilution refrigerator](images/fridge-labelled.png)

*Each gold plate is colder than the one above. Image: OJB Quantum, CC BY 4.0.*

It is a stack of plates, each colder than the last: about 50 K, 4 K, 1 K, 0.1 K, 0.01 K. The last step mixes two kinds of helium, helium-3 and helium-4. When helium-3 crosses into the helium-4, it takes heat with it, like sweat drying on your skin.

The wires must be cooled at every plate too. Otherwise warm noise runs straight down to the chip.

## How a qubit forgets

| Name | What happens | On the ball |
|---|---|---|
| **T1** | energy leaks out, 1 falls to 0 | arrow sinks to the top (0) |
| **T2** | the phase gets blurred | nobody knows which way sideways it points |

![Decay, and voting](images/errors.png)

A good chip today has a T1 of around 100 microseconds or more. A gate takes 25 ns. So there is time for thousands of gates, but each has a small chance of going wrong. After about a thousand gates with 0.1% error each, the answer is mostly lost.

## Error correction: safety in numbers

Simple idea: store the same bit three times and vote. 0 becomes 000. One flips: 010. Vote: still 0.

With a 1% error per copy, the vote is wrong only 0.03% of the time. With 7 copies: 0.000034%. See the right picture above.

Two quantum problems and their solutions:

- **You cannot copy a qubit** (this is a proven rule) and **looking destroys it.** So you do not ask "what are you?" You ask "are you two *the same*?", using a helper qubit. This finds errors without revealing the data.
- **Signs can flip too, not only bits.** The **surface code** lays qubits out like a chess board. Half the helpers check for flips, the other half for signs. It needs only neighbours on a square grid. **That is why our chip is a square grid.**

There is a catch: helpers make mistakes as well. More qubits only help if each part is already good enough. For the surface code the limit is around 1% error per operation. In 2024 a team at Google [showed](https://arxiv.org/abs/2408.13687) that a bigger code really does make fewer errors.

Want to go deep? The sister project [surface-code-lab](https://github.com/SanskaarUndale21/surface-code-lab) teaches this from the start.

## Check yourself

1. T1 is 100 µs. You wait 100 µs. Chance that a 1 is still 1?
2. Three copies, each flips with a chance of 10%. Chance that the vote is wrong?

<details><summary>Answers</summary>

1. 37%.
2. Exactly two flip: 3 x 0.1 x 0.1 x 0.9 = 0.027. All three: 0.001. Together 2.8%.
</details>

Next: [11. Two qubits and a coupler](11-couplers.md)
