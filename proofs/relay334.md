# R334–R362 · What can observers verify from inside?

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../papers/relay-2026-12-29/)

R334–R346 ask which questions an observer can answer with a fixed memory, access to copies or a change of timing. R347–R358 examine finite learning, joint access, clocks and shared reference frames. R359–R360 compare the cost of agreement before and after the questions become available. Review drafts R361 and R362 include the question generators themselves. Lean verifies selected implications. The equipment, allowed preparations and experimental interpretation need separate justification.

[Reading guide](../docs/relay334/README.md) · [Find a study](#guides-and-checks) · [Browse declarations](#lean-sources) · [Earlier studies](relay327.md)

## What does the proof establish?

**What can finite tests settle?** [`Return348.finite_observer`](../papers/relay-2026-12-29/Inside-R348/Return.lean#L284) uses the starting law, a reversible tick and exact returns to give a finite test of equal-duration comparisons at one table. The [R348 study](../papers/relay-2026-12-29/Inside-R348/README.md) explains what the observer must be able to do.

**What if the apparatus helps choose the questions?** [`Envelope362.quantum`](../papers/relay-2026-12-29/Draft-R362/Envelope.lean#L87) bounds a weighted combination of score and visibility for four vectors and specified isometries. The [review draft](../docs/relay334/Draft-R362/Ceiling.md) gives the physical representation and the separate argument for attaining the bound.

**Can a small switch reveal the difference?** [`Four362.circle`](../papers/relay-2026-12-29/Draft-R362/Four.lean#L14) and [`Four362.strip`](../papers/relay-2026-12-29/Draft-R362/Four.lean#L28) check inequalities for a pair of coordinates. [`Four362.target`](../papers/relay-2026-12-29/Draft-R362/Four.lean#L60) verifies that the proposed target saturates both. The [four-setting comparison](../docs/relay334/Draft-R362/Four.md) and its statistical test are separate from the [primary trial](../docs/relay334/Draft-R362/Trial.md), whose conditional error bounds include [`Plan362.sound`](../papers/relay-2026-12-29/Draft-R362/Plan.lean#L121) and [`Plan362.power`](../papers/relay-2026-12-29/Draft-R362/Plan.lean#L130). Neither is a report of laboratory data.

## Checking the directory

This index compares declarations, axiom queries and saved Lean reports. It does not run Lean. The [R335 copy](../papers/relay-2026-12-29/Inside-R335/Local.lean) and its report match the [R334 source](../papers/relay-2026-12-29/Six-comparisons-R334/Local.lean) and report. The six declarations are counted once under the earlier companion. R361 and R362 are review drafts. Follow the individual instructions to reproduce a build with its imports.

## Guides and checks

| Guide | Study | Replay | Named results |
| --- | --- | --- | ---: |
| [R334](../papers/relay-2026-12-29/R334.md) | [What must a record keep for a question nobody has asked yet?](../papers/relay-2026-12-29/Inside-R334/README.md) | [Checks](../papers/relay-2026-12-29/Inside-R334/Checks.md) | 80 |
| [R335](../papers/relay-2026-12-29/R335.md) | [What three observers can tell from the order of their readings](../papers/relay-2026-12-29/Inside-R335/README.md) | [Checks](../papers/relay-2026-12-29/Inside-R335/Checks.md) | 62 |
| [R336](../papers/relay-2026-12-29/R336.md) | [What a network reveals about itself](../papers/relay-2026-12-29/Inside-R336/README.md) | [Checks](../papers/relay-2026-12-29/Inside-R336/Checks.md) | 50 |
| [R337](../papers/relay-2026-12-29/R337.md) | [What a finite observer can know about a larger world](../papers/relay-2026-12-29/Inside-R337/README.md) | [Checks](../papers/relay-2026-12-29/Inside-R337/Checks.md) | 37 |
| [R338](../papers/relay-2026-12-29/R338.md) | [A clock, a message and two waits](../papers/relay-2026-12-29/Inside-R338/README.md) | [Checks](../papers/relay-2026-12-29/Inside-R338/Checks.md) | 43 |
| [R339](../papers/relay-2026-12-29/R339.md) | [What an observer can measure using copies of the signal](../papers/relay-2026-12-29/Inside-R339/README.md) | [Checks](../papers/relay-2026-12-29/Inside-R339/Checks.md) | 36 |
| [R340](../papers/relay-2026-12-29/R340.md) | [What a shared record tells us about the world that wrote it](../papers/relay-2026-12-29/Inside-R340/README.md) | [Checks](../papers/relay-2026-12-29/Inside-R340/Checks.md) | 45 |
| [R341](../papers/relay-2026-12-29/R341.md) | [What can an observer tell from a return?](../papers/relay-2026-12-29/Inside-R341/README.md) | [Checks](../papers/relay-2026-12-29/Inside-R341/Checks.md) | 28 |
| [R342](../papers/relay-2026-12-29/R342.md) | [When a measurement has to keep its own time](../papers/relay-2026-12-29/Inside-R342/README.md) | [Checks](../papers/relay-2026-12-29/Inside-R342/Checks.md) | 14 |
| [R343](../papers/relay-2026-12-29/R343.md) | [One curve, four ways to supply a phase](../papers/relay-2026-12-29/Inside-R343/README.md) | [Checks](../papers/relay-2026-12-29/Inside-R343/Checks.md) | 38 |
| [R344](../papers/relay-2026-12-29/R344.md) | [What can an observer actually tell apart?](../papers/relay-2026-12-29/Inside-R344/README.md) | [Checks](../papers/relay-2026-12-29/Inside-R344/Checks.md) | 55 |
| [R345](../papers/relay-2026-12-29/R345.md) | [Can a world make its own measuring instrument?](../papers/relay-2026-12-29/Inside-R345/README.md) | [Checks](../papers/relay-2026-12-29/Inside-R345/Checks.md) | 64 |
| [R346](../papers/relay-2026-12-29/R346.md) | [What must an observer remember to discover the rules?](../papers/relay-2026-12-29/Inside-R346/README.md) | [Checks](../papers/relay-2026-12-29/Inside-R346/Checks.md) | 47 |
| [R347](../papers/relay-2026-12-29/R347.md) | [When can an observer stop learning a finite device?](../papers/relay-2026-12-29/Inside-R347/README.md) | [Checks](../papers/relay-2026-12-29/Inside-R347/Checks.md) | 108 |
| [R348](../papers/relay-2026-12-29/R348.md) | [How much can observers learn from inside?](../papers/relay-2026-12-29/Inside-R348/README.md) | [Checks](../papers/relay-2026-12-29/Inside-R348/Checks.md) | 33 |
| [R349](../papers/relay-2026-12-29/R349.md) | [How much of a world can one detector learn?](../papers/relay-2026-12-29/Inside-R349/README.md) | [Checks](../papers/relay-2026-12-29/Inside-R349/Checks.md) | 69 |
| [R350](../papers/relay-2026-12-29/R350.md) | [Two bits predict a change to a whole network](../papers/relay-2026-12-29/Inside-R350/README.md) | [Checks](../papers/relay-2026-12-29/Inside-R350/Checks.md) | 8 |
| [R351](../papers/relay-2026-12-29/R351.md) | [Who times the experiment?](../papers/relay-2026-12-29/Inside-R351/README.md) | [Checks](../papers/relay-2026-12-29/Inside-R351/Checks.md) | 73 |
| [R352](../papers/relay-2026-12-29/R352.md) | [R352 · When do private records imply a shared system?](../papers/relay-2026-12-29/Inside-R352/README.md) | [Checks](../papers/relay-2026-12-29/Inside-R352/Checks.md) | 99 |
| [R353](../papers/relay-2026-12-29/R353.md) | [Can a system choose how to test itself?](../papers/relay-2026-12-29/Inside-R353/README.md) | [Checks](../papers/relay-2026-12-29/Inside-R353/Checks.md) | 156 |
| [R354](../papers/relay-2026-12-29/R354.md) | [R354 · Can a passing signal change the geometry we measure?](../papers/relay-2026-12-29/Inside-R354/README.md) | [Checks](../papers/relay-2026-12-29/Inside-R354/Checks.md) | 144 |
| [R355](../papers/relay-2026-12-29/R355.md) | [R355 · Which differences can a world record about itself?](../papers/relay-2026-12-29/Inside-R355/README.md) | [Checks](../papers/relay-2026-12-29/Inside-R355/Checks.md) | 150 |
| [R356](../papers/relay-2026-12-29/R356.md) | [What can one detector learn about the whole network?](../papers/relay-2026-12-29/Inside-R356/README.md) | [Checks](../papers/relay-2026-12-29/Inside-R356/Checks.md) | 117 |
| [R357](../papers/relay-2026-12-29/R357.md) | [Can a clock discover its own mistakes?](../papers/relay-2026-12-29/Inside-R357/README.md) | [Checks](../papers/relay-2026-12-29/Inside-R357/Checks.md) | 111 |
| [R358](../papers/relay-2026-12-29/R358.md) | [How observers agree on a direction](../papers/relay-2026-12-29/Inside-R358/README.md) | [Checks](../papers/relay-2026-12-29/Inside-R358/Checks.md) | 47 |
| [R359](../papers/relay-2026-12-29/R359.md) | [When independent answers require interaction](../papers/relay-2026-12-29/Inside-R359/README.md) | [Checks](../papers/relay-2026-12-29/Inside-R359/Checks.md) | 41 |
| [R360](../papers/relay-2026-12-29/R360.md) | [When the question arrives](../papers/relay-2026-12-29/Inside-R360/README.md) | [Checks](../papers/relay-2026-12-29/Inside-R360/Checks.md) | 22 |

### Companion studies and review drafts

| Study | Read | Replay or saved reports | Named results |
| --- | --- | --- | ---: |
| Six-comparisons-R334 | [Six comparisons test whether three separate dials suffice](../papers/relay-2026-12-29/Six-comparisons-R334/README.md) | [Check](../papers/relay-2026-12-29/Six-comparisons-R334/README.md) | 8 |
| Three-observers-R334 | [One web, three observers and three ways to count](../papers/relay-2026-12-29/Three-observers-R334/README.md) | [Check](../papers/relay-2026-12-29/Three-observers-R334/README.md) | 6 |
| Shared-records-R335 | [Every group of five agrees. Can all six be right together?](../papers/relay-2026-12-29/Shared-records-R335/Shared.md) | [Check](../papers/relay-2026-12-29/Shared-records-R335/Order-log.txt) | 8 |
| Input-R344 | [Four input counts can tell us where a quantum link must be](../papers/relay-2026-12-29/Input-R344/README.md) | [Check](../papers/relay-2026-12-29/Input-R344/Ratio-log.txt) | 12 |
| Tally-R349 | [One launch, sixteen comparisons and one readable total](../papers/relay-2026-12-29/Tally-R349/README.md) | [Check](../papers/relay-2026-12-29/Tally-R349/Checks.md) | 17 |
| Load-R351 | [When does a map follow from the readings?](../papers/relay-2026-12-29/Load-R351/README.md) | [Check](../papers/relay-2026-12-29/Load-R351/Checks.md) | 28 |
| Source-R352 | [R352 companion · What does shared evidence cost?](../papers/relay-2026-12-29/Source-R352/README.md) | [Check](../papers/relay-2026-12-29/Source-R352/Checks.md) | 29 |
| Draft-R361 | [How much can the observers verify from inside?](../docs/relay334/Draft-R361/README.md) | [Check](../docs/relay334/Draft-R361/README.md#formal-boundary-and-reproduction) | 28 |
| Draft-R362 | [Two notebooks and one hidden interaction](../docs/relay334/Draft-R362/README.md) | [Check](../docs/relay334/Draft-R362/README.md#reproduce-locally) | 32 |

## Lean sources

**150 sources · 1,945 theorems and lemmas**

| Module | Purpose | Named results |
| --- | --- | ---: |
| [Draft-R361.Path](#draft-r361path) | Two path audits and the score available to a shared plan | 10 |
| [Draft-R361.Reserve](#draft-r361reserve) | How much can the observers verify from inside? | 6 |
| [Draft-R361.Trial](#draft-r361trial) | Risk bounds for a sequence of trials with conditional mean constraints | 9 |
| [Draft-R361.Weighted](#draft-r361weighted) | How much can the observers verify from inside? | 3 |
| [Draft-R362.Access](#draft-r362access) | Equivalent operations on protected histories | 4 |
| [Draft-R362.Envelope](#draft-r362envelope) | Score and visibility bounds for four vectors with specified symmetries | 8 |
| [Draft-R362.Four](#draft-r362four) | Inequalities for the average and contrast under four question settings | 6 |
| [Draft-R362.Plan](#draft-r362plan) | Conditional risk bounds for the proposed primary experiment | 14 |
| [Input-R344.Ratio](#input-r344ratio) | Four input counts can tell us where a quantum link must be | 12 |
| [Inside-R334.Full](#inside-r334full) | What must a record keep for a question nobody has asked yet? | 4 |
| [Inside-R334.Geometry](#inside-r334geometry) | What must a record keep for a question nobody has asked yet? | 26 |
| [Inside-R334.Merge](#inside-r334merge) | What must a record keep for a question nobody has asked yet? | 6 |
| [Inside-R334.Rank](#inside-r334rank) | R334. A dimension bound from mismatched prefix and query amplitudes | 10 |
| [Inside-R334.Score](#inside-r334score) | What must a record keep for a question nobody has asked yet? | 20 |
| [Inside-R334.Threshold](#inside-r334threshold) | What must a record keep for a question nobody has asked yet? | 14 |
| [Inside-R335.Anchor](#inside-r335anchor) | What three observers can tell from the order of their readings | 8 |
| [Inside-R335.BellPair](#inside-r335bellpair) | What three observers can tell from the order of their readings | 7 |
| [Inside-R335.Blocks](#inside-r335blocks) | What three observers can tell from the order of their readings | 5 |
| [Inside-R335.Bounds](#inside-r335bounds) | What three observers can tell from the order of their readings | 7 |
| [Inside-R335.Cycle](#inside-r335cycle) | What three observers can tell from the order of their readings | 4 |
| [Inside-R335.Feedback](#inside-r335feedback) | What three observers can tell from the order of their readings | 7 |
| [Inside-R335.Phase](#inside-r335phase) | What three observers can tell from the order of their readings | 4 |
| [Inside-R335.Seven](#inside-r335seven) | What three observers can tell from the order of their readings | 2 |
| [Inside-R335.Shell](#inside-r335shell) | What three observers can tell from the order of their readings | 6 |
| [Inside-R335.Transient](#inside-r335transient) | What three observers can tell from the order of their readings | 12 |
| [Inside-R336.Inverse](#inside-r336inverse) | What a network reveals about itself | 5 |
| [Inside-R336.Power](#inside-r336power) | What a network reveals about itself | 9 |
| [Inside-R336.Pulse](#inside-r336pulse) | What a network reveals about itself | 9 |
| [Inside-R336.Speed](#inside-r336speed) | What a network reveals about itself | 8 |
| [Inside-R336.Transport](#inside-r336transport) | What a network reveals about itself | 8 |
| [Inside-R336.Walk](#inside-r336walk) | What a network reveals about itself | 11 |
| [Inside-R337.Mean](#inside-r337mean) | What a finite observer can know about a larger world | 8 |
| [Inside-R337.Record](#inside-r337record) | What a finite observer can know about a larger world | 18 |
| [Inside-R337.Shadow](#inside-r337shadow) | What a finite observer can know about a larger world | 11 |
| [Inside-R338.Clock](#inside-r338clock) | A clock, a message and two waits | 13 |
| [Inside-R338.Dual](#inside-r338dual) | A clock, a message and two waits | 11 |
| [Inside-R338.Memory](#inside-r338memory) | A clock, a message and two waits | 10 |
| [Inside-R338.Return](#inside-r338return) | A clock, a message and two waits | 9 |
| [Inside-R339.Clicks](#inside-r339clicks) | What an observer can measure using copies of the signal | 12 |
| [Inside-R339.Rigidity](#inside-r339rigidity) | What an observer can measure using copies of the signal | 12 |
| [Inside-R339.Static](#inside-r339static) | What an observer can measure using copies of the signal | 12 |
| [Inside-R340.Contact](#inside-r340contact) | What a shared record tells us about the world that wrote it | 14 |
| [Inside-R340.Copies](#inside-r340copies) | What a shared record tells us about the world that wrote it | 5 |
| [Inside-R340.Exchange](#inside-r340exchange) | What a shared record tells us about the world that wrote it | 20 |
| [Inside-R340.Sharing](#inside-r340sharing) | What a shared record tells us about the world that wrote it | 6 |
| [Inside-R341.Reach](#inside-r341reach) | What can an observer tell from a return? | 14 |
| [Inside-R341.Share](#inside-r341share) | What can an observer tell from a return? | 9 |
| [Inside-R341.Watch](#inside-r341watch) | What can an observer tell from a return? | 5 |
| [Inside-R342.Clock](#inside-r342clock) | When a measurement has to keep its own time | 7 |
| [Inside-R342.Size](#inside-r342size) | When a measurement has to keep its own time | 7 |
| [Inside-R343.Banks](#inside-r343banks) | One curve, four ways to supply a phase | 5 |
| [Inside-R343.Counter](#inside-r343counter) | One curve, four ways to supply a phase | 4 |
| [Inside-R343.Depth](#inside-r343depth) | One curve, four ways to supply a phase | 7 |
| [Inside-R343.Dual](#inside-r343dual) | One curve, four ways to supply a phase | 4 |
| [Inside-R343.Locate](#inside-r343locate) | One curve, four ways to supply a phase | 5 |
| [Inside-R343.Program](#inside-r343program) | One curve, four ways to supply a phase | 13 |
| [Inside-R344.Coherent](#inside-r344coherent) | What can an observer actually tell apart? | 8 |
| [Inside-R344.Contact](#inside-r344contact) | What can an observer actually tell apart? | 8 |
| [Inside-R344.Echo](#inside-r344echo) | What can an observer actually tell apart? | 7 |
| [Inside-R344.Filter](#inside-r344filter) | What can an observer actually tell apart? | 5 |
| [Inside-R344.Marginal](#inside-r344marginal) | What can an observer actually tell apart? | 10 |
| [Inside-R344.Moments](#inside-r344moments) | What can an observer actually tell apart? | 10 |
| [Inside-R344.Rewire](#inside-r344rewire) | What can an observer actually tell apart? | 7 |
| [Inside-R345.Fork](#inside-r345fork) | Can a world make its own measuring instrument? | 7 |
| [Inside-R345.Price](#inside-r345price) | Can a world make its own measuring instrument? | 14 |
| [Inside-R345.Return](#inside-r345return) | Can a world make its own measuring instrument? | 24 |
| [Inside-R345.Sign](#inside-r345sign) | Can a world make its own measuring instrument? | 10 |
| [Inside-R345.Witness](#inside-r345witness) | Can a world make its own measuring instrument? | 9 |
| [Inside-R346.Bounds](#inside-r346bounds) | What must an observer remember to discover the rules? | 8 |
| [Inside-R346.Channels](#inside-r346channels) | What must an observer remember to discover the rules? | 12 |
| [Inside-R346.Meter](#inside-r346meter) | What must an observer remember to discover the rules? | 6 |
| [Inside-R346.Mixture](#inside-r346mixture) | What must an observer remember to discover the rules? | 7 |
| [Inside-R346.Wait](#inside-r346wait) | What must an observer remember to discover the rules? | 14 |
| [Inside-R347.Balance](#inside-r347balance) | R347 · Persistence of rank plateaus for two commuting bistochastic families | 27 |
| [Inside-R347.Bell](#inside-r347bell) | When can an observer stop learning a finite device? | 16 |
| [Inside-R347.Growth](#inside-r347growth) | When can an observer stop learning a finite device? | 17 |
| [Inside-R347.Replay](#inside-r347replay) | When can an observer stop learning a finite device? | 24 |
| [Inside-R347.Signal](#inside-r347signal) | When can an observer stop learning a finite device? | 6 |
| [Inside-R347.Stop](#inside-r347stop) | When can an observer stop learning a finite device? | 18 |
| [Inside-R348.Algebra](#inside-r348algebra) | R348 · The intertwiner determines multiplication | 18 |
| [Inside-R348.Return](#inside-r348return) | How much can observers learn from inside? | 15 |
| [Inside-R349.Contact](#inside-r349contact) | R349 · Which directions can a shared reference expose? | 22 |
| [Inside-R349.Counts](#inside-r349counts) | How much of a world can one detector learn? | 11 |
| [Inside-R349.Moment](#inside-r349moment) | How much of a world can one detector learn? | 10 |
| [Inside-R349.Phases](#inside-r349phases) | R349 · Consistent phases on a finite frequency set | 8 |
| [Inside-R349.Port](#inside-r349port) | How much of a world can one detector learn? | 7 |
| [Inside-R349.Ready](#inside-r349ready) | How much of a world can one detector learn? | 3 |
| [Inside-R349.Span](#inside-r349span) | How much of a world can one detector learn? | 8 |
| [Inside-R350.Echo](#inside-r350echo) | Two bits predict a change to a whole network | 8 |
| [Inside-R351.Clock](#inside-r351clock) | Who times the experiment? | 21 |
| [Inside-R351.Embed](#inside-r351embed) | Who times the experiment? | 15 |
| [Inside-R351.Error](#inside-r351error) | Who times the experiment? | 28 |
| [Inside-R351.Pointer](#inside-r351pointer) | Who times the experiment? | 9 |
| [Inside-R352.Block](#inside-r352block) | R352 · When do private records imply a shared system? | 20 |
| [Inside-R352.Frame](#inside-r352frame) | R352 · When do private records imply a shared system? | 17 |
| [Inside-R352.Join](#inside-r352join) | R352 · When do private records imply a shared system? | 12 |
| [Inside-R352.Ports](#inside-r352ports) | R352 · When do private records imply a shared system? | 5 |
| [Inside-R352.Share](#inside-r352share) | R352 · When do private records imply a shared system? | 22 |
| [Inside-R352.Tangent](#inside-r352tangent) | R352 · When do private records imply a shared system? | 23 |
| [Inside-R353.Change](#inside-r353change) | Can a system choose how to test itself? | 49 |
| [Inside-R353.Choice](#inside-r353choice) | Can a system choose how to test itself? | 34 |
| [Inside-R353.Echo](#inside-r353echo) | Can a system choose how to test itself? | 14 |
| [Inside-R353.Order](#inside-r353order) | Can a system choose how to test itself? | 35 |
| [Inside-R353.Synthesis](#inside-r353synthesis) | Can a system choose how to test itself? | 24 |
| [Inside-R354.Back](#inside-r354back) | R354 · Can a passing signal change the geometry we measure? | 47 |
| [Inside-R354.Balance](#inside-r354balance) | R354 · Can a passing signal change the geometry we measure? | 34 |
| [Inside-R354.Direction](#inside-r354direction) | R354 · Can a passing signal change the geometry we measure? | 5 |
| [Inside-R354.Relay](#inside-r354relay) | R354 · Can a passing signal change the geometry we measure? | 45 |
| [Inside-R354.Witness](#inside-r354witness) | R354 · Can a passing signal change the geometry we measure? | 13 |
| [Inside-R355.Blind](#inside-r355blind) | R355 · Which differences can a world record about itself? | 60 |
| [Inside-R355.Bridge](#inside-r355bridge) | R355 · Which differences can a world record about itself? | 2 |
| [Inside-R355.Clock](#inside-r355clock) | R355 · Which differences can a world record about itself? | 74 |
| [Inside-R355.Pace](#inside-r355pace) | R355 · Which differences can a world record about itself? | 6 |
| [Inside-R355.Threshold](#inside-r355threshold) | R355 · Which differences can a world record about itself? | 8 |
| [Inside-R356.Hidden](#inside-r356hidden) | What can one detector learn about the whole network? | 7 |
| [Inside-R356.Interfere](#inside-r356interfere) | What can one detector learn about the whole network? | 57 |
| [Inside-R356.Rank](#inside-r356rank) | What can one detector learn about the whole network? | 45 |
| [Inside-R356.Window](#inside-r356window) | What can one detector learn about the whole network? | 8 |
| [Inside-R357.Calibrate](#inside-r357calibrate) | Can a clock discover its own mistakes? | 73 |
| [Inside-R357.Compare](#inside-r357compare) | Can a clock discover its own mistakes? | 4 |
| [Inside-R357.Echo](#inside-r357echo) | Can a clock discover its own mistakes? | 9 |
| [Inside-R357.Gram](#inside-r357gram) | Can a clock discover its own mistakes? | 8 |
| [Inside-R357.Six](#inside-r357six) | Can a clock discover its own mistakes? | 8 |
| [Inside-R357.Three](#inside-r357three) | Can a clock discover its own mistakes? | 9 |
| [Inside-R358.After](#inside-r358after) | How observers agree on a direction | 4 |
| [Inside-R358.Corner](#inside-r358corner) | How observers agree on a direction | 2 |
| [Inside-R358.Loop](#inside-r358loop) | How observers agree on a direction | 10 |
| [Inside-R358.Price](#inside-r358price) | How observers agree on a direction | 5 |
| [Inside-R358.Quarter](#inside-r358quarter) | How observers agree on a direction | 11 |
| [Inside-R358.Reference](#inside-r358reference) | How observers agree on a direction | 5 |
| [Inside-R358.Sector](#inside-r358sector) | How observers agree on a direction | 10 |
| [Inside-R359.Batch](#inside-r359batch) | When independent answers require interaction | 8 |
| [Inside-R359.Ceiling](#inside-r359ceiling) | When independent answers require interaction | 9 |
| [Inside-R359.Contact](#inside-r359contact) | When independent answers require interaction | 7 |
| [Inside-R359.Joint](#inside-r359joint) | When independent answers require interaction | 9 |
| [Inside-R359.Record](#inside-r359record) | When independent answers require interaction | 8 |
| [Inside-R360.Clock](#inside-r360clock) | When the question arrives | 12 |
| [Inside-R360.Late](#inside-r360late) | When the question arrives | 10 |
| [Load-R351.Load](#load-r351load) | When does a map follow from the readings? | 13 |
| [Load-R351.Ratio](#load-r351ratio) | When does a map follow from the readings? | 15 |
| [Shared-records-R335.Order](#shared-records-r335order) | Shared-records-R335.Order | 8 |
| [Six-comparisons-R334.Labels](#six-comparisons-r334labels) | Six comparisons test whether three separate dials suffice | 2 |
| [Six-comparisons-R334.Local](#six-comparisons-r334local) | Six comparisons test whether three separate dials suffice | 6 |
| [Source-R352.Fill](#source-r352fill) | R352 companion · What does shared evidence cost? | 15 |
| [Source-R352.Pack](#source-r352pack) | R352 companion · What does shared evidence cost? | 14 |
| [Tally-R349.Answer](#tally-r349answer) | One launch, sixteen comparisons and one readable total | 6 |
| [Tally-R349.Congruence](#tally-r349congruence) | One launch, sixteen comparisons and one readable total | 5 |
| [Tally-R349.Mix](#tally-r349mix) | One launch, sixteen comparisons and one readable total | 6 |
| [Three-observers-R334.Detour](#three-observers-r334detour) | One web, three observers and three ways to count | 2 |
| [Three-observers-R334.Sheets](#three-observers-r334sheets) | One web, three observers and three ways to count | 4 |

## Draft-R361.Path

[Open `papers/relay-2026-12-29/Draft-R361/Path.lean`](../papers/relay-2026-12-29/Draft-R361/Path.lean) · 159 lines · [Study](../docs/relay334/Draft-R361/README.md) · [Compiler report](../papers/relay-2026-12-29/Draft-R361/Path-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Path361.disk`](../papers/relay-2026-12-29/Draft-R361/Path.lean#L27) | — | — |
| [`Path361.prob_min`](../papers/relay-2026-12-29/Draft-R361/Path.lean#L39) | — | — |
| [`Path361.parity`](../papers/relay-2026-12-29/Draft-R361/Path.lean#L61) | — | — |
| [`Path361.least_loss`](../papers/relay-2026-12-29/Draft-R361/Path.lean#L73) | — | — |
| [`Path361.tangent`](../papers/relay-2026-12-29/Draft-R361/Path.lean#L94) | — | — |
| [`Path361.path_bound`](../papers/relay-2026-12-29/Draft-R361/Path.lean#L106) | — | — |
| [`Path361.mixed`](../papers/relay-2026-12-29/Draft-R361/Path.lean#L113) | — | — |
| [`Path361.one_fifth`](../papers/relay-2026-12-29/Draft-R361/Path.lean#L126) | — | — |
| [`Path361.floor_test`](../papers/relay-2026-12-29/Draft-R361/Path.lean#L134) | — | — |
| [`Path361.audit`](../papers/relay-2026-12-29/Draft-R361/Path.lean#L140) | — | — |

## Draft-R361.Reserve

[Open `papers/relay-2026-12-29/Draft-R361/Reserve.lean`](../papers/relay-2026-12-29/Draft-R361/Reserve.lean) · 80 lines · [Study](../docs/relay334/Draft-R361/README.md) · [Compiler report](../papers/relay-2026-12-29/Draft-R361/Reserve-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Reserve361.needs_room`](../papers/relay-2026-12-29/Draft-R361/Reserve.lean#L11) | — | — |
| [`Reserve361.transcripts`](../papers/relay-2026-12-29/Draft-R361/Reserve.lean#L19) | — | — |
| [`Reserve361.readable`](../papers/relay-2026-12-29/Draft-R361/Reserve.lean#L34) | — | — |
| [`Reserve361.full_input`](../papers/relay-2026-12-29/Draft-R361/Reserve.lean#L58) | — | — |
| [`Reserve361.gap`](../papers/relay-2026-12-29/Draft-R361/Reserve.lean#L61) | — | — |
| [`Reserve361.average`](../papers/relay-2026-12-29/Draft-R361/Reserve.lean#L66) | — | — |

## Draft-R361.Trial

[Open `papers/relay-2026-12-29/Draft-R361/Trial.lean`](../papers/relay-2026-12-29/Draft-R361/Trial.lean) · 147 lines · [Study](../docs/relay334/Draft-R361/README.md) · [Compiler report](../papers/relay-2026-12-29/Draft-R361/Trial-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Trial361.node_bound`](../papers/relay-2026-12-29/Draft-R361/Trial.lean#L25) | — | — |
| [`Trial361.chord`](../papers/relay-2026-12-29/Draft-R361/Trial.lean#L40) | — | — |
| [`Trial361.local_factor`](../papers/relay-2026-12-29/Draft-R361/Trial.lean#L45) | — | — |
| [`Trial361.adaptive`](../papers/relay-2026-12-29/Draft-R361/Trial.lean#L71) | — | — |
| [`Trial361.risk`](../papers/relay-2026-12-29/Draft-R361/Trial.lean#L99) | — | — |
| [`Trial361.block`](../papers/relay-2026-12-29/Draft-R361/Trial.lean#L106) | — | — |
| [`Trial361.divide`](../papers/relay-2026-12-29/Draft-R361/Trial.lean#L117) | — | — |
| [`Trial361.chunk`](../papers/relay-2026-12-29/Draft-R361/Trial.lean#L122) | — | — |
| [`Trial361.controlled_trial`](../papers/relay-2026-12-29/Draft-R361/Trial.lean#L129) | — | — |

## Draft-R361.Weighted

[Open `papers/relay-2026-12-29/Draft-R361/Weighted.lean`](../papers/relay-2026-12-29/Draft-R361/Weighted.lean) · 75 lines · [Study](../docs/relay334/Draft-R361/README.md) · [Compiler report](../papers/relay-2026-12-29/Draft-R361/Weighted-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Weighted361.discounted`](../papers/relay-2026-12-29/Draft-R361/Weighted.lean#L24) | — | — |
| [`Weighted361.weighted_risk`](../papers/relay-2026-12-29/Draft-R361/Weighted.lean#L53) | — | — |
| [`Weighted361.budget`](../papers/relay-2026-12-29/Draft-R361/Weighted.lean#L62) | — | — |

## Draft-R362.Access

[Open `papers/relay-2026-12-29/Draft-R362/Access.lean`](../papers/relay-2026-12-29/Draft-R362/Access.lean) · 85 lines · [Study](../docs/relay334/Draft-R362/README.md) · [Compiler report](../papers/relay-2026-12-29/Draft-R362/Access-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Access362.telescope`](../papers/relay-2026-12-29/Draft-R362/Access.lean#L13) | — | — |
| [`Access362.post_cut`](../papers/relay-2026-12-29/Draft-R362/Access.lean#L28) | — | — |
| [`Access362.recover_form`](../papers/relay-2026-12-29/Draft-R362/Access.lean#L35) | — | — |
| [`Access362.two_intervals`](../papers/relay-2026-12-29/Draft-R362/Access.lean#L54) | — | — |

## Draft-R362.Envelope

[Open `papers/relay-2026-12-29/Draft-R362/Envelope.lean`](../papers/relay-2026-12-29/Draft-R362/Envelope.lean) · 128 lines · [Study](../docs/relay334/Draft-R362/README.md) · [Compiler report](../papers/relay-2026-12-29/Draft-R362/Envelope-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Envelope362.add_sq`](../papers/relay-2026-12-29/Draft-R362/Envelope.lean#L25) | — | — |
| [`Envelope362.sub_sq`](../papers/relay-2026-12-29/Draft-R362/Envelope.lean#L31) | — | — |
| [`Envelope362.rows`](../papers/relay-2026-12-29/Draft-R362/Envelope.lean#L34) | — | — |
| [`Envelope362.collect`](../papers/relay-2026-12-29/Draft-R362/Envelope.lean#L46) | — | — |
| [`Envelope362.interference`](../papers/relay-2026-12-29/Draft-R362/Envelope.lean#L55) | — | — |
| [`Envelope362.col`](../papers/relay-2026-12-29/Draft-R362/Envelope.lean#L77) | — | — |
| [`Envelope362.quantum`](../papers/relay-2026-12-29/Draft-R362/Envelope.lean#L87) | — | — |
| [`Envelope362.for_trial`](../papers/relay-2026-12-29/Draft-R362/Envelope.lean#L114) | — | — |

## Draft-R362.Four

[Open `papers/relay-2026-12-29/Draft-R362/Four.lean`](../papers/relay-2026-12-29/Draft-R362/Four.lean) · 73 lines · [Study](../docs/relay334/Draft-R362/README.md) · [Compiler report](../papers/relay-2026-12-29/Draft-R362/Four-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Four362.hadamard`](../papers/relay-2026-12-29/Draft-R362/Four.lean#L10) | — | — |
| [`Four362.circle`](../papers/relay-2026-12-29/Draft-R362/Four.lean#L14) | — | — |
| [`Four362.strip`](../papers/relay-2026-12-29/Draft-R362/Four.lean#L28) | — | — |
| [`Four362.local_box`](../papers/relay-2026-12-29/Draft-R362/Four.lean#L39) | — | — |
| [`Four362.local_shape`](../papers/relay-2026-12-29/Draft-R362/Four.lean#L55) | — | — |
| [`Four362.target`](../papers/relay-2026-12-29/Draft-R362/Four.lean#L60) | — | — |

## Draft-R362.Plan

[Open `papers/relay-2026-12-29/Draft-R362/Plan.lean`](../papers/relay-2026-12-29/Draft-R362/Plan.lean) · 197 lines · [Study](../docs/relay334/Draft-R362/README.md) · [Compiler report](../papers/relay-2026-12-29/Draft-R362/Plan-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Plan362.shared`](../papers/relay-2026-12-29/Draft-R362/Plan.lean#L14) | — | — |
| [`Plan362.independent`](../papers/relay-2026-12-29/Draft-R362/Plan.lean#L31) | — | — |
| [`Plan362.target`](../papers/relay-2026-12-29/Draft-R362/Plan.lean#L37) | — | — |
| [`Plan362.local_bound`](../papers/relay-2026-12-29/Draft-R362/Plan.lean#L46) | — | — |
| [`Plan362.lower_flag`](../papers/relay-2026-12-29/Draft-R362/Plan.lean#L71) | — | — |
| [`Plan362.upper_flag`](../papers/relay-2026-12-29/Draft-R362/Plan.lean#L81) | — | — |
| [`Plan362.adaptive_tail`](../papers/relay-2026-12-29/Draft-R362/Plan.lean#L91) | — | — |
| [`Plan362.chance`](../papers/relay-2026-12-29/Draft-R362/Plan.lean#L114) | — | — |
| [`Plan362.sound`](../papers/relay-2026-12-29/Draft-R362/Plan.lean#L121) | — | — |
| [`Plan362.power`](../papers/relay-2026-12-29/Draft-R362/Plan.lean#L130) | — | — |
| [`Plan362.floor_quantum`](../papers/relay-2026-12-29/Draft-R362/Plan.lean#L140) | — | — |
| [`Plan362.excess_flag`](../papers/relay-2026-12-29/Draft-R362/Plan.lean#L149) | — | — |
| [`Plan362.excess`](../papers/relay-2026-12-29/Draft-R362/Plan.lean#L159) | — | — |
| [`Plan362.protected_quantum`](../papers/relay-2026-12-29/Draft-R362/Plan.lean#L172) | — | — |

## Input-R344.Ratio

[Open `papers/relay-2026-12-29/Input-R344/Ratio.lean`](../papers/relay-2026-12-29/Input-R344/Ratio.lean) · 132 lines · [Study](../papers/relay-2026-12-29/Input-R344/README.md) · [Compiler report](../papers/relay-2026-12-29/Input-R344/Ratio-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Ratio344.input_bound`](../papers/relay-2026-12-29/Input-R344/Ratio.lean#L21) | A positive partial transpose of the input imposes a lower bound. | — |
| [`Ratio344.effect_bound`](../papers/relay-2026-12-29/Input-R344/Ratio.lean#L29) | A positive partial transpose of the effect imposes an upper bound. | — |
| [`Ratio344.gap_iff`](../papers/relay-2026-12-29/Input-R344/Ratio.lean#L37) | Strict separation of the two ratio bounds in the original scale. | — |
| [`Ratio344.normalized_iff`](../papers/relay-2026-12-29/Input-R344/Ratio.lean#L44) | In normalized units, strict separation starts at the positive root of x² + x = 1. | — |
| [`Ratio344.golden_iff`](../papers/relay-2026-12-29/Input-R344/Ratio.lean#L50) | The critical ratio is the reciprocal of the golden ratio. | — |
| [`Ratio344.interior`](../papers/relay-2026-12-29/Input-R344/Ratio.lean#L62) | Within the exact open interval neither candidate inequality holds. | — |
| [`Ratio344.input_sharp`](../papers/relay-2026-12-29/Input-R344/Ratio.lean#L72) | At the level of the reduced inequalities every ratio at or above the input threshold is possible. This makes no assertion of physical realizability of the corresponding scalar data. | — |
| [`Ratio344.effect_sharp`](../papers/relay-2026-12-29/Input-R344/Ratio.lean#L83) | The effect threshold is sharp for its own scalar inequalities. The two candidate models can have different u and v. | — |
| [`Ratio344.limits`](../papers/relay-2026-12-29/Input-R344/Ratio.lean#L94) | Numerical thresholds use rational arithmetic. | — |
| [`Ratio344.input_numeric`](../papers/relay-2026-12-29/Input-R344/Ratio.lean#L99) | — | — |
| [`Ratio344.effect_numeric`](../papers/relay-2026-12-29/Input-R344/Ratio.lean#L105) | — | — |
| [`Ratio344.middle`](../papers/relay-2026-12-29/Input-R344/Ratio.lean#L112) | In the closed middle interval both partial-transpose bounds fail. | — |

## Inside-R334.Full

[Open `papers/relay-2026-12-29/Inside-R334/Full.lean`](../papers/relay-2026-12-29/Inside-R334/Full.lean) · 78 lines · [Study](../papers/relay-2026-12-29/Inside-R334/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R334/Full-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Full334.pairs`](../papers/relay-2026-12-29/Inside-R334/Full.lean#L35) | All 81 ordered pairs. Row maxima allow the best of the 16 encodings. | — |
| [`Full334.oneBit`](../papers/relay-2026-12-29/Inside-R334/Full.lean#L41) | — | — |
| [`Full334.attained`](../papers/relay-2026-12-29/Inside-R334/Full.lean#L54) | Use OC on 01 and NO elsewhere. Row totals are 7,14,13,4. | — |
| [`Full334.mixture`](../papers/relay-2026-12-29/Inside-R334/Full.lean#L61) | Shared randomness independent of the input and question. | — |

## Inside-R334.Geometry

[Open `papers/relay-2026-12-29/Inside-R334/Geometry.lean`](../papers/relay-2026-12-29/Inside-R334/Geometry.lean) · 371 lines · [Study](../papers/relay-2026-12-29/Inside-R334/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R334/Geometry-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Geometry334.doubling`](../papers/relay-2026-12-29/Inside-R334/Geometry.lean#L26) | — | — |
| [`Geometry334.cosine`](../papers/relay-2026-12-29/Inside-R334/Geometry.lean#L40) | The comparison uses a supplied cosine computed from the three lengths. | — |
| [`Geometry334.orbit`](../papers/relay-2026-12-29/Inside-R334/Geometry.lean#L49) | — | — |
| [`Geometry334.escape`](../papers/relay-2026-12-29/Inside-R334/Geometry.lean#L57) | — | — |
| [`Geometry334.invariant`](../papers/relay-2026-12-29/Inside-R334/Geometry.lean#L62) | — | — |
| [`Geometry334.rearrange`](../papers/relay-2026-12-29/Inside-R334/Geometry.lean#L68) | — | — |
| [`Geometry334.quadratic`](../papers/relay-2026-12-29/Inside-R334/Geometry.lean#L74) | — | — |
| [`Geometry334.fromCosines`](../papers/relay-2026-12-29/Inside-R334/Geometry.lean#L80) | — | — |
| [`Geometry334.gap`](../papers/relay-2026-12-29/Inside-R334/Geometry.lean#L89) | — | — |
| [`Geometry334.collapse`](../papers/relay-2026-12-29/Inside-R334/Geometry.lean#L100) | — | — |
| [`Geometry334.pin`](../papers/relay-2026-12-29/Inside-R334/Geometry.lean#L112) | — | — |
| [`Geometry334.sampleLimit`](../papers/relay-2026-12-29/Inside-R334/Geometry.lean#L132) | — | — |
| [`Geometry334.pinDyadic`](../papers/relay-2026-12-29/Inside-R334/Geometry.lean#L140) | Only the two triangle inequalities involving the long sides are used. | — |
| [`Geometry334.edge`](../papers/relay-2026-12-29/Inside-R334/Geometry.lean#L164) | — | — |
| [`Geometry334.sampleRange`](../papers/relay-2026-12-29/Inside-R334/Geometry.lean#L171) | — | — |
| [`Geometry334.sampleOrder`](../papers/relay-2026-12-29/Inside-R334/Geometry.lean#L177) | — | — |
| [`Geometry334.sampleLong`](../papers/relay-2026-12-29/Inside-R334/Geometry.lean#L185) | — | — |
| [`Geometry334.sampleShort`](../papers/relay-2026-12-29/Inside-R334/Geometry.lean#L194) | — | — |
| [`Geometry334.agree`](../papers/relay-2026-12-29/Inside-R334/Geometry.lean#L206) | Two different orbits are compared by the same triangles. | — |
| [`Geometry334.common`](../papers/relay-2026-12-29/Inside-R334/Geometry.lean#L220) | — | — |
| [`Geometry334.scaleFromLengths`](../papers/relay-2026-12-29/Inside-R334/Geometry.lean#L233) | — | — |
| [`Geometry334.triangleBound`](../papers/relay-2026-12-29/Inside-R334/Geometry.lean#L244) | — | — |
| [`Geometry334.stepFromLengths`](../papers/relay-2026-12-29/Inside-R334/Geometry.lean#L255) | Reduce the cosine at the middle vertex of the triple (1,s,s²). | — |
| [`Geometry334.allPairs`](../papers/relay-2026-12-29/Inside-R334/Geometry.lean#L274) | — | — |
| [`Geometry334.quarter`](../papers/relay-2026-12-29/Inside-R334/Geometry.lean#L297) | Equal large inputs and a shrinking third input force a lower bound on the free coefficient. Only the triangle inequality and the pair law enter. | — |
| [`Geometry334.geometry`](../papers/relay-2026-12-29/Inside-R334/Geometry.lean#L320) | Main theorem. The cosine relation and triangle geometry suffice at every positive scale. Neither a tail limit nor any regularity is assumed. | — |

## Inside-R334.Merge

[Open `papers/relay-2026-12-29/Inside-R334/Merge.lean`](../papers/relay-2026-12-29/Inside-R334/Merge.lean) · 126 lines · [Study](../papers/relay-2026-12-29/Inside-R334/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R334/Merge-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Merge334.remainder`](../papers/relay-2026-12-29/Inside-R334/Merge.lean#L33) | Each row has exactly enough mass left for its private messages. | — |
| [`Merge334.exchange`](../papers/relay-2026-12-29/Inside-R334/Merge.lean#L40) | — | — |
| [`Merge334.swap`](../papers/relay-2026-12-29/Inside-R334/Merge.lean#L46) | Question B exchanges rows 1 and 2. Both swaps preserve branch weights. | — |
| [`Merge334.leftover`](../papers/relay-2026-12-29/Inside-R334/Merge.lean#L53) | The mass left on C when the first two coordinates have been filled. | — |
| [`Merge334.rowTwo`](../papers/relay-2026-12-29/Inside-R334/Merge.lean#L64) | For these chosen branch sizes the C budget in row 2 is exactly where the binary threshold enters. | — |
| [`Merge334.construction`](../papers/relay-2026-12-29/Inside-R334/Merge.lean#L80) | The inequality w ≤ 1 already follows from r ≥ 0 and r+w ≤ 1. | — |

## Inside-R334.Rank

[Open `papers/relay-2026-12-29/Inside-R334/Rank.lean`](../papers/relay-2026-12-29/Inside-R334/Rank.lean) · 189 lines · [Study](../papers/relay-2026-12-29/Inside-R334/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R334/Rank-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`PrefixRank.full_rank`](../papers/relay-2026-12-29/Inside-R334/Rank.lean#L18) | Column dominance excludes the eigenvalue zero by Gershgorin. | — |
| [`PrefixRank.rank_bound`](../papers/relay-2026-12-29/Inside-R334/Rank.lean#L34) | Express all vectors in a single basis. The width of the first factor is the dimension of the common space, independently of the number of probes. | — |
| [`PrefixRank.prefix_bound`](../papers/relay-2026-12-29/Inside-R334/Rank.lean#L49) | The strict pivot test forces one dimension for every prefix. | — |
| [`PrefixRank.positive_witness`](../papers/relay-2026-12-29/Inside-R334/Rank.lean#L61) | At least one positive-weight member inherits a strict expected inequality. | — |
| [`PrefixRank.weighted_cauchy`](../papers/relay-2026-12-29/Inside-R334/Rank.lean#L71) | — | — |
| [`PrefixRank.rms_witness`](../papers/relay-2026-12-29/Inside-R334/Rank.lean#L81) | Reweight by the target amplitude and use Cauchy-Schwarz. This selects a component from a mixture even when only mean squares are known. | — |
| [`PrefixRank.detector_bound`](../papers/relay-2026-12-29/Inside-R334/Rank.lean#L117) | A vector-valued query may have many outputs. For row i, take a norming functional of the selected diagonal output. This preserves the diagonal norm and cannot increase any other norm in that row. | — |
| [`PrefixRank.mean_bound`](../papers/relay-2026-12-29/Inside-R334/Rank.lean#L130) | Finite mixtures, with a possibly different component set for each prefix. Strict dominance in the mean absolute amplitudes suffices. | — |
| [`PrefixRank.square_bound`](../papers/relay-2026-12-29/Inside-R334/Rank.lean#L144) | The square-root probability matrix need not have low rank. Select one support component per prefix first, then scalarize the query outputs. | — |
| [`PrefixRank.scaled_square_bound`](../papers/relay-2026-12-29/Inside-R334/Rank.lean#L158) | It is enough to have one common nonnegative rescaling of the detector rows. This permits asymmetric leakage across different prefixes. | — |

## Inside-R334.Score

[Open `papers/relay-2026-12-29/Inside-R334/Score.lean`](../papers/relay-2026-12-29/Inside-R334/Score.lean) · 283 lines · [Study](../papers/relay-2026-12-29/Inside-R334/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R334/Score-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Score334.identity`](../papers/relay-2026-12-29/Inside-R334/Score.lean#L32) | — | — |
| [`Score334.fromRows`](../papers/relay-2026-12-29/Inside-R334/Score.lean#L45) | — | — |
| [`Score334.wordBound`](../papers/relay-2026-12-29/Inside-R334/Score.lean#L60) | — | — |
| [`Score334.classicalMixture`](../papers/relay-2026-12-29/Inside-R334/Score.lean#L83) | Different input states may mix the same deterministic words differently. | — |
| [`Score334.missing`](../papers/relay-2026-12-29/Inside-R334/Score.lean#L108) | — | — |
| [`Score334.commuting`](../papers/relay-2026-12-29/Inside-R334/Score.lean#L114) | — | — |
| [`Score334.circleTwo`](../papers/relay-2026-12-29/Inside-R334/Score.lean#L126) | — | — |
| [`Score334.circleThree`](../papers/relay-2026-12-29/Inside-R334/Score.lean#L131) | — | — |
| [`Score334.qubit`](../papers/relay-2026-12-29/Inside-R334/Score.lean#L136) | — | — |
| [`Score334.qutrit`](../papers/relay-2026-12-29/Inside-R334/Score.lean#L143) | — | — |
| [`Score334.sharpTwo`](../papers/relay-2026-12-29/Inside-R334/Score.lean#L151) | — | — |
| [`Score334.sharpThree`](../papers/relay-2026-12-29/Inside-R334/Score.lean#L161) | — | — |
| [`Score334.equalityThree`](../papers/relay-2026-12-29/Inside-R334/Score.lean#L173) | The scalar maximiser in the one-plus-two block is unique. | — |
| [`Score334.order`](../papers/relay-2026-12-29/Inside-R334/Score.lean#L188) | — | — |
| [`Score334.lowScore`](../papers/relay-2026-12-29/Inside-R334/Score.lean#L203) | — | — |
| [`Score334.projective`](../papers/relay-2026-12-29/Inside-R334/Score.lean#L214) | — | — |
| [`Score334.four`](../papers/relay-2026-12-29/Inside-R334/Score.lean#L217) | — | — |
| [`Score334.uniform`](../papers/relay-2026-12-29/Inside-R334/Score.lean#L228) | — | — |
| [`Score334.profileError`](../papers/relay-2026-12-29/Inside-R334/Score.lean#L240) | — | — |
| [`Score334.robustFour`](../papers/relay-2026-12-29/Inside-R334/Score.lean#L252) | — | — |

## Inside-R334.Threshold

[Open `papers/relay-2026-12-29/Inside-R334/Threshold.lean`](../papers/relay-2026-12-29/Inside-R334/Threshold.lean) · 155 lines · [Study](../papers/relay-2026-12-29/Inside-R334/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R334/Threshold-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Threshold334.masses`](../papers/relay-2026-12-29/Inside-R334/Threshold.lean#L26) | — | — |
| [`Threshold334.characterisation`](../papers/relay-2026-12-29/Inside-R334/Threshold.lean#L34) | — | — |
| [`Threshold334.branchWeights`](../papers/relay-2026-12-29/Inside-R334/Threshold.lean#L42) | — | — |
| [`Threshold334.shared`](../papers/relay-2026-12-29/Inside-R334/Threshold.lean#L49) | One d works for every row. A receiver uses the same four possible answer strings regardless of the input. | — |
| [`Threshold334.diagonal`](../papers/relay-2026-12-29/Inside-R334/Threshold.lean#L54) | — | — |
| [`Threshold334.cross`](../papers/relay-2026-12-29/Inside-R334/Threshold.lean#L60) | — | — |
| [`Threshold334.simulate`](../papers/relay-2026-12-29/Inside-R334/Threshold.lean#L74) | — | — |
| [`Threshold334.average`](../papers/relay-2026-12-29/Inside-R334/Threshold.lean#L88) | — | — |
| [`Threshold334.ceiling`](../papers/relay-2026-12-29/Inside-R334/Threshold.lean#L95) | The classical bound applies whenever the same branch split works, even outside the original parameter ranges. | — |
| [`Threshold334.below`](../papers/relay-2026-12-29/Inside-R334/Threshold.lean#L103) | — | — |
| [`Threshold334.threshold`](../papers/relay-2026-12-29/Inside-R334/Threshold.lean#L111) | — | — |
| [`Threshold334.finite`](../papers/relay-2026-12-29/Inside-R334/Threshold.lean#L115) | — | — |
| [`Threshold334.robust`](../papers/relay-2026-12-29/Inside-R334/Threshold.lean#L122) | For any positive headroom the test can be placed beyond an arbitrary finite cutoff. Errors up to ε in the mean do not remove the separation. | — |
| [`Threshold334.obstruction`](../papers/relay-2026-12-29/Inside-R334/Threshold.lean#L132) | — | — |

## Inside-R335.Anchor

[Open `papers/relay-2026-12-29/Inside-R335/Anchor.lean`](../papers/relay-2026-12-29/Inside-R335/Anchor.lean) · 128 lines · [Study](../papers/relay-2026-12-29/Inside-R335/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R335/Anchor-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Anchor335.centred`](../papers/relay-2026-12-29/Inside-R335/Anchor.lean#L21) | — | — |
| [`Anchor335.young`](../papers/relay-2026-12-29/Inside-R335/Anchor.lean#L29) | — | — |
| [`Anchor335.anchor`](../papers/relay-2026-12-29/Inside-R335/Anchor.lean#L35) | — | — |
| [`Anchor335.difference`](../papers/relay-2026-12-29/Inside-R335/Anchor.lean#L50) | — | — |
| [`Anchor335.step`](../papers/relay-2026-12-29/Inside-R335/Anchor.lean#L56) | — | — |
| [`Anchor335.cycle`](../papers/relay-2026-12-29/Inside-R335/Anchor.lean#L61) | — | — |
| [`Anchor335.order`](../papers/relay-2026-12-29/Inside-R335/Anchor.lean#L93) | Pointwise order constraint at the common large setting, including ties. | — |
| [`Anchor335.ceiling`](../papers/relay-2026-12-29/Inside-R335/Anchor.lean#L103) | S and L count ties of the distinguished input with exactly one of the other two. τ is the average cross-setting pair tie probability. | — |

## Inside-R335.BellPair

[Open `papers/relay-2026-12-29/Inside-R335/BellPair.lean`](../papers/relay-2026-12-29/Inside-R335/BellPair.lean) · 89 lines · [Study](../papers/relay-2026-12-29/Inside-R335/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R335/BellPair-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Pair335.reduction`](../papers/relay-2026-12-29/Inside-R335/BellPair.lean#L22) | — | — |
| [`Pair335.corrEq`](../papers/relay-2026-12-29/Inside-R335/BellPair.lean#L34) | — | — |
| [`Pair335.rates`](../papers/relay-2026-12-29/Inside-R335/BellPair.lean#L43) | — | — |
| [`Pair335.cubic`](../papers/relay-2026-12-29/Inside-R335/BellPair.lean#L59) | — | — |
| [`Pair335.score`](../papers/relay-2026-12-29/Inside-R335/BellPair.lean#L63) | — | — |
| [`Pair335.quarter`](../papers/relay-2026-12-29/Inside-R335/BellPair.lean#L70) | — | — |
| [`Pair335.advantage`](../papers/relay-2026-12-29/Inside-R335/BellPair.lean#L74) | — | — |

## Inside-R335.Blocks

[Open `papers/relay-2026-12-29/Inside-R335/Blocks.lean`](../papers/relay-2026-12-29/Inside-R335/Blocks.lean) · 88 lines · [Study](../papers/relay-2026-12-29/Inside-R335/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R335/Blocks-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Blocks335.splitEnergy`](../papers/relay-2026-12-29/Inside-R335/Blocks.lean#L23) | — | — |
| [`Blocks335.increase`](../papers/relay-2026-12-29/Inside-R335/Blocks.lean#L29) | — | — |
| [`Blocks335.climb`](../papers/relay-2026-12-29/Inside-R335/Blocks.lean#L37) | If every gap exceeds 4δ, following a higher energy child at each step reaches a node whose squared norm has increased by more than nδ. | — |
| [`Blocks335.budget`](../papers/relay-2026-12-29/Inside-R335/Blocks.lean#L57) | The available energy is the leaf budget less the squared root norm. | — |
| [`Blocks335.siblings`](../papers/relay-2026-12-29/Inside-R335/Blocks.lean#L73) | — | — |

## Inside-R335.Bounds

[Open `papers/relay-2026-12-29/Inside-R335/Bounds.lean`](../papers/relay-2026-12-29/Inside-R335/Bounds.lean) · 83 lines · [Study](../papers/relay-2026-12-29/Inside-R335/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R335/Bounds-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Bounds335.corrected`](../papers/relay-2026-12-29/Inside-R335/Bounds.lean#L22) | Only the upper bound on L and lower bound on S enter the estimate. | — |
| [`Bounds335.ceiling`](../papers/relay-2026-12-29/Inside-R335/Bounds.lean#L30) | — | — |
| [`Bounds335.asymmetric`](../papers/relay-2026-12-29/Inside-R335/Bounds.lean#L37) | The weights 5 and 3 cancel the entire tie allowance. | — |
| [`Bounds335.tangent`](../papers/relay-2026-12-29/Inside-R335/Bounds.lean#L47) | A global quadratic upper bound from the difference of two squares. | — |
| [`Bounds335.smallWeight`](../papers/relay-2026-12-29/Inside-R335/Bounds.lean#L55) | Finite witnesses on the line of weights (1,b) suffice. | — |
| [`Bounds335.nearPerfect`](../papers/relay-2026-12-29/Inside-R335/Bounds.lean#L63) | Above 3/4, a positive mass of lone-large middle hits is necessary. One choice of b certifies a whole neighbourhood of the zero-error edge. | — |
| [`Bounds335.zeroReverse`](../papers/relay-2026-12-29/Inside-R335/Bounds.lean#L68) | — | — |

## Inside-R335.Cycle

[Open `papers/relay-2026-12-29/Inside-R335/Cycle.lean`](../papers/relay-2026-12-29/Inside-R335/Cycle.lean) · 70 lines · [Study](../papers/relay-2026-12-29/Inside-R335/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R335/Cycle-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Cycle335.differences`](../papers/relay-2026-12-29/Inside-R335/Cycle.lean#L18) | The part lost by the weighted differences is the squared length of the common sum times the product of the two weights. | — |
| [`Cycle335.oneSquare`](../papers/relay-2026-12-29/Inside-R335/Cycle.lean#L26) | — | — |
| [`Cycle335.weighted`](../papers/relay-2026-12-29/Inside-R335/Cycle.lean#L32) | — | — |
| [`Cycle335.six`](../papers/relay-2026-12-29/Inside-R335/Cycle.lean#L56) | — | — |

## Inside-R335.Feedback

[Open `papers/relay-2026-12-29/Inside-R335/Feedback.lean`](../papers/relay-2026-12-29/Inside-R335/Feedback.lean) · 82 lines · [Study](../papers/relay-2026-12-29/Inside-R335/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R335/Feedback-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Feedback335.denominator`](../papers/relay-2026-12-29/Inside-R335/Feedback.lean#L19) | — | — |
| [`Feedback335.unitCircle`](../papers/relay-2026-12-29/Inside-R335/Feedback.lean#L26) | — | — |
| [`Feedback335.difference`](../papers/relay-2026-12-29/Inside-R335/Feedback.lean#L36) | — | — |
| [`Feedback335.chord`](../papers/relay-2026-12-29/Inside-R335/Feedback.lean#L44) | — | — |
| [`Feedback335.ratio`](../papers/relay-2026-12-29/Inside-R335/Feedback.lean#L54) | — | — |
| [`Feedback335.logRatio`](../papers/relay-2026-12-29/Inside-R335/Feedback.lean#L60) | — | — |
| [`Feedback335.feedbackLog`](../papers/relay-2026-12-29/Inside-R335/Feedback.lean#L68) | — | — |

## Inside-R335.Phase

[Open `papers/relay-2026-12-29/Inside-R335/Phase.lean`](../papers/relay-2026-12-29/Inside-R335/Phase.lean) · 50 lines · [Study](../papers/relay-2026-12-29/Inside-R335/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R335/Phase-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Phase335.gram`](../papers/relay-2026-12-29/Inside-R335/Phase.lean#L10) | — | — |
| [`Phase335.alternatives`](../papers/relay-2026-12-29/Inside-R335/Phase.lean#L16) | — | — |
| [`Phase335.broadcast`](../papers/relay-2026-12-29/Inside-R335/Phase.lean#L30) | — | — |
| [`Phase335.same`](../papers/relay-2026-12-29/Inside-R335/Phase.lean#L38) | — | — |

## Inside-R335.Seven

[Open `papers/relay-2026-12-29/Inside-R335/Seven.lean`](../papers/relay-2026-12-29/Inside-R335/Seven.lean) · 35 lines · [Study](../papers/relay-2026-12-29/Inside-R335/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R335/Seven-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Seven335.witness`](../papers/relay-2026-12-29/Inside-R335/Seven.lean#L9) | Only cross-site inner products and individual squared norms occur. | — |
| [`Seven335.obstruction`](../papers/relay-2026-12-29/Inside-R335/Seven.lean#L25) | The seven-label moments are inconsistent even with six real Gram vectors. | — |

## Inside-R335.Shell

[Open `papers/relay-2026-12-29/Inside-R335/Shell.lean`](../papers/relay-2026-12-29/Inside-R335/Shell.lean) · 104 lines · [Study](../papers/relay-2026-12-29/Inside-R335/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R335/Shell-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Shell335.cut`](../papers/relay-2026-12-29/Inside-R335/Shell.lean#L22) | Weighted Cauchy on a single cut. Each orientation may be chosen independently and does not alter the quadratic cost. | — |
| [`Shell335.single`](../papers/relay-2026-12-29/Inside-R335/Shell.lean#L33) | The cut size enters through an upper bound on total conductance. | — |
| [`Shell335.disjointCost`](../papers/relay-2026-12-29/Inside-R335/Shell.lean#L52) | Disjoint cutsets charge each edge at most once. | — |
| [`Shell335.lower`](../papers/relay-2026-12-29/Inside-R335/Shell.lean#L62) | The flux may have a different sign on each cut. | — |
| [`Shell335.required`](../papers/relay-2026-12-29/Inside-R335/Shell.lean#L77) | Conversion from a total energy budget to the required scale U. | — |
| [`Shell335.outward`](../papers/relay-2026-12-29/Inside-R335/Shell.lean#L84) | Specialisation when the differences already include the outward signs. | — |

## Inside-R335.Transient

[Open `papers/relay-2026-12-29/Inside-R335/Transient.lean`](../papers/relay-2026-12-29/Inside-R335/Transient.lean) · 147 lines · [Study](../papers/relay-2026-12-29/Inside-R335/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R335/Transient-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Transient335.room`](../papers/relay-2026-12-29/Inside-R335/Transient.lean#L21) | — | — |
| [`Transient335.denominator`](../papers/relay-2026-12-29/Inside-R335/Transient.lean#L24) | — | — |
| [`Transient335.recurrence`](../papers/relay-2026-12-29/Inside-R335/Transient.lean#L29) | — | — |
| [`Transient335.strictFactor`](../papers/relay-2026-12-29/Inside-R335/Transient.lean#L38) | — | — |
| [`Transient335.atFixed`](../papers/relay-2026-12-29/Inside-R335/Transient.lean#L52) | — | — |
| [`Transient335.closer`](../papers/relay-2026-12-29/Inside-R335/Transient.lean#L60) | The error decreases strictly away from the fixed point. | — |
| [`Transient335.preserves`](../papers/relay-2026-12-29/Inside-R335/Transient.lean#L67) | — | — |
| [`Transient335.squareIdentity`](../papers/relay-2026-12-29/Inside-R335/Transient.lean#L76) | — | — |
| [`Transient335.derivativeGap`](../papers/relay-2026-12-29/Inside-R335/Transient.lean#L80) | — | — |
| [`Transient335.derivative`](../papers/relay-2026-12-29/Inside-R335/Transient.lean#L93) | — | — |
| [`Transient335.ratePos`](../papers/relay-2026-12-29/Inside-R335/Transient.lean#L113) | — | — |
| [`Transient335.increasing`](../papers/relay-2026-12-29/Inside-R335/Transient.lean#L123) | — | — |

## Inside-R336.Inverse

[Open `papers/relay-2026-12-29/Inside-R336/Inverse.lean`](../papers/relay-2026-12-29/Inside-R336/Inverse.lean) · 104 lines · [Study](../papers/relay-2026-12-29/Inside-R336/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R336/Inverse-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inverse336.row`](../papers/relay-2026-12-29/Inside-R336/Inverse.lean#L20) | Each nonzero edge row killing a reference column has a unique complex weight. Rephasing this weight is a separate step. | — |
| [`Inverse336.action`](../papers/relay-2026-12-29/Inside-R336/Inverse.lean#L43) | — | — |
| [`Inverse336.common`](../papers/relay-2026-12-29/Inside-R336/Inverse.lean#L53) | — | — |
| [`Inverse336.kernel_iff`](../papers/relay-2026-12-29/Inside-R336/Inverse.lean#L66) | — | — |
| [`Inverse336.inverse`](../papers/relay-2026-12-29/Inside-R336/Inverse.lean#L81) | — | — |

## Inside-R336.Power

[Open `papers/relay-2026-12-29/Inside-R336/Power.lean`](../papers/relay-2026-12-29/Inside-R336/Power.lean) · 124 lines · [Study](../papers/relay-2026-12-29/Inside-R336/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R336/Power-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Power336.nonneg`](../papers/relay-2026-12-29/Inside-R336/Power.lean#L24) | — | — |
| [`Power336.zero`](../papers/relay-2026-12-29/Inside-R336/Power.lean#L27) | — | — |
| [`Power336.regroup`](../papers/relay-2026-12-29/Inside-R336/Power.lean#L41) | Group the same edge sum by its designated endpoint. | — |
| [`Power336.orthogonal`](../papers/relay-2026-12-29/Inside-R336/Power.lean#L49) | — | — |
| [`Power336.decomposition`](../papers/relay-2026-12-29/Inside-R336/Power.lean#L57) | The exact weighted least-squares identity holds even without positivity. The comparison below uses nonnegative conductances. | — |
| [`Power336.lower`](../papers/relay-2026-12-29/Inside-R336/Power.lean#L69) | — | — |
| [`Power336.equality`](../papers/relay-2026-12-29/Inside-R336/Power.lean#L74) | — | — |
| [`Power336.flatOnSupport`](../papers/relay-2026-12-29/Inside-R336/Power.lean#L85) | If the potential never gives a strictly opposite direction, it must be flat along every edge carrying nonzero data. | — |
| [`Power336.noStrictSigns`](../papers/relay-2026-12-29/Inside-R336/Power.lean#L96) | — | — |

## Inside-R336.Pulse

[Open `papers/relay-2026-12-29/Inside-R336/Pulse.lean`](../papers/relay-2026-12-29/Inside-R336/Pulse.lean) · 101 lines · [Study](../papers/relay-2026-12-29/Inside-R336/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R336/Pulse-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Pulse336.reduce`](../papers/relay-2026-12-29/Inside-R336/Pulse.lean#L20) | An idempotent with symmetric projected covariance needs only one projection in the covariance formula. | — |
| [`Pulse336.dual`](../papers/relay-2026-12-29/Inside-R336/Pulse.lean#L29) | Weighting both readings carries their covariance K to C K C when the change of units is symmetric. | — |
| [`Pulse336.weighted`](../papers/relay-2026-12-29/Inside-R336/Pulse.lean#L41) | — | — |
| [`Pulse336.raw`](../papers/relay-2026-12-29/Inside-R336/Pulse.lean#L46) | — | — |
| [`Pulse336.fixes`](../papers/relay-2026-12-29/Inside-R336/Pulse.lean#L52) | — | — |
| [`Pulse336.idempotent`](../papers/relay-2026-12-29/Inside-R336/Pulse.lean#L57) | — | — |
| [`Pulse336.covariance`](../papers/relay-2026-12-29/Inside-R336/Pulse.lean#L68) | The covariance simplification needs only C Cinv = 1. | — |
| [`Pulse336.weightedCovariance`](../papers/relay-2026-12-29/Inside-R336/Pulse.lean#L75) | — | — |
| [`Pulse336.pulse`](../papers/relay-2026-12-29/Inside-R336/Pulse.lean#L82) | All four claims for the two harmonic columns. | — |

## Inside-R336.Speed

[Open `papers/relay-2026-12-29/Inside-R336/Speed.lean`](../papers/relay-2026-12-29/Inside-R336/Speed.lean) · 108 lines · [Study](../papers/relay-2026-12-29/Inside-R336/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R336/Speed-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Speed336.edge`](../papers/relay-2026-12-29/Inside-R336/Speed.lean#L24) | Local masses cancel even when they vary with the edge. | — |
| [`Speed336.paired`](../papers/relay-2026-12-29/Inside-R336/Speed.lean#L33) | Exchange the two records and the product loses its scale. | — |
| [`Speed336.area_eq`](../papers/relay-2026-12-29/Inside-R336/Speed.lean#L45) | — | — |
| [`Speed336.heron_scale`](../papers/relay-2026-12-29/Inside-R336/Speed.lean#L51) | — | — |
| [`Speed336.area_scale`](../papers/relay-2026-12-29/Inside-R336/Speed.lean#L56) | — | — |
| [`Speed336.total_scale`](../papers/relay-2026-12-29/Inside-R336/Speed.lean#L67) | — | — |
| [`Speed336.speed_sq`](../papers/relay-2026-12-29/Inside-R336/Speed.lean#L75) | — | — |
| [`Speed336.speed`](../papers/relay-2026-12-29/Inside-R336/Speed.lean#L83) | The finite sum from actual readings. The reference area condition is where the geometric input enters the calculation. | — |

## Inside-R336.Transport

[Open `papers/relay-2026-12-29/Inside-R336/Transport.lean`](../papers/relay-2026-12-29/Inside-R336/Transport.lean) · 139 lines · [Study](../papers/relay-2026-12-29/Inside-R336/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R336/Transport-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Transport336.row`](../papers/relay-2026-12-29/Inside-R336/Transport.lean#L18) | A row with nonzero head coefficient gives a transfer ratio. | — |
| [`Transport336.ratio_nonzero`](../papers/relay-2026-12-29/Inside-R336/Transport.lean#L23) | — | — |
| [`Transport336.along`](../papers/relay-2026-12-29/Inside-R336/Transport.lean#L40) | This argument works for complex transports and for real amplitudes. | — |
| [`Transport336.holonomy`](../papers/relay-2026-12-29/Inside-R336/Transport.lean#L57) | — | — |
| [`Transport336.amplitudes`](../papers/relay-2026-12-29/Inside-R336/Transport.lean#L74) | Independent unit twists cannot change the normalized amplitude transport on any chosen path. | — |
| [`Transport336.modulus`](../papers/relay-2026-12-29/Inside-R336/Transport.lean#L89) | — | — |
| [`Transport336.obstruction`](../papers/relay-2026-12-29/Inside-R336/Transport.lean#L108) | — | — |
| [`Transport336.free_twists`](../papers/relay-2026-12-29/Inside-R336/Transport.lean#L119) | Sufficiency here requires freedom to choose the phases edge by edge. | — |

## Inside-R336.Walk

[Open `papers/relay-2026-12-29/Inside-R336/Walk.lean`](../papers/relay-2026-12-29/Inside-R336/Walk.lean) · 131 lines · [Study](../papers/relay-2026-12-29/Inside-R336/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R336/Walk-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Walk336.hermitian`](../papers/relay-2026-12-29/Inside-R336/Walk.lean#L25) | — | — |
| [`Walk336.fixes`](../papers/relay-2026-12-29/Inside-R336/Walk.lean#L31) | — | — |
| [`Walk336.involution`](../papers/relay-2026-12-29/Inside-R336/Walk.lean#L35) | — | — |
| [`Walk336.unitary`](../papers/relay-2026-12-29/Inside-R336/Walk.lean#L44) | — | — |
| [`Walk336.first`](../papers/relay-2026-12-29/Inside-R336/Walk.lean#L52) | — | — |
| [`Walk336.second`](../papers/relay-2026-12-29/Inside-R336/Walk.lean#L56) | — | — |
| [`Walk336.two_steps`](../papers/relay-2026-12-29/Inside-R336/Walk.lean#L65) | — | — |
| [`Walk336.return_kernel`](../papers/relay-2026-12-29/Inside-R336/Walk.lean#L69) | — | — |
| [`Walk336.return_iff`](../papers/relay-2026-12-29/Inside-R336/Walk.lean#L77) | Among encoded states, an exact two-step sign reversal also forces membership in the kernel. | — |
| [`Walk336.trace_bound`](../papers/relay-2026-12-29/Inside-R336/Walk.lean#L96) | If the exact nonnegative diagonal h has known trace d and every observation y bounds h from above, the surplus trace bounds every error. | — |
| [`Walk336.noisy_trace`](../papers/relay-2026-12-29/Inside-R336/Walk.lean#L110) | A noisy reading r with known one-sided uncertainty ε gives the clipped upper observations used in the trace bound. | — |

## Inside-R337.Mean

[Open `papers/relay-2026-12-29/Inside-R337/Mean.lean`](../papers/relay-2026-12-29/Inside-R337/Mean.lean) · 153 lines · [Study](../papers/relay-2026-12-29/Inside-R337/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R337/Mean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Mean337.parseval`](../papers/relay-2026-12-29/Inside-R337/Mean.lean#L29) | Finite orthogonality makes all cross terms vanish. This identity also applies to signed differences of two weight lists. | — |
| [`Mean337.excess`](../papers/relay-2026-12-29/Inside-R337/Mean.lean#L57) | The exact excess above the lower bound. | — |
| [`Mean337.lower`](../papers/relay-2026-12-29/Inside-R337/Mean.lean#L67) | — | — |
| [`Mean337.uniform_iff`](../papers/relay-2026-12-29/Inside-R337/Mean.lean#L72) | — | — |
| [`Mean337.mean_return`](../papers/relay-2026-12-29/Inside-R337/Mean.lean#L78) | — | — |
| [`Mean337.frequency_error`](../papers/relay-2026-12-29/Inside-R337/Mean.lean#L89) | — | — |
| [`Mean337.leakage_l2`](../papers/relay-2026-12-29/Inside-R337/Mean.lean#L100) | x is the ideal amplitude and y is the perturbed one. The term r² is probability in an orthogonal component. A mean square error budget suffices even without any pointwise approximation guarantee. | — |
| [`Mean337.leakage`](../papers/relay-2026-12-29/Inside-R337/Mean.lean#L128) | — | — |

## Inside-R337.Record

[Open `papers/relay-2026-12-29/Inside-R337/Record.lean`](../papers/relay-2026-12-29/Inside-R337/Record.lean) · 193 lines · [Study](../papers/relay-2026-12-29/Inside-R337/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R337/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record337.blocks`](../papers/relay-2026-12-29/Inside-R337/Record.lean#L36) | — | — |
| [`Record337.twice`](../papers/relay-2026-12-29/Inside-R337/Record.lean#L39) | — | — |
| [`Record337.symmetric`](../papers/relay-2026-12-29/Inside-R337/Record.lean#L50) | — | — |
| [`Record337.unitary`](../papers/relay-2026-12-29/Inside-R337/Record.lean#L56) | — | — |
| [`Record337.norm_sq`](../papers/relay-2026-12-29/Inside-R337/Record.lean#L61) | — | — |
| [`Record337.commute`](../papers/relay-2026-12-29/Inside-R337/Record.lean#L67) | — | — |
| [`Record337.energy`](../papers/relay-2026-12-29/Inside-R337/Record.lean#L71) | — | — |
| [`Record337.fresh`](../papers/relay-2026-12-29/Inside-R337/Record.lean#L77) | — | — |
| [`Record337.sector_zero`](../papers/relay-2026-12-29/Inside-R337/Record.lean#L80) | — | — |
| [`Record337.sector_one`](../papers/relay-2026-12-29/Inside-R337/Record.lean#L83) | — | — |
| [`Record337.dephase`](../papers/relay-2026-12-29/Inside-R337/Record.lean#L87) | Ignoring the bit replaces B by (I-P) B (I-P) + P B P. | — |
| [`Record337.undisturbed`](../papers/relay-2026-12-29/Inside-R337/Record.lean#L94) | Commuting observations retain all their matrix elements on a fresh bit. | — |
| [`Record337.tick`](../papers/relay-2026-12-29/Inside-R337/Record.lean#L117) | — | — |
| [`Record337.cyclic`](../papers/relay-2026-12-29/Inside-R337/Record.lean#L122) | — | — |
| [`Record337.clock_commute`](../papers/relay-2026-12-29/Inside-R337/Record.lean#L126) | — | — |
| [`Record337.clock_unitary`](../papers/relay-2026-12-29/Inside-R337/Record.lean#L137) | — | — |
| [`Record337.clock_energy`](../papers/relay-2026-12-29/Inside-R337/Record.lean#L144) | — | — |
| [`Record337.autonomous_record`](../papers/relay-2026-12-29/Inside-R337/Record.lean#L155) | Each scheduled projection commutes with the energy operator. One reversible law acts on system, bit and clock. It reuses the same bit, so a later write need not encounter a freshly prepared memory. | — |

## Inside-R337.Shadow

[Open `papers/relay-2026-12-29/Inside-R337/Shadow.lean`](../papers/relay-2026-12-29/Inside-R337/Shadow.lean) · 140 lines · [Study](../papers/relay-2026-12-29/Inside-R337/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R337/Shadow-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Shadow337.at_zero`](../papers/relay-2026-12-29/Inside-R337/Shadow.lean#L22) | — | — |
| [`Shadow337.at_two`](../papers/relay-2026-12-29/Inside-R337/Shadow.lean#L23) | — | — |
| [`Shadow337.roots`](../papers/relay-2026-12-29/Inside-R337/Shadow.lean#L28) | — | — |
| [`Shadow337.at_sample`](../papers/relay-2026-12-29/Inside-R337/Shadow.lean#L36) | — | — |
| [`Shadow337.range`](../papers/relay-2026-12-29/Inside-R337/Shadow.lean#L39) | — | — |
| [`Shadow337.shift_action`](../papers/relay-2026-12-29/Inside-R337/Shadow.lean#L65) | — | — |
| [`Shadow337.filter_action`](../papers/relay-2026-12-29/Inside-R337/Shadow.lean#L70) | — | — |
| [`Shadow337.identical`](../papers/relay-2026-12-29/Inside-R337/Shadow.lean#L88) | Even the changed zero-frequency multiplier gives identical edge outputs because the zero eigenspace of DᵀD is killed by D. | — |
| [`Shadow337.positive`](../papers/relay-2026-12-29/Inside-R337/Shadow.lean#L107) | — | — |
| [`Shadow337.prescribed`](../papers/relay-2026-12-29/Inside-R337/Shadow.lean#L115) | — | — |
| [`Shadow337.agrees`](../papers/relay-2026-12-29/Inside-R337/Shadow.lean#L118) | — | — |

## Inside-R338.Clock

[Open `papers/relay-2026-12-29/Inside-R338/Clock.lean`](../papers/relay-2026-12-29/Inside-R338/Clock.lean) · 160 lines · [Study](../papers/relay-2026-12-29/Inside-R338/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R338/Clock-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Clock338.swap_square`](../papers/relay-2026-12-29/Inside-R338/Clock.lean#L33) | — | — |
| [`Clock338.exchanged`](../papers/relay-2026-12-29/Inside-R338/Clock.lean#L36) | — | — |
| [`Clock338.scalar_blocks`](../papers/relay-2026-12-29/Inside-R338/Clock.lean#L39) | — | — |
| [`Clock338.mean`](../papers/relay-2026-12-29/Inside-R338/Clock.lean#L44) | — | — |
| [`Clock338.scalar_mean`](../papers/relay-2026-12-29/Inside-R338/Clock.lean#L51) | — | — |
| [`Clock338.center`](../papers/relay-2026-12-29/Inside-R338/Clock.lean#L61) | — | — |
| [`Clock338.block_square`](../papers/relay-2026-12-29/Inside-R338/Clock.lean#L73) | — | — |
| [`Clock338.traceless_square`](../papers/relay-2026-12-29/Inside-R338/Clock.lean#L81) | — | — |
| [`Clock338.dispersion`](../papers/relay-2026-12-29/Inside-R338/Clock.lean#L88) | — | — |
| [`Clock338.equal_trace`](../papers/relay-2026-12-29/Inside-R338/Clock.lean#L98) | — | — |
| [`Clock338.cayley`](../papers/relay-2026-12-29/Inside-R338/Clock.lean#L106) | — | — |
| [`Clock338.square_criterion`](../papers/relay-2026-12-29/Inside-R338/Clock.lean#L112) | — | — |
| [`Clock338.exact_condition`](../papers/relay-2026-12-29/Inside-R338/Clock.lean#L132) | A scalar swap average leaves one obstruction. A nonscalar centered sector must have zero trace for the full square to be scalar. | — |

## Inside-R338.Dual

[Open `papers/relay-2026-12-29/Inside-R338/Dual.lean`](../papers/relay-2026-12-29/Inside-R338/Dual.lean) · 188 lines · [Study](../papers/relay-2026-12-29/Inside-R338/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R338/Dual-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Dual338.root_sum`](../papers/relay-2026-12-29/Inside-R338/Dual.lean#L31) | — | — |
| [`Dual338.correct_le`](../papers/relay-2026-12-29/Inside-R338/Dual.lean#L47) | — | — |
| [`Dual338.other_total`](../papers/relay-2026-12-29/Inside-R338/Dual.lean#L56) | — | — |
| [`Dual338.other_bound`](../papers/relay-2026-12-29/Inside-R338/Dual.lean#L64) | — | — |
| [`Dual338.unscaled`](../papers/relay-2026-12-29/Inside-R338/Dual.lean#L75) | — | — |
| [`Dual338.tradeoff`](../papers/relay-2026-12-29/Inside-R338/Dual.lean#L93) | — | — |
| [`Dual338.one_special`](../papers/relay-2026-12-29/Inside-R338/Dual.lean#L112) | — | — |
| [`Dual338.symmetric_norm`](../papers/relay-2026-12-29/Inside-R338/Dual.lean#L123) | — | — |
| [`Dual338.symmetric_success`](../papers/relay-2026-12-29/Inside-R338/Dual.lean#L129) | — | — |
| [`Dual338.symmetric_fidelity`](../papers/relay-2026-12-29/Inside-R338/Dual.lean#L134) | — | — |
| [`Dual338.sharp`](../papers/relay-2026-12-29/Inside-R338/Dual.lean#L147) | Every success probability is realized at equality when k is at least two. Use one real amplitude on the diagonal and another on every other entry. | — |

## Inside-R338.Memory

[Open `papers/relay-2026-12-29/Inside-R338/Memory.lean`](../papers/relay-2026-12-29/Inside-R338/Memory.lean) · 164 lines · [Study](../papers/relay-2026-12-29/Inside-R338/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R338/Memory-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Memory338.ext_pair`](../papers/relay-2026-12-29/Inside-R338/Memory.lean#L25) | Agreement on the two encoding maps suffices for operator equality. | — |
| [`Memory338.expansion`](../papers/relay-2026-12-29/Inside-R338/Memory.lean#L33) | — | — |
| [`Memory338.center_action`](../papers/relay-2026-12-29/Inside-R338/Memory.lean#L44) | — | — |
| [`Memory338.square_column`](../papers/relay-2026-12-29/Inside-R338/Memory.lean#L56) | — | — |
| [`Memory338.square`](../papers/relay-2026-12-29/Inside-R338/Memory.lean#L65) | — | — |
| [`Memory338.polarization`](../papers/relay-2026-12-29/Inside-R338/Memory.lean#L76) | Two centered signals on the same pair have a scalar anticommutator. | — |
| [`Memory338.from_column`](../papers/relay-2026-12-29/Inside-R338/Memory.lean#L98) | — | — |
| [`Memory338.memory`](../papers/relay-2026-12-29/Inside-R338/Memory.lean#L111) | The same two-dimensional scalar matrix acts on all logical inputs. The quadratic identity is for the full carrier. | — |
| [`Memory338.adjoint_blocks`](../papers/relay-2026-12-29/Inside-R338/Memory.lean#L127) | — | — |
| [`Memory338.hermitian_radius`](../papers/relay-2026-12-29/Inside-R338/Memory.lean#L139) | A Hermitian signal has a real nonnegative squared splitting. | — |

## Inside-R338.Return

[Open `papers/relay-2026-12-29/Inside-R338/Return.lean`](../papers/relay-2026-12-29/Inside-R338/Return.lean) · 133 lines · [Study](../papers/relay-2026-12-29/Inside-R338/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R338/Return-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Return338.real_le`](../papers/relay-2026-12-29/Inside-R338/Return.lean#L29) | — | — |
| [`Return338.imag_zero`](../papers/relay-2026-12-29/Inside-R338/Return.lean#L35) | — | — |
| [`Return338.variance`](../papers/relay-2026-12-29/Inside-R338/Return.lean#L41) | — | — |
| [`Return338.real_bound`](../papers/relay-2026-12-29/Inside-R338/Return.lean#L57) | — | — |
| [`Return338.bound`](../papers/relay-2026-12-29/Inside-R338/Return.lean#L63) | — | — |
| [`Return338.real_equality`](../papers/relay-2026-12-29/Inside-R338/Return.lean#L66) | — | — |
| [`Return338.equality`](../papers/relay-2026-12-29/Inside-R338/Return.lean#L75) | — | — |
| [`Return338.balance`](../papers/relay-2026-12-29/Inside-R338/Return.lean#L86) | — | — |
| [`Return338.equality_counts`](../papers/relay-2026-12-29/Inside-R338/Return.lean#L115) | — | — |

## Inside-R339.Clicks

[Open `papers/relay-2026-12-29/Inside-R339/Clicks.lean`](../papers/relay-2026-12-29/Inside-R339/Clicks.lean) · 160 lines · [Study](../papers/relay-2026-12-29/Inside-R339/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R339/Clicks-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Clicks339.factor`](../papers/relay-2026-12-29/Inside-R339/Clicks.lean#L33) | — | — |
| [`Clicks339.sine_identity`](../papers/relay-2026-12-29/Inside-R339/Clicks.lean#L38) | — | — |
| [`Clicks339.centered_sum`](../papers/relay-2026-12-29/Inside-R339/Clicks.lean#L46) | — | — |
| [`Clicks339.pair_identity`](../papers/relay-2026-12-29/Inside-R339/Clicks.lean#L51) | — | — |
| [`Clicks339.product_sum`](../papers/relay-2026-12-29/Inside-R339/Clicks.lean#L62) | — | — |
| [`Clicks339.scatter_zero`](../papers/relay-2026-12-29/Inside-R339/Clicks.lean#L69) | — | — |
| [`Clicks339.product_zero`](../papers/relay-2026-12-29/Inside-R339/Clicks.lean#L74) | — | — |
| [`Clicks339.product_mean`](../papers/relay-2026-12-29/Inside-R339/Clicks.lean#L81) | — | — |
| [`Clicks339.stability`](../papers/relay-2026-12-29/Inside-R339/Clicks.lean#L86) | — | — |
| [`Clicks339.click_mean`](../papers/relay-2026-12-29/Inside-R339/Clicks.lean#L103) | — | — |
| [`Clicks339.variance_zero`](../papers/relay-2026-12-29/Inside-R339/Clicks.lean#L112) | — | — |
| [`Clicks339.no_alias`](../papers/relay-2026-12-29/Inside-R339/Clicks.lean#L125) | On the first monotonic arc of cosine the click test distinguishes all unequal squared centered energies. | — |

## Inside-R339.Rigidity

[Open `papers/relay-2026-12-29/Inside-R339/Rigidity.lean`](../papers/relay-2026-12-29/Inside-R339/Rigidity.lean) · 238 lines · [Study](../papers/relay-2026-12-29/Inside-R339/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R339/Rigidity-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Rigidity339.alternating`](../papers/relay-2026-12-29/Inside-R339/Rigidity.lean#L31) | Only the mixed coefficient survives the alternating sum. | — |
| [`Rigidity339.evaluate`](../papers/relay-2026-12-29/Inside-R339/Rigidity.lean#L53) | — | — |
| [`Rigidity339.balanced`](../papers/relay-2026-12-29/Inside-R339/Rigidity.lean#L61) | — | — |
| [`Rigidity339.swap`](../papers/relay-2026-12-29/Inside-R339/Rigidity.lean#L79) | — | — |
| [`Rigidity339.slice_four`](../papers/relay-2026-12-29/Inside-R339/Rigidity.lean#L91) | — | — |
| [`Rigidity339.fixed_anchor`](../papers/relay-2026-12-29/Inside-R339/Rigidity.lean#L105) | — | — |
| [`Rigidity339.additive`](../papers/relay-2026-12-29/Inside-R339/Rigidity.lean#L113) | — | — |
| [`Rigidity339.split_even`](../papers/relay-2026-12-29/Inside-R339/Rigidity.lean#L145) | — | — |
| [`Rigidity339.even_remainders`](../papers/relay-2026-12-29/Inside-R339/Rigidity.lean#L160) | — | — |
| [`Rigidity339.diagonal`](../papers/relay-2026-12-29/Inside-R339/Rigidity.lean#L179) | — | — |
| [`Rigidity339.rigidity`](../papers/relay-2026-12-29/Inside-R339/Rigidity.lean#L200) | — | — |
| [`Rigidity339.characterization`](../papers/relay-2026-12-29/Inside-R339/Rigidity.lean#L213) | — | — |

## Inside-R339.Static

[Open `papers/relay-2026-12-29/Inside-R339/Static.lean`](../papers/relay-2026-12-29/Inside-R339/Static.lean) · 207 lines · [Study](../papers/relay-2026-12-29/Inside-R339/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R339/Static-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Static339.pair_count`](../papers/relay-2026-12-29/Inside-R339/Static.lean#L36) | — | — |
| [`Static339.certificate_iff`](../papers/relay-2026-12-29/Inside-R339/Static.lean#L45) | — | — |
| [`Static339.two_levels`](../papers/relay-2026-12-29/Inside-R339/Static.lean#L61) | — | — |
| [`Static339.levels_sum`](../papers/relay-2026-12-29/Inside-R339/Static.lean#L81) | — | — |
| [`Static339.totals`](../papers/relay-2026-12-29/Inside-R339/Static.lean#L90) | — | — |
| [`Static339.unequal_formula`](../papers/relay-2026-12-29/Inside-R339/Static.lean#L94) | — | — |
| [`Static339.balance`](../papers/relay-2026-12-29/Inside-R339/Static.lean#L103) | — | — |
| [`Static339.distinct`](../papers/relay-2026-12-29/Inside-R339/Static.lean#L116) | — | — |
| [`Static339.midpoint`](../papers/relay-2026-12-29/Inside-R339/Static.lean#L126) | — | — |
| [`Static339.balanced_levels`](../papers/relay-2026-12-29/Inside-R339/Static.lean#L140) | Half the ordered pairs already exclude a constant list. | — |
| [`Static339.centered`](../papers/relay-2026-12-29/Inside-R339/Static.lean#L149) | — | — |
| [`Static339.characterization`](../papers/relay-2026-12-29/Inside-R339/Static.lean#L160) | Exact converse when the squared gap is positive. | — |

## Inside-R340.Contact

[Open `papers/relay-2026-12-29/Inside-R340/Contact.lean`](../papers/relay-2026-12-29/Inside-R340/Contact.lean) · 179 lines · [Study](../papers/relay-2026-12-29/Inside-R340/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R340/Contact-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Contact340.product`](../papers/relay-2026-12-29/Inside-R340/Contact.lean#L22) | — | — |
| [`Contact340.zero_inv`](../papers/relay-2026-12-29/Inside-R340/Contact.lean#L29) | — | — |
| [`Contact340.words`](../papers/relay-2026-12-29/Inside-R340/Contact.lean#L37) | — | — |
| [`Contact340.relative_left`](../papers/relay-2026-12-29/Inside-R340/Contact.lean#L57) | — | — |
| [`Contact340.relative_right`](../papers/relay-2026-12-29/Inside-R340/Contact.lean#L61) | — | — |
| [`Contact340.matched`](../papers/relay-2026-12-29/Inside-R340/Contact.lean#L65) | — | — |
| [`Contact340.costs`](../papers/relay-2026-12-29/Inside-R340/Contact.lean#L79) | For exact conservation, right invariance under joint words suffices. | — |
| [`Contact340.compare`](../papers/relay-2026-12-29/Inside-R340/Contact.lean#L88) | — | — |
| [`Contact340.reverse_triangle`](../papers/relay-2026-12-29/Inside-R340/Contact.lean#L99) | — | — |
| [`Contact340.perturb`](../papers/relay-2026-12-29/Inside-R340/Contact.lean#L107) | A defective right factor changes the first response cost by at most its own response cost. The two isometry conditions are local to u and v. | — |
| [`Contact340.relative_error`](../papers/relay-2026-12-29/Inside-R340/Contact.lean#L115) | — | — |
| [`Contact340.inverse_cost`](../papers/relay-2026-12-29/Inside-R340/Contact.lean#L128) | — | — |
| [`Contact340.same_command`](../papers/relay-2026-12-29/Inside-R340/Contact.lean#L136) | — | — |
| [`Contact340.word_error`](../papers/relay-2026-12-29/Inside-R340/Contact.lean#L148) | A finite word of imperfect commands has a total defect bounded by the sum of their individual defects. Inverses may occur in the list. | — |

## Inside-R340.Copies

[Open `papers/relay-2026-12-29/Inside-R340/Copies.lean`](../papers/relay-2026-12-29/Inside-R340/Copies.lean) · 130 lines · [Study](../papers/relay-2026-12-29/Inside-R340/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R340/Copies-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Copies340.prefix_zero`](../papers/relay-2026-12-29/Inside-R340/Copies.lean#L27) | A prefix X has used only the readers in u. If even n more terms cannot reach them all, the cross functional still vanishes. | — |
| [`Copies340.power_zero`](../papers/relay-2026-12-29/Inside-R340/Copies.lean#L54) | — | — |
| [`Copies340.recorded`](../papers/relay-2026-12-29/Inside-R340/Copies.lean#L80) | Each reader distinguishes x from y with certainty. Symmetry and the two eigenvalue equations suffice, even without global idempotence. | — |
| [`Copies340.transport`](../papers/relay-2026-12-29/Inside-R340/Copies.lean#L95) | — | — |
| [`Copies340.initial`](../papers/relay-2026-12-29/Inside-R340/Copies.lean#L110) | The two initial branches have vanishing cross moments below the support threshold if a common energy-preserving evolution sends them to perfectly distinguished branches. | — |

## Inside-R340.Exchange

[Open `papers/relay-2026-12-29/Inside-R340/Exchange.lean`](../papers/relay-2026-12-29/Inside-R340/Exchange.lean) · 205 lines · [Study](../papers/relay-2026-12-29/Inside-R340/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R340/Exchange-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Exchange340.D_add`](../papers/relay-2026-12-29/Inside-R340/Exchange.lean#L21) | — | — |
| [`Exchange340.sum_D`](../papers/relay-2026-12-29/Inside-R340/Exchange.lean#L25) | — | — |
| [`Exchange340.D_mul`](../papers/relay-2026-12-29/Inside-R340/Exchange.lean#L29) | — | — |
| [`Exchange340.commute_D`](../papers/relay-2026-12-29/Inside-R340/Exchange.lean#L34) | — | — |
| [`Exchange340.sum_cubes`](../papers/relay-2026-12-29/Inside-R340/Exchange.lean#L39) | — | — |
| [`Exchange340.D_smul`](../papers/relay-2026-12-29/Inside-R340/Exchange.lean#L48) | — | — |
| [`Exchange340.anti`](../papers/relay-2026-12-29/Inside-R340/Exchange.lean#L51) | — | — |
| [`Exchange340.twice`](../papers/relay-2026-12-29/Inside-R340/Exchange.lean#L57) | — | — |
| [`Exchange340.cubic`](../papers/relay-2026-12-29/Inside-R340/Exchange.lean#L63) | — | — |
| [`Exchange340.residual`](../papers/relay-2026-12-29/Inside-R340/Exchange.lean#L71) | Exact residual before imposing conservation. | — |
| [`Exchange340.cancel`](../papers/relay-2026-12-29/Inside-R340/Exchange.lean#L80) | — | — |
| [`Exchange340.conserved`](../papers/relay-2026-12-29/Inside-R340/Exchange.lean#L85) | — | — |
| [`Exchange340.active`](../papers/relay-2026-12-29/Inside-R340/Exchange.lean#L95) | — | — |
| [`Exchange340.difference_D`](../papers/relay-2026-12-29/Inside-R340/Exchange.lean#L101) | — | — |
| [`Exchange340.parallelogram`](../papers/relay-2026-12-29/Inside-R340/Exchange.lean#L106) | — | — |
| [`Exchange340.polarize`](../papers/relay-2026-12-29/Inside-R340/Exchange.lean#L111) | — | — |
| [`Exchange340.scalar_unique`](../papers/relay-2026-12-29/Inside-R340/Exchange.lean#L115) | — | — |
| [`Exchange340.scaled`](../papers/relay-2026-12-29/Inside-R340/Exchange.lean#L125) | — | — |
| [`Exchange340.family`](../papers/relay-2026-12-29/Inside-R340/Exchange.lean#L147) | One active direction fixes the squares even on inactive directions. Only additivity of the generator lists is required. No regularity or quadratic assumption on q and r is needed beyond the scalar squares. | — |
| [`Exchange340.jordan`](../papers/relay-2026-12-29/Inside-R340/Exchange.lean#L172) | All paired Jordan products agree inside the common algebra. | — |

## Inside-R340.Sharing

[Open `papers/relay-2026-12-29/Inside-R340/Sharing.lean`](../papers/relay-2026-12-29/Inside-R340/Sharing.lean) · 127 lines · [Study](../papers/relay-2026-12-29/Inside-R340/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R340/Sharing-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Sharing340.compose`](../papers/relay-2026-12-29/Inside-R340/Sharing.lean#L23) | — | — |
| [`Sharing340.shared`](../papers/relay-2026-12-29/Inside-R340/Sharing.lean#L30) | It suffices that the two readouts commute on the encoded vectors. | — |
| [`Sharing340.intertwines`](../papers/relay-2026-12-29/Inside-R340/Sharing.lean#L67) | A perfect effect on a sharp question automatically intertwines. | — |
| [`Sharing340.rotate_sharp`](../papers/relay-2026-12-29/Inside-R340/Sharing.lean#L79) | — | — |
| [`Sharing340.orbit_record`](../papers/relay-2026-12-29/Inside-R340/Sharing.lean#L90) | — | — |
| [`Sharing340.orbit_commutes`](../papers/relay-2026-12-29/Inside-R340/Sharing.lean#L106) | Use the left reader at word w and the right reader at word v. The seed questions may coincide. The index types can describe any two collections of words, including complete command groups. | — |

## Inside-R341.Reach

[Open `papers/relay-2026-12-29/Inside-R341/Reach.lean`](../papers/relay-2026-12-29/Inside-R341/Reach.lean) · 329 lines · [Study](../papers/relay-2026-12-29/Inside-R341/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R341/Reach-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Reach341.walk_bound`](../papers/relay-2026-12-29/Inside-R341/Reach.lean#L27) | A real score that changes by at most b along each allowed edge. One-sided bounds suffice in the directed case. | — |
| [`Reach341.block_walk`](../papers/relay-2026-12-29/Inside-R341/Reach.lean#L46) | Any nonzero moment has a path. Different paths can cancel. | — |
| [`Reach341.forbidden_block`](../papers/relay-2026-12-29/Inside-R341/Reach.lean#L74) | — | — |
| [`Reach341.complete_readings`](../papers/relay-2026-12-29/Inside-R341/Reach.lean#L91) | A resolution can be checked by traces and mutually exclusive sharp readings. | — |
| [`Reach341.same_iff`](../papers/relay-2026-12-29/Inside-R341/Reach.lean#L120) | — | — |
| [`Reach341.law_path`](../papers/relay-2026-12-29/Inside-R341/Reach.lean#L129) | The conclusion and all weight hypotheses refer only to original monoid words. No matrix dimension, faithfulness, distance or timestamp is supplied. | — |
| [`Reach341.law_forbidden`](../papers/relay-2026-12-29/Inside-R341/Reach.lean#L161) | — | — |
| [`Reach341.tail_iff`](../papers/relay-2026-12-29/Inside-R341/Reach.lean#L184) | — | — |
| [`Reach341.entry_walk`](../papers/relay-2026-12-29/Inside-R341/Reach.lean#L212) | — | — |
| [`Reach341.forbidden_entry`](../papers/relay-2026-12-29/Inside-R341/Reach.lean#L231) | — | — |
| [`Reach341.from_sq_tail`](../papers/relay-2026-12-29/Inside-R341/Reach.lean#L239) | Direct link from a sum of squared matrix entries to the moment test. | — |
| [`Reach341.transport`](../papers/relay-2026-12-29/Inside-R341/Reach.lean#L257) | The initial and final moments agree under the same isometry. The hypothesis is satisfied by evolution under a static generator. | — |
| [`Reach341.launch_walk`](../papers/relay-2026-12-29/Inside-R341/Reach.lean#L271) | No path of the required length rules out the moment even when the scalar bound happens to permit one. | — |
| [`Reach341.launch`](../papers/relay-2026-12-29/Inside-R341/Reach.lean#L291) | A faithful block weight and an empty tail force a forbidden initial moment, for arbitrary ranks of the output projections. | — |

## Inside-R341.Share

[Open `papers/relay-2026-12-29/Inside-R341/Share.lean`](../papers/relay-2026-12-29/Inside-R341/Share.lean) · 190 lines · [Study](../papers/relay-2026-12-29/Inside-R341/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R341/Share-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Share341.tilt`](../papers/relay-2026-12-29/Inside-R341/Share.lean#L33) | Tilt each binomial term by a rational factor. | — |
| [`Share341.small_bound`](../papers/relay-2026-12-29/Inside-R341/Share.lean#L50) | — | — |
| [`Share341.central`](../papers/relay-2026-12-29/Inside-R341/Share.lean#L72) | — | — |
| [`Share341.near_mass`](../papers/relay-2026-12-29/Inside-R341/Share.lean#L80) | — | — |
| [`Share341.absorb_linear`](../papers/relay-2026-12-29/Inside-R341/Share.lean#L97) | These numerical cutoffs are conservative, chosen to use only Bernoulli's inequality and integer powers. | — |
| [`Share341.absorb_gap`](../papers/relay-2026-12-29/Inside-R341/Share.lean#L108) | — | — |
| [`Share341.weighted_bound`](../papers/relay-2026-12-29/Inside-R341/Share.lean#L115) | — | — |
| [`Share341.sparse_sizes`](../papers/relay-2026-12-29/Inside-R341/Share.lean#L144) | One eligible object at every size 6s²+2 for s ≥ 600 is sufficient. Weights can include an inverse symmetry factor of at least 1/24. In particular, the conclusion concerns all T=M+1 ≥ 4320004. | — |
| [`Share341.probability`](../papers/relay-2026-12-29/Inside-R341/Share.lean#L166) | — | — |

## Inside-R341.Watch

[Open `papers/relay-2026-12-29/Inside-R341/Watch.lean`](../papers/relay-2026-12-29/Inside-R341/Watch.lean) · 107 lines · [Study](../papers/relay-2026-12-29/Inside-R341/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R341/Watch-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Watch341.layer`](../papers/relay-2026-12-29/Inside-R341/Watch.lean#L27) | All branch amplitudes have the same phase z, even for layers of rank greater than one. | — |
| [`Watch341.separate`](../papers/relay-2026-12-29/Inside-R341/Watch.lean#L45) | — | — |
| [`Watch341.unread`](../papers/relay-2026-12-29/Inside-R341/Watch.lean#L65) | Projection onto the target leaves a pointer vector. Ignoring the pointer gives the squared norm of that vector, with no postselection. | — |
| [`Watch341.binomial`](../papers/relay-2026-12-29/Inside-R341/Watch.lean#L78) | The midpoint collision probability for binomial weights. Mathlib derives Nat.sum\_range\_choose\_sq from Vandermonde's identity. | — |
| [`Watch341.midpoint`](../papers/relay-2026-12-29/Inside-R341/Watch.lean#L89) | The binomial layer law is an explicit hypothesis. No derivation of the writer's spectrum, times or probabilities is assumed checked. | — |

## Inside-R342.Clock

[Open `papers/relay-2026-12-29/Inside-R342/Clock.lean`](../papers/relay-2026-12-29/Inside-R342/Clock.lean) · 121 lines · [Study](../papers/relay-2026-12-29/Inside-R342/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R342/Clock-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Clock342.shift`](../papers/relay-2026-12-29/Inside-R342/Clock.lean#L21) | Shift both times by the same number of steps. | — |
| [`Clock342.separated`](../papers/relay-2026-12-29/Inside-R342/Clock.lean#L28) | The later state can be advanced to the terminal sector, while the earlier one, even from another launch, must still be outside. | — |
| [`Clock342.zero_return`](../papers/relay-2026-12-29/Inside-R342/Clock.lean#L35) | — | — |
| [`Clock342.many`](../papers/relay-2026-12-29/Inside-R342/Clock.lean#L45) | Several mutually orthogonal launches can share the same terminal space and clock. Each consumes a fresh direction at each earlier step. | — |
| [`Clock342.single`](../papers/relay-2026-12-29/Inside-R342/Clock.lean#L72) | One nonzero launch and its prescribed terminal time. | — |
| [`Clock342.two_answers`](../papers/relay-2026-12-29/Inside-R342/Clock.lean#L81) | Two independent possible answer vectors in F. Only one launch is assumed to be dark before N. | — |
| [`Clock342.simultaneous`](../papers/relay-2026-12-29/Inside-R342/Clock.lean#L91) | For r actual orthogonal launches with a common unitary and the same certain finishing time, the terminal layer requires r directions too. | — |

## Inside-R342.Size

[Open `papers/relay-2026-12-29/Inside-R342/Size.lean`](../papers/relay-2026-12-29/Inside-R342/Size.lean) · 208 lines · [Study](../papers/relay-2026-12-29/Inside-R342/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R342/Size-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Size342.chain`](../papers/relay-2026-12-29/Inside-R342/Size.lean#L18) | Detect the last nonzero coefficient by continuing its orbit to the first hit. | — |
| [`Size342.split`](../papers/relay-2026-12-29/Inside-R342/Size.lean#L48) | Orthogonal groups of vectors cannot cancel one another. | — |
| [`Size342.count`](../papers/relay-2026-12-29/Inside-R342/Size.lean#L54) | Two extreme paths in orthogonal sectors, plus the launch. | — |
| [`Size342.read_poly`](../papers/relay-2026-12-29/Inside-R342/Size.lean#L90) | Any scalar reading of this vector power is polynomial in the phase. | — |
| [`Size342.extract`](../papers/relay-2026-12-29/Inside-R342/Size.lean#L102) | — | — |
| [`Size342.timed`](../papers/relay-2026-12-29/Inside-R342/Size.lean#L125) | From fixed, norm-preserving steps and an exact finish on the entire phase circle to a lower bound on the full machine. The extremes are the constant and highest power in the terminal vector. | — |
| [`Size342.bank`](../papers/relay-2026-12-29/Inside-R342/Size.lean#L166) | The two paths alone force 2n dimensions inside any common subspace containing all their positive powers through n. For a protected memory sector S one takes this subspace to be U(S). | — |

## Inside-R343.Banks

[Open `papers/relay-2026-12-29/Inside-R343/Banks.lean`](../papers/relay-2026-12-29/Inside-R343/Banks.lean) · 77 lines · [Study](../papers/relay-2026-12-29/Inside-R343/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R343/Banks-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Banks343.phase`](../papers/relay-2026-12-29/Inside-R343/Banks.lean#L16) | Evaluate at a minimizing phase to convert a nonnegative response to a bound on its complex amplitude. | — |
| [`Banks343.convolution`](../papers/relay-2026-12-29/Inside-R343/Banks.lean#L39) | No sign assumptions on the means are needed beyond the two amplitude inequalities. Arbitrary nonnegative mixture weights can be absorbed into either bank. | — |
| [`Banks343.nonnegative`](../papers/relay-2026-12-29/Inside-R343/Banks.lean#L52) | The bound follows directly from pointwise positivity of the reduced responses on the complex unit circle. | — |
| [`Banks343.exclusion`](../papers/relay-2026-12-29/Inside-R343/Banks.lean#L59) | The quoted decimal limits are exact rational inputs to this implication. | — |
| [`Banks343.obstruction`](../papers/relay-2026-12-29/Inside-R343/Banks.lean#L64) | No finite decomposition into such pairs reaches both limits. | — |

## Inside-R343.Counter

[Open `papers/relay-2026-12-29/Inside-R343/Counter.lean`](../papers/relay-2026-12-29/Inside-R343/Counter.lean) · 60 lines · [Study](../papers/relay-2026-12-29/Inside-R343/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R343/Counter-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Counter343.gap`](../papers/relay-2026-12-29/Inside-R343/Counter.lean#L15) | — | — |
| [`Counter343.zero_iff`](../papers/relay-2026-12-29/Inside-R343/Counter.lean#L23) | — | — |
| [`Counter343.minimum`](../papers/relay-2026-12-29/Inside-R343/Counter.lean#L41) | — | — |
| [`Counter343.wraps`](../papers/relay-2026-12-29/Inside-R343/Counter.lean#L50) | — | — |

## Inside-R343.Depth

[Open `papers/relay-2026-12-29/Inside-R343/Depth.lean`](../papers/relay-2026-12-29/Inside-R343/Depth.lean) · 108 lines · [Study](../papers/relay-2026-12-29/Inside-R343/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R343/Depth-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Depth343.pair`](../papers/relay-2026-12-29/Inside-R343/Depth.lean#L19) | Pair inequality for any complex positive semidefinite matrix. | — |
| [`Depth343.density`](../papers/relay-2026-12-29/Inside-R343/Depth.lean#L33) | A density matrix has at most one half of coherence between distinct strings. | — |
| [`Depth343.effect`](../papers/relay-2026-12-29/Inside-R343/Depth.lean#L47) | Two positive outcomes summing to identity give the same bound. | — |
| [`Depth343.at_least_three`](../papers/relay-2026-12-29/Inside-R343/Depth.lean#L56) | At most 59 spins per block, with 120 spins in total. | — |
| [`Depth343.product`](../papers/relay-2026-12-29/Inside-R343/Depth.lean#L63) | Every extra block costs a factor of two, as does the binary effect. | — |
| [`Depth343.extreme`](../papers/relay-2026-12-29/Inside-R343/Depth.lean#L76) | Combine the effect and the block bounds for a single product component. The two basis labels must differ in each block. | — |
| [`Depth343.mixture`](../papers/relay-2026-12-29/Inside-R343/Depth.lean#L88) | Different members of the mixture may use different partitions. | — |

## Inside-R343.Dual

[Open `papers/relay-2026-12-29/Inside-R343/Dual.lean`](../papers/relay-2026-12-29/Inside-R343/Dual.lean) · 74 lines · [Study](../papers/relay-2026-12-29/Inside-R343/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R343/Dual-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Dual343.trace_product`](../papers/relay-2026-12-29/Inside-R343/Dual.lean#L21) | The product of two positive semidefinite matrices has nonnegative trace. The two matrices need not commute. | — |
| [`Dual343.diagonal_bound`](../papers/relay-2026-12-29/Inside-R343/Dual.lean#L31) | A separating hyperplane bound in the space of measurement probabilities. | — |
| [`Dual343.with_errors`](../papers/relay-2026-12-29/Inside-R343/Dual.lean#L45) | A deterministic coordinatewise tolerance gives a weighted bound, including the case of negative witness weights. | — |
| [`Dual343.lower_bound`](../papers/relay-2026-12-29/Inside-R343/Dual.lean#L61) | Each verified upper bound on the trace yields a lower bound on the fit radius when the weighted total uncertainty is positive. | — |

## Inside-R343.Locate

[Open `papers/relay-2026-12-29/Inside-R343/Locate.lean`](../papers/relay-2026-12-29/Inside-R343/Locate.lean) · 67 lines · [Study](../papers/relay-2026-12-29/Inside-R343/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R343/Locate-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Locate343.budget`](../papers/relay-2026-12-29/Inside-R343/Locate.lean#L17) | If the first factor has crossed half the budget, increasing it cannot improve the largest possible product. | — |
| [`Locate343.product`](../papers/relay-2026-12-29/Inside-R343/Locate.lean#L27) | Apply the budget inequality at the two numerical endpoints. | — |
| [`Locate343.state`](../papers/relay-2026-12-29/Inside-R343/Locate.lean#L33) | A positive partial transpose on the state supplies the minor bound on P. | — |
| [`Locate343.effect`](../papers/relay-2026-12-29/Inside-R343/Locate.lean#L41) | A positive partial transpose on the effect supplies the minor bound on Q. The joint product identity then forces a small value of P. | — |
| [`Locate343.incompatible`](../papers/relay-2026-12-29/Inside-R343/Locate.lean#L54) | The numerical intervals for the same P are disjoint. | — |

## Inside-R343.Program

[Open `papers/relay-2026-12-29/Inside-R343/Program.lean`](../papers/relay-2026-12-29/Inside-R343/Program.lean) · 256 lines · [Study](../papers/relay-2026-12-29/Inside-R343/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R343/Program-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Program343.overlap`](../papers/relay-2026-12-29/Inside-R343/Program.lean#L28) | The constraint on two product inputs and outputs of one processor. | — |
| [`Program343.cancel`](../papers/relay-2026-12-29/Inside-R343/Program.lean#L36) | A source returned exactly in product preserves the other overlap whenever the two source states are not orthogonal. | — |
| [`Program343.fixed`](../papers/relay-2026-12-29/Inside-R343/Program.lean#L43) | With one fixed launch, the source supplies the entire input overlap. | — |
| [`Program343.delivered`](../papers/relay-2026-12-29/Inside-R343/Program.lean#L51) | Allow the source to change. Any product remainder of unit norm still bounds the distinguishability of the two delivered pure states. | — |
| [`Program343.ray`](../papers/relay-2026-12-29/Inside-R343/Program.lean#L63) | Even if the remainder changes basis or phase, keeping its overlap magnitude prevents a nonorthogonal source from issuing different rays. | — |
| [`Program343.count`](../papers/relay-2026-12-29/Inside-R343/Program.lean#L85) | Pairwise distinguishable output rays cost as many source directions as there are settings when all source overlap magnitudes are preserved. | — |
| [`Program343.gates`](../papers/relay-2026-12-29/Inside-R343/Program.lean#L105) | If two programs both implement a unitary exactly on arbitrary data, with fixed output programs independent of the data, then either they are orthogonal or they implement the same operation up to a scalar phase. The witness x… | — |
| [`Program343.phase`](../papers/relay-2026-12-29/Inside-R343/Program.lean#L131) | Two data tests suffice for programming a relative phase. The unit input/output vectors at each test do not depend on the setting. The same outgoing source must serve both tests at a given setting. | — |
| [`Program343.phase_count`](../papers/relay-2026-12-29/Inside-R343/Program.lean#L157) | Count the necessary pure program dimensions for distinct phases. | — |
| [`Program343.gram_error`](../papers/relay-2026-12-29/Inside-R343/Program.lean#L172) | In pure-state norm, two preparation errors add in the Gram overlap. It suffices that the second actual state and first ideal state have unit norm. | — |
| [`Program343.fixed_error`](../papers/relay-2026-12-29/Inside-R343/Program.lean#L185) | Imperfect product delivery on a common launch. | — |
| [`Program343.return_error`](../papers/relay-2026-12-29/Inside-R343/Program.lean#L196) | Distinct pure targets have a cost even with inexact source return. | — |
| [`Program343.phase_error`](../papers/relay-2026-12-29/Inside-R343/Program.lean#L209) | Two coherent input tests, each within ε in joint vector norm. A controlled relative phase differs from a freely varying global phase. The output source may change with the setting but must be the same in the ideal comparison… | — |

## Inside-R344.Coherent

[Open `papers/relay-2026-12-29/Inside-R344/Coherent.lean`](../papers/relay-2026-12-29/Inside-R344/Coherent.lean) · 121 lines · [Study](../papers/relay-2026-12-29/Inside-R344/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R344/Coherent-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Coherent344.reverse`](../papers/relay-2026-12-29/Inside-R344/Coherent.lean#L39) | Exchanging paths conjugates the signal. | — |
| [`Coherent344.scaling`](../papers/relay-2026-12-29/Inside-R344/Coherent.lean#L48) | — | — |
| [`Coherent344.real_part`](../papers/relay-2026-12-29/Inside-R344/Coherent.lean#L56) | A single difference gives the real part. | — |
| [`Coherent344.imaginary_part`](../papers/relay-2026-12-29/Inside-R344/Coherent.lean#L68) | Putting a positive quarter turn on the second branch gives the positive imaginary component because that branch is adjointed. | — |
| [`Coherent344.sum_rule`](../papers/relay-2026-12-29/Inside-R344/Coherent.lean#L76) | The sum is the arithmetic mean of the uncombined branch readings. | — |
| [`Coherent344.recover`](../papers/relay-2026-12-29/Inside-R344/Coherent.lean#L86) | Reconstruct the complex cross term from four joint readings. | — |
| [`Coherent344.one_sided`](../papers/relay-2026-12-29/Inside-R344/Coherent.lean#L93) | Identity on the second path yields a one-sided amplitude. | — |
| [`Coherent344.weighted`](../papers/relay-2026-12-29/Inside-R344/Coherent.lean#L102) | Arbitrary finite complex weights allow both averaging and Fourier filtering. The weighted operation need not be a physical gate. | — |

## Inside-R344.Contact

[Open `papers/relay-2026-12-29/Inside-R344/Contact.lean`](../papers/relay-2026-12-29/Inside-R344/Contact.lean) · 74 lines · [Study](../papers/relay-2026-12-29/Inside-R344/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R344/Contact-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Contact344.variance`](../papers/relay-2026-12-29/Inside-R344/Contact.lean#L17) | — | — |
| [`Contact344.contrast`](../papers/relay-2026-12-29/Inside-R344/Contact.lean#L22) | — | — |
| [`Contact344.recover_sum`](../papers/relay-2026-12-29/Inside-R344/Contact.lean#L32) | — | — |
| [`Contact344.recover_product`](../papers/relay-2026-12-29/Inside-R344/Contact.lean#L39) | — | — |
| [`Contact344.root`](../papers/relay-2026-12-29/Inside-R344/Contact.lean#L44) | — | — |
| [`Contact344.probability`](../papers/relay-2026-12-29/Inside-R344/Contact.lean#L48) | — | — |
| [`Contact344.left`](../papers/relay-2026-12-29/Inside-R344/Contact.lean#L54) | — | — |
| [`Contact344.right`](../papers/relay-2026-12-29/Inside-R344/Contact.lean#L60) | — | — |

## Inside-R344.Echo

[Open `papers/relay-2026-12-29/Inside-R344/Echo.lean`](../papers/relay-2026-12-29/Inside-R344/Echo.lean) · 142 lines · [Study](../papers/relay-2026-12-29/Inside-R344/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R344/Echo-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Echo344.gap_bound`](../papers/relay-2026-12-29/Inside-R344/Echo.lean#L24) | A unit complex number has gap of norm at most four. | — |
| [`Echo344.integral_gap`](../papers/relay-2026-12-29/Inside-R344/Echo.lean#L31) | The gap of a root of unity is integral over the integers. | — |
| [`Echo344.gap_zero`](../papers/relay-2026-12-29/Inside-R344/Echo.lean#L41) | The gap vanishes only at 1. | — |
| [`Echo344.number_field`](../papers/relay-2026-12-29/Inside-R344/Echo.lean#L53) | An integer ratio greater than four forces both roots to be trivial in every number field. The two periods need not be the same. | — |
| [`Echo344.resonance`](../papers/relay-2026-12-29/Inside-R344/Echo.lean#L78) | The complex statement, with the number field constructed from the two roots. | — |
| [`Echo344.echo`](../papers/relay-2026-12-29/Inside-R344/Echo.lean#L105) | The ratio eight used in the two-angle test. | — |
| [`Echo344.four_fails`](../papers/relay-2026-12-29/Inside-R344/Echo.lean#L113) | The strict bound is sharp. At ratio four take z = -1 and the negative of a primitive cube root for u. | — |

## Inside-R344.Filter

[Open `papers/relay-2026-12-29/Inside-R344/Filter.lean`](../papers/relay-2026-12-29/Inside-R344/Filter.lean) · 109 lines · [Study](../papers/relay-2026-12-29/Inside-R344/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R344/Filter-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Filter344.phase_sum`](../papers/relay-2026-12-29/Inside-R344/Filter.lean#L20) | The unnormalized sum for a single shifted exponent. | — |
| [`Filter344.endpoints`](../papers/relay-2026-12-29/Inside-R344/Filter.lean#L42) | All and only contributions at exponents 0 and L survive. | — |
| [`Filter344.two_terms`](../papers/relay-2026-12-29/Inside-R344/Filter.lean#L53) | Unique extremes give exactly two terms, even with repeated interior exponents. | — |
| [`Filter344.sector_sum`](../papers/relay-2026-12-29/Inside-R344/Filter.lean#L70) | For two sector counts, the real reading equals twice the common real endpoint weight. The upper bounds may be different. | — |
| [`Filter344.real_readings`](../papers/relay-2026-12-29/Inside-R344/Filter.lean#L92) | When the two measured joint weights differ by the real part of the shifted signal at each sample, their mean difference extracts the real part of the endpoint sum. | — |

## Inside-R344.Marginal

[Open `papers/relay-2026-12-29/Inside-R344/Marginal.lean`](../papers/relay-2026-12-29/Inside-R344/Marginal.lean) · 136 lines · [Study](../papers/relay-2026-12-29/Inside-R344/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R344/Marginal-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Marginal344.active`](../papers/relay-2026-12-29/Inside-R344/Marginal.lean#L43) | Device I minus device II on a block of probability 4r. | — |
| [`Marginal344.marker`](../papers/relay-2026-12-29/Inside-R344/Marginal.lean#L49) | Device I minus device II on the marker pair. | — |
| [`Marginal344.feasible`](../papers/relay-2026-12-29/Inside-R344/Marginal.lean#L56) | — | — |
| [`Marginal344.probabilities`](../papers/relay-2026-12-29/Inside-R344/Marginal.lean#L65) | For this strength both devices use valid interior probabilities. | — |
| [`Marginal344.cancellation`](../papers/relay-2026-12-29/Inside-R344/Marginal.lean#L72) | M is the net active contribution for the original pair statistic. | — |
| [`Marginal344.pair_gap`](../papers/relay-2026-12-29/Inside-R344/Marginal.lean#L79) | The two marker contrasts h hide the full active pair contribution. | — |
| [`Marginal344.third_value`](../papers/relay-2026-12-29/Inside-R344/Marginal.lean#L87) | At the new observable the two first-bank contrasts have opposite signs. After tuning, both contributions have the same sign. | — |
| [`Marginal344.third_negative`](../papers/relay-2026-12-29/Inside-R344/Marginal.lean#L94) | — | — |
| [`Marginal344.third_gap`](../papers/relay-2026-12-29/Inside-R344/Marginal.lean#L101) | The active and marker means may have arbitrary offsets. Only their contrasts matter. All other contributions are assumed to cancel. | — |
| [`Marginal344.separator`](../papers/relay-2026-12-29/Inside-R344/Marginal.lean#L114) | One admissible choice simultaneously removes the pair difference and leaves a strictly negative three-site difference. | — |

## Inside-R344.Moments

[Open `papers/relay-2026-12-29/Inside-R344/Moments.lean`](../papers/relay-2026-12-29/Inside-R344/Moments.lean) · 214 lines · [Study](../papers/relay-2026-12-29/Inside-R344/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R344/Moments-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Moments344.zero_moments`](../papers/relay-2026-12-29/Inside-R344/Moments.lean#L21) | The first n moments on n distinct nodes determine every coefficient. The matrix calculation is mathlib's Vandermonde determinant argument. | — |
| [`Moments344.common_nodes`](../papers/relay-2026-12-29/Inside-R344/Moments.lean#L34) | Compare two coefficient lists on the same distinct nodes. | — |
| [`Moments344.regroup`](../papers/relay-2026-12-29/Inside-R344/Moments.lean#L48) | Regroup a moment on any containing finite set of nodes. | — |
| [`Moments344.union_nodes`](../papers/relay-2026-12-29/Inside-R344/Moments.lean#L63) | The two lists may be unrelated. Samples through one less than the number of distinct nodes in their union determine all grouped coefficients on that union. | — |
| [`Moments344.harmonic_budget`](../papers/relay-2026-12-29/Inside-R344/Moments.lean#L81) | With at most 2N+1 sampled nodes in each candidate, the first 4N+2 samples suffice, even without knowing the overlap in advance. | — |
| [`Moments344.shared_constant_budget`](../papers/relay-2026-12-29/Inside-R344/Moments.lean#L92) | A shared constant node saves one sample. It may be explicitly listed with coefficient zero. The cardinality limits include that node. | — |
| [`Moments344.all_samples`](../papers/relay-2026-12-29/Inside-R344/Moments.lean#L106) | Equality on the initial union-sized sample also fixes the entire nonnegative integer sequence at the same sample spacing. | — |
| [`Moments344.lines_equal`](../papers/relay-2026-12-29/Inside-R344/Moments.lean#L145) | — | — |
| [`Moments344.locate`](../papers/relay-2026-12-29/Inside-R344/Moments.lean#L180) | Node calibration and score identifiability. No common step angle is required between the two candidates. Non-aliasing and spectral orientation supply the marker and its uniqueness. | — |
| [`Moments344.score_value`](../papers/relay-2026-12-29/Inside-R344/Moments.lean#L196) | Given the endpoint calculation, neither division requires a guess about the unobserved populations. | — |

## Inside-R344.Rewire

[Open `papers/relay-2026-12-29/Inside-R344/Rewire.lean`](../papers/relay-2026-12-29/Inside-R344/Rewire.lean) · 109 lines · [Study](../papers/relay-2026-12-29/Inside-R344/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R344/Rewire-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Rewire344.yes`](../papers/relay-2026-12-29/Inside-R344/Rewire.lean#L47) | Equal diagonal multipliers suffice. Off-diagonal multipliers need no relation to one another. | — |
| [`Rewire344.total`](../papers/relay-2026-12-29/Inside-R344/Rewire.lean#L54) | The same equality for the total of both outcomes. | — |
| [`Rewire344.complement`](../papers/relay-2026-12-29/Inside-R344/Rewire.lean#L60) | — | — |
| [`Rewire344.no`](../papers/relay-2026-12-29/Inside-R344/Rewire.lean#L66) | The no effect is the complement on this block. | — |
| [`Rewire344.both_outcomes`](../papers/relay-2026-12-29/Inside-R344/Rewire.lean#L73) | The two physical sources and both outcomes for any unit-diagonal wire. | — |
| [`Rewire344.diagonal_gap`](../papers/relay-2026-12-29/Inside-R344/Rewire.lean#L82) | A single open entry detects unequal diagonal weights. | — |
| [`Rewire344.yes_iff`](../papers/relay-2026-12-29/Inside-R344/Rewire.lean#L91) | Exact boundary of the yes-array equality for entrywise multipliers. This is a local tensor criterion, without a claim of experimental access. | — |

## Inside-R345.Fork

[Open `papers/relay-2026-12-29/Inside-R345/Fork.lean`](../papers/relay-2026-12-29/Inside-R345/Fork.lean) · 102 lines · [Study](../papers/relay-2026-12-29/Inside-R345/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R345/Fork-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Fork345.half`](../papers/relay-2026-12-29/Inside-R345/Fork.lean#L26) | — | — |
| [`Fork345.mix_twice`](../papers/relay-2026-12-29/Inside-R345/Fork.lean#L44) | — | — |
| [`Fork345.twice`](../papers/relay-2026-12-29/Inside-R345/Fork.lean#L48) | — | — |
| [`Fork345.simplified`](../papers/relay-2026-12-29/Inside-R345/Fork.lean#L61) | — | — |
| [`Fork345.record_bit`](../papers/relay-2026-12-29/Inside-R345/Fork.lean#L68) | Both data values leave the data spin undisturbed and produce a matching record. The hub carries the complementary occupation. | — |
| [`Fork345.gate_linear`](../papers/relay-2026-12-29/Inside-R345/Fork.lean#L78) | The gate acts linearly on arbitrary amplitudes. | — |
| [`Fork345.coherent`](../papers/relay-2026-12-29/Inside-R345/Fork.lean#L84) | The output of a coherent data input keeps both branch phases. | — |

## Inside-R345.Price

[Open `papers/relay-2026-12-29/Inside-R345/Price.lean`](../papers/relay-2026-12-29/Inside-R345/Price.lean) · 228 lines · [Study](../papers/relay-2026-12-29/Inside-R345/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R345/Price-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Price345.freq_pos`](../papers/relay-2026-12-29/Inside-R345/Price.lean#L27) | — | — |
| [`Price345.freq_sq`](../papers/relay-2026-12-29/Inside-R345/Price.lean#L31) | — | — |
| [`Price345.half_turn`](../papers/relay-2026-12-29/Inside-R345/Price.lean#L35) | The first success condition picks out the odd half turns. | — |
| [`Price345.both_phases`](../papers/relay-2026-12-29/Inside-R345/Price.lean#L49) | — | — |
| [`Price345.time_square`](../papers/relay-2026-12-29/Inside-R345/Price.lean#L75) | — | — |
| [`Price345.squared_gap`](../papers/relay-2026-12-29/Inside-R345/Price.lean#L81) | — | — |
| [`Price345.criterion`](../papers/relay-2026-12-29/Inside-R345/Price.lean#L96) | — | — |
| [`Price345.integer_gap`](../papers/relay-2026-12-29/Inside-R345/Price.lean#L109) | A nonnegative integer gap between twice a square and an odd square is at least one. The input equality supplies nonnegativity. | — |
| [`Price345.cost_square`](../papers/relay-2026-12-29/Inside-R345/Price.lean#L121) | — | — |
| [`Price345.price`](../papers/relay-2026-12-29/Inside-R345/Price.lean#L127) | Price paid by every exact solution. | — |
| [`Price345.equality_iff`](../papers/relay-2026-12-29/Inside-R345/Price.lean#L139) | Under the phase and gap conditions, price saturation is precisely the negative Pell equation. | — |
| [`Price345.pell_valid`](../papers/relay-2026-12-29/Inside-R345/Price.lean#L162) | — | — |
| [`Price345.pell_growth`](../papers/relay-2026-12-29/Inside-R345/Price.lean#L180) | — | — |
| [`Price345.sharp`](../papers/relay-2026-12-29/Inside-R345/Price.lean#L187) | The parameter δ = 4/o at t = oπ/(2√2) produces an exact success at the lower bound for every member of the generated family. | — |

## Inside-R345.Return

[Open `papers/relay-2026-12-29/Inside-R345/Return.lean`](../papers/relay-2026-12-29/Inside-R345/Return.lean) · 271 lines · [Study](../papers/relay-2026-12-29/Inside-R345/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R345/Return-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Return345.half`](../papers/relay-2026-12-29/Inside-R345/Return.lean#L27) | — | — |
| [`Return345.first_A`](../papers/relay-2026-12-29/Inside-R345/Return.lean#L65) | — | — |
| [`Return345.second_A`](../papers/relay-2026-12-29/Inside-R345/Return.lean#L70) | — | — |
| [`Return345.third_A`](../papers/relay-2026-12-29/Inside-R345/Return.lean#L78) | — | — |
| [`Return345.fourth_A`](../papers/relay-2026-12-29/Inside-R345/Return.lean#L84) | — | — |
| [`Return345.sixth_A`](../papers/relay-2026-12-29/Inside-R345/Return.lean#L91) | — | — |
| [`Return345.first_B`](../papers/relay-2026-12-29/Inside-R345/Return.lean#L94) | — | — |
| [`Return345.second_B`](../papers/relay-2026-12-29/Inside-R345/Return.lean#L99) | — | — |
| [`Return345.third_B`](../papers/relay-2026-12-29/Inside-R345/Return.lean#L106) | — | — |
| [`Return345.sixth_B`](../papers/relay-2026-12-29/Inside-R345/Return.lean#L114) | — | — |
| [`Return345.whole`](../papers/relay-2026-12-29/Inside-R345/Return.lean#L127) | Realize the whole return on the sixteen-dimensional space. | — |
| [`Return345.point_projector`](../papers/relay-2026-12-29/Inside-R345/Return.lean#L137) | — | — |
| [`Return345.point_positive`](../papers/relay-2026-12-29/Inside-R345/Return.lean#L143) | — | — |
| [`Return345.complete`](../papers/relay-2026-12-29/Inside-R345/Return.lean#L147) | — | — |
| [`Return345.same_count`](../papers/relay-2026-12-29/Inside-R345/Return.lean#L150) | Every whole satisfying the Law counts all point preparations alike. | — |
| [`Return345.column`](../papers/relay-2026-12-29/Inside-R345/Return.lean#L164) | — | — |
| [`Return345.transport_entry`](../papers/relay-2026-12-29/Inside-R345/Return.lean#L176) | — | — |
| [`Return345.transport`](../papers/relay-2026-12-29/Inside-R345/Return.lean#L185) | The relative minus sign cancels in each prepared rank-one density. | — |
| [`Return345.choose`](../papers/relay-2026-12-29/Inside-R345/Return.lean#L195) | — | — |
| [`Return345.return_event`](../papers/relay-2026-12-29/Inside-R345/Return.lean#L206) | The Law compares the returned point with the launched point. It does not assert that an arbitrary whole has the calibration of the trace. | — |
| [`Return345.trace_event`](../papers/relay-2026-12-29/Inside-R345/Return.lean#L211) | — | — |
| [`Return345.return_point`](../papers/relay-2026-12-29/Inside-R345/Return.lean#L216) | — | — |
| [`Return345.square`](../papers/relay-2026-12-29/Inside-R345/Return.lean#L229) | Same four-site room and same six ticks for both choices of the data. Every final string has a specified prepared return. | — |
| [`Return345.joint`](../papers/relay-2026-12-29/Inside-R345/Return.lean#L238) | Sites 0 and 1 carry the same bit, jointly, with full prepared weight. | — |

## Inside-R345.Sign

[Open `papers/relay-2026-12-29/Inside-R345/Sign.lean`](../papers/relay-2026-12-29/Inside-R345/Sign.lean) · 101 lines · [Study](../papers/relay-2026-12-29/Inside-R345/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R345/Sign-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Sign345.compose`](../papers/relay-2026-12-29/Inside-R345/Sign.lean#L16) | — | — |
| [`Sign345.diagonal`](../papers/relay-2026-12-29/Inside-R345/Sign.lean#L27) | — | — |
| [`Sign345.trace_turn`](../papers/relay-2026-12-29/Inside-R345/Sign.lean#L31) | — | — |
| [`Sign345.fixed_event`](../papers/relay-2026-12-29/Inside-R345/Sign.lean#L36) | — | — |
| [`Sign345.identity_turn`](../papers/relay-2026-12-29/Inside-R345/Sign.lean#L48) | — | — |
| [`Sign345.word`](../papers/relay-2026-12-29/Inside-R345/Sign.lean#L56) | — | — |
| [`Sign345.real_return`](../papers/relay-2026-12-29/Inside-R345/Sign.lean#L63) | — | — |
| [`Sign345.contrast`](../papers/relay-2026-12-29/Inside-R345/Sign.lean#L68) | — | — |
| [`Sign345.recover`](../papers/relay-2026-12-29/Inside-R345/Sign.lean#L71) | — | — |
| [`Sign345.recover_one`](../papers/relay-2026-12-29/Inside-R345/Sign.lean#L80) | — | — |

## Inside-R345.Witness

[Open `papers/relay-2026-12-29/Inside-R345/Witness.lean`](../papers/relay-2026-12-29/Inside-R345/Witness.lean) · 88 lines · [Study](../papers/relay-2026-12-29/Inside-R345/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R345/Witness-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Witness345.gram`](../papers/relay-2026-12-29/Inside-R345/Witness.lean#L19) | The two retained rows of the one-particle columns. | — |
| [`Witness345.minor`](../papers/relay-2026-12-29/Inside-R345/Witness.lean#L28) | Projection of the second column onto the two selected rows has squared length at most one. No equality of the two marginal rates is used. | — |
| [`Witness345.sum_limit`](../papers/relay-2026-12-29/Inside-R345/Witness.lean#L38) | Within the one-particle sector the two occupation events are disjoint. | — |
| [`Witness345.min_limit`](../papers/relay-2026-12-29/Inside-R345/Witness.lean#L41) | — | — |
| [`Witness345.tolerance`](../papers/relay-2026-12-29/Inside-R345/Witness.lean#L45) | Worst-case perturbations of the three separate readings. | — |
| [`Witness345.sample_gap`](../papers/relay-2026-12-29/Inside-R345/Witness.lean#L51) | Directed bounds at sample 19. | — |
| [`Witness345.sample_error`](../papers/relay-2026-12-29/Inside-R345/Witness.lean#L57) | A common null model would need more than 0.29 absolute error. | — |
| [`Witness345.column_error`](../papers/relay-2026-12-29/Inside-R345/Witness.lean#L64) | The full implication under the common-column amplitude hypothesis. | — |
| [`Witness345.joint_floor`](../papers/relay-2026-12-29/Inside-R345/Witness.lean#L73) | For consistent probabilities the union bound works even if both outer sites can be occupied in the first launch. | — |

## Inside-R346.Bounds

[Open `papers/relay-2026-12-29/Inside-R346/Bounds.lean`](../papers/relay-2026-12-29/Inside-R346/Bounds.lean) · 114 lines · [Study](../papers/relay-2026-12-29/Inside-R346/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R346/Bounds-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Bounds346.pair_bound`](../papers/relay-2026-12-29/Inside-R346/Bounds.lean#L30) | Six times each absolute deviation is bounded by the sum of distances from that level to the other five. Summing counts each pair twice. | — |
| [`Bounds346.lower`](../papers/relay-2026-12-29/Inside-R346/Bounds.lean#L46) | — | — |
| [`Bounds346.upper`](../papers/relay-2026-12-29/Inside-R346/Bounds.lean#L53) | No ordering is required in this direction. | — |
| [`Bounds346.bounds`](../papers/relay-2026-12-29/Inside-R346/Bounds.lean#L62) | — | — |
| [`Bounds346.zero_iff`](../papers/relay-2026-12-29/Inside-R346/Bounds.lean#L67) | — | — |
| [`Bounds346.sign`](../papers/relay-2026-12-29/Inside-R346/Bounds.lean#L79) | A nonuniform ordered preparation preserves the sign of the interaction in a readout with an additional positive factor. | — |
| [`Bounds346.sharp_lower`](../papers/relay-2026-12-29/Inside-R346/Bounds.lean#L91) | — | — |
| [`Bounds346.sharp_upper`](../papers/relay-2026-12-29/Inside-R346/Bounds.lean#L97) | — | — |

## Inside-R346.Channels

[Open `papers/relay-2026-12-29/Inside-R346/Channels.lean`](../papers/relay-2026-12-29/Inside-R346/Channels.lean) · 125 lines · [Study](../papers/relay-2026-12-29/Inside-R346/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R346/Channels-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Channels346.row_one`](../papers/relay-2026-12-29/Inside-R346/Channels.lean#L42) | — | — |
| [`Channels346.row_two`](../papers/relay-2026-12-29/Inside-R346/Channels.lean#L48) | — | — |
| [`Channels346.total`](../papers/relay-2026-12-29/Inside-R346/Channels.lean#L54) | — | — |
| [`Channels346.interference`](../papers/relay-2026-12-29/Inside-R346/Channels.lean#L59) | — | — |
| [`Channels346.unchanged`](../papers/relay-2026-12-29/Inside-R346/Channels.lean#L64) | — | — |
| [`Channels346.dephase`](../papers/relay-2026-12-29/Inside-R346/Channels.lean#L71) | — | — |
| [`Channels346.flip`](../papers/relay-2026-12-29/Inside-R346/Channels.lean#L77) | — | — |
| [`Channels346.double_transfer`](../papers/relay-2026-12-29/Inside-R346/Channels.lean#L83) | — | — |
| [`Channels346.dephase_work`](../papers/relay-2026-12-29/Inside-R346/Channels.lean#L88) | — | — |
| [`Channels346.flip_work`](../papers/relay-2026-12-29/Inside-R346/Channels.lean#L92) | — | — |
| [`Channels346.readout_work`](../papers/relay-2026-12-29/Inside-R346/Channels.lean#L98) | Exact cross-multiplied relation, including zero work. Only the coherence changes. The diagonal populations are held fixed. | — |
| [`Channels346.ratio`](../papers/relay-2026-12-29/Inside-R346/Channels.lean#L105) | — | — |

## Inside-R346.Meter

[Open `papers/relay-2026-12-29/Inside-R346/Meter.lean`](../papers/relay-2026-12-29/Inside-R346/Meter.lean) · 118 lines · [Study](../papers/relay-2026-12-29/Inside-R346/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R346/Meter-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Meter346.half`](../papers/relay-2026-12-29/Inside-R346/Meter.lean#L26) | — | — |
| [`Meter346.inverse`](../papers/relay-2026-12-29/Inside-R346/Meter.lean#L52) | — | — |
| [`Meter346.coherent`](../papers/relay-2026-12-29/Inside-R346/Meter.lean#L62) | Disjoint pointer outputs with one common phase for each parity. The input is an arbitrary complex amplitude table, including superpositions. | — |
| [`Meter346.basis`](../papers/relay-2026-12-29/Inside-R346/Meter.lean#L73) | — | — |
| [`Meter346.branch`](../papers/relay-2026-12-29/Inside-R346/Meter.lean#L90) | — | — |
| [`Meter346.luders`](../papers/relay-2026-12-29/Inside-R346/Meter.lean#L99) | On every outer product the two common phases cancel. The surviving matrix elements are exactly those of the parity projection on both sides. Separate amplitudes f and g also allow other, untouched systems as labels. | — |

## Inside-R346.Mixture

[Open `papers/relay-2026-12-29/Inside-R346/Mixture.lean`](../papers/relay-2026-12-29/Inside-R346/Mixture.lean) · 73 lines · [Study](../papers/relay-2026-12-29/Inside-R346/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R346/Mixture-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Mixture346.single`](../papers/relay-2026-12-29/Inside-R346/Mixture.lean#L17) | — | — |
| [`Mixture346.mix`](../papers/relay-2026-12-29/Inside-R346/Mixture.lean#L29) | — | — |
| [`Mixture346.square`](../papers/relay-2026-12-29/Inside-R346/Mixture.lean#L35) | — | — |
| [`Mixture346.recover`](../papers/relay-2026-12-29/Inside-R346/Mixture.lean#L40) | — | — |
| [`Mixture346.unique`](../papers/relay-2026-12-29/Inside-R346/Mixture.lean#L50) | — | — |
| [`Mixture346.matching`](../papers/relay-2026-12-29/Inside-R346/Mixture.lean#L56) | — | — |
| [`Mixture346.midpoint`](../papers/relay-2026-12-29/Inside-R346/Mixture.lean#L59) | — | — |

## Inside-R346.Wait

[Open `papers/relay-2026-12-29/Inside-R346/Wait.lean`](../papers/relay-2026-12-29/Inside-R346/Wait.lean) · 136 lines · [Study](../papers/relay-2026-12-29/Inside-R346/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R346/Wait-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Wait346.first`](../papers/relay-2026-12-29/Inside-R346/Wait.lean#L34) | — | — |
| [`Wait346.second`](../papers/relay-2026-12-29/Inside-R346/Wait.lean#L38) | — | — |
| [`Wait346.third`](../papers/relay-2026-12-29/Inside-R346/Wait.lean#L42) | — | — |
| [`Wait346.positive`](../papers/relay-2026-12-29/Inside-R346/Wait.lean#L49) | — | — |
| [`Wait346.ratio_R`](../papers/relay-2026-12-29/Inside-R346/Wait.lean#L54) | — | — |
| [`Wait346.ratio_V`](../papers/relay-2026-12-29/Inside-R346/Wait.lean#L61) | — | — |
| [`Wait346.quadratic`](../papers/relay-2026-12-29/Inside-R346/Wait.lean#L67) | — | — |
| [`Wait346.branch`](../papers/relay-2026-12-29/Inside-R346/Wait.lean#L74) | The admissible root is always on the increasing side, even at b=0. | — |
| [`Wait346.discriminant`](../papers/relay-2026-12-29/Inside-R346/Wait.lean#L79) | — | — |
| [`Wait346.recovered_a`](../papers/relay-2026-12-29/Inside-R346/Wait.lean#L83) | — | — |
| [`Wait346.recovered_K`](../papers/relay-2026-12-29/Inside-R346/Wait.lean#L89) | — | — |
| [`Wait346.unique`](../papers/relay-2026-12-29/Inside-R346/Wait.lean#L94) | — | — |
| [`Wait346.two_insufficient`](../papers/relay-2026-12-29/Inside-R346/Wait.lean#L105) | The first two rates agree for characteristic values 1/4 and i/2. Both are in the unit disk. The amplitudes and third rates differ. | — |
| [`Wait346.fourth`](../papers/relay-2026-12-29/Inside-R346/Wait.lean#L113) | The real part of the fourth power of a-i\*b satisfies a second-order recurrence. Thus a fourth exact rate provides a consistency test. | — |

## Inside-R347.Balance

[Open `papers/relay-2026-12-29/Inside-R347/Balance.lean`](../papers/relay-2026-12-29/Inside-R347/Balance.lean) · 494 lines · [Study](../papers/relay-2026-12-29/Inside-R347/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R347/Balance-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Balance347.projection_trace`](../papers/relay-2026-12-29/Inside-R347/Balance.lean#L39) | — | — |
| [`Balance347.gap_square`](../papers/relay-2026-12-29/Inside-R347/Balance.lean#L46) | — | — |
| [`Balance347.trace_send`](../papers/relay-2026-12-29/Inside-R347/Balance.lean#L65) | — | — |
| [`Balance347.gap_sum`](../papers/relay-2026-12-29/Inside-R347/Balance.lean#L72) | — | — |
| [`Balance347.growth_identity`](../papers/relay-2026-12-29/Inside-R347/Balance.lean#L81) | — | — |
| [`Balance347.rank_grows`](../papers/relay-2026-12-29/Inside-R347/Balance.lean#L88) | — | — |
| [`Balance347.intertwine`](../papers/relay-2026-12-29/Inside-R347/Balance.lean#L95) | — | — |
| [`Balance347.push`](../papers/relay-2026-12-29/Inside-R347/Balance.lean#L105) | — | — |
| [`Balance347.transfer`](../papers/relay-2026-12-29/Inside-R347/Balance.lean#L114) | — | — |
| [`Balance347.persist`](../papers/relay-2026-12-29/Inside-R347/Balance.lean#L123) | — | — |
| [`Balance347.span_into`](../papers/relay-2026-12-29/Inside-R347/Balance.lean#L150) | — | — |
| [`Balance347.span_filled`](../papers/relay-2026-12-29/Inside-R347/Balance.lean#L162) | — | — |
| [`Balance347.right_steps`](../papers/relay-2026-12-29/Inside-R347/Balance.lean#L188) | — | — |
| [`Balance347.plateau`](../papers/relay-2026-12-29/Inside-R347/Balance.lean#L212) | — | — |
| [`Balance347.deadline`](../papers/relay-2026-12-29/Inside-R347/Balance.lean#L227) | With rank at least one initially, all ranks from ambient dimension minus one onwards are equal. The projectors may still rotate. | — |
| [`Balance347.first_step_deadline`](../papers/relay-2026-12-29/Inside-R347/Balance.lean#L258) | — | — |
| [`Balance347.left_sum`](../papers/relay-2026-12-29/Inside-R347/Balance.lean#L271) | — | — |
| [`Balance347.right_sum`](../papers/relay-2026-12-29/Inside-R347/Balance.lean#L276) | — | — |
| [`Balance347.balanced_left`](../papers/relay-2026-12-29/Inside-R347/Balance.lean#L281) | — | — |
| [`Balance347.balanced_right`](../papers/relay-2026-12-29/Inside-R347/Balance.lean#L294) | — | — |
| [`Balance347.start_on_identity`](../papers/relay-2026-12-29/Inside-R347/Balance.lean#L308) | — | — |
| [`Balance347.matrix_deadline`](../papers/relay-2026-12-29/Inside-R347/Balance.lean#L326) | — | — |
| [`Balance347.any_projection`](../papers/relay-2026-12-29/Inside-R347/Balance.lean#L343) | — | — |
| [`Balance347.products_step`](../papers/relay-2026-12-29/Inside-R347/Balance.lean#L382) | — | — |
| [`Balance347.word_deadline`](../papers/relay-2026-12-29/Inside-R347/Balance.lean#L417) | — | — |
| [`Balance347.word_growth`](../papers/relay-2026-12-29/Inside-R347/Balance.lean#L434) | — | — |
| [`Balance347.word_plateau`](../papers/relay-2026-12-29/Inside-R347/Balance.lean#L441) | — | — |

## Inside-R347.Bell

[Open `papers/relay-2026-12-29/Inside-R347/Bell.lean`](../papers/relay-2026-12-29/Inside-R347/Bell.lean) · 240 lines · [Study](../papers/relay-2026-12-29/Inside-R347/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R347/Bell-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Bell347.same`](../papers/relay-2026-12-29/Inside-R347/Bell.lean#L35) | — | — |
| [`Bell347.different`](../papers/relay-2026-12-29/Inside-R347/Bell.lean#L48) | — | — |
| [`Bell347.product`](../papers/relay-2026-12-29/Inside-R347/Bell.lean#L58) | — | — |
| [`Bell347.selected`](../papers/relay-2026-12-29/Inside-R347/Bell.lean#L64) | — | — |
| [`Bell347.survives`](../papers/relay-2026-12-29/Inside-R347/Bell.lean#L74) | — | — |
| [`Bell347.two_filters`](../papers/relay-2026-12-29/Inside-R347/Bell.lean#L94) | — | — |
| [`Bell347.amplify`](../papers/relay-2026-12-29/Inside-R347/Bell.lean#L104) | — | — |
| [`Bell347.mass_pos`](../papers/relay-2026-12-29/Inside-R347/Bell.lean#L127) | — | — |
| [`Bell347.outer`](../papers/relay-2026-12-29/Inside-R347/Bell.lean#L131) | — | — |
| [`Bell347.reduced`](../papers/relay-2026-12-29/Inside-R347/Bell.lean#L140) | — | — |
| [`Bell347.total`](../papers/relay-2026-12-29/Inside-R347/Bell.lean#L145) | — | — |
| [`Bell347.antisymmetric`](../papers/relay-2026-12-29/Inside-R347/Bell.lean#L156) | — | — |
| [`Bell347.negative`](../papers/relay-2026-12-29/Inside-R347/Bell.lean#L164) | — | — |
| [`Bell347.npt`](../papers/relay-2026-12-29/Inside-R347/Bell.lean#L170) | — | — |
| [`Bell347.transfer`](../papers/relay-2026-12-29/Inside-R347/Bell.lean#L189) | — | — |
| [`Bell347.history_npt`](../papers/relay-2026-12-29/Inside-R347/Bell.lean#L210) | A populated input row and the two span conditions preclude a positive partial transpose already in the original two blocks. | — |

## Inside-R347.Growth

[Open `papers/relay-2026-12-29/Inside-R347/Growth.lean`](../papers/relay-2026-12-29/Inside-R347/Growth.lean) · 280 lines · [Study](../papers/relay-2026-12-29/Inside-R347/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R347/Growth-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Growth347.occurs`](../papers/relay-2026-12-29/Inside-R347/Growth.lean#L35) | — | — |
| [`Growth347.zero_stage`](../papers/relay-2026-12-29/Inside-R347/Growth.lean#L38) | — | — |
| [`Growth347.extend`](../papers/relay-2026-12-29/Inside-R347/Growth.lean#L44) | — | — |
| [`Growth347.recurrence`](../papers/relay-2026-12-29/Inside-R347/Growth.lean#L52) | — | — |
| [`Growth347.advance_mono`](../papers/relay-2026-12-29/Inside-R347/Growth.lean#L67) | — | — |
| [`Growth347.stable`](../papers/relay-2026-12-29/Inside-R347/Growth.lean#L73) | — | — |
| [`Growth347.nested`](../papers/relay-2026-12-29/Inside-R347/Growth.lean#L82) | — | — |
| [`Growth347.one_mem`](../papers/relay-2026-12-29/Inside-R347/Growth.lean#L96) | — | — |
| [`Growth347.plateau`](../papers/relay-2026-12-29/Inside-R347/Growth.lean#L101) | — | — |
| [`Growth347.by_dimension`](../papers/relay-2026-12-29/Inside-R347/Growth.lean#L119) | — | — |
| [`Growth347.all_words`](../papers/relay-2026-12-29/Inside-R347/Growth.lean#L129) | — | — |
| [`Growth347.onto`](../papers/relay-2026-12-29/Inside-R347/Growth.lean#L138) | After saturation, translating one tick maps the space onto itself. | — |
| [`Growth347.right_close`](../papers/relay-2026-12-29/Inside-R347/Growth.lean#L150) | — | — |
| [`Growth347.any_order`](../papers/relay-2026-12-29/Inside-R347/Growth.lean#L172) | — | — |
| [`Growth347.generating`](../papers/relay-2026-12-29/Inside-R347/Growth.lean#L182) | — | — |
| [`Growth347.inside`](../papers/relay-2026-12-29/Inside-R347/Growth.lean#L194) | — | — |
| [`Growth347.generated_bound`](../papers/relay-2026-12-29/Inside-R347/Growth.lean#L217) | The sharper cutoff uses the generated algebra's own dimension even when it is a proper subalgebra of the ambient matrices. | — |

## Inside-R347.Replay

[Open `papers/relay-2026-12-29/Inside-R347/Replay.lean`](../papers/relay-2026-12-29/Inside-R347/Replay.lean) · 357 lines · [Study](../papers/relay-2026-12-29/Inside-R347/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R347/Replay-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Replay347.contrast_formula`](../papers/relay-2026-12-29/Inside-R347/Replay.lean#L34) | — | — |
| [`Replay347.span_zero`](../papers/relay-2026-12-29/Inside-R347/Replay.lean#L41) | — | — |
| [`Replay347.gram_symm`](../papers/relay-2026-12-29/Inside-R347/Replay.lean#L48) | — | — |
| [`Replay347.gram_sub`](../papers/relay-2026-12-29/Inside-R347/Replay.lean#L52) | — | — |
| [`Replay347.gram_zero`](../papers/relay-2026-12-29/Inside-R347/Replay.lean#L57) | — | — |
| [`Replay347.gram_isometry`](../papers/relay-2026-12-29/Inside-R347/Replay.lean#L62) | — | — |
| [`Replay347.overlap`](../papers/relay-2026-12-29/Inside-R347/Replay.lean#L66) | — | — |
| [`Replay347.two_re`](../papers/relay-2026-12-29/Inside-R347/Replay.lean#L75) | — | — |
| [`Replay347.half_square`](../papers/relay-2026-12-29/Inside-R347/Replay.lean#L83) | — | — |
| [`Replay347.on_support`](../papers/relay-2026-12-29/Inside-R347/Replay.lean#L90) | — | — |
| [`Replay347.commute`](../papers/relay-2026-12-29/Inside-R347/Replay.lean#L96) | — | — |
| [`Replay347.grow`](../papers/relay-2026-12-29/Inside-R347/Replay.lean#L117) | — | — |
| [`Replay347.stop`](../papers/relay-2026-12-29/Inside-R347/Replay.lean#L125) | — | — |
| [`Replay347.window_span`](../papers/relay-2026-12-29/Inside-R347/Replay.lean#L141) | — | — |
| [`Replay347.turn_injective`](../papers/relay-2026-12-29/Inside-R347/Replay.lean#L179) | — | — |
| [`Replay347.future_probes`](../papers/relay-2026-12-29/Inside-R347/Replay.lean#L187) | — | — |
| [`Replay347.finite_replay`](../papers/relay-2026-12-29/Inside-R347/Replay.lean#L200) | A block of d² future observations suffices for a fixed middle slot. No assumption of a literal return of a probe is needed. | — |
| [`Replay347.initial_commute`](../papers/relay-2026-12-29/Inside-R347/Replay.lean#L258) | — | — |
| [`Replay347.shift_both`](../papers/relay-2026-12-29/Inside-R347/Replay.lean#L274) | — | — |
| [`Replay347.orbit_commute`](../papers/relay-2026-12-29/Inside-R347/Replay.lean#L281) | — | — |
| [`Replay347.unit_image`](../papers/relay-2026-12-29/Inside-R347/Replay.lean#L295) | — | — |
| [`Replay347.conjugate_unit`](../papers/relay-2026-12-29/Inside-R347/Replay.lean#L300) | — | — |
| [`Replay347.test_whole`](../papers/relay-2026-12-29/Inside-R347/Replay.lean#L306) | — | — |
| [`Replay347.law_finite_test`](../papers/relay-2026-12-29/Inside-R347/Replay.lean#L338) | — | — |

## Inside-R347.Signal

[Open `papers/relay-2026-12-29/Inside-R347/Signal.lean`](../papers/relay-2026-12-29/Inside-R347/Signal.lean) · 53 lines · [Study](../papers/relay-2026-12-29/Inside-R347/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R347/Signal-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Signal347.trace_difference`](../papers/relay-2026-12-29/Inside-R347/Signal.lean#L19) | — | — |
| [`Signal347.cubic`](../papers/relay-2026-12-29/Inside-R347/Signal.lean#L23) | — | — |
| [`Signal347.unit_score`](../papers/relay-2026-12-29/Inside-R347/Signal.lean#L29) | — | — |
| [`Signal347.product_bound`](../papers/relay-2026-12-29/Inside-R347/Signal.lean#L33) | — | — |
| [`Signal347.mix_bound`](../papers/relay-2026-12-29/Inside-R347/Signal.lean#L37) | — | — |
| [`Signal347.between`](../papers/relay-2026-12-29/Inside-R347/Signal.lean#L42) | — | — |

## Inside-R347.Stop

[Open `papers/relay-2026-12-29/Inside-R347/Stop.lean`](../papers/relay-2026-12-29/Inside-R347/Stop.lean) · 243 lines · [Study](../papers/relay-2026-12-29/Inside-R347/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R347/Stop-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Stop347.append`](../papers/relay-2026-12-29/Inside-R347/Stop.lean#L29) | — | — |
| [`Stop347.occurs`](../papers/relay-2026-12-29/Inside-R347/Stop.lean#L32) | — | — |
| [`Stop347.advance`](../papers/relay-2026-12-29/Inside-R347/Stop.lean#L35) | — | — |
| [`Stop347.padding`](../papers/relay-2026-12-29/Inside-R347/Stop.lean#L46) | — | — |
| [`Stop347.nested`](../papers/relay-2026-12-29/Inside-R347/Stop.lean#L49) | — | — |
| [`Stop347.through`](../papers/relay-2026-12-29/Inside-R347/Stop.lean#L56) | — | — |
| [`Stop347.all_words`](../papers/relay-2026-12-29/Inside-R347/Stop.lean#L66) | — | — |
| [`Stop347.stable`](../papers/relay-2026-12-29/Inside-R347/Stop.lean#L74) | — | — |
| [`Stop347.plateau`](../papers/relay-2026-12-29/Inside-R347/Stop.lean#L81) | — | — |
| [`Stop347.coupled`](../papers/relay-2026-12-29/Inside-R347/Stop.lean#L101) | — | — |
| [`Stop347.first_image`](../papers/relay-2026-12-29/Inside-R347/Stop.lean#L107) | — | — |
| [`Stop347.gram_span`](../papers/relay-2026-12-29/Inside-R347/Stop.lean#L119) | — | — |
| [`Stop347.unique_pair`](../papers/relay-2026-12-29/Inside-R347/Stop.lean#L136) | — | — |
| [`Stop347.jointly_idle`](../papers/relay-2026-12-29/Inside-R347/Stop.lean#L147) | — | — |
| [`Stop347.joint_plateau`](../papers/relay-2026-12-29/Inside-R347/Stop.lean#L153) | If the first span is stationary across this step, a second model matching this one Gram matrix cannot gain a new direction there. | — |
| [`Stop347.predictive`](../papers/relay-2026-12-29/Inside-R347/Stop.lean#L168) | Exact equality of a single finite Gram suffices for all overlaps, including comparisons of words of different lengths. | — |
| [`Stop347.stopping_rule`](../papers/relay-2026-12-29/Inside-R347/Stop.lean#L178) | — | — |
| [`Stop347.intertwiner`](../papers/relay-2026-12-29/Inside-R347/Stop.lean#L187) | The joint span is the graph of a linear isometry into the other model. It transports every word and intertwines all allowed actions. No fixed choice of coordinates in either model is assumed. | — |

## Inside-R348.Algebra

[Open `papers/relay-2026-12-29/Inside-R348/Algebra.lean`](../papers/relay-2026-12-29/Inside-R348/Algebra.lean) · 233 lines · [Study](../papers/relay-2026-12-29/Inside-R348/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R348/Algebra-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Algebra348.tick`](../papers/relay-2026-12-29/Inside-R348/Algebra.lean#L40) | — | — |
| [`Algebra348.ticks`](../papers/relay-2026-12-29/Inside-R348/Algebra.lean#L44) | — | — |
| [`Algebra348.right_control`](../papers/relay-2026-12-29/Inside-R348/Algebra.lean#L49) | — | — |
| [`Algebra348.control`](../papers/relay-2026-12-29/Inside-R348/Algebra.lean#L53) | — | — |
| [`Algebra348.translated_control`](../papers/relay-2026-12-29/Inside-R348/Algebra.lean#L56) | — | — |
| [`Algebra348.right_translate`](../papers/relay-2026-12-29/Inside-R348/Algebra.lean#L60) | — | — |
| [`Algebra348.right_generated`](../papers/relay-2026-12-29/Inside-R348/Algebra.lean#L70) | Only the right factor needs to be generated. | — |
| [`Algebra348.multiplicative`](../papers/relay-2026-12-29/Inside-R348/Algebra.lean#L91) | — | — |
| [`Algebra348.algebra_equivalence`](../papers/relay-2026-12-29/Inside-R348/Algebra.lean#L95) | — | — |
| [`Algebra348.unique`](../papers/relay-2026-12-29/Inside-R348/Algebra.lean#L100) | — | — |
| [`Algebra348.onto_of_target`](../papers/relay-2026-12-29/Inside-R348/Algebra.lean#L114) | If the translated target controls generate, a unital linear intertwiner already has full range. Injectivity is a separate question. | — |
| [`Algebra348.target_generated`](../papers/relay-2026-12-29/Inside-R348/Algebra.lean#L133) | — | — |
| [`Algebra348.tick_star`](../papers/relay-2026-12-29/Inside-R348/Algebra.lean#L159) | — | — |
| [`Algebra348.star_preserved`](../papers/relay-2026-12-29/Inside-R348/Algebra.lean#L168) | — | — |
| [`Algebra348.adjoint_labels`](../papers/relay-2026-12-29/Inside-R348/Algebra.lean#L182) | — | — |
| [`Algebra348.unitary_adjoint`](../papers/relay-2026-12-29/Inside-R348/Algebra.lean#L191) | For unitary controls the adjoint matching comes for free. Only the indicated one-sided equations in the two algebras are needed. | — |
| [`Algebra348.star_equivalence`](../papers/relay-2026-12-29/Inside-R348/Algebra.lean#L200) | — | — |
| [`Algebra348.unitary_equivalence`](../papers/relay-2026-12-29/Inside-R348/Algebra.lean#L207) | — | — |

## Inside-R348.Return

[Open `papers/relay-2026-12-29/Inside-R348/Return.lean`](../papers/relay-2026-12-29/Inside-R348/Return.lean) · 315 lines · [Study](../papers/relay-2026-12-29/Inside-R348/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R348/Return-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Return348.separate`](../papers/relay-2026-12-29/Inside-R348/Return.lean#L35) | — | — |
| [`Return348.measured_plateau`](../papers/relay-2026-12-29/Inside-R348/Return.lean#L52) | — | — |
| [`Return348.plateau_measured`](../papers/relay-2026-12-29/Inside-R348/Return.lean#L76) | — | — |
| [`Return348.time_bound`](../papers/relay-2026-12-29/Inside-R348/Return.lean#L94) | — | — |
| [`Return348.pairing`](../papers/relay-2026-12-29/Inside-R348/Return.lean#L133) | — | — |
| [`Return348.image`](../papers/relay-2026-12-29/Inside-R348/Return.lean#L152) | — | — |
| [`Return348.law_data`](../papers/relay-2026-12-29/Inside-R348/Return.lean#L162) | — | — |
| [`Return348.one_law_forecast`](../papers/relay-2026-12-29/Inside-R348/Return.lean#L179) | Two systems obeying the one law agree on every rotating-frame comparison if a single finite table agrees and its final-idle columns span. | — |
| [`Return348.strip`](../papers/relay-2026-12-29/Inside-R348/Return.lean#L203) | — | — |
| [`Return348.power_cancel`](../papers/relay-2026-12-29/Inside-R348/Return.lean#L214) | — | — |
| [`Return348.tick_cancel`](../papers/relay-2026-12-29/Inside-R348/Return.lean#L221) | — | — |
| [`Return348.equal_ready`](../papers/relay-2026-12-29/Inside-R348/Return.lean#L227) | — | — |
| [`Return348.deadline`](../papers/relay-2026-12-29/Inside-R348/Return.lean#L245) | — | — |
| [`Return348.one_law_records`](../papers/relay-2026-12-29/Inside-R348/Return.lean#L264) | Directly on the original return tables. Only the supplied tick is reversible. No faithfulness, dimension or subsystem is separately supplied. | — |
| [`Return348.finite_observer`](../papers/relay-2026-12-29/Inside-R348/Return.lean#L284) | A single finite observation certificate with a uniform conclusion against every one-law rival with the same labelled interface. | — |

## Inside-R349.Contact

[Open `papers/relay-2026-12-29/Inside-R349/Contact.lean`](../papers/relay-2026-12-29/Inside-R349/Contact.lean) · 375 lines · [Study](../papers/relay-2026-12-29/Inside-R349/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R349/Contact-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Contact349.act`](../papers/relay-2026-12-29/Inside-R349/Contact.lean#L20) | — | — |
| [`Contact349.seed`](../papers/relay-2026-12-29/Inside-R349/Contact.lean#L34) | — | — |
| [`Contact349.preserved`](../papers/relay-2026-12-29/Inside-R349/Contact.lean#L38) | — | — |
| [`Contact349.invariant`](../papers/relay-2026-12-29/Inside-R349/Contact.lean#L49) | — | — |
| [`Contact349.baseline`](../papers/relay-2026-12-29/Inside-R349/Contact.lean#L65) | — | — |
| [`Contact349.column`](../papers/relay-2026-12-29/Inside-R349/Contact.lean#L68) | — | — |
| [`Contact349.row`](../papers/relay-2026-12-29/Inside-R349/Contact.lean#L92) | — | — |
| [`Contact349.all_pairs`](../papers/relay-2026-12-29/Inside-R349/Contact.lean#L117) | — | — |
| [`Contact349.full_iff`](../papers/relay-2026-12-29/Inside-R349/Contact.lean#L125) | — | — |
| [`Contact349.residual`](../papers/relay-2026-12-29/Inside-R349/Contact.lean#L157) | — | — |
| [`Contact349.commutant_iff`](../papers/relay-2026-12-29/Inside-R349/Contact.lean#L173) | — | — |
| [`Contact349.relative_commutant`](../papers/relay-2026-12-29/Inside-R349/Contact.lean#L207) | — | — |
| [`Contact349.relative_iff`](../papers/relay-2026-12-29/Inside-R349/Contact.lean#L220) | — | — |
| [`Contact349.unique_to_scalar`](../papers/relay-2026-12-29/Inside-R349/Contact.lean#L226) | — | — |
| [`Contact349.common_phase`](../papers/relay-2026-12-29/Inside-R349/Contact.lean#L240) | — | — |
| [`Contact349.exchange_adjoint`](../papers/relay-2026-12-29/Inside-R349/Contact.lean#L258) | — | — |
| [`Contact349.exchange_reference`](../papers/relay-2026-12-29/Inside-R349/Contact.lean#L265) | — | — |
| [`Contact349.exchange_square`](../papers/relay-2026-12-29/Inside-R349/Contact.lean#L272) | — | — |
| [`Contact349.flip_adjoint`](../papers/relay-2026-12-29/Inside-R349/Contact.lean#L291) | — | — |
| [`Contact349.flip_square`](../papers/relay-2026-12-29/Inside-R349/Contact.lean#L299) | — | — |
| [`Contact349.phase_mem_iff`](../papers/relay-2026-12-29/Inside-R349/Contact.lean#L307) | — | — |
| [`Contact349.swaps_eq`](../papers/relay-2026-12-29/Inside-R349/Contact.lean#L321) | — | — |

## Inside-R349.Counts

[Open `papers/relay-2026-12-29/Inside-R349/Counts.lean`](../papers/relay-2026-12-29/Inside-R349/Counts.lean) · 203 lines · [Study](../papers/relay-2026-12-29/Inside-R349/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R349/Counts-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Counts349.count_zero`](../papers/relay-2026-12-29/Inside-R349/Counts.lean#L29) | — | — |
| [`Counts349.count_mul`](../papers/relay-2026-12-29/Inside-R349/Counts.lean#L32) | — | — |
| [`Counts349.recover`](../papers/relay-2026-12-29/Inside-R349/Counts.lean#L36) | — | — |
| [`Counts349.line_pair`](../papers/relay-2026-12-29/Inside-R349/Counts.lean#L45) | — | — |
| [`Counts349.common_tag`](../papers/relay-2026-12-29/Inside-R349/Counts.lean#L63) | — | — |
| [`Counts349.join_pair`](../papers/relay-2026-12-29/Inside-R349/Counts.lean#L89) | — | — |
| [`Counts349.edge`](../papers/relay-2026-12-29/Inside-R349/Counts.lean#L105) | — | — |
| [`Counts349.connected`](../papers/relay-2026-12-29/Inside-R349/Counts.lean#L118) | — | — |
| [`Counts349.split`](../papers/relay-2026-12-29/Inside-R349/Counts.lean#L165) | — | — |
| [`Counts349.cuts_reading`](../papers/relay-2026-12-29/Inside-R349/Counts.lean#L172) | — | — |
| [`Counts349.counts_determine_overlaps`](../papers/relay-2026-12-29/Inside-R349/Counts.lean#L183) | — | — |

## Inside-R349.Moment

[Open `papers/relay-2026-12-29/Inside-R349/Moment.lean`](../papers/relay-2026-12-29/Inside-R349/Moment.lean) · 174 lines · [Study](../papers/relay-2026-12-29/Inside-R349/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R349/Moment-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Moment349.plain`](../papers/relay-2026-12-29/Inside-R349/Moment.lean#L19) | — | — |
| [`Moment349.multiply`](../papers/relay-2026-12-29/Inside-R349/Moment.lean#L24) | — | — |
| [`Moment349.raised`](../papers/relay-2026-12-29/Inside-R349/Moment.lean#L43) | — | — |
| [`Moment349.products`](../papers/relay-2026-12-29/Inside-R349/Moment.lean#L53) | — | — |
| [`Moment349.equal_norm`](../papers/relay-2026-12-29/Inside-R349/Moment.lean#L67) | — | — |
| [`Moment349.ratio`](../papers/relay-2026-12-29/Inside-R349/Moment.lean#L74) | — | — |
| [`Moment349.pair`](../papers/relay-2026-12-29/Inside-R349/Moment.lean#L86) | — | — |
| [`Moment349.align`](../papers/relay-2026-12-29/Inside-R349/Moment.lean#L109) | — | — |
| [`Moment349.budget`](../papers/relay-2026-12-29/Inside-R349/Moment.lean#L145) | — | — |
| [`Moment349.common_phase`](../papers/relay-2026-12-29/Inside-R349/Moment.lean#L158) | — | — |

## Inside-R349.Phases

[Open `papers/relay-2026-12-29/Inside-R349/Phases.lean`](../papers/relay-2026-12-29/Inside-R349/Phases.lean) · 141 lines · [Study](../papers/relay-2026-12-29/Inside-R349/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R349/Phases-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Phases349.bezout`](../papers/relay-2026-12-29/Inside-R349/Phases.lean#L18) | — | — |
| [`Phases349.div_chain`](../papers/relay-2026-12-29/Inside-R349/Phases.lean#L39) | — | — |
| [`Phases349.powers_sum`](../papers/relay-2026-12-29/Inside-R349/Phases.lean#L44) | — | — |
| [`Phases349.normalized_sum`](../papers/relay-2026-12-29/Inside-R349/Phases.lean#L53) | — | — |
| [`Phases349.assemble`](../papers/relay-2026-12-29/Inside-R349/Phases.lean#L62) | — | — |
| [`Phases349.match_phases`](../papers/relay-2026-12-29/Inside-R349/Phases.lean#L80) | — | — |
| [`Phases349.match_iff`](../papers/relay-2026-12-29/Inside-R349/Phases.lean#L100) | — | — |
| [`Phases349.same_powers`](../papers/relay-2026-12-29/Inside-R349/Phases.lean#L115) | The undetectable freedom is equality at the common gcd, including when the support consists of only one frequency. | — |

## Inside-R349.Port

[Open `papers/relay-2026-12-29/Inside-R349/Port.lean`](../papers/relay-2026-12-29/Inside-R349/Port.lean) · 124 lines · [Study](../papers/relay-2026-12-29/Inside-R349/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R349/Port-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Port349.expand`](../papers/relay-2026-12-29/Inside-R349/Port.lean#L10) | — | — |
| [`Port349.transfer`](../papers/relay-2026-12-29/Inside-R349/Port.lean#L17) | — | — |
| [`Port349.idle_run`](../papers/relay-2026-12-29/Inside-R349/Port.lean#L49) | — | — |
| [`Port349.first`](../papers/relay-2026-12-29/Inside-R349/Port.lean#L57) | — | — |
| [`Port349.scale`](../papers/relay-2026-12-29/Inside-R349/Port.lean#L63) | — | — |
| [`Port349.scaled`](../papers/relay-2026-12-29/Inside-R349/Port.lean#L71) | — | — |
| [`Port349.predict`](../papers/relay-2026-12-29/Inside-R349/Port.lean#L79) | Two isometric models of any dimensions with the same exact three-setting probabilities through max(n,n(n−1)) ticks, and a dependence at n in the first model, give identical probabilities for every subsequent program. | — |

## Inside-R349.Ready

[Open `papers/relay-2026-12-29/Inside-R349/Ready.lean`](../papers/relay-2026-12-29/Inside-R349/Ready.lean) · 40 lines · [Study](../papers/relay-2026-12-29/Inside-R349/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R349/Ready-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Ready349.probability`](../papers/relay-2026-12-29/Inside-R349/Ready.lean#L14) | — | — |
| [`Ready349.orthogonal`](../papers/relay-2026-12-29/Inside-R349/Ready.lean#L23) | — | — |
| [`Ready349.reset_iff`](../papers/relay-2026-12-29/Inside-R349/Ready.lean#L30) | — | — |

## Inside-R349.Span

[Open `papers/relay-2026-12-29/Inside-R349/Span.lean`](../papers/relay-2026-12-29/Inside-R349/Span.lean) · 166 lines · [Study](../papers/relay-2026-12-29/Inside-R349/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R349/Span-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Span349.all_iterates`](../papers/relay-2026-12-29/Inside-R349/Span.lean#L28) | Any dependence suffices, including the first one. | — |
| [`Span349.shifted`](../papers/relay-2026-12-29/Inside-R349/Span.lean#L48) | Every exact dependence propagates with the same coefficients. | — |
| [`Span349.column_iff`](../papers/relay-2026-12-29/Inside-R349/Span.lean#L69) | Test a vector relation using only the observed Gram block. The last row prevents accepting a projection with nonzero residual. | — |
| [`Span349.extrapolate`](../papers/relay-2026-12-29/Inside-R349/Span.lean#L93) | The observed return sequence obeys the same linear recurrence. | — |
| [`Span349.rows`](../papers/relay-2026-12-29/Inside-R349/Span.lean#L101) | Matching first entries propagate down a common recurrence. | — |
| [`Span349.flip`](../papers/relay-2026-12-29/Inside-R349/Span.lean#L114) | — | — |
| [`Span349.predictive`](../papers/relay-2026-12-29/Inside-R349/Span.lean#L120) | Identical finite Grams and a dependence in just one model force the same infinite Gram. The two models need not have the same dimension. | — |
| [`Span349.moments`](../papers/relay-2026-12-29/Inside-R349/Span.lean#L134) | For isometric steps only the first row of the finite Gram is needed. | — |

## Inside-R350.Echo

[Open `papers/relay-2026-12-29/Inside-R350/Echo.lean`](../papers/relay-2026-12-29/Inside-R350/Echo.lean) · 100 lines · [Study](../papers/relay-2026-12-29/Inside-R350/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R350/Echo-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Echo350.invol`](../papers/relay-2026-12-29/Inside-R350/Echo.lean#L17) | — | — |
| [`Echo350.undo`](../papers/relay-2026-12-29/Inside-R350/Echo.lean#L22) | — | — |
| [`Echo350.compressed`](../papers/relay-2026-12-29/Inside-R350/Echo.lean#L30) | — | — |
| [`Echo350.marked`](../papers/relay-2026-12-29/Inside-R350/Echo.lean#L51) | — | — |
| [`Echo350.mixer`](../papers/relay-2026-12-29/Inside-R350/Echo.lean#L56) | — | — |
| [`Echo350.plus_minus`](../papers/relay-2026-12-29/Inside-R350/Echo.lean#L68) | — | — |
| [`Echo350.read_tree`](../papers/relay-2026-12-29/Inside-R350/Echo.lean#L74) | — | — |
| [`Echo350.from_incidence`](../papers/relay-2026-12-29/Inside-R350/Echo.lean#L82) | — | — |

## Inside-R351.Clock

[Open `papers/relay-2026-12-29/Inside-R351/Clock.lean`](../papers/relay-2026-12-29/Inside-R351/Clock.lean) · 242 lines · [Study](../papers/relay-2026-12-29/Inside-R351/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R351/Clock-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Clock351.W_apply`](../papers/relay-2026-12-29/Inside-R351/Clock.lean#L19) | — | — |
| [`Clock351.A_apply`](../papers/relay-2026-12-29/Inside-R351/Clock.lean#L21) | — | — |
| [`Clock351.quarter`](../papers/relay-2026-12-29/Inside-R351/Clock.lean#L23) | — | — |
| [`Clock351.square`](../papers/relay-2026-12-29/Inside-R351/Clock.lean#L32) | — | — |
| [`Clock351.fourth`](../papers/relay-2026-12-29/Inside-R351/Clock.lean#L37) | — | — |
| [`Clock351.symmetric`](../papers/relay-2026-12-29/Inside-R351/Clock.lean#L44) | The quarter-clock relation rules out a -1 mode of Q. Fourth order alone would not suffice. Conjugation by J F transports it to W. | — |
| [`Clock351.third_return`](../papers/relay-2026-12-29/Inside-R351/Clock.lean#L53) | — | — |
| [`Clock351.outside`](../papers/relay-2026-12-29/Inside-R351/Clock.lean#L65) | — | — |
| [`Clock351.inside`](../papers/relay-2026-12-29/Inside-R351/Clock.lean#L68) | — | — |
| [`Clock351.P_zero`](../papers/relay-2026-12-29/Inside-R351/Clock.lean#L95) | — | — |
| [`Clock351.label0`](../papers/relay-2026-12-29/Inside-R351/Clock.lean#L98) | — | — |
| [`Clock351.label1`](../papers/relay-2026-12-29/Inside-R351/Clock.lean#L104) | — | — |
| [`Clock351.label2`](../papers/relay-2026-12-29/Inside-R351/Clock.lean#L111) | — | — |
| [`Clock351.path`](../papers/relay-2026-12-29/Inside-R351/Clock.lean#L118) | — | — |
| [`Clock351.star`](../papers/relay-2026-12-29/Inside-R351/Clock.lean#L125) | — | — |
| [`Clock351.triangle`](../papers/relay-2026-12-29/Inside-R351/Clock.lean#L136) | — | — |
| [`Clock351.split_bound`](../papers/relay-2026-12-29/Inside-R351/Clock.lean#L150) | Arithmetic only. The split-time restrictions require separate justification for the particular allowed gates and decision procedures under study. | — |
| [`Clock351.shift`](../papers/relay-2026-12-29/Inside-R351/Clock.lean#L154) | — | — |
| [`Clock351.marked`](../papers/relay-2026-12-29/Inside-R351/Clock.lean#L160) | Only the return port e and the two sites f,g where the signs are changed enter. The incidence inner products are a,b,d in the half-period convention. | — |
| [`Clock351.flip_twice`](../papers/relay-2026-12-29/Inside-R351/Clock.lean#L179) | — | — |
| [`Clock351.classify`](../papers/relay-2026-12-29/Inside-R351/Clock.lean#L200) | Every allowed incidence product gives the corresponding output, with the signal exactly restored. Paths, stars and triangles have products 0,1,-1. | — |

## Inside-R351.Embed

[Open `papers/relay-2026-12-29/Inside-R351/Embed.lean`](../papers/relay-2026-12-29/Inside-R351/Embed.lean) · 220 lines · [Study](../papers/relay-2026-12-29/Inside-R351/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R351/Embed-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Embed351.intertwine`](../papers/relay-2026-12-29/Inside-R351/Embed.lean#L35) | — | — |
| [`Embed351.powers`](../papers/relay-2026-12-29/Inside-R351/Embed.lean#L44) | — | — |
| [`Embed351.polynomial`](../papers/relay-2026-12-29/Inside-R351/Embed.lean#L55) | — | — |
| [`Embed351.endpoint`](../papers/relay-2026-12-29/Inside-R351/Embed.lean#L59) | — | — |
| [`Embed351.column`](../papers/relay-2026-12-29/Inside-R351/Embed.lean#L75) | — | — |
| [`Embed351.reassemble`](../papers/relay-2026-12-29/Inside-R351/Embed.lean#L79) | — | — |
| [`Embed351.arbitrary_map`](../papers/relay-2026-12-29/Inside-R351/Embed.lean#L88) | — | — |
| [`Embed351.certify`](../papers/relay-2026-12-29/Inside-R351/Embed.lean#L110) | — | — |
| [`Embed351.path17`](../papers/relay-2026-12-29/Inside-R351/Embed.lean#L116) | — | — |
| [`Embed351.terminal`](../papers/relay-2026-12-29/Inside-R351/Embed.lean#L120) | — | — |
| [`Embed351.above`](../papers/relay-2026-12-29/Inside-R351/Embed.lean#L129) | A local stencil cannot move a nonzero coefficient by more than one site. | — |
| [`Embed351.wavefront`](../papers/relay-2026-12-29/Inside-R351/Embed.lean#L145) | — | — |
| [`Embed351.first_power`](../papers/relay-2026-12-29/Inside-R351/Embed.lean#L167) | This is a statement about matrix powers, not a delay in continuous time. | — |
| [`Embed351.series`](../papers/relay-2026-12-29/Inside-R351/Embed.lean#L185) | Convergence is required only on the small path. Applying the inclusion term by term transports the series to the corresponding graph state. | — |
| [`Embed351.terminal_series`](../papers/relay-2026-12-29/Inside-R351/Embed.lean#L194) | — | — |

## Inside-R351.Error

[Open `papers/relay-2026-12-29/Inside-R351/Error.lean`](../papers/relay-2026-12-29/Inside-R351/Error.lean) · 427 lines · [Study](../papers/relay-2026-12-29/Inside-R351/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R351/Error-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Error351.hybrid`](../papers/relay-2026-12-29/Inside-R351/Error.lean#L25) | Only the error on the ideal trajectory enters. The noisy map is nonexpansive. The supplied error bounds need hold only through the specified horizon. | — |
| [`Error351.record`](../papers/relay-2026-12-29/Inside-R351/Error.lean#L40) | Read out a forbidden subspace at the end. No independence assumption. | — |
| [`Error351.both_records`](../papers/relay-2026-12-29/Inside-R351/Error.lean#L53) | R350 has 2 records × forward and inverse × 3 words × 2 mixer occurrences. Absorb fixed isometries between occurrences into the corresponding stages. | — |
| [`Error351.power_gap`](../papers/relay-2026-12-29/Inside-R351/Error.lean#L70) | The norm gap for two points on the unit circle grows at most linearly under taking a power. | — |
| [`Error351.circle_sum`](../papers/relay-2026-12-29/Inside-R351/Error.lean#L82) | — | — |
| [`Error351.cubic`](../papers/relay-2026-12-29/Inside-R351/Error.lean#L88) | — | — |
| [`Error351.sixth`](../papers/relay-2026-12-29/Inside-R351/Error.lean#L98) | — | — |
| [`Error351.binary`](../papers/relay-2026-12-29/Inside-R351/Error.lean#L104) | — | — |
| [`Error351.lengths_unit`](../papers/relay-2026-12-29/Inside-R351/Error.lean#L138) | — | — |
| [`Error351.recover`](../papers/relay-2026-12-29/Inside-R351/Error.lean#L146) | — | — |
| [`Error351.lengths_gap`](../papers/relay-2026-12-29/Inside-R351/Error.lean#L153) | — | — |
| [`Error351.launch`](../papers/relay-2026-12-29/Inside-R351/Error.lean#L170) | The real return amplitude is the one used by the sign-reflection cubic when A is an involution and the preparation is undone by its actual inverse. The bound compares launch states only. No operator norm estimate on the mixer. | — |
| [`Error351.residual`](../papers/relay-2026-12-29/Inside-R351/Error.lean#L190) | — | — |
| [`Error351.joint`](../papers/relay-2026-12-29/Inside-R351/Error.lean#L199) | Both answers right AND the signal restored. Conditioning on a correct first answer need not leave the original launch state for the second question. | — |
| [`Error351.two_launch`](../papers/relay-2026-12-29/Inside-R351/Error.lean#L222) | One imperfect prepared ray for both comparisons. Each physical test must realize the stated return statistic, including exact reversal of its actual operations. No condition is imposed on the mixer on other vectors. | — |
| [`Error351.ray_proj`](../papers/relay-2026-12-29/Inside-R351/Error.lean#L256) | — | — |
| [`Error351.off_proj`](../papers/relay-2026-12-29/Inside-R351/Error.lean#L266) | — | — |
| [`Error351.mirror_rev`](../papers/relay-2026-12-29/Inside-R351/Error.lean#L279) | — | — |
| [`Error351.through_rev`](../papers/relay-2026-12-29/Inside-R351/Error.lean#L291) | — | — |
| [`Error351.through_proj`](../papers/relay-2026-12-29/Inside-R351/Error.lean#L299) | — | — |
| [`Error351.preserves`](../papers/relay-2026-12-29/Inside-R351/Error.lean#L307) | — | — |
| [`Error351.self_adjoint`](../papers/relay-2026-12-29/Inside-R351/Error.lean#L316) | — | — |
| [`Error351.reflect_rev`](../papers/relay-2026-12-29/Inside-R351/Error.lean#L322) | — | — |
| [`Error351.amplitude`](../papers/relay-2026-12-29/Inside-R351/Error.lean#L328) | — | — |
| [`Error351.yes_proj`](../papers/relay-2026-12-29/Inside-R351/Error.lean#L350) | — | — |
| [`Error351.yes_prob`](../papers/relay-2026-12-29/Inside-R351/Error.lean#L353) | — | — |
| [`Error351.captured`](../papers/relay-2026-12-29/Inside-R351/Error.lean#L365) | — | — |
| [`Error351.echo_pair`](../papers/relay-2026-12-29/Inside-R351/Error.lean#L386) | After copying both answers and undoing each echo in the actual mixer's frame, failure includes wrong records OR failure to reset the signal. Neither commutation of A and B nor uniform mixer control is required. | — |

## Inside-R351.Pointer

[Open `papers/relay-2026-12-29/Inside-R351/Pointer.lean`](../papers/relay-2026-12-29/Inside-R351/Pointer.lean) · 102 lines · [Study](../papers/relay-2026-12-29/Inside-R351/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R351/Pointer-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Pointer351.propagate`](../papers/relay-2026-12-29/Inside-R351/Pointer.lean#L21) | Each coherent or recorded operation intertwines signed coordinates. The output index may include an outcome label. | — |
| [`Pointer351.event`](../papers/relay-2026-12-29/Inside-R351/Pointer.lean#L30) | The two accumulated sign factors cancel in a squared norm. | — |
| [`Pointer351.overlap`](../papers/relay-2026-12-29/Inside-R351/Pointer.lean#L41) | x is the star state, u its conjugate, y the triangle state. A signed cross overlap cannot vanish if the squared norm is one. | — |
| [`Pointer351.error_floor`](../papers/relay-2026-12-29/Inside-R351/Pointer.lean#L55) | The signed overlap is bounded above by u + v where u and v are the square roots of the two conditional error probabilities. | — |
| [`Pointer351.common_loss`](../papers/relay-2026-12-29/Inside-R351/Pointer.lean#L61) | — | — |
| [`Pointer351.opposite_zeros`](../papers/relay-2026-12-29/Inside-R351/Pointer.lean#L66) | — | — |
| [`Pointer351.paired`](../papers/relay-2026-12-29/Inside-R351/Pointer.lean#L75) | Inconclusive, two agreements, and failed restoration. | — |
| [`Pointer351.expected`](../papers/relay-2026-12-29/Inside-R351/Pointer.lean#L81) | r is the number of additional 24-tick pairs expected from a failed restoration. a and b start at the active and inactive test, respectively. Only the exact first-step equations are used here. | — |
| [`Pointer351.survives`](../papers/relay-2026-12-29/Inside-R351/Pointer.lean#L90) | A finite deadline always retains a positive probability of no evidence. | — |

## Inside-R352.Block

[Open `papers/relay-2026-12-29/Inside-R352/Block.lean`](../papers/relay-2026-12-29/Inside-R352/Block.lean) · 283 lines · [Study](../papers/relay-2026-12-29/Inside-R352/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R352/Block-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Block352.cost_zero`](../papers/relay-2026-12-29/Inside-R352/Block.lean#L25) | — | — |
| [`Block352.baseline`](../papers/relay-2026-12-29/Inside-R352/Block.lean#L29) | — | — |
| [`Block352.total`](../papers/relay-2026-12-29/Inside-R352/Block.lean#L34) | — | — |
| [`Block352.balance`](../papers/relay-2026-12-29/Inside-R352/Block.lean#L45) | The weighted residual at the baseline is essential if its test has not yet passed. A vanishing difference alone can conceal two nonzero costs. | — |
| [`Block352.certificate`](../papers/relay-2026-12-29/Inside-R352/Block.lean#L54) | — | — |
| [`Block352.single_le`](../papers/relay-2026-12-29/Inside-R352/Block.lean#L77) | — | — |
| [`Block352.budget`](../papers/relay-2026-12-29/Inside-R352/Block.lean#L80) | — | — |
| [`Block352.identity`](../papers/relay-2026-12-29/Inside-R352/Block.lean#L102) | — | — |
| [`Block352.energy_gap`](../papers/relay-2026-12-29/Inside-R352/Block.lean#L110) | — | — |
| [`Block352.equal_energy`](../papers/relay-2026-12-29/Inside-R352/Block.lean#L118) | — | — |
| [`Block352.energy_bound`](../papers/relay-2026-12-29/Inside-R352/Block.lean#L125) | — | — |
| [`Block352.pythagoras`](../papers/relay-2026-12-29/Inside-R352/Block.lean#L141) | — | — |
| [`Block352.components`](../papers/relay-2026-12-29/Inside-R352/Block.lean#L150) | — | — |
| [`Block352.gram_sym`](../papers/relay-2026-12-29/Inside-R352/Block.lean#L184) | — | — |
| [`Block352.away`](../papers/relay-2026-12-29/Inside-R352/Block.lean#L195) | — | — |
| [`Block352.decomposition`](../papers/relay-2026-12-29/Inside-R352/Block.lean#L207) | — | — |
| [`Block352.block`](../papers/relay-2026-12-29/Inside-R352/Block.lean#L217) | — | — |
| [`Block352.orthogonal`](../papers/relay-2026-12-29/Inside-R352/Block.lean#L224) | — | — |
| [`Block352.coupled`](../papers/relay-2026-12-29/Inside-R352/Block.lean#L228) | — | — |
| [`Block352.lock`](../papers/relay-2026-12-29/Inside-R352/Block.lean#L249) | One baseline equality and one equality for each tested setting force a common energy on every overlapping pair. | — |

## Inside-R352.Frame

[Open `papers/relay-2026-12-29/Inside-R352/Frame.lean`](../papers/relay-2026-12-29/Inside-R352/Frame.lean) · 325 lines · [Study](../papers/relay-2026-12-29/Inside-R352/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R352/Frame-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Frame352.collinear`](../papers/relay-2026-12-29/Inside-R352/Frame.lean#L24) | — | — |
| [`Frame352.phase`](../papers/relay-2026-12-29/Inside-R352/Frame.lean#L39) | — | — |
| [`Frame352.read_synth`](../papers/relay-2026-12-29/Inside-R352/Frame.lean#L64) | — | — |
| [`Frame352.independent`](../papers/relay-2026-12-29/Inside-R352/Frame.lean#L74) | — | — |
| [`Frame352.resolution`](../papers/relay-2026-12-29/Inside-R352/Frame.lean#L77) | — | — |
| [`Frame352.exhausted`](../papers/relay-2026-12-29/Inside-R352/Frame.lean#L92) | — | — |
| [`Frame352.scale`](../papers/relay-2026-12-29/Inside-R352/Frame.lean#L101) | — | — |
| [`Frame352.output`](../papers/relay-2026-12-29/Inside-R352/Frame.lean#L105) | — | — |
| [`Frame352.lock`](../papers/relay-2026-12-29/Inside-R352/Frame.lean#L115) | No specific reference amplitude is needed, only nonzero support. The target outputs need only be linearly independent. | — |
| [`Frame352.combine`](../papers/relay-2026-12-29/Inside-R352/Frame.lean#L147) | — | — |
| [`Frame352.read_gate`](../papers/relay-2026-12-29/Inside-R352/Frame.lean#L161) | The chosen signed real model columns and extra output have unit length. A is the physical gate. O is the complex extension of the target gate. Equality of all axis and pair probabilities for the listed inputs implies equality… | — |
| [`Frame352.certain`](../papers/relay-2026-12-29/Inside-R352/Frame.lean#L199) | — | — |
| [`Frame352.axes`](../papers/relay-2026-12-29/Inside-R352/Frame.lean#L209) | — | — |
| [`Frame352.rephase`](../papers/relay-2026-12-29/Inside-R352/Frame.lean#L219) | If each axis occurs equally often, its otherwise arbitrary phase can make the extra preparation the uniform sum. β = 1/√n in the paper. | — |
| [`Frame352.pair`](../papers/relay-2026-12-29/Inside-R352/Frame.lean#L244) | The two half-intensities use the whole norm. The extra prepared state then fixes their relative phase by equality in the parallelogram law. | — |
| [`Frame352.phase_free`](../papers/relay-2026-12-29/Inside-R352/Frame.lean#L293) | — | — |
| [`Frame352.pair_probability`](../papers/relay-2026-12-29/Inside-R352/Frame.lean#L297) | — | — |

## Inside-R352.Join

[Open `papers/relay-2026-12-29/Inside-R352/Join.lean`](../papers/relay-2026-12-29/Inside-R352/Join.lean) · 192 lines · [Study](../papers/relay-2026-12-29/Inside-R352/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R352/Join-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Join352.real_rot`](../papers/relay-2026-12-29/Inside-R352/Join.lean#L29) | — | — |
| [`Join352.probe_real`](../papers/relay-2026-12-29/Inside-R352/Join.lean#L32) | — | — |
| [`Join352.probe_unit`](../papers/relay-2026-12-29/Inside-R352/Join.lean#L37) | — | — |
| [`Join352.image_real`](../papers/relay-2026-12-29/Inside-R352/Join.lean#L42) | — | — |
| [`Join352.image_unit`](../papers/relay-2026-12-29/Inside-R352/Join.lean#L52) | — | — |
| [`Join352.ray`](../papers/relay-2026-12-29/Inside-R352/Join.lean#L63) | — | — |
| [`Join352.compressed`](../papers/relay-2026-12-29/Inside-R352/Join.lean#L72) | The extra, uniform ray fixes the phases left undetermined by the axes. | — |
| [`Join352.no_leak`](../papers/relay-2026-12-29/Inside-R352/Join.lean#L98) | A unitary compression of an isometric output leaves no hidden component. | — |
| [`Join352.recover`](../papers/relay-2026-12-29/Inside-R352/Join.lean#L116) | — | — |
| [`Join352.propagate`](../papers/relay-2026-12-29/Inside-R352/Join.lean#L136) | — | — |
| [`Join352.common`](../papers/relay-2026-12-29/Inside-R352/Join.lean#L153) | — | — |
| [`Join352.first_exchange`](../papers/relay-2026-12-29/Inside-R352/Join.lean#L170) | Letter 1 is indexed by 0 in Lean. Two forward rotations transfer axis one to axis two with certainty, using only the two private test tables. | — |

## Inside-R352.Ports

[Open `papers/relay-2026-12-29/Inside-R352/Ports.lean`](../papers/relay-2026-12-29/Inside-R352/Ports.lean) · 89 lines · [Study](../papers/relay-2026-12-29/Inside-R352/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R352/Ports-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Ports352.rankOne`](../papers/relay-2026-12-29/Inside-R352/Ports.lean#L16) | — | — |
| [`Ports352.preserve`](../papers/relay-2026-12-29/Inside-R352/Ports.lean#L26) | — | — |
| [`Ports352.reading`](../papers/relay-2026-12-29/Inside-R352/Ports.lean#L38) | — | — |
| [`Ports352.exclusive`](../papers/relay-2026-12-29/Inside-R352/Ports.lean#L45) | — | — |
| [`Ports352.realize`](../papers/relay-2026-12-29/Inside-R352/Ports.lean#L50) | — | — |

## Inside-R352.Share

[Open `papers/relay-2026-12-29/Inside-R352/Share.lean`](../papers/relay-2026-12-29/Inside-R352/Share.lean) · 344 lines · [Study](../papers/relay-2026-12-29/Inside-R352/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R352/Share-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Share352.room`](../papers/relay-2026-12-29/Inside-R352/Share.lean#L26) | Orthogonal blocks of full column rank consume at least 2n dimensions. The second Gram need only be a nonzero multiple of the identity. | — |
| [`Share352.overlap`](../papers/relay-2026-12-29/Inside-R352/Share.lean#L42) | — | — |
| [`Share352.full_overlap`](../papers/relay-2026-12-29/Inside-R352/Share.lean#L49) | If C = T\*U and C\*C is scalar, either the embeddings already span the same subspace, or the two orthogonalized blocks need full room. | — |
| [`Share352.unit_iff`](../papers/relay-2026-12-29/Inside-R352/Share.lean#L76) | — | — |
| [`Share352.relative`](../papers/relay-2026-12-29/Inside-R352/Share.lean#L80) | — | — |
| [`Share352.intertwine`](../papers/relay-2026-12-29/Inside-R352/Share.lean#L85) | — | — |
| [`Share352.untwist`](../papers/relay-2026-12-29/Inside-R352/Share.lean#L102) | — | — |
| [`Share352.gram_commutes`](../papers/relay-2026-12-29/Inside-R352/Share.lean#L111) | — | — |
| [`Share352.invertible`](../papers/relay-2026-12-29/Inside-R352/Share.lean#L123) | — | — |
| [`Share352.trace_fix`](../papers/relay-2026-12-29/Inside-R352/Share.lean#L133) | — | — |
| [`Share352.common_gram`](../papers/relay-2026-12-29/Inside-R352/Share.lean#L152) | — | — |
| [`Share352.scalar_overlap`](../papers/relay-2026-12-29/Inside-R352/Share.lean#L158) | — | — |
| [`Share352.one_ray`](../papers/relay-2026-12-29/Inside-R352/Share.lean#L171) | The trace hypothesis is needed here for scalar uniqueness. Without it the common Gram still forces the subspaces to agree below 2n. | — |
| [`Share352.half`](../papers/relay-2026-12-29/Inside-R352/Share.lean#L213) | — | — |
| [`Share352.t_ne`](../papers/relay-2026-12-29/Inside-R352/Share.lean#L218) | — | — |
| [`Share352.real_t`](../papers/relay-2026-12-29/Inside-R352/Share.lean#L221) | — | — |
| [`Share352.unitary_rot`](../papers/relay-2026-12-29/Inside-R352/Share.lean#L224) | — | — |
| [`Share352.symmetric_part`](../papers/relay-2026-12-29/Inside-R352/Share.lean#L230) | — | — |
| [`Share352.trace_rot`](../papers/relay-2026-12-29/Inside-R352/Share.lean#L235) | — | — |
| [`Share352.separates`](../papers/relay-2026-12-29/Inside-R352/Share.lean#L244) | — | — |
| [`Share352.rot_scalar`](../papers/relay-2026-12-29/Inside-R352/Share.lean#L266) | — | — |
| [`Share352.four_axes`](../papers/relay-2026-12-29/Inside-R352/Share.lean#L312) | — | — |

## Inside-R352.Tangent

[Open `papers/relay-2026-12-29/Inside-R352/Tangent.lean`](../papers/relay-2026-12-29/Inside-R352/Tangent.lean) · 286 lines · [Study](../papers/relay-2026-12-29/Inside-R352/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R352/Tangent-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Tangent352.residual`](../papers/relay-2026-12-29/Inside-R352/Tangent.lean#L25) | For complex signals take the underlying real inner product. | — |
| [`Tangent352.positive`](../papers/relay-2026-12-29/Inside-R352/Tangent.lean#L31) | — | — |
| [`Tangent352.exact_test`](../papers/relay-2026-12-29/Inside-R352/Tangent.lean#L35) | — | — |
| [`Tangent352.score_error`](../papers/relay-2026-12-29/Inside-R352/Tangent.lean#L39) | — | — |
| [`Tangent352.robust`](../papers/relay-2026-12-29/Inside-R352/Tangent.lean#L55) | At any nonnegative candidate scale, even one fitted from noisy coefficients. | — |
| [`Tangent352.fit_eq`](../papers/relay-2026-12-29/Inside-R352/Tangent.lean#L66) | — | — |
| [`Tangent352.recover`](../papers/relay-2026-12-29/Inside-R352/Tangent.lean#L70) | — | — |
| [`Tangent352.fitted`](../papers/relay-2026-12-29/Inside-R352/Tangent.lean#L75) | — | — |
| [`Tangent352.saturation`](../papers/relay-2026-12-29/Inside-R352/Tangent.lean#L84) | — | — |
| [`Tangent352.root_error`](../papers/relay-2026-12-29/Inside-R352/Tangent.lean#L92) | — | — |
| [`Tangent352.fit_error`](../papers/relay-2026-12-29/Inside-R352/Tangent.lean#L103) | — | — |
| [`Tangent352.leading`](../papers/relay-2026-12-29/Inside-R352/Tangent.lean#L125) | — | — |
| [`Tangent352.one_step`](../papers/relay-2026-12-29/Inside-R352/Tangent.lean#L131) | — | — |
| [`Tangent352.two_steps`](../papers/relay-2026-12-29/Inside-R352/Tangent.lean#L139) | — | — |
| [`Tangent352.away_apply`](../papers/relay-2026-12-29/Inside-R352/Tangent.lean#L161) | — | — |
| [`Tangent352.blank`](../papers/relay-2026-12-29/Inside-R352/Tangent.lean#L163) | — | — |
| [`Tangent352.loss`](../papers/relay-2026-12-29/Inside-R352/Tangent.lean#L167) | — | — |
| [`Tangent352.phase`](../papers/relay-2026-12-29/Inside-R352/Tangent.lean#L176) | — | — |
| [`Tangent352.sequential`](../papers/relay-2026-12-29/Inside-R352/Tangent.lean#L179) | — | — |
| [`Tangent352.single`](../papers/relay-2026-12-29/Inside-R352/Tangent.lean#L193) | — | — |
| [`Tangent352.cross`](../papers/relay-2026-12-29/Inside-R352/Tangent.lean#L207) | Self-adjointness on the launch pair suffices. | — |
| [`Tangent352.distinct`](../papers/relay-2026-12-29/Inside-R352/Tangent.lean#L230) | — | — |
| [`Tangent352.observed`](../papers/relay-2026-12-29/Inside-R352/Tangent.lean#L251) | — | — |

## Inside-R353.Change

[Open `papers/relay-2026-12-29/Inside-R353/Change.lean`](../papers/relay-2026-12-29/Inside-R353/Change.lean) · 419 lines · [Study](../papers/relay-2026-12-29/Inside-R353/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R353/Change-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Change353.sign_eq`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L41) | — | — |
| [`Change353.complete`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L45) | — | — |
| [`Change353.side_gram`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L48) | — | — |
| [`Change353.sign_unit`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L52) | — | — |
| [`Change353.gram_mul`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L61) | — | — |
| [`Change353.preserve`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L65) | — | — |
| [`Change353.phase_unit`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L69) | — | — |
| [`Change353.parallelogram`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L75) | — | — |
| [`Change353.plus`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L80) | — | — |
| [`Change353.minus`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L86) | — | — |
| [`Change353.resolution`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L92) | — | — |
| [`Change353.balance_side`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L100) | — | — |
| [`Change353.balance`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L106) | — | — |
| [`Change353.mass_nonneg`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L120) | — | — |
| [`Change353.mass_zero`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L123) | — | — |
| [`Change353.mass_one`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L132) | — | — |
| [`Change353.prob_add`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L135) | — | — |
| [`Change353.prob_gram`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L139) | — | — |
| [`Change353.prob_nonneg`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L143) | — | — |
| [`Change353.prob_zero`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L147) | — | — |
| [`Change353.prob_one`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L151) | — | — |
| [`Change353.prob_trace`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L156) | — | — |
| [`Change353.pair_zero`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L159) | — | — |
| [`Change353.pair_nonneg`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L170) | — | — |
| [`Change353.u_nonneg`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L180) | — | — |
| [`Change353.v_nonneg`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L181) | — | — |
| [`Change353.gap`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L183) | — | — |
| [`Change353.ceiling`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L190) | — | — |
| [`Change353.stability`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L195) | — | — |
| [`Change353.equality`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L200) | — | — |
| [`Change353.local_test`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L206) | Without full support, equality detects only the tested input range. | — |
| [`Change353.full_test`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L212) | — | — |
| [`Change353.trace_test`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L226) | A single scalar equality for the uniform trace preparation detects all four forbidden blocks on the full space. | — |
| [`Change353.trace_blocks`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L237) | — | — |
| [`Change353.sum_gram`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L253) | — | — |
| [`Change353.read_pair`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L259) | — | — |
| [`Change353.both_ends`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L265) | — | — |
| [`Change353.complementary`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L272) | — | — |
| [`Change353.measured_return`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L278) | — | — |
| [`Change353.mass_adj`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L283) | Row and column totals for uniform trace calibration. | — |
| [`Change353.flux`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L287) | — | — |
| [`Change353.reverse_flux`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L292) | — | — |
| [`Change353.diagonal_defect`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L306) | — | — |
| [`Change353.pair_sum`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L312) | — | — |
| [`Change353.flip_cost`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L319) | — | — |
| [`Change353.return_cost`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L326) | — | — |
| [`Change353.integral_trace`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L333) | — | — |
| [`Change353.small_return_balances`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L341) | — | — |
| [`Change353.trace_calibration`](../papers/relay-2026-12-29/Inside-R353/Change.lean#L362) | — | — |

## Inside-R353.Choice

[Open `papers/relay-2026-12-29/Inside-R353/Choice.lean`](../papers/relay-2026-12-29/Inside-R353/Choice.lean) · 445 lines · [Study](../papers/relay-2026-12-29/Inside-R353/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R353/Choice-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Choice353.quadratic`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L14) | — | — |
| [`Choice353.top_spec`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L28) | — | — |
| [`Choice353.born`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L49) | — | — |
| [`Choice353.contract`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L55) | — | — |
| [`Choice353.sequential`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L61) | — | — |
| [`Choice353.weighted`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L70) | — | — |
| [`Choice353.weighted_top`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L100) | — | — |
| [`Choice353.score`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L106) | — | — |
| [`Choice353.score_unit`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L112) | — | — |
| [`Choice353.compress`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L117) | — | — |
| [`Choice353.from_compression`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L122) | — | — |
| [`Choice353.compressed_eq`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L133) | — | — |
| [`Choice353.reverse_overlap`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L137) | — | — |
| [`Choice353.back`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L142) | — | — |
| [`Choice353.chain_norm`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L153) | — | — |
| [`Choice353.chain_mass`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L166) | — | — |
| [`Choice353.split_norm`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L176) | — | — |
| [`Choice353.split_inner`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L182) | — | — |
| [`Choice353.disk`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L191) | — | — |
| [`Choice353.arc`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L197) | — | — |
| [`Choice353.frontier`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L222) | — | — |
| [`Choice353.frontier_sq`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L236) | — | — |
| [`Choice353.allowance`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L247) | A rational error allowance d at the input bounds the click probability. No independence of the two systems is used. | — |
| [`Choice353.controlled_proj`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L281) | — | — |
| [`Choice353.uniform_proj`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L292) | — | — |
| [`Choice353.controlled_mass`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L307) | — | — |
| [`Choice353.uniform_mass`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L311) | — | — |
| [`Choice353.resolution`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L317) | — | — |
| [`Choice353.hit_proj`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L327) | — | — |
| [`Choice353.joint_compression`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L337) | — | — |
| [`Choice353.calibrate`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L347) | The overlap needed by the joint test follows from the two frame projections and the controlled sum of the individual effects. | — |
| [`Choice353.selector`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L359) | — | — |
| [`Choice353.eight`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L374) | Eight settings with two four-projector frames, c at most 3/5. | — |
| [`Choice353.two`](../papers/relay-2026-12-29/Inside-R353/Choice.lean#L391) | Two settings with one projector apiece, c at most 3/5. | — |

## Inside-R353.Echo

[Open `papers/relay-2026-12-29/Inside-R353/Echo.lean`](../papers/relay-2026-12-29/Inside-R353/Echo.lean) · 196 lines · [Study](../papers/relay-2026-12-29/Inside-R353/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R353/Echo-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Echo353.difference`](../papers/relay-2026-12-29/Inside-R353/Echo.lean#L19) | — | — |
| [`Echo353.detect`](../papers/relay-2026-12-29/Inside-R353/Echo.lean#L25) | — | — |
| [`Echo353.together`](../papers/relay-2026-12-29/Inside-R353/Echo.lean#L34) | — | — |
| [`Echo353.both`](../papers/relay-2026-12-29/Inside-R353/Echo.lean#L40) | — | — |
| [`Echo353.flip`](../papers/relay-2026-12-29/Inside-R353/Echo.lean#L56) | — | — |
| [`Echo353.state`](../papers/relay-2026-12-29/Inside-R353/Echo.lean#L60) | — | — |
| [`Echo353.boundary`](../papers/relay-2026-12-29/Inside-R353/Echo.lean#L64) | — | — |
| [`Echo353.pointer`](../papers/relay-2026-12-29/Inside-R353/Echo.lean#L69) | — | — |
| [`Echo353.exchange`](../papers/relay-2026-12-29/Inside-R353/Echo.lean#L81) | Signed interruption D = U A U. The two path exclusions imply the exchanged pair. | — |
| [`Echo353.signedEcho`](../papers/relay-2026-12-29/Inside-R353/Echo.lean#L100) | — | — |
| [`Echo353.stop`](../papers/relay-2026-12-29/Inside-R353/Echo.lean#L107) | — | — |
| [`Echo353.factor`](../papers/relay-2026-12-29/Inside-R353/Echo.lean#L116) | — | — |
| [`Echo353.from_blocks`](../papers/relay-2026-12-29/Inside-R353/Echo.lean#L148) | — | — |
| [`Echo353.actual`](../papers/relay-2026-12-29/Inside-R353/Echo.lean#L161) | — | — |

## Inside-R353.Order

[Open `papers/relay-2026-12-29/Inside-R353/Order.lean`](../papers/relay-2026-12-29/Inside-R353/Order.lean) · 397 lines · [Study](../papers/relay-2026-12-29/Inside-R353/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R353/Order-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Order353.complete`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L37) | — | — |
| [`Order353.idem`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L40) | — | — |
| [`Order353.orth`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L47) | — | — |
| [`Order353.both`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L50) | — | — |
| [`Order353.support`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L58) | — | — |
| [`Order353.unread`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L64) | — | — |
| [`Order353.swap`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L69) | — | — |
| [`Order353.signed_swap`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L76) | — | — |
| [`Order353.signed_perm`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L83) | — | — |
| [`Order353.counts`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L105) | — | — |
| [`Order353.perm_of_counts`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L111) | — | — |
| [`Order353.binary`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L122) | — | — |
| [`Order353.exact_sign`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L129) | — | — |
| [`Order353.same_up_to_sign`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L137) | — | — |
| [`Order353.converse`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L147) | Already the signed two-step relation on the two initial sides captures precisely the square condition. With equality only of probabilities this converse is not asserted. | — |
| [`Order353.characterization`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L161) | — | — |
| [`Order353.same_effect`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L179) | Equality of the effects gives the same probability for every input state. | — |
| [`Order353.same_branch`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L188) | Even a later measurement of the object cannot separate these individual branches by their unnormalised output state. The record labels differ. | — |
| [`Order353.align`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L201) | — | — |
| [`Order353.align_left`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L206) | — | — |
| [`Order353.exchange`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L211) | — | — |
| [`Order353.sandwich`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L215) | — | — |
| [`Order353.symmetric`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L219) | — | — |
| [`Order353.either_side`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L225) | — | — |
| [`Order353.commute_side`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L237) | — | — |
| [`Order353.weight_comm`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L245) | — | — |
| [`Order353.weight_cons`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L249) | — | — |
| [`Order353.shifted_idem`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L269) | — | — |
| [`Order353.bias_side`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L275) | — | — |
| [`Order353.bias_tick`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L279) | — | — |
| [`Order353.star_side`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L291) | — | — |
| [`Order353.shift_side`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L294) | — | — |
| [`Order353.one_step`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L302) | — | — |
| [`Order353.effect_formula`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L322) | The entire pre-measurement effect is a polynomial of one operator. This is an operator identity, with no scalar bias or independent ticks assumed. | — |
| [`Order353.history_effect`](../papers/relay-2026-12-29/Inside-R353/Order.lean#L347) | — | — |

## Inside-R353.Synthesis

[Open `papers/relay-2026-12-29/Inside-R353/Synthesis.lean`](../papers/relay-2026-12-29/Inside-R353/Synthesis.lean) · 352 lines · [Study](../papers/relay-2026-12-29/Inside-R353/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R353/Synthesis-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Synthesis353.atom_ok`](../papers/relay-2026-12-29/Inside-R353/Synthesis.lean#L52) | — | — |
| [`Synthesis353.diff_ok`](../papers/relay-2026-12-29/Inside-R353/Synthesis.lean#L55) | — | — |
| [`Synthesis353.prod_ok`](../papers/relay-2026-12-29/Inside-R353/Synthesis.lean#L60) | — | — |
| [`Synthesis353.adj_ok`](../papers/relay-2026-12-29/Inside-R353/Synthesis.lean#L70) | — | — |
| [`Synthesis353.side_ok`](../papers/relay-2026-12-29/Inside-R353/Synthesis.lean#L75) | — | — |
| [`Synthesis353.read_ok`](../papers/relay-2026-12-29/Inside-R353/Synthesis.lean#L84) | — | — |
| [`Synthesis353.unread_ok`](../papers/relay-2026-12-29/Inside-R353/Synthesis.lean#L89) | — | — |
| [`Synthesis353.dimension`](../papers/relay-2026-12-29/Inside-R353/Synthesis.lean#L93) | — | — |
| [`Synthesis353.energy_ok`](../papers/relay-2026-12-29/Inside-R353/Synthesis.lean#L96) | — | — |
| [`Synthesis353.score_ok`](../papers/relay-2026-12-29/Inside-R353/Synthesis.lean#L103) | — | — |
| [`Synthesis353.extract`](../papers/relay-2026-12-29/Inside-R353/Synthesis.lean#L131) | — | — |
| [`Synthesis353.transfer`](../papers/relay-2026-12-29/Inside-R353/Synthesis.lean#L142) | — | — |
| [`Synthesis353.test_iff`](../papers/relay-2026-12-29/Inside-R353/Synthesis.lean#L155) | — | — |
| [`Synthesis353.law_bound`](../papers/relay-2026-12-29/Inside-R353/Synthesis.lean#L161) | — | — |
| [`Synthesis353.parity`](../papers/relay-2026-12-29/Inside-R353/Synthesis.lean#L172) | — | — |
| [`Synthesis353.cancel_double`](../papers/relay-2026-12-29/Inside-R353/Synthesis.lean#L191) | — | — |
| [`Synthesis353.off_diagonal`](../papers/relay-2026-12-29/Inside-R353/Synthesis.lean#L198) | — | — |
| [`Synthesis353.recover`](../papers/relay-2026-12-29/Inside-R353/Synthesis.lean#L216) | — | — |
| [`Synthesis353.pair_iff`](../papers/relay-2026-12-29/Inside-R353/Synthesis.lean#L242) | — | — |
| [`Synthesis353.full_support`](../papers/relay-2026-12-29/Inside-R353/Synthesis.lean#L248) | — | — |
| [`Synthesis353.endpoints`](../papers/relay-2026-12-29/Inside-R353/Synthesis.lean#L260) | — | — |
| [`Synthesis353.reference`](../papers/relay-2026-12-29/Inside-R353/Synthesis.lean#L286) | Equal unnormalised endpoint states, with arbitrary finite reference. This compares the two recorded branches without dividing by their mass. | — |
| [`Synthesis353.synthesis`](../papers/relay-2026-12-29/Inside-R353/Synthesis.lean#L302) | Every reconstruction agrees on both iff statements. | — |
| [`Synthesis353.at_peak`](../papers/relay-2026-12-29/Inside-R353/Synthesis.lean#L316) | The extra scalar equality forces the same branch state even against a reference. It is a hypothesis to test, not a consequence of Law. | — |

## Inside-R354.Back

[Open `papers/relay-2026-12-29/Inside-R354/Back.lean`](../papers/relay-2026-12-29/Inside-R354/Back.lean) · 465 lines · [Study](../papers/relay-2026-12-29/Inside-R354/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R354/Back-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Back354.size_rank`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L38) | — | — |
| [`Back354.mass_nonneg`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L46) | — | — |
| [`Back354.mass_zero`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L49) | — | — |
| [`Back354.mass_pos`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L58) | — | — |
| [`Back354.size_pos`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L61) | — | — |
| [`Back354.support`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L65) | — | — |
| [`Back354.sharp_gram`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L68) | — | — |
| [`Back354.reverse_step`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L71) | — | — |
| [`Back354.path_eq`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L75) | — | — |
| [`Back354.mass_adj`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L80) | — | — |
| [`Back354.second`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L84) | — | — |
| [`Back354.second_adj`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L88) | — | — |
| [`Back354.flux`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L93) | — | — |
| [`Back354.both_paths`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L98) | — | — |
| [`Back354.echo_adj`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L104) | — | — |
| [`Back354.supported`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L107) | — | — |
| [`Back354.variance`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L114) | — | — |
| [`Back354.support_nz`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L127) | — | — |
| [`Back354.exact_gap`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L134) | The excess over a fresh same-direction experiment is a normalized squared error from a scaled isometry on the starting side. | — |
| [`Back354.lower`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L142) | — | — |
| [`Back354.equal_iff`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L146) | — | — |
| [`Back354.two_bounds`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L151) | — | — |
| [`Back354.same_iff_size`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L159) | — | — |
| [`Back354.fresh_iff`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L172) | — | — |
| [`Back354.fresh_size`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L178) | — | — |
| [`Back354.smaller_side`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L184) | — | — |
| [`Back354.obstruction`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L196) | A rank mismatch forces at least one discrepancy as large as the absolute difference of the fresh transition rates. | — |
| [`Back354.accuracy`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L207) | — | — |
| [`Back354.gram_mul`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L213) | — | — |
| [`Back354.uniform_input`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L218) | An equality in the one-sided bound fixes the switching probability for every input factor Z supported on that side. | — |
| [`Back354.uniform_mass`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L224) | — | — |
| [`Back354.all_inputs`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L231) | — | — |
| [`Back354.resolution`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L239) | — | — |
| [`Back354.contract`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L248) | — | — |
| [`Back354.preserves`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L251) | — | — |
| [`Back354.step_ceiling`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L255) | — | — |
| [`Back354.echo_ceiling`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L262) | — | — |
| [`Back354.step_support`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L272) | — | — |
| [`Back354.round_trip`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L280) | Full round-trip statement. The raw one-way rates are measured on uniform inputs from opposite sides. The two conditional rates keep the selected, generally nonuniform state for the return trip. | — |
| [`Back354.detect`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L331) | — | — |
| [`Back354.weight_ok`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L338) | — | — |
| [`Back354.interpret`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L343) | — | — |
| [`Back354.rate_ok`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L358) | — | — |
| [`Back354.after_ok`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L363) | — | — |
| [`Back354.law_flux`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L368) | — | — |
| [`Back354.law_round_trip`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L378) | The two echo probabilities, the rate asymmetry and its obstruction are all computable directly from the original return numbers. | — |
| [`Back354.law_every_input`](../papers/relay-2026-12-29/Inside-R354/Back.lean#L395) | If both fresh predictions hold, every direction on either side has the same switching probability in its own experiment. | — |

## Inside-R354.Balance

[Open `papers/relay-2026-12-29/Inside-R354/Balance.lean`](../papers/relay-2026-12-29/Inside-R354/Balance.lean) · 396 lines · [Study](../papers/relay-2026-12-29/Inside-R354/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R354/Balance-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Balance354.charge_diag`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L34) | — | — |
| [`Balance354.entry_iff`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L41) | — | — |
| [`Balance354.law`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L55) | — | — |
| [`Balance354.products`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L71) | — | — |
| [`Balance354.polynomial`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L74) | — | — |
| [`Balance354.time_commutes`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L84) | — | — |
| [`Balance354.time_allowed`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L87) | — | — |
| [`Balance354.time_unit`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L90) | — | — |
| [`Balance354.fixed`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L97) | — | — |
| [`Balance354.change_sub`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L101) | — | — |
| [`Balance354.change_sum`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L106) | — | — |
| [`Balance354.total`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L111) | Conservation holds before taking an expectation or selecting a sector. | — |
| [`Balance354.total_time`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L117) | — | — |
| [`Balance354.layers_time`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L132) | — | — |
| [`Balance354.reverse_symmetry`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L135) | — | — |
| [`Balance354.intertwine`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L143) | — | — |
| [`Balance354.sandwich`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L149) | — | — |
| [`Balance354.trace_swap`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L158) | — | — |
| [`Balance354.share_block`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L165) | — | — |
| [`Balance354.share`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L176) | — | — |
| [`Balance354.share_time`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L187) | — | — |
| [`Balance354.block_time`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L193) | — | — |
| [`Balance354.region`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L203) | — | — |
| [`Balance354.marker_balance`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L232) | — | — |
| [`Balance354.marker_share`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L251) | — | — |
| [`Balance354.relabel_mul`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L264) | — | — |
| [`Balance354.mul_relabel`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L271) | — | — |
| [`Balance354.relabel_unit`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L278) | — | — |
| [`Balance354.invariant`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L286) | — | — |
| [`Balance354.from_labels`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L294) | — | — |
| [`Balance354.share_by_permutation`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L305) | — | — |
| [`Balance354.site`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L326) | — | — |
| [`Balance354.site_region`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L344) | — | — |
| [`Balance354.region_time`](../papers/relay-2026-12-29/Inside-R354/Balance.lean#L351) | A finite all-time formula. The layer symmetry, preparation and generator can all be checked using their entries at t = 0. The region W may be as small as a single vertex. | — |

## Inside-R354.Direction

[Open `papers/relay-2026-12-29/Inside-R354/Direction.lean`](../papers/relay-2026-12-29/Inside-R354/Direction.lean) · 64 lines · [Study](../papers/relay-2026-12-29/Inside-R354/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R354/Direction-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Direction354.target`](../papers/relay-2026-12-29/Inside-R354/Direction.lean#L15) | — | — |
| [`Direction354.departure`](../papers/relay-2026-12-29/Inside-R354/Direction.lean#L28) | — | — |
| [`Direction354.flux`](../papers/relay-2026-12-29/Inside-R354/Direction.lean#L41) | — | — |
| [`Direction354.deviation`](../papers/relay-2026-12-29/Inside-R354/Direction.lean#L47) | — | — |
| [`Direction354.relax`](../papers/relay-2026-12-29/Inside-R354/Direction.lean#L51) | — | — |

## Inside-R354.Relay

[Open `papers/relay-2026-12-29/Inside-R354/Relay.lean`](../papers/relay-2026-12-29/Inside-R354/Relay.lean) · 574 lines · [Study](../papers/relay-2026-12-29/Inside-R354/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R354/Relay-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Relay354.root_pos`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L39) | — | — |
| [`Relay354.root_ne`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L41) | — | — |
| [`Relay354.root_sq`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L44) | — | — |
| [`Relay354.angle_deriv`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L47) | — | — |
| [`Relay354.c_deriv`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L51) | — | — |
| [`Relay354.s_deriv`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L61) | — | — |
| [`Relay354.amp_deriv`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L69) | m free tags and j occupied tags. The zero multiplier handles each missing set of neighbours at an endpoint. | — |
| [`Relay354.amp_start`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L76) | — | — |
| [`Relay354.top_angle`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L79) | — | — |
| [`Relay354.amp_top`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L82) | — | — |
| [`Relay354.end_weight`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L86) | — | — |
| [`Relay354.separate`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L112) | — | — |
| [`Relay354.lower_sum`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L119) | — | — |
| [`Relay354.upper_sum`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L130) | — | — |
| [`Relay354.schrodinger`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L139) | — | — |
| [`Relay354.wave_start`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L144) | — | — |
| [`Relay354.wave_top`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L147) | — | — |
| [`Relay354.solution`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L172) | — | — |
| [`Relay354.unique`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L176) | — | — |
| [`Relay354.exponential`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L184) | — | — |
| [`Relay354.node_eq`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L211) | — | — |
| [`Relay354.empty_iff`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L217) | — | — |
| [`Relay354.takeOff_inj`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L246) | — | — |
| [`Relay354.putOn_inj`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L252) | — | — |
| [`Relay354.previous_count`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L260) | — | — |
| [`Relay354.following_count`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L263) | — | — |
| [`Relay354.previous_rank`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L269) | — | — |
| [`Relay354.following_rank`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L277) | — | — |
| [`Relay354.unit_links`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L282) | — | — |
| [`Relay354.launch_eq`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L318) | — | — |
| [`Relay354.pulse_eq`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L325) | — | — |
| [`Relay354.transfer`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L331) | — | — |
| [`Relay354.weight`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L341) | — | — |
| [`Relay354.full_count`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L355) | — | — |
| [`Relay354.arrival`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L360) | — | — |
| [`Relay354.inverse`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L368) | Reversing the same generator works for every input state. | — |
| [`Relay354.level_count`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L389) | — | — |
| [`Relay354.total_count`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L400) | — | — |
| [`Relay354.mass_eq`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L413) | — | — |
| [`Relay354.shell`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L426) | — | — |
| [`Relay354.normalized`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L435) | — | — |
| [`Relay354.all_equal`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L461) | — | — |
| [`Relay354.layer_total`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L479) | — | — |
| [`Relay354.layer_response`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L497) | — | — |
| [`Relay354.layer_arrival`](../papers/relay-2026-12-29/Inside-R354/Relay.lean#L517) | At the first transfer time every occupied marker has uniform marginal across layers. The condition excludes nonexistent tags. | — |

## Inside-R354.Witness

[Open `papers/relay-2026-12-29/Inside-R354/Witness.lean`](../papers/relay-2026-12-29/Inside-R354/Witness.lean) · 203 lines · [Study](../papers/relay-2026-12-29/Inside-R354/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R354/Witness-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Witness354.first`](../papers/relay-2026-12-29/Inside-R354/Witness.lean#L27) | — | — |
| [`Witness354.two`](../papers/relay-2026-12-29/Inside-R354/Witness.lean#L35) | — | — |
| [`Witness354.sampled`](../papers/relay-2026-12-29/Inside-R354/Witness.lean#L40) | — | — |
| [`Witness354.nonnegative`](../papers/relay-2026-12-29/Inside-R354/Witness.lean#L52) | — | — |
| [`Witness354.loss_zero`](../papers/relay-2026-12-29/Inside-R354/Witness.lean#L55) | — | — |
| [`Witness354.right`](../papers/relay-2026-12-29/Inside-R354/Witness.lean#L79) | — | — |
| [`Witness354.left`](../papers/relay-2026-12-29/Inside-R354/Witness.lean#L88) | — | — |
| [`Witness354.block`](../papers/relay-2026-12-29/Inside-R354/Witness.lean#L97) | — | — |
| [`Witness354.split`](../papers/relay-2026-12-29/Inside-R354/Witness.lean#L103) | — | — |
| [`Witness354.compatible`](../papers/relay-2026-12-29/Inside-R354/Witness.lean#L109) | — | — |
| [`Witness354.coverage`](../papers/relay-2026-12-29/Inside-R354/Witness.lean#L132) | — | — |
| [`Witness354.test`](../papers/relay-2026-12-29/Inside-R354/Witness.lean#L171) | — | — |
| [`Witness354.law`](../papers/relay-2026-12-29/Inside-R354/Witness.lean#L179) | — | — |

## Inside-R355.Blind

[Open `papers/relay-2026-12-29/Inside-R355/Blind.lean`](../papers/relay-2026-12-29/Inside-R355/Blind.lean) · 671 lines · [Study](../papers/relay-2026-12-29/Inside-R355/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R355/Blind-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Blind355.tick_deriv`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L41) | — | — |
| [`Blind355.anti`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L47) | — | — |
| [`Blind355.unitL`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L52) | — | — |
| [`Blind355.unitR`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L57) | — | — |
| [`Blind355.ticks_iff`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L62) | — | — |
| [`Blind355.unchanged_iff`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L74) | — | — |
| [`Blind355.change_sub`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L84) | — | — |
| [`Blind355.centered`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L89) | — | — |
| [`Blind355.square_iff`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L95) | — | — |
| [`Blind355.sharp`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L101) | — | — |
| [`Blind355.offset_adj`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L122) | — | — |
| [`Blind355.offset_comm`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L125) | — | — |
| [`Blind355.offset_tick`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L129) | — | — |
| [`Blind355.absent_exp`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L136) | — | — |
| [`Blind355.absent_shift`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L144) | — | — |
| [`Blind355.no_travel`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L152) | The destination is disjoint and has no direct matrix element. Vanishing follows for every time, with no bound on rank. | — |
| [`Blind355.two_hops`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L167) | A nonzero two-hop amplitude beyond the direct neighbourhood rules out every coefficient, without sampling the propagator. | — |
| [`Blind355.no_escape`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L180) | An arbitrary local energy assignment can be handled by its two support identities. X is the assigned observable minus a times the position observable on a neighbourhood of P. | — |
| [`Blind355.mask_unit`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L206) | — | — |
| [`Blind355.bar_entry`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L210) | — | — |
| [`Blind355.bar_mul`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L213) | — | — |
| [`Blind355.twin_entry`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L217) | — | — |
| [`Blind355.twin_fixed`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L221) | — | — |
| [`Blind355.twin_odd`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L230) | — | — |
| [`Blind355.twin_mul`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L238) | — | — |
| [`Blind355.twin_adj`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L243) | — | — |
| [`Blind355.twin_exp`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L247) | — | — |
| [`Blind355.twin_tick`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L253) | — | — |
| [`Blind355.offset_cancels`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L268) | — | — |
| [`Blind355.twin_act`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L275) | — | — |
| [`Blind355.branch`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L290) | — | — |
| [`Blind355.diag`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L309) | — | — |
| [`Blind355.same`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L313) | — | — |
| [`Blind355.same_mass`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L318) | — | — |
| [`Blind355.opposite`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L324) | — | — |
| [`Blind355.blind`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L331) | — | — |
| [`Blind355.twin_ket`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L344) | — | — |
| [`Blind355.paired`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L352) | — | — |
| [`Blind355.twins`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L356) | — | — |
| [`Blind355.indistinguishable`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L366) | — | — |
| [`Blind355.energy_offset`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L371) | — | — |
| [`Blind355.estimate`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L380) | Any scalar estimator supplied with the entire family of records misses at least one initial energy by at least the magnitude of the hopping contribution. This is a pairwise lower bound. | — |
| [`Blind355.readback`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L405) | — | — |
| [`Blind355.tick_zero`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L411) | — | — |
| [`Blind355.adj_deriv`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L414) | — | — |
| [`Blind355.current`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L422) | — | — |
| [`Blind355.unit_phase`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L429) | — | — |
| [`Blind355.phase_unit`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L434) | — | — |
| [`Blind355.quarter`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L443) | — | — |
| [`Blind355.phase_adj`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L473) | — | — |
| [`Blind355.assay`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L481) | — | — |
| [`Blind355.active`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L494) | The initial slope after a known quarter-turn is the original hopping energy across that cut. All microscopic basis states are allowed. No real-valuedness of the hopping entries is needed. | — |
| [`Blind355.launch`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L508) | A diagonal launch has no hopping contribution to the regional energy even after passive measurements. This explains how a passive calibration on a special input can pass. | — |
| [`Blind355.energy_compressed`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L540) | — | — |
| [`Blind355.conserved`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L547) | — | — |
| [`Blind355.delivery`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L554) | — | — |
| [`Blind355.half_sq`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L570) | — | — |
| [`Blind355.packet_trace`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L576) | — | — |
| [`Blind355.packet_energy`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L583) | — | — |
| [`Blind355.witness`](../papers/relay-2026-12-29/Inside-R355/Blind.lean#L597) | — | — |

## Inside-R355.Bridge

[Open `papers/relay-2026-12-29/Inside-R355/Bridge.lean`](../papers/relay-2026-12-29/Inside-R355/Bridge.lean) · 39 lines · [Study](../papers/relay-2026-12-29/Inside-R355/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R355/Bridge-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Bridge355.both`](../papers/relay-2026-12-29/Inside-R355/Bridge.lean#L15) | — | — |
| [`Bridge355.bridge`](../papers/relay-2026-12-29/Inside-R355/Bridge.lean#L25) | — | — |

## Inside-R355.Clock

[Open `papers/relay-2026-12-29/Inside-R355/Clock.lean`](../papers/relay-2026-12-29/Inside-R355/Clock.lean) · 940 lines · [Study](../papers/relay-2026-12-29/Inside-R355/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R355/Clock-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Clock355.low`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L50) | — | — |
| [`Clock355.high`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L54) | — | — |
| [`Clock355.gap`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L58) | — | — |
| [`Clock355.lock`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L62) | — | — |
| [`Clock355.extreme`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L83) | — | — |
| [`Clock355.rigidity`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L93) | — | — |
| [`Clock355.near_right`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L96) | — | — |
| [`Clock355.frequency`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L103) | — | — |
| [`Clock355.loss_nonneg`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L121) | — | — |
| [`Clock355.loss_small`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L123) | — | — |
| [`Clock355.drop_eq`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L126) | — | — |
| [`Clock355.drop_exact`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L133) | — | — |
| [`Clock355.quadratic`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L136) | — | — |
| [`Clock355.exact_moment`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L144) | — | — |
| [`Clock355.one_point`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L152) | — | — |
| [`Clock355.double_loss`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L172) | Calibrating at two adjacent spacings costs more than the curvature bound alone would imply. | — |
| [`Clock355.negative_or_zero`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L181) | — | — |
| [`Clock355.two_points`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L195) | — | — |
| [`Clock355.score_bounds`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L212) | — | — |
| [`Clock355.gain`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L216) | — | — |
| [`Clock355.step_pos`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L234) | — | — |
| [`Clock355.step_next`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L238) | — | — |
| [`Clock355.budget`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L242) | — | — |
| [`Clock355.mean_budget`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L257) | — | — |
| [`Clock355.dyadic`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L269) | If the spacings u, 2u, ..., 2^(n-1)u calibrate exactly then the mean delay is at least n/6. No assumption about the largest delay enters this bound. | — |
| [`Clock355.loss_shift`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L282) | — | — |
| [`Clock355.robust_branch`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L288) | — | — |
| [`Clock355.robust_plan`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L298) | — | — |
| [`Clock355.stable_drop`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L308) | With endpoint and sample errors at most e, spacings above 6e still force a positive contribution per dyadic scale. | — |
| [`Clock355.stable_dyadic`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L312) | — | — |
| [`Clock355.no_identity`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L329) | Exact identity on the whole interval is impossible for any finite plan. The obstruction already occurs near one endpoint. | — |
| [`Clock355.phase_error`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L347) | — | — |
| [`Clock355.short_phase`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L357) | — | — |
| [`Clock355.short_branch`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L376) | — | — |
| [`Clock355.short_plan`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L385) | — | — |
| [`Clock355.stable_max`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L394) | — | — |
| [`Clock355.diff`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L414) | — | — |
| [`Clock355.orthogonal`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L421) | — | — |
| [`Clock355.grid_wave`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L439) | — | — |
| [`Clock355.wave_diff`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L448) | — | — |
| [`Clock355.grid_diff`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L457) | — | — |
| [`Clock355.projected`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L476) | — | — |
| [`Clock355.root_of_pin`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L489) | — | — |
| [`Clock355.grid_pins`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L495) | — | — |
| [`Clock355.every_class`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L501) | — | — |
| [`Clock355.fringe_diff`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L517) | — | — |
| [`Clock355.self_overlap`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L523) | — | — |
| [`Clock355.same_wave`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L539) | — | — |
| [`Clock355.class_identity`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L553) | — | — |
| [`Clock355.ends`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L573) | — | — |
| [`Clock355.theta_root`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L577) | — | — |
| [`Clock355.theta_limits`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L585) | — | — |
| [`Clock355.loss_half`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L592) | — | — |
| [`Clock355.required_weight`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L600) | The total weight of each folded class is forced. At j the odd frequency index is 2j+1. The half-angle is (2j+1)π/(4N). | — |
| [`Clock355.min_angle`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L615) | — | — |
| [`Clock355.longest`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L621) | No calibrated plan on 2N+1 points can have all its delays shorter than (2N-1)π/2. | — |
| [`Clock355.distinct`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L633) | — | — |
| [`Clock355.one_cost`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L646) | — | — |
| [`Clock355.minimum_mean`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L666) | Lower bound with the exact coefficient of every delay class. It coincides with the cost of choosing shortest representatives. | — |
| [`Clock355.branch_count`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L679) | — | — |
| [`Clock355.uniform_moment`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L697) | — | — |
| [`Clock355.wave_cancel`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L706) | — | — |
| [`Clock355.series_first`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L733) | — | — |
| [`Clock355.series_diff`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L742) | — | — |
| [`Clock355.linear_series`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L760) | — | — |
| [`Clock355.series_zero`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L771) | — | — |
| [`Clock355.sum_weights`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L782) | — | — |
| [`Clock355.weight_pos`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L786) | — | — |
| [`Clock355.shortest_response`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L809) | — | — |
| [`Clock355.works`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L816) | — | — |
| [`Clock355.cost_optimal`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L823) | — | — |
| [`Clock355.delay_optimal`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L829) | — | — |
| [`Clock355.for_threshold`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L843) | This is the calibration hypothesis of Threshold.lean after unfolding its definitions. It applies also to longer aliases. | — |
| [`Clock355.simultaneous`](../papers/relay-2026-12-29/Inside-R355/Clock.lean#L858) | A single plan realizes all three optima against every calibrated finite competitor, including competitors with a different number of branches, different amplitudes, offsets or phases. | — |

## Inside-R355.Pace

[Open `papers/relay-2026-12-29/Inside-R355/Pace.lean`](../papers/relay-2026-12-29/Inside-R355/Pace.lean) · 80 lines · [Study](../papers/relay-2026-12-29/Inside-R355/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R355/Pace-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Pace355.normal`](../papers/relay-2026-12-29/Inside-R355/Pace.lean#L23) | — | — |
| [`Pace355.expand`](../papers/relay-2026-12-29/Inside-R355/Pace.lean#L27) | — | — |
| [`Pace355.twice`](../papers/relay-2026-12-29/Inside-R355/Pace.lean#L38) | — | — |
| [`Pace355.minimum`](../papers/relay-2026-12-29/Inside-R355/Pace.lean#L49) | — | — |
| [`Pace355.fit`](../papers/relay-2026-12-29/Inside-R355/Pace.lean#L56) | — | — |
| [`Pace355.forced`](../papers/relay-2026-12-29/Inside-R355/Pace.lean#L62) | — | — |

## Inside-R355.Threshold

[Open `papers/relay-2026-12-29/Inside-R355/Threshold.lean`](../papers/relay-2026-12-29/Inside-R355/Threshold.lean) · 124 lines · [Study](../papers/relay-2026-12-29/Inside-R355/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R355/Threshold-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Threshold355.together`](../papers/relay-2026-12-29/Inside-R355/Threshold.lean#L25) | — | — |
| [`Threshold355.apart`](../papers/relay-2026-12-29/Inside-R355/Threshold.lean#L37) | — | — |
| [`Threshold355.ordered`](../papers/relay-2026-12-29/Inside-R355/Threshold.lean#L50) | — | — |
| [`Threshold355.records`](../papers/relay-2026-12-29/Inside-R355/Threshold.lean#L58) | — | — |
| [`Threshold355.counts`](../papers/relay-2026-12-29/Inside-R355/Threshold.lean#L73) | — | — |
| [`Threshold355.reverse_counts`](../papers/relay-2026-12-29/Inside-R355/Threshold.lean#L81) | — | — |
| [`Threshold355.instrument`](../papers/relay-2026-12-29/Inside-R355/Threshold.lean#L95) | — | — |
| [`Threshold355.identical`](../papers/relay-2026-12-29/Inside-R355/Threshold.lean#L105) | — | — |

## Inside-R356.Hidden

[Open `papers/relay-2026-12-29/Inside-R356/Hidden.lean`](../papers/relay-2026-12-29/Inside-R356/Hidden.lean) · 126 lines · [Study](../papers/relay-2026-12-29/Inside-R356/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R356/Hidden-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Hidden356.hop_eq`](../papers/relay-2026-12-29/Inside-R356/Hidden.lean#L46) | — | — |
| [`Hidden356.hop_zero`](../papers/relay-2026-12-29/Inside-R356/Hidden.lean#L53) | — | — |
| [`Hidden356.support`](../papers/relay-2026-12-29/Inside-R356/Hidden.lean#L59) | — | — |
| [`Hidden356.im_early`](../papers/relay-2026-12-29/Inside-R356/Hidden.lean#L74) | — | — |
| [`Hidden356.re_early`](../papers/relay-2026-12-29/Inside-R356/Hidden.lean#L90) | — | — |
| [`Hidden356.invisible`](../papers/relay-2026-12-29/Inside-R356/Hidden.lean#L101) | — | — |
| [`Hidden356.path_invisible`](../papers/relay-2026-12-29/Inside-R356/Hidden.lean#L111) | — | — |

## Inside-R356.Interfere

[Open `papers/relay-2026-12-29/Inside-R356/Interfere.lean`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean) · 630 lines · [Study](../papers/relay-2026-12-29/Inside-R356/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R356/Interfere-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Interfere356.power`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L45) | — | — |
| [`Interfere356.first`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L48) | — | — |
| [`Interfere356.second`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L53) | — | — |
| [`Interfere356.select_paths`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L58) | — | — |
| [`Interfere356.settings`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L74) | — | — |
| [`Interfere356.unit_plate`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L81) | — | — |
| [`Interfere356.split_amp`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L99) | — | — |
| [`Interfere356.isolate`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L109) | — | — |
| [`Interfere356.unit_tick`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L119) | — | — |
| [`Interfere356.start`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L126) | — | — |
| [`Interfere356.generator`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L128) | — | — |
| [`Interfere356.amp_deriv`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L138) | — | — |
| [`Interfere356.product_deriv`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L142) | — | — |
| [`Interfere356.slope`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L150) | — | — |
| [`Interfere356.slope_limit`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L159) | — | — |
| [`Interfere356.amplitude_limit`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L166) | — | — |
| [`Interfere356.edge_limit`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L172) | — | — |
| [`Interfere356.nonzero_transfer`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L178) | — | — |
| [`Interfere356.energy_limit`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L184) | — | — |
| [`Interfere356.cubic`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L194) | The cubic coefficient exists even if a missing hop makes division by the one-tick probability unavailable. | — |
| [`Interfere356.diagonal_real`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L204) | A Hermitian generator has real diagonal, so the real limits recover the full diagonal difference in complex notation. | — |
| [`Interfere356.full_difference`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L211) | — | — |
| [`Interfere356.point_mass`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L221) | — | — |
| [`Interfere356.point_return`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L230) | — | — |
| [`Interfere356.mean_congr`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L235) | — | — |
| [`Interfere356.extract_congr`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L241) | — | — |
| [`Interfere356.fourth_unit`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L250) | — | — |
| [`Interfere356.translate`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L275) | — | — |
| [`Interfere356.coefficient`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L281) | — | — |
| [`Interfere356.return_identity`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L288) | — | — |
| [`Interfere356.law_readings`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L295) | — | — |
| [`Interfere356.from_returns`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L302) | — | — |
| [`Interfere356.real_quadratic`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L314) | — | — |
| [`Interfere356.scan_limit`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L327) | — | — |
| [`Interfere356.common`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L346) | — | — |
| [`Interfere356.equal_weights`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L351) | — | — |
| [`Interfere356.equal_steps`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L357) | — | — |
| [`Interfere356.along_path`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L369) | — | — |
| [`Interfere356.reconstruction`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L377) | Connectivity turns relative readings into a single common energy offset. Only positive, arbitrarily short times are used. | — |
| [`Interfere356.law_scans`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L390) | The law furnishes a finite realization. Whenever its available words implement the specified preparations, phases and clock, the real squared-return scans alone give both limits. | — |
| [`Interfere356.modulus`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L415) | — | — |
| [`Interfere356.reverse`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L421) | — | — |
| [`Interfere356.compose`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L426) | — | — |
| [`Interfere356.closure`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L435) | — | — |
| [`Interfere356.triangle`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L443) | — | — |
| [`Interfere356.test_returns`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L450) | — | — |
| [`Interfere356.all_hits`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L461) | — | — |
| [`Interfere356.valid_hit`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L472) | — | — |
| [`Interfere356.valid_sample`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L478) | — | — |
| [`Interfere356.mean_control`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L487) | — | — |
| [`Interfere356.fourth_norm`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L499) | — | — |
| [`Interfere356.controlled`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L502) | — | — |
| [`Interfere356.mean_sub`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L512) | — | — |
| [`Interfere356.stable`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L517) | — | — |
| [`Interfere356.ideal_control`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L530) | — | — |
| [`Interfere356.mul_error`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L538) | — | — |
| [`Interfere356.stable_triangle`](../papers/relay-2026-12-29/Inside-R356/Interfere.lean#L550) | Three ordered pairs require 48 settings in total. If the true probabilities match this model to within e entry by entry, the product of extracted coefficients lies within 3e of the closed nonnegative real ray, expressed here… | — |

## Inside-R356.Rank

[Open `papers/relay-2026-12-29/Inside-R356/Rank.lean`](../papers/relay-2026-12-29/Inside-R356/Rank.lean) · 537 lines · [Study](../papers/relay-2026-12-29/Inside-R356/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R356/Rank-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Rank356.mass_nonneg`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L40) | — | — |
| [`Rank356.mass_pos`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L43) | — | — |
| [`Rank356.zero_mass`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L48) | — | — |
| [`Rank356.sign_abs`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L51) | — | — |
| [`Rank356.match_sign`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L56) | — | — |
| [`Rank356.dual`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L61) | — | — |
| [`Rank356.sign_bound`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L64) | — | — |
| [`Rank356.cube_pair`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L69) | — | — |
| [`Rank356.one_corner`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L80) | Choose the output signs first. The signs of that row combination pick one input corner which controls the value at x. | — |
| [`Rank356.corners_iff`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L93) | — | — |
| [`Rank356.max_exists`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L101) | — | — |
| [`Rank356.table_error`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L109) | — | — |
| [`Rank356.loss_bound`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L120) | — | — |
| [`Rank356.radius_bound`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L129) | — | — |
| [`Rank356.separated`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L141) | A strict pointwise separation follows by locating an entry with the largest absolute error. Equality at the radius is allowed. | — |
| [`Rank356.small_rank`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L150) | — | — |
| [`Rank356.rank_gap`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L156) | — | — |
| [`Rank356.full_rank`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L160) | — | — |
| [`Rank356.register_gap`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L166) | — | — |
| [`Rank356.cut_entry`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L178) | — | — |
| [`Rank356.cut_action`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L184) | — | — |
| [`Rank356.cut_hit`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L192) | — | — |
| [`Rank356.null_direction`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L196) | — | — |
| [`Rank356.hit_singular`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L204) | — | — |
| [`Rank356.one_lost`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L214) | — | — |
| [`Rank356.attainment`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L241) | A maximizing corner attains the singularity radius in unrestricted real matrices. Every entry changes by exactly the same magnitude. The construction does not promise a stochastic realization. | — |
| [`Rank356.max_positive`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L249) | — | — |
| [`Rank356.exact_radius`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L262) | Exact radius theorem. The identity on a maximizing corner and the upper bound on all corners specify the finite certificate. | — |
| [`Rank356.joined`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L276) | — | — |
| [`Rank356.threshold`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L282) | — | — |
| [`Rank356.wrong_accept`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L287) | — | — |
| [`Rank356.register_size`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L293) | — | — |
| [`Rank356.sum_bound`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L320) | — | — |
| [`Rank356.fluctuations`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L336) | — | — |
| [`Rank356.cell_tail`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L341) | — | — |
| [`Rank356.table_tail`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L375) | — | — |
| [`Rank356.false_accept`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L400) | The prospective probability of accepting the target when the underlying table has deficient rank. Acceptance uses tolerance e. The sampling allowance r can be different from e. | — |
| [`Rank356.false_register`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L410) | A finite classical register through which the two halves factorize is a special case of the rank obstruction. | — |
| [`Rank356.false_reject`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L422) | Missing the target when it is correct uses the same table bound. | — |
| [`Rank356.eight_steps`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L429) | — | — |
| [`Rank356.four_risk`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L438) | — | — |
| [`Rank356.seven_risk`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L446) | — | — |
| [`Rank356.error_control`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L462) | — | — |
| [`Rank356.witness_test`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L472) | — | — |
| [`Rank356.triangle_test`](../papers/relay-2026-12-29/Inside-R356/Rank.lean#L481) | — | — |

## Inside-R356.Window

[Open `papers/relay-2026-12-29/Inside-R356/Window.lean`](../papers/relay-2026-12-29/Inside-R356/Window.lean) · 122 lines · [Study](../papers/relay-2026-12-29/Inside-R356/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R356/Window-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Window356.available`](../papers/relay-2026-12-29/Inside-R356/Window.lean#L20) | — | — |
| [`Window356.start`](../papers/relay-2026-12-29/Inside-R356/Window.lean#L24) | — | — |
| [`Window356.grows`](../papers/relay-2026-12-29/Inside-R356/Window.lean#L27) | — | — |
| [`Window356.extend`](../papers/relay-2026-12-29/Inside-R356/Window.lean#L32) | — | — |
| [`Window356.outputs`](../papers/relay-2026-12-29/Inside-R356/Window.lean#L39) | — | — |
| [`Window356.plateau`](../papers/relay-2026-12-29/Inside-R356/Window.lean#L47) | — | — |
| [`Window356.inverse_closed`](../papers/relay-2026-12-29/Inside-R356/Window.lean#L68) | — | — |
| [`Window356.timed_to_instant`](../papers/relay-2026-12-29/Inside-R356/Window.lean#L93) | — | — |

## Inside-R357.Calibrate

[Open `papers/relay-2026-12-29/Inside-R357/Calibrate.lean`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean) · 902 lines · [Study](../papers/relay-2026-12-29/Inside-R357/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R357/Calibrate-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Calibrate357.positive.allowed`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L28) | — | — |
| [`Calibrate357.allowed.room`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L30) | — | — |
| [`Calibrate357.zero`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L32) | — | — |
| [`Calibrate357.fixed`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L34) | — | — |
| [`Calibrate357.circle`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L36) | — | — |
| [`Calibrate357.bounds`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L41) | — | — |
| [`Calibrate357.pole`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L44) | — | — |
| [`Calibrate357.antipode`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L49) | — | — |
| [`Calibrate357.real_part`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L55) | — | — |
| [`Calibrate357.level_eq`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L63) | — | — |
| [`Calibrate357.floor_exact`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L71) | — | — |
| [`Calibrate357.floor_ninth`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L78) | — | — |
| [`Calibrate357.inside`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L82) | — | — |
| [`Calibrate357.detect_one`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L89) | — | — |
| [`Calibrate357.unit_response`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L100) | — | — |
| [`Calibrate357.identity`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L111) | The measured real part and squared modulus yield a scalar equation in q alone. The excluded phase is exactly z = 1. | — |
| [`Calibrate357.den_pos`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L124) | — | — |
| [`Calibrate357.rational_form`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L127) | — | — |
| [`Calibrate357.increasing`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L134) | — | — |
| [`Calibrate357.comparison`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L144) | Comparison identity. At the limiting upper rate the second summand stays strictly positive for every a &lt; b. | — |
| [`Calibrate357.decreases`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L150) | — | — |
| [`Calibrate357.unique_rate`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L161) | — | — |
| [`Calibrate357.solve_rate`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L168) | — | — |
| [`Calibrate357.translated`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L179) | — | — |
| [`Calibrate357.scale_lb`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L191) | — | — |
| [`Calibrate357.scale_nonneg`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L195) | — | — |
| [`Calibrate357.singular`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L198) | — | — |
| [`Calibrate357.radius`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L212) | — | — |
| [`Calibrate357.decode`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L218) | Explicit reconstruction, including the exceptional zero of w + q. No division by zero is required. | — |
| [`Calibrate357.fixed_injective`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L228) | — | — |
| [`Calibrate357.known_rate`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L235) | — | — |
| [`Calibrate357.nontrivial_rate`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L238) | — | — |
| [`Calibrate357.identifies`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L252) | — | — |
| [`Calibrate357.same_observation`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L261) | Complete equality criterion within the allowed family. A reading of one fixes the phase but carries no information about q. | — |
| [`Calibrate357.collapse`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L280) | — | — |
| [`Calibrate357.fails_above`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L309) | — | — |
| [`Calibrate357.threshold`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L317) | — | — |
| [`Calibrate357.ambiguous_rate`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L322) | — | — |
| [`Calibrate357.factored`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L336) | — | — |
| [`Calibrate357.phase_stability`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L343) | A uniform linear estimate for a known rate below the threshold. The factor vanishes at one third even though injectivity holds. | — |
| [`Calibrate357.vanishes`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L359) | — | — |
| [`Calibrate357.level_upper`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L363) | — | — |
| [`Calibrate357.norm_upper`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L369) | — | — |
| [`Calibrate357.den_cap`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L374) | — | — |
| [`Calibrate357.level_lipschitz`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L380) | — | — |
| [`Calibrate357.residual_diff`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L389) | — | — |
| [`Calibrate357.residual_upper`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L395) | — | — |
| [`Calibrate357.compare_lower`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L417) | — | — |
| [`Calibrate357.residual_lower`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L432) | — | — |
| [`Calibrate357.ordered_stability`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L450) | — | — |
| [`Calibrate357.rate_stability`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L460) | A cubic stability estimate for two feasible observations. It permits the endpoint rates. The left factor shows the loss of information near the unit circle. | — |
| [`Calibrate357.phase_cubic`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L477) | — | — |
| [`Calibrate357.den_nonzero`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L499) | — | — |
| [`Calibrate357.strict_level`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L502) | — | — |
| [`Calibrate357.compare_lines`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L509) | — | — |
| [`Calibrate357.two_lines`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L515) | — | — |
| [`Calibrate357.two_observations`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L538) | — | — |
| [`Calibrate357.two_modes`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L544) | — | — |
| [`Calibrate357.same_phase_or_collision`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L552) | — | — |
| [`Calibrate357.cross_identity`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L589) | — | — |
| [`Calibrate357.crossing`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L595) | — | — |
| [`Calibrate357.imaginary`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L626) | — | — |
| [`Calibrate357.open_level`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L632) | — | — |
| [`Calibrate357.meet`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L672) | — | — |
| [`Calibrate357.different_cosines`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L689) | — | — |
| [`Calibrate357.nonreal_overlap`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L705) | Overlap at a nonreal reading, for every b in (1/3,1/2) and every a strictly between (1-b)/2 and 1/3. Both phases are nonreal, so both have principal angles strictly inside (-π,π). | — |
| [`Calibrate357.beyond`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L721) | — | — |
| [`Calibrate357.step`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L740) | — | — |
| [`Calibrate357.remove_base`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L748) | — | — |
| [`Calibrate357.zero_moments`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L753) | — | — |
| [`Calibrate357.match_base`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L777) | — | — |
| [`Calibrate357.finite_base`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L800) | — | — |
| [`Calibrate357.calibrates_from_returns`](../papers/relay-2026-12-29/Inside-R357/Calibrate.lean#L813) | Finite calibration from two return sequences with at most m distinct nonconstant bases each. The launch reading is k = 0. The two constant terms may differ. A single nonzero coefficient for an admitted nonconstant mode on the… | — |

## Inside-R357.Compare

[Open `papers/relay-2026-12-29/Inside-R357/Compare.lean`](../papers/relay-2026-12-29/Inside-R357/Compare.lean) · 88 lines · [Study](../papers/relay-2026-12-29/Inside-R357/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R357/Compare-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Compare357.normalize`](../papers/relay-2026-12-29/Inside-R357/Compare.lean#L12) | — | — |
| [`Compare357.phase_free`](../papers/relay-2026-12-29/Inside-R357/Compare.lean#L25) | — | — |
| [`Compare357.no_match`](../papers/relay-2026-12-29/Inside-R357/Compare.lean#L49) | — | — |
| [`Compare357.delayed`](../papers/relay-2026-12-29/Inside-R357/Compare.lean#L73) | — | — |

## Inside-R357.Echo

[Open `papers/relay-2026-12-29/Inside-R357/Echo.lean`](../papers/relay-2026-12-29/Inside-R357/Echo.lean) · 124 lines · [Study](../papers/relay-2026-12-29/Inside-R357/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R357/Echo-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Echo357.polar`](../papers/relay-2026-12-29/Inside-R357/Echo.lean#L16) | — | — |
| [`Echo357.balance`](../papers/relay-2026-12-29/Inside-R357/Echo.lean#L24) | — | — |
| [`Echo357.sandwich`](../papers/relay-2026-12-29/Inside-R357/Echo.lean#L34) | — | — |
| [`Echo357.test`](../papers/relay-2026-12-29/Inside-R357/Echo.lean#L46) | — | — |
| [`Echo357.intervene`](../papers/relay-2026-12-29/Inside-R357/Echo.lean#L76) | — | — |
| [`Echo357.four_readings`](../papers/relay-2026-12-29/Inside-R357/Echo.lean#L82) | — | — |
| [`Echo357.contraction`](../papers/relay-2026-12-29/Inside-R357/Echo.lean#L95) | D is positive for every contracted two-phase mode with nonzero launch weight. | — |
| [`Echo357.separation`](../papers/relay-2026-12-29/Inside-R357/Echo.lean#L101) | — | — |
| [`Echo357.excluded`](../papers/relay-2026-12-29/Inside-R357/Echo.lean#L109) | — | — |

## Inside-R357.Gram

[Open `papers/relay-2026-12-29/Inside-R357/Gram.lean`](../papers/relay-2026-12-29/Inside-R357/Gram.lean) · 136 lines · [Study](../papers/relay-2026-12-29/Inside-R357/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R357/Gram-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Gram357.self_one`](../papers/relay-2026-12-29/Inside-R357/Gram.lean#L29) | — | — |
| [`Gram357.real_switch`](../papers/relay-2026-12-29/Inside-R357/Gram.lean#L33) | — | — |
| [`Gram357.delta_conj`](../papers/relay-2026-12-29/Inside-R357/Gram.lean#L36) | — | — |
| [`Gram357.orthogonal`](../papers/relay-2026-12-29/Inside-R357/Gram.lean#L45) | — | — |
| [`Gram357.remove_middle`](../papers/relay-2026-12-29/Inside-R357/Gram.lean#L57) | — | — |
| [`Gram357.residual_sq`](../papers/relay-2026-12-29/Inside-R357/Gram.lean#L63) | — | — |
| [`Gram357.projection`](../papers/relay-2026-12-29/Inside-R357/Gram.lean#L86) | The two scaled orthogonal residuals have the same squared norm. Cauchy-Schwarz gives the closed disk, including its zero-radius case. | — |
| [`Gram357.orbit`](../papers/relay-2026-12-29/Inside-R357/Gram.lean#L116) | Stationarity follows from one iterated complex linear isometry. | — |

## Inside-R357.Six

[Open `papers/relay-2026-12-29/Inside-R357/Six.lean`](../papers/relay-2026-12-29/Inside-R357/Six.lean) · 102 lines · [Study](../papers/relay-2026-12-29/Inside-R357/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R357/Six-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Six357.plane_zero`](../papers/relay-2026-12-29/Inside-R357/Six.lean#L27) | — | — |
| [`Six357.expansion`](../papers/relay-2026-12-29/Inside-R357/Six.lean#L36) | — | — |
| [`Six357.factorization`](../papers/relay-2026-12-29/Inside-R357/Six.lean#L43) | The determinant has a second factor of 1-μ. | — |
| [`Six357.lower_bound`](../papers/relay-2026-12-29/Inside-R357/Six.lean#L51) | — | — |
| [`Six357.strictly_positive`](../papers/relay-2026-12-29/Inside-R357/Six.lean#L58) | — | — |
| [`Six357.zero_criterion`](../papers/relay-2026-12-29/Inside-R357/Six.lean#L64) | — | — |
| [`Six357.obstruction`](../papers/relay-2026-12-29/Inside-R357/Six.lean#L73) | — | — |
| [`Six357.six_readings`](../papers/relay-2026-12-29/Inside-R357/Six.lean#L84) | The six proposed entries are inconsistent even if t = 0. A separate assumption that μ is positive is unnecessary. | — |

## Inside-R357.Three

[Open `papers/relay-2026-12-29/Inside-R357/Three.lean`](../papers/relay-2026-12-29/Inside-R357/Three.lean) · 109 lines · [Study](../papers/relay-2026-12-29/Inside-R357/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R357/Three-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Three357.first`](../papers/relay-2026-12-29/Inside-R357/Three.lean#L16) | — | — |
| [`Three357.second`](../papers/relay-2026-12-29/Inside-R357/Three.lean#L19) | — | — |
| [`Three357.third`](../papers/relay-2026-12-29/Inside-R357/Three.lean#L24) | — | — |
| [`Three357.ratio_eq`](../papers/relay-2026-12-29/Inside-R357/Three.lean#L29) | — | — |
| [`Three357.upper`](../papers/relay-2026-12-29/Inside-R357/Three.lean#L35) | — | — |
| [`Three357.third_ratio`](../papers/relay-2026-12-29/Inside-R357/Three.lean#L41) | — | — |
| [`Three357.triple`](../papers/relay-2026-12-29/Inside-R357/Three.lean#L47) | — | — |
| [`Three357.visible`](../papers/relay-2026-12-29/Inside-R357/Three.lean#L73) | — | — |
| [`Three357.three_readings`](../papers/relay-2026-12-29/Inside-R357/Three.lean#L81) | — | — |

## Inside-R358.After

[Open `papers/relay-2026-12-29/Inside-R358/After.lean`](../papers/relay-2026-12-29/Inside-R358/After.lean) · 38 lines · [Study](../papers/relay-2026-12-29/Inside-R358/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R358/After-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`After358.pick`](../papers/relay-2026-12-29/Inside-R358/After.lean#L9) | — | — |
| [`After358.missed_event`](../papers/relay-2026-12-29/Inside-R358/After.lean#L14) | — | — |
| [`After358.quarter`](../papers/relay-2026-12-29/Inside-R358/After.lean#L23) | — | — |
| [`After358.saturate`](../papers/relay-2026-12-29/Inside-R358/After.lean#L29) | — | — |

## Inside-R358.Corner

[Open `papers/relay-2026-12-29/Inside-R358/Corner.lean`](../papers/relay-2026-12-29/Inside-R358/Corner.lean) · 40 lines · [Study](../papers/relay-2026-12-29/Inside-R358/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R358/Corner-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Corner358.row_count`](../papers/relay-2026-12-29/Inside-R358/Corner.lean#L29) | — | — |
| [`Corner358.all_corners`](../papers/relay-2026-12-29/Inside-R358/Corner.lean#L33) | — | — |

## Inside-R358.Loop

[Open `papers/relay-2026-12-29/Inside-R358/Loop.lean`](../papers/relay-2026-12-29/Inside-R358/Loop.lean) · 115 lines · [Study](../papers/relay-2026-12-29/Inside-R358/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R358/Loop-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Loop358.three_axes`](../papers/relay-2026-12-29/Inside-R358/Loop.lean#L14) | — | — |
| [`Loop358.negative_channel`](../papers/relay-2026-12-29/Inside-R358/Loop.lean#L23) | — | — |
| [`Loop358.cube`](../papers/relay-2026-12-29/Inside-R358/Loop.lean#L27) | — | — |
| [`Loop358.weights`](../papers/relay-2026-12-29/Inside-R358/Loop.lean#L33) | — | — |
| [`Loop358.attenuate`](../papers/relay-2026-12-29/Inside-R358/Loop.lean#L39) | — | — |
| [`Loop358.sign_mul`](../papers/relay-2026-12-29/Inside-R358/Loop.lean#L50) | — | — |
| [`Loop358.signed_bounds`](../papers/relay-2026-12-29/Inside-R358/Loop.lean#L53) | — | — |
| [`Loop358.all_links`](../papers/relay-2026-12-29/Inside-R358/Loop.lean#L78) | — | — |
| [`Loop358.complete`](../papers/relay-2026-12-29/Inside-R358/Loop.lean#L82) | — | — |
| [`Loop358.four_links`](../papers/relay-2026-12-29/Inside-R358/Loop.lean#L92) | — | — |

## Inside-R358.Price

[Open `papers/relay-2026-12-29/Inside-R358/Price.lean`](../papers/relay-2026-12-29/Inside-R358/Price.lean) · 119 lines · [Study](../papers/relay-2026-12-29/Inside-R358/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R358/Price-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Price358.telescope`](../papers/relay-2026-12-29/Inside-R358/Price.lean#L31) | — | — |
| [`Price358.unique_parity`](../papers/relay-2026-12-29/Inside-R358/Price.lean#L44) | — | — |
| [`Price358.same_component`](../papers/relay-2026-12-29/Inside-R358/Price.lean#L53) | — | — |
| [`Price358.sign_test`](../papers/relay-2026-12-29/Inside-R358/Price.lean#L64) | — | — |
| [`Price358.budget`](../papers/relay-2026-12-29/Inside-R358/Price.lean#L89) | — | — |

## Inside-R358.Quarter

[Open `papers/relay-2026-12-29/Inside-R358/Quarter.lean`](../papers/relay-2026-12-29/Inside-R358/Quarter.lean) · 127 lines · [Study](../papers/relay-2026-12-29/Inside-R358/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R358/Quarter-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Quarter358.gap_pos`](../papers/relay-2026-12-29/Inside-R358/Quarter.lean#L17) | — | — |
| [`Quarter358.gap_eq`](../papers/relay-2026-12-29/Inside-R358/Quarter.lean#L21) | — | — |
| [`Quarter358.gap_small`](../papers/relay-2026-12-29/Inside-R358/Quarter.lean#L25) | — | — |
| [`Quarter358.lower_product`](../papers/relay-2026-12-29/Inside-R358/Quarter.lean#L28) | — | — |
| [`Quarter358.upper_radius`](../papers/relay-2026-12-29/Inside-R358/Quarter.lean#L34) | — | — |
| [`Quarter358.sharp`](../papers/relay-2026-12-29/Inside-R358/Quarter.lean#L44) | — | — |
| [`Quarter358.amplitudes`](../papers/relay-2026-12-29/Inside-R358/Quarter.lean#L58) | — | — |
| [`Quarter358.saturate`](../papers/relay-2026-12-29/Inside-R358/Quarter.lean#L73) | — | — |
| [`Quarter358.averaged_phase`](../papers/relay-2026-12-29/Inside-R358/Quarter.lean#L79) | — | — |
| [`Quarter358.defect`](../papers/relay-2026-12-29/Inside-R358/Quarter.lean#L96) | — | — |
| [`Quarter358.certified`](../papers/relay-2026-12-29/Inside-R358/Quarter.lean#L109) | — | — |

## Inside-R358.Reference

[Open `papers/relay-2026-12-29/Inside-R358/Reference.lean`](../papers/relay-2026-12-29/Inside-R358/Reference.lean) · 63 lines · [Study](../papers/relay-2026-12-29/Inside-R358/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R358/Reference-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Reference358.quadrature`](../papers/relay-2026-12-29/Inside-R358/Reference.lean#L11) | — | — |
| [`Reference358.single`](../papers/relay-2026-12-29/Inside-R358/Reference.lean#L16) | — | — |
| [`Reference358.calibration_cut`](../papers/relay-2026-12-29/Inside-R358/Reference.lean#L36) | — | — |
| [`Reference358.main_cut`](../papers/relay-2026-12-29/Inside-R358/Reference.lean#L44) | — | — |
| [`Reference358.double`](../papers/relay-2026-12-29/Inside-R358/Reference.lean#L52) | — | — |

## Inside-R358.Sector

[Open `papers/relay-2026-12-29/Inside-R358/Sector.lean`](../papers/relay-2026-12-29/Inside-R358/Sector.lean) · 65 lines · [Study](../papers/relay-2026-12-29/Inside-R358/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R358/Sector-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Sector358.trace_limit`](../papers/relay-2026-12-29/Inside-R358/Sector.lean#L11) | — | — |
| [`Sector358.forced_weight`](../papers/relay-2026-12-29/Inside-R358/Sector.lean#L14) | — | — |
| [`Sector358.no_minority`](../papers/relay-2026-12-29/Inside-R358/Sector.lean#L19) | — | — |
| [`Sector358.perfect`](../papers/relay-2026-12-29/Inside-R358/Sector.lean#L24) | — | — |
| [`Sector358.loss_threshold`](../papers/relay-2026-12-29/Inside-R358/Sector.lean#L28) | — | — |
| [`Sector358.inverted_mix`](../papers/relay-2026-12-29/Inside-R358/Sector.lean#L38) | — | — |
| [`Sector358.ordinary_mix`](../papers/relay-2026-12-29/Inside-R358/Sector.lean#L41) | — | — |
| [`Sector358.min_visibility`](../papers/relay-2026-12-29/Inside-R358/Sector.lean#L44) | — | — |
| [`Sector358.entropy_comparison`](../papers/relay-2026-12-29/Inside-R358/Sector.lean#L48) | — | — |
| [`Sector358.finite_projection`](../papers/relay-2026-12-29/Inside-R358/Sector.lean#L51) | — | — |

## Inside-R359.Batch

[Open `papers/relay-2026-12-29/Inside-R359/Batch.lean`](../papers/relay-2026-12-29/Inside-R359/Batch.lean) · 93 lines · [Study](../papers/relay-2026-12-29/Inside-R359/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R359/Batch-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Batch359.mul_bound`](../papers/relay-2026-12-29/Inside-R359/Batch.lean#L8) | — | — |
| [`Batch359.optimal`](../papers/relay-2026-12-29/Inside-R359/Batch.lean#L16) | — | — |
| [`Batch359.need`](../papers/relay-2026-12-29/Inside-R359/Batch.lean#L26) | — | — |
| [`Batch359.attain`](../papers/relay-2026-12-29/Inside-R359/Batch.lean#L41) | — | — |
| [`Batch359.pair_covariance`](../papers/relay-2026-12-29/Inside-R359/Batch.lean#L54) | — | — |
| [`Batch359.independent`](../papers/relay-2026-12-29/Inside-R359/Batch.lean#L63) | — | — |
| [`Batch359.ratio_above`](../papers/relay-2026-12-29/Inside-R359/Batch.lean#L70) | — | — |
| [`Batch359.width_floor`](../papers/relay-2026-12-29/Inside-R359/Batch.lean#L75) | — | — |

## Inside-R359.Ceiling

[Open `papers/relay-2026-12-29/Inside-R359/Ceiling.lean`](../papers/relay-2026-12-29/Inside-R359/Ceiling.lean) · 91 lines · [Study](../papers/relay-2026-12-29/Inside-R359/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R359/Ceiling-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Ceiling359.product`](../papers/relay-2026-12-29/Inside-R359/Ceiling.lean#L9) | — | — |
| [`Ceiling359.envelope`](../papers/relay-2026-12-29/Inside-R359/Ceiling.lean#L16) | — | — |
| [`Ceiling359.feasible`](../papers/relay-2026-12-29/Inside-R359/Ceiling.lean#L22) | — | — |
| [`Ceiling359.first_gap`](../papers/relay-2026-12-29/Inside-R359/Ceiling.lean#L26) | — | — |
| [`Ceiling359.second_gap`](../papers/relay-2026-12-29/Inside-R359/Ceiling.lean#L33) | — | — |
| [`Ceiling359.absorb`](../papers/relay-2026-12-29/Inside-R359/Ceiling.lean#L38) | — | — |
| [`Ceiling359.construction`](../papers/relay-2026-12-29/Inside-R359/Ceiling.lean#L47) | — | — |
| [`Ceiling359.threshold`](../papers/relay-2026-12-29/Inside-R359/Ceiling.lean#L69) | — | — |
| [`Ceiling359.hidden`](../papers/relay-2026-12-29/Inside-R359/Ceiling.lean#L73) | — | — |

## Inside-R359.Contact

[Open `papers/relay-2026-12-29/Inside-R359/Contact.lean`](../papers/relay-2026-12-29/Inside-R359/Contact.lean) · 70 lines · [Study](../papers/relay-2026-12-29/Inside-R359/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R359/Contact-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Contact359.support`](../papers/relay-2026-12-29/Inside-R359/Contact.lean#L10) | — | — |
| [`Contact359.force`](../papers/relay-2026-12-29/Inside-R359/Contact.lean#L16) | — | — |
| [`Contact359.uniform_moments`](../papers/relay-2026-12-29/Inside-R359/Contact.lean#L23) | — | — |
| [`Contact359.uniform_product`](../papers/relay-2026-12-29/Inside-R359/Contact.lean#L28) | — | — |
| [`Contact359.obstruct`](../papers/relay-2026-12-29/Inside-R359/Contact.lean#L35) | — | — |
| [`Contact359.compress`](../papers/relay-2026-12-29/Inside-R359/Contact.lean#L41) | — | — |
| [`Contact359.change`](../papers/relay-2026-12-29/Inside-R359/Contact.lean#L53) | — | — |

## Inside-R359.Joint

[Open `papers/relay-2026-12-29/Inside-R359/Joint.lean`](../papers/relay-2026-12-29/Inside-R359/Joint.lean) · 89 lines · [Study](../papers/relay-2026-12-29/Inside-R359/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R359/Joint-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Joint359.norm_cost`](../papers/relay-2026-12-29/Inside-R359/Joint.lean#L6) | — | — |
| [`Joint359.joint`](../papers/relay-2026-12-29/Inside-R359/Joint.lean#L15) | — | — |
| [`Joint359.envelope`](../papers/relay-2026-12-29/Inside-R359/Joint.lean#L23) | — | — |
| [`Joint359.stable`](../papers/relay-2026-12-29/Inside-R359/Joint.lean#L28) | — | — |
| [`Joint359.exact_value`](../papers/relay-2026-12-29/Inside-R359/Joint.lean#L39) | — | — |
| [`Joint359.cap`](../papers/relay-2026-12-29/Inside-R359/Joint.lean#L45) | — | — |
| [`Joint359.infer`](../papers/relay-2026-12-29/Inside-R359/Joint.lean#L50) | — | — |
| [`Joint359.corner_sign`](../papers/relay-2026-12-29/Inside-R359/Joint.lean#L61) | — | — |
| [`Joint359.supply`](../papers/relay-2026-12-29/Inside-R359/Joint.lean#L66) | — | — |

## Inside-R359.Record

[Open `papers/relay-2026-12-29/Inside-R359/Record.lean`](../papers/relay-2026-12-29/Inside-R359/Record.lean) · 66 lines · [Study](../papers/relay-2026-12-29/Inside-R359/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R359/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record359.opposite`](../papers/relay-2026-12-29/Inside-R359/Record.lean#L12) | — | — |
| [`Record359.weight`](../papers/relay-2026-12-29/Inside-R359/Record.lean#L25) | — | — |
| [`Record359.distinguish`](../papers/relay-2026-12-29/Inside-R359/Record.lean#L29) | — | — |
| [`Record359.no_record`](../papers/relay-2026-12-29/Inside-R359/Record.lean#L34) | — | — |
| [`Record359.perfect`](../papers/relay-2026-12-29/Inside-R359/Record.lean#L38) | — | — |
| [`Record359.every_input`](../papers/relay-2026-12-29/Inside-R359/Record.lean#L42) | — | — |
| [`Record359.matched`](../papers/relay-2026-12-29/Inside-R359/Record.lean#L45) | — | — |
| [`Record359.odds`](../papers/relay-2026-12-29/Inside-R359/Record.lean#L51) | — | — |

## Inside-R360.Clock

[Open `papers/relay-2026-12-29/Inside-R360/Clock.lean`](../papers/relay-2026-12-29/Inside-R360/Clock.lean) · 75 lines · [Study](../papers/relay-2026-12-29/Inside-R360/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R360/Clock-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Clock360.quadratic_cancel`](../papers/relay-2026-12-29/Inside-R360/Clock.lean#L12) | — | — |
| [`Clock360.quadratic_check`](../papers/relay-2026-12-29/Inside-R360/Clock.lean#L17) | — | — |
| [`Clock360.double_difference`](../papers/relay-2026-12-29/Inside-R360/Clock.lean#L23) | — | — |
| [`Clock360.calibration`](../papers/relay-2026-12-29/Inside-R360/Clock.lean#L28) | — | — |
| [`Clock360.cancellation`](../papers/relay-2026-12-29/Inside-R360/Clock.lean#L34) | — | — |
| [`Clock360.nulling`](../papers/relay-2026-12-29/Inside-R360/Clock.lean#L37) | — | — |
| [`Clock360.recovery`](../papers/relay-2026-12-29/Inside-R360/Clock.lean#L41) | — | — |
| [`Clock360.invisible`](../papers/relay-2026-12-29/Inside-R360/Clock.lean#L48) | — | — |
| [`Clock360.redistribution`](../papers/relay-2026-12-29/Inside-R360/Clock.lean#L50) | — | — |
| [`Clock360.clock_rectangle`](../papers/relay-2026-12-29/Inside-R360/Clock.lean#L53) | — | — |
| [`Clock360.same_total`](../papers/relay-2026-12-29/Inside-R360/Clock.lean#L56) | — | — |
| [`Clock360.slope_shift`](../papers/relay-2026-12-29/Inside-R360/Clock.lean#L59) | — | — |

## Inside-R360.Late

[Open `papers/relay-2026-12-29/Inside-R360/Late.lean`](../papers/relay-2026-12-29/Inside-R360/Late.lean) · 91 lines · [Study](../papers/relay-2026-12-29/Inside-R360/README.md) · [Compiler report](../papers/relay-2026-12-29/Inside-R360/Late-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Late360.determinant`](../papers/relay-2026-12-29/Inside-R360/Late.lean#L8) | — | — |
| [`Late360.identity`](../papers/relay-2026-12-29/Inside-R360/Late.lean#L15) | — | — |
| [`Late360.sharper`](../papers/relay-2026-12-29/Inside-R360/Late.lean#L20) | — | — |
| [`Late360.centered`](../papers/relay-2026-12-29/Inside-R360/Late.lean#L27) | — | — |
| [`Late360.rigid`](../papers/relay-2026-12-29/Inside-R360/Late.lean#L35) | — | — |
| [`Late360.gram_chsh`](../papers/relay-2026-12-29/Inside-R360/Late.lean#L41) | — | — |
| [`Late360.sign_table`](../papers/relay-2026-12-29/Inside-R360/Late.lean#L46) | — | — |
| [`Late360.angle_budget`](../papers/relay-2026-12-29/Inside-R360/Late.lean#L49) | — | — |
| [`Late360.table_gap`](../papers/relay-2026-12-29/Inside-R360/Late.lean#L61) | — | — |
| [`Late360.column`](../papers/relay-2026-12-29/Inside-R360/Late.lean#L67) | — | — |

## Load-R351.Load

[Open `papers/relay-2026-12-29/Load-R351/Load.lean`](../papers/relay-2026-12-29/Load-R351/Load.lean) · 258 lines · [Study](../papers/relay-2026-12-29/Load-R351/README.md) · [Compiler report](../papers/relay-2026-12-29/Load-R351/Load-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Load351.separate`](../papers/relay-2026-12-29/Load-R351/Load.lean#L26) | — | — |
| [`Load351.square_gap`](../papers/relay-2026-12-29/Load-R351/Load.lean#L45) | — | — |
| [`Load351.contrast`](../papers/relay-2026-12-29/Load-R351/Load.lean#L61) | — | — |
| [`Load351.ceiling`](../papers/relay-2026-12-29/Load-R351/Load.lean#L71) | — | — |
| [`Load351.response_bounds`](../papers/relay-2026-12-29/Load-R351/Load.lean#L81) | — | — |
| [`Load351.continuum`](../papers/relay-2026-12-29/Load-R351/Load.lean#L92) | — | — |
| [`Load351.frequency`](../papers/relay-2026-12-29/Load-R351/Load.lean#L105) | — | — |
| [`Load351.denominator`](../papers/relay-2026-12-29/Load-R351/Load.lean#L118) | — | — |
| [`Load351.approximation`](../papers/relay-2026-12-29/Load-R351/Load.lean#L128) | — | — |
| [`Load351.sampled`](../papers/relay-2026-12-29/Load-R351/Load.lean#L145) | — | — |
| [`Load351.sample_zero`](../papers/relay-2026-12-29/Load-R351/Load.lean#L169) | — | — |
| [`Load351.schedule`](../papers/relay-2026-12-29/Load-R351/Load.lean#L174) | — | — |
| [`Load351.delay`](../papers/relay-2026-12-29/Load-R351/Load.lean#L188) | A converse. Before a time of order 1/δ the star/endpoint contrast cannot exceed a fixed threshold. The bound holds at every real time. | — |

## Load-R351.Ratio

[Open `papers/relay-2026-12-29/Load-R351/Ratio.lean`](../papers/relay-2026-12-29/Load-R351/Ratio.lean) · 277 lines · [Study](../papers/relay-2026-12-29/Load-R351/README.md) · [Compiler report](../papers/relay-2026-12-29/Load-R351/Ratio-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Ratio351.affine`](../papers/relay-2026-12-29/Load-R351/Ratio.lean#L23) | The baseline must pass through the same readout as the three traces. | — |
| [`Ratio351.affine_defined`](../papers/relay-2026-12-29/Load-R351/Ratio.lean#L32) | — | — |
| [`Ratio351.cancel`](../papers/relay-2026-12-29/Load-R351/Ratio.lean#L40) | Cancel the common eighth power away from zero. The separate nonvanishing conclusion below prevents reliance on the totalized value of division. | — |
| [`Ratio351.scaled`](../papers/relay-2026-12-29/Load-R351/Ratio.lean#L47) | — | — |
| [`Ratio351.power_zero`](../papers/relay-2026-12-29/Load-R351/Ratio.lean#L76) | — | — |
| [`Ratio351.bounded`](../papers/relay-2026-12-29/Load-R351/Ratio.lean#L81) | — | — |
| [`Ratio351.from_limit`](../papers/relay-2026-12-29/Load-R351/Ratio.lean#L97) | — | — |
| [`Ratio351.identify`](../papers/relay-2026-12-29/Load-R351/Ratio.lean#L102) | — | — |
| [`Ratio351.higher_affine`](../papers/relay-2026-12-29/Load-R351/Ratio.lean#L137) | — | — |
| [`Ratio351.tail_limit`](../papers/relay-2026-12-29/Load-R351/Ratio.lean#L156) | — | — |
| [`Ratio351.third_difference`](../papers/relay-2026-12-29/Load-R351/Ratio.lean#L165) | — | — |
| [`Ratio351.identify_higher`](../papers/relay-2026-12-29/Load-R351/Ratio.lean#L172) | — | — |
| [`Ratio351.incidence`](../papers/relay-2026-12-29/Load-R351/Ratio.lean#L220) | — | — |
| [`Ratio351.table`](../papers/relay-2026-12-29/Load-R351/Ratio.lean#L227) | — | — |
| [`Ratio351.mixed`](../papers/relay-2026-12-29/Load-R351/Ratio.lean#L237) | For two separately addressable neighbours the mixed coefficient cancels unequal actuator magnitudes. Any constant and single-actuator terms in the sixth-order coefficient are included in D and H. The common gain g and clock… | — |

## Shared-records-R335.Order

[Open `papers/relay-2026-12-29/Shared-records-R335/Order.lean`](../papers/relay-2026-12-29/Shared-records-R335/Order.lean) · 121 lines · [Study](../papers/relay-2026-12-29/Shared-records-R335/Shared.md) · [Compiler report](../papers/relay-2026-12-29/Shared-records-R335/Order-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Order335.count`](../papers/relay-2026-12-29/Shared-records-R335/Order.lean#L25) | — | — |
| [`Order335.partition`](../papers/relay-2026-12-29/Shared-records-R335/Order.lean#L39) | — | — |
| [`Order335.productBound`](../papers/relay-2026-12-29/Shared-records-R335/Order.lean#L51) | — | — |
| [`Order335.bound`](../papers/relay-2026-12-29/Shared-records-R335/Order.lean#L57) | — | — |
| [`Order335.oddFloor`](../papers/relay-2026-12-29/Shared-records-R335/Order.lean#L64) | — | — |
| [`Order335.oddBound`](../papers/relay-2026-12-29/Shared-records-R335/Order.lean#L68) | — | — |
| [`Order335.sharp`](../papers/relay-2026-12-29/Shared-records-R335/Order.lean#L75) | An explicit sharp witness with integer scores and a half-integer centre. | — |
| [`Order335.strictDrop`](../papers/relay-2026-12-29/Shared-records-R335/Order.lean#L105) | — | — |

## Six-comparisons-R334.Labels

[Open `papers/relay-2026-12-29/Six-comparisons-R334/Labels.lean`](../papers/relay-2026-12-29/Six-comparisons-R334/Labels.lean) · 30 lines · [Study](../papers/relay-2026-12-29/Six-comparisons-R334/README.md) · [Compiler report](../papers/relay-2026-12-29/Six-comparisons-R334/Labels-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`OrderedLabels334.slots`](../papers/relay-2026-12-29/Six-comparisons-R334/Labels.lean#L12) | — | — |
| [`OrderedLabels334.minimum`](../papers/relay-2026-12-29/Six-comparisons-R334/Labels.lean#L22) | — | — |

## Six-comparisons-R334.Local

[Open `papers/relay-2026-12-29/Six-comparisons-R334/Local.lean`](../papers/relay-2026-12-29/Six-comparisons-R334/Local.lean) · 104 lines · [Study](../papers/relay-2026-12-29/Six-comparisons-R334/README.md) · [Compiler report](../papers/relay-2026-12-29/Six-comparisons-R334/Local-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Local334.bounds`](../papers/relay-2026-12-29/Six-comparisons-R334/Local.lean#L17) | — | — |
| [`Local334.straddle`](../papers/relay-2026-12-29/Six-comparisons-R334/Local.lean#L23) | If all three forward events occur, two of the new readings straddle an old reading. Only the orientations of the three tests matter. | — |
| [`Local334.six`](../papers/relay-2026-12-29/Six-comparisons-R334/Local.lean#L38) | — | — |
| [`Local334.sharp`](../papers/relay-2026-12-29/Six-comparisons-R334/Local.lean#L63) | Two forward hits and no reverse hits. | — |
| [`Local334.mixture`](../papers/relay-2026-12-29/Six-comparisons-R334/Local.lean#L75) | — | — |
| [`Local334.margin`](../papers/relay-2026-12-29/Six-comparisons-R334/Local.lean#L90) | Z and V are the average forward and reverse hit rates per test. | — |

## Source-R352.Fill

[Open `papers/relay-2026-12-29/Source-R352/Fill.lean`](../papers/relay-2026-12-29/Source-R352/Fill.lean) · 250 lines · [Study](../papers/relay-2026-12-29/Source-R352/README.md) · [Compiler report](../papers/relay-2026-12-29/Source-R352/Fill-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Fill352.count`](../papers/relay-2026-12-29/Source-R352/Fill.lean#L23) | Only the product m matters in this dimension calculation. | — |
| [`Fill352.packed`](../papers/relay-2026-12-29/Source-R352/Fill.lean#L29) | — | — |
| [`Fill352.threshold`](../papers/relay-2026-12-29/Source-R352/Fill.lean#L34) | — | — |
| [`Fill352.majority`](../papers/relay-2026-12-29/Source-R352/Fill.lean#L59) | In the two-copy regime, a strict majority requires positive overlap and enough combined register capacity. | — |
| [`Fill352.attain`](../papers/relay-2026-12-29/Source-R352/Fill.lean#L67) | — | — |
| [`Fill352.optimal`](../papers/relay-2026-12-29/Source-R352/Fill.lean#L74) | — | — |
| [`Fill352.maximum`](../papers/relay-2026-12-29/Source-R352/Fill.lean#L88) | — | — |
| [`Fill352.spectral`](../papers/relay-2026-12-29/Source-R352/Fill.lean#L100) | A set of highest-valued modes need not be unique at a tie. The threshold t separates selected and unselected values. No sign condition on either. | — |
| [`Fill352.band_mass`](../papers/relay-2026-12-29/Source-R352/Fill.lean#L117) | — | — |
| [`Fill352.diagonal_nonnegative`](../papers/relay-2026-12-29/Source-R352/Fill.lean#L141) | — | — |
| [`Fill352.occupied`](../papers/relay-2026-12-29/Source-R352/Fill.lean#L147) | — | — |
| [`Fill352.amount_eq`](../papers/relay-2026-12-29/Source-R352/Fill.lean#L179) | — | — |
| [`Fill352.spectral_bound`](../papers/relay-2026-12-29/Source-R352/Fill.lean#L185) | — | — |
| [`Fill352.two_bands`](../papers/relay-2026-12-29/Source-R352/Fill.lean#L194) | — | — |
| [`Fill352.fill_modes`](../papers/relay-2026-12-29/Source-R352/Fill.lean#L206) | Filling the chosen modes attains the upper bound, including ties. | — |

## Source-R352.Pack

[Open `papers/relay-2026-12-29/Source-R352/Pack.lean`](../papers/relay-2026-12-29/Source-R352/Pack.lean) · 299 lines · [Study](../papers/relay-2026-12-29/Source-R352/README.md) · [Compiler report](../papers/relay-2026-12-29/Source-R352/Pack-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Pack352.below`](../papers/relay-2026-12-29/Source-R352/Pack.lean#L18) | — | — |
| [`Pack352.above`](../papers/relay-2026-12-29/Source-R352/Pack.lean#L28) | — | — |
| [`Pack352.choose_mass`](../papers/relay-2026-12-29/Source-R352/Pack.lean#L38) | — | — |
| [`Pack352.arrange`](../papers/relay-2026-12-29/Source-R352/Pack.lean#L60) | — | — |
| [`Pack352.pack`](../papers/relay-2026-12-29/Source-R352/Pack.lean#L92) | — | — |
| [`Pack352.offset`](../papers/relay-2026-12-29/Source-R352/Pack.lean#L104) | With one-based row and bin numbering, a positive intersection implies i ≤ j ≤ i+M. | — |
| [`Pack352.rectangle`](../papers/relay-2026-12-29/Source-R352/Pack.lean#L117) | — | — |
| [`Pack352.row`](../papers/relay-2026-12-29/Source-R352/Pack.lean#L123) | — | — |
| [`Pack352.column`](../papers/relay-2026-12-29/Source-R352/Pack.lean#L137) | — | — |
| [`Pack352.unique_label`](../papers/relay-2026-12-29/Source-R352/Pack.lean#L156) | Distinct occupied columns at one row cannot reuse a label. Distinct rows at one column cannot reuse a label either. | — |
| [`Pack352.label_sum`](../papers/relay-2026-12-29/Source-R352/Pack.lean#L172) | — | — |
| [`Pack352.isometry`](../papers/relay-2026-12-29/Source-R352/Pack.lean#L187) | — | — |
| [`Pack352.reduced`](../papers/relay-2026-12-29/Source-R352/Pack.lean#L206) | Unnormalized partial trace over the blank register. Dividing the joint projection by D divides this diagonal by D too. | — |
| [`Pack352.construct`](../papers/relay-2026-12-29/Source-R352/Pack.lean#L231) | Starting with the list of rescaled eigenvalues, construct the full set of orthonormal output columns and its reduced diagonal in the chosen permutation of system coordinates. Extending to a unitary is separate. | — |

## Tally-R349.Answer

[Open `papers/relay-2026-12-29/Tally-R349/Answer.lean`](../papers/relay-2026-12-29/Tally-R349/Answer.lean) · 72 lines · [Study](../papers/relay-2026-12-29/Tally-R349/README.md) · [Compiler report](../papers/relay-2026-12-29/Tally-R349/Answer-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Answer349.square`](../papers/relay-2026-12-29/Tally-R349/Answer.lean#L15) | — | — |
| [`Answer349.unit`](../papers/relay-2026-12-29/Tally-R349/Answer.lean#L19) | — | — |
| [`Answer349.tuned`](../papers/relay-2026-12-29/Tally-R349/Answer.lean#L23) | — | — |
| [`Answer349.expand`](../papers/relay-2026-12-29/Tally-R349/Answer.lean#L33) | — | — |
| [`Answer349.star_case`](../papers/relay-2026-12-29/Tally-R349/Answer.lean#L49) | — | — |
| [`Answer349.triangle_case`](../papers/relay-2026-12-29/Tally-R349/Answer.lean#L57) | — | — |

## Tally-R349.Congruence

[Open `papers/relay-2026-12-29/Tally-R349/Congruence.lean`](../papers/relay-2026-12-29/Tally-R349/Congruence.lean) · 67 lines · [Study](../papers/relay-2026-12-29/Tally-R349/README.md) · [Compiler report](../papers/relay-2026-12-29/Tally-R349/Congruence-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Congruence349.bond`](../papers/relay-2026-12-29/Tally-R349/Congruence.lean#L20) | — | — |
| [`Congruence349.propagate`](../papers/relay-2026-12-29/Tally-R349/Congruence.lean#L27) | The mod-three equations after incorporating any commuting plate in each step. | — |
| [`Congruence349.three`](../papers/relay-2026-12-29/Tally-R349/Congruence.lean#L40) | — | — |
| [`Congruence349.square_gap`](../papers/relay-2026-12-29/Tally-R349/Congruence.lean#L47) | — | — |
| [`Congruence349.impossible`](../papers/relay-2026-12-29/Tally-R349/Congruence.lean#L52) | — | — |

## Tally-R349.Mix

[Open `papers/relay-2026-12-29/Tally-R349/Mix.lean`](../papers/relay-2026-12-29/Tally-R349/Mix.lean) · 107 lines · [Study](../papers/relay-2026-12-29/Tally-R349/README.md) · [Compiler report](../papers/relay-2026-12-29/Tally-R349/Mix-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Mix349.unit_row`](../papers/relay-2026-12-29/Tally-R349/Mix.lean#L24) | — | — |
| [`Mix349.rotation`](../papers/relay-2026-12-29/Tally-R349/Mix.lean#L30) | Preservation of inner products and of oriented area. | — |
| [`Mix349.split_root`](../papers/relay-2026-12-29/Tally-R349/Mix.lean#L46) | — | — |
| [`Mix349.left_input`](../papers/relay-2026-12-29/Tally-R349/Mix.lean#L54) | The old j channel, with the absent j=t predecessor handled explicitly. | — |
| [`Mix349.right_input`](../papers/relay-2026-12-29/Tally-R349/Mix.lean#L67) | — | — |
| [`Mix349.compress`](../papers/relay-2026-12-29/Tally-R349/Mix.lean#L80) | The rotation has no dependence on either amplitude. | — |

## Three-observers-R334.Detour

[Open `papers/relay-2026-12-29/Three-observers-R334/Detour.lean`](../papers/relay-2026-12-29/Three-observers-R334/Detour.lean) · 27 lines · [Study](../papers/relay-2026-12-29/Three-observers-R334/README.md) · [Compiler report](../papers/relay-2026-12-29/Three-observers-R334/Detour-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Detour334.chord`](../papers/relay-2026-12-29/Three-observers-R334/Detour.lean#L12) | — | — |
| [`Detour334.detour`](../papers/relay-2026-12-29/Three-observers-R334/Detour.lean#L15) | — | — |

## Three-observers-R334.Sheets

[Open `papers/relay-2026-12-29/Three-observers-R334/Sheets.lean`](../papers/relay-2026-12-29/Three-observers-R334/Sheets.lean) · 71 lines · [Study](../papers/relay-2026-12-29/Three-observers-R334/README.md) · [Compiler report](../papers/relay-2026-12-29/Three-observers-R334/Sheets-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Sheets334.doubleCount`](../papers/relay-2026-12-29/Three-observers-R334/Sheets.lean#L20) | Count the same incidence pairs in the two possible orders. | — |
| [`Sheets334.vertices`](../papers/relay-2026-12-29/Three-observers-R334/Sheets.lean#L28) | At least three distinct faces per vertex and at most three selected vertices per face. Faces may contain vertices outside S. | — |
| [`Sheets334.areaUpper`](../papers/relay-2026-12-29/Three-observers-R334/Sheets.lean#L43) | A lower bound per face and an upper bound on their total area give the quadratic upper estimate for the selected vertex count. | — |
| [`Sheets334.areaLower`](../papers/relay-2026-12-29/Three-observers-R334/Sheets.lean#L59) | Rearrange the supplied disk area inequality. | — |
