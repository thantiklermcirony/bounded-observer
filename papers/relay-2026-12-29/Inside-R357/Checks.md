# Reproducing R357

[Guide](README.md) · [Paper](Bell.pdf) · [Source](Bell.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Extract the full study archive. Keep the twenty-one reference directories beside Inside-R357. Use assertions. The verifier checks the manifest, archive references, local links, formal declarations, logged dependencies and selected executions. The recorded environment is Python 3.11.9 with NumPy 2.3.3 and SciPy 1.16.2. Numerical text is compared directly after stripping outer whitespace. Library differences may change last digits.

| Command from Inside-R357 unless specified | What it runs |
|---|---|
| **python -B verify.py --portable** | Four standard-library calculations. |
| **python -B verify.py** | All seven calculation reports, including the three using NumPy. |
| **python -B verify.py --browser PATH** | Also use Playwright with a Chromium executable at PATH. BROWSER_PYTHON can point to an interpreter containing Playwright. [Viewer test](check_view.py) · [Output](view.txt) |
| **lake env python -B PATH/verify.py --lean** | From the [reference Lean project](https://github.com/thantiklermcirony/bounded-observer/tree/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/formal), replace PATH with the absolute Inside-R357 directory. First build InsideKernel.Law with Lake. Recompile the six study files in dependency order with warnings treated as errors. |

The reference project uses Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The formal reference, its dependencies, Python libraries and browser are external to the archive. For an offline replay install those first. The portable check requires only Python. It inspects saved Lean reports without recompiling them.

## What is formal

Six modules give 111 named results including supporting lemmas. The verifier checks the report for each name against propext, Classical.choice and Quot.sound. Use the Lean command for a full rebuild in the order shown.

| Source and log | Count | Scope |
|---|---:|---|
| [Calibrate](Calibrate.lean) · [Log](Calibrate-log.txt) | 73 | Joint probability and phase recovery, threshold and nonreal ambiguities, stability, two magnitudes, and finite exponential recovery given an expansion and a visible mode. |
| [Three](Three.lean) · [Log](Three-log.txt) | 9 | Three lengths determine the probability, weight factor and phase up to conjugation under the two-mode formula. |
| [Gram](Gram.lean) · [Log](Gram-log.txt) | 8 | The disk constraint by projection on two intermediate vectors, including an isometric orbit. |
| [Echo](Echo.lean) · [Log](Echo-log.txt) | 9 | Observable inequality in the real first-amplitude convention, contraction identity and numerical violation. |
| [Compare](Compare.lean) · [Log](Compare-log.txt) | 4 | Removes the phase convention and joins the isometry bound to contracted-mode predictions for a launch that moves. |
| [Six](Six.lean) · [Log](Six-log.txt) | 8 | Planar obstruction from the derived scalar inner products. |

The physical return formulas, the reduction of a scheduled two-state experiment to planar data, interpolation on the space of operators, the sufficiency construction, minimum dimension, sharpness, memory bounds, implementation and statistical designs include written proofs outside Lean. No theorem asserts that the timing family or the detector is supplied by nature.

## Calculations

| Study | Code and replay text |
|---|---|
| Clock recovery and exact ambiguity pairs | [ticks.py](ticks.py) · [Output](ticks.txt) |
| Only three waiting lengths | [three.py](three.py) · [Output](three.txt) |
| Exact four-setting risk calculations | [test.py](test.py) · [Output](test.txt) |
| Reversible apparatus and handoff test | [finite.py](finite.py) · [Output](finite.txt) |
| Three-dimensional fit and four settings | [four.py](four.py) · [Output](four.txt) |
| Alternating devices and six-setting separation | [bit.py](bit.py) · [Output](bit.txt) |
| Hidden memory and interventions | [cost.py](cost.py) · [Output](cost.txt) |

The last three use NumPy. Four and three import ticks. The browser test checks example settings and both scoring budgets against test.py at ten widths. The example counts are illustrative. The studies report no data from a physical trial.
