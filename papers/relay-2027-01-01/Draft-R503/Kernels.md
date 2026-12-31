# R503 formal scope

[Guide](README.md) · [Source](One.lean) · [Axioms](One-log.txt) · [Targets](Questions.in) · [Names](comparator.json) · [Comparison](compare.py) · [Verifier](verify.py) · [Replay](../R503-replay.txt)

**The two main equivalences are formal statements.** In [One.lean](One.lean), look for One503.noOpposites and One503.oneFilter. Read the definitions of State, Agrees, Resolves, Fine, Fixed, Spans and Aligned together with those statements.

| Group | Result |
|---|---|
| zero, turn, represent, mark, factor, localUnit | Faithfulness, generation, a trace representation of a functional, central projection of a skew, trace factorization and a local imaginary unit. |
| shiftTrace, reweight, agreement | A change of faithful tracial weighting and the common-unit theorem when every such weighting detects some mixed skew pair. |
| exchange, visibleSeen, whole, oneQuestion | A visibility criterion on one skew pair, and recovery of all symmetric readings in the generated algebra as a span of symmetric local products. |
| sector, noOpposites | Positive normalized sign states and the equivalence between excluding an opposite certain pair and having both a shared unit and the project's Held condition. |
| productNonzero, localFixed, oneFilter | Product support, the sign obtained from a fine local filter and the equivalence using a joint sign fixed on the product projection. |

The source imports the project's [Tensor](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Tensor.lean) and through it [WhyComplex](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/WhyComplex.lean). It reuses the underlying trace pairing lemma, Undivided and Held. The projection, local normalization and span arguments adapt the earlier Joint and Held proofs to separate the assumptions from the desired recovery property. In particular the new hypotheses do not include Held.overlaps. The common finite algebra, trace conditions, commutation, scalar symmetric centres and span by possibly nonsymmetric products are hypotheses. In the two final equivalences the skew quarter turns are supplied too. The second equivalence assumes the specified fine projections.

**Written scope.** Existence of appropriate filters in matrices, the instrument interpretation, the fair-coin preparation, minimax extensions, the multi-copy, calibration, side-memory, fixed and adaptive reference arguments, loop calibration, clock results and channel optimization are mathematical arguments on paper. The scripts test examples. The formal equivalences cover the abstract algebraic statements only.

All 18 printed reports use only axioms from propext, Classical.choice and Quot.sound. The frozen target templates are extracted from the statements. For export comparison the runner generates separate temporary questions with proof placeholders. The proof module itself contains no placeholders. Both con-leche and con-ron compare their kernel exports to the solution. The negative control replaces the conjunction of Aligned and Held by a disjunction in noOpposites. This checks that a changed type is detected, regardless of whether it might be logically equivalent under the hypotheses. Verification of the target types cannot establish that the assumptions hold in the physical world.
