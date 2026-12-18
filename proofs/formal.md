# Composition and rescue windows

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../formal/) · [Workflow](../.github/workflows/lean.yml)

The BoundedObserver library and RescueWindow share a build. The workflow audits axioms and replays both modules.

[BoundedObserver guide](../formal/BoundedObserver/README.md) · [RescueWindow scope](../formal/README.md)

| Module | Purpose | Named results |
| --- | --- | ---: |
| [BoundedObserver](#boundedobserver) | The Bounded Observer: machine-checked spine | 0 |
| [BoundedObserver.Audit](#boundedobserveraudit) | Axiom report for the public declarations | 0 |
| [BoundedObserver.Ceiling](#boundedobserverceiling) | Reading the ceiling off three measurements | 5 |
| [BoundedObserver.Dial](#boundedobserverdial) | The one-horizon dial on \[0, 1) | 19 |
| [BoundedObserver.Einstein](#boundedobservereinstein) | The two-horizon law on (-1, 1) | 24 |
| [BoundedObserver.Existence.Basic](#boundedobserverexistencebasic) | Existence of the rapidity, part 1: the states as an ordered monoid | 18 |
| [BoundedObserver.Existence.Chart](#boundedobserverexistencechart) | Existence of the rapidity, part 3: the chart | 12 |
| [BoundedObserver.Existence.Group](#boundedobserverexistencegroup) | Existence of the rapidity, part 2: the states are an Archimedean ordered group | 13 |
| [BoundedObserver.Extensions.SoftMax](#boundedobserverextensionssoftmax) | Extension test: winner-takes-all as the edge of a lawful family | 13 |
| [BoundedObserver.Fibre](#boundedobserverfibre) | The fibre criterion | 7 |
| [BoundedObserver.Flow](#boundedobserverflow) | One flow on both sides of the edge | 4 |
| [BoundedObserver.History](#boundedobserverhistory) | The present is the sum of the past | 2 |
| [BoundedObserver.Law](#boundedobserverlaw) | A lawful bounded quantity, given its rapidity | 9 |
| [BoundedObserver.Logit](#boundedobserverlogit) | The logit law on (0, 1) | 12 |
| [BoundedObserver.Projective](#boundedobserverprojective) | Scale-blind observation and the cross-ratio | 5 |
| [BoundedObserver.Tactics](#boundedobservertactics) | One algebra tactic | 0 |
| [BoundedObserver.Trichotomy](#boundedobservertrichotomy) | The trichotomy | 8 |
| [BoundedObserver.Units](#boundedobserverunits) | Own units | 3 |
| [BoundedObserver.Verdict](#boundedobserververdict) | The test a proposed law must pass | 16 |
| [RescueWindow](#rescuewindow) | Finite rescue windows: machine-checked core | 150 |

## BoundedObserver

[Open `formal/BoundedObserver.lean`](../formal/BoundedObserver.lean) · 26 lines

This source has no named theorem or lemma declarations.

## BoundedObserver.Audit

[Open `formal/BoundedObserver/Audit.lean`](../formal/BoundedObserver/Audit.lean) · 197 lines

This source has no named theorem or lemma declarations.

## BoundedObserver.Ceiling

[Open `formal/BoundedObserver/Ceiling.lean`](../formal/BoundedObserver/Ceiling.lean) · 69 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BoundedObserver.ladd_one`](../formal/BoundedObserver/Ceiling.lean#L33) | With ceiling 1 the law is Einstein composition. | [ceiling-from-three-readings](claims.md#ceiling-from-three-readings) |
| [`BoundedObserver.ladd_eq`](../formal/BoundedObserver/Ceiling.lean#L37) | — | — |
| [`BoundedObserver.ceiling_identity`](../formal/BoundedObserver/Ceiling.lean#L48) | Capstone Theorem 17, in the form that needs no division: ℓ² (a + b - s) = a b s. | [ceiling-from-three-readings](claims.md#ceiling-from-three-readings) |
| [`BoundedObserver.ceiling_sq_eq`](../formal/BoundedObserver/Ceiling.lean#L56) | Capstone Theorem 17: the ceiling from three readings. | [ceiling-from-three-readings](claims.md#ceiling-from-three-readings) |
| [`BoundedObserver.ladd_sub_add`](../formal/BoundedObserver/Ceiling.lean#L62) | The shortfall of the combination below the sum. | [ceiling-from-three-readings](claims.md#ceiling-from-three-readings) |

## BoundedObserver.Dial

[Open `formal/BoundedObserver/Dial.lean`](../formal/BoundedObserver/Dial.lean) · 204 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BoundedObserver.dial_den_pos`](../formal/BoundedObserver/Dial.lean#L40) | — | — |
| [`BoundedObserver.one_sub_dial`](../formal/BoundedObserver/Dial.lean#L46) | — | — |
| [`BoundedObserver.one_sub_alpha_dial`](../formal/BoundedObserver/Dial.lean#L52) | — | — |
| [`BoundedObserver.dial_lt_one`](../formal/BoundedObserver/Dial.lean#L58) | The horizon at 1 is not reached by combining two effects. | [one-horizon-dial](claims.md#one-horizon-dial) |
| [`BoundedObserver.dial_nonneg`](../formal/BoundedObserver/Dial.lean#L66) | — | [one-horizon-dial](claims.md#one-horizon-dial) |
| [`BoundedObserver.dial_ratio`](../formal/BoundedObserver/Dial.lean#L76) | The additive coordinate of the dial: the ratio (1 - α e) / (1 - e) is multiplicative. | [one-horizon-dial](claims.md#one-horizon-dial) |
| [`BoundedObserver.dial_bliss`](../formal/BoundedObserver/Dial.lean#L87) | α = 0 is Bliss independence. | [one-horizon-dial](claims.md#one-horizon-dial) |
| [`BoundedObserver.bliss_survival_mul`](../formal/BoundedObserver/Dial.lean#L92) | At the Bliss point the surviving fractions multiply. | [one-horizon-dial](claims.md#one-horizon-dial) |
| [`BoundedObserver.loewe_odds_add`](../formal/BoundedObserver/Dial.lean#L97) | α = 1 is Loewe additivity for Hill slope 1: odds add. | [one-horizon-dial](claims.md#one-horizon-dial) |
| [`BoundedObserver.dial_neg_one`](../formal/BoundedObserver/Dial.lean#L111) | α = -1 is the Einstein formula. | [one-horizon-dial](claims.md#one-horizon-dial) |
| [`BoundedObserver.dcombine_nil`](../formal/BoundedObserver/Dial.lean#L118) | — | — |
| [`BoundedObserver.dcombine_cons`](../formal/BoundedObserver/Dial.lean#L120) | — | — |
| [`BoundedObserver.dcombine_mem`](../formal/BoundedObserver/Dial.lean#L124) | Capstone Theorem 2 for the dial: no finite sequence of effects, each below 1, combines to 1. | [law-monoid-case](claims.md#law-monoid-case) |
| [`BoundedObserver.dial_ratio_pos`](../formal/BoundedObserver/Dial.lean#L142) | — | — |
| [`BoundedObserver.dialRap_dial`](../formal/BoundedObserver/Dial.lean#L149) | The dial is addition in its own coordinate. | [one-horizon-dial](claims.md#one-horizon-dial) |
| [`BoundedObserver.dialRap_lt`](../formal/BoundedObserver/Dial.lean#L156) | The dial's coordinate increases with the effect. | — |
| [`BoundedObserver.dialRap_onto`](../formal/BoundedObserver/Dial.lean#L168) | Capstone Theorem 2 for the dial: every nonnegative number is the coordinate of an effect below 1. The horizon at 1 sits at infinity in the dial's own coordinate. | [law-monoid-case](claims.md#law-monoid-case) |
| [`BoundedObserver.dial_ruler`](../formal/BoundedObserver/Dial.lean#L187) | Verdict for the dial with α &lt; 1, part 1: it has a ruler on \[0, 1). | [law-monoid-case](claims.md#law-monoid-case) |
| [`BoundedObserver.dial_not_lawful`](../formal/BoundedObserver/Dial.lean#L201) | Verdict for the dial, part 2: on \[0, 1) it is not lawful in the sense of capstone Theorem 1, whatever the value of α. The state of no effect is a floor that is occupied, so the coordinate cannot cover the whole line. | [law-monoid-case](claims.md#law-monoid-case) |

## BoundedObserver.Einstein

[Open `formal/BoundedObserver/Einstein.lean`](../formal/BoundedObserver/Einstein.lean) · 227 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BoundedObserver.one_add_mul_pos`](../formal/BoundedObserver/Einstein.lean#L39) | — | — |
| [`BoundedObserver.one_sub_eadd`](../formal/BoundedObserver/Einstein.lean#L44) | — | — |
| [`BoundedObserver.one_add_eadd`](../formal/BoundedObserver/Einstein.lean#L49) | — | — |
| [`BoundedObserver.eadd_lt_one`](../formal/BoundedObserver/Einstein.lean#L55) | The upper horizon is not reached by combining two states. | — |
| [`BoundedObserver.neg_one_lt_eadd`](../formal/BoundedObserver/Einstein.lean#L64) | The lower horizon is not reached by combining two states. | — |
| [`BoundedObserver.eadd_comm`](../formal/BoundedObserver/Einstein.lean#L72) | — | — |
| [`BoundedObserver.eadd_zero`](../formal/BoundedObserver/Einstein.lean#L77) | The state of rest is neutral (condition C4). | — |
| [`BoundedObserver.eadd_neg`](../formal/BoundedObserver/Einstein.lean#L82) | Every change has an opposite change. | — |
| [`BoundedObserver.rap_eadd`](../formal/BoundedObserver/Einstein.lean#L87) | Rapidity is additive: Einstein composition is addition in the rapidity chart. | — |
| [`BoundedObserver.one_sub_unrap`](../formal/BoundedObserver/Einstein.lean#L102) | — | — |
| [`BoundedObserver.one_add_unrap`](../formal/BoundedObserver/Einstein.lean#L107) | — | — |
| [`BoundedObserver.unrap_lt_one`](../formal/BoundedObserver/Einstein.lean#L112) | — | — |
| [`BoundedObserver.neg_one_lt_unrap`](../formal/BoundedObserver/Einstein.lean#L117) | — | — |
| [`BoundedObserver.rap_unrap`](../formal/BoundedObserver/Einstein.lean#L123) | unrap followed by rap is the identity. | — |
| [`BoundedObserver.unrap_rap`](../formal/BoundedObserver/Einstein.lean#L134) | rap followed by unrap is the identity on (-1, 1). | — |
| [`BoundedObserver.rap_injOn`](../formal/BoundedObserver/Einstein.lean#L150) | Two states in (-1, 1) with the same rapidity are the same state. | — |
| [`BoundedObserver.rap_lt_rap`](../formal/BoundedObserver/Einstein.lean#L157) | Rapidity increases with the state. | — |
| [`BoundedObserver.rap_surjective`](../formal/BoundedObserver/Einstein.lean#L167) | The horizon theorem, concrete form: every real number, however large, is the rapidity of a state strictly inside (-1, 1). Both ends of the interval sit at infinite rapidity. | — |
| [`BoundedObserver.eadd_assoc`](../formal/BoundedObserver/Einstein.lean#L171) | Grouping does not matter (condition C2). | — |
| [`BoundedObserver.combine_nil`](../formal/BoundedObserver/Einstein.lean#L186) | — | — |
| [`BoundedObserver.combine_cons`](../formal/BoundedObserver/Einstein.lean#L188) | — | — |
| [`BoundedObserver.combine_mem_and_rap`](../formal/BoundedObserver/Einstein.lean#L193) | Capstone Theorems 1 and 9. No finite sequence of changes, each strictly inside (-1, 1), reaches either end, and the rapidity of the result is the sum of the rapidities of the changes: the present is the sum of the past. | [present-is-sum-of-past](claims.md#present-is-sum-of-past) |
| [`BoundedObserver.combine_perm`](../formal/BoundedObserver/Einstein.lean#L211) | Capstone Proposition 6, one-dimensional case: the result of a sequence of changes does not depend on their order. | [order-forgotten](claims.md#order-forgotten) |
| [`BoundedObserver.einstein_chart`](../formal/BoundedObserver/Einstein.lean#L221) | The Einstein law is a lawful bounded law in the sense of Chart. | — |

## BoundedObserver.Existence.Basic

[Open `formal/BoundedObserver/Existence/Basic.lean`](../formal/BoundedObserver/Existence/Basic.lean) · 182 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BoundedObserver.Pt.add_val`](../formal/BoundedObserver/Existence/Basic.lean#L72) | — | — |
| [`BoundedObserver.Pt.zero_val`](../formal/BoundedObserver/Existence/Basic.lean#L74) | — | — |
| [`BoundedObserver.Pt.le_iff`](../formal/BoundedObserver/Existence/Basic.lean#L79) | — | — |
| [`BoundedObserver.Pt.lt_iff`](../formal/BoundedObserver/Existence/Basic.lean#L81) | — | — |
| [`BoundedObserver.Pt.add_lt_add_left'`](../formal/BoundedObserver/Existence/Basic.lean#L90) | C3 on the right: adding the same state on the left keeps strict order. | — |
| [`BoundedObserver.Pt.add_lt_add_right'`](../formal/BoundedObserver/Existence/Basic.lean#L94) | C3 on the left: adding the same state on the right keeps strict order. | — |
| [`BoundedObserver.Pt.add_le_add_left'`](../formal/BoundedObserver/Existence/Basic.lean#L97) | — | — |
| [`BoundedObserver.Pt.add_le_add_right'`](../formal/BoundedObserver/Existence/Basic.lean#L103) | — | — |
| [`BoundedObserver.Pt.lt_add_of_pos`](../formal/BoundedObserver/Existence/Basic.lean#L109) | — | — |
| [`BoundedObserver.Pt.add_lt_of_neg`](../formal/BoundedObserver/Existence/Basic.lean#L114) | — | — |
| [`BoundedObserver.Pt.nsmul_nonneg'`](../formal/BoundedObserver/Existence/Basic.lean#L119) | — | — |
| [`BoundedObserver.Pt.nsmul_nonpos'`](../formal/BoundedObserver/Existence/Basic.lean#L128) | — | — |
| [`BoundedObserver.Pt.Icc_subset`](../formal/BoundedObserver/Existence/Basic.lean#L138) | The states between two states are states. | — |
| [`BoundedObserver.Pt.exists_pos`](../formal/BoundedObserver/Existence/Basic.lean#L141) | There is a state above the neutral state. | — |
| [`BoundedObserver.Pt.exists_neg`](../formal/BoundedObserver/Existence/Basic.lean#L146) | There is a state below the neutral state. | — |
| [`BoundedObserver.Pt.exists_between_zero`](../formal/BoundedObserver/Existence/Basic.lean#L151) | Between the neutral state and any state above it there is another state. | — |
| [`BoundedObserver.Pt.exists_add_eq_right`](../formal/BoundedObserver/Existence/Basic.lean#L163) | C1 in the second argument, as an intermediate value property: every state between a + x and a + y is a + z for some z between x and y. | — |
| [`BoundedObserver.Pt.exists_add_eq_left`](../formal/BoundedObserver/Existence/Basic.lean#L172) | C1 in the first argument, as an intermediate value property. | — |

## BoundedObserver.Existence.Chart

[Open `formal/BoundedObserver/Existence/Chart.lean`](../formal/BoundedObserver/Existence/Chart.lean) · 217 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BoundedObserver.Pt.emb_lt`](../formal/BoundedObserver/Existence/Chart.lean#L43) | An injective increasing additive map is strictly increasing. | — |
| [`BoundedObserver.Pt.lt_of_emb_lt`](../formal/BoundedObserver/Existence/Chart.lean#L47) | — | — |
| [`BoundedObserver.Pt.exists_small`](../formal/BoundedObserver/Existence/Chart.lean#L52) | The embedding takes arbitrarily small positive values. | — |
| [`BoundedObserver.Pt.exists_emb_eq`](../formal/BoundedObserver/Existence/Chart.lean#L83) | Every value between 0 and the image of a state is the image of a state. | — |
| [`BoundedObserver.Pt.emb_surjective`](../formal/BoundedObserver/Existence/Chart.lean#L133) | The embedding covers the whole line. | [law-existence](claims.md#law-existence) |
| [`BoundedObserver.Pt.chartOf_val`](../formal/BoundedObserver/Existence/Chart.lean#L157) | — | — |
| [`BoundedObserver.Conditions.lawful`](../formal/BoundedObserver/Existence/Chart.lean#L166) | Capstone Theorem 1, existence. A law that meets conditions C1 to C4, with its neutral state inside the set of states, has a rapidity chart: an increasing coordinate that turns the law into addition and covers the whole line.… | [law-existence](claims.md#law-existence) |
| [`BoundedObserver.Conditions.isLawful`](../formal/BoundedObserver/Existence/Chart.lean#L184) | A law that meets C1 to C4 is lawful. | [law-existence](claims.md#law-existence) |
| [`BoundedObserver.Conditions.comm`](../formal/BoundedObserver/Existence/Chart.lean#L190) | A law that meets C1 to C4 is commutative, although commutativity is not one of the conditions. A single scalar law cannot record the order of its inputs. | [law-consequences](claims.md#law-consequences) |
| [`BoundedObserver.Conditions.no_greatest`](../formal/BoundedObserver/Existence/Chart.lean#L196) | The upper end of the set of states is not a state: above every state there is another. | [law-consequences](claims.md#law-consequences) |
| [`BoundedObserver.Conditions.no_least`](../formal/BoundedObserver/Existence/Chart.lean#L202) | The lower end of the set of states is not a state either. | [law-consequences](claims.md#law-consequences) |
| [`BoundedObserver.Conditions.unique_up_to_scale`](../formal/BoundedObserver/Existence/Chart.lean#L208) | Any two rulers for a law that meets C1 to C4 differ by a positive factor: the law fixes its own coordinate up to the choice of unit. | [law-own-units](claims.md#law-own-units) |

## BoundedObserver.Existence.Group

[Open `formal/BoundedObserver/Existence/Group.lean`](../formal/BoundedObserver/Existence/Group.lean) · 281 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BoundedObserver.Pt.unbounded_above`](../formal/BoundedObserver/Existence/Group.lean#L32) | A sequence of states that climbs by the same positive step each time passes every state. | [law-existence](claims.md#law-existence) |
| [`BoundedObserver.Pt.unbounded_below`](../formal/BoundedObserver/Existence/Group.lean#L72) | A sequence of states that falls by the same negative step each time passes every state. | — |
| [`BoundedObserver.Pt.exists_lt_nsmul`](../formal/BoundedObserver/Existence/Group.lean#L113) | The Archimedean property: the multiples of a state above the neutral state pass every state. | — |
| [`BoundedObserver.Pt.exists_right_neg`](../formal/BoundedObserver/Existence/Group.lean#L117) | Every state has an opposite on the right. | [law-existence](claims.md#law-existence) |
| [`BoundedObserver.Pt.add_neg_self'`](../formal/BoundedObserver/Existence/Group.lean#L146) | — | — |
| [`BoundedObserver.Pt.neg_add_self'`](../formal/BoundedObserver/Existence/Group.lean#L148) | — | — |
| [`BoundedObserver.Pt.neg_pos_of_neg`](../formal/BoundedObserver/Existence/Group.lean#L164) | — | — |
| [`BoundedObserver.Pt.neg_neg_of_pos`](../formal/BoundedObserver/Existence/Group.lean#L169) | — | — |
| [`BoundedObserver.Pt.neg_le_neg'`](../formal/BoundedObserver/Existence/Group.lean#L174) | — | — |
| [`BoundedObserver.Pt.exists_half`](../formal/BoundedObserver/Existence/Group.lean#L184) | Every state above the neutral state can be halved, in the sense d + d ≤ c. | — |
| [`BoundedObserver.Pt.exists_floor`](../formal/BoundedObserver/Existence/Group.lean#L202) | Every state at or above the neutral state sits between two consecutive multiples of any state above the neutral state. | — |
| [`BoundedObserver.Pt.add_comm_of_pos`](../formal/BoundedObserver/Existence/Group.lean#L220) | Hölder's argument: two states above the neutral state commute. | — |
| [`BoundedObserver.Pt.add_comm'`](../formal/BoundedObserver/Existence/Group.lean#L254) | The law is commutative. This is a consequence of C1 to C4, not one of them. | [law-existence](claims.md#law-existence) |

## BoundedObserver.Extensions.SoftMax

[Open `formal/BoundedObserver/Extensions/SoftMax.lean`](../formal/BoundedObserver/Extensions/SoftMax.lean) · 162 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BoundedObserver.mul_smax`](../formal/BoundedObserver/Extensions/SoftMax.lean#L42) | — | — |
| [`BoundedObserver.exp_smax`](../formal/BoundedObserver/Extensions/SoftMax.lean#L48) | The soft maximum is addition in the chart exp (β x). | — |
| [`BoundedObserver.smax_assoc`](../formal/BoundedObserver/Extensions/SoftMax.lean#L54) | Grouping does not matter for the soft maximum. | [ext-soft-maximum](claims.md#ext-soft-maximum) |
| [`BoundedObserver.le_smax_left`](../formal/BoundedObserver/Extensions/SoftMax.lean#L62) | — | — |
| [`BoundedObserver.le_smax_right`](../formal/BoundedObserver/Extensions/SoftMax.lean#L73) | — | — |
| [`BoundedObserver.max_le_smax`](../formal/BoundedObserver/Extensions/SoftMax.lean#L85) | The soft maximum is never below the maximum. | [ext-soft-maximum](claims.md#ext-soft-maximum) |
| [`BoundedObserver.smax_le_max_add`](../formal/BoundedObserver/Extensions/SoftMax.lean#L89) | The soft maximum exceeds the maximum by at most log 2 / β. | [ext-soft-maximum](claims.md#ext-soft-maximum) |
| [`BoundedObserver.max_not_cancellative`](../formal/BoundedObserver/Extensions/SoftMax.lean#L111) | The maximum is not cancellative: max 1 0 = max 1 (-1) although 0 ≠ -1. A law of this kind erases a distinction and has no rapidity. It is Case II of capstone Proposition 1. | [closure-trichotomy](claims.md#closure-trichotomy) · [ext-maximum](claims.md#ext-maximum) |
| [`BoundedObserver.lt_smax_left`](../formal/BoundedObserver/Extensions/SoftMax.lean#L116) | Combining through the soft maximum always moves the state up. | [ext-soft-maximum](claims.md#ext-soft-maximum) |
| [`BoundedObserver.smax_ruler`](../formal/BoundedObserver/Extensions/SoftMax.lean#L131) | Verdict for the soft maximum, part 1: it has a ruler. In the coordinate exp (β x) it is addition, so order and grouping cannot matter and no distinction is erased. | [ext-soft-maximum](claims.md#ext-soft-maximum) |
| [`BoundedObserver.smax_not_lawful`](../formal/BoundedObserver/Extensions/SoftMax.lean#L144) | Verdict for the soft maximum, part 2: it is not lawful in the sense of capstone Theorem 1. It has no neutral state, because every combination moves the state up. It is one-sided accumulation. | [ext-soft-maximum](claims.md#ext-soft-maximum) |
| [`BoundedObserver.max_no_ruler`](../formal/BoundedObserver/Extensions/SoftMax.lean#L151) | Verdict for the maximum, winner-takes-all: no ruler. No coordinate of any kind turns it into addition, because it erases a distinction. | [closure-trichotomy](claims.md#closure-trichotomy) · [ext-maximum](claims.md#ext-maximum) |
| [`BoundedObserver.max_not_lawful`](../formal/BoundedObserver/Extensions/SoftMax.lean#L159) | So the maximum is not lawful either. | [ext-maximum](claims.md#ext-maximum) |

## BoundedObserver.Fibre

[Open `formal/BoundedObserver/Fibre.lean`](../formal/BoundedObserver/Fibre.lean) · 121 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BoundedObserver.mem_fibre_self`](../formal/BoundedObserver/Fibre.lean#L41) | — | — |
| [`BoundedObserver.determined_sound`](../formal/BoundedObserver/Fibre.lean#L46) | If the answer is determined, any state consistent with the record gives the true answer. | [fibre-criterion](claims.md#fibre-criterion) |
| [`BoundedObserver.undetermined_no_safe_answer`](../formal/BoundedObserver/Fibre.lean#L53) | If the answer is not determined, every point answer is wrong for some state consistent with the record. Answering anyway selects a point from a set the record never narrowed. | [fibre-criterion](claims.md#fibre-criterion) |
| [`BoundedObserver.determined_of_refines`](../formal/BoundedObserver/Fibre.lean#L67) | More data never un-determines an answer. If the record obs' refines the record obs, then whatever the coarser record determines, the finer record determines. | [fibre-criterion](claims.md#fibre-criterion) |
| [`BoundedObserver.abstain_sound`](../formal/BoundedObserver/Fibre.lean#L84) | Abstention is sound. An observer that gives an answer only when the record determines it, and then gives the answer of a state consistent with the record, is never wrong. | [fibre-criterion](claims.md#fibre-criterion) |
| [`BoundedObserver.law_exists_iff`](../formal/BoundedObserver/Fibre.lean#L96) | Capstone Theorem 10 (state and law descent) and Proposition 1, Case I, in their logical core. A law for the future exists on a proposed present x exactly when histories that x cannot tell apart have the same future. Where two… | [closure-trichotomy](claims.md#closure-trichotomy) · [state-law-descent](claims.md#state-law-descent) |
| [`BoundedObserver.factors_iff_determined`](../formal/BoundedObserver/Fibre.lean#L110) | The October 2026 capstone's Theorem 2 (physical completion criterion), second half: an observable is a function of the data exactly when it is determined on every fibre of the data. | [closure-trichotomy](claims.md#closure-trichotomy) · [state-law-descent](claims.md#state-law-descent) |

## BoundedObserver.Flow

[Open `formal/BoundedObserver/Flow.lean`](../formal/BoundedObserver/Flow.lean) · 75 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BoundedObserver.rapc_one`](../formal/BoundedObserver/Flow.lean#L39) | With ceiling 1 this is the rapidity of the Einstein law. | — |
| [`BoundedObserver.flow_is_translation`](../formal/BoundedObserver/Flow.lean#L44) | On the viable side the normal form is uniform motion in rapidity. If dx/dt = M (c² - x²) at time t, and x t lies strictly between the equilibria -c and c, then the rapidity of x changes at the constant rate M c. | [constant-drive](claims.md#constant-drive) · [one-clock](claims.md#one-clock) |
| [`BoundedObserver.returnRate_eq_two_mul`](../formal/BoundedObserver/Flow.lean#L60) | The return rate at viable-side depth c² is twice the rapidity rate M c. | [one-clock](claims.md#one-clock) |
| [`BoundedObserver.one_clock`](../formal/BoundedObserver/Flow.lean#L68) | One clock on both sides. The passage time at failing-side depth a is the passage angle divided by half the return rate at the mirrored viable-side depth a. | [one-clock](claims.md#one-clock) |

## BoundedObserver.History

[Open `formal/BoundedObserver/History.lean`](../formal/BoundedObserver/History.lean) · 53 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BoundedObserver.Chart.foldr_mem_and_sum`](../formal/BoundedObserver/History.lean#L26) | Capstone Theorem 9: the state after a finite sequence of changes is inside the set of states, and its rapidity is the sum of the rapidities of the changes. | [present-is-sum-of-past](claims.md#present-is-sum-of-past) · [boundary-arrival](claims.md#boundary-arrival) |
| [`BoundedObserver.Chart.foldr_perm`](../formal/BoundedObserver/History.lean#L43) | Capstone Proposition 6, one-dimensional case: the state after a sequence of changes does not depend on the order of the changes. | [order-forgotten](claims.md#order-forgotten) |

## BoundedObserver.Law

[Open `formal/BoundedObserver/Law.lean`](../formal/BoundedObserver/Law.lean) · 152 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BoundedObserver.Chart.injOn`](../formal/BoundedObserver/Law.lean#L32) | Two states with the same rapidity are the same state. | — |
| [`BoundedObserver.Chart.comm`](../formal/BoundedObserver/Law.lean#L41) | A single scalar law cannot store the order of its inputs (capstone Theorem 1, last remark, and Proposition 6). | [law-consequences](claims.md#law-consequences) |
| [`BoundedObserver.Chart.assoc`](../formal/BoundedObserver/Law.lean#L48) | Grouping does not matter (condition C2, recovered from the chart). | [law-consequences](claims.md#law-consequences) |
| [`BoundedObserver.Chart.exists_gt`](../formal/BoundedObserver/Law.lean#L56) | The upper end is not attained: above every state in I there is another state in I. | [law-consequences](claims.md#law-consequences) |
| [`BoundedObserver.Chart.exists_lt`](../formal/BoundedObserver/Law.lean#L69) | The lower end is not attained either. | [law-consequences](claims.md#law-consequences) |
| [`BoundedObserver.Chart.exists_neutral`](../formal/BoundedObserver/Law.lean#L82) | There is a neutral state, the state of zero rapidity (condition C4, recovered). | [law-consequences](claims.md#law-consequences) |
| [`BoundedObserver.Chart.exists_inverse`](../formal/BoundedObserver/Law.lean#L94) | Every change can be undone by another change inside I. | [law-consequences](claims.md#law-consequences) |
| [`BoundedObserver.Chart.shift_invariant`](../formal/BoundedObserver/Law.lean#L103) | Capstone Theorem 12, the invariance principle: composing with a fixed change m shifts the rapidity by the same amount ψ m whatever the starting state. | [invariance](claims.md#invariance) |
| [`BoundedObserver.additive_interval_is_everything`](../formal/BoundedObserver/Law.lean#L112) | The step of capstone Theorem 1 that is not Aczél's: a set of reals that contains every number within ε of zero and is closed under addition is the whole line. So a rapidity whose range is such a set has both ends at infinity. | [law-ends-at-infinity](claims.md#law-ends-at-infinity) |

## BoundedObserver.Logit

[Open `formal/BoundedObserver/Logit.lean`](../formal/BoundedObserver/Logit.lean) · 139 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BoundedObserver.padd_den_pos`](../formal/BoundedObserver/Logit.lean#L31) | — | — |
| [`BoundedObserver.one_sub_padd`](../formal/BoundedObserver/Logit.lean#L37) | — | — |
| [`BoundedObserver.padd_pos`](../formal/BoundedObserver/Logit.lean#L42) | — | — |
| [`BoundedObserver.padd_lt_one`](../formal/BoundedObserver/Logit.lean#L48) | Two beliefs short of certainty combine to a belief short of certainty. | — |
| [`BoundedObserver.padd_eq_eadd`](../formal/BoundedObserver/Logit.lean#L57) | Capstone Theorem 7: the logit law is Einstein composition read through s = 2 p - 1. | [two-horizons](claims.md#two-horizons) |
| [`BoundedObserver.odds_padd`](../formal/BoundedObserver/Logit.lean#L68) | Odds multiply. | [two-horizons](claims.md#two-horizons) |
| [`BoundedObserver.logit_padd`](../formal/BoundedObserver/Logit.lean#L78) | Log-odds add: the logit is the rapidity of the logit law. | [two-horizons](claims.md#two-horizons) |
| [`BoundedObserver.rap_two_mul_sub_one`](../formal/BoundedObserver/Logit.lean#L85) | The rapidity of the logit law is half the log-odds. | [two-horizons](claims.md#two-horizons) |
| [`BoundedObserver.logit_chart`](../formal/BoundedObserver/Logit.lean#L96) | Capstone Theorem 7 as a verdict: the logit law on (0, 1) is lawful. Its chart is the Einstein chart read through s = 2 p - 1. | [two-horizons](claims.md#two-horizons) |
| [`BoundedObserver.pcombine_nil`](../formal/BoundedObserver/Logit.lean#L120) | — | — |
| [`BoundedObserver.pcombine_cons`](../formal/BoundedObserver/Logit.lean#L122) | — | — |
| [`BoundedObserver.pcombine_mem`](../formal/BoundedObserver/Logit.lean#L126) | The saturation statement: no finite sequence of beliefs, each strictly between 0 and 1, combines to 0 or to 1. | [two-horizons](claims.md#two-horizons) |

## BoundedObserver.Projective

[Open `formal/BoundedObserver/Projective.lean`](../formal/BoundedObserver/Projective.lean) · 104 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BoundedObserver.ratio_update`](../formal/BoundedObserver/Projective.lean#L39) | Capstone Theorem 6, item 1 (observation projection). Two channels that update linearly, read only through their ratio, update by a fractional-linear map. | [observation-projection](claims.md#observation-projection) |
| [`BoundedObserver.mob_sub`](../formal/BoundedObserver/Projective.lean#L52) | The difference of two values of a fractional-linear map. | [observation-projection](claims.md#observation-projection) |
| [`BoundedObserver.crossRatio_mob`](../formal/BoundedObserver/Projective.lean#L61) | The fingerprint. A fractional-linear map with nonzero determinant leaves the cross-ratio of any four states unchanged. | [observation-projection](claims.md#observation-projection) |
| [`BoundedObserver.eadd_eq_mob`](../formal/BoundedObserver/Projective.lean#L75) | Composing with a fixed change under the Einstein law is a fractional-linear map. | — |
| [`BoundedObserver.crossRatio_eadd`](../formal/BoundedObserver/Projective.lean#L81) | The cross-ratio fingerprint of the two-horizon law: applying the same change to four states leaves their cross-ratio unchanged. | [observation-projection](claims.md#observation-projection) |

## BoundedObserver.Tactics

[Open `formal/BoundedObserver/Tactics.lean`](../formal/BoundedObserver/Tactics.lean) · 20 lines

This source has no named theorem or lemma declarations.

## BoundedObserver.Trichotomy

[Open `formal/BoundedObserver/Trichotomy.lean`](../formal/BoundedObserver/Trichotomy.lean) · 104 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BoundedObserver.kadd_zero_curv`](../formal/BoundedObserver/Trichotomy.lean#L31) | κ = 0 is flat addition, the parabolic boundary between the two other cases. | [trichotomy](claims.md#trichotomy) |
| [`BoundedObserver.kadd_one`](../formal/BoundedObserver/Trichotomy.lean#L36) | κ = 1 is Einstein composition. | [trichotomy](claims.md#trichotomy) |
| [`BoundedObserver.kadd_comm`](../formal/BoundedObserver/Trichotomy.lean#L40) | — | [trichotomy](claims.md#trichotomy) |
| [`BoundedObserver.kadd_generator`](../formal/BoundedObserver/Trichotomy.lean#L46) | The generator of the family: the rate of change of u ⊕ v in v, at v = 0, is 1 - κ u². It has two real zeros when κ &gt; 0, none when κ &lt; 0, and is constant when κ = 0. | [trichotomy](claims.md#trichotomy) |
| [`BoundedObserver.kadd_kadd_left`](../formal/BoundedObserver/Trichotomy.lean#L57) | — | — |
| [`BoundedObserver.kadd_kadd_right`](../formal/BoundedObserver/Trichotomy.lean#L73) | — | — |
| [`BoundedObserver.kadd_assoc`](../formal/BoundedObserver/Trichotomy.lean#L90) | Grouping does not matter, for every κ, wherever the two inner denominators do not vanish. | [trichotomy](claims.md#trichotomy) |
| [`BoundedObserver.arctan_kadd_neg_one`](../formal/BoundedObserver/Trichotomy.lean#L97) | The elliptic case. At κ = -1 the law is the addition law of the tangent, and its additive coordinate is the angle arctan, as long as the two angles together stay below a quarter turn in the sense u v &lt; 1. | [trichotomy](claims.md#trichotomy) |

## BoundedObserver.Units

[Open `formal/BoundedObserver/Units.lean`](../formal/BoundedObserver/Units.lean) · 103 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BoundedObserver.additive_strictMono_is_linear`](../formal/BoundedObserver/Units.lean#L27) | A function on the line that adds and increases is multiplication by a positive constant. | [law-own-units](claims.md#law-own-units) |
| [`BoundedObserver.Chart.unique_up_to_scale`](../formal/BoundedObserver/Units.lean#L68) | The rapidity is unique up to a positive scale factor: any ruler for a law that has a chart is a positive multiple of the chart. | [law-own-units](claims.md#law-own-units) |
| [`BoundedObserver.Chart.ratio_invariant`](../formal/BoundedObserver/Units.lean#L98) | The ratio of two rapidities is the same in every ruler. | [law-own-units](claims.md#law-own-units) |

## BoundedObserver.Verdict

[Open `formal/BoundedObserver/Verdict.lean`](../formal/BoundedObserver/Verdict.lean) · 171 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BoundedObserver.Chart.ruler`](../formal/BoundedObserver/Verdict.lean#L37) | A chart is a ruler. | — |
| [`BoundedObserver.Ruler.injOn`](../formal/BoundedObserver/Verdict.lean#L41) | — | — |
| [`BoundedObserver.Ruler.comm`](../formal/BoundedObserver/Verdict.lean#L49) | With a ruler, the order of two changes cannot matter. | [order-forgotten](claims.md#order-forgotten) · [verdict-certificates](claims.md#verdict-certificates) |
| [`BoundedObserver.Ruler.assoc`](../formal/BoundedObserver/Verdict.lean#L56) | With a ruler, the grouping of three changes cannot matter. | [verdict-certificates](claims.md#verdict-certificates) |
| [`BoundedObserver.Ruler.cancel_left`](../formal/BoundedObserver/Verdict.lean#L65) | With a ruler, no distinction is erased: the same change applied to two different states gives two different states. | [verdict-certificates](claims.md#verdict-certificates) |
| [`BoundedObserver.Chart.lawful`](../formal/BoundedObserver/Verdict.lean#L79) | — | — |
| [`BoundedObserver.Ruler.hasRuler`](../formal/BoundedObserver/Verdict.lean#L83) | — | — |
| [`BoundedObserver.Lawful.hasRuler`](../formal/BoundedObserver/Verdict.lean#L87) | — | — |
| [`BoundedObserver.Chart.transport`](../formal/BoundedObserver/Verdict.lean#L93) | A change of coordinates does not change the law. If g carries J onto I increasingly and carries op' to op, then a chart for op on I gives a chart for op' on J. | [law-coordinate-free](claims.md#law-coordinate-free) |
| [`BoundedObserver.no_ruler_of_not_comm`](../formal/BoundedObserver/Verdict.lean#L121) | No ruler: order matters somewhere. | [verdict-certificates](claims.md#verdict-certificates) |
| [`BoundedObserver.no_ruler_of_not_assoc`](../formal/BoundedObserver/Verdict.lean#L128) | No ruler: grouping matters somewhere. | [verdict-certificates](claims.md#verdict-certificates) |
| [`BoundedObserver.no_ruler_of_not_cancel`](../formal/BoundedObserver/Verdict.lean#L135) | No ruler: a distinction is erased somewhere. | [closure-trichotomy](claims.md#closure-trichotomy) · [verdict-certificates](claims.md#verdict-certificates) |
| [`BoundedObserver.not_lawful_of_no_ruler`](../formal/BoundedObserver/Verdict.lean#L142) | Without a ruler there is no chart. | [verdict-certificates](claims.md#verdict-certificates) |
| [`BoundedObserver.not_lawful_of_no_neutral`](../formal/BoundedObserver/Verdict.lean#L147) | Not lawful: no state is neutral. | [closure-trichotomy](claims.md#closure-trichotomy) · [verdict-certificates](claims.md#verdict-certificates) |
| [`BoundedObserver.not_lawful_of_greatest`](../formal/BoundedObserver/Verdict.lean#L156) | Not lawful: the upper end is a state that can be occupied. | [boundary-arrival](claims.md#boundary-arrival) · [verdict-certificates](claims.md#verdict-certificates) |
| [`BoundedObserver.not_lawful_of_least`](../formal/BoundedObserver/Verdict.lean#L164) | Not lawful: the lower end is a state that can be occupied. | [boundary-arrival](claims.md#boundary-arrival) · [verdict-certificates](claims.md#verdict-certificates) |

## RescueWindow

[Open `formal/RescueWindow.lean`](../formal/RescueWindow.lean) · 2,627 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`RescueWindow.passageAngle_pos`](../formal/RescueWindow.lean#L90) | — | — |
| [`RescueWindow.passageAngle_lt_pi`](../formal/RescueWindow.lean#L98) | — | — |
| [`RescueWindow.returnRate_pos`](../formal/RescueWindow.lean#L104) | — | — |
| [`RescueWindow.product_eq`](../formal/RescueWindow.lean#L113) | Eq. (7). The return rate at margin +a times the passage time at margin -a equals 2 C(a). The mobility M cancels. | [rescue-three-rates](claims.md#rescue-three-rates) |
| [`RescueWindow.product_mem`](../formal/RescueWindow.lean#L120) | For finite positive sections the product lies strictly between 0 and 2 pi. | [rescue-three-rates](claims.md#rescue-three-rates) |
| [`RescueWindow.passageTime_bounds`](../formal/RescueWindow.lean#L130) | Eq. (12), bounds. With positive but otherwise unknown sections, 0 &lt; T\_c &lt; 2 pi / lambda. | [rescue-three-rates](claims.md#rescue-three-rates) |
| [`RescueWindow.passageTime_sharp`](../formal/RescueWindow.lean#L147) | Eq. (12), sharpness. Every t in that interval is the passage time for the equal sections A = B = sqrt a \* tan (lambda t / 4). So the return rate alone fixes no finite point forecast. | — |
| [`RescueWindow.affine_identity`](../formal/RescueWindow.lean#L170) | Affine diagnostic. With scaled sections alpha, beta and forcing distance Delta, sqrt Delta \* cot (Lambda / 2) = (Delta - alpha beta) / (alpha + beta), where Lambda / 2 = C(Delta). The cotangent is written as cos / sin. | — |
| [`RescueWindow.affine_admissible`](../formal/RescueWindow.lean#L183) | The line Y = m Delta + b with m = 1 / (alpha + beta) and b = - alpha beta / (alpha + beta) is admissible: m &gt; 0, b &lt; 0 and 1 + 4 m b = ((alpha - beta) / (alpha + beta))^2, which is &gt;= 0. | — |
| [`RescueWindow.sections_of_line`](../formal/RescueWindow.lean#L193) | Conversely, every admissible line comes from positive sections, which it determines: alpha, beta = (1 ± sqrt (1 + 4 m b)) / (2 m). | — |
| [`RescueWindow.passageAngle_scale`](../formal/RescueWindow.lean#L218) | Scaling. With margin a = kappa \* Delta only the scaled sections A / sqrt kappa and B / sqrt kappa enter. | — |
| [`RescueWindow.passageAngle_eq`](../formal/RescueWindow.lean#L226) | The passage angle is the angle in (0, pi) whose cotangent is (m Delta + b) / sqrt Delta. For sqrt Delta &gt; 0 this angle is atan2 (sqrt Delta, m Delta + b), written here as pi / 2 - arctan ((m Delta + b) / sqrt Delta). | — |
| [`RescueWindow.forecast_eq`](../formal/RescueWindow.lean#L247) | Eq. (13). After the line (m, b) has been fixed, the recovery rate at a new depth forecasts the passage time there: T\_c = 2 \* atan2 (sqrt Delta, m Delta + b) / lambda. | — |
| [`RescueWindow.sqrt_eq_rate_div`](../formal/RescueWindow.lean#L262) | A cell held at the stable equilibrium of margin mu sits at sqrt mu = lambda / (2 M). | — |
| [`RescueWindow.three_rate`](../formal/RescueWindow.lean#L269) | Eq. (14). Preparation at the stable equilibrium of margin mu\_i gives A = sqrt mu\_i, and a rescue to margin mu\_R gives B = sqrt mu\_R. With one common mobility the passage time at pulse margin -a is fixed by three return rates. | [rescue-three-rates](claims.md#rescue-three-rates) |
| [`RescueWindow.known_mobility`](../formal/RescueWindow.lean#L287) | Eq. (B3). The same forecast when the pulse (Mp), preparation (Mi), mirror (Mm) and rescue (MR) mobilities differ. | [rescue-own-failure-mode](claims.md#rescue-own-failure-mode) |
| [`RescueWindow.line_of_rates`](../formal/RescueWindow.lean#L306) | If the mirror rate obeys lambda\_m^2 = L \* Delta, the three rates fix the whole line: m = sqrt L / (lambda\_i + lambda\_R) and b = - lambda\_i lambda\_R / (sqrt L (lambda\_i + lambda\_R)). | — |
| [`RescueWindow.mobility_bias`](../formal/RescueWindow.lean#L317) | Bias of the equal-mobility forecast. If each mobility is the mirror mobility times 1 + eps, then Eq. (14) applied to the measured rates equals the true passage time multiplied by (1 + eps\_p) (arctan r\_i + arctan r\_R) / (arctan… | [rescue-own-failure-mode](claims.md#rescue-own-failure-mode) |
| [`RescueWindow.product_threshold_error`](../formal/RescueWindow.lean#L351) | Paired route. If the estimated threshold is off by delta, the recovery arm sits at margin Delta - delta and the passage arm at depth Delta + delta, and the observed product is 2 C(Delta + delta) sqrt ((Delta - delta) / (Delta… | — |
| [`RescueWindow.three_rate_threshold_error`](../formal/RescueWindow.lean#L362) | Three-rate route. With the mirror placed from the estimated threshold, the mirror rate is measured at margin Delta - delta, and Eq. (14) returns exactly the passage time at depth Delta - delta, whereas the pulse acts at depth… | — |
| [`RescueWindow.drift_eq_zero_iff`](../formal/RescueWindow.lean#L372) | For mu &gt;= 0 the equilibria of the drift M (mu - x^2) are exactly sqrt mu and - sqrt mu. | — |
| [`RescueWindow.drift_hasDerivAt_stable`](../formal/RescueWindow.lean#L383) | The drift has slope -lambda at the stable equilibrium sqrt mu, so lambda = 2 M sqrt mu is the exponential return rate of small perturbations. | — |
| [`RescueWindow.drift_hasDerivAt_unstable`](../formal/RescueWindow.lean#L392) | At the other equilibrium - sqrt mu the slope is +lambda: it is unstable and bounds the basin. | — |
| [`RescueWindow.traj_zero`](../formal/RescueWindow.lean#L407) | It starts on the entry section. | — |
| [`RescueWindow.mul_passageTime`](../formal/RescueWindow.lean#L414) | M sqrt a T\_c = C(a). | — |
| [`RescueWindow.traj_angle_mem`](../formal/RescueWindow.lean#L421) | Up to the passage time the angle stays inside (-pi/2, pi/2), so the trajectory is finite. | — |
| [`RescueWindow.traj_hasDerivAt`](../formal/RescueWindow.lean#L436) | The trajectory solves dx/dt = -M (a + x^2) on \[0, T\_c\]. | — |
| [`RescueWindow.traj_passageTime`](../formal/RescueWindow.lean#L457) | The trajectory reaches the commitment section x = -B exactly at the passage time T\_c. | — |
| [`RescueWindow.traj_gt`](../formal/RescueWindow.lean#L469) | Before the passage time the trajectory is still above the commitment section, so T\_c is the first passage time. | — |
| [`RescueWindow.product_tendsto_two_pi`](../formal/RescueWindow.lean#L494) | As the forcing distance tends to zero from above, the product 2 C(Delta) tends to 2 pi. | [rescue-three-rates](claims.md#rescue-three-rates) |
| [`RescueWindow.div_lt_arctan`](../formal/RescueWindow.lean#L516) | For r &gt; 0, r / (1 + r^2) &lt; arctan r. | — |
| [`RescueWindow.effExponent_mem`](../formal/RescueWindow.lean#L548) | For finite positive sections the effective exponent lies strictly between 1/2 and 1. | — |
| [`RescueWindow.passageTime_hasDerivAt`](../formal/RescueWindow.lean#L582) | The effective exponent is the logarithmic slope of the passage time in the margin: d T\_c / d a = - p \* T\_c / a. | — |
| [`RescueWindow.modDrift_of_nonneg`](../formal/RescueWindow.lean#L623) | If m = 1 on x &gt;= 0, the modified drift equals the normal form there, for every margin. | — |
| [`RescueWindow.modDrift_eq_zero_iff`](../formal/RescueWindow.lean#L629) | If m never vanishes, the equilibria are unchanged. | — |
| [`RescueWindow.modDrift_hasDerivAt_stable`](../formal/RescueWindow.lean#L636) | The slope at each stable equilibrium, hence every viable-side return rate, is unchanged. | — |
| [`RescueWindow.modDrift_neg`](../formal/RescueWindow.lean#L644) | On the failing side the modified speed is M (a + x^2) m x. | — |
| [`RescueWindow.integral_passage`](../formal/RescueWindow.lean#L650) | For the normal form, the passage time is the integral of dx / (M (a + x^2)) from -B to A. | — |
| [`RescueWindow.integral_modified_lt`](../formal/RescueWindow.lean#L681) | A continuous multiplier that equals 1 on x &gt;= 0 and exceeds 1 on x &lt; 0 strictly shortens the passage from A to -B, although nothing on the viable side has changed. | — |
| [`RescueWindow.mult_of_nonneg`](../formal/RescueWindow.lean#L712) | — | — |
| [`RescueWindow.mult_of_neg`](../formal/RescueWindow.lean#L719) | — | — |
| [`RescueWindow.continuous_mult`](../formal/RescueWindow.lean#L734) | — | — |
| [`RescueWindow.one_lt_mult`](../formal/RescueWindow.lean#L740) | — | — |
| [`RescueWindow.counterexample`](../formal/RescueWindow.lean#L749) | Appendix B.2 with the multiplier 1 + eps exp (-d / x^2) on x &lt; 0, for eps, d &gt; 0. For every margin the modified drift equals the normal form on x &gt;= 0. It has the same equilibria and the same slope at each stable equilibrium,… | — |
| [`RescueWindow.auxFactor_of_pos`](../formal/RescueWindow.lean#L772) | — | — |
| [`RescueWindow.contDiff_auxFactor`](../formal/RescueWindow.lean#L787) | — | — |
| [`RescueWindow.mult_eq_smooth`](../formal/RescueWindow.lean#L809) | The Appendix B.2 multiplier as a product of two infinitely differentiable factors. | — |
| [`RescueWindow.contDiff_mult`](../formal/RescueWindow.lean#L826) | The paper's multiplier 1 + eps h(x), with h(x) = exp (-d / x^2) for x &lt; 0 and h(x) = 0 for x &gt;= 0, is differentiable to every order. | — |
| [`RescueWindow.counterexample_smooth`](../formal/RescueWindow.lean#L837) | Appendix B.2, complete form. The paper's own multiplier is infinitely differentiable and has every property listed in theorem counterexample. | — |
| [`RescueWindow.time_eq_integral`](../formal/RescueWindow.lean#L850) | For a continuous, strictly negative drift f, a trajectory of dx/dt = f x that starts at A needs exactly the time given by the integral of dx / (-f x) from x(T) to A to reach x(T). | — |
| [`RescueWindow.modified_passage_time`](../formal/RescueWindow.lean#L876) | Passage under a modified drift. A trajectory of dx/dt = modDrift m M (-a) x that starts on the entry section A and is on the commitment section -B at time T took T = integral of dx / (M (a + x^2) m x) from -B to A. | — |
| [`RescueWindow.modified_arrives_early`](../formal/RescueWindow.lean#L897) | Appendix B.2 in terms of trajectories. Under a continuous multiplier that equals 1 on x &gt;= 0 and exceeds 1 on x &lt; 0, a trajectory from the entry section reaches the commitment section strictly earlier than the normal-form… | — |
| [`RescueWindow.normal_form_consistent`](../formal/RescueWindow.lean#L912) | Consistency check on the normal form itself: the explicit trajectory and the integral give the same passage time. | — |
| [`RescueWindow.normal_form_passage_time`](../formal/RescueWindow.lean#L920) | Any trajectory of the normal form that starts on the entry section A and is on the commitment section -B at time T has T = T\_c. So T\_c is the passage time of every solution, not only of the explicit one. | [rescue-three-rates](claims.md#rescue-three-rates) |
| [`RescueWindow.positive_region_trajectory`](../formal/RescueWindow.lean#L936) | Trajectories that stay in the region x &gt;= 0 are trajectories of the modified field too. | — |
| [`RescueWindow.counterexample_arrives_early`](../formal/RescueWindow.lean#L945) | Appendix B.2, headline form. Under the multiplier 1 + eps exp (-d / x^2) on x &lt; 0, a trajectory from the entry section that is on the commitment section at time T has T &lt; T\_c, while every viable-side quantity is unchanged… | — |
| [`RescueWindow.angle_eq_of_mem_Ioo`](../formal/RescueWindow.lean#L955) | An angle in (0, pi) is determined by its cotangent. | — |
| [`RescueWindow.affine_converse`](../formal/RescueWindow.lean#L965) | Converse of the affine criterion. If an angle theta in (0, pi), that is a product Lambda = 2 theta in (0, 2 pi), satisfies sqrt Delta \* cot theta = m Delta + b for the line of the sections alpha and beta, then theta is the… | — |
| [`RescueWindow.sections_unique`](../formal/RescueWindow.lean#L976) | Eq. (10). The sections are recovered from the line, uniquely up to exchange. | — |
| [`RescueWindow.line_of_two_points`](../formal/RescueWindow.lean#L987) | Two distinct exact products determine the line. A third then tests it. | — |
| [`RescueWindow.transform_hasDerivAt`](../formal/RescueWindow.lean#L996) | Eq. (11). The transformation amplifies an error in the product by dY / dLambda = - sqrt Delta / (2 sin^2 (Lambda / 2)), which diverges as Lambda tends to 2 pi. | — |
| [`RescueWindow.two_effExponent`](../formal/RescueWindow.lean#L1018) | The weights of the mobility formula add up to the effective exponent: 2 p = 1 + w\_i + w\_R, with w = r / ((1 + r^2) C) for r = A / sqrt a and r = B / sqrt a. | — |
| [`RescueWindow.three_rate_sensitivity`](../formal/RescueWindow.lean#L1032) | Three-rate route, first order. With the mirror at margin Delta - delta and the pulse at depth Delta + delta, forecast divided by truth has derivative 2 p / Delta in delta at delta = 0. | — |
| [`RescueWindow.product_sensitivity`](../formal/RescueWindow.lean#L1066) | Paired route, first order. The observed product divided by the true product has derivative -(1/2 + p) / Delta in delta at delta = 0. | — |
| [`RescueWindow.mirror_product`](../formal/RescueWindow.lean#L1114) | Eq. (7) in forcing units. With margin kappa (F\_c - F), the recovery rate at F\_c - Delta times the passage time at F\_c + Delta is 2 C for the scaled sections A / sqrt kappa and B / sqrt kappa. | — |
| [`RescueWindow.rate_sq_linear`](../formal/RescueWindow.lean#L1122) | lambda^2 is linear in the forcing: lambda^2 = 4 M^2 kappa (F\_c - F). | — |
| [`RescueWindow.rate_sq_not_identifying`](../formal/RescueWindow.lean#L1130) | A straight lambda^2 line does not separately identify mobility and margin: the pairs (M, mu) = (1, t) and (1 + t, t / (1 + t)^2) give the same lambda^2 = 4 t. | [rescue-own-failure-mode](claims.md#rescue-own-failure-mode) |
| [`RescueWindow.product_unequal_mobility`](../formal/RescueWindow.lean#L1144) | If the viable-side and passage mobilities differ, the product carries their ratio. | — |
| [`RescueWindow.product_linear_mobility`](../formal/RescueWindow.lean#L1151) | Example: a mobility M(mu) = 1 + c mu gives the finite multiplier (1 + c a) / (1 - c a). | — |
| [`RescueWindow.product_kink`](../formal/RescueWindow.lean#L1158) | A kink in the forcing map, with margin slope kappa\_minus on the viable side and kappa\_plus on the failing side, rescales the product by sqrt (kappa\_minus / kappa\_plus). | — |
| [`RescueWindow.kink_example`](../formal/RescueWindow.lean#L1169) | A slope ratio of 1.20 shifts the product by 9.54 percent: 1.0954 &lt; sqrt 1.2 &lt; 1.0955. | — |
| [`RescueWindow.same_rate_different_time`](../formal/RescueWindow.lean#L1178) | Section 4.3 example. With M = a = A = 1 the sections B = 1 and B = 2 share the return rate lambda = 2 but have passage times pi / 2 and pi / 4 + arctan 2. | [rescue-own-failure-mode](claims.md#rescue-own-failure-mode) |
| [`RescueWindow.rescue_coordinate`](../formal/RescueWindow.lean#L1189) | Appendix B.2, rescue basin. Under a persistent rescue to margin B^2 the coordinate z = (x - B) / (x + B) obeys dz/dt = -2 M B z. So every state above -B relaxes to +B, and -B is the exit section. | — |
| [`RescueWindow.clock_hasDerivAt`](../formal/RescueWindow.lean#L1207) | Appendix B.2, time-dependent pulse mobility. If tau is the accumulated mobility, with d tau / dt = Mp, then x = sqrt a \* tan (arctan (A / sqrt a) - sqrt a \* tau) solves dx/dt = -Mp (a + x^2). | — |
| [`RescueWindow.clock_passage`](../formal/RescueWindow.lean#L1228) | That trajectory is on the commitment section exactly when the accumulated mobility reaches C(a) / sqrt a. So with a time-dependent mobility the clock is the integral of the mobility. | — |
| [`RescueWindow.passage_speed_bound`](../formal/RescueWindow.lean#L1239) | Appendix B.2, speed bound. If the multiplier stays between 1 - eps and 1 + eps over the whole transit, with eps &lt; 1, the passage time stays between T\_0 / (1 + eps) and T\_0 / (1 - eps). | — |
| [`RescueWindow.tendsto_arctan_div`](../formal/RescueWindow.lean#L1269) | arctan t / t tends to 1 as t tends to 0. | — |
| [`RescueWindow.passageTime_offset`](../formal/RescueWindow.lean#L1275) | Eq. (15), limit form. As the margin tends to zero, T\_c - 2 pi / lambda tends to -(1 / M) (1 / A + 1 / B): the finite sections subtract a transit offset from the bottleneck time. | — |
| [`RescueWindow.atan2_polar`](../formal/RescueWindow.lean#L1320) | For r &gt; 0 and an angle theta in (0, pi), atan2 (r sin theta, r cos theta) = theta. | — |
| [`RescueWindow.passageAngle_eq_atan2`](../formal/RescueWindow.lean#L1331) | The curve inverse of Appendix B.1: the passage angle is atan2 (sqrt Delta, m Delta + b). | — |
| [`RescueWindow.forecast_eq_atan2`](../formal/RescueWindow.lean#L1351) | Eq. (13) as printed: T\_c = 2 atan2 (sqrt Delta, m Delta + b) / lambda. | — |
| [`RescueWindow.arctan_lt_of_pos`](../formal/RescueWindow.lean#L1366) | For t &gt; 0, arctan t &lt; t. | — |
| [`RescueWindow.sub_cube_lt_arctan`](../formal/RescueWindow.lean#L1371) | For t &gt; 0, t - t^3 / 3 &lt; arctan t. | — |
| [`RescueWindow.passageTime_offset_bound`](../formal/RescueWindow.lean#L1397) | Eq. (15) with an explicit remainder. For every margin a &gt; 0, 0 &lt; T\_c - (2 pi / lambda - (1 / M) (1 / A + 1 / B)) &lt; a / (3 M) \* (1 / A^3 + 1 / B^3). So the remainder in Eq. (15) is O(a), with the constant shown. | — |
| [`RescueWindow.affine_criterion`](../formal/RescueWindow.lean#L1436) | The affine criterion of Section 4.2. An admissible line (m &gt; 0, b &lt; 0, 1 + 4 m b &gt;= 0) is the line of a pair of positive sections alpha &gt;= beta, and every angle theta in (0, pi) with sqrt Delta \* cot theta = m Delta + b is the… | — |
| [`RescueWindow.scaled_section_of_rate`](../formal/RescueWindow.lean#L1447) | With lambda\_m^2 = L Delta, that is L = 4 M^2 kappa, a section set by an equilibrium has the scaled value sqrt mu / sqrt kappa = lambda / sqrt L. | — |
| [`RescueWindow.three_rate_line`](../formal/RescueWindow.lean#L1461) | Section 4.3 and Appendix B.2. In the three-rate protocol the line of the scaled sections sqrt mu\_i / sqrt kappa and sqrt mu\_R / sqrt kappa is given by the rates alone: m = sqrt L / (lambda\_i + lambda\_R) and b = - lambda\_i… | — |
| [`RescueWindow.passageTime_shallow`](../formal/RescueWindow.lean#L1474) | Shallow asymptote: M sqrt a T\_c tends to pi as the margin tends to zero, so T\_c \~ pi / (M sqrt a). | — |
| [`RescueWindow.sqrt_mul_arctan_tendsto`](../formal/RescueWindow.lean#L1485) | sqrt a \* arctan (X / sqrt a) tends to X as a tends to infinity. | — |
| [`RescueWindow.sqrt_mul_passageAngle_tendsto`](../formal/RescueWindow.lean#L1501) | sqrt a \* C(a) tends to A + B as a tends to infinity. | — |
| [`RescueWindow.passageTime_deep`](../formal/RescueWindow.lean#L1508) | Deep asymptote: M a T\_c tends to A + B as the margin grows, so T\_c \~ (A + B) / (M a). | — |
| [`RescueWindow.effExponent_tendsto_half`](../formal/RescueWindow.lean#L1519) | The effective exponent tends to 1/2 as the margin tends to zero. | — |
| [`RescueWindow.effExponent_tendsto_one`](../formal/RescueWindow.lean#L1541) | The effective exponent tends to 1 as the margin tends to infinity. | — |
| [`RescueWindow.effExponent_not_monotone`](../formal/RescueWindow.lean#L1578) | Section 3.3: the effective exponent need not be monotone. For A = 100 and B = 1 it is smaller at a = 64 than at a = 1, although it tends to 1/2 at zero and to 1 at infinity. | — |
| [`RescueWindow.product_tendsto_two_pi_of_mobility`](../formal/RescueWindow.lean#L1613) | If the mobility is a continuous function of the margin and is positive at the crossing, the mirrored product still tends to 2 pi, although the finite curve changes (theorem product\_unequal\_mobility). | — |
| [`RescueWindow.riccati_ratio`](../formal/RescueWindow.lean#L1636) | Eq. (16). If (u, v) obeys du/dt = M mu v and dv/dt = M u, then x = u / v obeys the normal form dx/dt = M (mu - x^2) wherever v is not zero. | [observation-projection](claims.md#observation-projection) |
| [`RescueWindow.riccati_eigen`](../formal/RescueWindow.lean#L1649) | For mu &gt;= 0 the generator M \[\[0, mu\], \[1, 0\]\] of Eq. (16) has the eigenvectors (sqrt mu, 1) and (-sqrt mu, 1), with eigenvalues M sqrt mu and -M sqrt mu. Their gap is the return rate 2 M sqrt mu. | — |
| [`RescueWindow.riccati_rotation`](../formal/RescueWindow.lean#L1672) | For mu = -a &lt; 0 the linear system of Eq. (16) rotates at angular rate M sqrt a: (u, v) = (-sqrt a sin (M sqrt a t + c), cos (M sqrt a t + c)) solves it. | — |
| [`RescueWindow.gap_mul_half_turn`](../formal/RescueWindow.lean#L1693) | The mirrored eigenvalue gap 2 M sqrt a times the projective half-turn time pi / (M sqrt a) is 2 pi. | — |
| [`RescueWindow.decay_of_hasDerivAt`](../formal/RescueWindow.lean#L1702) | A function with dz/dt = -k z at every time is z(0) exp (-k t). | — |
| [`RescueWindow.rescue_relaxation`](../formal/RescueWindow.lean#L1722) | Under a persistent rescue to margin B^2, along a trajectory that never meets the exit section -B the coordinate z = (x - B) / (x + B) is z(0) exp (-2 M B t): it decays at the rescued return rate 2 M B. | — |
| [`RescueWindow.rescaled_flow`](../formal/RescueWindow.lean#L1741) | Eq. (17), deterministic part. In the scaled variables y = x / sqrt a and tau = M sqrt a t the failing-side flow dx/dt = -M (a + x^2) becomes dy/dtau = -(1 + y^2). | — |
| [`RescueWindow.reporter_branch_slope`](../formal/RescueWindow.lean#L1766) | Section 5.1 and Eq. (B4), deterministic part. Along the stable branch x\_s = sqrt (kappa (F\_c - F)) a reporter r = g(x) has baseline slope dr\_s/dF = - g'(x\_s) kappa / (2 sqrt a), where a = kappa (F\_c - F). | — |
| [`RescueWindow.slope_sq_scaling`](../formal/RescueWindow.lean#L1781) | Section 5.1: Delta^2 (dr\_s/dF)^2 = g'^2 a / 4 with a = kappa Delta, so the reporter gain and kappa cancel from the diagnostic of Eq. (18). | — |
| [`RescueWindow.noise_diagnostic`](../formal/RescueWindow.lean#L1792) | Eq. (18) as an identity. If Var(x) is given the local Ornstein-Uhlenbeck value sigma^2 / (4 M sqrt a) and Var(r) = g'^2 Var(x), then Var(r) / (Delta^2 (dr\_s/dF)^2) is exactly q = sigma^2 / (M a^(3/2)) of Eq. (17). Here a =… | — |
| [`RescueWindow.cubic_reporter_rate`](../formal/RescueWindow.lean#L1802) | Section 5.1. If y relaxes at rate lambda, the reporter r = y^3, whose linear gain vanishes at equilibrium, relaxes at rate 3 lambda. | — |
| [`RescueWindow.backward_first_order`](../formal/RescueWindow.lean#L1815) | Appendix B.3, first-order step. With m\_0' = 1 / (M (a + x^2)), the order-sigma^2 term of the backward equation (sigma^2 / 2) m'' - M (a + x^2) m' = -1 has derivative m\_0'' / (2 M (a + x^2)) = - x / (M^2 (a + x^2)^3). | — |
| [`RescueWindow.mean_correction_coefficient`](../formal/RescueWindow.lean#L1835) | Eq. (B5), coefficient. Integrating that derivative from the commitment section to the entry section gives the first mean correction: sigma^2 times (1 / (4 M^2)) ((a + A^2)^(-2) - (a + B^2)^(-2)). It vanishes for A = B and… | — |
| [`RescueWindow.scaling_invariance`](../formal/RescueWindow.lean#L1872) | The rescaling x -&gt; c x, mu -&gt; c^2 mu, M -&gt; M / c, with the sections scaled like x, leaves the return rate and the passage time unchanged. | — |
| [`RescueWindow.product_latency`](../formal/RescueWindow.lean#L1889) | A fixed latency d\_R shifts the observed time to T\_c - d\_R and the finite product by -lambda d\_R. | — |
| [`RescueWindow.product_latency_tendsto`](../formal/RescueWindow.lean#L1895) | The latency term vanishes at threshold, so the limiting value 2 pi is preserved. | — |
| [`RescueWindow.rescue_drift_sign`](../formal/RescueWindow.lean#L1915) | With rescue margin B^2 the drift M (B^2 - x^2) is positive between -B and +B and negative above +B and below -B. So every state above -B moves toward +B, -B is unstable, and every state below -B moves away. | — |
| [`RescueWindow.product_hasDerivAt_section`](../formal/RescueWindow.lean#L1927) | d Lambda / d alpha = 2 sqrt Delta / (Delta + alpha^2). | — |
| [`RescueWindow.log_product_hasDerivAt`](../formal/RescueWindow.lean#L1947) | The log-log form quoted in Appendix C.2: d log Lambda / d log alpha = 2 alpha sqrt Delta / ((Delta + alpha^2) Lambda). | — |
| [`RescueWindow.generator_sq`](../formal/RescueWindow.lean#L1968) | Eq. (D1). The bare matrix \[\[0, mu\], \[1, 0\]\] squares to mu I, and the generator M \[\[0, mu\], \[1, 0\]\] squares to M^2 mu I. | — |
| [`RescueWindow.pulse_state`](../formal/RescueWindow.lean#L1983) | The state after the transfer, from a multiple k (p, q) of the state (p, q). | — |
| [`RescueWindow.pulse_det`](../formal/RescueWindow.lean#L1989) | The transfer has determinant one. | — |
| [`RescueWindow.pulse_solves`](../formal/RescueWindow.lean#L1998) | Eq. (D2). If the phase obeys d phi / dt = sqrt a \* M, the transfer applied to (u0, v0) solves Eq. (D1) with mu = -a: du/dt = M (-a) v and dv/dt = M u. | — |
| [`RescueWindow.cos_sin_phase`](../formal/RescueWindow.lean#L2031) | The phase of Eq. (D3): cos (arctan (4 / 9)) = 9 / sqrt 97 and sin (arctan (4 / 9)) = 4 / sqrt 97. | — |
| [`RescueWindow.sqrt_quarter`](../formal/RescueWindow.lean#L2039) | — | — |
| [`RescueWindow.sqrt_four`](../formal/RescueWindow.lean#L2042) | — | — |
| [`RescueWindow.pulseL_eq`](../formal/RescueWindow.lean#L2054) | Eq. (D3), first transfer. | — |
| [`RescueWindow.pulseC_eq`](../formal/RescueWindow.lean#L2064) | Eq. (D3), second transfer. | — |
| [`RescueWindow.pulseH_eq`](../formal/RescueWindow.lean#L2071) | Eq. (D3), third transfer. | — |
| [`RescueWindow.pulseL_vec`](../formal/RescueWindow.lean#L2081) | The state after the first pulse L, from the entry x = 1, that is from (1, 1). | — |
| [`RescueWindow.pulseCL_vec`](../formal/RescueWindow.lean#L2087) | The state after L then C. | — |
| [`RescueWindow.pulseHL_vec`](../formal/RescueWindow.lean#L2099) | The state after L then H. | — |
| [`RescueWindow.endpoint_LCH`](../formal/RescueWindow.lean#L2111) | Chronological order L, C, H ends at a positive multiple of (-1493, 1619). | — |
| [`RescueWindow.endpoint_LHC`](../formal/RescueWindow.lean#L2118) | Chronological order L, H, C ends at a positive multiple of (-1325, 1211). | — |
| [`RescueWindow.endpoint_ratios`](../formal/RescueWindow.lean#L2125) | The endpoints x = u / v are -1493 / 1619, above the exit -1, and -1325 / 1211, below it. | — |
| [`RescueWindow.pulse_summaries`](../formal/RescueWindow.lean#L2141) | Both orders have total time 7 phi / 2, integrated phase 3 phi and depth-weighted dose 7 phi / 2 (with M = 1). These order-blind summaries do not determine crossing. | — |
| [`RescueWindow.phase_cone`](../formal/RescueWindow.lean#L2150) | For a phase theta in \[0, arctan (4 / 9)\]: sin theta &gt;= 0, cos theta &gt; 0 and 9 sin theta &lt;= 4 cos theta. | — |
| [`RescueWindow.stage_no_pole`](../formal/RescueWindow.lean#L2167) | No pole. At a phase theta in \[0, arctan (4 / 9)\] of a pulse of depth a, from a positive multiple of (p, q) with q &gt; 0 and (4 / 9) p / sqrt a + q &gt; 0, the second component v stays positive. | — |
| [`RescueWindow.stage_above_exit`](../formal/RescueWindow.lean#L2187) | Above the exit. If also p + q &gt; 0 and p + q + (4 / 9) (p / sqrt a - sqrt a q) &gt; 0, then u + v stays positive. With v &gt; 0 this says x = u / v &gt; -1. | — |
| [`RescueWindow.LCH_never_crosses`](../formal/RescueWindow.lean#L2212) | Chronological order L, C, H from the entry x = 1. At every phase theta of every pulse the state is before any pole and above the exit, so this order never reaches the exit -1. | — |
| [`RescueWindow.smul_state`](../formal/RescueWindow.lean#L2229) | Components of a multiple of a state. | — |
| [`RescueWindow.LHC_ends_below`](../formal/RescueWindow.lean#L2234) | Chronological order L, H, C from the entry x = 1. No pole occurs at any phase of any pulse, and the endpoint has v &gt; 0 and u + v &lt; 0: it lies below the exit -1. | — |
| [`RescueWindow.LHC_crosses`](../formal/RescueWindow.lean#L2254) | In the order L, H, C the state reaches the exit during the last pulse: at some phase theta of that pulse, v &gt; 0 and u + v = 0, that is x = -1. | — |
| [`RescueWindow.rev_mul`](../formal/RescueWindow.lean#L2289) | R reverses products. | — |
| [`RescueWindow.rev_pulse`](../formal/RescueWindow.lean#L2294) | R fixes every pulse. | — |
| [`RescueWindow.rev_one`](../formal/RescueWindow.lean#L2298) | — | — |
| [`RescueWindow.rev_rev`](../formal/RescueWindow.lean#L2303) | R is an involution. | — |
| [`RescueWindow.rev_prod`](../formal/RescueWindow.lean#L2308) | So R turns a product of pulses into the product in the opposite order. | — |
| [`RescueWindow.crossing_neg_iff`](../formal/RescueWindow.lean#L2322) | Before a pole (v &gt; 0), the endpoint x = u / v is below the exit -c exactly when the crossing functional is negative. | — |
| [`RescueWindow.crossing_rev`](../formal/RescueWindow.lean#L2329) | R leaves the crossing functional unchanged. | — |
| [`RescueWindow.crossing_reverse`](../formal/RescueWindow.lean#L2337) | Complete reversal is a blind spot. Reversing the order of any sequence of pulses leaves the crossing functional unchanged, so it cannot change whether the exit -c is crossed from the entry c before poles. Other reorderings can… | — |
| [`RescueWindow.mult_flat`](../formal/RescueWindow.lean#L2348) | The multiplier is flat at zero: every derivative of order n &gt;= 1 vanishes there. | — |
| [`RescueWindow.mult_bounds`](../formal/RescueWindow.lean#L2370) | The multiplier lies between 1 and 1 + eps x^2 / d. | — |
| [`RescueWindow.modified_passage_close`](../formal/RescueWindow.lean#L2388) | The modified passage time is within (A + B) eps / (M d) of the normal-form passage time, whatever the margin. | — |
| [`RescueWindow.modified_shallow`](../formal/RescueWindow.lean#L2445) | Appendix B.2: the modified system keeps the fold asymptote. M sqrt a T tends to pi as the margin tends to zero, exactly as for the normal form. | — |
