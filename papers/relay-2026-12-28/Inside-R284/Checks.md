# Reproduce R284

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R284. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/from-inside-2026-12-17/formal) with dependencies present for the Lean replay. Keep the sibling one-law formal project in its original relative position in the repository. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R284/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs seven calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

| Source | Saved check | Scope |
|---|---|---|
| [bound.py](bound.py) | [Results](bound.txt) | Integer path counts, reflection floor, parallel plans, lower bound via a stationary sine profile |
| [globaltest.py](globaltest.py) | [Results](globaltest.txt) | Finite thresholds, fixed-endpoint preparations, independent spectral check and small random-unitary samples |
| [gaps.py](gaps.py) and [ports.py](ports.py) | [Results](gaps.txt) | Full two-site measurement, triplet sectors through six sites, all matchings at four and six |
| [chain.py](chain.py) | [Results](chain.txt) | One-state-per-level chains, two asymptotic regimes, count variance and clamped beam limit |
| [history.py](history.py) | [Results](history.txt) | Periodic source with an extra memory, complete two-site counts and trace distance |
| [longer.py](longer.py) | [Results](longer.txt) | Every count word, stationary law and memory Gram check in nine cases through four outputs |
| [probe.py](probe.py) | [Results](probe.txt) | Full 256-dimensional cut test and exact finite decision plans with noise and loss |
| [chart.py](chart.py) | [Demonstration](index.html) | Independent forward recurrence for each width and horizon, verified screen values and layouts in browser mode |

The opening documentation in chain.py, history.py and probe.py is part of the proof record. It contains the endpoint estimates, hidden memory induction and full occupation sectors. The small Haar samples check typical computations, with a fixed seed and explicit tolerances. The spectral claim uses the dimension proof in Horizon.md. The first-order limits in history.py are statements for sufficiently large sizes. The code tests sign and feasibility directly at the stated finite sizes.

## Scope of formal verification

[Record.lean](Record.lean) gives 40 selected finite certificates with individual [dependency reports](Record-log.txt). These cover reflection products and endpoint bookkeeping, adjacent weights, scalar consequences of coupling, the incident-square bound in real coordinates, the parallel moment and error inequalities, stationary drift, the calibration update, a memory Gram identity, the count-ray projection bound, and steps of the passive and asymptotic bounds.

The spectral constructions, quantum realization, complete coupling and infinite limits are written proofs. The compiler has not checked their entire chain, optimality in nature, or the full Bounded Observer programme. The local quantum example uses no external experimental data. The neighboring R283 edition has SHA-256 47cad1f1ef4c2b6aa28870f831cddcf5fc3251054baa6e2770661f81d6ac8b29. The local two-setting matrix replay is adapted from its pairs.py. This archive runs independently.
