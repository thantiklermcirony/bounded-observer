[Reading edition](../README.md) · [R308 overview](../R308.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R308/Checks.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R308/index.html)

# Reproduce R308

[Guide](README.md) · [Inventory](../../../papers/relay-2026-12-28/Inside-R308/SHA256SUMS.txt) · [Verifier](../../../papers/relay-2026-12-28/Inside-R308/verify.py) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R308/index.html)

Extract the ZIP to a fresh directory and work inside Inside-R308. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. Record.lean imports only Mathlib. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R308/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs eight calculation scripts, including both circuit verification modes, and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

[31 Lean statements](../../../papers/relay-2026-12-28/Inside-R308/Record.lean) with [dependency reports](../../../papers/relay-2026-12-28/Inside-R308/Record-log.txt) cover bracket cancellation, three successive projections, accumulated deviation, signal and Bell inequalities, the three-pole numerator and slope, selected resource bounds, sector kinematics and numerical error margins. These are supporting steps. The full Fock-space, spectral, information-theoretic, geometric and arithmetic error arguments remain written proofs. The calculations here test specific mathematical models. No detector data were acquired.

| Script | Type of check | Replay |
|---|---|---|
| [Receiver](../../../papers/relay-2026-12-28/Inside-R308/receiver.py) | Direct exterior powers, all three Pauli contrasts, matched readout on a populated ring | [Results](../../../papers/relay-2026-12-28/Inside-R308/receiver.txt) |
| [Timing](../../../papers/relay-2026-12-28/Inside-R308/ring.py) | Fixed-point integer matrix powers and rational root intervals, with [error proof](Timing.md) | [Crossings](../../../papers/relay-2026-12-28/Inside-R308/ring.txt) |
| [Incoming modes](../../../papers/relay-2026-12-28/Inside-R308/inbound.py) | Numerical integrals of a conditional Bose weight | [Coefficients](../../../papers/relay-2026-12-28/Inside-R308/inbound.txt) |
| [Returning carrier](../../../papers/relay-2026-12-28/Inside-R308/feedback.py) | Direct partial traces with three different tag choices | [Distances](../../../papers/relay-2026-12-28/Inside-R308/feedback.txt) |
| [Mixing](../../../papers/relay-2026-12-28/Inside-R308/mix.py) | Symmetric control, propagation and purity examples | [Results](../../../papers/relay-2026-12-28/Inside-R308/mix.txt) |
| [Cost](../../../papers/relay-2026-12-28/Inside-R308/tight.py) | Exact integer weights, ranks and common decoder sizes | [Results](../../../papers/relay-2026-12-28/Inside-R308/tight.txt) |
| [Crowd](../../../papers/relay-2026-12-28/Inside-R308/crowd.py) | Linear construction, three fixed circuits, grid purity checks | [Table](../../../papers/relay-2026-12-28/Inside-R308/crowd.txt) |
| [Preparation](../../../papers/relay-2026-12-28/Inside-R308/cert.py) | Exact QR error bound and full replay of all seven-site selections | [Checks](../../../papers/relay-2026-12-28/Inside-R308/cert.txt) and [full sweep](../../../papers/relay-2026-12-28/Inside-R308/cert-full.txt) |

The full preparation sweep uses the --full option. The [gate enclosure](Cert.md) requires ordinary binary64 operations on exact small integers in the grid scan. No GPU or reduced precision is used. The [interactive experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R308/index.html) embeds [page data](../../../papers/relay-2026-12-28/Inside-R308/chart.py). The browser test exercises 133 timeline snapshots, every route, all selectable fresh memory budgets and four widths. Printed percentages and the chart are rounded. The curves join computed samples at irregular intervals.
