# IDA decision and return models

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../proofs/ida/) · [Workflow](../.github/workflows/echo-proof.yml)

Three independent Lean Std files cover two choices, a proposed return model and finite follow-up. The results depend on the stated assumptions. Benefit to people remains an empirical question.

[Model, assumptions and replay instructions](ida/README.md)

| Module | Purpose | Named results |
| --- | --- | ---: |
| [FollowUp](#followup) | What can finite follow-up establish? | 4 |
| [IDAGain](#idagain) | IDA, the value of one extra distinction | 13 |
| [ReturnModel](#returnmodel) | The two-rate return model over exact rationals | 11 |

## FollowUp

[Open `proofs/ida/FollowUp.lean`](../proofs/ida/FollowUp.lean) · 127 lines

| Declaration | Guide | Ledger |
| --- | --- | --- |
| [`IDAFollowUp.opposite_continuations`](../proofs/ida/FollowUp.lean#L23) | Every finite record admits two continuations with opposite long-run outcomes. | — |
| [`IDAFollowUp.finite_follow_up_cannot_decide`](../proofs/ida/FollowUp.lean#L40) | Every binary verdict based on the prefix fails on some extension of that prefix. | — |
| [`IDAFollowUp.finite_state_persistence`](../proofs/ida/FollowUp.lean#L54) | If the whole joint state follows a fixed deterministic update and readout, a run of favourable pairs as long as a known state bound suffices forever. | — |
| [`IDAFollowUp.sharp_difference_bounds`](../proofs/ida/FollowUp.lean#L108) | Bounds on a difference under separate loss budgets. Both endpoints are attained when the two groups can vary independently. | — |

## IDAGain

[Open `proofs/ida/IDAGain.lean`](../proofs/ida/IDAGain.lean) · 187 lines

| Declaration | Guide | Ledger |
| --- | --- | --- |
| Private [`IDAGain.splitMass`](../proofs/ida/IDAGain.lean#L31) | Relate the signed and absolute totals to the two nonnegative masses. | — |
| [`IDAGain.gain_eq_min`](../proofs/ida/IDAGain.lean#L41) | The best extra information is worth the smaller of the two opposing masses. | — |
| [`IDAGain.gain_nonneg`](../proofs/ida/IDAGain.lean#L47) | A free distinction can always be ignored. | — |
| [`IDAGain.gain_absolute`](../proofs/ida/IDAGain.lean#L53) | Twice the gain equals total absolute advantage less the absolute net advantage. | — |
| Private [`IDAGain.exists_in_cons`](../proofs/ida/IDAGain.lean#L59) | Separate a witness in a list into its first entry or the rest. | — |
| [`IDAGain.gain_pos_iff`](../proofs/ida/IDAGain.lean#L63) | Some strict preference for each option is necessary and sufficient for positive gain. | — |
| [`IDAGain.gain_after_cost`](../proofs/ida/IDAGain.lean#L78) | Both opposing masses must exceed the observation cost for a net gain. | — |
| [`IDAGain.grouped_gain_pos_iff`](../proofs/ida/IDAGain.lean#L84) | Opposing preferences must occur within at least one baseline group. | — |
| [`IDAGain.best_fixed`](../proofs/ida/IDAGain.lean#L117) | Taking the greater aggregate score finds the better constant rule. | — |
| [`IDAGain.oracle_score`](../proofs/ida/IDAGain.lean#L129) | A rule using the true sign achieves the best subgroup score. | — |
| [`IDAGain.regret`](../proofs/ida/IDAGain.lean#L137) | The lost score equals the sum of absolute advantages at wrong choices. | — |
| [`IDAGain.policy_improves_iff`](../proofs/ida/IDAGain.lean#L149) | A fitted rule wins when the gain covers mistakes and observation cost with room to spare. | — |
| [`IDAGain.disagreement_le_error`](../proofs/ida/IDAGain.lean#L158) | For a sign rule, the total absolute estimation error bounds regret. | — |

## ReturnModel

[Open `proofs/ida/ReturnModel.lean`](../proofs/ida/ReturnModel.lean) · 124 lines

| Declaration | Guide | Ledger |
| --- | --- | --- |
| [`ReturnModel.clear_previous`](../proofs/ida/ReturnModel.lean#L22) | Clear the denominators in the previous reading for positive rates. | — |
| [`ReturnModel.inversion_cleared`](../proofs/ida/ReturnModel.lean#L28) | Relate each component to the two readings without dividing by the rate gap. | — |
| [`ReturnModel.inversion`](../proofs/ida/ReturnModel.lean#L33) | Known positive ordered rates let two exact readings determine both components. | — |
| [`ReturnModel.forecast`](../proofs/ida/ReturnModel.lean#L40) | Compute the next quiet value from the current and previous readings. | — |
| [`ReturnModel.admissible`](../proofs/ida/ReturnModel.lean#L46) | Nonnegative components constrain the present to an interval set by the previous reading. | — |
| [`ReturnModel.elimination_cleared`](../proofs/ida/ReturnModel.lean#L54) | Remove the slow component from the effect equation without dividing by the rate gap. | — |
| [`ReturnModel.elimination`](../proofs/ida/ReturnModel.lean#L61) | For ordered rates the current value and quiet forecast fix the modelled effect. | — |
| [`ReturnModel.history_contrast`](../proofs/ida/ReturnModel.lean#L67) | At a matched present, the prior readings constrain the effect difference. | — |
| [`ReturnModel.unknown_rates`](../proofs/ida/ReturnModel.lean#L79) | With unknown rates, two positive decompositions predict different quiet futures. | — |
| [`ReturnModel.equal_rates`](../proofs/ida/ReturnModel.lean#L90) | At equal rates, identical readings and forecasts can hide opposite effects. | — |
| [`ReturnModel.two_rows`](../proofs/ida/ReturnModel.lean#L100) | Reproduce both invented numerical examples in exact rational arithmetic. | — |
