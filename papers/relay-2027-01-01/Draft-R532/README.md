# Who chooses the question?

**Daniel John Murray · Bounded Observer R532 · 1 January 2027 · Local research draft**

If several observers agree on every check they have made, how much can they actually know about the event? The answer changes dramatically when the device choosing the check is part of the event's preparation.

Start with [the exact sixteen-bit example](Hidden.md) and [a small experiment that can expose it](Trial.md). Under the stated perfect coordinate tests with a fresh uniform source, the worst average optimal chance of guessing all the input from the readers falls from one to **one in 511** when the retained verifier dimension rises from 17 to 18. A fourth device choosing the coordinate it can answer is different from one that must answer a question chosen independently.

## What each paper establishes

| Question | Result and reading order | Check |
|---|---|---|
| Can comparisons force compatible answers before assuming separate systems? | [Histories](Histories.md) proves a sharp depth and fixed schedule count for the specified reversible split controls. Rare histories defeat a direct high-score inference. | [histories.py](histories.py) |
| What can isolated readers recover when a checker selects which bit matters? | [Triangle](Triangle.md) bounds common-word failure and prediction of the reported sign linearly in the number of ports at fixed error rates. | [triangle.py](triangle.py) |
| What if the source actually supplies every fresh word? | [Hidden](Hidden.md) proves the exact worst average guessing probability for a dimension budget one above the minimum. | [hidden.py](hidden.py) · [Counting proof](Hidden.lean) |
| Can a second preparation expose selection? | [Swap](Swap.md) gives a sharp linear bound on literal disagreement at exact calibration. [Audit](Audit.md) handles noise and biased selection, and gives a counterexample in a restricted cone. | [swap.py](swap.py) · [audit.py](audit.py) · [Scalar proof](Audit.lean) |
| What if even the verifier must answer an independent question? | [Late](Late.md) forces a specific common local readout from a four-sign score. Offset trials probe its diversity. A prearranged strategy reproduces all outputs if joint independence is deleted. | [late.py](late.py) · [Scalar proof](Four.lean) |
| How can a retained reference tie the answer to the source? | [Trial](Trial.md) gives a private single-bit probe and a stronger parity experiment, including error bounds and two alternative prospective sample plans. | [trial.py](trial.py) · [Scalar proof](Timing.lean) |
| Can we test for advance knowledge of the question? | [Protected](Protected.md) trades full setting independence for a protected binary branch, two independent preparations and complete swap access. Jointly programmed copies break it. | [protect.py](protect.py) · [Scalar proof](Timing.lean) |

These are separate sets of assumptions. The history theorem starts from ordered reversible operations, positive history weights and a specified interference rule. The isolated-site theorems start from finite quantum systems with specified interfaces. The calibration, replica and independent-question assumptions have different experimental costs. None of these papers infers physical separation, causation or quantum mechanics from agreement alone.

## Evidence boundary

* The new main results are **written arguments**. References to related methods are in the papers. No priority claim, external peer review or laboratory observation is represented here.
* Thirty Lean statements cover selected combinatorics, scalar inequalities, probability conversions and numerical thresholds. The quantum reductions, dimension argument, control schedules, operational assumptions and statistical interpretation still require separate review. The replay receipt identifies exactly which statements were checked.
* Eight Python checks use constructed or simulated examples. The tests cannot prove general operator inequalities. No scientific data were fitted. All stated pass rates are predictions, controls or prospective thresholds.
* Review the mismatch between the two exact tests in Hidden and Late before comparing their resource counts. Seventeen and eighteen are Hilbert-space dimensions of the complete retained verifier. Neither is the number of qubits. The 128 reference states in Trial count a different resource.

## Commands

From a trusted copy of this directory, run

~~~text
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL --compare
~~~

Recorded numerical environment used Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Results rounded near a numerical boundary may vary with platform. The full command uses the built [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/main/formal) with Lean 4.37.0-rc2, Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and both comparison executables. The source modules import Mathlib. They do not assume a founding physical law.

The checker verifies digests, rebuilds source files with warnings as errors, compares reports and checks solutions against [the exported questions](Questions.in) via con-leche and con-ron. Only the separate question export fills empty proof positions. The negative control changes the conclusion of Hidden.sixteen. The comparator must reject the mismatched statement.

[Verification script](verify.py) · [Manifest](SHA256SUMS.txt)
