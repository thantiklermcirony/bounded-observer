# Reproduce R275

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R275. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/from-inside-2026-12-17/formal) with dependencies present for the Lean replay. Keep the sibling one-law formal project in its original relative position in the repository. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build FromInside.FromTheLaw
lake env python -B /absolute/path/to/Inside-R275/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs six calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

| Source | Evidence | Limits |
|---|---|---|
| [Record.lean](Record.lean) | [27 dependency reports](Record-log.txt) | Abstract norm and derivative bounds, scalar estimates, discrete forecast and the published web port identity |
| [screen.py](screen.py) | [384 numerical cases, 512 repeat checks](screen.txt) | Contractions and three-branch maps, including finite-precision controls |
| [pairs.py](pairs.py) | [Critical cases and rational counterexamples](pairs.txt) | Exact polynomial arithmetic and floating-point matrix exponentials |
| [counts.py](counts.py) | [240 simulated confidence intervals](counts.txt) | Ideal multinomial sampling, no hardware |
| [ports.py](ports.py) | [150 reversible devices and two completions](ports.txt) | Numerical validation of the dimension weighting |
| [normal.py](normal.py) | [40 cases at six times and controls](normal.txt) | Numerical checks of [the witness proof](Witness.md) |
| [cutoff.py](cutoff.py) | [Integer tests and independent recurrences](cutoff.txt) | Tests of [the paper theorem](Cutoff.md), no noise bound |

The compiler output lists the dependencies of each new named statement. Lean uses the released definitions for **edge_estimate**, **loop_turn**, **port_sum**, **other_ports** and **reversible_port**. The estimates **finite_from_derivative** and **finite_screen** assume their stated analytic or norm hypotheses. The concrete trace inequalities, matrix Taylor remainder, probability model, statistical coverage argument, geometry, sharp examples, identification results and the hardware interpretation have paper arguments or calculations. They have no complete Lean formalization here. No theorem certifies a physical apparatus.

The [optical note](Optical.md) summarizes a separately replayed private supplement. Its source files are excluded from this archive. The current study uses no human or astronomical observations. The references identify relevant prior work without asserting priority.
