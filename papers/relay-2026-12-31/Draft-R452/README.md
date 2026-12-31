# A source, a detector and a second witness

**Daniel John Murray · Bounded Observer R452 · 30 December 2026 · Local research draft**

[Plain-language summary](../Where-we-stand-R452.md) · [Main theorem](Main.md) · [Replay](../R452-replay.txt) · [R451 on GitHub](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/relay-2026-12-30b/Draft-R451)

## What to read

| Question | Argument | Test and saved output |
|---|---|---|
| How can one closed generator approximate random arrivals? | [Finite ordered source](Stack.md) | [Implementation](source.py) · [Numbers](source.txt) |
| Can two parts of the apparatus agree with the source? | [Autonomous relay](Witnesses.md) | [Readout and failure controls](diagnostics.py) · [Numbers](diagnostics.txt) |
| Why must faster detectors force a larger source? | [Layer test](Layers.md) | [Matrices and integration](layers.py) · [Numbers](layers.txt) |
| Can a source use free initial randomness to save memory? | [Fixed source readout](Marked.md) | [Mixed states](meaning.py) · [Numbers](meaning.txt) |
| How much stored energy must be accessible? | [Energy, spectrum and interaction](Supply.md) | [Tests](supply.py) · [Numbers](supply.txt) |
| How could a finite energy scan reject a proposed source? | [Scan bound](Band.md) | [Detuning calculations](detune.py) · [Numbers](detune.txt) |
| Do the observations identify a unique event history? | [Minimum jump rate](Meaning.md) · [Related work](Context.md) | [Alternative sources](meaning.py) · [Numbers](meaning.txt) |

## Scope of verification

The proof of the resource orders combines operator, counting, spectral and probability arguments. These are written for mathematical review. The [Lean file](Source.lean) and [12 dependency reports](Source-log.txt) cover the following parts.

* The top-layer product inequality, finite loss from removed directions and aggregation of support witnesses.
* Product perturbation through contractions, accumulation of boundary error and algebra of the pairing bound.
* The first alarm and repeated-inspection bounds given the per-step estimate.
* The energy-tail and bandwidth implications given leakage inequalities.
* The full finite-alphabet scalar overlap inequality given the acceptance and density bounds, including the choice of a distinguishing subset.
* The minimum rate and saturation of a complex disk multiplier given the drift equation.

The ordered-pair expansion, discrete Fourier source, continuous measurement comparison, operator rank estimates, analytic scan integral, physical interpretation and uniqueness of the minimizing channel as an operator are outside the Lean proof. Numerical results are synthetic. No independent peer review or empirical confirmation is reported.

## Reproduce

Extract the package to a fresh directory. Inside the Draft-R452 folder, run the following with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. The scripts use one BLAS thread.

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL
~~~

The last command needs a local built [One Law project](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal), Lean 4.37.0-rc2 and Mathlib commit 6ab08a033f29692d52a38863426c26b85ddbd89e. The verifier checks the pin and kernel source digest. The Lean file itself imports Mathlib. No library theorem deriving this source model from the One Law is asserted. Saved numerical transcripts are compared as text at the printed precision. A change in numerical libraries may alter final digits.
