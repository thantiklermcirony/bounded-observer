# Reproduce R272

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R272. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R272/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs six calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

| Source | Replay |
|---|---|
| [filter.py](filter.py) | [180 mixed checks](filter.txt) and ground-state failure |
| [pulses.py](pulses.py) | [Full many-body two-pulse calculations](pulses.txt) at four to six sites |
| [chain.py](chain.py) | [Rounded 18-site example](chain.txt), temporal alias, delayed link and network ambiguity |
| [counts.py](counts.py) | [Clifford identities and conditional samples](counts.txt) for the strict fit |
| [fit.py](fit.py) | [Joint spectral estimates](fit.txt) with counts, other path sizes and twelve direct evolutions |
| [cert.py](cert.py) | [Finite-sample size bounds](cert.txt) on simulated data |
| [Record.lean](Record.lean) | [16 theorem dependencies](Record-log.txt) with warnings treated as errors |

The formal subset includes linear cancellation, an operator product identity, normalization and error algebra, propagation of exact zeros backward through a nonzero-root recurrence, the recurrence for a finite list of exponential modes, real coefficients and selected moment identities. It does not formalize the free Hamiltonian, the whole spectral inversion, numerical conditioning or physical premises. In particular, a numerical rank threshold has no formal guarantee.

The [interactive results](index.html) use stored simulation data. Its port curves use the free-mode generator at spacing 1.62, with a tilt of 0.61. The selection sliders change the reported sample study below. They do not regenerate random trials. Full replay requires NumPy and SciPy in the listed versions. The scripts use no private files. Sampling totals and near-threshold numerical rank decisions may vary with the platform. The order of the original path was chosen to match the other researcher's local study. No hidden-source files or prior draft are needed.
