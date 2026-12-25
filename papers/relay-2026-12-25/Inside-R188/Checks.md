# Reproducing R188

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Python verifier](verify.py) · [Experiment](index.html)

Use Python 3.12 with assertions enabled. Launch inside this directory. The default run uses only the standard library. The standalone experiment works offline.

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --browser "/absolute/path/to/chromium"
```

The portable check verifies the inventory, local Markdown links and saved Lean report. The default run also replays all five calculations. The browser option needs Playwright for Python and a Chromium executable. The compiler and browser options may be combined. Calculations use deterministic inputs. Different platforms may round the last printed place of floating-point examples differently.

## Scope of the calculations

| Calculation | Evidence and limits |
|---|---|
| [guard.py](guard.py) · [results](guard.txt) | Integer and rational checks of clock sizes, the Fourier estimate, timing spread, angular margins and decision bounds. Independent four-amplitude evaluations on 31 energies with three angle offsets at three smaller sizes. No full-scale simulation. |
| [autonomy.py](autonomy.py) · [results](autonomy.txt) | Two clock budgets and an illustrative finite evolution of a different two-gate pilot. The large-clock proof uses estimates. |
| [carrier.py](carrier.py) · [results](carrier.txt) | Floating-point checks of the mode sums, independent starting offsets, synthesized rotations, coherent correction and clipping estimates. The continuum return identities use written arguments. |
| [rigid.py](rigid.py) · [results](rigid.txt) | Rational checks of the finite scan and mixed carrier thresholds. The analytic continuation and asymptotic lower bound are written proofs. |
| [spectrum.py](spectrum.py) · [results](spectrum.txt) | Integer residuals and rational enclosures for 128 transfer calculations. Samples, derivative estimates and separate binomial integration are combined only after the power calculation. The transmission identity and sampling proof are in [Spectrum](Spectrum.md). |
| [Browser](index.html) | One energy sector at a time. The direct-coupling example sets the joint phase to π at the nominal time. The browser verifier checks two correlations and their length against four complex amplitudes at 243 settings per width, including both offsets, three energy ranges and three dynamics. |

## Formal scope

Use Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e in the [reference environment](https://github.com/thantiklermcirony/bounded-observer/tree/cc70d9a08efc732c5c6808c79241de1ceafe6259/papers/one-law-2026-12-17/formal) with absolute dependency directories in LEAN_PATH. The compiler option builds [ProbeClock.lean](ProbeClock.lean) with warnings treated as errors. It matches [24 dependency reports](ProbeClock-log.txt) and allows only propext, Classical.choice and Quot.sound in those reports.

| Lean statements | What they check |
|---|---|
| productBound, mixedUpper, mixedLower, separable | Product-state inequality for two real coordinate pairs in the unit disk and finite convex averaging. The disk description of qubits is supplied. |
| squareRootWindow, bendProduct, bendInterval, spectralAngle | Squared-root bounds, the exact rationalized second difference and its numerical angular bound with scaled energy, probe gap and time satisfying the hypotheses. |
| idealScore, robustScore, allBins, decision | Ideal score, robustness to angle error up to 0.05, arbitrary finite energy averaging, and decision margins. The reduction from operators to conditional amplitudes is in [Witness](Witness.md). |
| peak, forceCost | Positive-eigenspace and final trigonometric implications given the angular budget. The geometric path-length and projector argument is a written proof. |
| reflection, signedInterval, readError, logTail, spectrumWidth | Cancellation of the linear phase in the signed transmitted combination, interval arithmetic, accumulated perturbation, monotonic range of the quadratic log approximation and finite-wave width. |
| filterCost, inverseMinor | Scalar filter budget given the analytic estimates and a Gram determinant implication with positive first diagonal. |
| averageCos, unobserved, shiftedClock | Finite weighted cosine bound given the second moment, two-component numerical margin and a sufficient numerical jitter ceiling. |

The build does not formalize all the analysis. The operator models, dispersive identities, Fourier bounds, time propagation, error model and interpretation as gravity require independent review. No experiment is reported.
