[Reading edition](../README.md) · [R305 overview](../R305.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R305/Checks.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R305/index.html)

# Reproduce R305

[Guide](README.md) · [Inventory](../../../papers/relay-2026-12-28/Inside-R305/SHA256SUMS.txt) · [Verifier](../../../papers/relay-2026-12-28/Inside-R305/verify.py) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R305/index.html)

Extract the ZIP to a fresh directory and work inside Inside-R305. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. Record.lean imports only Mathlib. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R305/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs eight calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

The [30 Lean statements](../../../papers/relay-2026-12-28/Inside-R305/Record.lean) and [dependency reports](../../../papers/relay-2026-12-28/Inside-R305/Record-log.txt) cover finite sums, the binary chord and Rayleigh bounds, mean squares, a zero-sum inequality, the schedule witnesses' scalar inequalities and numerical margins. These selected statements are not a formalization of the matrix analysis, minimax interchange, Haar concentration, limiting arguments, quantum model or full papers. The certified intervals use the error proofs in the linked papers and integer residuals in Python. Floating-point methods propose the witnesses. Failure to find an adequate witness would stop replay.

| Replay | What is checked | Output |
|---|---|---|
| [Known basis](../../../papers/relay-2026-12-28/Inside-R305/frame.py) | Exact formulas evaluated numerically, derivatives, tetrahedron, 12,288 simulated bases | [Values](../../../papers/relay-2026-12-28/Inside-R305/frame.txt) |
| [Classical notes](../../../papers/relay-2026-12-28/Inside-R305/notes.py) | Finite report examples and limiting constants | [Values](../../../papers/relay-2026-12-28/Inside-R305/notes.txt) |
| [Body](../../../papers/relay-2026-12-28/Inside-R305/ring.py) | Integer primal and dual witnesses for label discrimination, finite tail | [Enclosures](../../../papers/relay-2026-12-28/Inside-R305/ring.txt) |
| [Quantum tests](../../../papers/relay-2026-12-28/Inside-R305/singular.py) | Integer residuals for two singular spectra | [Enclosures](../../../papers/relay-2026-12-28/Inside-R305/singular.txt) |
| [Scan](../../../papers/relay-2026-12-28/Inside-R305/delay.py) | Numerical forward and backward effects, fair timing choice | [Values](../../../papers/relay-2026-12-28/Inside-R305/delay.txt) |
| [Effects](../../../papers/relay-2026-12-28/Inside-R305/effect.py) | Fixed-point sector propagation and limb comparisons | [Traces](../../../papers/relay-2026-12-28/Inside-R305/effect.txt) |
| [Private timing](../../../papers/relay-2026-12-28/Inside-R305/game.py) | Independent recovery and adversarial witnesses, 16 Gram checks, weighted and separate lower bounds | [Enclosures](../../../papers/relay-2026-12-28/Inside-R305/game.txt) |
| [Leakage](../../../papers/relay-2026-12-28/Inside-R305/threshold.py) | Integer spectral, determinant and threshold checks | [Enclosures](../../../papers/relay-2026-12-28/Inside-R305/threshold.txt) |

The [interactive page](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R305/index.html) uses [chart.py](../../../papers/relay-2026-12-28/Inside-R305/chart.py). The verifier exercises every integer slider value and all buttons at four widths. All calculation inputs are local. In the 100-qubit display the prefix information can be below floating-point resolution. The analytic formulas in [Read](Read.md) take precedence over rounded displays. Claims of integer certification include the hand arguments controlling rounding, truncation and transfer. No novel physical law follows from a replay.
