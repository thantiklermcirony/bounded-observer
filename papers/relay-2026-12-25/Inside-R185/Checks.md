# Reproducing R185

[Guide](README.md) · [File inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Offline experiment](index.html)

Use Python 3.12 with assertions enabled. The first two commands require only the standard library. Keep the extracted folder unchanged for the hash check.

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --browser "/absolute/path/to/chromium"
```

The portable mode compares checksums, local Markdown links and the saved Lean report. Default mode also reproduces all seven transcripts. Different platforms can round the last digit of numerical illustrations differently. The browser and compiler options may be combined.

## Formal scope

Use Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e in the [reference environment](https://github.com/thantiklermcirony/bounded-observer/tree/af74785e4d65fb474db332822057bc246c7a7e2e/papers/one-law-2026-12-17/formal) with absolute dependency directories in LEAN_PATH. The compiler option builds [ScaleClock.lean](ScaleClock.lean) with warnings treated as errors. It matches the [18 dependency reports](ScaleClock-log.txt) and permits only propext, Classical.choice and Quot.sound in those reports.

| Lean statements | Scope |
|---|---|
| triple, potentials | Unit-phase constraint from a scalar inequality and the reference construction for additive differences |
| localPhase, affineGap, curvature, strictGap | Local phase cancellation, affine obstruction, rationalized second difference and strict sign for positive roots |
| twoPowers, charges, scaledGap, between | Two-row determinant after division by one power, integer charges, exact gap numerator and interior sign |
| pulse | Scalar square completion on the activated eigenspace |
| bloch, separable, oppositeSign, finiteError | Product and arbitrary finite convex bounds, sufficient correlation and propagation of probability error |
| phaseWindow, traceSquared, support | Sensitivity implications, trace margin and exclusion of low charges from the density feature |

The 18 proofs check selected algebraic steps. The state-space, calculus, spectral, control, statistical and physical arguments in the papers require separate review. The scripts and browser tests run outside Lean.

## Calculation map

| Program | What to inspect | Output |
|---|---|---|
| [certificate.py](certificate.py) | Rational enclosures for the phase, the ensemble difference and the binomial design | [Bounds](certificate.txt) |
| [readout.py](readout.py) | Numerical four-qubit simulation with the same matter controls for each rule | [Signs](readout.txt) |
| [order.py](order.py) | Rational phase and transfer bounds, including the slow marker counterexample | [Limits](order.txt) |
| [ports.py](ports.py) | Rational error budget for all pulses given the analytical transfer estimate | [Margins](ports.txt) |
| [plateau.py](plateau.py) | Rational smooth-profile inequalities and a two-resolution midpoint illustration | [Cost](plateau.txt) |
| [clock.py](clock.py) | Numerical change of clock with an exact finite family for the resolution bound | [Clocks](clock.txt) |
| [tail.py](tail.py) | Rational enclosures for arrival and sample finite moment cancellations | [Arrivals](tail.txt) |

The browser check requires the Python Playwright package and a Chromium-family executable. It evaluates both displays at 320, 390, 768 and 1200 pixels. It compares the interactive Simpson integration with a separate midpoint calculation at 201 scales and 51 mixtures per width. Concurrence and probabilities are rounded on screen. The first display assumes ideal preparation and readout and the parameters of Return. The second uses the hidden pure preparations of Forget. Neither display simulates the smooth variant in Plateau.

## Review notes

* An initial estimate incorrectly applied the largest inverse-square coefficient down to the smallest control scale. The corrected bound in Ports separates the free and control intervals. The larger coefficient only enters at scales of at least one.
* A fair coin chooses the **joint** setting. Its choice must be independent of the preparation. There is no assumption that the local settings are independent of one another.
* The pressure at a crossing is a possible source record in Return. Plateau removes this difference at both ends by changing the free matter law. No second-order bound for that variant is claimed.
