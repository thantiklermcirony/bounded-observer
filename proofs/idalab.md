# IDA · Value of an additional observation

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../apps/ida-lab/)

Conditional results about a binary choice with conflicting costs. The inputs include the cue laws and losses. This research model does not establish any effect of prompting or any clinical benefit.

[Lab and protocol](../apps/ida-lab/README.md) · [Earlier IDA models](ida/README.md) · [Try the lab](https://thantiklermcirony.github.io/bounded-observer/ida-lab.html)

These proofs have a separate mathlib environment. Rebuilding this index checks the saved dependency reports against the source print lists. The older models have their own replay.

| Module | Purpose | Named results |
| --- | --- | ---: |
| [Choice](#choice) | Value of an additional observation for a binary decision | 23 |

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
