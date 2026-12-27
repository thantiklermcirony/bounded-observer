[Reading edition](../README.md) · [R299 overview](../R299.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R299/Checks.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R299/index.html)

# Reproduce R299

[Guide](README.md) · [Inventory](../../../papers/relay-2026-12-28/Inside-R299/SHA256SUMS.txt) · [Verifier](../../../papers/relay-2026-12-28/Inside-R299/verify.py) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R299/index.html)

Extract the ZIP to a fresh directory and work inside Inside-R299. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0 and mpmath 1.3.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. Record.lean imports InsideKernel.Law and Mathlib. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R299/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs four calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

The 23 [Lean statements](../../../papers/relay-2026-12-28/Inside-R299/Record.lean) and [dependency report](../../../papers/relay-2026-12-28/Inside-R299/Record-log.txt) cover the trace bound by support rank, the joint recovery bound given the matrix description of the probe and the guessing test, seed normalization and the event bound, the spectral spread inequality for purity including the three-call threshold, and telescoping and capacity arithmetic given the entropy identities. The reduction from a physical interaction to those matrix conditions, the fixed-gate construction for adaptive experiments, quantum entropy identities and the other three papers are analytical arguments. The logs do not certify the full physical model.

| Calculation | Source | Saved result |
|---|---|---|
| Fixed gates, joint guesses, output spectra, entropy, purity and a sampling bound | [record.py](../../../papers/relay-2026-12-28/Inside-R299/record.py) | [Results](../../../papers/relay-2026-12-28/Inside-R299/record.txt) |
| Repeated dephasing with mixed memory and restrictions on the interaction | [mixed.py](../../../papers/relay-2026-12-28/Inside-R299/mixed.py) | [Results](../../../papers/relay-2026-12-28/Inside-R299/mixed.txt) |
| Population tests and exact returns | [sectors.py](../../../papers/relay-2026-12-28/Inside-R299/sectors.py) | [Results](../../../papers/relay-2026-12-28/Inside-R299/sectors.txt) |
| Passive loss, survival and phase constraints | [escape.py](../../../papers/relay-2026-12-28/Inside-R299/escape.py) | [Results](../../../papers/relay-2026-12-28/Inside-R299/escape.txt) |

[Interactive data](../../../papers/relay-2026-12-28/Inside-R299/chart.py) implement the closed formulas in [Record](Record.md). The browser replay checks the embedded table, all 44 length and memory combinations at all 101 slider positions, the presets and the display at four viewport widths. A disabled slider represents a single value. Numerical agreement at finite precision checks the examples. None of the examples is presented as a hardware measurement.
