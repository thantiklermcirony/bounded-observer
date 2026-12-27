[Reading edition](../README.md) · [R306 overview](../R306.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R306/Checks.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R306/index.html)

# Reproduce R306

[Guide](README.md) · [Inventory](../../../papers/relay-2026-12-28/Inside-R306/SHA256SUMS.txt) · [Verifier](../../../papers/relay-2026-12-28/Inside-R306/verify.py) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R306/index.html)

Extract the ZIP to a fresh directory and work inside Inside-R306. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. Record.lean imports only Mathlib. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R306/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs twelve calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

The [36 Lean statements](../../../papers/relay-2026-12-28/Inside-R306/Record.lean) and [dependency reports](../../../papers/relay-2026-12-28/Inside-R306/Record-log.txt) cover normalization, subset averaging, linear decisions, threshold and finite-gain inequalities, phase cancellation under permutation and the pair-test arithmetic. The Hilbert-space, minimax, control, entropy, numerical-error and physical arguments include paper proofs outside Lean. No full formalization of any physical theory is asserted.

| Test | Evidence | Replay |
|---|---|---|
| [Fragment law](../../../papers/relay-2026-12-28/Inside-R306/charge.py) | Exact adjacent charge comparisons, word enumeration, numerical partial traces | [Counts](../../../papers/relay-2026-12-28/Inside-R306/charge.txt) |
| [Phase control](../../../papers/relay-2026-12-28/Inside-R306/phase.py) | Exact subset residues, numerical discrimination, pair tests and spin gaps | [Probabilities](../../../papers/relay-2026-12-28/Inside-R306/phase.txt) |
| [One hidden site](../../../papers/relay-2026-12-28/Inside-R306/boundary.py) | Refined integer spectral, support and finite margin checks | [Threshold](../../../papers/relay-2026-12-28/Inside-R306/boundary.txt) |
| [Eight times with partial access](../../../papers/relay-2026-12-28/Inside-R306/joint.py) | Integer witness products for 15 time and count pairs | [Score](../../../papers/relay-2026-12-28/Inside-R306/joint.txt) |
| [Receipt](../../../papers/relay-2026-12-28/Inside-R306/flag.py) | Integer lower and upper witnesses for a decoder without the receipt | [Switch](../../../papers/relay-2026-12-28/Inside-R306/flag.txt) |
| [Reachable controls](../../../papers/relay-2026-12-28/Inside-R306/dynamics.py) | Two-qubit, compressed and instrument examples, numerical | [Values](../../../papers/relay-2026-12-28/Inside-R306/dynamics.txt) |
| [Use over time](../../../papers/relay-2026-12-28/Inside-R306/repeat.py) | Timing entropy, support and finite word costs | [Rates](../../../papers/relay-2026-12-28/Inside-R306/repeat.txt) |
| [Effects](../../../papers/relay-2026-12-28/Inside-R306/effect.py) | Integer propagation for the first eight counts | [Traces](../../../papers/relay-2026-12-28/Inside-R306/effect.txt) |
| [Body](../../../papers/relay-2026-12-28/Inside-R306/ring.py) | Integer silent-block and R305 label checks | [Values](../../../papers/relay-2026-12-28/Inside-R306/ring.txt) |
| [Scan](../../../papers/relay-2026-12-28/Inside-R306/delay.py) | Independent floating-point effect calculation and reference timing scan | [Table](../../../papers/relay-2026-12-28/Inside-R306/delay.txt) |
| [Independent timing](../../../papers/relay-2026-12-28/Inside-R306/game.py) | R305 independent recovery and adversarial witnesses | [Bounds](../../../papers/relay-2026-12-28/Inside-R306/game.txt) |
| [Public receipt](../../../papers/relay-2026-12-28/Inside-R306/threshold.py) | R305 public flag comparison | [Bounds](../../../papers/relay-2026-12-28/Inside-R306/threshold.txt) |

The last five scripts are local copies of R305 support calculations. Their internal comments retain earlier paper names. See [model](Model.md), [effect error](Effect.md), [boundary](Boundary.md), [joint witnesses](Joint.md) and [receipt proof](Flag.md) for the parts used here. Some calculations optimize floating-point proposals. Integer residuals checked after the search, together with the paper bounds, carry the stated enclosures. A changed numerical library may need different proposals. The displays and exploratory scans alone certify no interval.

[Interactive page](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R306/index.html) and [data generator](../../../papers/relay-2026-12-28/Inside-R306/chart.py) use no network. The browser audit exercises every combination of the two fragment sliders, all three state preparations, all pair-test trial counts and the complete public and hidden receipt grid at four widths. Percentages are rounded. The 14-site drawing indicates access only and the first panel assumes the symmetric preparation. The four-site panel describes a different experiment.
