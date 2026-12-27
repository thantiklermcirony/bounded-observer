# Reproduce R242

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R242. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14, NumPy 2.3.5 and SymPy 1.14.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R242/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs eleven calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

| Reading | Replay | What is checked |
|---|---|---|
| [Tilt](Tilt.md) | [tilt.py](tilt.py) · [output](tilt.txt) | Unstable spectra, control frames, oblique directions, gravitational constraint data |
| [Compression](Compression.md) and [Mixture](Mixture.md) | [mixture.py](mixture.py) · [output](mixture.txt) | Finite failure of the original energy inequality, 720 tilted spectra and 240 area tests |
| [Return](Return.md) | [returns.py](returns.py) · [output](returns.txt) | Exact rational chords, finite bounds, two-blank comparisons, false matches and scale examples |
| [Rods](Rods.md) | [rods.py](rods.py) · [output](rods.txt) | Boosts and curvature recovery, gravitational vector and clock calculations |
| [Clock](Clock.md) | [clock.py](clock.py) · [output](clock.txt) | Stress, constraint propagation, area derivatives and two-interval inversion |
| [Windows](Windows.md) | [windows.py](windows.py) · [output](windows.txt) | Regeneration of the [trial](trial.csv), rational interval comparisons and a changed final record |
| [Bridge](Bridge.md) | [bridge.py](bridge.py) · [output](bridge.txt) | 960 tree calculations, mass regulator, 108 coefficient identities, 120 label normalizations and 108 interaction changes |
| [Selection](Selection.md) | [selection.py](selection.py) · [output](selection.txt) | 240 biased polarizations and mixtures, including degenerate cases |
| [Production](Production.md) | [production.py](production.py) · [output](production.txt) | Original six-field amplitudes, mixed channels, mass limits and norm floor |
| [Conversion](Conversion.md) | [spectrum.py](spectrum.py) · [output](spectrum.txt) | Contact tensor entries, cross-channel coefficients, lifts and anisotropic identities |
| [Channels](Channels.md) | [channels.py](channels.py) · [output](channels.txt) | Positive matrix construction, Fourier reconstruction and threshold diagnostic |

For an independent interval file, run `python -B windows.py /absolute/path/to/data.csv` using the format in [Windows](Windows.md). Keep new files outside the verified directory. The verifier compares all files other than its own manifest and interpreter caches. Hash checks detect changes relative to the supplied inventory. They give no guarantee of scientific validity.

## Scope of the formal file

The [source](Record.lean) contains 35 theorems, including intermediate steps. The [saved dependency reports](Record-log.txt) are checked against declaration names and an allowlist of standard Lean dependencies. A full Lean replay recompiles with warnings treated as errors.

* **compression_forces_flat** formalizes the ordered limits with the specified energy inequalities. **bias_chord**, **response_affine**, **density_monotone**, **speed_bound** and **phase_cost** give the weak response steps and scalar exchange consequences.
* **hyperbolic_limit**, **equal_speeds**, **two_cut**, **weak_conversion** and **angle_bound** are short algebraic parts of the earlier calibration tests.
* **weight_pos**, **beta_range**, **area_derivative**, **clock_value**, **vertex_value** and **three_readings** connect the normalized coefficients and limit. The counting asymptotic is a premise.
* **earlier_later**, **interval_order**, **reference_change** and **regulation_cost** cover pointwise ordering, reference conversion and the maximum of the common coefficient. They do not certify the numerical integrator.
* **common_speeds** and **selected_tension** give the finite arithmetic and harmonic equality condition and inversion.
* **gain_ceiling**, **fixed_scale** and **one_scale_rigidity** treat the alternative repeated-step premise and exclude a residual log-periodic dependence.
* **no_blind_density**, **reciprocal_chord**, **excess_bound** and **one_contact** formalize propagation from one density and its quantitative bound. **curvature_residual**, **paired_blanks** and **from_two_blanks** give the matched comparison and the implication for every area.
* **signal_count** takes a forest edge bound and degree count. **calibrated_prediction** composes the tangent tests, two matched comparisons and the reduced collision premise to deduce the speed function, its derivative, and the normalized equalities.

The continuum reductions, geometric identities before substitution, scattering prescription, diagram calculations and physical interpretation require independent review. The fit uses simulated observations from the model it tests. The rational replay verifies the interval arithmetic given those inputs. Neither instrument errors nor integration errors were certified. The interactive display uses decimal arithmetic, with explicit browser checks of all controls and local links. Open index.html locally without a server. Use a Markdown viewer for the linked papers.
