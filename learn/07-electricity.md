# 7. Electricity from zero

**In this lesson:** the three electric words you need, a circuit that behaves like a swing, and metals with no resistance.

## Water in pipes

| Electricity | Water | Unit |
|---|---|---|
| **Charge** | the water itself | coulomb |
| **Voltage** | pressure | volt |
| **Current** | flow | ampere |
| **Resistance** | a narrow pipe: rubs and makes heat | ohm |

## Two parts

**Capacitor (C).** Two pieces of metal that do not touch. It stores charge, like a tank stores water. Bigger plates, closer together: more storage. Unit: farad. *Any two pieces of metal near each other form a capacitor. On our chip, the cross and the metal around it are one.*

**Inductor (L).** Often a coil. It gives current momentum, like a heavy water wheel: hard to start, hard to stop. Unit: henry.

## Connect them: an electric swing

![An LC circuit next to a swing](images/lc.gif)

1. The capacitor is full, nothing moves. *The swing is at the top.*
2. Charge rushes through the coil. *The swing races through the middle.*
3. The current cannot stop at once, so it fills the capacitor the other way. *Up the other side.*
4. And back.

Heavier and longer swings are slower. Same here: more C or more L, lower frequency.

    frequency = 1 / (6.28 x root of (L x C))

**Example.** Our chip: L = 11.2 nH and C = 82.6 fF. The formula gives 5.2 GHz. The real qubit has 5.0 GHz, and lesson 8 shows where the small difference comes from.

## Superconductors

In a normal metal, electrons bump into things. The metal heats up and the swing dies quickly. Cool aluminium below **1.2 kelvin** (-272 °C) and something wonderful happens: the electrons form pairs (**Cooper pairs**) and all pairs move together as one big wave. **Resistance becomes exactly zero.**

![A magnet floating above a superconductor](images/photo-levitation.jpg)

*A magnet floats above a superconductor, which pushes magnetic fields out. This one works at the temperature of liquid nitrogen; aluminium needs far more cold. Photo: J. Bobroff, F. Bouquet, J. Quilliam, LPS Orsay, CC BY-SA 3.0.*

For us it means the electric swing can swing hundreds of thousands of times before it fades. That is long enough to compute with.

## Try it

Build an LC circuit in your browser with the [PhET circuit kit](https://phet.colorado.edu/en/simulations/circuit-construction-kit-ac): charge a capacitor, then connect it to a coil.

## Check yourself

1. You make the metal cross bigger. Does the frequency go up or down?
2. Why can we not use ordinary copper wire for the swing?

<details><summary>Answers</summary>

1. Down. Bigger cross, more C.
2. Its resistance turns the energy into heat, so the swing stops far too early.
</details>

Next: [8. The transmon](08-transmon.md)
