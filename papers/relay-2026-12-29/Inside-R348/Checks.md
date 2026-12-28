# Reproducing R348

[Guide](README.md) · [Programme overview](Overview.md) · [File manifest](SHA256SUMS.txt) · [Verifier](verify.py)

Extract the complete archive. Keep Inside-R341 through Inside-R348, Two-copies-R343 and Input-R344 beside one another. This preserves the linked results and their original sources. Avoid changing byte order or line endings. The verifier pins all nine reference folders. Commands run from Inside-R348 unless otherwise stated. Run Python with assertions enabled.

| Command | Coverage |
|---|---|
| **python -B verify.py --portable** | Python 3.11 standard library. Checks file hashes, local links, stored Lean reports and the two exact arithmetic studies. |
| **python -B verify.py** | Also replays the three NumPy studies. Reference Python 3.11.9 and NumPy 2.3.3. |
| **python -B verify.py --browser PATH** | Adds [the offline viewer](index.html) via Playwright using a Chromium executable at PATH. BROWSER_PYTHON can specify a second Python executable. [Test](check_view.py) · [Results](view.txt) |
| **lake env python -B PATH/verify.py --lean** | From the [reference formal project](https://github.com/thantiklermcirony/bounded-observer/tree/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/formal), with Mathlib built, replace PATH by the absolute Inside-R348 directory. Recompile each source with warnings as errors and compare all dependency lines. |

The build used Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The scripts print fixed precision results. Text comparisons strip outer whitespace. Different numerical libraries can affect last-place comparisons.

## What was checked

| File | Coverage |
|---|---|
| [Return.lean](Return.lean) · [15 results](Return-log.txt) | Uses InsideKernel.Law and [R347 Stop](../Inside-R347/Stop.lean). The finite_observer theorem starts with two-sided reversal for the tick, one identity action and the original law with nonzero identity return. It gives the dimension, deadline, a test on raw columns and agreement of all later equal-duration tables against every rival obeying the premises. |
| [Algebra.lean](Algebra.lean) · [18 results](Algebra-log.txt) | Multiplication, uniqueness, surjectivity conditions and adjoints of a unital linear intertwiner for labelled actions on generated algebras. Unitary controls or matched adjoint labels are sufficient. |

The compiler reuses R347 Stop by building it in a temporary directory. Its 18 declarations are not counted again. Every new theorem has a dependency line. The only allowed dependencies are propext, Classical.choice and Quot.sound. The standard offline mode checks the stored reports. Use --lean in the reference project to recompile.

The linear maps, access to complex comparisons, the finite-algebra decomposition, the shorter signal theorem and its matching examples, sparse query bound, two-observer example and cycle classification are explained in the papers. The entire chain is not one formal proof. Lean does check the complete equal-duration stopping implication directly from the founding law under the displayed interface assumptions.

| Script | Output | Question |
|---|---|---|
| [Last step](last.py) | [Exact signs](last.txt) | Are all earlier distributions identical and later ones disjoint? |
| [Sparse](sparse.py) | [Exact counts](sparse.txt) | Are individual and joint tables distinguishable? Can a finite basis replace the full table? Real rational calculations. |
| [Short](short.py) | [Test lengths](short.txt) | Can the [same R347 laboratories](../Inside-R347/predict.py) be learned at the first equality? 3,888 entries counted by position and 36 coherent tester states. |
| [Recover](recover.py) | [Examples](recover.txt) | Gram to generated algebra, signed times, adjoint failure and hidden spectator. 648 withheld histories and 477 ordered or unsorted correlation calculations. |
| [Phase](phase.py) | [Gaps](phase.txt) | Starts with block structure, shift and normalized complex amplitudes. Tests conversion to cycle spectra and their predictions. 12,792 matrix-unit comparisons with two active phase conventions. |

The scripts use ideal mathematical models. Numerical tolerances do not supply experimental uncertainty estimates. No experimental or independent human review is claimed. The [R347 laboratory comparison](../Inside-R347/Bethke.md) is distinct from these calculations.
