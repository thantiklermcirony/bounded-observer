[Reading edition](../README.md) · [R300 overview](../R300.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R300/Checks.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R300/index.html)

# Reproduce R300

[Guide](README.md) · [Inventory](../../../papers/relay-2026-12-28/Inside-R300/SHA256SUMS.txt) · [Verifier](../../../papers/relay-2026-12-28/Inside-R300/verify.py) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R300/index.html)

Extract the ZIP to a fresh directory and work inside Inside-R300. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0 and mpmath 1.3.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. Record.lean imports only Mathlib. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R300/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs four calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

The [19 Lean statements](../../../papers/relay-2026-12-28/Inside-R300/Record.lean) compile separately with their [reported dependencies](../../../papers/relay-2026-12-28/Inside-R300/Record-log.txt). The first four prove the sum of squares and the late-question inequality for a real inner product space with orthogonal columns and norm bounds. Further results include the four-sign expansion on a Boolean square, reflection identities, the square of a sum of anticommuting elements, the algebra of the plane example, scalar interpolation, the zero slope and finite interval bounds, and score arithmetic. The interpolation estimate is applied to individual vector expectations. The Boolean square is distinct from the spacetime support condition of R225.

The physical reduction to those hypotheses, equality via the faithful matrix trace, the fixed writer, the proof for commuting records, continuum limits, the relation to the support rule and the statistical design are paper arguments. The finite examples accompany those arguments.

| Calculation | Source | Saved output |
|---|---|---|
| Fixed quantum writer, all words through seven calls for the named cases and a coherent intervention | [fixed.py](../../../papers/relay-2026-12-28/Inside-R300/fixed.py) | [Output](../../../papers/relay-2026-12-28/Inside-R300/fixed.txt) |
| Commuting records, exact combinatorics, joint and sequential gates | [classical.py](../../../papers/relay-2026-12-28/Inside-R300/classical.py) | [Output](../../../papers/relay-2026-12-28/Inside-R300/classical.txt) |
| Direct shifts, axis and mixed phase tests, spectral rivals, interpolation and step error | [motion.py](../../../papers/relay-2026-12-28/Inside-R300/motion.py) | [Output](../../../papers/relay-2026-12-28/Inside-R300/motion.txt) |
| Finite testing plan, swap control, examples and error calculations | [trial.py](../../../papers/relay-2026-12-28/Inside-R300/trial.py) | [Output](../../../papers/relay-2026-12-28/Inside-R300/trial.txt) |

The [interactive data](../../../papers/relay-2026-12-28/Inside-R300/chart.py) implement the two closed score expressions and spectral alternatives. The browser replay checks the 101 weight settings, the exact equal-weight preset, three slices of 401 spectral positions, presets, plotted points and layout at four viewport widths. These are calculations for specified devices and inputs. They include no laboratory observations.
