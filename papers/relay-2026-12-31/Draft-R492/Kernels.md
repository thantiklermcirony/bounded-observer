# What was checked

**R492 · [Guide](README.md) · [Names](comparator.json) · [Questions](Questions.in) · [Comparison](compare.py) · [Replay](verify.py)**

Nine selected statements compiled in Lean with warnings treated as errors. Their axiom reports use propext, Classical.choice and Quot.sound.

| Module | Count | Scope |
|---|---:|---|
| [Frame](Frame.lean) · [Reports](Frame-log.txt) | 5 | A diagonal inequality, its finite sum, a scalar bin bound, the aggregate Cauchy–Schwarz estimate and a rotation identity. |
| [Tail](Tail.lean) · [Reports](Tail-log.txt) | 4 | The loosened tail inequality, its one-step propagation, induction over all cumulative bounds under the supplied recurrence and the exponent update. |

Both con-leche and con-ron accepted all nine exported answers against the question targets. con-leche detected the false replacement of $1-c$ by $2-c$ in the rotation identity. The question templates are separate from the proofs.

The operator reductions, conservation arguments, choices of polynomials, spectral constructions, sharp asymptotic laws and experimental interpretation remain written arguments. The rational ceilings use Python integer and fraction arithmetic. The other computational tests cover examples. Of 108 trials of the general estimate, 21 had a bound below one. A separate 315 conserving rotations passed the tail checks. The interactive page was checked at 4,444 settings across four display widths against the recurrence and the construction's loss guarantee. AI checks are distinct from independent review or measurements.
