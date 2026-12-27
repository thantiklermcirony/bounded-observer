# Reproduce R296

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R296. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5, SciPy 1.17.0 and SymPy 1.14.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. Build InsideKernel.Law first with lake build InsideKernel.Law. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R296/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs four calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

The 32 [declarations](Record.lean) with [saved dependencies](Record-log.txt) formalize the additive cut and its uniqueness, the matrix inequality, continuity in trace loss and equality of actions at equal time under the stated premises. The result ordered_law imports the one-law equivalence. No formal claim is made for the other papers or the later sections of Time.

| Calculation | Source | Saved result |
|---|---|---|
| Noncommuting comparisons, sharp threshold and timing errors | [timing.py](timing.py) | [Results](timing.txt) |
| Preparation threshold by rational bounds and five-level checks | [ready.py](ready.py) | [Results](ready.txt) |
| Finite Fourier clock and width grid | [grid.py](grid.py) | [Results](grid.txt) |
| Moving log and stationary comparison | [clock.py](clock.py) | [Results](clock.txt) |

[Chart values](chart.py) use the ideal schedule and the conservative finite residual bound at trace loss cap one. The page samples 201 preparation allowances and five repeat counts. Its numerical checks test the implementation. Proofs for continuous parameters are given separately. The local tests use no experimental data.
