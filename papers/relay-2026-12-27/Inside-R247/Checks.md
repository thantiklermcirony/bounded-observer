# Reproduce R247

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R247. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R247/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs six calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

| Read or run | What to check |
|---|---|
| [Formal statements](Record.lean) · [Compiler report](Record-log.txt) | Nineteen theorems, with standard Lean dependencies listed individually. |
| [Finite ladders](ladder.py) · [Results](ladder.txt) | The three-state interaction, probability flows, 120 sparse menus and 60 paired coordinate changes. |
| [Momentum costs](budget.py) · [Results](budget.txt) | Quadratic and relativistic examples. Separate tests for curved energy graphs and filled windows. |
| [Delayed phase tests](tag.py) · [Results](tag.txt) | Finite delay designs, continuous integral, steering a coherent input and parity on a classical mixture. |
| [Vibrations](crystal.py) · [Results](crystal.txt) | A quadratic comparison followed by the massive example and a small oscillator truncation. Numerical estimates use the actual detunings. |
| [Rational certificate](certificate.py) · [Results](certificate.txt) | Outward bounds for the massive example using conservative detunings. Integer grid sums and rational bounds replace floating point in these inequalities. |
| [Photon thresholds](collider.py) · [Results](collider.txt) | Published inputs and a separate hypothetical storage cost. No fit to event data. |

## What was formalized

The [energy proof](Recoil.md) uses score_bound, level_mono, level_drop, finite_return and recoil_bound for finite flows. The input assumptions include a nonnegative flow, the energy cost of its paid part and the triangular cost of momentum disposal. continuous_rungs checks the intermediate value argument for a continuous function on the real line. A function given only on a closed unit interval extends by clamping its argument. one_ray converts a score difference to an energy loss on one linear ray. quiet, middle and fast maximize the scalar quadratic once its coefficients are supplied.

recoil_identity and mismatch give the quadratic changes of variables. restored and kinetic_payment check conservation arithmetic. finite_mass checks the squared continuous inequality given its budget. parity_flip checks the integer parity change. The [timing proof](Tag.md) uses strict_witness and timing_obstruction to rule out the required configuration of vectors in the stated finite dimension. timing_sign checks a scalar sign implication given the trigonometric identity.

The physics of constructing the charge table, trace-distance arguments, optimization over available interactions, integer attainment, trigonometric and analytic arguments, harmonic estimates and [experimental interpretation](Evidence.md) remain on paper. The [crystal certificate](Crystal.md) is a Python calculation conditional on those estimates. None of the checks establishes that the assumed couplings occur in nature.