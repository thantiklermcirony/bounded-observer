# R327–R333 · What can two records reveal together?

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../papers/relay-2026-12-28c/)

R327 and R328 ask how much a memory must contain at launch and whether its source influenced it. R329 and R330 explore motion between ticks and the physical cost of recording a difference. R331–R333 ask when two observers share a geometry and what becomes visible by comparing neighbouring readings. Lean checks selected implications. The physical dynamics, calibration and experimental interpretation require separate arguments.

[Read the collection](../papers/relay-2026-12-28c/README.md) · [Find a study](#guides-and-checks) · [Browse declarations](#lean-sources) · [Earlier studies](relay309.md)

## What does the proof establish?

**What did the reader already know?** [`Return328.packing`](../papers/relay-2026-12-28c/Inside-R328/Return.lean#L74) bounds the total weight of orthogonal alternatives under the stated overlap conditions. [R328](../papers/relay-2026-12-28c/Inside-R328/Source.md) gives the separate argument comparing a prepared copy with a reader that can consult the source.

**Which measurements can show an interaction?** [`Pair330.separable`](../papers/relay-2026-12-28c/Inside-R330/Pair.lean#L20) characterises when four values are sums of two independent contributions. [R330](../papers/relay-2026-12-28c/Inside-R330/Four.md) specifies the chain, the switch and the time needed to distinguish the two arrangements.

**How large must the memory be?** [`Build332.lower`](../papers/relay-2026-12-28c/Inside-R332/Build.lean#L181) and [`Build332.buildOptimal`](../papers/relay-2026-12-28c/Inside-R332/Build.lean#L240) give a lower bound and a matching permutation for a deterministic update read out through a fixed number of steps. The minimum is the initial state count plus the duration times the number of states with no predecessor.

**What can the observer prepare?** [`Kernel333.arbitrary_displays`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean#L154) allows any distribution on finitely many pointers if the operation can be chosen separately for each setting. [`Kernel333.reading_ceiling`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean#L253) bounds the rise of a monotone target tracked at every tick by a fixed finite unitary and trace readout. The rise cannot exceed twice the uniform error.

**Where does geometry enter?** [`Rigid333.fromResponses`](../papers/relay-2026-12-28c/Inside-R333/Rigid.lean#L111) derives a quadratic squared length from specified derivative identities, homogeneity and reciprocity. [R333](../papers/relay-2026-12-28c/Inside-R333/Rigid.md) explains where the cosine law enters. The [comparison of neighbouring rankings](../papers/relay-2026-12-28c/Inside-R333/Orders.md) is a separate mathematical construction and exact calculation.

## Checking the directory

The builder matches each source declaration to an axiom query and checks the saved report in query order. A fresh Lean run requires the study instructions. R328 and R333 use the original InsideKernel.Law module. The R331 source and report in the R332 replay kit are checked against their originals and counted only once.

## Guides and checks

| Guide | Study | Replay | Named results |
| --- | --- | --- | ---: |
| [R327](../papers/relay-2026-12-28c/R327.md) | [What must be prepared for a surprise to come on time?](../papers/relay-2026-12-28c/Inside-R327/README.md) | [Checks](../papers/relay-2026-12-28c/Inside-R327/Checks.md) | 12 |
| [R328](../papers/relay-2026-12-28c/R328.md) | [What would prove the observer used the world?](../papers/relay-2026-12-28c/Inside-R328/README.md) | [Checks](../papers/relay-2026-12-28c/Inside-R328/Checks.md) | 44 |
| [R329](../papers/relay-2026-12-28c/R329.md) | [Can three readings constrain the motion nobody saw?](../papers/relay-2026-12-28c/Inside-R329/README.md) | [Checks](../papers/relay-2026-12-28c/Inside-R329/Checks.md) | 47 |
| [R330](../papers/relay-2026-12-28c/R330.md) | [Can a world record the difference between two laws of motion?](../papers/relay-2026-12-28c/Inside-R330/README.md) | [Checks](../papers/relay-2026-12-28c/Inside-R330/Checks.md) | 45 |
| [R331](../papers/relay-2026-12-28c/R331.md) | [Can two kinds of wave discover the same space?](../papers/relay-2026-12-28c/Inside-R331/README.md) | [Checks](../papers/relay-2026-12-28c/Inside-R331/Checks.md) | 8 |
| [R332](../papers/relay-2026-12-28c/R332.md) | [What survives a closer look?](../papers/relay-2026-12-28c/Inside-R332/README.md) | [Checks](../papers/relay-2026-12-28c/Inside-R332/Checks.md) | 54 |
| [R333](../papers/relay-2026-12-28c/R333.md) | [What can an observer learn from the middle reading?](../papers/relay-2026-12-28c/Inside-R333/README.md) | [Checks](../papers/relay-2026-12-28c/Inside-R333/Checks.md) | 70 |

## Lean sources

**20 sources · 280 theorems and lemmas**

| Module | Purpose | Named results |
| --- | --- | ---: |
| [Inside-R327.Delay](#inside-r327delay) | Entropy, purity and capacity bounds for a delayed disagreement | 6 |
| [Inside-R327.Grow](#inside-r327grow) | Growth of the span of successive images under a fixed linear map | 6 |
| [Inside-R328.Energy](#inside-r328energy) | Readout sectors and a bound on the cost of a reliable record | 8 |
| [Inside-R328.Hold](#inside-r328hold) | Independence of clock images before a delayed readout | 18 |
| [Inside-R328.Ledger](#inside-r328ledger) | Periods of a readable sequence and the room needed to realise it | 5 |
| [Inside-R328.Return](#inside-r328return) | From the exchange law to bounds on returns and distinguishable histories | 13 |
| [Inside-R329.Stable](#inside-r329stable) | Bounds on deviations from minimal variance and half-tick probabilities | 13 |
| [Inside-R329.Weights](#inside-r329weights) | Reconstructing a state between samples from spectral weights | 34 |
| [Inside-R330.Arc](#inside-r330arc) | Limits on transfer during a switch over a quarter arc | 29 |
| [Inside-R330.Pair](#inside-r330pair) | Four readings, additive costs and a bound on transfer | 16 |
| [Inside-R331.Angle](#inside-r331angle) | Triangle defects, aggregation and the algebra of a speed ratio | 8 |
| [Inside-R332.Bound](#inside-r332bound) | Lower bounds on memory for reversible recording | 7 |
| [Inside-R332.Build](#inside-r332build) | A permutation attaining the minimum memory for a finite update | 14 |
| [Inside-R332.Choice](#inside-r332choice) | Algebraic restrictions on sharing a reading after adding a site | 13 |
| [Inside-R332.Sector](#inside-r332sector) | Minimum memory for each readout label | 7 |
| [Inside-R332.Share](#inside-r332share) | Three-site response identities under specified derivative conditions | 13 |
| [Inside-R333.Kernel](#inside-r333kernel) | Freely prepared displays and limits on one repeated operation | 29 |
| [Inside-R333.Median](#inside-r333median) | Symmetric rank weights, replacement totals and the middle reading | 14 |
| [Inside-R333.Rigid](#inside-r333rigid) | From reciprocal responses to a quadratic squared length | 10 |
| [Inside-R333.Sharp](#inside-r333sharp) | Sharp calibration inequalities for finite mixtures of modes | 17 |

## Inside-R327.Delay

[Open `papers/relay-2026-12-28c/Inside-R327/Delay.lean`](../papers/relay-2026-12-28c/Inside-R327/Delay.lean) · 75 lines · [Study](../papers/relay-2026-12-28c/Inside-R327/README.md) · [Compiler report](../papers/relay-2026-12-28c/Inside-R327/Delay-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Delay327.per_weight`](../papers/relay-2026-12-28c/Inside-R327/Delay.lean#L13) | — | — |
| [`Delay327.entropy_budget`](../papers/relay-2026-12-28c/Inside-R327/Delay.lean#L22) | — | — |
| [`Delay327.purity_budget`](../papers/relay-2026-12-28c/Inside-R327/Delay.lean#L32) | — | — |
| [`Delay327.union_control`](../papers/relay-2026-12-28c/Inside-R327/Delay.lean#L46) | — | — |
| [`Delay327.late_control`](../papers/relay-2026-12-28c/Inside-R327/Delay.lean#L52) | — | — |
| [`Delay327.total_cost`](../papers/relay-2026-12-28c/Inside-R327/Delay.lean#L58) | — | — |

## Inside-R327.Grow

[Open `papers/relay-2026-12-28c/Inside-R327/Grow.lean`](../papers/relay-2026-12-28c/Inside-R327/Grow.lean) · 93 lines · [Study](../papers/relay-2026-12-28c/Inside-R327/README.md) · [Compiler report](../papers/relay-2026-12-28c/Inside-R327/Grow-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Grow327.history_step`](../papers/relay-2026-12-28c/Inside-R327/Grow.lean#L22) | — | — |
| [`Grow327.history_one`](../papers/relay-2026-12-28c/Inside-R327/Grow.lean#L26) | — | — |
| [`Grow327.history_succ`](../papers/relay-2026-12-28c/Inside-R327/Grow.lean#L30) | Appending the k-th image to the subspace already reached. | — |
| [`Grow327.history_le_succ`](../papers/relay-2026-12-28c/Inside-R327/Grow.lean#L44) | — | — |
| [`Grow327.increment_le`](../papers/relay-2026-12-28c/Inside-R327/Grow.lean#L51) | Only the image of a complement of the previous history can add directions. | — |
| [`Grow327.new_rank`](../papers/relay-2026-12-28c/Inside-R327/Grow.lean#L72) | The increment counts exactly the image of the k-th power on the launch subspace after quotienting out all earlier images. | — |

## Inside-R328.Energy

[Open `papers/relay-2026-12-28c/Inside-R328/Energy.lean`](../papers/relay-2026-12-28c/Inside-R328/Energy.lean) · 87 lines · [Study](../papers/relay-2026-12-28c/Inside-R328/README.md) · [Compiler report](../papers/relay-2026-12-28c/Inside-R328/Energy-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Energy328.separate`](../papers/relay-2026-12-28c/Inside-R328/Energy.lean#L16) | Two accepted words cannot overlap at a positive shift. | — |
| [`Energy328.quiet_start`](../papers/relay-2026-12-28c/Inside-R328/Energy.lean#L25) | Starting inside an off segment cannot give another full quiet window. | — |
| [`Energy328.capacity`](../papers/relay-2026-12-28c/Inside-R328/Energy.lean#L33) | — | — |
| [`Energy328.conditional`](../papers/relay-2026-12-28c/Inside-R328/Energy.lean#L41) | — | — |
| [`Energy328.one_bin`](../papers/relay-2026-12-28c/Inside-R328/Energy.lean#L46) | — | — |
| [`Energy328.price`](../papers/relay-2026-12-28c/Inside-R328/Energy.lean#L57) | Exact off window with positive probabilities in both occupied bins. | — |
| [`Energy328.certain`](../papers/relay-2026-12-28c/Inside-R328/Energy.lean#L66) | — | — |
| [`Energy328.attain`](../papers/relay-2026-12-28c/Inside-R328/Energy.lean#L71) | Mass of one clock stage and total on probability at saturation. | — |

## Inside-R328.Hold

[Open `papers/relay-2026-12-28c/Inside-R328/Hold.lean`](../papers/relay-2026-12-28c/Inside-R328/Hold.lean) · 295 lines · [Study](../papers/relay-2026-12-28c/Inside-R328/README.md) · [Compiler report](../papers/relay-2026-12-28c/Inside-R328/Hold-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Hold328.prefix_le`](../papers/relay-2026-12-28c/Inside-R328/Hold.lean#L25) | — | — |
| [`Hold328.probe_apply`](../papers/relay-2026-12-28c/Inside-R328/Hold.lean#L38) | — | — |
| [`Hold328.earlier_blank`](../papers/relay-2026-12-28c/Inside-R328/Hold.lean#L48) | Waiting m-k steps still leaves every earlier image blank. | — |
| [`Hold328.image_injective`](../papers/relay-2026-12-28c/Inside-R328/Hold.lean#L58) | The k-th image still carries all the launch information. | — |
| [`Hold328.triangular`](../papers/relay-2026-12-28c/Inside-R328/Hold.lean#L68) | The k-th image meets the whole span of earlier images only at zero. | — |
| [`Hold328.image_rank`](../papers/relay-2026-12-28c/Inside-R328/Hold.lean#L80) | — | — |
| [`Hold328.prefix_rank`](../papers/relay-2026-12-28c/Inside-R328/Hold.lean#L91) | Exact dimension of every prefix through the first faithful readout. | — |
| [`Hold328.capacity`](../papers/relay-2026-12-28c/Inside-R328/Hold.lean#L107) | The entire run fits in C only if C can hold one launch space per time. | — |
| [`Hold328.blank_capacity`](../papers/relay-2026-12-28c/Inside-R328/Hold.lean#L114) | The m blank images fit inside the blank part of C. | — |
| [`Hold328.detector_capacity`](../papers/relay-2026-12-28c/Inside-R328/Hold.lean#L122) | The detector on C must have rank at least the launch dimension. | — |
| [`Hold328.reserve_capacity`](../papers/relay-2026-12-28c/Inside-R328/Hold.lean#L129) | Allow for the whole blank sector, including unused blank directions. | — |
| [`Hold328.shift_images`](../papers/relay-2026-12-28c/Inside-R328/Hold.lean#L153) | — | — |
| [`Hold328.shift_prefix`](../papers/relay-2026-12-28c/Inside-R328/Hold.lean#L159) | — | — |
| [`Hold328.power_injective`](../papers/relay-2026-12-28c/Inside-R328/Hold.lean#L176) | — | — |
| [`Hold328.blank_disjoint_written`](../papers/relay-2026-12-28c/Inside-R328/Hold.lean#L189) | A blank and a written record belong to disjoint linear subspaces. No idempotence or self-adjointness is needed. | — |
| [`Hold328.held_rank`](../papers/relay-2026-12-28c/Inside-R328/Hold.lean#L199) | Y is the last blank image. The span of j successive written images following it has exactly j times its dimension. | — |
| [`Hold328.hold_capacity`](../papers/relay-2026-12-28c/Inside-R328/Hold.lean#L216) | If a fixed injective tick first has m blank observations and then holds the written record for l observations, all inside C, C pays for both runs. | — |
| [`Hold328.no_permanent_write`](../papers/relay-2026-12-28c/Inside-R328/Hold.lean#L263) | An exact new record cannot remain written indefinitely on every launch in a nonzero subspace under finite, injective, autonomous evolution. | — |

## Inside-R328.Ledger

[Open `papers/relay-2026-12-28c/Inside-R328/Ledger.lean`](../papers/relay-2026-12-28c/Inside-R328/Ledger.lean) · 88 lines · [Study](../papers/relay-2026-12-28c/Inside-R328/README.md) · [Compiler report](../papers/relay-2026-12-28c/Inside-R328/Ledger-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Ledger328.witness`](../papers/relay-2026-12-28c/Inside-R328/Ledger.lean#L16) | — | — |
| [`Ledger328.common_test`](../papers/relay-2026-12-28c/Inside-R328/Ledger.lean#L22) | — | — |
| [`Ledger328.periodic_realization`](../papers/relay-2026-12-28c/Inside-R328/Ledger.lean#L28) | — | — |
| [`Ledger328.translated_zero`](../papers/relay-2026-12-28c/Inside-R328/Ledger.lean#L42) | — | — |
| [`Ledger328.room_count`](../papers/relay-2026-12-28c/Inside-R328/Ledger.lean#L56) | — | — |

## Inside-R328.Return

[Open `papers/relay-2026-12-28c/Inside-R328/Return.lean`](../papers/relay-2026-12-28c/Inside-R328/Return.lean) · 183 lines · [Study](../papers/relay-2026-12-28c/Inside-R328/README.md) · [Compiler report](../papers/relay-2026-12-28c/Inside-R328/Return-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Return328.law_square`](../papers/relay-2026-12-28c/Inside-R328/Return.lean#L15) | — | — |
| [`Return328.prepend`](../papers/relay-2026-12-28c/Inside-R328/Return.lean#L26) | — | — |
| [`Return328.self_zero`](../papers/relay-2026-12-28c/Inside-R328/Return.lean#L38) | — | — |
| [`Return328.return_bound`](../papers/relay-2026-12-28c/Inside-R328/Return.lean#L42) | — | — |
| [`Return328.exact_revival`](../papers/relay-2026-12-28c/Inside-R328/Return.lean#L55) | — | — |
| [`Return328.full_sum`](../papers/relay-2026-12-28c/Inside-R328/Return.lean#L69) | — | — |
| [`Return328.packing`](../papers/relay-2026-12-28c/Inside-R328/Return.lean#L74) | — | — |
| [`Return328.block_residual`](../papers/relay-2026-12-28c/Inside-R328/Return.lean#L84) | — | — |
| [`Return328.timed_return`](../papers/relay-2026-12-28c/Inside-R328/Return.lean#L96) | — | — |
| [`Return328.alternative_symmetry`](../papers/relay-2026-12-28c/Inside-R328/Return.lean#L110) | — | — |
| [`Return328.records`](../papers/relay-2026-12-28c/Inside-R328/Return.lean#L114) | — | — |
| [`Return328.observed_history`](../papers/relay-2026-12-28c/Inside-R328/Return.lean#L124) | — | — |
| [`Return328.mismatch_budget`](../papers/relay-2026-12-28c/Inside-R328/Return.lean#L155) | — | — |

## Inside-R329.Stable

[Open `papers/relay-2026-12-28c/Inside-R329/Stable.lean`](../papers/relay-2026-12-28c/Inside-R329/Stable.lean) · 133 lines · [Study](../papers/relay-2026-12-28c/Inside-R329/README.md) · [Compiler report](../papers/relay-2026-12-28c/Inside-R329/Stable-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Stable329.near_wrap`](../papers/relay-2026-12-28c/Inside-R329/Stable.lean#L12) | — | — |
| [`Stable329.far_wrap`](../papers/relay-2026-12-28c/Inside-R329/Stable.lean#L16) | — | — |
| [`Stable329.local_gap`](../papers/relay-2026-12-28c/Inside-R329/Stable.lean#L21) | — | — |
| [`Stable329.combined`](../papers/relay-2026-12-28c/Inside-R329/Stable.lean#L30) | — | — |
| [`Stable329.integral_lower`](../papers/relay-2026-12-28c/Inside-R329/Stable.lean#L34) | — | — |
| [`Stable329.variance_control`](../papers/relay-2026-12-28c/Inside-R329/Stable.lean#L40) | — | — |
| [`Stable329.at_limit`](../papers/relay-2026-12-28c/Inside-R329/Stable.lean#L51) | — | — |
| [`Stable329.probability_allowance`](../papers/relay-2026-12-28c/Inside-R329/Stable.lean#L62) | — | — |
| [`Stable329.sharp_coefficients`](../papers/relay-2026-12-28c/Inside-R329/Stable.lean#L70) | — | — |
| [`Stable329.sharp_residual`](../papers/relay-2026-12-28c/Inside-R329/Stable.lean#L80) | — | — |
| [`Stable329.half_residual_polynomial`](../papers/relay-2026-12-28c/Inside-R329/Stable.lean#L89) | — | — |
| [`Stable329.half_contacts`](../papers/relay-2026-12-28c/Inside-R329/Stable.lean#L95) | — | — |
| [`Stable329.dual_angle`](../papers/relay-2026-12-28c/Inside-R329/Stable.lean#L104) | — | — |

## Inside-R329.Weights

[Open `papers/relay-2026-12-28c/Inside-R329/Weights.lean`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean) · 441 lines · [Study](../papers/relay-2026-12-28c/Inside-R329/README.md) · [Compiler report](../papers/relay-2026-12-28c/Inside-R329/Weights-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Weights329.unit_product`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L42) | — | — |
| [`Weights329.gram`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L46) | — | — |
| [`Weights329.reconstruct`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L67) | — | — |
| [`Weights329.unique`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L86) | — | — |
| [`Weights329.normalized`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L94) | — | — |
| [`Weights329.flat_masses`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L120) | Orthogonal samples force equal total spectral masses on the given nodes. | — |
| [`Weights329.bounds`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L139) | — | — |
| [`Weights329.node_inj`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L152) | — | — |
| [`Weights329.node_pow`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L167) | — | — |
| [`Weights329.node_norm`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L179) | — | — |
| [`Weights329.point_sum`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L182) | — | — |
| [`Weights329.point_pow`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L186) | — | — |
| [`Weights329.shifted`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L190) | — | — |
| [`Weights329.interpolation`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L200) | — | — |
| [`Weights329.centered_norm`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L206) | — | — |
| [`Weights329.total`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L217) | — | — |
| [`Weights329.chord`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L223) | — | — |
| [`Weights329.phase_sum`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L231) | — | — |
| [`Weights329.geometric`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L248) | — | — |
| [`Weights329.sinc_cross`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L259) | — | — |
| [`Weights329.sinc_sq`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L270) | — | — |
| [`Weights329.resonance`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L280) | Removable poles of the real sine quotient have probability one. | — |
| [`Weights329.at_sample`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L295) | — | — |
| [`Weights329.point_zero`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L308) | — | — |
| [`Weights329.point_pi`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L310) | — | — |
| [`Weights329.pair`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L312) | — | — |
| [`Weights329.turn`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L316) | — | — |
| [`Weights329.lifted_tick`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L323) | — | — |
| [`Weights329.lifted_samples`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L329) | — | — |
| [`Weights329.lifted_half`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L341) | — | — |
| [`Weights329.half_three`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L366) | — | — |
| [`Weights329.singleton`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L389) | — | — |
| [`Weights329.half_weights`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L393) | — | — |
| [`Weights329.raised_weights`](../papers/relay-2026-12-28c/Inside-R329/Weights.lean#L399) | — | — |

## Inside-R330.Arc

[Open `papers/relay-2026-12-28c/Inside-R330/Arc.lean`](../papers/relay-2026-12-28c/Inside-R330/Arc.lean) · 318 lines · [Study](../papers/relay-2026-12-28c/Inside-R330/README.md) · [Compiler report](../papers/relay-2026-12-28c/Inside-R330/Arc-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Arc330.dot_bound`](../papers/relay-2026-12-28c/Inside-R330/Arc.lean#L26) | — | — |
| [`Arc330.projection`](../papers/relay-2026-12-28c/Inside-R330/Arc.lean#L29) | — | — |
| [`Arc330.scalar_rotation`](../papers/relay-2026-12-28c/Inside-R330/Arc.lean#L34) | — | — |
| [`Arc330.endpoint_projection`](../papers/relay-2026-12-28c/Inside-R330/Arc.lean#L46) | — | — |
| [`Arc330.radius`](../papers/relay-2026-12-28c/Inside-R330/Arc.lean#L57) | — | — |
| [`Arc330.gap_identity`](../papers/relay-2026-12-28c/Inside-R330/Arc.lean#L65) | — | — |
| [`Arc330.gap_of_projections`](../papers/relay-2026-12-28c/Inside-R330/Arc.lean#L73) | — | — |
| [`Arc330.gap_estimate`](../papers/relay-2026-12-28c/Inside-R330/Arc.lean#L81) | — | — |
| [`Arc330.gap_zero`](../papers/relay-2026-12-28c/Inside-R330/Arc.lean#L90) | — | — |
| [`Arc330.rigid`](../papers/relay-2026-12-28c/Inside-R330/Arc.lean#L99) | — | — |
| [`Arc330.pair_bound`](../papers/relay-2026-12-28c/Inside-R330/Arc.lean#L107) | — | — |
| [`Arc330.arc_lower`](../papers/relay-2026-12-28c/Inside-R330/Arc.lean#L113) | — | — |
| [`Arc330.spherical`](../papers/relay-2026-12-28c/Inside-R330/Arc.lean#L118) | — | — |
| [`Arc330.transfer`](../papers/relay-2026-12-28c/Inside-R330/Arc.lean#L139) | — | — |
| [`Arc330.tube`](../papers/relay-2026-12-28c/Inside-R330/Arc.lean#L145) | — | — |
| [`Arc330.exact_transfer`](../papers/relay-2026-12-28c/Inside-R330/Arc.lean#L161) | — | — |
| [`Arc330.split_bound`](../papers/relay-2026-12-28c/Inside-R330/Arc.lean#L172) | — | — |
| [`Arc330.dynamics`](../papers/relay-2026-12-28c/Inside-R330/Arc.lean#L177) | — | — |
| [`Arc330.mean_identity`](../papers/relay-2026-12-28c/Inside-R330/Arc.lean#L194) | — | — |
| [`Arc330.mean_gap`](../papers/relay-2026-12-28c/Inside-R330/Arc.lean#L199) | — | — |
| [`Arc330.sharpen`](../papers/relay-2026-12-28c/Inside-R330/Arc.lean#L206) | Integral identities are assumptions. This estimate keeps the endpoint norm. | — |
| [`Arc330.budget`](../papers/relay-2026-12-28c/Inside-R330/Arc.lean#L212) | — | — |
| [`Arc330.unavoidable`](../papers/relay-2026-12-28c/Inside-R330/Arc.lean#L221) | — | — |
| [`Arc330.pair_disparity`](../papers/relay-2026-12-28c/Inside-R330/Arc.lean#L228) | — | — |
| [`Arc330.finite_mean`](../papers/relay-2026-12-28c/Inside-R330/Arc.lean#L233) | — | — |
| [`Arc330.finite_spread`](../papers/relay-2026-12-28c/Inside-R330/Arc.lean#L247) | — | — |
| [`Arc330.rate`](../papers/relay-2026-12-28c/Inside-R330/Arc.lean#L260) | E' minus E is controlled by the derivative of the angular overlap. | — |
| [`Arc330.constant_speed`](../papers/relay-2026-12-28c/Inside-R330/Arc.lean#L270) | — | — |
| [`Arc330.final_estimate`](../papers/relay-2026-12-28c/Inside-R330/Arc.lean#L277) | — | — |

## Inside-R330.Pair

[Open `papers/relay-2026-12-28c/Inside-R330/Pair.lean`](../papers/relay-2026-12-28c/Inside-R330/Pair.lean) · 151 lines · [Study](../papers/relay-2026-12-28c/Inside-R330/README.md) · [Compiler report](../papers/relay-2026-12-28c/Inside-R330/Pair-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Pair330.unchanged`](../papers/relay-2026-12-28c/Inside-R330/Pair.lean#L15) | — | — |
| [`Pair330.separable`](../papers/relay-2026-12-28c/Inside-R330/Pair.lean#L20) | — | — |
| [`Pair330.robust_diff`](../papers/relay-2026-12-28c/Inside-R330/Pair.lean#L30) | — | — |
| [`Pair330.lower`](../papers/relay-2026-12-28c/Inside-R330/Pair.lean#L40) | — | — |
| [`Pair330.checkerboard`](../papers/relay-2026-12-28c/Inside-R330/Pair.lean#L47) | — | — |
| [`Pair330.minimax`](../papers/relay-2026-12-28c/Inside-R330/Pair.lean#L59) | — | — |
| [`Pair330.product_bound`](../papers/relay-2026-12-28c/Inside-R330/Pair.lean#L72) | The factors below multiply to the squared overlap. | — |
| [`Pair330.overlap`](../papers/relay-2026-12-28c/Inside-R330/Pair.lean#L79) | — | — |
| [`Pair330.amplitude_product`](../papers/relay-2026-12-28c/Inside-R330/Pair.lean#L88) | If one is given amplitude bounds instead, a distinct threshold is needed. | — |
| [`Pair330.transfer_ceiling`](../papers/relay-2026-12-28c/Inside-R330/Pair.lean#L95) | — | — |
| [`Pair330.detuned`](../papers/relay-2026-12-28c/Inside-R330/Pair.lean#L100) | — | — |
| [`Pair330.chord`](../papers/relay-2026-12-28c/Inside-R330/Pair.lean#L107) | — | — |
| [`Pair330.allowance`](../papers/relay-2026-12-28c/Inside-R330/Pair.lean#L112) | — | — |
| [`Pair330.null_amplitude`](../papers/relay-2026-12-28c/Inside-R330/Pair.lean#L117) | — | — |
| [`Pair330.null_probability`](../papers/relay-2026-12-28c/Inside-R330/Pair.lean#L123) | — | — |
| [`Pair330.contrast`](../papers/relay-2026-12-28c/Inside-R330/Pair.lean#L130) | — | — |

## Inside-R331.Angle

[Open `papers/relay-2026-12-28c/Inside-R331/Angle.lean`](../papers/relay-2026-12-28c/Inside-R331/Angle.lean) · 99 lines · [Study](../papers/relay-2026-12-28c/Inside-R331/README.md) · [Compiler report](../papers/relay-2026-12-28c/Inside-R331/Angle-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Angle331.defect`](../papers/relay-2026-12-28c/Inside-R331/Angle.lean#L16) | — | — |
| [`Angle331.triangle`](../papers/relay-2026-12-28c/Inside-R331/Angle.lean#L22) | — | — |
| [`Angle331.sharp`](../papers/relay-2026-12-28c/Inside-R331/Angle.lean#L27) | — | — |
| [`Angle331.six`](../papers/relay-2026-12-28c/Inside-R331/Angle.lean#L40) | — | — |
| [`Angle331.aggregate`](../papers/relay-2026-12-28c/Inside-R331/Angle.lean#L49) | The two global sums are hypotheses. D is the determinant of the period energy in the application. The harmonic and topological arguments are separate. | — |
| [`Angle331.speed_ratio`](../papers/relay-2026-12-28c/Inside-R331/Angle.lean#L74) | q and q/D denote the primal and dual quadratic forms at one direction. | — |
| [`Angle331.centre`](../papers/relay-2026-12-28c/Inside-R331/Angle.lean#L80) | Eliminate a central site on one triangular face. The least added energy is one third of the boundary energy, for arbitrary vertex values. | — |
| [`Angle331.refine_ratio`](../papers/relay-2026-12-28c/Inside-R331/Angle.lean#L85) | — | — |

## Inside-R332.Bound

[Open `papers/relay-2026-12-28c/Inside-R332/Bound.lean`](../papers/relay-2026-12-28c/Inside-R332/Bound.lean) · 197 lines · [Study](../papers/relay-2026-12-28c/Inside-R332/README.md) · [Compiler report](../papers/relay-2026-12-28c/Inside-R332/Bound-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Bound332.vanishes`](../papers/relay-2026-12-28c/Inside-R332/Bound.lean#L25) | Positive ages remaining in the horizon have no leaf readout. | — |
| [`Bound332.split`](../papers/relay-2026-12-28c/Inside-R332/Bound.lean#L44) | At each new depth the unevolved leaf space is independent of the rest. | — |
| [`Bound332.stack_rank`](../papers/relay-2026-12-28c/Inside-R332/Bound.lean#L57) | Exact dimension of the stack, without requiring it to fill the room. | — |
| [`Bound332.room`](../papers/relay-2026-12-28c/Inside-R332/Bound.lean#L74) | The dimension bound only needs a binary readout, with no ability to distinguish between the different non-leaves. | — |
| [`Bound332.reached`](../papers/relay-2026-12-28c/Inside-R332/Bound.lean#L84) | If a visible input has no predecessor then no positive iterate can equal it. | — |
| [`Bound332.exact_lower`](../papers/relay-2026-12-28c/Inside-R332/Bound.lean#L95) | A visible sector family. Only one binary linear classifier of the sectors is needed. The test at time t is on a fresh launch with no intermediate reads. | — |
| [`Bound332.exact_labels`](../papers/relay-2026-12-28c/Inside-R332/Bound.lean#L134) | Fixed linear outcome filters can recover the lower bound with only the assumption that every launch vector is nonzero. Launch independence and the leaf classifier are consequences of the tests, including the one at age zero. | — |

## Inside-R332.Build

[Open `papers/relay-2026-12-28c/Inside-R332/Build.lean`](../papers/relay-2026-12-28c/Inside-R332/Build.lean) · 265 lines · [Study](../papers/relay-2026-12-28c/Inside-R332/README.md) · [Compiler report](../papers/relay-2026-12-28c/Inside-R332/Build-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Build332.choosePredecessors`](../papers/relay-2026-12-28c/Inside-R332/Build.lean#L25) | A permutation that chooses one predecessor of every label that has one. The remaining inputs take the unused outputs. | — |
| [`Build332.previous_insert`](../papers/relay-2026-12-28c/Inside-R332/Build.lean#L55) | — | — |
| [`Build332.advance`](../papers/relay-2026-12-28c/Inside-R332/Build.lean#L83) | — | — |
| [`Build332.replay`](../papers/relay-2026-12-28c/Inside-R332/Build.lean#L104) | — | — |
| [`Build332.roomSize`](../papers/relay-2026-12-28c/Inside-R332/Build.lean#L117) | — | — |
| [`Build332.build`](../papers/relay-2026-12-28c/Inside-R332/Build.lean#L121) | — | — |
| [`Build332.output_witness`](../papers/relay-2026-12-28c/Inside-R332/Build.lean#L143) | — | — |
| [`Build332.separate`](../papers/relay-2026-12-28c/Inside-R332/Build.lean#L149) | — | — |
| [`Build332.witness_injective`](../papers/relay-2026-12-28c/Inside-R332/Build.lean#L162) | — | — |
| [`Build332.lower`](../papers/relay-2026-12-28c/Inside-R332/Build.lean#L181) | Every exact classical realization must have at least the constructed size. | — |
| [`Build332.sector`](../papers/relay-2026-12-28c/Inside-R332/Build.lean#L188) | This lower bound holds separately in every readout sector. | — |
| [`Build332.exactSector`](../papers/relay-2026-12-28c/Inside-R332/Build.lean#L198) | Every capacity in the last theorem is attained at minimum total size. | — |
| [`Build332.countSector`](../papers/relay-2026-12-28c/Inside-R332/Build.lean#L223) | — | — |
| [`Build332.buildOptimal`](../papers/relay-2026-12-28c/Inside-R332/Build.lean#L240) | The same fixed readout meets every sector bound at the same time. | — |

## Inside-R332.Choice

[Open `papers/relay-2026-12-28c/Inside-R332/Choice.lean`](../papers/relay-2026-12-28c/Inside-R332/Choice.lean) · 156 lines · [Study](../papers/relay-2026-12-28c/Inside-R332/README.md) · [Compiler report](../papers/relay-2026-12-28c/Inside-R332/Choice-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Choice332.invariant`](../papers/relay-2026-12-28c/Inside-R332/Choice.lean#L17) | Two expressions for the second derivative, together with the first derivative equation, fix this invariant on the nonzero branch. | — |
| [`Choice332.linearLaw`](../papers/relay-2026-12-28c/Inside-R332/Choice.lean#L37) | A derivative of the invariant yields a linear law on that branch. | — |
| [`Choice332.selection`](../papers/relay-2026-12-28c/Inside-R332/Choice.lean#L50) | Combined pointwise selection. Positivity also forces η to be positive. | — |
| [`Choice332.zeroBranch`](../papers/relay-2026-12-28c/Inside-R332/Choice.lean#L68) | At q = 0 the derivative equations by themselves do not select H. | — |
| [`Choice332.arity`](../papers/relay-2026-12-28c/Inside-R332/Choice.lean#L76) | A strict threshold is necessary at the smallest allowed arity. | — |
| [`Choice332.aritySign`](../papers/relay-2026-12-28c/Inside-R332/Choice.lean#L81) | The corresponding sign obstruction for a finite number of inputs. | — |
| [`Choice332.commonTerm`](../papers/relay-2026-12-28c/Inside-R332/Choice.lean#L87) | The two proposed reciprocal sums disagree at unequal old arguments. The common term can be any real number. | — |
| [`Choice332.splitNecessary`](../papers/relay-2026-12-28c/Inside-R332/Choice.lean#L95) | A positive split can meet both equations only if x = y. | — |
| [`Choice332.noSplit`](../papers/relay-2026-12-28c/Inside-R332/Choice.lean#L101) | When the two old arguments differ there is no common positive w. | — |
| [`Choice332.mixed`](../papers/relay-2026-12-28c/Inside-R332/Choice.lean#L110) | Reduce the mixed-gradient condition in three log readings. Here u, v, w are q(y-z), q(x-z), q(x-y), and A, B, C are g(y,z), g(x,z), g(x,y). | — |
| [`Choice332.shift`](../papers/relay-2026-12-28c/Inside-R332/Choice.lean#L119) | At (h,0,-t), solve the mixed condition for v = q(t+h). The coefficients A, B, C now denote the positive reciprocals of the links. | — |
| [`Choice332.atEquality`](../papers/relay-2026-12-28c/Inside-R332/Choice.lean#L126) | The three terms after differentiating at equal readings imply (2). | — |
| [`Choice332.opposite`](../papers/relay-2026-12-28c/Inside-R332/Choice.lean#L133) | Apply (2) at opposite arguments and use the prescribed ratio l/Z. | — |

## Inside-R332.Sector

[Open `papers/relay-2026-12-28c/Inside-R332/Sector.lean`](../papers/relay-2026-12-28c/Inside-R332/Sector.lean) · 147 lines · [Study](../papers/relay-2026-12-28c/Inside-R332/README.md) · [Compiler report](../papers/relay-2026-12-28c/Inside-R332/Sector-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Sector332.contains`](../papers/relay-2026-12-28c/Inside-R332/Sector.lean#L31) | A space containing the tested histories with a chosen final label set contains their stack. | — |
| [`Sector332.null_image`](../papers/relay-2026-12-28c/Inside-R332/Sector.lean#L57) | The leaf filter kills the evolved stack before the horizon. | — |
| [`Sector332.split`](../papers/relay-2026-12-28c/Inside-R332/Sector.lean#L69) | Newly admitted leaf directions are disjoint from the shifted stack. | — |
| [`Sector332.demand_step`](../papers/relay-2026-12-28c/Inside-R332/Sector.lean#L92) | — | — |
| [`Sector332.count`](../papers/relay-2026-12-28c/Inside-R332/Sector.lean#L102) | — | — |
| [`Sector332.rank`](../papers/relay-2026-12-28c/Inside-R332/Sector.lean#L110) | — | — |
| [`Sector332.sector_lower`](../papers/relay-2026-12-28c/Inside-R332/Sector.lean#L130) | Take p to be equality to a particular output label. The sector A must then have capacity at least the stated sum of multiplicities. | — |

## Inside-R332.Share

[Open `papers/relay-2026-12-28c/Inside-R332/Share.lean`](../papers/relay-2026-12-28c/Inside-R332/Share.lean) · 171 lines · [Study](../papers/relay-2026-12-28c/Inside-R332/README.md) · [Compiler report](../papers/relay-2026-12-28c/Inside-R332/Share-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Share332.dissipation`](../papers/relay-2026-12-28c/Inside-R332/Share.lean#L17) | Symmetric exchange on three sites gives a sum of squares. | — |
| [`Share332.constantTriple`](../papers/relay-2026-12-28c/Inside-R332/Share.lean#L25) | Every harmonic triple for positive symmetric weights is constant. | — |
| [`Share332.normalize`](../papers/relay-2026-12-28c/Inside-R332/Share.lean#L43) | Normalize a common ratio by the sum of three logarithmic derivatives. | — |
| [`Share332.shares`](../papers/relay-2026-12-28c/Inside-R332/Share.lean#L56) | Combining harmonicity and normalization determines all three shares. | — |
| [`Share332.curlFactor`](../papers/relay-2026-12-28c/Inside-R332/Share.lean#L68) | After Euler's identity the boundary curl is ab times the derivative difference. | — |
| [`Share332.curl`](../papers/relay-2026-12-28c/Inside-R332/Share.lean#L73) | — | — |
| [`Share332.root`](../papers/relay-2026-12-28c/Inside-R332/Share.lean#L81) | The positive square root satisfies the defining polynomial. | — |
| [`Share332.halfSum`](../papers/relay-2026-12-28c/Inside-R332/Share.lean#L87) | Algebraic condition for the half-angle tangent sum. | — |
| [`Share332.denominator`](../papers/relay-2026-12-28c/Inside-R332/Share.lean#L94) | Denominator in the half-angle derivative. | — |
| [`Share332.logPart`](../papers/relay-2026-12-28c/Inside-R332/Share.lean#L99) | Specialize the differentiated root equation in one direction. | — |
| [`Share332.response`](../papers/relay-2026-12-28c/Inside-R332/Share.lean#L108) | Off-diagonal response when y is the logarithmic share at b. | — |
| [`Share332.boundaryShare`](../papers/relay-2026-12-28c/Inside-R332/Share.lean#L116) | Both boundary derivatives are fixed by the local ratio. | — |
| [`Share332.completeRow`](../papers/relay-2026-12-28c/Inside-R332/Share.lean#L129) | A row of the angle response, including the derivative at the same site. The derivative data are supplied as three polynomial identities. | — |

## Inside-R333.Kernel

[Open `papers/relay-2026-12-28c/Inside-R333/Kernel.lean`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean) · 305 lines · [Study](../papers/relay-2026-12-28c/Inside-R333/README.md) · [Compiler report](../papers/relay-2026-12-28c/Inside-R333/Kernel-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Kernel333.whole`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean#L22) | — | — |
| [`Kernel333.pointer_self`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean#L26) | — | — |
| [`Kernel333.pointer_mul`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean#L29) | — | — |
| [`Kernel333.pointer_other`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean#L32) | — | — |
| [`Kernel333.pointer_sum`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean#L35) | — | — |
| [`Kernel333.pointer_trace`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean#L38) | — | — |
| [`Kernel333.pointer_positive`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean#L41) | — | — |
| [`Kernel333.fractional_not_whole`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean#L46) | No whole obeying the Law can assign a strictly fractional weight to a pointer. | — |
| [`Kernel333.amp_star`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean#L58) | — | — |
| [`Kernel333.amp_sq`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean#L61) | — | — |
| [`Kernel333.amp_unit`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean#L65) | — | — |
| [`Kernel333.normal_star`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean#L73) | — | — |
| [`Kernel333.scale_star`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean#L78) | — | — |
| [`Kernel333.scale_ne`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean#L81) | — | — |
| [`Kernel333.normal_axis`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean#L87) | — | — |
| [`Kernel333.normal_sq`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean#L90) | — | — |
| [`Kernel333.correction_sq`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean#L106) | — | — |
| [`Kernel333.toggle_self`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean#L116) | — | — |
| [`Kernel333.toggle_sq`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean#L120) | — | — |
| [`Kernel333.toggle_unitary`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean#L126) | — | — |
| [`Kernel333.toggle_row`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean#L132) | — | — |
| [`Kernel333.select`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean#L141) | Only a prepared question has the desired noninteger weight. | — |
| [`Kernel333.arbitrary_displays`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean#L154) | The whole Law, same pure launch and same projective readout for every setting. The display function need not obey any comparison calibration. | — |
| [`Kernel333.selector_not_law`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean#L172) | A strict fractional reading certifies that the conditional functional cannot replace the weight of the entire room, even though the room obeys Law. | — |
| [`Kernel333.power_entry`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean#L185) | — | — |
| [`Kernel333.return_floor`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean#L202) | Uniformly approximating a monotone display indefinitely by powers of one finite unitary requires error at least half of every target excursion. | — |
| [`Kernel333.ceiling`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean#L242) | Uniformly approximating a monotone display indefinitely by powers of one finite unitary requires error at least half of every target excursion. | — |
| [`Kernel333.reading_ceiling`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean#L253) | In particular the obstruction applies to any fixed preparation and question. | — |
| [`Kernel333.many_commands`](../papers/relay-2026-12-28c/Inside-R333/Kernel.lean#L262) | One common normalized launch. If each of m repeated commands can drive its own target share monotonically to 1, the uniform error is at least 1 - 1/m for m positive, regardless of the size of the unitary room. | — |

## Inside-R333.Median

[Open `papers/relay-2026-12-28c/Inside-R333/Median.lean`](../papers/relay-2026-12-28c/Inside-R333/Median.lean) · 201 lines · [Study](../papers/relay-2026-12-28c/Inside-R333/README.md) · [Compiler report](../papers/relay-2026-12-28c/Inside-R333/Median-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Median333.pair`](../papers/relay-2026-12-28c/Inside-R333/Median.lean#L29) | — | — |
| [`Median333.half`](../papers/relay-2026-12-28c/Inside-R333/Median.lean#L42) | — | — |
| [`Median333.capLower`](../papers/relay-2026-12-28c/Inside-R333/Median.lean#L49) | — | — |
| [`Median333.lowerSide`](../papers/relay-2026-12-28c/Inside-R333/Median.lean#L55) | On the lower side, the larger coefficient multiplies a weight of at most one half except at the unique middle rank of an odd arity. | — |
| [`Median333.reflect`](../papers/relay-2026-12-28c/Inside-R333/Median.lean#L77) | — | — |
| [`Median333.arity`](../papers/relay-2026-12-28c/Inside-R333/Median.lean#L92) | — | — |
| [`Median333.capStrict`](../papers/relay-2026-12-28c/Inside-R333/Median.lean#L99) | — | — |
| [`Median333.expectation`](../papers/relay-2026-12-28c/Inside-R333/Median.lean#L104) | — | — |
| [`Median333.ternary`](../papers/relay-2026-12-28c/Inside-R333/Median.lean#L114) | — | — |
| [`Median333.scores`](../papers/relay-2026-12-28c/Inside-R333/Median.lean#L123) | — | — |
| [`Median333.exteriorBound`](../papers/relay-2026-12-28c/Inside-R333/Median.lean#L132) | — | — |
| [`Median333.exactMedian`](../papers/relay-2026-12-28c/Inside-R333/Median.lean#L139) | — | — |
| [`Median333.replacements`](../papers/relay-2026-12-28c/Inside-R333/Median.lean#L153) | Number the old points from zero in sorted order. Removing one of the k lower points leaves the inserted point at rank k, otherwise at k+1. | — |
| [`Median333.ternaryExpectation`](../papers/relay-2026-12-28c/Inside-R333/Median.lean#L166) | Grouping the four possible ranks with their actual probabilities. | — |

## Inside-R333.Rigid

[Open `papers/relay-2026-12-28c/Inside-R333/Rigid.lean`](../papers/relay-2026-12-28c/Inside-R333/Rigid.lean) · 161 lines · [Study](../papers/relay-2026-12-28c/Inside-R333/README.md) · [Compiler report](../papers/relay-2026-12-28c/Inside-R333/Rigid-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Rigid333.response`](../papers/relay-2026-12-28c/Inside-R333/Rigid.lean#L19) | A and B denote the opposite log responses times four times the area. U, V, W are the squared opposite edges in order. | — |
| [`Rigid333.twoProbes`](../papers/relay-2026-12-28c/Inside-R333/Rigid.lean#L29) | Quantitative finite identity before imposing reciprocity. | — |
| [`Rigid333.uniformBound`](../papers/relay-2026-12-28c/Inside-R333/Rigid.lean#L41) | — | — |
| [`Rigid333.solve`](../papers/relay-2026-12-28c/Inside-R333/Rigid.lean#L49) | — | — |
| [`Rigid333.residualDerivative`](../papers/relay-2026-12-28c/Inside-R333/Rigid.lean#L60) | — | — |
| [`Rigid333.integrate`](../papers/relay-2026-12-28c/Inside-R333/Rigid.lean#L70) | — | — |
| [`Rigid333.quadratic`](../papers/relay-2026-12-28c/Inside-R333/Rigid.lean#L93) | Classification after the log derivatives of squared lengths have been identified as the homogeneous function H plus W. | — |
| [`Rigid333.fromResponses`](../papers/relay-2026-12-28c/Inside-R333/Rigid.lean#L111) | Main implication with the common measured response as a premise. D a b is the derivative of W a b in the log of its first argument. A is the common reciprocal cross response multiplied by four times area. | — |
| [`Rigid333.contrast`](../papers/relay-2026-12-28c/Inside-R333/Rigid.lean#L137) | The isosceles length identity removes the unknown overall scale. | — |
| [`Rigid333.inverse`](../papers/relay-2026-12-28c/Inside-R333/Rigid.lean#L140) | — | — |

## Inside-R333.Sharp

[Open `papers/relay-2026-12-28c/Inside-R333/Sharp.lean`](../papers/relay-2026-12-28c/Inside-R333/Sharp.lean) · 200 lines · [Study](../papers/relay-2026-12-28c/Inside-R333/README.md) · [Compiler report](../papers/relay-2026-12-28c/Inside-R333/Sharp-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Sharp333.quarticGap`](../papers/relay-2026-12-28c/Inside-R333/Sharp.lean#L21) | — | — |
| [`Sharp333.quartic`](../papers/relay-2026-12-28c/Inside-R333/Sharp.lean#L26) | — | — |
| [`Sharp333.quarticEquality`](../papers/relay-2026-12-28c/Inside-R333/Sharp.lean#L31) | — | — |
| [`Sharp333.attained`](../papers/relay-2026-12-28c/Inside-R333/Sharp.lean#L36) | — | — |
| [`Sharp333.optimal`](../papers/relay-2026-12-28c/Inside-R333/Sharp.lean#L45) | — | — |
| [`Sharp333.otherGap`](../papers/relay-2026-12-28c/Inside-R333/Sharp.lean#L51) | — | — |
| [`Sharp333.otherStrict`](../papers/relay-2026-12-28c/Inside-R333/Sharp.lean#L55) | — | — |
| [`Sharp333.cPositive`](../papers/relay-2026-12-28c/Inside-R333/Sharp.lean#L61) | — | — |
| [`Sharp333.cRecurrence`](../papers/relay-2026-12-28c/Inside-R333/Sharp.lean#L66) | — | — |
| [`Sharp333.cDecreasing`](../papers/relay-2026-12-28c/Inside-R333/Sharp.lean#L75) | — | — |
| [`Sharp333.cFour`](../papers/relay-2026-12-28c/Inside-R333/Sharp.lean#L84) | — | — |
| [`Sharp333.cBound`](../papers/relay-2026-12-28c/Inside-R333/Sharp.lean#L88) | — | — |
| [`Sharp333.moment`](../papers/relay-2026-12-28c/Inside-R333/Sharp.lean#L105) | — | — |
| [`Sharp333.modeBound`](../papers/relay-2026-12-28c/Inside-R333/Sharp.lean#L117) | — | — |
| [`Sharp333.weighted`](../papers/relay-2026-12-28c/Inside-R333/Sharp.lean#L127) | An arbitrary finite nonnegative mixture of comparisons. | — |
| [`Sharp333.calibration`](../papers/relay-2026-12-28c/Inside-R333/Sharp.lean#L149) | Equality allows weight at the constant mode and at sharp quartic points only. | — |
| [`Sharp333.weightedDeficit`](../papers/relay-2026-12-28c/Inside-R333/Sharp.lean#L162) | The total slack bounds the contribution away from the equality modes. | — |
