# R192–R236 · From shared geometry to a detector that gravitates

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../papers/relay-2026-12-26/)

R192–R203 ask when records constrain geometry and the energy of a moving clock. R204–R212 test what a laboratory can infer from collisions and calibrated preparations. R213–R225 examine waves, motion and the cost of a physical record. R226–R236 ask how gravitating matter, clocks and detectors can distinguish proposed laws. Lean checks selected mathematical steps. The physical models, hypotheses and analytical arguments are given in the studies.

[Read the collection](../papers/relay-2026-12-26/README.md) · [Find a study](#guides-and-checks) · [Browse declarations](#lean-sources)

## What the formal steps establish

**Geometry.** In [R192](../papers/relay-2026-12-26/Inside-R192/Current.md), [`CurrentLaw.currentsSelectForm`](../papers/relay-2026-12-26/Inside-R192/CurrentLaw.lean#L107) gives a unique symmetric form under the current, midpoint and spanning assumptions. In [R213](../papers/relay-2026-12-26/Inside-R213/Alignment.md), [`Alignment213.two_way_iff`](../papers/relay-2026-12-26/Inside-R213/Alignment.lean#L54) equates two inequalities with equality of the directional roots. The physical argument for testing those inequalities is in the [wave study](../papers/relay-2026-12-26/Inside-R213/README.md).

**Collisions.** [`Bridge.separation`](../papers/relay-2026-12-26/Inside-R207/Bridge.lean#L60) converts a separation of approximable probes into a lower bound on the readout distance. [R207](../papers/relay-2026-12-26/Inside-R207/OneBit.md) explains which preparations and repeated measurements would supply the probes.

**Matter and clocks.** In [R226](../papers/relay-2026-12-26/Inside-R226/Checks.md), [`Rulers226.quartic_rigidity`](../papers/relay-2026-12-26/Inside-R226/Rulers.lean#L86) fixes polynomial coefficients given two identities at five or more distinct points. The [metric comparison](../papers/relay-2026-12-26/Inside-R226/Carrier.md) has separate physical assumptions.

**Finite records.** [`Record234.communication`](../papers/relay-2026-12-26/Inside-R234/Record.lean#L113) characterizes continuous maps between metric spaces by the existence of robust finite approximations on every compact set. [`Record235.finite_probes`](../papers/relay-2026-12-26/Inside-R235/Record.lean#L19) gives a finite menu and a positive tolerance for each required precision when continuous probes determine a continuous target on a compact set. The [clock reconstruction](../papers/relay-2026-12-26/Inside-R235/Clocks.md) must justify the separation property in its own setting.

**Detector cost.** [`Record236.resource`](../papers/relay-2026-12-26/Inside-R236/Record.lean#L64) takes a bound on the squared gap and a bound relating success to that gap as premises. At 75% success it gives a budget lower bound proportional to the square of the frequency index when coupling and energy are fixed. Read [the cost argument](../papers/relay-2026-12-26/Inside-R236/Cost.md) for those premises and [the detector construction](../papers/relay-2026-12-26/Inside-R236/Record.md) for the reduced model.

Counts credit each source once. The [index builder](build_index.py) compares the 8 reused sources and their reports with the earlier copies before omitting 49 repeated declarations from these totals. The index checks saved dependency reports. Each study’s Checks link explains how to rerun Lean.

## Guides and checks

| Guide | Study | Replay | Named results |
| --- | --- | --- | ---: |
| [R192](../papers/relay-2026-12-26/R192.md) | [R192 · Can observers recover geometry from what they count?](../papers/relay-2026-12-26/Inside-R192/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R192/Checks.md) | 62 |
| [R193](../papers/relay-2026-12-26/R193.md) | [R193 · Why should different kinds of matter share one geometry?](../papers/relay-2026-12-26/Inside-R193/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R193/Checks.md) | 56 |
| [R194](../papers/relay-2026-12-26/R194.md) | [Can the observer hide the energy bill?](../papers/relay-2026-12-26/Inside-R194/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R194/README.md#verify-the-work) | 22 |
| [R195](../papers/relay-2026-12-26/R195.md) | [What would force different kinds of matter to agree on a geometry?](../papers/relay-2026-12-26/Inside-R195/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R195/Checks.md) | 25 |
| [R196](../papers/relay-2026-12-26/R196.md) | [R196 · The first exit for a moving clock](../papers/relay-2026-12-26/Inside-R196/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R196/Checks.md) | 31 |
| [R197](../papers/relay-2026-12-26/R197.md) | [R197 · What can an observer learn before a clock fails?](../papers/relay-2026-12-26/Inside-R197/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R197/Checks.md) | 22 |
| [R198](../papers/relay-2026-12-26/R198.md) | [R198 · What survives when the sharp clock disappears?](../papers/relay-2026-12-26/Inside-R198/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R198/Checks.md) | 16 |
| [R199](../papers/relay-2026-12-26/R199.md) | [R199 · What does a reliable record actually force?](../papers/relay-2026-12-26/Inside-R199/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R199/Checks.md) | 28 |
| [R200](../papers/relay-2026-12-26/R200.md) | [R200 · What fixes the energy of a moving particle?](../papers/relay-2026-12-26/Inside-R200/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R200/Checks.md) | 22 |
| [R201](../papers/relay-2026-12-26/R201.md) | [R201 · Why should different particles obey the same energy law?](../papers/relay-2026-12-26/Inside-R201/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R201/Checks.md) | 26 |
| [R202](../papers/relay-2026-12-26/R202.md) | [R202 · When can a hidden reaction be detected?](../papers/relay-2026-12-26/Inside-R202/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R202/Checks.md) | 14 |
| [R203](../papers/relay-2026-12-26/R203.md) | [R203 · Can a stable clock follow every signal?](../papers/relay-2026-12-26/Inside-R203/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R203/Checks.md) | 26 |
| [R204](../papers/relay-2026-12-26/R204.md) | [What can an observer learn from a single laboratory?](../papers/relay-2026-12-26/Inside-R204/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R204/Checks.md) | 27 |
| [R205](../papers/relay-2026-12-26/R205.md) | [What a particle count can miss](../papers/relay-2026-12-26/Inside-R205/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R205/Checks.md) | 30 |
| [R206](../papers/relay-2026-12-26/R206.md) | [R206 · What can an observer learn from a collision?](../papers/relay-2026-12-26/Inside-R206/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R206/Checks.md) | 68 |
| [R207](../papers/relay-2026-12-26/R207.md) | [Can an observer inside a collision experiment recover the law?](../papers/relay-2026-12-26/Inside-R207/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R207/Checks.md) | 104 |
| [R208](../papers/relay-2026-12-26/R208.md) | [What can a laboratory inside the world learn?](../papers/relay-2026-12-26/Inside-R208/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R208/Checks.md) | 106 |
| [R209](../papers/relay-2026-12-26/R209.md) | [What can be learned when every energy is possible?](../papers/relay-2026-12-26/Inside-R209/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R209/Checks.md) | 56 |
| [R210](../papers/relay-2026-12-26/R210.md) | [What can an observer learn with a battery made of matter?](../papers/relay-2026-12-26/Inside-R210/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R210/Checks.md) | 35 |
| [R211](../papers/relay-2026-12-26/R211.md) | [Why should different experiments share a spacetime?](../papers/relay-2026-12-26/Inside-R211/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R211/Checks.md) | 40 |
| [R212](../papers/relay-2026-12-26/R212.md) | [How much of the law follows from a shared speed limit?](../papers/relay-2026-12-26/Inside-R212/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R212/Checks.md) | 14 |
| [R213](../papers/relay-2026-12-26/R213.md) | [R213 · When do interacting waves have to agree on one geometry?](../papers/relay-2026-12-26/Inside-R213/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R213/Checks.md) | 61 |
| [R214](../papers/relay-2026-12-26/R214.md) | [R214 · How much of a world can one field reveal?](../papers/relay-2026-12-26/Inside-R214/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R214/Checks.md) | 68 |
| [R215](../papers/relay-2026-12-26/R215.md) | [R215 · Which worlds can keep a record?](../papers/relay-2026-12-26/Inside-R215/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R215/Checks.md) | 37 |
| [R216](../papers/relay-2026-12-26/R216.md) | [R216 · Can two clocks travel as one?](../papers/relay-2026-12-26/Inside-R216/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R216/Checks.md) | 44 |
| [R217](../papers/relay-2026-12-26/R217.md) | [Can a moving observer still read every part of its clock?](../papers/relay-2026-12-26/Inside-R217/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R217/Checks.md) | 32 |
| [R218](../papers/relay-2026-12-26/R218.md) | [What one field can tell an observer about the rest](../papers/relay-2026-12-26/Inside-R218/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R218/Checks.md) | 22 |
| [R219](../papers/relay-2026-12-26/R219.md) | [Can a recorder discover the waves that move it?](../papers/relay-2026-12-26/Inside-R219/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R219/Checks.md) | 17 |
| [R220](../papers/relay-2026-12-26/R220.md) | [How much of the world can reach a finite observer?](../papers/relay-2026-12-26/Inside-R220/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R220/Checks.md) | 15 |
| [R221](../papers/relay-2026-12-26/R221.md) | [Can a physical observer write its own decision?](../papers/relay-2026-12-26/Inside-R221/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R221/Checks.md) | 11 |
| [R222](../papers/relay-2026-12-26/R222.md) | [When the observer travels with the experiment](../papers/relay-2026-12-26/Inside-R222/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R222/Checks.md) | 19 |
| [R223](../papers/relay-2026-12-26/R223.md) | [Which universe lets its observers trade places?](../papers/relay-2026-12-26/Inside-R223/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R223/Checks.md) | 14 |
| [R224](../papers/relay-2026-12-26/R224.md) | [What forces clocks and matter to share a geometry?](../papers/relay-2026-12-26/Inside-R224/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R224/Checks.md) | 13 |
| [R225](../papers/relay-2026-12-26/R225.md) | [Can a signal determine its own geometry?](../papers/relay-2026-12-26/Inside-R225/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R225/Checks.md) | 20 |
| [R226](../papers/relay-2026-12-26/R226.md) | [The matter carrying the record can distinguish two clocks](../papers/relay-2026-12-26/Inside-R226/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R226/Checks.md) | 27 |
| [R227](../papers/relay-2026-12-26/R227.md) | [The recorder is part of the experiment](../papers/relay-2026-12-26/Inside-R227/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R227/Checks.md) | 27 |
| [R228](../papers/relay-2026-12-26/R228.md) | [Which gravity wrote the record?](../papers/relay-2026-12-26/Inside-R228/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R228/Checks.md) | 16 |
| [R229](../papers/relay-2026-12-26/R229.md) | [Gravity in a room that is not perfectly uniform](../papers/relay-2026-12-26/Inside-R229/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R229/Checks.md) | 6 |
| [R230](../papers/relay-2026-12-26/R230.md) | [Who counts when gravity is averaged?](../papers/relay-2026-12-26/Inside-R230/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R230/Checks.md) | 7 |
| [R231](../papers/relay-2026-12-26/R231.md) | [Can two gravity laws give the same observers the same records?](../papers/relay-2026-12-26/Inside-R231/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R231/Checks.md) | 10 |
| [R232](../papers/relay-2026-12-26/R232.md) | [Which laws can an observer inside the universe tell apart?](../papers/relay-2026-12-26/Inside-R232/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R232/Checks.md) | 14 |
| [R233](../papers/relay-2026-12-26/R233.md) | [What does a moving observer force gravity to do?](../papers/relay-2026-12-26/Inside-R233/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R233/Checks.md) | 20 |
| [R234](../papers/relay-2026-12-26/R234.md) | [How much geometry must an observer remember?](../papers/relay-2026-12-26/Inside-R234/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R234/Checks.md) | 14 |
| [R235](../papers/relay-2026-12-26/R235.md) | [Two clocks and the energy they can miss](../papers/relay-2026-12-26/Inside-R235/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R235/Checks.md) | 20 |
| [R236](../papers/relay-2026-12-26/R236.md) | [A detector inside its universe](../papers/relay-2026-12-26/Inside-R236/README.md) | [Checks](../papers/relay-2026-12-26/Inside-R236/Checks.md) | 20 |

## Lean sources

**147 sources · 1,384 theorems and lemmas**

| Module | Purpose | Named results |
| --- | --- | ---: |
| [Inside-R192.CurrentLaw](#inside-r192currentlaw) | R192 · Can observers recover geometry from what they count? | 9 |
| [Inside-R192.Frame](#inside-r192frame) | R192 · Can observers recover geometry from what they count? | 9 |
| [Inside-R192.PositivePort](#inside-r192positiveport) | R192 · Can observers recover geometry from what they count? | 7 |
| [Inside-R192.Reversal](#inside-r192reversal) | R192 · Can observers recover geometry from what they count? | 8 |
| [Inside-R192.SignedSource](#inside-r192signedsource) | R192 · Can observers recover geometry from what they count? | 12 |
| [Inside-R192.UnknownFrame](#inside-r192unknownframe) | R192 · Can observers recover geometry from what they count? | 17 |
| [Inside-R193.Contact](#inside-r193contact) | R193 · Why should different kinds of matter share one geometry? | 4 |
| [Inside-R193.Delay](#inside-r193delay) | R193 · Why should different kinds of matter share one geometry? | 17 |
| [Inside-R193.Energy](#inside-r193energy) | R193 · Why should different kinds of matter share one geometry? | 7 |
| [Inside-R193.FromEcho](#inside-r193fromecho) | R193 · Why should different kinds of matter share one geometry? | 3 |
| [Inside-R193.OneRecord](#inside-r193onerecord) | R193 · Why should different kinds of matter share one geometry? | 4 |
| [Inside-R193.Transfer](#inside-r193transfer) | R193 · Why should different kinds of matter share one geometry? | 21 |
| [Inside-R194.ContactEnergy](#inside-r194contactenergy) | Can the observer hide the energy bill? | 15 |
| [Inside-R194.Reuse](#inside-r194reuse) | Can the observer hide the energy bill? | 7 |
| [Inside-R195.Floor](#inside-r195floor) | What would force different kinds of matter to agree on a geometry? | 8 |
| [Inside-R195.Scales](#inside-r195scales) | What would force different kinds of matter to agree on a geometry? | 6 |
| [Inside-R195.Sparse](#inside-r195sparse) | What would force different kinds of matter to agree on a geometry? | 4 |
| [Inside-R195.TwoRadii](#inside-r195tworadii) | What would force different kinds of matter to agree on a geometry? | 7 |
| [Inside-R196.Carrier](#inside-r196carrier) | R196 · The first exit for a moving clock | 4 |
| [Inside-R196.Opening](#inside-r196opening) | R196 · The first exit for a moving clock | 7 |
| [Inside-R196.Single](#inside-r196single) | R196 · The first exit for a moving clock | 4 |
| [Inside-R196.Transport](#inside-r196transport) | R196 · The first exit for a moving clock | 7 |
| [Inside-R196.Window](#inside-r196window) | R196 · The first exit for a moving clock | 9 |
| [Inside-R197.Common](#inside-r197common) | R197 · What can an observer learn before a clock fails? | 6 |
| [Inside-R197.Continuation](#inside-r197continuation) | R197 · What can an observer learn before a clock fails? | 3 |
| [Inside-R197.Imitation](#inside-r197imitation) | R197 · What can an observer learn before a clock fails? | 3 |
| [Inside-R197.Profiles](#inside-r197profiles) | R197 · What can an observer learn before a clock fails? | 5 |
| [Inside-R197.Reading](#inside-r197reading) | R197 · What can an observer learn before a clock fails? | 5 |
| [Inside-R198.Edge](#inside-r198edge) | R198 · What survives when the sharp clock disappears? | 4 |
| [Inside-R198.Four](#inside-r198four) | R198 · What survives when the sharp clock disappears? | 5 |
| [Inside-R198.Recover](#inside-r198recover) | R198 · What survives when the sharp clock disappears? | 7 |
| [Inside-R199.Threshold](#inside-r199threshold) | R199 · What does a reliable record actually force? | 6 |
| [Inside-R199.Velocity](#inside-r199velocity) | R199 · What does a reliable record actually force? | 7 |
| [Inside-R199.Window](#inside-r199window) | R199 · What does a reliable record actually force? | 7 |
| [Inside-R199.Witness](#inside-r199witness) | R199 · What does a reliable record actually force? | 8 |
| [Inside-R200.Motion](#inside-r200motion) | R200 · What fixes the energy of a moving particle? | 5 |
| [Inside-R200.Record](#inside-r200record) | R200 · What fixes the energy of a moving particle? | 8 |
| [Inside-R200.Transfer](#inside-r200transfer) | R200 · What fixes the energy of a moving particle? | 4 |
| [Inside-R200.Weight](#inside-r200weight) | R200 · What fixes the energy of a moving particle? | 5 |
| [Inside-R201.Average](#inside-r201average) | R201 · Why should different particles obey the same energy law? | 9 |
| [Inside-R201.Buried](#inside-r201buried) | R201 · Why should different particles obey the same energy law? | 3 |
| [Inside-R201.Network](#inside-r201network) | R201 · Why should different particles obey the same energy law? | 5 |
| [Inside-R201.ReturnTest](#inside-r201returntest) | R201 · Why should different particles obey the same energy law? | 9 |
| [Inside-R202.Joint](#inside-r202joint) | R202 · When can a hidden reaction be detected? | 2 |
| [Inside-R202.Loop](#inside-r202loop) | R202 · When can a hidden reaction be detected? | 7 |
| [Inside-R202.Ports](#inside-r202ports) | R202 · When can a hidden reaction be detected? | 5 |
| [Inside-R203.Contact](#inside-r203contact) | R203 · Can a stable clock follow every signal? | 7 |
| [Inside-R203.Repeat](#inside-r203repeat) | R203 · Can a stable clock follow every signal? | 5 |
| [Inside-R203.Step](#inside-r203step) | R203 · Can a stable clock follow every signal? | 6 |
| [Inside-R203.Wedge](#inside-r203wedge) | R203 · Can a stable clock follow every signal? | 8 |
| [Inside-R204.Gap](#inside-r204gap) | What can an observer learn from a single laboratory? | 5 |
| [Inside-R204.Mass](#inside-r204mass) | What can an observer learn from a single laboratory? | 4 |
| [Inside-R204.Order](#inside-r204order) | What can an observer learn from a single laboratory? | 5 |
| [Inside-R204.Probe](#inside-r204probe) | What can an observer learn from a single laboratory? | 3 |
| [Inside-R204.Scores](#inside-r204scores) | What can an observer learn from a single laboratory? | 6 |
| [Inside-R204.Triple](#inside-r204triple) | What can an observer learn from a single laboratory? | 4 |
| [Inside-R205.Average](#inside-r205average) | What a particle count can miss | 6 |
| [Inside-R205.Copies](#inside-r205copies) | What a particle count can miss | 5 |
| [Inside-R205.Phase](#inside-r205phase) | What a particle count can miss | 6 |
| [Inside-R205.Rank](#inside-r205rank) | What a particle count can miss | 9 |
| [Inside-R205.Readings](#inside-r205readings) | What a particle count can miss | 4 |
| [Inside-R206.Arc](#inside-r206arc) | R206 · What can an observer learn from a collision? | 8 |
| [Inside-R206.Budgets](#inside-r206budgets) | R206 · What can an observer learn from a collision? | 4 |
| [Inside-R206.Cost](#inside-r206cost) | R206 · What can an observer learn from a collision? | 17 |
| [Inside-R206.Energy](#inside-r206energy) | R206 · What can an observer learn from a collision? | 6 |
| [Inside-R206.Products](#inside-r206products) | R206 · What can an observer learn from a collision? | 21 |
| [Inside-R206.Strategy](#inside-r206strategy) | R206 · What can an observer learn from a collision? | 7 |
| [Inside-R206.Triples](#inside-r206triples) | R206 · What can an observer learn from a collision? | 5 |
| [Inside-R207.Bridge](#inside-r207bridge) | Can an observer inside a collision experiment recover the law? | 3 |
| [Inside-R207.Comb](#inside-r207comb) | Can an observer inside a collision experiment recover the law? | 9 |
| [Inside-R207.Counts](#inside-r207counts) | Can an observer inside a collision experiment recover the law? | 7 |
| [Inside-R207.Geometry](#inside-r207geometry) | Can an observer inside a collision experiment recover the law? | 28 |
| [Inside-R207.Kink](#inside-r207kink) | Can an observer inside a collision experiment recover the law? | 8 |
| [Inside-R207.Readout](#inside-r207readout) | Can an observer inside a collision experiment recover the law? | 28 |
| [Inside-R207.Room](#inside-r207room) | Can an observer inside a collision experiment recover the law? | 6 |
| [Inside-R207.Slow](#inside-r207slow) | Can an observer inside a collision experiment recover the law? | 15 |
| [Inside-R208.Cycle](#inside-r208cycle) | What can a laboratory inside the world learn? | 23 |
| [Inside-R208.Determination](#inside-r208determination) | What can a laboratory inside the world learn? | 17 |
| [Inside-R208.Gate](#inside-r208gate) | What can a laboratory inside the world learn? | 19 |
| [Inside-R208.Rail](#inside-r208rail) | What can a laboratory inside the world learn? | 29 |
| [Inside-R208.Span](#inside-r208span) | What can a laboratory inside the world learn? | 11 |
| [Inside-R208.Threshold](#inside-r208threshold) | What can a laboratory inside the world learn? | 7 |
| [Inside-R209.Capacity](#inside-r209capacity) | What can be learned when every energy is possible? | 11 |
| [Inside-R209.Filter](#inside-r209filter) | What can be learned when every energy is possible? | 13 |
| [Inside-R209.Fusion](#inside-r209fusion) | What can be learned when every energy is possible? | 13 |
| [Inside-R209.Memory](#inside-r209memory) | What can be learned when every energy is possible? | 6 |
| [Inside-R209.Reference](#inside-r209reference) | What can be learned when every energy is possible? | 6 |
| [Inside-R209.Twelve](#inside-r209twelve) | What can be learned when every energy is possible? | 7 |
| [Inside-R210.Barrier](#inside-r210barrier) | What can an observer learn with a battery made of matter? | 7 |
| [Inside-R210.Budget](#inside-r210budget) | What can an observer learn with a battery made of matter? | 11 |
| [Inside-R210.Locality](#inside-r210locality) | What can an observer learn with a battery made of matter? | 9 |
| [Inside-R210.Shell](#inside-r210shell) | What can an observer learn with a battery made of matter? | 5 |
| [Inside-R210.Transfer](#inside-r210transfer) | What can an observer learn with a battery made of matter? | 3 |
| [Inside-R211.Balance](#inside-r211balance) | Why should different experiments share a spacetime? | 11 |
| [Inside-R211.Detector](#inside-r211detector) | Why should different experiments share a spacetime? | 9 |
| [Inside-R211.Growth](#inside-r211growth) | Why should different experiments share a spacetime? | 8 |
| [Inside-R211.Lift](#inside-r211lift) | Why should different experiments share a spacetime? | 12 |
| [Inside-R212.Collision](#inside-r212collision) | How much of the law follows from a shared speed limit? | 9 |
| [Inside-R212.Kinetic](#inside-r212kinetic) | How much of the law follows from a shared speed limit? | 5 |
| [Inside-R213.Alignment](#inside-r213alignment) | R213 · When do interacting waves have to agree on one geometry? | 20 |
| [Inside-R213.Cost](#inside-r213cost) | R213 · When do interacting waves have to agree on one geometry? | 5 |
| [Inside-R213.Readout](#inside-r213readout) | R213 · When do interacting waves have to agree on one geometry? | 11 |
| [Inside-R213.Record](#inside-r213record) | R213 · When do interacting waves have to agree on one geometry? | 15 |
| [Inside-R213.Weak](#inside-r213weak) | R213 · When do interacting waves have to agree on one geometry? | 10 |
| [Inside-R214.Eliminate](#inside-r214eliminate) | R214 · How much of a world can one field reveal? | 16 |
| [Inside-R214.Gauge](#inside-r214gauge) | R214 · How much of a world can one field reveal? | 16 |
| [Inside-R214.Power](#inside-r214power) | R214 · How much of a world can one field reveal? | 15 |
| [Inside-R214.Recover](#inside-r214recover) | R214 · How much of a world can one field reveal? | 12 |
| [Inside-R214.Sampling](#inside-r214sampling) | R214 · How much of a world can one field reveal? | 9 |
| [Inside-R215.Bind](#inside-r215bind) | R215 · Which worlds can keep a record? | 15 |
| [Inside-R215.Current](#inside-r215current) | R215 · Which worlds can keep a record? | 11 |
| [Inside-R215.Escape](#inside-r215escape) | R215 · Which worlds can keep a record? | 6 |
| [Inside-R215.Forecast](#inside-r215forecast) | R215 · Which worlds can keep a record? | 5 |
| [Inside-R216.Band](#inside-r216band) | R216 · Can two clocks travel as one? | 9 |
| [Inside-R216.Law](#inside-r216law) | R216 · Can two clocks travel as one? | 10 |
| [Inside-R216.Local](#inside-r216local) | R216 · Can two clocks travel as one? | 6 |
| [Inside-R216.Pair](#inside-r216pair) | R216 · Can two clocks travel as one? | 9 |
| [Inside-R216.Radar](#inside-r216radar) | R216 · Can two clocks travel as one? | 10 |
| [Inside-R217.Access](#inside-r217access) | Can a moving observer still read every part of its clock? | 4 |
| [Inside-R217.Cost](#inside-r217cost) | Can a moving observer still read every part of its clock? | 9 |
| [Inside-R217.Relay](#inside-r217relay) | Can a moving observer still read every part of its clock? | 10 |
| [Inside-R217.Sensor](#inside-r217sensor) | Can a moving observer still read every part of its clock? | 9 |
| [Inside-R218.Combine](#inside-r218combine) | What one field can tell an observer about the rest | 6 |
| [Inside-R218.Echo](#inside-r218echo) | What one field can tell an observer about the rest | 8 |
| [Inside-R218.Plane](#inside-r218plane) | What one field can tell an observer about the rest | 8 |
| [Inside-R219.Plane](#inside-r219plane) | Can a recorder discover the waves that move it? | 2 |
| [Inside-R219.Record](#inside-r219record) | Can a recorder discover the waves that move it? | 8 |
| [Inside-R219.Surface](#inside-r219surface) | Can a recorder discover the waves that move it? | 7 |
| [Inside-R220.Endpoint](#inside-r220endpoint) | How much of the world can reach a finite observer? | 8 |
| [Inside-R220.Evidence](#inside-r220evidence) | How much of the world can reach a finite observer? | 7 |
| [Inside-R221.Record](#inside-r221record) | Can a physical observer write its own decision? | 11 |
| [Inside-R222.Balance](#inside-r222balance) | When the observer travels with the experiment | 19 |
| [Inside-R223.Web](#inside-r223web) | Which universe lets its observers trade places? | 14 |
| [Inside-R224.Line](#inside-r224line) | What forces clocks and matter to share a geometry? | 2 |
| [Inside-R224.Order](#inside-r224order) | What forces clocks and matter to share a geometry? | 11 |
| [Inside-R225.Orient](#inside-r225orient) | Can a signal determine its own geometry? | 20 |
| [Inside-R226.Rulers](#inside-r226rulers) | The matter carrying the record can distinguish two clocks | 27 |
| [Inside-R227.Recorder](#inside-r227recorder) | The recorder is part of the experiment | 27 |
| [Inside-R228.Record](#inside-r228record) | Which gravity wrote the record? | 16 |
| [Inside-R229.Record](#inside-r229record) | Gravity in a room that is not perfectly uniform | 6 |
| [Inside-R230.Record](#inside-r230record) | Who counts when gravity is averaged? | 7 |
| [Inside-R231.Record](#inside-r231record) | Can two gravity laws give the same observers the same records? | 10 |
| [Inside-R232.Record](#inside-r232record) | Which laws can an observer inside the universe tell apart? | 14 |
| [Inside-R233.Record](#inside-r233record) | What does a moving observer force gravity to do? | 20 |
| [Inside-R234.Record](#inside-r234record) | How much geometry must an observer remember? | 14 |
| [Inside-R235.Record](#inside-r235record) | Two clocks and the energy they can miss | 20 |
| [Inside-R236.Record](#inside-r236record) | A detector inside its universe | 20 |

## Inside-R192.CurrentLaw

[Open `papers/relay-2026-12-26/Inside-R192/CurrentLaw.lean`](../papers/relay-2026-12-26/Inside-R192/CurrentLaw.lean) · 194 lines · [Study](../papers/relay-2026-12-26/Inside-R192/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R192/CurrentLaw-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`CurrentLaw.meterUnique`](../papers/relay-2026-12-26/Inside-R192/CurrentLaw.lean#L19) | — | — |
| [`CurrentLaw.meterExists`](../papers/relay-2026-12-26/Inside-R192/CurrentLaw.lean#L32) | — | — |
| [`CurrentLaw.symmetricForm`](../papers/relay-2026-12-26/Inside-R192/CurrentLaw.lean#L49) | — | — |
| [`CurrentLaw.transfer`](../papers/relay-2026-12-26/Inside-R192/CurrentLaw.lean#L100) | — | — |
| [`CurrentLaw.currentsSelectForm`](../papers/relay-2026-12-26/Inside-R192/CurrentLaw.lean#L107) | — | — |
| [`CurrentLaw.converse`](../papers/relay-2026-12-26/Inside-R192/CurrentLaw.lean#L124) | — | — |
| [`CurrentLaw.portNonnegative`](../papers/relay-2026-12-26/Inside-R192/CurrentLaw.lean#L147) | — | — |
| [`CurrentLaw.zeroSlope`](../papers/relay-2026-12-26/Inside-R192/CurrentLaw.lean#L155) | — | — |
| [`CurrentLaw.lawToForm`](../papers/relay-2026-12-26/Inside-R192/CurrentLaw.lean#L164) | — | — |

## Inside-R192.Frame

[Open `papers/relay-2026-12-26/Inside-R192/Frame.lean`](../papers/relay-2026-12-26/Inside-R192/Frame.lean) · 192 lines · [Study](../papers/relay-2026-12-26/Inside-R192/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R192/Frame-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Frame.scoreLaw`](../papers/relay-2026-12-26/Inside-R192/Frame.lean#L24) | — | — |
| [`Frame.transport`](../papers/relay-2026-12-26/Inside-R192/Frame.lean#L31) | — | — |
| [`Frame.finiteRigidity`](../papers/relay-2026-12-26/Inside-R192/Frame.lean#L67) | — | — |
| [`Frame.involution`](../papers/relay-2026-12-26/Inside-R192/Frame.lean#L79) | — | — |
| [`Frame.currentBound`](../papers/relay-2026-12-26/Inside-R192/Frame.lean#L94) | — | — |
| [`Frame.split`](../papers/relay-2026-12-26/Inside-R192/Frame.lean#L106) | — | — |
| [`Frame.twoKernels`](../papers/relay-2026-12-26/Inside-R192/Frame.lean#L127) | — | — |
| [`Frame.mixed`](../papers/relay-2026-12-26/Inside-R192/Frame.lean#L144) | — | — |
| [`Frame.exchange`](../papers/relay-2026-12-26/Inside-R192/Frame.lean#L161) | — | — |

## Inside-R192.PositivePort

[Open `papers/relay-2026-12-26/Inside-R192/PositivePort.lean`](../papers/relay-2026-12-26/Inside-R192/PositivePort.lean) · 184 lines · [Study](../papers/relay-2026-12-26/Inside-R192/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R192/PositivePort-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`PositivePort.darkKernel`](../papers/relay-2026-12-26/Inside-R192/PositivePort.lean#L14) | — | — |
| [`PositivePort.currentFactor`](../papers/relay-2026-12-26/Inside-R192/PositivePort.lean#L42) | — | — |
| [`PositivePort.pairingKernel`](../papers/relay-2026-12-26/Inside-R192/PositivePort.lean#L73) | — | — |
| [`PositivePort.hermitianFactor`](../papers/relay-2026-12-26/Inside-R192/PositivePort.lean#L84) | — | — |
| [`PositivePort.residualPairing`](../papers/relay-2026-12-26/Inside-R192/PositivePort.lean#L122) | — | — |
| [`PositivePort.eigenmode`](../papers/relay-2026-12-26/Inside-R192/PositivePort.lean#L137) | — | — |
| [`PositivePort.portToPencil`](../papers/relay-2026-12-26/Inside-R192/PositivePort.lean#L146) | — | — |

## Inside-R192.Reversal

[Open `papers/relay-2026-12-26/Inside-R192/Reversal.lean`](../papers/relay-2026-12-26/Inside-R192/Reversal.lean) · 173 lines · [Study](../papers/relay-2026-12-26/Inside-R192/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R192/Reversal-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Reversal.shell`](../papers/relay-2026-12-26/Inside-R192/Reversal.lean#L16) | — | — |
| [`Reversal.measuredGraph`](../papers/relay-2026-12-26/Inside-R192/Reversal.lean#L30) | — | — |
| [`Reversal.cancel`](../papers/relay-2026-12-26/Inside-R192/Reversal.lean#L49) | — | — |
| [`Reversal.firstNorm`](../papers/relay-2026-12-26/Inside-R192/Reversal.lean#L62) | — | — |
| [`Reversal.bothInverses`](../papers/relay-2026-12-26/Inside-R192/Reversal.lean#L73) | — | — |
| [`Reversal.firstAxis`](../papers/relay-2026-12-26/Inside-R192/Reversal.lean#L91) | — | — |
| [`Reversal.otherAxis`](../papers/relay-2026-12-26/Inside-R192/Reversal.lean#L115) | — | — |
| [`Reversal.mixed`](../papers/relay-2026-12-26/Inside-R192/Reversal.lean#L142) | — | — |

## Inside-R192.SignedSource

[Open `papers/relay-2026-12-26/Inside-R192/SignedSource.lean`](../papers/relay-2026-12-26/Inside-R192/SignedSource.lean) · 120 lines · [Study](../papers/relay-2026-12-26/Inside-R192/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R192/SignedSource-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`SignedSource.paired`](../papers/relay-2026-12-26/Inside-R192/SignedSource.lean#L16) | — | — |
| [`SignedSource.identified`](../papers/relay-2026-12-26/Inside-R192/SignedSource.lean#L23) | — | — |
| [`SignedSource.scalarShift`](../papers/relay-2026-12-26/Inside-R192/SignedSource.lean#L30) | — | — |
| [`SignedSource.rankCost`](../papers/relay-2026-12-26/Inside-R192/SignedSource.lean#L36) | — | — |
| [`SignedSource.momentError`](../papers/relay-2026-12-26/Inside-R192/SignedSource.lean#L40) | — | — |
| [`SignedSource.scaledPair`](../papers/relay-2026-12-26/Inside-R192/SignedSource.lean#L48) | — | — |
| [`SignedSource.periodLift`](../papers/relay-2026-12-26/Inside-R192/SignedSource.lean#L55) | — | — |
| [`SignedSource.signedSpectrum`](../papers/relay-2026-12-26/Inside-R192/SignedSource.lean#L65) | — | — |
| [`SignedSource.measuredBand`](../papers/relay-2026-12-26/Inside-R192/SignedSource.lean#L76) | — | — |
| [`SignedSource.meanZero`](../papers/relay-2026-12-26/Inside-R192/SignedSource.lean#L87) | — | — |
| [`SignedSource.reciprocalFourth`](../papers/relay-2026-12-26/Inside-R192/SignedSource.lean#L92) | — | — |
| [`SignedSource.twoLevelDisagreement`](../papers/relay-2026-12-26/Inside-R192/SignedSource.lean#L103) | — | — |

## Inside-R192.UnknownFrame

[Open `papers/relay-2026-12-26/Inside-R192/UnknownFrame.lean`](../papers/relay-2026-12-26/Inside-R192/UnknownFrame.lean) · 292 lines · [Study](../papers/relay-2026-12-26/Inside-R192/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R192/UnknownFrame-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`UnknownFrame.ordered`](../papers/relay-2026-12-26/Inside-R192/UnknownFrame.lean#L16) | — | — |
| [`UnknownFrame.finiteFixed`](../papers/relay-2026-12-26/Inside-R192/UnknownFrame.lean#L23) | — | — |
| [`UnknownFrame.quadratic`](../papers/relay-2026-12-26/Inside-R192/UnknownFrame.lean#L39) | — | — |
| [`UnknownFrame.injective`](../papers/relay-2026-12-26/Inside-R192/UnknownFrame.lean#L54) | — | — |
| [`UnknownFrame.denominator`](../papers/relay-2026-12-26/Inside-R192/UnknownFrame.lean#L66) | — | — |
| [`UnknownFrame.eigenTransport`](../papers/relay-2026-12-26/Inside-R192/UnknownFrame.lean#L79) | — | — |
| [`UnknownFrame.spectralStep`](../papers/relay-2026-12-26/Inside-R192/UnknownFrame.lean#L96) | — | — |
| [`UnknownFrame.spectralQuadratic`](../papers/relay-2026-12-26/Inside-R192/UnknownFrame.lean#L102) | — | — |
| [`UnknownFrame.commute`](../papers/relay-2026-12-26/Inside-R192/UnknownFrame.lean#L108) | — | — |
| [`UnknownFrame.twoValues`](../papers/relay-2026-12-26/Inside-R192/UnknownFrame.lean#L121) | — | — |
| [`UnknownFrame.gain`](../papers/relay-2026-12-26/Inside-R192/UnknownFrame.lean#L167) | — | — |
| [`UnknownFrame.centered`](../papers/relay-2026-12-26/Inside-R192/UnknownFrame.lean#L173) | — | — |
| [`UnknownFrame.boost`](../papers/relay-2026-12-26/Inside-R192/UnknownFrame.lean#L200) | — | — |
| [`UnknownFrame.preserves`](../papers/relay-2026-12-26/Inside-R192/UnknownFrame.lean#L215) | — | — |
| [`UnknownFrame.noOffset`](../papers/relay-2026-12-26/Inside-R192/UnknownFrame.lean#L223) | — | — |
| [`UnknownFrame.notParallel`](../papers/relay-2026-12-26/Inside-R192/UnknownFrame.lean#L237) | — | — |
| [`UnknownFrame.vanishShifts`](../papers/relay-2026-12-26/Inside-R192/UnknownFrame.lean#L257) | — | — |

## Inside-R193.Contact

[Open `papers/relay-2026-12-26/Inside-R193/Contact.lean`](../papers/relay-2026-12-26/Inside-R193/Contact.lean) · 59 lines · [Study](../papers/relay-2026-12-26/Inside-R193/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R193/Contact-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Contact.recover`](../papers/relay-2026-12-26/Inside-R193/Contact.lean#L12) | — | — |
| [`Contact.sameEntry`](../papers/relay-2026-12-26/Inside-R193/Contact.lean#L31) | — | — |
| [`Contact.repeated`](../papers/relay-2026-12-26/Inside-R193/Contact.lean#L41) | — | — |
| [`Contact.finiteGap`](../papers/relay-2026-12-26/Inside-R193/Contact.lean#L46) | — | — |

## Inside-R193.Delay

[Open `papers/relay-2026-12-26/Inside-R193/Delay.lean`](../papers/relay-2026-12-26/Inside-R193/Delay.lean) · 244 lines · [Study](../papers/relay-2026-12-26/Inside-R193/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R193/Delay-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Delay.noShift`](../papers/relay-2026-12-26/Inside-R193/Delay.lean#L33) | — | — |
| [`Delay.meanZero`](../papers/relay-2026-12-26/Inside-R193/Delay.lean#L45) | — | — |
| [`Delay.centered`](../papers/relay-2026-12-26/Inside-R193/Delay.lean#L49) | — | — |
| [`Delay.pointBound`](../papers/relay-2026-12-26/Inside-R193/Delay.lean#L53) | — | — |
| [`Delay.noChange`](../papers/relay-2026-12-26/Inside-R193/Delay.lean#L61) | — | — |
| [`Delay.balanced`](../papers/relay-2026-12-26/Inside-R193/Delay.lean#L68) | — | — |
| [`Delay.edgeEqual`](../papers/relay-2026-12-26/Inside-R193/Delay.lean#L87) | — | — |
| [`Delay.connectedRank`](../papers/relay-2026-12-26/Inside-R193/Delay.lean#L109) | — | — |
| [`Delay.closedRank`](../papers/relay-2026-12-26/Inside-R193/Delay.lean#L122) | — | — |
| [`Delay.squareEntry`](../papers/relay-2026-12-26/Inside-R193/Delay.lean#L134) | — | — |
| [`Delay.unitaryTable`](../papers/relay-2026-12-26/Inside-R193/Delay.lean#L138) | — | — |
| [`Delay.costSum`](../papers/relay-2026-12-26/Inside-R193/Delay.lean#L155) | — | — |
| [`Delay.diagonalCost`](../papers/relay-2026-12-26/Inside-R193/Delay.lean#L162) | — | — |
| [`Delay.generatorCost`](../papers/relay-2026-12-26/Inside-R193/Delay.lean#L174) | — | — |
| [`Delay.closedMemory`](../papers/relay-2026-12-26/Inside-R193/Delay.lean#L181) | — | — |
| [`Delay.commonChange`](../papers/relay-2026-12-26/Inside-R193/Delay.lean#L193) | — | — |
| [`Delay.phaseFree`](../papers/relay-2026-12-26/Inside-R193/Delay.lean#L209) | — | — |

## Inside-R193.Energy

[Open `papers/relay-2026-12-26/Inside-R193/Energy.lean`](../papers/relay-2026-12-26/Inside-R193/Energy.lean) · 117 lines · [Study](../papers/relay-2026-12-26/Inside-R193/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R193/Energy-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Energy.evenOnce`](../papers/relay-2026-12-26/Inside-R193/Energy.lean#L22) | — | — |
| [`Energy.evenTwice`](../papers/relay-2026-12-26/Inside-R193/Energy.lean#L27) | — | — |
| [`Energy.evenReadings`](../papers/relay-2026-12-26/Inside-R193/Energy.lean#L33) | — | — |
| [`Energy.recoverOne`](../papers/relay-2026-12-26/Inside-R193/Energy.lean#L44) | — | — |
| [`Energy.recoverPair`](../papers/relay-2026-12-26/Inside-R193/Energy.lean#L58) | — | — |
| [`Energy.twoSectors`](../papers/relay-2026-12-26/Inside-R193/Energy.lean#L69) | — | — |
| [`Energy.energyToGeometry`](../papers/relay-2026-12-26/Inside-R193/Energy.lean#L84) | — | — |

## Inside-R193.FromEcho

[Open `papers/relay-2026-12-26/Inside-R193/FromEcho.lean`](../papers/relay-2026-12-26/Inside-R193/FromEcho.lean) · 82 lines · [Study](../papers/relay-2026-12-26/Inside-R193/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R193/FromEcho-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`FromEcho.agrees`](../papers/relay-2026-12-26/Inside-R193/FromEcho.lean#L15) | — | — |
| [`FromEcho.toQuiet`](../papers/relay-2026-12-26/Inside-R193/FromEcho.lean#L29) | — | — |
| [`FromEcho.lawToSharedGeometry`](../papers/relay-2026-12-26/Inside-R193/FromEcho.lean#L61) | — | — |

## Inside-R193.OneRecord

[Open `papers/relay-2026-12-26/Inside-R193/OneRecord.lean`](../papers/relay-2026-12-26/Inside-R193/OneRecord.lean) · 73 lines · [Study](../papers/relay-2026-12-26/Inside-R193/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R193/OneRecord-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`OneRecord.quietBalance`](../papers/relay-2026-12-26/Inside-R193/OneRecord.lean#L22) | — | — |
| [`OneRecord.firstChange`](../papers/relay-2026-12-26/Inside-R193/OneRecord.lean#L29) | — | — |
| [`OneRecord.nextChange`](../papers/relay-2026-12-26/Inside-R193/OneRecord.lean#L37) | — | — |
| [`OneRecord.delayToGeometry`](../papers/relay-2026-12-26/Inside-R193/OneRecord.lean#L46) | — | — |

## Inside-R193.Transfer

[Open `papers/relay-2026-12-26/Inside-R193/Transfer.lean`](../papers/relay-2026-12-26/Inside-R193/Transfer.lean) · 428 lines · [Study](../papers/relay-2026-12-26/Inside-R193/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R193/Transfer-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Transfer.first`](../papers/relay-2026-12-26/Inside-R193/Transfer.lean#L26) | — | — |
| [`Transfer.second`](../papers/relay-2026-12-26/Inside-R193/Transfer.lean#L37) | — | — |
| [`Transfer.graph`](../papers/relay-2026-12-26/Inside-R193/Transfer.lean#L50) | — | — |
| [`Transfer.timeOutside`](../papers/relay-2026-12-26/Inside-R193/Transfer.lean#L66) | — | — |
| [`Transfer.depthOne`](../papers/relay-2026-12-26/Inside-R193/Transfer.lean#L87) | — | — |
| [`Transfer.depthTwo`](../papers/relay-2026-12-26/Inside-R193/Transfer.lean#L139) | — | — |
| [`Transfer.spans`](../papers/relay-2026-12-26/Inside-R193/Transfer.lean#L169) | — | — |
| [`Transfer.compressed`](../papers/relay-2026-12-26/Inside-R193/Transfer.lean#L179) | — | — |
| [`Transfer.shared`](../papers/relay-2026-12-26/Inside-R193/Transfer.lean#L192) | — | — |
| [`Transfer.inverse`](../papers/relay-2026-12-26/Inside-R193/Transfer.lean#L213) | — | — |
| [`Transfer.skew`](../papers/relay-2026-12-26/Inside-R193/Transfer.lean#L231) | — | — |
| [`Transfer.allMix`](../papers/relay-2026-12-26/Inside-R193/Transfer.lean#L250) | — | — |
| [`Transfer.metric`](../papers/relay-2026-12-26/Inside-R193/Transfer.lean#L276) | — | — |
| [`Transfer.transferCone`](../papers/relay-2026-12-26/Inside-R193/Transfer.lean#L303) | — | — |
| [`Transfer.shearPreserves`](../papers/relay-2026-12-26/Inside-R193/Transfer.lean#L354) | — | — |
| [`Transfer.shearInverse`](../papers/relay-2026-12-26/Inside-R193/Transfer.lean#L359) | — | — |
| [`Transfer.differentCones`](../papers/relay-2026-12-26/Inside-R193/Transfer.lean#L376) | — | — |
| [`Transfer.spatialPositive`](../papers/relay-2026-12-26/Inside-R193/Transfer.lean#L380) | — | — |
| [`Transfer.oneStepAgrees`](../papers/relay-2026-12-26/Inside-R193/Transfer.lean#L390) | — | — |
| [`Transfer.twoStepsAgree`](../papers/relay-2026-12-26/Inside-R193/Transfer.lean#L394) | — | — |
| [`Transfer.thirdSeparates`](../papers/relay-2026-12-26/Inside-R193/Transfer.lean#L402) | — | — |

## Inside-R194.ContactEnergy

[Open `papers/relay-2026-12-26/Inside-R194/ContactEnergy.lean`](../papers/relay-2026-12-26/Inside-R194/ContactEnergy.lean) · 212 lines · [Study](../papers/relay-2026-12-26/Inside-R194/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R194/ContactEnergy-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ContactEnergy.orthogonal`](../papers/relay-2026-12-26/Inside-R194/ContactEnergy.lean#L16) | — | — |
| [`ContactEnergy.residual`](../papers/relay-2026-12-26/Inside-R194/ContactEnergy.lean#L21) | — | — |
| [`ContactEnergy.difference`](../papers/relay-2026-12-26/Inside-R194/ContactEnergy.lean#L32) | — | — |
| [`ContactEnergy.contact`](../papers/relay-2026-12-26/Inside-R194/ContactEnergy.lean#L44) | — | — |
| [`ContactEnergy.aligned`](../papers/relay-2026-12-26/Inside-R194/ContactEnergy.lean#L56) | — | — |
| [`ContactEnergy.transport`](../papers/relay-2026-12-26/Inside-R194/ContactEnergy.lean#L62) | — | — |
| [`ContactEnergy.transition`](../papers/relay-2026-12-26/Inside-R194/ContactEnergy.lean#L72) | — | — |
| [`ContactEnergy.awaySymmetric`](../papers/relay-2026-12-26/Inside-R194/ContactEnergy.lean#L86) | — | — |
| [`ContactEnergy.sharp`](../papers/relay-2026-12-26/Inside-R194/ContactEnergy.lean#L92) | — | — |
| [`ContactEnergy.complexOrthogonal`](../papers/relay-2026-12-26/Inside-R194/ContactEnergy.lean#L127) | — | — |
| [`ContactEnergy.complexResidual`](../papers/relay-2026-12-26/Inside-R194/ContactEnergy.lean#L134) | — | — |
| [`ContactEnergy.complexContact`](../papers/relay-2026-12-26/Inside-R194/ContactEnergy.lean#L144) | — | — |
| [`ContactEnergy.complexTransport`](../papers/relay-2026-12-26/Inside-R194/ContactEnergy.lean#L163) | — | — |
| [`ContactEnergy.complexTransition`](../papers/relay-2026-12-26/Inside-R194/ContactEnergy.lean#L173) | — | — |
| [`ContactEnergy.probabilityBound`](../papers/relay-2026-12-26/Inside-R194/ContactEnergy.lean#L180) | — | — |

## Inside-R194.Reuse

[Open `papers/relay-2026-12-26/Inside-R194/Reuse.lean`](../papers/relay-2026-12-26/Inside-R194/Reuse.lean) · 97 lines · [Study](../papers/relay-2026-12-26/Inside-R194/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R194/Reuse-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Reuse.seriesPos`](../papers/relay-2026-12-26/Inside-R194/Reuse.lean#L11) | — | — |
| [`Reuse.geometric`](../papers/relay-2026-12-26/Inside-R194/Reuse.lean#L16) | — | — |
| [`Reuse.propagate`](../papers/relay-2026-12-26/Inside-R194/Reuse.lean#L23) | — | — |
| [`Reuse.bound`](../papers/relay-2026-12-26/Inside-R194/Reuse.lean#L43) | — | — |
| [`Reuse.noDraw`](../papers/relay-2026-12-26/Inside-R194/Reuse.lean#L58) | — | — |
| [`Reuse.measured`](../papers/relay-2026-12-26/Inside-R194/Reuse.lean#L69) | — | — |
| [`Reuse.reuseToGeometry`](../papers/relay-2026-12-26/Inside-R194/Reuse.lean#L72) | — | — |

## Inside-R195.Floor

[Open `papers/relay-2026-12-26/Inside-R195/Floor.lean`](../papers/relay-2026-12-26/Inside-R195/Floor.lean) · 92 lines · [Study](../papers/relay-2026-12-26/Inside-R195/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R195/Floor-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Floor.slope`](../papers/relay-2026-12-26/Inside-R195/Floor.lean#L18) | — | — |
| [`Floor.shift`](../papers/relay-2026-12-26/Inside-R195/Floor.lean#L24) | — | — |
| [`Floor.finite`](../papers/relay-2026-12-26/Inside-R195/Floor.lean#L28) | — | — |
| [`Floor.shared`](../papers/relay-2026-12-26/Inside-R195/Floor.lean#L33) | — | — |
| [`Floor.repeated`](../papers/relay-2026-12-26/Inside-R195/Floor.lean#L37) | — | — |
| [`Floor.neutral`](../papers/relay-2026-12-26/Inside-R195/Floor.lean#L47) | — | — |
| [`Floor.oneAnchor`](../papers/relay-2026-12-26/Inside-R195/Floor.lean#L60) | — | — |
| [`Floor.evenOdd`](../papers/relay-2026-12-26/Inside-R195/Floor.lean#L79) | — | — |

## Inside-R195.Scales

[Open `papers/relay-2026-12-26/Inside-R195/Scales.lean`](../papers/relay-2026-12-26/Inside-R195/Scales.lean) · 150 lines · [Study](../papers/relay-2026-12-26/Inside-R195/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R195/Scales-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Scales.singles`](../papers/relay-2026-12-26/Inside-R195/Scales.lean#L24) | — | — |
| [`Scales.removeGain`](../papers/relay-2026-12-26/Inside-R195/Scales.lean#L44) | — | — |
| [`Scales.coefficients`](../papers/relay-2026-12-26/Inside-R195/Scales.lean#L79) | — | — |
| [`Scales.recoverC`](../papers/relay-2026-12-26/Inside-R195/Scales.lean#L96) | — | — |
| [`Scales.recoverG`](../papers/relay-2026-12-26/Inside-R195/Scales.lean#L111) | — | — |
| [`Scales.shared`](../papers/relay-2026-12-26/Inside-R195/Scales.lean#L119) | — | — |

## Inside-R195.Sparse

[Open `papers/relay-2026-12-26/Inside-R195/Sparse.lean`](../papers/relay-2026-12-26/Inside-R195/Sparse.lean) · 91 lines · [Study](../papers/relay-2026-12-26/Inside-R195/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R195/Sparse-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Sparse.allSectors`](../papers/relay-2026-12-26/Inside-R195/Sparse.lean#L11) | — | — |
| [`Sparse.identify`](../papers/relay-2026-12-26/Inside-R195/Sparse.lean#L44) | — | — |
| [`Sparse.common`](../papers/relay-2026-12-26/Inside-R195/Sparse.lean#L56) | — | — |
| [`Sparse.sharedSquares`](../papers/relay-2026-12-26/Inside-R195/Sparse.lean#L71) | — | — |

## Inside-R195.TwoRadii

[Open `papers/relay-2026-12-26/Inside-R195/TwoRadii.lean`](../papers/relay-2026-12-26/Inside-R195/TwoRadii.lean) · 114 lines · [Study](../papers/relay-2026-12-26/Inside-R195/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R195/TwoRadii-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`TwoRadii.between`](../papers/relay-2026-12-26/Inside-R195/TwoRadii.lean#L11) | — | — |
| [`TwoRadii.strictProduct`](../papers/relay-2026-12-26/Inside-R195/TwoRadii.lean#L17) | — | — |
| [`TwoRadii.normalized`](../papers/relay-2026-12-26/Inside-R195/TwoRadii.lean#L39) | — | — |
| [`TwoRadii.recover`](../papers/relay-2026-12-26/Inside-R195/TwoRadii.lean#L44) | — | — |
| [`TwoRadii.combine`](../papers/relay-2026-12-26/Inside-R195/TwoRadii.lean#L71) | — | — |
| [`TwoRadii.support`](../papers/relay-2026-12-26/Inside-R195/TwoRadii.lean#L81) | — | — |
| [`TwoRadii.spectrum`](../papers/relay-2026-12-26/Inside-R195/TwoRadii.lean#L97) | — | — |

## Inside-R196.Carrier

[Open `papers/relay-2026-12-26/Inside-R196/Carrier.lean`](../papers/relay-2026-12-26/Inside-R196/Carrier.lean) · 59 lines · [Study](../papers/relay-2026-12-26/Inside-R196/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R196/Carrier-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Carrier.intertwine`](../papers/relay-2026-12-26/Inside-R196/Carrier.lean#L17) | — | — |
| [`Carrier.ordered`](../papers/relay-2026-12-26/Inside-R196/Carrier.lean#L22) | — | — |
| [`Carrier.rigid`](../papers/relay-2026-12-26/Inside-R196/Carrier.lean#L33) | — | — |
| [`Carrier.thresholdGap`](../papers/relay-2026-12-26/Inside-R196/Carrier.lean#L46) | — | — |

## Inside-R196.Opening

[Open `papers/relay-2026-12-26/Inside-R196/Opening.lean`](../papers/relay-2026-12-26/Inside-R196/Opening.lean) · 70 lines · [Study](../papers/relay-2026-12-26/Inside-R196/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R196/Opening-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Opening.ratio`](../papers/relay-2026-12-26/Inside-R196/Opening.lean#L10) | — | — |
| [`Opening.margin`](../papers/relay-2026-12-26/Inside-R196/Opening.lean#L17) | — | — |
| [`Opening.general`](../papers/relay-2026-12-26/Inside-R196/Opening.lean#L24) | — | — |
| [`Opening.root`](../papers/relay-2026-12-26/Inside-R196/Opening.lean#L28) | — | — |
| [`Opening.monotone`](../papers/relay-2026-12-26/Inside-R196/Opening.lean#L32) | — | — |
| [`Opening.earlier`](../papers/relay-2026-12-26/Inside-R196/Opening.lean#L50) | — | — |
| [`Opening.later`](../papers/relay-2026-12-26/Inside-R196/Opening.lean#L56) | — | — |

## Inside-R196.Single

[Open `papers/relay-2026-12-26/Inside-R196/Single.lean`](../papers/relay-2026-12-26/Inside-R196/Single.lean) · 58 lines · [Study](../papers/relay-2026-12-26/Inside-R196/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R196/Single-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Single.scatter`](../papers/relay-2026-12-26/Inside-R196/Single.lean#L11) | — | — |
| [`Single.cost`](../papers/relay-2026-12-26/Inside-R196/Single.lean#L22) | — | — |
| [`Single.finite`](../papers/relay-2026-12-26/Inside-R196/Single.lean#L32) | — | — |
| [`Single.ceiling`](../papers/relay-2026-12-26/Inside-R196/Single.lean#L44) | — | — |

## Inside-R196.Transport

[Open `papers/relay-2026-12-26/Inside-R196/Transport.lean`](../papers/relay-2026-12-26/Inside-R196/Transport.lean) · 82 lines · [Study](../papers/relay-2026-12-26/Inside-R196/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R196/Transport-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Transport.correction`](../papers/relay-2026-12-26/Inside-R196/Transport.lean#L7) | — | — |
| [`Transport.under`](../papers/relay-2026-12-26/Inside-R196/Transport.lean#L16) | — | — |
| [`Transport.one`](../papers/relay-2026-12-26/Inside-R196/Transport.lean#L19) | — | — |
| [`Transport.limit`](../papers/relay-2026-12-26/Inside-R196/Transport.lean#L32) | — | — |
| [`Transport.path`](../papers/relay-2026-12-26/Inside-R196/Transport.lean#L41) | — | — |
| [`Transport.signed`](../papers/relay-2026-12-26/Inside-R196/Transport.lean#L49) | — | — |
| [`Transport.shared`](../papers/relay-2026-12-26/Inside-R196/Transport.lean#L60) | — | — |

## Inside-R196.Window

[Open `papers/relay-2026-12-26/Inside-R196/Window.lean`](../papers/relay-2026-12-26/Inside-R196/Window.lean) · 104 lines · [Study](../papers/relay-2026-12-26/Inside-R196/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R196/Window-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Window.best`](../papers/relay-2026-12-26/Inside-R196/Window.lean#L15) | — | — |
| [`Window.tuned`](../papers/relay-2026-12-26/Inside-R196/Window.lean#L21) | — | — |
| [`Window.cap`](../papers/relay-2026-12-26/Inside-R196/Window.lean#L26) | — | — |
| [`Window.tile`](../papers/relay-2026-12-26/Inside-R196/Window.lean#L33) | — | — |
| [`Window.grid`](../papers/relay-2026-12-26/Inside-R196/Window.lean#L40) | — | — |
| [`Window.finite`](../papers/relay-2026-12-26/Inside-R196/Window.lean#L54) | — | — |
| [`Window.vanishes`](../papers/relay-2026-12-26/Inside-R196/Window.lean#L63) | — | — |
| [`Window.threshold`](../papers/relay-2026-12-26/Inside-R196/Window.lean#L78) | — | — |
| [`Window.ceiling`](../papers/relay-2026-12-26/Inside-R196/Window.lean#L89) | — | — |

## Inside-R197.Common

[Open `papers/relay-2026-12-26/Inside-R197/Common.lean`](../papers/relay-2026-12-26/Inside-R197/Common.lean) · 117 lines · [Study](../papers/relay-2026-12-26/Inside-R197/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R197/Common-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Common.soft`](../papers/relay-2026-12-26/Inside-R197/Common.lean#L25) | — | — |
| [`Common.reverse`](../papers/relay-2026-12-26/Inside-R197/Common.lean#L51) | — | — |
| [`Common.direction`](../papers/relay-2026-12-26/Inside-R197/Common.lean#L70) | — | — |
| [`Common.both`](../papers/relay-2026-12-26/Inside-R197/Common.lean#L76) | — | — |
| [`Common.geometry`](../papers/relay-2026-12-26/Inside-R197/Common.lean#L80) | — | — |
| [`Common.finite`](../papers/relay-2026-12-26/Inside-R197/Common.lean#L101) | — | — |

## Inside-R197.Continuation

[Open `papers/relay-2026-12-26/Inside-R197/Continuation.lean`](../papers/relay-2026-12-26/Inside-R197/Continuation.lean) · 61 lines · [Study](../papers/relay-2026-12-26/Inside-R197/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R197/Continuation-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Continuation.boundary`](../papers/relay-2026-12-26/Inside-R197/Continuation.lean#L10) | — | — |
| [`Continuation.kernel`](../papers/relay-2026-12-26/Inside-R197/Continuation.lean#L24) | — | — |
| [`Continuation.excludes`](../papers/relay-2026-12-26/Inside-R197/Continuation.lean#L41) | — | — |

## Inside-R197.Imitation

[Open `papers/relay-2026-12-26/Inside-R197/Imitation.lean`](../papers/relay-2026-12-26/Inside-R197/Imitation.lean) · 38 lines · [Study](../papers/relay-2026-12-26/Inside-R197/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R197/Imitation-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Imitation.positive`](../papers/relay-2026-12-26/Inside-R197/Imitation.lean#L12) | — | — |
| [`Imitation.matchList`](../papers/relay-2026-12-26/Inside-R197/Imitation.lean#L15) | — | — |
| [`Imitation.close`](../papers/relay-2026-12-26/Inside-R197/Imitation.lean#L26) | — | — |

## Inside-R197.Profiles

[Open `papers/relay-2026-12-26/Inside-R197/Profiles.lean`](../papers/relay-2026-12-26/Inside-R197/Profiles.lean) · 79 lines · [Study](../papers/relay-2026-12-26/Inside-R197/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R197/Profiles-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Profiles.cancel`](../papers/relay-2026-12-26/Inside-R197/Profiles.lean#L35) | — | — |
| [`Profiles.count`](../papers/relay-2026-12-26/Inside-R197/Profiles.lean#L45) | — | — |
| [`Profiles.needed`](../papers/relay-2026-12-26/Inside-R197/Profiles.lean#L56) | — | — |
| [`Profiles.constant`](../papers/relay-2026-12-26/Inside-R197/Profiles.lean#L69) | — | — |
| [`Profiles.affine`](../papers/relay-2026-12-26/Inside-R197/Profiles.lean#L71) | — | — |

## Inside-R197.Reading

[Open `papers/relay-2026-12-26/Inside-R197/Reading.lean`](../papers/relay-2026-12-26/Inside-R197/Reading.lean) · 41 lines · [Study](../papers/relay-2026-12-26/Inside-R197/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R197/Reading-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Reading.best`](../papers/relay-2026-12-26/Inside-R197/Reading.lean#L8) | — | — |
| [`Reading.mass`](../papers/relay-2026-12-26/Inside-R197/Reading.lean#L15) | — | — |
| [`Reading.curvature`](../papers/relay-2026-12-26/Inside-R197/Reading.lean#L19) | — | — |
| [`Reading.difference`](../papers/relay-2026-12-26/Inside-R197/Reading.lean#L25) | — | — |
| [`Reading.drift`](../papers/relay-2026-12-26/Inside-R197/Reading.lean#L30) | — | — |

## Inside-R198.Edge

[Open `papers/relay-2026-12-26/Inside-R198/Edge.lean`](../papers/relay-2026-12-26/Inside-R198/Edge.lean) · 52 lines · [Study](../papers/relay-2026-12-26/Inside-R198/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R198/Edge-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Edge.residual (Inside-R198.Edge)`](../papers/relay-2026-12-26/Inside-R198/Edge.lean#L9) | — | — |
| [`Edge.low`](../papers/relay-2026-12-26/Inside-R198/Edge.lean#L13) | — | — |
| [`Edge.cannot`](../papers/relay-2026-12-26/Inside-R198/Edge.lean#L20) | — | — |
| [`Edge.noAtom`](../papers/relay-2026-12-26/Inside-R198/Edge.lean#L30) | — | — |

## Inside-R198.Four

[Open `papers/relay-2026-12-26/Inside-R198/Four.lean`](../papers/relay-2026-12-26/Inside-R198/Four.lean) · 57 lines · [Study](../papers/relay-2026-12-26/Inside-R198/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R198/Four-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Four.ratio`](../papers/relay-2026-12-26/Inside-R198/Four.lean#L9) | — | — |
| [`Four.grows`](../papers/relay-2026-12-26/Inside-R198/Four.lean#L17) | — | — |
| [`Four.solve`](../papers/relay-2026-12-26/Inside-R198/Four.lean#L23) | — | — |
| [`Four.determined`](../papers/relay-2026-12-26/Inside-R198/Four.lean#L35) | — | — |
| [`Four.recover`](../papers/relay-2026-12-26/Inside-R198/Four.lean#L44) | — | — |

## Inside-R198.Recover

[Open `papers/relay-2026-12-26/Inside-R198/Recover.lean`](../papers/relay-2026-12-26/Inside-R198/Recover.lean) · 55 lines · [Study](../papers/relay-2026-12-26/Inside-R198/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R198/Recover-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Recover.pair`](../papers/relay-2026-12-26/Inside-R198/Recover.lean#L8) | — | — |
| [`Recover.interval`](../papers/relay-2026-12-26/Inside-R198/Recover.lean#L14) | — | — |
| [`Recover.slope`](../papers/relay-2026-12-26/Inside-R198/Recover.lean#L21) | — | — |
| [`Recover.inverseLaw`](../papers/relay-2026-12-26/Inside-R198/Recover.lean#L24) | — | — |
| [`Recover.separate`](../papers/relay-2026-12-26/Inside-R198/Recover.lean#L33) | — | — |
| [`Recover.parameters`](../papers/relay-2026-12-26/Inside-R198/Recover.lean#L38) | — | — |
| [`Recover.offdiag`](../papers/relay-2026-12-26/Inside-R198/Recover.lean#L44) | — | — |

## Inside-R199.Threshold

[Open `papers/relay-2026-12-26/Inside-R199/Threshold.lean`](../papers/relay-2026-12-26/Inside-R199/Threshold.lean) · 63 lines · [Study](../papers/relay-2026-12-26/Inside-R199/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R199/Threshold-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Threshold.charged`](../papers/relay-2026-12-26/Inside-R199/Threshold.lean#L8) | — | — |
| [`Threshold.neutral`](../papers/relay-2026-12-26/Inside-R199/Threshold.lean#L12) | — | — |
| [`Threshold.finite`](../papers/relay-2026-12-26/Inside-R199/Threshold.lean#L16) | — | — |
| [`Threshold.bounded`](../papers/relay-2026-12-26/Inside-R199/Threshold.lean#L26) | — | — |
| [`Threshold.common`](../papers/relay-2026-12-26/Inside-R199/Threshold.lean#L35) | — | — |
| [`Threshold.readings`](../papers/relay-2026-12-26/Inside-R199/Threshold.lean#L47) | — | — |

## Inside-R199.Velocity

[Open `papers/relay-2026-12-26/Inside-R199/Velocity.lean`](../papers/relay-2026-12-26/Inside-R199/Velocity.lean) · 96 lines · [Study](../papers/relay-2026-12-26/Inside-R199/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R199/Velocity-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Velocity.slope`](../papers/relay-2026-12-26/Inside-R199/Velocity.lean#L10) | — | — |
| [`Velocity.precision`](../papers/relay-2026-12-26/Inside-R199/Velocity.lean#L16) | — | — |
| [`Velocity.removeDrift`](../papers/relay-2026-12-26/Inside-R199/Velocity.lean#L29) | — | — |
| [`Velocity.affine`](../papers/relay-2026-12-26/Inside-R199/Velocity.lean#L37) | — | — |
| [`Velocity.noLine`](../papers/relay-2026-12-26/Inside-R199/Velocity.lean#L46) | — | — |
| [`Velocity.interval`](../papers/relay-2026-12-26/Inside-R199/Velocity.lean#L61) | — | — |
| [`Velocity.reject`](../papers/relay-2026-12-26/Inside-R199/Velocity.lean#L69) | — | — |

## Inside-R199.Window

[Open `papers/relay-2026-12-26/Inside-R199/Window.lean`](../papers/relay-2026-12-26/Inside-R199/Window.lean) · 76 lines · [Study](../papers/relay-2026-12-26/Inside-R199/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R199/Window-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Window.cancel`](../papers/relay-2026-12-26/Inside-R199/Window.lean#L10) | — | — |
| [`Window.absorb`](../papers/relay-2026-12-26/Inside-R199/Window.lean#L16) | — | — |
| [`Window.weight`](../papers/relay-2026-12-26/Inside-R199/Window.lean#L20) | — | — |
| [`Window.scales`](../papers/relay-2026-12-26/Inside-R199/Window.lean#L25) | — | — |
| [`Window.rate`](../papers/relay-2026-12-26/Inside-R199/Window.lean#L43) | — | — |
| [`Window.bands`](../papers/relay-2026-12-26/Inside-R199/Window.lean#L52) | — | — |
| [`Window.ordered`](../papers/relay-2026-12-26/Inside-R199/Window.lean#L64) | — | — |

## Inside-R199.Witness

[Open `papers/relay-2026-12-26/Inside-R199/Witness.lean`](../papers/relay-2026-12-26/Inside-R199/Witness.lean) · 85 lines · [Study](../papers/relay-2026-12-26/Inside-R199/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R199/Witness-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Witness.paired`](../papers/relay-2026-12-26/Inside-R199/Witness.lean#L9) | — | — |
| [`Witness.upper`](../papers/relay-2026-12-26/Inside-R199/Witness.lean#L15) | — | — |
| [`Witness.lower`](../papers/relay-2026-12-26/Inside-R199/Witness.lean#L20) | — | — |
| [`Witness.moderate`](../papers/relay-2026-12-26/Inside-R199/Witness.lean#L27) | — | — |
| [`Witness.wide`](../papers/relay-2026-12-26/Inside-R199/Witness.lean#L36) | — | — |
| [`Witness.fourth`](../papers/relay-2026-12-26/Inside-R199/Witness.lean#L45) | — | — |
| [`Witness.budget`](../papers/relay-2026-12-26/Inside-R199/Witness.lean#L49) | — | — |
| [`Witness.test`](../papers/relay-2026-12-26/Inside-R199/Witness.lean#L59) | — | — |

## Inside-R200.Motion

[Open `papers/relay-2026-12-26/Inside-R200/Motion.lean`](../papers/relay-2026-12-26/Inside-R200/Motion.lean) · 164 lines · [Study](../papers/relay-2026-12-26/Inside-R200/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R200/Motion-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Motion.scalar_flat`](../papers/relay-2026-12-26/Inside-R200/Motion.lean#L18) | — | — |
| [`Motion.rigid`](../papers/relay-2026-12-26/Inside-R200/Motion.lean#L39) | — | — |
| [`Motion.gamma_slope`](../papers/relay-2026-12-26/Inside-R200/Motion.lean#L58) | — | — |
| [`Motion.scalar`](../papers/relay-2026-12-26/Inside-R200/Motion.lean#L74) | — | — |
| [`Motion.recover`](../papers/relay-2026-12-26/Inside-R200/Motion.lean#L95) | — | — |

## Inside-R200.Record

[Open `papers/relay-2026-12-26/Inside-R200/Record.lean`](../papers/relay-2026-12-26/Inside-R200/Record.lean) · 101 lines · [Study](../papers/relay-2026-12-26/Inside-R200/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R200/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record.lr`](../papers/relay-2026-12-26/Inside-R200/Record.lean#L8) | — | — |
| [`Record.weighted`](../papers/relay-2026-12-26/Inside-R200/Record.lean#L10) | — | — |
| [`Record.linear`](../papers/relay-2026-12-26/Inside-R200/Record.lean#L14) | — | — |
| [`Record.derivative`](../papers/relay-2026-12-26/Inside-R200/Record.lean#L20) | — | — |
| [`Record.factor`](../papers/relay-2026-12-26/Inside-R200/Record.lean#L26) | — | — |
| [`Record.normRate`](../papers/relay-2026-12-26/Inside-R200/Record.lean#L33) | — | — |
| [`Record.matrix`](../papers/relay-2026-12-26/Inside-R200/Record.lean#L45) | — | — |
| [`Record.toMass`](../papers/relay-2026-12-26/Inside-R200/Record.lean#L61) | — | — |

## Inside-R200.Transfer

[Open `papers/relay-2026-12-26/Inside-R200/Transfer.lean`](../papers/relay-2026-12-26/Inside-R200/Transfer.lean) · 73 lines · [Study](../papers/relay-2026-12-26/Inside-R200/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R200/Transfer-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Transfer.same`](../papers/relay-2026-12-26/Inside-R200/Transfer.lean#L13) | — | — |
| [`Transfer.sqError`](../papers/relay-2026-12-26/Inside-R200/Transfer.lean#L19) | — | — |
| [`Transfer.transferCost`](../papers/relay-2026-12-26/Inside-R200/Transfer.lean#L23) | — | — |
| [`Transfer.fromPairs`](../papers/relay-2026-12-26/Inside-R200/Transfer.lean#L40) | — | — |

## Inside-R200.Weight

[Open `papers/relay-2026-12-26/Inside-R200/Weight.lean`](../papers/relay-2026-12-26/Inside-R200/Weight.lean) · 52 lines · [Study](../papers/relay-2026-12-26/Inside-R200/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R200/Weight-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Weight.equal_plane`](../papers/relay-2026-12-26/Inside-R200/Weight.lean#L7) | — | — |
| [`Weight.axisymmetric`](../papers/relay-2026-12-26/Inside-R200/Weight.lean#L16) | — | — |
| [`Weight.normal`](../papers/relay-2026-12-26/Inside-R200/Weight.lean#L23) | — | — |
| [`Weight.step`](../papers/relay-2026-12-26/Inside-R200/Weight.lean#L29) | — | — |
| [`Weight.fourth`](../papers/relay-2026-12-26/Inside-R200/Weight.lean#L39) | — | — |

## Inside-R201.Average

[Open `papers/relay-2026-12-26/Inside-R201/Average.lean`](../papers/relay-2026-12-26/Inside-R201/Average.lean) · 157 lines · [Study](../papers/relay-2026-12-26/Inside-R201/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R201/Average-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Average.ordinary`](../papers/relay-2026-12-26/Inside-R201/Average.lean#L26) | — | — |
| [`Average.endpoint`](../papers/relay-2026-12-26/Inside-R201/Average.lean#L33) | — | — |
| [`Average.combine`](../papers/relay-2026-12-26/Inside-R201/Average.lean#L47) | — | — |
| [`Average.identity`](../papers/relay-2026-12-26/Inside-R201/Average.lean#L57) | — | — |
| [`Average.upper`](../papers/relay-2026-12-26/Inside-R201/Average.lean#L69) | — | — |
| [`Average.scalar_bounds`](../papers/relay-2026-12-26/Inside-R201/Average.lean#L85) | — | — |
| [`Average.lower`](../papers/relay-2026-12-26/Inside-R201/Average.lean#L109) | — | — |
| [`Average.finite_error`](../papers/relay-2026-12-26/Inside-R201/Average.lean#L123) | — | — |
| [`Average.vanish`](../papers/relay-2026-12-26/Inside-R201/Average.lean#L130) | — | — |

## Inside-R201.Buried

[Open `papers/relay-2026-12-26/Inside-R201/Buried.lean`](../papers/relay-2026-12-26/Inside-R201/Buried.lean) · 56 lines · [Study](../papers/relay-2026-12-26/Inside-R201/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R201/Buried-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Buried.noSplit`](../papers/relay-2026-12-26/Inside-R201/Buried.lean#L16) | — | — |
| [`Buried.flat`](../papers/relay-2026-12-26/Inside-R201/Buried.lean#L28) | — | — |
| [`Buried.massSquared`](../papers/relay-2026-12-26/Inside-R201/Buried.lean#L39) | — | — |

## Inside-R201.Network

[Open `papers/relay-2026-12-26/Inside-R201/Network.lean`](../papers/relay-2026-12-26/Inside-R201/Network.lean) · 93 lines · [Study](../papers/relay-2026-12-26/Inside-R201/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R201/Network-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Network.wave_zero`](../papers/relay-2026-12-26/Inside-R201/Network.lean#L24) | — | — |
| [`Network.edge_zero`](../papers/relay-2026-12-26/Inside-R201/Network.lean#L31) | — | — |
| [`Network.variance`](../papers/relay-2026-12-26/Inside-R201/Network.lean#L35) | — | — |
| [`Network.select`](../papers/relay-2026-12-26/Inside-R201/Network.lean#L72) | — | — |
| [`Network.connected`](../papers/relay-2026-12-26/Inside-R201/Network.lean#L83) | — | — |

## Inside-R201.ReturnTest

[Open `papers/relay-2026-12-26/Inside-R201/ReturnTest.lean`](../papers/relay-2026-12-26/Inside-R201/ReturnTest.lean) · 126 lines · [Study](../papers/relay-2026-12-26/Inside-R201/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R201/ReturnTest-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ReturnTest.propagate`](../papers/relay-2026-12-26/Inside-R201/ReturnTest.lean#L21) | — | — |
| [`ReturnTest.sinOnly`](../papers/relay-2026-12-26/Inside-R201/ReturnTest.lean#L26) | — | — |
| [`ReturnTest.atReturn`](../papers/relay-2026-12-26/Inside-R201/ReturnTest.lean#L38) | — | — |
| [`ReturnTest.noRay`](../papers/relay-2026-12-26/Inside-R201/ReturnTest.lean#L45) | — | — |
| [`ReturnTest.companion`](../papers/relay-2026-12-26/Inside-R201/ReturnTest.lean#L56) | — | — |
| [`ReturnTest.endImag`](../papers/relay-2026-12-26/Inside-R201/ReturnTest.lean#L75) | — | — |
| [`ReturnTest.noEndpoint`](../papers/relay-2026-12-26/Inside-R201/ReturnTest.lean#L86) | — | — |
| [`ReturnTest.unitPhase`](../papers/relay-2026-12-26/Inside-R201/ReturnTest.lean#L104) | — | — |
| [`ReturnTest.tick`](../papers/relay-2026-12-26/Inside-R201/ReturnTest.lean#L110) | — | — |

## Inside-R202.Joint

[Open `papers/relay-2026-12-26/Inside-R202/Joint.lean`](../papers/relay-2026-12-26/Inside-R202/Joint.lean) · 74 lines · [Study](../papers/relay-2026-12-26/Inside-R202/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R202/Joint-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Joint.support`](../papers/relay-2026-12-26/Inside-R202/Joint.lean#L10) | — | — |
| [`Joint.select`](../papers/relay-2026-12-26/Inside-R202/Joint.lean#L33) | — | — |

## Inside-R202.Loop

[Open `papers/relay-2026-12-26/Inside-R202/Loop.lean`](../papers/relay-2026-12-26/Inside-R202/Loop.lean) · 137 lines · [Study](../papers/relay-2026-12-26/Inside-R202/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R202/Loop-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Loop.clear`](../papers/relay-2026-12-26/Inside-R202/Loop.lean#L13) | — | — |
| [`Loop.cancel`](../papers/relay-2026-12-26/Inside-R202/Loop.lean#L18) | — | — |
| [`Loop.transport`](../papers/relay-2026-12-26/Inside-R202/Loop.lean#L60) | — | — |
| [`Loop.same`](../papers/relay-2026-12-26/Inside-R202/Loop.lean#L77) | — | — |
| [`Loop.visible`](../papers/relay-2026-12-26/Inside-R202/Loop.lean#L83) | — | — |
| [`Loop.regular`](../papers/relay-2026-12-26/Inside-R202/Loop.lean#L89) | — | — |
| [`Loop.boundary`](../papers/relay-2026-12-26/Inside-R202/Loop.lean#L116) | — | — |

## Inside-R202.Ports

[Open `papers/relay-2026-12-26/Inside-R202/Ports.lean`](../papers/relay-2026-12-26/Inside-R202/Ports.lean) · 79 lines · [Study](../papers/relay-2026-12-26/Inside-R202/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R202/Ports-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Ports.difference`](../papers/relay-2026-12-26/Inside-R202/Ports.lean#L14) | — | — |
| [`Ports.reaches`](../papers/relay-2026-12-26/Inside-R202/Ports.lean#L20) | — | — |
| [`Ports.bound`](../papers/relay-2026-12-26/Inside-R202/Ports.lean#L33) | — | — |
| [`Ports.majority`](../papers/relay-2026-12-26/Inside-R202/Ports.lean#L46) | — | — |
| [`Ports.crossing`](../papers/relay-2026-12-26/Inside-R202/Ports.lean#L58) | — | — |

## Inside-R203.Contact

[Open `papers/relay-2026-12-26/Inside-R203/Contact.lean`](../papers/relay-2026-12-26/Inside-R203/Contact.lean) · 118 lines · [Study](../papers/relay-2026-12-26/Inside-R203/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R203/Contact-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Contact.spread`](../papers/relay-2026-12-26/Inside-R203/Contact.lean#L12) | — | — |
| [`Contact.narrow`](../papers/relay-2026-12-26/Inside-R203/Contact.lean#L23) | — | — |
| [`Contact.reciprocity`](../papers/relay-2026-12-26/Inside-R203/Contact.lean#L36) | — | — |
| [`Contact.tolerance`](../papers/relay-2026-12-26/Inside-R203/Contact.lean#L41) | — | — |
| [`Contact.symmetrize`](../papers/relay-2026-12-26/Inside-R203/Contact.lean#L66) | — | — |
| [`Contact.boost`](../papers/relay-2026-12-26/Inside-R203/Contact.lean#L101) | — | — |
| [`Contact.gramFour`](../papers/relay-2026-12-26/Inside-R203/Contact.lean#L105) | — | — |

## Inside-R203.Repeat

[Open `papers/relay-2026-12-26/Inside-R203/Repeat.lean`](../papers/relay-2026-12-26/Inside-R203/Repeat.lean) · 80 lines · [Study](../papers/relay-2026-12-26/Inside-R203/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R203/Repeat-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Repeat.copies`](../papers/relay-2026-12-26/Inside-R203/Repeat.lean#L10) | — | — |
| [`Repeat.stable`](../papers/relay-2026-12-26/Inside-R203/Repeat.lean#L19) | — | — |
| [`Repeat.edge`](../papers/relay-2026-12-26/Inside-R203/Repeat.lean#L33) | — | — |
| [`Repeat.endpoint`](../papers/relay-2026-12-26/Inside-R203/Repeat.lean#L41) | — | — |
| [`Repeat.residue`](../papers/relay-2026-12-26/Inside-R203/Repeat.lean#L50) | — | — |

## Inside-R203.Step

[Open `papers/relay-2026-12-26/Inside-R203/Step.lean`](../papers/relay-2026-12-26/Inside-R203/Step.lean) · 97 lines · [Study](../papers/relay-2026-12-26/Inside-R203/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R203/Step-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Step.next`](../papers/relay-2026-12-26/Inside-R203/Step.lean#L30) | — | — |
| [`Step.repeatStep`](../papers/relay-2026-12-26/Inside-R203/Step.lean#L40) | — | — |
| [`Step.smallStable`](../papers/relay-2026-12-26/Inside-R203/Step.lean#L53) | — | — |
| [`Step.reachCone`](../papers/relay-2026-12-26/Inside-R203/Step.lean#L68) | — | — |
| [`Step.equal`](../papers/relay-2026-12-26/Inside-R203/Step.lean#L78) | — | — |
| [`Step.budget`](../papers/relay-2026-12-26/Inside-R203/Step.lean#L81) | — | — |

## Inside-R203.Wedge

[Open `papers/relay-2026-12-26/Inside-R203/Wedge.lean`](../papers/relay-2026-12-26/Inside-R203/Wedge.lean) · 150 lines · [Study](../papers/relay-2026-12-26/Inside-R203/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R203/Wedge-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Wedge.unitStep`](../papers/relay-2026-12-26/Inside-R203/Wedge.lean#L27) | — | — |
| [`Wedge.forward`](../papers/relay-2026-12-26/Inside-R203/Wedge.lean#L32) | — | — |
| [`Wedge.shear`](../papers/relay-2026-12-26/Inside-R203/Wedge.lean#L42) | — | — |
| [`Wedge.reduce`](../papers/relay-2026-12-26/Inside-R203/Wedge.lean#L50) | — | — |
| [`Wedge.normalize`](../papers/relay-2026-12-26/Inside-R203/Wedge.lean#L56) | — | — |
| [`Wedge.floor`](../papers/relay-2026-12-26/Inside-R203/Wedge.lean#L71) | — | — |
| [`Wedge.positive`](../papers/relay-2026-12-26/Inside-R203/Wedge.lean#L96) | — | — |
| [`Wedge.shape`](../papers/relay-2026-12-26/Inside-R203/Wedge.lean#L109) | — | — |

## Inside-R204.Gap

[Open `papers/relay-2026-12-26/Inside-R204/Gap.lean`](../papers/relay-2026-12-26/Inside-R204/Gap.lean) · 47 lines · [Study](../papers/relay-2026-12-26/Inside-R204/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R204/Gap-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Gap.project`](../papers/relay-2026-12-26/Inside-R204/Gap.lean#L10) | — | — |
| [`Gap.centralizer`](../papers/relay-2026-12-26/Inside-R204/Gap.lean#L15) | — | — |
| [`Gap.contraction`](../papers/relay-2026-12-26/Inside-R204/Gap.lean#L18) | — | — |
| [`Gap.dimension`](../papers/relay-2026-12-26/Inside-R204/Gap.lean#L26) | — | — |
| [`Gap.metric`](../papers/relay-2026-12-26/Inside-R204/Gap.lean#L35) | — | — |

## Inside-R204.Mass

[Open `papers/relay-2026-12-26/Inside-R204/Mass.lean`](../papers/relay-2026-12-26/Inside-R204/Mass.lean) · 46 lines · [Study](../papers/relay-2026-12-26/Inside-R204/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R204/Mass-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Mass.gap`](../papers/relay-2026-12-26/Inside-R204/Mass.lean#L9) | — | — |
| [`Mass.near`](../papers/relay-2026-12-26/Inside-R204/Mass.lean#L22) | — | — |
| [`Mass.high`](../papers/relay-2026-12-26/Inside-R204/Mass.lean#L32) | — | — |
| [`Mass.margins`](../papers/relay-2026-12-26/Inside-R204/Mass.lean#L35) | — | — |

## Inside-R204.Order

[Open `papers/relay-2026-12-26/Inside-R204/Order.lean`](../papers/relay-2026-12-26/Inside-R204/Order.lean) · 76 lines · [Study](../papers/relay-2026-12-26/Inside-R204/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R204/Order-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`OrderCheck.move`](../papers/relay-2026-12-26/Inside-R204/Order.lean#L10) | — | — |
| [`OrderCheck.signs`](../papers/relay-2026-12-26/Inside-R204/Order.lean#L23) | — | — |
| [`OrderCheck.oneSide`](../papers/relay-2026-12-26/Inside-R204/Order.lean#L38) | — | — |
| [`OrderCheck.orientation`](../papers/relay-2026-12-26/Inside-R204/Order.lean#L51) | — | — |
| [`OrderCheck.direction`](../papers/relay-2026-12-26/Inside-R204/Order.lean#L62) | — | — |

## Inside-R204.Probe

[Open `papers/relay-2026-12-26/Inside-R204/Probe.lean`](../papers/relay-2026-12-26/Inside-R204/Probe.lean) · 42 lines · [Study](../papers/relay-2026-12-26/Inside-R204/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R204/Probe-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Probe.outside`](../papers/relay-2026-12-26/Inside-R204/Probe.lean#L12) | — | — |
| [`Probe.dense`](../papers/relay-2026-12-26/Inside-R204/Probe.lean#L26) | — | — |
| [`Probe.small`](../papers/relay-2026-12-26/Inside-R204/Probe.lean#L33) | — | — |

## Inside-R204.Scores

[Open `papers/relay-2026-12-26/Inside-R204/Scores.lean`](../papers/relay-2026-12-26/Inside-R204/Scores.lean) · 119 lines · [Study](../papers/relay-2026-12-26/Inside-R204/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R204/Scores-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Scores.finitePay`](../papers/relay-2026-12-26/Inside-R204/Scores.lean#L12) | — | — |
| [`Scores.inclusion`](../papers/relay-2026-12-26/Inside-R204/Scores.lean#L40) | — | — |
| [`Scores.columns`](../papers/relay-2026-12-26/Inside-R204/Scores.lean#L50) | — | — |
| [`Scores.full`](../papers/relay-2026-12-26/Inside-R204/Scores.lean#L67) | — | — |
| [`Scores.recover`](../papers/relay-2026-12-26/Inside-R204/Scores.lean#L72) | — | — |
| [`Scores.nested`](../papers/relay-2026-12-26/Inside-R204/Scores.lean#L104) | — | — |

## Inside-R204.Triple

[Open `papers/relay-2026-12-26/Inside-R204/Triple.lean`](../papers/relay-2026-12-26/Inside-R204/Triple.lean) · 70 lines · [Study](../papers/relay-2026-12-26/Inside-R204/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R204/Triple-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Triple.root`](../papers/relay-2026-12-26/Inside-R204/Triple.lean#L17) | — | — |
| [`Triple.nine`](../papers/relay-2026-12-26/Inside-R204/Triple.lean#L23) | — | — |
| [`Triple.gram`](../papers/relay-2026-12-26/Inside-R204/Triple.lean#L44) | — | — |
| [`Triple.jordan`](../papers/relay-2026-12-26/Inside-R204/Triple.lean#L51) | — | — |

## Inside-R205.Average

[Open `papers/relay-2026-12-26/Inside-R205/Average.lean`](../papers/relay-2026-12-26/Inside-R205/Average.lean) · 66 lines · [Study](../papers/relay-2026-12-26/Inside-R205/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R205/Average-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`FrameAverage.denominator`](../papers/relay-2026-12-26/Inside-R205/Average.lean#L9) | — | — |
| [`FrameAverage.normalize`](../papers/relay-2026-12-26/Inside-R205/Average.lean#L13) | — | — |
| [`FrameAverage.product`](../papers/relay-2026-12-26/Inside-R205/Average.lean#L28) | — | — |
| [`FrameAverage.two`](../papers/relay-2026-12-26/Inside-R205/Average.lean#L33) | — | — |
| [`FrameAverage.four`](../papers/relay-2026-12-26/Inside-R205/Average.lean#L43) | — | — |
| [`FrameAverage.walk`](../papers/relay-2026-12-26/Inside-R205/Average.lean#L51) | — | — |

## Inside-R205.Copies

[Open `papers/relay-2026-12-26/Inside-R205/Copies.lean`](../papers/relay-2026-12-26/Inside-R205/Copies.lean) · 63 lines · [Study](../papers/relay-2026-12-26/Inside-R205/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R205/Copies-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Copies.image`](../papers/relay-2026-12-26/Inside-R205/Copies.lean#L21) | — | — |
| [`Copies.fixed`](../papers/relay-2026-12-26/Inside-R205/Copies.lean#L23) | — | — |
| [`Copies.rows`](../papers/relay-2026-12-26/Inside-R205/Copies.lean#L27) | — | — |
| [`Copies.same`](../papers/relay-2026-12-26/Inside-R205/Copies.lean#L44) | — | — |
| [`Copies.observations`](../papers/relay-2026-12-26/Inside-R205/Copies.lean#L48) | — | — |

## Inside-R205.Phase

[Open `papers/relay-2026-12-26/Inside-R205/Phase.lean`](../papers/relay-2026-12-26/Inside-R205/Phase.lean) · 70 lines · [Study](../papers/relay-2026-12-26/Inside-R205/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R205/Phase-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Phase.contrast`](../papers/relay-2026-12-26/Inside-R205/Phase.lean#L11) | — | — |
| [`Phase.collision`](../papers/relay-2026-12-26/Inside-R205/Phase.lean#L18) | — | — |
| [`Phase.amplitude`](../papers/relay-2026-12-26/Inside-R205/Phase.lean#L28) | — | — |
| [`Phase.difference`](../papers/relay-2026-12-26/Inside-R205/Phase.lean#L43) | — | — |
| [`Phase.quadrature`](../papers/relay-2026-12-26/Inside-R205/Phase.lean#L49) | — | — |
| [`Phase.rate`](../papers/relay-2026-12-26/Inside-R205/Phase.lean#L54) | — | — |

## Inside-R205.Rank

[Open `papers/relay-2026-12-26/Inside-R205/Rank.lean`](../papers/relay-2026-12-26/Inside-R205/Rank.lean) · 127 lines · [Study](../papers/relay-2026-12-26/Inside-R205/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R205/Rank-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`RankTest.robust`](../papers/relay-2026-12-26/Inside-R205/Rank.lean#L15) | — | — |
| [`RankTest.uniform`](../papers/relay-2026-12-26/Inside-R205/Rank.lean#L33) | — | — |
| [`RankTest.propagation`](../papers/relay-2026-12-26/Inside-R205/Rank.lean#L45) | — | — |
| [`RankTest.precondition`](../papers/relay-2026-12-26/Inside-R205/Rank.lean#L54) | — | — |
| [`RankTest.modes`](../papers/relay-2026-12-26/Inside-R205/Rank.lean#L63) | — | — |
| [`RankTest.count`](../papers/relay-2026-12-26/Inside-R205/Rank.lean#L70) | — | — |
| [`RankTest.projected`](../papers/relay-2026-12-26/Inside-R205/Rank.lean#L76) | — | — |
| [`RankTest.projector`](../papers/relay-2026-12-26/Inside-R205/Rank.lean#L87) | — | — |
| [`RankTest.exact_iff`](../papers/relay-2026-12-26/Inside-R205/Rank.lean#L99) | — | — |

## Inside-R205.Readings

[Open `papers/relay-2026-12-26/Inside-R205/Readings.lean`](../papers/relay-2026-12-26/Inside-R205/Readings.lean) · 52 lines · [Study](../papers/relay-2026-12-26/Inside-R205/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R205/Readings-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Readings.bias`](../papers/relay-2026-12-26/Inside-R205/Readings.lean#L12) | — | — |
| [`Readings.certify`](../papers/relay-2026-12-26/Inside-R205/Readings.lean#L22) | — | — |
| [`Readings.pencil`](../papers/relay-2026-12-26/Inside-R205/Readings.lean#L36) | — | — |
| [`Readings.masses`](../papers/relay-2026-12-26/Inside-R205/Readings.lean#L43) | — | — |

## Inside-R206.Arc

[Open `papers/relay-2026-12-26/Inside-R206/Arc.lean`](../papers/relay-2026-12-26/Inside-R206/Arc.lean) · 80 lines · [Study](../papers/relay-2026-12-26/Inside-R206/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R206/Arc-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Arc.phase`](../papers/relay-2026-12-26/Inside-R206/Arc.lean#L12) | — | — |
| [`Arc.span`](../papers/relay-2026-12-26/Inside-R206/Arc.lean#L20) | — | — |
| [`Arc.point`](../papers/relay-2026-12-26/Inside-R206/Arc.lean#L25) | — | — |
| [`Arc.overlap`](../papers/relay-2026-12-26/Inside-R206/Arc.lean#L29) | — | — |
| [`Arc.decision`](../papers/relay-2026-12-26/Inside-R206/Arc.lean#L36) | — | — |
| [`Arc.converse`](../papers/relay-2026-12-26/Inside-R206/Arc.lean#L45) | — | — |
| [`Arc.threshold`](../papers/relay-2026-12-26/Inside-R206/Arc.lean#L53) | — | — |
| [`Arc.critical`](../papers/relay-2026-12-26/Inside-R206/Arc.lean#L66) | — | — |

## Inside-R206.Budgets

[Open `papers/relay-2026-12-26/Inside-R206/Budgets.lean`](../papers/relay-2026-12-26/Inside-R206/Budgets.lean) · 54 lines · [Study](../papers/relay-2026-12-26/Inside-R206/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R206/Budgets-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Budgets.resource`](../papers/relay-2026-12-26/Inside-R206/Budgets.lean#L10) | — | — |
| [`Budgets.invariant`](../papers/relay-2026-12-26/Inside-R206/Budgets.lean#L23) | — | — |
| [`Budgets.residual`](../papers/relay-2026-12-26/Inside-R206/Budgets.lean#L28) | — | — |
| [`Budgets.passes`](../papers/relay-2026-12-26/Inside-R206/Budgets.lean#L38) | — | — |

## Inside-R206.Cost

[Open `papers/relay-2026-12-26/Inside-R206/Cost.lean`](../papers/relay-2026-12-26/Inside-R206/Cost.lean) · 250 lines · [Study](../papers/relay-2026-12-26/Inside-R206/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R206/Cost-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Cost.invert`](../papers/relay-2026-12-26/Inside-R206/Cost.lean#L18) | — | — |
| [`Cost.acauchy`](../papers/relay-2026-12-26/Inside-R206/Cost.lean#L28) | — | — |
| [`Cost.budget`](../papers/relay-2026-12-26/Inside-R206/Cost.lean#L40) | — | — |
| [`Cost.quadratic`](../papers/relay-2026-12-26/Inside-R206/Cost.lean#L49) | — | — |
| [`Cost.shared`](../papers/relay-2026-12-26/Inside-R206/Cost.lean#L58) | — | — |
| [`Cost.relax`](../papers/relay-2026-12-26/Inside-R206/Cost.lean#L71) | — | — |
| [`Cost.coherence`](../papers/relay-2026-12-26/Inside-R206/Cost.lean#L80) | — | — |
| [`Cost.parity`](../papers/relay-2026-12-26/Inside-R206/Cost.lean#L103) | — | — |
| [`Cost.optimal`](../papers/relay-2026-12-26/Inside-R206/Cost.lean#L118) | — | — |
| [`Cost.phase`](../papers/relay-2026-12-26/Inside-R206/Cost.lean#L129) | — | — |
| [`Cost.gap`](../papers/relay-2026-12-26/Inside-R206/Cost.lean#L159) | — | — |
| [`Cost.zeroError`](../papers/relay-2026-12-26/Inside-R206/Cost.lean#L174) | — | — |
| [`Cost.threshold`](../papers/relay-2026-12-26/Inside-R206/Cost.lean#L178) | — | — |
| [`Cost.oneParticle`](../papers/relay-2026-12-26/Inside-R206/Cost.lean#L186) | — | — |
| [`Cost.meanSquare`](../papers/relay-2026-12-26/Inside-R206/Cost.lean#L191) | — | — |
| [`Cost.phaseMean`](../papers/relay-2026-12-26/Inside-R206/Cost.lean#L203) | — | — |
| [`Cost.mixedGap`](../papers/relay-2026-12-26/Inside-R206/Cost.lean#L213) | — | — |

## Inside-R206.Energy

[Open `papers/relay-2026-12-26/Inside-R206/Energy.lean`](../papers/relay-2026-12-26/Inside-R206/Energy.lean) · 91 lines · [Study](../papers/relay-2026-12-26/Inside-R206/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R206/Energy-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Energy.root`](../papers/relay-2026-12-26/Inside-R206/Energy.lean#L12) | — | — |
| [`Energy.residual`](../papers/relay-2026-12-26/Inside-R206/Energy.lean#L24) | — | — |
| [`Energy.center`](../papers/relay-2026-12-26/Inside-R206/Energy.lean#L38) | — | — |
| [`Energy.low`](../papers/relay-2026-12-26/Inside-R206/Energy.lean#L55) | — | — |
| [`Energy.high`](../papers/relay-2026-12-26/Inside-R206/Energy.lean#L66) | — | — |
| [`Energy.phase`](../papers/relay-2026-12-26/Inside-R206/Energy.lean#L74) | — | — |

## Inside-R206.Products

[Open `papers/relay-2026-12-26/Inside-R206/Products.lean`](../papers/relay-2026-12-26/Inside-R206/Products.lean) · 245 lines · [Study](../papers/relay-2026-12-26/Inside-R206/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R206/Products-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Products.two`](../papers/relay-2026-12-26/Inside-R206/Products.lean#L15) | — | — |
| [`Products.unit`](../papers/relay-2026-12-26/Inside-R206/Products.lean#L22) | — | — |
| [`Products.lipschitz`](../papers/relay-2026-12-26/Inside-R206/Products.lean#L27) | — | — |
| [`Products.constant`](../papers/relay-2026-12-26/Inside-R206/Products.lean#L42) | — | — |
| [`Products.nodeUnit`](../papers/relay-2026-12-26/Inside-R206/Products.lean#L71) | — | — |
| [`Products.crossUnit`](../papers/relay-2026-12-26/Inside-R206/Products.lean#L75) | — | — |
| [`Products.phaseUnit`](../papers/relay-2026-12-26/Inside-R206/Products.lean#L78) | — | — |
| [`Products.nodeError`](../papers/relay-2026-12-26/Inside-R206/Products.lean#L81) | — | — |
| [`Products.crossError`](../papers/relay-2026-12-26/Inside-R206/Products.lean#L88) | — | — |
| [`Products.crossTotal`](../papers/relay-2026-12-26/Inside-R206/Products.lean#L94) | — | — |
| [`Products.branch`](../papers/relay-2026-12-26/Inside-R206/Products.lean#L99) | — | — |
| [`Products.uniform`](../papers/relay-2026-12-26/Inside-R206/Products.lean#L110) | — | — |
| [`Products.toggle`](../papers/relay-2026-12-26/Inside-R206/Products.lean#L121) | — | — |
| [`Products.wrongPort`](../papers/relay-2026-12-26/Inside-R206/Products.lean#L145) | — | — |
| [`Products.signs`](../papers/relay-2026-12-26/Inside-R206/Products.lean#L151) | — | — |
| [`Products.orthogonal`](../papers/relay-2026-12-26/Inside-R206/Products.lean#L155) | — | — |
| [`Products.codeOrthogonal`](../papers/relay-2026-12-26/Inside-R206/Products.lean#L164) | — | — |
| [`Products.linearScore`](../papers/relay-2026-12-26/Inside-R206/Products.lean#L177) | — | — |
| [`Products.sharpScore`](../papers/relay-2026-12-26/Inside-R206/Products.lean#L182) | — | — |
| [`Products.mixture`](../papers/relay-2026-12-26/Inside-R206/Products.lean#L188) | — | — |
| [`Products.balancedBound`](../papers/relay-2026-12-26/Inside-R206/Products.lean#L211) | — | — |

## Inside-R206.Strategy

[Open `papers/relay-2026-12-26/Inside-R206/Strategy.lean`](../papers/relay-2026-12-26/Inside-R206/Strategy.lean) · 90 lines · [Study](../papers/relay-2026-12-26/Inside-R206/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R206/Strategy-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Strategy.cancel`](../papers/relay-2026-12-26/Inside-R206/Strategy.lean#L13) | — | — |
| [`Strategy.arithmetic`](../papers/relay-2026-12-26/Inside-R206/Strategy.lean#L19) | — | — |
| [`Strategy.sequence`](../papers/relay-2026-12-26/Inside-R206/Strategy.lean#L24) | — | — |
| [`Strategy.score`](../papers/relay-2026-12-26/Inside-R206/Strategy.lean#L48) | — | — |
| [`Strategy.memory`](../papers/relay-2026-12-26/Inside-R206/Strategy.lean#L54) | — | — |
| [`Strategy.share`](../papers/relay-2026-12-26/Inside-R206/Strategy.lean#L66) | — | — |
| [`Strategy.align`](../papers/relay-2026-12-26/Inside-R206/Strategy.lean#L74) | — | — |

## Inside-R206.Triples

[Open `papers/relay-2026-12-26/Inside-R206/Triples.lean`](../papers/relay-2026-12-26/Inside-R206/Triples.lean) · 65 lines · [Study](../papers/relay-2026-12-26/Inside-R206/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R206/Triples-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Triples.level`](../papers/relay-2026-12-26/Inside-R206/Triples.lean#L12) | — | — |
| [`Triples.pair`](../papers/relay-2026-12-26/Inside-R206/Triples.lean#L17) | — | — |
| [`Triples.odd`](../papers/relay-2026-12-26/Inside-R206/Triples.lean#L28) | — | — |
| [`Triples.leading`](../papers/relay-2026-12-26/Inside-R206/Triples.lean#L42) | — | — |
| [`Triples.hyper`](../papers/relay-2026-12-26/Inside-R206/Triples.lean#L46) | — | — |

## Inside-R207.Bridge

[Open `papers/relay-2026-12-26/Inside-R207/Bridge.lean`](../papers/relay-2026-12-26/Inside-R207/Bridge.lean) · 73 lines · [Study](../papers/relay-2026-12-26/Inside-R207/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R207/Bridge-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Bridge.finite`](../papers/relay-2026-12-26/Inside-R207/Bridge.lean#L25) | — | — |
| [`Bridge.limit`](../papers/relay-2026-12-26/Inside-R207/Bridge.lean#L48) | — | — |
| [`Bridge.separation`](../papers/relay-2026-12-26/Inside-R207/Bridge.lean#L60) | — | — |

## Inside-R207.Comb

[Open `papers/relay-2026-12-26/Inside-R207/Comb.lean`](../papers/relay-2026-12-26/Inside-R207/Comb.lean) · 99 lines · [Study](../papers/relay-2026-12-26/Inside-R207/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R207/Comb-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Comb.perturbation`](../papers/relay-2026-12-26/Inside-R207/Comb.lean#L10) | — | — |
| [`Comb.recovery`](../papers/relay-2026-12-26/Inside-R207/Comb.lean#L18) | — | — |
| [`Comb.rate`](../papers/relay-2026-12-26/Inside-R207/Comb.lean#L27) | — | — |
| [`Comb.resolved`](../papers/relay-2026-12-26/Inside-R207/Comb.lean#L34) | — | — |
| [`Comb.doubling`](../papers/relay-2026-12-26/Inside-R207/Comb.lean#L41) | — | — |
| [`Comb.separation`](../papers/relay-2026-12-26/Inside-R207/Comb.lean#L46) | — | — |
| [`Comb.opposite`](../papers/relay-2026-12-26/Inside-R207/Comb.lean#L53) | — | — |
| [`Comb.bracket`](../papers/relay-2026-12-26/Inside-R207/Comb.lean#L59) | — | — |
| [`Comb.sufficient`](../papers/relay-2026-12-26/Inside-R207/Comb.lean#L71) | — | — |

## Inside-R207.Counts

[Open `papers/relay-2026-12-26/Inside-R207/Counts.lean`](../papers/relay-2026-12-26/Inside-R207/Counts.lean) · 92 lines · [Study](../papers/relay-2026-12-26/Inside-R207/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R207/Counts-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Counts.quadratures`](../papers/relay-2026-12-26/Inside-R207/Counts.lean#L21) | — | — |
| [`Counts.reference`](../papers/relay-2026-12-26/Inside-R207/Counts.lean#L32) | — | — |
| [`Counts.weights`](../papers/relay-2026-12-26/Inside-R207/Counts.lean#L42) | — | — |
| [`Counts.stable`](../papers/relay-2026-12-26/Inside-R207/Counts.lean#L50) | — | — |
| [`Counts.disk`](../papers/relay-2026-12-26/Inside-R207/Counts.lean#L62) | — | — |
| [`Counts.flag`](../papers/relay-2026-12-26/Inside-R207/Counts.lean#L71) | — | — |
| [`Counts.block`](../papers/relay-2026-12-26/Inside-R207/Counts.lean#L78) | — | — |

## Inside-R207.Geometry

[Open `papers/relay-2026-12-26/Inside-R207/Geometry.lean`](../papers/relay-2026-12-26/Inside-R207/Geometry.lean) · 390 lines · [Study](../papers/relay-2026-12-26/Inside-R207/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R207/Geometry-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Geometry.transverse`](../papers/relay-2026-12-26/Inside-R207/Geometry.lean#L23) | — | — |
| [`Geometry.rim_compact`](../papers/relay-2026-12-26/Inside-R207/Geometry.lean#L35) | — | — |
| [`Geometry.normalized`](../papers/relay-2026-12-26/Inside-R207/Geometry.lean#L39) | — | — |
| [`Geometry.uniform`](../papers/relay-2026-12-26/Inside-R207/Geometry.lean#L52) | — | — |
| [`Geometry.shell`](../papers/relay-2026-12-26/Inside-R207/Geometry.lean#L90) | — | — |
| [`Geometry.total_rest`](../papers/relay-2026-12-26/Inside-R207/Geometry.lean#L101) | — | — |
| [`Geometry.variation`](../papers/relay-2026-12-26/Inside-R207/Geometry.lean#L111) | — | — |
| [`Geometry.energy_sum`](../papers/relay-2026-12-26/Inside-R207/Geometry.lean#L120) | — | — |
| [`Geometry.displacement`](../papers/relay-2026-12-26/Inside-R207/Geometry.lean#L138) | — | — |
| [`Geometry.full_rank`](../papers/relay-2026-12-26/Inside-R207/Geometry.lean#L156) | — | — |
| [`Geometry.shear_rank`](../papers/relay-2026-12-26/Inside-R207/Geometry.lean#L167) | — | — |
| [`Geometry.separation`](../papers/relay-2026-12-26/Inside-R207/Geometry.lean#L178) | — | — |
| [`Geometry.cluster_gap`](../papers/relay-2026-12-26/Inside-R207/Geometry.lean#L183) | — | — |
| [`Geometry.exterior`](../papers/relay-2026-12-26/Inside-R207/Geometry.lean#L189) | — | — |
| [`Geometry.half_line`](../papers/relay-2026-12-26/Inside-R207/Geometry.lean#L198) | — | — |
| [`Geometry.outer_mass`](../papers/relay-2026-12-26/Inside-R207/Geometry.lean#L212) | — | — |
| [`Geometry.margin`](../papers/relay-2026-12-26/Inside-R207/Geometry.lean#L217) | — | — |
| [`Geometry.spacelike`](../papers/relay-2026-12-26/Inside-R207/Geometry.lean#L224) | — | — |
| [`Geometry.time_slices`](../papers/relay-2026-12-26/Inside-R207/Geometry.lean#L233) | — | — |
| [`Geometry.speed`](../papers/relay-2026-12-26/Inside-R207/Geometry.lean#L239) | — | — |
| [`Geometry.inner_radius`](../papers/relay-2026-12-26/Inside-R207/Geometry.lean#L245) | — | — |
| [`Geometry.outer_radius`](../papers/relay-2026-12-26/Inside-R207/Geometry.lean#L262) | — | — |
| [`Geometry.shells`](../papers/relay-2026-12-26/Inside-R207/Geometry.lean#L271) | — | — |
| [`Geometry.mass_phase`](../papers/relay-2026-12-26/Inside-R207/Geometry.lean#L285) | — | — |
| [`Geometry.central_time`](../papers/relay-2026-12-26/Inside-R207/Geometry.lean#L300) | — | — |
| [`Geometry.uniform_spectator`](../papers/relay-2026-12-26/Inside-R207/Geometry.lean#L312) | — | — |
| [`Geometry.uniform_reference`](../papers/relay-2026-12-26/Inside-R207/Geometry.lean#L331) | — | — |
| [`Geometry.uniform_pair`](../papers/relay-2026-12-26/Inside-R207/Geometry.lean#L347) | — | — |

## Inside-R207.Kink

[Open `papers/relay-2026-12-26/Inside-R207/Kink.lean`](../papers/relay-2026-12-26/Inside-R207/Kink.lean) · 89 lines · [Study](../papers/relay-2026-12-26/Inside-R207/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R207/Kink-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Kink.from_slopes`](../papers/relay-2026-12-26/Inside-R207/Kink.lean#L23) | — | — |
| [`Kink.smooth`](../papers/relay-2026-12-26/Inside-R207/Kink.lean#L31) | — | — |
| [`Kink.product`](../papers/relay-2026-12-26/Inside-R207/Kink.lean#L35) | — | — |
| [`Kink.vanishing`](../papers/relay-2026-12-26/Inside-R207/Kink.lean#L43) | — | — |
| [`Kink.dense_set`](../papers/relay-2026-12-26/Inside-R207/Kink.lean#L49) | — | — |
| [`Kink.relative`](../papers/relay-2026-12-26/Inside-R207/Kink.lean#L55) | — | — |
| [`Kink.residual`](../papers/relay-2026-12-26/Inside-R207/Kink.lean#L63) | — | — |
| [`Kink.recover`](../papers/relay-2026-12-26/Inside-R207/Kink.lean#L74) | — | — |

## Inside-R207.Readout

[Open `papers/relay-2026-12-26/Inside-R207/Readout.lean`](../papers/relay-2026-12-26/Inside-R207/Readout.lean) · 500 lines · [Study](../papers/relay-2026-12-26/Inside-R207/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R207/Readout-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Readout.expansion`](../papers/relay-2026-12-26/Inside-R207/Readout.lean#L21) | — | — |
| [`Readout.bounded (Inside-R207.Readout)`](../papers/relay-2026-12-26/Inside-R207/Readout.lean#L33) | — | — |
| [`Readout.normalization`](../papers/relay-2026-12-26/Inside-R207/Readout.lean#L47) | — | — |
| [`Readout.fringe`](../papers/relay-2026-12-26/Inside-R207/Readout.lean#L61) | — | — |
| [`Readout.mask_exact`](../papers/relay-2026-12-26/Inside-R207/Readout.lean#L79) | — | — |
| [`Readout.vis_bound`](../papers/relay-2026-12-26/Inside-R207/Readout.lean#L87) | — | — |
| [`Readout.invert`](../papers/relay-2026-12-26/Inside-R207/Readout.lean#L102) | — | — |
| [`Readout.recover_exact`](../papers/relay-2026-12-26/Inside-R207/Readout.lean#L117) | — | — |
| [`Readout.diff_error`](../papers/relay-2026-12-26/Inside-R207/Readout.lean#L126) | — | — |
| [`Readout.components`](../papers/relay-2026-12-26/Inside-R207/Readout.lean#L135) | — | — |
| [`Readout.stable`](../papers/relay-2026-12-26/Inside-R207/Readout.lean#L145) | — | — |
| [`Readout.reference (Inside-R207.Readout)`](../papers/relay-2026-12-26/Inside-R207/Readout.lean#L152) | — | — |
| [`Readout.composition`](../papers/relay-2026-12-26/Inside-R207/Readout.lean#L162) | — | — |
| [`Readout.rise_gt`](../papers/relay-2026-12-26/Inside-R207/Readout.lean#L172) | — | — |
| [`Readout.moment_band`](../papers/relay-2026-12-26/Inside-R207/Readout.lean#L180) | — | — |
| [`Readout.wave_bounded`](../papers/relay-2026-12-26/Inside-R207/Readout.lean#L221) | — | — |
| [`Readout.oscillation`](../papers/relay-2026-12-26/Inside-R207/Readout.lean#L224) | — | — |
| [`Readout.visibility`](../papers/relay-2026-12-26/Inside-R207/Readout.lean#L234) | — | — |
| [`Readout.vis_le`](../papers/relay-2026-12-26/Inside-R207/Readout.lean#L267) | — | — |
| [`Readout.resolution`](../papers/relay-2026-12-26/Inside-R207/Readout.lean#L281) | — | — |
| [`Readout.unitize_norm`](../papers/relay-2026-12-26/Inside-R207/Readout.lean#L307) | — | — |
| [`Readout.gain_free`](../papers/relay-2026-12-26/Inside-R207/Readout.lean#L311) | — | — |
| [`Readout.chain_step`](../papers/relay-2026-12-26/Inside-R207/Readout.lean#L330) | — | — |
| [`Readout.bessel`](../papers/relay-2026-12-26/Inside-R207/Readout.lean#L339) | — | — |
| [`Readout.direct`](../papers/relay-2026-12-26/Inside-R207/Readout.lean#L385) | — | — |
| [`Readout.count`](../papers/relay-2026-12-26/Inside-R207/Readout.lean#L407) | — | — |
| [`Readout.anchored`](../papers/relay-2026-12-26/Inside-R207/Readout.lean#L417) | — | — |
| [`Readout.chain`](../papers/relay-2026-12-26/Inside-R207/Readout.lean#L452) | — | — |

## Inside-R207.Room

[Open `papers/relay-2026-12-26/Inside-R207/Room.lean`](../papers/relay-2026-12-26/Inside-R207/Room.lean) · 61 lines · [Study](../papers/relay-2026-12-26/Inside-R207/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R207/Room-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Room.vacuum`](../papers/relay-2026-12-26/Inside-R207/Room.lean#L10) | — | — |
| [`Room.counter`](../papers/relay-2026-12-26/Inside-R207/Room.lean#L17) | — | — |
| [`Room.deficit`](../papers/relay-2026-12-26/Inside-R207/Room.lean#L24) | — | — |
| [`Room.select`](../papers/relay-2026-12-26/Inside-R207/Room.lean#L32) | — | — |
| [`Room.reject`](../papers/relay-2026-12-26/Inside-R207/Room.lean#L39) | — | — |
| [`Room.twoState`](../papers/relay-2026-12-26/Inside-R207/Room.lean#L48) | — | — |

## Inside-R207.Slow

[Open `papers/relay-2026-12-26/Inside-R207/Slow.lean`](../papers/relay-2026-12-26/Inside-R207/Slow.lean) · 187 lines · [Study](../papers/relay-2026-12-26/Inside-R207/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R207/Slow-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Slow.scale`](../papers/relay-2026-12-26/Inside-R207/Slow.lean#L17) | — | — |
| [`Slow.energy`](../papers/relay-2026-12-26/Inside-R207/Slow.lean#L26) | — | — |
| [`Slow.total_mass`](../papers/relay-2026-12-26/Inside-R207/Slow.lean#L36) | — | — |
| [`Slow.inner_speed`](../papers/relay-2026-12-26/Inside-R207/Slow.lean#L45) | — | — |
| [`Slow.outer_speed`](../papers/relay-2026-12-26/Inside-R207/Slow.lean#L54) | — | — |
| [`Slow.rest`](../papers/relay-2026-12-26/Inside-R207/Slow.lean#L69) | — | — |
| [`Slow.shift`](../papers/relay-2026-12-26/Inside-R207/Slow.lean#L80) | — | — |
| [`Slow.bounds`](../papers/relay-2026-12-26/Inside-R207/Slow.lean#L90) | — | — |
| [`Slow.slices`](../papers/relay-2026-12-26/Inside-R207/Slow.lean#L104) | — | — |
| [`Slow.inner_radius`](../papers/relay-2026-12-26/Inside-R207/Slow.lean#L116) | — | — |
| [`Slow.outer_radius`](../papers/relay-2026-12-26/Inside-R207/Slow.lean#L128) | — | — |
| [`Slow.time_gap`](../papers/relay-2026-12-26/Inside-R207/Slow.lean#L136) | — | — |
| [`Slow.radial_margin`](../papers/relay-2026-12-26/Inside-R207/Slow.lean#L142) | — | — |
| [`Slow.spacelike`](../papers/relay-2026-12-26/Inside-R207/Slow.lean#L151) | — | — |
| [`Slow.scaled`](../papers/relay-2026-12-26/Inside-R207/Slow.lean#L163) | — | — |

## Inside-R208.Cycle

[Open `papers/relay-2026-12-26/Inside-R208/Cycle.lean`](../papers/relay-2026-12-26/Inside-R208/Cycle.lean) · 265 lines · [Study](../papers/relay-2026-12-26/Inside-R208/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R208/Cycle-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Cycle.site0`](../papers/relay-2026-12-26/Inside-R208/Cycle.lean#L34) | — | — |
| [`Cycle.site1`](../papers/relay-2026-12-26/Inside-R208/Cycle.lean#L40) | — | — |
| [`Cycle.site2`](../papers/relay-2026-12-26/Inside-R208/Cycle.lean#L49) | — | — |
| [`Cycle.site3`](../papers/relay-2026-12-26/Inside-R208/Cycle.lean#L57) | — | — |
| [`Cycle.site4`](../papers/relay-2026-12-26/Inside-R208/Cycle.lean#L65) | — | — |
| [`Cycle.evolution`](../papers/relay-2026-12-26/Inside-R208/Cycle.lean#L71) | — | — |
| [`Cycle.initial`](../papers/relay-2026-12-26/Inside-R208/Cycle.lean#L74) | — | — |
| [`Cycle.arrival`](../papers/relay-2026-12-26/Inside-R208/Cycle.lean#L78) | — | — |
| [`Cycle.conserved`](../papers/relay-2026-12-26/Inside-R208/Cycle.lean#L86) | Exact conservation for every solution and any real link parameter. | — |
| [`Cycle.normalized`](../papers/relay-2026-12-26/Inside-R208/Cycle.lean#L99) | — | — |
| [`Cycle.difference`](../papers/relay-2026-12-26/Inside-R208/Cycle.lean#L105) | — | — |
| [`Cycle.unique_solution`](../papers/relay-2026-12-26/Inside-R208/Cycle.lean#L119) | — | — |
| [`Cycle.schrodinger`](../papers/relay-2026-12-26/Inside-R208/Cycle.lean#L141) | — | — |
| [`Cycle.complex_initial`](../papers/relay-2026-12-26/Inside-R208/Cycle.lean#L166) | — | — |
| [`Cycle.complex_arrival`](../papers/relay-2026-12-26/Inside-R208/Cycle.lean#L171) | — | — |
| [`Cycle.complex_normalized`](../papers/relay-2026-12-26/Inside-R208/Cycle.lean#L177) | — | — |
| [`Cycle.balanced_readout`](../papers/relay-2026-12-26/Inside-R208/Cycle.lean#L186) | — | — |
| [`Cycle.bare_population`](../papers/relay-2026-12-26/Inside-R208/Cycle.lean#L199) | — | — |
| [`Cycle.parity_range`](../papers/relay-2026-12-26/Inside-R208/Cycle.lean#L203) | — | — |
| [`Cycle.parity_exact`](../papers/relay-2026-12-26/Inside-R208/Cycle.lean#L214) | — | — |
| [`Cycle.parity_binary`](../papers/relay-2026-12-26/Inside-R208/Cycle.lean#L217) | — | — |
| [`Cycle.jitter_identity`](../papers/relay-2026-12-26/Inside-R208/Cycle.lean#L220) | — | — |
| [`Cycle.jitter`](../papers/relay-2026-12-26/Inside-R208/Cycle.lean#L231) | — | — |

## Inside-R208.Determination

[Open `papers/relay-2026-12-26/Inside-R208/Determination.lean`](../papers/relay-2026-12-26/Inside-R208/Determination.lean) · 268 lines · [Study](../papers/relay-2026-12-26/Inside-R208/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R208/Determination-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Determination.smaller`](../papers/relay-2026-12-26/Inside-R208/Determination.lean#L19) | — | — |
| [`Determination.leading`](../papers/relay-2026-12-26/Inside-R208/Determination.lean#L25) | — | — |
| [`Determination.uniqueness`](../papers/relay-2026-12-26/Inside-R208/Determination.lean#L65) | — | — |
| [`Determination.natural`](../papers/relay-2026-12-26/Inside-R208/Determination.lean#L85) | — | — |
| [`Determination.code_positive`](../papers/relay-2026-12-26/Inside-R208/Determination.lean#L93) | — | — |
| [`Determination.digit2`](../papers/relay-2026-12-26/Inside-R208/Determination.lean#L97) | — | — |
| [`Determination.digit3`](../papers/relay-2026-12-26/Inside-R208/Determination.lean#L103) | — | — |
| [`Determination.code_injective`](../papers/relay-2026-12-26/Inside-R208/Determination.lean#L109) | — | — |
| [`Determination.shift`](../papers/relay-2026-12-26/Inside-R208/Determination.lean#L117) | — | — |
| [`Determination.shifted`](../papers/relay-2026-12-26/Inside-R208/Determination.lean#L121) | — | — |
| [`Determination.substitution`](../papers/relay-2026-12-26/Inside-R208/Determination.lean#L139) | — | — |
| [`Determination.paired`](../papers/relay-2026-12-26/Inside-R208/Determination.lean#L146) | — | — |
| [`Determination.tail_summable`](../papers/relay-2026-12-26/Inside-R208/Determination.lean#L152) | — | — |
| [`Determination.comparison`](../papers/relay-2026-12-26/Inside-R208/Determination.lean#L166) | — | — |
| [`Determination.ratio`](../papers/relay-2026-12-26/Inside-R208/Determination.lean#L193) | — | — |
| [`Determination.remainder`](../papers/relay-2026-12-26/Inside-R208/Determination.lean#L199) | — | — |
| [`Determination.noisy`](../papers/relay-2026-12-26/Inside-R208/Determination.lean#L237) | — | — |

## Inside-R208.Gate

[Open `papers/relay-2026-12-26/Inside-R208/Gate.lean`](../papers/relay-2026-12-26/Inside-R208/Gate.lean) · 170 lines · [Study](../papers/relay-2026-12-26/Inside-R208/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R208/Gate-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Gate.positive`](../papers/relay-2026-12-26/Inside-R208/Gate.lean#L16) | — | — |
| [`Gate.untwist`](../papers/relay-2026-12-26/Inside-R208/Gate.lean#L18) | — | — |
| [`Gate.reverse`](../papers/relay-2026-12-26/Inside-R208/Gate.lean#L22) | — | — |
| [`Gate.perfect`](../papers/relay-2026-12-26/Inside-R208/Gate.lean#L25) | — | — |
| [`Gate.undo`](../papers/relay-2026-12-26/Inside-R208/Gate.lean#L29) | — | — |
| [`Gate.norm_one_side`](../papers/relay-2026-12-26/Inside-R208/Gate.lean#L32) | — | — |
| [`Gate.conjugate`](../papers/relay-2026-12-26/Inside-R208/Gate.lean#L36) | — | — |
| [`Gate.commutator`](../papers/relay-2026-12-26/Inside-R208/Gate.lean#L40) | — | — |
| [`Gate.commutator_bound`](../papers/relay-2026-12-26/Inside-R208/Gate.lean#L44) | — | — |
| [`Gate.adjoint`](../papers/relay-2026-12-26/Inside-R208/Gate.lean#L49) | — | — |
| [`Gate.expansion`](../papers/relay-2026-12-26/Inside-R208/Gate.lean#L53) | — | — |
| [`Gate.local_norm`](../papers/relay-2026-12-26/Inside-R208/Gate.lean#L65) | — | — |
| [`Gate.gauge`](../papers/relay-2026-12-26/Inside-R208/Gate.lean#L70) | — | — |
| [`Gate.finite_sum`](../papers/relay-2026-12-26/Inside-R208/Gate.lean#L78) | — | — |
| [`Gate.stencil`](../papers/relay-2026-12-26/Inside-R208/Gate.lean#L98) | — | — |
| [`Gate.sequential`](../papers/relay-2026-12-26/Inside-R208/Gate.lean#L114) | — | — |
| [`Gate.unitary_chain`](../papers/relay-2026-12-26/Inside-R208/Gate.lean#L128) | — | — |
| [`Gate.leakage`](../papers/relay-2026-12-26/Inside-R208/Gate.lean#L136) | — | — |
| [`Gate.tail`](../papers/relay-2026-12-26/Inside-R208/Gate.lean#L140) | — | — |

## Inside-R208.Rail

[Open `papers/relay-2026-12-26/Inside-R208/Rail.lean`](../papers/relay-2026-12-26/Inside-R208/Rail.lean) · 263 lines · [Study](../papers/relay-2026-12-26/Inside-R208/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R208/Rail-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Rail.cosine`](../papers/relay-2026-12-26/Inside-R208/Rail.lean#L28) | — | — |
| [`Rail.speed`](../papers/relay-2026-12-26/Inside-R208/Rail.lean#L32) | — | — |
| [`Rail.energy_range`](../papers/relay-2026-12-26/Inside-R208/Rail.lean#L35) | — | — |
| [`Rail.inverse`](../papers/relay-2026-12-26/Inside-R208/Rail.lean#L41) | — | — |
| [`Rail.transport`](../papers/relay-2026-12-26/Inside-R208/Rail.lean#L44) | — | — |
| [`Rail.speed_sq`](../papers/relay-2026-12-26/Inside-R208/Rail.lean#L48) | — | — |
| [`Rail.band`](../papers/relay-2026-12-26/Inside-R208/Rail.lean#L52) | — | — |
| [`Rail.velocity_pos`](../papers/relay-2026-12-26/Inside-R208/Rail.lean#L56) | — | — |
| [`Rail.delay`](../papers/relay-2026-12-26/Inside-R208/Rail.lean#L59) | — | — |
| [`Rail.carrier_derivative`](../papers/relay-2026-12-26/Inside-R208/Rail.lean#L63) | — | — |
| [`Rail.inverse_derivative`](../papers/relay-2026-12-26/Inside-R208/Rail.lean#L72) | — | — |
| [`Rail.group_velocity`](../papers/relay-2026-12-26/Inside-R208/Rail.lean#L76) | — | — |
| [`Rail.scaled`](../papers/relay-2026-12-26/Inside-R208/Rail.lean#L83) | — | — |
| [`Rail.derivative_bound`](../papers/relay-2026-12-26/Inside-R208/Rail.lean#L87) | — | — |
| [`Rail.change_of_measure`](../papers/relay-2026-12-26/Inside-R208/Rail.lean#L92) | — | — |
| [`Rail.velocity_derivative`](../papers/relay-2026-12-26/Inside-R208/Rail.lean#L98) | — | — |
| [`Rail.slope_error`](../papers/relay-2026-12-26/Inside-R208/Rail.lean#L104) | — | — |
| [`Rail.weight_derivative`](../papers/relay-2026-12-26/Inside-R208/Rail.lean#L113) | — | — |
| [`Rail.normalized`](../papers/relay-2026-12-26/Inside-R208/Rail.lean#L132) | — | — |
| [`Rail.push`](../papers/relay-2026-12-26/Inside-R208/Rail.lean#L138) | — | — |
| [`Rail.distortion`](../papers/relay-2026-12-26/Inside-R208/Rail.lean#L153) | — | — |
| [`Rail.encoded_error`](../papers/relay-2026-12-26/Inside-R208/Rail.lean#L165) | — | — |
| [`Rail.interior`](../papers/relay-2026-12-26/Inside-R208/Rail.lean#L174) | — | — |
| [`Rail.injective`](../papers/relay-2026-12-26/Inside-R208/Rail.lean#L188) | — | — |
| [`Rail.budget`](../papers/relay-2026-12-26/Inside-R208/Rail.lean#L194) | — | — |
| [`Rail.phases`](../papers/relay-2026-12-26/Inside-R208/Rail.lean#L204) | — | — |
| [`Rail.neighbors`](../papers/relay-2026-12-26/Inside-R208/Rail.lean#L207) | — | — |
| [`Rail.stencil`](../papers/relay-2026-12-26/Inside-R208/Rail.lean#L217) | — | — |
| [`Rail.all_times`](../papers/relay-2026-12-26/Inside-R208/Rail.lean#L226) | — | — |

## Inside-R208.Span

[Open `papers/relay-2026-12-26/Inside-R208/Span.lean`](../papers/relay-2026-12-26/Inside-R208/Span.lean) · 180 lines · [Study](../papers/relay-2026-12-26/Inside-R208/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R208/Span-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Span.product_gram`](../papers/relay-2026-12-26/Inside-R208/Span.lean#L21) | All finite linear combinations with matching coefficients have equal pairings. | — |
| [`Span.same_norm`](../papers/relay-2026-12-26/Inside-R208/Span.lean#L38) | On the closed graph, equality of component norms excludes multivalued limits. | — |
| [`Span.onto_of_total`](../papers/relay-2026-12-26/Inside-R208/Span.lean#L68) | — | — |
| [`Span.extension`](../papers/relay-2026-12-26/Inside-R208/Span.lean#L79) | — | — |
| [`Span.separate`](../papers/relay-2026-12-26/Inside-R208/Span.lean#L91) | Readings against a total family separate vectors. | — |
| [`Span.agree`](../papers/relay-2026-12-26/Inside-R208/Span.lean#L102) | — | — |
| [`Span.uniqueness`](../papers/relay-2026-12-26/Inside-R208/Span.lean#L114) | — | — |
| [`Span.action`](../papers/relay-2026-12-26/Inside-R208/Span.lean#L120) | — | — |
| [`Span.intertwine`](../papers/relay-2026-12-26/Inside-R208/Span.lean#L126) | Equality of all inserted matrix elements is equivalent to intertwining. | — |
| [`Span.relabel`](../papers/relay-2026-12-26/Inside-R208/Span.lean#L142) | No bijection assumption is needed on the index action. | — |
| [`Span.identification`](../papers/relay-2026-12-26/Inside-R208/Span.lean#L152) | One and the same unique unitary identifies all bounded actions whose matrix elements agree, and every bounded common relabelling. | — |

## Inside-R208.Threshold

[Open `papers/relay-2026-12-26/Inside-R208/Threshold.lean`](../papers/relay-2026-12-26/Inside-R208/Threshold.lean) · 94 lines · [Study](../papers/relay-2026-12-26/Inside-R208/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R208/Threshold-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Threshold.edge_sq`](../papers/relay-2026-12-26/Inside-R208/Threshold.lean#L17) | — | — |
| [`Threshold.excess`](../papers/relay-2026-12-26/Inside-R208/Threshold.lean#L21) | — | — |
| [`Threshold.lower_bound`](../papers/relay-2026-12-26/Inside-R208/Threshold.lean#L27) | — | — |
| [`Threshold.equality_iff`](../papers/relay-2026-12-26/Inside-R208/Threshold.lean#L36) | — | — |
| [`Threshold.minimizing_vector`](../papers/relay-2026-12-26/Inside-R208/Threshold.lean#L54) | — | — |
| [`Threshold.polarization`](../papers/relay-2026-12-26/Inside-R208/Threshold.lean#L66) | — | — |
| [`Threshold.opposite_pair`](../papers/relay-2026-12-26/Inside-R208/Threshold.lean#L75) | — | — |

## Inside-R209.Capacity

[Open `papers/relay-2026-12-26/Inside-R209/Capacity.lean`](../papers/relay-2026-12-26/Inside-R209/Capacity.lean) · 196 lines · [Study](../papers/relay-2026-12-26/Inside-R209/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R209/Capacity-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Capacity209.finite_tail`](../papers/relay-2026-12-26/Inside-R209/Capacity.lean#L18) | — | — |
| [`Capacity209.projection_split`](../papers/relay-2026-12-26/Inside-R209/Capacity.lean#L33) | — | — |
| [`Capacity209.retained`](../papers/relay-2026-12-26/Inside-R209/Capacity.lean#L44) | — | — |
| [`Capacity209.projected_separation`](../papers/relay-2026-12-26/Inside-R209/Capacity.lean#L52) | — | — |
| [`Capacity209.packing_bound`](../papers/relay-2026-12-26/Inside-R209/Capacity.lean#L62) | — | — |
| [`Capacity209.finite_of_precompact`](../papers/relay-2026-12-26/Inside-R209/Capacity.lean#L83) | — | — |
| [`Capacity209.finite_projected`](../papers/relay-2026-12-26/Inside-R209/Capacity.lean#L94) | — | — |
| [`Capacity209.unrestricted_separation`](../papers/relay-2026-12-26/Inside-R209/Capacity.lean#L111) | — | — |
| [`Capacity209.finite_without_projected_orthogonality`](../papers/relay-2026-12-26/Inside-R209/Capacity.lean#L131) | — | — |
| [`Capacity209.bessel_pairing`](../papers/relay-2026-12-26/Inside-R209/Capacity.lean#L142) | — | — |
| [`Capacity209.diagonal_bound`](../papers/relay-2026-12-26/Inside-R209/Capacity.lean#L150) | — | — |

## Inside-R209.Filter

[Open `papers/relay-2026-12-26/Inside-R209/Filter.lean`](../papers/relay-2026-12-26/Inside-R209/Filter.lean) · 220 lines · [Study](../papers/relay-2026-12-26/Inside-R209/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R209/Filter-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Filter209.transport_iff_map`](../papers/relay-2026-12-26/Inside-R209/Filter.lean#L29) | — | — |
| [`Filter209.transport_inverse`](../papers/relay-2026-12-26/Inside-R209/Filter.lean#L50) | — | — |
| [`Filter209.pullback_equality`](../papers/relay-2026-12-26/Inside-R209/Filter.lean#L57) | — | — |
| [`Filter209.expanding_constant`](../papers/relay-2026-12-26/Inside-R209/Filter.lean#L70) | — | — |
| [`Filter209.rigidity_of_stable`](../papers/relay-2026-12-26/Inside-R209/Filter.lean#L80) | — | — |
| [`Filter209.stable_of_geometric`](../papers/relay-2026-12-26/Inside-R209/Filter.lean#L89) | — | — |
| [`Filter209.tail_of_separation`](../papers/relay-2026-12-26/Inside-R209/Filter.lean#L107) | — | — |
| [`Filter209.tail_of_finite_witness`](../papers/relay-2026-12-26/Inside-R209/Filter.lean#L119) | — | — |
| [`Filter209.rigidity_of_trivial_tail`](../papers/relay-2026-12-26/Inside-R209/Filter.lean#L131) | — | — |
| [`Filter209.stable_of_closed_dcc`](../papers/relay-2026-12-26/Inside-R209/Filter.lean#L144) | — | — |
| [`Filter209.rigidity_of_closed_dcc`](../papers/relay-2026-12-26/Inside-R209/Filter.lean#L157) | — | — |
| [`Filter209.finite_witness_of_compact`](../papers/relay-2026-12-26/Inside-R209/Filter.lean#L165) | — | — |
| [`Filter209.rigidity_of_compact`](../papers/relay-2026-12-26/Inside-R209/Filter.lean#L197) | — | — |

## Inside-R209.Fusion

[Open `papers/relay-2026-12-26/Inside-R209/Fusion.lean`](../papers/relay-2026-12-26/Inside-R209/Fusion.lean) · 240 lines · [Study](../papers/relay-2026-12-26/Inside-R209/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R209/Fusion-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Fusion209.mass_nonneg`](../papers/relay-2026-12-26/Inside-R209/Fusion.lean#L41) | — | — |
| [`Fusion209.tree_bound`](../papers/relay-2026-12-26/Inside-R209/Fusion.lean#L46) | — | — |
| [`Fusion209.candidate_below`](../papers/relay-2026-12-26/Inside-R209/Fusion.lean#L59) | — | — |
| [`Fusion209.lighter_children`](../papers/relay-2026-12-26/Inside-R209/Fusion.lean#L86) | — | — |
| [`Fusion209.tight_cost`](../papers/relay-2026-12-26/Inside-R209/Fusion.lean#L106) | — | — |
| [`Fusion209.candidates_finite`](../papers/relay-2026-12-26/Inside-R209/Fusion.lean#L116) | — | — |
| [`Fusion209.threshold_candidate`](../papers/relay-2026-12-26/Inside-R209/Fusion.lean#L126) | — | — |
| [`Fusion209.necessary_leaf`](../papers/relay-2026-12-26/Inside-R209/Fusion.lean#L152) | — | — |
| [`Fusion209.tight_tree`](../papers/relay-2026-12-26/Inside-R209/Fusion.lean#L161) | — | — |
| [`Fusion209.attained`](../papers/relay-2026-12-26/Inside-R209/Fusion.lean#L176) | — | — |
| [`Fusion209.realizes_iff`](../papers/relay-2026-12-26/Inside-R209/Fusion.lean#L186) | — | — |
| [`Fusion209.minimal_realizes`](../papers/relay-2026-12-26/Inside-R209/Fusion.lean#L197) | — | — |
| [`Fusion209.least_charged_list`](../papers/relay-2026-12-26/Inside-R209/Fusion.lean#L207) | — | — |

## Inside-R209.Memory

[Open `papers/relay-2026-12-26/Inside-R209/Memory.lean`](../papers/relay-2026-12-26/Inside-R209/Memory.lean) · 107 lines · [Study](../papers/relay-2026-12-26/Inside-R209/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R209/Memory-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Memory209.variance_identity`](../papers/relay-2026-12-26/Inside-R209/Memory.lean#L14) | — | — |
| [`Memory209.variance_nonneg`](../papers/relay-2026-12-26/Inside-R209/Memory.lean#L27) | — | — |
| [`Memory209.variance_zero_iff`](../papers/relay-2026-12-26/Inside-R209/Memory.lean#L33) | — | — |
| [`Memory209.weighted_cauchy`](../papers/relay-2026-12-26/Inside-R209/Memory.lean#L47) | — | — |
| [`Memory209.visible_mass`](../papers/relay-2026-12-26/Inside-R209/Memory.lean#L55) | — | — |
| [`Memory209.visible_atom`](../papers/relay-2026-12-26/Inside-R209/Memory.lean#L79) | — | — |

## Inside-R209.Reference

[Open `papers/relay-2026-12-26/Inside-R209/Reference.lean`](../papers/relay-2026-12-26/Inside-R209/Reference.lean) · 95 lines · [Study](../papers/relay-2026-12-26/Inside-R209/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R209/Reference-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Reference209.shift_bound`](../papers/relay-2026-12-26/Inside-R209/Reference.lean#L12) | — | — |
| [`Reference209.shift_bound_with_budget`](../papers/relay-2026-12-26/Inside-R209/Reference.lean#L17) | — | — |
| [`Reference209.envelope`](../papers/relay-2026-12-26/Inside-R209/Reference.lean#L22) | — | — |
| [`Reference209.fixed_width`](../papers/relay-2026-12-26/Inside-R209/Reference.lean#L28) | — | — |
| [`Reference209.limit_reversal`](../papers/relay-2026-12-26/Inside-R209/Reference.lean#L35) | — | — |
| [`Reference209.minimax_gap`](../papers/relay-2026-12-26/Inside-R209/Reference.lean#L55) | — | — |

## Inside-R209.Twelve

[Open `papers/relay-2026-12-26/Inside-R209/Twelve.lean`](../papers/relay-2026-12-26/Inside-R209/Twelve.lean) · 59 lines · [Study](../papers/relay-2026-12-26/Inside-R209/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R209/Twelve-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Twelve.six_identity`](../papers/relay-2026-12-26/Inside-R209/Twelve.lean#L13) | — | — |
| [`Twelve.five_identity`](../papers/relay-2026-12-26/Inside-R209/Twelve.lean#L17) | — | — |
| [`Twelve.six_bound`](../papers/relay-2026-12-26/Inside-R209/Twelve.lean#L22) | — | — |
| [`Twelve.five_bound`](../papers/relay-2026-12-26/Inside-R209/Twelve.lean#L25) | — | — |
| [`Twelve.nominal`](../papers/relay-2026-12-26/Inside-R209/Twelve.lean#L29) | — | — |
| [`Twelve.with_errors`](../papers/relay-2026-12-26/Inside-R209/Twelve.lean#L36) | — | — |
| [`Twelve.damage`](../papers/relay-2026-12-26/Inside-R209/Twelve.lean#L46) | — | — |

## Inside-R210.Barrier

[Open `papers/relay-2026-12-26/Inside-R210/Barrier.lean`](../papers/relay-2026-12-26/Inside-R210/Barrier.lean) · 125 lines · [Study](../papers/relay-2026-12-26/Inside-R210/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R210/Barrier-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Barrier210.gain_pos`](../papers/relay-2026-12-26/Inside-R210/Barrier.lean#L21) | — | — |
| [`Barrier210.gain_mono`](../papers/relay-2026-12-26/Inside-R210/Barrier.lean#L25) | — | — |
| [`Barrier210.rise`](../papers/relay-2026-12-26/Inside-R210/Barrier.lean#L39) | — | — |
| [`Barrier210.envelope`](../papers/relay-2026-12-26/Inside-R210/Barrier.lean#L61) | — | — |
| [`Barrier210.two_zeros`](../papers/relay-2026-12-26/Inside-R210/Barrier.lean#L68) | — | — |
| [`Barrier210.positive_atoms_vanish`](../papers/relay-2026-12-26/Inside-R210/Barrier.lean#L82) | — | — |
| [`Barrier210.single_reading`](../papers/relay-2026-12-26/Inside-R210/Barrier.lean#L95) | — | — |

## Inside-R210.Budget

[Open `papers/relay-2026-12-26/Inside-R210/Budget.lean`](../papers/relay-2026-12-26/Inside-R210/Budget.lean) · 144 lines · [Study](../papers/relay-2026-12-26/Inside-R210/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R210/Budget-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Budget210.loss_succ`](../papers/relay-2026-12-26/Inside-R210/Budget.lean#L34) | — | — |
| [`Budget210.loss_le`](../papers/relay-2026-12-26/Inside-R210/Budget.lean#L42) | — | — |
| [`Budget210.step`](../papers/relay-2026-12-26/Inside-R210/Budget.lean#L48) | — | — |
| [`Budget210.iterate`](../papers/relay-2026-12-26/Inside-R210/Budget.lean#L55) | — | — |
| [`Budget210.ordinary_tail`](../papers/relay-2026-12-26/Inside-R210/Budget.lean#L68) | — | — |
| [`Budget210.charged_tail`](../papers/relay-2026-12-26/Inside-R210/Budget.lean#L73) | — | — |
| [`Budget210.joint_tail`](../papers/relay-2026-12-26/Inside-R210/Budget.lean#L83) | — | — |
| [`Budget210.charged_ceiling`](../papers/relay-2026-12-26/Inside-R210/Budget.lean#L94) | — | — |
| [`Budget210.finite_tradeoff`](../papers/relay-2026-12-26/Inside-R210/Budget.lean#L102) | — | — |
| [`Budget210.ordinary_ceiling`](../papers/relay-2026-12-26/Inside-R210/Budget.lean#L113) | — | — |
| [`Budget210.exact_return_zero`](../papers/relay-2026-12-26/Inside-R210/Budget.lean#L120) | — | — |

## Inside-R210.Locality

[Open `papers/relay-2026-12-26/Inside-R210/Locality.lean`](../papers/relay-2026-12-26/Inside-R210/Locality.lean) · 122 lines · [Study](../papers/relay-2026-12-26/Inside-R210/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R210/Locality-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Locality210.rate_iff`](../papers/relay-2026-12-26/Inside-R210/Locality.lean#L19) | — | — |
| [`Locality210.aperture`](../papers/relay-2026-12-26/Inside-R210/Locality.lean#L25) | — | — |
| [`Locality210.aperture_mono`](../papers/relay-2026-12-26/Inside-R210/Locality.lean#L31) | — | — |
| [`Locality210.lower_envelope`](../papers/relay-2026-12-26/Inside-R210/Locality.lean#L37) | — | — |
| [`Locality210.common_aperture`](../papers/relay-2026-12-26/Inside-R210/Locality.lean#L43) | — | — |
| [`Locality210.shell_count`](../papers/relay-2026-12-26/Inside-R210/Locality.lean#L54) | — | — |
| [`Locality210.dyadic_count`](../papers/relay-2026-12-26/Inside-R210/Locality.lean#L71) | — | — |
| [`Locality210.finite_cutoff`](../papers/relay-2026-12-26/Inside-R210/Locality.lean#L83) | — | — |
| [`Locality210.dyadic_failure`](../papers/relay-2026-12-26/Inside-R210/Locality.lean#L97) | — | — |

## Inside-R210.Shell

[Open `papers/relay-2026-12-26/Inside-R210/Shell.lean`](../papers/relay-2026-12-26/Inside-R210/Shell.lean) · 83 lines · [Study](../papers/relay-2026-12-26/Inside-R210/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R210/Shell-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Shell210.rest_positive`](../papers/relay-2026-12-26/Inside-R210/Shell.lean#L11) | — | — |
| [`Shell210.radial_coefficient`](../papers/relay-2026-12-26/Inside-R210/Shell.lean#L17) | — | — |
| [`Shell210.real_ray`](../papers/relay-2026-12-26/Inside-R210/Shell.lean#L28) | — | — |
| [`Shell210.both_sheets`](../papers/relay-2026-12-26/Inside-R210/Shell.lean#L38) | — | — |
| [`Shell210.two_roots`](../papers/relay-2026-12-26/Inside-R210/Shell.lean#L65) | — | — |

## Inside-R210.Transfer

[Open `papers/relay-2026-12-26/Inside-R210/Transfer.lean`](../papers/relay-2026-12-26/Inside-R210/Transfer.lean) · 52 lines · [Study](../papers/relay-2026-12-26/Inside-R210/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R210/Transfer-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Transfer210.eliminate`](../papers/relay-2026-12-26/Inside-R210/Transfer.lean#L8) | — | — |
| [`Transfer210.drift_lower`](../papers/relay-2026-12-26/Inside-R210/Transfer.lean#L15) | — | — |
| [`Transfer210.ks_incompatible`](../papers/relay-2026-12-26/Inside-R210/Transfer.lean#L30) | — | — |

## Inside-R211.Balance

[Open `papers/relay-2026-12-26/Inside-R211/Balance.lean`](../papers/relay-2026-12-26/Inside-R211/Balance.lean) · 193 lines · [Study](../papers/relay-2026-12-26/Inside-R211/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R211/Balance-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Balance211.anchored_balance`](../papers/relay-2026-12-26/Inside-R211/Balance.lean#L23) | — | — |
| [`Balance211.cycles_of_balance`](../papers/relay-2026-12-26/Inside-R211/Balance.lean#L33) | — | — |
| [`Balance211.cycles_iff`](../papers/relay-2026-12-26/Inside-R211/Balance.lean#L42) | — | — |
| [`Balance211.at_anchor`](../papers/relay-2026-12-26/Inside-R211/Balance.lean#L49) | — | — |
| [`Balance211.unique_scale`](../papers/relay-2026-12-26/Inside-R211/Balance.lean#L54) | — | — |
| [`Balance211.rescaled_balance`](../papers/relay-2026-12-26/Inside-R211/Balance.lean#L62) | — | — |
| [`Balance211.cycles_invariant`](../papers/relay-2026-12-26/Inside-R211/Balance.lean#L73) | — | — |
| [`Balance211.covector_exists`](../papers/relay-2026-12-26/Inside-R211/Balance.lean#L99) | — | — |
| [`Balance211.symmetric_extension`](../papers/relay-2026-12-26/Inside-R211/Balance.lean#L116) | — | — |
| [`Balance211.anchored_form`](../papers/relay-2026-12-26/Inside-R211/Balance.lean#L149) | — | — |
| [`Balance211.form_rescale`](../papers/relay-2026-12-26/Inside-R211/Balance.lean#L160) | — | — |

## Inside-R211.Detector

[Open `papers/relay-2026-12-26/Inside-R211/Detector.lean`](../papers/relay-2026-12-26/Inside-R211/Detector.lean) · 105 lines · [Study](../papers/relay-2026-12-26/Inside-R211/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R211/Detector-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Detector211.coordinate_bounds`](../papers/relay-2026-12-26/Inside-R211/Detector.lean#L27) | — | — |
| [`Detector211.denominator_bounds`](../papers/relay-2026-12-26/Inside-R211/Detector.lean#L34) | — | — |
| [`Detector211.denominators_positive`](../papers/relay-2026-12-26/Inside-R211/Detector.lean#L41) | — | — |
| [`Detector211.product_bounds`](../papers/relay-2026-12-26/Inside-R211/Detector.lean#L45) | — | — |
| [`Detector211.product_gap`](../papers/relay-2026-12-26/Inside-R211/Detector.lean#L55) | — | — |
| [`Detector211.readings_positive`](../papers/relay-2026-12-26/Inside-R211/Detector.lean#L60) | — | — |
| [`Detector211.reading_margin`](../papers/relay-2026-12-26/Inside-R211/Detector.lean#L67) | — | — |
| [`Detector211.reading_gap`](../papers/relay-2026-12-26/Inside-R211/Detector.lean#L76) | — | — |
| [`Detector211.averaged_gap`](../papers/relay-2026-12-26/Inside-R211/Detector.lean#L81) | — | — |

## Inside-R211.Growth

[Open `papers/relay-2026-12-26/Inside-R211/Growth.lean`](../papers/relay-2026-12-26/Inside-R211/Growth.lean) · 165 lines · [Study](../papers/relay-2026-12-26/Inside-R211/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R211/Growth-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Growth211.exponential_decay`](../papers/relay-2026-12-26/Inside-R211/Growth.lean#L20) | — | — |
| [`Growth211.leading_coefficient`](../papers/relay-2026-12-26/Inside-R211/Growth.lean#L26) | — | — |
| [`Growth211.suppress_larger`](../papers/relay-2026-12-26/Inside-R211/Growth.lean#L56) | — | — |
| [`Growth211.positive_modes_vanish`](../papers/relay-2026-12-26/Inside-R211/Growth.lean#L70) | — | — |
| [`Growth211.reverse_orbit`](../papers/relay-2026-12-26/Inside-R211/Growth.lean#L85) | — | — |
| [`Growth211.constant_of_two_ends`](../papers/relay-2026-12-26/Inside-R211/Growth.lean#L94) | — | — |
| [`Growth211.even_growth`](../papers/relay-2026-12-26/Inside-R211/Growth.lean#L116) | — | — |
| [`Growth211.bounded_orbit`](../papers/relay-2026-12-26/Inside-R211/Growth.lean#L139) | — | — |

## Inside-R211.Lift

[Open `papers/relay-2026-12-26/Inside-R211/Lift.lean`](../papers/relay-2026-12-26/Inside-R211/Lift.lean) · 177 lines · [Study](../papers/relay-2026-12-26/Inside-R211/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R211/Lift-lean.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Lift211.product_inclusion`](../papers/relay-2026-12-26/Inside-R211/Lift.lean#L18) | — | — |
| [`Lift211.lift_from_core`](../papers/relay-2026-12-26/Inside-R211/Lift.lean#L36) | — | — |
| [`Lift211.lift_solution`](../papers/relay-2026-12-26/Inside-R211/Lift.lean#L56) | — | — |
| [`Lift211.resolvent_intertwines`](../papers/relay-2026-12-26/Inside-R211/Lift.lean#L63) | — | — |
| [`Lift211.modular_lift`](../papers/relay-2026-12-26/Inside-R211/Lift.lean#L70) | — | — |
| [`Lift211.shifted_restriction`](../papers/relay-2026-12-26/Inside-R211/Lift.lean#L82) | — | — |
| [`Lift211.core_inclusion`](../papers/relay-2026-12-26/Inside-R211/Lift.lean#L98) | — | — |
| [`Lift211.common_core_unique`](../papers/relay-2026-12-26/Inside-R211/Lift.lean#L104) | — | — |
| [`Lift211.orbit_inclusion`](../papers/relay-2026-12-26/Inside-R211/Lift.lean#L125) | — | — |
| [`Lift211.orbit_extension`](../papers/relay-2026-12-26/Inside-R211/Lift.lean#L133) | — | — |
| [`Lift211.vacuum_unique`](../papers/relay-2026-12-26/Inside-R211/Lift.lean#L139) | — | — |
| [`Lift211.bounded_vacuum_unique`](../papers/relay-2026-12-26/Inside-R211/Lift.lean#L149) | — | — |

## Inside-R212.Collision

[Open `papers/relay-2026-12-26/Inside-R212/Collision.lean`](../papers/relay-2026-12-26/Inside-R212/Collision.lean) · 82 lines · [Study](../papers/relay-2026-12-26/Inside-R212/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R212/Collision-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Collision212.triple_bound`](../papers/relay-2026-12-26/Inside-R212/Collision.lean#L14) | — | — |
| [`Collision212.cubic_bound`](../papers/relay-2026-12-26/Inside-R212/Collision.lean#L24) | — | — |
| [`Collision212.cubic_lipschitz`](../papers/relay-2026-12-26/Inside-R212/Collision.lean#L29) | — | — |
| [`Collision212.pair_lipschitz`](../papers/relay-2026-12-26/Inside-R212/Collision.lean#L42) | — | — |
| [`Collision212.ball_radius`](../papers/relay-2026-12-26/Inside-R212/Collision.lean#L48) | — | — |
| [`Collision212.contraction`](../papers/relay-2026-12-26/Inside-R212/Collision.lean#L50) | — | — |
| [`Collision212.update_bound`](../papers/relay-2026-12-26/Inside-R212/Collision.lean#L53) | — | — |
| [`Collision212.remainder_bound`](../papers/relay-2026-12-26/Inside-R212/Collision.lean#L59) | — | — |
| [`Collision212.collision_sign`](../papers/relay-2026-12-26/Inside-R212/Collision.lean#L65) | — | — |

## Inside-R212.Kinetic

[Open `papers/relay-2026-12-26/Inside-R212/Kinetic.lean`](../papers/relay-2026-12-26/Inside-R212/Kinetic.lean) · 82 lines · [Study](../papers/relay-2026-12-26/Inside-R212/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R212/Kinetic-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Kinetic212.cyclic_negation`](../papers/relay-2026-12-26/Inside-R212/Kinetic.lean#L25) | — | — |
| [`Kinetic212.mixed_diagonal_zero`](../papers/relay-2026-12-26/Inside-R212/Kinetic.lean#L32) | — | — |
| [`Kinetic212.derivative_zero`](../papers/relay-2026-12-26/Inside-R212/Kinetic.lean#L39) | — | — |
| [`Kinetic212.all_diagonals_zero`](../papers/relay-2026-12-26/Inside-R212/Kinetic.lean#L47) | — | — |
| [`Kinetic212.proper_sum_nonzero`](../papers/relay-2026-12-26/Inside-R212/Kinetic.lean#L55) | — | — |

## Inside-R213.Alignment

[Open `papers/relay-2026-12-26/Inside-R213/Alignment.lean`](../papers/relay-2026-12-26/Inside-R213/Alignment.lean) · 296 lines · [Study](../papers/relay-2026-12-26/Inside-R213/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R213/Alignment-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Alignment213.root_pos`](../papers/relay-2026-12-26/Inside-R213/Alignment.lean#L17) | — | — |
| [`Alignment213.axis_drift`](../papers/relay-2026-12-26/Inside-R213/Alignment.lean#L24) | — | — |
| [`Alignment213.axis_product`](../papers/relay-2026-12-26/Inside-R213/Alignment.lean#L30) | — | — |
| [`Alignment213.factor`](../papers/relay-2026-12-26/Inside-R213/Alignment.lean#L36) | — | — |
| [`Alignment213.root_value`](../papers/relay-2026-12-26/Inside-R213/Alignment.lean#L42) | — | — |
| [`Alignment213.fast_iff`](../papers/relay-2026-12-26/Inside-R213/Alignment.lean#L49) | — | — |
| [`Alignment213.two_way_iff`](../papers/relay-2026-12-26/Inside-R213/Alignment.lean#L54) | — | — |
| [`Alignment213.tested_nonzero`](../papers/relay-2026-12-26/Inside-R213/Alignment.lean#L91) | — | — |
| [`Alignment213.read_axis`](../papers/relay-2026-12-26/Inside-R213/Alignment.lean#L94) | — | — |
| [`Alignment213.equal_drifts`](../papers/relay-2026-12-26/Inside-R213/Alignment.lean#L102) | — | — |
| [`Alignment213.equal_spatial_readings`](../papers/relay-2026-12-26/Inside-R213/Alignment.lean#L117) | — | — |
| [`Alignment213.recover_nine`](../papers/relay-2026-12-26/Inside-R213/Alignment.lean#L129) | — | — |
| [`Alignment213.alignment_iff`](../papers/relay-2026-12-26/Inside-R213/Alignment.lean#L155) | — | — |
| [`Alignment213.mismatch_detected`](../papers/relay-2026-12-26/Inside-R213/Alignment.lean#L168) | — | — |
| [`Alignment213.vary_injective`](../papers/relay-2026-12-26/Inside-R213/Alignment.lean#L185) | — | — |
| [`Alignment213.cross_lower`](../papers/relay-2026-12-26/Inside-R213/Alignment.lean#L192) | — | — |
| [`Alignment213.diag_lower`](../papers/relay-2026-12-26/Inside-R213/Alignment.lean#L199) | — | — |
| [`Alignment213.small_positive`](../papers/relay-2026-12-26/Inside-R213/Alignment.lean#L204) | — | — |
| [`Alignment213.small_kernel`](../papers/relay-2026-12-26/Inside-R213/Alignment.lean#L232) | — | — |
| [`Alignment213.eight_insufficient`](../papers/relay-2026-12-26/Inside-R213/Alignment.lean#L252) | — | — |

## Inside-R213.Cost

[Open `papers/relay-2026-12-26/Inside-R213/Cost.lean`](../papers/relay-2026-12-26/Inside-R213/Cost.lean) · 90 lines · [Study](../papers/relay-2026-12-26/Inside-R213/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R213/Cost-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Cost213.energy_bound`](../papers/relay-2026-12-26/Inside-R213/Cost.lean#L20) | — | — |
| [`Cost213.gronwall`](../papers/relay-2026-12-26/Inside-R213/Cost.lean#L33) | — | — |
| [`Cost213.energy_evolution`](../papers/relay-2026-12-26/Inside-R213/Cost.lean#L55) | — | — |
| [`Cost213.minimum_cost`](../papers/relay-2026-12-26/Inside-R213/Cost.lean#L67) | — | — |
| [`Cost213.record_margin`](../papers/relay-2026-12-26/Inside-R213/Cost.lean#L78) | — | — |

## Inside-R213.Readout

[Open `papers/relay-2026-12-26/Inside-R213/Readout.lean`](../papers/relay-2026-12-26/Inside-R213/Readout.lean) · 216 lines · [Study](../papers/relay-2026-12-26/Inside-R213/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R213/Readout-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Readout213.positive_data`](../papers/relay-2026-12-26/Inside-R213/Readout.lean#L47) | — | — |
| [`Readout213.pulse_bounds`](../papers/relay-2026-12-26/Inside-R213/Readout.lean#L63) | — | — |
| [`Readout213.companion`](../papers/relay-2026-12-26/Inside-R213/Readout.lean#L76) | — | — |
| [`Readout213.cosine_floor`](../papers/relay-2026-12-26/Inside-R213/Readout.lean#L94) | — | — |
| [`Readout213.amplitude`](../papers/relay-2026-12-26/Inside-R213/Readout.lean#L99) | — | — |
| [`Readout213.dyadic_crossing`](../papers/relay-2026-12-26/Inside-R213/Readout.lean#L126) | — | — |
| [`Readout213.finite_range`](../papers/relay-2026-12-26/Inside-R213/Readout.lean#L137) | — | — |
| [`Readout213.phase_window`](../papers/relay-2026-12-26/Inside-R213/Readout.lean#L145) | — | — |
| [`Readout213.sine_floor`](../papers/relay-2026-12-26/Inside-R213/Readout.lean#L168) | — | — |
| [`Readout213.averaged_gap`](../papers/relay-2026-12-26/Inside-R213/Readout.lean#L174) | — | — |
| [`Readout213.rejection`](../papers/relay-2026-12-26/Inside-R213/Readout.lean#L194) | — | — |

## Inside-R213.Record

[Open `papers/relay-2026-12-26/Inside-R213/Record.lean`](../papers/relay-2026-12-26/Inside-R213/Record.lean) · 151 lines · [Study](../papers/relay-2026-12-26/Inside-R213/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R213/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record213.margin_pos`](../papers/relay-2026-12-26/Inside-R213/Record.lean#L17) | — | — |
| [`Record213.target_box`](../papers/relay-2026-12-26/Inside-R213/Record.lean#L20) | — | — |
| [`Record213.initial_box`](../papers/relay-2026-12-26/Inside-R213/Record.lean#L25) | — | — |
| [`Record213.force_upper`](../papers/relay-2026-12-26/Inside-R213/Record.lean#L30) | — | — |
| [`Record213.acceleration_bound`](../papers/relay-2026-12-26/Inside-R213/Record.lean#L36) | — | — |
| [`Record213.position_bound`](../papers/relay-2026-12-26/Inside-R213/Record.lean#L44) | — | — |
| [`Record213.interior`](../papers/relay-2026-12-26/Inside-R213/Record.lean#L57) | — | — |
| [`Record213.own_bit`](../papers/relay-2026-12-26/Inside-R213/Record.lean#L62) | — | — |
| [`Record213.low_force`](../papers/relay-2026-12-26/Inside-R213/Record.lean#L67) | — | — |
| [`Record213.high_force`](../papers/relay-2026-12-26/Inside-R213/Record.lean#L74) | — | — |
| [`Record213.read_bias`](../papers/relay-2026-12-26/Inside-R213/Record.lean#L83) | — | — |
| [`Record213.read_with_margin`](../papers/relay-2026-12-26/Inside-R213/Record.lean#L97) | — | — |
| [`Record213.decode`](../papers/relay-2026-12-26/Inside-R213/Record.lean#L110) | — | — |
| [`Record213.port_reads`](../papers/relay-2026-12-26/Inside-R213/Record.lean#L122) | — | — |
| [`Record213.two_way`](../papers/relay-2026-12-26/Inside-R213/Record.lean#L127) | — | — |

## Inside-R213.Weak

[Open `papers/relay-2026-12-26/Inside-R213/Weak.lean`](../papers/relay-2026-12-26/Inside-R213/Weak.lean) · 81 lines · [Study](../papers/relay-2026-12-26/Inside-R213/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R213/Weak-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Weak213.low_square`](../papers/relay-2026-12-26/Inside-R213/Weak.lean#L10) | — | — |
| [`Weak213.high_square`](../papers/relay-2026-12-26/Inside-R213/Weak.lean#L14) | — | — |
| [`Weak213.weighted_low`](../papers/relay-2026-12-26/Inside-R213/Weak.lean#L18) | — | — |
| [`Weak213.weighted_high`](../papers/relay-2026-12-26/Inside-R213/Weak.lean#L22) | — | — |
| [`Weak213.mass_positive`](../papers/relay-2026-12-26/Inside-R213/Weak.lean#L40) | — | — |
| [`Weak213.low_margin`](../papers/relay-2026-12-26/Inside-R213/Weak.lean#L44) | — | — |
| [`Weak213.high_margin`](../papers/relay-2026-12-26/Inside-R213/Weak.lean#L48) | — | — |
| [`Weak213.port_reads`](../papers/relay-2026-12-26/Inside-R213/Weak.lean#L52) | — | — |
| [`Weak213.decode`](../papers/relay-2026-12-26/Inside-R213/Weak.lean#L58) | — | — |
| [`Weak213.two_way`](../papers/relay-2026-12-26/Inside-R213/Weak.lean#L65) | — | — |

## Inside-R214.Eliminate

[Open `papers/relay-2026-12-26/Inside-R214/Eliminate.lean`](../papers/relay-2026-12-26/Inside-R214/Eliminate.lean) · 266 lines · [Study](../papers/relay-2026-12-26/Inside-R214/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R214/Eliminate-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Eliminate214.form_symm`](../papers/relay-2026-12-26/Inside-R214/Eliminate.lean#L52) | — | — |
| [`Eliminate214.product_wave`](../papers/relay-2026-12-26/Inside-R214/Eliminate.lean#L62) | — | — |
| [`Eliminate214.product_mixed`](../papers/relay-2026-12-26/Inside-R214/Eliminate.lean#L75) | — | — |
| [`Eliminate214.product_quadratic`](../papers/relay-2026-12-26/Inside-R214/Eliminate.lean#L85) | — | — |
| [`Eliminate214.square_wave`](../papers/relay-2026-12-26/Inside-R214/Eliminate.lean#L101) | — | — |
| [`Eliminate214.square_quadratic`](../papers/relay-2026-12-26/Inside-R214/Eliminate.lean#L110) | — | — |
| [`Eliminate214.core_factor`](../papers/relay-2026-12-26/Inside-R214/Eliminate.lean#L120) | — | — |
| [`Eliminate214.core_forward`](../papers/relay-2026-12-26/Inside-R214/Eliminate.lean#L127) | — | — |
| [`Eliminate214.clear_product`](../papers/relay-2026-12-26/Inside-R214/Eliminate.lean#L132) | — | — |
| [`Eliminate214.cleared_factor`](../papers/relay-2026-12-26/Inside-R214/Eliminate.lean#L139) | — | — |
| [`Eliminate214.core_reverse`](../papers/relay-2026-12-26/Inside-R214/Eliminate.lean#L146) | — | — |
| [`Eliminate214.eliminate`](../papers/relay-2026-12-26/Inside-R214/Eliminate.lean#L167) | — | — |
| [`Eliminate214.jet_eq`](../papers/relay-2026-12-26/Inside-R214/Eliminate.lean#L178) | — | — |
| [`Eliminate214.quotient_product`](../papers/relay-2026-12-26/Inside-R214/Eliminate.lean#L194) | — | — |
| [`Eliminate214.root_square`](../papers/relay-2026-12-26/Inside-R214/Eliminate.lean#L213) | — | — |
| [`Eliminate214.recover_positive`](../papers/relay-2026-12-26/Inside-R214/Eliminate.lean#L229) | — | — |

## Inside-R214.Gauge

[Open `papers/relay-2026-12-26/Inside-R214/Gauge.lean`](../papers/relay-2026-12-26/Inside-R214/Gauge.lean) · 236 lines · [Study](../papers/relay-2026-12-26/Inside-R214/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R214/Gauge-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Gauge214.old_of_new`](../papers/relay-2026-12-26/Inside-R214/Gauge.lean#L38) | — | — |
| [`Gauge214.observed_partial`](../papers/relay-2026-12-26/Inside-R214/Gauge.lean#L43) | — | — |
| [`Gauge214.hidden_partial`](../papers/relay-2026-12-26/Inside-R214/Gauge.lean#L54) | — | — |
| [`Gauge214.reciprocal_iff`](../papers/relay-2026-12-26/Inside-R214/Gauge.lean#L68) | — | — |
| [`Gauge214.determinant_zero`](../papers/relay-2026-12-26/Inside-R214/Gauge.lean#L79) | — | — |
| [`Gauge214.shear_commutes`](../papers/relay-2026-12-26/Inside-R214/Gauge.lean#L88) | — | — |
| [`Gauge214.no_shear_sign`](../papers/relay-2026-12-26/Inside-R214/Gauge.lean#L94) | — | — |
| [`Gauge214.rigid`](../papers/relay-2026-12-26/Inside-R214/Gauge.lean#L102) | — | — |
| [`Gauge214.signs_pass`](../papers/relay-2026-12-26/Inside-R214/Gauge.lean#L111) | — | — |
| [`Gauge214.dependent_shear`](../papers/relay-2026-12-26/Inside-R214/Gauge.lean#L118) | — | — |
| [`Gauge214.quartic_gradient`](../papers/relay-2026-12-26/Inside-R214/Gauge.lean#L150) | — | — |
| [`Gauge214.quartic_first`](../papers/relay-2026-12-26/Inside-R214/Gauge.lean#L164) | — | — |
| [`Gauge214.quartic_second`](../papers/relay-2026-12-26/Inside-R214/Gauge.lean#L178) | — | — |
| [`Gauge214.quartic_reciprocal`](../papers/relay-2026-12-26/Inside-R214/Gauge.lean#L192) | — | — |
| [`Gauge214.quartic_determinant`](../papers/relay-2026-12-26/Inside-R214/Gauge.lean#L201) | — | — |
| [`Gauge214.quartic_rigid`](../papers/relay-2026-12-26/Inside-R214/Gauge.lean#L205) | — | — |

## Inside-R214.Power

[Open `papers/relay-2026-12-26/Inside-R214/Power.lean`](../papers/relay-2026-12-26/Inside-R214/Power.lean) · 225 lines · [Study](../papers/relay-2026-12-26/Inside-R214/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R214/Power-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Power214.linear_roots`](../papers/relay-2026-12-26/Inside-R214/Power.lean#L28) | — | — |
| [`Power214.split_total`](../papers/relay-2026-12-26/Inside-R214/Power.lean#L34) | — | — |
| [`Power214.total_roots`](../papers/relay-2026-12-26/Inside-R214/Power.lean#L44) | — | — |
| [`Power214.read_moment`](../papers/relay-2026-12-26/Inside-R214/Power.lean#L51) | — | — |
| [`Power214.count_roots`](../papers/relay-2026-12-26/Inside-R214/Power.lean#L59) | — | — |
| [`Power214.residual_squares`](../papers/relay-2026-12-26/Inside-R214/Power.lean#L66) | — | — |
| [`Power214.residual_nonneg`](../papers/relay-2026-12-26/Inside-R214/Power.lean#L75) | — | — |
| [`Power214.residual_zero`](../papers/relay-2026-12-26/Inside-R214/Power.lean#L80) | — | — |
| [`Power214.two_roots`](../papers/relay-2026-12-26/Inside-R214/Power.lean#L90) | — | — |
| [`Power214.exact_alignment`](../papers/relay-2026-12-26/Inside-R214/Power.lean#L102) | — | — |
| [`Power214.identifies_factors`](../papers/relay-2026-12-26/Inside-R214/Power.lean#L110) | — | — |
| [`Power214.stable_pair`](../papers/relay-2026-12-26/Inside-R214/Power.lean#L122) | — | — |
| [`Power214.stable_alignment`](../papers/relay-2026-12-26/Inside-R214/Power.lean#L147) | — | — |
| [`Power214.read_candidate`](../papers/relay-2026-12-26/Inside-R214/Power.lean#L167) | — | — |
| [`Power214.certificate`](../papers/relay-2026-12-26/Inside-R214/Power.lean#L194) | — | — |

## Inside-R214.Recover

[Open `papers/relay-2026-12-26/Inside-R214/Recover.lean`](../papers/relay-2026-12-26/Inside-R214/Recover.lean) · 137 lines · [Study](../papers/relay-2026-12-26/Inside-R214/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R214/Recover-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Recover214.nodal_equation`](../papers/relay-2026-12-26/Inside-R214/Recover.lean#L46) | — | — |
| [`Recover214.regular_equation`](../papers/relay-2026-12-26/Inside-R214/Recover.lean#L54) | — | — |
| [`Recover214.fits_visible`](../papers/relay-2026-12-26/Inside-R214/Recover.lean#L59) | — | — |
| [`Recover214.difference_direction`](../papers/relay-2026-12-26/Inside-R214/Recover.lean#L65) | — | — |
| [`Recover214.wave_sub`](../papers/relay-2026-12-26/Inside-R214/Recover.lean#L74) | — | — |
| [`Recover214.form_sub`](../papers/relay-2026-12-26/Inside-R214/Recover.lean#L78) | — | — |
| [`Recover214.row_sub`](../papers/relay-2026-12-26/Inside-R214/Recover.lean#L82) | — | — |
| [`Recover214.first_unique`](../papers/relay-2026-12-26/Inside-R214/Recover.lean#L88) | — | — |
| [`Recover214.second_unique`](../papers/relay-2026-12-26/Inside-R214/Recover.lean#L95) | — | — |
| [`Recover214.visible_unique`](../papers/relay-2026-12-26/Inside-R214/Recover.lean#L103) | — | — |
| [`Recover214.recover`](../papers/relay-2026-12-26/Inside-R214/Recover.lean#L112) | — | — |
| [`Recover214.nineteen_sites`](../papers/relay-2026-12-26/Inside-R214/Recover.lean#L117) | — | — |

## Inside-R214.Sampling

[Open `papers/relay-2026-12-26/Inside-R214/Sampling.lean`](../papers/relay-2026-12-26/Inside-R214/Sampling.lean) · 100 lines · [Study](../papers/relay-2026-12-26/Inside-R214/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R214/Sampling-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Sampling214.pole_sign`](../papers/relay-2026-12-26/Inside-R214/Sampling.lean#L14) | — | — |
| [`Sampling214.positive_residue_weight`](../papers/relay-2026-12-26/Inside-R214/Sampling.lean#L20) | — | — |
| [`Sampling214.weighted_nonneg`](../papers/relay-2026-12-26/Inside-R214/Sampling.lean#L33) | — | — |
| [`Sampling214.zero_on_support`](../papers/relay-2026-12-26/Inside-R214/Sampling.lean#L37) | — | — |
| [`Sampling214.zero_everywhere`](../papers/relay-2026-12-26/Inside-R214/Sampling.lean#L48) | — | — |
| [`Sampling214.weight_bound`](../papers/relay-2026-12-26/Inside-R214/Sampling.lean#L53) | — | — |
| [`Sampling214.tail_bound`](../papers/relay-2026-12-26/Inside-R214/Sampling.lean#L69) | — | — |
| [`Sampling214.three_scale`](../papers/relay-2026-12-26/Inside-R214/Sampling.lean#L76) | — | — |
| [`Sampling214.extrapolation_error`](../papers/relay-2026-12-26/Inside-R214/Sampling.lean#L82) | — | — |

## Inside-R215.Bind

[Open `papers/relay-2026-12-26/Inside-R215/Bind.lean`](../papers/relay-2026-12-26/Inside-R215/Bind.lean) · 176 lines · [Study](../papers/relay-2026-12-26/Inside-R215/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R215/Bind-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Bind215.overlap_bounds`](../papers/relay-2026-12-26/Inside-R215/Bind.lean#L12) | — | — |
| [`Bind215.overlap_total`](../papers/relay-2026-12-26/Inside-R215/Bind.lean#L22) | — | — |
| [`Bind215.potential_lower`](../papers/relay-2026-12-26/Inside-R215/Bind.lean#L28) | — | — |
| [`Bind215.gap_add`](../papers/relay-2026-12-26/Inside-R215/Bind.lean#L63) | — | — |
| [`Bind215.gap_upper`](../papers/relay-2026-12-26/Inside-R215/Bind.lean#L68) | — | — |
| [`Bind215.gap_inside`](../papers/relay-2026-12-26/Inside-R215/Bind.lean#L72) | — | — |
| [`Bind215.both_charges`](../papers/relay-2026-12-26/Inside-R215/Bind.lean#L79) | — | — |
| [`Bind215.charge_floor`](../papers/relay-2026-12-26/Inside-R215/Bind.lean#L88) | — | — |
| [`Bind215.local_floor`](../papers/relay-2026-12-26/Inside-R215/Bind.lean#L96) | — | — |
| [`Bind215.strengthened_floor`](../papers/relay-2026-12-26/Inside-R215/Bind.lean#L105) | — | — |
| [`Bind215.local_strong_floor`](../papers/relay-2026-12-26/Inside-R215/Bind.lean#L122) | — | — |
| [`Bind215.raw_sign`](../papers/relay-2026-12-26/Inside-R215/Bind.lean#L132) | — | — |
| [`Bind215.global_signs`](../papers/relay-2026-12-26/Inside-R215/Bind.lean#L138) | — | — |
| [`Bind215.noisy_sign`](../papers/relay-2026-12-26/Inside-R215/Bind.lean#L144) | — | — |
| [`Bind215.read_both`](../papers/relay-2026-12-26/Inside-R215/Bind.lean#L151) | — | — |

## Inside-R215.Current

[Open `papers/relay-2026-12-26/Inside-R215/Current.lean`](../papers/relay-2026-12-26/Inside-R215/Current.lean) · 158 lines · [Study](../papers/relay-2026-12-26/Inside-R215/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R215/Current-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Current215.field_balance`](../papers/relay-2026-12-26/Inside-R215/Current.lean#L43) | — | — |
| [`Current215.square_completion`](../papers/relay-2026-12-26/Inside-R215/Current.lean#L48) | — | — |
| [`Current215.cost_nonneg`](../papers/relay-2026-12-26/Inside-R215/Current.lean#L54) | — | — |
| [`Current215.field_coercivity`](../papers/relay-2026-12-26/Inside-R215/Current.lean#L62) | — | — |
| [`Current215.current_identity`](../papers/relay-2026-12-26/Inside-R215/Current.lean#L87) | — | — |
| [`Current215.total_cost`](../papers/relay-2026-12-26/Inside-R215/Current.lean#L94) | — | — |
| [`Current215.quartic_cancellation`](../papers/relay-2026-12-26/Inside-R215/Current.lean#L99) | — | — |
| [`Current215.higher_terms`](../papers/relay-2026-12-26/Inside-R215/Current.lean#L105) | — | — |
| [`Current215.current_bound`](../papers/relay-2026-12-26/Inside-R215/Current.lean#L111) | — | — |
| [`Current215.coercive_current`](../papers/relay-2026-12-26/Inside-R215/Current.lean#L118) | — | — |
| [`Current215.localized_identity`](../papers/relay-2026-12-26/Inside-R215/Current.lean#L138) | — | — |

## Inside-R215.Escape

[Open `papers/relay-2026-12-26/Inside-R215/Escape.lean`](../papers/relay-2026-12-26/Inside-R215/Escape.lean) · 83 lines · [Study](../papers/relay-2026-12-26/Inside-R215/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R215/Escape-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Escape215.exponent_bounds`](../papers/relay-2026-12-26/Inside-R215/Escape.lean#L14) | — | — |
| [`Escape215.integrated_escape`](../papers/relay-2026-12-26/Inside-R215/Escape.lean#L25) | — | — |
| [`Escape215.average_bound`](../papers/relay-2026-12-26/Inside-R215/Escape.lean#L36) | — | — |
| [`Escape215.decay`](../papers/relay-2026-12-26/Inside-R215/Escape.lean#L42) | — | — |
| [`Escape215.sublinear_tubes`](../papers/relay-2026-12-26/Inside-R215/Escape.lean#L54) | — | — |
| [`Escape215.no_sustained_floor`](../papers/relay-2026-12-26/Inside-R215/Escape.lean#L69) | — | — |

## Inside-R215.Forecast

[Open `papers/relay-2026-12-26/Inside-R215/Forecast.lean`](../papers/relay-2026-12-26/Inside-R215/Forecast.lean) · 68 lines · [Study](../papers/relay-2026-12-26/Inside-R215/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R215/Forecast-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Forecast215.bracket`](../papers/relay-2026-12-26/Inside-R215/Forecast.lean#L14) | — | — |
| [`Forecast215.gap_budget`](../papers/relay-2026-12-26/Inside-R215/Forecast.lean#L32) | — | — |
| [`Forecast215.tail_budget`](../papers/relay-2026-12-26/Inside-R215/Forecast.lean#L37) | — | — |
| [`Forecast215.read_tolerance`](../papers/relay-2026-12-26/Inside-R215/Forecast.lean#L42) | — | — |
| [`Forecast215.forecast`](../papers/relay-2026-12-26/Inside-R215/Forecast.lean#L45) | — | — |

## Inside-R216.Band

[Open `papers/relay-2026-12-26/Inside-R216/Band.lean`](../papers/relay-2026-12-26/Inside-R216/Band.lean) · 103 lines · [Study](../papers/relay-2026-12-26/Inside-R216/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R216/Band-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Band216.completion`](../papers/relay-2026-12-26/Inside-R216/Band.lean#L9) | — | — |
| [`Band216.exchange`](../papers/relay-2026-12-26/Inside-R216/Band.lean#L19) | — | — |
| [`Band216.ordered_test`](../papers/relay-2026-12-26/Inside-R216/Band.lean#L25) | — | — |
| [`Band216.band`](../papers/relay-2026-12-26/Inside-R216/Band.lean#L43) | — | — |
| [`Band216.necessary`](../papers/relay-2026-12-26/Inside-R216/Band.lean#L52) | — | — |
| [`Band216.exact_band`](../papers/relay-2026-12-26/Inside-R216/Band.lean#L61) | — | — |
| [`Band216.signal_ratio`](../papers/relay-2026-12-26/Inside-R216/Band.lean#L72) | — | — |
| [`Band216.cutoff`](../papers/relay-2026-12-26/Inside-R216/Band.lean#L76) | — | — |
| [`Band216.quarter`](../papers/relay-2026-12-26/Inside-R216/Band.lean#L89) | — | — |

## Inside-R216.Law

[Open `papers/relay-2026-12-26/Inside-R216/Law.lean`](../papers/relay-2026-12-26/Inside-R216/Law.lean) · 109 lines · [Study](../papers/relay-2026-12-26/Inside-R216/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R216/Law-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Law216.null`](../papers/relay-2026-12-26/Inside-R216/Law.lean#L14) | — | — |
| [`Law216.margin`](../papers/relay-2026-12-26/Inside-R216/Law.lean#L21) | — | — |
| [`Law216.reject`](../papers/relay-2026-12-26/Inside-R216/Law.lean#L27) | — | — |
| [`Law216.chord`](../papers/relay-2026-12-26/Inside-R216/Law.lean#L35) | — | — |
| [`Law216.two_ends`](../papers/relay-2026-12-26/Inside-R216/Law.lean#L45) | — | — |
| [`Law216.fast_bound`](../papers/relay-2026-12-26/Inside-R216/Law.lean#L49) | — | — |
| [`Law216.low_bound`](../papers/relay-2026-12-26/Inside-R216/Law.lean#L55) | — | — |
| [`Law216.cost`](../papers/relay-2026-12-26/Inside-R216/Law.lean#L59) | — | — |
| [`Law216.unbounded`](../papers/relay-2026-12-26/Inside-R216/Law.lean#L69) | — | — |
| [`Law216.budget_iff`](../papers/relay-2026-12-26/Inside-R216/Law.lean#L82) | — | — |

## Inside-R216.Local

[Open `papers/relay-2026-12-26/Inside-R216/Local.lean`](../papers/relay-2026-12-26/Inside-R216/Local.lean) · 65 lines · [Study](../papers/relay-2026-12-26/Inside-R216/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R216/Local-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Local216.cap`](../papers/relay-2026-12-26/Inside-R216/Local.lean#L12) | — | — |
| [`Local216.product`](../papers/relay-2026-12-26/Inside-R216/Local.lean#L20) | — | — |
| [`Local216.control`](../papers/relay-2026-12-26/Inside-R216/Local.lean#L28) | — | — |
| [`Local216.mass`](../papers/relay-2026-12-26/Inside-R216/Local.lean#L36) | — | — |
| [`Local216.subthreshold`](../papers/relay-2026-12-26/Inside-R216/Local.lean#L43) | — | — |
| [`Local216.negative_test`](../papers/relay-2026-12-26/Inside-R216/Local.lean#L53) | — | — |

## Inside-R216.Pair

[Open `papers/relay-2026-12-26/Inside-R216/Pair.lean`](../papers/relay-2026-12-26/Inside-R216/Pair.lean) · 93 lines · [Study](../papers/relay-2026-12-26/Inside-R216/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R216/Pair-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Pair216.merge`](../papers/relay-2026-12-26/Inside-R216/Pair.lean#L12) | — | — |
| [`Pair216.loss`](../papers/relay-2026-12-26/Inside-R216/Pair.lean#L19) | — | — |
| [`Pair216.fractions`](../papers/relay-2026-12-26/Inside-R216/Pair.lean#L26) | — | — |
| [`Pair216.scalar_square`](../papers/relay-2026-12-26/Inside-R216/Pair.lean#L31) | — | — |
| [`Pair216.tangent`](../papers/relay-2026-12-26/Inside-R216/Pair.lean#L36) | — | — |
| [`Pair216.gap`](../papers/relay-2026-12-26/Inside-R216/Pair.lean#L42) | — | — |
| [`Pair216.finite_error`](../papers/relay-2026-12-26/Inside-R216/Pair.lean#L50) | — | — |
| [`Pair216.amplify`](../papers/relay-2026-12-26/Inside-R216/Pair.lean#L60) | — | — |
| [`Pair216.inverse`](../papers/relay-2026-12-26/Inside-R216/Pair.lean#L77) | — | — |

## Inside-R216.Radar

[Open `papers/relay-2026-12-26/Inside-R216/Radar.lean`](../papers/relay-2026-12-26/Inside-R216/Radar.lean) · 97 lines · [Study](../papers/relay-2026-12-26/Inside-R216/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R216/Radar-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Radar216.cancel`](../papers/relay-2026-12-26/Inside-R216/Radar.lean#L9) | — | — |
| [`Radar216.polar`](../papers/relay-2026-12-26/Inside-R216/Radar.lean#L14) | — | — |
| [`Radar216.cancel_basis`](../papers/relay-2026-12-26/Inside-R216/Radar.lean#L17) | — | — |
| [`Radar216.change`](../papers/relay-2026-12-26/Inside-R216/Radar.lean#L21) | — | — |
| [`Radar216.phase`](../papers/relay-2026-12-26/Inside-R216/Radar.lean#L26) | — | — |
| [`Radar216.axis`](../papers/relay-2026-12-26/Inside-R216/Radar.lean#L31) | — | — |
| [`Radar216.nine`](../papers/relay-2026-12-26/Inside-R216/Radar.lean#L38) | — | — |
| [`Radar216.isotropic`](../papers/relay-2026-12-26/Inside-R216/Radar.lean#L63) | — | — |
| [`Radar216.resource`](../papers/relay-2026-12-26/Inside-R216/Radar.lean#L69) | — | — |
| [`Radar216.matched`](../papers/relay-2026-12-26/Inside-R216/Radar.lean#L76) | — | — |

## Inside-R217.Access

[Open `papers/relay-2026-12-26/Inside-R217/Access.lean`](../papers/relay-2026-12-26/Inside-R217/Access.lean) · 78 lines · [Study](../papers/relay-2026-12-26/Inside-R217/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R217/Access-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Access217.finite_test`](../papers/relay-2026-12-26/Inside-R217/Access.lean#L26) | — | — |
| [`Access217.calibration`](../papers/relay-2026-12-26/Inside-R217/Access.lean#L37) | — | — |
| [`Access217.lost`](../papers/relay-2026-12-26/Inside-R217/Access.lean#L48) | — | — |
| [`Access217.common_iff`](../papers/relay-2026-12-26/Inside-R217/Access.lean#L60) | — | — |

## Inside-R217.Cost

[Open `papers/relay-2026-12-26/Inside-R217/Cost.lean`](../papers/relay-2026-12-26/Inside-R217/Cost.lean) · 79 lines · [Study](../papers/relay-2026-12-26/Inside-R217/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R217/Cost-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Cost217.self_bound`](../papers/relay-2026-12-26/Inside-R217/Cost.lean#L12) | — | — |
| [`Cost217.inner_mass`](../papers/relay-2026-12-26/Inside-R217/Cost.lean#L15) | — | — |
| [`Cost217.self_gain`](../papers/relay-2026-12-26/Inside-R217/Cost.lean#L20) | — | — |
| [`Cost217.one_gain`](../papers/relay-2026-12-26/Inside-R217/Cost.lean#L23) | — | — |
| [`Cost217.charge`](../papers/relay-2026-12-26/Inside-R217/Cost.lean#L27) | — | — |
| [`Cost217.strict`](../papers/relay-2026-12-26/Inside-R217/Cost.lean#L34) | — | — |
| [`Cost217.null`](../papers/relay-2026-12-26/Inside-R217/Cost.lean#L50) | — | — |
| [`Cost217.fail`](../papers/relay-2026-12-26/Inside-R217/Cost.lean#L57) | — | — |
| [`Cost217.miss`](../papers/relay-2026-12-26/Inside-R217/Cost.lean#L63) | — | — |

## Inside-R217.Relay

[Open `papers/relay-2026-12-26/Inside-R217/Relay.lean`](../papers/relay-2026-12-26/Inside-R217/Relay.lean) · 95 lines · [Study](../papers/relay-2026-12-26/Inside-R217/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R217/Relay-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Relay217.diamond`](../papers/relay-2026-12-26/Inside-R217/Relay.lean#L10) | — | — |
| [`Relay217.short`](../papers/relay-2026-12-26/Inside-R217/Relay.lean#L20) | — | — |
| [`Relay217.long_energy`](../papers/relay-2026-12-26/Inside-R217/Relay.lean#L26) | — | — |
| [`Relay217.long_edge`](../papers/relay-2026-12-26/Inside-R217/Relay.lean#L32) | — | — |
| [`Relay217.long_sum`](../papers/relay-2026-12-26/Inside-R217/Relay.lean#L38) | — | — |
| [`Relay217.both`](../papers/relay-2026-12-26/Inside-R217/Relay.lean#L55) | — | — |
| [`Relay217.difference`](../papers/relay-2026-12-26/Inside-R217/Relay.lean#L66) | — | — |
| [`Relay217.flux`](../papers/relay-2026-12-26/Inside-R217/Relay.lean#L71) | — | — |
| [`Relay217.invariant`](../papers/relay-2026-12-26/Inside-R217/Relay.lean#L75) | — | — |
| [`Relay217.relay`](../papers/relay-2026-12-26/Inside-R217/Relay.lean#L79) | — | — |

## Inside-R217.Sensor

[Open `papers/relay-2026-12-26/Inside-R217/Sensor.lean`](../papers/relay-2026-12-26/Inside-R217/Sensor.lean) · 64 lines · [Study](../papers/relay-2026-12-26/Inside-R217/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R217/Sensor-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Sensor217.first_mean`](../papers/relay-2026-12-26/Inside-R217/Sensor.lean#L9) | — | — |
| [`Sensor217.second_mean`](../papers/relay-2026-12-26/Inside-R217/Sensor.lean#L12) | — | — |
| [`Sensor217.variance_cost`](../papers/relay-2026-12-26/Inside-R217/Sensor.lean#L17) | — | — |
| [`Sensor217.first_variance`](../papers/relay-2026-12-26/Inside-R217/Sensor.lean#L21) | — | — |
| [`Sensor217.second_variance`](../papers/relay-2026-12-26/Inside-R217/Sensor.lean#L26) | — | — |
| [`Sensor217.orthogonal`](../papers/relay-2026-12-26/Inside-R217/Sensor.lean#L31) | — | — |
| [`Sensor217.termwise`](../papers/relay-2026-12-26/Inside-R217/Sensor.lean#L36) | — | — |
| [`Sensor217.turns`](../papers/relay-2026-12-26/Inside-R217/Sensor.lean#L39) | — | — |
| [`Sensor217.aperture`](../papers/relay-2026-12-26/Inside-R217/Sensor.lean#L48) | — | — |

## Inside-R218.Combine

[Open `papers/relay-2026-12-26/Inside-R218/Combine.lean`](../papers/relay-2026-12-26/Inside-R218/Combine.lean) · 67 lines · [Study](../papers/relay-2026-12-26/Inside-R218/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R218/Combine-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Combine218.certificate`](../papers/relay-2026-12-26/Inside-R218/Combine.lean#L12) | — | — |
| [`Combine218.fixedWeights`](../papers/relay-2026-12-26/Inside-R218/Combine.lean#L23) | — | — |
| [`Combine218.stable`](../papers/relay-2026-12-26/Inside-R218/Combine.lean#L36) | — | — |
| [`Combine218.exact_zero`](../papers/relay-2026-12-26/Inside-R218/Combine.lean#L41) | — | — |
| [`Combine218.absorb`](../papers/relay-2026-12-26/Inside-R218/Combine.lean#L51) | — | — |
| [`Combine218.smooth_bound`](../papers/relay-2026-12-26/Inside-R218/Combine.lean#L56) | — | — |

## Inside-R218.Echo

[Open `papers/relay-2026-12-26/Inside-R218/Echo.lean`](../papers/relay-2026-12-26/Inside-R218/Echo.lean) · 53 lines · [Study](../papers/relay-2026-12-26/Inside-R218/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R218/Echo-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Echo218.first_visit`](../papers/relay-2026-12-26/Inside-R218/Echo.lean#L11) | — | — |
| [`Echo218.sign_unknown`](../papers/relay-2026-12-26/Inside-R218/Echo.lean#L17) | — | — |
| [`Echo218.cubic`](../papers/relay-2026-12-26/Inside-R218/Echo.lean#L20) | — | — |
| [`Echo218.precursor`](../papers/relay-2026-12-26/Inside-R218/Echo.lean#L24) | — | — |
| [`Echo218.remainder`](../papers/relay-2026-12-26/Inside-R218/Echo.lean#L29) | — | — |
| [`Echo218.received`](../papers/relay-2026-12-26/Inside-R218/Echo.lean#L35) | — | — |
| [`Echo218.decision`](../papers/relay-2026-12-26/Inside-R218/Echo.lean#L38) | — | — |
| [`Echo218.kinetic`](../papers/relay-2026-12-26/Inside-R218/Echo.lean#L41) | — | — |

## Inside-R218.Plane

[Open `papers/relay-2026-12-26/Inside-R218/Plane.lean`](../papers/relay-2026-12-26/Inside-R218/Plane.lean) · 73 lines · [Study](../papers/relay-2026-12-26/Inside-R218/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R218/Plane-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Plane218.ratio`](../papers/relay-2026-12-26/Inside-R218/Plane.lean#L11) | — | — |
| [`Plane218.curved`](../papers/relay-2026-12-26/Inside-R218/Plane.lean#L16) | — | — |
| [`Plane218.sign`](../papers/relay-2026-12-26/Inside-R218/Plane.lean#L22) | — | — |
| [`Plane218.twoWindows`](../papers/relay-2026-12-26/Inside-R218/Plane.lean#L36) | — | — |
| [`Plane218.axial`](../papers/relay-2026-12-26/Inside-R218/Plane.lean#L44) | — | — |
| [`Plane218.invisible`](../papers/relay-2026-12-26/Inside-R218/Plane.lean#L49) | — | — |
| [`Plane218.polarize`](../papers/relay-2026-12-26/Inside-R218/Plane.lean#L59) | — | — |
| [`Plane218.cancellation`](../papers/relay-2026-12-26/Inside-R218/Plane.lean#L62) | — | — |

## Inside-R219.Plane

[Open `papers/relay-2026-12-26/Inside-R219/Plane.lean`](../papers/relay-2026-12-26/Inside-R219/Plane.lean) · 86 lines · [Study](../papers/relay-2026-12-26/Inside-R219/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R219/Plane-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Plane219.step`](../papers/relay-2026-12-26/Inside-R219/Plane.lean#L35) | — | — |
| [`Plane219.every_order`](../papers/relay-2026-12-26/Inside-R219/Plane.lean#L60) | — | — |

## Inside-R219.Record

[Open `papers/relay-2026-12-26/Inside-R219/Record.lean`](../papers/relay-2026-12-26/Inside-R219/Record.lean) · 62 lines · [Study](../papers/relay-2026-12-26/Inside-R219/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R219/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record219.dressed`](../papers/relay-2026-12-26/Inside-R219/Record.lean#L10) | — | — |
| [`Record219.degree`](../papers/relay-2026-12-26/Inside-R219/Record.lean#L17) | — | — |
| [`Record219.volume`](../papers/relay-2026-12-26/Inside-R219/Record.lean#L20) | — | — |
| [`Record219.norm_energy`](../papers/relay-2026-12-26/Inside-R219/Record.lean#L22) | — | — |
| [`Record219.half_cost`](../papers/relay-2026-12-26/Inside-R219/Record.lean#L38) | — | — |
| [`Record219.triangle`](../papers/relay-2026-12-26/Inside-R219/Record.lean#L40) | — | — |
| [`Record219.clock`](../papers/relay-2026-12-26/Inside-R219/Record.lean#L45) | — | — |
| [`Record219.scale`](../papers/relay-2026-12-26/Inside-R219/Record.lean#L49) | — | — |

## Inside-R219.Surface

[Open `papers/relay-2026-12-26/Inside-R219/Surface.lean`](../papers/relay-2026-12-26/Inside-R219/Surface.lean) · 79 lines · [Study](../papers/relay-2026-12-26/Inside-R219/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R219/Surface-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Surface219.fourth`](../papers/relay-2026-12-26/Inside-R219/Surface.lean#L14) | — | — |
| [`Surface219.eighth`](../papers/relay-2026-12-26/Inside-R219/Surface.lean#L23) | — | — |
| [`Surface219.supported`](../papers/relay-2026-12-26/Inside-R219/Surface.lean#L34) | — | — |
| [`Surface219.hidden_mass`](../papers/relay-2026-12-26/Inside-R219/Surface.lean#L44) | — | — |
| [`Surface219.reciprocal`](../papers/relay-2026-12-26/Inside-R219/Surface.lean#L57) | — | — |
| [`Surface219.transverse`](../papers/relay-2026-12-26/Inside-R219/Surface.lean#L62) | — | — |
| [`Surface219.leak`](../papers/relay-2026-12-26/Inside-R219/Surface.lean#L67) | — | — |

## Inside-R220.Endpoint

[Open `papers/relay-2026-12-26/Inside-R220/Endpoint.lean`](../papers/relay-2026-12-26/Inside-R220/Endpoint.lean) · 80 lines · [Study](../papers/relay-2026-12-26/Inside-R220/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R220/Endpoint-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Endpoint220.mixture`](../papers/relay-2026-12-26/Inside-R220/Endpoint.lean#L11) | — | — |
| [`Endpoint220.variation`](../papers/relay-2026-12-26/Inside-R220/Endpoint.lean#L16) | — | — |
| [`Endpoint220.scaling`](../papers/relay-2026-12-26/Inside-R220/Endpoint.lean#L20) | — | — |
| [`Endpoint220.dual_square`](../papers/relay-2026-12-26/Inside-R220/Endpoint.lean#L28) | — | — |
| [`Endpoint220.trial_bound`](../papers/relay-2026-12-26/Inside-R220/Endpoint.lean#L31) | — | — |
| [`Endpoint220.upper`](../papers/relay-2026-12-26/Inside-R220/Endpoint.lean#L37) | — | — |
| [`Endpoint220.farthest`](../papers/relay-2026-12-26/Inside-R220/Endpoint.lean#L45) | — | — |
| [`Endpoint220.interval`](../papers/relay-2026-12-26/Inside-R220/Endpoint.lean#L58) | — | — |

## Inside-R220.Evidence

[Open `papers/relay-2026-12-26/Inside-R220/Evidence.lean`](../papers/relay-2026-12-26/Inside-R220/Evidence.lean) · 85 lines · [Study](../papers/relay-2026-12-26/Inside-R220/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R220/Evidence-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Evidence220.cascade`](../papers/relay-2026-12-26/Inside-R220/Evidence.lean#L12) | — | — |
| [`Evidence220.deficit`](../papers/relay-2026-12-26/Inside-R220/Evidence.lean#L18) | — | — |
| [`Evidence220.split`](../papers/relay-2026-12-26/Inside-R220/Evidence.lean#L25) | — | — |
| [`Evidence220.block`](../papers/relay-2026-12-26/Inside-R220/Evidence.lean#L29) | — | — |
| [`Evidence220.tangent`](../papers/relay-2026-12-26/Inside-R220/Evidence.lean#L33) | — | — |
| [`Evidence220.penalty`](../papers/relay-2026-12-26/Inside-R220/Evidence.lean#L39) | — | — |
| [`Evidence220.aggregate`](../papers/relay-2026-12-26/Inside-R220/Evidence.lean#L57) | — | — |

## Inside-R221.Record

[Open `papers/relay-2026-12-26/Inside-R221/Record.lean`](../papers/relay-2026-12-26/Inside-R221/Record.lean) · 96 lines · [Study](../papers/relay-2026-12-26/Inside-R221/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R221/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record221.kernels`](../papers/relay-2026-12-26/Inside-R221/Record.lean#L14) | — | — |
| [`Record221.dressed`](../papers/relay-2026-12-26/Inside-R221/Record.lean#L26) | — | — |
| [`Record221.antisym`](../papers/relay-2026-12-26/Inside-R221/Record.lean#L35) | — | — |
| [`Record221.det3`](../papers/relay-2026-12-26/Inside-R221/Record.lean#L38) | — | — |
| [`Record221.degree`](../papers/relay-2026-12-26/Inside-R221/Record.lean#L44) | — | — |
| [`Record221.weak_direction`](../papers/relay-2026-12-26/Inside-R221/Record.lean#L52) | — | — |
| [`Record221.ratio`](../papers/relay-2026-12-26/Inside-R221/Record.lean#L57) | — | — |
| [`Record221.two_colour`](../papers/relay-2026-12-26/Inside-R221/Record.lean#L64) | — | — |
| [`Record221.hidden_colour`](../papers/relay-2026-12-26/Inside-R221/Record.lean#L67) | — | — |
| [`Record221.error`](../papers/relay-2026-12-26/Inside-R221/Record.lean#L71) | — | — |
| [`Record221.product_loss`](../papers/relay-2026-12-26/Inside-R221/Record.lean#L74) | — | — |

## Inside-R222.Balance

[Open `papers/relay-2026-12-26/Inside-R222/Balance.lean`](../papers/relay-2026-12-26/Inside-R222/Balance.lean) · 163 lines · [Study](../papers/relay-2026-12-26/Inside-R222/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R222/Balance-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Balance222.one_loss`](../papers/relay-2026-12-26/Inside-R222/Balance.lean#L15) | — | — |
| [`Balance222.dyadic`](../papers/relay-2026-12-26/Inside-R222/Balance.lean#L34) | — | — |
| [`Balance222.loss_total`](../papers/relay-2026-12-26/Inside-R222/Balance.lean#L44) | — | — |
| [`Balance222.accumulate`](../papers/relay-2026-12-26/Inside-R222/Balance.lean#L51) | — | — |
| [`Balance222.forced`](../papers/relay-2026-12-26/Inside-R222/Balance.lean#L58) | — | — |
| [`Balance222.decision`](../papers/relay-2026-12-26/Inside-R222/Balance.lean#L66) | — | — |
| [`Balance222.resonance`](../papers/relay-2026-12-26/Inside-R222/Balance.lean#L69) | — | — |
| [`Balance222.cancel`](../papers/relay-2026-12-26/Inside-R222/Balance.lean#L73) | — | — |
| [`Balance222.cost_scale`](../papers/relay-2026-12-26/Inside-R222/Balance.lean#L77) | — | — |
| [`Balance222.tangent`](../papers/relay-2026-12-26/Inside-R222/Balance.lean#L84) | — | — |
| [`Balance222.recover`](../papers/relay-2026-12-26/Inside-R222/Balance.lean#L88) | — | — |
| [`Balance222.sign`](../papers/relay-2026-12-26/Inside-R222/Balance.lean#L91) | — | — |
| [`Balance222.three`](../papers/relay-2026-12-26/Inside-R222/Balance.lean#L99) | — | — |
| [`Balance222.corners`](../papers/relay-2026-12-26/Inside-R222/Balance.lean#L110) | — | — |
| [`Balance222.momentum`](../papers/relay-2026-12-26/Inside-R222/Balance.lean#L119) | — | — |
| [`Balance222.two_recoils`](../papers/relay-2026-12-26/Inside-R222/Balance.lean#L123) | — | — |
| [`Balance222.signed`](../papers/relay-2026-12-26/Inside-R222/Balance.lean#L128) | — | — |
| [`Balance222.retained`](../papers/relay-2026-12-26/Inside-R222/Balance.lean#L135) | — | — |
| [`Balance222.halves`](../papers/relay-2026-12-26/Inside-R222/Balance.lean#L140) | — | — |

## Inside-R223.Web

[Open `papers/relay-2026-12-26/Inside-R223/Web.lean`](../papers/relay-2026-12-26/Inside-R223/Web.lean) · 145 lines · [Study](../papers/relay-2026-12-26/Inside-R223/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R223/Web-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Web223.mono_factor`](../papers/relay-2026-12-26/Inside-R223/Web.lean#L15) | — | — |
| [`Web223.no_product`](../papers/relay-2026-12-26/Inside-R223/Web.lean#L41) | — | — |
| [`Web223.triangle_add`](../papers/relay-2026-12-26/Inside-R223/Web.lean#L58) | — | — |
| [`Web223.angular_rank`](../papers/relay-2026-12-26/Inside-R223/Web.lean#L63) | — | — |
| [`Web223.error_bound`](../papers/relay-2026-12-26/Inside-R223/Web.lean#L68) | — | — |
| [`Web223.disjoint`](../papers/relay-2026-12-26/Inside-R223/Web.lean#L72) | — | — |
| [`Web223.determinant_gap`](../papers/relay-2026-12-26/Inside-R223/Web.lean#L75) | — | — |
| [`Web223.unequal_count`](../papers/relay-2026-12-26/Inside-R223/Web.lean#L81) | — | — |
| [`Web223.linked`](../papers/relay-2026-12-26/Inside-R223/Web.lean#L86) | — | — |
| [`Web223.orbit_width`](../papers/relay-2026-12-26/Inside-R223/Web.lean#L105) | — | — |
| [`Web223.case_width`](../papers/relay-2026-12-26/Inside-R223/Web.lean#L110) | — | — |
| [`Web223.signed_amount`](../papers/relay-2026-12-26/Inside-R223/Web.lean#L114) | — | — |
| [`Web223.tangency`](../papers/relay-2026-12-26/Inside-R223/Web.lean#L118) | — | — |
| [`Web223.support`](../papers/relay-2026-12-26/Inside-R223/Web.lean#L123) | — | — |

## Inside-R224.Line

[Open `papers/relay-2026-12-26/Inside-R224/Line.lean`](../papers/relay-2026-12-26/Inside-R224/Line.lean) · 85 lines · [Study](../papers/relay-2026-12-26/Inside-R224/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R224/Line-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Line224.restrict_product`](../papers/relay-2026-12-26/Inside-R224/Line.lean#L23) | — | — |
| [`Line224.forced_root`](../papers/relay-2026-12-26/Inside-R224/Line.lean#L58) | — | — |

## Inside-R224.Order

[Open `papers/relay-2026-12-26/Inside-R224/Order.lean`](../papers/relay-2026-12-26/Inside-R224/Order.lean) · 130 lines · [Study](../papers/relay-2026-12-26/Inside-R224/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R224/Order-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Order224.missed_line`](../papers/relay-2026-12-26/Inside-R224/Order.lean#L14) | — | — |
| [`Order224.line_passes_origin`](../papers/relay-2026-12-26/Inside-R224/Order.lean#L23) | — | — |
| [`Order224.simultaneous`](../papers/relay-2026-12-26/Inside-R224/Order.lean#L34) | — | — |
| [`Order224.mixed_zero`](../papers/relay-2026-12-26/Inside-R224/Order.lean#L41) | — | — |
| [`Order224.shifted_branch`](../papers/relay-2026-12-26/Inside-R224/Order.lean#L49) | — | — |
| [`Order224.unshifted`](../papers/relay-2026-12-26/Inside-R224/Order.lean#L57) | — | — |
| [`Order224.residue_positive`](../papers/relay-2026-12-26/Inside-R224/Order.lean#L69) | — | — |
| [`Order224.separated`](../papers/relay-2026-12-26/Inside-R224/Order.lean#L77) | — | — |
| [`Order224.thick_silence`](../papers/relay-2026-12-26/Inside-R224/Order.lean#L88) | — | — |
| [`Order224.wedge_gap`](../papers/relay-2026-12-26/Inside-R224/Order.lean#L98) | — | — |
| [`Order224.cycle_equal`](../papers/relay-2026-12-26/Inside-R224/Order.lean#L105) | — | — |

## Inside-R225.Orient

[Open `papers/relay-2026-12-26/Inside-R225/Orient.lean`](../papers/relay-2026-12-26/Inside-R225/Orient.lean) · 203 lines · [Study](../papers/relay-2026-12-26/Inside-R225/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R225/Orient-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Orient225.transport`](../papers/relay-2026-12-26/Inside-R225/Orient.lean#L18) | — | — |
| [`Orient225.flip_sq`](../papers/relay-2026-12-26/Inside-R225/Orient.lean#L24) | — | — |
| [`Orient225.flip_pos`](../papers/relay-2026-12-26/Inside-R225/Orient.lean#L28) | — | — |
| [`Orient225.column_agreement`](../papers/relay-2026-12-26/Inside-R225/Orient.lean#L32) | — | — |
| [`Orient225.orient`](../papers/relay-2026-12-26/Inside-R225/Orient.lean#L43) | — | — |
| [`Orient225.rect_of_signs`](../papers/relay-2026-12-26/Inside-R225/Orient.lean#L92) | — | — |
| [`Orient225.line_ratio`](../papers/relay-2026-12-26/Inside-R225/Orient.lean#L104) | — | — |
| [`Orient225.contact`](../papers/relay-2026-12-26/Inside-R225/Orient.lean#L116) | — | — |
| [`Orient225.pulse`](../papers/relay-2026-12-26/Inside-R225/Orient.lean#L121) | — | — |
| [`Orient225.bounded_copies`](../papers/relay-2026-12-26/Inside-R225/Orient.lean#L126) | — | — |
| [`Orient225.opposite_front`](../papers/relay-2026-12-26/Inside-R225/Orient.lean#L133) | — | — |
| [`Orient225.product_negative`](../papers/relay-2026-12-26/Inside-R225/Orient.lean#L137) | — | — |
| [`Orient225.robust_corner`](../papers/relay-2026-12-26/Inside-R225/Orient.lean#L142) | — | — |
| [`Orient225.cap_bounds`](../papers/relay-2026-12-26/Inside-R225/Orient.lean#L148) | — | — |
| [`Orient225.double_ratio`](../papers/relay-2026-12-26/Inside-R225/Orient.lean#L155) | — | — |
| [`Orient225.gains_cancel`](../papers/relay-2026-12-26/Inside-R225/Orient.lean#L157) | — | — |
| [`Orient225.axis_cap`](../papers/relay-2026-12-26/Inside-R225/Orient.lean#L163) | — | — |
| [`Orient225.location_cap`](../papers/relay-2026-12-26/Inside-R225/Orient.lean#L167) | — | — |
| [`Orient225.recover_form`](../papers/relay-2026-12-26/Inside-R225/Orient.lean#L172) | — | — |
| [`Orient225.signed_pair`](../papers/relay-2026-12-26/Inside-R225/Orient.lean#L177) | — | — |

## Inside-R226.Rulers

[Open `papers/relay-2026-12-26/Inside-R226/Rulers.lean`](../papers/relay-2026-12-26/Inside-R226/Rulers.lean) · 293 lines · [Study](../papers/relay-2026-12-26/Inside-R226/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R226/Rulers-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Rulers226.eval4`](../papers/relay-2026-12-26/Inside-R226/Rulers.lean#L17) | — | — |
| [`Rulers226.degree4`](../papers/relay-2026-12-26/Inside-R226/Rulers.lean#L21) | — | — |
| [`Rulers226.five`](../papers/relay-2026-12-26/Inside-R226/Rulers.lean#L25) | — | — |
| [`Rulers226.warped_obstruction`](../papers/relay-2026-12-26/Inside-R226/Rulers.lean#L47) | — | — |
| [`Rulers226.parallel_null_reduction`](../papers/relay-2026-12-26/Inside-R226/Rulers.lean#L64) | — | — |
| [`Rulers226.square_factor`](../papers/relay-2026-12-26/Inside-R226/Rulers.lean#L75) | — | — |
| [`Rulers226.quartic_rigidity`](../papers/relay-2026-12-26/Inside-R226/Rulers.lean#L86) | — | — |
| [`Rulers226.flat_invariants`](../papers/relay-2026-12-26/Inside-R226/Rulers.lean#L103) | — | — |
| [`Rulers226.four_example`](../papers/relay-2026-12-26/Inside-R226/Rulers.lean#L110) | — | — |
| [`Rulers226.refit`](../papers/relay-2026-12-26/Inside-R226/Rulers.lean#L118) | — | — |
| [`Rulers226.two_wave_refits`](../papers/relay-2026-12-26/Inside-R226/Rulers.lean#L125) | — | — |
| [`Rulers226.mixed_rejected`](../papers/relay-2026-12-26/Inside-R226/Rulers.lean#L131) | — | — |
| [`Rulers226.one_event`](../papers/relay-2026-12-26/Inside-R226/Rulers.lean#L138) | — | — |
| [`Rulers226.common_force`](../papers/relay-2026-12-26/Inside-R226/Rulers.lean#L151) | — | — |
| [`Rulers226.critical_degree`](../papers/relay-2026-12-26/Inside-R226/Rulers.lean#L155) | — | — |
| [`Rulers226.opposite_cancel`](../papers/relay-2026-12-26/Inside-R226/Rulers.lean#L165) | — | — |
| [`Rulers226.odd_times_square`](../papers/relay-2026-12-26/Inside-R226/Rulers.lean#L172) | — | — |
| [`Rulers226.cubic_stream`](../papers/relay-2026-12-26/Inside-R226/Rulers.lean#L184) | — | — |
| [`Rulers226.affine_stream`](../papers/relay-2026-12-26/Inside-R226/Rulers.lean#L190) | — | — |
| [`Rulers226.dust_refit`](../papers/relay-2026-12-26/Inside-R226/Rulers.lean#L196) | — | — |
| [`Rulers226.derivative_cancellation`](../papers/relay-2026-12-26/Inside-R226/Rulers.lean#L199) | — | — |
| [`Rulers226.three_event_gap`](../papers/relay-2026-12-26/Inside-R226/Rulers.lean#L204) | — | — |
| [`Rulers226.residual_bound`](../papers/relay-2026-12-26/Inside-R226/Rulers.lean#L212) | — | — |
| [`Rulers226.attained_bound`](../papers/relay-2026-12-26/Inside-R226/Rulers.lean#L218) | — | — |
| [`Rulers226.dimension_cap`](../papers/relay-2026-12-26/Inside-R226/Rulers.lean#L228) | — | — |
| [`Rulers226.five_refit`](../papers/relay-2026-12-26/Inside-R226/Rulers.lean#L253) | — | — |
| [`Rulers226.five_exchange`](../papers/relay-2026-12-26/Inside-R226/Rulers.lean#L256) | — | — |

## Inside-R227.Recorder

[Open `papers/relay-2026-12-26/Inside-R227/Recorder.lean`](../papers/relay-2026-12-26/Inside-R227/Recorder.lean) · 269 lines · [Study](../papers/relay-2026-12-26/Inside-R227/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R227/Recorder-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Recorder227.div_scale`](../papers/relay-2026-12-26/Inside-R227/Recorder.lean#L32) | — | — |
| [`Recorder227.derivative_zero`](../papers/relay-2026-12-26/Inside-R227/Recorder.lean#L45) | — | — |
| [`Recorder227.one_scale`](../papers/relay-2026-12-26/Inside-R227/Recorder.lean#L66) | — | — |
| [`Recorder227.single_factor`](../papers/relay-2026-12-26/Inside-R227/Recorder.lean#L84) | — | — |
| [`Recorder227.potential_drops`](../papers/relay-2026-12-26/Inside-R227/Recorder.lean#L124) | — | — |
| [`Recorder227.equal_occupations`](../papers/relay-2026-12-26/Inside-R227/Recorder.lean#L131) | — | — |
| [`Recorder227.phase_division`](../papers/relay-2026-12-26/Inside-R227/Recorder.lean#L137) | — | — |
| [`Recorder227.determinant_scale`](../papers/relay-2026-12-26/Inside-R227/Recorder.lean#L141) | — | — |
| [`Recorder227.chain_rule`](../papers/relay-2026-12-26/Inside-R227/Recorder.lean#L146) | — | — |
| [`Recorder227.pressure_trace`](../papers/relay-2026-12-26/Inside-R227/Recorder.lean#L149) | — | — |
| [`Recorder227.trace_readable`](../papers/relay-2026-12-26/Inside-R227/Recorder.lean#L153) | — | — |
| [`Recorder227.clock_unique`](../papers/relay-2026-12-26/Inside-R227/Recorder.lean#L158) | — | — |
| [`Recorder227.alias_roots`](../papers/relay-2026-12-26/Inside-R227/Recorder.lean#L163) | — | — |
| [`Recorder227.fourth_value`](../papers/relay-2026-12-26/Inside-R227/Recorder.lean#L166) | — | — |
| [`Recorder227.normalize_shift`](../papers/relay-2026-12-26/Inside-R227/Recorder.lean#L168) | — | — |
| [`Recorder227.shifted_generator`](../papers/relay-2026-12-26/Inside-R227/Recorder.lean#L174) | — | — |
| [`Recorder227.einstein_space`](../papers/relay-2026-12-26/Inside-R227/Recorder.lean#L176) | — | — |
| [`Recorder227.sound_separation`](../papers/relay-2026-12-26/Inside-R227/Recorder.lean#L181) | — | — |
| [`Recorder227.sound_fraction`](../papers/relay-2026-12-26/Inside-R227/Recorder.lean#L188) | — | — |
| [`Recorder227.affine_intercept`](../papers/relay-2026-12-26/Inside-R227/Recorder.lean#L192) | — | — |
| [`Recorder227.pointer_bound`](../papers/relay-2026-12-26/Inside-R227/Recorder.lean#L200) | — | — |
| [`Recorder227.kernel_ratio`](../papers/relay-2026-12-26/Inside-R227/Recorder.lean#L210) | — | — |
| [`Recorder227.contrast`](../papers/relay-2026-12-26/Inside-R227/Recorder.lean#L219) | — | — |
| [`Recorder227.dyad`](../papers/relay-2026-12-26/Inside-R227/Recorder.lean#L225) | — | — |
| [`Recorder227.time_mode`](../papers/relay-2026-12-26/Inside-R227/Recorder.lean#L227) | — | — |
| [`Recorder227.spatial_mode`](../papers/relay-2026-12-26/Inside-R227/Recorder.lean#L232) | — | — |
| [`Recorder227.lapse_recovery`](../papers/relay-2026-12-26/Inside-R227/Recorder.lean#L237) | — | — |

## Inside-R228.Record

[Open `papers/relay-2026-12-26/Inside-R228/Record.lean`](../papers/relay-2026-12-26/Inside-R228/Record.lean) · 235 lines · [Study](../papers/relay-2026-12-26/Inside-R228/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R228/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record228.bare_mass`](../papers/relay-2026-12-26/Inside-R228/Record.lean#L33) | — | — |
| [`Record228.occupancy`](../papers/relay-2026-12-26/Inside-R228/Record.lean#L38) | — | — |
| [`Record228.count_invariant`](../papers/relay-2026-12-26/Inside-R228/Record.lean#L46) | — | — |
| [`Record228.scale_fixed`](../papers/relay-2026-12-26/Inside-R228/Record.lean#L51) | — | — |
| [`Record228.shear_is_unique`](../papers/relay-2026-12-26/Inside-R228/Record.lean#L60) | — | — |
| [`Record228.two_moments`](../papers/relay-2026-12-26/Inside-R228/Record.lean#L64) | — | — |
| [`Record228.balance`](../papers/relay-2026-12-26/Inside-R228/Record.lean#L73) | — | — |
| [`Record228.two_eigenvalues`](../papers/relay-2026-12-26/Inside-R228/Record.lean#L80) | — | — |
| [`Record228.signed_gate`](../papers/relay-2026-12-26/Inside-R228/Record.lean#L84) | — | — |
| [`Record228.common_derivative`](../papers/relay-2026-12-26/Inside-R228/Record.lean#L91) | — | — |
| [`Record228.affine_on_observed`](../papers/relay-2026-12-26/Inside-R228/Record.lean#L107) | — | — |
| [`Record228.no_dark_lower`](../papers/relay-2026-12-26/Inside-R228/Record.lean#L150) | — | — |
| [`Record228.two_dark_upper`](../papers/relay-2026-12-26/Inside-R228/Record.lean#L163) | — | — |
| [`Record228.miss_upper`](../papers/relay-2026-12-26/Inside-R228/Record.lean#L181) | — | — |
| [`Record228.false_alarm`](../papers/relay-2026-12-26/Inside-R228/Record.lean#L206) | — | — |
| [`Record228.missed_signal`](../papers/relay-2026-12-26/Inside-R228/Record.lean#L211) | — | — |

## Inside-R229.Record

[Open `papers/relay-2026-12-26/Inside-R229/Record.lean`](../papers/relay-2026-12-26/Inside-R229/Record.lean) · 149 lines · [Study](../papers/relay-2026-12-26/Inside-R229/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R229/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record229.local_matrix`](../papers/relay-2026-12-26/Inside-R229/Record.lean#L17) | — | — |
| [`Record229.same_slope`](../papers/relay-2026-12-26/Inside-R229/Record.lean#L61) | — | — |
| [`Record229.law_on_patch`](../papers/relay-2026-12-26/Inside-R229/Record.lean#L79) | — | — |
| [`Record229.ripple_response`](../papers/relay-2026-12-26/Inside-R229/Record.lean#L114) | — | — |
| [`Record229.fifth_coefficient`](../papers/relay-2026-12-26/Inside-R229/Record.lean#L120) | — | — |
| [`Record229.family_covers`](../papers/relay-2026-12-26/Inside-R229/Record.lean#L126) | — | — |

## Inside-R230.Record

[Open `papers/relay-2026-12-26/Inside-R230/Record.lean`](../papers/relay-2026-12-26/Inside-R230/Record.lean) · 226 lines · [Study](../papers/relay-2026-12-26/Inside-R230/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R230/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record230.checked_product`](../papers/relay-2026-12-26/Inside-R230/Record.lean#L89) | — | — |
| [`Record230.step_sum`](../papers/relay-2026-12-26/Inside-R230/Record.lean#L97) | — | — |
| [`Record230.local_matrix`](../papers/relay-2026-12-26/Inside-R230/Record.lean#L105) | — | — |
| [`Record230.law_on_patch`](../papers/relay-2026-12-26/Inside-R230/Record.lean#L133) | — | — |
| [`Record230.pure_direction`](../papers/relay-2026-12-26/Inside-R230/Record.lean#L171) | — | — |
| [`Record230.acceleration`](../papers/relay-2026-12-26/Inside-R230/Record.lean#L182) | — | — |
| [`Record230.material_divergence`](../papers/relay-2026-12-26/Inside-R230/Record.lean#L199) | — | — |

## Inside-R231.Record

[Open `papers/relay-2026-12-26/Inside-R231/Record.lean`](../papers/relay-2026-12-26/Inside-R231/Record.lean) · 372 lines · [Study](../papers/relay-2026-12-26/Inside-R231/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R231/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record231.hd`](../papers/relay-2026-12-26/Inside-R231/Record.lean#L294) | — | — |
| [`Record231.tl`](../papers/relay-2026-12-26/Inside-R231/Record.lean#L295) | — | — |
| [`Record231.step_sum`](../papers/relay-2026-12-26/Inside-R231/Record.lean#L298) | — | — |
| [`Record231.onto`](../papers/relay-2026-12-26/Inside-R231/Record.lean#L309) | — | — |
| [`Record231.stream_order_0`](../papers/relay-2026-12-26/Inside-R231/Record.lean#L327) | — | — |
| [`Record231.stream_order_1`](../papers/relay-2026-12-26/Inside-R231/Record.lean#L330) | — | — |
| [`Record231.stream_order_2`](../papers/relay-2026-12-26/Inside-R231/Record.lean#L333) | — | — |
| [`Record231.calibration`](../papers/relay-2026-12-26/Inside-R231/Record.lean#L336) | — | — |
| [`Record231.remove_direction`](../papers/relay-2026-12-26/Inside-R231/Record.lean#L344) | — | — |
| [`Record231.normalization`](../papers/relay-2026-12-26/Inside-R231/Record.lean#L351) | — | — |

## Inside-R232.Record

[Open `papers/relay-2026-12-26/Inside-R232/Record.lean`](../papers/relay-2026-12-26/Inside-R232/Record.lean) · 224 lines · [Study](../papers/relay-2026-12-26/Inside-R232/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R232/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record232.field_projection`](../papers/relay-2026-12-26/Inside-R232/Record.lean#L14) | — | — |
| [`Record232.slow_passage`](../papers/relay-2026-12-26/Inside-R232/Record.lean#L22) | — | — |
| [`Record232.line_test`](../papers/relay-2026-12-26/Inside-R232/Record.lean#L35) | — | — |
| [`Record232.enclose`](../papers/relay-2026-12-26/Inside-R232/Record.lean#L52) | — | — |
| [`Record232.bend`](../papers/relay-2026-12-26/Inside-R232/Record.lean#L89) | — | — |
| [`Record232.four_windows`](../papers/relay-2026-12-26/Inside-R232/Record.lean#L92) | — | — |
| [`Record232.dyadic`](../papers/relay-2026-12-26/Inside-R232/Record.lean#L131) | — | — |
| [`Record232.miss`](../papers/relay-2026-12-26/Inside-R232/Record.lean#L139) | — | — |
| [`Record232.one_way`](../papers/relay-2026-12-26/Inside-R232/Record.lean#L166) | — | — |
| [`Record232.opposite_traces`](../papers/relay-2026-12-26/Inside-R232/Record.lean#L171) | — | — |
| [`Record232.function_bound`](../papers/relay-2026-12-26/Inside-R232/Record.lean#L181) | — | — |
| [`Record232.time_weight`](../papers/relay-2026-12-26/Inside-R232/Record.lean#L187) | — | — |
| [`Record232.calibrated`](../papers/relay-2026-12-26/Inside-R232/Record.lean#L192) | — | — |
| [`Record232.hidden_field`](../papers/relay-2026-12-26/Inside-R232/Record.lean#L203) | — | — |

## Inside-R233.Record

[Open `papers/relay-2026-12-26/Inside-R233/Record.lean`](../papers/relay-2026-12-26/Inside-R233/Record.lean) · 282 lines · [Study](../papers/relay-2026-12-26/Inside-R233/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R233/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record233.integrate`](../papers/relay-2026-12-26/Inside-R233/Record.lean#L15) | — | — |
| [`Record233.upper_cos`](../papers/relay-2026-12-26/Inside-R233/Record.lean#L26) | — | — |
| [`Record233.upper_sin`](../papers/relay-2026-12-26/Inside-R233/Record.lean#L37) | — | — |
| [`Record233.lower_cos`](../papers/relay-2026-12-26/Inside-R233/Record.lean#L46) | — | — |
| [`Record233.curved_gap`](../papers/relay-2026-12-26/Inside-R233/Record.lean#L57) | — | — |
| [`Record233.sphere_certificate`](../papers/relay-2026-12-26/Inside-R233/Record.lean#L65) | — | — |
| [`Record233.hyperbolic_certificate`](../papers/relay-2026-12-26/Inside-R233/Record.lean#L77) | — | — |
| [`Record233.geometric_input`](../papers/relay-2026-12-26/Inside-R233/Record.lean#L89) | — | — |
| [`Record233.mixed_cancel`](../papers/relay-2026-12-26/Inside-R233/Record.lean#L94) | — | — |
| [`Record233.resolve`](../papers/relay-2026-12-26/Inside-R233/Record.lean#L102) | — | — |
| [`Record233.no_hessian`](../papers/relay-2026-12-26/Inside-R233/Record.lean#L108) | — | — |
| [`Record233.doubling`](../papers/relay-2026-12-26/Inside-R233/Record.lean#L120) | — | — |
| [`Record233.rate`](../papers/relay-2026-12-26/Inside-R233/Record.lean#L128) | — | — |
| [`Record233.paired_readings`](../papers/relay-2026-12-26/Inside-R233/Record.lean#L139) | — | — |
| [`Record233.chord`](../papers/relay-2026-12-26/Inside-R233/Record.lean#L144) | — | — |
| [`Record233.gap_control`](../papers/relay-2026-12-26/Inside-R233/Record.lean#L156) | — | — |
| [`Record233.density_separation`](../papers/relay-2026-12-26/Inside-R233/Record.lean#L194) | — | — |
| [`Record233.scales`](../papers/relay-2026-12-26/Inside-R233/Record.lean#L219) | — | — |
| [`Record233.inventory`](../papers/relay-2026-12-26/Inside-R233/Record.lean#L240) | — | — |
| [`Record233.pressure_directions`](../papers/relay-2026-12-26/Inside-R233/Record.lean#L250) | — | — |

## Inside-R234.Record

[Open `papers/relay-2026-12-26/Inside-R234/Record.lean`](../papers/relay-2026-12-26/Inside-R234/Record.lean) · 172 lines · [Study](../papers/relay-2026-12-26/Inside-R234/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R234/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record234.common_record`](../papers/relay-2026-12-26/Inside-R234/Record.lean#L17) | — | — |
| [`Record234.half_gap`](../papers/relay-2026-12-26/Inside-R234/Record.lean#L22) | — | — |
| [`Record234.expand`](../papers/relay-2026-12-26/Inside-R234/Record.lean#L36) | — | — |
| [`Record234.scaling`](../papers/relay-2026-12-26/Inside-R234/Record.lean#L56) | — | — |
| [`Record234.selected_cell`](../papers/relay-2026-12-26/Inside-R234/Record.lean#L70) | — | — |
| [`Record234.obstruction`](../papers/relay-2026-12-26/Inside-R234/Record.lean#L81) | — | — |
| [`Record234.symbol_gain`](../papers/relay-2026-12-26/Inside-R234/Record.lean#L90) | — | — |
| [`Record234.pulse`](../papers/relay-2026-12-26/Inside-R234/Record.lean#L94) | — | — |
| [`Record234.spatial_projection`](../papers/relay-2026-12-26/Inside-R234/Record.lean#L97) | — | — |
| [`Record234.time_average`](../papers/relay-2026-12-26/Inside-R234/Record.lean#L100) | — | — |
| [`Record234.conservation`](../papers/relay-2026-12-26/Inside-R234/Record.lean#L103) | — | — |
| [`Record234.communication`](../papers/relay-2026-12-26/Inside-R234/Record.lean#L113) | — | — |
| [`Record234.ripple_average`](../papers/relay-2026-12-26/Inside-R234/Record.lean#L143) | — | — |
| [`Record234.ripple_floor`](../papers/relay-2026-12-26/Inside-R234/Record.lean#L150) | — | — |

## Inside-R235.Record

[Open `papers/relay-2026-12-26/Inside-R235/Record.lean`](../papers/relay-2026-12-26/Inside-R235/Record.lean) · 178 lines · [Study](../papers/relay-2026-12-26/Inside-R235/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R235/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record235.finite_probes`](../papers/relay-2026-12-26/Inside-R235/Record.lean#L19) | Finitely many scalar queries with a uniform positive noise tolerance determine the response on a compact prior to any requested accuracy. | — |
| [`Record235.timing_error`](../papers/relay-2026-12-26/Inside-R235/Record.lean#L63) | — | — |
| [`Record235.timing_resolution`](../papers/relay-2026-12-26/Inside-R235/Record.lean#L68) | — | — |
| [`Record235.half_gap`](../papers/relay-2026-12-26/Inside-R235/Record.lean#L72) | — | — |
| [`Record235.recover_time_space`](../papers/relay-2026-12-26/Inside-R235/Record.lean#L81) | — | — |
| [`Record235.recover_space`](../papers/relay-2026-12-26/Inside-R235/Record.lean#L87) | — | — |
| [`Record235.recover_cross`](../papers/relay-2026-12-26/Inside-R235/Record.lean#L93) | — | — |
| [`Record235.recover_spatial_gradient`](../papers/relay-2026-12-26/Inside-R235/Record.lean#L100) | — | — |
| [`Record235.displaced_reading`](../papers/relay-2026-12-26/Inside-R235/Record.lean#L103) | — | — |
| [`Record235.product_estimate`](../papers/relay-2026-12-26/Inside-R235/Record.lean#L107) | — | — |
| [`Record235.rotation_det`](../papers/relay-2026-12-26/Inside-R235/Record.lean#L114) | — | — |
| [`Record235.wave_density`](../papers/relay-2026-12-26/Inside-R235/Record.lean#L118) | — | — |
| [`Record235.energy_split`](../papers/relay-2026-12-26/Inside-R235/Record.lean#L120) | — | — |
| [`Record235.balanced`](../papers/relay-2026-12-26/Inside-R235/Record.lean#L123) | — | — |
| [`Record235.share`](../papers/relay-2026-12-26/Inside-R235/Record.lean#L126) | — | — |
| [`Record235.common_loss`](../papers/relay-2026-12-26/Inside-R235/Record.lean#L131) | — | — |
| [`Record235.binary_variance`](../papers/relay-2026-12-26/Inside-R235/Record.lean#L134) | — | — |
| [`Record235.residual_centering`](../papers/relay-2026-12-26/Inside-R235/Record.lean#L137) | — | — |
| [`Record235.cell_resource`](../papers/relay-2026-12-26/Inside-R235/Record.lean#L145) | — | — |
| [`Record235.lost_signal`](../papers/relay-2026-12-26/Inside-R235/Record.lean#L153) | — | — |

## Inside-R236.Record

[Open `papers/relay-2026-12-26/Inside-R236/Record.lean`](../papers/relay-2026-12-26/Inside-R236/Record.lean) · 196 lines · [Study](../papers/relay-2026-12-26/Inside-R236/README.md) · [Compiler report](../papers/relay-2026-12-26/Inside-R236/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record236.lapse_constraint`](../papers/relay-2026-12-26/Inside-R236/Record.lean#L17) | — | — |
| [`Record236.log_rate`](../papers/relay-2026-12-26/Inside-R236/Record.lean#L26) | — | — |
| [`Record236.stiff_positive`](../papers/relay-2026-12-26/Inside-R236/Record.lean#L33) | — | — |
| [`Record236.quantum_of_action`](../papers/relay-2026-12-26/Inside-R236/Record.lean#L37) | — | — |
| [`Record236.scaled_commutator`](../papers/relay-2026-12-26/Inside-R236/Record.lean#L40) | — | — |
| [`Record236.overlap_integral`](../papers/relay-2026-12-26/Inside-R236/Record.lean#L45) | — | — |
| [`Record236.resource`](../papers/relay-2026-12-26/Inside-R236/Record.lean#L64) | — | — |
| [`Record236.passive_resource`](../papers/relay-2026-12-26/Inside-R236/Record.lean#L75) | — | — |
| [`Record236.joint_bound`](../papers/relay-2026-12-26/Inside-R236/Record.lean#L85) | — | — |
| [`Record236.wrong_port`](../papers/relay-2026-12-26/Inside-R236/Record.lean#L90) | — | — |
| [`Record236.conditioning`](../papers/relay-2026-12-26/Inside-R236/Record.lean#L103) | — | — |
| [`Record236.signature`](../papers/relay-2026-12-26/Inside-R236/Record.lean#L114) | — | — |
| [`Record236.oscillation`](../papers/relay-2026-12-26/Inside-R236/Record.lean#L117) | — | — |
| [`Record236.volume_cost`](../papers/relay-2026-12-26/Inside-R236/Record.lean#L123) | — | — |
| [`Record236.two_cycles`](../papers/relay-2026-12-26/Inside-R236/Record.lean#L131) | — | — |
| [`Record236.faithful_return`](../papers/relay-2026-12-26/Inside-R236/Record.lean#L135) | — | — |
| [`Record236.frequency_budget`](../papers/relay-2026-12-26/Inside-R236/Record.lean#L140) | — | — |
| [`Record236.residual_budget`](../papers/relay-2026-12-26/Inside-R236/Record.lean#L152) | — | — |
| [`Record236.selected_gate`](../papers/relay-2026-12-26/Inside-R236/Record.lean#L166) | — | — |
| [`Record236.detector_demo`](../papers/relay-2026-12-26/Inside-R236/Record.lean#L170) | — | — |
