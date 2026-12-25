# 13. Drawing and simulating a chip

**In this lesson:** how a designer goes from an idea to a file a factory can use.

## The loop

```mermaid
flowchart LR
  A[Pick the<br>frequencies] --> B[Draw the<br>shapes]
  B --> C[Simulate the<br>electric field]
  C --> D[Capacitances]
  D --> E[Quantum model:<br>frequencies, ZZ]
  E -->|not good yet| B
  E -->|good| F[File for<br>the factory]
```

## Step 1: draw

A chip drawing is only flat shapes in layers, like stencils.

![The centre of the chip, labelled](images/layout-zoom.png)

This is the real drawing of our chip, from the file `lattice/layout.py`. How to read it:

- The whole surface starts covered in metal. **Dark** is where metal is removed.
- What is left as islands: the **blue** crosses (qubits) and the **orange** bars (couplers).
- **Red** marks the junctions, which join each island to the ground metal around.
- Couplers alternate between lying and standing. Otherwise two would collide in the same corner.

The factory format is called **GDS**. Ours is `results/lattice64.gds`. Open it with the free program [KLayout](https://www.klayout.de/doc/manual/basic.html).

A program also checks the drawing: do any shapes touch that should not? Does each island have exactly one junction? Computers are better at this than tired eyes.

## Step 2: how much capacitance?

There is a formula for two flat plates. There is none for a cross between bars. So we let a computer solve the electric field.

![Field of two strips](images/field.png)

*A small example, seen from the side: one strip at 1 volt, everything else at 0. Lines join points with the same voltage.*

The space is cut into small pieces (a **mesh**). In each piece the maths is simple. Millions of simple pieces together give the real field. This is the **finite element method**. We use the free program [Palace](https://awslabs.github.io/palace/stable/).

## Step 3: do not trust one answer

Big pieces are fast but rough. So do it four times, finer each time, and see where it is heading:

![Mesh size against result](images/mesh.png)

The blue dots are simulations. They fall on a line, and the line tells us the answer for endlessly fine pieces.

## Step 4: from capacitance to qubits

Capacitance gives EC (lesson 8). The plan gives EJ. A quantum model puts all pieces together: the two qubits, the coupler, and everything around, 15 parts in all. Out come the frequencies, the coupler's "off" point and the rules of lesson 12.

## The tools, all free

| Job | Tool |
|---|---|
| Draw | Python with gdstk and shapely, or [Quantum Metal](https://qiskit-community.github.io/qiskit-metal/videoseducation.html) |
| Look at the drawing | KLayout |
| Mesh | gmsh |
| Solve the field | Palace |
| Quantum model | Python with numpy, or scqubits and QuTiP |

## Check yourself

1. What does a dark area in the drawing mean?
2. Two simulations with different mesh sizes give 91 and 84 fF. What do you do?

<details><summary>Answers</summary>

1. The metal is removed there and you see bare silicon.
2. Do not pick one. Go finer and see where the numbers are heading.
</details>

Next: [14. Making the chip](14-making-the-chip.md)
