# Reproducing the clock and prediction results

[Project guide](../00-GUIDE.md) · [Chapter](README.md) · [Verifier](verify.py) · [Checksums](SHA256SUMS.txt)

Extract the whole archive, retaining sibling directories. Work from the Locality directory. Tested with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and python-flint 0.9.0. Keep assertions enabled. Lean uses version 4.37.0-rc2 with Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and its compiled dependencies on LEAN_PATH. For the papers use a Markdown viewer with mathematical notation.

    python -B verify.py
    python -B verify.py --lean
    python -B verify.py --lean --previous

The default checks the available manifest, local file links, Lean axiom logs and the nine saved calculations. The second form also recompiles both Lean files with warnings treated as errors. The last invokes [the previous chapter's checks](../Collective/Checks.md) in default mode as well. It does not recompile the other fifty chapters. Numerical transcript matching can depend on the platform, including the final printed digits and adaptive interval subdivision counts.

## What has been proved and checked

| Artifacts | Scope |
|---|---|
| [Ticks.lean](Ticks.lean) · [log](Ticks-log.txt) | 13 statements. Marked frequency constraints, a balanced lift, the finite relative entropy minimum given the normalized candidate, the necessary cut and finite jump tests. |
| [Reach.lean](Reach.lean) · [log](Reach-log.txt) | 9 statements. Centering, the two-region inequalities with bounded influence, the decision contrast and several score bounds under the stated premises. |
| [peak450.py](peak450.py) · [certificate](peak450.txt) | The global peak for 450 signs. Real ball arithmetic at 92-bit precision encloses the derivative, curvature, candidate value and monotone bounds over the remaining domain. See [the finite argument](Peak.md#2-the-finite-calculation-and-certification). |
| [peak.py](peak.py) · [results](peak.txt) | Independent count-pair sums, derivative checks, a finite grid, larger sizes and quadrature of the limiting function. This is numerical validation. The general peak proof is in [the paper](Peak.md). |
| [rates.py](rates.py) · [results](rates.txt) | 5,460 exact microscopic transitions at smaller sizes, the kinetic entropy budget, optimized ordinary order, exact and tolerant tick ceilings and size dependence. |
| [kinetics.py](kinetics.py) · [results](kinetics.txt) | Rational interval bounds for equilibrium cuts and noise failures. Small reserve-spin dynamics verified by enumeration. |
| [certify.py](certify.py) · [enclosures](certify.txt) | Integer and rational bounds on the two tick ceilings at both historical test settings, using the exponential enclosure in kinetics.py. Independent time propagation for the 97-position walk, including interpolation between samples. |
| [thermal.py](thermal.py) · [results](thermal.txt) | Exact interpolation degrees at selected rational odds, numerical transfer weights and a three-spin-per-side continuous-time alternating measurement test. |
| [cones.py](cones.py) · [results](cones.txt) | Quantitative lower bounds on a 450-position path with inaccessible input blocks and a retry construction. |
| [walker.py](walker.py) · [results](walker.txt) | Local register histories, reversal, comparison to [the earlier experiment](../Collective/register.py), sparse full evolution at 25 positions, a sine calculation at 97 and an illustrative horizon integral. |
| [leak.py](leak.py) · [results](leak.txt) | 240 synthetic linear programs, 41 exact disturbance examples and finite threshold scans. |

The 22 Lean statements use standard axioms only. The analytic limits, peak calculation, physical realizability assumptions and experimental interpretations are not Lean theorems. The interval programs require the usual trust in the implementation and the mathematical reduction to their checks. No original laboratory data were collected.

The [interactive page](index.html) requires no network access. Its information calculation was compared against the independent finite formula at all 801 coupling positions. The order and rate functions were checked at 996 control combinations, including all 100 tick fractions at both 1.05 and 1.1025. The browser checks are separate from the archive verifier. At 1.05 and 10% the display should give 3.2268 bits of required ordinary order, 2.41014 predictive bits and a fair-baseline ceiling near 1.258 times ten to the power −29 for the approximate event law.

All members of the previous edition are included byte for byte. The new manifest covers every file except itself.
