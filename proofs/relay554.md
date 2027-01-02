# R554–R570 · How much can one sample remember?

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../papers/relay-2027-01-02/)

R554–R559 ask how readers compare records and what a moving reader can recover. R560–R565 study the cost and lifetime of distinguishable records. R566–R570 ask what an observer can read, prepare and transmit with restricted access. The Lean files prove selected steps. The study guides identify the longer written arguments.

[Reading guide](../papers/relay-2027-01-02/R554-R570.md) · [Reproduction](../papers/relay-2027-01-02/CHECKS.md) · [File index](../registry/studies-R554-R570.json) · [Earlier studies](relay546.md)

## Guides and checks

**254 new public declarations in 28 Lean files.** The 33 source files supplied for independent replay have 398 original named reports. R555 includes copies from R546, R547, R553 and R554. R558 repeats R557. Comparing those five source and report pairs leaves 252 distinct new reports. [Two further reports](../papers/relay-2027-01-02/Helpers.txt) cover the public helpers `ThreeLetters.df` and `BulkSign.plus_two`, whose original files did not print them. The table includes these two reports in their studies.

Start with the [R570 capacity comparison](../papers/relay-2027-01-02/Draft-R570/Scale.md). Its [11 formal statements](../papers/relay-2027-01-02/Draft-R570/Capacity.lean) include a sum identity from the occupation calculation and a bound on total success given per-block estimates. The derivations of the fluctuation and orbit bounds are written arguments. [R569](../papers/relay-2027-01-02/Draft-R569/Blank.md) explains why resetting a reference requires storage for its previous state. The directory checks names and saved reports without recompiling Lean.

| Study | Overview | Named reports | First indexed here | Checks |
|---|---|---:|---:|---|
| [R554](../papers/relay-2027-01-02/Draft-R554/README.md) | [Two observers, one interference test](../papers/relay-2027-01-02/Where-we-stand-R554.md) | 16 | 16 | [Replay](../papers/relay-2027-01-02/R554-replay.txt) |
| [R555](../papers/relay-2027-01-02/Draft-R555/README.md) | [From common additions to one record model](../papers/relay-2027-01-02/Where-we-stand-R555.md) | 160 | 31 | [Replay](../papers/relay-2027-01-02/R555-replay.txt) |
| [R556](../papers/relay-2027-01-02/Draft-R556/README.md) | [Can two neighbours measure the size of their world?](../papers/relay-2027-01-02/Where-we-stand-R556.md) | 13 | 13 | [Replay](../papers/relay-2027-01-02/R556-replay.txt) |
| [R557](../papers/relay-2027-01-02/Draft-R557/README.md) | [When a clock can write a memory](../papers/relay-2027-01-02/Where-we-stand-R557.md) | 17 | 17 | [Replay](../papers/relay-2027-01-02/R557-replay.txt) |
| [R558](../papers/relay-2027-01-02/Draft-R558/README.md) | [Can one changing ring report how large it used to be?](../papers/relay-2027-01-02/Where-we-stand-R558.md) | 30 | 13 | [Replay](../papers/relay-2027-01-02/R558-replay.txt) |
| [R559](../papers/relay-2027-01-02/Draft-R559/README.md) | [Can the reader move with the signal?](../papers/relay-2027-01-02/Where-we-stand-R559.md) | 6 | 6 | [Replay](../papers/relay-2027-01-02/R559-replay.txt) |
| [R560](../papers/relay-2027-01-02/Draft-R560/README.md) | [Can the law preserve what the observer can distinguish?](../papers/relay-2027-01-02/Where-we-stand-R560.md) | 20 | 20 | [Replay](../papers/relay-2027-01-02/R560-replay.txt) |
| [R561](../papers/relay-2027-01-02/Draft-R561/README.md) | [Can a record survive the world that carries it?](../papers/relay-2027-01-02/Where-we-stand-R561.md) | 29 | 29 | [Replay](../papers/relay-2027-01-02/R561-replay.txt) |
| [R562](../papers/relay-2027-01-02/Draft-R562/README.md) | [Three different ways a record disappears](../papers/relay-2027-01-02/Where-we-stand-R562.md) | 15 | 15 | [Replay](../papers/relay-2027-01-02/R562-replay.txt) |
| [R563](../papers/relay-2027-01-02/Draft-R563/README.md) | [What the network lets an observer see](../papers/relay-2027-01-02/Where-we-stand-R563.md) | 14 | 14 | [Replay](../papers/relay-2027-01-02/R563-replay.txt) |
| [R564](../papers/relay-2027-01-02/Draft-R564/README.md) | [How many places survive?](../papers/relay-2027-01-02/Where-we-stand-R564.md) | 7 | 7 | [Replay](../papers/relay-2027-01-02/R564-replay.txt) |
| [R565](../papers/relay-2027-01-02/Draft-R565/README.md) | [Which records fill the room, and which records can travel?](../papers/relay-2027-01-02/Where-we-stand-R565.md) | 8 | 8 | [Replay](../papers/relay-2027-01-02/R565-replay.txt) |
| [R566](../papers/relay-2027-01-02/Draft-R566/README.md) | [Three free responses from the same five operations](../papers/relay-2027-01-02/Where-we-stand-R566.md) | 7 | 7 | [Replay](../papers/relay-2027-01-02/R566-replay.txt) |
| [R567](../papers/relay-2027-01-02/Draft-R567/README.md) | [Can the same observer keep both answers?](../papers/relay-2027-01-02/Where-we-stand-R567.md) | 22 | 22 | [Replay](../papers/relay-2027-01-02/R567-replay.txt) |
| [R568](../papers/relay-2027-01-02/Draft-R568/README.md) | [What else can the observer access?](../papers/relay-2027-01-02/Where-we-stand-R568.md) | 9 | 9 | [Replay](../papers/relay-2027-01-02/R568-replay.txt) |
| [R569](../papers/relay-2027-01-02/Draft-R569/README.md) | [Preparing, using and losing a reference](../papers/relay-2027-01-02/Where-we-stand-R569.md) | 16 | 16 | [Replay](../papers/relay-2027-01-02/R569-replay.txt) |
| [R570](../papers/relay-2027-01-02/Draft-R570/README.md) | [How many records can an observer write using one sample?](../papers/relay-2027-01-02/Where-we-stand-R570.md) | 11 | 11 | [Replay](../papers/relay-2027-01-02/R570-replay.txt) |

## Lean sources

| Module | Purpose | Named results |
| --- | --- | ---: |
| [Draft-R554.Markers](#draft-r554markers) | R554 · Two observers, one interference test | 16 |
| [Draft-R555.Split](#draft-r555split) | R555 · From common additions to one record model | 31 |
| [Draft-R556.Horizon](#draft-r556horizon) | R556 · Can two neighbours measure the size of their world? | 13 |
| [Draft-R557.Latch](#draft-r557latch) | R557 · When a clock can write a memory | 17 |
| [Draft-R558.Meter](#draft-r558meter) | Can one changing ring report how large it used to be? | 13 |
| [Draft-R559.Mobile](#draft-r559mobile) | Can the reader move with the signal? | 6 |
| [Draft-R560.Five](#draft-r560five) | R560 · Can the law preserve what the observer can distinguish? | 7 |
| [Draft-R560.ReturnGrid](#draft-r560returngrid) | R560 · Can the law preserve what the observer can distinguish? | 4 |
| [Draft-R560.tally.TallyCost](#draft-r560tallytallycost) | What does one extra record cost? | 9 |
| [Draft-R561.Alphabet](#draft-r561alphabet) | R561 · Can a record survive the world that carries it? | 5 |
| [Draft-R561.Circulation](#draft-r561circulation) | R561 · Can a record survive the world that carries it? | 6 |
| [Draft-R561.Horizon](#draft-r561horizon) | R561 · Can a record survive the world that carries it? | 3 |
| [Draft-R561.ReturnSignal](#draft-r561returnsignal) | R561 · Can a record survive the world that carries it? | 9 |
| [Draft-R561.ThreeCopies](#draft-r561threecopies) | R561 · Can a record survive the world that carries it? | 2 |
| [Draft-R561.limits.Prefix](#draft-r561limitsprefix) | Draft-R561.limits.Prefix | 4 |
| [Draft-R562.BlockLoss](#draft-r562blockloss) | R562 · Three different ways a record disappears | 4 |
| [Draft-R562.ThreeLetters](#draft-r562threeletters) | R562 · Three different ways a record disappears | 11 |
| [Draft-R563.History](#draft-r563history) | R563 · What the network lets an observer see | 2 |
| [Draft-R563.Threshold](#draft-r563threshold) | R563 · What the network lets an observer see | 5 |
| [Draft-R563.Volume](#draft-r563volume) | R563 · What the network lets an observer see | 7 |
| [Draft-R564.Places](#draft-r564places) | R564 · How many places survive? | 7 |
| [Draft-R565.Readout](#draft-r565readout) | R565 · Which records fill the room, and which records can travel? | 3 |
| [Draft-R565.Stride](#draft-r565stride) | R565 · Which records fill the room, and which records can travel? | 5 |
| [Draft-R566.Wall](#draft-r566wall) | R566 · Three free responses from the same five operations | 7 |
| [Draft-R567.Reader](#draft-r567reader) | Can the same observer keep both answers? | 22 |
| [Draft-R568.Matched](#draft-r568matched) | What else can the observer access? | 9 |
| [Draft-R569.Inside](#draft-r569inside) | R569 · Preparing, using and losing a reference | 16 |
| [Draft-R570.Capacity](#draft-r570capacity) | R570 · How many records can an observer write using one sample? | 11 |

## Draft-R554.Markers

[Open `papers/relay-2027-01-02/Draft-R554/Markers.lean`](../papers/relay-2027-01-02/Draft-R554/Markers.lean) · 236 lines · [Study](../papers/relay-2027-01-02/Draft-R554/README.md) · [Compiler report](../papers/relay-2027-01-02/Draft-R554/Markers-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside554.finite`](../papers/relay-2027-01-02/Draft-R554/Markers.lean#L24) | Two one-sided contrasts with errors on the same unnormalized scale. | — |
| [`Inside554.contrasts`](../papers/relay-2027-01-02/Draft-R554/Markers.lean#L38) | — | — |
| [`Inside554.eighth`](../papers/relay-2027-01-02/Draft-R554/Markers.lean#L47) | Only the four prescribed marginals are required. No independence hypothesis. | — |
| [`Inside554.example_valid`](../papers/relay-2027-01-02/Draft-R554/Markers.lean#L61) | — | — |
| [`Inside554.sharp`](../papers/relay-2027-01-02/Draft-R554/Markers.lean#L75) | — | — |
| [`Inside554.balance`](../papers/relay-2027-01-02/Draft-R554/Markers.lean#L85) | Exact slack. Even a retained record of the overlap matters. | — |
| [`Inside554.retained`](../papers/relay-2027-01-02/Draft-R554/Markers.lean#L92) | A strict correction if both distinguished marker events coincide. | — |
| [`Inside554.middle_valid`](../papers/relay-2027-01-02/Draft-R554/Markers.lean#L99) | — | — |
| [`Inside554.Marginal.half`](../papers/relay-2027-01-02/Draft-R554/Markers.lean#L128) | — | — |
| [`Inside554.Marginal.lossless`](../papers/relay-2027-01-02/Draft-R554/Markers.lean#L145) | — | — |
| [`Inside554.Marginal.marginals`](../papers/relay-2027-01-02/Draft-R554/Markers.lean#L169) | — | — |
| [`Inside554.Marginal.counter`](../papers/relay-2027-01-02/Draft-R554/Markers.lean#L178) | — | — |
| [`Inside554.recover`](../papers/relay-2027-01-02/Draft-R554/Markers.lean#L195) | — | — |
| [`Inside554.complete`](../papers/relay-2027-01-02/Draft-R554/Markers.lean#L201) | — | — |
| [`Inside554.blind`](../papers/relay-2027-01-02/Draft-R554/Markers.lean#L211) | Same unit total and half marginals, all mass on opposite pairs of cells. | — |
| [`Inside554.parity`](../papers/relay-2027-01-02/Draft-R554/Markers.lean#L216) | — | — |

## Draft-R555.Split

[Open `papers/relay-2027-01-02/Draft-R555/Split.lean`](../papers/relay-2027-01-02/Draft-R555/Split.lean) · 433 lines · [Study](../papers/relay-2027-01-02/Draft-R555/README.md) · [Compiler report](../papers/relay-2027-01-02/Draft-R555/Split-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside555.symm_cross`](../papers/relay-2027-01-02/Draft-R555/Split.lean#L23) | — | — |
| [`Inside555.third`](../papers/relay-2027-01-02/Draft-R555/Split.lean#L28) | — | — |
| [`Inside555.cross_left`](../papers/relay-2027-01-02/Draft-R555/Split.lean#L41) | — | — |
| [`Inside555.cross_right`](../papers/relay-2027-01-02/Draft-R555/Split.lean#L45) | — | — |
| [`Inside555.duplicate`](../papers/relay-2027-01-02/Draft-R555/Split.lean#L70) | — | — |
| [`Inside555.split_score`](../papers/relay-2027-01-02/Draft-R555/Split.lean#L76) | — | — |
| [`Inside555.doubled`](../papers/relay-2027-01-02/Draft-R555/Split.lean#L84) | — | — |
| [`Inside555.scale_cross`](../papers/relay-2027-01-02/Draft-R555/Split.lean#L92) | — | — |
| [`Inside555.repeated`](../papers/relay-2027-01-02/Draft-R555/Split.lean#L100) | — | — |
| [`Inside555.positive_diff`](../papers/relay-2027-01-02/Draft-R555/Split.lean#L108) | — | — |
| [`Inside555.expand`](../papers/relay-2027-01-02/Draft-R555/Split.lean#L124) | — | — |
| [`Inside555.count_score`](../papers/relay-2027-01-02/Draft-R555/Split.lean#L139) | — | — |
| [`Inside555.signed`](../papers/relay-2027-01-02/Draft-R555/Split.lean#L145) | — | — |
| [`Inside555.integer_pos`](../papers/relay-2027-01-02/Draft-R555/Split.lean#L158) | — | — |
| [`Inside555.real_pos`](../papers/relay-2027-01-02/Draft-R555/Split.lean#L171) | — | — |
| [`Inside555.unpack_add`](../papers/relay-2027-01-02/Draft-R555/Split.lean#L199) | — | — |
| [`Inside555.single_pair`](../papers/relay-2027-01-02/Draft-R555/Split.lean#L223) | — | — |
| [`Inside555.tested_iff`](../papers/relay-2027-01-02/Draft-R555/Split.lean#L237) | — | — |
| [`Inside555.devices_iff`](../papers/relay-2027-01-02/Draft-R555/Split.lean#L259) | — | — |
| [`Inside555.reconstruction`](../papers/relay-2027-01-02/Draft-R555/Split.lean#L280) | — | — |
| [`Inside555.offset_zero`](../papers/relay-2027-01-02/Draft-R555/Split.lean#L294) | — | — |
| [`Inside555.parity`](../papers/relay-2027-01-02/Draft-R555/Split.lean#L297) | — | — |
| [`Inside555.divisible`](../papers/relay-2027-01-02/Draft-R555/Split.lean#L311) | — | — |
| [`Inside555.outlet`](../papers/relay-2027-01-02/Draft-R555/Split.lean#L314) | — | — |
| [`Inside555.finite_budget`](../papers/relay-2027-01-02/Draft-R555/Split.lean#L324) | Exact finite-length constraint before taking an unbounded copy limit. | — |
| [`Inside555.observable`](../papers/relay-2027-01-02/Draft-R555/Split.lean#L338) | — | — |
| [`Inside555.contrast`](../papers/relay-2027-01-02/Draft-R555/Split.lean#L349) | — | — |
| [`Inside555.clean_contrast`](../papers/relay-2027-01-02/Draft-R555/Split.lean#L355) | — | — |
| [`Inside555.paired_test`](../papers/relay-2027-01-02/Draft-R555/Split.lean#L365) | — | — |
| [`Inside555.calibrated`](../papers/relay-2027-01-02/Draft-R555/Split.lean#L383) | Exact cancellation of the linear part on generators suffices on lists. | — |
| [`Inside555.nuisance_nonneg`](../papers/relay-2027-01-02/Draft-R555/Split.lean#L391) | — | — |

## Draft-R556.Horizon

[Open `papers/relay-2027-01-02/Draft-R556/Horizon.lean`](../papers/relay-2027-01-02/Draft-R556/Horizon.lean) · 182 lines · [Study](../papers/relay-2027-01-02/Draft-R556/README.md) · [Compiler report](../papers/relay-2027-01-02/Draft-R556/Horizon-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside556.bounds`](../papers/relay-2027-01-02/Draft-R556/Horizon.lean#L44) | — | — |
| [`Inside556.strict`](../papers/relay-2027-01-02/Draft-R556/Horizon.lean#L48) | — | — |
| [`Inside556.agreement`](../papers/relay-2027-01-02/Draft-R556/Horizon.lean#L52) | — | — |
| [`Inside556.too_far`](../papers/relay-2027-01-02/Draft-R556/Horizon.lean#L57) | — | — |
| [`Inside556.bulk`](../papers/relay-2027-01-02/Draft-R556/Horizon.lean#L71) | — | — |
| [`Inside556.straight`](../papers/relay-2027-01-02/Draft-R556/Horizon.lean#L86) | — | — |
| [`Inside556.step_shift`](../papers/relay-2027-01-02/Draft-R556/Horizon.lean#L107) | — | — |
| [`Inside556.weight_shift`](../papers/relay-2027-01-02/Draft-R556/Horizon.lean#L111) | — | — |
| [`Inside556.translate`](../papers/relay-2027-01-02/Draft-R556/Horizon.lean#L115) | — | — |
| [`Inside556.direct`](../papers/relay-2027-01-02/Draft-R556/Horizon.lean#L135) | — | — |
| [`Inside556.early`](../papers/relay-2027-01-02/Draft-R556/Horizon.lean#L142) | — | — |
| [`Inside556.arrival`](../papers/relay-2027-01-02/Draft-R556/Horizon.lean#L148) | — | — |
| [`Inside556.first_difference`](../papers/relay-2027-01-02/Draft-R556/Horizon.lean#L154) | — | — |

## Draft-R557.Latch

[Open `papers/relay-2027-01-02/Draft-R557/Latch.lean`](../papers/relay-2027-01-02/Draft-R557/Latch.lean) · 322 lines · [Study](../papers/relay-2027-01-02/Draft-R557/README.md) · [Compiler report](../papers/relay-2027-01-02/Draft-R557/Latch-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside557.erase`](../papers/relay-2027-01-02/Draft-R557/Latch.lean#L26) | — | — |
| [`Inside557.passive`](../papers/relay-2027-01-02/Draft-R557/Latch.lean#L38) | — | — |
| [`Inside557.nonnegative`](../papers/relay-2027-01-02/Draft-R557/Latch.lean#L60) | — | — |
| [`Inside557.beyond`](../papers/relay-2027-01-02/Draft-R557/Latch.lean#L68) | — | — |
| [`Inside557.extend`](../papers/relay-2027-01-02/Draft-R557/Latch.lean#L86) | — | — |
| [`Inside557.split_return`](../papers/relay-2027-01-02/Draft-R557/Latch.lean#L97) | — | — |
| [`Inside557.echo`](../papers/relay-2027-01-02/Draft-R557/Latch.lean#L102) | — | — |
| [`Inside557.gauge`](../papers/relay-2027-01-02/Draft-R557/Latch.lean#L116) | — | — |
| [`Inside557.reversible`](../papers/relay-2027-01-02/Draft-R557/Latch.lean#L132) | — | — |
| [`Inside557.lipschitz`](../papers/relay-2027-01-02/Draft-R557/Latch.lean#L143) | — | — |
| [`Inside557.silent`](../papers/relay-2027-01-02/Draft-R557/Latch.lean#L151) | — | — |
| [`Inside557.prepend`](../papers/relay-2027-01-02/Draft-R557/Latch.lean#L162) | — | — |
| [`Inside557.witnessed`](../papers/relay-2027-01-02/Draft-R557/Latch.lean#L177) | — | — |
| [`Inside557.next_move`](../papers/relay-2027-01-02/Draft-R557/Latch.lean#L215) | — | — |
| [`Inside557.append_step`](../papers/relay-2027-01-02/Draft-R557/Latch.lean#L227) | — | — |
| [`Inside557.propagate`](../papers/relay-2027-01-02/Draft-R557/Latch.lean#L245) | — | — |
| [`Inside557.finite_record`](../papers/relay-2027-01-02/Draft-R557/Latch.lean#L264) | — | — |

## Draft-R558.Meter

[Open `papers/relay-2027-01-02/Draft-R558/Meter.lean`](../papers/relay-2027-01-02/Draft-R558/Meter.lean) · 221 lines · [Study](../papers/relay-2027-01-02/Draft-R558/README.md) · [Compiler report](../papers/relay-2027-01-02/Draft-R558/Meter-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside558.undo`](../papers/relay-2027-01-02/Draft-R558/Meter.lean#L16) | — | — |
| [`Inside558.compose`](../papers/relay-2027-01-02/Draft-R558/Meter.lean#L21) | — | — |
| [`Inside558.transport`](../papers/relay-2027-01-02/Draft-R558/Meter.lean#L25) | — | — |
| [`Inside558.receiver`](../papers/relay-2027-01-02/Draft-R558/Meter.lean#L32) | — | — |
| [`Inside558.begin_step`](../papers/relay-2027-01-02/Draft-R558/Meter.lean#L42) | — | — |
| [`Inside558.concatenate`](../papers/relay-2027-01-02/Draft-R558/Meter.lean#L54) | — | — |
| [`Inside558.arrival`](../papers/relay-2027-01-02/Draft-R558/Meter.lean#L72) | — | — |
| [`Inside558.disjoint`](../papers/relay-2027-01-02/Draft-R558/Meter.lean#L86) | — | — |
| [`Inside558.alphabet`](../papers/relay-2027-01-02/Draft-R558/Meter.lean#L96) | — | — |
| [`Inside558.rigid`](../papers/relay-2027-01-02/Draft-R558/Meter.lean#L108) | — | — |
| [`Inside558.all_orders`](../papers/relay-2027-01-02/Draft-R558/Meter.lean#L144) | — | — |
| [`Inside558.second`](../papers/relay-2027-01-02/Draft-R558/Meter.lean#L168) | — | — |
| [`Inside558.no_dark`](../papers/relay-2027-01-02/Draft-R558/Meter.lean#L186) | — | — |

## Draft-R559.Mobile

[Open `papers/relay-2027-01-02/Draft-R559/Mobile.lean`](../papers/relay-2027-01-02/Draft-R559/Mobile.lean) · 82 lines · [Study](../papers/relay-2027-01-02/Draft-R559/README.md) · [Compiler report](../papers/relay-2027-01-02/Draft-R559/Mobile-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Mobile.swap`](../papers/relay-2027-01-02/Draft-R559/Mobile.lean#L28) | — | — |
| [`Mobile.blank`](../papers/relay-2027-01-02/Draft-R559/Mobile.lean#L32) | — | — |
| [`Mobile.split`](../papers/relay-2027-01-02/Draft-R559/Mobile.lean#L38) | — | — |
| [`Mobile.powers`](../papers/relay-2027-01-02/Draft-R559/Mobile.lean#L46) | — | — |
| [`Mobile.blocked`](../papers/relay-2027-01-02/Draft-R559/Mobile.lean#L55) | — | — |
| [`Mobile.outside`](../papers/relay-2027-01-02/Draft-R559/Mobile.lean#L68) | — | — |

## Draft-R560.Five

[Open `papers/relay-2027-01-02/Draft-R560/Five.lean`](../papers/relay-2027-01-02/Draft-R560/Five.lean) · 127 lines · [Study](../papers/relay-2027-01-02/Draft-R560/README.md) · [Compiler report](../papers/relay-2027-01-02/Draft-R560/Five-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Five.leverage`](../papers/relay-2027-01-02/Draft-R560/Five.lean#L12) | — | — |
| [`Five.moment`](../papers/relay-2027-01-02/Draft-R560/Five.lean#L42) | — | — |
| [`Five.domain`](../papers/relay-2027-01-02/Draft-R560/Five.lean#L46) | — | — |
| [`Five.site`](../papers/relay-2027-01-02/Draft-R560/Five.lean#L53) | — | — |
| [`Five.constraint`](../papers/relay-2027-01-02/Draft-R560/Five.lean#L75) | — | — |
| [`Five.sharp`](../papers/relay-2027-01-02/Draft-R560/Five.lean#L92) | — | — |
| [`Five.gap`](../papers/relay-2027-01-02/Draft-R560/Five.lean#L99) | — | — |

## Draft-R560.ReturnGrid

[Open `papers/relay-2027-01-02/Draft-R560/ReturnGrid.lean`](../papers/relay-2027-01-02/Draft-R560/ReturnGrid.lean) · 84 lines · [Study](../papers/relay-2027-01-02/Draft-R560/README.md) · [Compiler report](../papers/relay-2027-01-02/Draft-R560/ReturnGrid-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ReturnGrid.small`](../papers/relay-2027-01-02/Draft-R560/ReturnGrid.lean#L21) | — | — |
| [`ReturnGrid.extreme`](../papers/relay-2027-01-02/Draft-R560/ReturnGrid.lean#L32) | — | — |
| [`ReturnGrid.only_pair`](../papers/relay-2027-01-02/Draft-R560/ReturnGrid.lean#L45) | — | — |
| [`ReturnGrid.shorter`](../papers/relay-2027-01-02/Draft-R560/ReturnGrid.lean#L67) | — | — |

## Draft-R560.tally.TallyCost

[Open `papers/relay-2027-01-02/Draft-R560/tally/TallyCost.lean`](../papers/relay-2027-01-02/Draft-R560/tally/TallyCost.lean) · 118 lines · [Study](../papers/relay-2027-01-02/Draft-R560/tally/README.md) · [Compiler report](../papers/relay-2027-01-02/Draft-R560/tally/TallyCost-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`TallyCost.pay_for_copies`](../papers/relay-2027-01-02/Draft-R560/tally/TallyCost.lean#L12) | — | — |
| [`TallyCost.transport_cost`](../papers/relay-2027-01-02/Draft-R560/tally/TallyCost.lean#L41) | — | — |
| [`TallyCost.below_two_copies`](../papers/relay-2027-01-02/Draft-R560/tally/TallyCost.lean#L51) | — | — |
| [`TallyCost.phase_lock`](../papers/relay-2027-01-02/Draft-R560/tally/TallyCost.lean#L59) | — | — |
| [`TallyCost.tally_forced`](../papers/relay-2027-01-02/Draft-R560/tally/TallyCost.lean#L74) | — | — |
| [`TallyCost.pilot`](../papers/relay-2027-01-02/Draft-R560/tally/TallyCost.lean#L83) | A common linear readback that multiplies by a fixed scalar on each step gives the same nonzero answer in either order. | — |
| [`TallyCost.reversible`](../papers/relay-2027-01-02/Draft-R560/tally/TallyCost.lean#L98) | — | — |
| [`TallyCost.phase`](../papers/relay-2027-01-02/Draft-R560/tally/TallyCost.lean#L101) | — | — |
| [`TallyCost.observable`](../papers/relay-2027-01-02/Draft-R560/tally/TallyCost.lean#L105) | — | — |

## Draft-R561.Alphabet

[Open `papers/relay-2027-01-02/Draft-R561/Alphabet.lean`](../papers/relay-2027-01-02/Draft-R561/Alphabet.lean) · 50 lines · [Study](../papers/relay-2027-01-02/Draft-R561/README.md) · [Compiler report](../papers/relay-2027-01-02/Draft-R561/Alphabet-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Alphabet.dual`](../papers/relay-2027-01-02/Draft-R561/Alphabet.lean#L11) | — | — |
| [`Alphabet.right`](../papers/relay-2027-01-02/Draft-R561/Alphabet.lean#L19) | — | — |
| [`Alphabet.left`](../papers/relay-2027-01-02/Draft-R561/Alphabet.lean#L28) | — | — |
| [`Alphabet.normal_pair`](../papers/relay-2027-01-02/Draft-R561/Alphabet.lean#L33) | — | — |
| [`Alphabet.commutator_square`](../papers/relay-2027-01-02/Draft-R561/Alphabet.lean#L39) | — | — |

## Draft-R561.Circulation

[Open `papers/relay-2027-01-02/Draft-R561/Circulation.lean`](../papers/relay-2027-01-02/Draft-R561/Circulation.lean) · 84 lines · [Study](../papers/relay-2027-01-02/Draft-R561/README.md) · [Compiler report](../papers/relay-2027-01-02/Draft-R561/Circulation-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Circulation.arrivals`](../papers/relay-2027-01-02/Draft-R561/Circulation.lean#L11) | Energy-packet accounting with an arbitrary interval length n. | — |
| [`Circulation.cauchy`](../papers/relay-2027-01-02/Draft-R561/Circulation.lean#L20) | — | — |
| [`Circulation.incoming`](../papers/relay-2027-01-02/Draft-R561/Circulation.lean#L38) | — | — |
| [`Circulation.interval`](../papers/relay-2027-01-02/Draft-R561/Circulation.lean#L47) | — | — |
| [`Circulation.growth`](../papers/relay-2027-01-02/Draft-R561/Circulation.lean#L55) | — | — |
| [`Circulation.accumulate`](../papers/relay-2027-01-02/Draft-R561/Circulation.lean#L65) | Total distortion after n intervals, including partial final intervals. | — |

## Draft-R561.Horizon

[Open `papers/relay-2027-01-02/Draft-R561/Horizon.lean`](../papers/relay-2027-01-02/Draft-R561/Horizon.lean) · 46 lines · [Study](../papers/relay-2027-01-02/Draft-R561/README.md) · [Compiler report](../papers/relay-2027-01-02/Draft-R561/Horizon-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Horizon.stationary`](../papers/relay-2027-01-02/Draft-R561/Horizon.lean#L11) | — | — |
| [`Horizon.hit`](../papers/relay-2027-01-02/Draft-R561/Horizon.lean#L18) | — | — |
| [`Horizon.cutoff`](../papers/relay-2027-01-02/Draft-R561/Horizon.lean#L35) | — | — |

## Draft-R561.ReturnSignal

[Open `papers/relay-2027-01-02/Draft-R561/ReturnSignal.lean`](../papers/relay-2027-01-02/Draft-R561/ReturnSignal.lean) · 95 lines · [Study](../papers/relay-2027-01-02/Draft-R561/README.md) · [Compiler report](../papers/relay-2027-01-02/Draft-R561/ReturnSignal-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ReturnSignal.involution`](../papers/relay-2027-01-02/Draft-R561/ReturnSignal.lean#L12) | — | — |
| [`ReturnSignal.fixed`](../papers/relay-2027-01-02/Draft-R561/ReturnSignal.lean#L17) | — | — |
| [`ReturnSignal.back`](../papers/relay-2027-01-02/Draft-R561/ReturnSignal.lean#L22) | — | — |
| [`ReturnSignal.once`](../papers/relay-2027-01-02/Draft-R561/ReturnSignal.lean#L27) | — | — |
| [`ReturnSignal.signal`](../papers/relay-2027-01-02/Draft-R561/ReturnSignal.lean#L32) | — | — |
| [`ReturnSignal.double`](../papers/relay-2027-01-02/Draft-R561/ReturnSignal.lean#L39) | — | — |
| [`ReturnSignal.recurrence`](../papers/relay-2027-01-02/Draft-R561/ReturnSignal.lean#L48) | — | — |
| [`ReturnSignal.lazy_once`](../papers/relay-2027-01-02/Draft-R561/ReturnSignal.lean#L68) | — | — |
| [`ReturnSignal.lazy_power`](../papers/relay-2027-01-02/Draft-R561/ReturnSignal.lean#L76) | — | — |

## Draft-R561.ThreeCopies

[Open `papers/relay-2027-01-02/Draft-R561/ThreeCopies.lean`](../papers/relay-2027-01-02/Draft-R561/ThreeCopies.lean) · 60 lines · [Study](../papers/relay-2027-01-02/Draft-R561/README.md) · [Compiler report](../papers/relay-2027-01-02/Draft-R561/ThreeCopies-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ThreeCopies.expand`](../papers/relay-2027-01-02/Draft-R561/ThreeCopies.lean#L23) | — | — |
| [`ThreeCopies.identity`](../papers/relay-2027-01-02/Draft-R561/ThreeCopies.lean#L46) | — | — |

## Draft-R561.limits.Prefix

[Open `papers/relay-2027-01-02/Draft-R561/limits/Prefix.lean`](../papers/relay-2027-01-02/Draft-R561/limits/Prefix.lean) · 56 lines · [Study](../papers/relay-2027-01-02/Draft-R561/README.md) · [Compiler report](../papers/relay-2027-01-02/Draft-R561/limits/Prefix-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`PrefixTest.tail_bound`](../papers/relay-2027-01-02/Draft-R561/limits/Prefix.lean#L14) | The chance of output j on input j is tail j j minus tail j (j+1). The only coupling used is the one-sided difference on the separating tail. | — |
| [`PrefixTest.chance`](../papers/relay-2027-01-02/Draft-R561/limits/Prefix.lean#L27) | — | — |
| [`PrefixTest.readout_budget`](../papers/relay-2027-01-02/Draft-R561/limits/Prefix.lean#L38) | Sub-POVM trace budget gives a dimension bound once each success term is dominated by the trace of its corresponding effect. | — |
| [`PrefixTest.attained`](../papers/relay-2027-01-02/Draft-R561/limits/Prefix.lean#L48) | Contributions of the two edge outcomes and K-1 interior outcomes. | — |

## Draft-R562.BlockLoss

[Open `papers/relay-2027-01-02/Draft-R562/BlockLoss.lean`](../papers/relay-2027-01-02/Draft-R562/BlockLoss.lean) · 66 lines · [Study](../papers/relay-2027-01-02/Draft-R562/README.md) · [Compiler report](../papers/relay-2027-01-02/Draft-R562/BlockLoss-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BlockLoss.accounting`](../papers/relay-2027-01-02/Draft-R562/BlockLoss.lean#L12) | — | — |
| [`BlockLoss.no_loss`](../papers/relay-2027-01-02/Draft-R562/BlockLoss.lean#L25) | — | — |
| [`BlockLoss.resource`](../papers/relay-2027-01-02/Draft-R562/BlockLoss.lean#L49) | — | — |
| [`BlockLoss.joint`](../papers/relay-2027-01-02/Draft-R562/BlockLoss.lean#L56) | — | — |

## Draft-R562.ThreeLetters

[Open `papers/relay-2027-01-02/Draft-R562/ThreeLetters.lean`](../papers/relay-2027-01-02/Draft-R562/ThreeLetters.lean) · 135 lines · [Study](../papers/relay-2027-01-02/Draft-R562/README.md) · [Compiler report](../papers/relay-2027-01-02/Draft-R562/ThreeLetters-log.txt) · [ThreeLetters.df report](../papers/relay-2027-01-02/Helpers.txt#L1)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ThreeLetters.tp`](../papers/relay-2027-01-02/Draft-R562/ThreeLetters.lean#L43) | — | — |
| [`ThreeLetters.unital`](../papers/relay-2027-01-02/Draft-R562/ThreeLetters.lean#L44) | — | — |
| [`ThreeLetters.clean`](../papers/relay-2027-01-02/Draft-R562/ThreeLetters.lean#L45) | — | — |
| [`ThreeLetters.readback`](../papers/relay-2027-01-02/Draft-R562/ThreeLetters.lean#L46) | — | — |
| [`ThreeLetters.contract`](../papers/relay-2027-01-02/Draft-R562/ThreeLetters.lean#L52) | — | — |
| [`ThreeLetters.df`](../papers/relay-2027-01-02/Draft-R562/ThreeLetters.lean#L61) | — | — |
| [`ThreeLetters.first`](../papers/relay-2027-01-02/Draft-R562/ThreeLetters.lean#L68) | — | — |
| [`ThreeLetters.second`](../papers/relay-2027-01-02/Draft-R562/ThreeLetters.lean#L80) | — | — |
| [`ThreeLetters.third`](../papers/relay-2027-01-02/Draft-R562/ThreeLetters.lean#L93) | — | — |
| [`ThreeLetters.fourth`](../papers/relay-2027-01-02/Draft-R562/ThreeLetters.lean#L107) | — | — |
| [`ThreeLetters.later`](../papers/relay-2027-01-02/Draft-R562/ThreeLetters.lean#L117) | — | — |

## Draft-R563.History

[Open `papers/relay-2027-01-02/Draft-R563/History.lean`](../papers/relay-2027-01-02/Draft-R563/History.lean) · 54 lines · [Study](../papers/relay-2027-01-02/Draft-R563/README.md) · [Compiler report](../papers/relay-2027-01-02/Draft-R563/History-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`History.reconstruct`](../papers/relay-2027-01-02/Draft-R563/History.lean#L17) | — | — |
| [`History.capacity`](../papers/relay-2027-01-02/Draft-R563/History.lean#L35) | — | — |

## Draft-R563.Threshold

[Open `papers/relay-2027-01-02/Draft-R563/Threshold.lean`](../papers/relay-2027-01-02/Draft-R563/Threshold.lean) · 59 lines · [Study](../papers/relay-2027-01-02/Draft-R563/README.md) · [Compiler report](../papers/relay-2027-01-02/Draft-R563/Threshold-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ThreeRecords.rowLoss`](../papers/relay-2027-01-02/Draft-R563/Threshold.lean#L12) | — | — |
| [`ThreeRecords.collisionBound`](../papers/relay-2027-01-02/Draft-R563/Threshold.lean#L21) | — | — |
| [`ThreeRecords.strictLoss`](../papers/relay-2027-01-02/Draft-R563/Threshold.lean#L30) | — | — |
| [`ThreeRecords.tripleSeparation`](../papers/relay-2027-01-02/Draft-R563/Threshold.lean#L39) | — | — |
| [`ThreeRecords.thresholdWindow`](../papers/relay-2027-01-02/Draft-R563/Threshold.lean#L43) | — | — |

## Draft-R563.Volume

[Open `papers/relay-2027-01-02/Draft-R563/Volume.lean`](../papers/relay-2027-01-02/Draft-R563/Volume.lean) · 71 lines · [Study](../papers/relay-2027-01-02/Draft-R563/README.md) · [Compiler report](../papers/relay-2027-01-02/Draft-R563/Volume-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ObserverVolume.volume`](../papers/relay-2027-01-02/Draft-R563/Volume.lean#L8) | — | — |
| [`ObserverVolume.necessary`](../papers/relay-2027-01-02/Draft-R563/Volume.lean#L16) | — | — |
| [`ObserverVolume.eventual`](../papers/relay-2027-01-02/Draft-R563/Volume.lean#L24) | — | — |
| [`ObserverVolume.enough`](../papers/relay-2027-01-02/Draft-R563/Volume.lean#L33) | — | — |
| [`ObserverVolume.projection`](../papers/relay-2027-01-02/Draft-R563/Volume.lean#L44) | F and G are the rectangular maps embedded as blocks. R is the inverse normalization on the traceless block. | — |
| [`ObserverVolume.annihilate`](../papers/relay-2027-01-02/Draft-R563/Volume.lean#L50) | — | — |
| [`ObserverVolume.no_click_iff`](../papers/relay-2027-01-02/Draft-R563/Volume.lean#L53) | — | — |

## Draft-R564.Places

[Open `papers/relay-2027-01-02/Draft-R564/Places.lean`](../papers/relay-2027-01-02/Draft-R564/Places.lean) · 81 lines · [Study](../papers/relay-2027-01-02/Draft-R564/README.md) · [Compiler report](../papers/relay-2027-01-02/Draft-R564/Places-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Places.pairCount`](../papers/relay-2027-01-02/Draft-R564/Places.lean#L10) | — | — |
| [`Places.collapse`](../papers/relay-2027-01-02/Draft-R564/Places.lean#L39) | Strict loss of every nontrivial partition with a sufficiently unfavorable pair budget. k here is the group count minus one. | — |
| [`Places.fourth`](../papers/relay-2027-01-02/Draft-R564/Places.lean#L45) | — | — |
| [`Places.third`](../papers/relay-2027-01-02/Draft-R564/Places.lean#L49) | — | — |
| [`Places.cell`](../papers/relay-2027-01-02/Draft-R564/Places.lean#L53) | M is the mass of a small cell with at least two groups. | — |
| [`Places.split`](../papers/relay-2027-01-02/Draft-R564/Places.lean#L59) | — | — |
| [`Places.intermediate`](../papers/relay-2027-01-02/Draft-R564/Places.lean#L65) | — | — |

## Draft-R565.Readout

[Open `papers/relay-2027-01-02/Draft-R565/Readout.lean`](../papers/relay-2027-01-02/Draft-R565/Readout.lean) · 36 lines · [Study](../papers/relay-2027-01-02/Draft-R565/README.md) · [Compiler report](../papers/relay-2027-01-02/Draft-R565/Readout-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ShapeReadout.bias`](../papers/relay-2027-01-02/Draft-R565/Readout.lean#L9) | — | — |
| [`ShapeReadout.perfect_cost`](../papers/relay-2027-01-02/Draft-R565/Readout.lean#L18) | — | — |
| [`ShapeReadout.exchange_gap`](../papers/relay-2027-01-02/Draft-R565/Readout.lean#L23) | — | — |

## Draft-R565.Stride

[Open `papers/relay-2027-01-02/Draft-R565/Stride.lean`](../papers/relay-2027-01-02/Draft-R565/Stride.lean) · 103 lines · [Study](../papers/relay-2027-01-02/Draft-R565/README.md) · [Compiler report](../papers/relay-2027-01-02/Draft-R565/Stride-log.txt) · [BulkSign.plus_two report](../papers/relay-2027-01-02/Helpers.txt#L2)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BulkSign.plus_two`](../papers/relay-2027-01-02/Draft-R565/Stride.lean#L21) | — | — |
| [`BulkSign.product`](../papers/relay-2027-01-02/Draft-R565/Stride.lean#L25) | — | — |
| [`BulkSign.difference`](../papers/relay-2027-01-02/Draft-R565/Stride.lean#L47) | — | — |
| [`BulkSign.advance`](../papers/relay-2027-01-02/Draft-R565/Stride.lean#L53) | — | — |
| [`BulkSign.all_degrees`](../papers/relay-2027-01-02/Draft-R565/Stride.lean#L81) | — | — |

## Draft-R566.Wall

[Open `papers/relay-2027-01-02/Draft-R566/Wall.lean`](../papers/relay-2027-01-02/Draft-R566/Wall.lean) · 67 lines · [Study](../papers/relay-2027-01-02/Draft-R566/README.md) · [Compiler report](../papers/relay-2027-01-02/Draft-R566/Wall-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`StackWall.tangent`](../papers/relay-2027-01-02/Draft-R566/Wall.lean#L9) | — | — |
| [`StackWall.all_lengths`](../papers/relay-2027-01-02/Draft-R566/Wall.lean#L18) | — | — |
| [`StackWall.parameter_bounds`](../papers/relay-2027-01-02/Draft-R566/Wall.lean#L26) | — | — |
| [`StackWall.repaired`](../papers/relay-2027-01-02/Draft-R566/Wall.lean#L30) | — | — |
| [`StackWall.short_stack`](../papers/relay-2027-01-02/Draft-R566/Wall.lean#L34) | — | — |
| [`StackWall.fourth_layer`](../papers/relay-2027-01-02/Draft-R566/Wall.lean#L40) | — | — |
| [`StackWall.cancelled`](../papers/relay-2027-01-02/Draft-R566/Wall.lean#L46) | — | — |

## Draft-R567.Reader

[Open `papers/relay-2027-01-02/Draft-R567/Reader.lean`](../papers/relay-2027-01-02/Draft-R567/Reader.lean) · 226 lines · [Study](../papers/relay-2027-01-02/Draft-R567/README.md) · [Compiler report](../papers/relay-2027-01-02/Draft-R567/Reader-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Reader.up`](../papers/relay-2027-01-02/Draft-R567/Reader.lean#L24) | — | — |
| [`Reader.rectangle`](../papers/relay-2027-01-02/Draft-R567/Reader.lean#L33) | — | — |
| [`Reader.triangle`](../papers/relay-2027-01-02/Draft-R567/Reader.lean#L42) | — | — |
| [`Reader.crossing`](../papers/relay-2027-01-02/Draft-R567/Reader.lean#L52) | — | — |
| [`Reader.diffuse`](../papers/relay-2027-01-02/Draft-R567/Reader.lean#L62) | — | — |
| [`Reader.lower`](../papers/relay-2027-01-02/Draft-R567/Reader.lean#L72) | — | — |
| [`Reader.obstruction`](../papers/relay-2027-01-02/Draft-R567/Reader.lean#L76) | — | — |
| [`Reader.uniform_bound`](../papers/relay-2027-01-02/Draft-R567/Reader.lean#L85) | — | — |
| [`Reader.four_point`](../papers/relay-2027-01-02/Draft-R567/Reader.lean#L93) | — | — |
| [`Reader.fourth`](../papers/relay-2027-01-02/Draft-R567/Reader.lean#L98) | — | — |
| [`Reader.rectangle_signal`](../papers/relay-2027-01-02/Draft-R567/Reader.lean#L104) | — | — |
| [`Reader.no_full_fourth`](../papers/relay-2027-01-02/Draft-R567/Reader.lean#L107) | — | — |
| [`Reader.equal_minimizes`](../papers/relay-2027-01-02/Draft-R567/Reader.lean#L114) | — | — |
| [`Reader.penalty_floor`](../papers/relay-2027-01-02/Draft-R567/Reader.lean#L125) | Leading exponents only. The logarithmic safety margins are separate. | — |
| [`Reader.sixth_bound`](../papers/relay-2027-01-02/Draft-R567/Reader.lean#L133) | — | — |
| [`Reader.joint_floor`](../papers/relay-2027-01-02/Draft-R567/Reader.lean#L151) | A normalized witness for the near-free inputs. Analytic premises are external. | — |
| [`Reader.clip_tail`](../papers/relay-2027-01-02/Draft-R567/Reader.lean#L158) | Tail loss of clipping at one for a nonnegative argument. | — |
| [`Reader.clip_core`](../papers/relay-2027-01-02/Draft-R567/Reader.lean#L164) | — | — |
| [`Reader.covered_floor`](../papers/relay-2027-01-02/Draft-R567/Reader.lean#L169) | — | — |
| [`Reader.one_swap`](../papers/relay-2027-01-02/Draft-R567/Reader.lean#L179) | — | — |
| [`Reader.two_trips`](../papers/relay-2027-01-02/Draft-R567/Reader.lean#L188) | — | — |
| [`Reader.three_trips`](../papers/relay-2027-01-02/Draft-R567/Reader.lean#L194) | — | — |

## Draft-R568.Matched

[Open `papers/relay-2027-01-02/Draft-R568/Matched.lean`](../papers/relay-2027-01-02/Draft-R568/Matched.lean) · 64 lines · [Study](../papers/relay-2027-01-02/Draft-R568/README.md) · [Compiler report](../papers/relay-2027-01-02/Draft-R568/Matched-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Matched.second_entries`](../papers/relay-2027-01-02/Draft-R568/Matched.lean#L13) | — | — |
| [`Matched.pointers`](../papers/relay-2027-01-02/Draft-R568/Matched.lean#L18) | — | — |
| [`Matched.matched`](../papers/relay-2027-01-02/Draft-R568/Matched.lean#L24) | — | — |
| [`Matched.word`](../papers/relay-2027-01-02/Draft-R568/Matched.lean#L27) | — | — |
| [`Matched.mismatch`](../papers/relay-2027-01-02/Draft-R568/Matched.lean#L30) | — | — |
| [`Matched.commutator_survives`](../papers/relay-2027-01-02/Draft-R568/Matched.lean#L34) | — | — |
| [`Matched.mixture_floor`](../papers/relay-2027-01-02/Draft-R568/Matched.lean#L38) | — | — |
| [`Matched.mixture_ceiling`](../papers/relay-2027-01-02/Draft-R568/Matched.lean#L43) | — | — |
| [`Matched.compression_cost`](../papers/relay-2027-01-02/Draft-R568/Matched.lean#L49) | — | — |

## Draft-R569.Inside

[Open `papers/relay-2027-01-02/Draft-R569/Inside.lean`](../papers/relay-2027-01-02/Draft-R569/Inside.lean) · 139 lines · [Study](../papers/relay-2027-01-02/Draft-R569/README.md) · [Compiler report](../papers/relay-2027-01-02/Draft-R569/Inside-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside.telescope`](../papers/relay-2027-01-02/Draft-R569/Inside.lean#L16) | — | — |
| [`Inside.fixed_words`](../papers/relay-2027-01-02/Draft-R569/Inside.lean#L28) | — | — |
| [`Inside.cost`](../papers/relay-2027-01-02/Draft-R569/Inside.lean#L38) | — | — |
| [`Inside.packing`](../papers/relay-2027-01-02/Draft-R569/Inside.lean#L45) | — | — |
| [`Inside.reset_bound`](../papers/relay-2027-01-02/Draft-R569/Inside.lean#L53) | — | — |
| [`Inside.hidden`](../papers/relay-2027-01-02/Draft-R569/Inside.lean#L62) | — | — |
| [`Inside.variance_split`](../papers/relay-2027-01-02/Draft-R569/Inside.lean#L69) | — | — |
| [`Inside.gram_loss`](../papers/relay-2027-01-02/Draft-R569/Inside.lean#L78) | — | — |
| [`Inside.rotate`](../papers/relay-2027-01-02/Draft-R569/Inside.lean#L88) | — | — |
| [`Inside.triple`](../papers/relay-2027-01-02/Draft-R569/Inside.lean#L93) | — | — |
| [`Inside.target_error`](../papers/relay-2027-01-02/Draft-R569/Inside.lean#L98) | — | — |
| [`Inside.scale_loss`](../papers/relay-2027-01-02/Draft-R569/Inside.lean#L101) | — | — |
| [`Inside.deletions`](../papers/relay-2027-01-02/Draft-R569/Inside.lean#L105) | — | — |
| [`Inside.separate`](../papers/relay-2027-01-02/Draft-R569/Inside.lean#L110) | — | — |
| [`Inside.forbidden_bonus`](../papers/relay-2027-01-02/Draft-R569/Inside.lean#L115) | — | — |
| [`Inside.score_floor`](../papers/relay-2027-01-02/Draft-R569/Inside.lean#L120) | — | — |

## Draft-R570.Capacity

[Open `papers/relay-2027-01-02/Draft-R570/Capacity.lean`](../papers/relay-2027-01-02/Draft-R570/Capacity.lean) · 89 lines · [Study](../papers/relay-2027-01-02/Draft-R570/README.md) · [Compiler report](../papers/relay-2027-01-02/Draft-R570/Capacity-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Capacity.history`](../papers/relay-2027-01-02/Draft-R570/Capacity.lean#L16) | — | — |
| [`Capacity.reverse_return`](../papers/relay-2027-01-02/Draft-R570/Capacity.lean#L21) | — | — |
| [`Capacity.frame`](../papers/relay-2027-01-02/Draft-R570/Capacity.lean#L26) | — | — |
| [`Capacity.anchored`](../papers/relay-2027-01-02/Draft-R570/Capacity.lean#L31) | — | — |
| [`Capacity.same_dark`](../papers/relay-2027-01-02/Draft-R570/Capacity.lean#L36) | — | — |
| [`Capacity.casimir`](../papers/relay-2027-01-02/Draft-R570/Capacity.lean#L46) | — | — |
| [`Capacity.hand_defect`](../papers/relay-2027-01-02/Draft-R570/Capacity.lean#L51) | — | — |
| [`Capacity.slice`](../papers/relay-2027-01-02/Draft-R570/Capacity.lean#L60) | — | — |
| [`Capacity.one_band`](../papers/relay-2027-01-02/Draft-R570/Capacity.lean#L65) | — | — |
| [`Capacity.clock_margin`](../papers/relay-2027-01-02/Draft-R570/Capacity.lean#L69) | — | — |
| [`Capacity.aggregate`](../papers/relay-2027-01-02/Draft-R570/Capacity.lean#L72) | — | — |
