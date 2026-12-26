# Reproducing R232

[Research guide](README.md) · [Manifest](SHA256SUMS.txt) · [Replay script](verify.py)

Extract the archive and work from Inside-R232. Use a standard Python interpreter with assertions enabled. The reference run uses Python 3.12.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Portable mode checks the manifest, local Markdown targets, formula delimiters, saved Lean dependency reports and embedded figure parameters. The ordinary run also recomputes seven scripts using the standard library. Several reports use rounded floating-point output. A mismatch across systems needs inspection. Browser mode requires Python Playwright and an installed Chromium-family browser. It checks 201 slider positions and 48 register settings per width at 320, 390, 800 and 1280 pixels, including horizontal fit and the two alias cases.

For formal replay build the dependencies of the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal). From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R232/verify.py --lean
~~~

The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The --lean and --browser options can be combined. The replay compiles [Record.lean](Record.lean) in a temporary directory with warnings counted as errors and compares all 14 [saved dependency reports](Record-log.txt). The permitted standard dependencies are propext, Classical.choice and Quot.sound.

## Scope of the formalization

| Declaration | What is checked |
|---|---|
| field_projection | Polynomial reduction of the time component after substitution for the scalar curvature and its derivative. |
| slow_passage | Negative numerator bound in the region of slow expansion. |
| line_test, enclose, bend, four_windows | The four gate identities and one of the stated second derivative sign conditions are incompatible. Includes all numerical enclosures over the reals and both separating lines. |
| dyadic, miss | Product formula and the ideal 1/256 bound given the lower and upper timing discrepancies. |
| one_way | Normalization from four limiting component inequalities in the one-gas argument. |
| opposite_traces, function_bound | Two-sided trace bound and closing scalar inequality in the quantum argument. |
| time_weight, calibrated, hidden_field | Factor inequality for the paired integrals, the resulting coefficient estimate and the counterexample energy margin. |

No theorem here derives the full field equations in Lean. The continuous maximization, mean-value passage to effective samples, bounds on sublevel lengths, layer integral, measurement model, realizability of the sources, gas evolution and classification, quantum field argument and Gaussian resource analysis rely on mathematical prose. The exact arithmetic and numerical examples below play complementary roles.

## Calculations

| Program and report | Method |
|---|---|
| [certificate.py](certificate.py) · [report](certificate.txt) | Rational enclosures, constants and analytical bounds for the extreme chord weights. Also checks 4,096 vertices of the product of boxes for both signs. |
| [readout.py](readout.py) · [report](readout.txt) | Exact fourth-power and error bounds, sampled trigonometric identity, single-phase and full-bank failures. |
| [blind.py](blind.py) · [report](blind.txt) | Exact coefficient bound, rational substitutions on both signs and numerical optical distance. |
| [paired.py](paired.py) · [report](paired.txt) | Exact lower bounds for the two reference magnitudes and quadrature checks of integration by parts on two histories. |
| [kinetic.py](kinetic.py) · [report](kinetic.txt) | Rational Gram ranks, cost and normalization examples. |
| [quantum.py](quantum.py) · [report](quantum.txt) | Exact rank witness and floating-point wave solutions evaluated at an event. |
| [budget.py](budget.py) · [report](budget.txt) | Independent wave propagation and overlap calculations, cost and probability estimates. |

Three background text copies from the older editions accompany [Budget](Budget.md). Their internal link text describes those older directories. Running R232 requires no older numerical results or web access once the specified environments are available.
