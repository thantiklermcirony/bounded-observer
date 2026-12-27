# Reproduce R278

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R278. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5, SciPy 1.17.0, CVXPY 1.7.5, Clarabel 0.11.1, SCS 3.2.11 and SymPy 1.14.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/from-inside-2026-12-17/formal) with dependencies present for the Lean replay. Keep the sibling one-law formal project in its original relative position in the repository. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R278/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs nine calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

| Source | Scope |
|---|---|
| [Record.lean](Record.lean) | [23 Lean results](Record-log.txt) on code compression, response budgets, optimization steps, golden frame identities. Imports Mathlib. |
| [overlap.py](overlap.py) | [Joint tables and order tests](overlap.txt), with detailed proofs in the source notes |
| [fixed.py](fixed.py) | [51 encodings](fixed.txt) and reference comparisons |
| [two.py](two.py) | [151 implemented decoders](two.txt) facing two earlier choices |
| [sphere.py](sphere.py) | [520 rotations](sphere.txt), decoder construction and 13,000 comparisons to other strengths |
| [frames.py](frames.py) | [Exact fourth moments](frames.txt) plus numerical tests of the averaging and reconstruction |
| [symbol.py](symbol.py) | [Exact complex matrix calculations](symbol.txt) verifying partial traces, column orthogonality and dimensions |
| [noisy.py](noisy.py) | [Small solver](noisy.txt) with imperfect untouched checks using Clarabel |
| [free.py](free.py) | [Independent solver](free.txt) with the larger channel matrix using SCS, 23 comparisons |
| [finite.py](finite.py) | [Conservative finite-count check](finite.txt) with two synthetic datasets |
| [bell.py](bell.py) and [chart.py](chart.py) | Shared definitions, Kraus conversion and regeneration of the [interactive experiment](index.html) |

An earlier exploratory direct solve using Clarabel raised a precision warning. The saved large-model run uses SCS and requires optimal status, constraint residuals below 0.000002 and objective agreement to that tolerance. The reduced solver checks its own feasibility. In both cases the solver outputs are numerical evidence. The tables in the papers are rounded.

The formal checks are parts of the argument. They cover the compression inequality, diagonal branch square, preservation of inner products, the reduced scalar budgets, selected optimization steps, the orthogonal frame and the quartic polynomial. The channel reduction, universal attainment, representation argument, correspondence with a possible physical apparatus and statistical interpretation are not formalized end to end. No collaborator drafts, third-party simulations or physical measurements are included.
