[Reading edition](../README.md) · [R304 overview](../R304.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R304/Checks.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R304/index.html)

# Reproduce R304

[Guide](README.md) · [Inventory](../../../papers/relay-2026-12-28/Inside-R304/SHA256SUMS.txt) · [Verifier](../../../papers/relay-2026-12-28/Inside-R304/verify.py) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R304/index.html)

Extract the ZIP to a fresh directory and work inside Inside-R304. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. Record.lean imports only Mathlib. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R304/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs nine calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

The [30 Lean statements](../../../papers/relay-2026-12-28/Inside-R304/Record.lean) and their [dependency reports](../../../papers/relay-2026-12-28/Inside-R304/Record-log.txt) verify the algebra of two reflections for linear maps, the kernel and scalar steps of the converse, several arithmetic and perturbation bounds, disjointness of the stage labels for every padded length, the projection of the delivered record and a hidden-label control. The maps' adjoint conditions, the rank and spectral reductions, the physical interpretations, the integer error accounting and the analytic bounds are written arguments. There is no claim of a single Lean proof of the papers.

| Replay | Method | Saved result |
|---|---|---|
| [Threshold](../../../papers/relay-2026-12-28/Inside-R304/threshold.py) | Integer products test rational Cholesky, Rayleigh and inverse proposals. See [Inputs](Inputs.md) for the error accounting. | [Intervals](../../../papers/relay-2026-12-28/Inside-R304/threshold.txt) |
| [Complete transfer](../../../papers/relay-2026-12-28/Inside-R304/direct.py) | Independent floating-point calculation on all 70 columns in the weight-four space with actual reverse swaps | [Norm checks](../../../papers/relay-2026-12-28/Inside-R304/direct.txt) |
| [Clock](../../../papers/relay-2026-12-28/Inside-R304/clockwork.py) | Exact weight envelopes and binomial tails, numerical chain dynamics and an endpoint fold with two labels | [Readiness](../../../papers/relay-2026-12-28/Inside-R304/clockwork.txt) |
| [Proposed tests](../../../papers/relay-2026-12-28/Inside-R304/test.py) | Two-path matrix calculation, exact binomial comparisons and an incorrect relabeling | [Probabilities](../../../papers/relay-2026-12-28/Inside-R304/test.txt) |
| [Absorber](../../../papers/relay-2026-12-28/Inside-R304/absorb.py) | Integer checks of spectral witnesses that imply late support ranks | [Capacity](../../../papers/relay-2026-12-28/Inside-R304/absorb.txt) |
| [Drift](../../../papers/relay-2026-12-28/Inside-R304/drift.py) | Integer early histories and rational tail estimates with numerical phase examples | [Slip budget](../../../papers/relay-2026-12-28/Inside-R304/drift.txt) |
| [Retention](../../../papers/relay-2026-12-28/Inside-R304/latch.py) | Rational upper and lower enclosures | [Latch](../../../papers/relay-2026-12-28/Inside-R304/latch.txt) |
| [Earlier tail](../../../papers/relay-2026-12-28/Inside-R304/survival.py) | R303 backward effects, copied for a standalone replay | [Nonempty bound](../../../papers/relay-2026-12-28/Inside-R304/survival.txt) |
| [Earlier optimization](../../../papers/relay-2026-12-28/Inside-R304/extreme.py) | R89 example, rational trigonometric bounds, finite differences | [Interval](../../../papers/relay-2026-12-28/Inside-R304/extreme.txt) |

The numerical clock replay does not exponentiate a 510,048-dimensional matrix. It checks the reduced generator and samples of the folding identity. [Clock](Clock.md) proves the invariant-subspace reduction, and the full packet replay verifies that each stage stays inside its required charge envelope. [The offline page](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R304/index.html) uses [these data](../../../papers/relay-2026-12-28/Inside-R304/chart.py). The browser checks all transfer lengths, all clock settings, each plotted time and the phase and tagging controls at four widths. The multiple-file Python imports in this directory are local. No external data or network requests are required.
