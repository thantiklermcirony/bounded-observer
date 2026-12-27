# Reproduce R295

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R295. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5, SciPy 1.17.0 and SymPy 1.14.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/from-inside-2026-12-17/formal) with dependencies present for the Lean replay. Keep the sibling one-law formal project in its original relative position in the repository. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R295/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs four calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

[Record.lean](Record.lean) and the [saved dependency report](Record-log.txt) cover 13 statements. The factorization, pointwise majorization, signs, three contact values and finite weighted moment inequality form a connected formal argument. Other formal results include the weighted square inequality, cubic arithmetic, uniqueness on the indicated interval, two moment identities and support and tail implications. They do not formalize quantum spectral reduction, exact optimization over all devices or the root isolation in the scripts.

| Calculation | Source | Saved result |
|---|---|---|
| Finite examples, majorant and minimax schedule | [returns.py](returns.py) | [Results](returns.txt) |
| Exact width, dual signs and five-level construction | [threshold.py](threshold.py) | [Results](threshold.txt) |
| Exact mass certificate and seven-level construction | [mass.py](mass.py) | [Results](mass.txt) |
| Rational schedule and exact count thresholds | [trial.py](trial.py) | [Results](trial.txt) |

The threshold and mass programs isolate roots with rational endpoints and compute polynomial remainders and signs exactly. Their displayed decimal approximations and the direct complex exponential tests are numerical. The [interactive tables](chart.py) compute return curves from the listed energies and weights, using rounded examples for the algebraic thresholds. A displayed zero on a plot can reflect rounding. The proofs establish the exact zeros separately.

The optional browser run checks the plotted points and numerical readouts in four widths. No hardware data, priority or outside human verification is claimed.
