# The Cost of a Boundary

**20 December 2026 · Bounded Observer · Paper 18**

[Read the illustrated paper](The-Cost-of-a-Boundary.pdf) · [Proof report](Proof-audit.txt) · [File hashes](MANIFEST.sha256)

Imagine drawing a line around everything a pulse has reached. How much information must the line carry? The answer depends on what the observer can physically do at the line, and how long they have to do it.

At 15 ticks the best division of whole sites costs **60 bits**. A quantum operation on the boundary can lower this to **57 bits**. In the specified circuit model, saving even one bit requires a signal range of at least four lattice steps across the available layers. In another example the cheapest division changes abruptly, even while the state evolves smoothly. Turning a minimum into a clock requires a physical rule selecting the allowed divisions and changes.

## Read the calculations

| Question | Argument | Reproduction |
| --- | --- | --- |
| Where is the best division of whole sites? | [Square signal](Square.md) | [Exhaustive checks](square.py) · [values](square.json) |
| What if every purification is allowed? | [The exact unrestricted minimum](Room.md) | [Constructive decoder](locality.py) |
| How quickly can one reach it? | [Local gates and a finite speed](Locality.md) | [Circuit checks](locality.json) · [Lean](Locality.lean) |
| Is the minimum a smooth clock? | [A three-site counterexample](Clock.md) | [Channel checks](clock.py) · [values](clock.json) · [evolution](motion.py) · [trajectories](motion.json) · [Lean](Clock.lean) |
| Can the same energy distribution explain two observations? | [Two radii](Radii.md) | [Synthetic test](radii.py) · [values](radii.json) |
| Does a finite crossing count guarantee a finite response? | [Three different thresholds](Threshold.md) | [Series checks](threshold.py) · [values](threshold.json) |

This paper follows up the square pulse, boundary, clock and species questions raised by the parallel Join drafts. All definitions needed here are included. The square pulse and the entanglement state are separate ingredients. The two-radius test assumes a common disturbance and known instrument response. The examples are mathematical models and synthetic calculations. No laboratory confirmation, field equation, physical choice of clock or microscopic derivation of the square state is claimed.

## Check the work offline

With Python 3.12, NumPy and SciPy, run `python -B verify.py` from this directory. The [checker](verify.py) verifies the file inventory, compares two sources and 31 declarations against the recorded compiler output, and runs all six numerical checks. Use `--verbose` to see their output. The recorded environment used NumPy 2.3.5 and SciPy 1.17.0.

To compile independently, put Lean 4.37.0-rc2 on the path with Mathlib revision `6ab08a033f29692d52a38863426c26b85ddbd89e` and its compiled dependencies on `LEAN_PATH`. Run `python -B proofcheck.py`. The [compiler driver](proofcheck.py) checks the axiom dependencies. The formal results cover algebra, conditional implications and the cusp of a specified entropy curve. The information inequalities, optimization and physical interpretation depend on the written arguments. The [paper builder](report.py) also needs ReportLab and the Windows fonts listed there. Rebuilding the PDF is optional.
