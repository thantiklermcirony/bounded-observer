# Reproducing R187

[Guide](README.md) · [File inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Offline experiment](index.html)

Use Python 3.12 with assertions enabled. The first two commands require only the standard library. Keep the extracted folder unchanged for the hash check.

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --browser "/absolute/path/to/chromium"
```

The portable mode compares checksums, local Markdown links and the saved Lean report. Default mode also reproduces all six transcripts. Different platforms can round the last digit of numerical illustrations differently. The browser and compiler options may be combined.

## Formal scope

Use Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e in the [reference environment](https://github.com/thantiklermcirony/bounded-observer/tree/af74785e4d65fb474db332822057bc246c7a7e2e/papers/one-law-2026-12-17/formal) with absolute dependency directories in LEAN_PATH. The compiler option builds [CausalClock.lean](CausalClock.lean) with warnings treated as errors. It matches the [23 dependency reports](CausalClock-log.txt) and permits only propext, Classical.choice and Quot.sound in those reports.

| Lean statements | What they establish |
|---|---|
| vanish, packetBound, roundTrip | Dimension in each direction from the two cross-term identities, distinct phase ratios and nonzero conditional packets. Works over an arbitrary field. |
| pairPhase, cubicResponse, phaseModulus, linearField | Cancellation of pair terms, the cubic finite difference and real sign of the four-coherence product |
| varianceStep, driftBound, extreme, robustDecision | Bounds on the mixture of linear responses given centered covariance inequalities and the decision margin |
| forcedInfluence, forcedFloors, hiddenChoice | Scalar part of the two-source influence criterion, numerical lower bounds and a missing row dependence |
| causalGap, testSigns, gramCost, pulseSafety | Inequalities from the two causal challenges, decoding and controls |
| patchTest, patchThreshold, patchNoise, fieldGram, recordFloor | Local count identities, elastic coupling identity and the numerical separation in the horizon example |

The 23 statements do not formalize the treatment of continuum fields, operator evolution, cosmology, statistics or a theory of gravity as a whole. The passage from physical operations to the partial-trace identities is an analytical argument in Network. The mixed-response Cauchy–Schwarz step is in Three. The projection geometry of the influence criterion is in Cone.

## Replays

| Program | Method | Saved output |
|---|---|---|
| [phase.py](phase.py) | Rational series enclosures for phases, calibration bounds, second-order budgets and decision margins | [Phases](phase.txt) |
| [read.py](read.py) | Simpson quadrature and explicit complex amplitudes for both pulse models, two grid sizes | [Controls](read.txt) |
| [network.py](network.py) | Rational phase and gap checks, numerical Gram estimates | [Packets](network.txt) |
| [field.py](field.py) | Numerical forced modes and spatial overlap with two resolutions, phase and energy comparisons | [Propagation](field.txt) |
| [horizon.py](horizon.py) | Rational horizon, reach, stress and probability bounds | [Access](horizon.txt) |
| [patches.py](patches.py) | Pair tests, conditional probabilities, error and sampling checks | [Regions](patches.txt) |

The browser option needs Python Playwright and a Chromium-family executable. It tests the three model choices, fixed calibration and timing variation, including a jitter that erases visibility. It compares all three scores against independent quadrature in 105 cases at each of 320, 390, 768 and 1200 pixels. The interactive values use the intended rotations with the perturbed preparation angle. The full pointer simulation is a separate numerical check. All numerical displays round to the indicated precision.

The full proofs of earlier results used as premises are in R186. [Prior](Prior.md) identifies those inputs. External reference links are for context. The offline replay checks the local destinations.
