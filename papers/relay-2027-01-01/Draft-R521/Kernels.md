# Proof inventory and replay

**R521 · [Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Target names](comparator.json) · [Statements](Questions.in)**

| Module | Targets | Lean checks |
|---|---:|---|
| [Insert](Insert.lean) | 12 | Stabilization of the finite word span, extension of one-sided deletion after the first symbol and a two-sided linear alternative |
| [Brier](Brier.lean) | 9 | Weighted conditional least squares, the forecast penalty and equality on histories of positive mass |
| [Delay](Delay.lean) | 7 | Equality of the delayed and static signed recursions on every short mask, their eventual separation and the qubit fraction |
| [Shared](Shared.lean) | 6 | Weighting, Gram kernel, rank, and dimension of a common subspace from three Gram ranks |
| [Totals](Totals.lean) | 5 | Differences in run length, polynomial coefficient extraction and two-way moment equivalence for finite signed weights |

**Written mathematics.** The translation from physical experiments to probabilities, the finite error argument and its compact limit, graph interpretation, rank interpolation, rectangular test, optimality constructions, positivity of instruments, sector and tomography arguments, precision estimates and switching results require review. The dynamic recurrence is formalized separately from its physical realization. The 39 targets cover parts of the proofs. They do not certify the entire papers or select a physical theory.

## Replay

Use Python 3.11 with assertions and NumPy. The local run used NumPy 2.3.3. From the extracted directory run

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL --compare
~~~

The last command needs a prepared Lake project using Lean 4.37.0-rc2, built Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e, leanexport, con-leche and con-ron. These tools are external. [verify.py](verify.py) checks digests, local links, expected axioms, exact program output and optional recompilation with warnings as errors. [compare.py](compare.py) compares fresh exports against statement templates derived from the declarations. The templates contain placeholders only for exporting questions. No solution file imports them. Both comparison programs must accept all intended targets. For a control, con-leche must reject the changed fraction $1/161$ in place of $1/162$. This checks statement matching. It is not an independent choice of the questions.

| Check | Transcript |
|---|---|
| [Delayed signals and exact Pauli minors](delay.py) | [delay.txt](delay.txt) |
| [Shared labels and sharp examples](graph.py) | [graph.txt](graph.txt) |
| [Prediction error and finite mixtures](forecast.py) | [forecast.txt](forecast.txt) |
| [Quantum memory and tomography](memory.py) | [memory.txt](memory.txt) |
| [Slow switching and finite observation](slow.py) | [slow.txt](slow.txt) |

| [Unpaired histograms](shuffle.py) | [shuffle.txt](shuffle.txt) |
| [Loss of order](erase.py) | [erase.txt](erase.txt) |

All inputs are constructed. No instrument was measured. Synthetic replays, proof checkers and AI-assisted reviews address different kinds of error. None replaces an external mathematical review or empirical evidence.
