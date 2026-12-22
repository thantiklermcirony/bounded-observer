[All studies](../../ORDER.md) · [Original source](../../collection/Initial-Data/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce chapter 18

[Guide](README.md) · [Verifier](../../collection/Initial-Data/verify.py) · [Manifest](../../collection/Initial-Data/SHA256SUMS.txt) · [Prior checks](../Inside-Experiment/Checks.md)

Extract all eighteen folders together. In Initial-Data use Python 3.12 with assertions enabled. The test environment used 3.12.14.

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py

For a fresh compilation put Lean 4.37.0-rc2 and compiled Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e on the search path.

    python -B verify.py --lean

To include the earlier replays as well, allow several gigabytes and use

    python -B verify.py --lean --previous

The packaging check compares all 609 entries of the previous edition to SHA-256 ca35724141a14ea7e341e992c3d974966658162f0aaf19cea3de4731bdf15c6f. This verifier checks every listed hash, this chapter's link targets, the new axiom report, five calculation logs and the plotted data. Last digits of numerical results may vary with platform. This adds 18 selected Lean statements and five calculation replays to 440 and 126 in the previous edition. Default verification leaves older chapters byte-checked. Only the optional recursive mode reruns them.

## What is formal

[Constraint.lean](../../collection/Initial-Data/Constraint.lean) · [Axiom report](../../collection/Initial-Data/Constraint-log.txt)

The formal code proves the finite-dimensional rank implication, the span and four-covector steps, cancellation of paired rates, polynomial identities for stream rotation and pressure changes, trace inversion, cone weights, a mixed-record error bound, propagation of the echo constraint, rate and third-derivative differences, and threshold decisions from the supplied intervals. The development treats warnings as errors.

The geometry, matter realizations, existence arguments, covariance and analytic continuation are written proofs. Rank elimination and interval enclosures are separate reproducible computations. The formal checks do not establish the whole theorem by themselves.

## Calculation coverage

| Source and log | Scope |
|---|---|
| [eight.py](../../collection/Initial-Data/eight.py) · [log](../../collection/Initial-Data/eight.txt) | Exact rank certificate via integer elimination modulo 1009, seven-normal spans and four-covector independence. |
| [precision.py](../../collection/Initial-Data/precision.py) · [log](../../collection/Initial-Data/precision.txt) | Floating-point estimates of the loss of precision when the normal directions cluster. |
| [matter.py](../../collection/Initial-Data/matter.py) · [log](../../collection/Initial-Data/matter.txt) | Exact rational Gram identities, rates, wave and stream variations for 32 preparations each and all 1,330 ordered integer pressure triples with magnitude below 10 at density 10. |
| [mixed.py](../../collection/Initial-Data/mixed.py) · [log](../../collection/Initial-Data/mixed.txt) | Two exact boosted examples including all spatial and mixed curvature entries, positive source inequalities, vacuum expansion and polynomial checks. |
| [echo.py](../../collection/Initial-Data/echo.py) · [log](../../collection/Initial-Data/echo.txt) | Two integrations with constraint monitoring. Rational series through degree 40 with an analytic tail bound at the short path. |

The [graph](../../collection/Initial-Data/index.html) has two modes and 80 nonzero distances. Its controls were exercised for all 160 states and both bounded values, and its layout inspected at desktop and narrow widths. The verifier compares its numeric data against fresh integration at zero and all 80 positive distances. No measured data were used.
