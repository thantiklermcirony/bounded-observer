# Can a record select a law of motion?

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../papers/return-2026-12-24/)

From R78 onward. These Lean statements cover individual steps in the arguments about memory, information recovery, dynamics and measurement. The study guides give the assumptions and distinguish written results, numerical tests and physical proposals.

[Reading order](../papers/return-2026-12-24/README.md) · [Reports and reproduction](../papers/return-2026-12-24/CHECKS.md) · [Previous studies](measure.md)

**132 new sources · 1,131 new theorems and lemmas**

The counts include the follow-up to R78. The index counts the repeated sources in R79 and R95 once. The copies of [InsideKernel](one-law.md) used in R96 and R100 retain their original entries.

The index checks the saved compiler reports against the source print lists, including reports for the repeated studies. It also checks reports for five R87 definitions and one theorem imported by R96. Those six reports are outside the new theorem count. Rebuilding this directory does not recompile the proofs. Open a study’s checks for the replay steps.

## What R101 formalises

[`BO101.Link.choice_to_record`](../papers/return-2026-12-24/R101/Link/Link.lean#L24) combines the Port, Choice and Engine results with [`BO100.Delay.before`](../papers/return-2026-12-24/R100/Delay/Delay.lean#L60). Under its stated recurrence, two vanishing minors and a completion bound, it forces all terms after the first to vanish and gives a score margin of at least 9073/12500000 in the model.

The propagation argument and the circuit data analysis have separate evidence. See the [R101 study](../papers/return-2026-12-24/R101/README.md) for their assumptions and checks.

## Studies

Select a study to read its assumptions or a source count to jump to its first module.

| Study | Question | New sources | New statements | Checks |
| --- | --- | ---: | ---: | --- |
| [R78](../papers/return-2026-12-24/R78/README.md) | When can an observer keep the answer and still change the question? | [12](#r78balancebalance) | 254 | [Checks.md](../papers/return-2026-12-24/R78/Checks.md) |
| [After-R78](../papers/return-2026-12-24/After-R78/README.md) | How much can a second observer recover? | [2](#after-r78edge) | 17 | [verify.py](../papers/return-2026-12-24/After-R78/verify.py) |
| [R79](../papers/return-2026-12-24/R79/README.md) | What must the next observer inherit? | [6](#r79blockblock) | 90 | [Checks.md](../papers/return-2026-12-24/R79/Checks.md) |
| [R80](../papers/return-2026-12-24/R80/README.md) | Can a measuring device check itself from the inside? | [7](#r80blindblind) | 108 | [Checks.md](../papers/return-2026-12-24/R80/Checks.md) |
| [R81](../papers/return-2026-12-24/R81/README.md) | What does it cost an observer to be surprised? | [7](#r81depthdepth) | 89 | [Checks.md](../papers/return-2026-12-24/R81/Checks.md) |
| [R82](../papers/return-2026-12-24/R82/README.md) | How much of a collision law can one bit reveal? | [8](#r82bridgebridge) | 87 | [Checks.md](../papers/return-2026-12-24/R82/Checks.md) |
| [R83](../papers/return-2026-12-24/R83/README.md) | Can the interaction make its own records? | [3](#r83calibrationcalibration) | 27 | [Checks.md](../papers/return-2026-12-24/R83/Checks.md) |
| [R84](../papers/return-2026-12-24/R84/README.md) | A record without a pulse schedule | [9](#r84clockclock) | 57 | [Checks.md](../papers/return-2026-12-24/R84/Checks.md) |
| [R85](../papers/return-2026-12-24/R85/README.md) | The time hidden by an exchange measurement | [3](#r85delaydelay) | 19 | [Checks.md](../papers/return-2026-12-24/R85/Checks.md) |
| [R86](../papers/return-2026-12-24/R86/README.md) | Who checks the clock? | [2](#r86arcarc) | 13 | [Checks.md](../papers/return-2026-12-24/R86/Checks.md) |
| [R87](../papers/return-2026-12-24/R87/README.md) | The observer in the theorem | [4](#r87interviewinterview) | 19 | [Checks.md](../papers/return-2026-12-24/R87/Checks.md) |
| [R88](../papers/return-2026-12-24/R88/README.md) | How far can a map take you back? | [4](#r88horizonhorizon) | 30 | [Checks.md](../papers/return-2026-12-24/R88/Checks.md) |
| [R89](../papers/return-2026-12-24/R89/README.md) | What can a photograph of a clock leave out? | [6](#r89equalityequality) | 31 | [Checks.md](../papers/return-2026-12-24/R89/Checks.md) |
| [R90](../papers/return-2026-12-24/R90/README.md) | Can an observer tell that a record has been lost? | [3](#r90blindblind) | 17 | [Checks.md](../papers/return-2026-12-24/R90/Checks.md) |
| [R91](../papers/return-2026-12-24/R91/README.md) | What can a clock learn about its own limits? | [4](#r91certificatecertificate) | 22 | [Checks.md](../papers/return-2026-12-24/R91/Checks.md) |
| [R92](../papers/return-2026-12-24/R92/README.md) | Can a clock that expands with the universe detect expansion? | [5](#r92potentialpotential) | 26 | [Checks.md](../papers/return-2026-12-24/R92/Checks.md) |
| [R93](../papers/return-2026-12-24/R93/README.md) | When matter can keep time | [6](#r93dilutiondilution) | 27 | [Checks.md](../papers/return-2026-12-24/R93/Checks.md) |
| [R94](../papers/return-2026-12-24/R94/README.md) | What the spectrum forgets | [7](#r94bandband) | 25 | [Checks.md](../papers/return-2026-12-24/R94/Checks.md) |
| [R95](../papers/return-2026-12-24/R95/README.md) | How much of a clock survives in the sky? | [4](#r95bridgebridge) | 22 | [Checks.md](../papers/return-2026-12-24/R95/Checks.md) |
| [R96](../papers/return-2026-12-24/R96/README.md) | What can two observers learn together? | [4](#r96comparecompare) | 20 | [Checks.md](../papers/return-2026-12-24/R96/Checks.md) |
| [R97](../papers/return-2026-12-24/R97/README.md) | Which record carries the law? | [7](#r97bankbank) | 37 | [Checks.md](../papers/return-2026-12-24/R97/Checks.md) |
| [R98](../papers/return-2026-12-24/R98/README.md) | What must an observer remember? | [4](#r98bridgebridge) | 19 | [Checks.md](../papers/return-2026-12-24/R98/Checks.md) |
| [R99](../papers/return-2026-12-24/R99/README.md) | What an observer can learn from a record | [4](#r99capacitycapacity) | 25 | [Checks.md](../papers/return-2026-12-24/R99/Checks.md) |
| [R100](../papers/return-2026-12-24/R100/README.md) | What does a record keep? | [7](#r100chancechance) | 30 | [Checks.md](../papers/return-2026-12-24/R100/Checks.md) |
| [R101](../papers/return-2026-12-24/R101/README.md) | What can a record tell us about the world that made it? | [4](#r101choicechoice) | 20 | [Checks.md](../papers/return-2026-12-24/R101/Checks.md) |

### Sources counted once

| Repeated source | First entry | Additional report |
| --- | --- | --- |
| [R79/Memory/Edge.lean](../papers/return-2026-12-24/R79/Memory/Edge.lean) | [After-R78.Edge](#after-r78edge) | [Report](../papers/return-2026-12-24/R79/Memory/Edge-log.txt) |
| [R79/Memory/Guess.lean](../papers/return-2026-12-24/R79/Memory/Guess.lean) | [After-R78.Guess](#after-r78guess) | [Report](../papers/return-2026-12-24/R79/Memory/Guess-log.txt) |
| [R95/Escape/Escape.lean](../papers/return-2026-12-24/R95/Escape/Escape.lean) | [R93.Escape.Escape](#r93escapeescape) | [Report](../papers/return-2026-12-24/R95/Escape/Lean-log.txt) |
| [R95/Pair/Pair.lean](../papers/return-2026-12-24/R95/Pair/Pair.lean) | [R93.Pair.Pair](#r93pairpair) | [Report](../papers/return-2026-12-24/R95/Pair/Lean-log.txt) |

## Modules

| Module | Purpose | Named results |
| --- | --- | ---: |
| [R78.Balance.Balance](#r78balancebalance) | What thermal balance hides and two energy gaps reveal | 27 |
| [R78.Cross](#r78cross) | When can an observer keep the answer and still change the question? | 5 |
| [R78.Current.Current](#r78currentcurrent) | Can the clock's own momentum calibrate its phase? | 26 |
| [R78.Frame.Frame](#r78frameframe) | Which moving frames can carry their own calibration? | 28 |
| [R78.Parity.Parity](#r78parityparity) | How two unknown meters can calibrate one another | 11 |
| [R78.Record.Record](#r78recordrecord) | From interchangeable records to interacting quantum bits | 25 |
| [R78.Reference.Reference](#r78referencereference) | When the meter swaps jobs | 32 |
| [R78.Return.Return](#r78returnreturn) | Can the same pulse distinguish gain from drift? | 15 |
| [R78.Reuse.Reuse](#r78reusereuse) | Can one measurement check the previous one? | 21 |
| [R78.Terminal.Terminal](#r78terminalterminal) | A finite battery separates two kinds of quantum measurement | 29 |
| [R78.TwoReadings](#r78tworeadings) | When can an observer keep the answer and still change the question? | 7 |
| [R78.Wall.Wall](#r78wallwall) | When keeping a classical record costs a response | 28 |
| [After-R78.Edge](#after-r78edge) | How much can a second observer recover? | 10 |
| [After-R78.Guess](#after-r78guess) | How much can a second observer recover? | 7 |
| [R79.Block.Block](#r79blockblock) | What does a second use of a phase reference cost? | 15 |
| [R79.Echo](#r79echo) | What must the next observer inherit? | 12 |
| [R79.Relational.Relational](#r79relationalrelational) | A two-rail reference that survives every reading | 14 |
| [R79.Return.Return](#r79returnreturn) | A battery can keep its entire energy histogram while losing its phase | 20 |
| [R79.Second.Second](#r79secondsecond) | The second reading of a finite reference | 16 |
| [R79.Witness.Witness](#r79witnesswitness) | When guessing the direction becomes as hard as identifying the route | 13 |
| [R80.Blind.Blind](#r80blindblind) | When must the first signal leave a trace? | 11 |
| [R80.Capture.Capture](#r80capturecapture) | One machine that writes, tests and keeps its answers | 6 |
| [R80.Clock.Clock](#r80clockclock) | How still can a clock be when it says the records are ready? | 21 |
| [R80.Cut.Cut](#r80cutcut) | R80 · What can cross between two measurements? | 36 |
| [R80.Device.Device](#r80devicedevice) | Choose the test after both answers are written | 9 |
| [R80.Source.Source](#r80sourcesource) | Where a phase reference can come from inside the experiment | 16 |
| [R80.Tape.Tape](#r80tapetape) | What it costs to keep both answers | 9 |
| [R81.Depth.Depth](#r81depthdepth) | When work has to happen in order | 6 |
| [R81.Flow.Flow](#r81flowflow) | When expansion keeps a quantum notebook | 21 |
| [R81.Fuel.Fuel](#r81fuelfuel) | Fourteen records from a finite supply | 18 |
| [R81.Law.Law](#r81lawlaw) | Which way did the record travel? | 20 |
| [R81.Online.Online](#r81onlineonline) | What is one look back worth? | 8 |
| [R81.Together.Together](#r81togethertogether) | A measuring head that resets inside the same world | 7 |
| [R81.Window.Window](#r81windowwindow) | The bounded law as a sharp limit on reading a record | 9 |
| [R82.Bridge.Bridge](#r82bridgebridge) | Can one spin comparison certify all eight amplitudes? | 11 |
| [R82.Cross.Cross](#r82crosscross) | What crossing fixes and what a clock still sees | 21 |
| [R82.Meter.Meter](#r82metermeter) | Two disjoint records from seven crossing lines | 14 |
| [R82.Mirror.Mirror](#r82mirrormirror) | How to keep the test honest when speeds vary | 6 |
| [R82.Null.Null](#r82nullnull) | The quarter test | 5 |
| [R82.Packet.Packet](#r82packetpacket) | R82 • Which spin result survives unknown three-particle correlations? | 13 |
| [R82.Rival.Rival](#r82rivalrival) | Four scattering rules agree on every isolated fixed-charge pair | 14 |
| [R82.Synthesis.Synthesis](#r82synthesissynthesis) | A calibrated record selects the coherent exchange law | 3 |
| [R83.Calibration.Calibration](#r83calibrationcalibration) | Can ordinary spin preparations test the writer? | 12 |
| [R83.Copy.Copy](#r83copycopy) | A pair of spins can write its sector onto another pair | 10 |
| [R83.Fuel.Fuel](#r83fuelfuel) | The cost of getting a blank back | 5 |
| [R84.Clock.Clock](#r84clockclock) | How often can an internal clock certify a useful reading? | 5 |
| [R84.Cluster.Cluster](#r84clustercluster) | What distinguishes a shared system from two independent ones? | 5 |
| [R84.Escape.Escape](#r84escapeescape) | A single autonomous encounter with a long-lived record | 6 |
| [R84.Graph.Graph](#r84graphgraph) | Four spins • the exact price of equal-strength edges | 7 |
| [R84.Pair.Pair](#r84pairpair) | One interaction rule for isolated collisions and a writer | 6 |
| [R84.Probe.Probe](#r84probeprobe) | An equal-gap test using only final spin directions | 6 |
| [R84.Read.Read](#r84readread) | Measure the copying error directly | 5 |
| [R84.Selection.Selection](#r84selectionselection) | Which exchange strengths let an escaping system leave two records? | 10 |
| [R84.Speed.Speed](#r84speedspeed) | How quickly can four spins write two records? | 7 |
| [R85.Delay.Delay](#r85delaydelay) | The clock cost of imitating a relativistic exchange law | 7 |
| [R85.Flight.Flight](#r85flightflight) | A spin measurement and an arrival clock separate two scattering models | 6 |
| [R85.Rate.Rate](#r85raterate) | Two exact matches have an unavoidable slope cost | 6 |
| [R86.Arc.Arc](#r86arcarc) | A binary record of the phase hidden by the exchange rate | 7 |
| [R86.Rails.Rails](#r86railsrails) | Use another encounter as the reference | 6 |
| [R87.Interview.Interview](#r87interviewinterview) | R87 · The observer in the theorem | 3 |
| [R87.Location.Location](#r87locationlocation) | Knowing the law and knowing which case is yours | 3 |
| [R87.Observer.Observer](#r87observerobserver) | How much of the past must still be present? | 9 |
| [R87.Questions.Questions](#r87questionsquestions) | Five signs, six questions and sixteen linear directions | 4 |
| [R88.Horizon.Horizon](#r88horizonhorizon) | How long can one bit be updated without losing the way back? | 8 |
| [R88.Ledger.Ledger](#r88ledgerledger) | An ordinary count that runs both ways | 12 |
| [R88.ReturnMap.ReturnMap](#r88returnmapreturnmap) | R88 · How far can a map take you back? | 4 |
| [R88.Sharp.Sharp](#r88sharpsharp) | R88 · How far can a map take you back? | 6 |
| [R89.Equality.Equality](#r89equalityequality) | R89 · What can a photograph of a clock leave out? | 3 |
| [R89.Lens.Lens](#r89lenslens) | Which changes of a clock reading preserve its shape? | 6 |
| [R89.Rigidity.Rigidity](#r89rigidityrigidity) | R89 · What can a photograph of a clock leave out? | 2 |
| [R89.Speed.Speed](#r89speedspeed) | R89 · What can a photograph of a clock leave out? | 6 |
| [R89.Tape.Tape](#r89tapetape) | A reversible writer that leaves the past in place | 8 |
| [R89.Witness.Witness](#r89witnesswitness) | When the picture costs the observer information | 6 |
| [R90.Blind.Blind](#r90blindblind) | A phase sign can disappear below one part per billion | 6 |
| [R90.Recovery.Recovery](#r90recoveryrecovery) | When one clock reading certifies an entire quantum memory | 5 |
| [R90.Reference.Reference](#r90referencereference) | How small a reference can beat the two-setting count benchmark? | 6 |
| [R91.Certificate.Certificate](#r91certificatecertificate) | From ordinary guesses to recovery of every superposition | 5 |
| [R91.Control.Control](#r91controlcontrol) | When the direction of a clock becomes observable | 6 |
| [R91.Delays.Delays](#r91delaysdelays) | Four settings of the same clock | 5 |
| [R91.Frame.Frame](#r91frameframe) | From return probabilities to a four-direction frame | 6 |
| [R92.Potential.Potential](#r92potentialpotential) | Can a potential keep the clock aligned with light? | 4 |
| [R92.Readout.Readout](#r92readoutreadout) | When the clock and the light wave both slow down | 6 |
| [R92.Rotor.Rotor](#r92rotorrotor) | The same factor controls echo strength and quantum recoil | 5 |
| [R92.Sound.Sound](#r92soundsound) | What the two signal speeds tell the observer | 6 |
| [R92.Ward.Ward](#r92wardward) | The clock drift and the speed of signals | 5 |
| [R93.Dilution.Dilution](#r93dilutiondilution) | Dilution selects a clock that travels with its matter | 6 |
| [R93.Escape.Escape](#r93escapeescape) | How to read a proper clock from escaping photons | 6 |
| [R93.Inverse.Inverse](#r93inverseinverse) | When matter can keep time | 3 |
| [R93.Pair.Pair](#r93pairpair) | Two clock readings from one particle | 5 |
| [R93.Pressure.Pressure](#r93pressurepressure) | Which part of pressure can a clock measure? | 5 |
| [R93.Tagged.Tagged](#r93taggedtagged) | When matter can keep time | 2 |
| [R94.Band.Band](#r94bandband) | What the spectrum forgets | 3 |
| [R94.Blank.Blank](#r94blankblank) | A detector with one bit per window | 5 |
| [R94.Grid.Grid](#r94gridgrid) | How many more comparisons? | 1 |
| [R94.History.History](#r94historyhistory) | What could an exact expansion history tell us? | 4 |
| [R94.Kinetic.Kinetic](#r94kinetickinetic) | What pressure must a measurement leave behind? | 4 |
| [R94.Stress.Stress](#r94stressstress) | A local gravitational measurement that could distinguish A and B | 3 |
| [R94.Witness.Witness](#r94witnesswitness) | Six photons and a missing bit | 5 |
| [R95.Bridge.Bridge](#r95bridgebridge) | The recoil calibrates the clock ratio | 4 |
| [R95.Power.Power](#r95powerpower) | What survives an average over the sky? | 5 |
| [R95.Probes.Probes](#r95probesprobes) | Two clocks in a four-state subspace | 4 |
| [R95.Ring.Ring](#r95ringring) | Reconstruct a decay from a ring of clocks | 9 |
| [R96.Compare.Compare](#r96comparecompare) | An internal count and an external mass measurement | 4 |
| [R96.Lines.Lines](#r96lineslines) | Four photon lines give a coupling ratio | 5 |
| [R96.Origin.Origin](#r96originorigin) | When does the original return law fix the clock reference? | 4 |
| [R96.Rank.Rank](#r96rankrank) | What can two observers learn together? | 7 |
| [R97.Bank.Bank](#r97bankbank) | What the spectrum forgets about the observer's record | 8 |
| [R97.Gains.Gains](#r97gainsgains) | Five identical readings, then one that separates the devices | 5 |
| [R97.Label.Label](#r97labellabel) | The record already in the apparatus | 5 |
| [R97.Limit.Limit](#r97limitlimit) | A finite experiment that cannot give the exact law | 4 |
| [R97.Mask.Mask](#r97maskmask) | Which record carries the law? | 6 |
| [R97.Still.Still](#r97stillstill) | Six stationary readings predict the shape of four transitions | 5 |
| [R97.Sweep.Sweep](#r97sweepsweep) | What can one family of clock tests force? | 4 |
| [R98.Bridge.Bridge](#r98bridgebridge) | A single theorem from the original law to a failed fit | 3 |
| [R98.Certificate.Certificate](#r98certificatecertificate) | A box of measured counts no two-state quantum record can fit | 5 |
| [R98.Foundation.Foundation](#r98foundationfoundation) | From the return law to an experimental table | 5 |
| [R98.Scale.Scale](#r98scalescale) | When two records determine their own scale | 6 |
| [R99.Capacity.Capacity](#r99capacitycapacity) | Can a completely random spare register reveal the interaction? | 3 |
| [R99.Minimum.Minimum](#r99minimumminimum) | The smallest linear description allowed by the tables | 7 |
| [R99.Pair.Pair](#r99pairpair) | A local measurement of a whole-device return ratio | 12 |
| [R99.Rare.Rare](#r99rarerare) | The rare result at long delays | 3 |
| [R100.Chance.Chance](#r100chancechance) | What makes a return weight a chance? | 5 |
| [R100.Cost.Cost](#r100costcost) | The price of waiting under a conservation law | 3 |
| [R100.Delay.Delay](#r100delaydelay) | One bit arrives late | 7 |
| [R100.Game.Game](#r100gamegame) | From a passive table to an experiment with a choice | 3 |
| [R100.Matching.Matching](#r100matchingmatching) | Testing every pairing without choosing a lucky one | 3 |
| [R100.Reuse.Reuse](#r100reusereuse) | What can a reader learn while returning its phase standard? | 4 |
| [R100.Select.Select](#r100selectselect) | Which question selects a record? | 5 |
| [R101.Choice.Choice](#r101choicechoice) | Two boundaries distinguish the order of operations | 5 |
| [R101.Engine.Engine](#r101engineengine) | A reader that pays for its own clock | 6 |
| [R101.Link.Link](#r101linklink) | Can the clock itself travel? | 2 |
| [R101.Port.Port](#r101portport) | How much can cross one boundary? | 7 |

## R78.Balance.Balance

[Open `papers/return-2026-12-24/R78/Balance/Balance.lean`](../papers/return-2026-12-24/R78/Balance/Balance.lean) · 201 lines · [Study](../papers/return-2026-12-24/R78/Balance/README.md) · [Compiler report](../papers/return-2026-12-24/R78/Balance/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ThermalBalance.exchange`](../papers/return-2026-12-24/R78/Balance/Balance.lean#L11) | — | — |
| [`ThermalBalance.balanced`](../papers/return-2026-12-24/R78/Balance/Balance.lean#L15) | — | — |
| [`ThermalBalance.contrast`](../papers/return-2026-12-24/R78/Balance/Balance.lean#L18) | — | — |
| [`ThermalBalance.quadruple`](../papers/return-2026-12-24/R78/Balance/Balance.lean#L24) | — | — |
| [`ThermalBalance.gridMix`](../papers/return-2026-12-24/R78/Balance/Balance.lean#L29) | — | — |
| [`ThermalBalance.determinant`](../papers/return-2026-12-24/R78/Balance/Balance.lean#L35) | — | — |
| [`ThermalBalance.scalarProduct`](../papers/return-2026-12-24/R78/Balance/Balance.lean#L39) | — | — |
| [`ThermalBalance.fourthLine`](../papers/return-2026-12-24/R78/Balance/Balance.lean#L43) | — | — |
| [`ThermalBalance.lineScale`](../papers/return-2026-12-24/R78/Balance/Balance.lean#L46) | — | — |
| [`ThermalBalance.lineSlope`](../papers/return-2026-12-24/R78/Balance/Balance.lean#L52) | — | — |
| [`ThermalBalance.lineRecover`](../papers/return-2026-12-24/R78/Balance/Balance.lean#L58) | — | — |
| [`ThermalBalance.trianglePhase`](../papers/return-2026-12-24/R78/Balance/Balance.lean#L66) | — | — |
| [`ThermalBalance.triangleReal`](../papers/return-2026-12-24/R78/Balance/Balance.lean#L79) | — | — |
| [`ThermalBalance.triangleImag`](../papers/return-2026-12-24/R78/Balance/Balance.lean#L84) | — | — |
| [`ThermalBalance.adjacentDot`](../papers/return-2026-12-24/R78/Balance/Balance.lean#L89) | — | — |
| [`ThermalBalance.adjacentChord`](../papers/return-2026-12-24/R78/Balance/Balance.lean#L93) | — | — |
| [`ThermalBalance.adjacentCross`](../papers/return-2026-12-24/R78/Balance/Balance.lean#L98) | — | — |
| [`ThermalBalance.detects`](../papers/return-2026-12-24/R78/Balance/Balance.lean#L102) | — | — |
| [`ThermalBalance.cotangent`](../papers/return-2026-12-24/R78/Balance/Balance.lean#L111) | — | — |
| [`ThermalBalance.difference`](../papers/return-2026-12-24/R78/Balance/Balance.lean#L118) | — | — |
| [`ThermalBalance.gainIdentity`](../papers/return-2026-12-24/R78/Balance/Balance.lean#L124) | — | — |
| [`ThermalBalance.strict`](../papers/return-2026-12-24/R78/Balance/Balance.lean#L136) | — | — |
| [`ThermalBalance.unique`](../papers/return-2026-12-24/R78/Balance/Balance.lean#L142) | — | — |
| [`ThermalBalance.zeroBlind`](../papers/return-2026-12-24/R78/Balance/Balance.lean#L147) | — | — |
| [`ThermalBalance.drift`](../papers/return-2026-12-24/R78/Balance/Balance.lean#L154) | — | — |
| [`ThermalBalance.secondQuery`](../papers/return-2026-12-24/R78/Balance/Balance.lean#L157) | — | — |
| [`ThermalBalance.calibrate`](../papers/return-2026-12-24/R78/Balance/Balance.lean#L165) | — | — |

## R78.Cross

[Open `papers/return-2026-12-24/R78/Cross.lean`](../papers/return-2026-12-24/R78/Cross.lean) · 78 lines · [Study](../papers/return-2026-12-24/R78/README.md) · [Compiler report](../papers/return-2026-12-24/R78/Cross-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`JointGain.ordered`](../papers/return-2026-12-24/R78/Cross.lean#L14) | — | — |
| [`JointGain.joint_iff`](../papers/return-2026-12-24/R78/Cross.lean#L20) | — | — |
| [`JointGain.thermal_window`](../papers/return-2026-12-24/R78/Cross.lean#L35) | — | — |
| [`JointGain.forecast`](../papers/return-2026-12-24/R78/Cross.lean#L58) | — | — |
| [`JointGain.hidden_gain`](../papers/return-2026-12-24/R78/Cross.lean#L68) | — | — |

## R78.Current.Current

[Open `papers/return-2026-12-24/R78/Current/Current.lean`](../papers/return-2026-12-24/R78/Current/Current.lean) · 242 lines · [Study](../papers/return-2026-12-24/R78/Current/README.md) · [Compiler report](../papers/return-2026-12-24/R78/Current/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Current.sector`](../papers/return-2026-12-24/R78/Current/Current.lean#L14) | — | — |
| [`Current.total`](../papers/return-2026-12-24/R78/Current/Current.lean#L22) | — | — |
| [`Current.ward`](../papers/return-2026-12-24/R78/Current/Current.lean#L29) | — | — |
| [`Current.leftResponse`](../papers/return-2026-12-24/R78/Current/Current.lean#L34) | — | — |
| [`Current.halfDerivative`](../papers/return-2026-12-24/R78/Current/Current.lean#L38) | — | — |
| [`Current.calibrated`](../papers/return-2026-12-24/R78/Current/Current.lean#L43) | — | — |
| [`Current.localOnly`](../papers/return-2026-12-24/R78/Current/Current.lean#L51) | — | — |
| [`Current.invisibleShift`](../papers/return-2026-12-24/R78/Current/Current.lean#L57) | — | — |
| [`Current.additiveRectangle`](../papers/return-2026-12-24/R78/Current/Current.lean#L60) | — | — |
| [`Current.forbiddenRectangle`](../papers/return-2026-12-24/R78/Current/Current.lean#L63) | — | — |
| [`Current.sumAndDifference`](../papers/return-2026-12-24/R78/Current/Current.lean#L69) | — | — |
| [`Current.uniformUnique`](../papers/return-2026-12-24/R78/Current/Current.lean#L74) | — | — |
| [`Current.balanced`](../papers/return-2026-12-24/R78/Current/Current.lean#L80) | — | — |
| [`Current.rangeCut`](../papers/return-2026-12-24/R78/Current/Current.lean#L86) | — | — |
| [`Current.winding`](../papers/return-2026-12-24/R78/Current/Current.lean#L89) | — | — |
| [`Current.compactSelection`](../papers/return-2026-12-24/R78/Current/Current.lean#L94) | — | — |
| [`Current.normalized`](../papers/return-2026-12-24/R78/Current/Current.lean#L107) | — | — |
| [`Current.nearInteger`](../papers/return-2026-12-24/R78/Current/Current.lean#L112) | — | — |
| [`Current.noisySelection`](../papers/return-2026-12-24/R78/Current/Current.lean#L117) | — | — |
| [`Current.interferometer`](../papers/return-2026-12-24/R78/Current/Current.lean#L140) | — | — |
| [`Current.minimalSeparation`](../papers/return-2026-12-24/R78/Current/Current.lean#L144) | — | — |
| [`Current.kineticRival`](../papers/return-2026-12-24/R78/Current/Current.lean#L150) | — | — |
| [`Current.groupDerivative`](../papers/return-2026-12-24/R78/Current/Current.lean#L155) | — | — |
| [`Current.character`](../papers/return-2026-12-24/R78/Current/Current.lean#L167) | — | — |
| [`Current.dialSelection`](../papers/return-2026-12-24/R78/Current/Current.lean#L183) | — | — |
| [`Current.chargedSelection`](../papers/return-2026-12-24/R78/Current/Current.lean#L203) | — | — |

## R78.Frame.Frame

[Open `papers/return-2026-12-24/R78/Frame/Frame.lean`](../papers/return-2026-12-24/R78/Frame/Frame.lean) · 308 lines · [Study](../papers/return-2026-12-24/R78/Frame/README.md) · [Compiler report](../papers/return-2026-12-24/R78/Frame/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Frame.bracket`](../papers/return-2026-12-24/R78/Frame/Frame.lean#L33) | — | — |
| [`Frame.restDrift`](../papers/return-2026-12-24/R78/Frame/Frame.lean#L38) | — | — |
| [`Frame.noDrift`](../papers/return-2026-12-24/R78/Frame/Frame.lean#L42) | — | — |
| [`Frame.unitConflict`](../papers/return-2026-12-24/R78/Frame/Frame.lean#L46) | — | — |
| [`Frame.compensated`](../papers/return-2026-12-24/R78/Frame/Frame.lean#L52) | — | — |
| [`Frame.angular`](../papers/return-2026-12-24/R78/Frame/Frame.lean#L58) | — | — |
| [`Frame.isometry`](../papers/return-2026-12-24/R78/Frame/Frame.lean#L64) | — | — |
| [`Frame.inverseStep`](../papers/return-2026-12-24/R78/Frame/Frame.lean#L70) | — | — |
| [`Frame.twoBlind`](../papers/return-2026-12-24/R78/Frame/Frame.lean#L84) | — | — |
| [`Frame.threeLegs`](../papers/return-2026-12-24/R78/Frame/Frame.lean#L87) | — | — |
| [`Frame.returnNorm`](../papers/return-2026-12-24/R78/Frame/Frame.lean#L90) | — | — |
| [`Frame.returnScalar`](../papers/return-2026-12-24/R78/Frame/Frame.lean#L95) | — | — |
| [`Frame.returnSquare`](../papers/return-2026-12-24/R78/Frame/Frame.lean#L102) | — | — |
| [`Frame.exactReturn`](../papers/return-2026-12-24/R78/Frame/Frame.lean#L106) | — | — |
| [`Frame.collinear`](../papers/return-2026-12-24/R78/Frame/Frame.lean#L117) | — | — |
| [`Frame.lengthUnique`](../papers/return-2026-12-24/R78/Frame/Frame.lean#L123) | — | — |
| [`Frame.quadrature`](../papers/return-2026-12-24/R78/Frame/Frame.lean#L129) | — | — |
| [`Frame.samePair`](../papers/return-2026-12-24/R78/Frame/Frame.lean#L133) | — | — |
| [`Frame.identified`](../papers/return-2026-12-24/R78/Frame/Frame.lean#L162) | — | — |
| [`Frame.driftingReference`](../papers/return-2026-12-24/R78/Frame/Frame.lean#L175) | — | — |
| [`Frame.angleError`](../papers/return-2026-12-24/R78/Frame/Frame.lean#L179) | — | — |
| [`Frame.dimension`](../papers/return-2026-12-24/R78/Frame/Frame.lean#L196) | — | — |
| [`Frame.coneBound`](../papers/return-2026-12-24/R78/Frame/Frame.lean#L224) | — | — |
| [`Frame.coneExcess`](../papers/return-2026-12-24/R78/Frame/Frame.lean#L230) | — | — |
| [`Frame.twoWays`](../papers/return-2026-12-24/R78/Frame/Frame.lean#L243) | — | — |
| [`Frame.inverseAngular`](../papers/return-2026-12-24/R78/Frame/Frame.lean#L248) | — | — |
| [`Frame.transverseDefect`](../papers/return-2026-12-24/R78/Frame/Frame.lean#L260) | — | — |
| [`Frame.impossibleTransport`](../papers/return-2026-12-24/R78/Frame/Frame.lean#L268) | — | — |

## R78.Parity.Parity

[Open `papers/return-2026-12-24/R78/Parity/Parity.lean`](../papers/return-2026-12-24/R78/Parity/Parity.lean) · 103 lines · [Study](../papers/return-2026-12-24/R78/Parity/README.md) · [Compiler report](../papers/return-2026-12-24/R78/Parity/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Parity.polar`](../papers/return-2026-12-24/R78/Parity/Parity.lean#L15) | — | — |
| [`Parity.stack`](../papers/return-2026-12-24/R78/Parity/Parity.lean#L20) | — | — |
| [`Parity.area`](../papers/return-2026-12-24/R78/Parity/Parity.lean#L26) | — | — |
| [`Parity.table`](../papers/return-2026-12-24/R78/Parity/Parity.lean#L33) | — | — |
| [`Parity.combination`](../papers/return-2026-12-24/R78/Parity/Parity.lean#L40) | — | — |
| [`Parity.contrast`](../papers/return-2026-12-24/R78/Parity/Parity.lean#L46) | — | — |
| [`Parity.discriminant`](../papers/return-2026-12-24/R78/Parity/Parity.lean#L52) | — | — |
| [`Parity.eliminate`](../papers/return-2026-12-24/R78/Parity/Parity.lean#L58) | — | — |
| [`Parity.nullIff`](../papers/return-2026-12-24/R78/Parity/Parity.lean#L64) | — | — |
| [`Parity.ratio`](../papers/return-2026-12-24/R78/Parity/Parity.lean#L76) | — | — |
| [`Parity.blind`](../papers/return-2026-12-24/R78/Parity/Parity.lean#L88) | — | — |

## R78.Record.Record

[Open `papers/return-2026-12-24/R78/Record/Record.lean`](../papers/return-2026-12-24/R78/Record/Record.lean) · 431 lines · [Study](../papers/return-2026-12-24/R78/Record/README.md) · [Compiler report](../papers/return-2026-12-24/R78/Record/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record.potential`](../papers/return-2026-12-24/R78/Record/Record.lean#L23) | — | — |
| [`Record.flatZero`](../papers/return-2026-12-24/R78/Record/Record.lean#L30) | — | — |
| [`Record.triangleBound`](../papers/return-2026-12-24/R78/Record/Record.lean#L45) | — | — |
| [`Record.contracts`](../papers/return-2026-12-24/R78/Record/Record.lean#L65) | — | — |
| [`Record.repeated`](../papers/return-2026-12-24/R78/Record/Record.lean#L69) | — | — |
| [`Record.saturated`](../papers/return-2026-12-24/R78/Record/Record.lean#L88) | — | — |
| [`Record.dotDerivative`](../papers/return-2026-12-24/R78/Record/Record.lean#L104) | — | — |
| [`Record.zeroSlope`](../papers/return-2026-12-24/R78/Record/Record.lean#L110) | — | — |
| [`Record.tangentOne`](../papers/return-2026-12-24/R78/Record/Record.lean#L127) | — | — |
| [`Record.productTangent`](../papers/return-2026-12-24/R78/Record/Record.lean#L145) | — | — |
| [`Record.doubleSkew`](../papers/return-2026-12-24/R78/Record/Record.lean#L173) | — | — |
| [`Record.blockZero`](../papers/return-2026-12-24/R78/Record/Record.lean#L178) | — | — |
| [`Record.separated`](../papers/return-2026-12-24/R78/Record/Record.lean#L197) | — | — |
| [`Record.removeRight`](../papers/return-2026-12-24/R78/Record/Record.lean#L225) | — | — |
| [`Record.interactionDimension`](../papers/return-2026-12-24/R78/Record/Record.lean#L248) | — | — |
| [`Record.isolateLeft`](../papers/return-2026-12-24/R78/Record/Record.lean#L267) | — | — |
| [`Record.swapSquares`](../papers/return-2026-12-24/R78/Record/Record.lean#L273) | — | — |
| [`Record.interactionLine`](../papers/return-2026-12-24/R78/Record/Record.lean#L281) | — | — |
| [`Record.marginals`](../papers/return-2026-12-24/R78/Record/Record.lean#L311) | — | — |
| [`Record.cycleMeans`](../papers/return-2026-12-24/R78/Record/Record.lean#L320) | — | — |
| [`Record.readBound`](../papers/return-2026-12-24/R78/Record/Record.lean#L335) | — | — |
| [`Record.equalContrasts`](../papers/return-2026-12-24/R78/Record/Record.lean#L350) | — | — |
| [`Record.signedGain`](../papers/return-2026-12-24/R78/Record/Record.lean#L359) | — | — |
| [`Record.positivityIff`](../papers/return-2026-12-24/R78/Record/Record.lean#L375) | — | — |
| [`Record.equalBudget`](../papers/return-2026-12-24/R78/Record/Record.lean#L397) | — | — |

## R78.Reference.Reference

[Open `papers/return-2026-12-24/R78/Reference/Reference.lean`](../papers/return-2026-12-24/R78/Reference/Reference.lean) · 237 lines · [Study](../papers/return-2026-12-24/R78/Reference/README.md) · [Compiler report](../papers/return-2026-12-24/R78/Reference/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ThermalReference.shiftedLine`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L11) | — | — |
| [`ThermalReference.oppositeNull`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L17) | — | — |
| [`ThermalReference.routeInterference`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L24) | — | — |
| [`ThermalReference.swappedPower`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L29) | — | — |
| [`ThermalReference.directionDifference`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L35) | — | — |
| [`ThermalReference.signWithoutLeak`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L41) | — | — |
| [`ThermalReference.parabola`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L51) | — | — |
| [`ThermalReference.recoverOffset`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L57) | — | — |
| [`ThermalReference.squaredGain`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L61) | — | — |
| [`ThermalReference.unitTest`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L69) | — | — |
| [`ThermalReference.fourthShift`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L84) | — | — |
| [`ThermalReference.nullBias`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L90) | — | — |
| [`ThermalReference.firstHarmonic`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L96) | — | — |
| [`ThermalReference.twoTones`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L103) | — | — |
| [`ThermalReference.ratio`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L109) | — | — |
| [`ThermalReference.bothDark`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L113) | — | — |
| [`ThermalReference.imaginaryPart`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L118) | — | — |
| [`ThermalReference.reciprocalPhases`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L125) | — | — |
| [`ThermalReference.phaseMagnitude`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L131) | — | — |
| [`ThermalReference.routeRatio`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L137) | — | — |
| [`ThermalReference.productTest`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L145) | — | — |
| [`ThermalReference.productCentre`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L152) | — | — |
| [`ThermalReference.upstreamGain`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L158) | — | — |
| [`ThermalReference.upstreamEquality`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L161) | — | — |
| [`ThermalReference.signConvention`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L165) | — | — |
| [`ThermalReference.changingCentreRatio`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L172) | — | — |
| [`ThermalReference.ratioComponents`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L178) | — | — |
| [`ThermalReference.removeChange`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L185) | — | — |
| [`ThermalReference.removeCentre`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L189) | — | — |
| [`ThermalReference.recoverTwoLines`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L192) | — | — |
| [`ThermalReference.heldSpectrum`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L197) | — | — |
| [`ThermalReference.badShift`](../papers/return-2026-12-24/R78/Reference/Reference.lean#L200) | — | — |

## R78.Return.Return

[Open `papers/return-2026-12-24/R78/Return/Return.lean`](../papers/return-2026-12-24/R78/Return/Return.lean) · 176 lines · [Study](../papers/return-2026-12-24/R78/Return/README.md) · [Compiler report](../papers/return-2026-12-24/R78/Return/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ReturnMeter.geometric`](../papers/return-2026-12-24/R78/Return/Return.lean#L18) | — | — |
| [`ReturnMeter.normalized`](../papers/return-2026-12-24/R78/Return/Return.lean#L23) | — | — |
| [`ReturnMeter.scaleRatio`](../papers/return-2026-12-24/R78/Return/Return.lean#L32) | — | — |
| [`ReturnMeter.scaleUnique`](../papers/return-2026-12-24/R78/Return/Return.lean#L42) | — | — |
| [`ReturnMeter.parked`](../papers/return-2026-12-24/R78/Return/Return.lean#L50) | — | — |
| [`ReturnMeter.recurrence`](../papers/return-2026-12-24/R78/Return/Return.lean#L53) | — | — |
| [`ReturnMeter.area`](../papers/return-2026-12-24/R78/Return/Return.lean#L58) | — | — |
| [`ReturnMeter.nonblind`](../papers/return-2026-12-24/R78/Return/Return.lean#L64) | — | — |
| [`ReturnMeter.signedArea`](../papers/return-2026-12-24/R78/Return/Return.lean#L72) | — | — |
| [`ReturnMeter.exchangeSign`](../papers/return-2026-12-24/R78/Return/Return.lean#L79) | — | — |
| [`ReturnMeter.phaseUnique`](../papers/return-2026-12-24/R78/Return/Return.lean#L82) | — | — |
| [`ReturnMeter.identified`](../papers/return-2026-12-24/R78/Return/Return.lean#L120) | — | — |
| [`ReturnMeter.localGauge`](../papers/return-2026-12-24/R78/Return/Return.lean#L134) | — | — |
| [`ReturnMeter.realRival`](../papers/return-2026-12-24/R78/Return/Return.lean#L137) | — | — |
| [`ReturnMeter.errorBound`](../papers/return-2026-12-24/R78/Return/Return.lean#L141) | — | — |

## R78.Reuse.Reuse

[Open `papers/return-2026-12-24/R78/Reuse/Reuse.lean`](../papers/return-2026-12-24/R78/Reuse/Reuse.lean) · 184 lines · [Study](../papers/return-2026-12-24/R78/Reuse/README.md) · [Compiler report](../papers/return-2026-12-24/R78/Reuse/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Reuse.observedPair`](../papers/return-2026-12-24/R78/Reuse/Reuse.lean#L18) | — | — |
| [`Reuse.observedTriple`](../papers/return-2026-12-24/R78/Reuse/Reuse.lean#L21) | — | — |
| [`Reuse.reachable`](../papers/return-2026-12-24/R78/Reuse/Reuse.lean#L25) | — | — |
| [`Reuse.blockIdentification`](../papers/return-2026-12-24/R78/Reuse/Reuse.lean#L35) | — | — |
| [`Reuse.spectralData`](../papers/return-2026-12-24/R78/Reuse/Reuse.lean#L46) | — | — |
| [`Reuse.cpSymmetry`](../papers/return-2026-12-24/R78/Reuse/Reuse.lean#L60) | — | — |
| [`Reuse.axes`](../papers/return-2026-12-24/R78/Reuse/Reuse.lean#L69) | — | — |
| [`Reuse.nullForces`](../papers/return-2026-12-24/R78/Reuse/Reuse.lean#L76) | — | — |
| [`Reuse.balancedProducts`](../papers/return-2026-12-24/R78/Reuse/Reuse.lean#L83) | — | — |
| [`Reuse.phaseScan`](../papers/return-2026-12-24/R78/Reuse/Reuse.lean#L96) | — | — |
| [`Reuse.fourthMemory`](../papers/return-2026-12-24/R78/Reuse/Reuse.lean#L103) | — | — |
| [`Reuse.fourthExpansion`](../papers/return-2026-12-24/R78/Reuse/Reuse.lean#L109) | — | — |
| [`Reuse.bellZeroSlot`](../papers/return-2026-12-24/R78/Reuse/Reuse.lean#L113) | — | — |
| [`Reuse.quarterSign`](../papers/return-2026-12-24/R78/Reuse/Reuse.lean#L118) | — | — |
| [`Reuse.noiseBand`](../papers/return-2026-12-24/R78/Reuse/Reuse.lean#L123) | — | — |
| [`Reuse.spent`](../papers/return-2026-12-24/R78/Reuse/Reuse.lean#L133) | — | — |
| [`Reuse.logicalSector`](../papers/return-2026-12-24/R78/Reuse/Reuse.lean#L138) | — | — |
| [`Reuse.hiddenLabel`](../papers/return-2026-12-24/R78/Reuse/Reuse.lean#L141) | — | — |
| [`Reuse.parityPrediction`](../papers/return-2026-12-24/R78/Reuse/Reuse.lean#L143) | — | — |
| [`Reuse.packetWeights`](../papers/return-2026-12-24/R78/Reuse/Reuse.lean#L150) | — | — |
| [`Reuse.noisyInsertion`](../papers/return-2026-12-24/R78/Reuse/Reuse.lean#L155) | — | — |

## R78.Terminal.Terminal

[Open `papers/return-2026-12-24/R78/Terminal/Terminal.lean`](../papers/return-2026-12-24/R78/Terminal/Terminal.lean) · 278 lines · [Study](../papers/return-2026-12-24/R78/Terminal/README.md) · [Compiler report](../papers/return-2026-12-24/R78/Terminal/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Terminal.twoCaps`](../papers/return-2026-12-24/R78/Terminal/Terminal.lean#L12) | — | — |
| [`Terminal.circle`](../papers/return-2026-12-24/R78/Terminal/Terminal.lean#L17) | — | — |
| [`Terminal.flatSupport`](../papers/return-2026-12-24/R78/Terminal/Terminal.lean#L22) | — | — |
| [`Terminal.squares`](../papers/return-2026-12-24/R78/Terminal/Terminal.lean#L35) | — | — |
| [`Terminal.steepSupport`](../papers/return-2026-12-24/R78/Terminal/Terminal.lean#L42) | — | — |
| [`Terminal.steepOnly`](../papers/return-2026-12-24/R78/Terminal/Terminal.lean#L50) | — | — |
| [`Terminal.ratioStep`](../papers/return-2026-12-24/R78/Terminal/Terminal.lean#L69) | — | — |
| [`Terminal.evenSteep`](../papers/return-2026-12-24/R78/Terminal/Terminal.lean#L77) | — | — |
| [`Terminal.oddSteep`](../papers/return-2026-12-24/R78/Terminal/Terminal.lean#L82) | — | — |
| [`Terminal.earlierSteep`](../papers/return-2026-12-24/R78/Terminal/Terminal.lean#L92) | — | — |
| [`Terminal.chainBound`](../papers/return-2026-12-24/R78/Terminal/Terminal.lean#L97) | — | — |
| [`Terminal.oddMixture`](../papers/return-2026-12-24/R78/Terminal/Terminal.lean#L106) | — | — |
| [`Terminal.oddShort`](../papers/return-2026-12-24/R78/Terminal/Terminal.lean#L112) | — | — |
| [`Terminal.oddEarlier`](../papers/return-2026-12-24/R78/Terminal/Terminal.lean#L120) | — | — |
| [`Terminal.oddLong`](../papers/return-2026-12-24/R78/Terminal/Terminal.lean#L126) | — | — |
| [`Terminal.threeIdentity`](../papers/return-2026-12-24/R78/Terminal/Terminal.lean#L138) | — | — |
| [`Terminal.threeNear`](../papers/return-2026-12-24/R78/Terminal/Terminal.lean#L142) | — | — |
| [`Terminal.threeNorms`](../papers/return-2026-12-24/R78/Terminal/Terminal.lean#L150) | — | — |
| [`Terminal.equalScores`](../papers/return-2026-12-24/R78/Terminal/Terminal.lean#L160) | — | — |
| [`Terminal.ratioCap`](../papers/return-2026-12-24/R78/Terminal/Terminal.lean#L164) | — | — |
| [`Terminal.balancedUpper`](../papers/return-2026-12-24/R78/Terminal/Terminal.lean#L168) | — | — |
| [`Terminal.dualBound`](../papers/return-2026-12-24/R78/Terminal/Terminal.lean#L174) | — | — |
| [`Terminal.sideBound`](../papers/return-2026-12-24/R78/Terminal/Terminal.lean#L184) | — | — |
| [`Terminal.evenJoin`](../papers/return-2026-12-24/R78/Terminal/Terminal.lean#L196) | — | — |
| [`Terminal.oddJoin`](../papers/return-2026-12-24/R78/Terminal/Terminal.lean#L202) | — | — |
| [`Terminal.threeKeep`](../papers/return-2026-12-24/R78/Terminal/Terminal.lean#L209) | — | — |
| [`Terminal.momentBudget`](../papers/return-2026-12-24/R78/Terminal/Terminal.lean#L215) | — | — |
| [`Terminal.overlapGap`](../papers/return-2026-12-24/R78/Terminal/Terminal.lean#L221) | — | — |
| [`Terminal.ratioDrift`](../papers/return-2026-12-24/R78/Terminal/Terminal.lean#L237) | — | — |

## R78.TwoReadings

[Open `papers/return-2026-12-24/R78/TwoReadings.lean`](../papers/return-2026-12-24/R78/TwoReadings.lean) · 110 lines · [Study](../papers/return-2026-12-24/R78/README.md) · [Compiler report](../papers/return-2026-12-24/R78/TwoReadings-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`TwoReadings.sphere`](../papers/return-2026-12-24/R78/TwoReadings.lean#L21) | — | — |
| [`TwoReadings.setting`](../papers/return-2026-12-24/R78/TwoReadings.lean#L27) | — | — |
| [`TwoReadings.disk`](../papers/return-2026-12-24/R78/TwoReadings.lean#L37) | — | — |
| [`TwoReadings.completeBall`](../papers/return-2026-12-24/R78/TwoReadings.lean#L50) | — | — |
| [`TwoReadings.robustSeparation`](../papers/return-2026-12-24/R78/TwoReadings.lean#L67) | — | — |
| [`TwoReadings.halfExample`](../papers/return-2026-12-24/R78/TwoReadings.lean#L78) | — | — |
| [`TwoReadings.twoReadings`](../papers/return-2026-12-24/R78/TwoReadings.lean#L85) | — | — |

## R78.Wall.Wall

[Open `papers/return-2026-12-24/R78/Wall/Wall.lean`](../papers/return-2026-12-24/R78/Wall/Wall.lean) · 405 lines · [Study](../papers/return-2026-12-24/R78/Wall/README.md) · [Compiler report](../papers/return-2026-12-24/R78/Wall/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Wall.existsContact`](../papers/return-2026-12-24/R78/Wall/Wall.lean#L28) | — | — |
| [`Wall.gapDerivative`](../papers/return-2026-12-24/R78/Wall/Wall.lean#L47) | — | — |
| [`Wall.sineFalls`](../papers/return-2026-12-24/R78/Wall/Wall.lean#L51) | — | — |
| [`Wall.steeper`](../papers/return-2026-12-24/R78/Wall/Wall.lean#L58) | — | — |
| [`Wall.leftOfContact`](../papers/return-2026-12-24/R78/Wall/Wall.lean#L66) | — | — |
| [`Wall.rightOfContact`](../papers/return-2026-12-24/R78/Wall/Wall.lean#L74) | — | — |
| [`Wall.tailBound`](../papers/return-2026-12-24/R78/Wall/Wall.lean#L83) | — | — |
| [`Wall.positiveAway`](../papers/return-2026-12-24/R78/Wall/Wall.lean#L90) | — | — |
| [`Wall.exactZeros`](../papers/return-2026-12-24/R78/Wall/Wall.lean#L111) | — | — |
| [`Wall.universal`](../papers/return-2026-12-24/R78/Wall/Wall.lean#L121) | — | — |
| [`Wall.maximal`](../papers/return-2026-12-24/R78/Wall/Wall.lean#L126) | — | — |
| [`Wall.uniqueContact`](../papers/return-2026-12-24/R78/Wall/Wall.lean#L133) | — | — |
| [`Wall.translated`](../papers/return-2026-12-24/R78/Wall/Wall.lean#L140) | — | — |
| [`Wall.contactSquares`](../papers/return-2026-12-24/R78/Wall/Wall.lean#L149) | — | — |
| [`Wall.expLower`](../papers/return-2026-12-24/R78/Wall/Wall.lean#L163) | — | — |
| [`Wall.gainLower`](../papers/return-2026-12-24/R78/Wall/Wall.lean#L170) | — | — |
| [`Wall.expHalf`](../papers/return-2026-12-24/R78/Wall/Wall.lean#L187) | — | — |
| [`Wall.halfBounds`](../papers/return-2026-12-24/R78/Wall/Wall.lean#L199) | — | — |
| [`Wall.offsetDerivative`](../papers/return-2026-12-24/R78/Wall/Wall.lean#L224) | — | — |
| [`Wall.offsetInterval`](../papers/return-2026-12-24/R78/Wall/Wall.lean#L232) | — | — |
| [`Wall.perturbed`](../papers/return-2026-12-24/R78/Wall/Wall.lean#L258) | — | — |
| [`Wall.sumGap`](../papers/return-2026-12-24/R78/Wall/Wall.lean#L298) | — | — |
| [`Wall.support`](../papers/return-2026-12-24/R78/Wall/Wall.lean#L314) | — | — |
| [`Wall.perturbedSupport`](../papers/return-2026-12-24/R78/Wall/Wall.lean#L319) | — | — |
| [`Wall.equality`](../papers/return-2026-12-24/R78/Wall/Wall.lean#L340) | — | — |
| [`Wall.projected`](../papers/return-2026-12-24/R78/Wall/Wall.lean#L353) | — | — |
| [`Wall.balanced`](../papers/return-2026-12-24/R78/Wall/Wall.lean#L359) | — | — |
| [`Wall.cutoff`](../papers/return-2026-12-24/R78/Wall/Wall.lean#L364) | — | — |

## After-R78.Edge

[Open `papers/return-2026-12-24/After-R78/Edge.lean`](../papers/return-2026-12-24/After-R78/Edge.lean) · 136 lines · [Study](../papers/return-2026-12-24/After-R78/README.md) · [Compiler report](../papers/return-2026-12-24/After-R78/Edge-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Edge.errorRange`](../papers/return-2026-12-24/After-R78/Edge.lean#L20) | — | — |
| [`Edge.weightedWitness`](../papers/return-2026-12-24/After-R78/Edge.lean#L36) | — | — |
| [`Edge.residual`](../papers/return-2026-12-24/After-R78/Edge.lean#L55) | — | — |
| [`Edge.robustness`](../papers/return-2026-12-24/After-R78/Edge.lean#L62) | — | — |
| [`Edge.tetrahedral`](../papers/return-2026-12-24/After-R78/Edge.lean#L68) | — | — |
| [`Edge.pairedBound`](../papers/return-2026-12-24/After-R78/Edge.lean#L77) | — | — |
| [`Edge.numeratorSlope`](../papers/return-2026-12-24/After-R78/Edge.lean#L92) | — | — |
| [`Edge.denominatorSlope`](../papers/return-2026-12-24/After-R78/Edge.lean#L98) | — | — |
| [`Edge.ratioSlope`](../papers/return-2026-12-24/After-R78/Edge.lean#L104) | — | — |
| [`Edge.strictlyRising`](../papers/return-2026-12-24/After-R78/Edge.lean#L112) | — | — |

## After-R78.Guess

[Open `papers/return-2026-12-24/After-R78/Guess.lean`](../papers/return-2026-12-24/After-R78/Guess.lean) · 94 lines · [Study](../papers/return-2026-12-24/After-R78/README.md) · [Compiler report](../papers/return-2026-12-24/After-R78/Guess-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Guess.diskOfDirections`](../papers/return-2026-12-24/After-R78/Guess.lean#L11) | — | — |
| [`Guess.transverse`](../papers/return-2026-12-24/After-R78/Guess.lean#L23) | — | — |
| [`Guess.errorBound`](../papers/return-2026-12-24/After-R78/Guess.lean#L36) | — | — |
| [`Guess.calibration`](../papers/return-2026-12-24/After-R78/Guess.lean#L42) | — | — |
| [`Guess.fromDirections`](../papers/return-2026-12-24/After-R78/Guess.lean#L53) | — | — |
| [`Guess.margin`](../papers/return-2026-12-24/After-R78/Guess.lean#L62) | — | — |
| [`Guess.safeError`](../papers/return-2026-12-24/After-R78/Guess.lean#L71) | — | — |

## R79.Block.Block

[Open `papers/return-2026-12-24/R79/Block/Block.lean`](../papers/return-2026-12-24/R79/Block/Block.lean) · 170 lines · [Study](../papers/return-2026-12-24/R79/Block/README.md) · [Compiler report](../papers/return-2026-12-24/R79/Block/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Block.inverse`](../papers/return-2026-12-24/R79/Block/Block.lean#L23) | — | — |
| [`Block.unique`](../papers/return-2026-12-24/R79/Block/Block.lean#L32) | — | — |
| [`Block.twoSteps`](../papers/return-2026-12-24/R79/Block/Block.lean#L37) | — | — |
| [`Block.noFirst`](../papers/return-2026-12-24/R79/Block/Block.lean#L43) | — | — |
| [`Block.noHalfLine`](../papers/return-2026-12-24/R79/Block/Block.lean#L48) | — | — |
| [`Block.unitModulus`](../papers/return-2026-12-24/R79/Block/Block.lean#L61) | — | — |
| [`Block.shiftVariance`](../papers/return-2026-12-24/R79/Block/Block.lean#L68) | — | — |
| [`Block.price`](../papers/return-2026-12-24/R79/Block/Block.lean#L71) | — | — |
| [`Block.oppositeCost`](../papers/return-2026-12-24/R79/Block/Block.lean#L76) | — | — |
| [`Block.edgeStep`](../papers/return-2026-12-24/R79/Block/Block.lean#L83) | — | — |
| [`Block.geomSucc`](../papers/return-2026-12-24/R79/Block/Block.lean#L89) | — | — |
| [`Block.fromEdge`](../papers/return-2026-12-24/R79/Block/Block.lean#L95) | — | — |
| [`Block.edgeCost`](../papers/return-2026-12-24/R79/Block/Block.lean#L124) | — | — |
| [`Block.groupGain`](../papers/return-2026-12-24/R79/Block/Block.lean#L134) | — | — |
| [`Block.harmonicCost`](../papers/return-2026-12-24/R79/Block/Block.lean#L145) | — | — |

## R79.Echo

[Open `papers/return-2026-12-24/R79/Echo.lean`](../papers/return-2026-12-24/R79/Echo.lean) · 158 lines · [Study](../papers/return-2026-12-24/R79/README.md) · [Compiler report](../papers/return-2026-12-24/R79/Echo-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Echo.three`](../papers/return-2026-12-24/R79/Echo.lean#L10) | — | — |
| [`Echo.limitingUse`](../papers/return-2026-12-24/R79/Echo.lean#L20) | — | — |
| [`Echo.isolated`](../papers/return-2026-12-24/R79/Echo.lean#L31) | — | — |
| [`Echo.separateSix`](../papers/return-2026-12-24/R79/Echo.lean#L40) | — | — |
| [`Echo.joint`](../papers/return-2026-12-24/R79/Echo.lean#L48) | — | — |
| [`Echo.costs`](../papers/return-2026-12-24/R79/Echo.lean#L52) | — | — |
| [`Echo.bias`](../papers/return-2026-12-24/R79/Echo.lean#L61) | — | — |
| [`Echo.coherenceCap`](../papers/return-2026-12-24/R79/Echo.lean#L67) | — | — |
| [`Echo.innerLimit`](../papers/return-2026-12-24/R79/Echo.lean#L75) | — | — |
| [`Echo.retained`](../papers/return-2026-12-24/R79/Echo.lean#L82) | — | — |
| [`Echo.population`](../papers/return-2026-12-24/R79/Echo.lean#L97) | — | — |
| [`Echo.forcedEcho`](../papers/return-2026-12-24/R79/Echo.lean#L125) | — | — |

## R79.Relational.Relational

[Open `papers/return-2026-12-24/R79/Relational/Relational.lean`](../papers/return-2026-12-24/R79/Relational/Relational.lean) · 191 lines · [Study](../papers/return-2026-12-24/R79/Relational/README.md) · [Compiler report](../papers/return-2026-12-24/R79/Relational/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Relational.oriented`](../papers/return-2026-12-24/R79/Relational/Relational.lean#L18) | — | — |
| [`Relational.rowLift`](../papers/return-2026-12-24/R79/Relational/Relational.lean#L26) | — | — |
| [`Relational.timePair`](../papers/return-2026-12-24/R79/Relational/Relational.lean#L44) | — | — |
| [`Relational.timeEven`](../papers/return-2026-12-24/R79/Relational/Relational.lean#L50) | — | — |
| [`Relational.pairMean`](../papers/return-2026-12-24/R79/Relational/Relational.lean#L64) | — | — |
| [`Relational.commonSign`](../papers/return-2026-12-24/R79/Relational/Relational.lean#L75) | — | — |
| [`Relational.independentSign`](../papers/return-2026-12-24/R79/Relational/Relational.lean#L88) | — | — |
| [`Relational.twoLaunches`](../papers/return-2026-12-24/R79/Relational/Relational.lean#L99) | — | — |
| [`Relational.band`](../papers/return-2026-12-24/R79/Relational/Relational.lean#L116) | — | — |
| [`Relational.protectedPolynomial`](../papers/return-2026-12-24/R79/Relational/Relational.lean#L130) | — | — |
| [`Relational.sixSiteExample`](../papers/return-2026-12-24/R79/Relational/Relational.lean#L139) | — | — |
| [`Relational.commonOverlap`](../papers/return-2026-12-24/R79/Relational/Relational.lean#L142) | — | — |
| [`Relational.routeTrace`](../papers/return-2026-12-24/R79/Relational/Relational.lean#L155) | — | — |
| [`Relational.exactCatalyst`](../papers/return-2026-12-24/R79/Relational/Relational.lean#L169) | — | — |

## R79.Return.Return

[Open `papers/return-2026-12-24/R79/Return/Return.lean`](../papers/return-2026-12-24/R79/Return/Return.lean) · 225 lines · [Study](../papers/return-2026-12-24/R79/Return/README.md) · [Compiler report](../papers/return-2026-12-24/R79/Return/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`LadderReturn.energy`](../papers/return-2026-12-24/R79/Return/Return.lean#L12) | — | — |
| [`LadderReturn.drift`](../papers/return-2026-12-24/R79/Return/Return.lean#L29) | — | — |
| [`LadderReturn.halfDrift`](../papers/return-2026-12-24/R79/Return/Return.lean#L36) | — | — |
| [`LadderReturn.fullDrift`](../papers/return-2026-12-24/R79/Return/Return.lean#L41) | — | — |
| [`LadderReturn.intervalLocal`](../papers/return-2026-12-24/R79/Return/Return.lean#L46) | — | — |
| [`LadderReturn.intervalGain`](../papers/return-2026-12-24/R79/Return/Return.lean#L53) | — | — |
| [`LadderReturn.packet`](../papers/return-2026-12-24/R79/Return/Return.lean#L64) | — | — |
| [`LadderReturn.splitVariation`](../papers/return-2026-12-24/R79/Return/Return.lean#L70) | — | — |
| [`LadderReturn.oneStep`](../papers/return-2026-12-24/R79/Return/Return.lean#L107) | — | — |
| [`LadderReturn.nearReturn`](../papers/return-2026-12-24/R79/Return/Return.lean#L115) | — | — |
| [`LadderReturn.exactReturn`](../papers/return-2026-12-24/R79/Return/Return.lean#L124) | — | — |
| [`LadderReturn.repeated`](../papers/return-2026-12-24/R79/Return/Return.lean#L130) | — | — |
| [`LadderReturn.lifetime`](../papers/return-2026-12-24/R79/Return/Return.lean#L142) | — | — |
| [`LadderReturn.interior`](../papers/return-2026-12-24/R79/Return/Return.lean#L155) | — | — |
| [`LadderReturn.reflect`](../papers/return-2026-12-24/R79/Return/Return.lean#L160) | — | — |
| [`LadderReturn.boundary`](../papers/return-2026-12-24/R79/Return/Return.lean#L165) | — | — |
| [`LadderReturn.point`](../papers/return-2026-12-24/R79/Return/Return.lean#L171) | — | — |
| [`LadderReturn.priceTotal`](../papers/return-2026-12-24/R79/Return/Return.lean#L177) | — | — |
| [`LadderReturn.equalInitial`](../papers/return-2026-12-24/R79/Return/Return.lean#L188) | — | — |
| [`LadderReturn.balance`](../papers/return-2026-12-24/R79/Return/Return.lean#L194) | — | — |

## R79.Second.Second

[Open `papers/return-2026-12-24/R79/Second/Second.lean`](../papers/return-2026-12-24/R79/Second/Second.lean) · 286 lines · [Study](../papers/return-2026-12-24/R79/Second/README.md) · [Compiler report](../papers/return-2026-12-24/R79/Second/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Second.target_sq`](../papers/return-2026-12-24/R79/Second/Second.lean#L41) | — | — |
| [`Second.target_pos`](../papers/return-2026-12-24/R79/Second/Second.lean#L46) | — | — |
| [`Second.localSquare`](../papers/return-2026-12-24/R79/Second/Second.lean#L49) | — | — |
| [`Second.localBound`](../papers/return-2026-12-24/R79/Second/Second.lean#L54) | — | — |
| [`Second.supportingPlane`](../papers/return-2026-12-24/R79/Second/Second.lean#L60) | — | — |
| [`Second.minimumBound`](../papers/return-2026-12-24/R79/Second/Second.lean#L71) | — | — |
| [`Second.forcedSplit`](../papers/return-2026-12-24/R79/Second/Second.lean#L76) | — | — |
| [`Second.attained`](../papers/return-2026-12-24/R79/Second/Second.lean#L114) | — | — |
| [`Second.bestEqual`](../papers/return-2026-12-24/R79/Second/Second.lean#L138) | — | — |
| [`Second.coneIff`](../papers/return-2026-12-24/R79/Second/Second.lean#L145) | — | — |
| [`Second.weightedEdge`](../papers/return-2026-12-24/R79/Second/Second.lean#L151) | — | — |
| [`Second.dotSquare`](../papers/return-2026-12-24/R79/Second/Second.lean#L156) | — | — |
| [`Second.cap`](../papers/return-2026-12-24/R79/Second/Second.lean#L160) | — | — |
| [`Second.frontier`](../papers/return-2026-12-24/R79/Second/Second.lean#L184) | — | — |
| [`Second.coneSum`](../papers/return-2026-12-24/R79/Second/Second.lean#L214) | — | — |
| [`Second.matrixCertificate`](../papers/return-2026-12-24/R79/Second/Second.lean#L225) | — | — |

## R79.Witness.Witness

[Open `papers/return-2026-12-24/R79/Witness/Witness.lean`](../papers/return-2026-12-24/R79/Witness/Witness.lean) · 203 lines · [Study](../papers/return-2026-12-24/R79/Witness/README.md) · [Compiler report](../papers/return-2026-12-24/R79/Witness/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Witness.pairMajorant`](../papers/return-2026-12-24/R79/Witness/Witness.lean#L12) | — | — |
| [`Witness.ladder`](../papers/return-2026-12-24/R79/Witness/Witness.lean#L17) | — | — |
| [`Witness.sineRow`](../papers/return-2026-12-24/R79/Witness/Witness.lean#L56) | — | — |
| [`Witness.optimal`](../papers/return-2026-12-24/R79/Witness/Witness.lean#L61) | — | — |
| [`Witness.angular`](../papers/return-2026-12-24/R79/Witness/Witness.lean#L68) | — | — |
| [`Witness.alignment`](../papers/return-2026-12-24/R79/Witness/Witness.lean#L78) | — | — |
| [`Witness.posterior`](../papers/return-2026-12-24/R79/Witness/Witness.lean#L84) | — | — |
| [`Witness.robustSign`](../papers/return-2026-12-24/R79/Witness/Witness.lean#L122) | — | — |
| [`Witness.finiteSign`](../papers/return-2026-12-24/R79/Witness/Witness.lean#L139) | — | — |
| [`Witness.label`](../papers/return-2026-12-24/R79/Witness/Witness.lean#L151) | — | — |
| [`Witness.attain`](../papers/return-2026-12-24/R79/Witness/Witness.lean#L163) | — | — |
| [`Witness.atZero`](../papers/return-2026-12-24/R79/Witness/Witness.lean#L169) | — | — |
| [`Witness.turning`](../papers/return-2026-12-24/R79/Witness/Witness.lean#L177) | — | — |

## R80.Blind.Blind

[Open `papers/return-2026-12-24/R80/Blind/Blind.lean`](../papers/return-2026-12-24/R80/Blind/Blind.lean) · 97 lines · [Study](../papers/return-2026-12-24/R80/Blind/README.md) · [Compiler report](../papers/return-2026-12-24/R80/Blind/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Blind.load`](../papers/return-2026-12-24/R80/Blind/Blind.lean#L11) | — | — |
| [`Blind.twoEnds`](../papers/return-2026-12-24/R80/Blind/Blind.lean#L17) | — | — |
| [`Blind.gap`](../papers/return-2026-12-24/R80/Blind/Blind.lean#L21) | — | — |
| [`Blind.squareSupport`](../papers/return-2026-12-24/R80/Blind/Blind.lean#L40) | — | — |
| [`Blind.block`](../papers/return-2026-12-24/R80/Blind/Blind.lean#L45) | — | — |
| [`Blind.returnGap`](../papers/return-2026-12-24/R80/Blind/Blind.lean#L54) | — | — |
| [`Blind.diagonal`](../papers/return-2026-12-24/R80/Blind/Blind.lean#L58) | — | — |
| [`Blind.traceFactor`](../papers/return-2026-12-24/R80/Blind/Blind.lean#L62) | — | — |
| [`Blind.impossible`](../papers/return-2026-12-24/R80/Blind/Blind.lean#L66) | — | — |
| [`Blind.readout`](../papers/return-2026-12-24/R80/Blind/Blind.lean#L73) | — | — |
| [`Blind.rival`](../papers/return-2026-12-24/R80/Blind/Blind.lean#L79) | — | — |

## R80.Capture.Capture

[Open `papers/return-2026-12-24/R80/Capture/Capture.lean`](../papers/return-2026-12-24/R80/Capture/Capture.lean) · 65 lines · [Study](../papers/return-2026-12-24/R80/Capture/README.md) · [Compiler report](../papers/return-2026-12-24/R80/Capture/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Capture.crossing`](../papers/return-2026-12-24/R80/Capture/Capture.lean#L12) | — | — |
| [`Capture.dwell`](../papers/return-2026-12-24/R80/Capture/Capture.lean#L17) | — | — |
| [`Capture.lowerBound`](../papers/return-2026-12-24/R80/Capture/Capture.lean#L25) | — | — |
| [`Capture.tight`](../papers/return-2026-12-24/R80/Capture/Capture.lean#L33) | — | — |
| [`Capture.rate`](../papers/return-2026-12-24/R80/Capture/Capture.lean#L50) | — | — |
| [`Capture.traceFromReady`](../papers/return-2026-12-24/R80/Capture/Capture.lean#L55) | — | — |

## R80.Clock.Clock

[Open `papers/return-2026-12-24/R80/Clock/Clock.lean`](../papers/return-2026-12-24/R80/Clock/Clock.lean) · 215 lines · [Study](../papers/return-2026-12-24/R80/Clock/README.md) · [Compiler report](../papers/return-2026-12-24/R80/Clock/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Clock.dress`](../papers/return-2026-12-24/R80/Clock/Clock.lean#L18) | — | — |
| [`Clock.stepPrefix`](../papers/return-2026-12-24/R80/Clock/Clock.lean#L26) | — | — |
| [`Clock.normalize`](../papers/return-2026-12-24/R80/Clock/Clock.lean#L32) | — | — |
| [`Clock.noTerminal`](../papers/return-2026-12-24/R80/Clock/Clock.lean#L37) | — | — |
| [`Clock.cutOdd`](../papers/return-2026-12-24/R80/Clock/Clock.lean#L55) | — | — |
| [`Clock.cutEven`](../papers/return-2026-12-24/R80/Clock/Clock.lean#L62) | — | — |
| [`Clock.clockBudget`](../papers/return-2026-12-24/R80/Clock/Clock.lean#L69) | — | — |
| [`Clock.oddRamp`](../papers/return-2026-12-24/R80/Clock/Clock.lean#L75) | — | — |
| [`Clock.evenRamp`](../papers/return-2026-12-24/R80/Clock/Clock.lean#L76) | — | — |
| [`Clock.bipartite`](../papers/return-2026-12-24/R80/Clock/Clock.lean#L82) | — | — |
| [`Clock.terminalLaw`](../papers/return-2026-12-24/R80/Clock/Clock.lean#L107) | — | — |
| [`Clock.echo`](../papers/return-2026-12-24/R80/Clock/Clock.lean#L113) | — | — |
| [`Clock.interference`](../papers/return-2026-12-24/R80/Clock/Clock.lean#L118) | — | — |
| [`Clock.detuning`](../papers/return-2026-12-24/R80/Clock/Clock.lean#L123) | — | — |
| [`Clock.jumpConservation`](../papers/return-2026-12-24/R80/Clock/Clock.lean#L128) | — | — |
| [`Clock.latch`](../papers/return-2026-12-24/R80/Clock/Clock.lean#L131) | — | — |
| [`Clock.reverseLeak`](../papers/return-2026-12-24/R80/Clock/Clock.lean#L141) | — | — |
| [`Clock.odds`](../papers/return-2026-12-24/R80/Clock/Clock.lean#L146) | — | — |
| [`Clock.occupancy`](../papers/return-2026-12-24/R80/Clock/Clock.lean#L155) | — | — |
| [`Clock.tail`](../papers/return-2026-12-24/R80/Clock/Clock.lean#L159) | — | — |
| [`Clock.throughput`](../papers/return-2026-12-24/R80/Clock/Clock.lean#L180) | — | — |

## R80.Cut.Cut

[Open `papers/return-2026-12-24/R80/Cut/Cut.lean`](../papers/return-2026-12-24/R80/Cut/Cut.lean) · 429 lines · [Study](../papers/return-2026-12-24/R80/Cut/README.md) · [Compiler report](../papers/return-2026-12-24/R80/Cut/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Cut.triangle`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L24) | — | — |
| [`Cut.localGate`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L35) | — | — |
| [`Cut.crossing`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L42) | — | — |
| [`Cut.adjoint`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L50) | — | — |
| [`Cut.compose`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L58) | — | — |
| [`Cut.addBranch`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L72) | — | — |
| [`Cut.scale`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L79) | — | — |
| [`Cut.widen`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L85) | — | — |
| [`Cut.branches`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L91) | — | — |
| [`Cut.readout`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L102) | — | — |
| [`Cut.instrument`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L109) | — | — |
| [`Cut.appendCharge`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L119) | — | — |
| [`Cut.pullback`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L124) | — | — |
| [`Cut.forbidden`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L137) | — | — |
| [`Cut.lower`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L145) | — | — |
| [`Cut.propagation`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L158) | — | — |
| [`Cut.cut`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L165) | — | — |
| [`Cut.routed`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L189) | — | — |
| [`Cut.route`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L214) | — | — |
| [`Cut.cost`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L222) | — | — |
| [`Cut.braNorm`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L237) | — | — |
| [`Cut.braSupport`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L252) | — | — |
| [`Cut.braPositive`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L259) | — | — |
| [`Cut.common`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L277) | — | — |
| [`Cut.witness`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L284) | — | — |
| [`Cut.overlapBound`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L297) | — | — |
| [`Cut.exactBudget`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L315) | — | — |
| [`Cut.halfNorm`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L331) | — | — |
| [`Cut.halfOverlap`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L336) | — | — |
| [`Cut.count`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L346) | — | — |
| [`Cut.disk`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L350) | — | — |
| [`Cut.capacities`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L358) | — | — |
| [`Cut.symmetric`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L370) | — | — |
| [`Cut.attained`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L376) | — | — |
| [`Cut.interior`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L381) | — | — |
| [`Cut.noPerfectPair`](../papers/return-2026-12-24/R80/Cut/Cut.lean#L386) | — | — |

## R80.Device.Device

[Open `papers/return-2026-12-24/R80/Device/Device.lean`](../papers/return-2026-12-24/R80/Device/Device.lean) · 65 lines · [Study](../papers/return-2026-12-24/R80/Device/README.md) · [Compiler report](../papers/return-2026-12-24/R80/Device/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Device.norm`](../papers/return-2026-12-24/R80/Device/Device.lean#L10) | — | — |
| [`Device.auxiliary`](../papers/return-2026-12-24/R80/Device/Device.lean#L14) | — | — |
| [`Device.limit`](../papers/return-2026-12-24/R80/Device/Device.lean#L18) | — | — |
| [`Device.coherence`](../papers/return-2026-12-24/R80/Device/Device.lean#L26) | — | — |
| [`Device.partner`](../papers/return-2026-12-24/R80/Device/Device.lean#L33) | — | — |
| [`Device.balance`](../papers/return-2026-12-24/R80/Device/Device.lean#L36) | — | — |
| [`Device.overlap`](../papers/return-2026-12-24/R80/Device/Device.lean#L39) | — | — |
| [`Device.highScore`](../papers/return-2026-12-24/R80/Device/Device.lean#L45) | — | — |
| [`Device.noSeparableQubit`](../papers/return-2026-12-24/R80/Device/Device.lean#L50) | — | — |

## R80.Source.Source

[Open `papers/return-2026-12-24/R80/Source/Source.lean`](../papers/return-2026-12-24/R80/Source/Source.lean) · 164 lines · [Study](../papers/return-2026-12-24/R80/Source/README.md) · [Compiler report](../papers/return-2026-12-24/R80/Source/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Source.sector`](../papers/return-2026-12-24/R80/Source/Source.lean#L13) | — | — |
| [`Source.bothEdges`](../papers/return-2026-12-24/R80/Source/Source.lean#L16) | — | — |
| [`Source.tail`](../papers/return-2026-12-24/R80/Source/Source.lean#L19) | — | — |
| [`Source.moments`](../papers/return-2026-12-24/R80/Source/Source.lean#L24) | — | — |
| [`Source.span`](../papers/return-2026-12-24/R80/Source/Source.lean#L28) | — | — |
| [`Source.ends`](../papers/return-2026-12-24/R80/Source/Source.lean#L53) | — | — |
| [`Source.interpolate`](../papers/return-2026-12-24/R80/Source/Source.lean#L56) | — | — |
| [`Source.reconstruct`](../papers/return-2026-12-24/R80/Source/Source.lean#L75) | — | — |
| [`Source.endsVisible`](../papers/return-2026-12-24/R80/Source/Source.lean#L81) | — | — |
| [`Source.finiteMargin`](../papers/return-2026-12-24/R80/Source/Source.lean#L87) | — | — |
| [`Source.exactCalibration`](../papers/return-2026-12-24/R80/Source/Source.lean#L96) | — | — |
| [`Source.odd`](../papers/return-2026-12-24/R80/Source/Source.lean#L102) | — | — |
| [`Source.oddInvisible`](../papers/return-2026-12-24/R80/Source/Source.lean#L105) | — | — |
| [`Source.totalVariation`](../papers/return-2026-12-24/R80/Source/Source.lean#L108) | — | — |
| [`Source.robustness`](../papers/return-2026-12-24/R80/Source/Source.lean#L131) | — | — |
| [`Source.counterfeit`](../papers/return-2026-12-24/R80/Source/Source.lean#L138) | — | — |

## R80.Tape.Tape

[Open `papers/return-2026-12-24/R80/Tape/Tape.lean`](../papers/return-2026-12-24/R80/Tape/Tape.lean) · 93 lines · [Study](../papers/return-2026-12-24/R80/Tape/README.md) · [Compiler report](../papers/return-2026-12-24/R80/Tape/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Tape.selectOne`](../papers/return-2026-12-24/R80/Tape/Tape.lean#L16) | — | — |
| [`Tape.leftInverseBound`](../papers/return-2026-12-24/R80/Tape/Tape.lean#L24) | — | — |
| [`Tape.storageBound`](../papers/return-2026-12-24/R80/Tape/Tape.lean#L30) | — | — |
| [`Tape.stackedBound`](../papers/return-2026-12-24/R80/Tape/Tape.lean#L42) | — | — |
| [`Tape.storageError`](../papers/return-2026-12-24/R80/Tape/Tape.lean#L49) | — | — |
| [`Tape.recovery`](../papers/return-2026-12-24/R80/Tape/Tape.lean#L56) | — | — |
| [`Tape.lossIdentity`](../papers/return-2026-12-24/R80/Tape/Tape.lean#L63) | — | — |
| [`Tape.irreversible`](../papers/return-2026-12-24/R80/Tape/Tape.lean#L69) | — | — |
| [`Tape.heat`](../papers/return-2026-12-24/R80/Tape/Tape.lean#L79) | — | — |

## R81.Depth.Depth

[Open `papers/return-2026-12-24/R81/Depth/Depth.lean`](../papers/return-2026-12-24/R81/Depth/Depth.lean) · 77 lines · [Study](../papers/return-2026-12-24/R81/Depth/README.md) · [Compiler report](../papers/return-2026-12-24/R81/Depth/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Depth.ceiling`](../papers/return-2026-12-24/R81/Depth/Depth.lean#L13) | — | — |
| [`Depth.fit`](../papers/return-2026-12-24/R81/Depth/Depth.lean#L35) | — | — |
| [`Depth.bernstein`](../papers/return-2026-12-24/R81/Depth/Depth.lean#L46) | — | — |
| [`Depth.scores`](../papers/return-2026-12-24/R81/Depth/Depth.lean#L52) | — | — |
| [`Depth.endpoint`](../papers/return-2026-12-24/R81/Depth/Depth.lean#L62) | — | — |
| [`Depth.eight`](../papers/return-2026-12-24/R81/Depth/Depth.lean#L67) | — | — |

## R81.Flow.Flow

[Open `papers/return-2026-12-24/R81/Flow/Flow.lean`](../papers/return-2026-12-24/R81/Flow/Flow.lean) · 177 lines · [Study](../papers/return-2026-12-24/R81/Flow/README.md) · [Compiler report](../papers/return-2026-12-24/R81/Flow/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Flow.homogeneous`](../papers/return-2026-12-24/R81/Flow/Flow.lean#L15) | — | — |
| [`Flow.reflection`](../papers/return-2026-12-24/R81/Flow/Flow.lean#L22) | — | — |
| [`Flow.split`](../papers/return-2026-12-24/R81/Flow/Flow.lean#L27) | — | — |
| [`Flow.topDegree`](../papers/return-2026-12-24/R81/Flow/Flow.lean#L32) | — | — |
| [`Flow.power`](../papers/return-2026-12-24/R81/Flow/Flow.lean#L35) | — | — |
| [`Flow.gap`](../papers/return-2026-12-24/R81/Flow/Flow.lean#L37) | — | — |
| [`Flow.parityCost`](../papers/return-2026-12-24/R81/Flow/Flow.lean#L39) | — | — |
| [`Flow.growth`](../papers/return-2026-12-24/R81/Flow/Flow.lean#L42) | — | — |
| [`Flow.saturation`](../papers/return-2026-12-24/R81/Flow/Flow.lean#L53) | — | — |
| [`Flow.forcedBarrier`](../papers/return-2026-12-24/R81/Flow/Flow.lean#L73) | — | — |
| [`Flow.noAffine`](../papers/return-2026-12-24/R81/Flow/Flow.lean#L86) | — | — |
| [`Flow.weight`](../papers/return-2026-12-24/R81/Flow/Flow.lean#L90) | — | — |
| [`Flow.normal`](../papers/return-2026-12-24/R81/Flow/Flow.lean#L101) | — | — |
| [`Flow.chirp`](../papers/return-2026-12-24/R81/Flow/Flow.lean#L104) | — | — |
| [`Flow.horizon`](../papers/return-2026-12-24/R81/Flow/Flow.lean#L110) | — | — |
| [`Flow.ratio`](../papers/return-2026-12-24/R81/Flow/Flow.lean#L119) | — | — |
| [`Flow.remaining`](../papers/return-2026-12-24/R81/Flow/Flow.lean#L128) | — | — |
| [`Flow.exactVariance`](../papers/return-2026-12-24/R81/Flow/Flow.lean#L135) | — | — |
| [`Flow.retained`](../papers/return-2026-12-24/R81/Flow/Flow.lean#L138) | — | — |
| [`Flow.radius`](../papers/return-2026-12-24/R81/Flow/Flow.lean#L143) | — | — |
| [`Flow.launchCost`](../papers/return-2026-12-24/R81/Flow/Flow.lean#L148) | — | — |

## R81.Fuel.Fuel

[Open `papers/return-2026-12-24/R81/Fuel/Fuel.lean`](../papers/return-2026-12-24/R81/Fuel/Fuel.lean) · 204 lines · [Study](../papers/return-2026-12-24/R81/Fuel/README.md) · [Compiler report](../papers/return-2026-12-24/R81/Fuel/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Fuel.topWeight`](../papers/return-2026-12-24/R81/Fuel/Fuel.lean#L16) | — | — |
| [`Fuel.attained`](../papers/return-2026-12-24/R81/Fuel/Fuel.lean#L36) | — | — |
| [`Fuel.uniformWeight`](../papers/return-2026-12-24/R81/Fuel/Fuel.lean#L41) | — | — |
| [`Fuel.rowMass`](../papers/return-2026-12-24/R81/Fuel/Fuel.lean#L50) | — | — |
| [`Fuel.colMass`](../papers/return-2026-12-24/R81/Fuel/Fuel.lean#L58) | — | — |
| [`Fuel.colBound`](../papers/return-2026-12-24/R81/Fuel/Fuel.lean#L63) | — | — |
| [`Fuel.rowBound`](../papers/return-2026-12-24/R81/Fuel/Fuel.lean#L70) | — | — |
| [`Fuel.successBudget`](../papers/return-2026-12-24/R81/Fuel/Fuel.lean#L77) | — | — |
| [`Fuel.shell`](../papers/return-2026-12-24/R81/Fuel/Fuel.lean#L83) | — | — |
| [`Fuel.factor`](../papers/return-2026-12-24/R81/Fuel/Fuel.lean#L98) | — | — |
| [`Fuel.cancel`](../papers/return-2026-12-24/R81/Fuel/Fuel.lean#L102) | — | — |
| [`Fuel.reversible`](../papers/return-2026-12-24/R81/Fuel/Fuel.lean#L116) | — | — |
| [`Fuel.blankIff`](../papers/return-2026-12-24/R81/Fuel/Fuel.lean#L120) | — | — |
| [`Fuel.prefixReady`](../papers/return-2026-12-24/R81/Fuel/Fuel.lean#L124) | — | — |
| [`Fuel.defect`](../papers/return-2026-12-24/R81/Fuel/Fuel.lean#L130) | — | — |
| [`Fuel.successive`](../papers/return-2026-12-24/R81/Fuel/Fuel.lean#L133) | — | — |
| [`Fuel.noPeak`](../papers/return-2026-12-24/R81/Fuel/Fuel.lean#L144) | — | — |
| [`Fuel.prefixCapacity`](../papers/return-2026-12-24/R81/Fuel/Fuel.lean#L174) | — | — |

## R81.Law.Law

[Open `papers/return-2026-12-24/R81/Law/Law.lean`](../papers/return-2026-12-24/R81/Law/Law.lean) · 169 lines · [Study](../papers/return-2026-12-24/R81/Law/README.md) · [Compiler report](../papers/return-2026-12-24/R81/Law/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Law.split`](../papers/return-2026-12-24/R81/Law/Law.lean#L16) | — | — |
| [`Law.arrow`](../papers/return-2026-12-24/R81/Law/Law.lean#L20) | — | — |
| [`Law.exchange`](../papers/return-2026-12-24/R81/Law/Law.lean#L27) | — | — |
| [`Law.magnitude`](../papers/return-2026-12-24/R81/Law/Law.lean#L32) | — | — |
| [`Law.sameGain`](../papers/return-2026-12-24/R81/Law/Law.lean#L39) | — | — |
| [`Law.threeFifths`](../papers/return-2026-12-24/R81/Law/Law.lean#L42) | — | — |
| [`Law.pooled`](../papers/return-2026-12-24/R81/Law/Law.lean#L45) | — | — |
| [`Law.eventBudget`](../papers/return-2026-12-24/R81/Law/Law.lean#L50) | — | — |
| [`Law.tvBound`](../papers/return-2026-12-24/R81/Law/Law.lean#L59) | — | — |
| [`Law.redistribute`](../papers/return-2026-12-24/R81/Law/Law.lean#L64) | — | — |
| [`Law.tangent`](../papers/return-2026-12-24/R81/Law/Law.lean#L74) | — | — |
| [`Law.dual`](../papers/return-2026-12-24/R81/Law/Law.lean#L81) | — | — |
| [`Law.deficit`](../papers/return-2026-12-24/R81/Law/Law.lean#L90) | — | — |
| [`Law.weight`](../papers/return-2026-12-24/R81/Law/Law.lean#L100) | — | — |
| [`Law.lowerGap`](../papers/return-2026-12-24/R81/Law/Law.lean#L107) | — | — |
| [`Law.potential`](../papers/return-2026-12-24/R81/Law/Law.lean#L119) | — | — |
| [`Law.cap`](../papers/return-2026-12-24/R81/Law/Law.lean#L122) | — | — |
| [`Law.polynomial`](../papers/return-2026-12-24/R81/Law/Law.lean#L125) | — | — |
| [`Law.rootStep`](../papers/return-2026-12-24/R81/Law/Law.lean#L129) | — | — |
| [`Law.upperGap`](../papers/return-2026-12-24/R81/Law/Law.lean#L141) | — | — |

## R81.Online.Online

[Open `papers/return-2026-12-24/R81/Online/Online.lean`](../papers/return-2026-12-24/R81/Online/Online.lean) · 77 lines · [Study](../papers/return-2026-12-24/R81/Online/README.md) · [Compiler report](../papers/return-2026-12-24/R81/Online/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Online.splitBound`](../papers/return-2026-12-24/R81/Online/Online.lean#L13) | — | — |
| [`Online.first`](../papers/return-2026-12-24/R81/Online/Online.lean#L19) | — | — |
| [`Online.second`](../papers/return-2026-12-24/R81/Online/Online.lean#L25) | — | — |
| [`Online.ratio`](../papers/return-2026-12-24/R81/Online/Online.lean#L31) | — | — |
| [`Online.nextValue`](../papers/return-2026-12-24/R81/Online/Online.lean#L49) | — | — |
| [`Online.noAccess`](../papers/return-2026-12-24/R81/Online/Online.lean#L53) | — | — |
| [`Online.access`](../papers/return-2026-12-24/R81/Online/Online.lean#L58) | — | — |
| [`Online.sixCells`](../papers/return-2026-12-24/R81/Online/Online.lean#L61) | — | — |

## R81.Together.Together

[Open `papers/return-2026-12-24/R81/Together/Together.lean`](../papers/return-2026-12-24/R81/Together/Together.lean) · 91 lines · [Study](../papers/return-2026-12-24/R81/Together/README.md) · [Compiler report](../papers/return-2026-12-24/R81/Together/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Together.fraction`](../papers/return-2026-12-24/R81/Together/Together.lean#L13) | — | — |
| [`Together.sharp`](../papers/return-2026-12-24/R81/Together/Together.lean#L19) | — | — |
| [`Together.productBound`](../papers/return-2026-12-24/R81/Together/Together.lean#L26) | — | — |
| [`Together.jointWindow`](../papers/return-2026-12-24/R81/Together/Together.lean#L41) | — | — |
| [`Together.radialArchive`](../papers/return-2026-12-24/R81/Together/Together.lean#L62) | — | — |
| [`Together.marks`](../papers/return-2026-12-24/R81/Together/Together.lean#L74) | — | — |
| [`Together.roundTrip`](../papers/return-2026-12-24/R81/Together/Together.lean#L77) | — | — |

## R81.Window.Window

[Open `papers/return-2026-12-24/R81/Window/Window.lean`](../papers/return-2026-12-24/R81/Window/Window.lean) · 126 lines · [Study](../papers/return-2026-12-24/R81/Window/README.md) · [Compiler report](../papers/return-2026-12-24/R81/Window/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Window.extension`](../papers/return-2026-12-24/R81/Window/Window.lean#L12) | — | — |
| [`Window.probability`](../papers/return-2026-12-24/R81/Window/Window.lean#L32) | — | — |
| [`Window.optimal (R81.Window.Window)`](../papers/return-2026-12-24/R81/Window/Window.lean#L38) | — | — |
| [`Window.attainable`](../papers/return-2026-12-24/R81/Window/Window.lean#L66) | — | — |
| [`Window.compose`](../papers/return-2026-12-24/R81/Window/Window.lean#L84) | — | — |
| [`Window.ladder`](../papers/return-2026-12-24/R81/Window/Window.lean#L94) | — | — |
| [`Window.product`](../papers/return-2026-12-24/R81/Window/Window.lean#L98) | — | — |
| [`Window.pair`](../papers/return-2026-12-24/R81/Window/Window.lean#L107) | — | — |
| [`Window.eight`](../papers/return-2026-12-24/R81/Window/Window.lean#L109) | — | — |

## R82.Bridge.Bridge

[Open `papers/return-2026-12-24/R82/Bridge/Bridge.lean`](../papers/return-2026-12-24/R82/Bridge/Bridge.lean) · 190 lines · [Study](../papers/return-2026-12-24/R82/Bridge/README.md) · [Compiler report](../papers/return-2026-12-24/R82/Bridge/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Bridge.denom_pos`](../papers/return-2026-12-24/R82/Bridge/Bridge.lean#L21) | — | — |
| [`Bridge.contrast`](../papers/return-2026-12-24/R82/Bridge/Bridge.lean#L23) | — | — |
| [`Bridge.gain_bound`](../papers/return-2026-12-24/R82/Bridge/Bridge.lean#L30) | — | — |
| [`Bridge.equal_gap`](../papers/return-2026-12-24/R82/Bridge/Bridge.lean#L45) | — | — |
| [`Bridge.branches`](../papers/return-2026-12-24/R82/Bridge/Bridge.lean#L57) | — | — |
| [`Bridge.half_zero`](../papers/return-2026-12-24/R82/Bridge/Bridge.lean#L68) | — | — |
| [`Bridge.grid`](../papers/return-2026-12-24/R82/Bridge/Bridge.lean#L75) | — | — |
| [`Bridge.no_zero`](../papers/return-2026-12-24/R82/Bridge/Bridge.lean#L86) | — | — |
| [`Bridge.same_sign`](../papers/return-2026-12-24/R82/Bridge/Bridge.lean#L111) | — | — |
| [`Bridge.adds`](../papers/return-2026-12-24/R82/Bridge/Bridge.lean#L124) | — | — |
| [`Bridge.classification`](../papers/return-2026-12-24/R82/Bridge/Bridge.lean#L142) | — | — |

## R82.Cross.Cross

[Open `papers/return-2026-12-24/R82/Cross/Cross.lean`](../papers/return-2026-12-24/R82/Cross/Cross.lean) · 272 lines · [Study](../papers/return-2026-12-24/R82/Cross/README.md) · [Compiler report](../papers/return-2026-12-24/R82/Cross/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Cross.turn_entries`](../papers/return-2026-12-24/R82/Cross/Cross.lean#L27) | — | — |
| [`Cross.fixes_scale`](../papers/return-2026-12-24/R82/Cross/Cross.lean#L32) | — | — |
| [`Cross.num_ne`](../papers/return-2026-12-24/R82/Cross/Cross.lean#L50) | — | — |
| [`Cross.scalar_unit`](../papers/return-2026-12-24/R82/Cross/Cross.lean#L54) | — | — |
| [`Cross.scalar_star`](../papers/return-2026-12-24/R82/Cross/Cross.lean#L61) | — | — |
| [`Cross.scalar_cross`](../papers/return-2026-12-24/R82/Cross/Cross.lean#L64) | — | — |
| [`Cross.block_unit`](../papers/return-2026-12-24/R82/Cross/Cross.lean#L88) | — | — |
| [`Cross.no_pole`](../papers/return-2026-12-24/R82/Cross/Cross.lean#L94) | — | — |
| [`Cross.same_value`](../papers/return-2026-12-24/R82/Cross/Cross.lean#L100) | — | — |
| [`Cross.gap_one`](../papers/return-2026-12-24/R82/Cross/Cross.lean#L108) | — | — |
| [`Cross.band`](../papers/return-2026-12-24/R82/Cross/Cross.lean#L110) | — | — |
| [`Cross.upper_atom`](../papers/return-2026-12-24/R82/Cross/Cross.lean#L124) | — | — |
| [`Cross.upper_pick`](../papers/return-2026-12-24/R82/Cross/Cross.lean#L141) | — | — |
| [`Cross.node_value`](../papers/return-2026-12-24/R82/Cross/Cross.lean#L157) | — | — |
| [`Cross.node_derivative`](../papers/return-2026-12-24/R82/Cross/Cross.lean#L160) | — | — |
| [`Cross.local_factor_eq`](../papers/return-2026-12-24/R82/Cross/Cross.lean#L171) | — | — |
| [`Cross.pick_odd`](../papers/return-2026-12-24/R82/Cross/Cross.lean#L178) | — | — |
| [`Cross.scattering_cross`](../papers/return-2026-12-24/R82/Cross/Cross.lean#L195) | — | — |
| [`Cross.strict_block`](../papers/return-2026-12-24/R82/Cross/Cross.lean#L209) | — | — |
| [`Cross.finite_contraction`](../papers/return-2026-12-24/R82/Cross/Cross.lean#L214) | — | — |
| [`Cross.relative_derivative`](../papers/return-2026-12-24/R82/Cross/Cross.lean#L226) | — | — |

## R82.Meter.Meter

[Open `papers/return-2026-12-24/R82/Meter/Meter.lean`](../papers/return-2026-12-24/R82/Meter/Meter.lean) · 119 lines · [Study](../papers/return-2026-12-24/R82/Meter/README.md) · [Compiler report](../papers/return-2026-12-24/R82/Meter/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Meter.swap_ceiling`](../papers/return-2026-12-24/R82/Meter/Meter.lean#L11) | — | — |
| [`Meter.sum_floor`](../papers/return-2026-12-24/R82/Meter/Meter.lean#L19) | — | — |
| [`Meter.balanced`](../papers/return-2026-12-24/R82/Meter/Meter.lean#L23) | — | — |
| [`Meter.rigidity`](../papers/return-2026-12-24/R82/Meter/Meter.lean#L32) | n,m are the first transfer fractions on the two arms. f,g are the second transfer fractions conditional on the spin remaining. | — |
| [`Meter.optimal`](../papers/return-2026-12-24/R82/Meter/Meter.lean#L49) | — | — |
| [`Meter.realized`](../papers/return-2026-12-24/R82/Meter/Meter.lean#L59) | — | — |
| [`Meter.arm_support`](../papers/return-2026-12-24/R82/Meter/Meter.lean#L66) | Weighted upper support for the optional randomized-setting comparison. | — |
| [`Meter.joint_support`](../papers/return-2026-12-24/R82/Meter/Meter.lean#L72) | — | — |
| [`Meter.randomized_endpoint`](../papers/return-2026-12-24/R82/Meter/Meter.lean#L77) | — | — |
| [`Meter.joint_formula`](../papers/return-2026-12-24/R82/Meter/Meter.lean#L83) | — | — |
| [`Meter.spectator_average`](../papers/return-2026-12-24/R82/Meter/Meter.lean#L87) | — | — |
| [`Meter.covariance`](../papers/return-2026-12-24/R82/Meter/Meter.lean#L91) | — | — |
| [`Meter.tuning_margin`](../papers/return-2026-12-24/R82/Meter/Meter.lean#L95) | — | — |
| [`Meter.classical_values`](../papers/return-2026-12-24/R82/Meter/Meter.lean#L99) | — | — |

## R82.Mirror.Mirror

[Open `papers/return-2026-12-24/R82/Mirror/Mirror.lean`](../papers/return-2026-12-24/R82/Mirror/Mirror.lean) · 86 lines · [Study](../papers/return-2026-12-24/R82/Mirror/README.md) · [Compiler report](../papers/return-2026-12-24/R82/Mirror/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Mirror.sum_squares`](../papers/return-2026-12-24/R82/Mirror/Mirror.lean#L21) | — | — |
| [`Mirror.signed_defect`](../papers/return-2026-12-24/R82/Mirror/Mirror.lean#L27) | — | — |
| [`Mirror.every_packet`](../papers/return-2026-12-24/R82/Mirror/Mirror.lean#L37) | — | — |
| [`Mirror.saturated`](../papers/return-2026-12-24/R82/Mirror/Mirror.lean#L46) | — | — |
| [`Mirror.passive`](../papers/return-2026-12-24/R82/Mirror/Mirror.lean#L64) | — | — |
| [`Mirror.silent`](../papers/return-2026-12-24/R82/Mirror/Mirror.lean#L69) | — | — |

## R82.Null.Null

[Open `papers/return-2026-12-24/R82/Null/Null.lean`](../papers/return-2026-12-24/R82/Null/Null.lean) · 94 lines · [Study](../papers/return-2026-12-24/R82/Null/README.md) · [Compiler report](../papers/return-2026-12-24/R82/Null/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Null.one_coin`](../papers/return-2026-12-24/R82/Null/Null.lean#L19) | — | — |
| [`Null.lower`](../papers/return-2026-12-24/R82/Null/Null.lean#L26) | — | — |
| [`Null.sharp`](../papers/return-2026-12-24/R82/Null/Null.lean#L33) | — | — |
| [`Null.one_record`](../papers/return-2026-12-24/R82/Null/Null.lean#L69) | — | — |
| [`Null.finite_error`](../papers/return-2026-12-24/R82/Null/Null.lean#L77) | — | — |

## R82.Packet.Packet

[Open `papers/return-2026-12-24/R82/Packet/Packet.lean`](../papers/return-2026-12-24/R82/Packet/Packet.lean) · 193 lines · [Study](../papers/return-2026-12-24/R82/Packet/README.md) · [Compiler report](../papers/return-2026-12-24/R82/Packet/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Packet.return_score`](../papers/return-2026-12-24/R82/Packet/Packet.lean#L18) | Squared return amplitude for z = x + y after cancelling the x phase. | — |
| [`Packet.transfer_score`](../papers/return-2026-12-24/R82/Packet/Packet.lean#L27) | Squared transfer amplitude after cancelling the x,y phases. | — |
| [`Packet.dressed_residual`](../papers/return-2026-12-24/R82/Packet/Packet.lean#L38) | — | — |
| [`Packet.equal_gaps`](../papers/return-2026-12-24/R82/Packet/Packet.lean#L49) | — | — |
| [`Packet.inclusive`](../papers/return-2026-12-24/R82/Packet/Packet.lean#L60) | Sum over arbitrary fine-grained outcomes with a common normalized packet. | — |
| [`Packet.parity_segment`](../papers/return-2026-12-24/R82/Packet/Packet.lean#L85) | The exact remaining freedom after calibration is the even parity mass. | — |
| [`Packet.attainable`](../papers/return-2026-12-24/R82/Packet/Packet.lean#L94) | — | — |
| [`Packet.score_mix`](../papers/return-2026-12-24/R82/Packet/Packet.lean#L118) | — | — |
| [`Packet.sharp_range`](../papers/return-2026-12-24/R82/Packet/Packet.lean#L124) | A sharp equality of sets, with no positivity restriction on the scores. | — |
| [`Packet.blind_to_middle`](../papers/return-2026-12-24/R82/Packet/Packet.lean#L135) | — | — |
| [`Packet.grid_values`](../papers/return-2026-12-24/R82/Packet/Packet.lean#L156) | — | — |
| [`Packet.unique_readout`](../papers/return-2026-12-24/R82/Packet/Packet.lean#L162) | If a linear combination of the remaining two spin coordinates has zero contrast on both grids, both coefficients must vanish. | — |
| [`Packet.error_budget`](../papers/return-2026-12-24/R82/Packet/Packet.lean#L172) | Transfer residual after deterministic bounds on the two observed rates. | — |

## R82.Rival.Rival

[Open `papers/return-2026-12-24/R82/Rival/Rival.lean`](../papers/return-2026-12-24/R82/Rival/Rival.lean) · 200 lines · [Study](../papers/return-2026-12-24/R82/Rival/README.md) · [Compiler report](../papers/return-2026-12-24/R82/Rival/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Rival.constraints`](../papers/return-2026-12-24/R82/Rival/Rival.lean#L25) | — | — |
| [`Rival.branches`](../papers/return-2026-12-24/R82/Rival/Rival.lean#L36) | — | — |
| [`Rival.classify`](../papers/return-2026-12-24/R82/Rival/Rival.lean#L48) | — | — |
| [`Rival.singlet_amplitude`](../papers/return-2026-12-24/R82/Rival/Rival.lean#L79) | — | — |
| [`Rival.null_amplitude`](../papers/return-2026-12-24/R82/Rival/Rival.lean#L92) | — | — |
| [`Rival.null_product`](../papers/return-2026-12-24/R82/Rival/Rival.lean#L97) | — | — |
| [`Rival.alternate_readout`](../papers/return-2026-12-24/R82/Rival/Rival.lean#L103) | — | — |
| [`Rival.singlet_gap`](../papers/return-2026-12-24/R82/Rival/Rival.lean#L112) | — | — |
| [`Rival.four_amplitude`](../papers/return-2026-12-24/R82/Rival/Rival.lean#L144) | — | — |
| [`Rival.mixed_amplitude`](../papers/return-2026-12-24/R82/Rival/Rival.lean#L149) | — | — |
| [`Rival.mixed_zero`](../papers/return-2026-12-24/R82/Rival/Rival.lean#L154) | — | — |
| [`Rival.same_product`](../papers/return-2026-12-24/R82/Rival/Rival.lean#L160) | — | — |
| [`Rival.four_gap`](../papers/return-2026-12-24/R82/Rival/Rival.lean#L175) | — | — |
| [`Rival.dark_return`](../papers/return-2026-12-24/R82/Rival/Rival.lean#L181) | — | — |

## R82.Synthesis.Synthesis

[Open `papers/return-2026-12-24/R82/Synthesis/Synthesis.lean`](../papers/return-2026-12-24/R82/Synthesis/Synthesis.lean) · 105 lines · [Study](../papers/return-2026-12-24/R82/Synthesis/README.md) · [Compiler report](../papers/return-2026-12-24/R82/Synthesis/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Synthesis.equal_spacings`](../papers/return-2026-12-24/R82/Synthesis/Synthesis.lean#L12) | — | — |
| [`Synthesis.lock`](../papers/return-2026-12-24/R82/Synthesis/Synthesis.lean#L17) | — | — |
| [`Synthesis.detection_iff`](../papers/return-2026-12-24/R82/Synthesis/Synthesis.lean#L63) | — | — |

## R83.Calibration.Calibration

[Open `papers/return-2026-12-24/R83/Calibration/Calibration.lean`](../papers/return-2026-12-24/R83/Calibration/Calibration.lean) · 127 lines · [Study](../papers/return-2026-12-24/R83/Calibration/README.md) · [Compiler report](../papers/return-2026-12-24/R83/Calibration/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Calibration.contrast`](../papers/return-2026-12-24/R83/Calibration/Calibration.lean#L11) | — | — |
| [`Calibration.certificate`](../papers/return-2026-12-24/R83/Calibration/Calibration.lean#L16) | — | — |
| [`Calibration.locks`](../papers/return-2026-12-24/R83/Calibration/Calibration.lean#L22) | — | — |
| [`Calibration.robust`](../papers/return-2026-12-24/R83/Calibration/Calibration.lean#L33) | — | — |
| [`Calibration.permutation_floor`](../papers/return-2026-12-24/R83/Calibration/Calibration.lean#L41) | — | — |
| [`Calibration.deficit`](../papers/return-2026-12-24/R83/Calibration/Calibration.lean#L49) | — | — |
| [`Calibration.coherence`](../papers/return-2026-12-24/R83/Calibration/Calibration.lean#L54) | — | — |
| [`Calibration.saturation`](../papers/return-2026-12-24/R83/Calibration/Calibration.lean#L64) | — | — |
| [`Calibration.product_recovery`](../papers/return-2026-12-24/R83/Calibration/Calibration.lean#L76) | — | — |
| [`Calibration.blind`](../papers/return-2026-12-24/R83/Calibration/Calibration.lean#L83) | — | — |
| [`Calibration.isolate`](../papers/return-2026-12-24/R83/Calibration/Calibration.lean#L89) | — | — |
| [`Calibration.inside`](../papers/return-2026-12-24/R83/Calibration/Calibration.lean#L94) | — | — |

## R83.Copy.Copy

[Open `papers/return-2026-12-24/R83/Copy/Copy.lean`](../papers/return-2026-12-24/R83/Copy/Copy.lean) · 80 lines · [Study](../papers/return-2026-12-24/R83/Copy/README.md) · [Compiler report](../papers/return-2026-12-24/R83/Copy/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`SectorCopy.action`](../papers/return-2026-12-24/R83/Copy/Copy.lean#L13) | — | — |
| [`SectorCopy.isometry`](../papers/return-2026-12-24/R83/Copy/Copy.lean#L20) | — | — |
| [`SectorCopy.calibrated`](../papers/return-2026-12-24/R83/Copy/Copy.lean#L26) | — | — |
| [`SectorCopy.disagreement`](../papers/return-2026-12-24/R83/Copy/Copy.lean#L31) | — | — |
| [`SectorCopy.gain_cap`](../papers/return-2026-12-24/R83/Copy/Copy.lean#L39) | At singlet input, both yes requires support on a rank-one projector. q upper bounds this joint probability. Fitting the affine gains at p=1 then bounds the weaker gain. | — |
| [`SectorCopy.perfect_needs_blank`](../papers/return-2026-12-24/R83/Copy/Copy.lean#L47) | — | — |
| [`SectorCopy.white_gain`](../papers/return-2026-12-24/R83/Copy/Copy.lean#L51) | — | — |
| [`SectorCopy.exact_copy`](../papers/return-2026-12-24/R83/Copy/Copy.lean#L55) | — | — |
| [`SectorCopy.energy_change`](../papers/return-2026-12-24/R83/Copy/Copy.lean#L59) | — | — |
| [`SectorCopy.random_rates`](../papers/return-2026-12-24/R83/Copy/Copy.lean#L64) | — | — |

## R83.Fuel.Fuel

[Open `papers/return-2026-12-24/R83/Fuel/Fuel.lean`](../papers/return-2026-12-24/R83/Fuel/Fuel.lean) · 79 lines · [Study](../papers/return-2026-12-24/R83/Fuel/README.md) · [Compiler report](../papers/return-2026-12-24/R83/Fuel/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Fuel.exchange_pair`](../papers/return-2026-12-24/R83/Fuel/Fuel.lean#L14) | — | — |
| [`Fuel.one_touch`](../papers/return-2026-12-24/R83/Fuel/Fuel.lean#L29) | — | — |
| [`Fuel.gate_count`](../papers/return-2026-12-24/R83/Fuel/Fuel.lean#L37) | — | — |
| [`Fuel.noisy_reset`](../papers/return-2026-12-24/R83/Fuel/Fuel.lean#L62) | — | — |
| [`Fuel.two_flags`](../papers/return-2026-12-24/R83/Fuel/Fuel.lean#L67) | — | — |

## R84.Clock.Clock

[Open `papers/return-2026-12-24/R84/Clock/Clock.lean`](../papers/return-2026-12-24/R84/Clock/Clock.lean) · 93 lines · [Study](../papers/return-2026-12-24/R84/Clock/README.md) · [Compiler report](../papers/return-2026-12-24/R84/Clock/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ExchangeClock.defect`](../papers/return-2026-12-24/R84/Clock/Clock.lean#L21) | — | — |
| [`ExchangeClock.sineFacts`](../papers/return-2026-12-24/R84/Clock/Clock.lean#L41) | — | — |
| [`ExchangeClock.cosine_bound`](../papers/return-2026-12-24/R84/Clock/Clock.lean#L61) | — | — |
| [`ExchangeClock.equality`](../papers/return-2026-12-24/R84/Clock/Clock.lean#L72) | — | — |
| [`ExchangeClock.throughput`](../papers/return-2026-12-24/R84/Clock/Clock.lean#L81) | — | — |

## R84.Cluster.Cluster

[Open `papers/return-2026-12-24/R84/Cluster/Cluster.lean`](../papers/return-2026-12-24/R84/Cluster/Cluster.lean) · 64 lines · [Study](../papers/return-2026-12-24/R84/Cluster/README.md) · [Compiler report](../papers/return-2026-12-24/R84/Cluster/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Cluster.no_wrap`](../papers/return-2026-12-24/R84/Cluster/Cluster.lean#L8) | — | — |
| [`Cluster.phase_linear`](../papers/return-2026-12-24/R84/Cluster/Cluster.lean#L24) | — | — |
| [`Cluster.local_approximation`](../papers/return-2026-12-24/R84/Cluster/Cluster.lean#L42) | — | — |
| [`Cluster.direct_separation`](../papers/return-2026-12-24/R84/Cluster/Cluster.lean#L46) | — | — |
| [`Cluster.randomized_product`](../papers/return-2026-12-24/R84/Cluster/Cluster.lean#L55) | — | — |

## R84.Escape.Escape

[Open `papers/return-2026-12-24/R84/Escape/Escape.lean`](../papers/return-2026-12-24/R84/Escape/Escape.lean) · 69 lines · [Study](../papers/return-2026-12-24/R84/Escape/README.md) · [Compiler report](../papers/return-2026-12-24/R84/Escape/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Escape.locked_minimum`](../papers/return-2026-12-24/R84/Escape/Escape.lean#L9) | — | — |
| [`Escape.bracket`](../papers/return-2026-12-24/R84/Escape/Escape.lean#L20) | — | — |
| [`Escape.finite_read`](../papers/return-2026-12-24/R84/Escape/Escape.lean#L31) | — | — |
| [`Escape.late_law`](../papers/return-2026-12-24/R84/Escape/Escape.lean#L37) | — | — |
| [`Escape.energy_area`](../papers/return-2026-12-24/R84/Escape/Escape.lean#L47) | — | — |
| [`Escape.offset_rival`](../papers/return-2026-12-24/R84/Escape/Escape.lean#L54) | — | — |

## R84.Graph.Graph

[Open `papers/return-2026-12-24/R84/Graph/Graph.lean`](../papers/return-2026-12-24/R84/Graph/Graph.lean) · 71 lines · [Study](../papers/return-2026-12-24/R84/Graph/README.md) · [Compiler report](../papers/return-2026-12-24/R84/Graph/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`FourGraph.binary`](../papers/return-2026-12-24/R84/Graph/Graph.lean#L11) | The first-moment test already forces all five relevant binary edges equal. | — |
| [`FourGraph.irrational_ratio`](../papers/return-2026-12-24/R84/Graph/Graph.lean#L18) | — | — |
| [`FourGraph.columns`](../papers/return-2026-12-24/R84/Graph/Graph.lean#L33) | Commensurate couplings are measured in one common unit. | — |
| [`FourGraph.two_strengths`](../papers/return-2026-12-24/R84/Graph/Graph.lean#L42) | b is the midpoint of two distinct allowed weights. | — |
| [`FourGraph.cubic_cap`](../papers/return-2026-12-24/R84/Graph/Graph.lean#L50) | — | — |
| [`FourGraph.compromise`](../papers/return-2026-12-24/R84/Graph/Graph.lean#L55) | — | — |
| [`FourGraph.compromise_sharp`](../papers/return-2026-12-24/R84/Graph/Graph.lean#L60) | — | — |

## R84.Pair.Pair

[Open `papers/return-2026-12-24/R84/Pair/Pair.lean`](../papers/return-2026-12-24/R84/Pair/Pair.lean) · 64 lines · [Study](../papers/return-2026-12-24/R84/Pair/README.md) · [Compiler report](../papers/return-2026-12-24/R84/Pair/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`PairLaw.admissible`](../papers/return-2026-12-24/R84/Pair/Pair.lean#L7) | — | — |
| [`PairLaw.reflection`](../papers/return-2026-12-24/R84/Pair/Pair.lean#L17) | — | — |
| [`PairLaw.signed_ratio`](../papers/return-2026-12-24/R84/Pair/Pair.lean#L24) | — | — |
| [`PairLaw.recovered`](../papers/return-2026-12-24/R84/Pair/Pair.lean#L37) | — | — |
| [`PairLaw.doubling_obstruction`](../papers/return-2026-12-24/R84/Pair/Pair.lean#L47) | — | — |
| [`PairLaw.doubled_example`](../papers/return-2026-12-24/R84/Pair/Pair.lean#L52) | — | — |

## R84.Probe.Probe

[Open `papers/return-2026-12-24/R84/Probe/Probe.lean`](../papers/return-2026-12-24/R84/Probe/Probe.lean) · 57 lines · [Study](../papers/return-2026-12-24/R84/Probe/README.md) · [Compiler report](../papers/return-2026-12-24/R84/Probe/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Probe.single_drive`](../papers/return-2026-12-24/R84/Probe/Probe.lean#L11) | — | — |
| [`Probe.pool`](../papers/return-2026-12-24/R84/Probe/Probe.lean#L16) | — | — |
| [`Probe.curve`](../papers/return-2026-12-24/R84/Probe/Probe.lean#L22) | — | — |
| [`Probe.finite_separation`](../papers/return-2026-12-24/R84/Probe/Probe.lean#L32) | — | — |
| [`Probe.statistical_margin`](../papers/return-2026-12-24/R84/Probe/Probe.lean#L39) | — | — |
| [`Probe.error_budget`](../papers/return-2026-12-24/R84/Probe/Probe.lean#L42) | — | — |

## R84.Read.Read

[Open `papers/return-2026-12-24/R84/Read/Read.lean`](../papers/return-2026-12-24/R84/Read/Read.lean) · 53 lines · [Study](../papers/return-2026-12-24/R84/Read/README.md) · [Compiler report](../papers/return-2026-12-24/R84/Read/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Read.exact_read`](../papers/return-2026-12-24/R84/Read/Read.lean#L13) | — | — |
| [`Read.both`](../papers/return-2026-12-24/R84/Read/Read.lean#L18) | — | — |
| [`Read.compare`](../papers/return-2026-12-24/R84/Read/Read.lean#L27) | — | — |
| [`Read.contrast_cost`](../papers/return-2026-12-24/R84/Read/Read.lean#L34) | — | — |
| [`Read.finite`](../papers/return-2026-12-24/R84/Read/Read.lean#L40) | — | — |

## R84.Selection.Selection

[Open `papers/return-2026-12-24/R84/Selection/Selection.lean`](../papers/return-2026-12-24/R84/Selection/Selection.lean) · 107 lines · [Study](../papers/return-2026-12-24/R84/Selection/README.md) · [Compiler report](../papers/return-2026-12-24/R84/Selection/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Selection.balance`](../papers/return-2026-12-24/R84/Selection/Selection.lean#L10) | — | — |
| [`Selection.other_row`](../papers/return-2026-12-24/R84/Selection/Selection.lean#L13) | — | — |
| [`Selection.strict_top`](../papers/return-2026-12-24/R84/Selection/Selection.lean#L17) | — | — |
| [`Selection.split_price`](../papers/return-2026-12-24/R84/Selection/Selection.lean#L21) | — | — |
| [`Selection.mixed_zero_cost`](../papers/return-2026-12-24/R84/Selection/Selection.lean#L26) | — | — |
| [`Selection.phase_product`](../papers/return-2026-12-24/R84/Selection/Selection.lean#L30) | — | — |
| [`Selection.gap_cost`](../papers/return-2026-12-24/R84/Selection/Selection.lean#L38) | — | — |
| [`Selection.bare_bound`](../papers/return-2026-12-24/R84/Selection/Selection.lean#L48) | — | — |
| [`Selection.phase_lock_cost`](../papers/return-2026-12-24/R84/Selection/Selection.lean#L61) | — | — |
| [`Selection.lock_shape`](../papers/return-2026-12-24/R84/Selection/Selection.lean#L79) | — | — |

## R84.Speed.Speed

[Open `papers/return-2026-12-24/R84/Speed/Speed.lean`](../papers/return-2026-12-24/R84/Speed/Speed.lean) · 140 lines · [Study](../papers/return-2026-12-24/R84/Speed/README.md) · [Compiler report](../papers/return-2026-12-24/R84/Speed/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`RecordSpeed.deficit`](../papers/return-2026-12-24/R84/Speed/Speed.lean#L16) | — | — |
| [`RecordSpeed.variance_bound`](../papers/return-2026-12-24/R84/Speed/Speed.lean#L21) | — | — |
| [`RecordSpeed.extremal`](../papers/return-2026-12-24/R84/Speed/Speed.lean#L25) | — | — |
| [`RecordSpeed.resonance`](../papers/return-2026-12-24/R84/Speed/Speed.lean#L46) | — | — |
| [`RecordSpeed.survival_rate`](../papers/return-2026-12-24/R84/Speed/Speed.lean#L51) | Real/imaginary parts x,y of B, l,m of A, r,s of Z in a normalized one-down state. The diagonal energy cancels from the derivative. | — |
| [`RecordSpeed.angular_bound`](../papers/return-2026-12-24/R84/Speed/Speed.lean#L66) | Integrate without an assumption that q stays strictly inside the interval. | — |
| [`RecordSpeed.fastest`](../papers/return-2026-12-24/R84/Speed/Speed.lean#L109) | At a successful transfer the survival coordinate q = 2 p\_B - 1 reaches -1. | — |

## R85.Delay.Delay

[Open `papers/return-2026-12-24/R85/Delay/Delay.lean`](../papers/return-2026-12-24/R85/Delay/Delay.lean) · 90 lines · [Study](../papers/return-2026-12-24/R85/Delay/README.md) · [Compiler report](../papers/return-2026-12-24/R85/Delay/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Delay.separate`](../papers/return-2026-12-24/R85/Delay/Delay.lean#L9) | — | — |
| [`Delay.crossed`](../papers/return-2026-12-24/R85/Delay/Delay.lean#L21) | — | — |
| [`Delay.pairedMean`](../papers/return-2026-12-24/R85/Delay/Delay.lean#L34) | — | — |
| [`Delay.oneSetting`](../papers/return-2026-12-24/R85/Delay/Delay.lean#L38) | — | — |
| [`Delay.interiorZero`](../papers/return-2026-12-24/R85/Delay/Delay.lean#L42) | — | — |
| [`Delay.delayBound`](../papers/return-2026-12-24/R85/Delay/Delay.lean#L49) | — | — |
| [`Delay.quantitative`](../papers/return-2026-12-24/R85/Delay/Delay.lean#L63) | — | — |

## R85.Flight.Flight

[Open `papers/return-2026-12-24/R85/Flight/Flight.lean`](../papers/return-2026-12-24/R85/Flight/Flight.lean) · 52 lines · [Study](../papers/return-2026-12-24/R85/Flight/README.md) · [Compiler report](../papers/return-2026-12-24/R85/Flight/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Flight.spinBound`](../papers/return-2026-12-24/R85/Flight/Flight.lean#L9) | — | — |
| [`Flight.scaleContact`](../papers/return-2026-12-24/R85/Flight/Flight.lean#L17) | — | — |
| [`Flight.slopeBudget`](../papers/return-2026-12-24/R85/Flight/Flight.lean#L21) | — | — |
| [`Flight.scaleTarget`](../papers/return-2026-12-24/R85/Flight/Flight.lean#L27) | — | — |
| [`Flight.targetGap`](../papers/return-2026-12-24/R85/Flight/Flight.lean#L34) | — | — |
| [`Flight.threshold`](../papers/return-2026-12-24/R85/Flight/Flight.lean#L38) | — | — |

## R85.Rate.Rate

[Open `papers/return-2026-12-24/R85/Rate/Rate.lean`](../papers/return-2026-12-24/R85/Rate/Rate.lean) · 76 lines · [Study](../papers/return-2026-12-24/R85/Rate/README.md) · [Compiler report](../papers/return-2026-12-24/R85/Rate/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Rate.signs`](../papers/return-2026-12-24/R85/Rate/Rate.lean#L14) | — | — |
| [`Rate.slopeProduct`](../papers/return-2026-12-24/R85/Rate/Rate.lean#L28) | — | — |
| [`Rate.sharpCost`](../papers/return-2026-12-24/R85/Rate/Rate.lean#L37) | — | — |
| [`Rate.optimizer`](../papers/return-2026-12-24/R85/Rate/Rate.lean#L48) | — | — |
| [`Rate.poleFree`](../papers/return-2026-12-24/R85/Rate/Rate.lean#L57) | — | — |
| [`Rate.poleFreeNegative`](../papers/return-2026-12-24/R85/Rate/Rate.lean#L62) | — | — |

## R86.Arc.Arc

[Open `papers/return-2026-12-24/R86/Arc/Arc.lean`](../papers/return-2026-12-24/R86/Arc/Arc.lean) · 211 lines · [Study](../papers/return-2026-12-24/R86/Arc/README.md) · [Compiler report](../papers/return-2026-12-24/R86/Arc/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Arc.edge`](../papers/return-2026-12-24/R86/Arc/Arc.lean#L20) | — | — |
| [`Arc.window`](../papers/return-2026-12-24/R86/Arc/Arc.lean#L89) | — | — |
| [`Arc.meanBound`](../papers/return-2026-12-24/R86/Arc/Arc.lean#L148) | — | — |
| [`Arc.mixedBound`](../papers/return-2026-12-24/R86/Arc/Arc.lean#L160) | — | — |
| [`Arc.passive`](../papers/return-2026-12-24/R86/Arc/Arc.lean#L175) | — | — |
| [`Arc.target`](../papers/return-2026-12-24/R86/Arc/Arc.lean#L183) | — | — |
| [`Arc.compare`](../papers/return-2026-12-24/R86/Arc/Arc.lean#L195) | — | — |

## R86.Rails.Rails

[Open `papers/return-2026-12-24/R86/Rails/Rails.lean`](../papers/return-2026-12-24/R86/Rails/Rails.lean) · 70 lines · [Study](../papers/return-2026-12-24/R86/Rails/README.md) · [Compiler report](../papers/return-2026-12-24/R86/Rails/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Rails.swapMean`](../papers/return-2026-12-24/R86/Rails/Rails.lean#L11) | — | — |
| [`Rails.threeSettings`](../papers/return-2026-12-24/R86/Rails/Rails.lean#L16) | — | — |
| [`Rails.protect`](../papers/return-2026-12-24/R86/Rails/Rails.lean#L20) | — | — |
| [`Rails.lock`](../papers/return-2026-12-24/R86/Rails/Rails.lean#L32) | — | — |
| [`Rails.classify`](../papers/return-2026-12-24/R86/Rails/Rails.lean#L46) | — | — |
| [`Rails.separation`](../papers/return-2026-12-24/R86/Rails/Rails.lean#L53) | — | — |

## R87.Interview.Interview

[Open `papers/return-2026-12-24/R87/Interview/Interview.lean`](../papers/return-2026-12-24/R87/Interview/Interview.lean) · 28 lines · [Study](../papers/return-2026-12-24/R87/README.md) · [Compiler report](../papers/return-2026-12-24/R87/Interview/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Interview.half`](../papers/return-2026-12-24/R87/Interview/Interview.lean#L16) | — | — |
| [`Interview.second`](../papers/return-2026-12-24/R87/Interview/Interview.lean#L19) | — | — |
| [`Interview.six`](../papers/return-2026-12-24/R87/Interview/Interview.lean#L23) | — | — |

## R87.Location.Location

[Open `papers/return-2026-12-24/R87/Location/Location.lean`](../papers/return-2026-12-24/R87/Location/Location.lean) · 82 lines · [Study](../papers/return-2026-12-24/R87/Location/README.md) · [Compiler report](../papers/return-2026-12-24/R87/Location/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Location.trade`](../papers/return-2026-12-24/R87/Location/Location.lean#L35) | — | — |
| [`Location.capacity`](../papers/return-2026-12-24/R87/Location/Location.lean#L44) | — | — |
| [`Location.common`](../papers/return-2026-12-24/R87/Location/Location.lean#L71) | — | — |

## R87.Observer.Observer

[Open `papers/return-2026-12-24/R87/Observer/Observer.lean`](../papers/return-2026-12-24/R87/Observer/Observer.lean) · 133 lines · [Study](../papers/return-2026-12-24/R87/Observer/README.md) · [Compiler report](../papers/return-2026-12-24/R87/Observer/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Observer.enough`](../papers/return-2026-12-24/R87/Observer/Observer.lean#L30) | — | — |
| [`Observer.necessity`](../papers/return-2026-12-24/R87/Observer/Observer.lean#L43) | — | — |
| [`Observer.distinction`](../papers/return-2026-12-24/R87/Observer/Observer.lean#L51) | — | — |
| [`Observer.sufficient`](../papers/return-2026-12-24/R87/Observer/Observer.lean#L56) | — | — |
| [`Observer.memory_iff`](../papers/return-2026-12-24/R87/Observer/Observer.lean#L89) | — | — |
| [`Observer.count_iff`](../papers/return-2026-12-24/R87/Observer/Observer.lean#L94) | — | — |
| [`Observer.identified`](../papers/return-2026-12-24/R87/Observer/Observer.lean#L102) | — | — |
| [`Observer.choiceNeedsMemory`](../papers/return-2026-12-24/R87/Observer/Observer.lean#L112) | — | — |
| [`Observer.exposedContrary`](../papers/return-2026-12-24/R87/Observer/Observer.lean#L118) | — | — |

## R87.Questions.Questions

[Open `papers/return-2026-12-24/R87/Questions/Questions.lean`](../papers/return-2026-12-24/R87/Questions/Questions.lean) · 70 lines · [Study](../papers/return-2026-12-24/R87/Questions/README.md) · [Compiler report](../papers/return-2026-12-24/R87/Questions/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Questions.distinguish`](../papers/return-2026-12-24/R87/Questions/Questions.lean#L18) | — | — |
| [`Questions.memoryInjective`](../papers/return-2026-12-24/R87/Questions/Questions.lean#L38) | — | — |
| [`Questions.sharpLower`](../papers/return-2026-12-24/R87/Questions/Questions.lean#L46) | — | — |
| [`Questions.five`](../papers/return-2026-12-24/R87/Questions/Questions.lean#L60) | — | — |

## R88.Horizon.Horizon

[Open `papers/return-2026-12-24/R88/Horizon/Horizon.lean`](../papers/return-2026-12-24/R88/Horizon/Horizon.lean) · 148 lines · [Study](../papers/return-2026-12-24/R88/Horizon/README.md) · [Compiler report](../papers/return-2026-12-24/R88/Horizon/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Horizon.valid`](../papers/return-2026-12-24/R88/Horizon/Horizon.lean#L19) | — | — |
| [`Horizon.split`](../papers/return-2026-12-24/R88/Horizon/Horizon.lean#L23) | — | — |
| [`Horizon.length_eq`](../papers/return-2026-12-24/R88/Horizon/Horizon.lean#L29) | — | — |
| [`Horizon.zeroSet`](../papers/return-2026-12-24/R88/Horizon/Horizon.lean#L36) | — | — |
| [`Horizon.count`](../papers/return-2026-12-24/R88/Horizon/Horizon.lean#L44) | — | — |
| [`Horizon.realizes`](../papers/return-2026-12-24/R88/Horizon/Horizon.lean#L77) | — | — |
| [`Horizon.unique`](../papers/return-2026-12-24/R88/Horizon/Horizon.lean#L100) | — | — |
| [`Horizon.lower`](../papers/return-2026-12-24/R88/Horizon/Horizon.lean#L133) | — | — |

## R88.Ledger.Ledger

[Open `papers/return-2026-12-24/R88/Ledger/Ledger.lean`](../papers/return-2026-12-24/R88/Ledger/Ledger.lean) · 140 lines · [Study](../papers/return-2026-12-24/R88/Ledger/README.md) · [Compiler report](../papers/return-2026-12-24/R88/Ledger/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Ledger.population`](../papers/return-2026-12-24/R88/Ledger/Ledger.lean#L15) | — | — |
| [`Ledger.move`](../papers/return-2026-12-24/R88/Ledger/Ledger.lean#L25) | — | — |
| [`Ledger.positive`](../papers/return-2026-12-24/R88/Ledger/Ledger.lean#L31) | — | — |
| [`Ledger.boost`](../papers/return-2026-12-24/R88/Ledger/Ledger.lean#L40) | — | — |
| [`Ledger.invariant`](../papers/return-2026-12-24/R88/Ledger/Ledger.lean#L46) | — | — |
| [`Ledger.delta`](../papers/return-2026-12-24/R88/Ledger/Ledger.lean#L56) | — | — |
| [`Ledger.inside`](../papers/return-2026-12-24/R88/Ledger/Ledger.lean#L63) | — | — |
| [`Ledger.speed`](../papers/return-2026-12-24/R88/Ledger/Ledger.lean#L69) | — | — |
| [`Ledger.law`](../papers/return-2026-12-24/R88/Ledger/Ledger.lean#L74) | — | — |
| [`Ledger.increment`](../papers/return-2026-12-24/R88/Ledger/Ledger.lean#L89) | — | — |
| [`Ledger.connection`](../papers/return-2026-12-24/R88/Ledger/Ledger.lean#L100) | — | — |
| [`Ledger.reconstruct`](../papers/return-2026-12-24/R88/Ledger/Ledger.lean#L114) | — | — |

## R88.ReturnMap.ReturnMap

[Open `papers/return-2026-12-24/R88/ReturnMap/ReturnMap.lean`](../papers/return-2026-12-24/R88/ReturnMap/ReturnMap.lean) · 63 lines · [Study](../papers/return-2026-12-24/R88/README.md) · [Compiler report](../papers/return-2026-12-24/R88/ReturnMap/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ReturnMap.identity`](../papers/return-2026-12-24/R88/ReturnMap/ReturnMap.lean#L14) | — | — |
| [`ReturnMap.criterion`](../papers/return-2026-12-24/R88/ReturnMap/ReturnMap.lean#L20) | — | — |
| [`ReturnMap.bridge`](../papers/return-2026-12-24/R88/ReturnMap/ReturnMap.lean#L39) | — | — |
| [`ReturnMap.sameFirst`](../papers/return-2026-12-24/R88/ReturnMap/ReturnMap.lean#L55) | — | — |

## R88.Sharp.Sharp

[Open `papers/return-2026-12-24/R88/Sharp/Sharp.lean`](../papers/return-2026-12-24/R88/Sharp/Sharp.lean) · 92 lines · [Study](../papers/return-2026-12-24/R88/README.md) · [Compiler report](../papers/return-2026-12-24/R88/Sharp/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Horizon.snoc`](../papers/return-2026-12-24/R88/Sharp/Sharp.lean#L4) | — | — |
| [`Horizon.shiftGood`](../papers/return-2026-12-24/R88/Sharp/Sharp.lean#L19) | — | — |
| [`Horizon.extend`](../papers/return-2026-12-24/R88/Sharp/Sharp.lean#L26) | — | — |
| [`Horizon.initial`](../papers/return-2026-12-24/R88/Sharp/Sharp.lean#L46) | — | — |
| [`Horizon.upper`](../papers/return-2026-12-24/R88/Sharp/Sharp.lean#L53) | — | — |
| [`Horizon.sharp`](../papers/return-2026-12-24/R88/Sharp/Sharp.lean#L76) | — | — |

## R89.Equality.Equality

[Open `papers/return-2026-12-24/R89/Equality/Equality.lean`](../papers/return-2026-12-24/R89/Equality/Equality.lean) · 87 lines · [Study](../papers/return-2026-12-24/R89/README.md) · [Compiler report](../papers/return-2026-12-24/R89/Equality/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Speed.binZero`](../papers/return-2026-12-24/R89/Equality/Equality.lean#L6) | — | — |
| [`Speed.uniqueSigned`](../papers/return-2026-12-24/R89/Equality/Equality.lean#L24) | — | — |
| [`Speed.weights`](../papers/return-2026-12-24/R89/Equality/Equality.lean#L60) | — | — |

## R89.Lens.Lens

[Open `papers/return-2026-12-24/R89/Lens/Lens.lean`](../papers/return-2026-12-24/R89/Lens/Lens.lean) · 72 lines · [Study](../papers/return-2026-12-24/R89/Lens/README.md) · [Compiler report](../papers/return-2026-12-24/R89/Lens/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Lens.edge`](../papers/return-2026-12-24/R89/Lens/Lens.lean#L7) | — | — |
| [`Lens.odds`](../papers/return-2026-12-24/R89/Lens/Lens.lean#L24) | — | — |
| [`Lens.interval`](../papers/return-2026-12-24/R89/Lens/Lens.lean#L30) | — | — |
| [`Lens.add`](../papers/return-2026-12-24/R89/Lens/Lens.lean#L38) | — | — |
| [`Lens.bridge`](../papers/return-2026-12-24/R89/Lens/Lens.lean#L50) | — | — |
| [`Lens.cost`](../papers/return-2026-12-24/R89/Lens/Lens.lean#L55) | — | — |

## R89.Rigidity.Rigidity

[Open `papers/return-2026-12-24/R89/Rigidity/Rigidity.lean`](../papers/return-2026-12-24/R89/Rigidity/Rigidity.lean) · 38 lines · [Study](../papers/return-2026-12-24/R89/README.md) · [Compiler report](../papers/return-2026-12-24/R89/Rigidity/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Speed.pool`](../papers/return-2026-12-24/R89/Rigidity/Rigidity.lean#L9) | — | — |
| [`Speed.rigidity`](../papers/return-2026-12-24/R89/Rigidity/Rigidity.lean#L23) | — | — |

## R89.Speed.Speed

[Open `papers/return-2026-12-24/R89/Speed/Speed.lean`](../papers/return-2026-12-24/R89/Speed/Speed.lean) · 124 lines · [Study](../papers/return-2026-12-24/R89/README.md) · [Compiler report](../papers/return-2026-12-24/R89/Speed/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Speed.degree`](../papers/return-2026-12-24/R89/Speed/Speed.lean#L13) | — | — |
| [`Speed.rec_val`](../papers/return-2026-12-24/R89/Speed/Speed.lean#L29) | — | — |
| [`Speed.pos`](../papers/return-2026-12-24/R89/Speed/Speed.lean#L33) | — | — |
| [`Speed.signs`](../papers/return-2026-12-24/R89/Speed/Speed.lean#L40) | — | — |
| [`Speed.grid`](../papers/return-2026-12-24/R89/Speed/Speed.lean#L95) | — | — |
| [`Speed.width`](../papers/return-2026-12-24/R89/Speed/Speed.lean#L103) | — | — |

## R89.Tape.Tape

[Open `papers/return-2026-12-24/R89/Tape/Tape.lean`](../papers/return-2026-12-24/R89/Tape/Tape.lean) · 64 lines · [Study](../papers/return-2026-12-24/R89/Tape/README.md) · [Compiler report](../papers/return-2026-12-24/R89/Tape/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Tape.compilePair`](../papers/return-2026-12-24/R89/Tape/Tape.lean#L8) | — | — |
| [`Tape.withScratch`](../papers/return-2026-12-24/R89/Tape/Tape.lean#L9) | — | — |
| [`Tape.undo`](../papers/return-2026-12-24/R89/Tape/Tape.lean#L12) | — | — |
| [`Tape.fresh`](../papers/return-2026-12-24/R89/Tape/Tape.lean#L13) | — | — |
| [`Tape.neighbors`](../papers/return-2026-12-24/R89/Tape/Tape.lean#L15) | — | — |
| [`Tape.legal`](../papers/return-2026-12-24/R89/Tape/Tape.lean#L16) | — | — |
| [`Tape.image`](../papers/return-2026-12-24/R89/Tape/Tape.lean#L26) | — | — |
| [`Tape.cardinality`](../papers/return-2026-12-24/R89/Tape/Tape.lean#L54) | — | — |

## R89.Witness.Witness

[Open `papers/return-2026-12-24/R89/Witness/Witness.lean`](../papers/return-2026-12-24/R89/Witness/Witness.lean) · 54 lines · [Study](../papers/return-2026-12-24/R89/Witness/README.md) · [Compiler report](../papers/return-2026-12-24/R89/Witness/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Witness.tangent`](../papers/return-2026-12-24/R89/Witness/Witness.lean#L4) | — | — |
| [`Witness.binary`](../papers/return-2026-12-24/R89/Witness/Witness.lean#L16) | — | — |
| [`Witness.twoProbes`](../papers/return-2026-12-24/R89/Witness/Witness.lean#L23) | — | — |
| [`Witness.counted`](../papers/return-2026-12-24/R89/Witness/Witness.lean#L32) | — | — |
| [`Witness.countedEvent`](../papers/return-2026-12-24/R89/Witness/Witness.lean#L38) | — | — |
| [`Witness.separation`](../papers/return-2026-12-24/R89/Witness/Witness.lean#L44) | — | — |

## R90.Blind.Blind

[Open `papers/return-2026-12-24/R90/Blind/Blind.lean`](../papers/return-2026-12-24/R90/Blind/Blind.lean) · 95 lines · [Study](../papers/return-2026-12-24/R90/Blind/README.md) · [Compiler report](../papers/return-2026-12-24/R90/Blind/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Blind.vanish`](../papers/return-2026-12-24/R90/Blind/Blind.lean#L10) | — | — |
| [`Blind.leading`](../papers/return-2026-12-24/R90/Blind/Blind.lean#L18) | — | — |
| [`Blind.bound (R90.Blind.Blind)`](../papers/return-2026-12-24/R90/Blind/Blind.lean#L27) | — | — |
| [`Blind.kill`](../papers/return-2026-12-24/R90/Blind/Blind.lean#L45) | — | — |
| [`Blind.average (R90.Blind.Blind)`](../papers/return-2026-12-24/R90/Blind/Blind.lean#L57) | — | — |
| [`Blind.forced`](../papers/return-2026-12-24/R90/Blind/Blind.lean#L74) | — | — |

## R90.Recovery.Recovery

[Open `papers/return-2026-12-24/R90/Recovery/Recovery.lean`](../papers/return-2026-12-24/R90/Recovery/Recovery.lean) · 127 lines · [Study](../papers/return-2026-12-24/R90/Recovery/README.md) · [Compiler report](../papers/return-2026-12-24/R90/Recovery/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Restore.silent`](../papers/return-2026-12-24/R90/Recovery/Recovery.lean#L11) | — | — |
| [`Restore.aligned`](../papers/return-2026-12-24/R90/Recovery/Recovery.lean#L17) | — | — |
| [`Restore.coeffVanish`](../papers/return-2026-12-24/R90/Recovery/Recovery.lean#L34) | — | — |
| [`Restore.detect`](../papers/return-2026-12-24/R90/Recovery/Recovery.lean#L61) | — | — |
| [`Restore.recover`](../papers/return-2026-12-24/R90/Recovery/Recovery.lean#L97) | — | — |

## R90.Reference.Reference

[Open `papers/return-2026-12-24/R90/Reference/Reference.lean`](../papers/return-2026-12-24/R90/Reference/Reference.lean) · 71 lines · [Study](../papers/return-2026-12-24/R90/Reference/README.md) · [Compiler report](../papers/return-2026-12-24/R90/Reference/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideClock.acceptance`](../papers/return-2026-12-24/R90/Reference/Reference.lean#L7) | — | — |
| [`InsideClock.aggregate`](../papers/return-2026-12-24/R90/Reference/Reference.lean#L19) | — | — |
| [`InsideClock.branch`](../papers/return-2026-12-24/R90/Reference/Reference.lean#L23) | — | — |
| [`InsideClock.certificate`](../papers/return-2026-12-24/R90/Reference/Reference.lean#L31) | — | — |
| [`InsideClock.variance`](../papers/return-2026-12-24/R90/Reference/Reference.lean#L44) | — | — |
| [`InsideClock.span16`](../papers/return-2026-12-24/R90/Reference/Reference.lean#L58) | — | — |

## R91.Certificate.Certificate

[Open `papers/return-2026-12-24/R91/Certificate/Certificate.lean`](../papers/return-2026-12-24/R91/Certificate/Certificate.lean) · 75 lines · [Study](../papers/return-2026-12-24/R91/Certificate/README.md) · [Compiler report](../papers/return-2026-12-24/R91/Certificate/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside91.Certificate.projectionSum`](../papers/return-2026-12-24/R91/Certificate/Certificate.lean#L9) | — | — |
| [`Inside91.Certificate.recovery`](../papers/return-2026-12-24/R91/Certificate/Certificate.lean#L20) | — | — |
| [`Inside91.Certificate.damping`](../papers/return-2026-12-24/R91/Certificate/Certificate.lean#L37) | — | — |
| [`Inside91.Certificate.oneUse`](../papers/return-2026-12-24/R91/Certificate/Certificate.lean#L42) | — | — |
| [`Inside91.Certificate.adaptive`](../papers/return-2026-12-24/R91/Certificate/Certificate.lean#L51) | — | — |

## R91.Control.Control

[Open `papers/return-2026-12-24/R91/Control/Control.lean`](../papers/return-2026-12-24/R91/Control/Control.lean) · 68 lines · [Study](../papers/return-2026-12-24/R91/Control/README.md) · [Compiler report](../papers/return-2026-12-24/R91/Control/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside91.Control.firstLink`](../papers/return-2026-12-24/R91/Control/Control.lean#L8) | — | — |
| [`Inside91.Control.twoQuadratures`](../papers/return-2026-12-24/R91/Control/Control.lean#L15) | — | — |
| [`Inside91.Control.nextRotation`](../papers/return-2026-12-24/R91/Control/Control.lean#L34) | — | — |
| [`Inside91.Control.nextMix`](../papers/return-2026-12-24/R91/Control/Control.lean#L41) | — | — |
| [`Inside91.Control.diagonal`](../papers/return-2026-12-24/R91/Control/Control.lean#L48) | — | — |
| [`Inside91.Control.splitPair`](../papers/return-2026-12-24/R91/Control/Control.lean#L55) | — | — |

## R91.Delays.Delays

[Open `papers/return-2026-12-24/R91/Delays/Delays.lean`](../papers/return-2026-12-24/R91/Delays/Delays.lean) · 89 lines · [Study](../papers/return-2026-12-24/R91/Delays/README.md) · [Compiler report](../papers/return-2026-12-24/R91/Delays/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside91.Delays.nextBound`](../papers/return-2026-12-24/R91/Delays/Delays.lean#L7) | — | — |
| [`Inside91.Delays.allHigher`](../papers/return-2026-12-24/R91/Delays/Delays.lean#L15) | — | — |
| [`Inside91.Delays.rowBound`](../papers/return-2026-12-24/R91/Delays/Delays.lean#L36) | — | — |
| [`Inside91.Delays.threeMoments`](../papers/return-2026-12-24/R91/Delays/Delays.lean#L43) | — | — |
| [`Inside91.Delays.needFour`](../papers/return-2026-12-24/R91/Delays/Delays.lean#L68) | — | — |

## R91.Frame.Frame

[Open `papers/return-2026-12-24/R91/Frame/Frame.lean`](../papers/return-2026-12-24/R91/Frame/Frame.lean) · 59 lines · [Study](../papers/return-2026-12-24/R91/Frame/README.md) · [Compiler report](../papers/return-2026-12-24/R91/Frame/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside91.Frame.difference`](../papers/return-2026-12-24/R91/Frame/Frame.lean#L10) | — | — |
| [`Inside91.Frame.blindBlocks`](../papers/return-2026-12-24/R91/Frame/Frame.lean#L15) | — | — |
| [`Inside91.Frame.crossPhase`](../papers/return-2026-12-24/R91/Frame/Frame.lean#L18) | — | — |
| [`Inside91.Frame.probeCone`](../papers/return-2026-12-24/R91/Frame/Frame.lean#L21) | — | — |
| [`Inside91.Frame.comparedCost`](../papers/return-2026-12-24/R91/Frame/Frame.lean#L39) | — | — |
| [`Inside91.Frame.staticBalance`](../papers/return-2026-12-24/R91/Frame/Frame.lean#L43) | — | — |

## R92.Potential.Potential

[Open `papers/return-2026-12-24/R92/Potential/Potential.lean`](../papers/return-2026-12-24/R92/Potential/Potential.lean) · 35 lines · [Study](../papers/return-2026-12-24/R92/Potential/README.md) · [Compiler report](../papers/return-2026-12-24/R92/Potential/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside92.Potential.noSpatial`](../papers/return-2026-12-24/R92/Potential/Potential.lean#L5) | — | — |
| [`Inside92.Potential.balance`](../papers/return-2026-12-24/R92/Potential/Potential.lean#L10) | — | — |
| [`Inside92.Potential.conserved`](../papers/return-2026-12-24/R92/Potential/Potential.lean#L17) | — | — |
| [`Inside92.Potential.periodicObstruction`](../papers/return-2026-12-24/R92/Potential/Potential.lean#L26) | — | — |

## R92.Readout.Readout

[Open `papers/return-2026-12-24/R92/Readout/Readout.lean`](../papers/return-2026-12-24/R92/Readout/Readout.lean) · 50 lines · [Study](../papers/return-2026-12-24/R92/Readout/README.md) · [Compiler report](../papers/return-2026-12-24/R92/Readout/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside92.Readout.bothSpeeds`](../papers/return-2026-12-24/R92/Readout/Readout.lean#L5) | — | — |
| [`Inside92.Readout.poles`](../papers/return-2026-12-24/R92/Readout/Readout.lean#L8) | — | — |
| [`Inside92.Readout.slowProbe`](../papers/return-2026-12-24/R92/Readout/Readout.lean#L11) | — | — |
| [`Inside92.Readout.transport`](../papers/return-2026-12-24/R92/Readout/Readout.lean#L16) | — | — |
| [`Inside92.Readout.redshift`](../papers/return-2026-12-24/R92/Readout/Readout.lean#L25) | — | — |
| [`Inside92.Readout.twoTests`](../papers/return-2026-12-24/R92/Readout/Readout.lean#L33) | — | — |

## R92.Rotor.Rotor

[Open `papers/return-2026-12-24/R92/Rotor/Rotor.lean`](../papers/return-2026-12-24/R92/Rotor/Rotor.lean) · 44 lines · [Study](../papers/return-2026-12-24/R92/Rotor/README.md) · [Compiler report](../papers/return-2026-12-24/R92/Rotor/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside92.Rotor.momentBound`](../papers/return-2026-12-24/R92/Rotor/Rotor.lean#L5) | — | — |
| [`Inside92.Rotor.visibility`](../papers/return-2026-12-24/R92/Rotor/Rotor.lean#L12) | — | — |
| [`Inside92.Rotor.actionCost`](../papers/return-2026-12-24/R92/Rotor/Rotor.lean#L23) | — | — |
| [`Inside92.Rotor.curvature`](../papers/return-2026-12-24/R92/Rotor/Rotor.lean#L29) | — | — |
| [`Inside92.Rotor.reciprocal`](../papers/return-2026-12-24/R92/Rotor/Rotor.lean#L33) | — | — |

## R92.Sound.Sound

[Open `papers/return-2026-12-24/R92/Sound/Sound.lean`](../papers/return-2026-12-24/R92/Sound/Sound.lean) · 77 lines · [Study](../papers/return-2026-12-24/R92/Sound/README.md) · [Compiler report](../papers/return-2026-12-24/R92/Sound/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside92.Sound.gap`](../papers/return-2026-12-24/R92/Sound/Sound.lean#L5) | — | — |
| [`Inside92.Sound.speedCap`](../papers/return-2026-12-24/R92/Sound/Sound.lean#L15) | — | — |
| [`Inside92.Sound.shearIdentity`](../papers/return-2026-12-24/R92/Sound/Sound.lean#L25) | — | — |
| [`Inside92.Sound.square`](../papers/return-2026-12-24/R92/Sound/Sound.lean#L41) | — | — |
| [`Inside92.Sound.between`](../papers/return-2026-12-24/R92/Sound/Sound.lean#L54) | — | — |
| [`Inside92.Sound.reconstruct`](../papers/return-2026-12-24/R92/Sound/Sound.lean#L64) | — | — |

## R92.Ward.Ward

[Open `papers/return-2026-12-24/R92/Ward/Ward.lean`](../papers/return-2026-12-24/R92/Ward/Ward.lean) · 59 lines · [Study](../papers/return-2026-12-24/R92/Ward/README.md) · [Compiler report](../papers/return-2026-12-24/R92/Ward/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside92.Ward.enthalpy`](../papers/return-2026-12-24/R92/Ward/Ward.lean#L6) | — | — |
| [`Inside92.Ward.current`](../papers/return-2026-12-24/R92/Ward/Ward.lean#L12) | — | — |
| [`Inside92.Ward.equalSpeeds`](../papers/return-2026-12-24/R92/Ward/Ward.lean#L19) | — | — |
| [`Inside92.Ward.clockSlip`](../papers/return-2026-12-24/R92/Ward/Ward.lean#L37) | — | — |
| [`Inside92.Ward.pressure`](../papers/return-2026-12-24/R92/Ward/Ward.lean#L45) | — | — |

## R93.Dilution.Dilution

[Open `papers/return-2026-12-24/R93/Dilution/Dilution.lean`](../papers/return-2026-12-24/R93/Dilution/Dilution.lean) · 70 lines · [Study](../papers/return-2026-12-24/R93/Dilution/README.md) · [Compiler report](../papers/return-2026-12-24/R93/Dilution/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO93.Dilution.compliance`](../papers/return-2026-12-24/R93/Dilution/Dilution.lean#L9) | — | — |
| [`BO93.Dilution.curvature`](../papers/return-2026-12-24/R93/Dilution/Dilution.lean#L14) | — | — |
| [`BO93.Dilution.noTilt`](../papers/return-2026-12-24/R93/Dilution/Dilution.lean#L19) | — | — |
| [`BO93.Dilution.chord`](../papers/return-2026-12-24/R93/Dilution/Dilution.lean#L25) | — | — |
| [`BO93.Dilution.noDilute`](../papers/return-2026-12-24/R93/Dilution/Dilution.lean#L40) | — | — |
| [`BO93.Dilution.noCost`](../papers/return-2026-12-24/R93/Dilution/Dilution.lean#L56) | Spatial stability condition with zero aligned and zero vacuum costs. The two midpoint inequalities are the only convexity inputs. | — |

## R93.Escape.Escape

[Open `papers/return-2026-12-24/R93/Escape/Escape.lean`](../papers/return-2026-12-24/R93/Escape/Escape.lean) · 108 lines · [Study](../papers/return-2026-12-24/R93/Escape/README.md) · [Compiler report](../papers/return-2026-12-24/R93/Escape/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO93.Escape.limits`](../papers/return-2026-12-24/R93/Escape/Escape.lean#L14) | — | — |
| [`BO93.Escape.recoil`](../papers/return-2026-12-24/R93/Escape/Escape.lean#L22) | — | — |
| [`BO93.Escape.mirror`](../papers/return-2026-12-24/R93/Escape/Escape.lean#L43) | — | — |
| [`BO93.Escape.midpoint`](../papers/return-2026-12-24/R93/Escape/Escape.lean#L60) | — | — |
| [`BO93.Escape.meanReal`](../papers/return-2026-12-24/R93/Escape/Escape.lean#L77) | — | — |
| [`BO93.Escape.meanComplex`](../papers/return-2026-12-24/R93/Escape/Escape.lean#L89) | — | — |

## R93.Inverse.Inverse

[Open `papers/return-2026-12-24/R93/Inverse/Inverse.lean`](../papers/return-2026-12-24/R93/Inverse/Inverse.lean) · 35 lines · [Study](../papers/return-2026-12-24/R93/README.md) · [Compiler report](../papers/return-2026-12-24/R93/Inverse/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO93.Inverse.line`](../papers/return-2026-12-24/R93/Inverse/Inverse.lean#L5) | — | — |
| [`BO93.Inverse.recover`](../papers/return-2026-12-24/R93/Inverse/Inverse.lean#L8) | — | — |
| [`BO93.Inverse.rescale`](../papers/return-2026-12-24/R93/Inverse/Inverse.lean#L25) | — | — |

## R93.Pair.Pair

[Open `papers/return-2026-12-24/R93/Pair/Pair.lean`](../papers/return-2026-12-24/R93/Pair/Pair.lean) · 76 lines · [Study](../papers/return-2026-12-24/R93/Pair/README.md) · [Compiler report](../papers/return-2026-12-24/R93/Pair/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO93.Pair.ground`](../papers/return-2026-12-24/R93/Pair/Pair.lean#L10) | — | — |
| [`BO93.Pair.pairGaps`](../papers/return-2026-12-24/R93/Pair/Pair.lean#L21) | — | — |
| [`BO93.Pair.detChannel`](../papers/return-2026-12-24/R93/Pair/Pair.lean#L31) | — | — |
| [`BO93.Pair.traceChannel`](../papers/return-2026-12-24/R93/Pair/Pair.lean#L36) | — | — |
| [`BO93.Pair.discriminate`](../papers/return-2026-12-24/R93/Pair/Pair.lean#L50) | — | — |

## R93.Pressure.Pressure

[Open `papers/return-2026-12-24/R93/Pressure/Pressure.lean`](../papers/return-2026-12-24/R93/Pressure/Pressure.lean) · 67 lines · [Study](../papers/return-2026-12-24/R93/Pressure/README.md) · [Compiler report](../papers/return-2026-12-24/R93/Pressure/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO93.Pressure.separate`](../papers/return-2026-12-24/R93/Pressure/Pressure.lean#L6) | — | — |
| [`BO93.Pressure.exchange`](../papers/return-2026-12-24/R93/Pressure/Pressure.lean#L16) | — | — |
| [`BO93.Pressure.chain`](../papers/return-2026-12-24/R93/Pressure/Pressure.lean#L31) | — | — |
| [`BO93.Pressure.focus`](../papers/return-2026-12-24/R93/Pressure/Pressure.lean#L41) | — | — |
| [`BO93.Pressure.parcel`](../papers/return-2026-12-24/R93/Pressure/Pressure.lean#L49) | — | — |

## R93.Tagged.Tagged

[Open `papers/return-2026-12-24/R93/Tagged/Tagged.lean`](../papers/return-2026-12-24/R93/Tagged/Tagged.lean) · 68 lines · [Study](../papers/return-2026-12-24/R93/README.md) · [Compiler report](../papers/return-2026-12-24/R93/Tagged/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO93.Tagged.enclose`](../papers/return-2026-12-24/R93/Tagged/Tagged.lean#L25) | — | — |
| [`BO93.Tagged.test`](../papers/return-2026-12-24/R93/Tagged/Tagged.lean#L41) | — | — |

## R94.Band.Band

[Open `papers/return-2026-12-24/R94/Band/Band.lean`](../papers/return-2026-12-24/R94/Band/Band.lean) · 52 lines · [Study](../papers/return-2026-12-24/R94/README.md) · [Compiler report](../papers/return-2026-12-24/R94/Band/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO94.Band.inside`](../papers/return-2026-12-24/R94/Band/Band.lean#L9) | — | — |
| [`BO94.Band.minimum`](../papers/return-2026-12-24/R94/Band/Band.lean#L27) | — | — |
| [`BO94.Band.allowance`](../papers/return-2026-12-24/R94/Band/Band.lean#L34) | — | — |

## R94.Blank.Blank

[Open `papers/return-2026-12-24/R94/Blank/Blank.lean`](../papers/return-2026-12-24/R94/Blank/Blank.lean) · 71 lines · [Study](../papers/return-2026-12-24/R94/Blank/README.md) · [Compiler report](../papers/return-2026-12-24/R94/Blank/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO94.Blank.uniform`](../papers/return-2026-12-24/R94/Blank/Blank.lean#L13) | — | — |
| [`BO94.Blank.matchLevel`](../papers/return-2026-12-24/R94/Blank/Blank.lean#L20) | — | — |
| [`BO94.Blank.mixed`](../papers/return-2026-12-24/R94/Blank/Blank.lean#L28) | — | — |
| [`BO94.Blank.flip`](../papers/return-2026-12-24/R94/Blank/Blank.lean#L50) | — | — |
| [`BO94.Blank.strict`](../papers/return-2026-12-24/R94/Blank/Blank.lean#L56) | — | — |

## R94.Grid.Grid

[Open `papers/return-2026-12-24/R94/Grid/Grid.lean`](../papers/return-2026-12-24/R94/Grid/Grid.lean) · 64 lines · [Study](../papers/return-2026-12-24/R94/Grid/README.md) · [Compiler report](../papers/return-2026-12-24/R94/Grid/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO94.Grid.recover`](../papers/return-2026-12-24/R94/Grid/Grid.lean#L7) | — | — |

## R94.History.History

[Open `papers/return-2026-12-24/R94/History/History.lean`](../papers/return-2026-12-24/R94/History/History.lean) · 52 lines · [Study](../papers/return-2026-12-24/R94/History/README.md) · [Compiler report](../papers/return-2026-12-24/R94/History/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO94.History.pressure`](../papers/return-2026-12-24/R94/History/History.lean#L7) | — | — |
| [`BO94.History.transport`](../papers/return-2026-12-24/R94/History/History.lean#L13) | — | — |
| [`BO94.History.bound`](../papers/return-2026-12-24/R94/History/History.lean#L27) | — | — |
| [`BO94.History.constantWork`](../papers/return-2026-12-24/R94/History/History.lean#L42) | — | — |

## R94.Kinetic.Kinetic

[Open `papers/return-2026-12-24/R94/Kinetic/Kinetic.lean`](../papers/return-2026-12-24/R94/Kinetic/Kinetic.lean) · 73 lines · [Study](../papers/return-2026-12-24/R94/Kinetic/README.md) · [Compiler report](../papers/return-2026-12-24/R94/Kinetic/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO94.Kinetic.event`](../papers/return-2026-12-24/R94/Kinetic/Kinetic.lean#L9) | — | — |
| [`BO94.Kinetic.chord`](../papers/return-2026-12-24/R94/Kinetic/Kinetic.lean#L15) | — | — |
| [`BO94.Kinetic.tangent`](../papers/return-2026-12-24/R94/Kinetic/Kinetic.lean#L28) | — | — |
| [`BO94.Kinetic.enclosure`](../papers/return-2026-12-24/R94/Kinetic/Kinetic.lean#L41) | — | — |

## R94.Stress.Stress

[Open `papers/return-2026-12-24/R94/Stress/Stress.lean`](../papers/return-2026-12-24/R94/Stress/Stress.lean) · 34 lines · [Study](../papers/return-2026-12-24/R94/Stress/README.md) · [Compiler report](../papers/return-2026-12-24/R94/Stress/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO94.Stress.area`](../papers/return-2026-12-24/R94/Stress/Stress.lean#L6) | — | — |
| [`BO94.Stress.stress`](../papers/return-2026-12-24/R94/Stress/Stress.lean#L9) | — | — |
| [`BO94.Stress.distinguish`](../papers/return-2026-12-24/R94/Stress/Stress.lean#L25) | — | — |

## R94.Witness.Witness

[Open `papers/return-2026-12-24/R94/Witness/Witness.lean`](../papers/return-2026-12-24/R94/Witness/Witness.lean) · 70 lines · [Study](../papers/return-2026-12-24/R94/Witness/README.md) · [Compiler report](../papers/return-2026-12-24/R94/Witness/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO94.Witness.inside`](../papers/return-2026-12-24/R94/Witness/Witness.lean#L11) | — | — |
| [`BO94.Witness.indistinguishable`](../papers/return-2026-12-24/R94/Witness/Witness.lean#L30) | — | — |
| [`BO94.Witness.separated`](../papers/return-2026-12-24/R94/Witness/Witness.lean#L36) | — | — |
| [`BO94.Witness.histories`](../papers/return-2026-12-24/R94/Witness/Witness.lean#L45) | — | — |
| [`BO94.Witness.twoEvents`](../papers/return-2026-12-24/R94/Witness/Witness.lean#L51) | — | — |

## R95.Bridge.Bridge

[Open `papers/return-2026-12-24/R95/Bridge/Bridge.lean`](../papers/return-2026-12-24/R95/Bridge/Bridge.lean) · 51 lines · [Study](../papers/return-2026-12-24/R95/Bridge/README.md) · [Compiler report](../papers/return-2026-12-24/R95/Bridge/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO95.Bridge.speed`](../papers/return-2026-12-24/R95/Bridge/Bridge.lean#L4) | — | — |
| [`BO95.Bridge.reconstruct`](../papers/return-2026-12-24/R95/Bridge/Bridge.lean#L15) | — | — |
| [`BO95.Bridge.ratio`](../papers/return-2026-12-24/R95/Bridge/Bridge.lean#L27) | — | — |
| [`BO95.Bridge.fromPair`](../papers/return-2026-12-24/R95/Bridge/Bridge.lean#L36) | — | — |

## R95.Power.Power

[Open `papers/return-2026-12-24/R95/Power/Power.lean`](../papers/return-2026-12-24/R95/Power/Power.lean) · 53 lines · [Study](../papers/return-2026-12-24/R95/Power/README.md) · [Compiler report](../papers/return-2026-12-24/R95/Power/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO95.Power.cancel`](../papers/return-2026-12-24/R95/Power/Power.lean#L12) | — | — |
| [`BO95.Power.indistinguishable`](../papers/return-2026-12-24/R95/Power/Power.lean#L18) | — | — |
| [`BO95.Power.transverse`](../papers/return-2026-12-24/R95/Power/Power.lean#L27) | Trace subtraction on the transverse two-plane. | — |
| [`BO95.Power.split`](../papers/return-2026-12-24/R95/Power/Power.lean#L32) | An azimuthal denominator identity, g=u+v. | — |
| [`BO95.Power.det`](../papers/return-2026-12-24/R95/Power/Power.lean#L38) | Directional determinant identity before azimuthal integration. | — |

## R95.Probes.Probes

[Open `papers/return-2026-12-24/R95/Probes/Probes.lean`](../papers/return-2026-12-24/R95/Probes/Probes.lean) · 48 lines · [Study](../papers/return-2026-12-24/R95/Probes/README.md) · [Compiler report](../papers/return-2026-12-24/R95/Probes/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO95.Finite.reduce`](../papers/return-2026-12-24/R95/Probes/Probes.lean#L13) | — | — |
| [`BO95.Finite.identified`](../papers/return-2026-12-24/R95/Probes/Probes.lean#L19) | — | — |
| [`BO95.Finite.rectangle`](../papers/return-2026-12-24/R95/Probes/Probes.lean#L26) | — | — |
| [`BO95.Finite.readout`](../papers/return-2026-12-24/R95/Probes/Probes.lean#L33) | — | — |

## R95.Ring.Ring

[Open `papers/return-2026-12-24/R95/Ring/Ring.lean`](../papers/return-2026-12-24/R95/Ring/Ring.lean) · 91 lines · [Study](../papers/return-2026-12-24/R95/Ring/README.md) · [Compiler report](../papers/return-2026-12-24/R95/Ring/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO95.Ring.eleven`](../papers/return-2026-12-24/R95/Ring/Ring.lean#L5) | — | — |
| [`BO95.Ring.reduced`](../papers/return-2026-12-24/R95/Ring/Ring.lean#L19) | — | — |
| [`BO95.Ring.endpoint`](../papers/return-2026-12-24/R95/Ring/Ring.lean#L33) | — | — |
| [`BO95.Ring.conserve`](../papers/return-2026-12-24/R95/Ring/Ring.lean#L38) | — | — |
| [`BO95.Ring.octagon`](../papers/return-2026-12-24/R95/Ring/Ring.lean#L46) | — | — |
| [`BO95.Ring.samePoles`](../papers/return-2026-12-24/R95/Ring/Ring.lean#L54) | — | — |
| [`BO95.Ring.photon`](../papers/return-2026-12-24/R95/Ring/Ring.lean#L60) | — | — |
| [`BO95.Ring.residue`](../papers/return-2026-12-24/R95/Ring/Ring.lean#L68) | — | — |
| [`BO95.Ring.noCancel`](../papers/return-2026-12-24/R95/Ring/Ring.lean#L73) | — | — |

## R96.Compare.Compare

[Open `papers/return-2026-12-24/R96/Compare/Compare.lean`](../papers/return-2026-12-24/R96/Compare/Compare.lean) · 63 lines · [Study](../papers/return-2026-12-24/R96/Compare/README.md) · [Compiler report](../papers/return-2026-12-24/R96/Compare/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO96.Compare.diff`](../papers/return-2026-12-24/R96/Compare/Compare.lean#L7) | — | — |
| [`BO96.Compare.unchanged`](../papers/return-2026-12-24/R96/Compare/Compare.lean#L17) | — | — |
| [`BO96.Compare.rectangle`](../papers/return-2026-12-24/R96/Compare/Compare.lean#L35) | — | — |
| [`BO96.Compare.both`](../papers/return-2026-12-24/R96/Compare/Compare.lean#L42) | — | — |

## R96.Lines.Lines

[Open `papers/return-2026-12-24/R96/Lines/Lines.lean`](../papers/return-2026-12-24/R96/Lines/Lines.lean) · 45 lines · [Study](../papers/return-2026-12-24/R96/Lines/README.md) · [Compiler report](../papers/return-2026-12-24/R96/Lines/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO96.Lines.fraction`](../papers/return-2026-12-24/R96/Lines/Lines.lean#L5) | Recover a fraction z at a fixed speed from the two extracted coefficients. | — |
| [`BO96.Lines.photon`](../papers/return-2026-12-24/R96/Lines/Lines.lean#L11) | Null condition on the other ray. S is the photon sum, q the recoil magnitude. | — |
| [`BO96.Lines.shell`](../papers/return-2026-12-24/R96/Lines/Lines.lean#L17) | — | — |
| [`BO96.Lines.pairedLines`](../papers/return-2026-12-24/R96/Lines/Lines.lean#L23) | — | — |
| [`BO96.Lines.discriminator`](../papers/return-2026-12-24/R96/Lines/Lines.lean#L32) | — | — |

## R96.Origin.Origin

[Open `papers/return-2026-12-24/R96/Origin/Origin.lean`](../papers/return-2026-12-24/R96/Origin/Origin.lean) · 83 lines · [Study](../papers/return-2026-12-24/R96/Origin/README.md) · [Compiler report](../papers/return-2026-12-24/R96/Origin/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO96.Origin.cyclic`](../papers/return-2026-12-24/R96/Origin/Origin.lean#L11) | — | — |
| [`BO96.Origin.uniform`](../papers/return-2026-12-24/R96/Origin/Origin.lean#L25) | — | — |
| [`BO96.Origin.unique`](../papers/return-2026-12-24/R96/Origin/Origin.lean#L55) | — | — |
| [`BO96.Origin.calibrate`](../papers/return-2026-12-24/R96/Origin/Origin.lean#L71) | — | — |

## R96.Rank.Rank

[Open `papers/return-2026-12-24/R96/Rank/Rank.lean`](../papers/return-2026-12-24/R96/Rank/Rank.lean) · 84 lines · [Study](../papers/return-2026-12-24/R96/README.md) · [Compiler report](../papers/return-2026-12-24/R96/Rank/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO96.Rank.interpolate`](../papers/return-2026-12-24/R96/Rank/Rank.lean#L5) | — | — |
| [`BO96.Rank.daughter`](../papers/return-2026-12-24/R96/Rank/Rank.lean#L19) | — | — |
| [`BO96.Rank.peak`](../papers/return-2026-12-24/R96/Rank/Rank.lean#L36) | — | — |
| [`BO96.Rank.bits`](../papers/return-2026-12-24/R96/Rank/Rank.lean#L49) | — | — |
| [`BO96.Rank.nuisance`](../papers/return-2026-12-24/R96/Rank/Rank.lean#L60) | — | — |
| [`BO96.Rank.stencilFactor`](../papers/return-2026-12-24/R96/Rank/Rank.lean#L66) | — | — |
| [`BO96.Rank.cost`](../papers/return-2026-12-24/R96/Rank/Rank.lean#L72) | — | — |

## R97.Bank.Bank

[Open `papers/return-2026-12-24/R97/Bank/Bank.lean`](../papers/return-2026-12-24/R97/Bank/Bank.lean) · 59 lines · [Study](../papers/return-2026-12-24/R97/Bank/README.md) · [Compiler report](../papers/return-2026-12-24/R97/Bank/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO97.Bank.split`](../papers/return-2026-12-24/R97/Bank/Bank.lean#L8) | — | — |
| [`BO97.Bank.complexBank`](../papers/return-2026-12-24/R97/Bank/Bank.lean#L13) | — | — |
| [`BO97.Bank.trade`](../papers/return-2026-12-24/R97/Bank/Bank.lean#L18) | — | — |
| [`BO97.Bank.fraction`](../papers/return-2026-12-24/R97/Bank/Bank.lean#L24) | — | — |
| [`BO97.Bank.bias`](../papers/return-2026-12-24/R97/Bank/Bank.lean#L34) | — | — |
| [`BO97.Bank.fixed`](../papers/return-2026-12-24/R97/Bank/Bank.lean#L37) | — | — |
| [`BO97.Bank.branchZero`](../papers/return-2026-12-24/R97/Bank/Bank.lean#L43) | — | — |
| [`BO97.Bank.gainCancel`](../papers/return-2026-12-24/R97/Bank/Bank.lean#L46) | — | — |

## R97.Gains.Gains

[Open `papers/return-2026-12-24/R97/Gains/Gains.lean`](../papers/return-2026-12-24/R97/Gains/Gains.lean) · 39 lines · [Study](../papers/return-2026-12-24/R97/Gains/README.md) · [Compiler report](../papers/return-2026-12-24/R97/Gains/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO97.Gains.reconstruct`](../papers/return-2026-12-24/R97/Gains/Gains.lean#L7) | — | — |
| [`BO97.Gains.margin`](../papers/return-2026-12-24/R97/Gains/Gains.lean#L15) | — | — |
| [`BO97.Gains.distinct`](../papers/return-2026-12-24/R97/Gains/Gains.lean#L20) | — | — |
| [`BO97.Gains.separate`](../papers/return-2026-12-24/R97/Gains/Gains.lean#L26) | — | — |
| [`BO97.Gains.scale`](../papers/return-2026-12-24/R97/Gains/Gains.lean#L31) | — | — |

## R97.Label.Label

[Open `papers/return-2026-12-24/R97/Label/Label.lean`](../papers/return-2026-12-24/R97/Label/Label.lean) · 59 lines · [Study](../papers/return-2026-12-24/R97/Label/README.md) · [Compiler report](../papers/return-2026-12-24/R97/Label/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO97.Label.oddWeight`](../papers/return-2026-12-24/R97/Label/Label.lean#L7) | — | — |
| [`BO97.Label.complexWeight`](../papers/return-2026-12-24/R97/Label/Label.lean#L10) | — | — |
| [`BO97.Label.mixture`](../papers/return-2026-12-24/R97/Label/Label.lean#L14) | The tag contribution for any mixture with fixed conditional weight. | — |
| [`BO97.Label.eliminate`](../papers/return-2026-12-24/R97/Label/Label.lean#L25) | — | — |
| [`BO97.Label.insideOutside`](../papers/return-2026-12-24/R97/Label/Label.lean#L34) | — | — |

## R97.Limit.Limit

[Open `papers/return-2026-12-24/R97/Limit/Limit.lean`](../papers/return-2026-12-24/R97/Limit/Limit.lean) · 60 lines · [Study](../papers/return-2026-12-24/R97/Limit/README.md) · [Compiler report](../papers/return-2026-12-24/R97/Limit/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO97.Limit.factor`](../papers/return-2026-12-24/R97/Limit/Limit.lean#L6) | — | — |
| [`BO97.Limit.ready`](../papers/return-2026-12-24/R97/Limit/Limit.lean#L19) | — | — |
| [`BO97.Limit.response`](../papers/return-2026-12-24/R97/Limit/Limit.lean#L32) | — | — |
| [`BO97.Limit.noCommonZero`](../papers/return-2026-12-24/R97/Limit/Limit.lean#L38) | — | — |

## R97.Mask.Mask

[Open `papers/return-2026-12-24/R97/Mask/Mask.lean`](../papers/return-2026-12-24/R97/Mask/Mask.lean) · 54 lines · [Study](../papers/return-2026-12-24/R97/README.md) · [Compiler report](../papers/return-2026-12-24/R97/Mask/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO97.Mask.clear`](../papers/return-2026-12-24/R97/Mask/Mask.lean#L10) | — | — |
| [`BO97.Mask.three`](../papers/return-2026-12-24/R97/Mask/Mask.lean#L14) | — | — |
| [`BO97.Mask.recover`](../papers/return-2026-12-24/R97/Mask/Mask.lean#L23) | — | — |
| [`BO97.Mask.mask`](../papers/return-2026-12-24/R97/Mask/Mask.lean#L33) | — | — |
| [`BO97.Mask.shift`](../papers/return-2026-12-24/R97/Mask/Mask.lean#L36) | — | — |
| [`BO97.Mask.sign`](../papers/return-2026-12-24/R97/Mask/Mask.lean#L41) | — | — |

## R97.Still.Still

[Open `papers/return-2026-12-24/R97/Still/Still.lean`](../papers/return-2026-12-24/R97/Still/Still.lean) · 40 lines · [Study](../papers/return-2026-12-24/R97/Still/README.md) · [Compiler report](../papers/return-2026-12-24/R97/Still/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO97.Still.contrast`](../papers/return-2026-12-24/R97/Still/Still.lean#L5) | — | — |
| [`BO97.Still.width`](../papers/return-2026-12-24/R97/Still/Still.lean#L8) | — | — |
| [`BO97.Still.shape`](../papers/return-2026-12-24/R97/Still/Still.lean#L11) | — | — |
| [`BO97.Still.orderedRatios`](../papers/return-2026-12-24/R97/Still/Still.lean#L20) | — | — |
| [`BO97.Still.normalizedDrift`](../papers/return-2026-12-24/R97/Still/Still.lean#L28) | — | — |

## R97.Sweep.Sweep

[Open `papers/return-2026-12-24/R97/Sweep/Sweep.lean`](../papers/return-2026-12-24/R97/Sweep/Sweep.lean) · 45 lines · [Study](../papers/return-2026-12-24/R97/Sweep/README.md) · [Compiler report](../papers/return-2026-12-24/R97/Sweep/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO97.Sweep.defect`](../papers/return-2026-12-24/R97/Sweep/Sweep.lean#L6) | A,B,C are first divided differences. D,E and T are second and third. | — |
| [`BO97.Sweep.recursion`](../papers/return-2026-12-24/R97/Sweep/Sweep.lean#L12) | — | — |
| [`BO97.Sweep.rational`](../papers/return-2026-12-24/R97/Sweep/Sweep.lean#L21) | — | — |
| [`BO97.Sweep.shell`](../papers/return-2026-12-24/R97/Sweep/Sweep.lean#L31) | — | — |

## R98.Bridge.Bridge

[Open `papers/return-2026-12-24/R98/Bridge/Bridge.lean`](../papers/return-2026-12-24/R98/Bridge/Bridge.lean) · 62 lines · [Study](../papers/return-2026-12-24/R98/Bridge/README.md) · [Compiler report](../papers/return-2026-12-24/R98/Bridge/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO98.Bridge.two`](../papers/return-2026-12-24/R98/Bridge/Bridge.lean#L8) | — | — |
| [`BO98.Bridge.table`](../papers/return-2026-12-24/R98/Bridge/Bridge.lean#L19) | — | — |
| [`BO98.Bridge.incompatibility`](../papers/return-2026-12-24/R98/Bridge/Bridge.lean#L39) | — | — |

## R98.Certificate.Certificate

[Open `papers/return-2026-12-24/R98/Certificate/Certificate.lean`](../papers/return-2026-12-24/R98/Certificate/Certificate.lean) · 61 lines · [Study](../papers/return-2026-12-24/R98/Certificate/README.md) · [Compiler report](../papers/return-2026-12-24/R98/Certificate/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO98.Certificate.spanThree`](../papers/return-2026-12-24/R98/Certificate/Certificate.lean#L10) | — | — |
| [`BO98.Certificate.zeroDet`](../papers/return-2026-12-24/R98/Certificate/Certificate.lean#L20) | — | — |
| [`BO98.Certificate.gap`](../papers/return-2026-12-24/R98/Certificate/Certificate.lean#L28) | — | — |
| [`BO98.Certificate.verifiedBox`](../papers/return-2026-12-24/R98/Certificate/Certificate.lean#L32) | — | — |
| [`BO98.Certificate.reject`](../papers/return-2026-12-24/R98/Certificate/Certificate.lean#L50) | — | — |

## R98.Foundation.Foundation

[Open `papers/return-2026-12-24/R98/Foundation/Foundation.lean`](../papers/return-2026-12-24/R98/Foundation/Foundation.lean) · 57 lines · [Study](../papers/return-2026-12-24/R98/Foundation/README.md) · [Compiler report](../papers/return-2026-12-24/R98/Foundation/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO98.Foundation.measure`](../papers/return-2026-12-24/R98/Foundation/Foundation.lean#L12) | — | — |
| [`BO98.Foundation.zero`](../papers/return-2026-12-24/R98/Foundation/Foundation.lean#L20) | — | — |
| [`BO98.Foundation.compareOrders`](../papers/return-2026-12-24/R98/Foundation/Foundation.lean#L25) | — | — |
| [`BO98.Foundation.echo`](../papers/return-2026-12-24/R98/Foundation/Foundation.lean#L33) | — | — |
| [`BO98.Foundation.outcome`](../papers/return-2026-12-24/R98/Foundation/Foundation.lean#L37) | — | — |

## R98.Scale.Scale

[Open `papers/return-2026-12-24/R98/Scale/Scale.lean`](../papers/return-2026-12-24/R98/Scale/Scale.lean) · 48 lines · [Study](../papers/return-2026-12-24/R98/Scale/README.md) · [Compiler report](../papers/return-2026-12-24/R98/Scale/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO98.Scale.solve`](../papers/return-2026-12-24/R98/Scale/Scale.lean#L8) | No calibrated preparation or readout is used once H and the inserted tables are known. | — |
| [`BO98.Scale.stack`](../papers/return-2026-12-24/R98/Scale/Scale.lean#L11) | — | — |
| [`BO98.Scale.metric`](../papers/return-2026-12-24/R98/Scale/Scale.lean#L15) | — | — |
| [`BO98.Scale.dualScale`](../papers/return-2026-12-24/R98/Scale/Scale.lean#L21) | — | — |
| [`BO98.Scale.contrast`](../papers/return-2026-12-24/R98/Scale/Scale.lean#L32) | — | — |
| [`BO98.Scale.adder`](../papers/return-2026-12-24/R98/Scale/Scale.lean#L35) | — | — |

## R99.Capacity.Capacity

[Open `papers/return-2026-12-24/R99/Capacity/Capacity.lean`](../papers/return-2026-12-24/R99/Capacity/Capacity.lean) · 59 lines · [Study](../papers/return-2026-12-24/R99/Capacity/README.md) · [Compiler report](../papers/return-2026-12-24/R99/Capacity/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO99.Capacity.cut`](../papers/return-2026-12-24/R99/Capacity/Capacity.lean#L9) | — | — |
| [`BO99.Capacity.odd_limit`](../papers/return-2026-12-24/R99/Capacity/Capacity.lean#L20) | — | — |
| [`BO99.Capacity.lost_mass`](../papers/return-2026-12-24/R99/Capacity/Capacity.lean#L45) | — | — |

## R99.Minimum.Minimum

[Open `papers/return-2026-12-24/R99/Minimum/Minimum.lean`](../papers/return-2026-12-24/R99/Minimum/Minimum.lean) · 188 lines · [Study](../papers/return-2026-12-24/R99/Minimum/README.md) · [Compiler report](../papers/return-2026-12-24/R99/Minimum/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO99.Minimum.measured_gap`](../papers/return-2026-12-24/R99/Minimum/Minimum.lean#L19) | — | — |
| [`BO99.Minimum.positive`](../papers/return-2026-12-24/R99/Minimum/Minimum.lean#L64) | — | — |
| [`BO99.Minimum.rank_floor`](../papers/return-2026-12-24/R99/Minimum/Minimum.lean#L96) | — | — |
| [`BO99.Minimum.rules_out_five`](../papers/return-2026-12-24/R99/Minimum/Minimum.lean#L109) | — | — |
| [`BO99.Minimum.affine_limit`](../papers/return-2026-12-24/R99/Minimum/Minimum.lean#L116) | — | — |
| [`BO99.Minimum.augmented`](../papers/return-2026-12-24/R99/Minimum/Minimum.lean#L140) | — | — |
| [`BO99.Minimum.original_with_one_extra`](../papers/return-2026-12-24/R99/Minimum/Minimum.lean#L152) | — | — |

## R99.Pair.Pair

[Open `papers/return-2026-12-24/R99/Pair/Pair.lean`](../papers/return-2026-12-24/R99/Pair/Pair.lean) · 117 lines · [Study](../papers/return-2026-12-24/R99/Pair/README.md) · [Compiler report](../papers/return-2026-12-24/R99/Pair/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO99.Pair.trace_law`](../papers/return-2026-12-24/R99/Pair/Pair.lean#L19) | — | — |
| [`BO99.Pair.unitary_step`](../papers/return-2026-12-24/R99/Pair/Pair.lean#L23) | — | — |
| [`BO99.Pair.load`](../papers/return-2026-12-24/R99/Pair/Pair.lean#L29) | — | — |
| [`BO99.Pair.step_squared`](../papers/return-2026-12-24/R99/Pair/Pair.lean#L36) | — | — |
| [`BO99.Pair.phase_power`](../papers/return-2026-12-24/R99/Pair/Pair.lean#L41) | — | — |
| [`BO99.Pair.even_wait`](../papers/return-2026-12-24/R99/Pair/Pair.lean#L52) | — | — |
| [`BO99.Pair.read_branch`](../papers/return-2026-12-24/R99/Pair/Pair.lean#L56) | — | — |
| [`BO99.Pair.erase_or_keep`](../papers/return-2026-12-24/R99/Pair/Pair.lean#L64) | — | — |
| [`BO99.Pair.read_return`](../papers/return-2026-12-24/R99/Pair/Pair.lean#L74) | — | — |
| [`BO99.Pair.global_phase`](../papers/return-2026-12-24/R99/Pair/Pair.lean#L81) | — | — |
| [`BO99.Pair.extrapolate`](../papers/return-2026-12-24/R99/Pair/Pair.lean#L90) | — | — |
| [`BO99.Pair.whole_from_one`](../papers/return-2026-12-24/R99/Pair/Pair.lean#L94) | — | — |

## R99.Rare.Rare

[Open `papers/return-2026-12-24/R99/Rare/Rare.lean`](../papers/return-2026-12-24/R99/Rare/Rare.lean) · 54 lines · [Study](../papers/return-2026-12-24/R99/Rare/README.md) · [Compiler report](../papers/return-2026-12-24/R99/Rare/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO99.Rare.null_readout`](../papers/return-2026-12-24/R99/Rare/Rare.lean#L7) | — | — |
| [`BO99.Rare.conditional_limit`](../papers/return-2026-12-24/R99/Rare/Rare.lean#L15) | — | — |
| [`BO99.Rare.calibration`](../papers/return-2026-12-24/R99/Rare/Rare.lean#L40) | — | — |

## R100.Chance.Chance

[Open `papers/return-2026-12-24/R100/Chance/Chance.lean`](../papers/return-2026-12-24/R100/Chance/Chance.lean) · 73 lines · [Study](../papers/return-2026-12-24/R100/Chance/README.md) · [Compiler report](../papers/return-2026-12-24/R100/Chance/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO100.Chance.transfer`](../papers/return-2026-12-24/R100/Chance/Chance.lean#L10) | — | — |
| [`BO100.Chance.finite_path`](../papers/return-2026-12-24/R100/Chance/Chance.lean#L26) | — | — |
| [`BO100.Chance.return_range`](../papers/return-2026-12-24/R100/Chance/Chance.lean#L41) | — | — |
| [`BO100.Chance.on_web`](../papers/return-2026-12-24/R100/Chance/Chance.lean#L48) | — | — |
| [`BO100.Chance.certificate`](../papers/return-2026-12-24/R100/Chance/Chance.lean#L56) | — | — |

## R100.Cost.Cost

[Open `papers/return-2026-12-24/R100/Cost/Cost.lean`](../papers/return-2026-12-24/R100/Cost/Cost.lean) · 36 lines · [Study](../papers/return-2026-12-24/R100/Cost/README.md) · [Compiler report](../papers/return-2026-12-24/R100/Cost/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO100.Cost.connector`](../papers/return-2026-12-24/R100/Cost/Cost.lean#L6) | — | — |
| [`BO100.Cost.two_levels`](../papers/return-2026-12-24/R100/Cost/Cost.lean#L22) | — | — |
| [`BO100.Cost.three_levels`](../papers/return-2026-12-24/R100/Cost/Cost.lean#L29) | — | — |

## R100.Delay.Delay

[Open `papers/return-2026-12-24/R100/Delay/Delay.lean`](../papers/return-2026-12-24/R100/Delay/Delay.lean) · 100 lines · [Study](../papers/return-2026-12-24/R100/Delay/README.md) · [Compiler report](../papers/return-2026-12-24/R100/Delay/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO100.Delay.two_clues`](../papers/return-2026-12-24/R100/Delay/Delay.lean#L22) | — | — |
| [`BO100.Delay.dual_one`](../papers/return-2026-12-24/R100/Delay/Delay.lean#L27) | — | — |
| [`BO100.Delay.dual`](../papers/return-2026-12-24/R100/Delay/Delay.lean#L50) | — | — |
| [`BO100.Delay.before`](../papers/return-2026-12-24/R100/Delay/Delay.lean#L60) | — | — |
| [`BO100.Delay.attained`](../papers/return-2026-12-24/R100/Delay/Delay.lean#L76) | — | — |
| [`BO100.Delay.after`](../papers/return-2026-12-24/R100/Delay/Delay.lean#L79) | — | — |
| [`BO100.Delay.advantage`](../papers/return-2026-12-24/R100/Delay/Delay.lean#L83) | — | — |

## R100.Game.Game

[Open `papers/return-2026-12-24/R100/Game/Game.lean`](../papers/return-2026-12-24/R100/Game/Game.lean) · 40 lines · [Study](../papers/return-2026-12-24/R100/Game/README.md) · [Compiler report](../papers/return-2026-12-24/R100/Game/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO100.Game.projection`](../papers/return-2026-12-24/R100/Game/Game.lean#L7) | — | — |
| [`BO100.Game.fixed`](../papers/return-2026-12-24/R100/Game/Game.lean#L12) | — | — |
| [`BO100.Game.chosen`](../papers/return-2026-12-24/R100/Game/Game.lean#L22) | — | — |

## R100.Matching.Matching

[Open `papers/return-2026-12-24/R100/Matching/Matching.lean`](../papers/return-2026-12-24/R100/Matching/Matching.lean) · 30 lines · [Study](../papers/return-2026-12-24/R100/Matching/README.md) · [Compiler report](../papers/return-2026-12-24/R100/Matching/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO100.Matching.two_labels`](../papers/return-2026-12-24/R100/Matching/Matching.lean#L6) | — | — |
| [`BO100.Matching.safe`](../papers/return-2026-12-24/R100/Matching/Matching.lean#L12) | — | — |
| [`BO100.Matching.fair`](../papers/return-2026-12-24/R100/Matching/Matching.lean#L16) | — | — |

## R100.Reuse.Reuse

[Open `papers/return-2026-12-24/R100/Reuse/Reuse.lean`](../papers/return-2026-12-24/R100/Reuse/Reuse.lean) · 41 lines · [Study](../papers/return-2026-12-24/R100/Reuse/README.md) · [Compiler report](../papers/return-2026-12-24/R100/Reuse/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO100.Reuse.word`](../papers/return-2026-12-24/R100/Reuse/Reuse.lean#L7) | — | — |
| [`BO100.Reuse.robust`](../papers/return-2026-12-24/R100/Reuse/Reuse.lean#L13) | — | — |
| [`BO100.Reuse.score`](../papers/return-2026-12-24/R100/Reuse/Reuse.lean#L16) | — | — |
| [`BO100.Reuse.simulate`](../papers/return-2026-12-24/R100/Reuse/Reuse.lean#L20) | — | — |

## R100.Select.Select

[Open `papers/return-2026-12-24/R100/Select/Select.lean`](../papers/return-2026-12-24/R100/Select/Select.lean) · 65 lines · [Study](../papers/return-2026-12-24/R100/Select/README.md) · [Compiler report](../papers/return-2026-12-24/R100/Select/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO100.Select.condition`](../papers/return-2026-12-24/R100/Select/Select.lean#L8) | — | — |
| [`BO100.Select.reverse`](../papers/return-2026-12-24/R100/Select/Select.lean#L15) | — | — |
| [`BO100.Select.stretch`](../papers/return-2026-12-24/R100/Select/Select.lean#L25) | — | — |
| [`BO100.Select.deficit`](../papers/return-2026-12-24/R100/Select/Select.lean#L31) | — | — |
| [`BO100.Select.select`](../papers/return-2026-12-24/R100/Select/Select.lean#L36) | — | — |

## R101.Choice.Choice

[Open `papers/return-2026-12-24/R101/Choice/Choice.lean`](../papers/return-2026-12-24/R101/Choice/Choice.lean) · 52 lines · [Study](../papers/return-2026-12-24/R101/Choice/README.md) · [Compiler report](../papers/return-2026-12-24/R101/Choice/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO101.Choice.two_cuts`](../papers/return-2026-12-24/R101/Choice/Choice.lean#L12) | — | — |
| [`BO101.Choice.stops`](../papers/return-2026-12-24/R101/Choice/Choice.lean#L19) | — | — |
| [`BO101.Choice.precision`](../papers/return-2026-12-24/R101/Choice/Choice.lean#L29) | — | — |
| [`BO101.Choice.rival`](../papers/return-2026-12-24/R101/Choice/Choice.lean#L35) | — | — |
| [`BO101.Choice.clock`](../papers/return-2026-12-24/R101/Choice/Choice.lean#L39) | — | — |

## R101.Engine.Engine

[Open `papers/return-2026-12-24/R101/Engine/Engine.lean`](../papers/return-2026-12-24/R101/Engine/Engine.lean) · 43 lines · [Study](../papers/return-2026-12-24/R101/Engine/README.md) · [Compiler report](../papers/return-2026-12-24/R101/Engine/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO101.Engine.spectral`](../papers/return-2026-12-24/R101/Engine/Engine.lean#L7) | — | — |
| [`BO101.Engine.tight`](../papers/return-2026-12-24/R101/Engine/Engine.lean#L13) | — | — |
| [`BO101.Engine.spend`](../papers/return-2026-12-24/R101/Engine/Engine.lean#L21) | — | — |
| [`BO101.Engine.read`](../papers/return-2026-12-24/R101/Engine/Engine.lean#L24) | — | — |
| [`BO101.Engine.window`](../papers/return-2026-12-24/R101/Engine/Engine.lean#L27) | — | — |
| [`BO101.Engine.no_two_local`](../papers/return-2026-12-24/R101/Engine/Engine.lean#L31) | — | — |

## R101.Link.Link

[Open `papers/return-2026-12-24/R101/Link/Link.lean`](../papers/return-2026-12-24/R101/Link/Link.lean) · 40 lines · [Study](../papers/return-2026-12-24/R101/Link/README.md) · [Compiler report](../papers/return-2026-12-24/R101/Link/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO101.Link.variance`](../papers/return-2026-12-24/R101/Link/Link.lean#L10) | — | — |
| [`BO101.Link.choice_to_record`](../papers/return-2026-12-24/R101/Link/Link.lean#L24) | — | — |

## R101.Port.Port

[Open `papers/return-2026-12-24/R101/Port/Port.lean`](../papers/return-2026-12-24/R101/Port/Port.lean) · 92 lines · [Study](../papers/return-2026-12-24/R101/Port/README.md) · [Compiler report](../papers/return-2026-12-24/R101/Port/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO101.Port.geometric`](../papers/return-2026-12-24/R101/Port/Port.lean#L11) | — | — |
| [`BO101.Port.single`](../papers/return-2026-12-24/R101/Port/Port.lean#L24) | — | — |
| [`BO101.Port.persistent`](../papers/return-2026-12-24/R101/Port/Port.lean#L30) | — | — |
| [`BO101.Port.cut`](../papers/return-2026-12-24/R101/Port/Port.lean#L38) | — | — |
| [`BO101.Port.agreement`](../papers/return-2026-12-24/R101/Port/Port.lean#L55) | — | — |
| [`BO101.Port.scale`](../papers/return-2026-12-24/R101/Port/Port.lean#L67) | — | — |
| [`BO101.Port.tested`](../papers/return-2026-12-24/R101/Port/Port.lean#L74) | — | — |
