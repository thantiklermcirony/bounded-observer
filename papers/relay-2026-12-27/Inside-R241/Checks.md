# Reproduce R241

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R241. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14, NumPy 2.3.5 and SymPy 1.14.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R241/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs seven independent entry points and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

| Document | Run | What is checked |
|---|---|---|
| [Apparatus](Apparatus.md) | [apparatus.py](apparatus.py) · [log](apparatus.txt) | Mixed scattering and speed coefficients, tilted cone checks, rank-three counterexample and spatial signs |
| [Prefix](Prefix.md) | [prefix.py](prefix.py) · [log](prefix.txt) | 216 exact rational integrations, causal and advanced controls, real-frequency quadrature |
| [Quantum](Quantum.md) | [quantum.py](quantum.py) · [log](quantum.txt) | Vertex and oscillator calculations, rotations, polynomial columns, analytic channel examples |
| [Determinant](Determinant.md) | [cones.py](cones.py) · [log](cones.txt) | Rank and Hessian identities, 32 directly differentiated actions, 1,200 spectra |
| [Crossing](Crossing.md) | [crossing.py](crossing.py) · [log](crossing.txt) | Symbolic stress and transport, homogeneous Einstein evolution at four resolutions, flat plateau limits |
| [Smooth](Smooth.md) | [smooth.py](smooth.py) · [log](smooth.txt) | Exact finite rank, reachability, reversibility and obstruction examples |
| [Calibration](Calibration.md) | [calibration.py](calibration.py) · [log](calibration.txt) | 405 action-based reconstructions, calibrated bounds, extremal and narrow alternatives |

[Record.lean](Record.lean) and [dependency reports](Record-log.txt) contain 15 declarations.

* **constant_zero_slope**, **determinant_response**, **oblique_rank** and **oblique** cover the ray integration, the positive branch of the rank equations, and an auxiliary scalar saturation criterion. The axial and oblique wave reductions are derived in the paper.
* **tangent_test** takes the tangent and chord inequalities and a local support hypothesis. It gives the intervening values under exact saturation.
* **crossing_identity**, **speed_cost** and **speed_splits** verify the local density relation, speed-dependent inequality and strict ordering of the two candidate slow speeds.
* **coherent_deficit**, **prefix_cost**, **forbidden_swap** and **split_budget** prove the real algebraic steps of the exchange, cutoff and equal-share arguments. They take the expanded energy and calibration inequalities as input.

* **rank_two_gap**, **rank_three_failure** and **mixed_identity** check the spectral inequality after reduction to eigenvalues, its three-entry failure and the scaled delay and swap identities from their coefficients.

The formal file does not include the functional analysis of the time limit, field quantization, ten-variable continuation, gravity evolution or any physical identification. Those need separate review. The browser checks cover every slider step and preset, with independent formula and page-width checks. Run locally without a web server. Markdown links in the static HTML are intended for an editor or a repository viewer.
