# R363–R411 · What can a finite observer establish?

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../papers/relay-2026-12-30/)

R363–R380 ask when measurements can identify separate systems, clocks and hidden memories. R381–R402 examine the physical cost of obtaining a record and transmitting a new message. R403–R411 compare the power of repeated visits, changes of input, random waits and joint returns. Lean checks selected steps. The study guides distinguish the written arguments, simulations and experimental assumptions.

[Reading guide](../papers/relay-2026-12-30/README.md) · [Find a study](#guides-and-checks) · [Browse declarations](#lean-sources) · [Earlier studies](relay334.md)

## What does the proof establish?

**Can random visits catch an event?** [`Lag409.phaseAverage`](../papers/relay-2026-12-30/Draft-R409/Lag.lean#L24) sums a factor-of-three inequality with nonnegative weights. The [R409 argument](../papers/relay-2026-12-30/Draft-R409/Random.md) establishes that factor for a joint return and explains what the observer must be able to measure.

**What can four routes reveal?** [`Routes410.oneLawReturnTest`](../papers/relay-2026-12-30/Draft-R410/Routes.lean#L81) starts from the full exchange law and bounds the fourth power of the trace of a finite return table using its fourth moment. The [R410 study](../papers/relay-2026-12-30/Draft-R410/README.md) also considers what can be learned by pairing independently sampled parts of journeys.

**How many travellers suffice?** [`Pair411.diagonal`](../papers/relay-2026-12-30/Draft-R411/Pair.lean#L10) derives a scalar inequality from the two-traveller rule. [`Pair411.halfCount`](../papers/relay-2026-12-30/Draft-R411/Pair.lean#L42) verifies the integer rounding step. The classification and the sharp cutoff of 51 travellers at a known total of 100 are [written arguments](../papers/relay-2026-12-30/Draft-R411/README.md). The cutoff still requires tests of arbitrary finite mixtures.

## Checking the directory

The index checks declarations against axiom queries and saved compiler reports. The [reproduction notes](../papers/relay-2026-12-30/CHECKS.md) explain how to rerun the checks. R366 and R369 have no Lean sources. A zero in the table counts formal declarations only.

## Guides and checks

| Guide | Study | Replay | Named results |
| --- | --- | --- | ---: |
| [R363](../papers/relay-2026-12-30/Where-we-stand-R363.md) | [Where does one observer end and another begin?](../papers/relay-2026-12-30/Draft-R363/README.md) | [Replay](../papers/relay-2026-12-30/R363-replay.txt) | 12 |
| [R364](../papers/relay-2026-12-30/Where-we-stand-R364.md) | [Can one record force an interaction?](../papers/relay-2026-12-30/Draft-R364/README.md) | [Replay](../papers/relay-2026-12-30/R364-replay.txt) | 36 |
| [R365](../papers/relay-2026-12-30/Where-we-stand-R365.md) | [How far can a fresh bit travel?](../papers/relay-2026-12-30/Draft-R365/README.md) | [Replay](../papers/relay-2026-12-30/R365-replay.txt) | 31 |
| [R366](../papers/relay-2026-12-30/Where-we-stand-R366.md) | [What can two observers discover about what lies between them?](../papers/relay-2026-12-30/Draft-R366/README.md) | [Replay](../papers/relay-2026-12-30/R366-replay.txt) | 0 |
| [R367](../papers/relay-2026-12-30/Where-we-stand-R367.md) | [The world beyond one switch](../papers/relay-2026-12-30/Draft-R367/README.md) | [Replay](../papers/relay-2026-12-30/R367-replay.txt) | 23 |
| [R368](../papers/relay-2026-12-30/Where-we-stand-R368.md) | [Learning from one detector](../papers/relay-2026-12-30/Draft-R368/README.md) | [Replay](../papers/relay-2026-12-30/R368-replay.txt) | 22 |
| [R369](../papers/relay-2026-12-30/Where-we-stand-R369.md) | [Whose clock is it?](../papers/relay-2026-12-30/Draft-R369/README.md) | [Replay](../papers/relay-2026-12-30/R369-replay.txt) | 0 |
| [R370](../papers/relay-2026-12-30/Where-we-stand-R370.md) | [Where does the detector begin?](../papers/relay-2026-12-30/Draft-R370/README.md) | [Replay](../papers/relay-2026-12-30/R370-replay.txt) | 34 |
| [R371](../papers/relay-2026-12-30/Where-we-stand-R371.md) | [What can distant clocks weigh?](../papers/relay-2026-12-30/Draft-R371/README.md) | [Replay](../papers/relay-2026-12-30/R371-replay.txt) | 48 |
| [R372](../papers/relay-2026-12-30/Where-we-stand-R372.md) | [What can one inventory reveal?](../papers/relay-2026-12-30/Draft-R372/README.md) | [Replay](../papers/relay-2026-12-30/R372-replay.txt) | 43 |
| [R373](../papers/relay-2026-12-30/Where-we-stand-R373.md) | [How many clocks does matter need?](../papers/relay-2026-12-30/Draft-R373/README.md) | [Replay](../papers/relay-2026-12-30/R373-replay.txt) | 33 |
| [R374](../papers/relay-2026-12-30/Where-we-stand-R374.md) | [What can separate observers miss?](../papers/relay-2026-12-30/Draft-R374/README.md) | [Replay](../papers/relay-2026-12-30/R374-replay.txt) | 26 |
| [R375](../papers/relay-2026-12-30/Where-we-stand-R375.md) | [What can one detector establish?](../papers/relay-2026-12-30/Draft-R375/README.md) | [Replay](../papers/relay-2026-12-30/R375-replay.txt) | 82 |
| [R376](../papers/relay-2026-12-30/Where-we-stand-R376.md) | [What can a clock tell us about itself?](../papers/relay-2026-12-30/Draft-R376/README.md) | [Replay](../papers/relay-2026-12-30/R376-replay.txt) | 30 |
| [R377](../papers/relay-2026-12-30/Where-we-stand-R377.md) | [Can a memory reveal an arrow of time?](../papers/relay-2026-12-30/Draft-R377/README.md) | [Replay](../papers/relay-2026-12-30/R377-replay.txt) | 22 |
| [R378](../papers/relay-2026-12-30/Where-we-stand-R378.md) | [What must a memory forget?](../papers/relay-2026-12-30/Draft-R378/README.md) | [Replay](../papers/relay-2026-12-30/R378-replay.txt) | 27 |
| [R379](../papers/relay-2026-12-30/Where-we-stand-R379.md) | [Can one observer ask the same question of every device?](../papers/relay-2026-12-30/Draft-R379/README.md) | [Replay](../papers/relay-2026-12-30/R379-replay.txt) | 12 |
| [R380](../papers/relay-2026-12-30/Where-we-stand-R380.md) | [Can a finite device hide its memory?](../papers/relay-2026-12-30/Draft-R380/README.md) | [Replay](../papers/relay-2026-12-30/R380-replay.txt) | 22 |
| [R381](../papers/relay-2026-12-30/Where-we-stand-R381.md) | [A change here, a reading far away](../papers/relay-2026-12-30/Draft-R381/README.md) | [Replay](../papers/relay-2026-12-30/R381-replay.txt) | 15 |
| [R382](../papers/relay-2026-12-30/Where-we-stand-R382.md) | [What a clock can miss](../papers/relay-2026-12-30/Draft-R382/README.md) | [Replay](../papers/relay-2026-12-30/R382-replay.txt) | 18 |
| [R383](../papers/relay-2026-12-30/Where-we-stand-R383.md) | [How a closed system leaves a record](../papers/relay-2026-12-30/Draft-R383/README.md) | [Replay](../papers/relay-2026-12-30/R383-replay.txt) | 20 |
| [R384](../papers/relay-2026-12-30/Where-we-stand-R384.md) | [The cost of access across different preparations](../papers/relay-2026-12-30/Draft-R384/README.md) | [Replay](../papers/relay-2026-12-30/R384-replay.txt) | 4 |
| [R385](../papers/relay-2026-12-30/Where-we-stand-R385.md) | [One answer in one place](../papers/relay-2026-12-30/Draft-R385/README.md) | [Replay](../papers/relay-2026-12-30/R385-replay.txt) | 5 |
| [R386](../papers/relay-2026-12-30/Where-we-stand-R386.md) | [One trigger, a local record and the price of preparing a world](../papers/relay-2026-12-30/Draft-R386/README.md) | [Replay](../papers/relay-2026-12-30/R386-replay.txt) | 16 |
| [R387](../papers/relay-2026-12-30/Where-we-stand-R387.md) | [What can a bounded observer infer about the order of events?](../papers/relay-2026-12-30/Draft-R387/README.md) | [Replay](../papers/relay-2026-12-30/R387-replay.txt) | 18 |
| [R388](../papers/relay-2026-12-30/Where-we-stand-R388.md) | [What can parts of a world learn by exchanging places?](../papers/relay-2026-12-30/Draft-R388/README.md) | [Replay](../papers/relay-2026-12-30/R388-replay.txt) | 16 |
| [R389](../papers/relay-2026-12-30/Where-we-stand-R389.md) | [Can comparisons supply their own clock?](../papers/relay-2026-12-30/Draft-R389/README.md) | [Replay](../papers/relay-2026-12-30/R389-replay.txt) | 24 |
| [R390](../papers/relay-2026-12-30/Where-we-stand-R390.md) | [What can an observer discover from one end?](../papers/relay-2026-12-30/Draft-R390/README.md) | [Replay](../papers/relay-2026-12-30/R390-replay.txt) | 10 |
| [R391](../papers/relay-2026-12-30/Where-we-stand-R391.md) | [When can measurements identify the parts of a world?](../papers/relay-2026-12-30/Draft-R391/README.md) | [Replay](../papers/relay-2026-12-30/R391-replay.txt) | 9 |
| [R392](../papers/relay-2026-12-30/Where-we-stand-R392.md) | [What can a bounded observer afford to measure?](../papers/relay-2026-12-30/Draft-R392/README.md) | [Replay](../papers/relay-2026-12-30/R392-replay.txt) | 16 |
| [R393](../papers/relay-2026-12-30/Where-we-stand-R393.md) | [How much of a law can a bounded observer test?](../papers/relay-2026-12-30/Draft-R393/README.md) | [Replay](../papers/relay-2026-12-30/R393-replay.txt) | 22 |
| [R394](../papers/relay-2026-12-30/Where-we-stand-R394.md) | [What an observer can learn with a fixed number of contacts](../papers/relay-2026-12-30/Draft-R394/README.md) | [Replay](../papers/relay-2026-12-30/R394-replay.txt) | 15 |
| [R395](../papers/relay-2026-12-30/Where-we-stand-R395.md) | [The record after the source is gone](../papers/relay-2026-12-30/Draft-R395/README.md) | [Replay](../papers/relay-2026-12-30/R395-replay.txt) | 5 |
| [R396](../papers/relay-2026-12-30/Where-we-stand-R396.md) | [What can a device tell us about its own parts?](../papers/relay-2026-12-30/Draft-R396/README.md) | [Replay](../papers/relay-2026-12-30/R396-replay.txt) | 88 |
| [R397](../papers/relay-2026-12-30/Where-we-stand-R397.md) | [From two questions to a law for a whole network](../papers/relay-2026-12-30/Draft-R397/README.md) | [Replay](../papers/relay-2026-12-30/R397-replay.txt) | 151 |
| [R398](../papers/relay-2026-12-30/Where-we-stand-R398.md) | [What a record forces and what it leaves undecided](../papers/relay-2026-12-30/Draft-R398/README.md) | [Replay](../papers/relay-2026-12-30/R398-replay.txt) | 27 |
| [R399](../papers/relay-2026-12-30/Where-we-stand-R399.md) | [Can the observer tell whether a message got through?](../papers/relay-2026-12-30/Draft-R399/README.md) | [Replay](../papers/relay-2026-12-30/R399-replay.txt) | 13 |
| [R400](../papers/relay-2026-12-30/Where-we-stand-R400.md) | [One bit before the first message](../papers/relay-2026-12-30/Draft-R400/README.md) | [Replay](../papers/relay-2026-12-30/R400-replay.txt) | 13 |
| [R401](../papers/relay-2026-12-30/Where-we-stand-R401.md) | [Between the ticks](../papers/relay-2026-12-30/Draft-R401/README.md) | [Replay](../papers/relay-2026-12-30/R401-replay.txt) | 16 |
| [R402](../papers/relay-2026-12-30/Where-we-stand-R402.md) | [When two clocks have to agree](../papers/relay-2026-12-30/Draft-R402/README.md) | [Replay](../papers/relay-2026-12-30/R402-replay.txt) | 18 |
| [R403](../papers/relay-2026-12-30/Where-we-stand-R403.md) | [What an unread clock can remember](../papers/relay-2026-12-30/Draft-R403/README.md) | [Replay](../papers/relay-2026-12-30/R403-replay.txt) | 22 |
| [R404](../papers/relay-2026-12-30/Where-we-stand-R404.md) | [What can an observer establish about unseen memory?](../papers/relay-2026-12-30/Draft-R404/README.md) | [Replay](../papers/relay-2026-12-30/R404-replay.txt) | 29 |
| [R405](../papers/relay-2026-12-30/Where-we-stand-R405.md) | [Where do the inputs go?](../papers/relay-2026-12-30/Draft-R405/README.md) | [Replay](../papers/relay-2026-12-30/R405-replay.txt) | 22 |
| [R406](../papers/relay-2026-12-30/Where-we-stand-R406.md) | [What must a device keep to give a record back?](../papers/relay-2026-12-30/Draft-R406/README.md) | [Replay](../papers/relay-2026-12-30/R406-replay.txt) | 12 |
| [R407](../papers/relay-2026-12-30/Where-we-stand-R407.md) | [How many readings reveal quantum memory?](../papers/relay-2026-12-30/Draft-R407/README.md) | [Replay](../papers/relay-2026-12-30/R407-replay.txt) | 10 |
| [R408](../papers/relay-2026-12-30/Where-we-stand-R408.md) | [When can a finite test settle every shorter comparison?](../papers/relay-2026-12-30/Draft-R408/README.md) | [Replay](../papers/relay-2026-12-30/R408-replay.txt) | 7 |
| [R409](../papers/relay-2026-12-30/Where-we-stand-R409.md) | [Can random visits catch a hidden event?](../papers/relay-2026-12-30/Draft-R409/README.md) | [Replay](../papers/relay-2026-12-30/R409-replay.txt) | 4 |
| [R410](../papers/relay-2026-12-30/Where-we-stand-R410.md) | [Can four journeys answer a question that random visits miss?](../papers/relay-2026-12-30/Draft-R410/README.md) | [Replay](../papers/relay-2026-12-30/R410-replay.txt) | 7 |
| [R411](../papers/relay-2026-12-30/Where-we-stand-R411.md) | [How many travellers does the law really need?](../papers/relay-2026-12-30/Draft-R411/README.md) | [Replay](../papers/relay-2026-12-30/R411-replay.txt) | 4 |

## Lean sources

**137 sources · 1,159 theorems and lemmas**

| Module | Purpose | Named results |
| --- | --- | ---: |
| [Draft-R363.LightBound](#draft-r363lightbound) | Where does one observer end and another begin? | 2 |
| [Draft-R363.Split](#draft-r363split) | Where does one observer end and another begin? | 10 |
| [Draft-R364.Action](#draft-r364action) | Can one record force an interaction? | 11 |
| [Draft-R364.Cycle](#draft-r364cycle) | Can one record force an interaction? | 15 |
| [Draft-R364.Exchange](#draft-r364exchange) | Can one record force an interaction? | 10 |
| [Draft-R365.Links](#draft-r365links) | How far can a fresh bit travel? | 3 |
| [Draft-R365.Path](#draft-r365path) | How far can a fresh bit travel? | 13 |
| [Draft-R365.Refine](#draft-r365refine) | How far can a fresh bit travel? | 6 |
| [Draft-R365.Send](#draft-r365send) | How far can a fresh bit travel? | 9 |
| [Draft-R367.Island](#draft-r367island) | The world beyond one switch | 11 |
| [Draft-R367.Mixed](#draft-r367mixed) | The world beyond one switch | 7 |
| [Draft-R367.Ratio](#draft-r367ratio) | The world beyond one switch | 5 |
| [Draft-R368.Locks](#draft-r368locks) | Learning from one detector | 11 |
| [Draft-R368.Reciprocal](#draft-r368reciprocal) | Learning from one detector | 11 |
| [Draft-R370.Patterns](#draft-r370patterns) | R370 · Where does the detector begin? | 13 |
| [Draft-R370.Sectors](#draft-r370sectors) | R370 · Where does the detector begin? | 7 |
| [Draft-R370.Sidebands](#draft-r370sidebands) | R370 · Where does the detector begin? | 14 |
| [Draft-R371.Blind](#draft-r371blind) | R371 · What can distant clocks weigh? | 15 |
| [Draft-R371.Capacity](#draft-r371capacity) | R371 · What can distant clocks weigh? | 16 |
| [Draft-R371.Reciprocal](#draft-r371reciprocal) | R371 · What can distant clocks weigh? | 17 |
| [Draft-R372.Order](#draft-r372order) | R372 · What can one inventory reveal? | 13 |
| [Draft-R372.Slice](#draft-r372slice) | R372 · What can one inventory reveal? | 9 |
| [Draft-R372.Still](#draft-r372still) | R372 · What can one inventory reveal? | 21 |
| [Draft-R373.LawPair](#draft-r373lawpair) | R373 · How many clocks does matter need? | 14 |
| [Draft-R373.Thermal](#draft-r373thermal) | R373 · How many clocks does matter need? | 19 |
| [Draft-R374.Pencil](#draft-r374pencil) | R374 · What can separate observers miss? | 15 |
| [Draft-R374.Slice](#draft-r374slice) | R374 · What can separate observers miss? | 11 |
| [Draft-R375.Bell](#draft-r375bell) | R375 · What can one detector establish? | 12 |
| [Draft-R375.Bound](#draft-r375bound) | R375 · What can one detector establish? | 12 |
| [Draft-R375.Loss](#draft-r375loss) | R375 · What can one detector establish? | 14 |
| [Draft-R375.Orbit](#draft-r375orbit) | R375 · What can one detector establish? | 14 |
| [Draft-R375.Rigid](#draft-r375rigid) | R375 · What can one detector establish? | 9 |
| [Draft-R375.Spin](#draft-r375spin) | R375 · What can one detector establish? | 21 |
| [Draft-R376.Force](#draft-r376force) | R376 · What can a clock tell us about itself? | 21 |
| [Draft-R376.Squares](#draft-r376squares) | R376 · What can a clock tell us about itself? | 9 |
| [Draft-R377.Arrow](#draft-r377arrow) | Can a memory reveal an arrow of time? | 4 |
| [Draft-R377.Gain](#draft-r377gain) | Can a memory reveal an arrow of time? | 7 |
| [Draft-R377.Tail](#draft-r377tail) | Can a memory reveal an arrow of time? | 11 |
| [Draft-R378.Bridge](#draft-r378bridge) | What must a memory forget? | 6 |
| [Draft-R378.Fidelity](#draft-r378fidelity) | What must a memory forget? | 5 |
| [Draft-R378.Parity](#draft-r378parity) | What must a memory forget? | 5 |
| [Draft-R378.Speed](#draft-r378speed) | What must a memory forget? | 8 |
| [Draft-R378.Wait](#draft-r378wait) | What must a memory forget? | 3 |
| [Draft-R379.Cycle](#draft-r379cycle) | Can one observer ask the same question of every device? | 3 |
| [Draft-R379.Order](#draft-r379order) | Can one observer ask the same question of every device? | 5 |
| [Draft-R379.Reset](#draft-r379reset) | Can one observer ask the same question of every device? | 4 |
| [Draft-R380.Frame](#draft-r380frame) | Can a finite device hide its memory? | 22 |
| [Draft-R381.Delay](#draft-r381delay) | A change here, a reading far away | 5 |
| [Draft-R381.Signal](#draft-r381signal) | A change here, a reading far away | 10 |
| [Draft-R382.Budget](#draft-r382budget) | What a clock can miss | 4 |
| [Draft-R382.Layers](#draft-r382layers) | What a clock can miss | 5 |
| [Draft-R382.Onset](#draft-r382onset) | What a clock can miss | 9 |
| [Draft-R383.Phase](#draft-r383phase) | How a closed system leaves a record | 5 |
| [Draft-R383.Reader](#draft-r383reader) | How a closed system leaves a record | 8 |
| [Draft-R383.Turn](#draft-r383turn) | How a closed system leaves a record | 2 |
| [Draft-R383.Volume](#draft-r383volume) | How a closed system leaves a record | 5 |
| [Draft-R384.Scale](#draft-r384scale) | The cost of access across different preparations | 4 |
| [Draft-R385.Local](#draft-r385local) | One answer in one place | 5 |
| [Draft-R386.Corner](#draft-r386corner) | One trigger, a local record and the price of preparing a world | 5 |
| [Draft-R386.Count](#draft-r386count) | One trigger, a local record and the price of preparing a world | 6 |
| [Draft-R386.Growth](#draft-r386growth) | One trigger, a local record and the price of preparing a world | 5 |
| [Draft-R387.Diamonds](#draft-r387diamonds) | What can a bounded observer infer about the order of events? | 5 |
| [Draft-R387.Records](#draft-r387records) | What can a bounded observer infer about the order of events? | 6 |
| [Draft-R387.Routes](#draft-r387routes) | What can a bounded observer infer about the order of events? | 6 |
| [Draft-R387.Shape](#draft-r387shape) | What can a bounded observer infer about the order of events? | 1 |
| [Draft-R388.Orbit](#draft-r388orbit) | What can parts of a world learn by exchanging places? | 5 |
| [Draft-R388.Score](#draft-r388score) | What can parts of a world learn by exchanging places? | 7 |
| [Draft-R388.Shared](#draft-r388shared) | What can parts of a world learn by exchanging places? | 4 |
| [Draft-R389.All](#draft-r389all) | R389 · Can comparisons supply their own clock? | 3 |
| [Draft-R389.Derive](#draft-r389derive) | R389 · Can comparisons supply their own clock? | 4 |
| [Draft-R389.Pack](#draft-r389pack) | R389 · Can comparisons supply their own clock? | 9 |
| [Draft-R389.Time](#draft-r389time) | R389 · Can comparisons supply their own clock? | 8 |
| [Draft-R390.Lag](#draft-r390lag) | R390 · What can an observer discover from one end? | 4 |
| [Draft-R390.Record](#draft-r390record) | R390 · What can an observer discover from one end? | 6 |
| [Draft-R391.Orientation](#draft-r391orientation) | R391 · When can measurements identify the parts of a world? | 6 |
| [Draft-R391.Window](#draft-r391window) | R391 · When can measurements identify the parts of a world? | 3 |
| [Draft-R392.Network](#draft-r392network) | R392 · What can a bounded observer afford to measure? | 5 |
| [Draft-R392.Price](#draft-r392price) | R392 · What can a bounded observer afford to measure? | 5 |
| [Draft-R392.Tail](#draft-r392tail) | R392 · What can a bounded observer afford to measure? | 6 |
| [Draft-R393.Access](#draft-r393access) | R393 · How much of a law can a bounded observer test? | 5 |
| [Draft-R393.Challenge](#draft-r393challenge) | R393 · How much of a law can a bounded observer test? | 5 |
| [Draft-R393.Layers](#draft-r393layers) | R393 · How much of a law can a bounded observer test? | 5 |
| [Draft-R393.Pointer](#draft-r393pointer) | R393 · How much of a law can a bounded observer test? | 7 |
| [Draft-R394.Pairs](#draft-r394pairs) | What an observer can learn with a fixed number of contacts | 6 |
| [Draft-R394.Rank](#draft-r394rank) | What an observer can learn with a fixed number of contacts | 9 |
| [Draft-R395.Memory](#draft-r395memory) | The record after the source is gone | 5 |
| [Draft-R396.Contact](#draft-r396contact) | What can a device tell us about its own parts? | 12 |
| [Draft-R396.Controls](#draft-r396controls) | What can a device tell us about its own parts? | 28 |
| [Draft-R396.Delays](#draft-r396delays) | What can a device tell us about its own parts? | 13 |
| [Draft-R396.Fields](#draft-r396fields) | What can a device tell us about its own parts? | 8 |
| [Draft-R396.Fringes](#draft-r396fringes) | What can a device tell us about its own parts? | 23 |
| [Draft-R396.SpeedTest](#draft-r396speedtest) | What can a device tell us about its own parts? | 4 |
| [Draft-R397.Algebra](#draft-r397algebra) | From two questions to a law for a whole network | 18 |
| [Draft-R397.Center](#draft-r397center) | From two questions to a law for a whole network | 18 |
| [Draft-R397.Joint](#draft-r397joint) | From two questions to a law for a whole network | 25 |
| [Draft-R397.Meter](#draft-r397meter) | From two questions to a law for a whole network | 26 |
| [Draft-R397.Network](#draft-r397network) | From two questions to a law for a whole network | 33 |
| [Draft-R397.Order](#draft-r397order) | From two questions to a law for a whole network | 7 |
| [Draft-R397.Witness](#draft-r397witness) | From two questions to a law for a whole network | 24 |
| [Draft-R398.Challenge](#draft-r398challenge) | What a record forces and what it leaves undecided | 12 |
| [Draft-R398.Stay](#draft-r398stay) | What a record forces and what it leaves undecided | 8 |
| [Draft-R398.Steps](#draft-r398steps) | What a record forces and what it leaves undecided | 7 |
| [Draft-R399.Gap](#draft-r399gap) | Can the observer tell whether a message got through? | 5 |
| [Draft-R399.Local](#draft-r399local) | Can the observer tell whether a message got through? | 5 |
| [Draft-R399.Twice](#draft-r399twice) | Can the observer tell whether a message got through? | 3 |
| [Draft-R400.Cost](#draft-r400cost) | One bit before the first message | 6 |
| [Draft-R400.Grade](#draft-r400grade) | One bit before the first message | 3 |
| [Draft-R400.Records](#draft-r400records) | One bit before the first message | 4 |
| [Draft-R401.Budget](#draft-r401budget) | Between the ticks | 4 |
| [Draft-R401.Dual](#draft-r401dual) | Between the ticks | 3 |
| [Draft-R401.Loss](#draft-r401loss) | Between the ticks | 4 |
| [Draft-R401.Return](#draft-r401return) | Between the ticks | 5 |
| [Draft-R402.Cause](#draft-r402cause) | When two clocks have to agree | 3 |
| [Draft-R402.Echo](#draft-r402echo) | When two clocks have to agree | 4 |
| [Draft-R402.Joint](#draft-r402joint) | When two clocks have to agree | 5 |
| [Draft-R402.Orbit](#draft-r402orbit) | When two clocks have to agree | 6 |
| [Draft-R403.History](#draft-r403history) | What an unread clock can remember | 4 |
| [Draft-R403.Loops](#draft-r403loops) | What an unread clock can remember | 9 |
| [Draft-R403.Spin](#draft-r403spin) | What an unread clock can remember | 5 |
| [Draft-R403.Stop](#draft-r403stop) | What an unread clock can remember | 4 |
| [Draft-R404.Arc](#draft-r404arc) | What can an observer establish about unseen memory? | 6 |
| [Draft-R404.Four](#draft-r404four) | What can an observer establish about unseen memory? | 5 |
| [Draft-R404.Hidden](#draft-r404hidden) | What can an observer establish about unseen memory? | 5 |
| [Draft-R404.Ledger](#draft-r404ledger) | What can an observer establish about unseen memory? | 5 |
| [Draft-R404.Port](#draft-r404port) | What can an observer establish about unseen memory? | 4 |
| [Draft-R404.Site](#draft-r404site) | What can an observer establish about unseen memory? | 4 |
| [Draft-R405.Frame](#draft-r405frame) | Where do the inputs go? | 8 |
| [Draft-R405.Release](#draft-r405release) | Where do the inputs go? | 5 |
| [Draft-R405.Root](#draft-r405root) | Where do the inputs go? | 9 |
| [Draft-R406.Recovery](#draft-r406recovery) | What must a device keep to give a record back? | 6 |
| [Draft-R406.Words](#draft-r406words) | What must a device keep to give a record back? | 6 |
| [Draft-R407.Four](#draft-r407four) | How many readings reveal quantum memory? | 4 |
| [Draft-R407.Threshold](#draft-r407threshold) | How many readings reveal quantum memory? | 6 |
| [Draft-R408.Reserve](#draft-r408reserve) | When can a finite test settle every shorter comparison? | 7 |
| [Draft-R409.Lag](#draft-r409lag) | Finite contact and averaging inequalities for visits at uncertain times | 4 |
| [Draft-R410.Routes](#draft-r410routes) | A fourth-moment bound on a finite table of returns from the exchange law | 7 |
| [Draft-R411.Pair](#draft-r411pair) | A two-traveller inequality, a dimension estimate and arithmetic for the cutoff | 4 |

## Draft-R363.LightBound

[Open `papers/relay-2026-12-30/Draft-R363/LightBound.lean`](../papers/relay-2026-12-30/Draft-R363/LightBound.lean) · 29 lines · [Study](../papers/relay-2026-12-30/Draft-R363/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R363/LightBound-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`LightBound363.mass_sq`](../papers/relay-2026-12-30/Draft-R363/LightBound.lean#L7) | — | — |
| [`LightBound363.sixth`](../papers/relay-2026-12-30/Draft-R363/LightBound.lean#L15) | — | — |

## Draft-R363.Split

[Open `papers/relay-2026-12-30/Draft-R363/Split.lean`](../papers/relay-2026-12-30/Draft-R363/Split.lean) · 126 lines · [Study](../papers/relay-2026-12-30/Draft-R363/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R363/Split-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Split363.minors_of_split`](../papers/relay-2026-12-30/Draft-R363/Split.lean#L18) | — | — |
| [`Split363.content_scale`](../papers/relay-2026-12-30/Draft-R363/Split.lean#L28) | — | — |
| [`Split363.content_pos`](../papers/relay-2026-12-30/Draft-R363/Split.lean#L32) | — | — |
| [`Split363.decompose`](../papers/relay-2026-12-30/Draft-R363/Split.lean#L37) | — | — |
| [`Split363.primitive_content`](../papers/relay-2026-12-30/Draft-R363/Split.lean#L40) | — | — |
| [`Split363.canonical`](../papers/relay-2026-12-30/Draft-R363/Split.lean#L45) | — | — |
| [`Split363.split_iff_pivot`](../papers/relay-2026-12-30/Draft-R363/Split.lean#L55) | — | — |
| [`Split363.split_iff_minors`](../papers/relay-2026-12-30/Draft-R363/Split.lean#L67) | — | — |
| [`Split363.classify`](../papers/relay-2026-12-30/Draft-R363/Split.lean#L76) | — | — |
| [`Split363.possible_content`](../papers/relay-2026-12-30/Draft-R363/Split.lean#L96) | — | — |

## Draft-R364.Action

[Open `papers/relay-2026-12-30/Draft-R364/Action.lean`](../papers/relay-2026-12-30/Draft-R364/Action.lean) · 228 lines · [Study](../papers/relay-2026-12-30/Draft-R364/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R364/Action-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Action364.b_sine`](../papers/relay-2026-12-30/Draft-R364/Action.lean#L18) | — | — |
| [`Action364.reduce`](../papers/relay-2026-12-30/Draft-R364/Action.lean#L29) | The two deficits may always be reduced to sum exactly to π/2 − 2q. | — |
| [`Action364.product_cap`](../papers/relay-2026-12-30/Draft-R364/Action.lean#L58) | — | — |
| [`Action364.simple`](../papers/relay-2026-12-30/Draft-R364/Action.lean#L67) | — | — |
| [`Action364.right_optimum`](../papers/relay-2026-12-30/Draft-R364/Action.lean#L84) | At the midpoint the exact right optimum is the eighth power. | — |
| [`Action364.balance_exists`](../papers/relay-2026-12-30/Draft-R364/Action.lean#L109) | — | — |
| [`Action364.weighted`](../papers/relay-2026-12-30/Draft-R364/Action.lean#L136) | — | — |
| [`Action364.left_bound`](../papers/relay-2026-12-30/Draft-R364/Action.lean#L142) | — | — |
| [`Action364.left_optimum`](../papers/relay-2026-12-30/Draft-R364/Action.lean#L170) | — | — |
| [`Action364.rotation`](../papers/relay-2026-12-30/Draft-R364/Action.lean#L186) | The maximizing left rotation has an elementary closed form. | — |
| [`Action364.zero_action`](../papers/relay-2026-12-30/Draft-R364/Action.lean#L198) | At zero action the exact simultaneous upper bound is attained on the left. | — |

## Draft-R364.Cycle

[Open `papers/relay-2026-12-30/Draft-R364/Cycle.lean`](../papers/relay-2026-12-30/Draft-R364/Cycle.lean) · 220 lines · [Study](../papers/relay-2026-12-30/Draft-R364/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R364/Cycle-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Cycle364.budget`](../papers/relay-2026-12-30/Draft-R364/Cycle.lean#L16) | Equal-weight AM-GM with a total budget, for any positive number of visits. | — |
| [`Cycle364.capacity_sum`](../papers/relay-2026-12-30/Draft-R364/Cycle.lean#L38) | — | — |
| [`Cycle364.probability_le_capacity`](../papers/relay-2026-12-30/Draft-R364/Cycle.lean#L48) | — | — |
| [`Cycle364.distinct_budget`](../papers/relay-2026-12-30/Draft-R364/Cycle.lean#L62) | Distinct required successors spend the same m-column budget just once. | — |
| [`Cycle364.instrument_lap`](../papers/relay-2026-12-30/Draft-R364/Cycle.lean#L72) | — | — |
| [`Cycle364.two`](../papers/relay-2026-12-30/Draft-R364/Cycle.lean#L85) | — | — |
| [`Cycle364.three`](../papers/relay-2026-12-30/Draft-R364/Cycle.lean#L91) | — | — |
| [`Cycle364.iterate`](../papers/relay-2026-12-30/Draft-R364/Cycle.lean#L98) | Prefix survival mass may include the probability of a training branch. | — |
| [`Cycle364.twelve_two`](../papers/relay-2026-12-30/Draft-R364/Cycle.lean#L110) | — | — |
| [`Cycle364.twelve`](../papers/relay-2026-12-30/Draft-R364/Cycle.lean#L118) | — | — |
| [`Cycle364.mixed_capacity`](../papers/relay-2026-12-30/Draft-R364/Cycle.lean#L132) | The reported probability may arise from any mixture of unit vectors. | — |
| [`Cycle364.campaign`](../papers/relay-2026-12-30/Draft-R364/Cycle.lean#L149) | A fixed successor map and instrument, with arbitrary conditional mixtures. S k is the mass still matching the target after k laps. The step hypothesis keeps only the n selected transitions in the chain rule. | — |
| [`Cycle364.perturbed`](../papers/relay-2026-12-30/Draft-R364/Cycle.lean#L170) | Additive excess over the respective capacities is charged once per lap. The error allowance can vary by visit and only the total e matters. | — |
| [`Cycle364.shortfall`](../papers/relay-2026-12-30/Draft-R364/Cycle.lean#L186) | If one to three visits are required, any positive shortfall in the available dimension gives the common one-lap bound. | — |
| [`Cycle364.trained_twelve`](../papers/relay-2026-12-30/Draft-R364/Cycle.lean#L192) | A target may depend on training. Bound each branch relative to its own initial mass, then sum. There is no factor for the number of targets. | — |

## Draft-R364.Exchange

[Open `papers/relay-2026-12-30/Draft-R364/Exchange.lean`](../papers/relay-2026-12-30/Draft-R364/Exchange.lean) · 154 lines · [Study](../papers/relay-2026-12-30/Draft-R364/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R364/Exchange-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Exchange364.single`](../papers/relay-2026-12-30/Draft-R364/Exchange.lean#L13) | — | — |
| [`Exchange364.positive`](../papers/relay-2026-12-30/Draft-R364/Exchange.lean#L18) | — | — |
| [`Exchange364.exchange`](../papers/relay-2026-12-30/Draft-R364/Exchange.lean#L22) | Antisymmetrize two paths. The cross terms weigh their joining. | — |
| [`Exchange364.conserve`](../papers/relay-2026-12-30/Draft-R364/Exchange.lean#L47) | — | — |
| [`Exchange364.capacity`](../papers/relay-2026-12-30/Draft-R364/Exchange.lean#L57) | — | — |
| [`Exchange364.whole`](../papers/relay-2026-12-30/Draft-R364/Exchange.lean#L62) | — | — |
| [`Exchange364.widths`](../papers/relay-2026-12-30/Draft-R364/Exchange.lean#L68) | — | — |
| [`Exchange364.deficit`](../papers/relay-2026-12-30/Draft-R364/Exchange.lean#L80) | — | — |
| [`Exchange364.lap`](../papers/relay-2026-12-30/Draft-R364/Exchange.lean#L90) | — | — |
| [`Exchange364.law_trial`](../papers/relay-2026-12-30/Draft-R364/Exchange.lean#L115) | Direct physical interface in return words. The link from observed outcomes to these ratios is stated as a step inequality for survival probabilities. | — |

## Draft-R365.Links

[Open `papers/relay-2026-12-30/Draft-R365/Links.lean`](../papers/relay-2026-12-30/Draft-R365/Links.lean) · 56 lines · [Study](../papers/relay-2026-12-30/Draft-R365/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R365/Links-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Links365.fresh`](../papers/relay-2026-12-30/Draft-R365/Links.lean#L8) | The compressed writer effect is half identity inside the known sector. Even the expectation of a remote observable factors through the write. | — |
| [`Links365.relay_product`](../papers/relay-2026-12-30/Draft-R365/Links.lean#L25) | — | — |
| [`Links365.layers`](../papers/relay-2026-12-30/Draft-R365/Links.lean#L38) | — | — |

## Draft-R365.Path

[Open `papers/relay-2026-12-30/Draft-R365/Path.lean`](../papers/relay-2026-12-30/Draft-R365/Path.lean) · 223 lines · [Study](../papers/relay-2026-12-30/Draft-R365/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R365/Path-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Relay365.supporting_plane`](../papers/relay-2026-12-30/Draft-R365/Path.lean#L20) | The unit ball lies below the tangent plane at the reference point. | — |
| [`Relay365.cancellation`](../papers/relay-2026-12-30/Draft-R365/Path.lean#L27) | In the integral construction k = c / D². The homogeneous identity a p + b r = k D avoids any division at a zero of D. | — |
| [`Relay365.derivative_nonpos`](../papers/relay-2026-12-30/Draft-R365/Path.lean#L56) | — | — |
| [`Relay365.regular_energy`](../papers/relay-2026-12-30/Draft-R365/Path.lean#L70) | — | — |
| [`Relay365.decreasing`](../papers/relay-2026-12-30/Draft-R365/Path.lean#L79) | The fundamental theorem for absolutely continuous functions handles the null set where the optimized coordinates need not be differentiable. | — |
| [`Relay365.initial_limit`](../papers/relay-2026-12-30/Draft-R365/Path.lean#L92) | A sufficient one-sided boundary condition. The singular weight p may have a simple pole. The two writer coordinates agree to first order. | — |
| [`Relay365.comparison`](../papers/relay-2026-12-30/Draft-R365/Path.lean#L108) | — | — |
| [`Relay365.endpoint`](../papers/relay-2026-12-30/Draft-R365/Path.lean#L121) | Continuity extends the bound to an endpoint where a weight formula may cease to apply. | — |
| [`Relay365.tail_nonnegative`](../papers/relay-2026-12-30/Draft-R365/Path.lean#L131) | — | — |
| [`Relay365.tail_regular`](../papers/relay-2026-12-30/Draft-R365/Path.lean#L135) | — | — |
| [`Relay365.tail_derivative`](../papers/relay-2026-12-30/Draft-R365/Path.lean#L149) | — | — |
| [`Relay365.balance_of_integrals`](../papers/relay-2026-12-30/Draft-R365/Path.lean#L157) | Direct construction of the homogeneous balance from D' and the tail integrals. The terminal normalization is c = b D(T). | — |
| [`Relay365.pole_limit`](../papers/relay-2026-12-30/Draft-R365/Path.lean#L191) | At the origin, positive writer slope of D and a finite limit for r force the correct pole order for p via the balance. | — |

## Draft-R365.Refine

[Open `papers/relay-2026-12-30/Draft-R365/Refine.lean`](../papers/relay-2026-12-30/Draft-R365/Refine.lean) · 83 lines · [Study](../papers/relay-2026-12-30/Draft-R365/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R365/Refine-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Refine365.reducing`](../papers/relay-2026-12-30/Draft-R365/Refine.lean#L8) | — | — |
| [`Refine365.insertion`](../papers/relay-2026-12-30/Draft-R365/Refine.lean#L17) | u evolves up to the inserted reading q. The future endpoint pulled back to that time is f. Exact success before and after insertion makes q at that time compatible with the starting sector p. | — |
| [`Refine365.many`](../papers/relay-2026-12-30/Draft-R365/Refine.lean#L38) | — | — |
| [`Refine365.coarse_divides`](../papers/relay-2026-12-30/Draft-R365/Refine.lean#L44) | — | — |
| [`Refine365.dyadic`](../papers/relay-2026-12-30/Draft-R365/Refine.lean#L48) | — | — |
| [`Refine365.budget`](../papers/relay-2026-12-30/Draft-R365/Refine.lean#L69) | — | — |

## Draft-R365.Send

[Open `papers/relay-2026-12-30/Draft-R365/Send.lean`](../papers/relay-2026-12-30/Draft-R365/Send.lean) · 182 lines · [Study](../papers/relay-2026-12-30/Draft-R365/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R365/Send-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Send365.gap_mem`](../papers/relay-2026-12-30/Draft-R365/Send.lean#L23) | — | — |
| [`Send365.single`](../papers/relay-2026-12-30/Draft-R365/Send.lean#L27) | — | — |
| [`Send365.cos_sq_exp`](../papers/relay-2026-12-30/Draft-R365/Send.lean#L43) | — | — |
| [`Send365.single_exp`](../papers/relay-2026-12-30/Draft-R365/Send.lean#L67) | — | — |
| [`Send365.cosine_product`](../papers/relay-2026-12-30/Draft-R365/Send.lean#L72) | AM-GM and Jensen for any nonnegative gaps in the quarter interval. | — |
| [`Send365.aggregate`](../papers/relay-2026-12-30/Draft-R365/Send.lean#L103) | Conditional probabilities are evaluated along the all-success path. The sum of the expenditures is a hard bound on that path. | — |
| [`Send365.sharp`](../papers/relay-2026-12-30/Draft-R365/Send.lean#L132) | For any split of the budget the scalar assumptions allow equality. This is a scalar witness, without any claim of physical realizability. | — |
| [`Send365.aggregate_exp`](../papers/relay-2026-12-30/Draft-R365/Send.lean#L150) | — | — |
| [`Send365.thirty_two`](../papers/relay-2026-12-30/Draft-R365/Send.lean#L158) | — | — |

## Draft-R367.Island

[Open `papers/relay-2026-12-30/Draft-R367/Island.lean`](../papers/relay-2026-12-30/Draft-R367/Island.lean) · 215 lines · [Study](../papers/relay-2026-12-30/Draft-R367/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R367/Island-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Island367.difference`](../papers/relay-2026-12-30/Draft-R367/Island.lean#L16) | Subtract a multiple of the preceding moment to annihilate a node. | — |
| [`Island367.remove_nodes`](../papers/relay-2026-12-30/Draft-R367/Island.lean#L26) | — | — |
| [`Island367.isolate`](../papers/relay-2026-12-30/Draft-R367/Island.lean#L50) | Only the target's strength has to be unique. Other strengths may coincide and zero is allowed. The first card(s) moments suffice. | — |
| [`Island367.mem_moment_span`](../papers/relay-2026-12-30/Draft-R367/Island.lean#L62) | — | — |
| [`Island367.invariant_isolate`](../papers/relay-2026-12-30/Draft-R367/Island.lean#L70) | A linear rule preserving S generates all moments from their sum. | — |
| [`Island367.double_cross`](../papers/relay-2026-12-30/Draft-R367/Island.lean#L95) | — | — |
| [`Island367.step_site`](../papers/relay-2026-12-30/Draft-R367/Island.lean#L112) | — | — |
| [`Island367.cross_isolate`](../papers/relay-2026-12-30/Draft-R367/Island.lean#L125) | A subspace stable under minus the double bracket with x contains the target site direction if its squared strength is separated from all others. | — |
| [`Island367.flip_square`](../papers/relay-2026-12-30/Draft-R367/Island.lean#L143) | Flipping a single invertible summand while preserving the square forces the complementary commuting sum to vanish. | — |
| [`Island367.central_square_support`](../papers/relay-2026-12-30/Draft-R367/Island.lean#L164) | Abstract Pauli obstruction. At different sites operators commute. Every nonzero site term is invertible and has an invertible local flip that anticommutes with it and commutes with all other terms. | — |
| [`Island367.at_most_one`](../papers/relay-2026-12-30/Draft-R367/Island.lean#L182) | — | — |

## Draft-R367.Mixed

[Open `papers/relay-2026-12-30/Draft-R367/Mixed.lean`](../papers/relay-2026-12-30/Draft-R367/Mixed.lean) · 140 lines · [Study](../papers/relay-2026-12-30/Draft-R367/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R367/Mixed-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Mixed367.image`](../papers/relay-2026-12-30/Draft-R367/Mixed.lean#L26) | — | — |
| [`Mixed367.law_data`](../papers/relay-2026-12-30/Draft-R367/Mixed.lean#L36) | — | — |
| [`Mixed367.one_law_forecast`](../papers/relay-2026-12-30/Draft-R367/Mixed.lean#L53) | Two systems obeying the one law agree on every rotating-frame comparison if a single finite table agrees and its final-idle columns span. | — |
| [`Mixed367.deadline`](../papers/relay-2026-12-30/Draft-R367/Mixed.lean#L71) | — | — |
| [`Mixed367.finite_schedule`](../papers/relay-2026-12-30/Draft-R367/Mixed.lean#L89) | The only timing restriction in the rotating-table result is a left inverse per letter. Physical waiting uses unitary steps. | — |
| [`Mixed367.separate_clock`](../papers/relay-2026-12-30/Draft-R367/Mixed.lean#L110) | — | — |
| [`Mixed367.padded`](../papers/relay-2026-12-30/Draft-R367/Mixed.lean#L124) | — | — |

## Draft-R367.Ratio

[Open `papers/relay-2026-12-30/Draft-R367/Ratio.lean`](../papers/relay-2026-12-30/Draft-R367/Ratio.lean) · 100 lines · [Study](../papers/relay-2026-12-30/Draft-R367/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R367/Ratio-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Ratio367.eliminate`](../papers/relay-2026-12-30/Draft-R367/Ratio.lean#L19) | A nonzero multiple of an independent triple cannot be generated by two integer directions. Here the first direction is forced to vanish. Swapping the directions then eliminates the second. | — |
| [`Ratio367.ratio_unique`](../papers/relay-2026-12-30/Draft-R367/Ratio.lean#L45) | Three matched phases force the same ratio, even with alternative integer lifts at both waits. | — |
| [`Ratio367.irrational_lift`](../papers/relay-2026-12-30/Draft-R367/Ratio.lean#L62) | — | — |
| [`Ratio367.lifts_unique`](../papers/relay-2026-12-30/Draft-R367/Ratio.lean#L74) | — | — |
| [`Ratio367.two_alias`](../papers/relay-2026-12-30/Draft-R367/Ratio.lean#L87) | Two positive phases alone allow two different positive ratios, with integer shifts (1,0) on the first wait and (0,1) on the second. | — |

## Draft-R368.Locks

[Open `papers/relay-2026-12-30/Draft-R368/Locks.lean`](../papers/relay-2026-12-30/Draft-R368/Locks.lean) · 133 lines · [Study](../papers/relay-2026-12-30/Draft-R368/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R368/Locks-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Locks368.cancel_scale`](../papers/relay-2026-12-30/Draft-R368/Locks.lean#L15) | — | — |
| [`Locks368.scalar_involution`](../papers/relay-2026-12-30/Draft-R368/Locks.lean#L21) | — | — |
| [`Locks368.overlap`](../papers/relay-2026-12-30/Draft-R368/Locks.lean#L34) | Once the overlap identity holds, no extra commutation hypothesis is needed in this implication. | — |
| [`Locks368.signed_overlap`](../papers/relay-2026-12-30/Draft-R368/Locks.lean#L40) | — | — |
| [`Locks368.row_scalar`](../papers/relay-2026-12-30/Draft-R368/Locks.lean#L46) | — | — |
| [`Locks368.row_sign`](../papers/relay-2026-12-30/Draft-R368/Locks.lean#L52) | — | — |
| [`Locks368.bracket_signs`](../papers/relay-2026-12-30/Draft-R368/Locks.lean#L59) | Two signs, when moved through a bracket, contribute only their product. | — |
| [`Locks368.bracket_square`](../papers/relay-2026-12-30/Draft-R368/Locks.lean#L68) | The square of the raw commutator. Even the overlap sign K need only square to one. It need not yet be known to be scalar. | — |
| [`Locks368.third_row`](../papers/relay-2026-12-30/Draft-R368/Locks.lean#L92) | If n = xy-yx and Cn occupy a common one-site Pauli space, their anticommutator is scalar. Under the nondegeneracy condition this fixes C to an overall sign. The common-site implication enters as a hypothesis. | — |
| [`Locks368.same_site_pair`](../papers/relay-2026-12-30/Draft-R368/Locks.lean#L103) | Polarization suffices to discharge the common-site scalar premise. | — |
| [`Locks368.third_row_at_site`](../papers/relay-2026-12-30/Draft-R368/Locks.lean#L112) | — | — |

## Draft-R368.Reciprocal

[Open `papers/relay-2026-12-30/Draft-R368/Reciprocal.lean`](../papers/relay-2026-12-30/Draft-R368/Reciprocal.lean) · 186 lines · [Study](../papers/relay-2026-12-30/Draft-R368/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R368/Reciprocal-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Reciprocal368.orbit_gram`](../papers/relay-2026-12-30/Draft-R368/Reciprocal.lean#L38) | — | — |
| [`Reciprocal368.score_residual`](../papers/relay-2026-12-30/Draft-R368/Reciprocal.lean#L53) | — | — |
| [`Reciprocal368.score_inverse`](../papers/relay-2026-12-30/Draft-R368/Reciprocal.lean#L69) | — | — |
| [`Reciprocal368.zero_iff_inverse`](../papers/relay-2026-12-30/Draft-R368/Reciprocal.lean#L74) | — | — |
| [`Reciprocal368.score_same`](../papers/relay-2026-12-30/Draft-R368/Reciprocal.lean#L78) | — | — |
| [`Reciprocal368.transport`](../papers/relay-2026-12-30/Draft-R368/Reciprocal.lean#L88) | No finite dimension, shared Hilbert space, or fixed basis is required. | — |
| [`Reciprocal368.paired_response`](../papers/relay-2026-12-30/Draft-R368/Reciprocal.lean#L97) | Pairing the recovered inverse with any other axis gives the reversed response using only forward cross readings in the competing space. | — |
| [`Reciprocal368.score_error`](../papers/relay-2026-12-30/Draft-R368/Reciprocal.lean#L110) | — | — |
| [`Reciprocal368.transport_error`](../papers/relay-2026-12-30/Draft-R368/Reciprocal.lean#L130) | — | — |
| [`Reciprocal368.paired_error`](../papers/relay-2026-12-30/Draft-R368/Reciprocal.lean#L142) | With an approximate scalar score and a uniform error bound on the autocorrelations, a unit probe inherits a quantitative error bound. The forward cross readings themselves are taken exactly here. | — |
| [`Reciprocal368.calibration`](../papers/relay-2026-12-30/Draft-R368/Reciprocal.lean#L167) | The two observed responses share a scalar t. Their product gain d and nonzero responses identify the squared gains. | — |

## Draft-R370.Patterns

[Open `papers/relay-2026-12-30/Draft-R370/Patterns.lean`](../papers/relay-2026-12-30/Draft-R370/Patterns.lean) · 217 lines · [Study](../papers/relay-2026-12-30/Draft-R370/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R370/Patterns-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Patterns370.copy_exists`](../papers/relay-2026-12-30/Draft-R370/Patterns.lean#L27) | — | — |
| [`Patterns370.pick_inside`](../papers/relay-2026-12-30/Draft-R370/Patterns.lean#L40) | — | — |
| [`Patterns370.pick_injective`](../papers/relay-2026-12-30/Draft-R370/Patterns.lean#L46) | — | — |
| [`Patterns370.lift_size`](../papers/relay-2026-12-30/Draft-R370/Patterns.lean#L55) | — | — |
| [`Patterns370.full_lift`](../papers/relay-2026-12-30/Draft-R370/Patterns.lean#L58) | — | — |
| [`Patterns370.inside_lift`](../papers/relay-2026-12-30/Draft-R370/Patterns.lean#L67) | — | — |
| [`Patterns370.lift_cover`](../papers/relay-2026-12-30/Draft-R370/Patterns.lean#L80) | The lift of an insertion lies in the union of the two smaller lifts. This avoids having to assign values to arbitrary small sets. | — |
| [`Patterns370.find_singleton`](../papers/relay-2026-12-30/Draft-R370/Patterns.lean#L91) | Three-set consistency is used only at the cover step and to pin arbitrary queries to the final singleton intersection. | — |
| [`Patterns370.determination`](../papers/relay-2026-12-30/Draft-R370/Patterns.lean#L112) | Any other point would disagree on S or the selected singleton lift. | — |
| [`Patterns370.singleton_pairs`](../papers/relay-2026-12-30/Draft-R370/Patterns.lean#L132) | The boundary case r = 1 needs only pairs. | — |
| [`Patterns370.majority_pairs`](../papers/relay-2026-12-30/Draft-R370/Patterns.lean#L147) | — | — |
| [`Patterns370.pairs_insufficient`](../papers/relay-2026-12-30/Draft-R370/Patterns.lean#L160) | For every r at least two in the stated range there is an assignment with a yes and consistent pairs, yet no common point. | — |
| [`Patterns370.single_insufficient`](../papers/relay-2026-12-30/Draft-R370/Patterns.lean#L189) | Two different singletons can each receive yes in isolation. | — |

## Draft-R370.Sectors

[Open `papers/relay-2026-12-30/Draft-R370/Sectors.lean`](../papers/relay-2026-12-30/Draft-R370/Sectors.lean) · 119 lines · [Study](../papers/relay-2026-12-30/Draft-R370/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R370/Sectors-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Sectors370.faithful_trace`](../papers/relay-2026-12-30/Draft-R370/Sectors.lean#L15) | — | — |
| [`Sectors370.faithful_sum`](../papers/relay-2026-12-30/Draft-R370/Sectors.lean#L27) | — | — |
| [`Sectors370.projected_square`](../papers/relay-2026-12-30/Draft-R370/Sectors.lean#L35) | — | — |
| [`Sectors370.block_loss`](../papers/relay-2026-12-30/Draft-R370/Sectors.lean#L42) | The hypothesis removes the block QKP. Only the reverse block PKQ can contribute to the loss in Q, where Q = I - P. | — |
| [`Sectors370.total_loss`](../papers/relay-2026-12-30/Draft-R370/Sectors.lean#L68) | — | — |
| [`Sectors370.stationary_trace`](../papers/relay-2026-12-30/Draft-R370/Sectors.lean#L79) | — | — |
| [`Sectors370.invariant_reduces`](../papers/relay-2026-12-30/Draft-R370/Sectors.lean#L94) | A positive definite fixed matrix, without any choice of normalization, turns each invariant support into a reducing support for every Kraus operator. | — |

## Draft-R370.Sidebands

[Open `papers/relay-2026-12-30/Draft-R370/Sidebands.lean`](../papers/relay-2026-12-30/Draft-R370/Sidebands.lean) · 287 lines · [Study](../papers/relay-2026-12-30/Draft-R370/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R370/Sidebands-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Sidebands370.gap`](../papers/relay-2026-12-30/Draft-R370/Sidebands.lean#L23) | The first path has two different nonzero absolute frequencies. | — |
| [`Sidebands370.cancellation`](../papers/relay-2026-12-30/Draft-R370/Sidebands.lean#L32) | No linearity of the readout is needed for the order test. | — |
| [`Sidebands370.obstruction`](../papers/relay-2026-12-30/Draft-R370/Sidebands.lean#L42) | — | — |
| [`Sidebands370.sum_separated`](../papers/relay-2026-12-30/Draft-R370/Sidebands.lean#L49) | Each site can have at most one nonzero squared transition frequency. Cross-site commutation then gives commutation of different absolute bands. | — |
| [`Sidebands370.cubic`](../papers/relay-2026-12-30/Draft-R370/Sidebands.lean#L76) | The raw commutator with a generator of scalar square obeys a cubic. | — |
| [`Sidebands370.active_band`](../papers/relay-2026-12-30/Draft-R370/Sidebands.lean#L99) | — | — |
| [`Sidebands370.local_band`](../papers/relay-2026-12-30/Draft-R370/Sidebands.lean#L112) | On a nonzero active band the eigenpart can be expressed using only the first two commutators. This keeps its support in the original site. | — |
| [`Sidebands370.site_ad`](../papers/relay-2026-12-30/Draft-R370/Sidebands.lean#L141) | — | — |
| [`Sidebands370.site_cubic`](../papers/relay-2026-12-30/Draft-R370/Sidebands.lean#L158) | — | — |
| [`Sidebands370.spectral_commutation`](../papers/relay-2026-12-30/Draft-R370/Sidebands.lean#L170) | Spectral commutation follows from local scalar squares and the two extraction identities. This includes arbitrary coincident site strengths. | — |
| [`Sidebands370.sites_obstruction`](../papers/relay-2026-12-30/Draft-R370/Sidebands.lean#L186) | — | — |
| [`Sidebands370.mixed_support`](../papers/relay-2026-12-30/Draft-R370/Sidebands.lean#L208) | The source and destination have the same positive sign of the f term. Every contributing intermediate state flips this sign and retains one of the two base energies. Degeneracies are allowed. | — |
| [`Sidebands370.first_amplitude`](../papers/relay-2026-12-30/Draft-R370/Sidebands.lean#L234) | The first ordered amplitude is the sum over the entire first intermediate energy sector. Individual paths may still cancel. | — |
| [`Sidebands370.two_order_obstruction`](../papers/relay-2026-12-30/Draft-R370/Sidebands.lean#L250) | A rival need only match the two opposite orderings at one pair to inherit the contradiction. No equality of the full record is needed. | — |

## Draft-R371.Blind

[Open `papers/relay-2026-12-30/Draft-R371/Blind.lean`](../papers/relay-2026-12-30/Draft-R371/Blind.lean) · 234 lines · [Study](../papers/relay-2026-12-30/Draft-R371/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R371/Blind-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Blind371.mean_zero`](../papers/relay-2026-12-30/Draft-R371/Blind.lean#L21) | — | — |
| [`Blind371.center_identity`](../papers/relay-2026-12-30/Draft-R371/Blind.lean#L26) | — | — |
| [`Blind371.path_difference`](../papers/relay-2026-12-30/Draft-R371/Blind.lean#L35) | — | — |
| [`Blind371.poincare`](../papers/relay-2026-12-30/Draft-R371/Blind.lean#L50) | A direct finite Poincare bound via telescoping from the first index. | — |
| [`Blind371.blind_solution`](../papers/relay-2026-12-30/Draft-R371/Blind.lean#L72) | — | — |
| [`Blind371.charge_lower`](../papers/relay-2026-12-30/Draft-R371/Blind.lean#L96) | — | — |
| [`Blind371.stability`](../papers/relay-2026-12-30/Draft-R371/Blind.lean#L114) | Uniform coercivity. The proof yields 9/8, a little above 10/9. | — |
| [`Blind371.requested_margin`](../papers/relay-2026-12-30/Draft-R371/Blind.lean#L129) | — | — |
| [`Blind371.signs`](../papers/relay-2026-12-30/Draft-R371/Blind.lean#L135) | — | — |
| [`Blind371.scaled_sub`](../papers/relay-2026-12-30/Draft-R371/Blind.lean#L138) | — | — |
| [`Blind371.difference_equation`](../papers/relay-2026-12-30/Draft-R371/Blind.lean#L145) | — | — |
| [`Blind371.unique_solution`](../papers/relay-2026-12-30/Draft-R371/Blind.lean#L161) | Any two solutions agree at every index on the path. | — |
| [`Blind371.response`](../papers/relay-2026-12-30/Draft-R371/Blind.lean#L179) | — | — |
| [`Blind371.pointwise`](../papers/relay-2026-12-30/Draft-R371/Blind.lean#L189) | Direct check of the original unscaled pointwise equations for the constant material response. The Laplacian omits missing end neighbors. | — |
| [`Blind371.reduced_positive`](../papers/relay-2026-12-30/Draft-R371/Blind.lean#L201) | The unscaled reduced form G-U² is strictly positive on nonzero path vectors, with U given by the diagonal signs divided by b. | — |

## Draft-R371.Capacity

[Open `papers/relay-2026-12-30/Draft-R371/Capacity.lean`](../papers/relay-2026-12-30/Draft-R371/Capacity.lean) · 242 lines · [Study](../papers/relay-2026-12-30/Draft-R371/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R371/Capacity-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Capacity371.test_source`](../papers/relay-2026-12-30/Draft-R371/Capacity.lean#L43) | The outside of the test has no restrictions on divergence. | — |
| [`Capacity371.push_identity`](../papers/relay-2026-12-30/Draft-R371/Capacity.lean#L55) | — | — |
| [`Capacity371.integration_by_parts`](../papers/relay-2026-12-30/Draft-R371/Capacity.lean#L63) | — | — |
| [`Capacity371.incident_identity`](../papers/relay-2026-12-30/Draft-R371/Capacity.lean#L67) | — | — |
| [`Capacity371.flux_bound`](../papers/relay-2026-12-30/Draft-R371/Capacity.lean#L73) | — | — |
| [`Capacity371.resistance`](../papers/relay-2026-12-30/Draft-R371/Capacity.lean#L86) | — | — |
| [`Capacity371.complete_edge`](../papers/relay-2026-12-30/Draft-R371/Capacity.lean#L103) | The zero denominator case has both endpoints zero. Its term is zero, using the total real division convention in Lean. | — |
| [`Capacity371.sqrt_edge`](../papers/relay-2026-12-30/Draft-R371/Capacity.lean#L112) | — | — |
| [`Capacity371.sharp_bound`](../papers/relay-2026-12-30/Draft-R371/Capacity.lean#L127) | — | — |
| [`Capacity371.edge_to_energy`](../papers/relay-2026-12-30/Draft-R371/Capacity.lean#L139) | — | — |
| [`Capacity371.square_test`](../papers/relay-2026-12-30/Draft-R371/Capacity.lean#L145) | — | — |
| [`Capacity371.test_nonempty`](../papers/relay-2026-12-30/Draft-R371/Capacity.lean#L166) | — | — |
| [`Capacity371.resistance_capacity`](../papers/relay-2026-12-30/Draft-R371/Capacity.lean#L176) | — | — |
| [`Capacity371.source_le_nonlinear`](../papers/relay-2026-12-30/Draft-R371/Capacity.lean#L192) | — | — |
| [`Capacity371.compare_capacities`](../papers/relay-2026-12-30/Draft-R371/Capacity.lean#L200) | — | — |
| [`Capacity371.source_le_capacity`](../papers/relay-2026-12-30/Draft-R371/Capacity.lean#L219) | — | — |

## Draft-R371.Reciprocal

[Open `papers/relay-2026-12-30/Draft-R371/Reciprocal.lean`](../papers/relay-2026-12-30/Draft-R371/Reciprocal.lean) · 216 lines · [Study](../papers/relay-2026-12-30/Draft-R371/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R371/Reciprocal-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Reciprocal371.split_energy`](../papers/relay-2026-12-30/Draft-R371/Reciprocal.lean#L35) | — | — |
| [`Reciprocal371.stability_iff`](../papers/relay-2026-12-30/Draft-R371/Reciprocal.lean#L42) | — | — |
| [`Reciprocal371.label_comparison`](../papers/relay-2026-12-30/Draft-R371/Reciprocal.lean#L51) | The comparison field is free to readjust when the label changes. | — |
| [`Reciprocal371.field_error`](../papers/relay-2026-12-30/Draft-R371/Reciprocal.lean#L57) | — | — |
| [`Reciprocal371.field_optimum`](../papers/relay-2026-12-30/Draft-R371/Reciprocal.lean#L60) | — | — |
| [`Reciprocal371.material_response`](../papers/relay-2026-12-30/Draft-R371/Reciprocal.lean#L65) | — | — |
| [`Reciprocal371.exact_field_response`](../papers/relay-2026-12-30/Draft-R371/Reciprocal.lean#L74) | — | — |
| [`Reciprocal371.equilibrium_response`](../papers/relay-2026-12-30/Draft-R371/Reciprocal.lean#L82) | — | — |
| [`Reciprocal371.approximate_response`](../papers/relay-2026-12-30/Draft-R371/Reciprocal.lean#L87) | Even without an exact field optimum the error is controlled. | — |
| [`Reciprocal371.paired_material`](../papers/relay-2026-12-30/Draft-R371/Reciprocal.lean#L100) | Comparing the two adjusted material competitors removes both net costs. This uses no empty stability and no reference label. | — |
| [`Reciprocal371.monotone_excess`](../papers/relay-2026-12-30/Draft-R371/Reciprocal.lean#L105) | — | — |
| [`Reciprocal371.field_control`](../papers/relay-2026-12-30/Draft-R371/Reciprocal.lean#L122) | The weak equation tested at x and a dual source bound suffice. Off-diagonal symmetry of the forms is unnecessary for this estimate. | — |
| [`Reciprocal371.plateau`](../papers/relay-2026-12-30/Draft-R371/Reciprocal.lean#L137) | The error must concern the effective operator K-S on the chosen test f. The weak source reading p(f) may be positive. | — |
| [`Reciprocal371.controlled_plateau`](../papers/relay-2026-12-30/Draft-R371/Reciprocal.lean#L143) | — | — |
| [`Reciprocal371.material_cross`](../papers/relay-2026-12-30/Draft-R371/Reciprocal.lean#L154) | If the probe approximates K alone, symmetry and the diagonal upper bound on S control the extra cross term, including zero-energy tests. | — |
| [`Reciprocal371.bare_plateau`](../papers/relay-2026-12-30/Draft-R371/Reciprocal.lean#L169) | — | — |
| [`Reciprocal371.shell_witness`](../papers/relay-2026-12-30/Draft-R371/Reciprocal.lean#L181) | If the reading is supported on a finite nonempty shell, at least one shell amplitude has the indicated weighted lower bound. | — |

## Draft-R372.Order

[Open `papers/relay-2026-12-30/Draft-R372/Order.lean`](../papers/relay-2026-12-30/Draft-R372/Order.lean) · 205 lines · [Study](../papers/relay-2026-12-30/Draft-R372/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R372/Order-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Order372.seed_zero`](../papers/relay-2026-12-30/Draft-R372/Order.lean#L25) | An operator that kills the seeds and commutes with H kills the whole generated space. No self-adjointness is required here. | — |
| [`Order372.order_step`](../papers/relay-2026-12-30/Draft-R372/Order.lean#L40) | — | — |
| [`Order372.expansion`](../papers/relay-2026-12-30/Draft-R372/Order.lean#L47) | — | — |
| [`Order372.gain_succ`](../papers/relay-2026-12-30/Draft-R372/Order.lean#L66) | — | — |
| [`Order372.power_bound`](../papers/relay-2026-12-30/Draft-R372/Order.lean#L72) | — | — |
| [`Order372.seed_bound`](../papers/relay-2026-12-30/Draft-R372/Order.lean#L80) | — | — |
| [`Order372.frame_bound`](../papers/relay-2026-12-30/Draft-R372/Order.lean#L103) | — | — |
| [`Order372.outside_kill`](../papers/relay-2026-12-30/Draft-R372/Order.lean#L132) | The weaker range hypothesis P B = B suffices. It implies the adjoint annihilates every exterior seed. | — |
| [`Order372.outside_zero`](../papers/relay-2026-12-30/Draft-R372/Order.lean#L140) | — | — |
| [`Order372.order_unique`](../papers/relay-2026-12-30/Draft-R372/Order.lean#L149) | Two local operators with equal order data must coincide. | — |
| [`Order372.outside_bound`](../papers/relay-2026-12-30/Draft-R372/Order.lean#L162) | — | — |
| [`Order372.order_stability`](../papers/relay-2026-12-30/Draft-R372/Order.lean#L171) | — | — |
| [`Order372.projection_image`](../papers/relay-2026-12-30/Draft-R372/Order.lean#L185) | — | — |

## Draft-R372.Slice

[Open `papers/relay-2026-12-30/Draft-R372/Slice.lean`](../papers/relay-2026-12-30/Draft-R372/Slice.lean) · 140 lines · [Study](../papers/relay-2026-12-30/Draft-R372/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R372/Slice-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Slice372.common`](../papers/relay-2026-12-30/Draft-R372/Slice.lean#L15) | Two positions at most t apart on one side share a position on the other side. | — |
| [`Slice372.constant`](../papers/relay-2026-12-30/Draft-R372/Slice.lean#L21) | — | — |
| [`Slice372.zero_failure`](../papers/relay-2026-12-30/Draft-R372/Slice.lean#L41) | The hypotheses with t = 0 imply h = m. If the ranges have at least two entries, the allowed pairs can carry different values. | — |
| [`Slice372.swap`](../papers/relay-2026-12-30/Draft-R372/Slice.lean#L59) | — | — |
| [`Slice372.short_step`](../papers/relay-2026-12-30/Draft-R372/Slice.lean#L64) | — | — |
| [`Slice372.chain`](../papers/relay-2026-12-30/Draft-R372/Slice.lean#L73) | — | — |
| [`Slice372.same_side`](../papers/relay-2026-12-30/Draft-R372/Slice.lean#L91) | — | — |
| [`Slice372.cross_bound`](../papers/relay-2026-12-30/Draft-R372/Slice.lean#L100) | — | — |
| [`Slice372.sharp`](../papers/relay-2026-12-30/Draft-R372/Slice.lean#L112) | For every m and every positive t the upper end h = m+t attains the uniform cross bound with unit error and real-valued data. | — |

## Draft-R372.Still

[Open `papers/relay-2026-12-30/Draft-R372/Still.lean`](../papers/relay-2026-12-30/Draft-R372/Still.lean) · 368 lines · [Study](../papers/relay-2026-12-30/Draft-R372/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R372/Still-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Still372.strict_pair`](../papers/relay-2026-12-30/Draft-R372/Still.lean#L23) | — | — |
| [`Still372.margin_exists`](../papers/relay-2026-12-30/Draft-R372/Still.lean#L33) | Finiteness gives a strictly positive uniform divided-difference margin. No restriction is placed on populations within equal energies. | — |
| [`Still372.weighted_bound`](../papers/relay-2026-12-30/Draft-R372/Still.lean#L75) | — | — |
| [`Still372.spread_comm`](../papers/relay-2026-12-30/Draft-R372/Still.lean#L88) | — | — |
| [`Still372.comm_bound`](../papers/relay-2026-12-30/Draft-R372/Still.lean#L93) | — | — |
| [`Still372.vanish_entries`](../papers/relay-2026-12-30/Draft-R372/Still.lean#L98) | — | — |
| [`Still372.zero_iff`](../papers/relay-2026-12-30/Draft-R372/Still.lean#L109) | — | — |
| [`Still372.paired_identity`](../papers/relay-2026-12-30/Draft-R372/Still.lean#L131) | The reversed experiment transposes the transition weights. This identity is algebraic and does not assume normalization of rows or columns. | — |
| [`Still372.paired_bound`](../papers/relay-2026-12-30/Draft-R372/Still.lean#L146) | — | — |
| [`Still372.paired_adjoint`](../papers/relay-2026-12-30/Draft-R372/Still.lean#L152) | — | — |
| [`Still372.adjoint_bound`](../papers/relay-2026-12-30/Draft-R372/Still.lean#L159) | — | — |
| [`Still372.potential`](../papers/relay-2026-12-30/Draft-R372/Still.lean#L168) | A finite concave potential for decreasing slopes. Remove a point of maximal energy with the least slope among ties, and extend the potential there by the least preceding tangent value. | — |
| [`Still372.balance_cancel`](../papers/relay-2026-12-30/Draft-R372/Still.lean#L217) | — | — |
| [`Still372.single_lower`](../papers/relay-2026-12-30/Draft-R372/Still.lean#L228) | One-way passivity with a quantitative gain. Balance alone suffices for nonnegative weights, including doubly stochastic arrays. | — |
| [`Still372.single_bound`](../papers/relay-2026-12-30/Draft-R372/Still.lean#L259) | — | — |
| [`Still372.single_comm_bound`](../papers/relay-2026-12-30/Draft-R372/Still.lean#L264) | — | — |
| [`Still372.normal_balance`](../papers/relay-2026-12-30/Draft-R372/Still.lean#L272) | It is enough for the complex matrix to be normal. In particular, a unitary has balanced squared entry norms. | — |
| [`Still372.unitary_bound`](../papers/relay-2026-12-30/Draft-R372/Still.lean#L279) | — | — |
| [`Still372.single_zero_iff`](../papers/relay-2026-12-30/Draft-R372/Still.lean#L284) | — | — |
| [`Still372.gibbs_margin`](../papers/relay-2026-12-30/Draft-R372/Still.lean#L306) | An explicit thermal margin using any positive lower bound on all populations. The factor C includes the normalization. | — |
| [`Still372.affine_equality`](../papers/relay-2026-12-30/Draft-R372/Still.lean#L328) | Balanced weights attain the factor one half on affine population laws. This includes any strictly decreasing distribution on two levels. | — |

## Draft-R373.LawPair

[Open `papers/relay-2026-12-30/Draft-R373/LawPair.lean`](../papers/relay-2026-12-30/Draft-R373/LawPair.lean) · 164 lines · [Study](../papers/relay-2026-12-30/Draft-R373/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R373/LawPair-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`LawPair373.pairing`](../papers/relay-2026-12-30/Draft-R373/LawPair.lean#L27) | — | — |
| [`LawPair373.exact_square`](../papers/relay-2026-12-30/Draft-R373/LawPair.lean#L41) | — | — |
| [`LawPair373.nonneg_in`](../papers/relay-2026-12-30/Draft-R373/LawPair.lean#L49) | — | — |
| [`LawPair373.null_iff`](../papers/relay-2026-12-30/Draft-R373/LawPair.lean#L54) | — | — |
| [`LawPair373.realization`](../papers/relay-2026-12-30/Draft-R373/LawPair.lean#L67) | The original theorem supplies a finite representation, common to all choices of path lists and complex coefficients. | — |
| [`LawPair373.law_positive`](../papers/relay-2026-12-30/Draft-R373/LawPair.lean#L74) | — | — |
| [`LawPair373.every_realization`](../papers/relay-2026-12-30/Draft-R373/LawPair.lean#L80) | — | — |
| [`LawPair373.transport`](../papers/relay-2026-12-30/Draft-R373/LawPair.lean#L90) | Finite comparison, with no need to identify the two matrix spaces. | — |
| [`LawPair373.order_difference`](../papers/relay-2026-12-30/Draft-R373/LawPair.lean#L105) | — | — |
| [`LawPair373.order_iff`](../papers/relay-2026-12-30/Draft-R373/LawPair.lean#L110) | — | — |
| [`LawPair373.right_factor`](../papers/relay-2026-12-30/Draft-R373/LawPair.lean#L116) | — | — |
| [`LawPair373.prepared_square`](../papers/relay-2026-12-30/Draft-R373/LawPair.lean#L120) | — | — |
| [`LawPair373.prepared_iff`](../papers/relay-2026-12-30/Draft-R373/LawPair.lean#L127) | — | — |
| [`LawPair373.faithful_iff`](../papers/relay-2026-12-30/Draft-R373/LawPair.lean#L134) | — | — |

## Draft-R373.Thermal

[Open `papers/relay-2026-12-30/Draft-R373/Thermal.lean`](../papers/relay-2026-12-30/Draft-R373/Thermal.lean) · 293 lines · [Study](../papers/relay-2026-12-30/Draft-R373/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R373/Thermal-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Thermal373.make_mixture`](../papers/relay-2026-12-30/Draft-R373/Thermal.lean#L26) | — | — |
| [`Thermal373.mass_nonneg`](../papers/relay-2026-12-30/Draft-R373/Thermal.lean#L35) | — | — |
| [`Thermal373.active_probability`](../papers/relay-2026-12-30/Draft-R373/Thermal.lean#L39) | — | — |
| [`Thermal373.risk_split`](../papers/relay-2026-12-30/Draft-R373/Thermal.lean#L50) | — | — |
| [`Thermal373.before_minimum`](../papers/relay-2026-12-30/Draft-R373/Thermal.lean#L74) | — | — |
| [`Thermal373.loss_identity`](../papers/relay-2026-12-30/Draft-R373/Thermal.lean#L84) | — | — |
| [`Thermal373.movement_nonneg`](../papers/relay-2026-12-30/Draft-R373/Thermal.lean#L92) | — | — |
| [`Thermal373.loss_lower`](../papers/relay-2026-12-30/Draft-R373/Thermal.lean#L97) | — | — |
| [`Thermal373.movement_zero`](../papers/relay-2026-12-30/Draft-R373/Thermal.lean#L102) | — | — |
| [`Thermal373.loss_zero_iff`](../papers/relay-2026-12-30/Draft-R373/Thermal.lean#L123) | — | — |
| [`Thermal373.slope_bound`](../papers/relay-2026-12-30/Draft-R373/Thermal.lean#L132) | — | — |
| [`Thermal373.energy_bound`](../papers/relay-2026-12-30/Draft-R373/Thermal.lean#L150) | — | — |
| [`Thermal373.no_jumps_iff`](../papers/relay-2026-12-30/Draft-R373/Thermal.lean#L157) | — | — |
| [`Thermal373.affine_identity`](../papers/relay-2026-12-30/Draft-R373/Thermal.lean#L172) | — | — |
| [`Thermal373.gain_positive`](../papers/relay-2026-12-30/Draft-R373/Thermal.lean#L195) | — | — |
| [`Thermal373.logistic_secant`](../papers/relay-2026-12-30/Draft-R373/Thermal.lean#L201) | A uniform lower bound on a descending logistic secant follows from exp(z) ≥ 1+z and the two endpoint odds. | — |
| [`Thermal373.logistic_slope`](../papers/relay-2026-12-30/Draft-R373/Thermal.lean#L240) | — | — |
| [`Thermal373.gibbs_score`](../papers/relay-2026-12-30/Draft-R373/Thermal.lean#L251) | — | — |
| [`Thermal373.gibbs_bound`](../papers/relay-2026-12-30/Draft-R373/Thermal.lean#L264) | — | — |

## Draft-R374.Pencil

[Open `papers/relay-2026-12-30/Draft-R374/Pencil.lean`](../papers/relay-2026-12-30/Draft-R374/Pencil.lean) · 238 lines · [Study](../papers/relay-2026-12-30/Draft-R374/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R374/Pencil-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Pencil374.paired_formula`](../papers/relay-2026-12-30/Draft-R374/Pencil.lean#L51) | — | — |
| [`Pencil374.Visible.same`](../papers/relay-2026-12-30/Draft-R374/Pencil.lean#L60) | — | — |
| [`Pencil374.three_iff_visible`](../papers/relay-2026-12-30/Draft-R374/Pencil.lean#L67) | — | — |
| [`Pencil374.three_iff_all`](../papers/relay-2026-12-30/Draft-R374/Pencil.lean#L91) | — | — |
| [`Pencil374.three_iff_all_counts`](../papers/relay-2026-12-30/Draft-R374/Pencil.lean#L96) | — | — |
| [`Pencil374.alternating`](../papers/relay-2026-12-30/Draft-R374/Pencil.lean#L109) | — | — |
| [`Pencil374.mixed_difference`](../papers/relay-2026-12-30/Draft-R374/Pencil.lean#L114) | The mixed discrepancy is the separation times the invisible part. | — |
| [`Pencil374.mixed_entry`](../papers/relay-2026-12-30/Draft-R374/Pencil.lean#L121) | — | — |
| [`Pencil374.mixed_error`](../papers/relay-2026-12-30/Draft-R374/Pencil.lean#L126) | — | — |
| [`Pencil374.mixed_iff_full`](../papers/relay-2026-12-30/Draft-R374/Pencil.lean#L131) | — | — |
| [`Pencil374.triangle_iff_full`](../papers/relay-2026-12-30/Draft-R374/Pencil.lean#L137) | With the three same-count tests, one orientation per unordered pair suffices. | — |
| [`Pencil374.full_iff_all_mixed`](../papers/relay-2026-12-30/Draft-R374/Pencil.lean#L150) | — | — |
| [`Pencil374.two_with_mixed`](../papers/relay-2026-12-30/Draft-R374/Pencil.lean#L161) | If the full mixed block is available, a third same-count test is redundant. | — |
| [`Pencil374.ambiguity`](../papers/relay-2026-12-30/Draft-R374/Pencil.lean#L190) | — | — |
| [`Pencil374.two_insufficient`](../papers/relay-2026-12-30/Draft-R374/Pencil.lean#L210) | Same-count comparisons at 1 and 2 alone need not extrapolate to count 3. | — |

## Draft-R374.Slice

[Open `papers/relay-2026-12-30/Draft-R374/Slice.lean`](../papers/relay-2026-12-30/Draft-R374/Slice.lean) · 193 lines · [Study](../papers/relay-2026-12-30/Draft-R374/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R374/Slice-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Slice374.interval_eq`](../papers/relay-2026-12-30/Draft-R374/Slice.lean#L19) | Interpolation on an inclusive interval of natural counts. | — |
| [`Slice374.gram_entry`](../papers/relay-2026-12-30/Draft-R374/Slice.lean#L33) | The active part of the first 2p-1 counts suffices entry by entry. | — |
| [`Slice374.gram_matrix`](../papers/relay-2026-12-30/Draft-R374/Slice.lean#L45) | The matrix can use arbitrary labels without a common ambient dimension. | — |
| [`Slice374.column`](../papers/relay-2026-12-30/Draft-R374/Slice.lean#L58) | A single column coordinate needs only its own active counts through p. | — |
| [`Slice374.mixed_grid`](../papers/relay-2026-12-30/Draft-R374/Slice.lean#L73) | Mixed entries use the first p counts in each variable. The outer degree and the degrees of the sampled inner sections are bounded. | — |
| [`Slice374.vanish_degree`](../papers/relay-2026-12-30/Draft-R374/Slice.lean#L88) | — | — |
| [`Slice374.vanish_iff`](../papers/relay-2026-12-30/Draft-R374/Slice.lean#L91) | — | — |
| [`Slice374.square_split`](../papers/relay-2026-12-30/Draft-R374/Slice.lean#L95) | — | — |
| [`Slice374.arbitrary_samples`](../papers/relay-2026-12-30/Draft-R374/Slice.lean#L105) | Even a scalar column at level 1 can hide a different squared norm at every untested count when at most 2p-2 counts are selected. | — |
| [`Slice374.mixed_samples`](../papers/relay-2026-12-30/Draft-R374/Slice.lean#L129) | A level-1 column can agree with the constant 1 throughout any set of fewer than p counts. Even a complete mixed grid on that set agrees. | — |
| [`Slice374.short_range`](../papers/relay-2026-12-30/Draft-R374/Slice.lean#L156) | At n=3p-2 take the level-p column to be 1 and the level-1 column to be f or g. Their diagonals agree identically. The cross entries agree at every common active count but differ at the next count. | — |

## Draft-R375.Bell

[Open `papers/relay-2026-12-30/Draft-R375/Bell.lean`](../papers/relay-2026-12-30/Draft-R375/Bell.lean) · 198 lines · [Study](../papers/relay-2026-12-30/Draft-R375/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R375/Bell-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Bell375.binary_read`](../papers/relay-2026-12-30/Draft-R375/Bell.lean#L16) | Signed projective read in the Heisenberg picture. | — |
| [`Bell375.square_derivative`](../papers/relay-2026-12-30/Draft-R375/Bell.lean#L33) | — | — |
| [`Bell375.identity`](../papers/relay-2026-12-30/Draft-R375/Bell.lean#L38) | — | — |
| [`Bell375.expectation`](../papers/relay-2026-12-30/Draft-R375/Bell.lean#L44) | — | — |
| [`Bell375.boundary`](../papers/relay-2026-12-30/Draft-R375/Bell.lean#L50) | — | — |
| [`Bell375.reverse_equation`](../papers/relay-2026-12-30/Draft-R375/Bell.lean#L58) | In finite dimension, the right resolvent equation gives the left one. | — |
| [`Bell375.sign`](../papers/relay-2026-12-30/Draft-R375/Bell.lean#L77) | The two positivity hypotheses hold for a positive state and its average. | — |
| [`Bell375.agreement`](../papers/relay-2026-12-30/Draft-R375/Bell.lean#L89) | Apply the same form of resolvent equation at each of the two rates. | — |
| [`Bell375.tree_bound`](../papers/relay-2026-12-30/Draft-R375/Bell.lean#L116) | Compare the terminal score to a geometric product. | — |
| [`Bell375.endpoint`](../papers/relay-2026-12-30/Draft-R375/Bell.lean#L145) | — | — |
| [`Bell375.false_rejection`](../papers/relay-2026-12-30/Draft-R375/Bell.lean#L156) | A false rejection when every conditional match probability is at least half. | — |
| [`Bell375.false_acceptance`](../papers/relay-2026-12-30/Draft-R375/Bell.lean#L175) | A false acceptance when every conditional match probability is at most 7/16. | — |

## Draft-R375.Bound

[Open `papers/relay-2026-12-30/Draft-R375/Bound.lean`](../papers/relay-2026-12-30/Draft-R375/Bound.lean) · 136 lines · [Study](../papers/relay-2026-12-30/Draft-R375/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R375/Bound-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Bound375.inner_second`](../papers/relay-2026-12-30/Draft-R375/Bound.lean#L20) | — | — |
| [`Bound375.square`](../papers/relay-2026-12-30/Draft-R375/Bound.lean#L27) | — | — |
| [`Bound375.cube`](../papers/relay-2026-12-30/Draft-R375/Bound.lean#L32) | — | — |
| [`Bound375.first_residual`](../papers/relay-2026-12-30/Draft-R375/Bound.lean#L48) | — | — |
| [`Bound375.slope_identity`](../papers/relay-2026-12-30/Draft-R375/Bound.lean#L54) | This form needs no inverse for T. | — |
| [`Bound375.intercept_identity`](../papers/relay-2026-12-30/Draft-R375/Bound.lean#L59) | — | — |
| [`Bound375.slope_bound`](../papers/relay-2026-12-30/Draft-R375/Bound.lean#L65) | — | — |
| [`Bound375.intercept_bound`](../papers/relay-2026-12-30/Draft-R375/Bound.lean#L70) | — | — |
| [`Bound375.stability`](../papers/relay-2026-12-30/Draft-R375/Bound.lean#L79) | — | — |
| [`Bound375.residual_of_fit`](../papers/relay-2026-12-30/Draft-R375/Bound.lean#L90) | — | — |
| [`Bound375.stability_of_fit`](../papers/relay-2026-12-30/Draft-R375/Bound.lean#L105) | — | — |
| [`Bound375.sharp`](../papers/relay-2026-12-30/Draft-R375/Bound.lean#L113) | Equality in both constants at once for a real reflection. | — |

## Draft-R375.Loss

[Open `papers/relay-2026-12-30/Draft-R375/Loss.lean`](../papers/relay-2026-12-30/Draft-R375/Loss.lean) · 169 lines · [Study](../papers/relay-2026-12-30/Draft-R375/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R375/Loss-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Loss375.split_norm`](../papers/relay-2026-12-30/Draft-R375/Loss.lean#L34) | — | — |
| [`Loss375.z_sum`](../papers/relay-2026-12-30/Draft-R375/Loss.lean#L39) | — | — |
| [`Loss375.score_row`](../papers/relay-2026-12-30/Draft-R375/Loss.lean#L49) | Each recursive row requires only forward cross moments. | — |
| [`Loss375.decompose`](../papers/relay-2026-12-30/Draft-R375/Loss.lean#L56) | — | — |
| [`Loss375.losses_nonneg`](../papers/relay-2026-12-30/Draft-R375/Loss.lean#L64) | — | — |
| [`Loss375.score_nonneg`](../papers/relay-2026-12-30/Draft-R375/Loss.lean#L72) | — | — |
| [`Loss375.append_le`](../papers/relay-2026-12-30/Draft-R375/Loss.lean#L76) | — | — |
| [`Loss375.suffix_bound`](../papers/relay-2026-12-30/Draft-R375/Loss.lean#L85) | Any proper suffix contributes its loss, along with all shorter losses. | — |
| [`Loss375.terminal_loss`](../papers/relay-2026-12-30/Draft-R375/Loss.lean#L91) | — | — |
| [`Loss375.terminal_bound`](../papers/relay-2026-12-30/Draft-R375/Loss.lean#L97) | At least two list entries are required. | — |
| [`Loss375.terminal_zero`](../papers/relay-2026-12-30/Draft-R375/Loss.lean#L102) | — | — |
| [`Loss375.sharp_suffix`](../papers/relay-2026-12-30/Draft-R375/Loss.lean#L110) | If equality holds at the terminal bound, every proper suffix with at least two entries has zero loss at its own accumulated vector. | — |
| [`Loss375.no_losses`](../papers/relay-2026-12-30/Draft-R375/Loss.lean#L121) | — | — |
| [`Loss375.zero_iff`](../papers/relay-2026-12-30/Draft-R375/Loss.lean#L139) | — | — |

## Draft-R375.Orbit

[Open `papers/relay-2026-12-30/Draft-R375/Orbit.lean`](../papers/relay-2026-12-30/Draft-R375/Orbit.lean) · 217 lines · [Study](../papers/relay-2026-12-30/Draft-R375/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R375/Orbit-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Orbit375.cayley_inner`](../papers/relay-2026-12-30/Draft-R375/Orbit.lean#L20) | A pointwise skew identity, with only the right inverse relation. | — |
| [`Orbit375.cayley_apply`](../papers/relay-2026-12-30/Draft-R375/Orbit.lean#L40) | — | — |
| [`Orbit375.onto`](../papers/relay-2026-12-30/Draft-R375/Orbit.lean#L45) | — | — |
| [`Orbit375.raw_affine`](../papers/relay-2026-12-30/Draft-R375/Orbit.lean#L68) | An affine change of the measured operator preserves a matched prefix. | — |
| [`Orbit375.raw_isometry`](../papers/relay-2026-12-30/Draft-R375/Orbit.lean#L88) | — | — |
| [`Orbit375.raw_iff_match`](../papers/relay-2026-12-30/Draft-R375/Orbit.lean#L94) | — | — |
| [`Orbit375.toeplitz`](../papers/relay-2026-12-30/Draft-R375/Orbit.lean#L114) | — | — |
| [`Orbit375.gram`](../papers/relay-2026-12-30/Draft-R375/Orbit.lean#L121) | — | — |
| [`Orbit375.residual`](../papers/relay-2026-12-30/Draft-R375/Orbit.lean#L131) | — | — |
| [`Orbit375.transfer`](../papers/relay-2026-12-30/Draft-R375/Orbit.lean#L147) | — | — |
| [`Orbit375.closed_transfer`](../papers/relay-2026-12-30/Draft-R375/Orbit.lean#L154) | — | — |
| [`Orbit375.recurrence`](../papers/relay-2026-12-30/Draft-R375/Orbit.lean#L162) | — | — |
| [`Orbit375.all_future`](../papers/relay-2026-12-30/Draft-R375/Orbit.lean#L174) | The competing dimension is unrestricted. One observed span closure and the forward prefix through L determine all later forward moments. | — |
| [`Orbit375.raw_future`](../papers/relay-2026-12-30/Draft-R375/Orbit.lean#L191) | The measured powers of the resolvent also agree at every future order. | — |

## Draft-R375.Rigid

[Open `papers/relay-2026-12-30/Draft-R375/Rigid.lean`](../papers/relay-2026-12-30/Draft-R375/Rigid.lean) · 138 lines · [Study](../papers/relay-2026-12-30/Draft-R375/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R375/Rigid-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Rigid375.fixed_displacement`](../papers/relay-2026-12-30/Draft-R375/Rigid.lean#L22) | A fixed displacement of an isometry must vanish. | — |
| [`Rigid375.flat_iff`](../papers/relay-2026-12-30/Draft-R375/Rigid.lean#L30) | A triple is affine precisely when a certain displacement is fixed. | — |
| [`Rigid375.fixed_pair`](../papers/relay-2026-12-30/Draft-R375/Rigid.lean#L41) | — | — |
| [`Rigid375.sample_of_fixed`](../papers/relay-2026-12-30/Draft-R375/Rigid.lean#L56) | — | — |
| [`Rigid375.four_iff`](../papers/relay-2026-12-30/Draft-R375/Rigid.lean#L64) | Four consecutive counts suffice, beginning at any natural offset. | — |
| [`Rigid375.four_iff_all`](../papers/relay-2026-12-30/Draft-R375/Rigid.lean#L84) | — | — |
| [`Rigid375.constant_iff`](../papers/relay-2026-12-30/Draft-R375/Rigid.lean#L96) | Constant vectors require only a single consecutive comparison. | — |
| [`Rigid375.minus_iff`](../papers/relay-2026-12-30/Draft-R375/Rigid.lean#L101) | On a minus-sign direction, four affine values are possible only for zero data. | — |
| [`Rigid375.three_insufficient`](../papers/relay-2026-12-30/Draft-R375/Rigid.lean#L116) | The values are 1, 0, -1, 2. The first three are affine. | — |

## Draft-R375.Spin

[Open `papers/relay-2026-12-30/Draft-R375/Spin.lean`](../papers/relay-2026-12-30/Draft-R375/Spin.lean) · 190 lines · [Study](../papers/relay-2026-12-30/Draft-R375/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R375/Spin-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Spin375.rotation`](../papers/relay-2026-12-30/Draft-R375/Spin.lean#L21) | The two first-order equations and zero residual close a rotating plane. | — |
| [`Spin375.tangent`](../papers/relay-2026-12-30/Draft-R375/Spin.lean#L31) | — | — |
| [`Spin375.stationary`](../papers/relay-2026-12-30/Draft-R375/Spin.lean#L36) | — | — |
| [`Spin375.anticommute`](../papers/relay-2026-12-30/Draft-R375/Spin.lean#L41) | — | — |
| [`Spin375.square`](../papers/relay-2026-12-30/Draft-R375/Spin.lean#L47) | — | — |
| [`Spin375.pair`](../papers/relay-2026-12-30/Draft-R375/Spin.lean#L56) | The algebraic conclusion from the three product rules. | — |
| [`Spin375.face_left`](../papers/relay-2026-12-30/Draft-R375/Spin.lean#L66) | — | — |
| [`Spin375.face_right`](../papers/relay-2026-12-30/Draft-R375/Spin.lean#L69) | — | — |
| [`Spin375.face_idem`](../papers/relay-2026-12-30/Draft-R375/Spin.lean#L72) | — | — |
| [`Spin375.face_orthogonal`](../papers/relay-2026-12-30/Draft-R375/Spin.lean#L77) | — | — |
| [`Spin375.face_sum`](../papers/relay-2026-12-30/Draft-R375/Spin.lean#L81) | — | — |
| [`Spin375.interchange`](../papers/relay-2026-12-30/Draft-R375/Spin.lean#L85) | — | — |
| [`Spin375.corners`](../papers/relay-2026-12-30/Draft-R375/Spin.lean#L90) | Off-diagonal corners of a two-by-two matrix algebra. | — |
| [`Spin375.compress`](../papers/relay-2026-12-30/Draft-R375/Spin.lean#L105) | — | — |
| [`Spin375.compress_both`](../papers/relay-2026-12-30/Draft-R375/Spin.lean#L117) | — | — |
| [`Spin375.sandwich_zero`](../papers/relay-2026-12-30/Draft-R375/Spin.lean#L124) | — | — |
| [`Spin375.sandwich`](../papers/relay-2026-12-30/Draft-R375/Spin.lean#L129) | — | — |
| [`Spin375.axis_pair`](../papers/relay-2026-12-30/Draft-R375/Spin.lean#L136) | — | — |
| [`Spin375.axis_square`](../papers/relay-2026-12-30/Draft-R375/Spin.lean#L143) | — | — |
| [`Spin375.axis_sandwich`](../papers/relay-2026-12-30/Draft-R375/Spin.lean#L148) | Two different axes give precisely their real dot product on each face. | — |
| [`Spin375.signed_axis`](../papers/relay-2026-12-30/Draft-R375/Spin.lean#L158) | The signed two-read observable itself is scalar for all second axes. | — |

## Draft-R376.Force

[Open `papers/relay-2026-12-30/Draft-R376/Force.lean`](../papers/relay-2026-12-30/Draft-R376/Force.lean) · 226 lines · [Study](../papers/relay-2026-12-30/Draft-R376/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R376/Force-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Force376.short_adjoint`](../papers/relay-2026-12-30/Draft-R376/Force.lean#L27) | — | — |
| [`Force376.adjoint_fix`](../papers/relay-2026-12-30/Draft-R376/Force.lean#L33) | — | — |
| [`Force376.h_norm`](../papers/relay-2026-12-30/Draft-R376/Force.lean#L42) | — | — |
| [`Force376.x_norm`](../papers/relay-2026-12-30/Draft-R376/Force.lean#L50) | — | — |
| [`Force376.y_norm`](../papers/relay-2026-12-30/Draft-R376/Force.lean#L54) | — | — |
| [`Force376.y_inner`](../papers/relay-2026-12-30/Draft-R376/Force.lean#L61) | — | — |
| [`Force376.x_first`](../papers/relay-2026-12-30/Draft-R376/Force.lean#L66) | — | — |
| [`Force376.y_first`](../papers/relay-2026-12-30/Draft-R376/Force.lean#L71) | — | — |
| [`Force376.third`](../papers/relay-2026-12-30/Draft-R376/Force.lean#L76) | — | — |
| [`Force376.squares`](../papers/relay-2026-12-30/Draft-R376/Force.lean#L82) | — | — |
| [`Force376.deficit`](../papers/relay-2026-12-30/Draft-R376/Force.lean#L91) | — | — |
| [`Force376.bound`](../papers/relay-2026-12-30/Draft-R376/Force.lean#L96) | — | — |
| [`Force376.endpoint`](../papers/relay-2026-12-30/Draft-R376/Force.lean#L101) | — | — |
| [`Force376.orbit`](../papers/relay-2026-12-30/Draft-R376/Force.lean#L113) | — | — |
| [`Force376.fixed_partner`](../papers/relay-2026-12-30/Draft-R376/Force.lean#L122) | — | — |
| [`Force376.lock`](../papers/relay-2026-12-30/Draft-R376/Force.lean#L130) | — | — |
| [`Force376.perpendicular`](../papers/relay-2026-12-30/Draft-R376/Force.lean#L140) | — | — |
| [`Force376.converse`](../papers/relay-2026-12-30/Draft-R376/Force.lean#L151) | — | — |
| [`Force376.characterization`](../papers/relay-2026-12-30/Draft-R376/Force.lean#L160) | — | — |
| [`Force376.near_orbit`](../papers/relay-2026-12-30/Draft-R376/Force.lean#L165) | The residual in the equation for the partner is controlled by the score. | — |
| [`Force376.near_partner`](../papers/relay-2026-12-30/Draft-R376/Force.lean#L180) | — | — |

## Draft-R376.Squares

[Open `papers/relay-2026-12-30/Draft-R376/Squares.lean`](../papers/relay-2026-12-30/Draft-R376/Squares.lean) · 133 lines · [Study](../papers/relay-2026-12-30/Draft-R376/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R376/Squares-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Squares376.circle`](../papers/relay-2026-12-30/Draft-R376/Squares.lean#L18) | — | — |
| [`Squares376.mismatch`](../papers/relay-2026-12-30/Draft-R376/Squares.lean#L24) | — | — |
| [`Squares376.matched`](../papers/relay-2026-12-30/Draft-R376/Squares.lean#L31) | — | — |
| [`Squares376.squares`](../papers/relay-2026-12-30/Draft-R376/Squares.lean#L36) | — | — |
| [`Squares376.lower`](../papers/relay-2026-12-30/Draft-R376/Squares.lean#L45) | — | — |
| [`Squares376.equality`](../papers/relay-2026-12-30/Draft-R376/Squares.lean#L50) | — | — |
| [`Squares376.spread`](../papers/relay-2026-12-30/Draft-R376/Squares.lean#L60) | Average over two independent rates. The real part of the mean squared complex response gives a bound at any fixed frequency. | — |
| [`Squares376.mean_mismatch`](../papers/relay-2026-12-30/Draft-R376/Squares.lean#L83) | — | — |
| [`Squares376.locked`](../papers/relay-2026-12-30/Draft-R376/Squares.lean#L106) | — | — |

## Draft-R377.Arrow

[Open `papers/relay-2026-12-30/Draft-R377/Arrow.lean`](../papers/relay-2026-12-30/Draft-R377/Arrow.lean) · 65 lines · [Study](../papers/relay-2026-12-30/Draft-R377/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R377/Arrow-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Arrow377.jump_step`](../papers/relay-2026-12-30/Draft-R377/Arrow.lean#L9) | — | — |
| [`Arrow377.path_weight`](../papers/relay-2026-12-30/Draft-R377/Arrow.lean#L18) | — | — |
| [`Arrow377.point_bound`](../papers/relay-2026-12-30/Draft-R377/Arrow.lean#L32) | — | — |
| [`Arrow377.transport`](../papers/relay-2026-12-30/Draft-R377/Arrow.lean#L42) | — | — |

## Draft-R377.Gain

[Open `papers/relay-2026-12-30/Draft-R377/Gain.lean`](../papers/relay-2026-12-30/Draft-R377/Gain.lean) · 74 lines · [Study](../papers/relay-2026-12-30/Draft-R377/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R377/Gain-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Gain377.half_bound`](../papers/relay-2026-12-30/Draft-R377/Gain.lean#L13) | — | — |
| [`Gain377.centered`](../papers/relay-2026-12-30/Draft-R377/Gain.lean#L18) | — | — |
| [`Gain377.split`](../papers/relay-2026-12-30/Draft-R377/Gain.lean#L25) | — | — |
| [`Gain377.gain_le`](../papers/relay-2026-12-30/Draft-R377/Gain.lean#L30) | — | — |
| [`Gain377.surplus`](../papers/relay-2026-12-30/Draft-R377/Gain.lean#L37) | — | — |
| [`Gain377.gain_bound`](../papers/relay-2026-12-30/Draft-R377/Gain.lean#L44) | — | — |
| [`Gain377.zero_surplus`](../papers/relay-2026-12-30/Draft-R377/Gain.lean#L51) | — | — |

## Draft-R377.Tail

[Open `papers/relay-2026-12-30/Draft-R377/Tail.lean`](../papers/relay-2026-12-30/Draft-R377/Tail.lean) · 116 lines · [Study](../papers/relay-2026-12-30/Draft-R377/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R377/Tail-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Tail377.rate_lower`](../papers/relay-2026-12-30/Draft-R377/Tail.lean#L13) | — | — |
| [`Tail377.rate_pos`](../papers/relay-2026-12-30/Draft-R377/Tail.lean#L17) | — | — |
| [`Tail377.sq_le_budget`](../papers/relay-2026-12-30/Draft-R377/Tail.lean#L20) | — | — |
| [`Tail377.budget_step`](../papers/relay-2026-12-30/Draft-R377/Tail.lean#L24) | — | — |
| [`Tail377.budget_growth`](../papers/relay-2026-12-30/Draft-R377/Tail.lean#L30) | — | — |
| [`Tail377.exponential_growth`](../papers/relay-2026-12-30/Draft-R377/Tail.lean#L40) | — | — |
| [`Tail377.half_exponent`](../papers/relay-2026-12-30/Draft-R377/Tail.lean#L60) | — | — |
| [`Tail377.tilt_range`](../papers/relay-2026-12-30/Draft-R377/Tail.lean#L66) | — | — |
| [`Tail377.tilt_identity`](../papers/relay-2026-12-30/Draft-R377/Tail.lean#L71) | — | — |
| [`Tail377.tilt_product`](../papers/relay-2026-12-30/Draft-R377/Tail.lean#L78) | — | — |
| [`Tail377.scalar_tail`](../papers/relay-2026-12-30/Draft-R377/Tail.lean#L83) | — | — |

## Draft-R378.Bridge

[Open `papers/relay-2026-12-30/Draft-R378/Bridge.lean`](../papers/relay-2026-12-30/Draft-R378/Bridge.lean) · 94 lines · [Study](../papers/relay-2026-12-30/Draft-R378/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R378/Bridge-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Bridge378.back`](../papers/relay-2026-12-30/Draft-R378/Bridge.lean#L20) | — | — |
| [`Bridge378.squared_distance`](../papers/relay-2026-12-30/Draft-R378/Bridge.lean#L26) | — | — |
| [`Bridge378.gap_step`](../papers/relay-2026-12-30/Draft-R378/Bridge.lean#L32) | — | — |
| [`Bridge378.toll_nonneg`](../papers/relay-2026-12-30/Draft-R378/Bridge.lean#L53) | — | — |
| [`Bridge378.iterate`](../papers/relay-2026-12-30/Draft-R378/Bridge.lean#L63) | — | — |
| [`Bridge378.run_bound`](../papers/relay-2026-12-30/Draft-R378/Bridge.lean#L77) | — | — |

## Draft-R378.Fidelity

[Open `papers/relay-2026-12-30/Draft-R378/Fidelity.lean`](../papers/relay-2026-12-30/Draft-R378/Fidelity.lean) · 58 lines · [Study](../papers/relay-2026-12-30/Draft-R378/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R378/Fidelity-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Fidelity378.ordinary`](../papers/relay-2026-12-30/Draft-R378/Fidelity.lean#L8) | — | — |
| [`Fidelity378.spin`](../papers/relay-2026-12-30/Draft-R378/Fidelity.lean#L16) | — | — |
| [`Fidelity378.zero_tensor`](../papers/relay-2026-12-30/Draft-R378/Fidelity.lean#L24) | — | — |
| [`Fidelity378.purity`](../papers/relay-2026-12-30/Draft-R378/Fidelity.lean#L41) | — | — |
| [`Fidelity378.storage`](../papers/relay-2026-12-30/Draft-R378/Fidelity.lean#L47) | — | — |

## Draft-R378.Parity

[Open `papers/relay-2026-12-30/Draft-R378/Parity.lean`](../papers/relay-2026-12-30/Draft-R378/Parity.lean) · 57 lines · [Study](../papers/relay-2026-12-30/Draft-R378/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R378/Parity-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Parity378.half_on_support`](../papers/relay-2026-12-30/Draft-R378/Parity.lean#L11) | — | — |
| [`Parity378.half_positive`](../papers/relay-2026-12-30/Draft-R378/Parity.lean#L34) | — | — |
| [`Parity378.four_short`](../papers/relay-2026-12-30/Draft-R378/Parity.lean#L41) | — | — |
| [`Parity378.five_null`](../papers/relay-2026-12-30/Draft-R378/Parity.lean#L44) | — | — |
| [`Parity378.five_alternative`](../papers/relay-2026-12-30/Draft-R378/Parity.lean#L47) | — | — |

## Draft-R378.Speed

[Open `papers/relay-2026-12-30/Draft-R378/Speed.lean`](../papers/relay-2026-12-30/Draft-R378/Speed.lean) · 144 lines · [Study](../papers/relay-2026-12-30/Draft-R378/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R378/Speed-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Speed378.tangent`](../papers/relay-2026-12-30/Draft-R378/Speed.lean#L19) | — | — |
| [`Speed378.edge`](../papers/relay-2026-12-30/Draft-R378/Speed.lean#L31) | — | — |
| [`Speed378.telescope`](../papers/relay-2026-12-30/Draft-R378/Speed.lean#L40) | — | — |
| [`Speed378.path_cost`](../papers/relay-2026-12-30/Draft-R378/Speed.lean#L54) | — | — |
| [`Speed378.start_cost`](../papers/relay-2026-12-30/Draft-R378/Speed.lean#L67) | — | — |
| [`Speed378.weighted`](../papers/relay-2026-12-30/Draft-R378/Speed.lean#L74) | — | — |
| [`Speed378.speed`](../papers/relay-2026-12-30/Draft-R378/Speed.lean#L99) | — | — |
| [`Speed378.geometric`](../papers/relay-2026-12-30/Draft-R378/Speed.lean#L119) | — | — |

## Draft-R378.Wait

[Open `papers/relay-2026-12-30/Draft-R378/Wait.lean`](../papers/relay-2026-12-30/Draft-R378/Wait.lean) · 26 lines · [Study](../papers/relay-2026-12-30/Draft-R378/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R378/Wait-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Wait378.exchange`](../papers/relay-2026-12-30/Draft-R378/Wait.lean#L7) | — | — |
| [`Wait378.twelve`](../papers/relay-2026-12-30/Draft-R378/Wait.lean#L14) | — | — |
| [`Wait378.thirteen`](../papers/relay-2026-12-30/Draft-R378/Wait.lean#L18) | — | — |

## Draft-R379.Cycle

[Open `papers/relay-2026-12-30/Draft-R379/Cycle.lean`](../papers/relay-2026-12-30/Draft-R379/Cycle.lean) · 61 lines · [Study](../papers/relay-2026-12-30/Draft-R379/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R379/Cycle-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Cycle379.forget_trace`](../papers/relay-2026-12-30/Draft-R379/Cycle.lean#L9) | — | — |
| [`Cycle379.blocks`](../papers/relay-2026-12-30/Draft-R379/Cycle.lean#L35) | — | — |
| [`Cycle379.cycle`](../papers/relay-2026-12-30/Draft-R379/Cycle.lean#L45) | — | — |

## Draft-R379.Order

[Open `papers/relay-2026-12-30/Draft-R379/Order.lean`](../papers/relay-2026-12-30/Draft-R379/Order.lean) · 48 lines · [Study](../papers/relay-2026-12-30/Draft-R379/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R379/Order-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Order379.sign_parseval`](../papers/relay-2026-12-30/Draft-R379/Order.lean#L6) | — | — |
| [`Order379.endpoint_pair`](../papers/relay-2026-12-30/Draft-R379/Order.lean#L9) | — | — |
| [`Order379.best_setting`](../papers/relay-2026-12-30/Draft-R379/Order.lean#L22) | — | — |
| [`Order379.twins`](../papers/relay-2026-12-30/Draft-R379/Order.lean#L32) | — | — |
| [`Order379.no_single_binary`](../papers/relay-2026-12-30/Draft-R379/Order.lean#L36) | — | — |

## Draft-R379.Reset

[Open `papers/relay-2026-12-30/Draft-R379/Reset.lean`](../papers/relay-2026-12-30/Draft-R379/Reset.lean) · 49 lines · [Study](../papers/relay-2026-12-30/Draft-R379/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R379/Reset-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Reset379.turn`](../papers/relay-2026-12-30/Draft-R379/Reset.lean#L13) | — | — |
| [`Reset379.entries`](../papers/relay-2026-12-30/Draft-R379/Reset.lean#L20) | — | — |
| [`Reset379.factor`](../papers/relay-2026-12-30/Draft-R379/Reset.lean#L30) | — | — |
| [`Reset379.preserves`](../papers/relay-2026-12-30/Draft-R379/Reset.lean#L38) | — | — |

## Draft-R380.Frame

[Open `papers/relay-2026-12-30/Draft-R380/Frame.lean`](../papers/relay-2026-12-30/Draft-R380/Frame.lean) · 412 lines · [Study](../papers/relay-2026-12-30/Draft-R380/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R380/Frame-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Frame380.span_powers`](../papers/relay-2026-12-30/Draft-R380/Frame.lean#L13) | — | — |
| [`Frame380.frob`](../papers/relay-2026-12-30/Draft-R380/Frame.lean#L32) | — | — |
| [`Frame380.trace_bound`](../papers/relay-2026-12-30/Draft-R380/Frame.lean#L40) | — | — |
| [`Frame380.entry_sum`](../papers/relay-2026-12-30/Draft-R380/Frame.lean#L49) | — | — |
| [`Frame380.square_frame`](../papers/relay-2026-12-30/Draft-R380/Frame.lean#L55) | — | — |
| [`Frame380.flatten_pair`](../papers/relay-2026-12-30/Draft-R380/Frame.lean#L71) | — | — |
| [`Frame380.powers_frame`](../papers/relay-2026-12-30/Draft-R380/Frame.lean#L79) | — | — |
| [`Frame380.placements`](../papers/relay-2026-12-30/Draft-R380/Frame.lean#L108) | — | — |
| [`Frame380.comparison`](../papers/relay-2026-12-30/Draft-R380/Frame.lean#L130) | — | — |
| [`Front380.from_law`](../papers/relay-2026-12-30/Draft-R380/Frame.lean#L166) | — | — |
| [`Frame380.gram`](../papers/relay-2026-12-30/Draft-R380/Frame.lean#L211) | — | — |
| [`Frame380.cancel`](../papers/relay-2026-12-30/Draft-R380/Frame.lean#L217) | — | — |
| [`Frame380.place_pair`](../papers/relay-2026-12-30/Draft-R380/Frame.lean#L225) | — | — |
| [`Frame380.place_squared`](../papers/relay-2026-12-30/Draft-R380/Frame.lean#L238) | — | — |
| [`Frame380.arbitrary_start`](../papers/relay-2026-12-30/Draft-R380/Frame.lean#L251) | — | — |
| [`Frame380.prep_pair`](../papers/relay-2026-12-30/Draft-R380/Frame.lean#L290) | — | — |
| [`Frame380.prep_norm`](../papers/relay-2026-12-30/Draft-R380/Frame.lean#L297) | — | — |
| [`Frame380.forward`](../papers/relay-2026-12-30/Draft-R380/Frame.lean#L312) | — | — |
| [`Frame380.energy_eq`](../papers/relay-2026-12-30/Draft-R380/Frame.lean#L334) | — | — |
| [`Frame380.diagonal_energy`](../papers/relay-2026-12-30/Draft-R380/Frame.lean#L351) | — | — |
| [`Frame380.unpack`](../papers/relay-2026-12-30/Draft-R380/Frame.lean#L362) | — | — |
| [`Frame380.single_device`](../papers/relay-2026-12-30/Draft-R380/Frame.lean#L380) | — | — |

## Draft-R381.Delay

[Open `papers/relay-2026-12-30/Draft-R381/Delay.lean`](../papers/relay-2026-12-30/Draft-R381/Delay.lean) · 60 lines · [Study](../papers/relay-2026-12-30/Draft-R381/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R381/Delay-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Delay381.pole_rate`](../papers/relay-2026-12-30/Draft-R381/Delay.lean#L7) | — | — |
| [`Delay381.delayed`](../papers/relay-2026-12-30/Draft-R381/Delay.lean#L17) | — | — |
| [`Delay381.half_time`](../papers/relay-2026-12-30/Draft-R381/Delay.lean#L28) | — | — |
| [`Delay381.slow`](../papers/relay-2026-12-30/Draft-R381/Delay.lean#L32) | — | — |
| [`Delay381.fast`](../papers/relay-2026-12-30/Draft-R381/Delay.lean#L41) | — | — |

## Draft-R381.Signal

[Open `papers/relay-2026-12-30/Draft-R381/Signal.lean`](../papers/relay-2026-12-30/Draft-R381/Signal.lean) · 115 lines · [Study](../papers/relay-2026-12-30/Draft-R381/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R381/Signal-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Signal381.relax`](../papers/relay-2026-12-30/Draft-R381/Signal.lean#L8) | — | — |
| [`Signal381.neutral`](../papers/relay-2026-12-30/Draft-R381/Signal.lean#L15) | — | — |
| [`Signal381.response`](../papers/relay-2026-12-30/Draft-R381/Signal.lean#L22) | — | — |
| [`Signal381.transfer`](../papers/relay-2026-12-30/Draft-R381/Signal.lean#L33) | — | — |
| [`Signal381.screened`](../papers/relay-2026-12-30/Draft-R381/Signal.lean#L41) | — | — |
| [`Signal381.scaled`](../papers/relay-2026-12-30/Draft-R381/Signal.lean#L49) | — | — |
| [`Signal381.lost`](../papers/relay-2026-12-30/Draft-R381/Signal.lean#L61) | — | — |
| [`Signal381.compact_pair`](../papers/relay-2026-12-30/Draft-R381/Signal.lean#L65) | — | — |
| [`Signal381.flow_cost`](../papers/relay-2026-12-30/Draft-R381/Signal.lean#L76) | — | — |
| [`Signal381.compensation`](../papers/relay-2026-12-30/Draft-R381/Signal.lean#L94) | — | — |

## Draft-R382.Budget

[Open `papers/relay-2026-12-30/Draft-R382/Budget.lean`](../papers/relay-2026-12-30/Draft-R382/Budget.lean) · 77 lines · [Study](../papers/relay-2026-12-30/Draft-R382/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R382/Budget-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Budget382.rotation`](../papers/relay-2026-12-30/Draft-R382/Budget.lean#L7) | — | — |
| [`Budget382.root_growth`](../papers/relay-2026-12-30/Draft-R382/Budget.lean#L20) | — | — |
| [`Budget382.powered`](../papers/relay-2026-12-30/Draft-R382/Budget.lean#L50) | — | — |
| [`Budget382.step`](../papers/relay-2026-12-30/Draft-R382/Budget.lean#L61) | — | — |

## Draft-R382.Layers

[Open `papers/relay-2026-12-30/Draft-R382/Layers.lean`](../papers/relay-2026-12-30/Draft-R382/Layers.lean) · 74 lines · [Study](../papers/relay-2026-12-30/Draft-R382/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R382/Layers-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Layers382.moments`](../papers/relay-2026-12-30/Draft-R382/Layers.lean#L8) | — | — |
| [`Layers382.fourth`](../papers/relay-2026-12-30/Draft-R382/Layers.lean#L20) | — | — |
| [`Layers382.absolute`](../papers/relay-2026-12-30/Draft-R382/Layers.lean#L25) | — | — |
| [`Layers382.mark`](../papers/relay-2026-12-30/Draft-R382/Layers.lean#L36) | — | — |
| [`Layers382.signed_bound`](../papers/relay-2026-12-30/Draft-R382/Layers.lean#L48) | — | — |

## Draft-R382.Onset

[Open `papers/relay-2026-12-30/Draft-R382/Onset.lean`](../papers/relay-2026-12-30/Draft-R382/Onset.lean) · 164 lines · [Study](../papers/relay-2026-12-30/Draft-R382/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R382/Onset-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Onset382.sine_ray`](../papers/relay-2026-12-30/Draft-R382/Onset.lean#L9) | — | — |
| [`Onset382.upper_ray`](../papers/relay-2026-12-30/Draft-R382/Onset.lean#L21) | — | — |
| [`Onset382.support`](../papers/relay-2026-12-30/Draft-R382/Onset.lean#L32) | — | — |
| [`Onset382.fraction`](../papers/relay-2026-12-30/Draft-R382/Onset.lean#L65) | — | — |
| [`Onset382.half`](../papers/relay-2026-12-30/Draft-R382/Onset.lean#L81) | — | — |
| [`Onset382.expand`](../papers/relay-2026-12-30/Draft-R382/Onset.lean#L99) | — | — |
| [`Onset382.pair`](../papers/relay-2026-12-30/Draft-R382/Onset.lean#L117) | — | — |
| [`Onset382.witness`](../papers/relay-2026-12-30/Draft-R382/Onset.lean#L130) | — | — |
| [`Onset382.heat`](../papers/relay-2026-12-30/Draft-R382/Onset.lean#L145) | — | — |

## Draft-R383.Phase

[Open `papers/relay-2026-12-30/Draft-R383/Phase.lean`](../papers/relay-2026-12-30/Draft-R383/Phase.lean) · 63 lines · [Study](../papers/relay-2026-12-30/Draft-R383/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R383/Phase-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Phase383.spread`](../papers/relay-2026-12-30/Draft-R383/Phase.lean#L8) | — | — |
| [`Phase383.offDiagonal`](../papers/relay-2026-12-30/Draft-R383/Phase.lean#L22) | — | — |
| [`Phase383.timed`](../papers/relay-2026-12-30/Draft-R383/Phase.lean#L37) | — | — |
| [`Phase383.fast`](../papers/relay-2026-12-30/Draft-R383/Phase.lean#L47) | — | — |
| [`Phase383.slow`](../papers/relay-2026-12-30/Draft-R383/Phase.lean#L53) | — | — |

## Draft-R383.Reader

[Open `papers/relay-2026-12-30/Draft-R383/Reader.lean`](../papers/relay-2026-12-30/Draft-R383/Reader.lean) · 89 lines · [Study](../papers/relay-2026-12-30/Draft-R383/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R383/Reader-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Reader383.pairCancel`](../papers/relay-2026-12-30/Draft-R383/Reader.lean#L8) | — | — |
| [`Reader383.port1`](../papers/relay-2026-12-30/Draft-R383/Reader.lean#L13) | — | — |
| [`Reader383.port2`](../papers/relay-2026-12-30/Draft-R383/Reader.lean#L19) | — | — |
| [`Reader383.comparison`](../papers/relay-2026-12-30/Draft-R383/Reader.lean#L25) | — | — |
| [`Reader383.loss`](../papers/relay-2026-12-30/Draft-R383/Reader.lean#L39) | — | — |
| [`Reader383.failure`](../papers/relay-2026-12-30/Draft-R383/Reader.lean#L43) | — | — |
| [`Reader383.repeatedSize`](../papers/relay-2026-12-30/Draft-R383/Reader.lean#L47) | — | — |
| [`Reader383.travel`](../papers/relay-2026-12-30/Draft-R383/Reader.lean#L56) | — | — |

## Draft-R383.Turn

[Open `papers/relay-2026-12-30/Draft-R383/Turn.lean`](../papers/relay-2026-12-30/Draft-R383/Turn.lean) · 63 lines · [Study](../papers/relay-2026-12-30/Draft-R383/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R383/Turn-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Turn383.barrier`](../papers/relay-2026-12-30/Draft-R383/Turn.lean#L8) | — | — |
| [`Turn383.readout`](../papers/relay-2026-12-30/Draft-R383/Turn.lean#L54) | — | — |

## Draft-R383.Volume

[Open `papers/relay-2026-12-30/Draft-R383/Volume.lean`](../papers/relay-2026-12-30/Draft-R383/Volume.lean) · 53 lines · [Study](../papers/relay-2026-12-30/Draft-R383/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R383/Volume-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Volume383.liftBound`](../papers/relay-2026-12-30/Draft-R383/Volume.lean#L9) | — | — |
| [`Volume383.contrast`](../papers/relay-2026-12-30/Draft-R383/Volume.lean#L17) | — | — |
| [`Volume383.sparse`](../papers/relay-2026-12-30/Draft-R383/Volume.lean#L27) | — | — |
| [`Volume383.fraction`](../papers/relay-2026-12-30/Draft-R383/Volume.lean#L35) | — | — |
| [`Volume383.pin`](../papers/relay-2026-12-30/Draft-R383/Volume.lean#L41) | — | — |

## Draft-R384.Scale

[Open `papers/relay-2026-12-30/Draft-R384/Scale.lean`](../papers/relay-2026-12-30/Draft-R384/Scale.lean) · 90 lines · [Study](../papers/relay-2026-12-30/Draft-R384/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R384/Scale-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Scale384.envelope`](../papers/relay-2026-12-30/Draft-R384/Scale.lean#L8) | — | — |
| [`Scale384.transverse`](../papers/relay-2026-12-30/Draft-R384/Scale.lean#L58) | — | — |
| [`Scale384.budget`](../papers/relay-2026-12-30/Draft-R384/Scale.lean#L66) | — | — |
| [`Scale384.separation`](../papers/relay-2026-12-30/Draft-R384/Scale.lean#L76) | — | — |

## Draft-R385.Local

[Open `papers/relay-2026-12-30/Draft-R385/Local.lean`](../papers/relay-2026-12-30/Draft-R385/Local.lean) · 75 lines · [Study](../papers/relay-2026-12-30/Draft-R385/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R385/Local-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Local385.exposure`](../papers/relay-2026-12-30/Draft-R385/Local.lean#L8) | — | — |
| [`Local385.spatial`](../papers/relay-2026-12-30/Draft-R385/Local.lean#L17) | — | — |
| [`Local385.trade`](../papers/relay-2026-12-30/Draft-R385/Local.lean#L29) | — | — |
| [`Local385.clock`](../papers/relay-2026-12-30/Draft-R385/Local.lean#L51) | — | — |
| [`Local385.localGap`](../papers/relay-2026-12-30/Draft-R385/Local.lean#L58) | — | — |

## Draft-R386.Corner

[Open `papers/relay-2026-12-30/Draft-R386/Corner.lean`](../papers/relay-2026-12-30/Draft-R386/Corner.lean) · 97 lines · [Study](../papers/relay-2026-12-30/Draft-R386/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R386/Corner-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Corner386.hop`](../papers/relay-2026-12-30/Draft-R386/Corner.lean#L8) | — | — |
| [`Corner386.countMoment`](../papers/relay-2026-12-30/Draft-R386/Corner.lean#L11) | — | — |
| [`Corner386.driven`](../papers/relay-2026-12-30/Draft-R386/Corner.lean#L19) | Distance comparison with a variable source bound. | — |
| [`Corner386.leadWeight`](../papers/relay-2026-12-30/Draft-R386/Corner.lean#L75) | — | — |
| [`Corner386.localBit`](../papers/relay-2026-12-30/Draft-R386/Corner.lean#L83) | — | — |

## Draft-R386.Count

[Open `papers/relay-2026-12-30/Draft-R386/Count.lean`](../papers/relay-2026-12-30/Draft-R386/Count.lean) · 61 lines · [Study](../papers/relay-2026-12-30/Draft-R386/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R386/Count-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Count386.affine`](../papers/relay-2026-12-30/Draft-R386/Count.lean#L6) | — | — |
| [`Count386.all_minimal`](../papers/relay-2026-12-30/Draft-R386/Count.lean#L28) | — | — |
| [`Count386.rectangle`](../papers/relay-2026-12-30/Draft-R386/Count.lean#L32) | — | — |
| [`Count386.three_moves`](../papers/relay-2026-12-30/Draft-R386/Count.lean#L36) | Two comparisons of pairs around three independent first moves. | — |
| [`Count386.unavoidable`](../papers/relay-2026-12-30/Draft-R386/Count.lean#L40) | — | — |
| [`Count386.distinguish`](../papers/relay-2026-12-30/Draft-R386/Count.lean#L47) | — | — |

## Draft-R386.Growth

[Open `papers/relay-2026-12-30/Draft-R386/Growth.lean`](../papers/relay-2026-12-30/Draft-R386/Growth.lean) · 63 lines · [Study](../papers/relay-2026-12-30/Draft-R386/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R386/Growth-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Growth386.add_cell`](../papers/relay-2026-12-30/Draft-R386/Growth.lean#L13) | — | — |
| [`Growth386.grade`](../papers/relay-2026-12-30/Draft-R386/Growth.lean#L16) | — | — |
| [`Growth386.lower`](../papers/relay-2026-12-30/Draft-R386/Growth.lean#L24) | — | — |
| [`Growth386.mass`](../papers/relay-2026-12-30/Draft-R386/Growth.lean#L38) | — | — |
| [`Growth386.last_cell`](../papers/relay-2026-12-30/Draft-R386/Growth.lean#L48) | — | — |

## Draft-R387.Diamonds

[Open `papers/relay-2026-12-30/Draft-R387/Diamonds.lean`](../papers/relay-2026-12-30/Draft-R387/Diamonds.lean) · 78 lines · [Study](../papers/relay-2026-12-30/Draft-R387/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R387/Diamonds-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Diamonds387.strip`](../papers/relay-2026-12-30/Draft-R387/Diamonds.lean#L12) | — | — |
| [`Diamonds387.grid`](../papers/relay-2026-12-30/Draft-R387/Diamonds.lean#L25) | — | — |
| [`Diamonds387.to_top`](../papers/relay-2026-12-30/Draft-R387/Diamonds.lean#L40) | — | — |
| [`Diamonds387.no_gap`](../papers/relay-2026-12-30/Draft-R387/Diamonds.lean#L52) | — | — |
| [`Diamonds387.complete_square`](../papers/relay-2026-12-30/Draft-R387/Diamonds.lean#L68) | — | — |

## Draft-R387.Records

[Open `papers/relay-2026-12-30/Draft-R387/Records.lean`](../papers/relay-2026-12-30/Draft-R387/Records.lean) · 118 lines · [Study](../papers/relay-2026-12-30/Draft-R387/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R387/Records-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Records387.prefix_step`](../papers/relay-2026-12-30/Draft-R387/Records.lean#L10) | — | — |
| [`Records387.one_more`](../papers/relay-2026-12-30/Draft-R387/Records.lean#L25) | — | — |
| [`Records387.scan`](../papers/relay-2026-12-30/Draft-R387/Records.lean#L49) | — | — |
| [`Records387.learn`](../papers/relay-2026-12-30/Draft-R387/Records.lean#L59) | — | — |
| [`Records387.blank`](../papers/relay-2026-12-30/Draft-R387/Records.lean#L68) | — | — |
| [`Records387.recover_family`](../papers/relay-2026-12-30/Draft-R387/Records.lean#L73) | Every downset of the implication relation is present. | — |

## Draft-R387.Routes

[Open `papers/relay-2026-12-30/Draft-R387/Routes.lean`](../papers/relay-2026-12-30/Draft-R387/Routes.lean) · 55 lines · [Study](../papers/relay-2026-12-30/Draft-R387/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R387/Routes-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Routes387.gain`](../papers/relay-2026-12-30/Draft-R387/Routes.lean#L6) | Twice the deficit in the maximal coherent gain, after phase alignment. | — |
| [`Routes387.equality`](../papers/relay-2026-12-30/Draft-R387/Routes.lean#L13) | — | — |
| [`Routes387.opposite_edges`](../papers/relay-2026-12-30/Draft-R387/Routes.lean#L23) | — | — |
| [`Routes387.rate_floor`](../papers/relay-2026-12-30/Draft-R387/Routes.lean#L32) | The lower bound for the weight of an unlocked event. | — |
| [`Routes387.amplify`](../papers/relay-2026-12-30/Draft-R387/Routes.lean#L38) | The scalar coefficient of the failure vector after a phase pair. | — |
| [`Routes387.cancel`](../papers/relay-2026-12-30/Draft-R387/Routes.lean#L43) | A balanced sign pattern eliminates the unwanted transition. | — |

## Draft-R387.Shape

[Open `papers/relay-2026-12-30/Draft-R387/Shape.lean`](../papers/relay-2026-12-30/Draft-R387/Shape.lean) · 100 lines · [Study](../papers/relay-2026-12-30/Draft-R387/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R387/Shape-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Shape387.classify`](../papers/relay-2026-12-30/Draft-R387/Shape.lean#L10) | The records and all one-cell moves follow from the two local square rules. Include a null move at each vertex to handle equal paths. | — |

## Draft-R388.Orbit

[Open `papers/relay-2026-12-30/Draft-R388/Orbit.lean`](../papers/relay-2026-12-30/Draft-R388/Orbit.lean) · 89 lines · [Study](../papers/relay-2026-12-30/Draft-R388/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R388/Orbit-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Orbit388.exchange`](../papers/relay-2026-12-30/Draft-R388/Orbit.lean#L15) | — | — |
| [`Orbit388.move`](../papers/relay-2026-12-30/Draft-R388/Orbit.lean#L20) | — | — |
| [`Orbit388.transfer`](../papers/relay-2026-12-30/Draft-R388/Orbit.lean#L39) | — | — |
| [`Orbit388.jets`](../papers/relay-2026-12-30/Draft-R388/Orbit.lean#L57) | — | — |
| [`Orbit388.localized`](../papers/relay-2026-12-30/Draft-R388/Orbit.lean#L78) | — | — |

## Draft-R388.Score

[Open `papers/relay-2026-12-30/Draft-R388/Score.lean`](../papers/relay-2026-12-30/Draft-R388/Score.lean) · 57 lines · [Study](../papers/relay-2026-12-30/Draft-R388/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R388/Score-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Score388.parity`](../papers/relay-2026-12-30/Draft-R388/Score.lean#L8) | Pick a changed site as the first one. For at least one more active site, exactly half the remaining sign patterns are even, by pairing them. | — |
| [`Score388.mixed`](../papers/relay-2026-12-30/Draft-R388/Score.lean#L16) | — | — |
| [`Score388.stable_site`](../papers/relay-2026-12-30/Draft-R388/Score.lean#L19) | — | — |
| [`Score388.read_product`](../papers/relay-2026-12-30/Draft-R388/Score.lean#L24) | — | — |
| [`Score388.no_contact`](../papers/relay-2026-12-30/Draft-R388/Score.lean#L28) | — | — |
| [`Score388.gap`](../papers/relay-2026-12-30/Draft-R388/Score.lean#L33) | — | — |
| [`Score388.moments`](../papers/relay-2026-12-30/Draft-R388/Score.lean#L38) | — | — |

## Draft-R388.Shared

[Open `papers/relay-2026-12-30/Draft-R388/Shared.lean`](../papers/relay-2026-12-30/Draft-R388/Shared.lean) · 70 lines · [Study](../papers/relay-2026-12-30/Draft-R388/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R388/Shared-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Shared388.residual`](../papers/relay-2026-12-30/Draft-R388/Shared.lean#L10) | The component orthogonal to the hidden subspace commutes with it. | — |
| [`Shared388.unique_minimum`](../papers/relay-2026-12-30/Draft-R388/Shared.lean#L26) | — | — |
| [`Shared388.invariant_space`](../papers/relay-2026-12-30/Draft-R388/Shared.lean#L46) | — | — |
| [`Shared388.maximal_space`](../papers/relay-2026-12-30/Draft-R388/Shared.lean#L56) | — | — |

## Draft-R389.All

[Open `papers/relay-2026-12-30/Draft-R389/All.lean`](../papers/relay-2026-12-30/Draft-R389/All.lean) · 106 lines · [Study](../papers/relay-2026-12-30/Draft-R389/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R389/All-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`All389.firstStep`](../papers/relay-2026-12-30/Draft-R389/All.lean#L12) | — | — |
| [`All389.steps`](../papers/relay-2026-12-30/Draft-R389/All.lean#L29) | — | — |
| [`All389.clock`](../papers/relay-2026-12-30/Draft-R389/All.lean#L84) | — | — |

## Draft-R389.Derive

[Open `papers/relay-2026-12-30/Draft-R389/Derive.lean`](../papers/relay-2026-12-30/Draft-R389/Derive.lean) · 88 lines · [Study](../papers/relay-2026-12-30/Draft-R389/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R389/Derive-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Derive389.packing`](../papers/relay-2026-12-30/Draft-R389/Derive.lean#L22) | — | — |
| [`Derive389.refine_hits`](../papers/relay-2026-12-30/Draft-R389/Derive.lean#L52) | — | — |
| [`Derive389.many`](../papers/relay-2026-12-30/Draft-R389/Derive.lean#L59) | — | — |
| [`Derive389.clock`](../papers/relay-2026-12-30/Draft-R389/Derive.lean#L71) | — | — |

## Draft-R389.Pack

[Open `papers/relay-2026-12-30/Draft-R389/Pack.lean`](../papers/relay-2026-12-30/Draft-R389/Pack.lean) · 96 lines · [Study](../papers/relay-2026-12-30/Draft-R389/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R389/Pack-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Pack389.endpoints`](../papers/relay-2026-12-30/Draft-R389/Pack.lean#L15) | — | — |
| [`Pack389.earlier`](../papers/relay-2026-12-30/Draft-R389/Pack.lean#L20) | — | — |
| [`Pack389.join`](../papers/relay-2026-12-30/Draft-R389/Pack.lean#L25) | — | — |
| [`Pack389.divide`](../papers/relay-2026-12-30/Draft-R389/Pack.lean#L32) | — | — |
| [`Pack389.transport`](../papers/relay-2026-12-30/Draft-R389/Pack.lean#L42) | — | — |
| [`Pack389.pull`](../papers/relay-2026-12-30/Draft-R389/Pack.lean#L52) | — | — |
| [`Pack389.move`](../papers/relay-2026-12-30/Draft-R389/Pack.lean#L68) | — | — |
| [`Pack389.crossing`](../papers/relay-2026-12-30/Draft-R389/Pack.lean#L75) | — | — |
| [`Pack389.reflects`](../papers/relay-2026-12-30/Draft-R389/Pack.lean#L82) | — | — |

## Draft-R389.Time

[Open `papers/relay-2026-12-30/Draft-R389/Time.lean`](../papers/relay-2026-12-30/Draft-R389/Time.lean) · 183 lines · [Study](../papers/relay-2026-12-30/Draft-R389/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R389/Time-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Time389.repeats`](../papers/relay-2026-12-30/Draft-R389/Time.lean#L29) | — | — |
| [`Time389.zero_ratio`](../papers/relay-2026-12-30/Draft-R389/Time.lean#L51) | — | — |
| [`Time389.bound_ratio`](../papers/relay-2026-12-30/Draft-R389/Time.lean#L55) | — | — |
| [`Time389.read`](../papers/relay-2026-12-30/Draft-R389/Time.lean#L63) | — | — |
| [`Time389.squeeze`](../papers/relay-2026-12-30/Draft-R389/Time.lean#L85) | — | — |
| [`Time389.add`](../papers/relay-2026-12-30/Draft-R389/Time.lean#L94) | — | — |
| [`Time389.scale`](../papers/relay-2026-12-30/Draft-R389/Time.lean#L113) | — | — |
| [`Time389.unique`](../papers/relay-2026-12-30/Draft-R389/Time.lean#L138) | — | — |

## Draft-R390.Lag

[Open `papers/relay-2026-12-30/Draft-R390/Lag.lean`](../papers/relay-2026-12-30/Draft-R390/Lag.lean) · 54 lines · [Study](../papers/relay-2026-12-30/Draft-R390/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R390/Lag-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Lag390.through`](../papers/relay-2026-12-30/Draft-R390/Lag.lean#L13) | — | — |
| [`Lag390.first`](../papers/relay-2026-12-30/Draft-R390/Lag.lean#L23) | — | — |
| [`Lag390.contrast`](../papers/relay-2026-12-30/Draft-R390/Lag.lean#L32) | — | — |
| [`Lag390.signed`](../papers/relay-2026-12-30/Draft-R390/Lag.lean#L41) | — | — |

## Draft-R390.Record

[Open `papers/relay-2026-12-30/Draft-R390/Record.lean`](../papers/relay-2026-12-30/Draft-R390/Record.lean) · 107 lines · [Study](../papers/relay-2026-12-30/Draft-R390/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R390/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record390.conservation`](../papers/relay-2026-12-30/Draft-R390/Record.lean#L26) | — | — |
| [`Record390.rate`](../papers/relay-2026-12-30/Draft-R390/Record.lean#L45) | — | — |
| [`Record390.edge`](../papers/relay-2026-12-30/Draft-R390/Record.lean#L55) | — | — |
| [`Record390.error`](../papers/relay-2026-12-30/Draft-R390/Record.lean#L61) | — | — |
| [`Record390.window`](../papers/relay-2026-12-30/Draft-R390/Record.lean#L74) | — | — |
| [`Record390.price`](../papers/relay-2026-12-30/Draft-R390/Record.lean#L92) | — | — |

## Draft-R391.Orientation

[Open `papers/relay-2026-12-30/Draft-R391/Orientation.lean`](../papers/relay-2026-12-30/Draft-R391/Orientation.lean) · 77 lines · [Study](../papers/relay-2026-12-30/Draft-R391/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R391/Orientation-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Orientation391.gap`](../papers/relay-2026-12-30/Draft-R391/Orientation.lean#L10) | — | — |
| [`Orientation391.saturate`](../papers/relay-2026-12-30/Draft-R391/Orientation.lean#L16) | — | — |
| [`Orientation391.align`](../papers/relay-2026-12-30/Draft-R391/Orientation.lean#L22) | — | — |
| [`Orientation391.approxAlign`](../papers/relay-2026-12-30/Draft-R391/Orientation.lean#L42) | — | — |
| [`Orientation391.correlation`](../papers/relay-2026-12-30/Draft-R391/Orientation.lean#L50) | — | — |
| [`Orientation391.component`](../papers/relay-2026-12-30/Draft-R391/Orientation.lean#L57) | — | — |

## Draft-R391.Window

[Open `papers/relay-2026-12-30/Draft-R391/Window.lean`](../papers/relay-2026-12-30/Draft-R391/Window.lean) · 50 lines · [Study](../papers/relay-2026-12-30/Draft-R391/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R391/Window-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Window391.triangular`](../papers/relay-2026-12-30/Draft-R391/Window.lean#L9) | — | — |
| [`Window391.inverse`](../papers/relay-2026-12-30/Draft-R391/Window.lean#L19) | — | — |
| [`Window391.certify`](../papers/relay-2026-12-30/Draft-R391/Window.lean#L25) | — | — |

## Draft-R392.Network

[Open `papers/relay-2026-12-30/Draft-R392/Network.lean`](../papers/relay-2026-12-30/Draft-R392/Network.lean) · 68 lines · [Study](../papers/relay-2026-12-30/Draft-R392/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R392/Network-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Network392.oneSlot`](../papers/relay-2026-12-30/Draft-R392/Network.lean#L8) | — | — |
| [`Network392.information`](../papers/relay-2026-12-30/Draft-R392/Network.lean#L18) | — | — |
| [`Network392.optimal`](../papers/relay-2026-12-30/Draft-R392/Network.lean#L29) | Equal log moments for the affine density imply the exact gap identity. The two arrays have the same total mass, with unit reference weights. | — |
| [`Network392.coupling`](../papers/relay-2026-12-30/Draft-R392/Network.lean#L48) | — | — |
| [`Network392.range`](../papers/relay-2026-12-30/Draft-R392/Network.lean#L54) | — | — |

## Draft-R392.Price

[Open `papers/relay-2026-12-30/Draft-R392/Price.lean`](../papers/relay-2026-12-30/Draft-R392/Price.lean) · 69 lines · [Study](../papers/relay-2026-12-30/Draft-R392/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R392/Price-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Price392.centre`](../papers/relay-2026-12-30/Draft-R392/Price.lean#L9) | — | — |
| [`Price392.repeatCost`](../papers/relay-2026-12-30/Draft-R392/Price.lean#L15) | — | — |
| [`Price392.comparison`](../papers/relay-2026-12-30/Draft-R392/Price.lean#L25) | — | — |
| [`Price392.cost`](../papers/relay-2026-12-30/Draft-R392/Price.lean#L44) | — | — |
| [`Price392.telescope`](../papers/relay-2026-12-30/Draft-R392/Price.lean#L54) | — | — |

## Draft-R392.Tail

[Open `papers/relay-2026-12-30/Draft-R392/Tail.lean`](../papers/relay-2026-12-30/Draft-R392/Tail.lean) · 54 lines · [Study](../papers/relay-2026-12-30/Draft-R392/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R392/Tail-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Tail392.split`](../papers/relay-2026-12-30/Draft-R392/Tail.lean#L8) | — | — |
| [`Tail392.difference`](../papers/relay-2026-12-30/Draft-R392/Tail.lean#L12) | — | — |
| [`Tail392.pair`](../papers/relay-2026-12-30/Draft-R392/Tail.lean#L17) | — | — |
| [`Tail392.game`](../papers/relay-2026-12-30/Draft-R392/Tail.lean#L24) | — | — |
| [`Tail392.audit`](../papers/relay-2026-12-30/Draft-R392/Tail.lean#L29) | — | — |
| [`Tail392.iterate`](../papers/relay-2026-12-30/Draft-R392/Tail.lean#L38) | — | — |

## Draft-R393.Access

[Open `papers/relay-2026-12-30/Draft-R393/Access.lean`](../papers/relay-2026-12-30/Draft-R393/Access.lean) · 77 lines · [Study](../papers/relay-2026-12-30/Draft-R393/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R393/Access-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Access393.sumBound`](../papers/relay-2026-12-30/Draft-R393/Access.lean#L12) | — | — |
| [`Access393.step`](../papers/relay-2026-12-30/Draft-R393/Access.lean#L18) | — | — |
| [`Access393.rounds`](../papers/relay-2026-12-30/Draft-R393/Access.lean#L35) | — | — |
| [`Access393.visible`](../papers/relay-2026-12-30/Draft-R393/Access.lean#L46) | A subspace on which some event gives a strictly different value for every nonzero input avoids the kernel of f - g. | — |
| [`Access393.budget`](../papers/relay-2026-12-30/Draft-R393/Access.lean#L64) | — | — |

## Draft-R393.Challenge

[Open `papers/relay-2026-12-30/Draft-R393/Challenge.lean`](../papers/relay-2026-12-30/Draft-R393/Challenge.lean) · 67 lines · [Study](../papers/relay-2026-12-30/Draft-R393/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R393/Challenge-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Challenge393.thermal`](../papers/relay-2026-12-30/Draft-R393/Challenge.lean#L13) | — | — |
| [`Challenge393.accept`](../papers/relay-2026-12-30/Draft-R393/Challenge.lean#L31) | — | — |
| [`Challenge393.visibleLoss`](../papers/relay-2026-12-30/Draft-R393/Challenge.lean#L53) | — | — |
| [`Challenge393.leak`](../papers/relay-2026-12-30/Draft-R393/Challenge.lean#L55) | — | — |
| [`Challenge393.calls64`](../papers/relay-2026-12-30/Draft-R393/Challenge.lean#L57) | — | — |

## Draft-R393.Layers

[Open `papers/relay-2026-12-30/Draft-R393/Layers.lean`](../papers/relay-2026-12-30/Draft-R393/Layers.lean) · 76 lines · [Study](../papers/relay-2026-12-30/Draft-R393/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R393/Layers-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Layers393.propagation`](../papers/relay-2026-12-30/Draft-R393/Layers.lean#L10) | — | — |
| [`Layers393.negativeCost`](../papers/relay-2026-12-30/Draft-R393/Layers.lean#L26) | — | — |
| [`Layers393.absoluteCost`](../papers/relay-2026-12-30/Draft-R393/Layers.lean#L34) | — | — |
| [`Layers393.tangent`](../papers/relay-2026-12-30/Draft-R393/Layers.lean#L45) | — | — |
| [`Layers393.compare`](../papers/relay-2026-12-30/Draft-R393/Layers.lean#L50) | — | — |

## Draft-R393.Pointer

[Open `papers/relay-2026-12-30/Draft-R393/Pointer.lean`](../papers/relay-2026-12-30/Draft-R393/Pointer.lean) · 86 lines · [Study](../papers/relay-2026-12-30/Draft-R393/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R393/Pointer-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Pointer393.certificate`](../papers/relay-2026-12-30/Draft-R393/Pointer.lean#L9) | — | — |
| [`Pointer393.many`](../papers/relay-2026-12-30/Draft-R393/Pointer.lean#L19) | — | — |
| [`Pointer393.rearrange`](../papers/relay-2026-12-30/Draft-R393/Pointer.lean#L32) | — | — |
| [`Pointer393.full`](../papers/relay-2026-12-30/Draft-R393/Pointer.lean#L42) | — | — |
| [`Pointer393.tracial`](../papers/relay-2026-12-30/Draft-R393/Pointer.lean#L55) | — | — |
| [`Pointer393.hold`](../papers/relay-2026-12-30/Draft-R393/Pointer.lean#L62) | Stable all-yes branch with a single integrated error budget. | — |
| [`Pointer393.ceiling`](../papers/relay-2026-12-30/Draft-R393/Pointer.lean#L72) | — | — |

## Draft-R394.Pairs

[Open `papers/relay-2026-12-30/Draft-R394/Pairs.lean`](../papers/relay-2026-12-30/Draft-R394/Pairs.lean) · 72 lines · [Study](../papers/relay-2026-12-30/Draft-R394/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R394/Pairs-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Pairs394.averagePrice`](../papers/relay-2026-12-30/Draft-R394/Pairs.lean#L9) | — | — |
| [`Pairs394.detector`](../papers/relay-2026-12-30/Draft-R394/Pairs.lean#L20) | — | — |
| [`Pairs394.exclusion`](../papers/relay-2026-12-30/Draft-R394/Pairs.lean#L29) | — | — |
| [`Pairs394.allocate`](../papers/relay-2026-12-30/Draft-R394/Pairs.lean#L35) | — | — |
| [`Pairs394.rounded`](../papers/relay-2026-12-30/Draft-R394/Pairs.lean#L47) | — | — |
| [`Pairs394.fixedSize`](../papers/relay-2026-12-30/Draft-R394/Pairs.lean#L58) | — | — |

## Draft-R394.Rank

[Open `papers/relay-2026-12-30/Draft-R394/Rank.lean`](../papers/relay-2026-12-30/Draft-R394/Rank.lean) · 141 lines · [Study](../papers/relay-2026-12-30/Draft-R394/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R394/Rank-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Rank394.fits`](../papers/relay-2026-12-30/Draft-R394/Rank.lean#L18) | — | — |
| [`Rank394.recover`](../papers/relay-2026-12-30/Draft-R394/Rank.lean#L25) | — | — |
| [`Rank394.noCollision`](../papers/relay-2026-12-30/Draft-R394/Rank.lean#L30) | A label may be reused on different layers without collisions. | — |
| [`Rank394.occupied`](../papers/relay-2026-12-30/Draft-R394/Rank.lean#L40) | Every in-range pair is in the image exactly when its decoded rank is present. This handles the possibly incomplete last label. | — |
| [`Rank394.layerCapacity`](../papers/relay-2026-12-30/Draft-R394/Rank.lean#L51) | The bound applies even to a freely chosen injection within a layer. | — |
| [`Rank394.ceilFits`](../papers/relay-2026-12-30/Draft-R394/Rank.lean#L69) | Ceiling division with a positive denominator, including an empty source. | — |
| [`Rank394.optimal`](../papers/relay-2026-12-30/Draft-R394/Rank.lean#L80) | The maximum of the layer ceilings is necessary and sufficient for arbitrary within-layer encodings. For l ≤ k on S, noCollision proves simultaneous achievability by the explicit encoder above. | — |
| [`Rank394.exactBudget`](../papers/relay-2026-12-30/Draft-R394/Rank.lean#L94) | Exact threshold for the explicit code over the whole selected set. If the cap fails, the first rank beyond the available slots is a witness. | — |
| [`Rank394.binary`](../papers/relay-2026-12-30/Draft-R394/Rank.lean#L119) | A single choice of D guarantees all three output bounds for binary weight layers and allows exact recovery across their union. | — |

## Draft-R395.Memory

[Open `papers/relay-2026-12-30/Draft-R395/Memory.lean`](../papers/relay-2026-12-30/Draft-R395/Memory.lean) · 65 lines · [Study](../papers/relay-2026-12-30/Draft-R395/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R395/Memory-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Memory395.comparison`](../papers/relay-2026-12-30/Draft-R395/Memory.lean#L9) | — | — |
| [`Memory395.primitive`](../papers/relay-2026-12-30/Draft-R395/Memory.lean#L20) | — | — |
| [`Memory395.interpolation`](../papers/relay-2026-12-30/Draft-R395/Memory.lean#L27) | — | — |
| [`Memory395.multilevel`](../papers/relay-2026-12-30/Draft-R395/Memory.lean#L40) | — | — |
| [`Memory395.current`](../papers/relay-2026-12-30/Draft-R395/Memory.lean#L47) | — | — |

## Draft-R396.Contact

[Open `papers/relay-2026-12-30/Draft-R396/Contact.lean`](../papers/relay-2026-12-30/Draft-R396/Contact.lean) · 173 lines · [Study](../papers/relay-2026-12-30/Draft-R396/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R396/Contact-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Contact396.moveSign`](../papers/relay-2026-12-30/Draft-R396/Contact.lean#L13) | — | — |
| [`Contact396.signInner`](../papers/relay-2026-12-30/Draft-R396/Contact.lean#L21) | — | — |
| [`Contact396.rotationInner`](../papers/relay-2026-12-30/Draft-R396/Contact.lean#L25) | — | — |
| [`Contact396.rotationNorm`](../papers/relay-2026-12-30/Draft-R396/Contact.lean#L38) | — | — |
| [`Contact396.moveRotation`](../papers/relay-2026-12-30/Draft-R396/Contact.lean#L44) | — | — |
| [`Contact396.contactNorm`](../papers/relay-2026-12-30/Draft-R396/Contact.lean#L51) | — | — |
| [`Contact396.frozenNorm`](../papers/relay-2026-12-30/Draft-R396/Contact.lean#L56) | — | — |
| [`Contact396.meanSquare`](../papers/relay-2026-12-30/Draft-R396/Contact.lean#L66) | — | — |
| [`Contact396.halfSquare`](../papers/relay-2026-12-30/Draft-R396/Contact.lean#L82) | The time-ordered integrand is extended by zero on the other half of the square. | — |
| [`Contact396.integratedError`](../papers/relay-2026-12-30/Draft-R396/Contact.lean#L93) | Integrating a variation-of-constants bound over any probability space of times. | — |
| [`Contact396.comparison`](../papers/relay-2026-12-30/Draft-R396/Contact.lean#L123) | The integrand may include the frozen comparison rotation. The integral bound and integrability are inputs. No discretization of the inspection time is used. | — |
| [`Contact396.undoSign`](../papers/relay-2026-12-30/Draft-R396/Contact.lean#L145) | Convert conditional sign errors into a bound at the actual polarization. | — |

## Draft-R396.Controls

[Open `papers/relay-2026-12-30/Draft-R396/Controls.lean`](../papers/relay-2026-12-30/Draft-R396/Controls.lean) · 312 lines · [Study](../papers/relay-2026-12-30/Draft-R396/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R396/Controls-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Controls396.memSector`](../papers/relay-2026-12-30/Draft-R396/Controls.lean#L14) | — | — |
| [`Controls396.fixedSector`](../papers/relay-2026-12-30/Draft-R396/Controls.lean#L17) | — | — |
| [`Controls396.twice`](../papers/relay-2026-12-30/Draft-R396/Controls.lean#L19) | — | — |
| [`Controls396.anticommute`](../papers/relay-2026-12-30/Draft-R396/Controls.lean#L22) | — | — |
| [`Controls396.negativeSector`](../papers/relay-2026-12-30/Draft-R396/Controls.lean#L25) | — | — |
| [`Controls396.projValue`](../papers/relay-2026-12-30/Draft-R396/Controls.lean#L43) | — | — |
| [`Controls396.projFixed`](../papers/relay-2026-12-30/Draft-R396/Controls.lean#L46) | — | — |
| [`Controls396.projKillsFlip`](../papers/relay-2026-12-30/Draft-R396/Controls.lean#L50) | — | — |
| [`Controls396.decompose`](../papers/relay-2026-12-30/Draft-R396/Controls.lean#L56) | — | — |
| [`Controls396.splitForward`](../papers/relay-2026-12-30/Draft-R396/Controls.lean#L76) | — | — |
| [`Controls396.splitInverse`](../papers/relay-2026-12-30/Draft-R396/Controls.lean#L79) | — | — |
| [`Controls396.swapAction`](../papers/relay-2026-12-30/Draft-R396/Controls.lean#L82) | — | — |
| [`Controls396.projAfterSign`](../papers/relay-2026-12-30/Draft-R396/Controls.lean#L87) | — | — |
| [`Controls396.signAction`](../papers/relay-2026-12-30/Draft-R396/Controls.lean#L91) | — | — |
| [`Controls396.commuteAt`](../papers/relay-2026-12-30/Draft-R396/Controls.lean#L97) | — | — |
| [`Controls396.projCommutes`](../papers/relay-2026-12-30/Draft-R396/Controls.lean#L108) | — | — |
| [`Controls396.repeatedAction`](../papers/relay-2026-12-30/Draft-R396/Controls.lean#L114) | — | — |
| [`Controls396.commutant`](../papers/relay-2026-12-30/Draft-R396/Controls.lean#L122) | — | — |
| [`Controls396.splitDimension`](../papers/relay-2026-12-30/Draft-R396/Controls.lean#L155) | — | — |
| [`Controls396.restrictSign`](../papers/relay-2026-12-30/Draft-R396/Controls.lean#L160) | — | — |
| [`Controls396.restrictCommute`](../papers/relay-2026-12-30/Draft-R396/Controls.lean#L167) | — | — |
| [`Controls396.restrictAnti`](../papers/relay-2026-12-30/Draft-R396/Controls.lean#L174) | — | — |
| [`Controls396.dimensionMultiple`](../papers/relay-2026-12-30/Draft-R396/Controls.lean#L182) | Iterated separation. No tensor product or dimension multiple is assumed. | — |
| [`Controls396.scalarOnLine`](../papers/relay-2026-12-30/Draft-R396/Controls.lean#L205) | — | — |
| [`Controls396.minimalCommutant`](../papers/relay-2026-12-30/Draft-R396/Controls.lean#L220) | At the minimum nonzero dimension a common commuting operator is scalar. | — |
| [`Controls396.orthogonalSectors`](../papers/relay-2026-12-30/Draft-R396/Controls.lean#L256) | — | — |
| [`Controls396.joinInner`](../papers/relay-2026-12-30/Draft-R396/Controls.lean#L265) | — | — |
| [`Controls396.splitInner`](../papers/relay-2026-12-30/Draft-R396/Controls.lean#L275) | The linear coordinates preserve the sum inner product on two sectors. | — |

## Draft-R396.Delays

[Open `papers/relay-2026-12-30/Draft-R396/Delays.lean`](../papers/relay-2026-12-30/Draft-R396/Delays.lean) · 157 lines · [Study](../papers/relay-2026-12-30/Draft-R396/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R396/Delays-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Delays396.residual`](../papers/relay-2026-12-30/Draft-R396/Delays.lean#L17) | The exact residual, with no hypothesis on the Gram entries. | — |
| [`Delays396.recurrence`](../papers/relay-2026-12-30/Draft-R396/Delays.lean#L26) | Works for a common squared norm of zero as well. | — |
| [`Delays396.singleDelay`](../papers/relay-2026-12-30/Draft-R396/Delays.lean#L32) | — | — |
| [`Delays396.stepSize`](../papers/relay-2026-12-30/Draft-R396/Delays.lean#L37) | — | — |
| [`Delays396.nextStep`](../papers/relay-2026-12-30/Draft-R396/Delays.lean#L42) | — | — |
| [`Delays396.skippedStep`](../papers/relay-2026-12-30/Draft-R396/Delays.lean#L49) | — | — |
| [`Delays396.linkedDelay`](../papers/relay-2026-12-30/Draft-R396/Delays.lean#L56) | — | — |
| [`Delays396.thirdOrder`](../papers/relay-2026-12-30/Draft-R396/Delays.lean#L64) | — | — |
| [`Delays396.singleRobust`](../papers/relay-2026-12-30/Draft-R396/Delays.lean#L75) | With exactly unit lengths, the worst-case squared error in the single recurrence is at most ten times the uniform correlation error. | — |
| [`Delays396.linkResidual`](../papers/relay-2026-12-30/Draft-R396/Delays.lean#L87) | — | — |
| [`Delays396.linkRobust`](../papers/relay-2026-12-30/Draft-R396/Delays.lean#L100) | A uniform error bound for all six off-diagonal correlations. | — |
| [`Delays396.faithfulSingle`](../papers/relay-2026-12-30/Draft-R396/Delays.lean#L123) | An injective real-linear weighting transfers the vector recurrence to the operators. | — |
| [`Delays396.faithfulLink`](../papers/relay-2026-12-30/Draft-R396/Delays.lean#L132) | — | — |

## Draft-R396.Fields

[Open `papers/relay-2026-12-30/Draft-R396/Fields.lean`](../papers/relay-2026-12-30/Draft-R396/Fields.lean) · 97 lines · [Study](../papers/relay-2026-12-30/Draft-R396/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R396/Fields-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Fields396.twoColumns`](../papers/relay-2026-12-30/Draft-R396/Fields.lean#L15) | — | — |
| [`Fields396.projectionInner`](../papers/relay-2026-12-30/Draft-R396/Fields.lean#L27) | — | — |
| [`Fields396.projectionResidual`](../papers/relay-2026-12-30/Draft-R396/Fields.lean#L32) | — | — |
| [`Fields396.twoComponents`](../papers/relay-2026-12-30/Draft-R396/Fields.lean#L37) | — | — |
| [`Fields396.twoAxisGap`](../papers/relay-2026-12-30/Draft-R396/Fields.lean#L61) | — | — |
| [`Fields396.absorb`](../papers/relay-2026-12-30/Draft-R396/Fields.lean#L67) | — | — |
| [`Fields396.summedGap`](../papers/relay-2026-12-30/Draft-R396/Fields.lean#L73) | — | — |
| [`Fields396.residualCertificate`](../papers/relay-2026-12-30/Draft-R396/Fields.lean#L81) | — | — |

## Draft-R396.Fringes

[Open `papers/relay-2026-12-30/Draft-R396/Fringes.lean`](../papers/relay-2026-12-30/Draft-R396/Fringes.lean) · 264 lines · [Study](../papers/relay-2026-12-30/Draft-R396/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R396/Fringes-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Fringes396.cancelTwo`](../papers/relay-2026-12-30/Draft-R396/Fringes.lean#L15) | — | — |
| [`Fringes396.cancelFour`](../papers/relay-2026-12-30/Draft-R396/Fringes.lean#L21) | — | — |
| [`Fringes396.cancelSign`](../papers/relay-2026-12-30/Draft-R396/Fringes.lean#L29) | — | — |
| [`Fringes396.evenProduct`](../papers/relay-2026-12-30/Draft-R396/Fringes.lean#L35) | — | — |
| [`Fringes396.oddProduct`](../papers/relay-2026-12-30/Draft-R396/Fringes.lean#L39) | — | — |
| [`Fringes396.productOdd`](../papers/relay-2026-12-30/Draft-R396/Fringes.lean#L43) | — | — |
| [`Fringes396.squareEven`](../papers/relay-2026-12-30/Draft-R396/Fringes.lean#L47) | — | — |
| [`Fringes396.bracketOdd`](../papers/relay-2026-12-30/Draft-R396/Fringes.lean#L50) | — | — |
| [`Fringes396.oddBracket`](../papers/relay-2026-12-30/Draft-R396/Fringes.lean#L56) | — | — |
| [`Fringes396.bracketEven`](../papers/relay-2026-12-30/Draft-R396/Fringes.lean#L62) | — | — |
| [`Fringes396.firstFringe`](../papers/relay-2026-12-30/Draft-R396/Fringes.lean#L67) | — | — |
| [`Fringes396.secondFringe`](../papers/relay-2026-12-30/Draft-R396/Fringes.lean#L73) | — | — |
| [`Fringes396.parityZero`](../papers/relay-2026-12-30/Draft-R396/Fringes.lean#L81) | — | — |
| [`Fringes396.singleExtraction`](../papers/relay-2026-12-30/Draft-R396/Fringes.lean#L90) | The single second derivative fixes the strength and the commuting remainder. | — |
| [`Fringes396.pairedFringe`](../papers/relay-2026-12-30/Draft-R396/Fringes.lean#L111) | A second contact adds exactly one mixed term. Here A is its even part and F its part odd under the second sign. | — |
| [`Fringes396.oddProjection`](../papers/relay-2026-12-30/Draft-R396/Fringes.lean#L122) | — | — |
| [`Fringes396.dephase`](../papers/relay-2026-12-30/Draft-R396/Fringes.lean#L137) | — | — |
| [`Fringes396.squareBracket`](../papers/relay-2026-12-30/Draft-R396/Fringes.lean#L164) | Squaring the returning sign yields the maximal commutator equation. | — |
| [`Fringes396.antiSquare`](../papers/relay-2026-12-30/Draft-R396/Fringes.lean#L177) | — | — |
| [`Fringes396.symmetricZero`](../papers/relay-2026-12-30/Draft-R396/Fringes.lean#L192) | — | — |
| [`Fringes396.symmetricAnti`](../papers/relay-2026-12-30/Draft-R396/Fringes.lean#L199) | — | — |
| [`Fringes396.antiFromSquare`](../papers/relay-2026-12-30/Draft-R396/Fringes.lean#L206) | — | — |
| [`Fringes396.twoFringes`](../papers/relay-2026-12-30/Draft-R396/Fringes.lean#L215) | Two single-contact second derivatives and the dephased joint half-period force both calibrated odd parts, and their anticommutation. Here Q,W are the questions, B,F the odd parts, C,A the even parts and U the returned sign. | — |

## Draft-R396.SpeedTest

[Open `papers/relay-2026-12-30/Draft-R396/SpeedTest.lean`](../papers/relay-2026-12-30/Draft-R396/SpeedTest.lean) · 61 lines · [Study](../papers/relay-2026-12-30/Draft-R396/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R396/SpeedTest-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Speed396.quarterArc`](../papers/relay-2026-12-30/Draft-R396/SpeedTest.lean#L16) | — | — |
| [`Speed396.angularBound`](../papers/relay-2026-12-30/Draft-R396/SpeedTest.lean#L29) | — | — |
| [`Speed396.detector`](../papers/relay-2026-12-30/Draft-R396/SpeedTest.lean#L38) | — | — |
| [`Speed396.exactVariance`](../papers/relay-2026-12-30/Draft-R396/SpeedTest.lean#L47) | — | — |

## Draft-R397.Algebra

[Open `papers/relay-2026-12-30/Draft-R397/Algebra.lean`](../papers/relay-2026-12-30/Draft-R397/Algebra.lean) · 204 lines · [Study](../papers/relay-2026-12-30/Draft-R397/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R397/Algebra-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Algebra397.firstDerivative`](../papers/relay-2026-12-30/Draft-R397/Algebra.lean#L14) | — | — |
| [`Algebra397.centralWithB`](../papers/relay-2026-12-30/Draft-R397/Algebra.lean#L22) | — | — |
| [`Algebra397.centralWithQ`](../papers/relay-2026-12-30/Draft-R397/Algebra.lean#L26) | — | — |
| [`Algebra397.centralWithK`](../papers/relay-2026-12-30/Draft-R397/Algebra.lean#L29) | — | — |
| [`Algebra397.centralSquare`](../papers/relay-2026-12-30/Draft-R397/Algebra.lean#L33) | — | — |
| [`Algebra397.terminalSquare`](../papers/relay-2026-12-30/Draft-R397/Algebra.lean#L37) | — | — |
| [`Algebra397.middleSign`](../papers/relay-2026-12-30/Draft-R397/Algebra.lean#L44) | — | — |
| [`Algebra397.terminalWithB`](../papers/relay-2026-12-30/Draft-R397/Algebra.lean#L50) | — | — |
| [`Algebra397.terminalWithM`](../papers/relay-2026-12-30/Draft-R397/Algebra.lean#L55) | — | — |
| [`Algebra397.terminalWithK`](../papers/relay-2026-12-30/Draft-R397/Algebra.lean#L66) | — | — |
| [`Algebra397.derivativeResidual`](../papers/relay-2026-12-30/Draft-R397/Algebra.lean#L73) | After the involution test the derivative discrepancy contains just one bracket. | — |
| [`Algebra397.cancelEnds`](../papers/relay-2026-12-30/Draft-R397/Algebra.lean#L84) | — | — |
| [`Algebra397.endpointIff`](../papers/relay-2026-12-30/Draft-R397/Algebra.lean#L93) | — | — |
| [`Algebra397.normalForm`](../papers/relay-2026-12-30/Draft-R397/Algebra.lean#L111) | The central sign is determined uniquely by Q and the middle term. | — |
| [`Algebra397.converse`](../papers/relay-2026-12-30/Draft-R397/Algebra.lean#L132) | — | — |
| [`Algebra397.symmetricSign`](../papers/relay-2026-12-30/Draft-R397/Algebra.lean#L146) | With Hermitian input signs, the extracted central sign is Hermitian. | — |
| [`Algebra397.acceleration`](../papers/relay-2026-12-30/Draft-R397/Algebra.lean#L152) | — | — |
| [`Algebra397.productFromAcceleration`](../papers/relay-2026-12-30/Draft-R397/Algebra.lean#L173) | The normalized second derivative supplies the terminal product, with no assumption of a bound on H. | — |

## Draft-R397.Center

[Open `papers/relay-2026-12-30/Draft-R397/Center.lean`](../papers/relay-2026-12-30/Draft-R397/Center.lean) · 204 lines · [Study](../papers/relay-2026-12-30/Draft-R397/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R397/Center-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Center397.antiProduct`](../papers/relay-2026-12-30/Draft-R397/Center.lean#L11) | — | — |
| [`Center397.antiBracket`](../papers/relay-2026-12-30/Draft-R397/Center.lean#L15) | — | — |
| [`Center397.antiSquare`](../papers/relay-2026-12-30/Draft-R397/Center.lean#L19) | — | — |
| [`Center397.commuteSquare`](../papers/relay-2026-12-30/Draft-R397/Center.lean#L22) | — | — |
| [`Center397.reflectEven`](../papers/relay-2026-12-30/Draft-R397/Center.lean#L30) | — | — |
| [`Center397.reflectOdd`](../papers/relay-2026-12-30/Draft-R397/Center.lean#L33) | — | — |
| [`Center397.reflectSum`](../papers/relay-2026-12-30/Draft-R397/Center.lean#L36) | — | — |
| [`Center397.reflectProduct`](../papers/relay-2026-12-30/Draft-R397/Center.lean#L40) | — | — |
| [`Center397.twiceCancel`](../papers/relay-2026-12-30/Draft-R397/Center.lean#L46) | — | — |
| [`Center397.separateSquare`](../papers/relay-2026-12-30/Draft-R397/Center.lean#L51) | — | — |
| [`Center397.oddFromCommutation`](../papers/relay-2026-12-30/Draft-R397/Center.lean#L66) | — | — |
| [`Center397.secondSquare`](../papers/relay-2026-12-30/Draft-R397/Center.lean#L80) | The square of the second odd part, extracted by reflection in X. | — |
| [`Center397.eigenZero`](../papers/relay-2026-12-30/Draft-R397/Center.lean#L106) | A commutator with T that commutes with T vanishes on each eigenvector. No division by an eigenvalue is used. | — |
| [`Center397.spectralCancel`](../papers/relay-2026-12-30/Draft-R397/Center.lean#L120) | — | — |
| [`Center397.oddVanish`](../papers/relay-2026-12-30/Draft-R397/Center.lean#L129) | The odd bracket already commutes with T itself. This proves the stronger vanishing of both terms even when T has a kernel. | — |
| [`Center397.centralSquare`](../papers/relay-2026-12-30/Draft-R397/Center.lean#L138) | — | — |
| [`Center397.normalCenter`](../papers/relay-2026-12-30/Draft-R397/Center.lean#L147) | Centrality under every displayed generator. The odd relation and the two anticommutations are consequences of the input signs. | — |
| [`Center397.centralBounds`](../papers/relay-2026-12-30/Draft-R397/Center.lean#L171) | The square parameter has numerical range in the closed unit interval. | — |

## Draft-R397.Joint

[Open `papers/relay-2026-12-30/Draft-R397/Joint.lean`](../papers/relay-2026-12-30/Draft-R397/Joint.lean) · 278 lines · [Study](../papers/relay-2026-12-30/Draft-R397/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R397/Joint-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Joint397.flipEven`](../papers/relay-2026-12-30/Draft-R397/Joint.lean#L14) | — | — |
| [`Joint397.flipOdd`](../papers/relay-2026-12-30/Draft-R397/Joint.lean#L18) | — | — |
| [`Joint397.flipAdd`](../papers/relay-2026-12-30/Draft-R397/Joint.lean#L22) | — | — |
| [`Joint397.flipNeg`](../papers/relay-2026-12-30/Draft-R397/Joint.lean#L26) | — | — |
| [`Joint397.flipProduct`](../papers/relay-2026-12-30/Draft-R397/Joint.lean#L30) | — | — |
| [`Joint397.squareProduct`](../papers/relay-2026-12-30/Draft-R397/Joint.lean#L37) | — | — |
| [`Joint397.survivingProduct`](../papers/relay-2026-12-30/Draft-R397/Joint.lean#L44) | Singly odd contributions have different parities and disappear. Only the two even factors and the two doubly odd factors survive. | — |
| [`Joint397.survivingLeft`](../papers/relay-2026-12-30/Draft-R397/Joint.lean#L57) | — | — |
| [`Joint397.survivingRight`](../papers/relay-2026-12-30/Draft-R397/Joint.lean#L66) | — | — |
| [`Joint397.normalize`](../papers/relay-2026-12-30/Draft-R397/Joint.lean#L79) | — | — |
| [`Joint397.flipScale`](../papers/relay-2026-12-30/Draft-R397/Joint.lean#L84) | — | — |
| [`Joint397.commutatorParity`](../papers/relay-2026-12-30/Draft-R397/Joint.lean#L88) | — | — |
| [`Joint397.doubleOddProduct`](../papers/relay-2026-12-30/Draft-R397/Joint.lean#L97) | — | — |
| [`Joint397.jointDephasing`](../papers/relay-2026-12-30/Draft-R397/Joint.lean#L107) | The moving signs are aQ + U + bCQ and aW + V - bCW. U and V collect the terms odd in exactly one question. | — |
| [`Joint397.collapse`](../papers/relay-2026-12-30/Draft-R397/Joint.lean#L141) | — | — |
| [`Joint397.jointEffect`](../papers/relay-2026-12-30/Draft-R397/Joint.lean#L156) | — | — |
| [`Joint397.jointExpectation`](../papers/relay-2026-12-30/Draft-R397/Joint.lean#L166) | — | — |
| [`Joint397.diagnostic`](../papers/relay-2026-12-30/Draft-R397/Joint.lean#L172) | — | — |
| [`Joint397.noDirectChange`](../papers/relay-2026-12-30/Draft-R397/Joint.lean#L179) | — | — |
| [`Joint397.heldOut`](../papers/relay-2026-12-30/Draft-R397/Joint.lean#L185) | — | — |
| [`Joint397.recoverOdd`](../papers/relay-2026-12-30/Draft-R397/Joint.lean#L192) | — | — |
| [`Joint397.crossParity`](../papers/relay-2026-12-30/Draft-R397/Joint.lean#L198) | — | — |
| [`Joint397.phaseSquare`](../papers/relay-2026-12-30/Draft-R397/Joint.lean#L212) | At the half period L = U + CQ. W commutes with U. The squared commutator therefore has no dependence on the singly odd part. | — |
| [`Joint397.commutatorNorm`](../papers/relay-2026-12-30/Draft-R397/Joint.lean#L236) | — | — |
| [`Joint397.phaseWeight`](../papers/relay-2026-12-30/Draft-R397/Joint.lean#L245) | — | — |

## Draft-R397.Meter

[Open `papers/relay-2026-12-30/Draft-R397/Meter.lean`](../papers/relay-2026-12-30/Draft-R397/Meter.lean) · 286 lines · [Study](../papers/relay-2026-12-30/Draft-R397/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R397/Meter-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Meter397.tailSquare`](../papers/relay-2026-12-30/Draft-R397/Meter.lean#L11) | — | — |
| [`Meter397.tailAnti`](../papers/relay-2026-12-30/Draft-R397/Meter.lean#L14) | — | — |
| [`Meter397.mixedAnti`](../papers/relay-2026-12-30/Draft-R397/Meter.lean#L18) | — | — |
| [`Meter397.addSquare`](../papers/relay-2026-12-30/Draft-R397/Meter.lean#L27) | — | — |
| [`Meter397.threeSquare`](../papers/relay-2026-12-30/Draft-R397/Meter.lean#L32) | — | — |
| [`Meter397.weave`](../papers/relay-2026-12-30/Draft-R397/Meter.lean#L39) | — | — |
| [`Meter397.scaleSquare`](../papers/relay-2026-12-30/Draft-R397/Meter.lean#L44) | — | — |
| [`Meter397.scaleAnti`](../papers/relay-2026-12-30/Draft-R397/Meter.lean#L47) | — | — |
| [`Meter397.bodySquare`](../papers/relay-2026-12-30/Draft-R397/Meter.lean#L52) | — | — |
| [`Meter397.meterSquare`](../papers/relay-2026-12-30/Draft-R397/Meter.lean#L66) | — | — |
| [`Meter397.signedSquare`](../papers/relay-2026-12-30/Draft-R397/Meter.lean#L84) | U,V,M,N represent ZZ,XX,XZ,ZX. Only UV = -MN is needed in place of the convention for the separate Y axes. | — |
| [`Meter397.signedAnti`](../papers/relay-2026-12-30/Draft-R397/Meter.lean#L93) | — | — |
| [`Meter397.signedCommute`](../papers/relay-2026-12-30/Draft-R397/Meter.lean#L100) | — | — |
| [`Meter397.wordRelations`](../papers/relay-2026-12-30/Draft-R397/Meter.lean#L106) | — | — |
| [`Meter397.twoSites`](../papers/relay-2026-12-30/Draft-R397/Meter.lean#L129) | Generate the body relations directly from two pairs of Pauli signs on commuting sites, with a real choice of orientation v = ±1. | — |
| [`Meter397.untouched`](../papers/relay-2026-12-30/Draft-R397/Meter.lean#L147) | — | — |
| [`Meter397.pauliMeter`](../papers/relay-2026-12-30/Draft-R397/Meter.lean#L161) | — | — |
| [`Meter397.blockIdentity`](../papers/relay-2026-12-30/Draft-R397/Meter.lean#L180) | — | — |
| [`Meter397.commutingEndpoint`](../papers/relay-2026-12-30/Draft-R397/Meter.lean#L185) | — | — |
| [`Meter397.anticommutingEndpoint`](../papers/relay-2026-12-30/Draft-R397/Meter.lean#L198) | — | — |
| [`Meter397.polynomial`](../papers/relay-2026-12-30/Draft-R397/Meter.lean#L206) | — | — |
| [`Meter397.eigenRead`](../papers/relay-2026-12-30/Draft-R397/Meter.lean#L210) | — | — |
| [`Meter397.recover`](../papers/relay-2026-12-30/Draft-R397/Meter.lean#L225) | — | — |
| [`Meter397.interval`](../papers/relay-2026-12-30/Draft-R397/Meter.lean#L230) | — | — |
| [`Meter397.sharpBound`](../papers/relay-2026-12-30/Draft-R397/Meter.lean#L239) | — | — |
| [`Meter397.sixBound`](../papers/relay-2026-12-30/Draft-R397/Meter.lean#L254) | — | — |

## Draft-R397.Network

[Open `papers/relay-2026-12-30/Draft-R397/Network.lean`](../papers/relay-2026-12-30/Draft-R397/Network.lean) · 385 lines · [Study](../papers/relay-2026-12-30/Draft-R397/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R397/Network-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Network397.antiSymm`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L28) | — | — |
| [`Network397.antiZero`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L30) | — | — |
| [`Network397.diagCommutes`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L33) | — | — |
| [`Network397.oddProduct`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L37) | — | — |
| [`Network397.evenPair`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L42) | — | — |
| [`Network397.derivativeAnti`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L49) | — | — |
| [`Network397.crossIdentity`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L55) | — | — |
| [`Network397.derivativeZero`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L69) | — | — |
| [`Network397.derivativeCommutes`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L76) | — | — |
| [`Network397.doubled`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L87) | — | — |
| [`Network397.coefficientFormula`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L91) | — | — |
| [`Network397.symmetric`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L96) | — | — |
| [`Network397.conserved`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L100) | — | — |
| [`Network397.commutesA`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L106) | — | — |
| [`Network397.commutesB`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L111) | — | — |
| [`Network397.commutesL`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L116) | — | — |
| [`Network397.commutesCoefficients`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L122) | — | — |
| [`Network397.zeroDiagonal`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L131) | — | — |
| [`Network397.terminalClifford`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L136) | — | — |
| [`Network397.sumFrame`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L152) | — | — |
| [`Network397.differenceFrame`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L161) | — | — |
| [`Network397.crossedFrames`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L170) | — | — |
| [`Network397.commutesH`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L180) | A nonzero multiple of an inner commutator realizes the required conservation. | — |
| [`Network397.signSquare`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L189) | — | — |
| [`Network397.offDiagonal`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L197) | — | — |
| [`Network397.physicalCoefficient`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L204) | In the lifted representation bᵢ = i Bᵢ aᵢ. The B operators below include the identity on the external Clifford space. | — |
| [`Network397.physicalSquare`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L221) | — | — |
| [`Network397.projectionSquare`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L251) | — | — |
| [`Network397.rowRemainder`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L280) | — | — |
| [`Network397.symmetricCoefficient`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L304) | — | — |
| [`Network397.symmetricProjection`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L316) | — | — |
| [`Network397.rowIdentity`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L331) | — | — |
| [`Network397.rowBound`](../papers/relay-2026-12-30/Draft-R397/Network.lean#L345) | — | — |

## Draft-R397.Order

[Open `papers/relay-2026-12-30/Draft-R397/Order.lean`](../papers/relay-2026-12-30/Draft-R397/Order.lean) · 66 lines · [Study](../papers/relay-2026-12-30/Draft-R397/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R397/Order-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Order397.jordanAssoc`](../papers/relay-2026-12-30/Draft-R397/Order.lean#L13) | — | — |
| [`Order397.conjugate`](../papers/relay-2026-12-30/Draft-R397/Order.lean#L18) | — | — |
| [`Order397.reorder`](../papers/relay-2026-12-30/Draft-R397/Order.lean#L25) | — | — |
| [`Order397.tripleExpansion`](../papers/relay-2026-12-30/Draft-R397/Order.lean#L32) | — | — |
| [`Order397.twoSquares`](../papers/relay-2026-12-30/Draft-R397/Order.lean#L38) | — | — |
| [`Order397.splitSquare`](../papers/relay-2026-12-30/Draft-R397/Order.lean#L45) | — | — |
| [`Order397.release`](../papers/relay-2026-12-30/Draft-R397/Order.lean#L52) | — | — |

## Draft-R397.Witness

[Open `papers/relay-2026-12-30/Draft-R397/Witness.lean`](../papers/relay-2026-12-30/Draft-R397/Witness.lean) · 278 lines · [Study](../papers/relay-2026-12-30/Draft-R397/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R397/Witness-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Witness397.plusValue`](../papers/relay-2026-12-30/Draft-R397/Witness.lean#L20) | — | — |
| [`Witness397.minusValue`](../papers/relay-2026-12-30/Draft-R397/Witness.lean#L23) | — | — |
| [`Witness397.twice`](../papers/relay-2026-12-30/Draft-R397/Witness.lean#L26) | — | — |
| [`Witness397.signSquare`](../papers/relay-2026-12-30/Draft-R397/Witness.lean#L29) | — | — |
| [`Witness397.plusMinus`](../papers/relay-2026-12-30/Draft-R397/Witness.lean#L33) | — | — |
| [`Witness397.minusPlus`](../papers/relay-2026-12-30/Draft-R397/Witness.lean#L37) | — | — |
| [`Witness397.mass`](../papers/relay-2026-12-30/Draft-R397/Witness.lean#L41) | — | — |
| [`Witness397.projectMinus`](../papers/relay-2026-12-30/Draft-R397/Witness.lean#L48) | — | — |
| [`Witness397.projectPlus`](../papers/relay-2026-12-30/Draft-R397/Witness.lean#L54) | — | — |
| [`Witness397.middleBranches`](../papers/relay-2026-12-30/Draft-R397/Witness.lean#L60) | — | — |
| [`Witness397.disagreement`](../papers/relay-2026-12-30/Draft-R397/Witness.lean#L78) | Valid at every angle between the two signs and for any branch state. | — |
| [`Witness397.total`](../papers/relay-2026-12-30/Draft-R397/Witness.lean#L89) | — | — |
| [`Witness397.commuting`](../papers/relay-2026-12-30/Draft-R397/Witness.lean#L97) | — | — |
| [`Witness397.anticommuting`](../papers/relay-2026-12-30/Draft-R397/Witness.lean#L102) | — | — |
| [`Witness397.deficit`](../papers/relay-2026-12-30/Draft-R397/Witness.lean#L112) | The deficit from half is an exact anticommutator norm. | — |
| [`Witness397.zeroIff`](../papers/relay-2026-12-30/Draft-R397/Witness.lean#L120) | — | — |
| [`Witness397.halfIff`](../papers/relay-2026-12-30/Draft-R397/Witness.lean#L132) | — | — |
| [`Witness397.separateSigns`](../papers/relay-2026-12-30/Draft-R397/Witness.lean#L147) | The two possible final signs are orthogonal for different incoming vectors. | — |
| [`Witness397.parityFlag`](../papers/relay-2026-12-30/Draft-R397/Witness.lean#L159) | — | — |
| [`Witness397.survivalPower`](../papers/relay-2026-12-30/Draft-R397/Witness.lean#L191) | The power law follows from a branchwise identity, even with feedback. | — |
| [`Witness397.repeatedHalf`](../papers/relay-2026-12-30/Draft-R397/Witness.lean#L202) | — | — |
| [`Witness397.repeatedCertain`](../papers/relay-2026-12-30/Draft-R397/Witness.lean#L213) | — | — |
| [`Witness397.survivalBound`](../papers/relay-2026-12-30/Draft-R397/Witness.lean#L225) | A common upper bound at every surviving branch gives the corresponding upper bound at the root, without equal conditional probabilities. | — |
| [`Witness397.nearHalf`](../papers/relay-2026-12-30/Draft-R397/Witness.lean#L239) | — | — |

## Draft-R398.Challenge

[Open `papers/relay-2026-12-30/Draft-R398/Challenge.lean`](../papers/relay-2026-12-30/Draft-R398/Challenge.lean) · 119 lines · [Study](../papers/relay-2026-12-30/Draft-R398/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R398/Challenge-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Challenge398.phaseAnti`](../papers/relay-2026-12-30/Draft-R398/Challenge.lean#L12) | — | — |
| [`Challenge398.phaseSquare`](../papers/relay-2026-12-30/Draft-R398/Challenge.lean#L23) | — | — |
| [`Challenge398.sumOfSquares`](../papers/relay-2026-12-30/Draft-R398/Challenge.lean#L29) | — | — |
| [`Challenge398.halfAnti`](../papers/relay-2026-12-30/Draft-R398/Challenge.lean#L37) | — | — |
| [`Challenge398.comboSquare`](../papers/relay-2026-12-30/Draft-R398/Challenge.lean#L41) | — | — |
| [`Challenge398.contrastBound`](../papers/relay-2026-12-30/Draft-R398/Challenge.lean#L54) | — | — |
| [`Challenge398.disk`](../papers/relay-2026-12-30/Draft-R398/Challenge.lean#L61) | — | — |
| [`Challenge398.score`](../papers/relay-2026-12-30/Draft-R398/Challenge.lean#L74) | — | — |
| [`Challenge398.perfectBlank`](../papers/relay-2026-12-30/Draft-R398/Challenge.lean#L82) | — | — |
| [`Challenge398.scoreWithError`](../papers/relay-2026-12-30/Draft-R398/Challenge.lean#L86) | — | — |
| [`Challenge398.allSuccess`](../papers/relay-2026-12-30/Draft-R398/Challenge.lean#L92) | — | — |
| [`Challenge398.sample52`](../papers/relay-2026-12-30/Draft-R398/Challenge.lean#L101) | — | — |

## Draft-R398.Stay

[Open `papers/relay-2026-12-30/Draft-R398/Stay.lean`](../papers/relay-2026-12-30/Draft-R398/Stay.lean) · 74 lines · [Study](../papers/relay-2026-12-30/Draft-R398/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R398/Stay-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Stay398.gramSum`](../papers/relay-2026-12-30/Draft-R398/Stay.lean#L14) | — | — |
| [`Stay398.differenceCount`](../papers/relay-2026-12-30/Draft-R398/Stay.lean#L19) | — | — |
| [`Stay398.differenceBound`](../papers/relay-2026-12-30/Draft-R398/Stay.lean#L26) | — | — |
| [`Stay398.measuredTwice`](../papers/relay-2026-12-30/Draft-R398/Stay.lean#L32) | — | — |
| [`Stay398.unmeasuredTwice`](../papers/relay-2026-12-30/Draft-R398/Stay.lean#L35) | — | — |
| [`Stay398.telescoping`](../papers/relay-2026-12-30/Draft-R398/Stay.lean#L41) | — | — |
| [`Stay398.projectedBound`](../papers/relay-2026-12-30/Draft-R398/Stay.lean#L49) | — | — |
| [`Stay398.projectionError`](../papers/relay-2026-12-30/Draft-R398/Stay.lean#L55) | — | — |

## Draft-R398.Steps

[Open `papers/relay-2026-12-30/Draft-R398/Steps.lean`](../papers/relay-2026-12-30/Draft-R398/Steps.lean) · 86 lines · [Study](../papers/relay-2026-12-30/Draft-R398/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R398/Steps-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Steps398.through`](../papers/relay-2026-12-30/Draft-R398/Steps.lean#L13) | — | — |
| [`Steps398.between`](../papers/relay-2026-12-30/Draft-R398/Steps.lean#L19) | — | — |
| [`Steps398.evenMoment`](../papers/relay-2026-12-30/Draft-R398/Steps.lean#L26) | — | — |
| [`Steps398.oddMoment`](../papers/relay-2026-12-30/Draft-R398/Steps.lean#L32) | — | — |
| [`Steps398.markOrthogonal`](../papers/relay-2026-12-30/Draft-R398/Steps.lean#L44) | — | — |
| [`Steps398.stepSupport`](../papers/relay-2026-12-30/Draft-R398/Steps.lean#L51) | — | — |
| [`Steps398.lineDistance`](../papers/relay-2026-12-30/Draft-R398/Steps.lean#L71) | — | — |

## Draft-R399.Gap

[Open `papers/relay-2026-12-30/Draft-R399/Gap.lean`](../papers/relay-2026-12-30/Draft-R399/Gap.lean) · 94 lines · [Study](../papers/relay-2026-12-30/Draft-R399/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R399/Gap-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Gap399.matchDefect`](../papers/relay-2026-12-30/Draft-R399/Gap.lean#L17) | — | — |
| [`Gap399.cutCost`](../papers/relay-2026-12-30/Draft-R399/Gap.lean#L26) | — | — |
| [`Gap399.preserve`](../papers/relay-2026-12-30/Draft-R399/Gap.lean#L39) | — | — |
| [`Gap399.rounded`](../papers/relay-2026-12-30/Draft-R399/Gap.lean#L50) | — | — |
| [`Gap399.rigidity`](../papers/relay-2026-12-30/Draft-R399/Gap.lean#L71) | — | — |

## Draft-R399.Local

[Open `papers/relay-2026-12-30/Draft-R399/Local.lean`](../papers/relay-2026-12-30/Draft-R399/Local.lean) · 78 lines · [Study](../papers/relay-2026-12-30/Draft-R399/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R399/Local-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Local399.oneStep`](../papers/relay-2026-12-30/Draft-R399/Local.lean#L14) | — | — |
| [`Local399.twoStep`](../papers/relay-2026-12-30/Draft-R399/Local.lean#L22) | — | — |
| [`Local399.noRelay`](../papers/relay-2026-12-30/Draft-R399/Local.lean#L38) | — | — |
| [`Local399.forcedNeighbour`](../papers/relay-2026-12-30/Draft-R399/Local.lean#L55) | — | — |
| [`Local399.noTriangle`](../papers/relay-2026-12-30/Draft-R399/Local.lean#L61) | — | — |

## Draft-R399.Twice

[Open `papers/relay-2026-12-30/Draft-R399/Twice.lean`](../papers/relay-2026-12-30/Draft-R399/Twice.lean) · 59 lines · [Study](../papers/relay-2026-12-30/Draft-R399/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R399/Twice-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Twice399.advance`](../papers/relay-2026-12-30/Draft-R399/Twice.lean#L16) | — | — |
| [`Twice399.span`](../papers/relay-2026-12-30/Draft-R399/Twice.lean#L23) | — | — |
| [`Twice399.silent`](../papers/relay-2026-12-30/Draft-R399/Twice.lean#L46) | — | — |

## Draft-R400.Cost

[Open `papers/relay-2026-12-30/Draft-R400/Cost.lean`](../papers/relay-2026-12-30/Draft-R400/Cost.lean) · 102 lines · [Study](../papers/relay-2026-12-30/Draft-R400/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R400/Cost-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Cost400.nonneg`](../papers/relay-2026-12-30/Draft-R400/Cost.lean#L16) | — | — |
| [`Cost400.square`](../papers/relay-2026-12-30/Draft-R400/Cost.lean#L24) | — | — |
| [`Cost400.side`](../papers/relay-2026-12-30/Draft-R400/Cost.lean#L32) | — | — |
| [`Cost400.row`](../papers/relay-2026-12-30/Draft-R400/Cost.lean#L44) | — | — |
| [`Cost400.entropy`](../papers/relay-2026-12-30/Draft-R400/Cost.lean#L58) | — | — |
| [`Cost400.rigid`](../papers/relay-2026-12-30/Draft-R400/Cost.lean#L78) | — | — |

## Draft-R400.Grade

[Open `papers/relay-2026-12-30/Draft-R400/Grade.lean`](../papers/relay-2026-12-30/Draft-R400/Grade.lean) · 87 lines · [Study](../papers/relay-2026-12-30/Draft-R400/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R400/Grade-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Grade400.grade`](../papers/relay-2026-12-30/Draft-R400/Grade.lean#L17) | — | — |
| [`Grade400.distance`](../papers/relay-2026-12-30/Draft-R400/Grade.lean#L48) | — | — |
| [`Grade400.silent`](../papers/relay-2026-12-30/Draft-R400/Grade.lean#L72) | — | — |

## Draft-R400.Records

[Open `papers/relay-2026-12-30/Draft-R400/Records.lean`](../papers/relay-2026-12-30/Draft-R400/Records.lean) · 66 lines · [Study](../papers/relay-2026-12-30/Draft-R400/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R400/Records-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Records400.pack`](../papers/relay-2026-12-30/Draft-R400/Records.lean#L14) | — | — |
| [`Records400.perfect`](../papers/relay-2026-12-30/Draft-R400/Records.lean#L38) | — | — |
| [`Records400.weighted`](../papers/relay-2026-12-30/Draft-R400/Records.lean#L46) | — | — |
| [`Records400.echo`](../papers/relay-2026-12-30/Draft-R400/Records.lean#L57) | — | — |

## Draft-R401.Budget

[Open `papers/relay-2026-12-30/Draft-R401/Budget.lean`](../papers/relay-2026-12-30/Draft-R401/Budget.lean) · 58 lines · [Study](../papers/relay-2026-12-30/Draft-R401/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R401/Budget-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Budget401.space`](../papers/relay-2026-12-30/Draft-R401/Budget.lean#L14) | — | — |
| [`Budget401.tangent`](../papers/relay-2026-12-30/Draft-R401/Budget.lean#L24) | — | — |
| [`Budget401.cost`](../papers/relay-2026-12-30/Draft-R401/Budget.lean#L32) | — | — |
| [`Budget401.envelope`](../papers/relay-2026-12-30/Draft-R401/Budget.lean#L41) | — | — |

## Draft-R401.Dual

[Open `papers/relay-2026-12-30/Draft-R401/Dual.lean`](../papers/relay-2026-12-30/Draft-R401/Dual.lean) · 45 lines · [Study](../papers/relay-2026-12-30/Draft-R401/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R401/Dual-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Dual401.productBound`](../papers/relay-2026-12-30/Draft-R401/Dual.lean#L11) | — | — |
| [`Dual401.linear`](../papers/relay-2026-12-30/Draft-R401/Dual.lean#L16) | — | — |
| [`Dual401.projection`](../papers/relay-2026-12-30/Draft-R401/Dual.lean#L27) | — | — |

## Draft-R401.Loss

[Open `papers/relay-2026-12-30/Draft-R401/Loss.lean`](../papers/relay-2026-12-30/Draft-R401/Loss.lean) · 51 lines · [Study](../papers/relay-2026-12-30/Draft-R401/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R401/Loss-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Loss401.row`](../papers/relay-2026-12-30/Draft-R401/Loss.lean#L10) | — | — |
| [`Loss401.bound`](../papers/relay-2026-12-30/Draft-R401/Loss.lean#L17) | — | — |
| [`Loss401.total`](../papers/relay-2026-12-30/Draft-R401/Loss.lean#L25) | — | — |
| [`Loss401.price`](../papers/relay-2026-12-30/Draft-R401/Loss.lean#L36) | — | — |

## Draft-R401.Return

[Open `papers/relay-2026-12-30/Draft-R401/Return.lean`](../papers/relay-2026-12-30/Draft-R401/Return.lean) · 61 lines · [Study](../papers/relay-2026-12-30/Draft-R401/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R401/Return-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Return401.product`](../papers/relay-2026-12-30/Draft-R401/Return.lean#L11) | — | — |
| [`Return401.chord`](../papers/relay-2026-12-30/Draft-R401/Return.lean#L19) | — | — |
| [`Return401.branch`](../papers/relay-2026-12-30/Draft-R401/Return.lean#L26) | — | — |
| [`Return401.mix`](../papers/relay-2026-12-30/Draft-R401/Return.lean#L35) | — | — |
| [`Return401.cutoff`](../papers/relay-2026-12-30/Draft-R401/Return.lean#L49) | — | — |

## Draft-R402.Cause

[Open `papers/relay-2026-12-30/Draft-R402/Cause.lean`](../papers/relay-2026-12-30/Draft-R402/Cause.lean) · 31 lines · [Study](../papers/relay-2026-12-30/Draft-R402/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R402/Cause-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Cause402.toggle`](../papers/relay-2026-12-30/Draft-R402/Cause.lean#L8) | — | — |
| [`Cause402.late`](../papers/relay-2026-12-30/Draft-R402/Cause.lean#L12) | — | — |
| [`Cause402.twoSpectators`](../papers/relay-2026-12-30/Draft-R402/Cause.lean#L18) | — | — |

## Draft-R402.Echo

[Open `papers/relay-2026-12-30/Draft-R402/Echo.lean`](../papers/relay-2026-12-30/Draft-R402/Echo.lean) · 50 lines · [Study](../papers/relay-2026-12-30/Draft-R402/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R402/Echo-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Echo402.residual`](../papers/relay-2026-12-30/Draft-R402/Echo.lean#L10) | — | — |
| [`Echo402.exact`](../papers/relay-2026-12-30/Draft-R402/Echo.lean#L19) | — | — |
| [`Echo402.noisy`](../papers/relay-2026-12-30/Draft-R402/Echo.lean#L30) | — | — |
| [`Echo402.seven`](../papers/relay-2026-12-30/Draft-R402/Echo.lean#L36) | — | — |

## Draft-R402.Joint

[Open `papers/relay-2026-12-30/Draft-R402/Joint.lean`](../papers/relay-2026-12-30/Draft-R402/Joint.lean) · 57 lines · [Study](../papers/relay-2026-12-30/Draft-R402/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R402/Joint-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Joint402.chord`](../papers/relay-2026-12-30/Draft-R402/Joint.lean#L10) | — | — |
| [`Joint402.tight`](../papers/relay-2026-12-30/Draft-R402/Joint.lean#L20) | — | — |
| [`Joint402.lastVector`](../papers/relay-2026-12-30/Draft-R402/Joint.lean#L26) | — | — |
| [`Joint402.coefficient`](../papers/relay-2026-12-30/Draft-R402/Joint.lean#L39) | — | — |
| [`Joint402.curvature`](../papers/relay-2026-12-30/Draft-R402/Joint.lean#L46) | — | — |

## Draft-R402.Orbit

[Open `papers/relay-2026-12-30/Draft-R402/Orbit.lean`](../papers/relay-2026-12-30/Draft-R402/Orbit.lean) · 79 lines · [Study](../papers/relay-2026-12-30/Draft-R402/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R402/Orbit-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Route402.reflection`](../papers/relay-2026-12-30/Draft-R402/Orbit.lean#L15) | — | — |
| [`Route402.oddSquare`](../papers/relay-2026-12-30/Draft-R402/Orbit.lean#L21) | — | — |
| [`Route402.oddOrbit`](../papers/relay-2026-12-30/Draft-R402/Orbit.lean#L32) | — | — |
| [`Route402.hidden`](../papers/relay-2026-12-30/Draft-R402/Orbit.lean#L47) | — | — |
| [`Route402.commutes`](../papers/relay-2026-12-30/Draft-R402/Orbit.lean#L59) | — | — |
| [`Route402.tracePair`](../papers/relay-2026-12-30/Draft-R402/Orbit.lean#L63) | — | — |

## Draft-R403.History

[Open `papers/relay-2026-12-30/Draft-R403/History.lean`](../papers/relay-2026-12-30/Draft-R403/History.lean) · 60 lines · [Study](../papers/relay-2026-12-30/Draft-R403/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R403/History-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`History403.filter`](../papers/relay-2026-12-30/Draft-R403/History.lean#L13) | — | — |
| [`History403.compress`](../papers/relay-2026-12-30/Draft-R403/History.lean#L22) | — | — |
| [`History403.endpoints`](../papers/relay-2026-12-30/Draft-R403/History.lean#L41) | — | — |
| [`History403.kernel`](../papers/relay-2026-12-30/Draft-R403/History.lean#L48) | — | — |

## Draft-R403.Loops

[Open `papers/relay-2026-12-30/Draft-R403/Loops.lean`](../papers/relay-2026-12-30/Draft-R403/Loops.lean) · 81 lines · [Study](../papers/relay-2026-12-30/Draft-R403/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R403/Loops-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Loops403.compose`](../papers/relay-2026-12-30/Draft-R403/Loops.lean#L12) | — | — |
| [`Loops403.stationary`](../papers/relay-2026-12-30/Draft-R403/Loops.lean#L18) | — | — |
| [`Loops403.across`](../papers/relay-2026-12-30/Draft-R403/Loops.lean#L22) | — | — |
| [`Loops403.same`](../papers/relay-2026-12-30/Draft-R403/Loops.lean#L27) | — | — |
| [`Loops403.oddPart`](../papers/relay-2026-12-30/Draft-R403/Loops.lean#L32) | — | — |
| [`Loops403.reading`](../papers/relay-2026-12-30/Draft-R403/Loops.lean#L45) | — | — |
| [`Loops403.coordinate`](../papers/relay-2026-12-30/Draft-R403/Loops.lean#L49) | — | — |
| [`Loops403.triangle`](../papers/relay-2026-12-30/Draft-R403/Loops.lean#L55) | — | — |
| [`Loops403.bound`](../papers/relay-2026-12-30/Draft-R403/Loops.lean#L65) | — | — |

## Draft-R403.Spin

[Open `papers/relay-2026-12-30/Draft-R403/Spin.lean`](../papers/relay-2026-12-30/Draft-R403/Spin.lean) · 89 lines · [Study](../papers/relay-2026-12-30/Draft-R403/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R403/Spin-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Spin403.samePoint`](../papers/relay-2026-12-30/Draft-R403/Spin.lean#L12) | — | — |
| [`Spin403.polygon`](../papers/relay-2026-12-30/Draft-R403/Spin.lean#L28) | — | — |
| [`Spin403.loss`](../papers/relay-2026-12-30/Draft-R403/Spin.lean#L60) | — | — |
| [`Spin403.halfGap`](../papers/relay-2026-12-30/Draft-R403/Spin.lean#L65) | — | — |
| [`Spin403.nonreturn`](../papers/relay-2026-12-30/Draft-R403/Spin.lean#L69) | — | — |

## Draft-R403.Stop

[Open `papers/relay-2026-12-30/Draft-R403/Stop.lean`](../papers/relay-2026-12-30/Draft-R403/Stop.lean) · 67 lines · [Study](../papers/relay-2026-12-30/Draft-R403/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R403/Stop-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Stop403.stopMass`](../papers/relay-2026-12-30/Draft-R403/Stop.lean#L13) | — | — |
| [`Stop403.ends`](../papers/relay-2026-12-30/Draft-R403/Stop.lean#L21) | — | — |
| [`Stop403.project`](../papers/relay-2026-12-30/Draft-R403/Stop.lean#L25) | — | — |
| [`Stop403.sixteen`](../papers/relay-2026-12-30/Draft-R403/Stop.lean#L59) | — | — |

## Draft-R404.Arc

[Open `papers/relay-2026-12-30/Draft-R404/Arc.lean`](../papers/relay-2026-12-30/Draft-R404/Arc.lean) · 62 lines · [Study](../papers/relay-2026-12-30/Draft-R404/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R404/Arc-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Arc404.split`](../papers/relay-2026-12-30/Draft-R404/Arc.lean#L11) | — | — |
| [`Arc404.smallJump`](../papers/relay-2026-12-30/Draft-R404/Arc.lean#L14) | — | — |
| [`Arc404.capCost`](../papers/relay-2026-12-30/Draft-R404/Arc.lean#L34) | — | — |
| [`Arc404.detour`](../papers/relay-2026-12-30/Draft-R404/Arc.lean#L37) | — | — |
| [`Arc404.twoPulse`](../papers/relay-2026-12-30/Draft-R404/Arc.lean#L42) | — | — |
| [`Arc404.qubitMinimum`](../papers/relay-2026-12-30/Draft-R404/Arc.lean#L46) | — | — |

## Draft-R404.Four

[Open `papers/relay-2026-12-30/Draft-R404/Four.lean`](../papers/relay-2026-12-30/Draft-R404/Four.lean) · 63 lines · [Study](../papers/relay-2026-12-30/Draft-R404/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R404/Four-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Four404.relation`](../papers/relay-2026-12-30/Draft-R404/Four.lean#L13) | — | — |
| [`Four404.filterGap`](../papers/relay-2026-12-30/Draft-R404/Four.lean#L39) | — | — |
| [`Four404.leakage`](../papers/relay-2026-12-30/Draft-R404/Four.lean#L43) | — | — |
| [`Four404.planeLoss`](../papers/relay-2026-12-30/Draft-R404/Four.lean#L49) | — | — |
| [`Four404.lastLoss`](../papers/relay-2026-12-30/Draft-R404/Four.lean#L53) | — | — |

## Draft-R404.Hidden

[Open `papers/relay-2026-12-30/Draft-R404/Hidden.lean`](../papers/relay-2026-12-30/Draft-R404/Hidden.lean) · 64 lines · [Study](../papers/relay-2026-12-30/Draft-R404/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R404/Hidden-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Hidden404.exchangeBounds`](../papers/relay-2026-12-30/Draft-R404/Hidden.lean#L13) | — | — |
| [`Hidden404.signedDifference`](../papers/relay-2026-12-30/Draft-R404/Hidden.lean#L34) | — | — |
| [`Hidden404.hiddenBound`](../papers/relay-2026-12-30/Draft-R404/Hidden.lean#L41) | — | — |
| [`Hidden404.pooled`](../papers/relay-2026-12-30/Draft-R404/Hidden.lean#L46) | — | — |
| [`Hidden404.threshold`](../papers/relay-2026-12-30/Draft-R404/Hidden.lean#L50) | — | — |

## Draft-R404.Ledger

[Open `papers/relay-2026-12-30/Draft-R404/Ledger.lean`](../papers/relay-2026-12-30/Draft-R404/Ledger.lean) · 65 lines · [Study](../papers/relay-2026-12-30/Draft-R404/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R404/Ledger-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Ledger404.lowerOfInterval`](../papers/relay-2026-12-30/Draft-R404/Ledger.lean#L12) | — | — |
| [`Ledger404.cone`](../papers/relay-2026-12-30/Draft-R404/Ledger.lean#L25) | — | — |
| [`Ledger404.chooseResidual`](../papers/relay-2026-12-30/Draft-R404/Ledger.lean#L30) | — | — |
| [`Ledger404.totalSurvival`](../papers/relay-2026-12-30/Draft-R404/Ledger.lean#L40) | — | — |
| [`Ledger404.complement`](../papers/relay-2026-12-30/Draft-R404/Ledger.lean#L55) | — | — |

## Draft-R404.Port

[Open `papers/relay-2026-12-30/Draft-R404/Port.lean`](../papers/relay-2026-12-30/Draft-R404/Port.lean) · 59 lines · [Study](../papers/relay-2026-12-30/Draft-R404/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R404/Port-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Port404.three`](../papers/relay-2026-12-30/Draft-R404/Port.lean#L13) | — | — |
| [`Port404.circle`](../papers/relay-2026-12-30/Draft-R404/Port.lean#L19) | — | — |
| [`Port404.horizon`](../papers/relay-2026-12-30/Draft-R404/Port.lean#L24) | — | — |
| [`Port404.geometric`](../papers/relay-2026-12-30/Draft-R404/Port.lean#L46) | — | — |

## Draft-R404.Site

[Open `papers/relay-2026-12-30/Draft-R404/Site.lean`](../papers/relay-2026-12-30/Draft-R404/Site.lean) · 44 lines · [Study](../papers/relay-2026-12-30/Draft-R404/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R404/Site-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Site404.identity`](../papers/relay-2026-12-30/Draft-R404/Site.lean#L11) | — | — |
| [`Site404.bound`](../papers/relay-2026-12-30/Draft-R404/Site.lean#L15) | — | — |
| [`Site404.half`](../papers/relay-2026-12-30/Draft-R404/Site.lean#L20) | — | — |
| [`Site404.webs`](../papers/relay-2026-12-30/Draft-R404/Site.lean#L28) | — | — |

## Draft-R405.Frame

[Open `papers/relay-2026-12-30/Draft-R405/Frame.lean`](../papers/relay-2026-12-30/Draft-R405/Frame.lean) · 107 lines · [Study](../papers/relay-2026-12-30/Draft-R405/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R405/Frame-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Frame405.echoSplit`](../papers/relay-2026-12-30/Draft-R405/Frame.lean#L13) | — | — |
| [`Frame405.sharedCost`](../papers/relay-2026-12-30/Draft-R405/Frame.lean#L16) | — | — |
| [`Frame405.incompatible`](../papers/relay-2026-12-30/Draft-R405/Frame.lean#L30) | — | — |
| [`Frame405.threeClocks`](../papers/relay-2026-12-30/Draft-R405/Frame.lean#L35) | Each predicate means that a given energy difference is a period at the corresponding time. The hypotheses encode pairs with irrational ratio. | — |
| [`Frame405.kernelFilter`](../papers/relay-2026-12-30/Draft-R405/Frame.lean#L58) | Abstract row argument. B maps label tuples to the emitted physical state. G is the right inverse F\* / m. The value function is the known H² / m action. | — |
| [`Frame405.forwardStep`](../papers/relay-2026-12-30/Draft-R405/Frame.lean#L72) | Rectangular maps can be read as blocks of one endomorphism ring. | — |
| [`Frame405.backwardStep`](../papers/relay-2026-12-30/Draft-R405/Frame.lean#L80) | — | — |
| [`Frame405.accumulate`](../papers/relay-2026-12-30/Draft-R405/Frame.lean#L89) | — | — |

## Draft-R405.Release

[Open `papers/relay-2026-12-30/Draft-R405/Release.lean`](../papers/relay-2026-12-30/Draft-R405/Release.lean) · 61 lines · [Study](../papers/relay-2026-12-30/Draft-R405/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R405/Release-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Release405.harmonics`](../papers/relay-2026-12-30/Draft-R405/Release.lean#L10) | — | — |
| [`Release405.qubitMax`](../papers/relay-2026-12-30/Draft-R405/Release.lean#L14) | — | — |
| [`Release405.mixedCapacity`](../papers/relay-2026-12-30/Draft-R405/Release.lean#L31) | — | — |
| [`Release405.dimensionException`](../papers/relay-2026-12-30/Draft-R405/Release.lean#L35) | — | — |
| [`Release405.delayedReturn`](../papers/relay-2026-12-30/Draft-R405/Release.lean#L45) | The memory coordinates (u,v) are read by R in the first slot. Two calls replace both slots, whatever the initial memory. | — |

## Draft-R405.Root

[Open `papers/relay-2026-12-30/Draft-R405/Root.lean`](../papers/relay-2026-12-30/Draft-R405/Root.lean) · 98 lines · [Study](../papers/relay-2026-12-30/Draft-R405/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R405/Root-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Root405.finite`](../papers/relay-2026-12-30/Draft-R405/Root.lean#L12) | — | — |
| [`Root405.signBound`](../papers/relay-2026-12-30/Draft-R405/Root.lean#L16) | — | — |
| [`Root405.deficit`](../papers/relay-2026-12-30/Draft-R405/Root.lean#L25) | — | — |
| [`Root405.commuting`](../papers/relay-2026-12-30/Draft-R405/Root.lean#L37) | — | — |
| [`Root405.residual`](../papers/relay-2026-12-30/Draft-R405/Root.lean#L40) | — | — |
| [`Root405.banks`](../papers/relay-2026-12-30/Draft-R405/Root.lean#L45) | — | — |
| [`Root405.orthogonalCopies`](../papers/relay-2026-12-30/Draft-R405/Root.lean#L62) | — | — |
| [`Root405.rootOrthogonal`](../papers/relay-2026-12-30/Draft-R405/Root.lean#L70) | — | — |
| [`Root405.actionOnCopy`](../papers/relay-2026-12-30/Draft-R405/Root.lean#L79) | — | — |

## Draft-R406.Recovery

[Open `papers/relay-2026-12-30/Draft-R406/Recovery.lean`](../papers/relay-2026-12-30/Draft-R406/Recovery.lean) · 55 lines · [Study](../papers/relay-2026-12-30/Draft-R406/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R406/Recovery-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Return406.leadingPopulation`](../papers/relay-2026-12-30/Draft-R406/Recovery.lean#L10) | — | — |
| [`Return406.singularLoss`](../papers/relay-2026-12-30/Draft-R406/Recovery.lean#L17) | — | — |
| [`Return406.projectionImprovement`](../papers/relay-2026-12-30/Draft-R406/Recovery.lean#L21) | — | — |
| [`Return406.mixturePass`](../papers/relay-2026-12-30/Draft-R406/Recovery.lean#L32) | — | — |
| [`Return406.coarseParity`](../papers/relay-2026-12-30/Draft-R406/Recovery.lean#L38) | — | — |
| [`Return406.twoStage`](../papers/relay-2026-12-30/Draft-R406/Recovery.lean#L41) | — | — |

## Draft-R406.Words

[Open `papers/relay-2026-12-30/Draft-R406/Words.lean`](../papers/relay-2026-12-30/Draft-R406/Words.lean) · 68 lines · [Study](../papers/relay-2026-12-30/Draft-R406/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R406/Words-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Words406.involutions`](../papers/relay-2026-12-30/Draft-R406/Words.lean#L12) | — | — |
| [`Words406.fourthHistory`](../papers/relay-2026-12-30/Draft-R406/Words.lean#L20) | — | — |
| [`Words406.flipOfSign`](../papers/relay-2026-12-30/Draft-R406/Words.lean#L26) | — | — |
| [`Words406.swappedGenerators`](../papers/relay-2026-12-30/Draft-R406/Words.lean#L34) | — | — |
| [`Words406.spectator`](../papers/relay-2026-12-30/Draft-R406/Words.lean#L43) | — | — |
| [`Words406.biasHistory`](../papers/relay-2026-12-30/Draft-R406/Words.lean#L50) | — | — |

## Draft-R407.Four

[Open `papers/relay-2026-12-30/Draft-R407/Four.lean`](../papers/relay-2026-12-30/Draft-R407/Four.lean) · 68 lines · [Study](../papers/relay-2026-12-30/Draft-R407/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R407/Four-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Four407.majorant`](../papers/relay-2026-12-30/Draft-R407/Four.lean#L12) | — | — |
| [`Four407.projectionMoments`](../papers/relay-2026-12-30/Draft-R407/Four.lean#L19) | — | — |
| [`Four407.branchBound`](../papers/relay-2026-12-30/Draft-R407/Four.lean#L31) | — | — |
| [`Four407.aggregate`](../papers/relay-2026-12-30/Draft-R407/Four.lean#L48) | — | — |

## Draft-R407.Threshold

[Open `papers/relay-2026-12-30/Draft-R407/Threshold.lean`](../papers/relay-2026-12-30/Draft-R407/Threshold.lean) · 78 lines · [Study](../papers/relay-2026-12-30/Draft-R407/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R407/Threshold-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Hierarchy407.sumOfEdges`](../papers/relay-2026-12-30/Draft-R407/Threshold.lean#L12) | — | — |
| [`Hierarchy407.parentResponse`](../papers/relay-2026-12-30/Draft-R407/Threshold.lean#L20) | — | — |
| [`Hierarchy407.strictlyDifferent`](../papers/relay-2026-12-30/Draft-R407/Threshold.lean#L26) | — | — |
| [`Hierarchy407.rotationMargin`](../papers/relay-2026-12-30/Draft-R407/Threshold.lean#L35) | — | — |
| [`Hierarchy407.angularDerivative`](../papers/relay-2026-12-30/Draft-R407/Threshold.lean#L54) | — | — |
| [`Hierarchy407.pairForcesUnital`](../papers/relay-2026-12-30/Draft-R407/Threshold.lean#L61) | — | — |

## Draft-R408.Reserve

[Open `papers/relay-2026-12-30/Draft-R408/Reserve.lean`](../papers/relay-2026-12-30/Draft-R408/Reserve.lean) · 69 lines · [Study](../papers/relay-2026-12-30/Draft-R408/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R408/Reserve-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Reserve408.reconstruct`](../papers/relay-2026-12-30/Draft-R408/Reserve.lean#L10) | — | — |
| [`Reserve408.stateBudget`](../papers/relay-2026-12-30/Draft-R408/Reserve.lean#L14) | — | — |
| [`Reserve408.jointReserve`](../papers/relay-2026-12-30/Draft-R408/Reserve.lean#L19) | — | — |
| [`Reserve408.axisAverage`](../papers/relay-2026-12-30/Draft-R408/Reserve.lean#L24) | — | — |
| [`Reserve408.classicalBranch`](../papers/relay-2026-12-30/Draft-R408/Reserve.lean#L32) | — | — |
| [`Reserve408.classicalTree`](../papers/relay-2026-12-30/Draft-R408/Reserve.lean#L40) | — | — |
| [`Reserve408.robustExclusion`](../papers/relay-2026-12-30/Draft-R408/Reserve.lean#L55) | — | — |

## Draft-R409.Lag

[Open `papers/relay-2026-12-30/Draft-R409/Lag.lean`](../papers/relay-2026-12-30/Draft-R409/Lag.lean) · 41 lines · [Study](../papers/relay-2026-12-30/Draft-R409/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R409/Lag-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Lag409.oneHidden`](../papers/relay-2026-12-30/Draft-R409/Lag.lean#L7) | — | — |
| [`Lag409.summedContacts`](../papers/relay-2026-12-30/Draft-R409/Lag.lean#L16) | — | — |
| [`Lag409.phaseAverage`](../papers/relay-2026-12-30/Draft-R409/Lag.lean#L24) | — | — |
| [`Lag409.visible`](../papers/relay-2026-12-30/Draft-R409/Lag.lean#L31) | — | — |

## Draft-R410.Routes

[Open `papers/relay-2026-12-30/Draft-R410/Routes.lean`](../papers/relay-2026-12-30/Draft-R410/Routes.lean) · 105 lines · [Study](../papers/relay-2026-12-30/Draft-R410/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R410/Routes-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Routes410.squareTrace`](../papers/relay-2026-12-30/Draft-R410/Routes.lean#L10) | — | — |
| [`Routes410.cycleTwo`](../papers/relay-2026-12-30/Draft-R410/Routes.lean#L31) | — | — |
| [`Routes410.cycleFour`](../papers/relay-2026-12-30/Draft-R410/Routes.lean#L37) | — | — |
| [`Routes410.fourthFromTwo`](../papers/relay-2026-12-30/Draft-R410/Routes.lean#L44) | — | — |
| [`Routes410.gramFourth`](../papers/relay-2026-12-30/Draft-R410/Routes.lean#L50) | — | — |
| [`Routes410.lawGram`](../papers/relay-2026-12-30/Draft-R410/Routes.lean#L69) | — | — |
| [`Routes410.oneLawReturnTest`](../papers/relay-2026-12-30/Draft-R410/Routes.lean#L81) | — | — |

## Draft-R411.Pair

[Open `papers/relay-2026-12-30/Draft-R411/Pair.lean`](../papers/relay-2026-12-30/Draft-R411/Pair.lean) · 51 lines · [Study](../papers/relay-2026-12-30/Draft-R411/README.md) · [Compiler report](../papers/relay-2026-12-30/Draft-R411/Pair-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Pair411.diagonal`](../papers/relay-2026-12-30/Draft-R411/Pair.lean#L10) | — | — |
| [`Pair411.reversalBudget`](../papers/relay-2026-12-30/Draft-R411/Pair.lean#L22) | — | — |
| [`Pair411.signWitness`](../papers/relay-2026-12-30/Draft-R411/Pair.lean#L38) | — | — |
| [`Pair411.halfCount`](../papers/relay-2026-12-30/Draft-R411/Pair.lean#L42) | — | — |
