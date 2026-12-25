# 9. Talking to a qubit

**In this lesson:** how a gate is done in the real world, and how you read the answer.

## A gate is a short radio pulse

Remember pushing a swing: tiny pushes at the right moment build a big swing. Pushes at the wrong rhythm do nothing. A qubit is pushed with microwaves, the same kind of waves as Wi-Fi, at its own frequency.

![A pulse turning the arrow](images/rabi.gif)

The longer the pulse, the further the arrow turns. This is a **Rabi oscillation**, and it is one of the first things measured on every new qubit.

![Pulse length and tuning](images/rabi.png)

- **Left:** with this pulse strength, 25 ns turns 0 into 1. That is an **X gate**. Stop at 12.5 ns and you are half and half.
- **Right:** the pulse must be in tune. 40 MHz off, and almost nothing happens. That is useful: we can talk to one qubit and leave the others alone, **if their frequencies differ.**

A program is a timed list of such pulses.

## Reading: listen to a bell next door

If you touch the qubit directly you destroy it. Instead, a second circuit sits next to it: the **readout resonator**, a wavy line of metal that rings like a bell, for example at 7 GHz. When the qubit is 1, the bell's note shifts a little.

![Resonator shift and measured points](images/readout.png)

Send a weak tone to the bell and listen to what comes back:

- **Left:** the note is a bit higher or a bit lower, depending on the qubit.
- **Right:** each dot is one reading. Two clouds: one for 0, one for 1. Dots that land on the wrong side of the line are reading errors.

The signal is a few packets of microwave energy, so it is amplified several times on the way out of the fridge.

## The wires each part needs

| Wire | Job |
|---|---|
| Drive line | carries the gate pulses |
| Readout line | carries the bell tones, shared by several qubits |
| Flux line | tunes a coupler (lesson 11) |

64 qubits and 112 couplers need well over a hundred wires. There is no room for them between the qubits, so we need a second chip for wires. Lesson 14 shows it.

## Try it

```bash
python learn/code/5_pulse.py
```

Set `off_tune = 0.02`. The flip never reaches 100% any more.

## Check yourself

1. The X pulse takes 25 ns. You double its strength. How long should it be now?
2. Two neighbours have nearly the same frequency. Why is that bad for control?

<details><summary>Answers</summary>

1. 12.5 ns.
2. A pulse meant for one also turns the other.
</details>

Next: [10. Cold, noise and errors](10-cold-and-errors.md)
