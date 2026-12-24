[All studies](../README.md) · [Original source](../../../papers/observation-2026-12-24/Inside-R110/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Reproduce R110

[Guide](README.md) · [Verifier](../../../papers/observation-2026-12-24/Inside-R110/verify.py) · [Manifest](../../../papers/observation-2026-12-24/Inside-R110/SHA256SUMS.txt) · [Lean](../../../papers/observation-2026-12-24/Inside-R110/Bridge.lean) · [Dependency report](../../../papers/observation-2026-12-24/Inside-R110/Bridge-log.txt)

Extract the archive, enter Inside-R110 and run with assertions enabled. No network access or earlier edition is needed once dependencies are installed.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --browser /path/to/chromium
~~~

* Portable mode uses standard Python only and checks the file manifest, local Markdown targets and math delimiters, theorem names and saved dependency reports.
* Default mode also compares all eight computational transcripts. The reference environment uses Python 3.12 with NumPy 2.3.5 and SymPy 1.14.0. Library changes may affect printed last digits. Inspect the computations if transcripts differ.
* Lean mode recompiles the source with warnings as errors. Use Lean 4.37.0-rc2 with mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and its dependencies on LEAN_PATH.
* Browser mode uses Playwright and a local Chromium-family executable. The verifier tests the diagram at four widths. It compares a vertex enumeration against analytic extrema in 308 settings for three readers, including rounding, presets and local links.

## Scope

The [23 Lean statements](../../../papers/observation-2026-12-24/Inside-R110/Bridge.lean) check compact-seed and null identities, the calibrated cubic, algebraic steps relating the energy and reading, the spatial residual, pressure inequalities, two sign steps of the collision calculation, a trigonometric bound, the two single-spin error implications, pointer classification, the gain threshold, optimal centring, a bound with mismatch and the 15% common-gain corollary. The last corollary takes the deviation bound as a hypothesis. [The dependency log](../../../papers/observation-2026-12-24/Inside-R110/Bridge-log.txt) uses only ordinary Lean axioms.

The initial-value construction, field equations, geometry, pressure laws, matching, analytic estimates and decision model are written arguments. No Lean proof of their joint evolution is claimed. Numerical inclusion uses Python integer arithmetic and reviewed algorithms. It is outside the Lean kernel. A replay checks reproducibility of the saved results and cannot rule out a shared derivation or implementation error.

| Script | Transcript | Role |
|---|---|---|
| [Primary model](../../../papers/observation-2026-12-24/Inside-R110/Main/check.py) | [Output](../../../papers/observation-2026-12-24/Inside-R110/Main/results.txt) | Two outward-rounded meshes for both signs and a failed higher drive |
| [Alternative constitutive law](../../../papers/observation-2026-12-24/Inside-R110/Main/first.py) | [Output](../../../papers/observation-2026-12-24/Inside-R110/Main/first.txt) | Replace the exponential by its first-order expansion |
| [Algebra and sign](../../../papers/observation-2026-12-24/Inside-R110/Main/spin.py) | [Output](../../../papers/observation-2026-12-24/Inside-R110/Main/spin.txt) | Balances, full onset recurrence with exact fractions, moving contact and gain thresholds |
| [Receiver present throughout](../../../papers/observation-2026-12-24/Inside-R110/Through/check.py) | [Output](../../../papers/observation-2026-12-24/Inside-R110/Through/results.txt) | Switch enclosure, pressure inequalities, two meshes and both signs |
| [Reference clock](../../../papers/observation-2026-12-24/Inside-R110/Through/reference.py) | [Output](../../../papers/observation-2026-12-24/Inside-R110/Through/reference.txt) | Exact integral and endpoint derivatives, pressure, gain, mismatch and an aliasing pair |
| [Late receiver](../../../papers/observation-2026-12-24/Inside-R110/Quantum/check.py) | [Output](../../../papers/observation-2026-12-24/Inside-R110/Quantum/results.txt) | Pressureless dynamics, shared integration routines for the later phase of Through |
| [Collision](../../../papers/observation-2026-12-24/Inside-R110/Collision/check.py) | [Output](../../../papers/observation-2026-12-24/Inside-R110/Collision/results.txt) | Nonlinear characteristic calculation at two resolutions and three amplitudes |
| [Classical clocks](../../../papers/observation-2026-12-24/Inside-R110/Clock/check.py) | [Output](../../../papers/observation-2026-12-24/Inside-R110/Clock/results.txt) | Two calibrations with a two-phase readout and interval enclosures |

The single-clock ideal table in the research uses $22/7$ as an upper bound on $\pi$ when calculating reference values. The interface uses floating-point $\pi$ and rounds the resulting percentages upward for display. The browser test compares against the same expression evaluated separately in Python. The moving contact sampling supplements a uniform analytic inequality. The collision numerics are a convergence check, separate from the written small-amplitude sign proof. No result here is an empirical observation.
