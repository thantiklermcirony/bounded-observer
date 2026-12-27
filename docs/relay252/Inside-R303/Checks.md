[Reading edition](../README.md) · [R303 overview](../R303.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R303/Checks.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R303/index.html)

# Reproduce R303

[Guide](README.md) · [Inventory](../../../papers/relay-2026-12-28/Inside-R303/SHA256SUMS.txt) · [Verifier](../../../papers/relay-2026-12-28/Inside-R303/verify.py) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R303/index.html)

Extract the ZIP to a fresh directory and work inside Inside-R303. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0 and mpmath 1.3.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. Record.lean imports only Mathlib. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R303/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs seven calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

The [32 Lean statements](../../../papers/relay-2026-12-28/Inside-R303/Record.lean) and their [dependency reports](../../../papers/relay-2026-12-28/Inside-R303/Record-log.txt) cover selected finite sums and inequalities, including normalization, exceptional probability, mean bounds, a normalized projection estimate, binary orthogonality, phase visibility arithmetic, two decision error bounds, signed merging, support counts, block contraction arithmetic and preservation of equal-number terms. The channel constructions, spectral and concentration results, integer error analysis and stochastic limits are arguments on paper. Lean does not certify those proofs end to end.

| Check | Source | Saved output |
|---|---|---|
| Integer beat matrices, branch likelihoods and signs of information changes using high-precision logs | [reader.py](../../../papers/relay-2026-12-28/Inside-R303/reader.py) | [Single switch](../../../papers/relay-2026-12-28/Inside-R303/reader.txt) |
| Integer inverse certificates, fixed-point effects and recovery bounds through one 192-beat block | [pair.py](../../../papers/relay-2026-12-28/Inside-R303/pair.py) | [All lengths](../../../papers/relay-2026-12-28/Inside-R303/pair.txt) |
| Adaptive transcripts on all number blocks through eight packets and exact fresh-reference fractions | [counter.py](../../../papers/relay-2026-12-28/Inside-R303/counter.py) | [Counter](../../../papers/relay-2026-12-28/Inside-R303/counter.txt) |
| Explicit readable codes, count information and evaluation of random-basis bounds | [adaptive.py](../../../papers/relay-2026-12-28/Inside-R303/adaptive.py) | [Contrast](../../../papers/relay-2026-12-28/Inside-R303/adaptive.txt) |
| Floating-point replay of the 14 selected history rules | [policy.py](../../../papers/relay-2026-12-28/Inside-R303/policy.py) | [Multiple switches](../../../papers/relay-2026-12-28/Inside-R303/policy.txt) |
| Integer bin enclosures for expected cumulative rewards and numerical evaluation of the asymptotic coefficients | [size.py](../../../papers/relay-2026-12-28/Inside-R303/size.py) | [Size](../../../papers/relay-2026-12-28/Inside-R303/size.txt) |
| Signed prefix merges and a separate 48-beat integer empty-stream calculation | [perfect.py](../../../papers/relay-2026-12-28/Inside-R303/perfect.py) | [Memory](../../../papers/relay-2026-12-28/Inside-R303/perfect.txt) |

The optional full search ran separately. Use python -B policy.py --scan and compare the [search log](../../../papers/relay-2026-12-28/Inside-R303/scan.txt). Its continuous-angle comparison is numerical. The default replay runs the frozen policy only. In pair.py the numerical inverse proposes integers for a subsequent integer check. Its last reported Frobenius ceiling may depend on the solver, while the verified inequality is independent of the proposal.

The [interactive data](../../../papers/relay-2026-12-28/Inside-R303/chart.py) include the full 32-setting single-switch scan. Browser replay checks all stored values, all four controls and the presets. The first panel uses upper bounds derived from the integer certificate. The other panels have different input models as indicated on the page. The archive is readable offline. The specified local software and dependencies are needed for replay.
