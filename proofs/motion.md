# Can two local clocks share one law?

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../papers/motion-2026-12-23/)

R37–R40. Local proofs about readers, privacy and shared motion. Exact R33 source copies retain their original entries. Physical and channel reductions are written arguments.

[Four studies and reproduction](../papers/motion-2026-12-23/README.md) · [What Lean checks](../papers/motion-2026-12-23/Inside-SharedMotion/Checks.md) · [Interactive comparisons](https://thantiklermcirony.github.io/bounded-observer/records.html#motion)

| Module | Purpose | Named results |
| --- | --- | ---: |
| [Inside-Exchange.Exchange](#inside-exchangeexchange) | Inside-Exchange.Exchange | 15 |
| [Inside-ReturnBand.CommonMoments](#inside-returnbandcommonmoments) | Inside-ReturnBand.CommonMoments | 8 |
| [Inside-ReturnBand.Menu](#inside-returnbandmenu) | Inside-ReturnBand.Menu | 5 |
| [Inside-ReturnBand.ReturnTest](#inside-returnbandreturntest) | Inside-ReturnBand.ReturnTest | 5 |
| [Inside-ReturnBand.SplitPath](#inside-returnbandsplitpath) | Inside-ReturnBand.SplitPath | 7 |
| [Inside-ReturnBand.Swap](#inside-returnbandswap) | Inside-ReturnBand.Swap | 4 |
| [Inside-Ports.Lifts](#inside-portslifts) | Inside-Ports.Lifts | 3 |
| [Inside-Ports.Lines](#inside-portslines) | Inside-Ports.Lines | 3 |
| [Inside-Ports.Motion](#inside-portsmotion) | Inside-Ports.Motion | 3 |
| [Inside-Ports.OneStop](#inside-portsonestop) | Inside-Ports.OneStop | 4 |
| [Inside-Ports.Overlap](#inside-portsoverlap) | Inside-Ports.Overlap | 5 |
| [Inside-Ports.Schedule](#inside-portsschedule) | Inside-Ports.Schedule | 3 |
| [Inside-Ports.Spread](#inside-portsspread) | Inside-Ports.Spread | 5 |
| [Inside-Ports.Witness](#inside-portswitness) | Inside-Ports.Witness | 5 |
| [Inside-SharedMotion.Shared](#inside-sharedmotionshared) | Inside-SharedMotion.Shared | 14 |

## Inside-Exchange.Exchange

[Open `papers/motion-2026-12-23/Inside-Exchange/Exchange.lean`](../papers/motion-2026-12-23/Inside-Exchange/Exchange.lean) · 119 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Exchange.small`](../papers/motion-2026-12-23/Inside-Exchange/Exchange.lean#L8) | — | — |
| [`Exchange.threshold`](../papers/motion-2026-12-23/Inside-Exchange/Exchange.lean#L21) | — | — |
| [`Exchange.odd`](../papers/motion-2026-12-23/Inside-Exchange/Exchange.lean#L32) | — | — |
| [`Exchange.twoSteps`](../papers/motion-2026-12-23/Inside-Exchange/Exchange.lean#L35) | — | — |
| [`Exchange.threeSteps`](../papers/motion-2026-12-23/Inside-Exchange/Exchange.lean#L36) | — | — |
| [`Exchange.uniqueMove`](../papers/motion-2026-12-23/Inside-Exchange/Exchange.lean#L40) | — | — |
| [`Exchange.flatCap`](../papers/motion-2026-12-23/Inside-Exchange/Exchange.lean#L54) | — | — |
| [`Exchange.hitCost`](../papers/motion-2026-12-23/Inside-Exchange/Exchange.lean#L60) | — | — |
| [`Exchange.partialSwap`](../papers/motion-2026-12-23/Inside-Exchange/Exchange.lean#L63) | — | — |
| [`Exchange.protectedHit`](../papers/motion-2026-12-23/Inside-Exchange/Exchange.lean#L71) | — | — |
| [`Exchange.transferFloor`](../papers/motion-2026-12-23/Inside-Exchange/Exchange.lean#L77) | — | — |
| [`Exchange.scores`](../papers/motion-2026-12-23/Inside-Exchange/Exchange.lean#L85) | — | — |
| [`Exchange.timingCost`](../papers/motion-2026-12-23/Inside-Exchange/Exchange.lean#L91) | — | — |
| [`Exchange.timingMargin`](../papers/motion-2026-12-23/Inside-Exchange/Exchange.lean#L97) | — | — |
| [`Exchange.timingExample`](../papers/motion-2026-12-23/Inside-Exchange/Exchange.lean#L100) | — | — |

## Inside-ReturnBand.CommonMoments

[Open `papers/motion-2026-12-23/Inside-ReturnBand/CommonMoments.lean`](../papers/motion-2026-12-23/Inside-ReturnBand/CommonMoments.lean) · 136 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ReturnBand.ladder_monic`](../papers/motion-2026-12-23/Inside-ReturnBand/CommonMoments.lean#L14) | — | — |
| [`ReturnBand.ladder_degree`](../papers/motion-2026-12-23/Inside-ReturnBand/CommonMoments.lean#L17) | — | — |
| [`ReturnBand.witness_degree`](../papers/motion-2026-12-23/Inside-ReturnBand/CommonMoments.lean#L26) | — | — |
| [`ReturnBand.witness_nonzero`](../papers/motion-2026-12-23/Inside-ReturnBand/CommonMoments.lean#L32) | — | — |
| [`ReturnBand.witness_zero`](../papers/motion-2026-12-23/Inside-ReturnBand/CommonMoments.lean#L44) | — | — |
| [`ReturnBand.test_degree`](../papers/motion-2026-12-23/Inside-ReturnBand/CommonMoments.lean#L59) | — | — |
| [`ReturnBand.test_identity`](../papers/motion-2026-12-23/Inside-ReturnBand/CommonMoments.lean#L67) | — | — |
| [`ReturnBand.required_nodes`](../papers/motion-2026-12-23/Inside-ReturnBand/CommonMoments.lean#L81) | — | — |

## Inside-ReturnBand.Menu

[Open `papers/motion-2026-12-23/Inside-ReturnBand/Menu.lean`](../papers/motion-2026-12-23/Inside-ReturnBand/Menu.lean) · 52 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Menu.bounded_coordinate`](../papers/motion-2026-12-23/Inside-ReturnBand/Menu.lean#L11) | — | — |
| [`Menu.menu_obstruction`](../papers/motion-2026-12-23/Inside-ReturnBand/Menu.lean#L23) | — | — |
| [`Menu.five`](../papers/motion-2026-12-23/Inside-ReturnBand/Menu.lean#L33) | — | — |
| [`Menu.match_lift`](../papers/motion-2026-12-23/Inside-ReturnBand/Menu.lean#L37) | — | — |
| [`Menu.triple_jump`](../papers/motion-2026-12-23/Inside-ReturnBand/Menu.lean#L40) | — | — |

## Inside-ReturnBand.ReturnTest

[Open `papers/motion-2026-12-23/Inside-ReturnBand/ReturnTest.lean`](../papers/motion-2026-12-23/Inside-ReturnBand/ReturnTest.lean) · 64 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ReturnTest.endpoint_factor`](../papers/motion-2026-12-23/Inside-ReturnBand/ReturnTest.lean#L11) | — | — |
| [`ReturnTest.first_pair`](../papers/motion-2026-12-23/Inside-ReturnBand/ReturnTest.lean#L18) | — | — |
| [`ReturnTest.two_copies`](../papers/motion-2026-12-23/Inside-ReturnBand/ReturnTest.lean#L34) | — | — |
| [`ReturnTest.projective_group`](../papers/motion-2026-12-23/Inside-ReturnBand/ReturnTest.lean#L41) | — | — |
| [`ReturnTest.amplitude_band`](../papers/motion-2026-12-23/Inside-ReturnBand/ReturnTest.lean#L50) | — | — |

## Inside-ReturnBand.SplitPath

[Open `papers/motion-2026-12-23/Inside-ReturnBand/SplitPath.lean`](../papers/motion-2026-12-23/Inside-ReturnBand/SplitPath.lean) · 125 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`SplitPath.forward`](../papers/motion-2026-12-23/Inside-ReturnBand/SplitPath.lean#L14) | — | — |
| [`SplitPath.jump`](../papers/motion-2026-12-23/Inside-ReturnBand/SplitPath.lean#L18) | — | — |
| [`SplitPath.multiply`](../papers/motion-2026-12-23/Inside-ReturnBand/SplitPath.lean#L29) | — | — |
| [`SplitPath.chances`](../papers/motion-2026-12-23/Inside-ReturnBand/SplitPath.lean#L38) | — | — |
| [`SplitPath.transfer`](../papers/motion-2026-12-23/Inside-ReturnBand/SplitPath.lean#L54) | — | — |
| [`SplitPath.positive`](../papers/motion-2026-12-23/Inside-ReturnBand/SplitPath.lean#L67) | — | — |
| [`SplitPath.construct`](../papers/motion-2026-12-23/Inside-ReturnBand/SplitPath.lean#L82) | — | — |

## Inside-ReturnBand.Swap

[Open `papers/motion-2026-12-23/Inside-ReturnBand/Swap.lean`](../papers/motion-2026-12-23/Inside-ReturnBand/Swap.lean) · 48 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Swap.pair_choices`](../papers/motion-2026-12-23/Inside-ReturnBand/Swap.lean#L10) | — | — |
| [`Swap.choice_product`](../papers/motion-2026-12-23/Inside-ReturnBand/Swap.lean#L18) | — | — |
| [`Swap.width_count`](../papers/motion-2026-12-23/Inside-ReturnBand/Swap.lean#L27) | — | — |
| [`Swap.block_size`](../papers/motion-2026-12-23/Inside-ReturnBand/Swap.lean#L37) | — | — |

## Inside-Ports.Lifts

[Open `papers/motion-2026-12-23/Inside-Ports/Lifts.lean`](../papers/motion-2026-12-23/Inside-Ports/Lifts.lean) · 29 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Lifts.span`](../papers/motion-2026-12-23/Inside-Ports/Lifts.lean#L6) | — | — |
| [`Lifts.gap`](../papers/motion-2026-12-23/Inside-Ports/Lifts.lean#L13) | — | — |
| [`Lifts.ready`](../papers/motion-2026-12-23/Inside-Ports/Lifts.lean#L20) | — | — |

## Inside-Ports.Lines

[Open `papers/motion-2026-12-23/Inside-Ports/Lines.lean`](../papers/motion-2026-12-23/Inside-Ports/Lines.lean) · 75 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Lines.reduce`](../papers/motion-2026-12-23/Inside-Ports/Lines.lean#L14) | — | — |
| [`Lines.allTimes`](../papers/motion-2026-12-23/Inside-Ports/Lines.lean#L31) | — | — |
| [`Lines.select`](../papers/motion-2026-12-23/Inside-Ports/Lines.lean#L67) | — | — |

## Inside-Ports.Motion

[Open `papers/motion-2026-12-23/Inside-Ports/Motion.lean`](../papers/motion-2026-12-23/Inside-Ports/Motion.lean) · 107 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Motion.collapse`](../papers/motion-2026-12-23/Inside-Ports/Motion.lean#L11) | — | — |
| [`Motion.unique`](../papers/motion-2026-12-23/Inside-Ports/Motion.lean#L42) | — | — |
| [`Motion.exact`](../papers/motion-2026-12-23/Inside-Ports/Motion.lean#L63) | — | — |

## Inside-Ports.OneStop

[Open `papers/motion-2026-12-23/Inside-Ports/OneStop.lean`](../papers/motion-2026-12-23/Inside-Ports/OneStop.lean) · 53 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`OneStop.chord`](../papers/motion-2026-12-23/Inside-Ports/OneStop.lean#L5) | — | — |
| [`OneStop.average`](../papers/motion-2026-12-23/Inside-Ports/OneStop.lean#L22) | — | — |
| [`OneStop.minimum`](../papers/motion-2026-12-23/Inside-Ports/OneStop.lean#L35) | — | — |
| [`OneStop.optimal`](../papers/motion-2026-12-23/Inside-Ports/OneStop.lean#L45) | — | — |

## Inside-Ports.Overlap

[Open `papers/motion-2026-12-23/Inside-Ports/Overlap.lean`](../papers/motion-2026-12-23/Inside-Ports/Overlap.lean) · 54 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Overlap.schur`](../papers/motion-2026-12-23/Inside-Ports/Overlap.lean#L7) | — | — |
| [`Overlap.row`](../papers/motion-2026-12-23/Inside-Ports/Overlap.lean#L30) | — | — |
| [`Overlap.upper`](../papers/motion-2026-12-23/Inside-Ports/Overlap.lean#L36) | — | — |
| [`Overlap.attain`](../papers/motion-2026-12-23/Inside-Ports/Overlap.lean#L41) | — | — |
| [`Overlap.midpoint`](../papers/motion-2026-12-23/Inside-Ports/Overlap.lean#L43) | — | — |

## Inside-Ports.Schedule

[Open `papers/motion-2026-12-23/Inside-Ports/Schedule.lean`](../papers/motion-2026-12-23/Inside-Ports/Schedule.lean) · 49 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Schedule.irrational_factor`](../papers/motion-2026-12-23/Inside-Ports/Schedule.lean#L5) | — | — |
| [`Schedule.schedule`](../papers/motion-2026-12-23/Inside-Ports/Schedule.lean#L11) | — | — |
| [`Schedule.law`](../papers/motion-2026-12-23/Inside-Ports/Schedule.lean#L41) | — | — |

## Inside-Ports.Spread

[Open `papers/motion-2026-12-23/Inside-Ports/Spread.lean`](../papers/motion-2026-12-23/Inside-Ports/Spread.lean) · 77 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Spread.arc`](../papers/motion-2026-12-23/Inside-Ports/Spread.lean#L5) | — | — |
| [`Spread.upper`](../papers/motion-2026-12-23/Inside-Ports/Spread.lean#L16) | — | — |
| [`Spread.tangent`](../papers/motion-2026-12-23/Inside-Ports/Spread.lean#L26) | — | — |
| [`Spread.bound`](../papers/motion-2026-12-23/Inside-Ports/Spread.lean#L53) | — | — |
| [`Spread.best`](../papers/motion-2026-12-23/Inside-Ports/Spread.lean#L67) | — | — |

## Inside-Ports.Witness

[Open `papers/motion-2026-12-23/Inside-Ports/Witness.lean`](../papers/motion-2026-12-23/Inside-Ports/Witness.lean) · 50 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Witness.chord`](../papers/motion-2026-12-23/Inside-Ports/Witness.lean#L5) | — | — |
| [`Witness.nearest`](../papers/motion-2026-12-23/Inside-Ports/Witness.lean#L15) | — | — |
| [`Witness.certificate`](../papers/motion-2026-12-23/Inside-Ports/Witness.lean#L23) | — | — |
| [`Witness.parity`](../papers/motion-2026-12-23/Inside-Ports/Witness.lean#L38) | — | — |
| [`Witness.trial`](../papers/motion-2026-12-23/Inside-Ports/Witness.lean#L43) | — | — |

## Inside-SharedMotion.Shared

[Open `papers/motion-2026-12-23/Inside-SharedMotion/Shared.lean`](../papers/motion-2026-12-23/Inside-SharedMotion/Shared.lean) · 191 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Shared.basic`](../papers/motion-2026-12-23/Inside-SharedMotion/Shared.lean#L15) | — | — |
| [`Shared.tri`](../papers/motion-2026-12-23/Inside-SharedMotion/Shared.lean#L19) | — | — |
| [`Shared.pos`](../papers/motion-2026-12-23/Inside-SharedMotion/Shared.lean#L23) | — | — |
| [`Shared.heavy`](../papers/motion-2026-12-23/Inside-SharedMotion/Shared.lean#L35) | — | — |
| [`Shared.light`](../papers/motion-2026-12-23/Inside-SharedMotion/Shared.lean#L45) | — | — |
| [`Shared.conflict`](../papers/motion-2026-12-23/Inside-SharedMotion/Shared.lean#L66) | — | — |
| [`Shared.twoShift`](../papers/motion-2026-12-23/Inside-SharedMotion/Shared.lean#L93) | — | — |
| [`Shared.folded`](../papers/motion-2026-12-23/Inside-SharedMotion/Shared.lean#L106) | — | — |
| [`Shared.unrestricted`](../papers/motion-2026-12-23/Inside-SharedMotion/Shared.lean#L131) | — | — |
| [`Shared.localBound`](../papers/motion-2026-12-23/Inside-SharedMotion/Shared.lean#L137) | — | — |
| [`Shared.optimalFree`](../papers/motion-2026-12-23/Inside-SharedMotion/Shared.lean#L153) | — | — |
| [`Shared.optimalFirst`](../papers/motion-2026-12-23/Inside-SharedMotion/Shared.lean#L158) | — | — |
| [`Shared.optimalSecond`](../papers/motion-2026-12-23/Inside-SharedMotion/Shared.lean#L163) | — | — |
| [`Shared.threeToOne`](../papers/motion-2026-12-23/Inside-SharedMotion/Shared.lean#L168) | — | — |
