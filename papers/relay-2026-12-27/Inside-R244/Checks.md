# Reproduce R244

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R244. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and SymPy 1.14.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R244/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs seven calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

[Record.lean](Record.lean) contains 25 theorems. [Record-log.txt](Record-log.txt) lists their dependencies. The verifier allows only propext, Classical.choice and Quot.sound in those reports. R244 uses the pinned formal environment. Its new results concern the listed models. No field dynamics follow merely by importing the earlier exchange law.

| Formal results | Included scope |
|---|---|
| one_root, gap_sum, one_scale, recover_fraction, full_function | Square identity, identification of all active tensions, recovered weight and recombination for arbitrary functions, given the pressure formulas |
| shear_balance, unforced_ratio, read_order, bounded_inference | Pressure difference, individual calibration and separation under bounded errors |
| commute, divide_once, common_return, isolated_mode | Exact product characterization on a real linear space for any finite list of distinct shifts, and isolation of a mode given a separating map |
| edge_bound, small_path, sparse_loss | Six-site contradiction via rational weighted squares and the last conversion from total variation to a score |
| internal_slope, slope_at_rest, signed_slope, slope_residual | Boundary corrections and phase relations given the variational identities |
| total_action, time_budget, clock_remembers, no_double_reset, focus_sum | Algebraic on-shell action, phase sign, clock implication and cumulative focusing budget |

The analytical reduction, differential equations, smooth existence and sensitivity, spectral completeness, optimal moment problem, field quantization and conversion of unitary tests to six-site inequalities are argued in the text. They are outside the Lean proof. The calculation scripts test consequences and examples. No finite mesh alone certifies a continuum result.

## Calculations

| Paper | Code and output | Coverage |
|---|---|---|
| [Rods](Rods.md) | [echo.py](echo.py) · [log](echo.txt) | Terminal tuning, 12 integrations, constraint, sampled tail and failed linear control |
| [Common](Common.md) | [common.py](common.py) · [log](common.txt) | Exact divisions, varying coefficients, off-design error and sensitivity |
| [Gravity](Gravity.md) | [gravity.py](gravity.py) · [log](gravity.txt) | Clock charge, focusing, separate integration of the rounded profile and rational brackets on optimal cost |
| [Variation](Variation.md) | [variation.py](variation.py) · [log](variation.txt) | Full actions, finite differences, endpoint work, four chronological slots and a failed off-design closure |
| [Pressure](Pressure.md) | [pressure.py](pressure.py) · [log](pressure.txt) | Positive mixtures, identical stress counterexample and hidden polarization term |
| [Dynamics](Dynamics.md) | [dynamics.py](dynamics.py) · [log](dynamics.txt) | Retarded propagation, self-phases, actuator support and wrong profiles |
| [Short](Short.md) | [short.py](short.py) · [log](short.txt) | Rational minors, robust certificate, trial counts, 120 record tests and 276 two-setting counterexamples |

Use the CSV format in [Short §6](Short.md) for simultaneous lower bounds. Trial counts assume independent binary outcomes and separate visibility calibration. No data file from a laboratory is included.

The default replay also regenerates the interactive traces with the --chart flag on echo.py. It checks all 1,692 rounded values embedded in the standalone HTML against the calculation. Opening the page requires no network. Use a fresh extraction so the inventory remains unchanged.
