# Reproduce R301

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R301. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0 and mpmath 1.3.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. Record.lean imports only Mathlib. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R301/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs three calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

The [17 Lean statements](Record.lean) and [dependency report](Record-log.txt) cover the arithmetic shortfall, the split into higher and lower dimensions given the rank inequalities, the sharp quadratic bound, both dimension expansions and completing the squares, the integer cuts, the optimal variance arithmetic and the scalar Haar bound assuming the trace moment inequality. The matrix interpretation, uniform state moments, variational and completion arguments remain on paper.

| Calculation | Source | Saved output |
|---|---|---|
| Rank cuts and sharp variance by integers and fractions | [projection.py](projection.py) | [Projection checks](projection.txt) |
| A numerical unitary of order 1012, 64 means and seven row Grams | [sample.py](sample.py) | [Sample checks](sample.txt) |
| Nearby ranks, equal means, negative curvature in simultaneous trace splitting | [complete.py](complete.py) | [Completion checks](complete.txt) |

Call sample.build() to obtain the numerical matrix and the resulting relative standard deviation. The seed fixes the initial matrices for a given numerical environment. The proof is independent of optimizer convergence and is for arbitrary freely chosen unitary steps in the specified space.

[Interactive data](chart.py) compare two constructions at the mean weight and at each of 101 preparation weights. The browser pass verifies those numbers, direction counts and controls at four widths. A display of 252 directions represents a basis of a complex state space. It does not imagine a square lattice for the actual dynamics.
