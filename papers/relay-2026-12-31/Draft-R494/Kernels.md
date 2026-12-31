# Verification scope

**R494 · [Guide](README.md) · [Names](comparator.json) · [Questions](Questions.in) · [Comparison](compare.py) · [Replay](verify.py)**

Ten statements compiled under Lean with warnings treated as errors. The axiom reports use propext, Classical.choice and Quot.sound. Both con-leche and con-ron accepted all ten exported answers against the question types. con-leche detected an incorrect strengthening of the minimum squared increment from one fifth to one quarter. The isolated question templates are separate from the proof files.

| Module | Count | Checked steps |
|---|---:|---|
| [Account](Account.lean) · [Reports](Account-log.txt) | 6 | Combining a step with its continuation, equality for an attaining choice, summing over a sequence, the terminal reserve bound, telescoping squared gains and the finite Cauchy bound. |
| [Growth](Growth.lean) · [Reports](Growth-log.txt) | 4 | Exact increment from stationarity, its two bounds, and the single-turn squared gain inequality. |

The quantum reduction, concavity, realizability, optimization and asymptotic estimates are written proofs. The scalar results use the hypotheses in their declarations. They assume the relevant step inequalities or identities.

The numerical scripts use floating arithmetic. The adaptive search tests 2,268 conserving isometries on 36 binary history trees. The direct propagation test covers 465 turns in 30 schedules. It tests conditioning on either sign or either answer separately. Another check compares 63 optimized schedules to analytic bounds and 30,940 grid schedules to the optimum. The recurrence was evaluated through 100,000 steps. An offline display check compared 192 settings at four widths to the Python solver. No randomized search is exhaustive. No experimental or independent human confirmation is included.
