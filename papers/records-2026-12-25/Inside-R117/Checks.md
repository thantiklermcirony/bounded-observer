# Verification guide

[Main paper](README.md) · [Interactive page](index.html) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Use an extracted copy with assertions enabled. The first command needs only the Python standard library. The second repeats the calculations. The remaining commands also check the proofs and the last tests the interface.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --lean --browser "path to Chromium executable"
~~~

The reference run used Python 3.12, NumPy 2.3.5, SymPy 1.14.0, CVXPY 1.7.5 and Clarabel 0.11.1. The browser check also uses Playwright for Python. Use Lean 4.37.0-rc2 with the compiled mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and its dependencies on LEAN_PATH. The verifier treats Lean warnings as errors and compares outputs with saved transcripts. Solver rounding or toolchain changes may need manual review.

## Formal coverage

[Bridge.lean](Bridge.lean) contains [28 dependency reports](Bridge-log.txt).

* The first eleven statements give the polynomial chain, cancellation, width and sparse-power bounds for a single lattice.
* The next six cover a bin-pair equation, the binary residue tree and its level count, polynomial inequalities for the entropy comparison and the finite sum for a mean error bound.
* The next seven cover the scalar invariant, denominator and range, the normalized update, the polar identity and two exact loop readout calculations.
* The last four prove the first-shift and sumset counting steps for real energies and the weighted and ordered-mass inequalities for the joint return bound.

[Repair.lean](Repair/Repair.lean) has [two reports](Repair/Repair-log.txt) for dimension overlap and the two-moment implication. The verifier checks theorem names, the absence of proof placeholders and dependency lists limited to the usual core axioms. The terms are checked by Lean on replay.

The instrument models, energy-block reduction, Clifford classification, repeated-use extension, entropy series, variational optimum, cone argument and physical interpretation rely on written proofs. These thirty formal statements do not constitute a formalization of the whole paper.

## Numerical and exact examples

| Source and saved output | Scope |
|---|---|
| [Geometry](Geometry/check.py) · [output](Geometry/check.txt) | Full matrices, both orders, 402 triangles and 500 longer sequences. |
| [Relative](Relative/check.py) · [output](Relative/check.txt) | Two carriers, explicit unitary operations, 37,448 histories, unreported controls and multiple energy shells. |
| [Harmonics](Repair/check.py) · [output](Repair/check.txt) | 276 rational cases, the occupancy boundary and small-splitting asymptotics. |
| [Clock](Clock/check.py) · [output](Clock/check.txt) | Exact rational port-table inversion, coincident sums, independent gaps, special delays and both conditional waste distributions. |
| [Joint return](Clock/batch.py) · [output](Clock/batch.txt) | Integer convolutions, 99% prefix counts, placement optima. |
| [Dyadic choices](Menu/check.py) · [output](Menu/check.txt) | Irregular spectra, entropy, swaps, hidden signs and trial counts. |
| [Mean energy](Menu/energy.py) · [output](Menu/energy.txt) | Allocations and explicit energy-preserving rotations. |
| [Numerical optimization](Menu/optimize.py) · [output](Menu/optimize.txt) | Independent convex program on chosen supports. Fourteen comparisons at specified budgets. |
| [Mixed](Mixed/check.py) · [output](Mixed/check.txt) | Mixed carriers, decoder tests and correlated return. |
| [Reuse](Reuse/check.py) · [output](Reuse/check.txt) | Perfect extractions, indefinite fidelity, adjacent energies and covariance. |

All inputs are constructed. These checks are reproducibility evidence and supply no independent measurements of nature.
