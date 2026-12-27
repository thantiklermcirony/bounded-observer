# Reproduce R304

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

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

The [30 Lean statements](Record.lean) and their [dependency reports](Record-log.txt) verify the algebra of two reflections for linear maps, the kernel and scalar steps of the converse, several arithmetic and perturbation bounds, disjointness of the stage labels for every padded length, the projection of the delivered record and a hidden-label control. The maps' adjoint conditions, the rank and spectral reductions, the physical interpretations, the integer error accounting and the analytic bounds are written arguments. There is no claim of a single Lean proof of the papers.

| Replay | Method | Saved result |
|---|---|---|
| [Threshold](threshold.py) | Integer products test rational Cholesky, Rayleigh and inverse proposals. See [Inputs](Inputs.md) for the error accounting. | [Intervals](threshold.txt) |
| [Complete transfer](direct.py) | Independent floating-point calculation on all 70 columns in the weight-four space with actual reverse swaps | [Norm checks](direct.txt) |
| [Clock](clockwork.py) | Exact weight envelopes and binomial tails, numerical chain dynamics and an endpoint fold with two labels | [Readiness](clockwork.txt) |
| [Proposed tests](test.py) | Two-path matrix calculation, exact binomial comparisons and an incorrect relabeling | [Probabilities](test.txt) |
| [Absorber](absorb.py) | Integer checks of spectral witnesses that imply late support ranks | [Capacity](absorb.txt) |
| [Drift](drift.py) | Integer early histories and rational tail estimates with numerical phase examples | [Slip budget](drift.txt) |
| [Retention](latch.py) | Rational upper and lower enclosures | [Latch](latch.txt) |
| [Earlier tail](survival.py) | R303 backward effects, copied for a standalone replay | [Nonempty bound](survival.txt) |
| [Earlier optimization](extreme.py) | R89 example, rational trigonometric bounds, finite differences | [Interval](extreme.txt) |

The numerical clock replay does not exponentiate a 510,048-dimensional matrix. It checks the reduced generator and samples of the folding identity. [Clock](Clock.md) proves the invariant-subspace reduction, and the full packet replay verifies that each stage stays inside its required charge envelope. [The offline page](index.html) uses [these data](chart.py). The browser checks all transfer lengths, all clock settings, each plotted time and the phase and tagging controls at four widths. The multiple-file Python imports in this directory are local. No external data or network requests are required.
