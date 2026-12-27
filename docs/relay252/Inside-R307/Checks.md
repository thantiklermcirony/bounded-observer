[Reading edition](../README.md) · [R307 overview](../R307.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R307/Checks.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R307/index.html)

# Reproduce R307

[Guide](README.md) · [Inventory](../../../papers/relay-2026-12-28/Inside-R307/SHA256SUMS.txt) · [Verifier](../../../papers/relay-2026-12-28/Inside-R307/verify.py) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R307/index.html)

Extract the ZIP to a fresh directory and work inside Inside-R307. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. Record.lean imports only Mathlib. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R307/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs nine calculation scripts, including both witness modes, and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

[30 Lean statements](../../../papers/relay-2026-12-28/Inside-R307/Record.lean) with [dependency reports](../../../papers/relay-2026-12-28/Inside-R307/Record-log.txt) check the weighted cutoff, Cauchy and purity bounds, occupation and angular comparisons, partial pointer constraints and supporting operator algebra. They do not formalize the full random-state theorem, the optimizer, the matrix error proofs, the physical model or the theory as a whole. The count includes intermediate steps.

| Script | Type of check | Replay |
|---|---|---|
| [Spectrum](../../../papers/relay-2026-12-28/Inside-R307/spectrum.py) | Matrix check of the compressions and best encodings | [Results](../../../papers/relay-2026-12-28/Inside-R307/spectrum.txt) |
| [Haar](../../../papers/relay-2026-12-28/Inside-R307/haar.py) | Rational Laguerre sum, series and concentration bounds | [Table](../../../papers/relay-2026-12-28/Inside-R307/haar.txt) |
| [Partial transpose](../../../papers/relay-2026-12-28/Inside-R307/ppt.py) | Exact moments through degree eight, Sturm and cap bounds | [Log](../../../papers/relay-2026-12-28/Inside-R307/ppt.txt) |
| [Witnesses](../../../papers/relay-2026-12-28/Inside-R307/witness.py) | Integer upper and lower bounds for named states | [Default](../../../papers/relay-2026-12-28/Inside-R307/witness.txt) and [all placements](../../../papers/relay-2026-12-28/Inside-R307/witness-full.txt) |
| [Partners](../../../papers/relay-2026-12-28/Inside-R307/partners.py) | Numerical checks of projector identities and polynomial probes | [Results](../../../papers/relay-2026-12-28/Inside-R307/partners.txt) |
| [Pointers](../../../papers/relay-2026-12-28/Inside-R307/bridge.py) | Numerical examples of exact algebra and the accessible subspaces | [Results](../../../papers/relay-2026-12-28/Inside-R307/bridge.txt) |
| [Source](../../../papers/relay-2026-12-28/Inside-R307/ring.py) | R306 integer beats and reference reader calculations | [Log](../../../papers/relay-2026-12-28/Inside-R307/ring.txt) |
| [Effects](../../../papers/relay-2026-12-28/Inside-R307/effect.py) | R306 integer products and propagation | [Log](../../../papers/relay-2026-12-28/Inside-R307/effect.txt) |
| [Light](../../../papers/relay-2026-12-28/Inside-R307/light.py) | Checked integer enclosures after floating-point searches | [Intervals](../../../papers/relay-2026-12-28/Inside-R307/light.txt) |

The last calculation imports the preceding two modules. The [early effects note](Effect.md) concerns the first eight packets. The [full source calculation](Light.md) supplies its own later-packet propagation, residual checks and error bounds. The full witness replay uses the --all flag. State coordinates depend on the NumPy stream, with the input digest printed in both logs. The floating-point examples alone certify no numerical enclosure.

The [page](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R307/index.html) reads data embedded by [chart.py](../../../papers/relay-2026-12-28/Inside-R307/chart.py) from the checked logs. Browser testing compares every held count and preparation, all five views of the source and 76 values of the first reader's Bell probability at four widths. None of the readings are physical experimental data.
