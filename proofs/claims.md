# Claims and the declarations they cite

[Proof directory](README.md) · [Complete claims ledger](../docs/claims.md) · [Authoritative data](../registry/claims.json)

Among the 51 claims with Lean references, 40 have full formal coverage and 11 have partial coverage according to the ledger. The partial rows retain the stated limit. The ledger gives the complete claim and its loss condition.

## law-existence

**A lawful bounded quantity has a rapidity** · [P] · Full

- [`BoundedObserver.Conditions.lawful`](../formal/BoundedObserver/Existence/Chart.lean#L166)
- [`BoundedObserver.Conditions.isLawful`](../formal/BoundedObserver/Existence/Chart.lean#L184)
- [`BoundedObserver.Pt.unbounded_above`](../formal/BoundedObserver/Existence/Group.lean#L32)
- [`BoundedObserver.Pt.exists_right_neg`](../formal/BoundedObserver/Existence/Group.lean#L117)
- [`BoundedObserver.Pt.add_comm'`](../formal/BoundedObserver/Existence/Group.lean#L254)
- [`BoundedObserver.Pt.emb_surjective`](../formal/BoundedObserver/Existence/Chart.lean#L133)

## law-consequences

**What follows once a rapidity exists** · [P] · Full

- [`BoundedObserver.Chart.comm`](../formal/BoundedObserver/Law.lean#L41)
- [`BoundedObserver.Chart.assoc`](../formal/BoundedObserver/Law.lean#L48)
- [`BoundedObserver.Chart.exists_neutral`](../formal/BoundedObserver/Law.lean#L82)
- [`BoundedObserver.Chart.exists_inverse`](../formal/BoundedObserver/Law.lean#L94)
- [`BoundedObserver.Chart.exists_gt`](../formal/BoundedObserver/Law.lean#L56)
- [`BoundedObserver.Chart.exists_lt`](../formal/BoundedObserver/Law.lean#L69)
- [`BoundedObserver.Conditions.comm`](../formal/BoundedObserver/Existence/Chart.lean#L190)
- [`BoundedObserver.Conditions.no_greatest`](../formal/BoundedObserver/Existence/Chart.lean#L196)
- [`BoundedObserver.Conditions.no_least`](../formal/BoundedObserver/Existence/Chart.lean#L202)

## law-ends-at-infinity

**Both ends sit at infinite rapidity** · [P] · Full

- [`BoundedObserver.additive_interval_is_everything`](../formal/BoundedObserver/Law.lean#L112)

## law-own-units

**The rapidity is fixed up to the choice of unit** · [P] · Full

- [`BoundedObserver.additive_strictMono_is_linear`](../formal/BoundedObserver/Units.lean#L27)
- [`BoundedObserver.Chart.unique_up_to_scale`](../formal/BoundedObserver/Units.lean#L68)
- [`BoundedObserver.Chart.ratio_invariant`](../formal/BoundedObserver/Units.lean#L98)
- [`BoundedObserver.Conditions.unique_up_to_scale`](../formal/BoundedObserver/Existence/Chart.lean#L208)

## law-coordinate-free

**A change of coordinates does not change the law** · [P] · Full

- [`BoundedObserver.Chart.transport`](../formal/BoundedObserver/Verdict.lean#L93)

## law-monoid-case

**One horizon and a floor** · [P] · Partial

Machine-checked for the one-horizon dial family only. Existence of the coordinate for an arbitrary law meeting the conditions with the neutral state at an end is cited, not formalised.

- [`BoundedObserver.dial_ruler`](../formal/BoundedObserver/Dial.lean#L187)
- [`BoundedObserver.dialRap_onto`](../formal/BoundedObserver/Dial.lean#L168)
- [`BoundedObserver.dcombine_mem`](../formal/BoundedObserver/Dial.lean#L124)
- [`BoundedObserver.dial_not_lawful`](../formal/BoundedObserver/Dial.lean#L201)

## closure-trichotomy

**Three fates of a proposed scalar state** · [P] · Partial

Machine-checked: the criterion for the first case, and that the maximum is in the second. That the three cases are exhaustive is true by how they are defined and is not a separate Lean statement.

- [`BoundedObserver.law_exists_iff`](../formal/BoundedObserver/Fibre.lean#L96)
- [`BoundedObserver.factors_iff_determined`](../formal/BoundedObserver/Fibre.lean#L110)
- [`BoundedObserver.max_no_ruler`](../formal/BoundedObserver/Extensions/SoftMax.lean#L151)
- [`BoundedObserver.max_not_cancellative`](../formal/BoundedObserver/Extensions/SoftMax.lean#L111)
- [`BoundedObserver.no_ruler_of_not_cancel`](../formal/BoundedObserver/Verdict.lean#L135)
- [`BoundedObserver.not_lawful_of_no_neutral`](../formal/BoundedObserver/Verdict.lean#L147)

## trichotomy

**Bounded, flat or periodic** · [P] · Partial

The rapidity for general positive or negative k, and the statement that these three are the only conjugacy classes, are proved on paper only.

- [`BoundedObserver.kadd_generator`](../formal/BoundedObserver/Trichotomy.lean#L46)
- [`BoundedObserver.kadd_zero_curv`](../formal/BoundedObserver/Trichotomy.lean#L31)
- [`BoundedObserver.kadd_one`](../formal/BoundedObserver/Trichotomy.lean#L36)
- [`BoundedObserver.arctan_kadd_neg_one`](../formal/BoundedObserver/Trichotomy.lean#L97)
- [`BoundedObserver.kadd_assoc`](../formal/BoundedObserver/Trichotomy.lean#L90)
- [`BoundedObserver.kadd_comm`](../formal/BoundedObserver/Trichotomy.lean#L40)

## observation-projection

**A scale-blind observer sees a fractional-linear law** · [P] · Partial

The group structure of the projected maps and the Riccati form of the generator are proved on paper; the Lean file checks the ratio update, the cross-ratio invariance, and the Riccati linearisation used by the rescue-window paper.

- [`BoundedObserver.ratio_update`](../formal/BoundedObserver/Projective.lean#L39)
- [`BoundedObserver.mob_sub`](../formal/BoundedObserver/Projective.lean#L52)
- [`BoundedObserver.crossRatio_mob`](../formal/BoundedObserver/Projective.lean#L61)
- [`BoundedObserver.crossRatio_eadd`](../formal/BoundedObserver/Projective.lean#L81)
- [`RescueWindow.riccati_ratio`](../formal/RescueWindow.lean#L1636)

## two-horizons

**Two horizons give the logit law** · [P] · Partial

That a projective group law on (0, 1) must have this form is proved on paper only.

- [`BoundedObserver.padd_eq_eadd`](../formal/BoundedObserver/Logit.lean#L57)
- [`BoundedObserver.odds_padd`](../formal/BoundedObserver/Logit.lean#L68)
- [`BoundedObserver.logit_padd`](../formal/BoundedObserver/Logit.lean#L78)
- [`BoundedObserver.logit_chart`](../formal/BoundedObserver/Logit.lean#L96)
- [`BoundedObserver.rap_two_mul_sub_one`](../formal/BoundedObserver/Logit.lean#L85)
- [`BoundedObserver.pcombine_mem`](../formal/BoundedObserver/Logit.lean#L126)

## one-horizon-dial

**The one-horizon dial** · [P] · Partial

That every projective law with one horizon is in this family is proved on paper only. Where a given pair of drugs sits on the dial is marked \[D\] in the capstone and is an empirical question.

- [`BoundedObserver.dial_ratio`](../formal/BoundedObserver/Dial.lean#L76)
- [`BoundedObserver.dial_bliss`](../formal/BoundedObserver/Dial.lean#L87)
- [`BoundedObserver.bliss_survival_mul`](../formal/BoundedObserver/Dial.lean#L92)
- [`BoundedObserver.loewe_odds_add`](../formal/BoundedObserver/Dial.lean#L97)
- [`BoundedObserver.dial_neg_one`](../formal/BoundedObserver/Dial.lean#L111)
- [`BoundedObserver.dial_nonneg`](../formal/BoundedObserver/Dial.lean#L66)
- [`BoundedObserver.dial_lt_one`](../formal/BoundedObserver/Dial.lean#L58)
- [`BoundedObserver.dialRap_dial`](../formal/BoundedObserver/Dial.lean#L149)

## present-is-sum-of-past

**The present is the sum of the past** · [P] · Full

- [`BoundedObserver.Chart.foldr_mem_and_sum`](../formal/BoundedObserver/History.lean#L26)
- [`BoundedObserver.combine_mem_and_rap`](../formal/BoundedObserver/Einstein.lean#L193)

## order-forgotten

**One lawful scalar cannot remember order** · [P] · Partial

The converse (order is forgotten exactly when the maps commute) and the statement for two or more dimensions are proved on paper only.

- [`BoundedObserver.Chart.foldr_perm`](../formal/BoundedObserver/History.lean#L43)
- [`BoundedObserver.combine_perm`](../formal/BoundedObserver/Einstein.lean#L211)
- [`BoundedObserver.Ruler.comm`](../formal/BoundedObserver/Verdict.lean#L49)

## state-law-descent

**When a proposed present supports a law** · [P] · Partial

Machine-checked in its logical form. The capstone's version for conditional distributions under interventions is proved on paper.

- [`BoundedObserver.law_exists_iff`](../formal/BoundedObserver/Fibre.lean#L96)
- [`BoundedObserver.factors_iff_determined`](../formal/BoundedObserver/Fibre.lean#L110)

## fibre-criterion

**What a record settles** · [P] · Full

- [`BoundedObserver.determined_sound`](../formal/BoundedObserver/Fibre.lean#L46)
- [`BoundedObserver.undetermined_no_safe_answer`](../formal/BoundedObserver/Fibre.lean#L53)
- [`BoundedObserver.determined_of_refines`](../formal/BoundedObserver/Fibre.lean#L67)
- [`BoundedObserver.abstain_sound`](../formal/BoundedObserver/Fibre.lean#L84)

## invariance

**The same change is the same shift everywhere** · [P] · Full

- [`BoundedObserver.Chart.shift_invariant`](../formal/BoundedObserver/Law.lean#L103)

## constant-drive

**Constant drive is uniform motion in rapidity** · [P] · Partial

Machine-checked for the tipping-point normal form on its viable side. The general one-line statement is in the capstone.

- [`BoundedObserver.flow_is_translation`](../formal/BoundedObserver/Flow.lean#L44)

## ceiling-from-three-readings

**The ceiling can be read off three measurements** · [P] · Partial

The series expansion to fifth order is on paper only.

- [`BoundedObserver.ceiling_identity`](../formal/BoundedObserver/Ceiling.lean#L48)
- [`BoundedObserver.ceiling_sq_eq`](../formal/BoundedObserver/Ceiling.lean#L56)
- [`BoundedObserver.ladd_sub_add`](../formal/BoundedObserver/Ceiling.lean#L62)
- [`BoundedObserver.ladd_one`](../formal/BoundedObserver/Ceiling.lean#L33)

## boundary-arrival

**Reaching an end means a condition failed** · [P] · Partial

Machine-checked: the first sentence, and that an occupied end rules out a chart. The list of ways a real system can fail the conditions is an argument on paper.

- [`BoundedObserver.Chart.foldr_mem_and_sum`](../formal/BoundedObserver/History.lean#L26)
- [`BoundedObserver.not_lawful_of_greatest`](../formal/BoundedObserver/Verdict.lean#L156)
- [`BoundedObserver.not_lawful_of_least`](../formal/BoundedObserver/Verdict.lean#L164)

## rescue-three-rates

**Time left from three return rates** · [P] · Full

- [`RescueWindow.three_rate`](../formal/RescueWindow.lean#L269)
- [`RescueWindow.product_eq`](../formal/RescueWindow.lean#L113)
- [`RescueWindow.product_mem`](../formal/RescueWindow.lean#L120)
- [`RescueWindow.passageTime_bounds`](../formal/RescueWindow.lean#L130)
- [`RescueWindow.product_tendsto_two_pi`](../formal/RescueWindow.lean#L494)
- [`RescueWindow.normal_form_passage_time`](../formal/RescueWindow.lean#L920)

## rescue-own-failure-mode

**The forecast's own error is proved** · [P] · Full

- [`RescueWindow.known_mobility`](../formal/RescueWindow.lean#L287)
- [`RescueWindow.mobility_bias`](../formal/RescueWindow.lean#L317)
- [`RescueWindow.rate_sq_not_identifying`](../formal/RescueWindow.lean#L1130)
- [`RescueWindow.same_rate_different_time`](../formal/RescueWindow.lean#L1178)

## one-clock

**The same clock on both sides of the edge** · [P] · Full

- [`BoundedObserver.flow_is_translation`](../formal/BoundedObserver/Flow.lean#L44)
- [`BoundedObserver.returnRate_eq_two_mul`](../formal/BoundedObserver/Flow.lean#L60)
- [`BoundedObserver.one_clock`](../formal/BoundedObserver/Flow.lean#L68)

## verdict-certificates

**How a proposed law is judged** · [P] · Full

- [`BoundedObserver.Ruler.comm`](../formal/BoundedObserver/Verdict.lean#L49)
- [`BoundedObserver.Ruler.assoc`](../formal/BoundedObserver/Verdict.lean#L56)
- [`BoundedObserver.Ruler.cancel_left`](../formal/BoundedObserver/Verdict.lean#L65)
- [`BoundedObserver.no_ruler_of_not_comm`](../formal/BoundedObserver/Verdict.lean#L121)
- [`BoundedObserver.no_ruler_of_not_assoc`](../formal/BoundedObserver/Verdict.lean#L128)
- [`BoundedObserver.no_ruler_of_not_cancel`](../formal/BoundedObserver/Verdict.lean#L135)
- [`BoundedObserver.not_lawful_of_no_ruler`](../formal/BoundedObserver/Verdict.lean#L142)
- [`BoundedObserver.not_lawful_of_no_neutral`](../formal/BoundedObserver/Verdict.lean#L147)
- [`BoundedObserver.not_lawful_of_greatest`](../formal/BoundedObserver/Verdict.lean#L156)
- [`BoundedObserver.not_lawful_of_least`](../formal/BoundedObserver/Verdict.lean#L164)

## ext-soft-maximum

**Extension verdict: the soft maximum is one-sided accumulation** · [P] · Full

- [`BoundedObserver.smax_ruler`](../formal/BoundedObserver/Extensions/SoftMax.lean#L131)
- [`BoundedObserver.smax_not_lawful`](../formal/BoundedObserver/Extensions/SoftMax.lean#L144)
- [`BoundedObserver.smax_assoc`](../formal/BoundedObserver/Extensions/SoftMax.lean#L54)
- [`BoundedObserver.max_le_smax`](../formal/BoundedObserver/Extensions/SoftMax.lean#L85)
- [`BoundedObserver.smax_le_max_add`](../formal/BoundedObserver/Extensions/SoftMax.lean#L89)
- [`BoundedObserver.lt_smax_left`](../formal/BoundedObserver/Extensions/SoftMax.lean#L116)

## ext-maximum

**Extension verdict: winner-takes-all has no ruler** · [P] · Full

- [`BoundedObserver.max_no_ruler`](../formal/BoundedObserver/Extensions/SoftMax.lean#L151)
- [`BoundedObserver.max_not_lawful`](../formal/BoundedObserver/Extensions/SoftMax.lean#L159)
- [`BoundedObserver.max_not_cancellative`](../formal/BoundedObserver/Extensions/SoftMax.lean#L111)

## one-law-records

**One law gives finite quantum records** · [P] · Full

- [`InsideKernel.Reconstruction.one_law_iff_quantum`](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257)
- [`InsideKernel.Reconstruction.one_law_for_a_web`](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L287)
- [`InsideKernel.Reconstruction.one_law_everywhere`](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L321)
- [`InsideKernel.Reconstruction.start_is_free`](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L81)
- [`InsideKernel.Reconstruction.Law.share_whole`](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L147)

## one-law-chances

**Only one way to reckon with chances** · [P] · Full

- [`InsideKernel.Reconstruction.only_one_chance_rule`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L325)

## one-law-part

**A cut can give a part an arrow and a modular clock** · [P] · Full

- [`InsideKernel.Reconstruction.the_part`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L767)
- [`InsideKernel.Reconstruction.the_clock`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L804)
- [`InsideKernel.Reconstruction.time_is_between`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L823)

## one-law-rest

**Every part is cut from a whole** · [P] · Full

- [`InsideKernel.Reconstruction.every_part_is_cut_from_a_whole`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L636)
- [`InsideKernel.Reconstruction.the_way_back`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L876)

## one-law-outside-view

**What a view from outside takes** · [P] · Full

- [`InsideKernel.Reconstruction.outside_view_iff`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L49)

## one-law-never-shown

**Flat and endless can never be shown** · [P] · Full

- [`InsideKernel.Reconstruction.flat_is_never_shown`](../papers/one-law-2026-12-17/formal/InsideKernel/Outside.lean#L348)
- [`InsideKernel.Reconstruction.endless_room_is_never_shown`](../papers/one-law-2026-12-17/formal/InsideKernel/Outside.lean#L563)

## one-law-roads

**One number decides every road of two things** · [P] · Full

- [`InsideKernel.Reconstruction.every_road`](../papers/one-law-2026-12-17/formal/InsideKernel/Roads.lean#L113)
- [`InsideKernel.Reconstruction.same_road_iff`](../papers/one-law-2026-12-17/formal/InsideKernel/Roads.lean#L47)
- [`InsideKernel.Reconstruction.every_trajectory`](../papers/one-law-2026-12-17/formal/InsideKernel/Roads.lean#L332)

## one-law-plus

**The plus law has one ruler of evidence** · [P] · Full

- [`InsideKernel.Reconstruction.uhl_has_one_currency`](../papers/one-law-2026-12-17/formal/InsideKernel/Currency.lean#L145)
- [`InsideKernel.Reconstruction.uhl_adds`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L211)
- [`InsideKernel.Reconstruction.sih_adds`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L238)

## one-law-empty

**What is empty gives nothing** · [P] · Full

- [`InsideKernel.Bets.empty_gives_nothing`](../papers/one-law-2026-12-17/formal/InsideKernel/Empty.lean#L360)
- [`InsideKernel.Bets.no_fixed_crowd_is_enough`](../papers/one-law-2026-12-17/formal/InsideKernel/Empty.lean#L537)

## one-law-two-pi

**The pace 2π needs no circle** · [P] · Full

- [`InsideKernel.Bets.Mirror.inward_iff_two_pi`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L259)
- [`InsideKernel.Bets.rate_is_two_pi`](../papers/one-law-2026-12-17/formal/InsideKernel/Bets.lean#L306)
- [`InsideKernel.Bets.Line.there_is_such_a_cut`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L833)

## one-law-gravity-step

**The last step to Einstein's equation, and back** · [P] · Full

- [`InsideKernel.at_rest_iff`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L644)
- [`InsideKernel.gravity_from_steps`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L742)
- [`InsideKernel.Balls.what_goes_in_comes_out`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L705)

## one-law-finding-out

**No whole finds out, by steps that can be undone, whether two answers differ** · [P] · Full

- [`InsideKernel.Reconstruction.no_whole_of_the_law_finds_out`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L224)
- [`InsideKernel.Reconstruction.finder_is_one`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L402)

## inside-gravity

**Gravity in a lawful web: echoes count links** · [P] · Full

- [`InsideKernel.FromTheLaw.gravity_in_a_lawful_web`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L840)
- [`InsideKernel.FromTheLaw.the_bet_stands_free`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1494)
- [`InsideKernel.Closed.alike_links_and_no_gravity`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L423)

## inside-clock-energy

**The clock of an edge of light reads energy** · [P] · Full

- [`InsideKernel.LightEdge.the_clock_reads_energy`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L124)
- [`InsideKernel.LightEdge.gravity_by_the_clocks`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L584)
- [`InsideKernel.LightEdge.balls_weigh_energy`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L590)

## inside-no-reason

**The law holds no reason for one light, for one empty, or for small loops** · [P] · Full

- [`InsideKernel.Closed.two_lights_are_lawful`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L830)
- [`InsideKernel.Closed.empty_changes_for_movers`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L855)
- [`InsideKernel.FromTheLaw.any_steps_are_lawful`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1358)

## inside-not-foretold

**Nothing anywhere foretold the answer** · [P] · Full

- [`InsideKernel.Closed.nothing_anywhere_foretold_it`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L689)

## inside-no-list

**The list of facts cannot be written** · [P] · Full

- [`InsideKernel.NoOutside.no_list_of_facts`](../papers/from-inside-2026-12-17/formal/FromInside/NoOutside.lean#L24)
- [`InsideKernel.NoOutside.a_lawful_world_does_it`](../papers/from-inside-2026-12-17/formal/FromInside/NoOutside.lean#L33)

## inside-moment

**The present cannot always be a point** · [P] · Full

- [`InsideKernel.Moment.some_note_lasts`](../papers/from-inside-2026-12-17/formal/FromInside/Moment.lean#L41)
- [`InsideKernel.Moment.to_be_a_point_takes_endless_room`](../papers/from-inside-2026-12-17/formal/FromInside/Moment.lean#L33)
- [`InsideKernel.Moment.the_near_edge_is_there`](../papers/from-inside-2026-12-17/formal/FromInside/Moment.lean#L215)

## inside-loop

**Two edges make a loop exactly if one lies within the other** · [P] · Full

- [`InsideKernel.Nested.a_loop_iff_one_within_the_other`](../papers/from-inside-2026-12-17/formal/FromInside/Nested.lean#L137)
- [`InsideKernel.Nested.once_round_leaves_a_sign`](../papers/from-inside-2026-12-17/formal/FromInside/Nested.lean#L124)

## inside-far

**How far you are can be read from when we begin to disturb each other** · [P] · Full

- [`InsideKernel.AnyShape.how_far_you_are`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L632)
- [`InsideKernel.AnyShape.for_almost_every_law`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L559)

## inside-between

**Before, after and between are read from who disturbs whom** · [P] · Full

- [`InsideKernel.NoTick.what_lies_between`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L1268)
- [`InsideKernel.NoTick.before_is_felt`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L1340)
- [`InsideKernel.NoTick.no_order_between_strangers`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L1074)

## inside-lopsided

**Whoever is alike on both sides never learns left from right** · [P] · Full

- [`InsideKernel.MyLine.the_last_link`](../papers/from-inside-2026-12-17/formal/FromInside/MyLine.lean#L107)
- [`InsideKernel.MyLine.alike_on_both_sides`](../papers/from-inside-2026-12-17/formal/FromInside/MyLine.lean#L163)
- [`InsideKernel.Meetings.the_same_light_and_a_looker_alike_on_both_sides`](../papers/from-inside-2026-12-17/formal/FromInside/Meetings.lean#L384)

## inside-own-time

**Own time is the root of two looks, and a body keeps it, nearly** · [P] · Full

- [`InsideKernel.OwnTime.Alike.own_time_is_the_root`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L376)
- [`InsideKernel.SeeingAlike.bodies_see_each_other_alike`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L138)
- [`InsideKernel.AllRound.a_body_keeps_its_own_time`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L435)

## inside-light-round

**In a web with corners, light goes nearly alike in all directions** · [P] · Full

- [`InsideKernel.AllRound.light_goes_nearly_alike`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L341)

## inside-two-bodies

**Who acts is acted on as strongly, and two that hold are one** · [P] · Full

- [`InsideKernel.TwoBodies.as_you_on_me_so_I_on_you`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L201)
- [`InsideKernel.TwoBodies.lighter_than_its_parts`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L521)
- [`InsideKernel.TwoBodies.the_pair_is_one_body`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L581)

## inside-afar

**The pull from afar counts the ways** · [P] · Full

- [`InsideKernel.FromAfar.the_pull_is_mutual`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L78)
- [`InsideKernel.FromAfar.the_pull_counts_the_ways`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L89)
- [`InsideKernel.FromAfar.the_pull_goes_by_how_far_you_are`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L296)
- [`InsideKernel.FromAfar.the_same_through_every_edge`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L247)
