# IDA · Value of an additional observation

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../apps/ida-lab/)

Conditional bounds on a binary choice. Choice uses cue laws and losses. Reach uses group counts. Choice.Choice bounds the effect of changing offer probabilities and the possible advantage over the better constant action. Match.Timing compares a timing rule with a random schedule that matches the probability of an early offer within each group. ReturnChoice checks the ceiling on selective prompting and inequalities used with published correlations. ReturnCode counts the answers recoverable from a fixed note and a finite state. SideRecord checks exact reconstruction when either coordinate may return. The timing replay uses synthetic events. Pairings bounds what separate outcome counts can tell us about the same people. Wear includes the cost of wearing a device. Asking allows the question itself to change who returns. Pause bounds what follows when a possible report can differ from the experience in quiet. Invitation compares rules chosen before missing outcomes are known. Frozen treats the uncertainty in a sample. Silence asks what a person can infer from the absence of an offer. Benefit to people remains an empirical question.

[Lab and protocol](../apps/ida-lab/README.md) · [Earlier IDA models](ida/README.md) · [Try the lab](https://thantiklermcirony.github.io/bounded-observer/ida-lab.html)

## Choosing before the answers are known

In [Invitation](../apps/ida-lab/Invitation/README.md) the person first agrees that either an optional offer or quiet is acceptable. [`Invitation.attained`](../apps/ida-lab/Invitation/Invitation.lean#L37) gives the worst gain of a fixed rule across all allowed completions of missing outcomes. [`Invitation.best`](../apps/ida-lab/Invitation/Invitation.lean#L63) bounds the guarantee when one group is uncertain. The [paper](../apps/ida-lab/Invitation/Choice.md) derives the allocation across groups. [Checks](../apps/ida-lab/Invitation/Checks.md) use invented values.

In [Frozen](../apps/ida-lab/Frozen/README.md), [`Frozen.weighted`](../apps/ida-lab/Frozen/Frozen.lean#L12) bounds one contribution when a response is missing. [`Frozen.onlyOne`](../apps/ida-lab/Frozen/Frozen.lean#L22) relates failure of a lower bound to failure against a fixed population comparator. The sampling argument assumes independent people and a rule chosen in advance.

## What silence reveals

[Silence](../apps/ida-lab/Silence/README.md) considers one known deadline. [`Silence.quiet`](../apps/ida-lab/Silence/Silence.lean#L13) checks the change in joint probability when no offer arrives. [`Silence.twoBuckets`](../apps/ida-lab/Silence/Silence.lean#L20) rules out differential targeting in the specified two-category case. [`Silence.certificate`](../apps/ida-lab/Silence/Silence.lean#L33) bounds gain under a constraint on offer rates. [`Silence.reversal`](../apps/ida-lab/Silence/Silence.lean#L55) gives the threshold in an [invented example](../apps/ida-lab/Silence/silence.txt). Whether people experience silence differently under two rules needs a comparison of the full procedures.

## Four tests of the measurement

| Study | Question | Lean result | Replay |
| --- | --- | --- | --- |
| [Pairings](../apps/ida-lab/Pairings/README.md) | What can two separate outcome rates tell us about their overlap? | [Attainable bounds](#pairingschoice) | [Checks](../apps/ida-lab/Pairings/Checks.md) |
| [Wear](../apps/ida-lab/Wear/README.md) | Can a change of decision offset the cost of wearing a device? | [Gain bounds](#wearwear) | [Checks](../apps/ida-lab/Wear/Checks.md) |
| [Asking](../apps/ida-lab/Asking/README.md) | What if the question itself changes the chance of a return? | [Exact interval](#askingasking) | [Checks](../apps/ida-lab/Asking/Checks.md) |
| [Pause](../apps/ida-lab/Pause/README.md) | How does a possible mismatch between a report and quiet experience widen the interval? | [Sharp bounds](#pausequiet) | [Checks](../apps/ida-lab/Pause/Checks.md) |

Pause starts from a supplied interval for the share who would answer yes if asked and return in quiet. The [group calculation](../apps/ida-lab/Pause/Strata.md) derives that input in writing. The four Lean results check the effect of an assumed mismatch, including the unrestricted case and the threshold in an invented example.

## Earlier lab studies

[Which digit will return?](../apps/ida-lab/Coordination/README.md) · [Replay disclosure timing with synthetic events](../apps/ida-lab/TimingReplay/README.md)

[Which digits need to survive?](../apps/ida-lab/ReturnCode/README.md) · [Try the puzzle](https://thantiklermcirony.github.io/bounded-observer/ida-code.html)

[Two limits on the value of a sensor](../apps/ida-lab/Choice/Ceiling.md) · [Compare two rules](../apps/ida-lab/Choice/README.md)

[Timing at a matched offer rate](../apps/ida-lab/Match/README.md) · [Synthetic checks](../apps/ida-lab/Match/check.py) · [Exact interval checks](../apps/ida-lab/Match/exact.py)

The seven Timing results cover the score, the comparison at a fixed offer rate, the sharp gain bound and the weight of unresolved outcomes. The Python checks separately test random assignments and interval calculations on finite examples.

## Lean sources

**15 sources · 110 theorems and lemmas**

These proofs have a separate mathlib environment. Rebuilding this index checks the saved dependency reports against the source print lists. The older models have their own replay.

| Module | Purpose | Named results |
| --- | --- | ---: |
| [Asking.Asking](#askingasking) | Could asking change who returns? | 7 |
| [Choice](#choice) | Value of an additional observation for a binary decision | 23 |
| [Choice.Choice](#choicechoice) | When could a sensor change a choice? | 7 |
| [Coordination.SideRecord](#coordinationsiderecord) | Does the card need to say in advance which digit it will give back? | 5 |
| [Frozen.Frozen](#frozenfrozen) | What evidence should an extra reading have to earn? | 4 |
| [Invitation.Invitation](#invitationinvitation) | The smallest useful reading | 8 |
| [Match.Timing](#matchtiming) | Can the reading choose a better moment? | 7 |
| [NextStep.Mechanism.ReturnCue](#nextstepmechanismreturncue) | Does a less reliable reminder make us keep a better backup? | 5 |
| [Pairings.Choice](#pairingschoice) | Who could set it down and still come back? | 5 |
| [Pause.Quiet](#pausequiet) | How much can we know about the quiet pause? | 4 |
| [ReturnCode.ReturnCode](#returncodereturncode) | What can I set down? | 3 |
| [ReturnEvidence.ReturnChoice](#returnevidencereturnchoice) | How much could a sensor improve a simple cue? | 6 |
| [Silence.Silence](#silencesilence) | When silence is also a message | 9 |
| [Wear.Wear](#wearwear) | Could equipment help enough to justify wearing it? | 8 |
| [coverage.Reach](#coveragereach) | How much can EEG add once we know which leads work? | 9 |

## Asking.Asking

[Open `apps/ida-lab/Asking/Asking.lean`](../apps/ida-lab/Asking/Asking.lean) · 142 lines · [Study](../apps/ida-lab/Asking/README.md) · [Compiler report](../apps/ida-lab/Asking/Asking-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Asking.floorCost`](../apps/ida-lab/Asking/Asking.lean#L23) | No joint law can spend less than the absolute change within a stratum. | — |
| [`Asking.nest`](../apps/ida-lab/Asking/Asking.lean#L31) | Nesting the smaller return set inside the larger one attains that cost. No conditioning by division is needed, even for an empty stratum. | — |
| [`Asking.budget`](../apps/ida-lab/Asking/Asking.lean#L40) | The two signed changes add to h. The absolute changes share one budget. | — |
| [`Asking.bounds`](../apps/ida-lab/Asking/Asking.lean#L66) | Any feasible table respects both the net change and the clipped interval. | — |
| [`Asking.sharp`](../apps/ida-lab/Asking/Asking.lean#L85) | For each proposed x in the interval, the two nested tables witness an admissible law. The four prompt-cell inequalities are the data checks. | — |
| [`Asking.identified`](../apps/ida-lab/Asking/Asking.lean#L103) | Exact characterization without any implicit assumption on the margins. | — |
| [`Asking.feasible`](../apps/ida-lab/Asking/Asking.lean#L118) | Given valid observed margins, the net change is the only obstacle to a nonempty interval. In particular its lower endpoint is feasible. | — |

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

## Frozen.Frozen

[Open `apps/ida-lab/Frozen/Frozen.lean`](../apps/ida-lab/Frozen/Frozen.lean) · 43 lines · [Study](../apps/ida-lab/Frozen/README.md) · [Compiler report](../apps/ida-lab/Frozen/Frozen-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Frozen.weighted`](../apps/ida-lab/Frozen/Frozen.lean#L12) | — | — |
| [`Frozen.onlyOne`](../apps/ida-lab/Frozen/Frozen.lean#L22) | Failure of a lower limit for the minimum implies failure at a population minimizer. | — |
| [`Frozen.mix`](../apps/ida-lab/Frozen/Frozen.lean#L29) | Any prespecified convex mixture bounds the gain over the better rule. | — |
| [`Frozen.ambiguous`](../apps/ida-lab/Frozen/Frozen.lean#L37) | — | — |

## Invitation.Invitation

[Open `apps/ida-lab/Invitation/Invitation.lean`](../apps/ida-lab/Invitation/Invitation.lean) · 92 lines · [Study](../apps/ida-lab/Invitation/README.md) · [Compiler report](../apps/ida-lab/Invitation/Invitation-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Invitation.better`](../apps/ida-lab/Invitation/Invitation.lean#L17) | Both comparisons keep the same assignment, including people who later decline. | — |
| [`Invitation.floor`](../apps/ida-lab/Invitation/Invitation.lean#L29) | A lower bound for every completion of the missing labels. | — |
| [`Invitation.attained`](../apps/ida-lab/Invitation/Invitation.lean#L37) | — | — |
| [`Invitation.price`](../apps/ida-lab/Invitation/Invitation.lean#L47) | — | — |
| [`Invitation.balance`](../apps/ida-lab/Invitation/Invitation.lean#L52) | — | — |
| [`Invitation.best`](../apps/ida-lab/Invitation/Invitation.lean#L63) | — | — |
| [`Invitation.sharp`](../apps/ida-lab/Invitation/Invitation.lean#L70) | — | — |
| [`Invitation.missing`](../apps/ida-lab/Invitation/Invitation.lean#L78) | — | — |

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

## Pairings.Choice

[Open `apps/ida-lab/Pairings/Choice.lean`](../apps/ida-lab/Pairings/Choice.lean) · 47 lines · [Study](../apps/ida-lab/Pairings/README.md) · [Compiler report](../apps/ida-lab/Pairings/Choice-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`IDAChoice.commonReport`](../apps/ida-lab/Pairings/Choice.lean#L9) | Both possible scores are attached to the same pair of marginal tables. | — |
| [`IDAChoice.midpoint`](../apps/ida-lab/Pairings/Choice.lean#L14) | If the extremes are compatible with the same data, the midpoint radius is sharp. | — |
| [`IDAChoice.binaryBounds`](../apps/ida-lab/Pairings/Choice.lean#L20) | A binary score with joint cells a (both), b (first), c (second), d (neither). | — |
| [`IDAChoice.binaryAttainable`](../apps/ida-lab/Pairings/Choice.lean#L26) | — | — |
| [`IDAChoice.sample`](../apps/ida-lab/Pairings/Choice.lean#L38) | Specialize only after separately verifying that the two couplings exist. | — |

## Pause.Quiet

[Open `apps/ida-lab/Pause/Quiet.lean`](../apps/ida-lab/Pause/Quiet.lean) · 46 lines · [Study](../apps/ida-lab/Pause/README.md) · [Compiler report](../apps/ida-lab/Pause/Quiet-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Quiet.sharp`](../apps/ida-lab/Pause/Quiet.lean#L12) | — | — |
| [`Quiet.unrestricted`](../apps/ida-lab/Pause/Quiet.lean#L26) | — | — |
| [`Quiet.strictSeparation`](../apps/ida-lab/Pause/Quiet.lean#L32) | — | — |
| [`Quiet.touch`](../apps/ida-lab/Pause/Quiet.lean#L39) | — | — |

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

## Silence.Silence

[Open `apps/ida-lab/Silence/Silence.lean`](../apps/ida-lab/Silence/Silence.lean) · 67 lines · [Study](../apps/ida-lab/Silence/README.md) · [Compiler report](../apps/ida-lab/Silence/Silence-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Silence.offered`](../apps/ida-lab/Silence/Silence.lean#L10) | Joint mass minus the mass under an independent offer of the same frequency. | — |
| [`Silence.quiet`](../apps/ida-lab/Silence/Silence.lean#L13) | — | — |
| [`Silence.advantage`](../apps/ida-lab/Silence/Silence.lean#L16) | — | — |
| [`Silence.twoBuckets`](../apps/ida-lab/Silence/Silence.lean#L20) | — | — |
| [`Silence.perTerm`](../apps/ida-lab/Silence/Silence.lean#L25) | — | — |
| [`Silence.certificate`](../apps/ida-lab/Silence/Silence.lean#L33) | — | — |
| [`Silence.frontier`](../apps/ida-lab/Silence/Silence.lean#L46) | — | — |
| [`Silence.attain`](../apps/ida-lab/Silence/Silence.lean#L50) | — | — |
| [`Silence.reversal`](../apps/ida-lab/Silence/Silence.lean#L55) | — | — |

## Wear.Wear

[Open `apps/ida-lab/Wear/Wear.lean`](../apps/ida-lab/Wear/Wear.lean) · 102 lines · [Study](../apps/ida-lab/Wear/README.md) · [Compiler report](../apps/ida-lab/Wear/Wear-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Wear.bounds`](../apps/ida-lab/Wear/Wear.lean#L15) | Exact agreement on the outcome leaves only the disagreement mass free. | — |
| [`Wear.headroom`](../apps/ida-lab/Wear/Wear.lean#L22) | Gain over the masked rule is bounded by failures on disagreement. The cost of wearing it is included in the comparison with p. | — |
| [`Wear.sharp`](../apps/ida-lab/Wear/Wear.lean#L28) | For every net gain in the interval, split both disagreement cells into active successes and residual failures. Agreement outcomes are fixed. | — |
| [`Wear.sensitivity`](../apps/ida-lab/Wear/Wear.lean#L37) | Allow a change in agreement success mass, clipping success to \[0,1\]. | — |
| [`Wear.sensitivitySharp`](../apps/ida-lab/Wear/Wear.lean#L51) | Even the stronger limit on total mass flipping either way permits every gain in the clipped interval. The witnesses are active success masses inside the four original masked cells a,b,c,d in that order. | — |
| [`Wear.flips`](../apps/ida-lab/Wear/Wear.lean#L72) | A limit on flips among agreements implies the net-mass limit. | — |
| [`Wear.incomplete`](../apps/ida-lab/Wear/Wear.lean#L80) | Unknown outcomes cannot increase the upper bound beyond this expression. f and g count only confirmed agreement failures and comparator successes. Use full denominators. These inequalities require comparable rates. | — |
| [`Wear.exclude`](../apps/ida-lab/Wear/Wear.lean#L88) | A joint error allowance must be established separately before using observed rates for population decisions. | — |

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
