# Formal and numerical scope

**R490 · [Guide](README.md) · [Targets](Questions.in) · [Names](comparator.json) · [Comparator](compare.py) · [Verifier](verify.py)**

Seven named Lean results compiled with warnings treated as errors. Axiom reports use subsets of propext, Classical.choice and Quot.sound.

| Module | Count | Verified components |
|---|---:|---|
| [Moment](Moment.lean) · [Report](Moment-log.txt) | 3 | Shift invariance of the first surviving power sum and its preservation by averaging over a normalized finite distribution, over any commutative ring. An auxiliary third finite difference of a cubic. |
| [Loss](Loss.lean) · [Report](Loss-log.txt) | 4 | Combination of two Euclidean norm bounds, finite aggregation, passage to contrast deficit and two scalar sector-loss inequalities. These norms concern pairs of numbers. They impose no metric on physical space. |

con-leche and con-ron accepted all seven targets. con-leche detected the deliberate change of the coefficient from 2 to 1 in the deficit bound. The questions use temporary proof stubs only in the comparison harness.

[Main](Main.md), [Span](Span.md) and [Grid](Grid.md) are written proofs. In particular the quantum discrimination reduction, Chebyshev argument, upper construction, spectral and polynomial arguments and the inference about level count have not been formally certified. The scripts use finite synthetic examples. The interactive example was checked on four display widths and all 300 choices of column and retention counts on each, including an independent numerical comparison for the two featured settings. No laboratory test or human referee report is included.
