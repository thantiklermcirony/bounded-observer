# R506 proof ledger

[Reading order](README.md) · [Lean](Record.lean) · [Reports](Record-log.txt) · [Targets](Questions.in) · [Comparator](compare.py) · [Verification](verify.py)

**Record506.limits** proves the limiting reconstruction formula for arbitrary families of measures when the supplied coefficient bounds, integrability, positive durations, negligible joint-failure ratio and convergence of the visible quotient hold. It uses the cubic visible expression. **Record506.fixedVisible** gives one common set of nonnegative rates whose free split ranges over exactly the allowed fourth rates. **Record506.coincide** proves the two ways for that interval to become a point under the three input inequalities.

| Formal declarations | What was checked |
|---|---|
| invariant, residual, gain, corner, rare | Sign symmetry, cubic residual and the scalar inequalities for the two-level corner and exceptional mass. |
| signedError, localCost, rateWidth, checkSharp | Entrywise error, single-system bound, PPT width estimate and the endpoint arithmetic. |
| reconstruction, two, invisibleTail | Integral versions for measurable spaces and integrable data with the stated pointwise hypotheses. |
| sameDerivative, limits | A limit argument on a filter and the recovery theorem for the scaled integrals. |
| success, improve, purification | Positivity of the recurrence denominator, contraction and convergence to one for any sequence with the stated recurrence and initial condition. |
| twin | The scalar-coordinate condition for the two alternatives to coincide on the odd block and all crossed products. |
| sector, fixedVisible, coincide, localPair | Rate inequalities, equivalence to nonnegative allocations, common construction with a free split, uniqueness and one-component finite inequalities. |
| glue, path, uniqueHistory | Compactness for simultaneous exact solutions from approximate finite sets of constraints, accumulation of trace-distance bounds given a stepwise estimate, and zero difference when arbitrarily small budgets exist. The channel assignment and tensor hypotheses are in [Order](Order.md). |

The source uses definitions and proofs. For comparison the runner extracts declarations from a separate file containing only the target types and definitions. Its temporary challenge has unanswered targets, the solution has none. The negative control changes subtraction of the starting value to addition in limits and checks that the changed target is rejected. Reported axiom dependencies are drawn from propext, Classical.choice and Quot.sound.

## Written proofs and hypotheses

The passage from visible probability tables to the integral representation, localization, block-positive Choi filters, the physical recurrence interpretation, the continuous common completion, the jump-measure classification and the physical implementation of the four rates are written mathematics. The finite histogram, static moment and protected memory arguments are written mathematics too. The 25 Lean statements support specific deductions within them. None formalizes the entire scientific claim. Independent analysis of those steps and physical testing remain necessary.

The numbers in the five transcripts are synthetic. A comparison of two proof checkers addresses implementation reliability. It does not supply an independent physical observation or an external scientific referee.
