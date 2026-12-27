[Reading edition](../README.md) · [R298 overview](../R298.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R298/Checks.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R298/index.html)

# Reproduce R298

[Guide](README.md) · [Inventory](../../../papers/relay-2026-12-28/Inside-R298/SHA256SUMS.txt) · [Verifier](../../../papers/relay-2026-12-28/Inside-R298/verify.py) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R298/index.html)

Extract the ZIP to a fresh directory and work inside Inside-R298. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0 and mpmath 1.3.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. Record.lean imports only Mathlib. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R298/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs four calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

The 17 [Lean declarations](../../../papers/relay-2026-12-28/Inside-R298/Record.lean) and [dependency report](../../../papers/relay-2026-12-28/Inside-R298/Record-log.txt) cover clearing the product equation, converting finite complex moments into a positive support constraint, extension to all moments, a finite subgroup period bound and the sharp open arc obstruction. The final three prove the three-length inequality, the margin from a linear test, and a rational lower bound above 0.032589503321 for the specific data. The physical reduction to moments, separate constructions, exact extremizer, sharp thresholds and statistical protocols are paper arguments.

| Calculation | Source | Saved result |
|---|---|---|
| Coherent cycles, finite support examples, exact minimax bracket and direct fits | [cycle.py](../../../papers/relay-2026-12-28/Inside-R298/cycle.py) | [Results](../../../papers/relay-2026-12-28/Inside-R298/cycle.txt) |
| Short times, counterexample to extending the quadratic bound, rational threshold witnesses | [early.py](../../../papers/relay-2026-12-28/Inside-R298/early.py) | [Results](../../../papers/relay-2026-12-28/Inside-R298/early.txt) |
| Finite discrepancies and unresolved gaps | [robust.py](../../../papers/relay-2026-12-28/Inside-R298/robust.py) | [Results](../../../papers/relay-2026-12-28/Inside-R298/robust.txt) |
| Fixed channels, hidden dimensions and quadrature examples | [modes.py](../../../papers/relay-2026-12-28/Inside-R298/modes.py) | [Results](../../../papers/relay-2026-12-28/Inside-R298/modes.txt) |

[Interactive data](../../../papers/relay-2026-12-28/Inside-R298/chart.py) compare the two exact fits with intermediate settings and evaluate the distinct period-three device between ticks. The browser replay checks every slider position and the displayed probabilities at four viewport widths. The rational checks are distinguished from floating-point examples in the scripts. Numerical simulations and sampling plans are separate from observations of nature.
