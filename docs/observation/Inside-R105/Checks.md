[All studies](../README.md) · [Original source](../../../papers/observation-2026-12-24/Inside-R105/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Reproduce R105

[Research guide](README.md) · [Verifier](../../../papers/observation-2026-12-24/Inside-R105/verify.py) · [Manifest](../../../papers/observation-2026-12-24/Inside-R105/SHA256SUMS.txt) · [Lean](../../../papers/observation-2026-12-24/Inside-R105/Bridge.lean) · [Dependency report](../../../papers/observation-2026-12-24/Inside-R105/Bridge-log.txt) · [Printed data](../../../papers/observation-2026-12-24/Inside-R105/Sky/methanol.csv)

Unpack the archive and run from Inside-R105 with assertions enabled. After the dependencies are installed, the checks run offline. No earlier package is needed.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --browser /path/to/chromium
~~~

* Portable mode checks the manifest, local Markdown targets, basic math delimiters and 15 saved dependency reports using Python alone.
* The default also runs nine scripts with Python 3 and NumPy. Reference versions are Python 3.12 and NumPy 2.3.5. Floating point library differences may affect final digits. Check the original calculations before interpreting differences. Counter reads the separately replayed Source results.
* The Lean option adds a clean rebuild with warnings as errors and a comparison to the saved dependency report. Use Lean 4.37.0-rc2 with mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and its dependencies on LEAN_PATH.
* Browser mode uses Playwright and a local Chromium-family executable. It exercises the display at four widths, both hypotheses and 200 combinations in total, including out-of-range controls. It also checks the reset and local navigation links. Lean and browser options can be combined.

## Formal scope

| Lean statements | What is verified |
|---|---|
| diagnostic, lower, two_nulls, finite_error | Identity and lower bound for the square and cube responses, rigidity and relative error inequality |
| unknown_gain, cancellation, slope_error | Weighted identity, cancellation and the slope factor |
| pulse_scale, response | Positive pulse normalization for the given scalar conditions, and a scalar bound used for the positive fixed point |
| mask_cost, band_error, success | Two probability factors, combination of assumed band and generator errors, and the final success threshold |
| fixed_weights, contrast, finite_mode | Reciprocal constitutive weights, a bound on the integrated contrast's integrand, and the final finite-mode inequality given the input estimates |

The saved dependency list is restricted to the usual Lean foundations. Lean does not certify the operator estimates, scalar-control model, physical premises, continuum equations, observational interpretation, error model for the astronomical data, or correctness of the simulation programs. The smaller clock construction is a written argument with numerical checks.

## Evidence types

* [Echo](../../../papers/observation-2026-12-24/Inside-R105/Echo/results.txt) and [Clock](../../../papers/observation-2026-12-24/Inside-R105/Clock/results.txt) evaluate the algebra, examples and norm budgets. The clock script uses floating point arithmetic. The analytic inequalities are given in the chapters.
* [Replay](../../../papers/observation-2026-12-24/Inside-R105/Replay/results.txt) compares pulse integration, a discrete circuit and a nonlinear root on a small band. [Fields](../../../papers/observation-2026-12-24/Inside-R105/Fields/results.txt) and [Material](../../../papers/observation-2026-12-24/Inside-R105/Material/results.txt) check field and energy calculations. [Fixed](../../../papers/observation-2026-12-24/Inside-R105/Fixed/results.txt) integrates an auxiliary mode and tests its finite-frequency bound. [Source](../../../papers/observation-2026-12-24/Inside-R105/Source/results.txt) and [Counter](../../../papers/observation-2026-12-24/Inside-R105/Counter/results.txt) check constructed histories and finite count examples.
* [Sky](../../../papers/observation-2026-12-24/Inside-R105/Sky/results.txt) uses tabulated observations and cited summary values. Its rational certificates concern those printed numbers under particular tolerances. The data were not collected by the project. This research contains no empirical clock reading from a contracting universe.
