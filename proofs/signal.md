# What can a physical signal tell its reader?

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../papers/signal-2026-12-25/)

R128–R140. The studies ask which observations distinguish models, when reaction rules constrain motion and how a finite source can supply a signal. The Lean statements check specific implications under their stated premises. The wave calculations, numerical examples and physical tests have separate evidence.

[Reading order](../docs/signal/README.md) · [Reproduction](../papers/signal-2026-12-25/CHECKS.md) · [Source note](../papers/signal-2026-12-25/EDITORIAL.md) · [Previous studies](holding.md)

**54 new sources · 655 new theorems and lemmas**

The index matches each declaration to the saved compiler report. Rebuilding it does not recompile Lean. The combined edition distinguishes R133 Echo.quadraticDifference133 from R125 Echo.quadratic.

Three studies include copies of IDA proofs. The index compares both the sources and the reports, then keeps the existing entries for [R132 Reach](idalab.md#coveragereach), [R134 Choice](idalab.md#choicechoice) and [R136 Timing](idalab.md#matchtiming).

| Module | Purpose | Named results |
| --- | --- | ---: |
| [Inside-R128.Cell.Stationary](#inside-r128cellstationary) | Put the apparatus back before it reaches the wall | 12 |
| [Inside-R128.Ladder.Ladder](#inside-r128ladderladder) | Nine readings and a test the meter can fail | 17 |
| [Inside-R128.Offer.Choice](#inside-r128offerchoice) | Does better timing actually help? | 9 |
| [Inside-R128.Recall.Recall](#inside-r128recallrecall) | When two reminders make the same mistake | 9 |
| [Inside-R128.Scale.Scale](#inside-r128scalescale) | Can an internal meter distinguish a square root from a logarithm? | 14 |
| [Inside-R128.Test.Triangle](#inside-r128testtriangle) | Can we predict the fifth setting from the lamps alone? | 5 |
| [Inside-R129.Clock.Clock](#inside-r129clockclock) | Audit the lights using finite clock shifts | 6 |
| [Inside-R129.Cube.Cube](#inside-r129cubecube) | Three backgrounds and one repeatable switch | 18 |
| [Inside-R129.Edge.Edge](#inside-r129edgeedge) | One visible line determines a hidden chain | 21 |
| [Inside-R129.Intent.Intent](#inside-r129intentintent) | When a reminder can change the goal | 9 |
| [Inside-R129.Meter.Meter](#inside-r129metermeter) | A stationary meter with four lights | 10 |
| [Inside-R129.Readout.Readout](#inside-r129readoutreadout) | Recover a law from four joint indicators | 11 |
| [Inside-R129.Rival.Rival](#inside-r129rivalrival) | Can a clock detect levels it can never read? | 21 |
| [Inside-R130.Interior.Interior](#inside-r130interiorinterior) | Predicting an unseen boundary response from rounded readings | 24 |
| [Inside-R130.Point.Point](#inside-r130pointpoint) | What a narrow load can measure | 12 |
| [Inside-R130.Ports.Ports](#inside-r130portsports) | Three energies test whether the ports see a closed system | 10 |
| [Inside-R130.Probe.Count](#inside-r130probecount) | One local adjustment calibrates its own scale | 7 |
| [Inside-R130.Probe.Turn](#inside-r130probeturn) | One local adjustment calibrates its own scale | 9 |
| [Inside-R130.Receipt.Receipt](#inside-r130receiptreceipt) | IDA · Does knowing you can come back make it easier to let go? | 7 |
| [Inside-R131.Blind.Blind](#inside-r131blindblind) | When a nearly dark line changes the answer | 15 |
| [Inside-R131.Echo.Echo](#inside-r131echoecho) | A reflection read by two binary questions | 9 |
| [Inside-R131.Flow.Flow](#inside-r131flowflow) | A random dial sweep can count crossings without following a line | 11 |
| [Inside-R131.Gate.Gate](#inside-r131gategate) | A stationary reader with a finite clock delay | 10 |
| [Inside-R131.Law.Power](#inside-r131lawpower) | Six travel times distinguish two laws without mapping the added load | 8 |
| [Inside-R131.Law.Sign](#inside-r131lawsign) | Six travel times distinguish two laws without mapping the added load | 7 |
| [Inside-R132.Dispersion.Dispersion](#inside-r132dispersiondispersion) | One radiation bit distinguishes two free dispersion laws | 17 |
| [Inside-R132.Mixture.Mixture](#inside-r132mixturemixture) | When can a mixture hide the law of a clock? | 18 |
| [Inside-R132.Radiation.Radiation](#inside-r132radiationradiation) | Let the other matter tell time | 12 |
| [Inside-R132.Record.Record](#inside-r132recordrecord) | What would recording the same distinction twice cost? | 14 |
| [Inside-R133.Blind.Blind](#inside-r133blindblind) | Can a blind observer recover the charge split from allowed exchanges? | 24 |
| [Inside-R133.Bridge.Bridge](#inside-r133bridgebridge) | Reconstruct the shape of a kinetic law from two clocks | 11 |
| [Inside-R133.Clock.Clock](#inside-r133clockclock) | Can a clock see who paid when total charge stays fixed? | 20 |
| [Inside-R133.Composition.Composition](#inside-r133compositioncomposition) | Can the better record cost less? | 15 |
| [Inside-R133.Echo.Echo](#inside-r133echoecho) | Can the recorder work without being given the kinetic law? | 7 |
| [Inside-R133.Floor.Floor](#inside-r133floorfloor) | Can a single unread record select the kinetic law? | 11 |
| [Inside-R133.Swap.Swap](#inside-r133swapswap) | An internal comparison that separates two nearly indistinguishable laws | 17 |
| [Inside-R133.Writer.Writer](#inside-r133writerwriter) | When does a recorder move the momentum that two clocks measure? | 13 |
| [Inside-R134.Mirror.Mirror](#inside-r134mirrormirror) | Which quantity should look quadratic? | 19 |
| [Inside-R134.Recoil.Recoil](#inside-r134recoilrecoil) | Three clocks and a change in head count | 7 |
| [Inside-R135.Beams.Beams](#inside-r135beamsbeams) | A finite exchange and the Compton shift | 16 |
| [Inside-R135.Frame.Frame](#inside-r135frameframe) | An energy comparison among three observers | 21 |
| [Inside-R135.Ledger.Ledger](#inside-r135ledgerledger) | From a table of costs to a test of geometry | 6 |
| [Inside-R136.Packets.Packets](#inside-r136packetspackets) | Where the affine law comes from | 6 |
| [Inside-R136.Rest.Rest](#inside-r136restrest) | Four moves from rest | 15 |
| [Inside-R136.Shared.Shared](#inside-r136sharedshared) | How far does a minimum at rest take us? | 9 |
| [Inside-R137.Extension.Grid](#inside-r137extensiongrid) | Fine motion with a finite observer | 7 |
| [Inside-R137.Flight.Flight](#inside-r137flightflight) | The same reactions can move at different speeds | 4 |
| [Inside-R137.Law.Law](#inside-r137lawlaw) | From reactions to relative energy | 18 |
| [Inside-R138.Motion.Motion](#inside-r138motionmotion) | How many backgrounds would expose a hidden gradient interaction? | 13 |
| [Inside-R138.Resonance.Resonance](#inside-r138resonanceresonance) | Nine frequency balances determine a full dispersion | 8 |
| [Inside-R139.Gain.Gain](#inside-r139gaingain) | How much of a small wave can come back? | 11 |
| [Inside-R139.Readout.Cost](#inside-r139readoutcost) | What must the source pay before a probe arrives? | 9 |
| [Inside-R139.Rule.Rule](#inside-r139rulerule) | A threshold you can read from the resting body | 6 |
| [Inside-R140.Cost.PairCost](#inside-r140costpaircost) | When can a finite source imitate the critical wave? | 10 |

## Inside-R128.Cell.Stationary

[Open `papers/signal-2026-12-25/Inside-R128/Cell/Stationary.lean`](../papers/signal-2026-12-25/Inside-R128/Cell/Stationary.lean) · 154 lines · [R128 guide](../docs/signal/R128.md) · [Study](../papers/signal-2026-12-25/Inside-R128/Cell/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R128/Cell/Stationary-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Stationary.separation`](../papers/signal-2026-12-25/Inside-R128/Cell/Stationary.lean#L15) | — | — |
| [`Stationary.select`](../papers/signal-2026-12-25/Inside-R128/Cell/Stationary.lean#L31) | — | — |
| [`Stationary.distance`](../papers/signal-2026-12-25/Inside-R128/Cell/Stationary.lean#L45) | — | — |
| [`Stationary.echo`](../papers/signal-2026-12-25/Inside-R128/Cell/Stationary.lean#L49) | — | — |
| [`Stationary.swap_inverse`](../papers/signal-2026-12-25/Inside-R128/Cell/Stationary.lean#L52) | — | — |
| [`Stationary.two_channels`](../papers/signal-2026-12-25/Inside-R128/Cell/Stationary.lean#L58) | — | — |
| [`Stationary.mode`](../papers/signal-2026-12-25/Inside-R128/Cell/Stationary.lean#L65) | — | — |
| [`Stationary.budget`](../papers/signal-2026-12-25/Inside-R128/Cell/Stationary.lean#L71) | — | — |
| [`Stationary.mean`](../papers/signal-2026-12-25/Inside-R128/Cell/Stationary.lean#L83) | — | — |
| [`Stationary.column_sum`](../papers/signal-2026-12-25/Inside-R128/Cell/Stationary.lean#L97) | — | — |
| [`Stationary.bad_mass`](../papers/signal-2026-12-25/Inside-R128/Cell/Stationary.lean#L109) | — | — |
| [`Stationary.stationary`](../papers/signal-2026-12-25/Inside-R128/Cell/Stationary.lean#L118) | — | — |

## Inside-R128.Ladder.Ladder

[Open `papers/signal-2026-12-25/Inside-R128/Ladder/Ladder.lean`](../papers/signal-2026-12-25/Inside-R128/Ladder/Ladder.lean) · 171 lines · [R128 guide](../docs/signal/R128.md) · [Study](../papers/signal-2026-12-25/Inside-R128/Ladder/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R128/Ladder/Ladder-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Ladder.reflection`](../papers/signal-2026-12-25/Inside-R128/Ladder/Ladder.lean#L12) | — | — |
| [`Ladder.centered`](../papers/signal-2026-12-25/Inside-R128/Ladder/Ladder.lean#L16) | — | — |
| [`Ladder.recurrence`](../papers/signal-2026-12-25/Inside-R128/Ladder/Ladder.lean#L22) | — | — |
| [`Ladder.local_error`](../papers/signal-2026-12-25/Inside-R128/Ladder/Ladder.lean#L31) | — | — |
| [`Ladder.exact_unique`](../papers/signal-2026-12-25/Inside-R128/Ladder/Ladder.lean#L43) | — | — |
| [`Ladder.diameter`](../papers/signal-2026-12-25/Inside-R128/Ladder/Ladder.lean#L48) | — | — |
| [`Ladder.cofactor`](../papers/signal-2026-12-25/Inside-R128/Ladder/Ladder.lean#L64) | — | — |
| [`Ladder.weighted_error`](../papers/signal-2026-12-25/Inside-R128/Ladder/Ladder.lean#L70) | — | — |
| [`Ladder.all_four`](../papers/signal-2026-12-25/Inside-R128/Ladder/Ladder.lean#L86) | — | — |
| [`Ladder.next_row`](../papers/signal-2026-12-25/Inside-R128/Ladder/Ladder.lean#L96) | — | — |
| [`Ladder.span_first_three`](../papers/signal-2026-12-25/Inside-R128/Ladder/Ladder.lean#L102) | — | — |
| [`Ladder.first_determinant`](../papers/signal-2026-12-25/Inside-R128/Ladder/Ladder.lean#L112) | — | — |
| [`Ladder.crossing_zero`](../papers/signal-2026-12-25/Inside-R128/Ladder/Ladder.lean#L119) | — | — |
| [`Ladder.midpoint`](../papers/signal-2026-12-25/Inside-R128/Ladder/Ladder.lean#L125) | — | — |
| [`Ladder.horner_step`](../papers/signal-2026-12-25/Inside-R128/Ladder/Ladder.lean#L131) | — | — |
| [`Ladder.drift`](../papers/signal-2026-12-25/Inside-R128/Ladder/Ladder.lean#L141) | — | — |
| [`Ladder.fit_offset`](../papers/signal-2026-12-25/Inside-R128/Ladder/Ladder.lean#L145) | — | — |

## Inside-R128.Offer.Choice

[Open `papers/signal-2026-12-25/Inside-R128/Offer/Choice.lean`](../papers/signal-2026-12-25/Inside-R128/Offer/Choice.lean) · 79 lines · [R128 guide](../docs/signal/R128.md) · [Study](../papers/signal-2026-12-25/Inside-R128/Offer/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R128/Offer/Choice-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Choice128.balanced`](../papers/signal-2026-12-25/Inside-R128/Offer/Choice.lean#L13) | — | — |
| [`Choice128.direction_only`](../papers/signal-2026-12-25/Inside-R128/Offer/Choice.lean#L18) | — | — |
| [`Choice128.two_gains`](../papers/signal-2026-12-25/Inside-R128/Offer/Choice.lean#L23) | — | — |
| [`Choice128.hidden_cost`](../papers/signal-2026-12-25/Inside-R128/Offer/Choice.lean#L28) | — | — |
| [`Choice128.factor`](../papers/signal-2026-12-25/Inside-R128/Offer/Choice.lean#L37) | — | — |
| [`Choice128.loss`](../papers/signal-2026-12-25/Inside-R128/Offer/Choice.lean#L42) | — | — |
| [`Choice128.random_mean`](../papers/signal-2026-12-25/Inside-R128/Offer/Choice.lean#L52) | — | — |
| [`Choice128.range`](../papers/signal-2026-12-25/Inside-R128/Offer/Choice.lean#L55) | — | — |
| [`Choice128.missing`](../papers/signal-2026-12-25/Inside-R128/Offer/Choice.lean#L61) | — | — |

## Inside-R128.Recall.Recall

[Open `papers/signal-2026-12-25/Inside-R128/Recall/Recall.lean`](../papers/signal-2026-12-25/Inside-R128/Recall/Recall.lean) · 145 lines · [R128 guide](../docs/signal/R128.md) · [Study](../papers/signal-2026-12-25/Inside-R128/Recall/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R128/Recall/Recall-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Recall.weighted_errors`](../papers/signal-2026-12-25/Inside-R128/Recall/Recall.lean#L25) | — | — |
| [`Recall.observed`](../papers/signal-2026-12-25/Inside-R128/Recall/Recall.lean#L31) | — | — |
| [`Recall.expected`](../papers/signal-2026-12-25/Inside-R128/Recall/Recall.lean#L38) | — | — |
| [`Recall.single`](../papers/signal-2026-12-25/Inside-R128/Recall/Recall.lean#L46) | — | — |
| [`Recall.attainable`](../papers/signal-2026-12-25/Inside-R128/Recall/Recall.lean#L50) | — | — |
| [`Recall.adversary`](../papers/signal-2026-12-25/Inside-R128/Recall/Recall.lean#L70) | — | — |
| [`Recall.tight`](../papers/signal-2026-12-25/Inside-R128/Recall/Recall.lean#L84) | — | — |
| [`Recall.minimax`](../papers/signal-2026-12-25/Inside-R128/Recall/Recall.lean#L113) | — | — |
| [`Recall.worthwhile`](../papers/signal-2026-12-25/Inside-R128/Recall/Recall.lean#L120) | — | — |

## Inside-R128.Scale.Scale

[Open `papers/signal-2026-12-25/Inside-R128/Scale/Scale.lean`](../papers/signal-2026-12-25/Inside-R128/Scale/Scale.lean) · 224 lines · [R128 guide](../docs/signal/R128.md) · [Study](../papers/signal-2026-12-25/Inside-R128/Scale/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R128/Scale/Scale-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Scale.necessary`](../papers/signal-2026-12-25/Inside-R128/Scale/Scale.lean#L20) | — | — |
| [`Scale.attain`](../papers/signal-2026-12-25/Inside-R128/Scale/Scale.lean#L29) | — | — |
| [`Scale.sufficient`](../papers/signal-2026-12-25/Inside-R128/Scale/Scale.lean#L52) | — | — |
| [`Scale.line_iff`](../papers/signal-2026-12-25/Inside-R128/Scale/Scale.lean#L74) | — | — |
| [`Scale.arc_eq`](../papers/signal-2026-12-25/Inside-R128/Scale/Scale.lean#L86) | — | — |
| [`Scale.arc_inc`](../papers/signal-2026-12-25/Inside-R128/Scale/Scale.lean#L94) | — | — |
| [`Scale.residual_inc`](../papers/signal-2026-12-25/Inside-R128/Scale/Scale.lean#L121) | — | — |
| [`Scale.identifiable`](../papers/signal-2026-12-25/Inside-R128/Scale/Scale.lean#L127) | — | — |
| [`Scale.arc_parameter`](../papers/signal-2026-12-25/Inside-R128/Scale/Scale.lean#L132) | — | — |
| [`Scale.residual_boxes`](../papers/signal-2026-12-25/Inside-R128/Scale/Scale.lean#L144) | — | — |
| [`Scale.transformed_eq`](../papers/signal-2026-12-25/Inside-R128/Scale/Scale.lean#L149) | — | — |
| [`Scale.shifted`](../papers/signal-2026-12-25/Inside-R128/Scale/Scale.lean#L156) | — | — |
| [`Scale.sign_transfer`](../papers/signal-2026-12-25/Inside-R128/Scale/Scale.lean#L166) | — | — |
| [`Scale.fit_iff`](../papers/signal-2026-12-25/Inside-R128/Scale/Scale.lean#L174) | — | — |

## Inside-R128.Test.Triangle

[Open `papers/signal-2026-12-25/Inside-R128/Test/Triangle.lean`](../papers/signal-2026-12-25/Inside-R128/Test/Triangle.lean) · 66 lines · [R128 guide](../docs/signal/R128.md) · [Study](../papers/signal-2026-12-25/Inside-R128/Test/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R128/Test/Triangle-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Triangle.cancel`](../papers/signal-2026-12-25/Inside-R128/Test/Triangle.lean#L12) | — | — |
| [`Triangle.logarithm`](../papers/signal-2026-12-25/Inside-R128/Test/Triangle.lean#L18) | — | — |
| [`Triangle.root_changes`](../papers/signal-2026-12-25/Inside-R128/Test/Triangle.lean#L23) | — | — |
| [`Triangle.matching`](../papers/signal-2026-12-25/Inside-R128/Test/Triangle.lean#L31) | — | — |
| [`Triangle.counterfeit`](../papers/signal-2026-12-25/Inside-R128/Test/Triangle.lean#L44) | — | — |

## Inside-R129.Clock.Clock

[Open `papers/signal-2026-12-25/Inside-R129/Clock/Clock.lean`](../papers/signal-2026-12-25/Inside-R129/Clock/Clock.lean) · 52 lines · [R129 guide](../docs/signal/R129.md) · [Study](../papers/signal-2026-12-25/Inside-R129/Clock/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R129/Clock/Clock-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Clock.scaled_error`](../papers/signal-2026-12-25/Inside-R129/Clock/Clock.lean#L9) | — | — |
| [`Clock.simple_ratio`](../papers/signal-2026-12-25/Inside-R129/Clock/Clock.lean#L20) | — | — |
| [`Clock.double_ratio`](../papers/signal-2026-12-25/Inside-R129/Clock/Clock.lean#L25) | — | — |
| [`Clock.endpoint_error`](../papers/signal-2026-12-25/Inside-R129/Clock/Clock.lean#L30) | — | — |
| [`Clock.distinguish`](../papers/signal-2026-12-25/Inside-R129/Clock/Clock.lean#L35) | — | — |
| [`Clock.overlap`](../papers/signal-2026-12-25/Inside-R129/Clock/Clock.lean#L39) | — | — |

## Inside-R129.Cube.Cube

[Open `papers/signal-2026-12-25/Inside-R129/Cube/Cube.lean`](../papers/signal-2026-12-25/Inside-R129/Cube/Cube.lean) · 281 lines · [R129 guide](../docs/signal/R129.md) · [Study](../papers/signal-2026-12-25/Inside-R129/Cube/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R129/Cube/Cube-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Cube.direct`](../papers/signal-2026-12-25/Inside-R129/Cube/Cube.lean#L21) | — | — |
| [`Cube.good`](../papers/signal-2026-12-25/Inside-R129/Cube/Cube.lean#L33) | — | — |
| [`Cube.deriv_change`](../papers/signal-2026-12-25/Inside-R129/Cube/Cube.lean#L39) | — | — |
| [`Cube.same_bell`](../papers/signal-2026-12-25/Inside-R129/Cube/Cube.lean#L50) | — | — |
| [`Cube.secant_gap`](../papers/signal-2026-12-25/Inside-R129/Cube/Cube.lean#L61) | — | — |
| [`Cube.secant_value`](../papers/signal-2026-12-25/Inside-R129/Cube/Cube.lean#L74) | — | — |
| [`Cube.no_ordered_pair`](../papers/signal-2026-12-25/Inside-R129/Cube/Cube.lean#L88) | — | — |
| [`Cube.step_level`](../papers/signal-2026-12-25/Inside-R129/Cube/Cube.lean#L110) | — | — |
| [`Cube.match_step`](../papers/signal-2026-12-25/Inside-R129/Cube/Cube.lean#L137) | — | — |
| [`Cube.two_steps`](../papers/signal-2026-12-25/Inside-R129/Cube/Cube.lean#L144) | — | — |
| [`Cube.scale_identified`](../papers/signal-2026-12-25/Inside-R129/Cube/Cube.lean#L153) | — | — |
| [`Cube.three_steps`](../papers/signal-2026-12-25/Inside-R129/Cube/Cube.lean#L169) | — | — |
| [`Cube.recover`](../papers/signal-2026-12-25/Inside-R129/Cube/Cube.lean#L179) | — | — |
| [`Cube.six_readings`](../papers/signal-2026-12-25/Inside-R129/Cube/Cube.lean#L187) | Three paired readings identify the positive inverse-power exponent and normalized parameters, even if the rival posits different backgrounds and switch strength. | — |
| [`Cube.cube_identification`](../papers/signal-2026-12-25/Inside-R129/Cube/Cube.lean#L208) | The cube uses only {}, A, B, AB, BC and ABC. | — |
| [`Cube.pole_order`](../papers/signal-2026-12-25/Inside-R129/Cube/Cube.lean#L221) | — | — |
| [`Cube.log_separator`](../papers/signal-2026-12-25/Inside-R129/Cube/Cube.lean#L235) | — | — |
| [`Cube.log_gap`](../papers/signal-2026-12-25/Inside-R129/Cube/Cube.lean#L250) | — | — |

## Inside-R129.Edge.Edge

[Open `papers/signal-2026-12-25/Inside-R129/Edge/Edge.lean`](../papers/signal-2026-12-25/Inside-R129/Edge/Edge.lean) · 368 lines · [R129 guide](../docs/signal/R129.md) · [Study](../papers/signal-2026-12-25/Inside-R129/Edge/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R129/Edge/Edge-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Edge.nonzero_den`](../papers/signal-2026-12-25/Inside-R129/Edge/Edge.lean#L28) | — | — |
| [`Edge.positive_den`](../papers/signal-2026-12-25/Inside-R129/Edge/Edge.lean#L32) | — | — |
| [`Edge.partial_fractions`](../papers/signal-2026-12-25/Inside-R129/Edge/Edge.lean#L45) | — | — |
| [`Edge.linear_read`](../papers/signal-2026-12-25/Inside-R129/Edge/Edge.lean#L67) | — | — |
| [`Edge.same_integrals`](../papers/signal-2026-12-25/Inside-R129/Edge/Edge.lean#L84) | — | — |
| [`Edge.proper`](../papers/signal-2026-12-25/Inside-R129/Edge/Edge.lean#L93) | — | — |
| [`Edge.vanish`](../papers/signal-2026-12-25/Inside-R129/Edge/Edge.lean#L101) | — | — |
| [`Edge.positive_elsewhere`](../papers/signal-2026-12-25/Inside-R129/Edge/Edge.lean#L110) | — | — |
| [`Edge.certificate`](../papers/signal-2026-12-25/Inside-R129/Edge/Edge.lean#L123) | — | — |
| [`Edge.restriction`](../papers/signal-2026-12-25/Inside-R129/Edge/Edge.lean#L146) | — | — |
| [`Edge.basis_mass`](../papers/signal-2026-12-25/Inside-R129/Edge/Edge.lean#L163) | — | — |
| [`Edge.recover`](../papers/signal-2026-12-25/Inside-R129/Edge/Edge.lean#L178) | — | — |
| [`Edge.identify`](../papers/signal-2026-12-25/Inside-R129/Edge/Edge.lean#L196) | — | — |
| [`Edge.scale_read`](../papers/signal-2026-12-25/Inside-R129/Edge/Edge.lean#L213) | — | — |
| [`Edge.strengths`](../papers/signal-2026-12-25/Inside-R129/Edge/Edge.lean#L217) | — | — |
| [`Edge.bound_mass`](../papers/signal-2026-12-25/Inside-R129/Edge/Edge.lean#L243) | — | — |
| [`Edge.fold_inj`](../papers/signal-2026-12-25/Inside-R129/Edge/Edge.lean#L262) | — | — |
| [`Edge.folded_value`](../papers/signal-2026-12-25/Inside-R129/Edge/Edge.lean#L268) | — | — |
| [`Edge.folded_reading`](../papers/signal-2026-12-25/Inside-R129/Edge/Edge.lean#L272) | — | — |
| [`Edge.fold_lt`](../papers/signal-2026-12-25/Inside-R129/Edge/Edge.lean#L289) | — | — |
| [`Edge.gap_identify`](../papers/signal-2026-12-25/Inside-R129/Edge/Edge.lean#L294) | — | — |

## Inside-R129.Intent.Intent

[Open `papers/signal-2026-12-25/Inside-R129/Intent/Intent.lean`](../papers/signal-2026-12-25/Inside-R129/Intent/Intent.lean) · 198 lines · [R129 guide](../docs/signal/R129.md) · [Study](../papers/signal-2026-12-25/Inside-R129/Intent/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R129/Intent/Intent-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Intent.projection`](../papers/signal-2026-12-25/Inside-R129/Intent/Intent.lean#L18) | — | — |
| [`Intent.fill`](../papers/signal-2026-12-25/Inside-R129/Intent/Intent.lean#L29) | — | — |
| [`Intent.lower`](../papers/signal-2026-12-25/Inside-R129/Intent/Intent.lean#L48) | — | — |
| [`Intent.attainable`](../papers/signal-2026-12-25/Inside-R129/Intent/Intent.lean#L61) | — | — |
| [`Intent.criterion`](../papers/signal-2026-12-25/Inside-R129/Intent/Intent.lean#L125) | — | — |
| [`Intent.positive`](../papers/signal-2026-12-25/Inside-R129/Intent/Intent.lean#L143) | — | — |
| [`Intent.refinement`](../papers/signal-2026-12-25/Inside-R129/Intent/Intent.lean#L156) | — | — |
| [`Intent.random_mean`](../papers/signal-2026-12-25/Inside-R129/Intent/Intent.lean#L178) | — | — |
| [`Intent.random_error`](../papers/signal-2026-12-25/Inside-R129/Intent/Intent.lean#L181) | — | — |

## Inside-R129.Meter.Meter

[Open `papers/signal-2026-12-25/Inside-R129/Meter/Meter.lean`](../papers/signal-2026-12-25/Inside-R129/Meter/Meter.lean) · 146 lines · [R129 guide](../docs/signal/R129.md) · [Study](../papers/signal-2026-12-25/Inside-R129/Meter/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R129/Meter/Meter-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Meter.separation`](../papers/signal-2026-12-25/Inside-R129/Meter/Meter.lean#L15) | — | — |
| [`Meter.select`](../papers/signal-2026-12-25/Inside-R129/Meter/Meter.lean#L31) | — | — |
| [`Meter.distance`](../papers/signal-2026-12-25/Inside-R129/Meter/Meter.lean#L45) | — | — |
| [`Meter.centered`](../papers/signal-2026-12-25/Inside-R129/Meter/Meter.lean#L51) | — | — |
| [`Meter.mode`](../papers/signal-2026-12-25/Inside-R129/Meter/Meter.lean#L60) | — | — |
| [`Meter.budget`](../papers/signal-2026-12-25/Inside-R129/Meter/Meter.lean#L66) | — | — |
| [`Meter.mean`](../papers/signal-2026-12-25/Inside-R129/Meter/Meter.lean#L77) | — | — |
| [`Meter.column_sum`](../papers/signal-2026-12-25/Inside-R129/Meter/Meter.lean#L91) | — | — |
| [`Meter.bad_mass`](../papers/signal-2026-12-25/Inside-R129/Meter/Meter.lean#L103) | — | — |
| [`Meter.stationary`](../papers/signal-2026-12-25/Inside-R129/Meter/Meter.lean#L112) | — | — |

## Inside-R129.Readout.Readout

[Open `papers/signal-2026-12-25/Inside-R129/Readout/Readout.lean`](../papers/signal-2026-12-25/Inside-R129/Readout/Readout.lean) · 122 lines · [R129 guide](../docs/signal/R129.md) · [Study](../papers/signal-2026-12-25/Inside-R129/Readout/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R129/Readout/Readout-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Readout.covariance_pair`](../papers/signal-2026-12-25/Inside-R129/Readout/Readout.lean#L17) | — | — |
| [`Readout.covariance_cross`](../papers/signal-2026-12-25/Inside-R129/Readout/Readout.lean#L21) | — | — |
| [`Readout.centered_third`](../papers/signal-2026-12-25/Inside-R129/Readout/Readout.lean#L25) | — | — |
| [`Readout.recovery`](../papers/signal-2026-12-25/Inside-R129/Readout/Readout.lean#L31) | — | — |
| [`Readout.occupancy`](../papers/signal-2026-12-25/Inside-R129/Readout/Readout.lean#L42) | — | — |
| [`Readout.common_loss`](../papers/signal-2026-12-25/Inside-R129/Readout/Readout.lean#L46) | — | — |
| [`Readout.secant_gap`](../papers/signal-2026-12-25/Inside-R129/Readout/Readout.lean#L50) | — | — |
| [`Readout.no_smaller`](../papers/signal-2026-12-25/Inside-R129/Readout/Readout.lean#L65) | — | — |
| [`Readout.unique`](../papers/signal-2026-12-25/Inside-R129/Readout/Readout.lean#L81) | — | — |
| [`Readout.power_fit`](../papers/signal-2026-12-25/Inside-R129/Readout/Readout.lean#L89) | — | — |
| [`Readout.square_forced`](../papers/signal-2026-12-25/Inside-R129/Readout/Readout.lean#L96) | — | — |

## Inside-R129.Rival.Rival

[Open `papers/signal-2026-12-25/Inside-R129/Rival/Rival.lean`](../papers/signal-2026-12-25/Inside-R129/Rival/Rival.lean) · 172 lines · [R129 guide](../docs/signal/R129.md) · [Study](../papers/signal-2026-12-25/Inside-R129/Rival/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R129/Rival/Rival-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Rival.root`](../papers/signal-2026-12-25/Inside-R129/Rival/Rival.lean#L12) | — | — |
| [`Rival.same_on_kernel`](../papers/signal-2026-12-25/Inside-R129/Rival/Rival.lean#L16) | — | — |
| [`Rival.lowered`](../papers/signal-2026-12-25/Inside-R129/Rival/Rival.lean#L19) | — | — |
| [`Rival.no_new_lines`](../papers/signal-2026-12-25/Inside-R129/Rival/Rival.lean#L24) | — | — |
| [`Rival.strict`](../papers/signal-2026-12-25/Inside-R129/Rival/Rival.lean#L29) | — | — |
| [`Rival.combine`](../papers/signal-2026-12-25/Inside-R129/Rival/Rival.lean#L37) | — | — |
| [`Rival.harmonic`](../papers/signal-2026-12-25/Inside-R129/Rival/Rival.lean#L40) | — | — |
| [`Rival.gap`](../papers/signal-2026-12-25/Inside-R129/Rival/Rival.lean#L48) | — | — |
| [`Rival.local_penalty`](../papers/signal-2026-12-25/Inside-R129/Rival/Rival.lean#L54) | — | — |
| [`Rival.signed_pair`](../papers/signal-2026-12-25/Inside-R129/Rival/Rival.lean#L62) | — | — |
| [`Rival.separated`](../papers/signal-2026-12-25/Inside-R129/Rival/Rival.lean#L72) | — | — |
| [`Rival.mismatch`](../papers/signal-2026-12-25/Inside-R129/Rival/Rival.lean#L76) | — | — |
| [`Rival.free_roots`](../papers/signal-2026-12-25/Inside-R129/Rival/Rival.lean#L89) | — | — |
| [`Rival.cubic_det`](../papers/signal-2026-12-25/Inside-R129/Rival/Rival.lean#L93) | — | — |
| [`Rival.divided`](../papers/signal-2026-12-25/Inside-R129/Rival/Rival.lean#L103) | — | — |
| [`Rival.subtract`](../papers/signal-2026-12-25/Inside-R129/Rival/Rival.lean#L110) | — | — |
| [`Rival.hidden_order`](../papers/signal-2026-12-25/Inside-R129/Rival/Rival.lean#L117) | — | — |
| [`Rival.unique_hidden`](../papers/signal-2026-12-25/Inside-R129/Rival/Rival.lean#L123) | — | — |
| [`Rival.one_column`](../papers/signal-2026-12-25/Inside-R129/Rival/Rival.lean#L131) | — | — |
| [`Rival.two_columns`](../papers/signal-2026-12-25/Inside-R129/Rival/Rival.lean#L134) | — | — |
| [`Rival.cauchy`](../papers/signal-2026-12-25/Inside-R129/Rival/Rival.lean#L138) | — | — |

## Inside-R130.Interior.Interior

[Open `papers/signal-2026-12-25/Inside-R130/Interior/Interior.lean`](../papers/signal-2026-12-25/Inside-R130/Interior/Interior.lean) · 332 lines · [R130 guide](../docs/signal/R130.md) · [Study](../papers/signal-2026-12-25/Inside-R130/Interior/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R130/Interior/Interior-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Interior.folded_response`](../papers/signal-2026-12-25/Inside-R130/Interior/Interior.lean#L16) | — | — |
| [`Interior.kernel_diff`](../papers/signal-2026-12-25/Inside-R130/Interior/Interior.lean#L23) | — | — |
| [`Interior.kernel_injective`](../papers/signal-2026-12-25/Inside-R130/Interior/Interior.lean#L29) | — | — |
| [`Interior.kernel_product`](../papers/signal-2026-12-25/Inside-R130/Interior/Interior.lean#L36) | — | — |
| [`Interior.interpolation_coeff`](../papers/signal-2026-12-25/Inside-R130/Interior/Interior.lean#L52) | — | — |
| [`Interior.kernel_moment`](../papers/signal-2026-12-25/Inside-R130/Interior/Interior.lean#L80) | — | — |
| [`Interior.constant_cancels`](../papers/signal-2026-12-25/Inside-R130/Interior/Interior.lean#L100) | — | — |
| [`Interior.rank_one_minor`](../papers/signal-2026-12-25/Inside-R130/Interior/Interior.lean#L115) | — | — |
| [`Interior.one_atom_minor`](../papers/signal-2026-12-25/Inside-R130/Interior/Interior.lean#L119) | — | — |
| [`Interior.alternating_den`](../papers/signal-2026-12-25/Inside-R130/Interior/Interior.lean#L122) | — | — |
| [`Interior.even_weight`](../papers/signal-2026-12-25/Inside-R130/Interior/Interior.lean#L137) | — | — |
| [`Interior.odd_weights`](../papers/signal-2026-12-25/Inside-R130/Interior/Interior.lean#L141) | — | — |
| [`Interior.square_test`](../papers/signal-2026-12-25/Inside-R130/Interior/Interior.lean#L145) | — | — |
| [`Interior.value_mono`](../papers/signal-2026-12-25/Inside-R130/Interior/Interior.lean#L172) | — | — |
| [`Interior.whole_box`](../papers/signal-2026-12-25/Inside-R130/Interior/Interior.lean#L177) | — | — |
| [`Interior.lower_corner`](../papers/signal-2026-12-25/Inside-R130/Interior/Interior.lean#L188) | — | — |
| [`Interior.upper_corner`](../papers/signal-2026-12-25/Inside-R130/Interior/Interior.lean#L196) | — | — |
| [`Interior.value_mix`](../papers/signal-2026-12-25/Inside-R130/Interior/Interior.lean#L204) | — | — |
| [`Interior.mix_le`](../papers/signal-2026-12-25/Inside-R130/Interior/Interior.lean#L216) | — | — |
| [`Interior.exact_box_forecast`](../papers/signal-2026-12-25/Inside-R130/Interior/Interior.lean#L222) | — | — |
| [`Interior.shift_empty`](../papers/signal-2026-12-25/Inside-R130/Interior/Interior.lean#L264) | — | — |
| [`Interior.shift_insert`](../papers/signal-2026-12-25/Inside-R130/Interior/Interior.lean#L269) | — | — |
| [`Interior.det_fixed_row`](../papers/signal-2026-12-25/Inside-R130/Interior/Interior.lean#L282) | — | — |
| [`Interior.determinant_affine`](../papers/signal-2026-12-25/Inside-R130/Interior/Interior.lean#L296) | — | — |

## Inside-R130.Point.Point

[Open `papers/signal-2026-12-25/Inside-R130/Point/Point.lean`](../papers/signal-2026-12-25/Inside-R130/Point/Point.lean) · 130 lines · [R130 guide](../docs/signal/R130.md) · [Study](../papers/signal-2026-12-25/Inside-R130/Point/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R130/Point/Point-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Point.cutoff`](../papers/signal-2026-12-25/Inside-R130/Point/Point.lean#L12) | — | — |
| [`Point.intensity`](../papers/signal-2026-12-25/Inside-R130/Point/Point.lean#L27) | — | — |
| [`Point.dual`](../papers/signal-2026-12-25/Inside-R130/Point/Point.lean#L34) | — | — |
| [`Point.tail`](../papers/signal-2026-12-25/Inside-R130/Point/Point.lean#L47) | — | — |
| [`Point.wave`](../papers/signal-2026-12-25/Inside-R130/Point/Point.lean#L58) | — | — |
| [`Point.support`](../papers/signal-2026-12-25/Inside-R130/Point/Point.lean#L61) | — | — |
| [`Point.square_error`](../papers/signal-2026-12-25/Inside-R130/Point/Point.lean#L66) | — | — |
| [`Point.shift`](../papers/signal-2026-12-25/Inside-R130/Point/Point.lean#L74) | — | — |
| [`Point.width`](../papers/signal-2026-12-25/Inside-R130/Point/Point.lean#L81) | — | — |
| [`Point.transform`](../papers/signal-2026-12-25/Inside-R130/Point/Point.lean#L89) | — | — |
| [`Point.fourth`](../papers/signal-2026-12-25/Inside-R130/Point/Point.lean#L95) | — | — |
| [`Point.stress`](../papers/signal-2026-12-25/Inside-R130/Point/Point.lean#L100) | — | — |

## Inside-R130.Ports.Ports

[Open `papers/signal-2026-12-25/Inside-R130/Ports/Ports.lean`](../papers/signal-2026-12-25/Inside-R130/Ports/Ports.lean) · 148 lines · [R130 guide](../docs/signal/R130.md) · [Study](../papers/signal-2026-12-25/Inside-R130/Ports/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R130/Ports/Ports-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Ports.square_expansion`](../papers/signal-2026-12-25/Inside-R130/Ports/Ports.lean#L23) | — | — |
| [`Ports.balance_from_load`](../papers/signal-2026-12-25/Inside-R130/Ports/Ports.lean#L36) | — | — |
| [`Ports.gap_identity`](../papers/signal-2026-12-25/Inside-R130/Ports/Ports.lean#L45) | — | — |
| [`Ports.gap_nonnegative`](../papers/signal-2026-12-25/Inside-R130/Ports/Ports.lean#L52) | — | — |
| [`Ports.one_sided_bound`](../papers/signal-2026-12-25/Inside-R130/Ports/Ports.lean#L57) | — | — |
| [`Ports.gap_rigid`](../papers/signal-2026-12-25/Inside-R130/Ports/Ports.lean#L65) | — | — |
| [`Ports.one_sum_test`](../papers/signal-2026-12-25/Inside-R130/Ports/Ports.lean#L80) | — | — |
| [`Ports.recover_action`](../papers/signal-2026-12-25/Inside-R130/Ports/Ports.lean#L97) | — | — |
| [`Ports.hidden_mode`](../papers/signal-2026-12-25/Inside-R130/Ports/Ports.lean#L123) | — | — |
| [`Ports.blind_direction`](../papers/signal-2026-12-25/Inside-R130/Ports/Ports.lean#L132) | — | — |

## Inside-R130.Probe.Count

[Open `papers/signal-2026-12-25/Inside-R130/Probe/Count.lean`](../papers/signal-2026-12-25/Inside-R130/Probe/Count.lean) · 129 lines · [R130 guide](../docs/signal/R130.md) · [Study](../papers/signal-2026-12-25/Inside-R130/Probe/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R130/Probe/Count-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Count.polynomial_match`](../papers/signal-2026-12-25/Inside-R130/Probe/Count.lean#L16) | — | — |
| [`Count.zero_test`](../papers/signal-2026-12-25/Inside-R130/Probe/Count.lean#L32) | — | — |
| [`Count.even_lower`](../papers/signal-2026-12-25/Inside-R130/Probe/Count.lean#L38) | — | — |
| [`Count.endpoint_zero`](../papers/signal-2026-12-25/Inside-R130/Probe/Count.lean#L52) | — | — |
| [`Count.odd_lower`](../papers/signal-2026-12-25/Inside-R130/Probe/Count.lean#L69) | — | — |
| [`Count.even_rigidity`](../papers/signal-2026-12-25/Inside-R130/Probe/Count.lean#L82) | — | — |
| [`Count.even_exceptional`](../papers/signal-2026-12-25/Inside-R130/Probe/Count.lean#L104) | — | — |

## Inside-R130.Probe.Turn

[Open `papers/signal-2026-12-25/Inside-R130/Probe/Turn.lean`](../papers/signal-2026-12-25/Inside-R130/Probe/Turn.lean) · 87 lines · [R130 guide](../docs/signal/R130.md) · [Study](../papers/signal-2026-12-25/Inside-R130/Probe/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R130/Probe/Turn-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Turn.fluxRotation`](../papers/signal-2026-12-25/Inside-R130/Probe/Turn.lean#L9) | — | — |
| [`Turn.gain`](../papers/signal-2026-12-25/Inside-R130/Probe/Turn.lean#L15) | — | — |
| [`Turn.gap`](../papers/signal-2026-12-25/Inside-R130/Probe/Turn.lean#L18) | — | — |
| [`Turn.returnError`](../papers/signal-2026-12-25/Inside-R130/Probe/Turn.lean#L24) | — | — |
| [`Turn.cancel`](../papers/signal-2026-12-25/Inside-R130/Probe/Turn.lean#L29) | — | — |
| [`Turn.readError`](../papers/signal-2026-12-25/Inside-R130/Probe/Turn.lean#L39) | — | — |
| [`Turn.term`](../papers/signal-2026-12-25/Inside-R130/Probe/Turn.lean#L45) | — | — |
| [`Turn.fold`](../papers/signal-2026-12-25/Inside-R130/Probe/Turn.lean#L54) | — | — |
| [`Turn.cross`](../papers/signal-2026-12-25/Inside-R130/Probe/Turn.lean#L68) | — | — |

## Inside-R130.Receipt.Receipt

[Open `papers/signal-2026-12-25/Inside-R130/Receipt/Receipt.lean`](../papers/signal-2026-12-25/Inside-R130/Receipt/Receipt.lean) · 89 lines · [R130 guide](../docs/signal/R130.md) · [Study](../papers/signal-2026-12-25/Inside-R130/Receipt/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R130/Receipt/Receipt-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Receipt.sandwich`](../papers/signal-2026-12-25/Inside-R130/Receipt/Receipt.lean#L11) | — | — |
| [`Receipt.lowCost`](../papers/signal-2026-12-25/Inside-R130/Receipt/Receipt.lean#L18) | — | — |
| [`Receipt.highCost`](../papers/signal-2026-12-25/Inside-R130/Receipt/Receipt.lean#L26) | — | — |
| [`Receipt.middle`](../papers/signal-2026-12-25/Inside-R130/Receipt/Receipt.lean#L33) | — | — |
| [`Receipt.helps`](../papers/signal-2026-12-25/Inside-R130/Receipt/Receipt.lean#L44) | — | — |
| [`Receipt.ceiling`](../papers/signal-2026-12-25/Inside-R130/Receipt/Receipt.lean#L60) | — | — |
| [`Receipt.peak`](../papers/signal-2026-12-25/Inside-R130/Receipt/Receipt.lean#L72) | — | — |

## Inside-R131.Blind.Blind

[Open `papers/signal-2026-12-25/Inside-R131/Blind/Blind.lean`](../papers/signal-2026-12-25/Inside-R131/Blind/Blind.lean) · 118 lines · [R131 guide](../docs/signal/R131.md) · [Study](../papers/signal-2026-12-25/Inside-R131/Blind/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R131/Blind/Blind-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Blind.matching`](../papers/signal-2026-12-25/Inside-R131/Blind/Blind.lean#L9) | — | — |
| [`Blind.projector`](../papers/signal-2026-12-25/Inside-R131/Blind/Blind.lean#L16) | — | — |
| [`Blind.baseline`](../papers/signal-2026-12-25/Inside-R131/Blind/Blind.lean#L22) | — | — |
| [`Blind.avoided`](../papers/signal-2026-12-25/Inside-R131/Blind/Blind.lean#L26) | — | — |
| [`Blind.split`](../papers/signal-2026-12-25/Inside-R131/Blind/Blind.lean#L31) | — | — |
| [`Blind.lowerBranch`](../papers/signal-2026-12-25/Inside-R131/Blind/Blind.lean#L33) | — | — |
| [`Blind.displacement`](../papers/signal-2026-12-25/Inside-R131/Blind/Blind.lean#L39) | — | — |
| [`Blind.overlap`](../papers/signal-2026-12-25/Inside-R131/Blind/Blind.lean#L44) | — | — |
| [`Blind.budget`](../papers/signal-2026-12-25/Inside-R131/Blind/Blind.lean#L48) | — | — |
| [`Blind.dwell`](../papers/signal-2026-12-25/Inside-R131/Blind/Blind.lean#L53) | — | — |
| [`Blind.portWeight`](../papers/signal-2026-12-25/Inside-R131/Blind/Blind.lean#L59) | — | — |
| [`Blind.slope`](../papers/signal-2026-12-25/Inside-R131/Blind/Blind.lean#L65) | — | — |
| [`Blind.resonance`](../papers/signal-2026-12-25/Inside-R131/Blind/Blind.lean#L74) | — | — |
| [`Blind.leakage`](../papers/signal-2026-12-25/Inside-R131/Blind/Blind.lean#L83) | — | — |
| [`Blind.residence`](../papers/signal-2026-12-25/Inside-R131/Blind/Blind.lean#L92) | — | — |

## Inside-R131.Echo.Echo

[Open `papers/signal-2026-12-25/Inside-R131/Echo/Echo.lean`](../papers/signal-2026-12-25/Inside-R131/Echo/Echo.lean) · 88 lines · [R131 guide](../docs/signal/R131.md) · [Study](../papers/signal-2026-12-25/Inside-R131/Echo/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R131/Echo/Echo-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Echo.twoTails`](../papers/signal-2026-12-25/Inside-R131/Echo/Echo.lean#L10) | — | — |
| [`Echo.clockSquare`](../papers/signal-2026-12-25/Inside-R131/Echo/Echo.lean#L21) | — | — |
| [`Echo.residual`](../papers/signal-2026-12-25/Inside-R131/Echo/Echo.lean#L26) | — | — |
| [`Echo.timing`](../papers/signal-2026-12-25/Inside-R131/Echo/Echo.lean#L31) | — | — |
| [`Echo.narrow`](../papers/signal-2026-12-25/Inside-R131/Echo/Echo.lean#L39) | — | — |
| [`Echo.clip`](../papers/signal-2026-12-25/Inside-R131/Echo/Echo.lean#L45) | — | — |
| [`Echo.update`](../papers/signal-2026-12-25/Inside-R131/Echo/Echo.lean#L58) | — | — |
| [`Echo.finalWidth`](../papers/signal-2026-12-25/Inside-R131/Echo/Echo.lean#L69) | — | — |
| [`Echo.ratioUpper`](../papers/signal-2026-12-25/Inside-R131/Echo/Echo.lean#L72) | — | — |

## Inside-R131.Flow.Flow

[Open `papers/signal-2026-12-25/Inside-R131/Flow/Flow.lean`](../papers/signal-2026-12-25/Inside-R131/Flow/Flow.lean) · 97 lines · [R131 guide](../docs/signal/R131.md) · [Study](../papers/signal-2026-12-25/Inside-R131/Flow/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R131/Flow/Flow-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Flow.partition`](../papers/signal-2026-12-25/Inside-R131/Flow/Flow.lean#L13) | — | — |
| [`Flow.same_moment`](../papers/signal-2026-12-25/Inside-R131/Flow/Flow.lean#L18) | — | — |
| [`Flow.drop_second`](../papers/signal-2026-12-25/Inside-R131/Flow/Flow.lean#L22) | — | — |
| [`Flow.slope_weight`](../papers/signal-2026-12-25/Inside-R131/Flow/Flow.lean#L26) | — | — |
| [`Flow.calibration`](../papers/signal-2026-12-25/Inside-R131/Flow/Flow.lean#L30) | — | — |
| [`Flow.conditional_mean`](../papers/signal-2026-12-25/Inside-R131/Flow/Flow.lean#L40) | — | — |
| [`Flow.product_err`](../papers/signal-2026-12-25/Inside-R131/Flow/Flow.lean#L46) | — | — |
| [`Flow.unwrapped`](../papers/signal-2026-12-25/Inside-R131/Flow/Flow.lean#L58) | — | — |
| [`Flow.only_lift`](../papers/signal-2026-12-25/Inside-R131/Flow/Flow.lean#L64) | — | — |
| [`Flow.cross_window`](../papers/signal-2026-12-25/Inside-R131/Flow/Flow.lean#L73) | — | — |
| [`Flow.no_extra`](../papers/signal-2026-12-25/Inside-R131/Flow/Flow.lean#L79) | — | — |

## Inside-R131.Gate.Gate

[Open `papers/signal-2026-12-25/Inside-R131/Gate/Gate.lean`](../papers/signal-2026-12-25/Inside-R131/Gate/Gate.lean) · 86 lines · [R131 guide](../docs/signal/R131.md) · [Study](../papers/signal-2026-12-25/Inside-R131/Gate/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R131/Gate/Gate-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Gate.transfer`](../papers/signal-2026-12-25/Inside-R131/Gate/Gate.lean#L11) | — | — |
| [`Gate.jet`](../papers/signal-2026-12-25/Inside-R131/Gate/Gate.lean#L17) | — | — |
| [`Gate.double`](../papers/signal-2026-12-25/Inside-R131/Gate/Gate.lean#L27) | — | — |
| [`Gate.connection`](../papers/signal-2026-12-25/Inside-R131/Gate/Gate.lean#L34) | — | — |
| [`Gate.rotated`](../papers/signal-2026-12-25/Inside-R131/Gate/Gate.lean#L39) | — | — |
| [`Gate.split`](../papers/signal-2026-12-25/Inside-R131/Gate/Gate.lean#L45) | — | — |
| [`Gate.detector`](../papers/signal-2026-12-25/Inside-R131/Gate/Gate.lean#L50) | — | — |
| [`Gate.total`](../papers/signal-2026-12-25/Inside-R131/Gate/Gate.lean#L55) | — | — |
| [`Gate.filter`](../papers/signal-2026-12-25/Inside-R131/Gate/Gate.lean#L60) | — | — |
| [`Gate.enclose`](../papers/signal-2026-12-25/Inside-R131/Gate/Gate.lean#L67) | — | — |

## Inside-R131.Law.Power

[Open `papers/signal-2026-12-25/Inside-R131/Law/Power.lean`](../papers/signal-2026-12-25/Inside-R131/Law/Power.lean) · 129 lines · [R131 guide](../docs/signal/R131.md) · [Study](../papers/signal-2026-12-25/Inside-R131/Law/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R131/Law/Power-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Power.scale`](../papers/signal-2026-12-25/Inside-R131/Law/Power.lean#L14) | — | — |
| [`Power.strict`](../papers/signal-2026-12-25/Inside-R131/Law/Power.lean#L20) | — | — |
| [`Power.subadd`](../papers/signal-2026-12-25/Inside-R131/Law/Power.lean#L35) | — | — |
| [`Power.value`](../papers/signal-2026-12-25/Inside-R131/Law/Power.lean#L47) | — | — |
| [`Power.localBound`](../papers/signal-2026-12-25/Inside-R131/Law/Power.lean#L53) | — | — |
| [`Power.powerBound`](../papers/signal-2026-12-25/Inside-R131/Law/Power.lean#L62) | — | — |
| [`Power.below`](../papers/signal-2026-12-25/Inside-R131/Law/Power.lean#L85) | — | — |
| [`Power.identify`](../papers/signal-2026-12-25/Inside-R131/Law/Power.lean#L105) | — | — |

## Inside-R131.Law.Sign

[Open `papers/signal-2026-12-25/Inside-R131/Law/Sign.lean`](../papers/signal-2026-12-25/Inside-R131/Law/Sign.lean) · 82 lines · [R131 guide](../docs/signal/R131.md) · [Study](../papers/signal-2026-12-25/Inside-R131/Law/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R131/Law/Sign-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Sign.localIdentity`](../papers/signal-2026-12-25/Inside-R131/Law/Sign.lean#L16) | — | — |
| [`Sign.localBound`](../papers/signal-2026-12-25/Inside-R131/Law/Sign.lean#L25) | — | — |
| [`Sign.weighted`](../papers/signal-2026-12-25/Inside-R131/Law/Sign.lean#L32) | — | — |
| [`Sign.decomposition`](../papers/signal-2026-12-25/Inside-R131/Law/Sign.lean#L42) | — | — |
| [`Sign.logBound`](../papers/signal-2026-12-25/Inside-R131/Law/Sign.lean#L48) | — | — |
| [`Sign.matched`](../papers/signal-2026-12-25/Inside-R131/Law/Sign.lean#L57) | — | — |
| [`Sign.ratioTest`](../papers/signal-2026-12-25/Inside-R131/Law/Sign.lean#L67) | — | — |

## Inside-R132.Dispersion.Dispersion

[Open `papers/signal-2026-12-25/Inside-R132/Dispersion/Dispersion.lean`](../papers/signal-2026-12-25/Inside-R132/Dispersion/Dispersion.lean) · 191 lines · [R132 guide](../docs/signal/R132.md) · [Study](../papers/signal-2026-12-25/Inside-R132/Dispersion/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R132/Dispersion/Dispersion-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Dispersion.band_count`](../papers/signal-2026-12-25/Inside-R132/Dispersion/Dispersion.lean#L12) | — | — |
| [`Dispersion.relative_budget`](../papers/signal-2026-12-25/Inside-R132/Dispersion/Dispersion.lean#L19) | — | — |
| [`Dispersion.leakage`](../papers/signal-2026-12-25/Inside-R132/Dispersion/Dispersion.lean#L25) | — | — |
| [`Dispersion.weighted`](../papers/signal-2026-12-25/Inside-R132/Dispersion/Dispersion.lean#L32) | — | — |
| [`Dispersion.odds`](../papers/signal-2026-12-25/Inside-R132/Dispersion/Dispersion.lean#L42) | — | — |
| [`Dispersion.square_root_case`](../papers/signal-2026-12-25/Inside-R132/Dispersion/Dispersion.lean#L59) | — | — |
| [`Dispersion.logarithmic_case`](../papers/signal-2026-12-25/Inside-R132/Dispersion/Dispersion.lean#L71) | — | — |
| [`Dispersion.adjacent_grid`](../papers/signal-2026-12-25/Inside-R132/Dispersion/Dispersion.lean#L81) | — | — |
| [`Dispersion.efficiency`](../papers/signal-2026-12-25/Inside-R132/Dispersion/Dispersion.lean#L88) | — | — |
| [`Dispersion.signs_budget`](../papers/signal-2026-12-25/Inside-R132/Dispersion/Dispersion.lean#L108) | — | — |
| [`Dispersion.bit_stability`](../papers/signal-2026-12-25/Inside-R132/Dispersion/Dispersion.lean#L114) | — | — |
| [`Dispersion.majority`](../papers/signal-2026-12-25/Inside-R132/Dispersion/Dispersion.lean#L130) | — | — |
| [`Dispersion.final_budget`](../papers/signal-2026-12-25/Inside-R132/Dispersion/Dispersion.lean#L135) | — | — |
| [`Dispersion.index_alias`](../papers/signal-2026-12-25/Inside-R132/Dispersion/Dispersion.lean#L140) | — | — |
| [`Dispersion.cut_sandwich`](../papers/signal-2026-12-25/Inside-R132/Dispersion/Dispersion.lean#L150) | — | — |
| [`Dispersion.pencil`](../papers/signal-2026-12-25/Inside-R132/Dispersion/Dispersion.lean#L156) | — | — |
| [`Dispersion.pencil_tail`](../papers/signal-2026-12-25/Inside-R132/Dispersion/Dispersion.lean#L168) | — | — |

## Inside-R132.Mixture.Mixture

[Open `papers/signal-2026-12-25/Inside-R132/Mixture/Mixture.lean`](../papers/signal-2026-12-25/Inside-R132/Mixture/Mixture.lean) · 220 lines · [R132 guide](../docs/signal/R132.md) · [Study](../papers/signal-2026-12-25/Inside-R132/Mixture/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R132/Mixture/Mixture-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Mixture.physicalConversion`](../papers/signal-2026-12-25/Inside-R132/Mixture/Mixture.lean#L13) | — | — |
| [`Mixture.sixthPowerMatch`](../papers/signal-2026-12-25/Inside-R132/Mixture/Mixture.lean#L19) | — | — |
| [`Mixture.sixthPowerMiss`](../papers/signal-2026-12-25/Inside-R132/Mixture/Mixture.lean#L24) | — | — |
| [`Mixture.tangent`](../papers/signal-2026-12-25/Inside-R132/Mixture/Mixture.lean#L30) | — | — |
| [`Mixture.twoReadings`](../papers/signal-2026-12-25/Inside-R132/Mixture/Mixture.lean#L38) | — | — |
| [`Mixture.fourPoint`](../papers/signal-2026-12-25/Inside-R132/Mixture/Mixture.lean#L60) | — | — |
| [`Mixture.fourMass`](../papers/signal-2026-12-25/Inside-R132/Mixture/Mixture.lean#L66) | — | — |
| [`Mixture.finiteCertificate`](../papers/signal-2026-12-25/Inside-R132/Mixture/Mixture.lean#L90) | — | — |
| [`Mixture.noisyCertificate`](../papers/signal-2026-12-25/Inside-R132/Mixture/Mixture.lean#L108) | — | — |
| [`Mixture.twoSharp`](../papers/signal-2026-12-25/Inside-R132/Mixture/Mixture.lean#L122) | — | — |
| [`Mixture.twoNecessary`](../papers/signal-2026-12-25/Inside-R132/Mixture/Mixture.lean#L129) | — | — |
| [`Mixture.varianceGap`](../papers/signal-2026-12-25/Inside-R132/Mixture/Mixture.lean#L137) | — | — |
| [`Mixture.capPoint`](../papers/signal-2026-12-25/Inside-R132/Mixture/Mixture.lean#L145) | — | — |
| [`Mixture.capReadings`](../papers/signal-2026-12-25/Inside-R132/Mixture/Mixture.lean#L151) | — | — |
| [`Mixture.capSeparation`](../papers/signal-2026-12-25/Inside-R132/Mixture/Mixture.lean#L170) | — | — |
| [`Mixture.offsetPoint`](../papers/signal-2026-12-25/Inside-R132/Mixture/Mixture.lean#L178) | — | — |
| [`Mixture.offsetSeparation`](../papers/signal-2026-12-25/Inside-R132/Mixture/Mixture.lean#L184) | — | — |
| [`Mixture.offsetMimic`](../papers/signal-2026-12-25/Inside-R132/Mixture/Mixture.lean#L191) | — | — |

## Inside-R132.Radiation.Radiation

[Open `papers/signal-2026-12-25/Inside-R132/Radiation/Radiation.lean`](../papers/signal-2026-12-25/Inside-R132/Radiation/Radiation.lean) · 115 lines · [R132 guide](../docs/signal/R132.md) · [Study](../papers/signal-2026-12-25/Inside-R132/Radiation/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R132/Radiation/Radiation-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Radiation.lapseCancel`](../papers/signal-2026-12-25/Inside-R132/Radiation/Radiation.lean#L14) | — | — |
| [`Radiation.conservedTrace`](../papers/signal-2026-12-25/Inside-R132/Radiation/Radiation.lean#L18) | — | — |
| [`Radiation.unitBias`](../papers/signal-2026-12-25/Inside-R132/Radiation/Radiation.lean#L23) | — | — |
| [`Radiation.clockSum`](../papers/signal-2026-12-25/Inside-R132/Radiation/Radiation.lean#L31) | — | — |
| [`Radiation.localRate`](../papers/signal-2026-12-25/Inside-R132/Radiation/Radiation.lean#L36) | — | — |
| [`Radiation.routeRate`](../papers/signal-2026-12-25/Inside-R132/Radiation/Radiation.lean#L46) | — | — |
| [`Radiation.intervalRate`](../papers/signal-2026-12-25/Inside-R132/Radiation/Radiation.lean#L58) | — | — |
| [`Radiation.missingClock`](../papers/signal-2026-12-25/Inside-R132/Radiation/Radiation.lean#L65) | — | — |
| [`Radiation.hiddenBounds`](../papers/signal-2026-12-25/Inside-R132/Radiation/Radiation.lean#L71) | — | — |
| [`Radiation.twoIntervals`](../papers/signal-2026-12-25/Inside-R132/Radiation/Radiation.lean#L79) | — | — |
| [`Radiation.logObstruction`](../papers/signal-2026-12-25/Inside-R132/Radiation/Radiation.lean#L86) | — | — |
| [`Radiation.fourSettings`](../papers/signal-2026-12-25/Inside-R132/Radiation/Radiation.lean#L93) | — | — |

## Inside-R132.Record.Record

[Open `papers/signal-2026-12-25/Inside-R132/Record/Record.lean`](../papers/signal-2026-12-25/Inside-R132/Record/Record.lean) · 187 lines · [R132 guide](../docs/signal/R132.md) · [Study](../papers/signal-2026-12-25/Inside-R132/Record/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R132/Record/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record.twoCopies`](../papers/signal-2026-12-25/Inside-R132/Record/Record.lean#L11) | — | — |
| [`Record.upper`](../papers/signal-2026-12-25/Inside-R132/Record/Record.lean#L19) | — | — |
| [`Record.flip`](../papers/signal-2026-12-25/Inside-R132/Record/Record.lean#L31) | — | — |
| [`Record.mirror`](../papers/signal-2026-12-25/Inside-R132/Record/Record.lean#L36) | — | — |
| [`Record.mirrorAll`](../papers/signal-2026-12-25/Inside-R132/Record/Record.lean#L45) | — | — |
| [`Record.envelope`](../papers/signal-2026-12-25/Inside-R132/Record/Record.lean#L53) | — | — |
| [`Record.nonnegativeAtZero`](../papers/signal-2026-12-25/Inside-R132/Record/Record.lean#L71) | — | — |
| [`Record.nonnegative`](../papers/signal-2026-12-25/Inside-R132/Record/Record.lean#L82) | — | — |
| [`Record.increasing`](../papers/signal-2026-12-25/Inside-R132/Record/Record.lean#L93) | — | — |
| [`Record.constant`](../papers/signal-2026-12-25/Inside-R132/Record/Record.lean#L100) | — | — |
| [`Record.identical`](../papers/signal-2026-12-25/Inside-R132/Record/Record.lean#L112) | — | — |
| [`Record.affine`](../papers/signal-2026-12-25/Inside-R132/Record/Record.lean#L116) | — | — |
| [`Record.quadratic`](../papers/signal-2026-12-25/Inside-R132/Record/Record.lean#L137) | — | — |
| [`Record.finiteSpan`](../papers/signal-2026-12-25/Inside-R132/Record/Record.lean#L150) | — | — |

## Inside-R133.Blind.Blind

[Open `papers/signal-2026-12-25/Inside-R133/Blind/Blind.lean`](../papers/signal-2026-12-25/Inside-R133/Blind/Blind.lean) · 187 lines · [R133 guide](../docs/signal/R133.md) · [Study](../papers/signal-2026-12-25/Inside-R133/Blind/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R133/Blind/Blind-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Blind.chargeSplit`](../papers/signal-2026-12-25/Inside-R133/Blind/Blind.lean#L11) | — | — |
| [`Blind.eightPairs`](../papers/signal-2026-12-25/Inside-R133/Blind/Blind.lean#L13) | — | — |
| [`Blind.fourAgainstFour`](../papers/signal-2026-12-25/Inside-R133/Blind/Blind.lean#L18) | — | — |
| [`Blind.smallDigit`](../papers/signal-2026-12-25/Inside-R133/Blind/Blind.lean#L23) | — | — |
| [`Blind.radix`](../papers/signal-2026-12-25/Inside-R133/Blind/Blind.lean#L26) | — | — |
| [`Blind.smallMass`](../papers/signal-2026-12-25/Inside-R133/Blind/Blind.lean#L39) | — | — |
| [`Blind.perturbed`](../papers/signal-2026-12-25/Inside-R133/Blind/Blind.lean#L44) | — | — |
| [`Blind.affineDiff`](../papers/signal-2026-12-25/Inside-R133/Blind/Blind.lean#L48) | — | — |
| [`Blind.stepBound`](../papers/signal-2026-12-25/Inside-R133/Blind/Blind.lean#L53) | — | — |
| [`Blind.chainBound`](../papers/signal-2026-12-25/Inside-R133/Blind/Blind.lean#L59) | — | — |
| [`Blind.globalBound`](../papers/signal-2026-12-25/Inside-R133/Blind/Blind.lean#L70) | — | — |
| [`Blind.residualStep`](../papers/signal-2026-12-25/Inside-R133/Blind/Blind.lean#L79) | — | — |
| [`Blind.differenceError`](../papers/signal-2026-12-25/Inside-R133/Blind/Blind.lean#L85) | — | — |
| [`Blind.irrationalSplit`](../papers/signal-2026-12-25/Inside-R133/Blind/Blind.lean#L92) | — | — |
| [`Blind.widthRecovery`](../papers/signal-2026-12-25/Inside-R133/Blind/Blind.lean#L109) | — | — |
| [`Blind.zeroEquivalence`](../papers/signal-2026-12-25/Inside-R133/Blind/Blind.lean#L112) | — | — |
| [`Blind.midpointRoute`](../papers/signal-2026-12-25/Inside-R133/Blind/Blind.lean#L116) | — | — |
| [`Blind.midpointError`](../papers/signal-2026-12-25/Inside-R133/Blind/Blind.lean#L121) | — | — |
| [`Blind.oneAuxiliary`](../papers/signal-2026-12-25/Inside-R133/Blind/Blind.lean#L128) | — | — |
| [`Blind.rowLimit`](../papers/signal-2026-12-25/Inside-R133/Blind/Blind.lean#L133) | — | — |
| [`Blind.residueOne`](../papers/signal-2026-12-25/Inside-R133/Blind/Blind.lean#L136) | — | — |
| [`Blind.residueTwo`](../papers/signal-2026-12-25/Inside-R133/Blind/Blind.lean#L142) | — | — |
| [`Blind.residueFlip`](../papers/signal-2026-12-25/Inside-R133/Blind/Blind.lean#L148) | — | — |
| [`Blind.boundedUniqueness`](../papers/signal-2026-12-25/Inside-R133/Blind/Blind.lean#L151) | — | — |

## Inside-R133.Bridge.Bridge

[Open `papers/signal-2026-12-25/Inside-R133/Bridge/Bridge.lean`](../papers/signal-2026-12-25/Inside-R133/Bridge/Bridge.lean) · 98 lines · [R133 guide](../docs/signal/R133.md) · [Study](../papers/signal-2026-12-25/Inside-R133/Bridge/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R133/Bridge/Bridge-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Bridge.axes`](../papers/signal-2026-12-25/Inside-R133/Bridge/Bridge.lean#L11) | — | — |
| [`Bridge.inverse`](../papers/signal-2026-12-25/Inside-R133/Bridge/Bridge.lean#L15) | — | — |
| [`Bridge.energy`](../papers/signal-2026-12-25/Inside-R133/Bridge/Bridge.lean#L28) | — | — |
| [`Bridge.ratioUnique`](../papers/signal-2026-12-25/Inside-R133/Bridge/Bridge.lean#L34) | — | — |
| [`Bridge.intervalStability`](../papers/signal-2026-12-25/Inside-R133/Bridge/Bridge.lean#L51) | — | — |
| [`Bridge.constantClock`](../papers/signal-2026-12-25/Inside-R133/Bridge/Bridge.lean#L61) | — | — |
| [`Bridge.fixedScale`](../papers/signal-2026-12-25/Inside-R133/Bridge/Bridge.lean#L66) | — | — |
| [`Bridge.fake`](../papers/signal-2026-12-25/Inside-R133/Bridge/Bridge.lean#L72) | — | — |
| [`Bridge.triStep`](../papers/signal-2026-12-25/Inside-R133/Bridge/Bridge.lean#L75) | — | — |
| [`Bridge.third`](../papers/signal-2026-12-25/Inside-R133/Bridge/Bridge.lean#L79) | — | — |
| [`Bridge.hiddenBend`](../papers/signal-2026-12-25/Inside-R133/Bridge/Bridge.lean#L81) | — | — |

## Inside-R133.Clock.Clock

[Open `papers/signal-2026-12-25/Inside-R133/Clock/Clock.lean`](../papers/signal-2026-12-25/Inside-R133/Clock/Clock.lean) · 144 lines · [R133 guide](../docs/signal/R133.md) · [Study](../papers/signal-2026-12-25/Inside-R133/Clock/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R133/Clock/Clock-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Clock.pivot`](../papers/signal-2026-12-25/Inside-R133/Clock/Clock.lean#L12) | — | — |
| [`Clock.blind`](../papers/signal-2026-12-25/Inside-R133/Clock/Clock.lean#L14) | — | — |
| [`Clock.drift`](../papers/signal-2026-12-25/Inside-R133/Clock/Clock.lean#L16) | — | — |
| [`Clock.difference`](../papers/signal-2026-12-25/Inside-R133/Clock/Clock.lean#L23) | — | — |
| [`Clock.gainDerivative`](../papers/signal-2026-12-25/Inside-R133/Clock/Clock.lean#L29) | — | — |
| [`Clock.ratio`](../papers/signal-2026-12-25/Inside-R133/Clock/Clock.lean#L36) | — | — |
| [`Clock.squaredGain`](../papers/signal-2026-12-25/Inside-R133/Clock/Clock.lean#L41) | — | — |
| [`Clock.exactCubic`](../papers/signal-2026-12-25/Inside-R133/Clock/Clock.lean#L50) | — | — |
| [`Clock.thirdError`](../papers/signal-2026-12-25/Inside-R133/Clock/Clock.lean#L57) | — | — |
| [`Clock.affine`](../papers/signal-2026-12-25/Inside-R133/Clock/Clock.lean#L65) | — | — |
| [`Clock.excessError`](../papers/signal-2026-12-25/Inside-R133/Clock/Clock.lean#L71) | — | — |
| [`Clock.chargeDifference`](../papers/signal-2026-12-25/Inside-R133/Clock/Clock.lean#L78) | — | — |
| [`Clock.resolved`](../papers/signal-2026-12-25/Inside-R133/Clock/Clock.lean#L83) | — | — |
| [`Clock.rejectMass`](../papers/signal-2026-12-25/Inside-R133/Clock/Clock.lean#L88) | — | — |
| [`Clock.tailMean`](../papers/signal-2026-12-25/Inside-R133/Clock/Clock.lean#L91) | — | — |
| [`Clock.finiteBudget`](../papers/signal-2026-12-25/Inside-R133/Clock/Clock.lean#L95) | — | — |
| [`Clock.powerRatio`](../papers/signal-2026-12-25/Inside-R133/Clock/Clock.lean#L98) | — | — |
| [`Clock.halfOnly`](../papers/signal-2026-12-25/Inside-R133/Clock/Clock.lean#L103) | — | — |
| [`Clock.disjoint`](../papers/signal-2026-12-25/Inside-R133/Clock/Clock.lean#L114) | — | — |
| [`Clock.sharpSix`](../papers/signal-2026-12-25/Inside-R133/Clock/Clock.lean#L119) | — | — |

## Inside-R133.Composition.Composition

[Open `papers/signal-2026-12-25/Inside-R133/Composition/Composition.lean`](../papers/signal-2026-12-25/Inside-R133/Composition/Composition.lean) · 169 lines · [R133 guide](../docs/signal/R133.md) · [Study](../papers/signal-2026-12-25/Inside-R133/Composition/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R133/Composition/Composition-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Composition.centered`](../papers/signal-2026-12-25/Inside-R133/Composition/Composition.lean#L20) | — | — |
| [`Composition.cost`](../papers/signal-2026-12-25/Inside-R133/Composition/Composition.lean#L24) | — | — |
| [`Composition.sharpOrder`](../papers/signal-2026-12-25/Inside-R133/Composition/Composition.lean#L33) | — | — |
| [`Composition.positiveRay`](../papers/signal-2026-12-25/Inside-R133/Composition/Composition.lean#L54) | — | — |
| [`Composition.singleLaunch`](../papers/signal-2026-12-25/Inside-R133/Composition/Composition.lean#L70) | — | — |
| [`Composition.sameCharge`](../papers/signal-2026-12-25/Inside-R133/Composition/Composition.lean#L86) | — | — |
| [`Composition.noExcess`](../papers/signal-2026-12-25/Inside-R133/Composition/Composition.lean#L94) | — | — |
| [`Composition.finiteTolerance`](../papers/signal-2026-12-25/Inside-R133/Composition/Composition.lean#L103) | — | — |
| [`Composition.binaryCost`](../papers/signal-2026-12-25/Inside-R133/Composition/Composition.lean#L112) | — | — |
| [`Composition.binaryExcess`](../papers/signal-2026-12-25/Inside-R133/Composition/Composition.lean#L117) | — | — |
| [`Composition.gapFactor`](../papers/signal-2026-12-25/Inside-R133/Composition/Composition.lean#L124) | — | — |
| [`Composition.gapCertificate`](../papers/signal-2026-12-25/Inside-R133/Composition/Composition.lean#L129) | — | — |
| [`Composition.ringDiscount`](../papers/signal-2026-12-25/Inside-R133/Composition/Composition.lean#L136) | — | — |
| [`Composition.violationDespiteError`](../papers/signal-2026-12-25/Inside-R133/Composition/Composition.lean#L140) | — | — |
| [`Composition.adjacentPhaseBounds`](../papers/signal-2026-12-25/Inside-R133/Composition/Composition.lean#L144) | — | — |

## Inside-R133.Echo.Echo

[Open `papers/signal-2026-12-25/Inside-R133/Echo/Echo.lean`](../papers/signal-2026-12-25/Inside-R133/Echo/Echo.lean) · 70 lines · [R133 guide](../docs/signal/R133.md) · [Study](../papers/signal-2026-12-25/Inside-R133/Echo/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R133/Echo/Echo-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Echo.remainder`](../papers/signal-2026-12-25/Inside-R133/Echo/Echo.lean#L14) | — | — |
| [`Echo.relative`](../papers/signal-2026-12-25/Inside-R133/Echo/Echo.lean#L22) | — | — |
| [`Echo.uniformBound`](../papers/signal-2026-12-25/Inside-R133/Echo/Echo.lean#L32) | — | — |
| [`Echo.shiftError`](../papers/signal-2026-12-25/Inside-R133/Echo/Echo.lean#L37) | — | — |
| [`Echo.quadraticDifference133`](../papers/signal-2026-12-25/Inside-R133/Echo/Echo.lean#L51) | — | — |
| [`Echo.cubic`](../papers/signal-2026-12-25/Inside-R133/Echo/Echo.lean#L53) | — | — |
| [`Echo.threeKicks`](../papers/signal-2026-12-25/Inside-R133/Echo/Echo.lean#L55) | — | — |

## Inside-R133.Floor.Floor

[Open `papers/signal-2026-12-25/Inside-R133/Floor/Floor.lean`](../papers/signal-2026-12-25/Inside-R133/Floor/Floor.lean) · 186 lines · [R133 guide](../docs/signal/R133.md) · [Study](../papers/signal-2026-12-25/Inside-R133/Floor/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R133/Floor/Floor-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Floor.visitPos`](../papers/signal-2026-12-25/Inside-R133/Floor/Floor.lean#L26) | — | — |
| [`Floor.capSum`](../papers/signal-2026-12-25/Inside-R133/Floor/Floor.lean#L34) | — | — |
| [`Floor.dropBound`](../papers/signal-2026-12-25/Inside-R133/Floor/Floor.lean#L41) | — | — |
| [`Floor.capStep`](../papers/signal-2026-12-25/Inside-R133/Floor/Floor.lean#L54) | — | — |
| [`Floor.budget`](../papers/signal-2026-12-25/Inside-R133/Floor/Floor.lean#L76) | — | — |
| [`Floor.noDrop`](../papers/signal-2026-12-25/Inside-R133/Floor/Floor.lean#L106) | — | — |
| [`Floor.flat`](../papers/signal-2026-12-25/Inside-R133/Floor/Floor.lean#L117) | — | — |
| [`Floor.fixedSlope`](../papers/signal-2026-12-25/Inside-R133/Floor/Floor.lean#L130) | — | — |
| [`Floor.quadratic`](../papers/signal-2026-12-25/Inside-R133/Floor/Floor.lean#L144) | — | — |
| [`Floor.returnBarrier`](../papers/signal-2026-12-25/Inside-R133/Floor/Floor.lean#L163) | — | — |
| [`Floor.powerExcess`](../papers/signal-2026-12-25/Inside-R133/Floor/Floor.lean#L168) | — | — |

## Inside-R133.Swap.Swap

[Open `papers/signal-2026-12-25/Inside-R133/Swap/Swap.lean`](../papers/signal-2026-12-25/Inside-R133/Swap/Swap.lean) · 94 lines · [R133 guide](../docs/signal/R133.md) · [Study](../papers/signal-2026-12-25/Inside-R133/Swap/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R133/Swap/Swap-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Swap.localTotal`](../papers/signal-2026-12-25/Inside-R133/Swap/Swap.lean#L8) | — | — |
| [`Swap.balance`](../papers/signal-2026-12-25/Inside-R133/Swap/Swap.lean#L11) | — | — |
| [`Swap.ordering`](../papers/signal-2026-12-25/Inside-R133/Swap/Swap.lean#L14) | — | — |
| [`Swap.signFromCounts`](../papers/signal-2026-12-25/Inside-R133/Swap/Swap.lean#L18) | — | — |
| [`Swap.centralChange`](../papers/signal-2026-12-25/Inside-R133/Swap/Swap.lean#L21) | — | — |
| [`Swap.discrimination`](../papers/signal-2026-12-25/Inside-R133/Swap/Swap.lean#L24) | — | — |
| [`Swap.phaseEdge`](../papers/signal-2026-12-25/Inside-R133/Swap/Swap.lean#L27) | — | — |
| [`Swap.phaseSixth`](../papers/signal-2026-12-25/Inside-R133/Swap/Swap.lean#L32) | — | — |
| [`Swap.contrast`](../papers/signal-2026-12-25/Inside-R133/Swap/Swap.lean#L35) | — | — |
| [`Swap.cancellation`](../papers/signal-2026-12-25/Inside-R133/Swap/Swap.lean#L39) | — | — |
| [`Swap.chargeFlip`](../papers/signal-2026-12-25/Inside-R133/Swap/Swap.lean#L43) | — | — |
| [`Swap.squareParity`](../papers/signal-2026-12-25/Inside-R133/Swap/Swap.lean#L46) | — | — |
| [`Swap.leastWidth`](../papers/signal-2026-12-25/Inside-R133/Swap/Swap.lean#L59) | — | — |
| [`Swap.saving`](../papers/signal-2026-12-25/Inside-R133/Swap/Swap.lean#L63) | — | — |
| [`Swap.limitMean`](../papers/signal-2026-12-25/Inside-R133/Swap/Swap.lean#L66) | — | — |
| [`Swap.fourthContrast`](../papers/signal-2026-12-25/Inside-R133/Swap/Swap.lean#L69) | — | — |
| [`Swap.blindSignal`](../papers/signal-2026-12-25/Inside-R133/Swap/Swap.lean#L72) | — | — |

## Inside-R133.Writer.Writer

[Open `papers/signal-2026-12-25/Inside-R133/Writer/Writer.lean`](../papers/signal-2026-12-25/Inside-R133/Writer/Writer.lean) · 125 lines · [R133 guide](../docs/signal/R133.md) · [Study](../papers/signal-2026-12-25/Inside-R133/Writer/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R133/Writer/Writer-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Writer.clockForm`](../papers/signal-2026-12-25/Inside-R133/Writer/Writer.lean#L11) | — | — |
| [`Writer.conversion`](../papers/signal-2026-12-25/Inside-R133/Writer/Writer.lean#L16) | — | — |
| [`Writer.supply`](../papers/signal-2026-12-25/Inside-R133/Writer/Writer.lean#L23) | — | — |
| [`Writer.pulseRate`](../papers/signal-2026-12-25/Inside-R133/Writer/Writer.lean#L26) | — | — |
| [`Writer.scaledClock`](../papers/signal-2026-12-25/Inside-R133/Writer/Writer.lean#L34) | — | — |
| [`Writer.flat`](../papers/signal-2026-12-25/Inside-R133/Writer/Writer.lean#L40) | — | — |
| [`Writer.pulseEndpoint`](../papers/signal-2026-12-25/Inside-R133/Writer/Writer.lean#L48) | — | — |
| [`Writer.originRatio`](../papers/signal-2026-12-25/Inside-R133/Writer/Writer.lean#L61) | — | — |
| [`Writer.coordinateDeriv`](../papers/signal-2026-12-25/Inside-R133/Writer/Writer.lean#L66) | — | — |
| [`Writer.shiftTest`](../papers/signal-2026-12-25/Inside-R133/Writer/Writer.lean#L73) | — | — |
| [`Writer.rectangle`](../papers/signal-2026-12-25/Inside-R133/Writer/Writer.lean#L94) | — | — |
| [`Writer.sampled`](../papers/signal-2026-12-25/Inside-R133/Writer/Writer.lean#L103) | — | — |
| [`Writer.values`](../papers/signal-2026-12-25/Inside-R133/Writer/Writer.lean#L106) | — | — |

## Inside-R134.Mirror.Mirror

[Open `papers/signal-2026-12-25/Inside-R134/Mirror/Mirror.lean`](../papers/signal-2026-12-25/Inside-R134/Mirror/Mirror.lean) · 284 lines · [R134 guide](../docs/signal/R134.md) · [Study](../papers/signal-2026-12-25/Inside-R134/Mirror/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R134/Mirror/Mirror-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Mirror.center`](../papers/signal-2026-12-25/Inside-R134/Mirror/Mirror.lean#L21) | — | — |
| [`Mirror.stencil`](../papers/signal-2026-12-25/Inside-R134/Mirror/Mirror.lean#L24) | — | — |
| [`Mirror.law`](../papers/signal-2026-12-25/Inside-R134/Mirror/Mirror.lean#L30) | — | — |
| [`Mirror.cubic`](../papers/signal-2026-12-25/Inside-R134/Mirror/Mirror.lean#L34) | — | — |
| [`Mirror.anchors`](../papers/signal-2026-12-25/Inside-R134/Mirror/Mirror.lean#L38) | — | — |
| [`Mirror.revgap`](../papers/signal-2026-12-25/Inside-R134/Mirror/Mirror.lean#L43) | — | — |
| [`Mirror.residual`](../papers/signal-2026-12-25/Inside-R134/Mirror/Mirror.lean#L49) | — | — |
| [`Mirror.edgeEstimate`](../papers/signal-2026-12-25/Inside-R134/Mirror/Mirror.lean#L67) | — | — |
| [`Mirror.inner`](../papers/signal-2026-12-25/Inside-R134/Mirror/Mirror.lean#L81) | — | — |
| [`Mirror.halve`](../papers/signal-2026-12-25/Inside-R134/Mirror/Mirror.lean#L95) | — | — |
| [`Mirror.replace`](../papers/signal-2026-12-25/Inside-R134/Mirror/Mirror.lean#L113) | — | — |
| [`Mirror.finiteBound`](../papers/signal-2026-12-25/Inside-R134/Mirror/Mirror.lean#L119) | — | — |
| [`Mirror.stability`](../papers/signal-2026-12-25/Inside-R134/Mirror/Mirror.lean#L138) | — | — |
| [`Mirror.exactTable`](../papers/signal-2026-12-25/Inside-R134/Mirror/Mirror.lean#L170) | — | — |
| [`Mirror.whole`](../papers/signal-2026-12-25/Inside-R134/Mirror/Mirror.lean#L177) | — | — |
| [`Mirror.positiveShell`](../papers/signal-2026-12-25/Inside-R134/Mirror/Mirror.lean#L193) | — | — |
| [`Mirror.clockRatio`](../papers/signal-2026-12-25/Inside-R134/Mirror/Mirror.lean#L197) | — | — |
| [`Mirror.fixedRatio`](../papers/signal-2026-12-25/Inside-R134/Mirror/Mirror.lean#L219) | — | — |
| [`Mirror.energyShell`](../papers/signal-2026-12-25/Inside-R134/Mirror/Mirror.lean#L239) | — | — |

## Inside-R134.Recoil.Recoil

[Open `papers/signal-2026-12-25/Inside-R134/Recoil/Recoil.lean`](../papers/signal-2026-12-25/Inside-R134/Recoil/Recoil.lean) · 165 lines · [R134 guide](../docs/signal/R134.md) · [Study](../papers/signal-2026-12-25/Inside-R134/Recoil/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R134/Recoil/Recoil-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Recoil.shrink`](../papers/signal-2026-12-25/Inside-R134/Recoil/Recoil.lean#L14) | — | — |
| [`Recoil.dyad`](../papers/signal-2026-12-25/Inside-R134/Recoil/Recoil.lean#L18) | — | — |
| [`Recoil.ray`](../papers/signal-2026-12-25/Inside-R134/Recoil/Recoil.lean#L34) | — | — |
| [`Recoil.finiteError`](../papers/signal-2026-12-25/Inside-R134/Recoil/Recoil.lean#L61) | — | — |
| [`Recoil.line`](../papers/signal-2026-12-25/Inside-R134/Recoil/Recoil.lean#L77) | — | — |
| [`Recoil.stocks`](../papers/signal-2026-12-25/Inside-R134/Recoil/Recoil.lean#L102) | — | — |
| [`Recoil.recoilShell`](../papers/signal-2026-12-25/Inside-R134/Recoil/Recoil.lean#L122) | One interval of positive momenta, with tests in both directions. | — |

## Inside-R135.Beams.Beams

[Open `papers/signal-2026-12-25/Inside-R135/Beams/Beams.lean`](../papers/signal-2026-12-25/Inside-R135/Beams/Beams.lean) · 193 lines · [R135 guide](../docs/signal/R135.md) · [Study](../papers/signal-2026-12-25/Inside-R135/Beams/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R135/Beams/Beams-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Beams.input`](../papers/signal-2026-12-25/Inside-R135/Beams/Beams.lean#L34) | — | — |
| [`Beams.inverse`](../papers/signal-2026-12-25/Inside-R135/Beams/Beams.lean#L36) | — | — |
| [`Beams.interval`](../papers/signal-2026-12-25/Inside-R135/Beams/Beams.lean#L40) | — | — |
| [`Beams.audit`](../papers/signal-2026-12-25/Inside-R135/Beams/Beams.lean#L44) | — | — |
| [`Beams.contrast`](../papers/signal-2026-12-25/Inside-R135/Beams/Beams.lean#L49) | — | — |
| [`Beams.shift_iff`](../papers/signal-2026-12-25/Inside-R135/Beams/Beams.lean#L61) | — | — |
| [`Beams.pos`](../papers/signal-2026-12-25/Inside-R135/Beams/Beams.lean#L73) | — | — |
| [`Beams.normalize`](../papers/signal-2026-12-25/Inside-R135/Beams/Beams.lean#L76) | — | — |
| [`Beams.common`](../papers/signal-2026-12-25/Inside-R135/Beams/Beams.lean#L83) | — | — |
| [`Beams.components`](../papers/signal-2026-12-25/Inside-R135/Beams/Beams.lean#L97) | — | — |
| [`Beams.shell`](../papers/signal-2026-12-25/Inside-R135/Beams/Beams.lean#L108) | — | — |
| [`Beams.scaled`](../papers/signal-2026-12-25/Inside-R135/Beams/Beams.lean#L112) | — | — |
| [`Beams.transport`](../papers/signal-2026-12-25/Inside-R135/Beams/Beams.lean#L125) | — | — |
| [`Beams.drift`](../papers/signal-2026-12-25/Inside-R135/Beams/Beams.lean#L135) | — | — |
| [`Beams.allFrames`](../papers/signal-2026-12-25/Inside-R135/Beams/Beams.lean#L149) | — | — |
| [`Beams.station`](../papers/signal-2026-12-25/Inside-R135/Beams/Beams.lean#L170) | — | — |

## Inside-R135.Frame.Frame

[Open `papers/signal-2026-12-25/Inside-R135/Frame/Frame.lean`](../papers/signal-2026-12-25/Inside-R135/Frame/Frame.lean) · 291 lines · [R135 guide](../docs/signal/R135.md) · [Study](../papers/signal-2026-12-25/Inside-R135/Frame/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R135/Frame/Frame-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Frame.energy`](../papers/signal-2026-12-25/Inside-R135/Frame/Frame.lean#L30) | — | — |
| [`Frame.diff`](../papers/signal-2026-12-25/Inside-R135/Frame/Frame.lean#L37) | — | — |
| [`Frame.mirror`](../papers/signal-2026-12-25/Inside-R135/Frame/Frame.lean#L42) | — | — |
| [`Frame.align`](../papers/signal-2026-12-25/Inside-R135/Frame/Frame.lean#L45) | — | — |
| [`Frame.anchor`](../papers/signal-2026-12-25/Inside-R135/Frame/Frame.lean#L51) | — | — |
| [`Frame.projections`](../papers/signal-2026-12-25/Inside-R135/Frame/Frame.lean#L62) | — | — |
| [`Frame.identify`](../papers/signal-2026-12-25/Inside-R135/Frame/Frame.lean#L69) | — | — |
| [`Frame.recover`](../papers/signal-2026-12-25/Inside-R135/Frame/Frame.lean#L81) | — | — |
| [`Frame.kinematics`](../papers/signal-2026-12-25/Inside-R135/Frame/Frame.lean#L89) | — | — |
| [`Frame.measured`](../papers/signal-2026-12-25/Inside-R135/Frame/Frame.lean#L97) | — | — |
| [`Frame.general`](../papers/signal-2026-12-25/Inside-R135/Frame/Frame.lean#L109) | — | — |
| [`Frame.solved`](../papers/signal-2026-12-25/Inside-R135/Frame/Frame.lean#L130) | — | — |
| [`Frame.stability`](../papers/signal-2026-12-25/Inside-R135/Frame/Frame.lean#L144) | — | — |
| [`Frame.three`](../papers/signal-2026-12-25/Inside-R135/Frame/Frame.lean#L153) | — | — |
| [`Frame.opposite`](../papers/signal-2026-12-25/Inside-R135/Frame/Frame.lean#L161) | No moving beam calibration is assumed in the next implications. | — |
| [`Frame.triangle`](../papers/signal-2026-12-25/Inside-R135/Frame/Frame.lean#L168) | — | — |
| [`Frame.calibrated`](../papers/signal-2026-12-25/Inside-R135/Frame/Frame.lean#L183) | With only energy reciprocity the effective momentum unit is free. | — |
| [`Frame.conversion`](../papers/signal-2026-12-25/Inside-R135/Frame/Frame.lean#L205) | Two sums of signed transfers compared in two frames. Includes apparatus, binding, radiation and other supports in the signed totals. | — |
| [`Frame.reaction_bound`](../papers/signal-2026-12-25/Inside-R135/Frame/Frame.lean#L211) | — | — |
| [`Frame.useScale`](../papers/signal-2026-12-25/Inside-R135/Frame/Frame.lean#L227) | — | — |
| [`Frame.joined`](../papers/signal-2026-12-25/Inside-R135/Frame/Frame.lean#L239) | Conditional finite closure on accessible rows. The mass symbols m denote the gravitationally active rest energies. The signed body counts nu include every carrier with a disputed energy offset. | — |

## Inside-R135.Ledger.Ledger

[Open `papers/signal-2026-12-25/Inside-R135/Ledger/Ledger.lean`](../papers/signal-2026-12-25/Inside-R135/Ledger/Ledger.lean) · 100 lines · [R135 guide](../docs/signal/R135.md) · [Study](../papers/signal-2026-12-25/Inside-R135/Ledger/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R135/Ledger/Ledger-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Ledger.exchange`](../papers/signal-2026-12-25/Inside-R135/Ledger/Ledger.lean#L18) | — | — |
| [`Ledger.extend`](../papers/signal-2026-12-25/Inside-R135/Ledger/Ledger.lean#L36) | — | — |
| [`Ledger.predicted`](../papers/signal-2026-12-25/Inside-R135/Ledger/Ledger.lean#L47) | — | — |
| [`Ledger.forced`](../papers/signal-2026-12-25/Inside-R135/Ledger/Ledger.lean#L58) | — | — |
| [`Ledger.unique`](../papers/signal-2026-12-25/Inside-R135/Ledger/Ledger.lean#L76) | — | — |
| [`Ledger.witness`](../papers/signal-2026-12-25/Inside-R135/Ledger/Ledger.lean#L82) | — | — |

## Inside-R136.Packets.Packets

[Open `papers/signal-2026-12-25/Inside-R136/Packets/Packets.lean`](../papers/signal-2026-12-25/Inside-R136/Packets/Packets.lean) · 87 lines · [R136 guide](../docs/signal/R136.md) · [Study](../papers/signal-2026-12-25/Inside-R136/Packets/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R136/Packets/Packets-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Packets.pile`](../papers/signal-2026-12-25/Inside-R136/Packets/Packets.lean#L12) | — | — |
| [`Packets.edge`](../papers/signal-2026-12-25/Inside-R136/Packets/Packets.lean#L30) | — | — |
| [`Packets.tree`](../papers/signal-2026-12-25/Inside-R136/Packets/Packets.lean#L36) | — | — |
| [`Packets.affine`](../papers/signal-2026-12-25/Inside-R136/Packets/Packets.lean#L43) | — | — |
| [`Packets.leakage`](../papers/signal-2026-12-25/Inside-R136/Packets/Packets.lean#L53) | — | — |
| [`Packets.repeated`](../papers/signal-2026-12-25/Inside-R136/Packets/Packets.lean#L64) | — | — |

## Inside-R136.Rest.Rest

[Open `papers/signal-2026-12-25/Inside-R136/Rest/Rest.lean`](../papers/signal-2026-12-25/Inside-R136/Rest/Rest.lean) · 205 lines · [R136 guide](../docs/signal/R136.md) · [Study](../papers/signal-2026-12-25/Inside-R136/Rest/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R136/Rest/Rest-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Rest.first`](../papers/signal-2026-12-25/Inside-R136/Rest/Rest.lean#L27) | — | — |
| [`Rest.fourth`](../papers/signal-2026-12-25/Inside-R136/Rest/Rest.lean#L31) | — | — |
| [`Rest.sandwiched`](../papers/signal-2026-12-25/Inside-R136/Rest/Rest.lean#L35) | — | — |
| [`Rest.link`](../papers/signal-2026-12-25/Inside-R136/Rest/Rest.lean#L45) | — | — |
| [`Rest.select`](../papers/signal-2026-12-25/Inside-R136/Rest/Rest.lean#L49) | — | — |
| [`Rest.mirrored`](../papers/signal-2026-12-25/Inside-R136/Rest/Rest.lean#L64) | — | — |
| [`Rest.recover`](../papers/signal-2026-12-25/Inside-R136/Rest/Rest.lean#L75) | — | — |
| [`Rest.shell`](../papers/signal-2026-12-25/Inside-R136/Rest/Rest.lean#L88) | — | — |
| [`Rest.difference`](../papers/signal-2026-12-25/Inside-R136/Rest/Rest.lean#L105) | — | — |
| [`Rest.coefficient`](../papers/signal-2026-12-25/Inside-R136/Rest/Rest.lean#L113) | — | — |
| [`Rest.equalScale`](../papers/signal-2026-12-25/Inside-R136/Rest/Rest.lean#L123) | — | — |
| [`Rest.reciprocal`](../papers/signal-2026-12-25/Inside-R136/Rest/Rest.lean#L138) | — | — |
| [`Rest.twoSettings`](../papers/signal-2026-12-25/Inside-R136/Rest/Rest.lean#L147) | — | — |
| [`Rest.bracket`](../papers/signal-2026-12-25/Inside-R136/Rest/Rest.lean#L166) | — | — |
| [`Rest.sensitivity`](../papers/signal-2026-12-25/Inside-R136/Rest/Rest.lean#L177) | — | — |

## Inside-R136.Shared.Shared

[Open `papers/signal-2026-12-25/Inside-R136/Shared/Shared.lean`](../papers/signal-2026-12-25/Inside-R136/Shared/Shared.lean) · 154 lines · [R136 guide](../docs/signal/R136.md) · [Study](../papers/signal-2026-12-25/Inside-R136/Shared/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R136/Shared/Shared-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Shared.squeeze`](../papers/signal-2026-12-25/Inside-R136/Shared/Shared.lean#L27) | — | — |
| [`Shared.step`](../papers/signal-2026-12-25/Inside-R136/Shared/Shared.lean#L36) | — | — |
| [`Shared.double`](../papers/signal-2026-12-25/Inside-R136/Shared/Shared.lean#L42) | — | — |
| [`Shared.equalDiagonal`](../papers/signal-2026-12-25/Inside-R136/Shared/Shared.lean#L49) | — | — |
| [`Shared.unit`](../papers/signal-2026-12-25/Inside-R136/Shared/Shared.lean#L69) | — | — |
| [`Shared.conic`](../papers/signal-2026-12-25/Inside-R136/Shared/Shared.lean#L82) | — | — |
| [`Shared.channel`](../papers/signal-2026-12-25/Inside-R136/Shared/Shared.lean#L103) | — | — |
| [`Shared.slope`](../papers/signal-2026-12-25/Inside-R136/Shared/Shared.lean#L109) | — | — |
| [`Shared.oneSignal`](../papers/signal-2026-12-25/Inside-R136/Shared/Shared.lean#L119) | — | — |

## Inside-R137.Extension.Grid

[Open `papers/signal-2026-12-25/Inside-R137/Extension/Grid.lean`](../papers/signal-2026-12-25/Inside-R137/Extension/Grid.lean) · 74 lines · [R137 guide](../docs/signal/R137.md) · [Study](../papers/signal-2026-12-25/Inside-R137/Extension/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R137/Extension/Grid-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Grid.last`](../papers/signal-2026-12-25/Inside-R137/Extension/Grid.lean#L17) | — | — |
| [`Grid.factor`](../papers/signal-2026-12-25/Inside-R137/Extension/Grid.lean#L26) | — | — |
| [`Grid.cost`](../papers/signal-2026-12-25/Inside-R137/Extension/Grid.lean#L32) | — | — |
| [`Grid.binaryTernary`](../papers/signal-2026-12-25/Inside-R137/Extension/Grid.lean#L42) | — | — |
| [`Grid.sharp`](../papers/signal-2026-12-25/Inside-R137/Extension/Grid.lean#L45) | — | — |
| [`Grid.resolution`](../papers/signal-2026-12-25/Inside-R137/Extension/Grid.lean#L48) | — | — |
| [`Grid.oneUnit`](../papers/signal-2026-12-25/Inside-R137/Extension/Grid.lean#L62) | — | — |

## Inside-R137.Flight.Flight

[Open `papers/signal-2026-12-25/Inside-R137/Flight/Flight.lean`](../papers/signal-2026-12-25/Inside-R137/Flight/Flight.lean) · 78 lines · [R137 guide](../docs/signal/R137.md) · [Study](../papers/signal-2026-12-25/Inside-R137/Flight/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R137/Flight/Flight-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Flight.moment`](../papers/signal-2026-12-25/Inside-R137/Flight/Flight.lean#L17) | — | — |
| [`Flight.microscopic`](../papers/signal-2026-12-25/Inside-R137/Flight/Flight.lean#L34) | — | — |
| [`Flight.motion`](../papers/signal-2026-12-25/Inside-R137/Flight/Flight.lean#L49) | — | — |
| [`Flight.clock`](../papers/signal-2026-12-25/Inside-R137/Flight/Flight.lean#L61) | — | — |

## Inside-R137.Law.Law

[Open `papers/signal-2026-12-25/Inside-R137/Law/Law.lean`](../papers/signal-2026-12-25/Inside-R137/Law/Law.lean) · 214 lines · [R137 guide](../docs/signal/R137.md) · [Study](../papers/signal-2026-12-25/Inside-R137/Law/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R137/Law/Law-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Law.normal`](../papers/signal-2026-12-25/Inside-R137/Law/Law.lean#L22) | — | — |
| [`Law.realize`](../papers/signal-2026-12-25/Inside-R137/Law/Law.lean#L27) | — | — |
| [`Law.parentsImpossible`](../papers/signal-2026-12-25/Inside-R137/Law/Law.lean#L33) | — | — |
| [`Law.sameSideImpossible`](../papers/signal-2026-12-25/Inside-R137/Law/Law.lean#L36) | — | — |
| [`Law.crossed`](../papers/signal-2026-12-25/Inside-R137/Law/Law.lean#L39) | — | — |
| [`Law.stability`](../papers/signal-2026-12-25/Inside-R137/Law/Law.lean#L42) | — | — |
| [`Law.path`](../papers/signal-2026-12-25/Inside-R137/Law/Law.lean#L60) | — | — |
| [`Law.rigid`](../papers/signal-2026-12-25/Inside-R137/Law/Law.lean#L75) | — | — |
| [`Law.twoReaders`](../papers/signal-2026-12-25/Inside-R137/Law/Law.lean#L84) | — | — |
| [`Law.directions`](../papers/signal-2026-12-25/Inside-R137/Law/Law.lean#L105) | — | — |
| [`Law.shell`](../papers/signal-2026-12-25/Inside-R137/Law/Law.lean#L122) | — | — |
| [`Law.evolution`](../papers/signal-2026-12-25/Inside-R137/Law/Law.lean#L129) | — | — |
| [`Law.fromReactions`](../papers/signal-2026-12-25/Inside-R137/Law/Law.lean#L146) | — | — |
| [`Law.lowNormal`](../papers/signal-2026-12-25/Inside-R137/Law/Law.lean#L168) | — | — |
| [`Law.lowToHigh`](../papers/signal-2026-12-25/Inside-R137/Law/Law.lean#L173) | — | — |
| [`Law.highToLow`](../papers/signal-2026-12-25/Inside-R137/Law/Law.lean#L177) | — | — |
| [`Law.fold`](../papers/signal-2026-12-25/Inside-R137/Law/Law.lean#L181) | — | — |
| [`Law.triangle`](../papers/signal-2026-12-25/Inside-R137/Law/Law.lean#L189) | — | — |

## Inside-R138.Motion.Motion

[Open `papers/signal-2026-12-25/Inside-R138/Motion/Motion.lean`](../papers/signal-2026-12-25/Inside-R138/Motion/Motion.lean) · 124 lines · [R138 guide](../docs/signal/R138.md) · [Study](../papers/signal-2026-12-25/Inside-R138/Motion/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R138/Motion/Motion-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Motion.currents`](../papers/signal-2026-12-25/Inside-R138/Motion/Motion.lean#L14) | — | — |
| [`Motion.moment`](../papers/signal-2026-12-25/Inside-R138/Motion/Motion.lean#L21) | — | — |
| [`Motion.wave`](../papers/signal-2026-12-25/Inside-R138/Motion/Motion.lean#L27) | — | — |
| [`Motion.centre`](../papers/signal-2026-12-25/Inside-R138/Motion/Motion.lean#L31) | — | — |
| [`Motion.breath`](../papers/signal-2026-12-25/Inside-R138/Motion/Motion.lean#L38) | — | — |
| [`Motion.probe`](../papers/signal-2026-12-25/Inside-R138/Motion/Motion.lean#L46) | — | — |
| [`Motion.currentsSelect`](../papers/signal-2026-12-25/Inside-R138/Motion/Motion.lean#L57) | — | — |
| [`Motion.oneExtra`](../papers/signal-2026-12-25/Inside-R138/Motion/Motion.lean#L69) | — | — |
| [`Motion.characteristics`](../papers/signal-2026-12-25/Inside-R138/Motion/Motion.lean#L78) | — | — |
| [`Motion.missed`](../papers/signal-2026-12-25/Inside-R138/Motion/Motion.lean#L84) | — | — |
| [`Motion.opposite`](../papers/signal-2026-12-25/Inside-R138/Motion/Motion.lean#L92) | — | — |
| [`Motion.turningPoint`](../papers/signal-2026-12-25/Inside-R138/Motion/Motion.lean#L97) | — | — |
| [`Motion.identify`](../papers/signal-2026-12-25/Inside-R138/Motion/Motion.lean#L102) | — | — |

## Inside-R138.Resonance.Resonance

[Open `papers/signal-2026-12-25/Inside-R138/Resonance/Resonance.lean`](../papers/signal-2026-12-25/Inside-R138/Resonance/Resonance.lean) · 171 lines · [R138 guide](../docs/signal/R138.md) · [Study](../papers/signal-2026-12-25/Inside-R138/Resonance/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R138/Resonance/Resonance-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Resonance.infer`](../papers/signal-2026-12-25/Inside-R138/Resonance/Resonance.lean#L35) | — | — |
| [`Resonance.possible`](../papers/signal-2026-12-25/Inside-R138/Resonance/Resonance.lean#L41) | — | — |
| [`Resonance.forced`](../papers/signal-2026-12-25/Inside-R138/Resonance/Resonance.lean#L64) | — | — |
| [`Resonance.compatible`](../papers/signal-2026-12-25/Inside-R138/Resonance/Resonance.lean#L92) | — | — |
| [`Resonance.roots`](../papers/signal-2026-12-25/Inside-R138/Resonance/Resonance.lean#L96) | — | — |
| [`Resonance.expand`](../papers/signal-2026-12-25/Inside-R138/Resonance/Resonance.lean#L124) | — | — |
| [`Resonance.common`](../papers/signal-2026-12-25/Inside-R138/Resonance/Resonance.lean#L130) | — | — |
| [`Resonance.fromRows`](../papers/signal-2026-12-25/Inside-R138/Resonance/Resonance.lean#L147) | — | — |

## Inside-R139.Gain.Gain

[Open `papers/signal-2026-12-25/Inside-R139/Gain/Gain.lean`](../papers/signal-2026-12-25/Inside-R139/Gain/Gain.lean) · 130 lines · [R139 guide](../docs/signal/R139.md) · [Study](../papers/signal-2026-12-25/Inside-R139/Gain/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R139/Gain/Gain-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Gain.carriers`](../papers/signal-2026-12-25/Inside-R139/Gain/Gain.lean#L13) | — | — |
| [`Gain.secular`](../papers/signal-2026-12-25/Inside-R139/Gain/Gain.lean#L27) | — | — |
| [`Gain.upper`](../papers/signal-2026-12-25/Inside-R139/Gain/Gain.lean#L38) | — | — |
| [`Gain.initial`](../papers/signal-2026-12-25/Inside-R139/Gain/Gain.lean#L44) | — | — |
| [`Gain.pointwise`](../papers/signal-2026-12-25/Inside-R139/Gain/Gain.lean#L54) | — | — |
| [`Gain.integrated`](../papers/signal-2026-12-25/Inside-R139/Gain/Gain.lean#L64) | — | — |
| [`Gain.growth`](../papers/signal-2026-12-25/Inside-R139/Gain/Gain.lean#L69) | — | — |
| [`Gain.simple`](../papers/signal-2026-12-25/Inside-R139/Gain/Gain.lean#L79) | — | — |
| [`Gain.rootBound`](../papers/signal-2026-12-25/Inside-R139/Gain/Gain.lean#L85) | — | — |
| [`Gain.cost`](../papers/signal-2026-12-25/Inside-R139/Gain/Gain.lean#L91) | — | — |
| [`Gain.recordBudget`](../papers/signal-2026-12-25/Inside-R139/Gain/Gain.lean#L105) | — | — |

## Inside-R139.Readout.Cost

[Open `papers/signal-2026-12-25/Inside-R139/Readout/Cost.lean`](../papers/signal-2026-12-25/Inside-R139/Readout/Cost.lean) · 94 lines · [R139 guide](../docs/signal/R139.md) · [Study](../papers/signal-2026-12-25/Inside-R139/Readout/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R139/Readout/Cost-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Cost.occupation`](../papers/signal-2026-12-25/Inside-R139/Readout/Cost.lean#L14) | — | — |
| [`Cost.cutoff`](../papers/signal-2026-12-25/Inside-R139/Readout/Cost.lean#L21) | — | — |
| [`Cost.oneCap`](../papers/signal-2026-12-25/Inside-R139/Readout/Cost.lean#L29) | — | — |
| [`Cost.best`](../papers/signal-2026-12-25/Inside-R139/Readout/Cost.lean#L37) | — | — |
| [`Cost.independent`](../papers/signal-2026-12-25/Inside-R139/Readout/Cost.lean#L52) | — | — |
| [`Cost.probabilities`](../papers/signal-2026-12-25/Inside-R139/Readout/Cost.lean#L60) | — | — |
| [`Cost.visibility`](../papers/signal-2026-12-25/Inside-R139/Readout/Cost.lean#L68) | — | — |
| [`Cost.circle`](../papers/signal-2026-12-25/Inside-R139/Readout/Cost.lean#L73) | — | — |
| [`Cost.repeated`](../papers/signal-2026-12-25/Inside-R139/Readout/Cost.lean#L78) | — | — |

## Inside-R139.Rule.Rule

[Open `papers/signal-2026-12-25/Inside-R139/Rule/Rule.lean`](../papers/signal-2026-12-25/Inside-R139/Rule/Rule.lean) · 62 lines · [R139 guide](../docs/signal/R139.md) · [Study](../papers/signal-2026-12-25/Inside-R139/Rule/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R139/Rule/Rule-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Rule.fromWidth`](../papers/signal-2026-12-25/Inside-R139/Rule/Rule.lean#L13) | — | — |
| [`Rule.same`](../papers/signal-2026-12-25/Inside-R139/Rule/Rule.lean#L21) | — | — |
| [`Rule.solvability`](../papers/signal-2026-12-25/Inside-R139/Rule/Rule.lean#L32) | — | — |
| [`Rule.weak`](../papers/signal-2026-12-25/Inside-R139/Rule/Rule.lean#L35) | — | — |
| [`Rule.scale`](../papers/signal-2026-12-25/Inside-R139/Rule/Rule.lean#L41) | — | — |
| [`Rule.threshold`](../papers/signal-2026-12-25/Inside-R139/Rule/Rule.lean#L46) | — | — |

## Inside-R140.Cost.PairCost

[Open `papers/signal-2026-12-25/Inside-R140/Cost/PairCost.lean`](../papers/signal-2026-12-25/Inside-R140/Cost/PairCost.lean) · 77 lines · [R140 guide](../docs/signal/R140.md) · [Study](../papers/signal-2026-12-25/Inside-R140/Cost/README.md) · [Compiler report](../papers/signal-2026-12-25/Inside-R140/Cost/PairCost-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`PairCost.ledger`](../papers/signal-2026-12-25/Inside-R140/Cost/PairCost.lean#L13) | Any change of the pump count matches the opposite change on either arm. | — |
| [`PairCost.cross`](../papers/signal-2026-12-25/Inside-R140/Cost/PairCost.lean#L19) | Resolving the two paths reads the relative sign whenever their counts differ. | — |
| [`PairCost.uniqueRead`](../papers/signal-2026-12-25/Inside-R140/Cost/PairCost.lean#L23) | — | — |
| [`PairCost.depletion`](../papers/signal-2026-12-25/Inside-R140/Cost/PairCost.lean#L28) | The f factor is the amplitude remaining at pair number k. | — |
| [`PairCost.adjacent`](../papers/signal-2026-12-25/Inside-R140/Cost/PairCost.lean#L34) | — | — |
| [`PairCost.moment`](../papers/signal-2026-12-25/Inside-R140/Cost/PairCost.lean#L42) | — | — |
| [`PairCost.factorial`](../papers/signal-2026-12-25/Inside-R140/Cost/PairCost.lean#L47) | — | — |
| [`PairCost.thermal`](../papers/signal-2026-12-25/Inside-R140/Cost/PairCost.lean#L51) | — | — |
| [`PairCost.tieFactor`](../papers/signal-2026-12-25/Inside-R140/Cost/PairCost.lean#L55) | — | — |
| [`PairCost.cancellation`](../papers/signal-2026-12-25/Inside-R140/Cost/PairCost.lean#L60) | An actual cancellation in two independent thermal modes contributes extra mass. | — |
