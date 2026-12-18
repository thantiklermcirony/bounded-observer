# IDA · Replicate a result or find its limit

[Programme](README.md) · [Questions for people and AI](questions.json) · [Virtual study](../../observatory/ida/README.md) · [Proof guide](../../proofs/ida/README.md)

**Start with the comparison you would most like to break.** In one invented world the band beats the phone. In another it still beats the phone, yet both do worse than leaving the choice to the person. A useful replication must be capable of finding either result.

| Your interest | First check | Useful contribution |
|---|---|---|
| Decision theory | [Value of a record](decision.md) | Bound the gain when some consequences are unknown. |
| Mathematics or Lean | [Three small proof files](../../proofs/ida/README.md) | Prove a stability bound or give an exact counterexample. |
| Statistics or machine learning | [Timing simulation](../../observatory/ida/virtual_study.py) | Beat a strong phone rule on unseen episodes after costs. |
| Instrumentation | [Scoring audit](../../observatory/ida/Instrument-audit.md) | Test whether a gain survives identical timing, aggregation and eligibility. |
| Learning or clinical research | [Transfer](transfer.md) and [clinical proposal](clinical.md) | Identify a competing explanation that predicts a different outcome after prompts stop. |

## Reproduce the current edition

Use a trusted checkout. Record the revision and any local changes. Run from the repository root with Python 3.11 or later, without optimisation. The following checks are offline and use the standard library.

~~~sh
python -B observatory/ida/verify_model.py
python -B observatory/ida/transfer.py
python -B observatory/ida/virtual_study.py --seed 20261218 --pairs 1000
python -B observatory/ida/optimal.py
python -B -m unittest discover -s observatory/ida
~~~

| Check | Expected result | Scope |
|---|---|---|
| [Two choices](../../observatory/ida/verify_model.py) | 14,641 probability tables, 4,356 reconstructions, 51 label accuracies and 1,326 nested pairs. Net +1.7, reversed −5.5, fallback −1.0. | Exact arithmetic on finite grids. The [sound example](return.md) assumes a pause is already wanted. |
| [Transfer](../../observatory/ida/transfer.py) | Four identical assisted probabilities of 70%. First unaided probabilities of 57.5%, 50% and 42.5%. | Three invented histories with different carryover. |
| [Prompt timing](../../observatory/ida/README.md) | 48,000 moments per world. Band minus phone +0.570 with an extra clue and −0.417 under drift. | Seeded averages in invented units. Use `--json` for costs, coverage, uncertainty and missing-outcome bounds. |
| [Planning](../../observatory/ida/optimal.py) | Fixed phone 0.24580734 and band 0.81102744. Optimal phone 0.26640962 and band 0.81189812. | Expected net per moment in the first world. Exact fractions rounded for display. |
| [Regression tests](../../observatory/ida/test_virtual_study.py) | Ten tests, including exchanged schedules and missing results. | Software behaviour under specified inputs. |

Run `python -B branches/ida/verify.py` to check the local [question register](questions.json), its public copy and supporting files. This checks packaging and links.

Run these additional checks separately with Node 20 or later, NumPy in the Python environment, and Lean 4.37.0-rc2 respectively. The [Lean instructions](../../proofs/ida/README.md) cover direct executable selection. No sensing hardware, login or participant files are required.

~~~sh
node --test site/ida.test.mjs site/ida-return.test.mjs
python -B observatory/ida/audit_gate.py apps/ida-live
python -B proofs/build_index.py --check --verify-ida
~~~

- **Browser logic.** [Sam's example](../../site/ida.test.mjs) checks context, veto, fallback and fatigue. The [second test](../../site/ida-return.test.mjs) compares the embedded calculation against all four label-dependent rules across 3,960 scenarios and checks eight examples. These tests exercise calculation code. Check navigation and controls separately.
- **Earlier software.** The [audit](../../observatory/ida/audit_gate.py) imports IDA Live on synthetic inputs. Identical per-tick maps rank at 1.00 and 0.50 AUC, then tie at 1.00 after matching aggregation. A second discrepancy vanishes on shared rows. A third example shows two histories merging on the display and diverging after identical updates. Reproducing those discrepancies counts as a successful audit.
- **Formal scope.** The checker verifies the index and replays 28 named declarations, including two private helpers. [Decision gain](../../proofs/ida/IDAGain.lean) takes weighted subgroup advantages as inputs. [Return](../../proofs/ida/ReturnModel.lean) assumes a particular rational model. [Follow-up](../../proofs/ida/FollowUp.lean) separates arbitrary continuations from deterministic dynamics with a known bound on the complete state.

### Keep the data sources separate

All figures above come from mathematics or invented inputs. For a separate check of previously published predictions, obtain the two exact StateAtlas files listed with SHA-256 digests in [Earlier evidence](../../observatory/ida/Earlier-evidence.md). In the command below, replace `FOLDER` with the directory containing `results.json` and `antidote.json`.

~~~sh
python -B observatory/ida/summary_sensitivity.py --directory FOLDER
~~~

The [script](../../observatory/ida/summary_sensitivity.py) rejects changed files. It recomputes paired error differences from saved predictions for 34 cases. Adding residue worsens mean absolute error by about 2.42 units. Omitting two cases at a time reverses that sign in 32 of 561 overlapping subsets. The second file permits aggregate comparisons only. No models are refitted. Observing a marker in an earlier randomised study does not randomise the use of that marker for decisions. Neither source evaluates the proposed reminder policy. The clinical documents describe future research only.

## Five mathematical problems

These are work requests for this project. An existing theorem with an explicit match to the assumptions is a useful solution.

### IDA-VALUE · How much gain survives missing labels?

Within one baseline group B, combine cases indistinguishable to the extra record Z. Let dᵢ be the mass of distinguishable group i times its mean advantage of choice 1 over choice 0. For known values the [finite identity](../../proofs/ida/IDAGain.lean#L41) is

~~~text
gain(d) = min(Σ max(dᵢ,0), Σ max(−dᵢ,0)).
~~~

Suppose each dᵢ belongs to a rational interval and the group total lies in a separate interval. Find **attainable** minimum and maximum gains, with a witness vector for each. Then require a single rule chosen before the unknown vector is revealed. What can it guarantee against the best fixed choice after paying a cost? Specify whether randomisation is allowed. A lower bound on the fully informed optimum need not be achievable by the fitted rule.

Test case · Two distinguishable groups have d₁ + d₂ = 0 and 1 ≤ |d₁| ≤ 3, with either sign possible. This is a union of two interval problems. The informed gain is at least one, yet swapping the signs reverses every strict advantage. A solver that pools different B groups or silently assumes the signs known fails this test.

### IDA-RATES · Can the forecast be stable while the choice is unstable?

Take two candidate quiet paths of the form yₜ = A fᵗ + C sᵗ, with A,C ≥ 0 and 0 < f < s < 1. Allow different rates in each path. Let eₜ be their difference. Assume |eₜ| ≤ ε at t = 0,1,2,3.

**[D] Starting bound.** Each exponential is annihilated by a forward shift minus its rate. Multiply the four factors, one for each candidate rate. This gives

~~~text
e₄ = σ₁e₃ − σ₂e₂ + σ₃e₁ − σ₄e₀
~~~

where σⱼ sums all products of j distinct indexed rates. Their sum is at most 4 + 6 + 4 + 1 = 15. Hence |e₄| ≤ 15ε even as rates merge. If each candidate fits the same observations within ε, their mutual discrepancy can be 2ε. Keep those error conventions separate.

Find the sharp constant under nonnegative amplitudes, then impose a minimum rate separation. For the [action model](return.md), ask whether the sign of γCs³ − c is stable too. Try swapping (A,C) = (1,5) and (5,1) with rates approaching 0.6 from either side, γ = 0.4 and c = 0.25. A solution must account for both the observational tolerance and the distance from the decision threshold.

### IDA-ASK and IDA-BAND · When does saving a reminder pay?

In the first synthetic world, let j be the moments remaining, k the number of previous reminders, g the current expected gross gain given the available clues, and w the wear charge per moment. Set V₀(k) = 0. With independent future opportunities, the [exact calculation](../../observatory/ida/optimal.py) uses

~~~text
Vⱼ(k) = −w + E[max(Vⱼ₋₁(k), g − 0.35 − 0.10k + Vⱼ₋₁(k+1))].
~~~

The expectation averages the current clues before they arrive. Divide V₂₄(0) by 24. To recover the fixed policy, take the second branch only when g > 0.35 + 0.10k + 0.30. The margin controls the choice and is never charged a second time.

Prove or refute monotonicity of the optimal threshold in k and j for the stated model. Then let a prompt change the probability of another eligible moment. Give two worlds with the same immediate gain and opposite optimal first choices. State which additional transition probabilities would resolve the ambiguity. Exchanging recorded schedules alone cannot identify those probabilities.

### IDA-BOUNDS · What is an additional observation worth?

The [two-group exercise](horizon.md) gives the sharp range with separate caps. Replace these with one total budget on late failures shared by both groups. How does this change the two extrema? What follow-up allocation would reduce the worst remaining ambiguity in the sign? The browser test enumerates all 79 separate common cap settings. The [formal proof](../../proofs/ida/FollowUp.lean#L108) covers separate caps in rational units.

### IDA-LIMIT · What could justify longer follow-up?

The [deterministic result](../../proofs/ida/FollowUp.lean#L54) needs a bound on the **whole** state. Replace it by a time-homogeneous Markov chain on at most K states with fixed binary readout. Assume every favourable state can reach an unfavourable one, and every positive transition is at least q > 0. From a favourable start, bound the probability that the next n readings are all favourable.

For K ≥ 2, inspect blocks of K − 1 transitions. A shortest path to failure has at most that length. Is the bound `(1 − q^(K−1))^floor(n/(K−1))` sharp? Exhibit a worst chain or improve it. Remove either reachability or the probability floor and show why a uniform finite-time guarantee can fail. The task concerns a finite probability statement. A real-world interpretation would need independent justification for every premise.

## Design a comparison that can fail

1. **Freeze the clock and question.** Distinguish an eligible interruption, an offer after a requested pause, and transfer after assistance ends. Declare the comparator, action set, horizon, outcome direction, costs, useful margin and loss rule. Record event time and availability time. Future return dates, later answers and delayed packets cannot enter the decision.
2. **Split before fitting.** Hold out whole people or sites for transfer. For personal forecasts hold out later contiguous blocks. Remove training examples whose input or scoring windows overlap the test block. Fit calibration, imputation, thresholds and model selection inside development folds. Preserve block boundaries when resampling. The virtual study uses independent episode pairs because replay couples the two episodes.
3. **Track every skip.** Separate ineligibility, a veto, missing measurement, abstention, an ignored offer and missing follow-up. Record the predeclared fallback. Use shared rows for a paired instrument check. For a policy comparison retain assigned periods, including failures and refusals. Report denominators at each step and bound unknown outcomes in both directions. Never infer recovery from silence.
4. **Match the evidence to the claim.** Prediction needs an independent endpoint. Estimating action effects needs a justified assignment model and overlap. A [single-offer comparison](sound-study.md) cannot identify a sustained policy under carryover. In a whole-policy comparison preserve each arm's consequences, including changes in future eligibility. Human research requires independent oversight and consent.
5. **Report the loss as clearly as a win.** Give both absolute scores, paired differences where justified, uncertainty at the independent unit, coverage, costs and harms. Address multiple comparisons. For higher-is-better gain, a lower bound above the frozen margin supports that target. An upper bound at or below it rules it out. Otherwise report uncertainty. A Monte Carlo standard error describes only the simulated world.

## Return a replication

Use the relevant [question identifier](questions.json). Attach the source revision, commands, dependency versions, input provenance and digests, seed, comparison and exact observation that would change the verdict. Label each result as a proof, derivation, software check, simulation or empirical analysis. Record skipped checks and why. For a disagreement, include the smallest public synthetic case you can find, expected and actual output, and the first assumption that changed. Keep private records out of the report. Preserve the original result beside any proposed correction.
