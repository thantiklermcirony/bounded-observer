# R546–R553 · What must two observers be able to compare?

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../papers/relay-2027-01-01b/)

R546 and R547 ask when records of journeys have a finite complex trace model. R548–R551 test which hidden settings, reference operations and choices a reader can distinguish. R552 uses ordinary lists and a destructive comparison. R553 asks what follows if a flag accepts identical inputs and the accepted reading ignores the division into tags.

[Reading guide](../papers/relay-2027-01-01b/R546-R553.md) · [Reproduction](../papers/relay-2027-01-01b/CHECKS.md) · [File index](../registry/studies-R546-R553.json) · [Earlier studies](relay501.md)

## Guides and checks

**204 distinct declarations in 8 Lean files.** The eight study folders contain 412 named reports. Five copies of R546 and R547 account for 208 repeated reports. The index compares each reused source and report with the original before counting it once. R549 supplies a written argument and a separate arithmetic check.

Read the [R553 flag rule](../papers/relay-2027-01-01b/Draft-R553/Flags.md) beside the [20 formal targets](../papers/relay-2027-01-01b/Draft-R553/Archive.lean). The [six additional lemmas](../papers/relay-2027-01-01b/Draft-R553/Mix.lean) support a separate [written argument](../papers/relay-2027-01-01b/Draft-R553/Joint.md). The index checks names and saved compiler reports. Recompiling Lean and testing whether a device actually obeys the rule are separate tasks.

| Study | Overview | Reports in folder | First indexed here | Checks |
|---|---|---:|---:|---|
| [R546](../papers/relay-2027-01-01b/Draft-R546/README.md) | [Can an observer supply the reference from inside?](../papers/relay-2027-01-01b/Where-we-stand-R546.md) | 22 | 22 | [Replay](../papers/relay-2027-01-01b/R546-replay.txt) |
| [R547](../papers/relay-2027-01-01b/Draft-R547/README.md) | [Recovering complex traces from real comparisons](../papers/relay-2027-01-01b/Where-we-stand-R547.md) | 93 | 71 | [Replay](../papers/relay-2027-01-01b/R547-replay.txt) |
| [R548](../papers/relay-2027-01-01b/Draft-R548/README.md) | [What agreement can hide](../papers/relay-2027-01-01b/Where-we-stand-R548.md) | 8 | 8 | [Replay](../papers/relay-2027-01-01b/R548-replay.txt) |
| [R549](../papers/relay-2027-01-01b/Draft-R549/README.md) | [Can two laboratories use the same reference?](../papers/relay-2027-01-01b/Where-we-stand-R549.md) | 0 | 0 | [Arithmetic](../papers/relay-2027-01-01b/Draft-R549/reference.txt) |
| [R550](../papers/relay-2027-01-01b/Draft-R550/README.md) | [Can the observer build a reference from existing moves?](../papers/relay-2027-01-01b/Where-we-stand-R550.md) | 14 | 14 | [Replay](../papers/relay-2027-01-01b/R550-replay.txt) |
| [R551](../papers/relay-2027-01-01b/Draft-R551/README.md) | [What can shared records actually establish?](../papers/relay-2027-01-01b/Where-we-stand-R551.md) | 39 | 39 | [Replay](../papers/relay-2027-01-01b/R551-replay.txt) |
| [R552](../papers/relay-2027-01-01b/Draft-R552/README.md) | [Can observers recover the subtraction rule from ordinary counts?](../papers/relay-2027-01-01b/Where-we-stand-R552.md) | 117 | 24 | [Replay](../papers/relay-2027-01-01b/R552-replay.txt) |
| [R553](../papers/relay-2027-01-01b/Draft-R553/README.md) | [What survives when a label is erased?](../papers/relay-2027-01-01b/Where-we-stand-R553.md) | 119 | 26 | [Replay](../papers/relay-2027-01-01b/R553-replay.txt) |

## Lean sources

| Module | Purpose | Named results |
| --- | --- | ---: |
| [Draft-R546.Archive](#draft-r546archive) | Can an observer supply the reference from inside? | 22 |
| [Draft-R547.Archive](#draft-r547archive) | Recovering complex traces from real comparisons | 71 |
| [Draft-R548.Archive](#draft-r548archive) | What agreement can hide | 8 |
| [Draft-R550.Archive](#draft-r550archive) | Can the observer build a reference from existing moves? | 14 |
| [Draft-R551.Archive](#draft-r551archive) | What can shared records actually establish? | 39 |
| [Draft-R552.Archive](#draft-r552archive) | Can observers recover the subtraction rule from ordinary counts? | 24 |
| [Draft-R553.Archive](#draft-r553archive) | R553 · What survives when a label is erased? | 20 |
| [Draft-R553.Mix](#draft-r553mix) | R553 · What survives when a label is erased? | 6 |

## Draft-R546.Archive

[Open `papers/relay-2027-01-01b/Draft-R546/Archive.lean`](../papers/relay-2027-01-01b/Draft-R546/Archive.lean) · 280 lines · [Study](../papers/relay-2027-01-01b/Draft-R546/README.md) · [Compiler report](../papers/relay-2027-01-01b/Draft-R546/Archive-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside546.fix_zero`](../papers/relay-2027-01-01b/Draft-R546/Archive.lean#L23) | — | — |
| [`Inside546.fix_succ`](../papers/relay-2027-01-01b/Draft-R546/Archive.lean#L26) | — | — |
| [`Inside546.perm_back`](../papers/relay-2027-01-01b/Draft-R546/Archive.lean#L30) | — | — |
| [`Inside546.fix_rel`](../papers/relay-2027-01-01b/Draft-R546/Archive.lean#L33) | — | — |
| [`Inside546.E_fix`](../papers/relay-2027-01-01b/Draft-R546/Archive.lean#L42) | — | — |
| [`Inside546.mark_zero`](../papers/relay-2027-01-01b/Draft-R546/Archive.lean#L57) | — | — |
| [`Inside546.mark_one`](../papers/relay-2027-01-01b/Draft-R546/Archive.lean#L61) | — | — |
| [`Inside546.mark_succ`](../papers/relay-2027-01-01b/Draft-R546/Archive.lean#L70) | — | — |
| [`Inside546.mark_rel`](../papers/relay-2027-01-01b/Draft-R546/Archive.lean#L79) | — | — |
| [`Inside546.side_mark`](../papers/relay-2027-01-01b/Draft-R546/Archive.lean#L94) | — | — |
| [`Inside546.E_mark`](../papers/relay-2027-01-01b/Draft-R546/Archive.lean#L108) | — | — |
| [`Inside546.listed`](../papers/relay-2027-01-01b/Draft-R546/Archive.lean#L138) | — | — |
| [`Inside546.weighted`](../papers/relay-2027-01-01b/Draft-R546/Archive.lean#L160) | — | — |
| [`Inside546.marker_nonneg`](../papers/relay-2027-01-01b/Draft-R546/Archive.lean#L175) | — | — |
| [`Inside546.via_marker`](../papers/relay-2027-01-01b/Draft-R546/Archive.lean#L180) | — | — |
| [`Inside546.single_tag`](../papers/relay-2027-01-01b/Draft-R546/Archive.lean#L191) | — | — |
| [`Inside546.double_tag`](../papers/relay-2027-01-01b/Draft-R546/Archive.lean#L196) | — | — |
| [`Inside546.stay_tag`](../papers/relay-2027-01-01b/Draft-R546/Archive.lean#L205) | — | — |
| [`Inside546.constant_legal`](../papers/relay-2027-01-01b/Draft-R546/Archive.lean#L210) | — | — |
| [`Inside546.scalar_silence`](../papers/relay-2027-01-01b/Draft-R546/Archive.lean#L216) | — | — |
| [`Inside546.balanced_law`](../papers/relay-2027-01-01b/Draft-R546/Archive.lean#L226) | — | — |
| [`Inside546.balanced_iff_quantum`](../papers/relay-2027-01-01b/Draft-R546/Archive.lean#L251) | — | — |

## Draft-R547.Archive

[Open `papers/relay-2027-01-01b/Draft-R547/Archive.lean`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean) · 977 lines · [Study](../papers/relay-2027-01-01b/Draft-R547/README.md) · [Compiler report](../papers/relay-2027-01-01b/Draft-R547/Archive-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside547.block_left`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L20) | — | — |
| [`Inside547.block_right`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L25) | — | — |
| [`Inside547.factor_embed`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L34) | An increasing embedding which preserves the permutation and labels preserves the highest traveller in each cycle, its period and its ordered product. | — |
| [`Inside547.side_block`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L58) | — | — |
| [`Inside547.perm_back`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L72) | — | — |
| [`Inside547.block_rel`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L75) | — | — |
| [`Inside547.E_block`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L86) | Multiplicativity of a Law entry on disjoint blocks, without assuming Law. | — |
| [`Inside547.powers_real`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L112) | If every power stays in the closed right half-plane, the number itself is a nonnegative real. Only powers whose exponents are powers of two are needed. | — |
| [`Inside547.conj_zero`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L183) | — | — |
| [`Inside547.reverse_pair`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L186) | — | — |
| [`Inside547.as_real`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L191) | — | — |
| [`Inside547.split_scalar`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L197) | — | — |
| [`Inside547.split_form`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L202) | — | — |
| [`Inside547.sum_real`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L210) | — | — |
| [`Inside547.product_form`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L218) | — | — |
| [`Inside547.product_pair`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L233) | — | — |
| [`Inside547.power_pair`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L246) | — | — |
| [`Inside547.diagonal`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L253) | — | — |
| [`Inside547.product_real`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L263) | — | — |
| [`Inside547.same_sign`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L268) | — | — |
| [`Inside547.recover`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L282) | — | — |
| [`Inside547.recover_balanced`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L291) | — | — |
| [`Inside547.restrict_real`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L295) | — | — |
| [`Inside547.real_iff_quantum`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L303) | — | — |
| [`Inside547.cosine_rev`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L323) | — | — |
| [`Inside547.deficit_add`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L328) | — | — |
| [`Inside547.deficit_rank`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L344) | — | — |
| [`Inside547.cycle_period_rev`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L366) | — | — |
| [`Inside547.cycle_top_backward`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L383) | — | — |
| [`Inside547.cycle_top_rev`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L400) | — | — |
| [`Inside547.cycle_word_first`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L411) | — | — |
| [`Inside547.cycle_word_last`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L417) | — | — |
| [`Inside547.cycle_word_rev`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L424) | Walk back from the endpoint, so the first reversed edge is the last forward edge. | — |
| [`Inside547.cycle_tour_rev`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L433) | — | — |
| [`Inside547.bag_map_sum`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L442) | — | — |
| [`Inside547.bag_rev`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L446) | — | — |
| [`Inside547.root_negative`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L480) | — | — |
| [`Inside547.deficit_rev`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L488) | — | — |
| [`Inside547.pivot_mul`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L494) | — | — |
| [`Inside547.cosine_character`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L505) | — | — |
| [`Inside547.character_add`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L535) | — | — |
| [`Inside547.character_product`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L539) | — | — |
| [`Inside547.character_sum`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L546) | — | — |
| [`Inside547.bag_character`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L558) | — | — |
| [`Inside547.take_average`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L568) | — | — |
| [`Inside547.equal_scores`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L574) | — | — |
| [`Inside547.transfer`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L590) | — | — |
| [`Inside547.record_character`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L605) | — | — |
| [`Inside547.record_single`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L611) | — | — |
| [`Inside547.record_reverse`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L613) | — | — |
| [`Inside547.record_matches`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L621) | — | — |
| [`Inside547.record_cosine`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L626) | — | — |
| [`Inside547.from_records`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L635) | — | — |
| [`Inside547.from_matrices`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L650) | — | — |
| [`Inside547.from_inside`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L655) | — | — |
| [`Inside547.flip_err`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L670) | — | — |
| [`Inside547.extend_short`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L681) | — | — |
| [`Inside547.contrast`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L715) | — | — |
| [`Inside547.preference_iff`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L725) | — | — |
| [`Inside547.two_piles`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L737) | — | — |
| [`Inside547.read_size`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L742) | — | — |
| [`Inside547.read_product`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L746) | — | — |
| [`Inside547.real_sign`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L752) | — | — |
| [`Inside547.trace_choice`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L779) | — | — |
| [`Inside547.mirror_value`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L806) | — | — |
| [`Inside547.matrix_choice`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L810) | — | — |
| [`Inside547.clear_denominators`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L828) | — | — |
| [`Inside547.rational_test`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L842) | — | — |
| [`Inside547.dense_test`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L857) | — | — |
| [`Inside547.counts_iff`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L893) | — | — |
| [`Inside547.count_and_reverse`](../papers/relay-2027-01-01b/Draft-R547/Archive.lean#L900) | — | — |

## Draft-R548.Archive

[Open `papers/relay-2027-01-01b/Draft-R548/Archive.lean`](../papers/relay-2027-01-01b/Draft-R548/Archive.lean) · 125 lines · [Study](../papers/relay-2027-01-01b/Draft-R548/README.md) · [Compiler report](../papers/relay-2027-01-01b/Draft-R548/Archive-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside548.zero_squares`](../papers/relay-2027-01-01b/Draft-R548/Archive.lean#L28) | — | — |
| [`Inside548.all_zero`](../papers/relay-2027-01-01b/Draft-R548/Archive.lean#L36) | — | — |
| [`Inside548.variance`](../papers/relay-2027-01-01b/Draft-R548/Archive.lean#L43) | — | — |
| [`Inside548.residual`](../papers/relay-2027-01-01b/Draft-R548/Archive.lean#L53) | — | — |
| [`Inside548.pivot_constant`](../papers/relay-2027-01-01b/Draft-R548/Archive.lean#L67) | — | — |
| [`Inside548.along_line`](../papers/relay-2027-01-01b/Draft-R548/Archive.lean#L73) | — | — |
| [`Inside548.single_pivot`](../papers/relay-2027-01-01b/Draft-R548/Archive.lean#L79) | — | — |
| [`Inside548.test_fixed`](../papers/relay-2027-01-01b/Draft-R548/Archive.lean#L90) | — | — |

## Draft-R550.Archive

[Open `papers/relay-2027-01-01b/Draft-R550/Archive.lean`](../papers/relay-2027-01-01b/Draft-R550/Archive.lean) · 233 lines · [Study](../papers/relay-2027-01-01b/Draft-R550/README.md) · [Compiler report](../papers/relay-2027-01-01b/Draft-R550/Archive-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside550.hit_total`](../papers/relay-2027-01-01b/Draft-R550/Archive.lean#L34) | — | — |
| [`Inside550.hit_product`](../papers/relay-2027-01-01b/Draft-R550/Archive.lean#L37) | — | — |
| [`Inside550.square_count`](../papers/relay-2027-01-01b/Draft-R550/Archive.lean#L41) | — | — |
| [`Inside550.in_cells`](../papers/relay-2027-01-01b/Draft-R550/Archive.lean#L52) | — | — |
| [`Inside550.large_odd`](../papers/relay-2027-01-01b/Draft-R550/Archive.lean#L72) | — | — |
| [`Inside550.count_bound`](../papers/relay-2027-01-01b/Draft-R550/Archive.lean#L85) | — | — |
| [`Inside550.bernoulli`](../papers/relay-2027-01-01b/Draft-R550/Archive.lean#L117) | — | — |
| [`Inside550.two_return`](../papers/relay-2027-01-01b/Draft-R550/Archive.lean#L127) | — | — |
| [`Inside550.small_reaches`](../papers/relay-2027-01-01b/Draft-R550/Archive.lean#L148) | — | — |
| [`Inside550.criterion`](../papers/relay-2027-01-01b/Draft-R550/Archive.lean#L164) | — | — |
| [`Inside550.finite_messages`](../papers/relay-2027-01-01b/Draft-R550/Archive.lean#L173) | — | — |
| [`Inside550.message_criterion`](../papers/relay-2027-01-01b/Draft-R550/Archive.lean#L185) | — | — |
| [`Inside550.fresh_cannot`](../papers/relay-2027-01-01b/Draft-R550/Archive.lean#L191) | — | — |
| [`Inside550.fresh_small`](../papers/relay-2027-01-01b/Draft-R550/Archive.lean#L197) | — | — |

## Draft-R551.Archive

[Open `papers/relay-2027-01-01b/Draft-R551/Archive.lean`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean) · 518 lines · [Study](../papers/relay-2027-01-01b/Draft-R551/README.md) · [Compiler report](../papers/relay-2027-01-01b/Draft-R551/Archive-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside551.cs`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L49) | — | — |
| [`Inside551.size_pos`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L53) | — | — |
| [`Inside551.common`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L57) | — | — |
| [`Inside551.mean_first`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L68) | — | — |
| [`Inside551.accept_first`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L78) | — | — |
| [`Inside551.p_range`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L80) | — | — |
| [`Inside551.r_range`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L86) | — | — |
| [`Inside551.centered`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L92) | — | — |
| [`Inside551.first_bound`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L101) | — | — |
| [`Inside551.letter_sum`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L105) | — | — |
| [`Inside551.second_bound`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L110) | — | — |
| [`Inside551.q_nonneg`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L132) | — | — |
| [`Inside551.scalar_bound`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L135) | — | — |
| [`Inside551.lower_bound`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L171) | — | — |
| [`Inside551.rejected`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L188) | — | — |
| [`Inside551.reject_mean`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L194) | — | — |
| [`Inside551.reassign`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L201) | — | — |
| [`Inside551.random_floor`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L208) | — | — |
| [`Inside551.one_clean`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L213) | — | — |
| [`Inside551.axis_dot`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L266) | — | — |
| [`Inside551.mid_leaf`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L271) | — | — |
| [`Inside551.mid_mid`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L274) | — | — |
| [`Inside551.ray_dot`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L283) | — | — |
| [`Inside551.ray_hub`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L304) | — | — |
| [`Inside551.ray_pad`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L308) | — | — |
| [`Inside551.combo_dot`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L314) | — | — |
| [`Inside551.states_combo`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L326) | — | — |
| [`Inside551.states_dot`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L330) | — | — |
| [`Inside551.line_project`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L341) | — | — |
| [`Inside551.aim_norm`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L350) | — | — |
| [`Inside551.aim_hit`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L358) | — | — |
| [`Inside551.aim_miss`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L365) | — | — |
| [`Inside551.partition_sum`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L377) | — | — |
| [`Inside551.choose_nonneg`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L388) | — | — |
| [`Inside551.choose_sq`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L404) | — | — |
| [`Inside551.model_p`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L426) | — | — |
| [`Inside551.model_accept`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L440) | — | — |
| [`Inside551.lower_attained`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L448) | — | — |
| [`Inside551.upper_attained`](../papers/relay-2027-01-01b/Draft-R551/Archive.lean#L470) | — | — |

## Draft-R552.Archive

[Open `papers/relay-2027-01-01b/Draft-R552/Archive.lean`](../papers/relay-2027-01-01b/Draft-R552/Archive.lean) · 340 lines · [Study](../papers/relay-2027-01-01b/Draft-R552/README.md) · [Compiler report](../papers/relay-2027-01-01b/Draft-R552/Archive-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside552.joined`](../papers/relay-2027-01-01b/Draft-R552/Archive.lean#L24) | — | — |
| [`Inside552.weighted`](../papers/relay-2027-01-01b/Draft-R552/Archive.lean#L36) | — | — |
| [`Inside552.multiply`](../papers/relay-2027-01-01b/Draft-R552/Archive.lean#L53) | — | — |
| [`Inside552.seen_product`](../papers/relay-2027-01-01b/Draft-R552/Archive.lean#L77) | — | — |
| [`Inside552.copies`](../papers/relay-2027-01-01b/Draft-R552/Archive.lean#L89) | — | — |
| [`Inside552.seen_total`](../papers/relay-2027-01-01b/Draft-R552/Archive.lean#L97) | — | — |
| [`Inside552.seen_split`](../papers/relay-2027-01-01b/Draft-R552/Archive.lean#L101) | — | — |
| [`Inside552.marker`](../papers/relay-2027-01-01b/Draft-R552/Archive.lean#L114) | — | — |
| [`Inside552.finite_bound`](../papers/relay-2027-01-01b/Draft-R552/Archive.lean#L126) | — | — |
| [`Inside552.inferred`](../papers/relay-2027-01-01b/Draft-R552/Archive.lean#L133) | — | — |
| [`Inside552.counts`](../papers/relay-2027-01-01b/Draft-R552/Archive.lean#L143) | — | — |
| [`Inside552.quantum_plain`](../papers/relay-2027-01-01b/Draft-R552/Archive.lean#L147) | — | — |
| [`Inside552.plain_and_reverse`](../papers/relay-2027-01-01b/Draft-R552/Archive.lean#L158) | — | — |
| [`Inside552.quiet`](../papers/relay-2027-01-01b/Draft-R552/Archive.lean#L170) | — | — |
| [`Inside552.alternatives`](../papers/relay-2027-01-01b/Draft-R552/Archive.lean#L180) | — | — |
| [`Inside552.seen_power`](../papers/relay-2027-01-01b/Draft-R552/Archive.lean#L189) | — | — |
| [`Inside552.nonnegative_character`](../papers/relay-2027-01-01b/Draft-R552/Archive.lean#L200) | — | — |
| [`Inside552.dip`](../papers/relay-2027-01-01b/Draft-R552/Archive.lean#L213) | — | — |
| [`Inside552.dip_and_reverse`](../papers/relay-2027-01-01b/Draft-R552/Archive.lean#L248) | — | — |
| [`Inside552.list_iff`](../papers/relay-2027-01-01b/Draft-R552/Archive.lean#L265) | — | — |
| [`Inside552.unsigned_reconstruction`](../papers/relay-2027-01-01b/Draft-R552/Archive.lean#L282) | — | — |
| [`Inside552.half_short`](../papers/relay-2027-01-01b/Draft-R552/Archive.lean#L290) | — | — |
| [`Inside552.half_quiet`](../papers/relay-2027-01-01b/Draft-R552/Archive.lean#L297) | — | — |
| [`Inside552.half_fails`](../papers/relay-2027-01-01b/Draft-R552/Archive.lean#L302) | — | — |

## Draft-R553.Archive

[Open `papers/relay-2027-01-01b/Draft-R553/Archive.lean`](../papers/relay-2027-01-01b/Draft-R553/Archive.lean) · 334 lines · [Study](../papers/relay-2027-01-01b/Draft-R553/README.md) · [Compiler report](../papers/relay-2027-01-01b/Draft-R553/Archive-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside553.fixed`](../papers/relay-2027-01-01b/Draft-R553/Archive.lean#L20) | — | — |
| [`Inside553.spell`](../papers/relay-2027-01-01b/Draft-R553/Archive.lean#L29) | — | — |
| [`Inside553.fixed_pos`](../papers/relay-2027-01-01b/Draft-R553/Archive.lean#L43) | — | — |
| [`Inside553.clean_one`](../papers/relay-2027-01-01b/Draft-R553/Archive.lean#L63) | — | — |
| [`Inside553.padding`](../papers/relay-2027-01-01b/Draft-R553/Archive.lean#L66) | — | — |
| [`Inside553.map_single`](../papers/relay-2027-01-01b/Draft-R553/Archive.lean#L81) | — | — |
| [`Inside553.expanded`](../papers/relay-2027-01-01b/Draft-R553/Archive.lean#L88) | — | — |
| [`Inside553.separated`](../papers/relay-2027-01-01b/Draft-R553/Archive.lean#L98) | — | — |
| [`Inside553.limiting`](../papers/relay-2027-01-01b/Draft-R553/Archive.lean#L139) | — | — |
| [`Inside553.moment`](../papers/relay-2027-01-01b/Draft-R553/Archive.lean#L149) | — | — |
| [`Inside553.closed_pair`](../papers/relay-2027-01-01b/Draft-R553/Archive.lean#L179) | — | — |
| [`Inside553.echoed`](../papers/relay-2027-01-01b/Draft-R553/Archive.lean#L183) | — | — |
| [`Inside553.lift_self`](../papers/relay-2027-01-01b/Draft-R553/Archive.lean#L186) | — | — |
| [`Inside553.local_short`](../papers/relay-2027-01-01b/Draft-R553/Archive.lean#L207) | — | — |
| [`Inside553.square_split`](../papers/relay-2027-01-01b/Draft-R553/Archive.lean#L231) | — | — |
| [`Inside553.twice_quad`](../papers/relay-2027-01-01b/Draft-R553/Archive.lean#L240) | — | — |
| [`Inside553.flag_iff`](../papers/relay-2027-01-01b/Draft-R553/Archive.lean#L248) | — | — |
| [`Inside553.solid_iff`](../papers/relay-2027-01-01b/Draft-R553/Archive.lean#L275) | — | — |
| [`Inside553.representable`](../papers/relay-2027-01-01b/Draft-R553/Archive.lean#L278) | — | — |
| [`Inside553.flag_reconstruction`](../papers/relay-2027-01-01b/Draft-R553/Archive.lean#L292) | — | — |

## Draft-R553.Mix

[Open `papers/relay-2027-01-01b/Draft-R553/Mix.lean`](../papers/relay-2027-01-01b/Draft-R553/Mix.lean) · 49 lines · [Study](../papers/relay-2027-01-01b/Draft-R553/README.md) · [Compiler report](../papers/relay-2027-01-01b/Draft-R553/Mix-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`After552.slope`](../papers/relay-2027-01-01b/Draft-R553/Mix.lean#L6) | — | — |
| [`After552.calibrate`](../papers/relay-2027-01-01b/Draft-R553/Mix.lean#L13) | Scale the nearly silent list by n+1 with (n+1)^2 placements per orientation. | — |
| [`After552.norm_formula`](../papers/relay-2027-01-01b/Draft-R553/Mix.lean#L21) | — | — |
| [`After552.twice`](../papers/relay-2027-01-01b/Draft-R553/Mix.lean#L28) | — | — |
| [`After552.recover`](../papers/relay-2027-01-01b/Draft-R553/Mix.lean#L33) | — | — |
| [`After552.negative_three`](../papers/relay-2027-01-01b/Draft-R553/Mix.lean#L37) | — | — |
