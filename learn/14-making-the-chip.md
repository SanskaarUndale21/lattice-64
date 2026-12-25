# 14. Making the chip

**In this lesson:** from a slice of sand to a working chip.

> Our chip has not been made. This is how chips of this kind are usually made in research labs. Details differ from lab to lab.

## Where: the clean room

One speck of dust is bigger than a junction. So the air is filtered, people wear full suits, and the light is often yellow because the light-sensitive paint reacts to blue.

## The pattern, step by step

It works like screen printing on a T-shirt.

![Eight steps](images/fab.png)

1. **Clean silicon.** Silicon comes from sand, purified and grown into one perfect crystal, then sliced. Dirt between metal and silicon makes qubits forget faster, so cleaning matters a lot.
2. **Cover with metal.** Aluminium or niobium, as a very thin film.
3. **Resist.** A paint that changes where light hits it. A drop in the middle, spin fast, and it spreads evenly.
4. **Draw.** Light for large shapes. An electron beam for the tiny junctions.
5. **Develop.** The drawn part washes away.
6. **Etch.** Acid or a reactive gas removes metal where no paint protects it.
7. **Remove the paint.**
8. **Junctions,** in a second round with their own drawing.

## The junction trick

How do you make a sandwich with a filling 1 nanometre thick? With a shadow.

![Shadow evaporation](images/shadow.png)

1. A small **bridge** of resist hangs over the chip. Aluminium vapour comes in at an angle, and the bridge throws a shadow.
2. Let in a little oxygen. The aluminium grows a skin and stops by itself, at about a nanometre.
3. More aluminium from the **other side**. The shadow moves, and the two layers overlap a little. **That overlap is the junction.**

The chip never leaves the vacuum in between, so no dirt gets in. This is the Dolan bridge method. The junction's area and the amount of oxygen set EJ, and small changes in either are the "factory luck" of lesson 12.

## Two chips, face to face

Where do all the wires go? On a second chip:

![Two chips joined by bumps](images/flipchip.png)

Small bumps of soft metal (often indium) hold the two together and connect them. This is called **flip-chip**. For our chip it also solves another problem: our ground metal is cut into 50 pieces by the crosses and bars, and the bumps must join them again. **This second chip is the next thing to design in this project.**

## Into the box

![A chip in its package](images/render-packaged-chip.jpg)

*A computer drawing of a 6-qubit chip on its board. Fine wires connect the chip to the copper pads around it. Image: OJB Quantum, CC BY 4.0.*

## Does it work? The order of tests

1. **At room temperature:** measure each junction's resistance. It predicts EJ. For our qubits it should be about 9,600 ohm. This finds bad chips *before* a cooldown that takes days.
2. **Cool down.**
3. **Find the resonators:** sweep a tone, look for dips (lesson 9).
4. **Find the qubit:** sweep a second tone until the bell's note shifts. Now you know its frequency.
5. **Rabi:** find the length of an X pulse.
6. **T1 and T2:** how long does it remember?
7. **Find each coupler's off point.**
8. **Gates,** one pair at a time, then all together.

## Can you make one yourself?

Not at home. But some universities open their clean rooms to students, and some companies make small chips to order. Designing and simulating, which is most of a chip designer's work, needs only a laptop.

## Check yourself

1. Why must the aluminium come from two different angles?
2. Why measure resistance before cooling down?

<details><summary>Answers</summary>

1. So the shadow of the bridge moves and the two layers overlap only in one small place.
2. It is quick and predicts the frequency. A cooldown takes days.
</details>

Next: [15. A tour of this project](15-tour.md)
