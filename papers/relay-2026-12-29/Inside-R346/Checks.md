# Reproducing R346

[Guide](README.md) · [Programme overview](Overview.md) · [File manifest](SHA256SUMS.txt) · [Verifier](verify.py)

Extract the complete archive. Keep Inside-R341 through Inside-R346, Two-copies-R343 and Input-R344 beside one another. This preserves the linked results and their original sources. Avoid changing byte order or line endings. The verifier pins all seven reference folders. Commands run from Inside-R346 unless otherwise stated. Run Python with assertions enabled.

| Command | Coverage |
|---|---|
| **python -B verify.py --portable** | Python 3.11 standard library. Checks file hashes, local links, stored Lean reports and the exact fractional examples. |
| **python -B verify.py** | Also replays the four NumPy studies. Reference Python 3.11.9 and NumPy 2.3.3. |
| **python -B verify.py --browser PATH** | Adds [the offline viewer](index.html) via Playwright using a Chromium executable at PATH. BROWSER_PYTHON can specify a second Python executable. [Test](check_view.py) · [Results](view.txt) |
| **lake env python -B PATH/verify.py --lean** | From the [reference formal project](https://github.com/thantiklermcirony/bounded-observer/tree/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/formal), with Mathlib built, replace PATH by the absolute Inside-R346 directory. Recompile each source with warnings as errors and compare all dependency lines. |

The build used Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The scripts print fixed precision results. Text comparisons strip outer whitespace. Different numerical libraries can affect last-place comparisons.

## Formal coverage

| Source and dependency output | Declarations | Domain |
|---|---:|---|
| [Bounds](Bounds.lean) · [log](Bounds-log.txt) | 8 | Six ordered populations, sharp contrast bounds, zero case, sign implication and examples. |
| [Channels](Channels.lean) · [log](Channels-log.txt) | 12 | Complex two-state propagation from the specified row formulas, stationarity, transfer, interference and work. |
| [Wait](Wait.lean) · [log](Wait-log.txt) | 14 | Real powers of a characteristic value, exact inversion from three rates, uniqueness, a two-rate counterexample and fourth constraint. |
| [Mixture](Mixture.lean) · [log](Mixture-log.txt) | 7 | Per-setting identities, combination, discriminant and unique recovery given the three moment relations. Exact scalar checks for the matched endpoints and halfway distinction. |
| [Meter](Meter.lean) · [log](Meter-log.txt) | 6 | Both gate signs, the four-site instrument and preservation of coherence on each recorded branch. |

All 47 declarations count intermediate results. Portable mode inspects saved dependencies. The Lean replay checks the actual source files. The model reduction, stochastic assumptions, passive interval, local-read reconstruction, thermal inversion, general histories and sampling design include paper arguments outside these formal statements. No claim is made that an entire physical theory has been formalized.

## Independent calculation paths

| Code | Report | What to inspect |
|---|---|---|
| [Exact](exact.py) | [Fractions](exact.txt) | Rational clock examples, 100 mixtures and 128 repetition counts. |
| [Stationary](passive.py) | [States](passive.txt) | Full 16-state evolution, arbitrary stationary and passive preparations, complex degeneracies, charge and temperature controls, nonstationary reversal. |
| [Independent waits](blind.py) | [Results](blind.txt) | Three-rate inference from projected dynamics, 336 cases, withheld fourth probabilities and a failure from shared timing. |
| [Hidden settings](mixture.py) | [Results](mixture.txt) | 240 mixtures, both instruments, the all-count examples, 256 eight-reading histories and site-resolved distinction. |
| [Thermal](thermal.py) | [Results](thermal.txt) | 180 inversions with two readout procedures. |

The spin simulations use the full Hamiltonian and test different reductions. They share the implementation in passive.py. Repeating such calculations cannot substitute for independent experiments or review. The only laboratory plots in the latest two studies belong to [the R345 reanalysis](../Inside-R345/Experiment.md). They do not test these new protocols.
