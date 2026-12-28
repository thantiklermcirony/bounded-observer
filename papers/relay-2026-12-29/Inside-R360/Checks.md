# Reproducing R360

[Guide](README.md) · [Paper](Timing.pdf) · [Source](Paper.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Extract the full study archive. Keep the twenty-five reference directories beside Inside-R360. Use assertions. The verifier checks the manifest, archive references, local links, formal declarations, logged dependencies and selected executions. The recorded environment is Python 3.11.9 with NumPy 2.3.3 and SciPy 1.16.2. Numerical text is compared directly after stripping outer whitespace. Library differences may change last digits.

| Command from Inside-R360 unless specified | What it runs |
|---|---|
| **python -B verify.py --portable** | Four standard-library calculations. |
| **python -B verify.py** | All six calculation reports, including two using NumPy. |
| **python -B verify.py --browser PATH** | Also use Playwright with a Chromium executable at PATH. BROWSER_PYTHON can point to an interpreter containing Playwright. [Viewer test](check_view.py) · [Output](view.txt) |
| **lake env python -B PATH/verify.py --lean** | From the [reference Lean project](https://github.com/thantiklermcirony/bounded-observer/tree/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/formal), replace PATH with the absolute Inside-R360 directory. Recompile the two study files in dependency order with warnings treated as errors. |

The reference project uses Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The formal reference, its dependencies, Python libraries and browser are external to the archive. For an offline replay install those first. The portable check requires only Python. It inspects saved Lean reports without recompiling them.

## What is formal

Two modules contain 22 named statements. The verifier checks every declaration in the reports for reliance on at most propext, Classical.choice and Quot.sound. Lean mode rebuilds both modules.

| Source and log | Count | Scope |
|---|---:|---|
| [Late](Late.lean) · [Log](Late-log.txt) | 10 | Determinant, centered length, scalar CHSH, indicator covariance and a column restriction. |
| [Clock](Clock.lean) · [Log](Clock-log.txt) | 12 | Calibration using two differences, quadratic cancellation, nulling, ambiguity and phase subtraction. |

The operators, geometric control, factorization, continuous-time bounds, three-level device and graph comparisons include written arguments outside Lean. The browser checks cover ten widths, the shared classical budget certificate and 1,295 independent two-row optima. All examples are synthetic.

## Reproduction inventory



Use Python 3.11 with NumPy. In this folder run the following commands with assertions enabled. The reports next to the sources give the expected output.

| Command | What it checks | Report |
|---|---|---|
| `python -B late.py` | Matrix examples, two-row constructions, biased bounds, exact elementary gap and three-level probabilities | [late.txt](late.txt) |
| `python -B seed.py` | Exact shared-classical early interval and setting relabelling | [seed.txt](seed.txt) |
| `python -B plane.py` | Exact rational polynomial and noise certificate | [plane.txt](plane.txt) |
| `python -B qutrit.py` | Three-level existence by enclosing the endpoints | [qutrit.txt](qutrit.txt) |
| `python -B clock.py` | Synthetic calibrations and failure controls, coherent phase gate | [clock.txt](clock.txt) |
| `python -B matter.py` | Rational bounds on the low-degree cases and neighbour correction | [matter.txt](matter.txt) |

