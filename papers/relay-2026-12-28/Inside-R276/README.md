# R276 · What left, and when?

**Daniel John Murray · The Bounded Observer · Research draft · 27 December 2026 UTC**

[Interactive experiment](index.html) · [Emission calculation](Emission.md) · [Large-size limit](Limit.md) · [One common evolution](Alignment.md) · [Verification](Checks.md)

A collaborator joined a falling row to a shrinking quantum register. At the end the body is gone. Yet asking about a partner of the last radiation gave a larger error than asking about the first. Why should the order matter if both questions are asked at the same time?

**Later operations on the rest of the body cancel from the question about a particular emission.** This holds when the later evolution preserves inner products, the emitted qubit stays untouched and the remaining outputs are ignored. The answer still depends on what the row was carrying and what is asked of it.

## Two answers, one failure

1. [When the record leaves](Emission.md). A finite calculation averages every random interaction in the stated model without generating whole histories. For seven initial sites the final root mean square discrepancy is 0.00519 for the earliest emission and 0.04503 for the latest. For the latter, 81.67% of the mean square comes from terms supported solely on the newest entrant. A different preparation reverses the ordering. The discrepancy measures normalization under the probe, not a probability that a record was lost.
2. [What happens with more sites](Limit.md). In a separate polarized control, five random gates per live site leave a limiting RMS of 0.00579336. The whole-register approximation predicts zero in the limit. Some interaction paths never spread the incoming record at all. Even in a very large body this schedule cannot guarantee exponentially small mean error uniformly over these questions.
3. [How much disagreement is tolerable](Alignment.md). If the squared lengths agree to within $\delta$ on every unit input, a single unitary aligns both maps to operator error at most $\sqrt{2\delta}$. The constant is sharp. Excellent local agreement can coexist with large errors on joint probes.

## Evidence boundary

[Fourteen named Lean statements](Record.lean) cover selected matrix, scalar and logarithmic steps. [Five calculation logs](Checks.md) include independent full-circuit checks, a separate whole-register recursion and counterexamples. The full averaging proof, branching limit and alignment theorem are on paper. No independent physical observation enters this study.

The emission schedule, response rule, deterministic row and circuit distribution are supplied. What produces radiation in the same dynamics that produces the geometry is still open. The calculation identifies what those dynamics would have to control before a dimensional estimate could be trusted.
