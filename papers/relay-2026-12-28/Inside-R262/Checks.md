# Reproduce R262

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R262. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R262/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs seven calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

[Record.lean](Record.lean) has 41 selected statements with [dependency reports](Record-log.txt). These include partial-shift algebra, bounds on the angular Jacobian from its formula, determination of the critical constants from moments, a polynomial obstruction and uniqueness of the maximum from the stated derivative and endpoint conditions, the short-deadline cubic, the overlap relation and its sign control. The proof of uniqueness uses Rolle's theorem and the extreme value theorem in Lean. The replay checks the reported names, proof placeholders and dependencies against the standard Lean axioms.

| Calculation | Saved output | Coverage |
|---|---|---|
| [spectrum.py](spectrum.py) | [Spectrum](spectrum.txt) | Exact transform vs 24 signed-row propagations through tick 256, angular quadrature, critical coefficients and onset |
| [timecurve.py](timecurve.py) | [Waiting time](timecurve.txt) | Airy integrals, scaled frequency integrals, finite-depth Fourier coefficients and direct propagation |
| [optimum.py](optimum.py) | [Root bracket](optimum.txt) | Directed integer intervals for the two signs and the optimum value |
| [deadline.py](deadline.py) | [Short observation](deadline.txt) | 96 two-arrival matrices, 48 phase reductions and a numerical search compared with the asymptotic result |
| [source.py](source.py) | [Coherent launch](source.txt) | Exact rational ranks and determinant ratios through five launch sites |
| [ratio.py](ratio.py) | [Phase test](ratio.txt) | 256 complex coins with randomized bases and gains, two histories, exact example and planning bounds |
| [shots.py](shots.py) | [Smaller test](shots.txt) | Integer propagation and exact binomial tail sums for three candidate settings |

The offline HTML includes a grid of 4,000 settings. A separate browser check compares all grid entries with higher-order quadrature and direct two-row matrix singular values. It then exercises the plotted controls, the odds-ratio experiment, the waiting-time estimate and the two optimizers across four screen widths.

## Limits

The complete physical classification, generating-function branch, asymptotic analysis, Airy inversion, differentiation of the closed probability, source hierarchy and statistical assumptions remain paper arguments. Lean checks selected implications. The integer interval certificate is a separate Python calculation. Small-depth numerical deviations from leading asymptotics are reported even where they are sizeable. The two protocols are prospective. No calibration, actual click stream or external peer review is represented here.
