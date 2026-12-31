# Formal scope of R501

[Study guide](README.md) · [Statement templates](Questions.in) · [Targets](comparator.json) · [Comparator](compare.py) · [Replay code](verify.py)

| Source | Formal statements | Extent |
|---|---:|---|
| [Observe](Observe.lean) · [Log](Observe-log.txt) | 6 | Discarded-read identity, sign reversal and cyclic obstruction, the rank-three residual, vanishing defects from a zero sum, and the alternate branch. |
| [Contrast](Contrast.lean) · [Log](Contrast-log.txt) | 4 | Scalar implications for the averaged off-diagonal norm, rank bound, joint distance and allowance for bias. |
| [Volume](Volume.lean) · [Log](Volume-log.txt) | 5 | Finite list inequalities for equal allocation and concentration at integers, both variance edges from the spectral identities and rigidity at zero variance. |
| [Drift](Drift.lean) · [Log](Drift-log.txt) | 5 | Noncommuting transport identity, Gram algebra, projection determinant, noise inequality and the quadratic bound. |

The twenty reports use only axioms from propext, Classical.choice and Quot.sound. The problem templates were extracted from the statements in these sources. The independent export checkers con-leche and con-ron accepted the answers against the templates. A changed conclusion in Volume501.rigid, replacing 1 by 2, was rejected by con-leche. This checks proof terms against the selected targets. It supplies no independent assessment of the targets' physical interpretation.

**Written arguments.** The general dilation, calibration protocol, statistical assumptions, matrix decompositions, finite-dimensional attainability, continuous semigroup and interaction theorems are established in the written drafts for review. No exported theorem formalizes that entire chain. The comparison code temporarily fills target templates with placeholders only to export questions. No placeholder occurs in the submitted Lean proofs.
