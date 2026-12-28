# Reproducing R353

[Guide](README.md) · [Paper](Inside.pdf) · [Source](Inside.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Extract the full study archive. Keep the seventeen reference directories beside Inside-R353. Use assertions. The verifier checks the manifest, archive references, local links, formal declarations, logged dependencies and selected executions. The recorded environment is Python 3.11.9 with NumPy 2.3.3 and SciPy 1.16.2. Numerical text is compared directly after stripping outer whitespace. Library differences may change last digits.

| Command from Inside-R353 unless specified | What it runs |
|---|---|
| **python -B verify.py --portable** | Eight standard-library calculations. |
| **python -B verify.py** | All ten calculation reports, including the two matrix studies. |
| **python -B verify.py --browser PATH** | Also use Playwright with a Chromium executable at PATH. BROWSER_PYTHON can point to an interpreter containing Playwright. [Viewer test](check_view.py) · [Output](view.txt) |
| **lake env python -B PATH/verify.py --lean** | From the [reference Lean project](https://github.com/thantiklermcirony/bounded-observer/tree/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/formal), replace PATH with the absolute Inside-R353 directory. First build InsideKernel.Law with Lake. Recompile the five study files in dependency order with warnings treated as errors. |

The reference project uses Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The formal reference, its dependencies, Python libraries and browser are external to the archive. For an offline replay install those first. The portable check requires only Python. It inspects saved Lean reports without recompiling them.

## What is formal

These five modules give 156 named theorems, including supporting lemmas. Each has a recorded axiom report. The verifier matches all names and accepts only the ordinary logical dependencies propext, Classical.choice and Quot.sound or a subset. Run the Lean command to rebuild. The names below are in dependency order.

| Source and log | Count | Scope |
|---|---:|---|
| [Echo](Echo.lean) · [Log](Echo-log.txt) | 14 | Return differences, interference, pointer identity and factorization in the operator algebra. |
| [Change](Change.lean) · [Log](Change-log.txt) | 49 | Two-path bound, full versus restricted support, measured return and tracial calibration identities. |
| [Synthesis](Synthesis.lean) · [Log](Synthesis-log.txt) | 24 | The founding law plus scalar tests on two words. Equality is equivalent to exchanged anticommuting signs. At equality the sides have equal rank and middle branches have identical outputs with arbitrary finite references. |
| [Order](Order.lean) · [Log](Order-log.txt) | 35 | All finite histories, adjacent swaps, exact signs, equality of maps and agreement-count effects. |
| [Choice](Choice.lean) · [Log](Choice-log.txt) | 34 | Uniform register, controlled hit, overlap tradeoff and two numerical one-launch bounds. |

The choice of tensor basis, analytic stability estimate, graphs, physical protocols, trial counts, statistical bounds across launches, reversible memory, clocks and mode claims include written proofs outside Lean. A successful proof check establishes implications under premises. It cannot verify a laboratory, a universal dynamics or the use of the same ideal preparation on different occasions.

## Calculations

| Study | Code and exact replay text |
|---|---|
| Small layer classification | [networks.py](networks.py) · [Output](networks.txt) |
| Clock outputs and visibility | [clocks.py](clocks.py) · [Output](clocks.txt) |
| Exact histories and bit budgets | [types_check.py](types_check.py) · [Output](types_check.txt) |
| Reversible storage | [record.py](record.py) · [Output](record.txt) |
| Transport and the counterexample | [reach.py](reach.py) · [Output](reach.txt) |
| Deadline and precision | [budget.py](budget.py) · [Output](budget.txt) |
| Trial counts | [calibration.py](calibration.py) · [Output](calibration.txt) |
| Mode response and failure | [modes.py](modes.py) · [Output](modes.txt) |
| Incidence wave and copied settings | [book.py](book.py) · [Output](book.txt) |
| Factorization, timing, pointer and grade obstruction | [steady.py](steady.py) · [Output](steady.txt) |

The two final calculations use NumPy. The last uses SciPy and imports the exact layer enumeration. Numerical tests use synthetic examples. No external downloads or private paths are used by the calculations.
