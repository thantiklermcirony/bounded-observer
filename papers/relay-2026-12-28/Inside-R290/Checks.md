# Reproduce R290

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R290. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/from-inside-2026-12-17/formal) with dependencies present for the Lean replay. Keep the sibling one-law formal project in its original relative position in the repository. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R290/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs six calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

| Calculation | Results | Coverage |
|---|---|---|
| [direct.py](direct.py) | [Schedules](direct.txt) | Full matching schedules and polynomial coefficients for 624 polynomials, seven target examples |
| [routes.py](routes.py) | [Matrices](routes.txt) | Companion matrices and a shorter four-bit program |
| [bare.py](bare.py) | [Twelve](bare.txt) | Exact circuit replay, 165 placements and the matching lower bound |
| [eight.py](eight.py) | [Eight](eight.txt) | Reader-assisted integer certificate and six-wire replay |
| [weight.py](weight.py) | [Counting](weight.txt) | Tensor simulations, rational tests and preparation budgets |
| [angles.py](angles.py) | [Fractions](angles.txt) | Independent polynomial factors through denominator 200 |
| [chart.py](chart.py) | [Explore](index.html) | Regenerate plotted quantities for browser replay |

[Record.lean](Record.lean) imports Mathlib. Its 25 statements check integer-eigenvalue and finite recurrence arguments, the implication from normalized wrong rows to algebraic integrality, the rational test, both path cancellation identities, weight-one error, the eight-contact factorization and the last finite placement count in the eleven-contact obstruction.

The derivation of the rows from a physical circuit, construction of matchings, cyclotomic degree arguments, interpretation of the path bounds, and the reduction from the fourth coefficient to the placement count are on paper or in proof comments. The Lean file does not certify those reductions. Browser counts include repeated consistency and layout tests. The scripts use exact integer arithmetic for cancellations and floating-point calculations as separate checks.
