# Reproduce R277

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R277. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5, SciPy 1.17.0, CVXPY 1.7.5 and Clarabel 0.11.1. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/from-inside-2026-12-17/formal) with dependencies present for the Lean replay. Keep the sibling one-law formal project in its original relative position in the repository. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel
lake env python -B /absolute/path/to/Inside-R277/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs six calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

| Source | Checked scope |
|---|---|
| [Record.lean](Record.lean) | [19 dependency reports](Record-log.txt) with no placeholders in this file. Imports InsideKernel from the pinned projects. |
| [calibrate.py](calibrate.py) | [64 web compositions](calibrate.txt), 25 splits, rotation and 708 conditional comparisons. Includes both singular endpoints. |
| [least.py](least.py) | [60 attaining constructions](least.txt), 200 alternate devices and 4,000 candidate partial splits. |
| [gram.py](gram.py) | [48 table realizations](gram.txt) and five semidefinite cross-checks using Clarabel. |
| [feedback.py](feedback.py) | [240 coherent reader tests](feedback.txt) with conditional outputs, 28 stopping examples and a diagnostic budget. |
| [depth.py](depth.py) | [Basis search](depth.txt), exhaustive small examples and exact-query proofs in the source notes. |
| [length.py](length.py) | [Hidden clocks](length.txt), one-length reconstruction and a numerical error bound. |
| [chart.py](chart.py) | Regenerates the data for the [interactive experiment](index.html). Browser mode also exercises the controls. |

### Proof boundary

The first four Lean results extend a finite dictionary to all generated paths and apply the existing web theorem. The next nine check exact matrix implications for complete updates, fixed metrics, basis testing, history agreement and construction with an invertible similarity. The two subsequent results prove a scalar quadratic bound and a summation inequality. Three results verify the norm cost and the elimination of extra initial outcomes in the fork. The final result extends two equal-Gram lists in a finite-dimensional complex space by one linear isometry.

The physical access model, construction of the optical test, count of additional readings, full feasibility equivalence, adaptive error estimates, statistical interpretation, exact attainment and query complexity arguments appear on paper. The machine checks cover the specified steps. Solver optima and floating-point rank decisions are numerical. The package contains no experimental observations or independent expert review.
