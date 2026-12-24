[All studies](../README.md) · [Original source](../../../papers/observation-2026-12-24/Inside-R109/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Reproduce R109

[Guide](README.md) · [Verifier](../../../papers/observation-2026-12-24/Inside-R109/verify.py) · [Manifest](../../../papers/observation-2026-12-24/Inside-R109/SHA256SUMS.txt) · [Lean](../../../papers/observation-2026-12-24/Inside-R109/Bridge.lean) · [Dependency report](../../../papers/observation-2026-12-24/Inside-R109/Bridge-log.txt)

Extract the archive, enter Inside-R109 and run with assertions enabled. No network access or earlier edition is needed once dependencies are installed.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --browser /path/to/chromium
~~~

* Portable mode uses standard Python only and checks the file manifest, local Markdown targets and math delimiters, theorem names and saved dependency reports.
* Default mode also compares all six computational transcripts. The reference environment uses Python 3.12 with NumPy 2.3.5 and SymPy 1.14.0. Library changes may affect printed last digits. Inspect the computations if transcripts differ.
* Lean mode recompiles the source with warnings as errors. Use Lean 4.37.0-rc2 with mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and its dependencies on LEAN_PATH.
* Browser mode uses Playwright and a local Chromium-family executable. The verifier independently integrates the finite example in the original radial coordinate, compares both histories and the error decisions in 480 settings at four widths, and checks controls and links.

## What was checked

The [22 Lean statements](../../../papers/observation-2026-12-24/Inside-R109/Bridge.lean) cover the transport coefficient implication, complementary front algebra, invariant signs, loading inequalities, identities in the Einstein constraints, the fourth-order difference, its positive sign and inversion, polarization and Bianchi arithmetic, a wall identity and the scalar crossing rearrangement. Their dependency log lists only ordinary Lean axioms. The differential equations, geometric identities, analytic limits and the physical preparation are written arguments. The interval code is checked by execution and inspection. It is not formalized in Lean.

| Test | Transcript | Role |
|---|---|---|
| [Spatial](../../../papers/observation-2026-12-24/Inside-R109/Spatial/check.py) | [Output](../../../papers/observation-2026-12-24/Inside-R109/Spatial/results.txt) | Direct Ricci and wave-map residuals, gravitational drift |
| [Finite seed](../../../papers/observation-2026-12-24/Inside-R109/Seed/check.py) | [Output](../../../papers/observation-2026-12-24/Inside-R109/Seed/results.txt) | Compact support, loading and 978 exact curvature component calculations |
| [Symbolic response](../../../papers/observation-2026-12-24/Inside-R109/Seed/response.py) | [Output](../../../papers/observation-2026-12-24/Inside-R109/Seed/response.txt) | Coordinate expansion using the connection computed from the kinetic metric |
| [Finite response](../../../papers/observation-2026-12-24/Inside-R109/Seed/interval.py) | [Output](../../../papers/observation-2026-12-24/Inside-R109/Seed/interval.txt) | Two outward-rounded interval integrations of the reduced polynomial system |
| [Stability](../../../papers/observation-2026-12-24/Inside-R109/Stability/check.py) | [Output](../../../papers/observation-2026-12-24/Inside-R109/Stability/results.txt) | Explicit low-energy families changing the stored value |
| [Return](../../../papers/observation-2026-12-24/Inside-R109/Return/check.py) | [Output](../../../papers/observation-2026-12-24/Inside-R109/Return/results.txt) | Two faces, pulse choice, sign, pressure and time window |

The curve in the interactive example uses fourth-order Runge–Kutta in the reduced variables. Only the stated endpoint has the rigorous margin from the interval calculation. All of these are mathematical model checks. They do not establish the presence of either kinetic geometry in nature.
