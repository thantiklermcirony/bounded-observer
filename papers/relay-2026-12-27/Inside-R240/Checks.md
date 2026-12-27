# Reproduce R240

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R240. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14, NumPy 2.3.5 and SymPy 1.14.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R240/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs nine independent entry points and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Floating-point outputs are rounded. Investigate differences due to library versions or numerical precision.

## Formal scope

[Record.lean](Record.lean) · [Axiom reports](Record-log.txt)

**The central implication is theorem response_from_wave_tests.** Its hypotheses include a positive twice-differentiable response on a convex interval, calibration, negativity of the first derivative, positivity on the specified null polarization tests and strict axial spatial stiffness up to the tension scale. Its conclusion is the positive square root everywhere on the domain. The weaker performance assumption in **near_selection_from_tests** gives both response bounds.

The 29 declarations break down as follows.

* 1–9 establish the monotonicity argument, obtain the differential inequalities from wave tests, derive the ceiling and check the two tests given the square-root derivative identities.
* 10–15 verify the Gram expansion, principal square identity, oblique bound, spatial margin, balancing inequality and determinant factorization.
* 16–21 check pressure and speed comparisons, spectral identities, the speed margin and the area bound from the integrated inputs.
* 22–25 check four-corner reconstruction, the two-phase average, focusing rearrangement and the numerical exclusion for the smaller register.
* 26–29 derive both bounds on a response with reduced required load. They use real derivatives and monotonicity rather than a sample grid.

Lean does not prove the derivation of the equations from the action, the matrix and mixed extensions, PDE existence, full memory and gravity arguments or experimental identification. Those are separate calculations and written arguments. The verifier checks for proof placeholders and disallowed axiom dependencies. The recorded axioms lie within the usual classical Lean set.

## Calculation map

| Paper | Calculation | Transcript |
|---|---|---|
| [Selection](Selection.md) and [Cones](Cones.md) | [Direct Hessians, arbitrary directions and determinant](cones.py) | [cones.txt](cones.txt) |
| [Matrix](Matrix.md) | [Angular Hessian, bounds and orientation failure](matrix.py) | [matrix.txt](matrix.txt) |
| [Mixed](Mixed.md) | [Tilted probes and Hessian rank, imports cones.py](mixed.py) | [mixed.txt](mixed.txt) |
| [Gravity](Gravity.md) | [Tensor and characteristic evolution, shape and clock variations](gravity.py) | [gravity.txt](gravity.txt) |
| [Test](Test.md) | [Signal alternatives and held-out interval calculation](test.py) | [test.txt](test.txt) |
| [Archive](Archive.md) | [All sign words up to five turns per side](archive.py) | [archive.txt](archive.txt) |
| [Archive, section 6](Archive.md) | [Two gravitating preparations, imports gravity.py](cost.py) | [cost.txt](cost.txt) |
| [Flux](Flux.md) | [Alternative material, first-order modes and areas](flux.py) | [flux.txt](flux.txt) |
| [Memory](Memory.md) | [Late questions, proper time, noise and calibration](memory.py) | [memory.txt](memory.txt) |

The finite scans test algebraic predictions and numerical consistency. Proofs over continuous ranges are separate. The gravity bounds and pressure tests belong to the stated actions, and measurements on nature are still required. The browser is an offline explanation of the equations. It does not perform a laboratory experiment.
