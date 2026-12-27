# Reproduce R294

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R294. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/from-inside-2026-12-17/formal) with dependencies present for the Lean replay. Keep the sibling one-law formal project in its original relative position in the repository. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R294/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs four calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

[Record.lean](Record.lean) and its [dependency report](Record-log.txt) cover 20 selected steps. They include projection algebra, signs, count and trace inequalities, spectral margins, a commutator error estimate after scalar reduction and the pooled probability floor. The Fourier decomposition, sector construction, perturbation analysis, concentration model and operational interpretation are paper arguments. The complete physical conclusions have no blanket Lean certification.

| Calculation | Source | Saved result |
|---|---|---|
| Even-clock curve and weighted arcs | [bands.py](bands.py) | [Results](bands.txt) |
| Exact four-position threshold, parity, random signs and the eight-state example | [half.py](half.py) | [Results](half.txt) |
| Phase windows, Fourier errors and bounds | [error.py](error.py) | [Results](error.txt) |
| Rational estimates and exact binomial cutoffs | [trial.py](trial.py) | [Results](trial.txt) |

[chart.py](chart.py) computes the tables embedded in the [interactive page](index.html). The browser run checks numerical readouts, controls and layout. Matrix calculations use complex floating point arithmetic with tolerance checks. The binomial rejection thresholds use exact integer arithmetic. Power for a hypothetical alternative is displayed to limited precision.

These examples test the derivations within finite quantum theory. No physical data were collected. No priority or independent human verification is claimed.
