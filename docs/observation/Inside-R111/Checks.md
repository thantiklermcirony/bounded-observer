[All studies](../README.md) · [Original source](../../../papers/observation-2026-12-24/Inside-R111/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Reproduce R111

[Guide](README.md) · [Verifier](../../../papers/observation-2026-12-24/Inside-R111/verify.py) · [Manifest](../../../papers/observation-2026-12-24/Inside-R111/SHA256SUMS.txt) · [Lean](../../../papers/observation-2026-12-24/Inside-R111/Bridge.lean) · [Dependency report](../../../papers/observation-2026-12-24/Inside-R111/Bridge-log.txt)

Extract the archive, enter Inside-R111 and run with assertions enabled. No network access or earlier edition is needed once dependencies are installed.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --browser /path/to/chromium
~~~

* Portable mode uses standard Python only and checks the file manifest, local Markdown targets and math delimiters, theorem names and saved dependency reports.
* Default mode also compares all eight computational transcripts. The reference environment uses Python 3.12 with NumPy 2.3.5, SciPy 1.17.0 and SymPy 1.14.0. Library changes may affect printed last digits. Inspect the computations if transcripts differ.
* Lean mode recompiles the source with warnings as errors. Use Lean 4.37.0-rc2 with mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and its dependencies on LEAN_PATH.
* Browser mode uses Playwright and a local Chromium-family executable. The verifier compares the page’s midpoint calculations with separate adaptive quadrature and root finding in Python. It tests arrival times, the decision, controls and links across 720 settings at four widths.

## Proof scope

The [22 Lean statements](../../../papers/observation-2026-12-24/Inside-R111/Bridge.lean) include two integrations by parts with endpoint hypotheses over real intervals, the rate and gain algebra, the elimination of an affine background from three moments, a two-point obstruction, perturbation bounds, the timing of the beams, recovery of a mixed Hessian component, and implications of the transverse signal and timing inequalities. Three of the statements address the initial velocity correction, the background cone bound and the finite-amplitude decision given a normalized remainder. The derivative and integrability hypotheses, calibrated moments, interval bounds and geometric equations enter where stated. The [report](../../../papers/observation-2026-12-24/Inside-R111/Bridge-log.txt) records each theorem’s dependencies.

The geometric evolution, matter choices, kernel supports, constitutive assumptions, interval algorithms, control of the linear wave tail, nonlinear continuation and remainder estimates, independence assumptions and physical interpretation are outside the Lean proofs. No inference from the number of statements to the truth of a model is valid.

| Script | Output | Check |
|---|---|---|
| [Loaded solution](../../../papers/observation-2026-12-24/Inside-R111/Meter/loaded.py) with [interval arithmetic](../../../papers/observation-2026-12-24/Inside-R111/Meter/intervals.py) | [Log](../../../papers/observation-2026-12-24/Inside-R111/Meter/loaded.txt) | Outward-rounded integer intervals at two resolutions, both histories, all overlaps and free continuation to area 5.2 |
| [Meter](../../../papers/observation-2026-12-24/Inside-R111/Meter/meter.py) | [Log](../../../papers/observation-2026-12-24/Inside-R111/Meter/meter.txt) | Symbolic differentiation, pressure, binomial bounds, register errors and a failure construction |
| [Numerical detector](../../../papers/observation-2026-12-24/Inside-R111/Meter/replay.py) | [Log](../../../papers/observation-2026-12-24/Inside-R111/Meter/replay.txt) | Independent integration in area, sensitivity and cancellation example |
| [Transfer](../../../papers/observation-2026-12-24/Inside-R111/Transfer/check.py) | [Log](../../../papers/observation-2026-12-24/Inside-R111/Transfer/results.txt) | Null loading, two contacts, phase errors and schedule |
| [Sampled meter](../../../papers/observation-2026-12-24/Inside-R111/Weak/check.py) | [Log](../../../papers/observation-2026-12-24/Inside-R111/Weak/results.txt) | Rational error estimates and a separate numerical illustration |
| [Inverse](../../../papers/observation-2026-12-24/Inside-R111/Inverse/check.py) | [Log](../../../papers/observation-2026-12-24/Inside-R111/Inverse/results.txt) | Six-direction example, local series, planar degeneracy and gate moments |
| [Across](../../../papers/observation-2026-12-24/Inside-R111/Across/check.py) | [Log](../../../papers/observation-2026-12-24/Inside-R111/Across/results.txt) | Rational bounds on finite-distance wave travel, tail and timing inversion |
| [Nonlinear](../../../papers/observation-2026-12-24/Inside-R111/Nonlinear/check.py) | [Log](../../../papers/observation-2026-12-24/Inside-R111/Nonlinear/results.txt) | Principal matrices, launch balance and threshold with remainder |

The [original R110 package](../Inside-R110/README.md) and [observation note](../Next-observation/README.md) are included verbatim for reference and hashed with this edition. Their separate verification scripts can be run inside those folders. The R111 replay does not recompile earlier Lean files or claim to test all of their examples. Replaying the calculations checks consistency with the saved output. The mathematical arguments still require independent scrutiny.
