[All studies](../README.md) · [Original source](../../../papers/records-2026-12-25/Inside-R118/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# R118 verification guide

[Overview](README.md) · [Interactive examples](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R118/index.html) · [Verifier](../../../papers/records-2026-12-25/Inside-R118/verify.py) · [Checksums](../../../papers/records-2026-12-25/Inside-R118/SHA256SUMS.txt)

Use an extracted copy with Python assertions enabled. The portable command uses the standard library to check the manifest, local Markdown targets and saved Lean dependency reports. The other commands rerun the calculations. The last two also check the proofs, and the last exercises the offline interface.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --lean --browser "path to Chromium executable"
~~~

The reference environment uses Python 3.12, NumPy 2.3.5, CVXPY 1.7.5 and Clarabel 0.11.1. The browser checks require Playwright for Python and Chromium. Put the compiled mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and dependencies on LEAN_PATH with Lean 4.37.0-rc2. The verifier compares transcripts as well as exit status. Solver output, numerical rounding and different library versions may require investigation if a transcript changes. The rational certificates and finite Lean inequalities do not rely on a floating solver.

## Formal checks

| Source | What it proves |
|---|---|
| [Bridge.lean](../../../papers/records-2026-12-25/Inside-R118/Bridge.lean) · [12 dependencies](../../../papers/records-2026-12-25/Inside-R118/Bridge-log.txt) | Translation of the first nonzero moment, action of a monic polynomial on the energy sum, scalar floor and rotation inequalities, a dual-test inequality, a three-level identity, spatial and split-error algebra. |
| [Access.lean](../../../papers/records-2026-12-25/Inside-R118/Access/Access.lean) · [4 dependencies](../../../papers/records-2026-12-25/Inside-R118/Access/Access-log.txt) | Spatial overlap, exact-access threshold, incompatibility of two overlap bounds and error projection. |
| [Decision.lean](../../../papers/records-2026-12-25/Inside-R118/Rates/Decision.lean) · [3 dependencies](../../../papers/records-2026-12-25/Inside-R118/Rates/Decision-log.txt) | Arithmetic–geometric mean certificate for nine levels, a universal lower bound on the defined error over the real simplex, and existence of a feasible vector at the upper endpoint. |
| [Retention.lean](../../../papers/records-2026-12-25/Inside-R118/Rates/Retention.lean) · [5 dependencies](../../../papers/records-2026-12-25/Inside-R118/Rates/Retention-log.txt) | Joint deficit, nonnegativity, exact equality, strict moment obstruction and a quantitative lower bound. |

The verifier checks declarations against the reports and reruns Lean with warnings as errors when requested. Only the usual core dependencies are accepted. The 24 statements do not formalize the entire paper. The energy-sector model, optimizations over physical operations, continuum limits, transport, scattering, information arguments and interpretation remain written proofs.

## Reproduction

| Source and saved results | Test |
|---|---|
| [Decision](../../../papers/records-2026-12-25/Inside-R118/Rates/decision.py) · [output](../../../papers/records-2026-12-25/Inside-R118/Rates/decision.txt) | Integer certificates for 14 two-copy decision problems. The width-eight witness is fixed to match the Lean proof. |
| [Continuum limit](../../../papers/records-2026-12-25/Inside-R118/Rates/check.py) · [output](../../../papers/records-2026-12-25/Inside-R118/Rates/check.txt) | Rational bounds on the elliptic integral, independent density quadrature, phase examples and approach to the leading coefficients. |
| [Signal and clock return](../../../papers/records-2026-12-25/Inside-R118/Rates/joint.py) · [output](../../../papers/records-2026-12-25/Inside-R118/Rates/joint.txt) | 200 odd/even tests and 32 rationally certified joint optima. |
| [Moving reader](../../../papers/records-2026-12-25/Inside-R118/Gate/check.py) · [output](../../../papers/records-2026-12-25/Inside-R118/Gate/check.txt) | Full time evolution in 11 sectors at seven times. |
| [Rotations](../../../papers/records-2026-12-25/Inside-R118/Rates/rotate.py) · [output](../../../papers/records-2026-12-25/Inside-R118/Rates/rotate.txt) | 200 finite unitary tests, including 50 comparisons with sector eigenvalues, and joint return errors. |
| [Finite optimization](../../../papers/records-2026-12-25/Inside-R118/Rates/optimize.py) · [output](../../../papers/records-2026-12-25/Inside-R118/Rates/optimize.txt) | 27 semidefinite comparisons, including the exactly solved cases and constraint checks. |
| [Copies](../../../papers/records-2026-12-25/Inside-R118/Rates/copies.py) · [output](../../../papers/records-2026-12-25/Inside-R118/Rates/copies.txt) | 99 exact polynomial witnesses, 297 finite bounds and the fixed-clock limit. |
| [Access](../../../papers/records-2026-12-25/Inside-R118/Access/check.py) · [output](../../../papers/records-2026-12-25/Inside-R118/Access/check.txt) | 212 packet examples, singular values, discrete versus continuous shifts. |
| [Translation](../../../papers/records-2026-12-25/Inside-R118/Access/cross.py) · [output](../../../papers/records-2026-12-25/Inside-R118/Access/cross.txt) | Near and remote limits on a finite ring and 3,000 projection inequalities. |
| [Records](../../../papers/records-2026-12-25/Inside-R118/Access/records.py) · [output](../../../papers/records-2026-12-25/Inside-R118/Access/records.txt) | Energy graph components, timing labels, and a three-state failure invisible to pairwise checks. |
| [Information](../../../papers/records-2026-12-25/Inside-R118/Information/check.py) · [output](../../../papers/records-2026-12-25/Inside-R118/Information/check.txt) | Edge tests, small-disturbance examples and sector readout. |
| [Transport](../../../papers/records-2026-12-25/Inside-R118/Transport/check.py) · [output](../../../papers/records-2026-12-25/Inside-R118/Transport/check.txt) | Joint unitary checks, finite periodic windows, phase mismatch and binding. |
| [Collision](../../../papers/records-2026-12-25/Inside-R118/Collision/check.py) · [output](../../../papers/records-2026-12-25/Inside-R118/Collision/check.txt) | Momentum amplitudes, finite contact and a cyclic-grid approximation to continuous-time flight. |

The interface is checked at widths 320, 390, 768 and 1200. Tests exercise the clock and arrival controls and recalculate the 14 stored error pairs from the displayed energy populations. All data are theoretical or generated test inputs. No experiment is represented as having been performed.
