# 18. Courses and a 12-week plan

All links were checked in December 2026.

## Start here, in this order

| | What | Good for | Level | Cost |
|---|---|---|---|---|
| 1 | [3Blue1Brown: Grover's algorithm](https://www.3blue1brown.com/lessons/grover/) | Seeing the idea, 36 minutes | easy | free |
| 2 | [Quirk](https://algassert.com/quirk) | Playing with circuits in the browser | easy | free |
| 3 | [IBM: Basics of quantum information](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/single-systems/introduction), John Watrous | The proper maths, with videos | medium | free |
| 4 | [Quantum Country](https://quantum.country/qcvc) | Remembering it: it quizzes you | medium | free |
| 5 | [NPTEL: Quantum Computation and Quantum Information](https://onlinecourses.nptel.ac.in/noc26_ph02/preview) | An Indian university course; the outline includes superconducting qubits | medium | check the page |

## Then: hardware and chips

| | What | Good for | Level | Cost |
|---|---|---|---|---|
| 6 | [TU Delft on edX: The Hardware of a Quantum Computer](https://www.edx.org/learn/quantum-computing/delft-university-of-technology-the-hardware-of-a-quantum-computer) | All kinds of qubits, wiring, control | medium | free to watch when last listed, certificate costs |
| 7 | [Quantum Metal videos](https://qiskit-community.github.io/qiskit-metal/videoseducation.html) | Drawing your first qubit chip | medium | free |
| 8 | [Zlatko Minev's lectures](https://www.zlatko-minev.com/education) | Circuits as quantum objects | hard | free |
| 9 | [Google Quantum AI on Coursera: error correction](https://coursera.org/learn/quantum-error-correction) | Error correction with real tools | hard | check the page |

## Papers worth the effort

Read the introduction and the pictures first. Nobody understands a paper in one go.

| Paper | Read it after lesson |
|---|---|
| [A Quantum Engineer's Guide to Superconducting Qubits](https://arxiv.org/abs/1904.06560), the best single overview | 11 |
| [Chip design tutorial, from theory to simulation](https://arxiv.org/abs/2611.40118) | 13 |
| [A practical guide for building superconducting quantum devices](https://arxiv.org/abs/2106.06173) | 14 |
| [The original transmon paper](https://arxiv.org/abs/cond-mat/0703002) | 8 |
| [The tunable coupler](https://arxiv.org/abs/1803.09813) | 11 |
| [Laser tuning of qubits](https://arxiv.org/abs/2009.00781) | 12 |
| [Circuit quantum electrodynamics](https://arxiv.org/abs/2005.12667), long and hard, a reference | later |

## A 12-week plan, about 5 hours a week

| Week | Lessons here | Outside | Make something |
|---|---|---|---|
| 1 | 1, 2 | linear algebra videos | Redo the lesson 2 sums on paper |
| 2 | 3, 4 | IBM course, lesson 1 | Every gate in Quirk |
| 3 | 5 | IBM course, lesson 2 | A Bell pair in Quirk and in Python |
| 4 | 6 | Grover video | Grover for 4 boxes on paper |
| 5 | 7 | PhET circuit kit | A swinging LC circuit |
| 6 | 8 | Delft course, start | Exercises 5 and 6 |
| 7 | 9 | Delft course | Exercise 7 |
| 8 | 10 | Delft course, finish | A 5-copy vote in Python |
| 9 | 11 | Engineer's Guide, first half | Plot ZZ for other frequencies |
| 10 | 12 | Laser tuning paper | Exercises 8 to 10 |
| 11 | 13 | Quantum Metal videos | Draw one qubit, open it in KLayout |
| 12 | 14, 15 | Engineer's Guide, second half | Explain this chip to a friend |

After that you can read this repository's code from top to bottom, and the sister projects: [tunable-coupler-chip](https://github.com/SanskaarUndale21/tunable-coupler-chip) (two qubits, with a simulated gate) and [surface-code-lab](https://github.com/SanskaarUndale21/surface-code-lab) (error correction).

Back to the [start](README.md)
