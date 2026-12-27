# R290 · A precise boundary for perfect identification

Daniel John Murray · Bounded Observer research programme · 27 December 2026 UTC · Local working edition

[Explore the angles](index.html) · [Criterion and proof](Criterion.md) · [Examples and finite error](Examples.md) · [Reproduce](Checks.md) · [Lean](Record.lean) · [Dependency report](Record-log.txt)

A device either leaves a two-state signal alone or rotates it through a specified angle. With blank bits, reversible basis permutations and ordinary forward calls, **a finite perfect test exists exactly when the ratio of overlap to non-overlap is an algebraic integer**. This is a root of an integer polynomial whose leading coefficient is one.

The overlap comes from the return law for a uniform pair of questions. The device and allowed operations are extra physical assumptions. The proof rules out perfect identification even with extra canonical readers in the excluded cases. For every passing case a construction works from zero without any extra reader or preparation failure.

| Exact question | Answer in this model |
|---|---|
| Rational overlap in lowest terms | The numerator must be one below the denominator. |
| Angle as a reduced fraction of a half turn | Exactly the powers of one odd prime are excluded as denominators. |
| Shortest test at 12° without a known reader | Twelve calls. Three bits suffice. |
| Shortest test at 12° with a known reader | Eight calls after successful preparation. Known operations cost extra. |

These are exact statements in an idealized laboratory. A 75% overlap permits a perfect four-contact test. A 75.1% overlap forbids perfect identification yet the same four-contact test misses only about nine times per million on the rotated device. A finite measurement cannot establish an exact algebraic condition.

The [25 selected Lean statements](Record.lean) cover the integral recurrence obstruction, path cancellation, rational reduction, and parts of the eight- and twelve-call arguments. The complete circuit argument and angle classification are paper proofs with executable checks. No physical observation or independent peer review is claimed.
