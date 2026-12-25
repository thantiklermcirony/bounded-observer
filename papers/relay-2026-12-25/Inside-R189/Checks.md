# Reproducing R189

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Replayer](verify.py) · [Interactive comparison](index.html)

Use Python 3.12 with assertions enabled from the extracted directory. The default run requires only the standard library. No network access is needed for the calculations.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

The portable mode checks the inventory, Markdown links and saved Lean reports. The default also recreates five transcripts. A different platform can round the final printed digits differently. Inspect any disagreement. Browser replay additionally requires Playwright for Python and a Chromium executable. The compiler and browser flags may be combined.

| Calculation | What the check covers |
|---|---|
| [budget.py](budget.py) · [results](budget.txt) | Exact rational inequalities for 64 settings, Gram row sums, the two-mode kernel, pressure bounds, packet and detector margins. A finite noncommuting example, 625 quadratic form evaluations and 128 examples attaining the three-line bound. |
| [reflection.py](reflection.py) · [results](reflection.txt) | Independent finite matrix boundary solves, direct and reduced, on 135 cases with zero, four or eight closed channels. Includes the larger-budget copy. Floating point, with flux checks. No infinite-dimensional scattering simulation. |
| [static.py](static.py) · [results](static.txt) | Common and split energy blocks, finite averaging windows, 6,885 finite distributions and a rotating two-level drive integrated in the original frame. |
| [constraint.py](constraint.py) · [results](constraint.txt) | Two-way transfer and reference inequalities, quadrature and circuit propagation in a separate reflection model. The continuum error is bounded analytically. |
| [local.py](local.py) · [results](local.txt) | Rational estimates for the angular comparison, radiation and finite clock cutoff. The angular zero follows from the tensor argument. There is no computation on an apparatus of the stated cutoff size. |
| [Interactive plot](index.html) | All 126 budget steps at five head momenta and four viewport widths. Compares the optimum to its rational form and the displayed limits to independent complex reflection coefficients. Checks rounding, presets, local links and horizontal overflow. |

## Formal scope

Use Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e in the [reference environment](https://github.com/thantiklermcirony/bounded-observer/tree/cc70d9a08efc732c5c6808c79241de1ceafe6259/papers/one-law-2026-12-17/formal) with absolute dependency paths in LEAN_PATH. The compiler check builds [LoadClock.lean](LoadClock.lean) with warnings as errors and compares [39 dependency reports](LoadClock-log.txt). The allowed reported dependencies are propext, Classical.choice and Quot.sound.

| Statements | Formalized step |
|---|---|
| positiveForm, graphLower, eliminate, current, detuned, shiftedRoot, boundedKinetic | Scalar identities for the positive extension, its current, the energy shift and the graph norm. |
| threeLines, positiveRay, weightedFloor, commonCap | Three energies and the weighted lower bound from expectation and spectral inequalities. |
| complementaryDet, belowBudget, row, recordBound, threshold, ringTarget, sharpRecord, shiftedChannel | Determinants, the second-row obstruction, the threshold and two exact states in reduced coordinates. |
| residualOverlap, gramRows, gramDual, finiteScan | Cross-residual estimate, finite symmetric Gram majorant, duality implication and numerical scan margin. |
| packetEstimate, dilation, stress | Final packet, pressure and sound-speed implications. The dilation operator argument is in the paper. |
| scaledRow, pairedCauchy, selector, selectorMargin | Homogeneous energy bound and the recombination estimate including unequal weights and joint residual. |
| incidentBand, detectorGain, fluxError, flippedUpper, flippedLower | Gain and final amplitude and probability margins given the boundary estimates. |
| budgetCurve, curveDual, curveBound, curveDeficit | Exact quadratic identity, coefficient signs, perturbed energy ceiling and deficit. |

The Lean file proves these implications. The Hilbert-space reductions, preparation, self-adjointness, flux, spectral and field arguments are in mathematical prose. The programs check examples and bounds. Neither formal checking nor numerical replay is a physical test.
