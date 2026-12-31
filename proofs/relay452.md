# R452–R500 · Records, references and feedback

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../papers/relay-2026-12-31/)

R452–R469 study the cost of a record and what can escape a finite test. R470–R489 ask what survives missing clock readings and hidden interactions. R490–R498 examine conservation and the cost of returning a reference. R499 and R500 ask how much a report received after a decision can help on later trials. The Lean declarations cover specific implications under their own hypotheses.

[Reading guide](../papers/relay-2026-12-31/README.md) · [Reproduction](../papers/relay-2026-12-31/CHECKS.md) · [File index](../registry/studies-R412-R500.json) · [Earlier studies](relay412.md)

## Guides and checks

These 49 studies contribute **1,201 named declarations in 116 Lean files**. The index compares source declarations, print lists and saved axiom reports against the study inventory. Rebuilding this directory does not compile Lean. Follow the reproduction guide to run the compiler.

For R500, start with the [feedback theorem](../papers/relay-2026-12-31/Draft-R500/Feedback.md) and its [formal scope](../papers/relay-2026-12-31/Draft-R500/Kernels.md). The control argument and physical construction remain written proofs. The two Lean files check ten component statements.

| Study | Overview | Lean results | Checks |
|---|---|---:|---|
| [R452](../papers/relay-2026-12-31/Draft-R452/README.md) | [A source, a detector and a second witness](../papers/relay-2026-12-31/Where-we-stand-R452.md) | 12 | [Replay](../papers/relay-2026-12-31/R452-replay.txt) |
| [R453](../papers/relay-2026-12-31/Draft-R453/README.md) | [The memory cost of a quantum noise law](../papers/relay-2026-12-31/Where-we-stand-R453.md) | 7 | [Replay](../papers/relay-2026-12-31/R453-replay.txt) |
| [R454](../papers/relay-2026-12-31/Draft-R454/README.md) | [What a finite quantum source must supply through one contact](../papers/relay-2026-12-31/Where-we-stand-R454.md) | 12 | [Replay](../papers/relay-2026-12-31/R454-replay.txt) |
| [R455](../papers/relay-2026-12-31/Draft-R455/README.md) | [The energy behind a directional noise law](../papers/relay-2026-12-31/Where-we-stand-R455.md) | 14 | [Replay](../papers/relay-2026-12-31/R455-replay.txt) |
| [R456](../papers/relay-2026-12-31/Draft-R456/README.md) | [The energy cost of a local record](../papers/relay-2026-12-31/Where-we-stand-R456.md) | 19 | [Replay](../papers/relay-2026-12-31/R456-replay.txt) |
| [R457](../papers/relay-2026-12-31/Draft-R457/README.md) | [How much memory must be close enough to use?](../papers/relay-2026-12-31/Where-we-stand-R457.md) | 26 | [Replay](../papers/relay-2026-12-31/R457-replay.txt) |
| [R458](../papers/relay-2026-12-31/Draft-R458/README.md) | [How many inputs must reach beyond a fixed neighbourhood?](../papers/relay-2026-12-31/Where-we-stand-R458.md) | 19 | [Replay](../papers/relay-2026-12-31/R458-replay.txt) |
| [R459](../papers/relay-2026-12-31/Draft-R459/README.md) | [What can one observer learn about its neighbours?](../papers/relay-2026-12-31/Where-we-stand-R459.md) | 20 | [Replay](../papers/relay-2026-12-31/R459-replay.txt) |
| [R460](../papers/relay-2026-12-31/Draft-R460/README.md) | [What can an observer learn from exchanging two systems?](../papers/relay-2026-12-31/Where-we-stand-R460.md) | 25 | [Replay](../papers/relay-2026-12-31/R460-replay.txt) |
| [R461](../papers/relay-2026-12-31/Draft-R461/README.md) | [How far can a finite observer trust repeated observations?](../papers/relay-2026-12-31/Where-we-stand-R461.md) | 26 | [Replay](../papers/relay-2026-12-31/R461-replay.txt) |
| [R462](../papers/relay-2026-12-31/Draft-R462/README.md) | [What if the clock only rings?](../papers/relay-2026-12-31/Where-we-stand-R462.md) | 30 | [Replay](../papers/relay-2026-12-31/R462-replay.txt) |
| [R463](../papers/relay-2026-12-31/Draft-R463/README.md) | [How long can a quantum clock keep a stop?](../papers/relay-2026-12-31/Where-we-stand-R463.md) | 16 | [Replay](../papers/relay-2026-12-31/R463-replay.txt) |
| [R464](../papers/relay-2026-12-31/Draft-R464/README.md) | [One cone, two short-wave tests](../papers/relay-2026-12-31/Where-we-stand-R464.md) | 20 | [Replay](../papers/relay-2026-12-31/R464-replay.txt) |
| [R465](../papers/relay-2026-12-31/Draft-R465/README.md) | [How far can a small room see?](../papers/relay-2026-12-31/Where-we-stand-R465.md) | 20 | [Replay](../papers/relay-2026-12-31/R465-replay.txt) |
| [R466](../papers/relay-2026-12-31/Draft-R466/README.md) | [When does the observer have enough evidence?](../papers/relay-2026-12-31/Where-we-stand-R466.md) | 21 | [Replay](../papers/relay-2026-12-31/R466-replay.txt) |
| [R467](../papers/relay-2026-12-31/Draft-R467/README.md) | [The same waves at long distances](../papers/relay-2026-12-31/Where-we-stand-R467.md) | 7 | [Replay](../papers/relay-2026-12-31/R467-replay.txt) |
| [R468](../papers/relay-2026-12-31/Draft-R468/README.md) | [Which observations can establish global handedness?](../papers/relay-2026-12-31/Where-we-stand-R468.md) | 22 | [Replay](../papers/relay-2026-12-31/R468-replay.txt) |
| [R469](../papers/relay-2026-12-31/Draft-R469/README.md) | [Can unseen arrivals change the answer?](../papers/relay-2026-12-31/Where-we-stand-R469.md) | 26 | [Replay](../papers/relay-2026-12-31/R469-replay.txt) |
| [R470](../papers/relay-2026-12-31/Draft-R470/README.md) | [Which directions can an observer recover from returns?](../papers/relay-2026-12-31/Where-we-stand-R470.md) | 62 | [Replay](../papers/relay-2026-12-31/R470-replay.txt) |
| [R471](../papers/relay-2026-12-31/Draft-R471/README.md) | [What can two quiet detectors force?](../papers/relay-2026-12-31/Where-we-stand-R471.md) | 30 | [Replay](../papers/relay-2026-12-31/R471-replay.txt) |
| [R472](../papers/relay-2026-12-31/Draft-R472/README.md) | [What changes on the second visit?](../papers/relay-2026-12-31/Where-we-stand-R472.md) | 32 | [Replay](../papers/relay-2026-12-31/R472-replay.txt) |
| [R473](../papers/relay-2026-12-31/Draft-R473/README.md) | [What can a finite reader establish about a whole field?](../papers/relay-2026-12-31/Where-we-stand-R473.md) | 29 | [Replay](../papers/relay-2026-12-31/R473-replay.txt) |
| [R474](../papers/relay-2026-12-31/Draft-R474/README.md) | [A mark in the field](../papers/relay-2026-12-31/Where-we-stand-R474.md) | 30 | [Replay](../papers/relay-2026-12-31/R474-replay.txt) |
| [R475](../papers/relay-2026-12-31/Draft-R475/README.md) | [What survives a return?](../papers/relay-2026-12-31/Where-we-stand-R475.md) | 28 | [Replay](../papers/relay-2026-12-31/R475-replay.txt) |
| [R476](../papers/relay-2026-12-31/Draft-R476/README.md) | [How a finite system reads its own record](../papers/relay-2026-12-31/Where-we-stand-R476.md) | 37 | [Replay](../papers/relay-2026-12-31/R476-replay.txt) |
| [R477](../papers/relay-2026-12-31/Draft-R477/README.md) | [Two signs and a missing clock](../papers/relay-2026-12-31/Where-we-stand-R477.md) | 24 | [Replay](../papers/relay-2026-12-31/R477-replay.txt) |
| [R478](../papers/relay-2026-12-31/Draft-R478/README.md) | [What the clocks leave behind](../papers/relay-2026-12-31/Where-we-stand-R478.md) | 38 | [Replay](../papers/relay-2026-12-31/R478-replay.txt) |
| [R479](../papers/relay-2026-12-31/Draft-R479/README.md) | [Joint recovery without scheduled delays](../papers/relay-2026-12-31/Where-we-stand-R479.md) | 71 | [Replay](../papers/relay-2026-12-31/R479-replay.txt) |
| [R480](../papers/relay-2026-12-31/Draft-R480/README.md) | [What survives a missing clock?](../papers/relay-2026-12-31/Where-we-stand-R480.md) | 115 | [Replay](../papers/relay-2026-12-31/R480-replay.txt) |
| [R481](../papers/relay-2026-12-31/Draft-R481/README.md) | [The six-step return](../papers/relay-2026-12-31/Where-we-stand-R481.md) | 43 | [Replay](../papers/relay-2026-12-31/R481-replay.txt) |
| [R482](../papers/relay-2026-12-31/Draft-R482/README.md) | [When the measuring apparatus moves too](../papers/relay-2026-12-31/Where-we-stand-R482.md) | 58 | [Replay](../papers/relay-2026-12-31/R482-replay.txt) |
| [R483](../papers/relay-2026-12-31/Draft-R483/README.md) | [Can separated observers establish a common reading?](../papers/relay-2026-12-31/Where-we-stand-R483.md) | 42 | [Replay](../papers/relay-2026-12-31/R483-replay.txt) · [Scope](../papers/relay-2026-12-31/Draft-R483/Kernels.md) |
| [R484](../papers/relay-2026-12-31/Draft-R484/README.md) | [What survives every journey?](../papers/relay-2026-12-31/Where-we-stand-R484.md) | 24 | [Replay](../papers/relay-2026-12-31/R484-replay.txt) · [Scope](../papers/relay-2026-12-31/Draft-R484/Kernels.md) |
| [R485](../papers/relay-2026-12-31/Draft-R485/README.md) | [Does the box keep a record?](../papers/relay-2026-12-31/Where-we-stand-R485.md) | 28 | [Replay](../papers/relay-2026-12-31/R485-replay.txt) · [Scope](../papers/relay-2026-12-31/Draft-R485/Kernels.md) |
| [R486](../papers/relay-2026-12-31/Draft-R486/README.md) | [Reading an unseen clock](../papers/relay-2026-12-31/Where-we-stand-R486.md) | 20 | [Replay](../papers/relay-2026-12-31/R486-replay.txt) · [Scope](../papers/relay-2026-12-31/Draft-R486/Kernels.md) |
| [R487](../papers/relay-2026-12-31/Draft-R487/README.md) | [Three readings and the cost of a clock](../papers/relay-2026-12-31/Where-we-stand-R487.md) | 17 | [Replay](../papers/relay-2026-12-31/R487-replay.txt) · [Scope](../papers/relay-2026-12-31/Draft-R487/Kernels.md) |
| [R488](../papers/relay-2026-12-31/Draft-R488/README.md) | [A finite clock shared between signals](../papers/relay-2026-12-31/Where-we-stand-R488.md) | 15 | [Replay](../papers/relay-2026-12-31/R488-replay.txt) · [Scope](../papers/relay-2026-12-31/Draft-R488/Kernels.md) |
| [R489](../papers/relay-2026-12-31/Draft-R489/README.md) | [How stable can a correct answer be?](../papers/relay-2026-12-31/Where-we-stand-R489.md) | 8 | [Replay](../papers/relay-2026-12-31/R489-replay.txt) · [Scope](../papers/relay-2026-12-31/Draft-R489/Kernels.md) |
| [R490](../papers/relay-2026-12-31/Draft-R490/README.md) | [What if the reader has to obey the clock’s laws?](../papers/relay-2026-12-31/Where-we-stand-R490.md) | 7 | [Replay](../papers/relay-2026-12-31/R490-replay.txt) · [Scope](../papers/relay-2026-12-31/Draft-R490/Kernels.md) |
| [R491](../papers/relay-2026-12-31/Draft-R491/README.md) | [Which observations survive giving the reference back?](../papers/relay-2026-12-31/Where-we-stand-R491.md) | 10 | [Replay](../papers/relay-2026-12-31/R491-replay.txt) · [Scope](../papers/relay-2026-12-31/Draft-R491/Kernels.md) |
| [R492](../papers/relay-2026-12-31/Draft-R492/README.md) | [Reading a clock without using it up](../papers/relay-2026-12-31/Where-we-stand-R492.md) | 9 | [Replay](../papers/relay-2026-12-31/R492-replay.txt) · [Scope](../papers/relay-2026-12-31/Draft-R492/Kernels.md) |
| [R493](../papers/relay-2026-12-31/Draft-R493/README.md) | [What an honest return costs](../papers/relay-2026-12-31/Where-we-stand-R493.md) | 8 | [Replay](../papers/relay-2026-12-31/R493-replay.txt) · [Scope](../papers/relay-2026-12-31/Draft-R493/Kernels.md) |
| [R494](../papers/relay-2026-12-31/Draft-R494/README.md) | [How long can one qubit help?](../papers/relay-2026-12-31/Where-we-stand-R494.md) | 10 | [Replay](../papers/relay-2026-12-31/R494-replay.txt) · [Scope](../papers/relay-2026-12-31/Draft-R494/Kernels.md) |
| [R495](../papers/relay-2026-12-31/Draft-R495/README.md) | [One bit after the guess](../papers/relay-2026-12-31/Where-we-stand-R495.md) | 10 | [Replay](../papers/relay-2026-12-31/R495-replay.txt) · [Scope](../papers/relay-2026-12-31/Draft-R495/Kernels.md) |
| [R496](../papers/relay-2026-12-31/Draft-R496/README.md) | [How much coherence can a nearly returned reference lend?](../papers/relay-2026-12-31/Where-we-stand-R496.md) | 10 | [Replay](../papers/relay-2026-12-31/R496-replay.txt) · [Scope](../papers/relay-2026-12-31/Draft-R496/Kernels.md) |
| [R497](../papers/relay-2026-12-31/Draft-R497/README.md) | [How nearly can a reader give back its reference?](../papers/relay-2026-12-31/Where-we-stand-R497.md) | 12 | [Replay](../papers/relay-2026-12-31/R497-replay.txt) · [Scope](../papers/relay-2026-12-31/Draft-R497/Kernels.md) |
| [R498](../papers/relay-2026-12-31/Draft-R498/README.md) | [How little can a three-level signal disturb a reference?](../papers/relay-2026-12-31/Where-we-stand-R498.md) | 12 | [Replay](../papers/relay-2026-12-31/R498-replay.txt) · [Scope](../papers/relay-2026-12-31/Draft-R498/Kernels.md) |
| [R499](../papers/relay-2026-12-31/Draft-R499/README.md) | [Can occasional corrections sustain an observer?](../papers/relay-2026-12-31/Where-we-stand-R499.md) | 10 | [Replay](../papers/relay-2026-12-31/R499-replay.txt) · [Scope](../papers/relay-2026-12-31/Draft-R499/Kernels.md) |
| [R500](../papers/relay-2026-12-31/Draft-R500/README.md) | [The value of feedback](../papers/relay-2026-12-31/Where-we-stand-R500.md) | 10 | [Replay](../papers/relay-2026-12-31/R500-replay.txt) · [Scope](../papers/relay-2026-12-31/Draft-R500/Kernels.md) |

## Lean sources

| Module | Purpose | Named results |
| --- | --- | ---: |
| [Draft-R452.Source](#draft-r452source) | A source, a detector and a second witness | 12 |
| [Draft-R453.Rate](#draft-r453rate) | The memory cost of a quantum noise law | 7 |
| [Draft-R454.Local](#draft-r454local) | What a finite quantum source must supply through one contact | 12 |
| [Draft-R455.Fuel](#draft-r455fuel) | The energy behind a directional noise law | 14 |
| [Draft-R456.Edge](#draft-r456edge) | The energy cost of a local record | 19 |
| [Draft-R457.Speed](#draft-r457speed) | R457 · How much memory must be close enough to use? | 26 |
| [Draft-R458.Reach](#draft-r458reach) | R458 · How many inputs must reach beyond a fixed neighbourhood? | 19 |
| [Draft-R459.Price](#draft-r459price) | What can one observer learn about its neighbours? | 20 |
| [Draft-R460.Exchange](#draft-r460exchange) | What can an observer learn from exchanging two systems? | 25 |
| [Draft-R461.Shared](#draft-r461shared) | R461 · How far can a finite observer trust repeated observations? | 26 |
| [Draft-R462.Motion](#draft-r462motion) | R462 · What if the clock only rings? | 30 |
| [Draft-R463.Capacity](#draft-r463capacity) | How long can a quantum clock keep a stop? | 16 |
| [Draft-R464.Erasure](#draft-r464erasure) | One cone, two short-wave tests | 20 |
| [Draft-R465.Propagation](#draft-r465propagation) | How far can a small room see? | 20 |
| [Draft-R466.Census](#draft-r466census) | R466 · When does the observer have enough evidence? | 21 |
| [Draft-R467.Rigidity](#draft-r467rigidity) | R467 · The same waves at long distances | 7 |
| [Draft-R468.Twist](#draft-r468twist) | R468 · Which observations can establish global handedness? | 22 |
| [Draft-R469.Landing](#draft-r469landing) | R469 · Can unseen arrivals change the answer? | 26 |
| [Draft-R470.Records](#draft-r470records) | R470 · Which directions can an observer recover from returns? | 18 |
| [Draft-R470.Room](#draft-r470room) | R470 · Which directions can an observer recover from returns? | 26 |
| [Draft-R470.Selection](#draft-r470selection) | R470 · Which directions can an observer recover from returns? | 18 |
| [Draft-R471.Noise](#draft-r471noise) | R471 · What can two quiet detectors force? | 30 |
| [Draft-R472.Motion](#draft-r472motion) | What changes on the second visit? | 19 |
| [Draft-R472.Visits](#draft-r472visits) | What changes on the second visit? | 13 |
| [Draft-R473.Profile](#draft-r473profile) | What can a finite reader establish about a whole field? | 14 |
| [Draft-R473.Reach](#draft-r473reach) | What can a finite reader establish about a whole field? | 15 |
| [Draft-R474.Memory](#draft-r474memory) | A mark in the field | 14 |
| [Draft-R474.Mirror](#draft-r474mirror) | A mark in the field | 16 |
| [Draft-R475.Relation](#draft-r475relation) | What survives a return? | 18 |
| [Draft-R475.Repeat](#draft-r475repeat) | What survives a return? | 10 |
| [Draft-R476.Charge](#draft-r476charge) | R476 · How a finite system reads its own record | 16 |
| [Draft-R476.Pointer](#draft-r476pointer) | R476 · How a finite system reads its own record | 13 |
| [Draft-R476.Schedule](#draft-r476schedule) | R476 · How a finite system reads its own record | 8 |
| [Draft-R477.Static](#draft-r477static) | R477 · Two signs and a missing clock | 14 |
| [Draft-R477.Time](#draft-r477time) | R477 · Two signs and a missing clock | 10 |
| [Draft-R478.Rates](#draft-r478rates) | R478 · What the clocks leave behind | 10 |
| [Draft-R478.Recovery](#draft-r478recovery) | R478 · What the clocks leave behind | 8 |
| [Draft-R478.Shared](#draft-r478shared) | R478 · What the clocks leave behind | 11 |
| [Draft-R478.Window](#draft-r478window) | R478 · What the clocks leave behind | 9 |
| [Draft-R479.Cost](#draft-r479cost) | R479 · Joint recovery without scheduled delays | 25 |
| [Draft-R479.Joint](#draft-r479joint) | R479 · Joint recovery without scheduled delays | 9 |
| [Draft-R479.Profile](#draft-r479profile) | R479 · Joint recovery without scheduled delays | 18 |
| [Draft-R479.Vote](#draft-r479vote) | R479 · Joint recovery without scheduled delays | 19 |
| [Draft-R480.Cut](#draft-r480cut) | R480 · What survives a missing clock? | 28 |
| [Draft-R480.Dimension](#draft-r480dimension) | R480 · What survives a missing clock? | 7 |
| [Draft-R480.Finite](#draft-r480finite) | R480 · What survives a missing clock? | 7 |
| [Draft-R480.Flag](#draft-r480flag) | R480 · What survives a missing clock? | 29 |
| [Draft-R480.Invariant](#draft-r480invariant) | R480 · What survives a missing clock? | 14 |
| [Draft-R480.Relation](#draft-r480relation) | R480 · What survives a missing clock? | 9 |
| [Draft-R480.Restore](#draft-r480restore) | R480 · What survives a missing clock? | 12 |
| [Draft-R480.Turn](#draft-r480turn) | R480 · What survives a missing clock? | 9 |
| [Draft-R481.Balance](#draft-r481balance) | R481 · The six-step return | 10 |
| [Draft-R481.Capacity](#draft-r481capacity) | R481 · The six-step return | 7 |
| [Draft-R481.Cycle](#draft-r481cycle) | R481 · The six-step return | 9 |
| [Draft-R481.Exchange](#draft-r481exchange) | R481 · The six-step return | 5 |
| [Draft-R481.Return](#draft-r481return) | R481 · The six-step return | 12 |
| [Draft-R482.Bridge](#draft-r482bridge) | R482 · When the measuring apparatus moves too | 11 |
| [Draft-R482.Fast](#draft-r482fast) | R482 · When the measuring apparatus moves too | 7 |
| [Draft-R482.Five](#draft-r482five) | R482 · When the measuring apparatus moves too | 8 |
| [Draft-R482.Limit](#draft-r482limit) | R482 · When the measuring apparatus moves too | 9 |
| [Draft-R482.Moving](#draft-r482moving) | R482 · When the measuring apparatus moves too | 7 |
| [Draft-R482.Parity](#draft-r482parity) | R482 · When the measuring apparatus moves too | 7 |
| [Draft-R482.Wire](#draft-r482wire) | R482 · When the measuring apparatus moves too | 9 |
| [Draft-R483.Gap](#draft-r483gap) | R483 · Can separated observers establish a common reading? | 6 |
| [Draft-R483.Marks](#draft-r483marks) | R483 · Can separated observers establish a common reading? | 5 |
| [Draft-R483.Order](#draft-r483order) | R483 · Can separated observers establish a common reading? | 7 |
| [Draft-R483.Relay](#draft-r483relay) | R483 · Can separated observers establish a common reading? | 6 |
| [Draft-R483.Scale](#draft-r483scale) | R483 · Can separated observers establish a common reading? | 11 |
| [Draft-R483.Switch](#draft-r483switch) | R483 · Can separated observers establish a common reading? | 7 |
| [Draft-R484.Barrier](#draft-r484barrier) | R484 · What survives every journey? | 5 |
| [Draft-R484.Filter](#draft-r484filter) | R484 · What survives every journey? | 3 |
| [Draft-R484.Gate](#draft-r484gate) | R484 · What survives every journey? | 8 |
| [Draft-R484.Label](#draft-r484label) | R484 · What survives every journey? | 4 |
| [Draft-R484.Ledger](#draft-r484ledger) | R484 · What survives every journey? | 4 |
| [Draft-R485.Alarm](#draft-r485alarm) | R485 · Does the box keep a record? | 3 |
| [Draft-R485.Defect](#draft-r485defect) | R485 · Does the box keep a record? | 7 |
| [Draft-R485.LawSign](#draft-r485lawsign) | R485 · Does the box keep a record? | 3 |
| [Draft-R485.Mirror](#draft-r485mirror) | R485 · Does the box keep a record? | 4 |
| [Draft-R485.Pairing](#draft-r485pairing) | R485 · Does the box keep a record? | 3 |
| [Draft-R485.Span](#draft-r485span) | R485 · Does the box keep a record? | 8 |
| [Draft-R486.Lift](#draft-r486lift) | R486 · Reading an unseen clock | 6 |
| [Draft-R486.Silent](#draft-r486silent) | R486 · Reading an unseen clock | 4 |
| [Draft-R486.Turn](#draft-r486turn) | R486 · Reading an unseen clock | 4 |
| [Draft-R486.Witness](#draft-r486witness) | R486 · Reading an unseen clock | 6 |
| [Draft-R487.Forecast](#draft-r487forecast) | R487 · Three readings and the cost of a clock | 7 |
| [Draft-R487.Pairs](#draft-r487pairs) | R487 · Three readings and the cost of a clock | 3 |
| [Draft-R487.Resource](#draft-r487resource) | R487 · Three readings and the cost of a clock | 3 |
| [Draft-R487.Stable](#draft-r487stable) | R487 · Three readings and the cost of a clock | 4 |
| [Draft-R488.Budget](#draft-r488budget) | R488 · A finite clock shared between signals | 4 |
| [Draft-R488.Line](#draft-r488line) | R488 · A finite clock shared between signals | 2 |
| [Draft-R488.Panel](#draft-r488panel) | R488 · A finite clock shared between signals | 3 |
| [Draft-R488.Speed](#draft-r488speed) | R488 · A finite clock shared between signals | 6 |
| [Draft-R489.Readout](#draft-r489readout) | How stable can a correct answer be? | 4 |
| [Draft-R489.Transfer](#draft-r489transfer) | How stable can a correct answer be? | 4 |
| [Draft-R490.Loss](#draft-r490loss) | What if the reader has to obey the clock’s laws? | 4 |
| [Draft-R490.Moment](#draft-r490moment) | What if the reader has to obey the clock’s laws? | 3 |
| [Draft-R491.Cancel](#draft-r491cancel) | Which observations survive giving the reference back? | 2 |
| [Draft-R491.Lock](#draft-r491lock) | Which observations survive giving the reference back? | 3 |
| [Draft-R491.Station](#draft-r491station) | Which observations survive giving the reference back? | 5 |
| [Draft-R492.Frame](#draft-r492frame) | Reading a clock without using it up | 5 |
| [Draft-R492.Tail](#draft-r492tail) | Reading a clock without using it up | 4 |
| [Draft-R493.Curve](#draft-r493curve) | What an honest return costs | 8 |
| [Draft-R494.Account](#draft-r494account) | How long can one qubit help? | 6 |
| [Draft-R494.Growth](#draft-r494growth) | How long can one qubit help? | 4 |
| [Draft-R495.Bellman](#draft-r495bellman) | One bit after the guess | 4 |
| [Draft-R495.Sample](#draft-r495sample) | One bit after the guess | 6 |
| [Draft-R496.Degree](#draft-r496degree) | How much coherence can a nearly returned reference lend? | 5 |
| [Draft-R496.Rate](#draft-r496rate) | How much coherence can a nearly returned reference lend? | 5 |
| [Draft-R497.Cut](#draft-r497cut) | How nearly can a reader give back its reference? | 6 |
| [Draft-R497.Rate](#draft-r497rate) | How nearly can a reader give back its reference? | 6 |
| [Draft-R498.Buffer](#draft-r498buffer) | How little can a three-level signal disturb a reference? | 8 |
| [Draft-R498.Drift](#draft-r498drift) | How little can a three-level signal disturb a reference? | 4 |
| [Draft-R499.Loss](#draft-r499loss) | Can occasional corrections sustain an observer? | 4 |
| [Draft-R499.Posterior](#draft-r499posterior) | Can occasional corrections sustain an observer? | 6 |
| [Draft-R500.Cycles](#draft-r500cycles) | The value of feedback | 5 |
| [Draft-R500.Quality](#draft-r500quality) | The value of feedback | 5 |

## Draft-R452.Source

[Open `papers/relay-2026-12-31/Draft-R452/Source.lean`](../papers/relay-2026-12-31/Draft-R452/Source.lean) · 177 lines · [Study](../papers/relay-2026-12-31/Draft-R452/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R452/Source-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Source452.layerProduct`](../papers/relay-2026-12-31/Draft-R452/Source.lean#L12) | — | — |
| [`Source452.rankLoss`](../papers/relay-2026-12-31/Draft-R452/Source.lean#L23) | — | — |
| [`Source452.finiteWitness`](../papers/relay-2026-12-31/Draft-R452/Source.lean#L32) | — | — |
| [`Source452.replaceFactors`](../papers/relay-2026-12-31/Draft-R452/Source.lean#L47) | — | — |
| [`Source452.firstAlarm`](../papers/relay-2026-12-31/Draft-R452/Source.lean#L61) | — | — |
| [`Source452.zeno`](../papers/relay-2026-12-31/Draft-R452/Source.lean#L70) | — | — |
| [`Source452.requiredTail`](../papers/relay-2026-12-31/Draft-R452/Source.lean#L78) | — | — |
| [`Source452.bandwidth`](../papers/relay-2026-12-31/Draft-R452/Source.lean#L85) | — | — |
| [`Source452.boundaryCost`](../papers/relay-2026-12-31/Draft-R452/Source.lean#L97) | — | — |
| [`Source452.collapseBudget`](../papers/relay-2026-12-31/Draft-R452/Source.lean#L109) | — | — |
| [`Source452.markedBound`](../papers/relay-2026-12-31/Draft-R452/Source.lean#L116) | — | — |
| [`Source452.rateMinimum`](../papers/relay-2026-12-31/Draft-R452/Source.lean#L151) | — | — |

## Draft-R453.Rate

[Open `papers/relay-2026-12-31/Draft-R453/Rate.lean`](../papers/relay-2026-12-31/Draft-R453/Rate.lean) · 82 lines · [Study](../papers/relay-2026-12-31/Draft-R453/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R453/Rate-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Rate453.centeredMax`](../papers/relay-2026-12-31/Draft-R453/Rate.lean#L13) | — | — |
| [`Rate453.uniqueShift`](../papers/relay-2026-12-31/Draft-R453/Rate.lean#L26) | — | — |
| [`Rate453.secondMoment`](../papers/relay-2026-12-31/Draft-R453/Rate.lean#L32) | — | — |
| [`Rate453.covariance`](../papers/relay-2026-12-31/Draft-R453/Rate.lean#L42) | — | — |
| [`Rate453.commonPart`](../papers/relay-2026-12-31/Draft-R453/Rate.lean#L50) | — | — |
| [`Rate453.pathLoss`](../papers/relay-2026-12-31/Draft-R453/Rate.lean#L59) | — | — |
| [`Rate453.integratedLoss`](../papers/relay-2026-12-31/Draft-R453/Rate.lean#L68) | — | — |

## Draft-R454.Local

[Open `papers/relay-2026-12-31/Draft-R454/Local.lean`](../papers/relay-2026-12-31/Draft-R454/Local.lean) · 155 lines · [Study](../papers/relay-2026-12-31/Draft-R454/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R454/Local-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Local454.sameInfimum`](../papers/relay-2026-12-31/Draft-R454/Local.lean#L14) | — | — |
| [`Local454.scanBound`](../papers/relay-2026-12-31/Draft-R454/Local.lean#L30) | — | — |
| [`Local454.localDichotomy`](../papers/relay-2026-12-31/Draft-R454/Local.lean#L47) | — | — |
| [`Local454.midpoint`](../papers/relay-2026-12-31/Draft-R454/Local.lean#L56) | — | — |
| [`Local454.widthCost`](../papers/relay-2026-12-31/Draft-R454/Local.lean#L62) | — | — |
| [`Local454.pairBudget`](../papers/relay-2026-12-31/Draft-R454/Local.lean#L71) | — | — |
| [`Local454.reflectedPair`](../papers/relay-2026-12-31/Draft-R454/Local.lean#L79) | — | — |
| [`Local454.centredScan`](../papers/relay-2026-12-31/Draft-R454/Local.lean#L86) | — | — |
| [`Local454.crossTerm`](../papers/relay-2026-12-31/Draft-R454/Local.lean#L96) | — | — |
| [`Local454.shiftSum`](../papers/relay-2026-12-31/Draft-R454/Local.lean#L109) | — | — |
| [`Local454.twoDigit`](../papers/relay-2026-12-31/Draft-R454/Local.lean#L119) | — | — |
| [`Local454.digitProduct`](../papers/relay-2026-12-31/Draft-R454/Local.lean#L131) | — | — |

## Draft-R455.Fuel

[Open `papers/relay-2026-12-31/Draft-R455/Fuel.lean`](../papers/relay-2026-12-31/Draft-R455/Fuel.lean) · 131 lines · [Study](../papers/relay-2026-12-31/Draft-R455/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R455/Fuel-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Fuel455.binaryGain`](../papers/relay-2026-12-31/Draft-R455/Fuel.lean#L13) | — | — |
| [`Fuel455.supply`](../papers/relay-2026-12-31/Draft-R455/Fuel.lean#L25) | — | — |
| [`Fuel455.split`](../papers/relay-2026-12-31/Draft-R455/Fuel.lean#L33) | — | — |
| [`Fuel455.active`](../papers/relay-2026-12-31/Draft-R455/Fuel.lean#L37) | — | — |
| [`Fuel455.passive`](../papers/relay-2026-12-31/Draft-R455/Fuel.lean#L41) | — | — |
| [`Fuel455.spread`](../papers/relay-2026-12-31/Draft-R455/Fuel.lean#L46) | — | — |
| [`Fuel455.spreading`](../papers/relay-2026-12-31/Draft-R455/Fuel.lean#L55) | — | — |
| [`Fuel455.decay`](../papers/relay-2026-12-31/Draft-R455/Fuel.lean#L63) | — | — |
| [`Fuel455.telescope`](../papers/relay-2026-12-31/Draft-R455/Fuel.lean#L68) | — | — |
| [`Fuel455.clipped`](../papers/relay-2026-12-31/Draft-R455/Fuel.lean#L78) | — | — |
| [`Fuel455.tailPoint`](../papers/relay-2026-12-31/Draft-R455/Fuel.lean#L83) | — | — |
| [`Fuel455.typical`](../papers/relay-2026-12-31/Draft-R455/Fuel.lean#L89) | — | — |
| [`Fuel455.repeatedUniform`](../papers/relay-2026-12-31/Draft-R455/Fuel.lean#L101) | — | — |
| [`Fuel455.buffer`](../papers/relay-2026-12-31/Draft-R455/Fuel.lean#L107) | — | — |

## Draft-R456.Edge

[Open `papers/relay-2026-12-31/Draft-R456/Edge.lean`](../papers/relay-2026-12-31/Draft-R456/Edge.lean) · 197 lines · [Study](../papers/relay-2026-12-31/Draft-R456/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R456/Edge-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Edge456.cancel`](../papers/relay-2026-12-31/Draft-R456/Edge.lean#L14) | — | — |
| [`Edge456.signMass`](../papers/relay-2026-12-31/Draft-R456/Edge.lean#L19) | — | — |
| [`Edge456.signMarginal`](../papers/relay-2026-12-31/Draft-R456/Edge.lean#L31) | — | — |
| [`Edge456.propagate`](../papers/relay-2026-12-31/Draft-R456/Edge.lean#L40) | — | — |
| [`Edge456.transition`](../papers/relay-2026-12-31/Draft-R456/Edge.lean#L44) | — | — |
| [`Edge456.endpoints`](../papers/relay-2026-12-31/Draft-R456/Edge.lean#L53) | — | — |
| [`Edge456.shortfall`](../papers/relay-2026-12-31/Draft-R456/Edge.lean#L63) | — | — |
| [`Edge456.rareRank`](../papers/relay-2026-12-31/Draft-R456/Edge.lean#L69) | — | — |
| [`Edge456.certificate`](../papers/relay-2026-12-31/Draft-R456/Edge.lean#L77) | — | — |
| [`Edge456.limitingCost`](../papers/relay-2026-12-31/Draft-R456/Edge.lean#L86) | — | — |
| [`Edge456.qubits`](../papers/relay-2026-12-31/Draft-R456/Edge.lean#L96) | — | — |
| [`Edge456.colour`](../papers/relay-2026-12-31/Draft-R456/Edge.lean#L102) | — | — |
| [`Edge456.squareStep`](../papers/relay-2026-12-31/Draft-R456/Edge.lean#L111) | — | — |
| [`Edge456.cellReserve`](../papers/relay-2026-12-31/Draft-R456/Edge.lean#L113) | — | — |
| [`Edge456.signTotal`](../papers/relay-2026-12-31/Draft-R456/Edge.lean#L120) | — | — |
| [`Edge456.signCorrelation`](../papers/relay-2026-12-31/Draft-R456/Edge.lean#L126) | — | — |
| [`Edge456.edgeEntry`](../papers/relay-2026-12-31/Draft-R456/Edge.lean#L135) | — | — |
| [`Edge456.equalShell`](../papers/relay-2026-12-31/Draft-R456/Edge.lean#L140) | — | — |
| [`Edge456.prefixTransport`](../papers/relay-2026-12-31/Draft-R456/Edge.lean#L150) | — | — |

## Draft-R457.Speed

[Open `papers/relay-2026-12-31/Draft-R457/Speed.lean`](../papers/relay-2026-12-31/Draft-R457/Speed.lean) · 222 lines · [Study](../papers/relay-2026-12-31/Draft-R457/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R457/Speed-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Speed457.rankCancel`](../papers/relay-2026-12-31/Draft-R457/Speed.lean#L14) | — | — |
| [`Speed457.unionCap`](../papers/relay-2026-12-31/Draft-R457/Speed.lean#L18) | — | — |
| [`Speed457.cheap`](../papers/relay-2026-12-31/Draft-R457/Speed.lean#L39) | — | — |
| [`Speed457.chooseScale`](../papers/relay-2026-12-31/Draft-R457/Speed.lean#L46) | — | — |
| [`Speed457.zeroScale`](../papers/relay-2026-12-31/Draft-R457/Speed.lean#L56) | — | — |
| [`Speed457.tiltDual`](../papers/relay-2026-12-31/Draft-R457/Speed.lean#L63) | — | — |
| [`Speed457.typeRatio`](../papers/relay-2026-12-31/Draft-R457/Speed.lean#L77) | — | — |
| [`Speed457.hitSeparation`](../papers/relay-2026-12-31/Draft-R457/Speed.lean#L81) | — | — |
| [`Speed457.countTest`](../papers/relay-2026-12-31/Draft-R457/Speed.lean#L91) | — | — |
| [`Speed457.affinity`](../papers/relay-2026-12-31/Draft-R457/Speed.lean#L97) | — | — |
| [`Speed457.offDiag`](../papers/relay-2026-12-31/Draft-R457/Speed.lean#L102) | — | — |
| [`Speed457.bondSquare`](../papers/relay-2026-12-31/Draft-R457/Speed.lean#L108) | — | — |
| [`Speed457.bellTrace`](../papers/relay-2026-12-31/Draft-R457/Speed.lean#L116) | — | — |
| [`Speed457.qubitBound`](../papers/relay-2026-12-31/Draft-R457/Speed.lean#L120) | — | — |
| [`Speed457.swapSlope`](../papers/relay-2026-12-31/Draft-R457/Speed.lean#L124) | — | — |
| [`Speed457.fourPieces`](../papers/relay-2026-12-31/Draft-R457/Speed.lean#L126) | — | — |
| [`Speed457.rowPieces`](../papers/relay-2026-12-31/Draft-R457/Speed.lean#L129) | — | — |
| [`Speed457.colourCost`](../papers/relay-2026-12-31/Draft-R457/Speed.lean#L132) | — | — |
| [`Speed457.tangent`](../papers/relay-2026-12-31/Draft-R457/Speed.lean#L139) | — | — |
| [`Speed457.block0`](../papers/relay-2026-12-31/Draft-R457/Speed.lean#L153) | — | — |
| [`Speed457.block1`](../papers/relay-2026-12-31/Draft-R457/Speed.lean#L159) | — | — |
| [`Speed457.block2`](../papers/relay-2026-12-31/Draft-R457/Speed.lean#L165) | — | — |
| [`Speed457.block3`](../papers/relay-2026-12-31/Draft-R457/Speed.lean#L171) | — | — |
| [`Speed457.block4`](../papers/relay-2026-12-31/Draft-R457/Speed.lean#L177) | — | — |
| [`Speed457.blockMany`](../papers/relay-2026-12-31/Draft-R457/Speed.lean#L183) | — | — |
| [`Speed457.lossCertificate`](../papers/relay-2026-12-31/Draft-R457/Speed.lean#L186) | — | — |

## Draft-R458.Reach

[Open `papers/relay-2026-12-31/Draft-R458/Reach.lean`](../papers/relay-2026-12-31/Draft-R458/Reach.lean) · 239 lines · [Study](../papers/relay-2026-12-31/Draft-R458/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R458/Reach-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Reach458.oneNew`](../papers/relay-2026-12-31/Draft-R458/Reach.lean#L33) | — | — |
| [`Reach458.preserved`](../papers/relay-2026-12-31/Draft-R458/Reach.lean#L50) | — | — |
| [`Reach458.reachable`](../papers/relay-2026-12-31/Draft-R458/Reach.lean#L81) | — | — |
| [`Reach458.nonneg`](../papers/relay-2026-12-31/Draft-R458/Reach.lean#L91) | — | — |
| [`Reach458.stochastic`](../papers/relay-2026-12-31/Draft-R458/Reach.lean#L100) | — | — |
| [`Reach458.overlap`](../papers/relay-2026-12-31/Draft-R458/Reach.lean#L110) | — | — |
| [`Reach458.overlapSize`](../papers/relay-2026-12-31/Draft-R458/Reach.lean#L124) | — | — |
| [`Reach458.filterBudget`](../papers/relay-2026-12-31/Draft-R458/Reach.lean#L137) | — | — |
| [`Reach458.aggregate`](../papers/relay-2026-12-31/Draft-R458/Reach.lean#L146) | — | — |
| [`Reach458.fraction`](../papers/relay-2026-12-31/Draft-R458/Reach.lean#L155) | — | — |
| [`Reach458.fractionAtRate`](../papers/relay-2026-12-31/Draft-R458/Reach.lean#L162) | — | — |
| [`Reach458.spareLabels`](../papers/relay-2026-12-31/Draft-R458/Reach.lean#L170) | — | — |
| [`Reach458.strictSlack`](../papers/relay-2026-12-31/Draft-R458/Reach.lean#L179) | — | — |
| [`Reach458.rareThreshold`](../papers/relay-2026-12-31/Draft-R458/Reach.lean#L183) | — | — |
| [`Reach458.entropyConflict`](../papers/relay-2026-12-31/Draft-R458/Reach.lean#L187) | — | — |
| [`Reach458.gateTest`](../papers/relay-2026-12-31/Draft-R458/Reach.lean#L194) | — | — |
| [`Reach458.idealMiss`](../papers/relay-2026-12-31/Draft-R458/Reach.lean#L205) | — | — |
| [`Reach458.unrestrictedMiss`](../papers/relay-2026-12-31/Draft-R458/Reach.lean#L210) | — | — |
| [`Reach458.errorSum`](../papers/relay-2026-12-31/Draft-R458/Reach.lean#L215) | — | — |

## Draft-R459.Price

[Open `papers/relay-2026-12-31/Draft-R459/Price.lean`](../papers/relay-2026-12-31/Draft-R459/Price.lean) · 243 lines · [Study](../papers/relay-2026-12-31/Draft-R459/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R459/Price-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Price459.tangent`](../papers/relay-2026-12-31/Draft-R459/Price.lean#L15) | — | — |
| [`Price459.chord`](../papers/relay-2026-12-31/Draft-R459/Price.lean#L25) | — | — |
| [`Price459.spread`](../papers/relay-2026-12-31/Draft-R459/Price.lean#L31) | — | — |
| [`Price459.endpoint`](../papers/relay-2026-12-31/Draft-R459/Price.lean#L42) | — | — |
| [`Price459.interior`](../papers/relay-2026-12-31/Draft-R459/Price.lean#L47) | — | — |
| [`Price459.gibbsCell`](../papers/relay-2026-12-31/Draft-R459/Price.lean#L53) | — | — |
| [`Price459.logRatio`](../papers/relay-2026-12-31/Draft-R459/Price.lean#L60) | — | — |
| [`Price459.multiplicity`](../papers/relay-2026-12-31/Draft-R459/Price.lean#L69) | — | — |
| [`Price459.triple`](../papers/relay-2026-12-31/Draft-R459/Price.lean#L79) | — | — |
| [`Price459.change`](../papers/relay-2026-12-31/Draft-R459/Price.lean#L89) | — | — |
| [`Price459.deltas`](../papers/relay-2026-12-31/Draft-R459/Price.lean#L94) | — | — |
| [`Price459.fourBin`](../papers/relay-2026-12-31/Draft-R459/Price.lean#L103) | — | — |
| [`Price459.attained`](../papers/relay-2026-12-31/Draft-R459/Price.lean#L125) | — | — |
| [`Price459.complementPair`](../papers/relay-2026-12-31/Draft-R459/Price.lean#L138) | — | — |
| [`Price459.closedForm`](../papers/relay-2026-12-31/Draft-R459/Price.lean#L150) | — | — |
| [`Price459.gridBound`](../papers/relay-2026-12-31/Draft-R459/Price.lean#L167) | — | — |
| [`Price459.spectatorPolynomial`](../papers/relay-2026-12-31/Draft-R459/Price.lean#L187) | — | — |
| [`Price459.twoMatches`](../papers/relay-2026-12-31/Draft-R459/Price.lean#L191) | — | — |
| [`Price459.thirdMismatch`](../papers/relay-2026-12-31/Draft-R459/Price.lean#L198) | — | — |
| [`Price459.robustBox`](../papers/relay-2026-12-31/Draft-R459/Price.lean#L213) | — | — |

## Draft-R460.Exchange

[Open `papers/relay-2026-12-31/Draft-R460/Exchange.lean`](../papers/relay-2026-12-31/Draft-R460/Exchange.lean) · 330 lines · [Study](../papers/relay-2026-12-31/Draft-R460/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R460/Exchange-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Exchange460.exclusion`](../papers/relay-2026-12-31/Draft-R460/Exchange.lean#L11) | — | — |
| [`Exchange460.ceiling`](../papers/relay-2026-12-31/Draft-R460/Exchange.lean#L18) | — | — |
| [`Exchange460.attained`](../papers/relay-2026-12-31/Draft-R460/Exchange.lean#L22) | — | — |
| [`Exchange460.sandwich`](../papers/relay-2026-12-31/Draft-R460/Exchange.lean#L30) | — | — |
| [`Exchange460.compress`](../papers/relay-2026-12-31/Draft-R460/Exchange.lean#L36) | — | — |
| [`Exchange460.cycles`](../papers/relay-2026-12-31/Draft-R460/Exchange.lean#L60) | — | — |
| [`Exchange460.recoverLaw`](../papers/relay-2026-12-31/Draft-R460/Exchange.lean#L78) | — | — |
| [`Exchange460.realize`](../papers/relay-2026-12-31/Draft-R460/Exchange.lean#L85) | — | — |
| [`Exchange460.same`](../papers/relay-2026-12-31/Draft-R460/Exchange.lean#L93) | — | — |
| [`Exchange460.evaluate`](../papers/relay-2026-12-31/Draft-R460/Exchange.lean#L104) | — | — |
| [`Exchange460.strictDet`](../papers/relay-2026-12-31/Draft-R460/Exchange.lean#L114) | — | — |
| [`Exchange460.noNegativeRoot`](../papers/relay-2026-12-31/Draft-R460/Exchange.lean#L130) | — | — |
| [`Exchange460.density`](../papers/relay-2026-12-31/Draft-R460/Exchange.lean#L152) | — | — |
| [`Exchange460.carrier`](../papers/relay-2026-12-31/Draft-R460/Exchange.lean#L172) | — | — |
| [`Exchange460.rawSign`](../papers/relay-2026-12-31/Draft-R460/Exchange.lean#L181) | — | — |
| [`Exchange460.sourceLaw`](../papers/relay-2026-12-31/Draft-R460/Exchange.lean#L187) | — | — |
| [`Exchange460.reference`](../papers/relay-2026-12-31/Draft-R460/Exchange.lean#L203) | Raw top alternating count extracts the ordinary trace despite arbitrary bias in the input matrices. | — |
| [`Exchange460.floorPurity`](../papers/relay-2026-12-31/Draft-R460/Exchange.lean#L210) | — | — |
| [`Exchange460.quiet`](../papers/relay-2026-12-31/Draft-R460/Exchange.lean#L216) | — | — |
| [`Exchange460.momentDegree`](../papers/relay-2026-12-31/Draft-R460/Exchange.lean#L233) | — | — |
| [`Exchange460.momentEval`](../papers/relay-2026-12-31/Draft-R460/Exchange.lean#L251) | — | — |
| [`Exchange460.enoughZeros`](../papers/relay-2026-12-31/Draft-R460/Exchange.lean#L265) | — | — |
| [`Exchange460.propagate`](../papers/relay-2026-12-31/Draft-R460/Exchange.lean#L274) | — | — |
| [`Exchange460.pointerLowerBound`](../papers/relay-2026-12-31/Draft-R460/Exchange.lean#L290) | — | — |
| [`Exchange460.pilot`](../papers/relay-2026-12-31/Draft-R460/Exchange.lean#L297) | — | — |

## Draft-R461.Shared

[Open `papers/relay-2026-12-31/Draft-R461/Shared.lean`](../papers/relay-2026-12-31/Draft-R461/Shared.lean) · 206 lines · [Study](../papers/relay-2026-12-31/Draft-R461/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R461/Shared-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Shared461.dilution`](../papers/relay-2026-12-31/Draft-R461/Shared.lean#L10) | A comparison in which the same randomly chosen local filter is run independently on both sides. p is double success and s is single success. | — |
| [`Shared461.budget`](../papers/relay-2026-12-31/Draft-R461/Shared.lean#L24) | — | — |
| [`Shared461.combine`](../papers/relay-2026-12-31/Draft-R461/Shared.lean#L29) | — | — |
| [`Shared461.rowCost`](../papers/relay-2026-12-31/Draft-R461/Shared.lean#L34) | — | — |
| [`Shared461.oneLong`](../papers/relay-2026-12-31/Draft-R461/Shared.lean#L38) | — | — |
| [`Shared461.pairStep`](../papers/relay-2026-12-31/Draft-R461/Shared.lean#L53) | — | — |
| [`Shared461.pairExact`](../papers/relay-2026-12-31/Draft-R461/Shared.lean#L63) | — | — |
| [`Shared461.allOrders`](../papers/relay-2026-12-31/Draft-R461/Shared.lean#L68) | — | — |
| [`Shared461.meanVariance`](../papers/relay-2026-12-31/Draft-R461/Shared.lean#L79) | — | — |
| [`Shared461.twoLevels`](../papers/relay-2026-12-31/Draft-R461/Shared.lean#L88) | — | — |
| [`Shared461.wordWeights`](../papers/relay-2026-12-31/Draft-R461/Shared.lean#L92) | — | — |
| [`Shared461.mixtureSign`](../papers/relay-2026-12-31/Draft-R461/Shared.lean#L96) | — | — |
| [`Shared461.sixMoment`](../papers/relay-2026-12-31/Draft-R461/Shared.lean#L101) | — | — |
| [`Shared461.afterOne`](../papers/relay-2026-12-31/Draft-R461/Shared.lean#L104) | — | — |
| [`Shared461.matchQuadratic`](../papers/relay-2026-12-31/Draft-R461/Shared.lean#L107) | — | — |
| [`Shared461.thirdQuadratic`](../papers/relay-2026-12-31/Draft-R461/Shared.lean#L112) | — | — |
| [`Shared461.motzkin`](../papers/relay-2026-12-31/Draft-R461/Shared.lean#L117) | — | — |
| [`Shared461.violation`](../papers/relay-2026-12-31/Draft-R461/Shared.lean#L130) | — | — |
| [`Shared461.sixCubic`](../papers/relay-2026-12-31/Draft-R461/Shared.lean#L134) | — | — |
| [`Shared461.sixBound`](../papers/relay-2026-12-31/Draft-R461/Shared.lean#L143) | — | — |
| [`Shared461.sixScore`](../papers/relay-2026-12-31/Draft-R461/Shared.lean#L148) | — | — |
| [`Shared461.decisionMargin`](../papers/relay-2026-12-31/Draft-R461/Shared.lean#L150) | — | — |
| [`Shared461.crossTolerance`](../papers/relay-2026-12-31/Draft-R461/Shared.lean#L154) | — | — |
| [`Shared461.crossZero`](../papers/relay-2026-12-31/Draft-R461/Shared.lean#L160) | — | — |
| [`Shared461.firstCrossing`](../papers/relay-2026-12-31/Draft-R461/Shared.lean#L167) | — | — |
| [`Shared461.perturbation`](../papers/relay-2026-12-31/Draft-R461/Shared.lean#L174) | — | — |

## Draft-R462.Motion

[Open `papers/relay-2026-12-31/Draft-R462/Motion.lean`](../papers/relay-2026-12-31/Draft-R462/Motion.lean) · 396 lines · [Study](../papers/relay-2026-12-31/Draft-R462/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R462/Motion-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Motion462.readableLinear`](../papers/relay-2026-12-31/Draft-R462/Motion.lean#L10) | — | — |
| [`Motion462.touch`](../papers/relay-2026-12-31/Draft-R462/Motion.lean#L19) | — | — |
| [`Motion462.extract`](../papers/relay-2026-12-31/Draft-R462/Motion.lean#L34) | — | — |
| [`Motion462.oddPart`](../papers/relay-2026-12-31/Draft-R462/Motion.lean#L52) | — | — |
| [`Motion462.evenWeight`](../papers/relay-2026-12-31/Draft-R462/Motion.lean#L60) | — | — |
| [`Motion462.evenPart`](../papers/relay-2026-12-31/Draft-R462/Motion.lean#L88) | — | — |
| [`Motion462.forceScale`](../papers/relay-2026-12-31/Draft-R462/Motion.lean#L99) | — | — |
| [`Motion462.forcedShape`](../papers/relay-2026-12-31/Draft-R462/Motion.lean#L118) | Rational frequency response from readability, parity and boundedness alone. | — |
| [`Motion462.oneRead`](../papers/relay-2026-12-31/Draft-R462/Motion.lean#L163) | — | — |
| [`Motion462.exponentialScore`](../papers/relay-2026-12-31/Draft-R462/Motion.lean#L180) | — | — |
| [`Motion462.energyIdentity`](../papers/relay-2026-12-31/Draft-R462/Motion.lean#L191) | R applied to p-c gives z. This balance holds for a skew generator. | — |
| [`Motion462.oneBell`](../papers/relay-2026-12-31/Draft-R462/Motion.lean#L197) | A single resolvent correlation evaluates a square plus dissipated energy. | — |
| [`Motion462.detects`](../papers/relay-2026-12-31/Draft-R462/Motion.lean#L204) | — | — |
| [`Motion462.exactBell`](../papers/relay-2026-12-31/Draft-R462/Motion.lean#L210) | — | — |
| [`Motion462.exactConverse`](../papers/relay-2026-12-31/Draft-R462/Motion.lean#L219) | — | — |
| [`Motion462.phaseCost`](../papers/relay-2026-12-31/Draft-R462/Motion.lean#L228) | — | — |
| [`Motion462.graphStar`](../papers/relay-2026-12-31/Draft-R462/Motion.lean#L245) | — | — |
| [`Motion462.reuseCeiling`](../papers/relay-2026-12-31/Draft-R462/Motion.lean#L248) | — | — |
| [`Motion462.clockBias`](../papers/relay-2026-12-31/Draft-R462/Motion.lean#L251) | — | — |
| [`Motion462.shapeConverse`](../papers/relay-2026-12-31/Draft-R462/Motion.lean#L256) | — | — |
| [`Motion462.fitCurvature`](../papers/relay-2026-12-31/Draft-R462/Motion.lean#L261) | — | — |
| [`Motion462.sumGap`](../papers/relay-2026-12-31/Draft-R462/Motion.lean#L264) | — | — |
| [`Motion462.calibration`](../papers/relay-2026-12-31/Draft-R462/Motion.lean#L272) | — | — |
| [`Motion462.pairLimit`](../papers/relay-2026-12-31/Draft-R462/Motion.lean#L276) | — | — |
| [`Motion462.mixtureError`](../papers/relay-2026-12-31/Draft-R462/Motion.lean#L280) | — | — |
| [`Motion462.shrinking`](../papers/relay-2026-12-31/Draft-R462/Motion.lean#L286) | A bounded tail cannot sustain the growing solution of the clock recurrence. | — |
| [`Motion462.geometricTail`](../papers/relay-2026-12-31/Draft-R462/Motion.lean#L307) | — | — |
| [`Motion462.coarsen`](../papers/relay-2026-12-31/Draft-R462/Motion.lean#L330) | — | — |
| [`Motion462.readoutMemory`](../papers/relay-2026-12-31/Draft-R462/Motion.lean#L332) | — | — |
| [`Motion462.discreteRead`](../papers/relay-2026-12-31/Draft-R462/Motion.lean#L340) | — | — |

## Draft-R463.Capacity

[Open `papers/relay-2026-12-31/Draft-R463/Capacity.lean`](../papers/relay-2026-12-31/Draft-R463/Capacity.lean) · 251 lines · [Study](../papers/relay-2026-12-31/Draft-R463/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R463/Capacity-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Capacity463.detShift`](../papers/relay-2026-12-31/Draft-R463/Capacity.lean#L12) | — | — |
| [`Capacity463.onePlus`](../papers/relay-2026-12-31/Draft-R463/Capacity.lean#L29) | — | — |
| [`Capacity463.detMono`](../papers/relay-2026-12-31/Draft-R463/Capacity.lean#L47) | — | — |
| [`Capacity463.detStep`](../papers/relay-2026-12-31/Draft-R463/Capacity.lean#L71) | — | — |
| [`Capacity463.traceReal`](../papers/relay-2026-12-31/Draft-R463/Capacity.lean#L105) | — | — |
| [`Capacity463.prodReserve`](../papers/relay-2026-12-31/Draft-R463/Capacity.lean#L113) | — | — |
| [`Capacity463.detReserve`](../papers/relay-2026-12-31/Draft-R463/Capacity.lean#L126) | — | — |
| [`Capacity463.detMean`](../papers/relay-2026-12-31/Draft-R463/Capacity.lean#L136) | — | — |
| [`Capacity463.occupancy`](../papers/relay-2026-12-31/Draft-R463/Capacity.lean#L149) | — | — |
| [`Capacity463.available`](../papers/relay-2026-12-31/Draft-R463/Capacity.lean#L160) | — | — |
| [`Capacity463.capacity`](../papers/relay-2026-12-31/Draft-R463/Capacity.lean#L181) | — | — |
| [`Capacity463.shiftSum`](../papers/relay-2026-12-31/Draft-R463/Capacity.lean#L194) | — | — |
| [`Capacity463.survivalBound`](../papers/relay-2026-12-31/Draft-R463/Capacity.lean#L204) | — | — |
| [`Capacity463.telescopes`](../papers/relay-2026-12-31/Draft-R463/Capacity.lean#L212) | — | — |
| [`Capacity463.saturates`](../papers/relay-2026-12-31/Draft-R463/Capacity.lean#L221) | — | — |
| [`Capacity463.thousand`](../papers/relay-2026-12-31/Draft-R463/Capacity.lean#L230) | — | — |

## Draft-R464.Erasure

[Open `papers/relay-2026-12-31/Draft-R464/Erasure.lean`](../papers/relay-2026-12-31/Draft-R464/Erasure.lean) · 192 lines · [Study](../papers/relay-2026-12-31/Draft-R464/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R464/Erasure-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Erasure464.tree_iff`](../papers/relay-2026-12-31/Draft-R464/Erasure.lean#L36) | — | — |
| [`Erasure464.six_iff`](../papers/relay-2026-12-31/Draft-R464/Erasure.lean#L40) | — | — |
| [`Erasure464.form_iff`](../papers/relay-2026-12-31/Draft-R464/Erasure.lean#L44) | — | — |
| [`Erasure464.erased_iff`](../papers/relay-2026-12-31/Draft-R464/Erasure.lean#L54) | — | — |
| [`Erasure464.residual`](../papers/relay-2026-12-31/Draft-R464/Erasure.lean#L57) | — | — |
| [`Erasure464.error`](../papers/relay-2026-12-31/Draft-R464/Erasure.lean#L64) | — | — |
| [`Erasure464.exact_values`](../papers/relay-2026-12-31/Draft-R464/Erasure.lean#L72) | — | — |
| [`Erasure464.seventh`](../papers/relay-2026-12-31/Draft-R464/Erasure.lean#L78) | — | — |
| [`Erasure464.sharp`](../papers/relay-2026-12-31/Draft-R464/Erasure.lean#L84) | — | — |
| [`Erasure464.productResponse`](../papers/relay-2026-12-31/Draft-R464/Erasure.lean#L90) | — | — |
| [`Erasure464.planeEnergy`](../papers/relay-2026-12-31/Draft-R464/Erasure.lean#L99) | — | — |
| [`Erasure464.planeBound`](../papers/relay-2026-12-31/Draft-R464/Erasure.lean#L104) | — | — |
| [`Erasure464.readings`](../papers/relay-2026-12-31/Draft-R464/Erasure.lean#L108) | — | — |
| [`Erasure464.metric`](../papers/relay-2026-12-31/Draft-R464/Erasure.lean#L119) | — | — |
| [`Erasure464.rectangle`](../papers/relay-2026-12-31/Draft-R464/Erasure.lean#L127) | — | — |
| [`Erasure464.fixed_axes`](../papers/relay-2026-12-31/Draft-R464/Erasure.lean#L135) | — | — |
| [`Erasure464.extra_step`](../papers/relay-2026-12-31/Draft-R464/Erasure.lean#L144) | — | — |
| [`Erasure464.added_acoustic`](../papers/relay-2026-12-31/Draft-R464/Erasure.lean#L152) | — | — |
| [`Erasure464.incompatible`](../papers/relay-2026-12-31/Draft-R464/Erasure.lean#L158) | — | — |
| [`Erasure464.nonzero`](../papers/relay-2026-12-31/Draft-R464/Erasure.lean#L165) | — | — |

## Draft-R465.Propagation

[Open `papers/relay-2026-12-31/Draft-R465/Propagation.lean`](../papers/relay-2026-12-31/Draft-R465/Propagation.lean) · 237 lines · [Study](../papers/relay-2026-12-31/Draft-R465/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R465/Propagation-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Propagation465.arc_velocity`](../papers/relay-2026-12-31/Draft-R465/Propagation.lean#L22) | — | — |
| [`Propagation465.left_contraction`](../papers/relay-2026-12-31/Draft-R465/Propagation.lean#L36) | — | — |
| [`Propagation465.right_contraction`](../papers/relay-2026-12-31/Draft-R465/Propagation.lean#L41) | — | — |
| [`Propagation465.firstDifference`](../papers/relay-2026-12-31/Draft-R465/Propagation.lean#L45) | — | — |
| [`Propagation465.velocitySum`](../papers/relay-2026-12-31/Draft-R465/Propagation.lean#L56) | — | — |
| [`Propagation465.secondDifference`](../papers/relay-2026-12-31/Draft-R465/Propagation.lean#L75) | — | — |
| [`Propagation465.sequential`](../papers/relay-2026-12-31/Draft-R465/Propagation.lean#L106) | — | — |
| [`Propagation465.distinguish`](../papers/relay-2026-12-31/Draft-R465/Propagation.lean#L115) | — | — |
| [`Propagation465.changed_step`](../papers/relay-2026-12-31/Draft-R465/Propagation.lean#L121) | — | — |
| [`Propagation465.invisible_link`](../papers/relay-2026-12-31/Draft-R465/Propagation.lean#L130) | — | — |
| [`Propagation465.shortfall`](../papers/relay-2026-12-31/Draft-R465/Propagation.lean#L144) | — | — |
| [`Propagation465.fifth_site`](../papers/relay-2026-12-31/Draft-R465/Propagation.lean#L150) | — | — |
| [`Propagation465.foldedOne`](../papers/relay-2026-12-31/Draft-R465/Propagation.lean#L161) | — | — |
| [`Propagation465.foldedSum`](../papers/relay-2026-12-31/Draft-R465/Propagation.lean#L171) | — | — |
| [`Propagation465.windingEnergy`](../papers/relay-2026-12-31/Draft-R465/Propagation.lean#L182) | — | — |
| [`Propagation465.allocation`](../papers/relay-2026-12-31/Draft-R465/Propagation.lean#L188) | — | — |
| [`Propagation465.positiveScale`](../papers/relay-2026-12-31/Draft-R465/Propagation.lean#L193) | — | — |
| [`Propagation465.scale_nonnegative`](../papers/relay-2026-12-31/Draft-R465/Propagation.lean#L197) | — | — |
| [`Propagation465.alias_sector`](../papers/relay-2026-12-31/Draft-R465/Propagation.lean#L203) | — | — |
| [`Propagation465.echo_bound`](../papers/relay-2026-12-31/Draft-R465/Propagation.lean#L208) | — | — |

## Draft-R466.Census

[Open `papers/relay-2026-12-31/Draft-R466/Census.lean`](../papers/relay-2026-12-31/Draft-R466/Census.lean) · 199 lines · [Study](../papers/relay-2026-12-31/Draft-R466/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R466/Census-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Census466.tick_loss`](../papers/relay-2026-12-31/Draft-R466/Census.lean#L13) | — | — |
| [`Census466.translation_loss`](../papers/relay-2026-12-31/Draft-R466/Census.lean#L31) | — | — |
| [`Census466.coefficient_range`](../papers/relay-2026-12-31/Draft-R466/Census.lean#L38) | — | — |
| [`Census466.six_trace`](../papers/relay-2026-12-31/Draft-R466/Census.lean#L44) | — | — |
| [`Census466.six_reconstruct`](../papers/relay-2026-12-31/Draft-R466/Census.lean#L48) | — | — |
| [`Census466.stop_interval`](../papers/relay-2026-12-31/Draft-R466/Census.lean#L54) | — | — |
| [`Census466.stopping_slack`](../papers/relay-2026-12-31/Draft-R466/Census.lean#L65) | — | — |
| [`Census466.first_hit_bound`](../papers/relay-2026-12-31/Draft-R466/Census.lean#L69) | — | — |
| [`Census466.radius_bound`](../papers/relay-2026-12-31/Draft-R466/Census.lean#L74) | — | — |
| [`Census466.hidden_repair`](../papers/relay-2026-12-31/Draft-R466/Census.lean#L83) | — | — |
| [`Census466.tent_product`](../papers/relay-2026-12-31/Draft-R466/Census.lean#L86) | — | — |
| [`Census466.trace_interval`](../papers/relay-2026-12-31/Draft-R466/Census.lean#L95) | — | — |
| [`Census466.completion_bound`](../papers/relay-2026-12-31/Draft-R466/Census.lean#L101) | — | — |
| [`Census466.equality_cap`](../papers/relay-2026-12-31/Draft-R466/Census.lean#L105) | — | — |
| [`Census466.response_deriv`](../papers/relay-2026-12-31/Draft-R466/Census.lean#L112) | — | — |
| [`Census466.response_concave`](../papers/relay-2026-12-31/Draft-R466/Census.lean#L121) | — | — |
| [`Census466.fair_pair`](../papers/relay-2026-12-31/Draft-R466/Census.lean#L140) | — | — |
| [`Census466.response_increases`](../papers/relay-2026-12-31/Draft-R466/Census.lean#L149) | — | — |
| [`Census466.trial_envelope`](../papers/relay-2026-12-31/Draft-R466/Census.lean#L161) | — | — |
| [`Census466.strict_gap_at_equality`](../papers/relay-2026-12-31/Draft-R466/Census.lean#L169) | — | — |
| [`Census466.two_alternatives`](../papers/relay-2026-12-31/Draft-R466/Census.lean#L173) | — | — |

## Draft-R467.Rigidity

[Open `papers/relay-2026-12-31/Draft-R467/Rigidity.lean`](../papers/relay-2026-12-31/Draft-R467/Rigidity.lean) · 54 lines · [Study](../papers/relay-2026-12-31/Draft-R467/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R467/Rigidity-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Rigidity467.pair_bound`](../papers/relay-2026-12-31/Draft-R467/Rigidity.lean#L9) | — | — |
| [`Rigidity467.half_turn`](../papers/relay-2026-12-31/Draft-R467/Rigidity.lean#L16) | — | — |
| [`Rigidity467.saturated`](../papers/relay-2026-12-31/Draft-R467/Rigidity.lean#L21) | — | — |
| [`Rigidity467.nearly_saturated`](../papers/relay-2026-12-31/Draft-R467/Rigidity.lean#L27) | — | — |
| [`Rigidity467.even_response`](../papers/relay-2026-12-31/Draft-R467/Rigidity.lean#L31) | — | — |
| [`Rigidity467.contrast`](../papers/relay-2026-12-31/Draft-R467/Rigidity.lean#L39) | — | — |
| [`Rigidity467.coin_bound`](../papers/relay-2026-12-31/Draft-R467/Rigidity.lean#L42) | — | — |

## Draft-R468.Twist

[Open `papers/relay-2026-12-31/Draft-R468/Twist.lean`](../papers/relay-2026-12-31/Draft-R468/Twist.lean) · 181 lines · [Study](../papers/relay-2026-12-31/Draft-R468/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R468/Twist-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Twist468.radius_identity`](../papers/relay-2026-12-31/Draft-R468/Twist.lean#L15) | — | — |
| [`Twist468.radius_range`](../papers/relay-2026-12-31/Draft-R468/Twist.lean#L20) | — | — |
| [`Twist468.slice_radius`](../papers/relay-2026-12-31/Draft-R468/Twist.lean#L32) | — | — |
| [`Twist468.derivative_budget`](../papers/relay-2026-12-31/Draft-R468/Twist.lean#L36) | — | — |
| [`Twist468.quarter_contrast`](../papers/relay-2026-12-31/Draft-R468/Twist.lean#L39) | — | — |
| [`Twist468.score_cap`](../papers/relay-2026-12-31/Draft-R468/Twist.lean#L43) | — | — |
| [`Twist468.score_gap`](../papers/relay-2026-12-31/Draft-R468/Twist.lean#L48) | — | — |
| [`Twist468.score_target`](../papers/relay-2026-12-31/Draft-R468/Twist.lean#L55) | — | — |
| [`Twist468.sign_lock`](../papers/relay-2026-12-31/Draft-R468/Twist.lean#L58) | — | — |
| [`Twist468.cover_radius`](../papers/relay-2026-12-31/Draft-R468/Twist.lean#L61) | — | — |
| [`Twist468.antipode_exclusion`](../papers/relay-2026-12-31/Draft-R468/Twist.lean#L67) | — | — |
| [`Twist468.shell_size`](../papers/relay-2026-12-31/Draft-R468/Twist.lean#L70) | — | — |
| [`Twist468.weighted_tail`](../papers/relay-2026-12-31/Draft-R468/Twist.lean#L72) | — | — |
| [`Twist468.reverse_geometric`](../papers/relay-2026-12-31/Draft-R468/Twist.lean#L84) | — | — |
| [`Twist468.nested_layers`](../papers/relay-2026-12-31/Draft-R468/Twist.lean#L100) | — | — |
| [`Twist468.uniform_error`](../papers/relay-2026-12-31/Draft-R468/Twist.lean#L122) | — | — |
| [`Twist468.paired_polarizations`](../papers/relay-2026-12-31/Draft-R468/Twist.lean#L130) | — | — |
| [`Twist468.peak_cost`](../papers/relay-2026-12-31/Draft-R468/Twist.lean#L136) | — | — |
| [`Twist468.odd_slice`](../papers/relay-2026-12-31/Draft-R468/Twist.lean#L142) | — | — |
| [`Twist468.endpoint_bridge`](../papers/relay-2026-12-31/Draft-R468/Twist.lean#L147) | — | — |
| [`Twist468.interpolate_bridge`](../papers/relay-2026-12-31/Draft-R468/Twist.lean#L150) | — | — |
| [`Twist468.hidden_ceiling`](../papers/relay-2026-12-31/Draft-R468/Twist.lean#L153) | — | — |

## Draft-R469.Landing

[Open `papers/relay-2026-12-31/Draft-R469/Landing.lean`](../papers/relay-2026-12-31/Draft-R469/Landing.lean) · 187 lines · [Study](../papers/relay-2026-12-31/Draft-R469/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R469/Landing-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Landing469.critical_reciprocal`](../papers/relay-2026-12-31/Draft-R469/Landing.lean#L14) | — | — |
| [`Landing469.bubble_normalization`](../papers/relay-2026-12-31/Draft-R469/Landing.lean#L19) | — | — |
| [`Landing469.first_variation`](../papers/relay-2026-12-31/Draft-R469/Landing.lean#L26) | — | — |
| [`Landing469.stereographic_unit`](../papers/relay-2026-12-31/Draft-R469/Landing.lean#L32) | — | — |
| [`Landing469.first_spectral_gap`](../papers/relay-2026-12-31/Draft-R469/Landing.lean#L35) | — | — |
| [`Landing469.projection_weight`](../papers/relay-2026-12-31/Draft-R469/Landing.lean#L38) | — | — |
| [`Landing469.spatial_lower`](../papers/relay-2026-12-31/Draft-R469/Landing.lean#L42) | — | — |
| [`Landing469.moment_lower`](../papers/relay-2026-12-31/Draft-R469/Landing.lean#L46) | — | — |
| [`Landing469.endpoint_exclusion`](../papers/relay-2026-12-31/Draft-R469/Landing.lean#L52) | — | — |
| [`Landing469.mean_nonvanishing`](../papers/relay-2026-12-31/Draft-R469/Landing.lean#L61) | — | — |
| [`Landing469.low_tail`](../papers/relay-2026-12-31/Draft-R469/Landing.lean#L64) | — | — |
| [`Landing469.full_average_margin`](../papers/relay-2026-12-31/Draft-R469/Landing.lean#L67) | — | — |
| [`Landing469.finite_error`](../papers/relay-2026-12-31/Draft-R469/Landing.lean#L71) | — | — |
| [`Landing469.sign_choice`](../papers/relay-2026-12-31/Draft-R469/Landing.lean#L75) | — | — |
| [`Landing469.hiding_at_equality`](../papers/relay-2026-12-31/Draft-R469/Landing.lean#L78) | — | — |
| [`Landing469.separation_cost`](../papers/relay-2026-12-31/Draft-R469/Landing.lean#L81) | — | — |
| [`Landing469.angular_identity`](../papers/relay-2026-12-31/Draft-R469/Landing.lean#L86) | — | — |
| [`Landing469.pair_saving`](../papers/relay-2026-12-31/Draft-R469/Landing.lean#L90) | — | — |
| [`Landing469.disjoint_block`](../papers/relay-2026-12-31/Draft-R469/Landing.lean#L93) | — | — |
| [`Landing469.log_coefficients`](../papers/relay-2026-12-31/Draft-R469/Landing.lean#L122) | — | — |
| [`Landing469.double_map_polynomial`](../papers/relay-2026-12-31/Draft-R469/Landing.lean#L132) | — | — |
| [`Landing469.device_envelope`](../papers/relay-2026-12-31/Draft-R469/Landing.lean#L141) | — | — |
| [`Landing469.device_path`](../papers/relay-2026-12-31/Draft-R469/Landing.lean#L144) | — | — |
| [`Landing469.device_margin`](../papers/relay-2026-12-31/Draft-R469/Landing.lean#L147) | — | — |
| [`Landing469.device_tail`](../papers/relay-2026-12-31/Draft-R469/Landing.lean#L152) | — | — |
| [`Landing469.weighted_array_error`](../papers/relay-2026-12-31/Draft-R469/Landing.lean#L156) | — | — |

## Draft-R470.Records

[Open `papers/relay-2026-12-31/Draft-R470/Records.lean`](../papers/relay-2026-12-31/Draft-R470/Records.lean) · 133 lines · [Study](../papers/relay-2026-12-31/Draft-R470/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R470/Records-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Records470.half_turn_expansion`](../papers/relay-2026-12-31/Draft-R470/Records.lean#L18) | — | — |
| [`Records470.extract_projection`](../papers/relay-2026-12-31/Draft-R470/Records.lean#L21) | — | — |
| [`Records470.odd_average`](../papers/relay-2026-12-31/Draft-R470/Records.lean#L29) | — | — |
| [`Records470.extract_direction`](../papers/relay-2026-12-31/Draft-R470/Records.lean#L34) | — | — |
| [`Records470.pair_identity`](../papers/relay-2026-12-31/Draft-R470/Records.lean#L49) | — | — |
| [`Records470.anticommute`](../papers/relay-2026-12-31/Draft-R470/Records.lean#L54) | — | — |
| [`Records470.commute_square`](../papers/relay-2026-12-31/Draft-R470/Records.lean#L59) | — | — |
| [`Records470.commute_support`](../papers/relay-2026-12-31/Draft-R470/Records.lean#L62) | — | — |
| [`Records470.squares_commute`](../papers/relay-2026-12-31/Draft-R470/Records.lean#L68) | — | — |
| [`Records470.pair_mean`](../papers/relay-2026-12-31/Draft-R470/Records.lean#L71) | — | — |
| [`Records470.odd_response`](../papers/relay-2026-12-31/Draft-R470/Records.lean#L75) | — | — |
| [`Records470.triple_response`](../papers/relay-2026-12-31/Draft-R470/Records.lean#L81) | — | — |
| [`Records470.direction_count`](../papers/relay-2026-12-31/Draft-R470/Records.lean#L89) | — | — |
| [`Records470.four_percent`](../papers/relay-2026-12-31/Draft-R470/Records.lean#L95) | — | — |
| [`Records470.two_visit_separation`](../papers/relay-2026-12-31/Draft-R470/Records.lean#L99) | — | — |
| [`Records470.lower_rail`](../papers/relay-2026-12-31/Draft-R470/Records.lean#L102) | — | — |
| [`Records470.measured_error`](../papers/relay-2026-12-31/Draft-R470/Records.lean#L105) | — | — |
| [`Records470.odd_scalar_bound`](../papers/relay-2026-12-31/Draft-R470/Records.lean#L110) | — | — |

## Draft-R470.Room

[Open `papers/relay-2026-12-31/Draft-R470/Room.lean`](../papers/relay-2026-12-31/Draft-R470/Room.lean) · 183 lines · [Study](../papers/relay-2026-12-31/Draft-R470/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R470/Room-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Room470.full_linear_form`](../papers/relay-2026-12-31/Draft-R470/Room.lean#L11) | — | — |
| [`Room470.handedness`](../papers/relay-2026-12-31/Draft-R470/Room.lean#L16) | — | — |
| [`Room470.real_tripling`](../papers/relay-2026-12-31/Draft-R470/Room.lean#L22) | — | — |
| [`Room470.nest_at_least_one`](../papers/relay-2026-12-31/Draft-R470/Room.lean#L29) | — | — |
| [`Room470.phase_feasible`](../papers/relay-2026-12-31/Draft-R470/Room.lean#L34) | — | — |
| [`Room470.phase_normalization`](../papers/relay-2026-12-31/Draft-R470/Room.lean#L43) | — | — |
| [`Room470.probability_update`](../papers/relay-2026-12-31/Draft-R470/Room.lean#L46) | — | — |
| [`Room470.failure_double_zero`](../papers/relay-2026-12-31/Draft-R470/Room.lean#L51) | — | — |
| [`Room470.spectral_gap`](../papers/relay-2026-12-31/Draft-R470/Room.lean#L57) | — | — |
| [`Room470.linear_error`](../papers/relay-2026-12-31/Draft-R470/Room.lean#L60) | — | — |
| [`Room470.telescoping`](../papers/relay-2026-12-31/Draft-R470/Room.lean#L63) | — | — |
| [`Room470.small_ball`](../papers/relay-2026-12-31/Draft-R470/Room.lean#L72) | — | — |
| [`Room470.two_errors`](../papers/relay-2026-12-31/Draft-R470/Room.lean#L77) | — | — |
| [`Room470.large_ball`](../papers/relay-2026-12-31/Draft-R470/Room.lean#L80) | — | — |
| [`Room470.complement_margin`](../papers/relay-2026-12-31/Draft-R470/Room.lean#L85) | — | — |
| [`Room470.triangle_column`](../papers/relay-2026-12-31/Draft-R470/Room.lean#L88) | — | — |
| [`Room470.minimum_column`](../papers/relay-2026-12-31/Draft-R470/Room.lean#L93) | — | — |
| [`Room470.equal_balance`](../papers/relay-2026-12-31/Draft-R470/Room.lean#L99) | — | — |
| [`Room470.split_identity`](../papers/relay-2026-12-31/Draft-R470/Room.lean#L104) | — | — |
| [`Room470.opposite_factor`](../papers/relay-2026-12-31/Draft-R470/Room.lean#L116) | — | — |
| [`Room470.opposite_positive`](../papers/relay-2026-12-31/Draft-R470/Room.lean#L122) | — | — |
| [`Room470.matching_signs`](../papers/relay-2026-12-31/Draft-R470/Room.lean#L128) | — | — |
| [`Room470.positive_pair`](../papers/relay-2026-12-31/Draft-R470/Room.lean#L133) | — | — |
| [`Room470.negative_pair`](../papers/relay-2026-12-31/Draft-R470/Room.lean#L137) | — | — |
| [`Room470.comparison`](../papers/relay-2026-12-31/Draft-R470/Room.lean#L141) | — | — |
| [`Room470.amplify`](../papers/relay-2026-12-31/Draft-R470/Room.lean#L150) | — | — |

## Draft-R470.Selection

[Open `papers/relay-2026-12-31/Draft-R470/Selection.lean`](../papers/relay-2026-12-31/Draft-R470/Selection.lean) · 120 lines · [Study](../papers/relay-2026-12-31/Draft-R470/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R470/Selection-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Selection470.opposite_rails`](../papers/relay-2026-12-31/Draft-R470/Selection.lean#L10) | — | — |
| [`Selection470.edge_bound`](../papers/relay-2026-12-31/Draft-R470/Selection.lean#L18) | — | — |
| [`Selection470.plus_price`](../papers/relay-2026-12-31/Draft-R470/Selection.lean#L20) | — | — |
| [`Selection470.plus_equality`](../papers/relay-2026-12-31/Draft-R470/Selection.lean#L24) | — | — |
| [`Selection470.minus_price`](../papers/relay-2026-12-31/Draft-R470/Selection.lean#L29) | — | — |
| [`Selection470.minus_equality`](../papers/relay-2026-12-31/Draft-R470/Selection.lean#L33) | — | — |
| [`Selection470.double_price`](../papers/relay-2026-12-31/Draft-R470/Selection.lean#L39) | — | — |
| [`Selection470.double_equality`](../papers/relay-2026-12-31/Draft-R470/Selection.lean#L43) | — | — |
| [`Selection470.tight_diagonal`](../papers/relay-2026-12-31/Draft-R470/Selection.lean#L48) | — | — |
| [`Selection470.tight_row`](../papers/relay-2026-12-31/Draft-R470/Selection.lean#L54) | — | — |
| [`Selection470.long_axis_necessity`](../papers/relay-2026-12-31/Draft-R470/Selection.lean#L61) | — | — |
| [`Selection470.long_axis_sufficiency`](../papers/relay-2026-12-31/Draft-R470/Selection.lean#L63) | — | — |
| [`Selection470.long_axis_other`](../papers/relay-2026-12-31/Draft-R470/Selection.lean#L68) | — | — |
| [`Selection470.weight_budget`](../papers/relay-2026-12-31/Draft-R470/Selection.lean#L73) | — | — |
| [`Selection470.contrast`](../papers/relay-2026-12-31/Draft-R470/Selection.lean#L79) | — | — |
| [`Selection470.tilt_minimum`](../papers/relay-2026-12-31/Draft-R470/Selection.lean#L83) | — | — |
| [`Selection470.tilt_attained`](../papers/relay-2026-12-31/Draft-R470/Selection.lean#L89) | — | — |
| [`Selection470.stability`](../papers/relay-2026-12-31/Draft-R470/Selection.lean#L95) | — | — |

## Draft-R471.Noise

[Open `papers/relay-2026-12-31/Draft-R471/Noise.lean`](../papers/relay-2026-12-31/Draft-R471/Noise.lean) · 202 lines · [Study](../papers/relay-2026-12-31/Draft-R471/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R471/Noise-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Noise471.quarter_even`](../papers/relay-2026-12-31/Draft-R471/Noise.lean#L16) | — | — |
| [`Noise471.reversed`](../papers/relay-2026-12-31/Draft-R471/Noise.lean#L21) | — | — |
| [`Noise471.overlap`](../papers/relay-2026-12-31/Draft-R471/Noise.lean#L26) | — | — |
| [`Noise471.curvature_sum`](../papers/relay-2026-12-31/Draft-R471/Noise.lean#L31) | — | — |
| [`Noise471.cross_term`](../papers/relay-2026-12-31/Draft-R471/Noise.lean#L36) | — | — |
| [`Noise471.extract_mixed`](../papers/relay-2026-12-31/Draft-R471/Noise.lean#L41) | — | — |
| [`Noise471.commute_pair_square`](../papers/relay-2026-12-31/Draft-R471/Noise.lean#L50) | — | — |
| [`Noise471.disjoint_rails`](../papers/relay-2026-12-31/Draft-R471/Noise.lean#L54) | — | — |
| [`Noise471.quantizing`](../papers/relay-2026-12-31/Draft-R471/Noise.lean#L60) | — | — |
| [`Noise471.signed_mean`](../papers/relay-2026-12-31/Draft-R471/Noise.lean#L69) | — | — |
| [`Noise471.variance_three`](../papers/relay-2026-12-31/Draft-R471/Noise.lean#L75) | — | — |
| [`Noise471.ternary_square`](../papers/relay-2026-12-31/Draft-R471/Noise.lean#L84) | — | — |
| [`Noise471.sign_readout`](../papers/relay-2026-12-31/Draft-R471/Noise.lean#L88) | — | — |
| [`Noise471.weight`](../papers/relay-2026-12-31/Draft-R471/Noise.lean#L92) | — | — |
| [`Noise471.mixed_bound`](../papers/relay-2026-12-31/Draft-R471/Noise.lean#L98) | — | — |
| [`Noise471.rank_below`](../papers/relay-2026-12-31/Draft-R471/Noise.lean#L101) | — | — |
| [`Noise471.rank_above`](../papers/relay-2026-12-31/Draft-R471/Noise.lean#L104) | — | — |
| [`Noise471.count_price`](../papers/relay-2026-12-31/Draft-R471/Noise.lean#L107) | — | — |
| [`Noise471.affine_order`](../papers/relay-2026-12-31/Draft-R471/Noise.lean#L111) | — | — |
| [`Noise471.fair_bound`](../papers/relay-2026-12-31/Draft-R471/Noise.lean#L117) | — | — |
| [`Noise471.sum_limit`](../papers/relay-2026-12-31/Draft-R471/Noise.lean#L122) | — | — |
| [`Noise471.competitor_high`](../papers/relay-2026-12-31/Draft-R471/Noise.lean#L126) | — | — |
| [`Noise471.fair_coin`](../papers/relay-2026-12-31/Draft-R471/Noise.lean#L130) | — | — |
| [`Noise471.normalized_floor`](../papers/relay-2026-12-31/Draft-R471/Noise.lean#L134) | — | — |
| [`Noise471.sharp_three`](../papers/relay-2026-12-31/Draft-R471/Noise.lean#L141) | — | — |
| [`Noise471.sharp_attained`](../papers/relay-2026-12-31/Draft-R471/Noise.lean#L149) | — | — |
| [`Noise471.numeric_weight`](../papers/relay-2026-12-31/Draft-R471/Noise.lean#L153) | — | — |
| [`Noise471.discrepancy_three`](../papers/relay-2026-12-31/Draft-R471/Noise.lean#L159) | — | — |
| [`Noise471.improved_coin`](../papers/relay-2026-12-31/Draft-R471/Noise.lean#L163) | — | — |
| [`Noise471.improved_floor`](../papers/relay-2026-12-31/Draft-R471/Noise.lean#L167) | — | — |

## Draft-R472.Motion

[Open `papers/relay-2026-12-31/Draft-R472/Motion.lean`](../papers/relay-2026-12-31/Draft-R472/Motion.lean) · 160 lines · [Study](../papers/relay-2026-12-31/Draft-R472/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R472/Motion-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Motion472.reflect_shift`](../papers/relay-2026-12-31/Draft-R472/Motion.lean#L13) | — | — |
| [`Motion472.center`](../papers/relay-2026-12-31/Draft-R472/Motion.lean#L17) | — | — |
| [`Motion472.compress_anticommutator`](../papers/relay-2026-12-31/Draft-R472/Motion.lean#L21) | — | — |
| [`Motion472.commute_real`](../papers/relay-2026-12-31/Draft-R472/Motion.lean#L26) | — | — |
| [`Motion472.mass_square`](../papers/relay-2026-12-31/Draft-R472/Motion.lean#L31) | — | — |
| [`Motion472.gap_shift`](../papers/relay-2026-12-31/Draft-R472/Motion.lean#L36) | — | — |
| [`Motion472.overlap_identity`](../papers/relay-2026-12-31/Draft-R472/Motion.lean#L43) | — | — |
| [`Motion472.involution_pair`](../papers/relay-2026-12-31/Draft-R472/Motion.lean#L49) | — | — |
| [`Motion472.obstruction_commutator`](../papers/relay-2026-12-31/Draft-R472/Motion.lean#L55) | — | — |
| [`Motion472.energy`](../papers/relay-2026-12-31/Draft-R472/Motion.lean#L79) | — | — |
| [`Motion472.lowest`](../papers/relay-2026-12-31/Draft-R472/Motion.lean#L83) | — | — |
| [`Motion472.optimal_speed`](../papers/relay-2026-12-31/Draft-R472/Motion.lean#L91) | — | — |
| [`Motion472.unique_speed`](../papers/relay-2026-12-31/Draft-R472/Motion.lean#L96) | — | — |
| [`Motion472.floor_four`](../papers/relay-2026-12-31/Draft-R472/Motion.lean#L110) | — | — |
| [`Motion472.trace_tick`](../papers/relay-2026-12-31/Draft-R472/Motion.lean#L113) | — | — |
| [`Motion472.calibrated_tick`](../papers/relay-2026-12-31/Draft-R472/Motion.lean#L117) | — | — |
| [`Motion472.cost_split`](../papers/relay-2026-12-31/Draft-R472/Motion.lean#L121) | — | — |
| [`Motion472.scalar_sign`](../papers/relay-2026-12-31/Draft-R472/Motion.lean#L126) | — | — |
| [`Motion472.gap_inequality`](../papers/relay-2026-12-31/Draft-R472/Motion.lean#L130) | — | — |

## Draft-R472.Visits

[Open `papers/relay-2026-12-31/Draft-R472/Visits.lean`](../papers/relay-2026-12-31/Draft-R472/Visits.lean) · 186 lines · [Study](../papers/relay-2026-12-31/Draft-R472/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R472/Visits-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Visits472.joint_sign`](../papers/relay-2026-12-31/Draft-R472/Visits.lean#L15) | — | — |
| [`Visits472.balanced`](../papers/relay-2026-12-31/Draft-R472/Visits.lean#L21) | — | — |
| [`Visits472.trace_flip`](../papers/relay-2026-12-31/Draft-R472/Visits.lean#L27) | — | — |
| [`Visits472.single_vanish`](../papers/relay-2026-12-31/Draft-R472/Visits.lean#L36) | — | — |
| [`Visits472.two_vanish`](../papers/relay-2026-12-31/Draft-R472/Visits.lean#L53) | — | — |
| [`Visits472.weighted_square`](../papers/relay-2026-12-31/Draft-R472/Visits.lean#L79) | — | — |
| [`Visits472.selects_four`](../papers/relay-2026-12-31/Draft-R472/Visits.lean#L89) | — | — |
| [`Visits472.history_nonnegative`](../papers/relay-2026-12-31/Draft-R472/Visits.lean#L139) | — | — |
| [`Visits472.history_contrast`](../papers/relay-2026-12-31/Draft-R472/Visits.lean#L145) | — | — |
| [`Visits472.mixture_fraction`](../papers/relay-2026-12-31/Draft-R472/Visits.lean#L155) | — | — |
| [`Visits472.score`](../papers/relay-2026-12-31/Draft-R472/Visits.lean#L158) | — | — |
| [`Visits472.saturation`](../papers/relay-2026-12-31/Draft-R472/Visits.lean#L161) | — | — |
| [`Visits472.visit_probabilities`](../papers/relay-2026-12-31/Draft-R472/Visits.lean#L168) | — | — |

## Draft-R473.Profile

[Open `papers/relay-2026-12-31/Draft-R473/Profile.lean`](../papers/relay-2026-12-31/Draft-R473/Profile.lean) · 140 lines · [Study](../papers/relay-2026-12-31/Draft-R473/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R473/Profile-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Profile473.bounded`](../papers/relay-2026-12-31/Draft-R473/Profile.lean#L12) | — | — |
| [`Profile473.flat_count`](../papers/relay-2026-12-31/Draft-R473/Profile.lean#L18) | — | — |
| [`Profile473.whole_turns`](../papers/relay-2026-12-31/Draft-R473/Profile.lean#L23) | — | — |
| [`Profile473.prefix_count`](../papers/relay-2026-12-31/Draft-R473/Profile.lean#L36) | — | — |
| [`Profile473.mismatch`](../papers/relay-2026-12-31/Draft-R473/Profile.lean#L46) | — | — |
| [`Profile473.paired_values`](../papers/relay-2026-12-31/Draft-R473/Profile.lean#L60) | — | — |
| [`Profile473.paired_prefix`](../papers/relay-2026-12-31/Draft-R473/Profile.lean#L69) | — | — |
| [`Profile473.first_negative`](../papers/relay-2026-12-31/Draft-R473/Profile.lean#L77) | — | — |
| [`Profile473.distinguish`](../papers/relay-2026-12-31/Draft-R473/Profile.lean#L89) | — | — |
| [`Profile473.two_windows`](../papers/relay-2026-12-31/Draft-R473/Profile.lean#L99) | The first two length-m windows overlap in m-1 increments. | — |
| [`Profile473.minimax_rule`](../papers/relay-2026-12-31/Draft-R473/Profile.lean#L105) | — | — |
| [`Profile473.bias`](../papers/relay-2026-12-31/Draft-R473/Profile.lean#L111) | — | — |
| [`Profile473.gap_budget`](../papers/relay-2026-12-31/Draft-R473/Profile.lean#L117) | — | — |
| [`Profile473.plateau`](../papers/relay-2026-12-31/Draft-R473/Profile.lean#L120) | — | — |

## Draft-R473.Reach

[Open `papers/relay-2026-12-31/Draft-R473/Reach.lean`](../papers/relay-2026-12-31/Draft-R473/Reach.lean) · 168 lines · [Study](../papers/relay-2026-12-31/Draft-R473/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R473/Reach-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Reach473.rectangle`](../papers/relay-2026-12-31/Draft-R473/Reach.lean#L12) | — | — |
| [`Reach473.optimal`](../papers/relay-2026-12-31/Draft-R473/Reach.lean#L21) | — | — |
| [`Reach473.sum_cap`](../papers/relay-2026-12-31/Draft-R473/Reach.lean#L38) | — | — |
| [`Reach473.one_path`](../papers/relay-2026-12-31/Draft-R473/Reach.lean#L50) | — | — |
| [`Reach473.calibrated`](../papers/relay-2026-12-31/Draft-R473/Reach.lean#L66) | — | — |
| [`Reach473.closed_pair`](../papers/relay-2026-12-31/Draft-R473/Reach.lean#L77) | — | — |
| [`Reach473.high_sum`](../papers/relay-2026-12-31/Draft-R473/Reach.lean#L97) | — | — |
| [`Reach473.opposite_orders`](../papers/relay-2026-12-31/Draft-R473/Reach.lean#L101) | — | — |
| [`Reach473.opposite_signs`](../papers/relay-2026-12-31/Draft-R473/Reach.lean#L108) | — | — |
| [`Reach473.shortfall`](../papers/relay-2026-12-31/Draft-R473/Reach.lean#L113) | — | — |
| [`Reach473.perfect_known`](../papers/relay-2026-12-31/Draft-R473/Reach.lean#L117) | — | — |
| [`Reach473.perfect_blind`](../papers/relay-2026-12-31/Draft-R473/Reach.lean#L122) | — | — |
| [`Reach473.before_reach`](../papers/relay-2026-12-31/Draft-R473/Reach.lean#L127) | — | — |
| [`Reach473.first_read`](../papers/relay-2026-12-31/Draft-R473/Reach.lean#L131) | — | — |
| [`Reach473.worked`](../papers/relay-2026-12-31/Draft-R473/Reach.lean#L135) | — | — |

## Draft-R474.Memory

[Open `papers/relay-2026-12-31/Draft-R474/Memory.lean`](../papers/relay-2026-12-31/Draft-R474/Memory.lean) · 108 lines · [Study](../papers/relay-2026-12-31/Draft-R474/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R474/Memory-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Memory474.twice`](../papers/relay-2026-12-31/Draft-R474/Memory.lean#L23) | — | — |
| [`Memory474.alternate`](../papers/relay-2026-12-31/Draft-R474/Memory.lean#L27) | — | — |
| [`Memory474.undo`](../papers/relay-2026-12-31/Draft-R474/Memory.lean#L37) | — | — |
| [`Memory474.advance`](../papers/relay-2026-12-31/Draft-R474/Memory.lean#L41) | — | — |
| [`Memory474.retreat`](../papers/relay-2026-12-31/Draft-R474/Memory.lean#L49) | — | — |
| [`Memory474.seam`](../papers/relay-2026-12-31/Draft-R474/Memory.lean#L53) | — | — |
| [`Memory474.local_read`](../papers/relay-2026-12-31/Draft-R474/Memory.lean#L58) | — | — |
| [`Memory474.one_lap`](../papers/relay-2026-12-31/Draft-R474/Memory.lean#L62) | — | — |
| [`Memory474.different_sheets`](../papers/relay-2026-12-31/Draft-R474/Memory.lean#L66) | — | — |
| [`Memory474.free_launch`](../papers/relay-2026-12-31/Draft-R474/Memory.lean#L70) | — | — |
| [`Memory474.two_records`](../papers/relay-2026-12-31/Draft-R474/Memory.lean#L77) | — | — |
| [`Memory474.plus_sent`](../papers/relay-2026-12-31/Draft-R474/Memory.lean#L84) | — | — |
| [`Memory474.plus_returned`](../papers/relay-2026-12-31/Draft-R474/Memory.lean#L87) | — | — |
| [`Memory474.cannot_store_first_crossing`](../papers/relay-2026-12-31/Draft-R474/Memory.lean#L90) | — | — |

## Draft-R474.Mirror

[Open `papers/relay-2026-12-31/Draft-R474/Mirror.lean`](../papers/relay-2026-12-31/Draft-R474/Mirror.lean) · 138 lines · [Study](../papers/relay-2026-12-31/Draft-R474/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R474/Mirror-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Mirror474.gap_sign`](../papers/relay-2026-12-31/Draft-R474/Mirror.lean#L15) | — | — |
| [`Mirror474.mirror_left`](../papers/relay-2026-12-31/Draft-R474/Mirror.lean#L18) | — | — |
| [`Mirror474.mirror_right`](../papers/relay-2026-12-31/Draft-R474/Mirror.lean#L24) | — | — |
| [`Mirror474.repeated_cancel`](../papers/relay-2026-12-31/Draft-R474/Mirror.lean#L30) | — | — |
| [`Mirror474.matched`](../papers/relay-2026-12-31/Draft-R474/Mirror.lean#L37) | — | — |
| [`Mirror474.flip_first_hop`](../papers/relay-2026-12-31/Draft-R474/Mirror.lean#L41) | — | — |
| [`Mirror474.second_order`](../papers/relay-2026-12-31/Draft-R474/Mirror.lean#L48) | — | — |
| [`Mirror474.conjugation`](../papers/relay-2026-12-31/Draft-R474/Mirror.lean#L52) | — | — |
| [`Mirror474.growth`](../papers/relay-2026-12-31/Draft-R474/Mirror.lean#L60) | — | — |
| [`Mirror474.gain`](../papers/relay-2026-12-31/Draft-R474/Mirror.lean#L70) | — | — |
| [`Mirror474.transmission`](../papers/relay-2026-12-31/Draft-R474/Mirror.lean#L79) | — | — |
| [`Mirror474.hilbert_budget`](../papers/relay-2026-12-31/Draft-R474/Mirror.lean#L87) | — | — |
| [`Mirror474.next_budget`](../papers/relay-2026-12-31/Draft-R474/Mirror.lean#L91) | — | — |
| [`Mirror474.drift`](../papers/relay-2026-12-31/Draft-R474/Mirror.lean#L94) | — | — |
| [`Mirror474.guarded_mass`](../papers/relay-2026-12-31/Draft-R474/Mirror.lean#L102) | — | — |
| [`Mirror474.angular_error`](../papers/relay-2026-12-31/Draft-R474/Mirror.lean#L107) | — | — |

## Draft-R475.Relation

[Open `papers/relay-2026-12-31/Draft-R475/Relation.lean`](../papers/relay-2026-12-31/Draft-R475/Relation.lean) · 124 lines · [Study](../papers/relay-2026-12-31/Draft-R475/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R475/Relation-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Relation475.orientation`](../papers/relay-2026-12-31/Draft-R475/Relation.lean#L10) | — | — |
| [`Relation475.sheet`](../papers/relay-2026-12-31/Draft-R475/Relation.lean#L13) | — | — |
| [`Relation475.split`](../papers/relay-2026-12-31/Draft-R475/Relation.lean#L16) | — | — |
| [`Relation475.swap_commutes`](../papers/relay-2026-12-31/Draft-R475/Relation.lean#L18) | — | — |
| [`Relation475.singlet`](../papers/relay-2026-12-31/Draft-R475/Relation.lean#L21) | — | — |
| [`Relation475.parity`](../papers/relay-2026-12-31/Draft-R475/Relation.lean#L27) | — | — |
| [`Relation475.coherence`](../papers/relay-2026-12-31/Draft-R475/Relation.lean#L30) | — | — |
| [`Relation475.cost_single`](../papers/relay-2026-12-31/Draft-R475/Relation.lean#L33) | — | — |
| [`Relation475.coupling`](../papers/relay-2026-12-31/Draft-R475/Relation.lean#L36) | — | — |
| [`Relation475.hidden`](../papers/relay-2026-12-31/Draft-R475/Relation.lean#L49) | — | — |
| [`Relation475.bound`](../papers/relay-2026-12-31/Draft-R475/Relation.lean#L52) | — | — |
| [`Relation475.restoration`](../papers/relay-2026-12-31/Draft-R475/Relation.lean#L56) | — | — |
| [`Relation475.unbalanced`](../papers/relay-2026-12-31/Draft-R475/Relation.lean#L60) | — | — |
| [`Relation475.shrinking`](../papers/relay-2026-12-31/Draft-R475/Relation.lean#L63) | — | — |
| [`Relation475.sharp`](../papers/relay-2026-12-31/Draft-R475/Relation.lean#L76) | — | — |
| [`Relation475.paired_probability`](../papers/relay-2026-12-31/Draft-R475/Relation.lean#L89) | — | — |
| [`Relation475.cell_limit`](../papers/relay-2026-12-31/Draft-R475/Relation.lean#L95) | — | — |
| [`Relation475.two_local`](../papers/relay-2026-12-31/Draft-R475/Relation.lean#L100) | — | — |

## Draft-R475.Repeat

[Open `papers/relay-2026-12-31/Draft-R475/Repeat.lean`](../papers/relay-2026-12-31/Draft-R475/Repeat.lean) · 84 lines · [Study](../papers/relay-2026-12-31/Draft-R475/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R475/Repeat-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Repeat475.protected_projection`](../papers/relay-2026-12-31/Draft-R475/Repeat.lean#L13) | — | — |
| [`Repeat475.overlap_bound`](../papers/relay-2026-12-31/Draft-R475/Repeat.lean#L17) | — | — |
| [`Repeat475.initial`](../papers/relay-2026-12-31/Draft-R475/Repeat.lean#L24) | — | — |
| [`Repeat475.overlap_trace`](../papers/relay-2026-12-31/Draft-R475/Repeat.lean#L28) | — | — |
| [`Repeat475.protected_weight`](../papers/relay-2026-12-31/Draft-R475/Repeat.lean#L40) | — | — |
| [`Repeat475.all_reads`](../papers/relay-2026-12-31/Draft-R475/Repeat.lean#L48) | — | — |
| [`Repeat475.project_both`](../papers/relay-2026-12-31/Draft-R475/Repeat.lean#L62) | — | — |
| [`Repeat475.projected_drift`](../papers/relay-2026-12-31/Draft-R475/Repeat.lean#L65) | — | — |
| [`Repeat475.phase_unit`](../papers/relay-2026-12-31/Draft-R475/Repeat.lean#L68) | — | — |
| [`Repeat475.interval`](../papers/relay-2026-12-31/Draft-R475/Repeat.lean#L70) | — | — |

## Draft-R476.Charge

[Open `papers/relay-2026-12-31/Draft-R476/Charge.lean`](../papers/relay-2026-12-31/Draft-R476/Charge.lean) · 129 lines · [Study](../papers/relay-2026-12-31/Draft-R476/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R476/Charge-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Charge476.hop`](../papers/relay-2026-12-31/Draft-R476/Charge.lean#L9) | — | — |
| [`Charge476.joint_charge`](../papers/relay-2026-12-31/Draft-R476/Charge.lean#L13) | — | — |
| [`Charge476.closed_endpoint`](../papers/relay-2026-12-31/Draft-R476/Charge.lean#L19) | — | — |
| [`Charge476.separated`](../papers/relay-2026-12-31/Draft-R476/Charge.lean#L22) | — | — |
| [`Charge476.matched`](../papers/relay-2026-12-31/Draft-R476/Charge.lean#L25) | — | — |
| [`Charge476.conserve`](../papers/relay-2026-12-31/Draft-R476/Charge.lean#L28) | — | — |
| [`Charge476.defect`](../papers/relay-2026-12-31/Draft-R476/Charge.lean#L39) | — | — |
| [`Charge476.overlap`](../papers/relay-2026-12-31/Draft-R476/Charge.lean#L49) | — | — |
| [`Charge476.perfect`](../papers/relay-2026-12-31/Draft-R476/Charge.lean#L57) | — | — |
| [`Charge476.minimax_bound`](../papers/relay-2026-12-31/Draft-R476/Charge.lean#L74) | — | — |
| [`Charge476.two_step`](../papers/relay-2026-12-31/Draft-R476/Charge.lean#L84) | — | — |
| [`Charge476.off_diagonal`](../papers/relay-2026-12-31/Draft-R476/Charge.lean#L87) | — | — |
| [`Charge476.limiting_bias`](../papers/relay-2026-12-31/Draft-R476/Charge.lean#L91) | — | — |
| [`Charge476.one_carrier`](../papers/relay-2026-12-31/Draft-R476/Charge.lean#L94) | — | — |
| [`Charge476.below_target`](../papers/relay-2026-12-31/Draft-R476/Charge.lean#L109) | — | — |
| [`Charge476.reaches_target`](../papers/relay-2026-12-31/Draft-R476/Charge.lean#L110) | — | — |

## Draft-R476.Pointer

[Open `papers/relay-2026-12-31/Draft-R476/Pointer.lean`](../papers/relay-2026-12-31/Draft-R476/Pointer.lean) · 122 lines · [Study](../papers/relay-2026-12-31/Draft-R476/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R476/Pointer-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Pointer476.ideal_copy`](../papers/relay-2026-12-31/Draft-R476/Pointer.lean#L43) | — | — |
| [`Pointer476.gates_commute`](../papers/relay-2026-12-31/Draft-R476/Pointer.lean#L48) | — | — |
| [`Pointer476.plus_path`](../papers/relay-2026-12-31/Draft-R476/Pointer.lean#L54) | — | — |
| [`Pointer476.minus_path`](../papers/relay-2026-12-31/Draft-R476/Pointer.lean#L60) | — | — |
| [`Pointer476.ideal_plus`](../papers/relay-2026-12-31/Draft-R476/Pointer.lean#L66) | — | — |
| [`Pointer476.ideal_minus`](../papers/relay-2026-12-31/Draft-R476/Pointer.lean#L71) | — | — |
| [`Pointer476.nophase`](../papers/relay-2026-12-31/Draft-R476/Pointer.lean#L76) | — | — |
| [`Pointer476.two_pass`](../papers/relay-2026-12-31/Draft-R476/Pointer.lean#L79) | — | — |
| [`Pointer476.output_zero`](../papers/relay-2026-12-31/Draft-R476/Pointer.lean#L82) | — | — |
| [`Pointer476.fold_sign`](../papers/relay-2026-12-31/Draft-R476/Pointer.lean#L88) | — | — |
| [`Pointer476.first_difference`](../papers/relay-2026-12-31/Draft-R476/Pointer.lean#L93) | — | — |
| [`Pointer476.contraction`](../papers/relay-2026-12-31/Draft-R476/Pointer.lean#L96) | — | — |
| [`Pointer476.ideal_cycle`](../papers/relay-2026-12-31/Draft-R476/Pointer.lean#L103) | — | — |

## Draft-R476.Schedule

[Open `papers/relay-2026-12-31/Draft-R476/Schedule.lean`](../papers/relay-2026-12-31/Draft-R476/Schedule.lean) · 65 lines · [Study](../papers/relay-2026-12-31/Draft-R476/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R476/Schedule-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Schedule476.crossing`](../papers/relay-2026-12-31/Draft-R476/Schedule.lean#L9) | — | — |
| [`Schedule476.shift`](../papers/relay-2026-12-31/Draft-R476/Schedule.lean#L15) | — | — |
| [`Schedule476.separation`](../papers/relay-2026-12-31/Draft-R476/Schedule.lean#L25) | — | — |
| [`Schedule476.diameter_bound`](../papers/relay-2026-12-31/Draft-R476/Schedule.lean#L28) | — | — |
| [`Schedule476.purity`](../papers/relay-2026-12-31/Draft-R476/Schedule.lean#L36) | — | — |
| [`Schedule476.full_clock`](../papers/relay-2026-12-31/Draft-R476/Schedule.lean#L45) | — | — |
| [`Schedule476.phase_doubling`](../papers/relay-2026-12-31/Draft-R476/Schedule.lean#L50) | — | — |
| [`Schedule476.duration`](../papers/relay-2026-12-31/Draft-R476/Schedule.lean#L53) | — | — |

## Draft-R477.Static

[Open `papers/relay-2026-12-31/Draft-R477/Static.lean`](../papers/relay-2026-12-31/Draft-R477/Static.lean) · 90 lines · [Study](../papers/relay-2026-12-31/Draft-R477/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R477/Static-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Static477.opposite`](../papers/relay-2026-12-31/Draft-R477/Static.lean#L13) | — | — |
| [`Static477.reverse`](../papers/relay-2026-12-31/Draft-R477/Static.lean#L19) | — | — |
| [`Static477.dispersion`](../papers/relay-2026-12-31/Draft-R477/Static.lean#L30) | — | — |
| [`Static477.equal_modes`](../papers/relay-2026-12-31/Draft-R477/Static.lean#L34) | — | — |
| [`Static477.pair_product`](../papers/relay-2026-12-31/Draft-R477/Static.lean#L37) | — | — |
| [`Static477.trace_product`](../papers/relay-2026-12-31/Draft-R477/Static.lean#L41) | — | — |
| [`Static477.double_angle`](../papers/relay-2026-12-31/Draft-R477/Static.lean#L44) | — | — |
| [`Static477.mixed_angle`](../papers/relay-2026-12-31/Draft-R477/Static.lean#L47) | — | — |
| [`Static477.pointer_sign`](../papers/relay-2026-12-31/Draft-R477/Static.lean#L50) | — | — |
| [`Static477.joint_lower`](../papers/relay-2026-12-31/Draft-R477/Static.lean#L53) | — | — |
| [`Static477.copy_twice`](../papers/relay-2026-12-31/Draft-R477/Static.lean#L59) | — | — |
| [`Static477.single_unknown`](../papers/relay-2026-12-31/Draft-R477/Static.lean#L62) | — | — |
| [`Static477.joint_unknown`](../papers/relay-2026-12-31/Draft-R477/Static.lean#L66) | — | — |
| [`Static477.single_leak`](../papers/relay-2026-12-31/Draft-R477/Static.lean#L72) | — | — |

## Draft-R477.Time

[Open `papers/relay-2026-12-31/Draft-R477/Time.lean`](../papers/relay-2026-12-31/Draft-R477/Time.lean) · 66 lines · [Study](../papers/relay-2026-12-31/Draft-R477/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R477/Time-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Time477.exchange`](../papers/relay-2026-12-31/Draft-R477/Time.lean#L9) | — | — |
| [`Time477.vanishing`](../papers/relay-2026-12-31/Draft-R477/Time.lean#L13) | — | — |
| [`Time477.mixed`](../papers/relay-2026-12-31/Draft-R477/Time.lean#L15) | — | — |
| [`Time477.telescope`](../papers/relay-2026-12-31/Draft-R477/Time.lean#L18) | — | — |
| [`Time477.weighted`](../papers/relay-2026-12-31/Draft-R477/Time.lean#L26) | — | — |
| [`Time477.finite_window`](../papers/relay-2026-12-31/Draft-R477/Time.lean#L35) | — | — |
| [`Time477.numerical`](../papers/relay-2026-12-31/Draft-R477/Time.lean#L39) | — | — |
| [`Time477.separation`](../papers/relay-2026-12-31/Draft-R477/Time.lean#L41) | — | — |
| [`Time477.exact_loss`](../papers/relay-2026-12-31/Draft-R477/Time.lean#L48) | — | — |
| [`Time477.product`](../papers/relay-2026-12-31/Draft-R477/Time.lean#L51) | — | — |

## Draft-R478.Rates

[Open `papers/relay-2026-12-31/Draft-R478/Rates.lean`](../papers/relay-2026-12-31/Draft-R478/Rates.lean) · 160 lines · [Study](../papers/relay-2026-12-31/Draft-R478/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R478/Rates-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Rates478.subset_test`](../papers/relay-2026-12-31/Draft-R478/Rates.lean#L22) | — | — |
| [`Rates478.unit`](../papers/relay-2026-12-31/Draft-R478/Rates.lean#L67) | — | — |
| [`Rates478.separates`](../papers/relay-2026-12-31/Draft-R478/Rates.lean#L73) | — | — |
| [`Rates478.no_clock_mode`](../papers/relay-2026-12-31/Draft-R478/Rates.lean#L88) | — | — |
| [`Rates478.mode_from_relation`](../papers/relay-2026-12-31/Draft-R478/Rates.lean#L123) | — | — |
| [`Rates478.minimal_signs`](../papers/relay-2026-12-31/Draft-R478/Rates.lean#L129) | — | — |
| [`Rates478.three_counters`](../papers/relay-2026-12-31/Draft-R478/Rates.lean#L132) | — | — |
| [`Rates478.binary_rates`](../papers/relay-2026-12-31/Draft-R478/Rates.lean#L135) | — | — |
| [`Rates478.cubic`](../papers/relay-2026-12-31/Draft-R478/Rates.lean#L139) | — | — |
| [`Rates478.dominant`](../papers/relay-2026-12-31/Draft-R478/Rates.lean#L141) | — | — |

## Draft-R478.Recovery

[Open `papers/relay-2026-12-31/Draft-R478/Recovery.lean`](../papers/relay-2026-12-31/Draft-R478/Recovery.lean) · 62 lines · [Study](../papers/relay-2026-12-31/Draft-R478/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R478/Recovery-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Recovery478.isolate`](../papers/relay-2026-12-31/Draft-R478/Recovery.lean#L11) | — | — |
| [`Recovery478.no_offset`](../papers/relay-2026-12-31/Draft-R478/Recovery.lean#L22) | — | — |
| [`Recovery478.difference`](../papers/relay-2026-12-31/Draft-R478/Recovery.lean#L29) | — | — |
| [`Recovery478.variance`](../papers/relay-2026-12-31/Draft-R478/Recovery.lean#L35) | — | — |
| [`Recovery478.sample_gap`](../papers/relay-2026-12-31/Draft-R478/Recovery.lean#L41) | — | — |
| [`Recovery478.block_bound`](../papers/relay-2026-12-31/Draft-R478/Recovery.lean#L44) | — | — |
| [`Recovery478.majority_bound`](../papers/relay-2026-12-31/Draft-R478/Recovery.lean#L46) | — | — |
| [`Recovery478.two_clocks`](../papers/relay-2026-12-31/Draft-R478/Recovery.lean#L50) | — | — |

## Draft-R478.Shared

[Open `papers/relay-2026-12-31/Draft-R478/Shared.lean`](../papers/relay-2026-12-31/Draft-R478/Shared.lean) · 97 lines · [Study](../papers/relay-2026-12-31/Draft-R478/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R478/Shared-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Shared478.balanced`](../papers/relay-2026-12-31/Draft-R478/Shared.lean#L12) | — | — |
| [`Shared478.at_time`](../papers/relay-2026-12-31/Draft-R478/Shared.lean#L15) | — | — |
| [`Shared478.weighted_pair`](../papers/relay-2026-12-31/Draft-R478/Shared.lean#L18) | — | — |
| [`Shared478.independent`](../papers/relay-2026-12-31/Draft-R478/Shared.lean#L29) | — | — |
| [`Shared478.shared`](../papers/relay-2026-12-31/Draft-R478/Shared.lean#L35) | — | — |
| [`Shared478.angle_cross`](../papers/relay-2026-12-31/Draft-R478/Shared.lean#L48) | — | — |
| [`Shared478.overlap_real`](../papers/relay-2026-12-31/Draft-R478/Shared.lean#L52) | — | — |
| [`Shared478.signed_square`](../papers/relay-2026-12-31/Draft-R478/Shared.lean#L56) | — | — |
| [`Shared478.six_shells`](../papers/relay-2026-12-31/Draft-R478/Shared.lean#L66) | — | — |
| [`Shared478.accuracy`](../papers/relay-2026-12-31/Draft-R478/Shared.lean#L75) | — | — |
| [`Shared478.threshold`](../papers/relay-2026-12-31/Draft-R478/Shared.lean#L79) | — | — |

## Draft-R478.Window

[Open `papers/relay-2026-12-31/Draft-R478/Window.lean`](../papers/relay-2026-12-31/Draft-R478/Window.lean) · 73 lines · [Study](../papers/relay-2026-12-31/Draft-R478/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R478/Window-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Window478.projection`](../papers/relay-2026-12-31/Draft-R478/Window.lean#L11) | — | — |
| [`Window478.residual`](../papers/relay-2026-12-31/Draft-R478/Window.lean#L24) | — | — |
| [`Window478.jitter`](../papers/relay-2026-12-31/Draft-R478/Window.lean#L30) | — | — |
| [`Window478.decision`](../papers/relay-2026-12-31/Draft-R478/Window.lean#L33) | — | — |
| [`Window478.exponents`](../papers/relay-2026-12-31/Draft-R478/Window.lean#L39) | — | — |
| [`Window478.product_bound`](../papers/relay-2026-12-31/Draft-R478/Window.lean#L48) | — | — |
| [`Window478.linked_bound`](../papers/relay-2026-12-31/Draft-R478/Window.lean#L52) | — | — |
| [`Window478.counts`](../papers/relay-2026-12-31/Draft-R478/Window.lean#L58) | — | — |
| [`Window478.square_lag`](../papers/relay-2026-12-31/Draft-R478/Window.lean#L61) | — | — |

## Draft-R479.Cost

[Open `papers/relay-2026-12-31/Draft-R479/Cost.lean`](../papers/relay-2026-12-31/Draft-R479/Cost.lean) · 361 lines · [Study](../papers/relay-2026-12-31/Draft-R479/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R479/Cost-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Cost479.unit`](../papers/relay-2026-12-31/Draft-R479/Cost.lean#L31) | — | — |
| [`Cost479.twice_projection`](../papers/relay-2026-12-31/Draft-R479/Cost.lean#L38) | — | — |
| [`Cost479.bank_bound`](../papers/relay-2026-12-31/Draft-R479/Cost.lean#L50) | — | — |
| [`Cost479.projected_cost`](../papers/relay-2026-12-31/Draft-R479/Cost.lean#L67) | — | — |
| [`Cost479.relation_twice`](../papers/relay-2026-12-31/Draft-R479/Cost.lean#L72) | — | — |
| [`Cost479.signed_expand`](../papers/relay-2026-12-31/Draft-R479/Cost.lean#L92) | — | — |
| [`Cost479.total_expand`](../papers/relay-2026-12-31/Draft-R479/Cost.lean#L98) | — | — |
| [`Cost479.test_vectors`](../papers/relay-2026-12-31/Draft-R479/Cost.lean#L109) | — | — |
| [`Cost479.signed_coordinate`](../papers/relay-2026-12-31/Draft-R479/Cost.lean#L119) | — | — |
| [`Cost479.isolate_coordinate`](../papers/relay-2026-12-31/Draft-R479/Cost.lean#L126) | — | — |
| [`Cost479.survival_test`](../papers/relay-2026-12-31/Draft-R479/Cost.lean#L137) | — | — |
| [`Cost479.same_survival`](../papers/relay-2026-12-31/Draft-R479/Cost.lean#L155) | — | — |
| [`Cost479.witness`](../papers/relay-2026-12-31/Draft-R479/Cost.lean#L163) | — | — |
| [`Cost479.lower_bound`](../papers/relay-2026-12-31/Draft-R479/Cost.lean#L173) | — | — |
| [`Cost479.retained_sum`](../papers/relay-2026-12-31/Draft-R479/Cost.lean#L184) | — | — |
| [`Cost479.exact_count`](../papers/relay-2026-12-31/Draft-R479/Cost.lean#L203) | — | — |
| [`Cost479.mark_column`](../papers/relay-2026-12-31/Draft-R479/Cost.lean#L209) | — | — |
| [`Cost479.mark_test`](../papers/relay-2026-12-31/Draft-R479/Cost.lean#L219) | — | — |
| [`Cost479.budget_iff`](../papers/relay-2026-12-31/Draft-R479/Cost.lean#L232) | — | — |
| [`Cost479.least_cost`](../papers/relay-2026-12-31/Draft-R479/Cost.lean#L244) | — | — |
| [`Cost479.costs_in_box`](../papers/relay-2026-12-31/Draft-R479/Cost.lean#L261) | — | — |
| [`Cost479.scores`](../papers/relay-2026-12-31/Draft-R479/Cost.lean#L280) | — | — |
| [`Cost479.translate`](../papers/relay-2026-12-31/Draft-R479/Cost.lean#L290) | — | — |
| [`Cost479.no_common_in_box`](../papers/relay-2026-12-31/Draft-R479/Cost.lean#L304) | — | — |
| [`Cost479.orientation_gap`](../papers/relay-2026-12-31/Draft-R479/Cost.lean#L326) | — | — |

## Draft-R479.Joint

[Open `papers/relay-2026-12-31/Draft-R479/Joint.lean`](../papers/relay-2026-12-31/Draft-R479/Joint.lean) · 86 lines · [Study](../papers/relay-2026-12-31/Draft-R479/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R479/Joint-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Joint479.high_upper`](../papers/relay-2026-12-31/Draft-R479/Joint.lean#L11) | — | — |
| [`Joint479.high_lower`](../papers/relay-2026-12-31/Draft-R479/Joint.lean#L25) | — | — |
| [`Joint479.source_gap`](../papers/relay-2026-12-31/Draft-R479/Joint.lean#L36) | — | — |
| [`Joint479.inversion`](../papers/relay-2026-12-31/Draft-R479/Joint.lean#L49) | — | — |
| [`Joint479.signs`](../papers/relay-2026-12-31/Draft-R479/Joint.lean#L54) | — | — |
| [`Joint479.triple`](../papers/relay-2026-12-31/Draft-R479/Joint.lean#L57) | — | — |
| [`Joint479.phases`](../papers/relay-2026-12-31/Draft-R479/Joint.lean#L61) | — | — |
| [`Joint479.classify`](../papers/relay-2026-12-31/Draft-R479/Joint.lean#L65) | — | — |
| [`Joint479.sample_exponent`](../papers/relay-2026-12-31/Draft-R479/Joint.lean#L73) | — | — |

## Draft-R479.Profile

[Open `papers/relay-2026-12-31/Draft-R479/Profile.lean`](../papers/relay-2026-12-31/Draft-R479/Profile.lean) · 377 lines · [Study](../papers/relay-2026-12-31/Draft-R479/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R479/Profile-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Profile479.negate`](../papers/relay-2026-12-31/Draft-R479/Profile.lean#L38) | — | — |
| [`Profile479.half_relation`](../papers/relay-2026-12-31/Draft-R479/Profile.lean#L42) | — | — |
| [`Profile479.split_halves`](../papers/relay-2026-12-31/Draft-R479/Profile.lean#L55) | — | — |
| [`Profile479.split_relation`](../papers/relay-2026-12-31/Draft-R479/Profile.lean#L108) | — | — |
| [`Profile479.lower_neg`](../papers/relay-2026-12-31/Draft-R479/Profile.lean#L114) | — | — |
| [`Profile479.full_alternative`](../papers/relay-2026-12-31/Draft-R479/Profile.lean#L127) | — | — |
| [`Profile479.sum_skip`](../papers/relay-2026-12-31/Draft-R479/Profile.lean#L144) | — | — |
| [`Profile479.parity_skip`](../papers/relay-2026-12-31/Draft-R479/Profile.lean#L159) | — | — |
| [`Profile479.query_full`](../papers/relay-2026-12-31/Draft-R479/Profile.lean#L174) | — | — |
| [`Profile479.query_unique`](../papers/relay-2026-12-31/Draft-R479/Profile.lean#L179) | — | — |
| [`Profile479.sum_bounds`](../papers/relay-2026-12-31/Draft-R479/Profile.lean#L196) | — | — |
| [`Profile479.saturated`](../papers/relay-2026-12-31/Draft-R479/Profile.lean#L211) | — | — |
| [`Profile479.column_full`](../papers/relay-2026-12-31/Draft-R479/Profile.lean#L233) | — | — |
| [`Profile479.aligned`](../papers/relay-2026-12-31/Draft-R479/Profile.lean#L238) | — | — |
| [`Profile479.project_leaf`](../papers/relay-2026-12-31/Draft-R479/Profile.lean#L267) | — | — |
| [`Profile479.one_leaf`](../papers/relay-2026-12-31/Draft-R479/Profile.lean#L286) | — | — |
| [`Profile479.surviving_modes`](../papers/relay-2026-12-31/Draft-R479/Profile.lean#L311) | — | — |
| [`Profile479.profile_hit`](../papers/relay-2026-12-31/Draft-R479/Profile.lean#L334) | — | — |

## Draft-R479.Vote

[Open `papers/relay-2026-12-31/Draft-R479/Vote.lean`](../papers/relay-2026-12-31/Draft-R479/Vote.lean) · 241 lines · [Study](../papers/relay-2026-12-31/Draft-R479/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R479/Vote-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Vote479.positive`](../papers/relay-2026-12-31/Draft-R479/Vote.lean#L19) | — | — |
| [`Vote479.opposite`](../papers/relay-2026-12-31/Draft-R479/Vote.lean#L23) | — | — |
| [`Vote479.exclusive`](../papers/relay-2026-12-31/Draft-R479/Vote.lean#L27) | — | — |
| [`Vote479.unique_winner`](../papers/relay-2026-12-31/Draft-R479/Vote.lean#L41) | — | — |
| [`Vote479.signs`](../papers/relay-2026-12-31/Draft-R479/Vote.lean#L49) | — | — |
| [`Vote479.score_square`](../papers/relay-2026-12-31/Draft-R479/Vote.lean#L51) | — | — |
| [`Vote479.sign_factor`](../papers/relay-2026-12-31/Draft-R479/Vote.lean#L55) | — | — |
| [`Vote479.trial`](../papers/relay-2026-12-31/Draft-R479/Vote.lean#L70) | — | — |
| [`Vote479.independent`](../papers/relay-2026-12-31/Draft-R479/Vote.lean#L81) | — | — |
| [`Vote479.comparison`](../papers/relay-2026-12-31/Draft-R479/Vote.lean#L87) | — | — |
| [`Vote479.both`](../papers/relay-2026-12-31/Draft-R479/Vote.lean#L107) | — | — |
| [`Vote479.exact_sum`](../papers/relay-2026-12-31/Draft-R479/Vote.lean#L128) | — | — |
| [`Vote479.skew_sum`](../papers/relay-2026-12-31/Draft-R479/Vote.lean#L132) | — | — |
| [`Vote479.direction_arithmetic`](../papers/relay-2026-12-31/Draft-R479/Vote.lean#L136) | — | — |
| [`Vote479.direction`](../papers/relay-2026-12-31/Draft-R479/Vote.lean#L152) | — | — |
| [`Vote479.finite_guarantee`](../papers/relay-2026-12-31/Draft-R479/Vote.lean#L174) | — | — |
| [`Vote479.integer_test`](../papers/relay-2026-12-31/Draft-R479/Vote.lean#L187) | — | — |
| [`Vote479.direction_unique`](../papers/relay-2026-12-31/Draft-R479/Vote.lean#L201) | — | — |
| [`Vote479.direction_guarantee`](../papers/relay-2026-12-31/Draft-R479/Vote.lean#L207) | — | — |

## Draft-R480.Cut

[Open `papers/relay-2026-12-31/Draft-R480/Cut.lean`](../papers/relay-2026-12-31/Draft-R480/Cut.lean) · 464 lines · [Study](../papers/relay-2026-12-31/Draft-R480/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R480/Cut-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Cut480.row_rank`](../papers/relay-2026-12-31/Draft-R480/Cut.lean#L40) | — | — |
| [`Cut480.read_eq`](../papers/relay-2026-12-31/Draft-R480/Cut.lean#L44) | — | — |
| [`Cut480.ker_iff`](../papers/relay-2026-12-31/Draft-R480/Cut.lean#L48) | — | — |
| [`Cut480.rows_iff`](../papers/relay-2026-12-31/Draft-R480/Cut.lean#L70) | — | — |
| [`Cut480.lists_iff`](../papers/relay-2026-12-31/Draft-R480/Cut.lean#L81) | — | — |
| [`Cut480.both_ker`](../papers/relay-2026-12-31/Draft-R480/Cut.lean#L91) | — | — |
| [`Cut480.both_rank`](../papers/relay-2026-12-31/Draft-R480/Cut.lean#L114) | — | — |
| [`Cut480.map_nullity`](../papers/relay-2026-12-31/Draft-R480/Cut.lean#L125) | — | — |
| [`Cut480.dimension`](../papers/relay-2026-12-31/Draft-R480/Cut.lean#L136) | — | — |
| [`Cut480.dimension_difference`](../papers/relay-2026-12-31/Draft-R480/Cut.lean#L147) | — | — |
| [`Cut480.works_iff`](../papers/relay-2026-12-31/Draft-R480/Cut.lean#L153) | — | — |
| [`Cut480.rank_test`](../papers/relay-2026-12-31/Draft-R480/Cut.lean#L165) | — | — |
| [`Cut480.bound`](../papers/relay-2026-12-31/Draft-R480/Cut.lean#L170) | — | — |
| [`Cut480.forced`](../papers/relay-2026-12-31/Draft-R480/Cut.lean#L177) | — | — |
| [`Cut480.unrestricted`](../papers/relay-2026-12-31/Draft-R480/Cut.lean#L183) | — | — |
| [`Cut480.at_thirteen`](../papers/relay-2026-12-31/Draft-R480/Cut.lean#L195) | — | — |
| [`Cut480.at_fourteen`](../papers/relay-2026-12-31/Draft-R480/Cut.lean#L200) | — | — |
| [`Cut480.all_inputs`](../papers/relay-2026-12-31/Draft-R480/Cut.lean#L206) | — | — |
| [`Cut480.extra_ker`](../papers/relay-2026-12-31/Draft-R480/Cut.lean#L224) | — | — |
| [`Cut480.age_test`](../papers/relay-2026-12-31/Draft-R480/Cut.lean#L240) | — | — |
| [`Cut480.avoid_zeros`](../papers/relay-2026-12-31/Draft-R480/Cut.lean#L268) | — | — |
| [`Cut480.every_age`](../papers/relay-2026-12-31/Draft-R480/Cut.lean#L290) | — | — |
| [`Cut480.attainable_iff`](../papers/relay-2026-12-31/Draft-R480/Cut.lean#L345) | — | — |
| [`Cut480.residual_ker`](../papers/relay-2026-12-31/Draft-R480/Cut.lean#L366) | — | — |
| [`Cut480.general_dimension`](../papers/relay-2026-12-31/Draft-R480/Cut.lean#L383) | — | — |
| [`Cut480.general_rank_test`](../papers/relay-2026-12-31/Draft-R480/Cut.lean#L395) | — | — |
| [`Cut480.general_bound`](../papers/relay-2026-12-31/Draft-R480/Cut.lean#L402) | — | — |
| [`Cut480.general_forced`](../papers/relay-2026-12-31/Draft-R480/Cut.lean#L428) | — | — |

## Draft-R480.Dimension

[Open `papers/relay-2026-12-31/Draft-R480/Dimension.lean`](../papers/relay-2026-12-31/Draft-R480/Dimension.lean) · 68 lines · [Study](../papers/relay-2026-12-31/Draft-R480/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R480/Dimension-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Dimension480.positive_iff`](../papers/relay-2026-12-31/Draft-R480/Dimension.lean#L8) | — | — |
| [`Dimension480.balanced`](../papers/relay-2026-12-31/Draft-R480/Dimension.lean#L31) | — | — |
| [`Dimension480.qubit`](../papers/relay-2026-12-31/Draft-R480/Dimension.lean#L35) | — | — |
| [`Dimension480.cutoff`](../papers/relay-2026-12-31/Draft-R480/Dimension.lean#L38) | — | — |
| [`Dimension480.system`](../papers/relay-2026-12-31/Draft-R480/Dimension.lean#L41) | — | — |
| [`Dimension480.generic_width`](../papers/relay-2026-12-31/Draft-R480/Dimension.lean#L44) | — | — |
| [`Dimension480.certainty`](../papers/relay-2026-12-31/Draft-R480/Dimension.lean#L53) | — | — |

## Draft-R480.Finite

[Open `papers/relay-2026-12-31/Draft-R480/Finite.lean`](../papers/relay-2026-12-31/Draft-R480/Finite.lean) · 119 lines · [Study](../papers/relay-2026-12-31/Draft-R480/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R480/Finite-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Finite480.test`](../papers/relay-2026-12-31/Draft-R480/Finite.lean#L16) | — | — |
| [`Finite480.chord`](../papers/relay-2026-12-31/Draft-R480/Finite.lean#L57) | — | — |
| [`Finite480.planes`](../papers/relay-2026-12-31/Draft-R480/Finite.lean#L62) | — | — |
| [`Finite480.scaled_bound`](../papers/relay-2026-12-31/Draft-R480/Finite.lean#L69) | — | — |
| [`Finite480.real_matrix`](../papers/relay-2026-12-31/Draft-R480/Finite.lean#L79) | — | — |
| [`Finite480.geometric`](../papers/relay-2026-12-31/Draft-R480/Finite.lean#L88) | — | — |
| [`Finite480.block_error`](../papers/relay-2026-12-31/Draft-R480/Finite.lean#L96) | — | — |

## Draft-R480.Flag

[Open `papers/relay-2026-12-31/Draft-R480/Flag.lean`](../papers/relay-2026-12-31/Draft-R480/Flag.lean) · 504 lines · [Study](../papers/relay-2026-12-31/Draft-R480/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R480/Flag-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Flag480.unit`](../papers/relay-2026-12-31/Draft-R480/Flag.lean#L22) | — | — |
| [`Flag480.separates`](../papers/relay-2026-12-31/Draft-R480/Flag.lean#L28) | — | — |
| [`Flag480.signed_expand`](../papers/relay-2026-12-31/Draft-R480/Flag.lean#L56) | — | — |
| [`Flag480.project`](../papers/relay-2026-12-31/Draft-R480/Flag.lean#L63) | — | — |
| [`Flag480.survival_iff`](../papers/relay-2026-12-31/Draft-R480/Flag.lean#L78) | — | — |
| [`Flag480.factor`](../papers/relay-2026-12-31/Draft-R480/Flag.lean#L121) | — | — |
| [`Flag480.gram_support`](../papers/relay-2026-12-31/Draft-R480/Flag.lean#L165) | — | — |
| [`Flag480.different_tag`](../papers/relay-2026-12-31/Draft-R480/Flag.lean#L177) | — | — |
| [`Flag480.shared_left`](../papers/relay-2026-12-31/Draft-R480/Flag.lean#L186) | — | — |
| [`Flag480.right_value`](../papers/relay-2026-12-31/Draft-R480/Flag.lean#L196) | — | — |
| [`Flag480.basis_local`](../papers/relay-2026-12-31/Draft-R480/Flag.lean#L212) | — | — |
| [`Flag480.block_product`](../papers/relay-2026-12-31/Draft-R480/Flag.lean#L240) | — | — |
| [`Flag480.common_basis`](../papers/relay-2026-12-31/Draft-R480/Flag.lean#L245) | — | — |
| [`Flag480.block_tags`](../papers/relay-2026-12-31/Draft-R480/Flag.lean#L249) | — | — |
| [`Flag480.basis_sector`](../papers/relay-2026-12-31/Draft-R480/Flag.lean#L262) | — | — |
| [`Flag480.cross_zero`](../papers/relay-2026-12-31/Draft-R480/Flag.lean#L273) | — | — |
| [`Flag480.cross_kept`](../papers/relay-2026-12-31/Draft-R480/Flag.lean#L283) | — | — |
| [`Flag480.conserved`](../papers/relay-2026-12-31/Draft-R480/Flag.lean#L297) | — | — |
| [`Flag480.balance_one`](../papers/relay-2026-12-31/Draft-R480/Flag.lean#L319) | — | — |
| [`Flag480.survival_reverse`](../papers/relay-2026-12-31/Draft-R480/Flag.lean#L334) | — | — |
| [`Flag480.necessary_partitions`](../papers/relay-2026-12-31/Draft-R480/Flag.lean#L340) | — | — |
| [`Flag480.uniform_mask`](../papers/relay-2026-12-31/Draft-R480/Flag.lean#L369) | — | — |
| [`Flag480.uniform_cross`](../papers/relay-2026-12-31/Draft-R480/Flag.lean#L388) | — | — |
| [`Flag480.split_basis`](../papers/relay-2026-12-31/Draft-R480/Flag.lean#L410) | — | — |
| [`Flag480.cross_block`](../papers/relay-2026-12-31/Draft-R480/Flag.lean#L420) | — | — |
| [`Flag480.flag_decomposition`](../papers/relay-2026-12-31/Draft-R480/Flag.lean#L429) | — | — |
| [`Flag480.record_only`](../papers/relay-2026-12-31/Draft-R480/Flag.lean#L441) | — | — |
| [`Flag480.keep_trace`](../papers/relay-2026-12-31/Draft-R480/Flag.lean#L457) | — | — |
| [`Flag480.source_only`](../papers/relay-2026-12-31/Draft-R480/Flag.lean#L463) | — | — |

## Draft-R480.Invariant

[Open `papers/relay-2026-12-31/Draft-R480/Invariant.lean`](../papers/relay-2026-12-31/Draft-R480/Invariant.lean) · 98 lines · [Study](../papers/relay-2026-12-31/Draft-R480/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R480/Invariant-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Invariant480.symmetric`](../papers/relay-2026-12-31/Draft-R480/Invariant.lean#L12) | — | — |
| [`Invariant480.reverse`](../papers/relay-2026-12-31/Draft-R480/Invariant.lean#L16) | — | — |
| [`Invariant480.coordinates`](../papers/relay-2026-12-31/Draft-R480/Invariant.lean#L26) | — | — |
| [`Invariant480.separate`](../papers/relay-2026-12-31/Draft-R480/Invariant.lean#L29) | — | — |
| [`Invariant480.calibrated`](../papers/relay-2026-12-31/Draft-R480/Invariant.lean#L33) | — | — |
| [`Invariant480.blind`](../papers/relay-2026-12-31/Draft-R480/Invariant.lean#L37) | — | — |
| [`Invariant480.shared_sign`](../papers/relay-2026-12-31/Draft-R480/Invariant.lean#L41) | — | — |
| [`Invariant480.scaled`](../papers/relay-2026-12-31/Draft-R480/Invariant.lean#L43) | — | — |
| [`Invariant480.signs`](../papers/relay-2026-12-31/Draft-R480/Invariant.lean#L46) | — | — |
| [`Invariant480.pure_pair`](../papers/relay-2026-12-31/Draft-R480/Invariant.lean#L52) | — | — |
| [`Invariant480.cancellation`](../papers/relay-2026-12-31/Draft-R480/Invariant.lean#L70) | — | — |
| [`Invariant480.nonnegative`](../papers/relay-2026-12-31/Draft-R480/Invariant.lean#L74) | — | — |
| [`Invariant480.length`](../papers/relay-2026-12-31/Draft-R480/Invariant.lean#L78) | — | — |
| [`Invariant480.circle_length`](../papers/relay-2026-12-31/Draft-R480/Invariant.lean#L80) | — | — |

## Draft-R480.Relation

[Open `papers/relay-2026-12-31/Draft-R480/Relation.lean`](../papers/relay-2026-12-31/Draft-R480/Relation.lean) · 119 lines · [Study](../papers/relay-2026-12-31/Draft-R480/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R480/Relation-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Relation480.determinant`](../papers/relay-2026-12-31/Draft-R480/Relation.lean#L10) | — | — |
| [`Relation480.norm_square`](../papers/relay-2026-12-31/Draft-R480/Relation.lean#L33) | — | — |
| [`Relation480.gain`](../papers/relay-2026-12-31/Draft-R480/Relation.lean#L36) | — | — |
| [`Relation480.residual`](../papers/relay-2026-12-31/Draft-R480/Relation.lean#L40) | — | — |
| [`Relation480.gap_identity`](../papers/relay-2026-12-31/Draft-R480/Relation.lean#L48) | — | — |
| [`Relation480.effect_identity`](../papers/relay-2026-12-31/Draft-R480/Relation.lean#L54) | — | — |
| [`Relation480.effect_lower`](../papers/relay-2026-12-31/Draft-R480/Relation.lean#L59) | — | — |
| [`Relation480.equality_axis`](../papers/relay-2026-12-31/Draft-R480/Relation.lean#L74) | — | — |
| [`Relation480.quadratic_cost`](../papers/relay-2026-12-31/Draft-R480/Relation.lean#L94) | — | — |

## Draft-R480.Restore

[Open `papers/relay-2026-12-31/Draft-R480/Restore.lean`](../papers/relay-2026-12-31/Draft-R480/Restore.lean) · 131 lines · [Study](../papers/relay-2026-12-31/Draft-R480/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R480/Restore-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Restore480.three_roots`](../papers/relay-2026-12-31/Draft-R480/Restore.lean#L10) | — | — |
| [`Restore480.affine_cosine`](../papers/relay-2026-12-31/Draft-R480/Restore.lean#L24) | — | — |
| [`Restore480.multiple`](../papers/relay-2026-12-31/Draft-R480/Restore.lean#L40) | — | — |
| [`Restore480.route_split`](../papers/relay-2026-12-31/Draft-R480/Restore.lean#L49) | — | — |
| [`Restore480.agreed_scalar`](../papers/relay-2026-12-31/Draft-R480/Restore.lean#L57) | — | — |
| [`Restore480.same_history`](../papers/relay-2026-12-31/Draft-R480/Restore.lean#L74) | — | — |
| [`Restore480.shared_history`](../papers/relay-2026-12-31/Draft-R480/Restore.lean#L82) | — | — |
| [`Restore480.unique_tag`](../papers/relay-2026-12-31/Draft-R480/Restore.lean#L93) | — | — |
| [`Restore480.coefficient`](../papers/relay-2026-12-31/Draft-R480/Restore.lean#L99) | — | — |
| [`Restore480.exact_upper`](../papers/relay-2026-12-31/Draft-R480/Restore.lean#L109) | — | — |
| [`Restore480.bell`](../papers/relay-2026-12-31/Draft-R480/Restore.lean#L113) | — | — |
| [`Restore480.record_flag`](../papers/relay-2026-12-31/Draft-R480/Restore.lean#L116) | — | — |

## Draft-R480.Turn

[Open `papers/relay-2026-12-31/Draft-R480/Turn.lean`](../papers/relay-2026-12-31/Draft-R480/Turn.lean) · 76 lines · [Study](../papers/relay-2026-12-31/Draft-R480/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R480/Turn-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Turn480.moments`](../papers/relay-2026-12-31/Draft-R480/Turn.lean#L10) | — | — |
| [`Turn480.power_moment`](../papers/relay-2026-12-31/Draft-R480/Turn.lean#L21) | — | — |
| [`Turn480.invert`](../papers/relay-2026-12-31/Draft-R480/Turn.lean#L24) | — | — |
| [`Turn480.propagated`](../papers/relay-2026-12-31/Draft-R480/Turn.lean#L34) | — | — |
| [`Turn480.pair_contribution`](../papers/relay-2026-12-31/Draft-R480/Turn.lean#L47) | — | — |
| [`Turn480.radius`](../papers/relay-2026-12-31/Draft-R480/Turn.lean#L53) | — | — |
| [`Turn480.sign_margin`](../papers/relay-2026-12-31/Draft-R480/Turn.lean#L55) | — | — |
| [`Turn480.exponents`](../papers/relay-2026-12-31/Draft-R480/Turn.lean#L60) | — | — |
| [`Turn480.degree`](../papers/relay-2026-12-31/Draft-R480/Turn.lean#L64) | — | — |

## Draft-R481.Balance

[Open `papers/relay-2026-12-31/Draft-R481/Balance.lean`](../papers/relay-2026-12-31/Draft-R481/Balance.lean) · 95 lines · [Study](../papers/relay-2026-12-31/Draft-R481/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R481/Balance-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Balance481.convert`](../papers/relay-2026-12-31/Draft-R481/Balance.lean#L11) | — | — |
| [`Balance481.field_cost`](../papers/relay-2026-12-31/Draft-R481/Balance.lean#L18) | — | — |
| [`Balance481.split`](../papers/relay-2026-12-31/Draft-R481/Balance.lean#L23) | — | — |
| [`Balance481.parts`](../papers/relay-2026-12-31/Draft-R481/Balance.lean#L30) | — | — |
| [`Balance481.exact`](../papers/relay-2026-12-31/Draft-R481/Balance.lean#L35) | — | — |
| [`Balance481.two_equal`](../papers/relay-2026-12-31/Draft-R481/Balance.lean#L41) | — | — |
| [`Balance481.lipschitz`](../papers/relay-2026-12-31/Draft-R481/Balance.lean#L48) | — | — |
| [`Balance481.hex`](../papers/relay-2026-12-31/Draft-R481/Balance.lean#L69) | — | — |
| [`Balance481.margin`](../papers/relay-2026-12-31/Draft-R481/Balance.lean#L76) | — | — |
| [`Balance481.budget`](../papers/relay-2026-12-31/Draft-R481/Balance.lean#L82) | — | — |

## Draft-R481.Capacity

[Open `papers/relay-2026-12-31/Draft-R481/Capacity.lean`](../papers/relay-2026-12-31/Draft-R481/Capacity.lean) · 83 lines · [Study](../papers/relay-2026-12-31/Draft-R481/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R481/Capacity-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Capacity481.pack`](../papers/relay-2026-12-31/Draft-R481/Capacity.lean#L10) | — | — |
| [`Capacity481.equal_size`](../papers/relay-2026-12-31/Draft-R481/Capacity.lean#L33) | — | — |
| [`Capacity481.combine`](../papers/relay-2026-12-31/Draft-R481/Capacity.lean#L42) | — | — |
| [`Capacity481.worst`](../papers/relay-2026-12-31/Draft-R481/Capacity.lean#L47) | — | — |
| [`Capacity481.realization`](../papers/relay-2026-12-31/Draft-R481/Capacity.lean#L57) | — | — |
| [`Capacity481.clock_class`](../papers/relay-2026-12-31/Draft-R481/Capacity.lean#L63) | — | — |
| [`Capacity481.examples`](../papers/relay-2026-12-31/Draft-R481/Capacity.lean#L71) | — | — |

## Draft-R481.Cycle

[Open `papers/relay-2026-12-31/Draft-R481/Cycle.lean`](../papers/relay-2026-12-31/Draft-R481/Cycle.lean) · 94 lines · [Study](../papers/relay-2026-12-31/Draft-R481/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R481/Cycle-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Cycle481.period`](../papers/relay-2026-12-31/Draft-R481/Cycle.lean#L19) | — | — |
| [`Cycle481.left`](../papers/relay-2026-12-31/Draft-R481/Cycle.lean#L23) | — | — |
| [`Cycle481.right`](../papers/relay-2026-12-31/Draft-R481/Cycle.lean#L25) | — | — |
| [`Cycle481.product`](../papers/relay-2026-12-31/Draft-R481/Cycle.lean#L38) | — | — |
| [`Cycle481.plain`](../papers/relay-2026-12-31/Draft-R481/Cycle.lean#L42) | — | — |
| [`Cycle481.backward`](../papers/relay-2026-12-31/Draft-R481/Cycle.lean#L46) | — | — |
| [`Cycle481.forward`](../papers/relay-2026-12-31/Draft-R481/Cycle.lean#L59) | — | — |
| [`Cycle481.rotated`](../papers/relay-2026-12-31/Draft-R481/Cycle.lean#L69) | — | — |
| [`Cycle481.measure`](../papers/relay-2026-12-31/Draft-R481/Cycle.lean#L74) | — | — |

## Draft-R481.Exchange

[Open `papers/relay-2026-12-31/Draft-R481/Exchange.lean`](../papers/relay-2026-12-31/Draft-R481/Exchange.lean) · 92 lines · [Study](../papers/relay-2026-12-31/Draft-R481/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R481/Exchange-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Exchange481.coefficient_trace`](../papers/relay-2026-12-31/Draft-R481/Exchange.lean#L18) | — | — |
| [`Exchange481.change_order`](../papers/relay-2026-12-31/Draft-R481/Exchange.lean#L32) | — | — |
| [`Exchange481.reverse_order`](../papers/relay-2026-12-31/Draft-R481/Exchange.lean#L41) | — | — |
| [`Exchange481.from_matrix`](../papers/relay-2026-12-31/Draft-R481/Exchange.lean#L56) | — | — |
| [`Exchange481.law_to_score`](../papers/relay-2026-12-31/Draft-R481/Exchange.lean#L70) | — | — |

## Draft-R481.Return

[Open `papers/relay-2026-12-31/Draft-R481/Return.lean`](../papers/relay-2026-12-31/Draft-R481/Return.lean) · 132 lines · [Study](../papers/relay-2026-12-31/Draft-R481/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R481/Return-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Return481.lift_law`](../papers/relay-2026-12-31/Draft-R481/Return.lean#L14) | — | — |
| [`Return481.unitary`](../papers/relay-2026-12-31/Draft-R481/Return.lean#L24) | — | — |
| [`Return481.echo`](../papers/relay-2026-12-31/Draft-R481/Return.lean#L30) | — | — |
| [`Return481.cyclic`](../papers/relay-2026-12-31/Draft-R481/Return.lean#L35) | — | — |
| [`Return481.telescope`](../papers/relay-2026-12-31/Draft-R481/Return.lean#L39) | — | — |
| [`Return481.loop`](../papers/relay-2026-12-31/Draft-R481/Return.lean#L45) | — | — |
| [`Return481.stay`](../papers/relay-2026-12-31/Draft-R481/Return.lean#L55) | — | — |
| [`Return481.swap`](../papers/relay-2026-12-31/Draft-R481/Return.lean#L60) | — | — |
| [`Return481.orbit`](../papers/relay-2026-12-31/Draft-R481/Return.lean#L71) | — | — |
| [`Return481.six`](../papers/relay-2026-12-31/Draft-R481/Return.lean#L82) | — | — |
| [`Return481.measured_return`](../papers/relay-2026-12-31/Draft-R481/Return.lean#L91) | — | — |
| [`Return481.observed_score`](../papers/relay-2026-12-31/Draft-R481/Return.lean#L104) | — | — |

## Draft-R482.Bridge

[Open `papers/relay-2026-12-31/Draft-R482/Bridge.lean`](../papers/relay-2026-12-31/Draft-R482/Bridge.lean) · 105 lines · [Study](../papers/relay-2026-12-31/Draft-R482/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R482/Bridge-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Bridge482.on_right`](../papers/relay-2026-12-31/Draft-R482/Bridge.lean#L14) | — | — |
| [`Bridge482.through`](../papers/relay-2026-12-31/Draft-R482/Bridge.lean#L16) | — | — |
| [`Bridge482.close_pair`](../papers/relay-2026-12-31/Draft-R482/Bridge.lean#L27) | — | — |
| [`Bridge482.two_paths`](../papers/relay-2026-12-31/Draft-R482/Bridge.lean#L32) | — | — |
| [`Bridge482.as_triple`](../papers/relay-2026-12-31/Draft-R482/Bridge.lean#L38) | — | — |
| [`Bridge482.same_start`](../papers/relay-2026-12-31/Draft-R482/Bridge.lean#L46) | — | — |
| [`Bridge482.common_ends`](../papers/relay-2026-12-31/Draft-R482/Bridge.lean#L51) | — | — |
| [`Bridge482.link`](../papers/relay-2026-12-31/Draft-R482/Bridge.lean#L57) | — | — |
| [`Bridge482.concat`](../papers/relay-2026-12-31/Draft-R482/Bridge.lean#L62) | — | — |
| [`Bridge482.reversed`](../papers/relay-2026-12-31/Draft-R482/Bridge.lean#L67) | — | — |
| [`Bridge482.law_to_moving`](../papers/relay-2026-12-31/Draft-R482/Bridge.lean#L74) | — | — |

## Draft-R482.Fast

[Open `papers/relay-2026-12-31/Draft-R482/Fast.lean`](../papers/relay-2026-12-31/Draft-R482/Fast.lean) · 92 lines · [Study](../papers/relay-2026-12-31/Draft-R482/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R482/Fast-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Fast482.counts`](../papers/relay-2026-12-31/Draft-R482/Fast.lean#L32) | — | — |
| [`Fast482.sizes`](../papers/relay-2026-12-31/Draft-R482/Fast.lean#L36) | — | — |
| [`Fast482.matchTerms`](../papers/relay-2026-12-31/Draft-R482/Fast.lean#L39) | — | — |
| [`Fast482.paired`](../papers/relay-2026-12-31/Draft-R482/Fast.lean#L42) | — | — |
| [`Fast482.cancellation`](../papers/relay-2026-12-31/Draft-R482/Fast.lean#L47) | — | — |
| [`Fast482.first`](../papers/relay-2026-12-31/Draft-R482/Fast.lean#L63) | — | — |
| [`Fast482.four`](../papers/relay-2026-12-31/Draft-R482/Fast.lean#L73) | — | — |

## Draft-R482.Five

[Open `papers/relay-2026-12-31/Draft-R482/Five.lean`](../papers/relay-2026-12-31/Draft-R482/Five.lean) · 101 lines · [Study](../papers/relay-2026-12-31/Draft-R482/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R482/Five-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Five482.enough`](../papers/relay-2026-12-31/Draft-R482/Five.lean#L25) | — | — |
| [`Five482.fewer`](../papers/relay-2026-12-31/Draft-R482/Five.lean#L41) | — | — |
| [`Five482.blind`](../papers/relay-2026-12-31/Draft-R482/Five.lean#L54) | — | — |
| [`Five482.restore`](../papers/relay-2026-12-31/Draft-R482/Five.lean#L59) | — | — |
| [`Five482.product_gap`](../papers/relay-2026-12-31/Draft-R482/Five.lean#L65) | — | — |
| [`Five482.qubit`](../papers/relay-2026-12-31/Draft-R482/Five.lean#L72) | — | — |
| [`Five482.sign_rescue`](../papers/relay-2026-12-31/Draft-R482/Five.lean#L81) | — | — |
| [`Five482.near_zero`](../papers/relay-2026-12-31/Draft-R482/Five.lean#L85) | — | — |

## Draft-R482.Limit

[Open `papers/relay-2026-12-31/Draft-R482/Limit.lean`](../papers/relay-2026-12-31/Draft-R482/Limit.lean) · 90 lines · [Study](../papers/relay-2026-12-31/Draft-R482/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R482/Limit-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Limit482.average`](../papers/relay-2026-12-31/Draft-R482/Limit.lean#L19) | — | — |
| [`Limit482.tangent`](../papers/relay-2026-12-31/Draft-R482/Limit.lean#L23) | — | — |
| [`Limit482.bounds`](../papers/relay-2026-12-31/Draft-R482/Limit.lean#L37) | — | — |
| [`Limit482.width`](../papers/relay-2026-12-31/Draft-R482/Limit.lean#L46) | — | — |
| [`Limit482.midpoint`](../papers/relay-2026-12-31/Draft-R482/Limit.lean#L55) | — | — |
| [`Limit482.even`](../papers/relay-2026-12-31/Draft-R482/Limit.lean#L61) | — | — |
| [`Limit482.common_pairs`](../papers/relay-2026-12-31/Draft-R482/Limit.lean#L66) | — | — |
| [`Limit482.unavoidable`](../papers/relay-2026-12-31/Draft-R482/Limit.lean#L68) | — | — |
| [`Limit482.scale`](../papers/relay-2026-12-31/Draft-R482/Limit.lean#L73) | — | — |

## Draft-R482.Moving

[Open `papers/relay-2026-12-31/Draft-R482/Moving.lean`](../papers/relay-2026-12-31/Draft-R482/Moving.lean) · 67 lines · [Study](../papers/relay-2026-12-31/Draft-R482/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R482/Moving-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Moving482.copies`](../papers/relay-2026-12-31/Draft-R482/Moving.lean#L19) | — | — |
| [`Moving482.sizes`](../papers/relay-2026-12-31/Draft-R482/Moving.lean#L20) | — | — |
| [`Moving482.exactList`](../papers/relay-2026-12-31/Draft-R482/Moving.lean#L21) | — | — |
| [`Moving482.paired`](../papers/relay-2026-12-31/Draft-R482/Moving.lean#L24) | — | — |
| [`Moving482.cancellation`](../papers/relay-2026-12-31/Draft-R482/Moving.lean#L29) | — | — |
| [`Moving482.reading`](../papers/relay-2026-12-31/Draft-R482/Moving.lean#L42) | — | — |
| [`Moving482.both`](../papers/relay-2026-12-31/Draft-R482/Moving.lean#L52) | — | — |

## Draft-R482.Parity

[Open `papers/relay-2026-12-31/Draft-R482/Parity.lean`](../papers/relay-2026-12-31/Draft-R482/Parity.lean) · 55 lines · [Study](../papers/relay-2026-12-31/Draft-R482/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R482/Parity-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Parity482.three_rows`](../papers/relay-2026-12-31/Draft-R482/Parity.lean#L7) | — | — |
| [`Parity482.boundary`](../papers/relay-2026-12-31/Draft-R482/Parity.lean#L11) | — | — |
| [`Parity482.five_rows`](../papers/relay-2026-12-31/Draft-R482/Parity.lean#L16) | — | — |
| [`Parity482.cubic`](../papers/relay-2026-12-31/Draft-R482/Parity.lean#L21) | — | — |
| [`Parity482.margins`](../papers/relay-2026-12-31/Draft-R482/Parity.lean#L29) | — | — |
| [`Parity482.parity_end`](../papers/relay-2026-12-31/Draft-R482/Parity.lean#L34) | — | — |
| [`Parity482.midpoint`](../papers/relay-2026-12-31/Draft-R482/Parity.lean#L42) | — | — |

## Draft-R482.Wire

[Open `papers/relay-2026-12-31/Draft-R482/Wire.lean`](../papers/relay-2026-12-31/Draft-R482/Wire.lean) · 173 lines · [Study](../papers/relay-2026-12-31/Draft-R482/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R482/Wire-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Wire482.counts`](../papers/relay-2026-12-31/Draft-R482/Wire.lean#L85) | — | — |
| [`Wire482.sizes`](../papers/relay-2026-12-31/Draft-R482/Wire.lean#L90) | — | — |
| [`Wire482.matchTerms`](../papers/relay-2026-12-31/Draft-R482/Wire.lean#L92) | — | — |
| [`Wire482.radix_perm`](../papers/relay-2026-12-31/Draft-R482/Wire.lean#L95) | — | — |
| [`Wire482.paired`](../papers/relay-2026-12-31/Draft-R482/Wire.lean#L102) | — | — |
| [`Wire482.step`](../papers/relay-2026-12-31/Draft-R482/Wire.lean#L114) | — | — |
| [`Wire482.trim_ok`](../papers/relay-2026-12-31/Draft-R482/Wire.lean#L127) | — | — |
| [`Wire482.apart`](../papers/relay-2026-12-31/Draft-R482/Wire.lean#L140) | — | — |
| [`Wire482.cancellation`](../papers/relay-2026-12-31/Draft-R482/Wire.lean#L149) | — | — |

## Draft-R483.Gap

[Open `papers/relay-2026-12-31/Draft-R483/Gap.lean`](../papers/relay-2026-12-31/Draft-R483/Gap.lean) · 67 lines · [Study](../papers/relay-2026-12-31/Draft-R483/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R483/Gap-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Gap483.law`](../papers/relay-2026-12-31/Draft-R483/Gap.lean#L15) | — | — |
| [`Gap483.unit_phase`](../papers/relay-2026-12-31/Draft-R483/Gap.lean#L22) | — | — |
| [`Gap483.reversible`](../papers/relay-2026-12-31/Draft-R483/Gap.lean#L31) | — | — |
| [`Gap483.score`](../papers/relay-2026-12-31/Draft-R483/Gap.lean#L39) | — | — |
| [`Gap483.whole_interval`](../papers/relay-2026-12-31/Draft-R483/Gap.lean#L45) | — | — |
| [`Gap483.outside`](../papers/relay-2026-12-31/Draft-R483/Gap.lean#L53) | — | — |

## Draft-R483.Marks

[Open `papers/relay-2026-12-31/Draft-R483/Marks.lean`](../papers/relay-2026-12-31/Draft-R483/Marks.lean) · 48 lines · [Study](../papers/relay-2026-12-31/Draft-R483/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R483/Marks-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Marks483.stationChanges`](../papers/relay-2026-12-31/Draft-R483/Marks.lean#L9) | — | — |
| [`Marks483.noOtherChanges`](../papers/relay-2026-12-31/Draft-R483/Marks.lean#L19) | — | — |
| [`Marks483.exactClass`](../papers/relay-2026-12-31/Draft-R483/Marks.lean#L24) | — | — |
| [`Marks483.absent`](../papers/relay-2026-12-31/Draft-R483/Marks.lean#L28) | — | — |
| [`Marks483.reference`](../papers/relay-2026-12-31/Draft-R483/Marks.lean#L35) | — | — |

## Draft-R483.Order

[Open `papers/relay-2026-12-31/Draft-R483/Order.lean`](../papers/relay-2026-12-31/Draft-R483/Order.lean) · 89 lines · [Study](../papers/relay-2026-12-31/Draft-R483/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R483/Order-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Order483.twice`](../papers/relay-2026-12-31/Draft-R483/Order.lean#L11) | — | — |
| [`Order483.cross`](../papers/relay-2026-12-31/Draft-R483/Order.lean#L17) | — | — |
| [`Order483.other`](../papers/relay-2026-12-31/Draft-R483/Order.lean#L22) | — | — |
| [`Order483.cyclic_signal`](../papers/relay-2026-12-31/Draft-R483/Order.lean#L27) | — | — |
| [`Order483.from_table`](../papers/relay-2026-12-31/Draft-R483/Order.lean#L53) | — | — |
| [`Order483.trivial_paths`](../papers/relay-2026-12-31/Draft-R483/Order.lean#L60) | — | — |
| [`Order483.law_to_link`](../papers/relay-2026-12-31/Draft-R483/Order.lean#L68) | — | — |

## Draft-R483.Relay

[Open `papers/relay-2026-12-31/Draft-R483/Relay.lean`](../papers/relay-2026-12-31/Draft-R483/Relay.lean) · 77 lines · [Study](../papers/relay-2026-12-31/Draft-R483/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R483/Relay-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Relay483.counts`](../papers/relay-2026-12-31/Draft-R483/Relay.lean#L32) | — | — |
| [`Relay483.sizes`](../papers/relay-2026-12-31/Draft-R483/Relay.lean#L33) | — | — |
| [`Relay483.terms`](../papers/relay-2026-12-31/Draft-R483/Relay.lean#L36) | — | — |
| [`Relay483.paired`](../papers/relay-2026-12-31/Draft-R483/Relay.lean#L39) | — | — |
| [`Relay483.cancellation`](../papers/relay-2026-12-31/Draft-R483/Relay.lean#L44) | — | — |
| [`Relay483.signedTest`](../papers/relay-2026-12-31/Draft-R483/Relay.lean#L58) | — | — |

## Draft-R483.Scale

[Open `papers/relay-2026-12-31/Draft-R483/Scale.lean`](../papers/relay-2026-12-31/Draft-R483/Scale.lean) · 75 lines · [Study](../papers/relay-2026-12-31/Draft-R483/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R483/Scale-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Scale483.gram`](../papers/relay-2026-12-31/Draft-R483/Scale.lean#L9) | — | — |
| [`Scale483.threshold`](../papers/relay-2026-12-31/Draft-R483/Scale.lean#L12) | — | — |
| [`Scale483.linearSpot`](../papers/relay-2026-12-31/Draft-R483/Scale.lean#L17) | — | — |
| [`Scale483.phaseRows`](../papers/relay-2026-12-31/Draft-R483/Scale.lean#L21) | — | — |
| [`Scale483.qubit`](../papers/relay-2026-12-31/Draft-R483/Scale.lean#L25) | — | — |
| [`Scale483.blind`](../papers/relay-2026-12-31/Draft-R483/Scale.lean#L30) | — | — |
| [`Scale483.ambiguity`](../papers/relay-2026-12-31/Draft-R483/Scale.lean#L35) | — | — |
| [`Scale483.qubitScore`](../papers/relay-2026-12-31/Draft-R483/Scale.lean#L46) | — | — |
| [`Scale483.scalarTransfer`](../papers/relay-2026-12-31/Draft-R483/Scale.lean#L49) | — | — |
| [`Scale483.invert`](../papers/relay-2026-12-31/Draft-R483/Scale.lean#L52) | — | — |
| [`Scale483.knownSign`](../papers/relay-2026-12-31/Draft-R483/Scale.lean#L57) | — | — |

## Draft-R483.Switch

[Open `papers/relay-2026-12-31/Draft-R483/Switch.lean`](../papers/relay-2026-12-31/Draft-R483/Switch.lean) · 108 lines · [Study](../papers/relay-2026-12-31/Draft-R483/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R483/Switch-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Switch483.transport`](../papers/relay-2026-12-31/Draft-R483/Switch.lean#L21) | — | — |
| [`Switch483.invariant`](../papers/relay-2026-12-31/Draft-R483/Switch.lean#L33) | — | — |
| [`Switch483.squares`](../papers/relay-2026-12-31/Draft-R483/Switch.lean#L37) | — | — |
| [`Switch483.reaches`](../papers/relay-2026-12-31/Draft-R483/Switch.lean#L54) | — | — |
| [`Switch483.sameRoot`](../papers/relay-2026-12-31/Draft-R483/Switch.lean#L58) | — | — |
| [`Switch483.recover`](../papers/relay-2026-12-31/Draft-R483/Switch.lean#L64) | — | — |
| [`Switch483.criterion`](../papers/relay-2026-12-31/Draft-R483/Switch.lean#L97) | — | — |

## Draft-R484.Barrier

[Open `papers/relay-2026-12-31/Draft-R484/Barrier.lean`](../papers/relay-2026-12-31/Draft-R484/Barrier.lean) · 96 lines · [Study](../papers/relay-2026-12-31/Draft-R484/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R484/Barrier-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Barrier484.positive`](../papers/relay-2026-12-31/Draft-R484/Barrier.lean#L22) | — | — |
| [`Barrier484.vanishes`](../papers/relay-2026-12-31/Draft-R484/Barrier.lean#L35) | — | — |
| [`Barrier484.detects`](../papers/relay-2026-12-31/Draft-R484/Barrier.lean#L51) | — | — |
| [`Barrier484.capacity`](../papers/relay-2026-12-31/Draft-R484/Barrier.lean#L63) | — | — |
| [`Barrier484.firstStep`](../papers/relay-2026-12-31/Draft-R484/Barrier.lean#L85) | — | — |

## Draft-R484.Filter

[Open `papers/relay-2026-12-31/Draft-R484/Filter.lean`](../papers/relay-2026-12-31/Draft-R484/Filter.lean) · 55 lines · [Study](../papers/relay-2026-12-31/Draft-R484/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R484/Filter-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Filter484.natural`](../papers/relay-2026-12-31/Draft-R484/Filter.lean#L21) | — | — |
| [`Filter484.fixed`](../papers/relay-2026-12-31/Draft-R484/Filter.lean#L33) | — | — |
| [`Filter484.project`](../papers/relay-2026-12-31/Draft-R484/Filter.lean#L44) | — | — |

## Draft-R484.Gate

[Open `papers/relay-2026-12-31/Draft-R484/Gate.lean`](../papers/relay-2026-12-31/Draft-R484/Gate.lean) · 96 lines · [Study](../papers/relay-2026-12-31/Draft-R484/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R484/Gate-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Gate484.start`](../papers/relay-2026-12-31/Draft-R484/Gate.lean#L41) | — | — |
| [`Gate484.first`](../papers/relay-2026-12-31/Draft-R484/Gate.lean#L47) | — | — |
| [`Gate484.middle`](../papers/relay-2026-12-31/Draft-R484/Gate.lean#L54) | — | — |
| [`Gate484.second`](../papers/relay-2026-12-31/Draft-R484/Gate.lean#L63) | — | — |
| [`Gate484.outputF`](../papers/relay-2026-12-31/Draft-R484/Gate.lean#L69) | — | — |
| [`Gate484.outputC`](../papers/relay-2026-12-31/Draft-R484/Gate.lean#L75) | — | — |
| [`Gate484.two`](../papers/relay-2026-12-31/Draft-R484/Gate.lean#L79) | — | — |
| [`Gate484.three`](../papers/relay-2026-12-31/Draft-R484/Gate.lean#L83) | — | — |

## Draft-R484.Label

[Open `papers/relay-2026-12-31/Draft-R484/Label.lean`](../papers/relay-2026-12-31/Draft-R484/Label.lean) · 110 lines · [Study](../papers/relay-2026-12-31/Draft-R484/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R484/Label-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Label484.sep`](../papers/relay-2026-12-31/Draft-R484/Label.lean#L21) | — | — |
| [`Label484.unique`](../papers/relay-2026-12-31/Draft-R484/Label.lean#L38) | — | — |
| [`Label484.isolate`](../papers/relay-2026-12-31/Draft-R484/Label.lean#L59) | — | — |
| [`Label484.histogram`](../papers/relay-2026-12-31/Draft-R484/Label.lean#L95) | — | — |

## Draft-R484.Ledger

[Open `papers/relay-2026-12-31/Draft-R484/Ledger.lean`](../papers/relay-2026-12-31/Draft-R484/Ledger.lean) · 69 lines · [Study](../papers/relay-2026-12-31/Draft-R484/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R484/Ledger-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Ledger484.moments`](../papers/relay-2026-12-31/Draft-R484/Ledger.lean#L22) | — | — |
| [`Ledger484.measured`](../papers/relay-2026-12-31/Draft-R484/Ledger.lean#L33) | — | — |
| [`Ledger484.response`](../papers/relay-2026-12-31/Draft-R484/Ledger.lean#L44) | — | — |
| [`Ledger484.decision`](../papers/relay-2026-12-31/Draft-R484/Ledger.lean#L55) | — | — |

## Draft-R485.Alarm

[Open `papers/relay-2026-12-31/Draft-R485/Alarm.lean`](../papers/relay-2026-12-31/Draft-R485/Alarm.lean) · 59 lines · [Study](../papers/relay-2026-12-31/Draft-R485/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R485/Alarm-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Alarm485.parity`](../papers/relay-2026-12-31/Draft-R485/Alarm.lean#L12) | — | — |
| [`Alarm485.noLeak`](../papers/relay-2026-12-31/Draft-R485/Alarm.lean#L31) | — | — |
| [`Alarm485.purity`](../papers/relay-2026-12-31/Draft-R485/Alarm.lean#L45) | — | — |

## Draft-R485.Defect

[Open `papers/relay-2026-12-31/Draft-R485/Defect.lean`](../papers/relay-2026-12-31/Draft-R485/Defect.lean) · 94 lines · [Study](../papers/relay-2026-12-31/Draft-R485/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R485/Defect-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Defect485.cross`](../papers/relay-2026-12-31/Draft-R485/Defect.lean#L11) | — | — |
| [`Defect485.balanced`](../papers/relay-2026-12-31/Draft-R485/Defect.lean#L16) | — | — |
| [`Defect485.peel`](../papers/relay-2026-12-31/Draft-R485/Defect.lean#L29) | — | — |
| [`Defect485.line`](../papers/relay-2026-12-31/Draft-R485/Defect.lean#L35) | — | — |
| [`Defect485.rotate`](../papers/relay-2026-12-31/Draft-R485/Defect.lean#L43) | — | — |
| [`Defect485.reverseSum`](../papers/relay-2026-12-31/Draft-R485/Defect.lean#L49) | — | — |
| [`Defect485.sandwich`](../papers/relay-2026-12-31/Draft-R485/Defect.lean#L53) | — | — |

## Draft-R485.LawSign

[Open `papers/relay-2026-12-31/Draft-R485/LawSign.lean`](../papers/relay-2026-12-31/Draft-R485/LawSign.lean) · 56 lines · [Study](../papers/relay-2026-12-31/Draft-R485/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R485/LawSign-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`LawSign485.separation`](../papers/relay-2026-12-31/Draft-R485/LawSign.lean#L13) | — | — |
| [`LawSign485.returned`](../papers/relay-2026-12-31/Draft-R485/LawSign.lean#L27) | — | — |
| [`LawSign485.criterion`](../papers/relay-2026-12-31/Draft-R485/LawSign.lean#L40) | — | — |

## Draft-R485.Mirror

[Open `papers/relay-2026-12-31/Draft-R485/Mirror.lean`](../papers/relay-2026-12-31/Draft-R485/Mirror.lean) · 83 lines · [Study](../papers/relay-2026-12-31/Draft-R485/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R485/Mirror-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Mirror485.rewind`](../papers/relay-2026-12-31/Draft-R485/Mirror.lean#L13) | — | — |
| [`Mirror485.liftPair`](../papers/relay-2026-12-31/Draft-R485/Mirror.lean#L25) | — | — |
| [`Mirror485.projection`](../papers/relay-2026-12-31/Draft-R485/Mirror.lean#L43) | — | — |
| [`Mirror485.shorter`](../papers/relay-2026-12-31/Draft-R485/Mirror.lean#L56) | — | — |

## Draft-R485.Pairing

[Open `papers/relay-2026-12-31/Draft-R485/Pairing.lean`](../papers/relay-2026-12-31/Draft-R485/Pairing.lean) · 62 lines · [Study](../papers/relay-2026-12-31/Draft-R485/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R485/Pairing-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Pairing485.difference`](../papers/relay-2026-12-31/Draft-R485/Pairing.lean#L14) | — | — |
| [`Pairing485.identify`](../papers/relay-2026-12-31/Draft-R485/Pairing.lean#L22) | — | — |
| [`Pairing485.allLengths`](../papers/relay-2026-12-31/Draft-R485/Pairing.lean#L44) | — | — |

## Draft-R485.Span

[Open `papers/relay-2026-12-31/Draft-R485/Span.lean`](../papers/relay-2026-12-31/Draft-R485/Span.lean) · 104 lines · [Study](../papers/relay-2026-12-31/Draft-R485/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R485/Span-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Span485.seed`](../papers/relay-2026-12-31/Draft-R485/Span.lean#L15) | — | — |
| [`Span485.larger`](../papers/relay-2026-12-31/Draft-R485/Span.lean#L19) | — | — |
| [`Span485.advance`](../papers/relay-2026-12-31/Draft-R485/Span.lean#L25) | — | — |
| [`Span485.stable`](../papers/relay-2026-12-31/Draft-R485/Span.lean#L31) | — | — |
| [`Span485.progression`](../papers/relay-2026-12-31/Draft-R485/Span.lean#L40) | — | — |
| [`Span485.propagate`](../papers/relay-2026-12-31/Draft-R485/Span.lean#L56) | — | — |
| [`Span485.together`](../papers/relay-2026-12-31/Draft-R485/Span.lean#L74) | — | — |
| [`Span485.compare`](../papers/relay-2026-12-31/Draft-R485/Span.lean#L83) | — | — |

## Draft-R486.Lift

[Open `papers/relay-2026-12-31/Draft-R486/Lift.lean`](../papers/relay-2026-12-31/Draft-R486/Lift.lean) · 155 lines · [Study](../papers/relay-2026-12-31/Draft-R486/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R486/Lift-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Lift486.slot`](../papers/relay-2026-12-31/Draft-R486/Lift.lean#L9) | — | — |
| [`Lift486.expand`](../papers/relay-2026-12-31/Draft-R486/Lift.lean#L65) | — | — |
| [`Lift486.double`](../papers/relay-2026-12-31/Draft-R486/Lift.lean#L77) | — | — |
| [`Lift486.fromLaw`](../papers/relay-2026-12-31/Draft-R486/Lift.lean#L110) | — | — |
| [`Lift486.projection`](../papers/relay-2026-12-31/Draft-R486/Lift.lean#L114) | — | — |
| [`Lift486.three`](../papers/relay-2026-12-31/Draft-R486/Lift.lean#L139) | — | — |

## Draft-R486.Silent

[Open `papers/relay-2026-12-31/Draft-R486/Silent.lean`](../papers/relay-2026-12-31/Draft-R486/Silent.lean) · 61 lines · [Study](../papers/relay-2026-12-31/Draft-R486/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R486/Silent-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Silent485.observe`](../papers/relay-2026-12-31/Draft-R486/Silent.lean#L10) | — | — |
| [`Silent485.diff`](../papers/relay-2026-12-31/Draft-R486/Silent.lean#L19) | — | — |
| [`Silent485.lengthBound`](../papers/relay-2026-12-31/Draft-R486/Silent.lean#L27) | — | — |
| [`Silent485.silent`](../papers/relay-2026-12-31/Draft-R486/Silent.lean#L33) | — | — |

## Draft-R486.Turn

[Open `papers/relay-2026-12-31/Draft-R486/Turn.lean`](../papers/relay-2026-12-31/Draft-R486/Turn.lean) · 67 lines · [Study](../papers/relay-2026-12-31/Draft-R486/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R486/Turn-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Turn486.plane`](../papers/relay-2026-12-31/Draft-R486/Turn.lean#L9) | — | — |
| [`Turn486.skew`](../papers/relay-2026-12-31/Draft-R486/Turn.lean#L20) | — | — |
| [`Turn486.axis`](../papers/relay-2026-12-31/Draft-R486/Turn.lean#L42) | — | — |
| [`Turn486.next`](../papers/relay-2026-12-31/Draft-R486/Turn.lean#L49) | — | — |

## Draft-R486.Witness

[Open `papers/relay-2026-12-31/Draft-R486/Witness.lean`](../papers/relay-2026-12-31/Draft-R486/Witness.lean) · 73 lines · [Study](../papers/relay-2026-12-31/Draft-R486/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R486/Witness-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Witness486.agreement`](../papers/relay-2026-12-31/Draft-R486/Witness.lean#L11) | — | — |
| [`Witness486.tangent`](../papers/relay-2026-12-31/Draft-R486/Witness.lean#L24) | — | — |
| [`Witness486.sphere`](../papers/relay-2026-12-31/Draft-R486/Witness.lean#L39) | — | — |
| [`Witness486.four`](../papers/relay-2026-12-31/Draft-R486/Witness.lean#L50) | — | — |
| [`Witness486.factor`](../papers/relay-2026-12-31/Draft-R486/Witness.lean#L58) | — | — |
| [`Witness486.inverse`](../papers/relay-2026-12-31/Draft-R486/Witness.lean#L62) | — | — |

## Draft-R487.Forecast

[Open `papers/relay-2026-12-31/Draft-R487/Forecast.lean`](../papers/relay-2026-12-31/Draft-R487/Forecast.lean) · 119 lines · [Study](../papers/relay-2026-12-31/Draft-R487/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R487/Forecast-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Forecast487.factor`](../papers/relay-2026-12-31/Draft-R487/Forecast.lean#L15) | — | — |
| [`Forecast487.bounds`](../papers/relay-2026-12-31/Draft-R487/Forecast.lean#L20) | — | — |
| [`Forecast487.forecast`](../papers/relay-2026-12-31/Draft-R487/Forecast.lean#L40) | — | — |
| [`Forecast487.roots`](../papers/relay-2026-12-31/Draft-R487/Forecast.lean#L61) | — | — |
| [`Forecast487.division`](../papers/relay-2026-12-31/Draft-R487/Forecast.lean#L74) | — | — |
| [`Forecast487.residue`](../papers/relay-2026-12-31/Draft-R487/Forecast.lean#L79) | — | — |
| [`Forecast487.penalty`](../papers/relay-2026-12-31/Draft-R487/Forecast.lean#L86) | — | — |

## Draft-R487.Pairs

[Open `papers/relay-2026-12-31/Draft-R487/Pairs.lean`](../papers/relay-2026-12-31/Draft-R487/Pairs.lean) · 72 lines · [Study](../papers/relay-2026-12-31/Draft-R487/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R487/Pairs-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Pairs487.capacity`](../papers/relay-2026-12-31/Draft-R487/Pairs.lean#L14) | — | — |
| [`Pairs487.pair`](../papers/relay-2026-12-31/Draft-R487/Pairs.lean#L33) | — | — |
| [`Pairs487.moment`](../papers/relay-2026-12-31/Draft-R487/Pairs.lean#L43) | — | — |

## Draft-R487.Resource

[Open `papers/relay-2026-12-31/Draft-R487/Resource.lean`](../papers/relay-2026-12-31/Draft-R487/Resource.lean) · 31 lines · [Study](../papers/relay-2026-12-31/Draft-R487/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R487/Resource-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Resource487.together`](../papers/relay-2026-12-31/Draft-R487/Resource.lean#L8) | — | — |
| [`Resource487.budget`](../papers/relay-2026-12-31/Draft-R487/Resource.lean#L14) | — | — |
| [`Resource487.size`](../papers/relay-2026-12-31/Draft-R487/Resource.lean#L20) | — | — |

## Draft-R487.Stable

[Open `papers/relay-2026-12-31/Draft-R487/Stable.lean`](../papers/relay-2026-12-31/Draft-R487/Stable.lean) · 47 lines · [Study](../papers/relay-2026-12-31/Draft-R487/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R487/Stable-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Stable487.midpoint`](../papers/relay-2026-12-31/Draft-R487/Stable.lean#L8) | — | — |
| [`Stable487.prune`](../papers/relay-2026-12-31/Draft-R487/Stable.lean#L14) | — | — |
| [`Stable487.combine`](../papers/relay-2026-12-31/Draft-R487/Stable.lean#L18) | — | — |
| [`Stable487.doubleCurve`](../papers/relay-2026-12-31/Draft-R487/Stable.lean#L35) | — | — |

## Draft-R488.Budget

[Open `papers/relay-2026-12-31/Draft-R488/Budget.lean`](../papers/relay-2026-12-31/Draft-R488/Budget.lean) · 66 lines · [Study](../papers/relay-2026-12-31/Draft-R488/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R488/Budget-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Budget488.extremalMass`](../papers/relay-2026-12-31/Draft-R488/Budget.lean#L8) | — | — |
| [`Budget488.curvature`](../papers/relay-2026-12-31/Draft-R488/Budget.lean#L13) | — | — |
| [`Budget488.afterFirst`](../papers/relay-2026-12-31/Draft-R488/Budget.lean#L33) | — | — |
| [`Budget488.overload`](../papers/relay-2026-12-31/Draft-R488/Budget.lean#L49) | — | — |

## Draft-R488.Line

[Open `papers/relay-2026-12-31/Draft-R488/Line.lean`](../papers/relay-2026-12-31/Draft-R488/Line.lean) · 75 lines · [Study](../papers/relay-2026-12-31/Draft-R488/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R488/Line-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Line488.spread`](../papers/relay-2026-12-31/Draft-R488/Line.lean#L11) | — | — |
| [`Line488.fraction`](../papers/relay-2026-12-31/Draft-R488/Line.lean#L65) | — | — |

## Draft-R488.Panel

[Open `papers/relay-2026-12-31/Draft-R488/Panel.lean`](../papers/relay-2026-12-31/Draft-R488/Panel.lean) · 26 lines · [Study](../papers/relay-2026-12-31/Draft-R488/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R488/Panel-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Panel488.intertwine`](../papers/relay-2026-12-31/Draft-R488/Panel.lean#L7) | — | — |
| [`Panel488.pointer`](../papers/relay-2026-12-31/Draft-R488/Panel.lean#L12) | — | — |
| [`Panel488.readiness`](../papers/relay-2026-12-31/Draft-R488/Panel.lean#L16) | — | — |

## Draft-R488.Speed

[Open `papers/relay-2026-12-31/Draft-R488/Speed.lean`](../papers/relay-2026-12-31/Draft-R488/Speed.lean) · 71 lines · [Study](../papers/relay-2026-12-31/Draft-R488/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R488/Speed-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Speed488.loss`](../papers/relay-2026-12-31/Draft-R488/Speed.lean#L8) | — | — |
| [`Speed488.gap`](../papers/relay-2026-12-31/Draft-R488/Speed.lean#L12) | — | — |
| [`Speed488.twice`](../papers/relay-2026-12-31/Draft-R488/Speed.lean#L15) | — | — |
| [`Speed488.slack`](../papers/relay-2026-12-31/Draft-R488/Speed.lean#L18) | — | — |
| [`Speed488.exactFlip`](../papers/relay-2026-12-31/Draft-R488/Speed.lean#L25) | — | — |
| [`Speed488.double`](../papers/relay-2026-12-31/Draft-R488/Speed.lean#L61) | — | — |

## Draft-R489.Readout

[Open `papers/relay-2026-12-31/Draft-R489/Readout.lean`](../papers/relay-2026-12-31/Draft-R489/Readout.lean) · 48 lines · [Study](../papers/relay-2026-12-31/Draft-R489/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R489/Readout-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Readout489.support`](../papers/relay-2026-12-31/Draft-R489/Readout.lean#L7) | — | — |
| [`Readout489.coefficient`](../papers/relay-2026-12-31/Draft-R489/Readout.lean#L11) | — | — |
| [`Readout489.optimum`](../papers/relay-2026-12-31/Draft-R489/Readout.lean#L18) | — | — |
| [`Readout489.crossover`](../papers/relay-2026-12-31/Draft-R489/Readout.lean#L39) | — | — |

## Draft-R489.Transfer

[Open `papers/relay-2026-12-31/Draft-R489/Transfer.lean`](../papers/relay-2026-12-31/Draft-R489/Transfer.lean) · 54 lines · [Study](../papers/relay-2026-12-31/Draft-R489/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R489/Transfer-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Transfer489.sandwich`](../papers/relay-2026-12-31/Draft-R489/Transfer.lean#L9) | — | — |
| [`Transfer489.defect`](../papers/relay-2026-12-31/Draft-R489/Transfer.lean#L19) | — | — |
| [`Transfer489.transport`](../papers/relay-2026-12-31/Draft-R489/Transfer.lean#L26) | — | — |
| [`Transfer489.compress`](../papers/relay-2026-12-31/Draft-R489/Transfer.lean#L41) | — | — |

## Draft-R490.Loss

[Open `papers/relay-2026-12-31/Draft-R490/Loss.lean`](../papers/relay-2026-12-31/Draft-R490/Loss.lean) · 50 lines · [Study](../papers/relay-2026-12-31/Draft-R490/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R490/Loss-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Loss490.join`](../papers/relay-2026-12-31/Draft-R490/Loss.lean#L8) | — | — |
| [`Loss490.aggregate`](../papers/relay-2026-12-31/Draft-R490/Loss.lean#L19) | — | — |
| [`Loss490.deficit`](../papers/relay-2026-12-31/Draft-R490/Loss.lean#L34) | — | — |
| [`Loss490.sector`](../papers/relay-2026-12-31/Draft-R490/Loss.lean#L38) | — | — |

## Draft-R490.Moment

[Open `papers/relay-2026-12-31/Draft-R490/Moment.lean`](../papers/relay-2026-12-31/Draft-R490/Moment.lean) · 42 lines · [Study](../papers/relay-2026-12-31/Draft-R490/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R490/Moment-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Moment490.shift`](../papers/relay-2026-12-31/Draft-R490/Moment.lean#L6) | — | — |
| [`Moment490.convolution`](../papers/relay-2026-12-31/Draft-R490/Moment.lean#L24) | — | — |
| [`Moment490.first`](../papers/relay-2026-12-31/Draft-R490/Moment.lean#L33) | — | — |

## Draft-R491.Cancel

[Open `papers/relay-2026-12-31/Draft-R491/Cancel.lean`](../papers/relay-2026-12-31/Draft-R491/Cancel.lean) · 45 lines · [Study](../papers/relay-2026-12-31/Draft-R491/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R491/Cancel-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Cancel491.first`](../papers/relay-2026-12-31/Draft-R491/Cancel.lean#L8) | — | — |
| [`Cancel491.cancel`](../papers/relay-2026-12-31/Draft-R491/Cancel.lean#L18) | — | — |

## Draft-R491.Lock

[Open `papers/relay-2026-12-31/Draft-R491/Lock.lean`](../papers/relay-2026-12-31/Draft-R491/Lock.lean) · 48 lines · [Study](../papers/relay-2026-12-31/Draft-R491/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R491/Lock-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Lock491.fixedCorner`](../papers/relay-2026-12-31/Draft-R491/Lock.lean#L8) | — | — |
| [`Lock491.vanish`](../papers/relay-2026-12-31/Draft-R491/Lock.lean#L14) | — | — |
| [`Lock491.noInterference`](../papers/relay-2026-12-31/Draft-R491/Lock.lean#L37) | — | — |

## Draft-R491.Station

[Open `papers/relay-2026-12-31/Draft-R491/Station.lean`](../papers/relay-2026-12-31/Draft-R491/Station.lean) · 47 lines · [Study](../papers/relay-2026-12-31/Draft-R491/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R491/Station-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Station491.preserved`](../papers/relay-2026-12-31/Draft-R491/Station.lean#L9) | — | — |
| [`Station491.spread`](../papers/relay-2026-12-31/Draft-R491/Station.lean#L17) | — | — |
| [`Station491.cell`](../papers/relay-2026-12-31/Draft-R491/Station.lean#L23) | — | — |
| [`Station491.clusters`](../papers/relay-2026-12-31/Draft-R491/Station.lean#L31) | — | — |
| [`Station491.equalized`](../papers/relay-2026-12-31/Draft-R491/Station.lean#L38) | — | — |

## Draft-R492.Frame

[Open `papers/relay-2026-12-31/Draft-R492/Frame.lean`](../papers/relay-2026-12-31/Draft-R492/Frame.lean) · 54 lines · [Study](../papers/relay-2026-12-31/Draft-R492/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R492/Frame-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Frame492.diagonal`](../papers/relay-2026-12-31/Draft-R492/Frame.lean#L8) | — | — |
| [`Frame492.gram`](../papers/relay-2026-12-31/Draft-R492/Frame.lean#L15) | — | — |
| [`Frame492.bin`](../papers/relay-2026-12-31/Draft-R492/Frame.lean#L23) | — | — |
| [`Frame492.statistics`](../papers/relay-2026-12-31/Draft-R492/Frame.lean#L28) | — | — |
| [`Frame492.fourth`](../papers/relay-2026-12-31/Draft-R492/Frame.lean#L43) | — | — |

## Draft-R492.Tail

[Open `papers/relay-2026-12-31/Draft-R492/Tail.lean`](../papers/relay-2026-12-31/Draft-R492/Tail.lean) · 57 lines · [Study](../papers/relay-2026-12-31/Draft-R492/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R492/Tail-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Tail492.tail`](../papers/relay-2026-12-31/Draft-R492/Tail.lean#L8) | — | — |
| [`Tail492.advance`](../papers/relay-2026-12-31/Draft-R492/Tail.lean#L13) | — | — |
| [`Tail492.cumulative`](../papers/relay-2026-12-31/Draft-R492/Tail.lean#L33) | — | — |
| [`Tail492.rate`](../papers/relay-2026-12-31/Draft-R492/Tail.lean#L48) | — | — |

## Draft-R493.Curve

[Open `papers/relay-2026-12-31/Draft-R493/Curve.lean`](../papers/relay-2026-12-31/Draft-R493/Curve.lean) · 78 lines · [Study](../papers/relay-2026-12-31/Draft-R493/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R493/Curve-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Curve493.variance`](../papers/relay-2026-12-31/Draft-R493/Curve.lean#L8) | — | — |
| [`Curve493.arc`](../papers/relay-2026-12-31/Draft-R493/Curve.lean#L15) | — | — |
| [`Curve493.cost`](../papers/relay-2026-12-31/Draft-R493/Curve.lean#L23) | — | — |
| [`Curve493.cap`](../papers/relay-2026-12-31/Draft-R493/Curve.lean#L29) | — | — |
| [`Curve493.before`](../papers/relay-2026-12-31/Draft-R493/Curve.lean#L32) | — | — |
| [`Curve493.single`](../papers/relay-2026-12-31/Draft-R493/Curve.lean#L40) | — | — |
| [`Curve493.maximum`](../papers/relay-2026-12-31/Draft-R493/Curve.lean#L48) | — | — |
| [`Curve493.envelope`](../papers/relay-2026-12-31/Draft-R493/Curve.lean#L56) | — | — |

## Draft-R494.Account

[Open `papers/relay-2026-12-31/Draft-R494/Account.lean`](../papers/relay-2026-12-31/Draft-R494/Account.lean) · 56 lines · [Study](../papers/relay-2026-12-31/Draft-R494/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R494/Account-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Account494.chain`](../papers/relay-2026-12-31/Draft-R494/Account.lean#L9) | — | — |
| [`Account494.upper`](../papers/relay-2026-12-31/Draft-R494/Account.lean#L18) | — | — |
| [`Account494.attain`](../papers/relay-2026-12-31/Draft-R494/Account.lean#L24) | — | — |
| [`Account494.reserve`](../papers/relay-2026-12-31/Draft-R494/Account.lean#L29) | — | — |
| [`Account494.squareBudget`](../papers/relay-2026-12-31/Draft-R494/Account.lean#L33) | — | — |
| [`Account494.trials`](../papers/relay-2026-12-31/Draft-R494/Account.lean#L42) | — | — |

## Draft-R494.Growth

[Open `papers/relay-2026-12-31/Draft-R494/Growth.lean`](../papers/relay-2026-12-31/Draft-R494/Growth.lean) · 47 lines · [Study](../papers/relay-2026-12-31/Draft-R494/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R494/Growth-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Growth494.increment`](../papers/relay-2026-12-31/Draft-R494/Growth.lean#L8) | — | — |
| [`Growth494.lower`](../papers/relay-2026-12-31/Draft-R494/Growth.lean#L20) | — | — |
| [`Growth494.upper`](../papers/relay-2026-12-31/Draft-R494/Growth.lean#L29) | — | — |
| [`Growth494.energy`](../papers/relay-2026-12-31/Draft-R494/Growth.lean#L36) | — | — |

## Draft-R495.Bellman

[Open `papers/relay-2026-12-31/Draft-R495/Bellman.lean`](../papers/relay-2026-12-31/Draft-R495/Bellman.lean) · 43 lines · [Study](../papers/relay-2026-12-31/Draft-R495/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R495/Bellman-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Bellman495.propagation`](../papers/relay-2026-12-31/Draft-R495/Bellman.lean#L8) | — | — |
| [`Bellman495.excess`](../papers/relay-2026-12-31/Draft-R495/Bellman.lean#L26) | — | — |
| [`Bellman495.lower`](../papers/relay-2026-12-31/Draft-R495/Bellman.lean#L30) | — | — |
| [`Bellman495.upper`](../papers/relay-2026-12-31/Draft-R495/Bellman.lean#L34) | — | — |

## Draft-R495.Sample

[Open `papers/relay-2026-12-31/Draft-R495/Sample.lean`](../papers/relay-2026-12-31/Draft-R495/Sample.lean) · 41 lines · [Study](../papers/relay-2026-12-31/Draft-R495/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R495/Sample-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Sample495.normalize`](../papers/relay-2026-12-31/Draft-R495/Sample.lean#L8) | — | — |
| [`Sample495.support`](../papers/relay-2026-12-31/Draft-R495/Sample.lean#L12) | — | — |
| [`Sample495.chord`](../papers/relay-2026-12-31/Draft-R495/Sample.lean#L17) | — | — |
| [`Sample495.feasible`](../papers/relay-2026-12-31/Draft-R495/Sample.lean#L22) | — | — |
| [`Sample495.gain`](../papers/relay-2026-12-31/Draft-R495/Sample.lean#L26) | — | — |
| [`Sample495.reverse`](../papers/relay-2026-12-31/Draft-R495/Sample.lean#L30) | — | — |

## Draft-R496.Degree

[Open `papers/relay-2026-12-31/Draft-R496/Degree.lean`](../papers/relay-2026-12-31/Draft-R496/Degree.lean) · 47 lines · [Study](../papers/relay-2026-12-31/Draft-R496/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R496/Degree-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Degree496.transfer`](../papers/relay-2026-12-31/Draft-R496/Degree.lean#L8) | — | — |
| [`Degree496.count`](../papers/relay-2026-12-31/Draft-R496/Degree.lean#L17) | — | — |
| [`Degree496.reduce`](../papers/relay-2026-12-31/Draft-R496/Degree.lean#L23) | — | — |
| [`Degree496.telescope`](../papers/relay-2026-12-31/Draft-R496/Degree.lean#L27) | — | — |
| [`Degree496.degrees`](../papers/relay-2026-12-31/Draft-R496/Degree.lean#L38) | — | — |

## Draft-R496.Rate

[Open `papers/relay-2026-12-31/Draft-R496/Rate.lean`](../papers/relay-2026-12-31/Draft-R496/Rate.lean) · 58 lines · [Study](../papers/relay-2026-12-31/Draft-R496/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R496/Rate-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Rate496.cap`](../papers/relay-2026-12-31/Draft-R496/Rate.lean#L8) | — | — |
| [`Rate496.stationary`](../papers/relay-2026-12-31/Draft-R496/Rate.lean#L12) | — | — |
| [`Rate496.coefficient`](../papers/relay-2026-12-31/Draft-R496/Rate.lean#L21) | — | — |
| [`Rate496.frequency`](../papers/relay-2026-12-31/Draft-R496/Rate.lean#L28) | — | — |
| [`Rate496.rate`](../papers/relay-2026-12-31/Draft-R496/Rate.lean#L37) | — | — |

## Draft-R497.Cut

[Open `papers/relay-2026-12-31/Draft-R497/Cut.lean`](../papers/relay-2026-12-31/Draft-R497/Cut.lean) · 50 lines · [Study](../papers/relay-2026-12-31/Draft-R497/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R497/Cut-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Cut497.split`](../papers/relay-2026-12-31/Draft-R497/Cut.lean#L9) | — | — |
| [`Cut497.iterate`](../papers/relay-2026-12-31/Draft-R497/Cut.lean#L13) | — | — |
| [`Cut497.commute`](../papers/relay-2026-12-31/Draft-R497/Cut.lean#L21) | — | — |
| [`Cut497.exclude`](../papers/relay-2026-12-31/Draft-R497/Cut.lean#L27) | — | — |
| [`Cut497.absorb`](../papers/relay-2026-12-31/Draft-R497/Cut.lean#L32) | — | — |
| [`Cut497.endpoint`](../papers/relay-2026-12-31/Draft-R497/Cut.lean#L36) | — | — |

## Draft-R497.Rate

[Open `papers/relay-2026-12-31/Draft-R497/Rate.lean`](../papers/relay-2026-12-31/Draft-R497/Rate.lean) · 85 lines · [Study](../papers/relay-2026-12-31/Draft-R497/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R497/Rate-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Rate497.budget`](../papers/relay-2026-12-31/Draft-R497/Rate.lean#L9) | — | — |
| [`Rate497.exponent`](../papers/relay-2026-12-31/Draft-R497/Rate.lean#L15) | — | — |
| [`Rate497.reducePower`](../papers/relay-2026-12-31/Draft-R497/Rate.lean#L20) | — | — |
| [`Rate497.extrapolate`](../papers/relay-2026-12-31/Draft-R497/Rate.lean#L27) | — | — |
| [`Rate497.average`](../papers/relay-2026-12-31/Draft-R497/Rate.lean#L60) | — | — |
| [`Rate497.record`](../papers/relay-2026-12-31/Draft-R497/Rate.lean#L69) | — | — |

## Draft-R498.Buffer

[Open `papers/relay-2026-12-31/Draft-R498/Buffer.lean`](../papers/relay-2026-12-31/Draft-R498/Buffer.lean) · 49 lines · [Study](../papers/relay-2026-12-31/Draft-R498/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R498/Buffer-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Buffer498.closure`](../papers/relay-2026-12-31/Draft-R498/Buffer.lean#L8) | — | — |
| [`Buffer498.removal`](../papers/relay-2026-12-31/Draft-R498/Buffer.lean#L12) | — | — |
| [`Buffer498.oddShift`](../papers/relay-2026-12-31/Draft-R498/Buffer.lean#L15) | — | — |
| [`Buffer498.evenShift`](../papers/relay-2026-12-31/Draft-R498/Buffer.lean#L19) | — | — |
| [`Buffer498.waiting`](../papers/relay-2026-12-31/Draft-R498/Buffer.lean#L23) | — | — |
| [`Buffer498.contrast`](../papers/relay-2026-12-31/Draft-R498/Buffer.lean#L28) | — | — |
| [`Buffer498.distance`](../papers/relay-2026-12-31/Draft-R498/Buffer.lean#L32) | — | — |
| [`Buffer498.threshold`](../papers/relay-2026-12-31/Draft-R498/Buffer.lean#L36) | — | — |

## Draft-R498.Drift

[Open `papers/relay-2026-12-31/Draft-R498/Drift.lean`](../papers/relay-2026-12-31/Draft-R498/Drift.lean) · 50 lines · [Study](../papers/relay-2026-12-31/Draft-R498/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R498/Drift-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Drift498.follow`](../papers/relay-2026-12-31/Draft-R498/Drift.lean#L9) | — | — |
| [`Drift498.telescope`](../papers/relay-2026-12-31/Draft-R498/Drift.lean#L21) | — | — |
| [`Drift498.improved`](../papers/relay-2026-12-31/Draft-R498/Drift.lean#L28) | — | — |
| [`Drift498.scale`](../papers/relay-2026-12-31/Draft-R498/Drift.lean#L38) | — | — |

## Draft-R499.Loss

[Open `papers/relay-2026-12-31/Draft-R499/Loss.lean`](../papers/relay-2026-12-31/Draft-R499/Loss.lean) · 33 lines · [Study](../papers/relay-2026-12-31/Draft-R499/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R499/Loss-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Loss499.split`](../papers/relay-2026-12-31/Draft-R499/Loss.lean#L8) | — | — |
| [`Loss499.cross`](../papers/relay-2026-12-31/Draft-R499/Loss.lean#L13) | — | — |
| [`Loss499.cost`](../papers/relay-2026-12-31/Draft-R499/Loss.lean#L16) | — | — |
| [`Loss499.step`](../papers/relay-2026-12-31/Draft-R499/Loss.lean#L23) | — | — |

## Draft-R499.Posterior

[Open `papers/relay-2026-12-31/Draft-R499/Posterior.lean`](../papers/relay-2026-12-31/Draft-R499/Posterior.lean) · 41 lines · [Study](../papers/relay-2026-12-31/Draft-R499/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R499/Posterior-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Posterior499.factor`](../papers/relay-2026-12-31/Draft-R499/Posterior.lean#L8) | — | — |
| [`Posterior499.envelope`](../papers/relay-2026-12-31/Draft-R499/Posterior.lean#L12) | — | — |
| [`Posterior499.odds`](../papers/relay-2026-12-31/Draft-R499/Posterior.lean#L17) | — | — |
| [`Posterior499.variance`](../papers/relay-2026-12-31/Draft-R499/Posterior.lean#L21) | — | — |
| [`Posterior499.telescope`](../papers/relay-2026-12-31/Draft-R499/Posterior.lean#L25) | — | — |
| [`Posterior499.price`](../papers/relay-2026-12-31/Draft-R499/Posterior.lean#L30) | — | — |

## Draft-R500.Cycles

[Open `papers/relay-2026-12-31/Draft-R500/Cycles.lean`](../papers/relay-2026-12-31/Draft-R500/Cycles.lean) · 38 lines · [Study](../papers/relay-2026-12-31/Draft-R500/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R500/Cycles-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Cycles500.length`](../papers/relay-2026-12-31/Draft-R500/Cycles.lean#L8) | — | — |
| [`Cycles500.reward`](../papers/relay-2026-12-31/Draft-R500/Cycles.lean#L13) | — | — |
| [`Cycles500.starts`](../papers/relay-2026-12-31/Draft-R500/Cycles.lean#L20) | — | — |
| [`Cycles500.constant`](../papers/relay-2026-12-31/Draft-R500/Cycles.lean#L24) | — | — |
| [`Cycles500.coefficient`](../papers/relay-2026-12-31/Draft-R500/Cycles.lean#L28) | — | — |

## Draft-R500.Quality

[Open `papers/relay-2026-12-31/Draft-R500/Quality.lean`](../papers/relay-2026-12-31/Draft-R500/Quality.lean) · 39 lines · [Study](../papers/relay-2026-12-31/Draft-R500/README.md) · [Compiler report](../papers/relay-2026-12-31/Draft-R500/Quality-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Quality500.erase`](../papers/relay-2026-12-31/Draft-R500/Quality.lean#L8) | — | — |
| [`Quality500.flip`](../papers/relay-2026-12-31/Draft-R500/Quality.lean#L11) | — | — |
| [`Quality500.split`](../papers/relay-2026-12-31/Draft-R500/Quality.lean#L15) | — | — |
| [`Quality500.accuracy`](../papers/relay-2026-12-31/Draft-R500/Quality.lean#L19) | — | — |
| [`Quality500.coarse`](../papers/relay-2026-12-31/Draft-R500/Quality.lean#L25) | — | — |
