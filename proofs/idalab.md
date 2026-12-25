# IDA · Value of an additional observation

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../apps/ida-lab/)

Conditional bounds on a binary choice. Choice uses cue laws and losses. Reach uses group counts. Choice.Choice bounds the effect of changing offer probabilities and the possible advantage over the better constant action. Match.Timing compares a timing rule with a random schedule that matches the probability of an early offer within each group. ReturnChoice checks the ceiling on selective prompting and inequalities used with published correlations. ReturnCode counts the answers recoverable from a fixed note and a finite state. SideRecord checks exact reconstruction when either coordinate may return. The timing replay uses synthetic events. Benefit to people remains an empirical question.

[Lab and protocol](../apps/ida-lab/README.md) · [Earlier IDA models](ida/README.md) · [Try the lab](https://thantiklermcirony.github.io/bounded-observer/ida-lab.html)

[Which digit will return?](../apps/ida-lab/Coordination/README.md) · [Replay disclosure timing with synthetic events](../apps/ida-lab/TimingReplay/README.md)

[Which digits need to survive?](../apps/ida-lab/ReturnCode/README.md) · [Try the puzzle](https://thantiklermcirony.github.io/bounded-observer/ida-code.html)

[Two limits on the value of a sensor](../apps/ida-lab/Choice/Ceiling.md) · [Compare two rules](../apps/ida-lab/Choice/README.md)

[Timing at a matched offer rate](../apps/ida-lab/Match/README.md) · [Synthetic checks](../apps/ida-lab/Match/check.py) · [Exact interval checks](../apps/ida-lab/Match/exact.py)

The seven Timing results cover the score, the comparison at a fixed offer rate, the sharp gain bound and the weight of unresolved outcomes. The Python checks separately test random assignments and interval calculations on finite examples.

These proofs have a separate mathlib environment. Rebuilding this index checks the saved dependency reports against the source print lists. The older models have their own replay.

| Module | Purpose | Named results |
| --- | --- | ---: |
| [Choice](#choice) | Value of an additional observation for a binary decision | 23 |
| [Choice.Choice](#choicechoice) | When could a sensor change a choice? | 7 |
| [Coordination.SideRecord](#coordinationsiderecord) | Does the card need to say in advance which digit it will give back? | 5 |
| [Match.Timing](#matchtiming) | Can the reading choose a better moment? | 7 |
| [NextStep.Mechanism.ReturnCue](#nextstepmechanismreturncue) | Does a less reliable reminder make us keep a better backup? | 5 |
| [ReturnCode.ReturnCode](#returncodereturncode) | What can I set down? | 3 |
| [ReturnEvidence.ReturnChoice](#returnevidencereturnchoice) | How much could a sensor improve a simple cue? | 6 |
| [coverage.Reach](#coveragereach) | How much can EEG add once we know which leads work? | 9 |

## Choice

[Open `apps/ida-lab/Choice.lean`](../apps/ida-lab/Choice.lean) · 341 lines · [Study](../apps/ida-lab/README.md) · [Compiler report](../apps/ida-lab/Choice-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Choice.separation_bound`](../apps/ida-lab/Choice.lean#L34) | A necessary bound for any offered-prompt probabilities with separation at most v. | — |
| [`Choice.common_lower`](../apps/ida-lab/Choice.lean#L42) | — | — |
| [`Choice.mix_feasible`](../apps/ida-lab/Choice.lean#L46) | — | — |
| [`Choice.common_witness`](../apps/ida-lab/Choice.lean#L51) | — | — |
| [`Choice.unique_mix`](../apps/ida-lab/Choice.lean#L64) | The unique no-cue minimizer is an admissible randomized decision. | — |
| [`Choice.common_minimax`](../apps/ida-lab/Choice.lean#L82) | An attained minimum over the full admissible probability interval. | — |
| [`Choice.no_strict_gain`](../apps/ida-lab/Choice.lean#L89) | — | — |
| [`Choice.offer_bounds`](../apps/ida-lab/Choice.lean#L111) | — | — |
| [`Choice.tv_contraction`](../apps/ida-lab/Choice.lean#L120) | — | — |
| [`Choice.tv_attained`](../apps/ida-lab/Choice.lean#L139) | A deterministic test realizes the full separation for these fixed laws. Maximizing separation alone can leave the two regrets imbalanced. | — |
| [`Choice.finite_cue`](../apps/ida-lab/Choice.lean#L160) | — | — |
| [`Choice.finite_cost`](../apps/ida-lab/Choice.lean#L165) | — | — |
| [`Choice.tv_bounds`](../apps/ida-lab/Choice.lean#L171) | The total variation lies between zero and one, using normalization. | — |
| [`Choice.optional_measurement`](../apps/ida-lab/Choice.lean#L183) | An independent initial coin can decide whether to pay for the cue. If it is skipped, use the common probability p. A draw with probability q costs q h in expectation in either situation. | — |
| [`Choice.follow_allowed`](../apps/ida-lab/Choice.lean#L207) | — | — |
| [`Choice.bit_offer`](../apps/ida-lab/Choice.lean#L211) | — | — |
| [`Choice.bit_tv`](../apps/ida-lab/Choice.lean#L214) | — | — |
| [`Choice.sharp_binary`](../apps/ida-lab/Choice.lean#L223) | For every feasible separation, there is a two-symbol cue attaining the bound. The construction chooses both cue laws. | — |
| [`Choice.improvement_possible`](../apps/ida-lab/Choice.lean#L250) | An exact criterion across possible binary cue designs with a fixed TV. The forward obstruction extends to all finite alphabets by finite\_cost. | — |
| [`Choice.certain_fair_tv`](../apps/ida-lab/Choice.lean#L277) | — | — |
| [`Choice.asymmetric_floor`](../apps/ida-lab/Choice.lean#L282) | — | — |
| [`Choice.asymmetric_witness`](../apps/ida-lab/Choice.lean#L294) | — | — |
| [`Choice.opposite_decisions_same_tv`](../apps/ida-lab/Choice.lean#L302) | — | — |

## Choice.Choice

[Open `apps/ida-lab/Choice/Choice.lean`](../apps/ida-lab/Choice/Choice.lean) · 95 lines · [Study](../apps/ida-lab/Choice/README.md) · [Compiler report](../apps/ida-lab/Choice/Choice-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Choice.contrast`](../apps/ida-lab/Choice/Choice.lean#L23) | — | — |
| [`Choice.limit`](../apps/ida-lab/Choice/Choice.lean#L27) | — | — |
| [`Choice.ceiling`](../apps/ida-lab/Choice/Choice.lean#L33) | — | — |
| [`Choice.constantEffect`](../apps/ida-lab/Choice/Choice.lean#L41) | — | — |
| [`Choice.retire`](../apps/ida-lab/Choice/Choice.lean#L51) | — | — |
| [`Choice.envelope`](../apps/ida-lab/Choice/Choice.lean#L57) | Weighted average success cannot exceed one or the sum of both nonnegative potential success means. | — |
| [`Choice.oracle`](../apps/ida-lab/Choice/Choice.lean#L74) | — | — |

## Coordination.SideRecord

[Open `apps/ida-lab/Coordination/SideRecord.lean`](../apps/ida-lab/Coordination/SideRecord.lean) · 48 lines · [Study](../apps/ida-lab/Coordination/README.md) · [Compiler report](../apps/ida-lab/Coordination/SideRecord-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`SideRecord.rows`](../apps/ida-lab/Coordination/SideRecord.lean#L11) | — | — |
| [`SideRecord.cols`](../apps/ida-lab/Coordination/SideRecord.lean#L16) | — | — |
| [`SideRecord.atLeast`](../apps/ida-lab/Coordination/SideRecord.lean#L21) | — | — |
| [`SideRecord.decoders`](../apps/ida-lab/Coordination/SideRecord.lean#L25) | — | — |
| [`SideRecord.sumWorks`](../apps/ida-lab/Coordination/SideRecord.lean#L34) | — | — |

## Match.Timing

[Open `apps/ida-lab/Match/Timing.lean`](../apps/ida-lab/Match/Timing.lean) · 54 lines · [Study](../apps/ida-lab/Match/README.md) · [Compiler report](../apps/ida-lab/Match/Timing-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Timing.coin`](../apps/ida-lab/Match/Timing.lean#L14) | — | — |
| [`Timing.compare`](../apps/ida-lab/Match/Timing.lean#L19) | — | — |
| [`Timing.centered`](../apps/ida-lab/Match/Timing.lean#L23) | — | — |
| [`Timing.ceiling`](../apps/ida-lab/Match/Timing.lean#L26) | — | — |
| [`Timing.sharp`](../apps/ida-lab/Match/Timing.lean#L36) | — | — |
| [`Timing.squares`](../apps/ida-lab/Match/Timing.lean#L38) | — | — |
| [`Timing.missing`](../apps/ida-lab/Match/Timing.lean#L41) | — | — |

## NextStep.Mechanism.ReturnCue

[Open `apps/ida-lab/NextStep/Mechanism/ReturnCue.lean`](../apps/ida-lab/NextStep/Mechanism/ReturnCue.lean) · 58 lines · [Study](../apps/ida-lab/NextStep/Mechanism/README.md) · [Compiler report](../apps/ida-lab/NextStep/Mechanism/ReturnCue-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ReturnCue.slope`](../apps/ida-lab/NextStep/Mechanism/ReturnCue.lean#L13) | The two comparisons the observer must satisfy if either strategy is feasible. | — |
| [`ReturnCue.price`](../apps/ida-lab/NextStep/Mechanism/ReturnCue.lean#L19) | The interval forced for the unobservable difference in costs. | — |
| [`ReturnCue.endpoints`](../apps/ida-lab/NextStep/Mechanism/ReturnCue.lean#L26) | Endpoints cannot prefer each other's strategy if both prefer theirs to the middle one, and the middle one is optimal at the intermediate chance. | — |
| [`ReturnCue.falsify`](../apps/ida-lab/NextStep/Mechanism/ReturnCue.lean#L38) | If the lower and upper limits cross in this order, simultaneous coverage rules out every fit. Errors need not be identical across groups. | — |
| [`ReturnCue.missing`](../apps/ida-lab/NextStep/Mechanism/ReturnCue.lean#L46) | A missing answer can move a late-minus-timely error gap in either direction. | — |

## ReturnCode.ReturnCode

[Open `apps/ida-lab/ReturnCode/ReturnCode.lean`](../apps/ida-lab/ReturnCode/ReturnCode.lean) · 40 lines · [Study](../apps/ida-lab/ReturnCode/README.md) · [Compiler report](../apps/ida-lab/ReturnCode/ReturnCode-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ReturnCode.ceiling`](../apps/ida-lab/ReturnCode/ReturnCode.lean#L10) | Hold the promised note and all side information fixed. Each retained state can yield one answer. Even a set of targets on which some allowed encoding works cannot be larger than the state space. | — |
| [`ReturnCode.codebook`](../apps/ida-lab/ReturnCode/ReturnCode.lean#L21) | A codebook of states with a left inverse covers its whole image. | — |
| [`ReturnCode.perfect`](../apps/ida-lab/ReturnCode/ReturnCode.lean#L32) | Every residual target is possible on a perfect return. | — |

## ReturnEvidence.ReturnChoice

[Open `apps/ida-lab/ReturnEvidence/ReturnChoice.lean`](../apps/ida-lab/ReturnEvidence/ReturnChoice.lean) · 59 lines · [Study](../apps/ida-lab/ReturnEvidence/README.md) · [Compiler report](../apps/ida-lab/ReturnEvidence/ReturnChoice-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ReturnChoice.savingBound`](../apps/ida-lab/ReturnEvidence/ReturnChoice.lean#L10) | Workload saving on a fixed row from selectively withholding the cue. | — |
| [`ReturnChoice.bestAfter`](../apps/ida-lab/ReturnEvidence/ReturnChoice.lean#L17) | The saving bound is sharp with hindsight. | — |
| [`ReturnChoice.oneMiss`](../apps/ida-lab/ReturnEvidence/ReturnChoice.lean#L24) | Quadratic witness for a tie or a loss on either of two outcomes. | — |
| [`ReturnChoice.costBox`](../apps/ida-lab/ReturnEvidence/ReturnChoice.lean#L31) | Upper bound from the rounded correlation box. | — |
| [`ReturnChoice.failedPairs`](../apps/ida-lab/ReturnEvidence/ReturnChoice.lean#L39) | Fewer than 195 unsuccessful ordered cross-group comparisons. | — |
| [`ReturnChoice.roster`](../apps/ida-lab/ReturnEvidence/ReturnChoice.lean#L47) | — | — |

## coverage.Reach

[Open `apps/ida-lab/coverage/Reach.lean`](../apps/ida-lab/coverage/Reach.lean) · 54 lines · [Study](../apps/ida-lab/coverage/README.md) · [Compiler report](../apps/ida-lab/coverage/Reach-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Reach.group`](../apps/ida-lab/coverage/Reach.lean#L10) | — | — |
| [`Reach.half`](../apps/ida-lab/coverage/Reach.lean#L13) | — | — |
| [`Reach.gainLimit`](../apps/ida-lab/coverage/Reach.lean#L17) | — | — |
| [`Reach.sharper`](../apps/ida-lab/coverage/Reach.lean#L23) | — | — |
| [`Reach.refine`](../apps/ida-lab/coverage/Reach.lean#L25) | — | — |
| [`Reach.oddLoss`](../apps/ida-lab/coverage/Reach.lean#L28) | — | — |
| [`Reach.roster`](../apps/ida-lab/coverage/Reach.lean#L30) | — | — |
| [`Reach.margin`](../apps/ida-lab/coverage/Reach.lean#L35) | — | — |
| [`Reach.rangeCost`](../apps/ida-lab/coverage/Reach.lean#L39) | — | — |
