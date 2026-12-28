# Reproducing R350

[Study](README.md) · [Proof](Echo.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py)

Extract the whole archive. Keep the twelve reference folders beside Inside-R350. Use Python 3.11 with assertions enabled. The reference machine used NumPy 2.3.3 and the [same Lean environment as R349](../Inside-R349/Checks.md). Text comparisons ignore outer whitespace.

| Command in Inside-R350 unless specified | What it checks |
|---|---|
| **python -B verify.py --portable** | Manifest, archived reference folders, local links and stored Lean dependency report using the standard library. |
| **python -B verify.py** | Also run [echo.py](echo.py) and [shape.py](shape.py) and require matching outputs. |
| **python -B verify.py --browser PATH** | Add Playwright with a Chromium executable at PATH. BROWSER_PYTHON may specify another Python. [Source](check_view.py) and [report](view.txt). |
| **lake env python -B PATH/verify.py --lean** | From the existing Lean workspace with Mathlib built, use the absolute Inside-R350 path. Rebuild the source with warnings treated as errors and compare the log. |

## Formal coverage

[Echo.lean](Echo.lean) contains eight statements. The [log](Echo-log.txt) lists their axiom dependencies. The first three prove the sign involution, the reversal of the word and the compressed cubic identity in an arbitrary ring. The next two check concrete signed three-by-three matrix representatives and the real mixer identity. The last three check the binary codes and their conversion to a determinant expression under explicit pair incidence conditions.

The physical construction of the half period, general classification of triples, circuit interpretation, tree formula, clock, and complete-graph size criterion are mathematical arguments in [the paper](Echo.md). The full physical sequence is simulated. Its correctness does not follow solely from one Lean invocation. For earlier results see [the R349 verification](../Inside-R349/Checks.md) and [the supplemental tests](../Tally-R349/Checks.md).

## Independent calculations inside the study

[Echo results](echo.txt) include integer matrix identities, every marked triple, all three launches and all four choices of reference vertex with two global phases. A direct nine-tick word followed by a bit and nine more ticks gives the path failure mode. The calculation also varies the mixer angle, compares 26 complete-graph cases to the Chebyshev polynomial recurrence and checks the rational condition for sizes 3 through 100 and odd lengths through 41.

[Two-bit results](shape.txt) cover all 480 choices again. They evolve ten signal coordinates and four memory labels, following the single occupied clock position. The schedule has no branch that uses the classification. A final lookup uses only the two stored bits. The script independently enumerates the connected spanning trees and checks a determinant. Absolute tolerance is 2 × 10⁻¹² in these simulations. No independent laboratory data or external referee report is included.
