# Reproducing R352

[Guide](README.md) · [Paper](Share.pdf) · [Source](Share.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Extract the full study archive. Keep the fifteen reference directories beside Inside-R352. Use assertions. The verifier checks the manifest, archive references, local links, formal declarations, logged dependencies and selected executions. The recorded environment is Python 3.11.9 with NumPy 2.3.3 and SciPy 1.16.2. Numerical text is compared directly after stripping outer whitespace. Library differences may change last digits.

| Command from Inside-R352 unless specified | What it runs |
|---|---|
| **python -B verify.py --portable** | Four standard-library studies plus the standard-library portion of the loop calculation. |
| **python -B verify.py** | All ten calculation reports, including the numerical loop check. |
| **python -B verify.py --browser PATH** | Also use Playwright with a Chromium executable at PATH. BROWSER_PYTHON can point to an interpreter containing Playwright. [Viewer test](check_view.py) · [Output](view.txt) |
| **lake env python -B PATH/verify.py --lean** | From the [reference Lean project](https://github.com/thantiklermcirony/bounded-observer/tree/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/formal), replace PATH with the absolute Inside-R352 directory. First build InsideKernel.Law with Lake. Recompile the six study files in dependency order with warnings treated as errors. |

The reference project uses Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The formal reference, its dependencies, Python libraries and browser are external to the archive. For an offline replay install those first. The portable check requires only Python. It inspects saved Lean reports without recompiling them.

## What is formal

The six files contain 99 statements including supporting lemmas. Each has an axiom report. The verifier permits only the standard dependencies propext, Classical.choice and Quot.sound.

| File | Count | What is established |
|---|---:|---|
| [Ports](Ports.lean) · [log](Ports-log.txt) | 5 | From the one-law theorem and operations satisfying the stated equations, extract one representation, rank-one orthogonal ports, unitary duration maps and trace records. |
| [Frame](Frame.lean) · [log](Frame-log.txt) | 17 | Coordinate recovery from ideal probabilities, uniform alignment, pair tests and the gate action in a calibrated frame. |
| [Share](Share.lean) · [log](Share-log.txt) | 22 | Proportional overlap from intertwining and symmetry, dimension obstruction and the concrete rotation matrices. |
| [Join](Join.lean) · [log](Join-log.txt) | 12 | **common** derives the shared frames and every cross-frame word probability from two private gate tables given isometric frames and repeatable unitaries in dimension below eight. **first_exchange** proves probability one for word 11. Gate and axis indices start at zero in Lean. |
| [Tangent](Tangent.lean) · [log](Tangent-log.txt) | 23 | Short-time loss under the specified derivative conditions, velocity alignment, error bounds and exclusion of direct entries under distinct exact scales. |
| [Block](Block.lean) · [log](Block-log.txt) | 20 | Orthogonal splitting given the generator columns, aggregate residual certificate, block consequences and energy locking. |

There is no single formal theorem from the functional law through every step of calibration. Join starts with the calibrated frames. The general rank classification for many observers, the common source, statistical tests, continuity argument, switched Taylor series, graph stability, control, loop and error estimates include written proofs outside Lean.

## Calculations

| Calculation | Inspect |
|---|---|
| Exact schedules and sample budgets | [margin.py](margin.py) · [Output](margin.txt) · add **--list** for 110 questions |
| Exact ordered pulse coefficients | [switch.py](switch.py) · [Output](switch.txt) |
| Exact rotation ranks | [rotate.py](rotate.py) · [Output](rotate.txt) |
| Rational coefficient intervals from supplied synthetic counts | [intervals.py](intervals.py) · [Output](intervals.txt) |
| Four-axis tables and singular gap | [gate.py](gate.py) · [Output](gate.txt) |
| Complex perturbations and private indistinguishability | [stress.py](stress.py) · [Output](stress.txt) |
| Common-source witnesses and bounds | [source.py](source.py) · [Output](source.txt) |
| Switched trajectories and prediction error | [drift.py](drift.py) · [Output](drift.txt) |
| Approximate incidence and examples | [near.py](near.py) · [Output](near.txt) |
| Timing and winding | [loop.py](loop.py) · [Standard library](winding.txt) · [With --matrix](loop.txt) |

A repeated numerical calculation is a reproducibility check. The test fixtures are synthetic. There has been no independent physical validation of this study.
