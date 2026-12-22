[All studies](../../ORDER.md) · [Original source](../../collection/Locality/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproducing the clock and prediction results

[Project guide](../00-GUIDE.md) · [Chapter](README.md) · [Verifier](../../collection/Locality/verify.py) · [Checksums](../../collection/Locality/SHA256SUMS.txt)

Extract the whole archive, retaining sibling directories. Work from the Locality directory. Tested with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and python-flint 0.9.0. Keep assertions enabled. Lean uses version 4.37.0-rc2 with Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and its compiled dependencies on LEAN_PATH. For the papers use a Markdown viewer with mathematical notation.

    python -B verify.py
    python -B verify.py --lean
    python -B verify.py --lean --previous

The default checks the available manifest, local file links, Lean axiom logs and the nine saved calculations. The second form also recompiles both Lean files with warnings treated as errors. The last invokes [the previous chapter's checks](../Collective/Checks.md) in default mode as well. It does not recompile the other fifty chapters. Numerical transcript matching can depend on the platform, including the final printed digits and adaptive interval subdivision counts.

## What has been proved and checked

| Artifacts | Scope |
|---|---|
| [Ticks.lean](../../collection/Locality/Ticks.lean) · [log](../../collection/Locality/Ticks-log.txt) | 13 statements. Marked frequency constraints, a balanced lift, the finite relative entropy minimum given the normalized candidate, the necessary cut and finite jump tests. |
| [Reach.lean](../../collection/Locality/Reach.lean) · [log](../../collection/Locality/Reach-log.txt) | 9 statements. Centering, the two-region inequalities with bounded influence, the decision contrast and several score bounds under the stated premises. |
| [peak450.py](../../collection/Locality/peak450.py) · [certificate](../../collection/Locality/peak450.txt) | The global peak for 450 signs. Real ball arithmetic at 92-bit precision encloses the derivative, curvature, candidate value and monotone bounds over the remaining domain. See [the finite argument](Peak.md#2-the-finite-calculation-and-certification). |
| [peak.py](../../collection/Locality/peak.py) · [results](../../collection/Locality/peak.txt) | Independent count-pair sums, derivative checks, a finite grid, larger sizes and quadrature of the limiting function. This is numerical validation. The general peak proof is in [the paper](Peak.md). |
| [rates.py](../../collection/Locality/rates.py) · [results](../../collection/Locality/rates.txt) | 5,460 exact microscopic transitions at smaller sizes, the kinetic entropy budget, optimized ordinary order, exact and tolerant tick ceilings and size dependence. |
| [kinetics.py](../../collection/Locality/kinetics.py) · [results](../../collection/Locality/kinetics.txt) | Rational interval bounds for equilibrium cuts and noise failures. Small reserve-spin dynamics verified by enumeration. |
| [certify.py](../../collection/Locality/certify.py) · [enclosures](../../collection/Locality/certify.txt) | Integer and rational bounds on the two tick ceilings at both historical test settings, using the exponential enclosure in kinetics.py. Independent time propagation for the 97-position walk, including interpolation between samples. |
| [thermal.py](../../collection/Locality/thermal.py) · [results](../../collection/Locality/thermal.txt) | Exact interpolation degrees at selected rational odds, numerical transfer weights and a three-spin-per-side continuous-time alternating measurement test. |
| [cones.py](../../collection/Locality/cones.py) · [results](../../collection/Locality/cones.txt) | Quantitative lower bounds on a 450-position path with inaccessible input blocks and a retry construction. |
| [walker.py](../../collection/Locality/walker.py) · [results](../../collection/Locality/walker.txt) | Local register histories, reversal, comparison to [the earlier experiment](../../collection/Collective/register.py), sparse full evolution at 25 positions, a sine calculation at 97 and an illustrative horizon integral. |
| [leak.py](../../collection/Locality/leak.py) · [results](../../collection/Locality/leak.txt) | 240 synthetic linear programs, 41 exact disturbance examples and finite threshold scans. |

The 22 Lean statements use standard axioms only. The analytic limits, peak calculation, physical realizability assumptions and experimental interpretations are not Lean theorems. The interval programs require the usual trust in the implementation and the mathematical reduction to their checks. No original laboratory data were collected.

The [interactive page](../../collection/Locality/index.html) requires no network access. Its information calculation was compared against the independent finite formula at all 801 coupling positions. The order and rate functions were checked at 996 control combinations, including all 100 tick fractions at both 1.05 and 1.1025. The browser checks are separate from the archive verifier. At 1.05 and 10% the display should give 3.2268 bits of required ordinary order, 2.41014 predictive bits and a fair-baseline ceiling near 1.258 times ten to the power −29 for the approximate event law.

All members of the previous edition are included byte for byte. The new manifest covers every file except itself.
