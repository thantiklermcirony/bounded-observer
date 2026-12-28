# Reproduce the study

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Programme overview](Overview.md)

Use a fresh extraction with Python assertions enabled. The following commands assume the study folder as the working directory except for the final command.

* **python -B verify.py --portable** checks file hashes, local links, equation delimiters, theorem names and recorded axiom lists.
* **python -B verify.py** also reruns the eight numerical reports. Tested with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Textual comparison can be sensitive to floating-point libraries. The verifier sets the BLAS and OpenMP thread counts to one in its child processes.
* **python -B verify.py --browser PATH** adds [offline browser checks](check_view.py) with an installed Chromium executable at PATH. Requires Playwright Python. Set BROWSER_PYTHON to use an alternate interpreter for this test.
* **lake env python -B PATH/verify.py --lean** from a Mathlib project also compiles all four files with warnings treated as errors. Substitute the extracted study path for PATH. The reference environment uses Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e.

## Formal coverage

| Source and compiler report | Statements | Coverage |
|---|---:|---|
| [Return](Return.lean) · [log](Return-log.txt) | 9 | Real finite moment identity, lower bound, equality and equal counts for aligned circular coordinates |
| [Memory](Memory.lean) · [log](Memory-log.txt) | 10 | Operator expansion, centered square and polarization from complete encoding ranges and scalar blocks |
| [Clock](Clock.lean) · [log](Clock-log.txt) | 13 | Swap average, centered block square, trace condition and exact alternative for two-by-two blocks |
| [Dual](Dual.lean) · [log](Dual-log.txt) | 11 | Multipath interference bound and equality construction |

These are 43 supporting statements. No claim of a complete formal proof is made. The physical model, reduction to a trace probe, error correction premise, interpolation argument, alias theorem, optimal encoding, weak limit and experimental interpretation use written arguments. The compiler logs record dependencies on standard axioms. Portable verification checks the saved logs. Only recompilation runs Lean.

## Numerical coverage

| Source and report | Scope |
|---|---|
| [returns.py](returns.py) · [output](returns.txt) | Recover a quadratic form from simulated joint probabilities, check unseen controls, stability, aliases, rest cycles and nonlinear impostors |
| [alias.py](alias.py) · [output](alias.txt) | 1,000 exact finite multisets, a triangle of phases and the two-time-grid ambiguity |
| [grid.py](grid.py) · [output](grid.txt) | Periodic recovery at known range and a longer-range alternative |
| [current.py](current.py) · [output](current.txt) | Six networks, three directions, three strengths per setting. [meshes.py](meshes.py) is retained from R336 |
| [optimal.py](optimal.py) · [output](optimal.txt) | Fixed basis, 5,000 random factorizations, unknown sequences and direction ambiguity |
| [pair.py](pair.py) · [output](pair.txt) | 512 random block generators, transition probabilities and alias controls |
| [seam.py](seam.py) · [output](seam.txt) | Preparation depth, modular registers and distinguishability |
| [stability.py](stability.py) · [output](stability.txt) | Exact interval calculations for 450 offsets and coupled spectra on small grids |
| [check_view.py](check_view.py) · [output](view.txt) | 70 cases over two modes and seven screen widths in an offline browser |

These are synthetic checks. They verify neither measured dynamics in nature nor historical priority. Repeated calculations by software and assistants in one project are not independent scientific review.
