# 1. The big picture

**In this lesson:** what a quantum computer is, what it looks like, and where our chip sits inside it.

## A computer is a box of switches

Your phone holds billions of tiny switches. Each one is off or on. We write that as **0** or **1** and call it a **bit**. Every photo, song and message is a long row of zeros and ones.

A **quantum computer** uses a different kind of switch, the **qubit** (say "cue-bit"). While nobody looks at it, a qubit can be in a mix of 0 and 1. That sounds like magic. It is not: it follows exact rules, and you will know them by lesson 5.

## What it looks like

![A dilution refrigerator, opened](images/photo-fridge.jpg)

*A real dilution refrigerator with its covers off. The coldest part is at the bottom, and that is where a chip goes. Photo: Wiso, public domain.*

Most of the machine is a fridge. The computer itself is a chip smaller than a fingernail, at the bottom.

![Real chips with superconducting qubits](images/photo-24-qubit-chip.jpg)

*A real sample with 24 superconducting qubits, sitting on its holder. The little crosses are the qubits. The wavy lines are for reading them. Photo: OJB Quantum, CC BY 4.0.*

## Zoom in, five times

![From the fridge to the junction](images/zoom.png)

1. **The fridge** makes the chip about 30,000 times colder than your room.
2. **The package** protects the chip and brings the wires in.
3. **The chip** is a piece of silicon with a thin metal pattern on top. In this project it carries 64 qubits.
4. **One qubit** is a small metal cross.
5. **The junction** is the tiny part that makes the cross quantum. It is two pieces of metal with an almost-nothing gap.

This course goes through all five.

## What it is good for

| Good at (one day, with big machines) | Not good at |
|---|---|
| Simulating molecules, for medicine and batteries | Browsing, games, video |
| Breaking some of today's secret codes | Storing lots of data |
| Some kinds of search and mathematics | Being faster at everything |

A quantum computer is not a faster laptop. It is a special tool for special problems, the way a microscope is not a better pair of glasses.

**Where we are today:** machines have a hundred or so good qubits, sometimes more, and they make mistakes. Useful jobs like breaking codes are estimated to need [close to a million](https://arxiv.org/abs/2505.15917). The hard part is making many good qubits, and that is what this project studies.

## Check yourself

1. What is the difference between a bit and a qubit?
2. Which part of the machine is the biggest, and why is it there?

<details><summary>Answers</summary>

1. A bit is always 0 or 1. A qubit can be in a mix of both until you look.
2. The fridge. Heat would disturb the qubits. Lesson 10 shows how much.
</details>

Next: [2. The maths you need](02-the-maths.md)
