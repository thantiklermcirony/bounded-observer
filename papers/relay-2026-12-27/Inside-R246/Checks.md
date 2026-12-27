# Reproduce R246

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R246. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and SymPy 1.14.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R246/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs two calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

| Calculation | Coverage |
|---|---|
| [readings.py](readings.py) · [log](readings.txt) | Direct numerical integration for 63 choices of projected point and filter in each dimension, including both endpoints. Comparison with the Cauchy transform and integrated Poisson kernels. A failed two-reading example. Ten finite radial sums. |
| [geometry.py](geometry.py) · [log](geometry.txt) | 20,000 directions across 200 finite supports with affine changes, both informative and inconclusive estimates, 19 regular polygons, and the two numerical bounds at 0.01. |
| [Record.lean](Record.lean) · [log](Record-log.txt) | Nine algebraic statements from the argument. |
| [Interactive page](index.html) | The polygon calculation uses the vertex projections. Browser tests compare against the closed trigonometric expressions at 399 choices of polygon and angle, then check the all-direction estimates in both dimensions. |

The Lean statements `spread`, `spread_bounds` and `direction` give the scalar variance identity, bounds and ratio comparison. `pointwise_error` combines an observation with a calibration allowance. `net_radius`, `net_inner` and `shell` handle angular coverage and interior mass given their input inequalities. `edge_sum` and `endpoint_weight` propagate the boundary term into an atom bound. The analytical transforms, support-function argument and passage to a sphere covering are on paper. A browser pass checks the example, not the general theorem.

The [proof](Shape.md) gives sources, definitions and assumptions. [Finite measurements](Finite.md) states how frequency and angular sampling affect the estimate. Scripts are deterministic with the documented versions. The sharpness of the full stability constants has not been established.
