# What can a clock measure from inside?

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../papers/measure-2026-12-24/)

R41–R77. Local Lean statements on information, clocks, geometry and measuring a hidden interaction. Repeated source files retain their earlier entries. The index matches each new declaration to its saved compiler report. The studies distinguish formal implications, written arguments, calculations and proposed experiments.

[Reading order](../papers/measure-2026-12-24/README.md) · [Checks and limits](../papers/measure-2026-12-24/CHECKS.md) · [R77 overview](../papers/measure-2026-12-24/R77/README.md)

**169 new sources · 1,947 declarations**

The R numbers identify studies in reading order. R44 and R45 have no Lean files. Module headings include the source folder to distinguish independent builds. Each report records the axioms used when the study was compiled. Rebuilding this directory checks the reports against the source print lists without rerunning Lean.

| Module | Purpose | Named results |
| --- | --- | ---: |
| [R41.ClockMessage](#r41clockmessage) | When a clock score fixes which messages can get through | 4 |
| [R41.HiddenWidth](#r41hiddenwidth) | When a clock score fixes which messages can get through | 3 |
| [R42.Adaptive](#r42adaptive) | What a fresh experiment cannot tell you | 5 |
| [R42.Reuse](#r42reuse) | What a fresh experiment cannot tell you | 8 |
| [R42.Stops](#r42stops) | What a fresh experiment cannot tell you | 5 |
| [R42.Window](#r42window) | What a fresh experiment cannot tell you | 7 |
| [R43.Probe](#r43probe) | When two bits remember the hidden order | 13 |
| [R43.Timing](#r43timing) | When two bits remember the hidden order | 5 |
| [R46.Learner](#r46learner) | Bounded Observer · R46 | 11 |
| [R46.Recovery.Free](#r46recoveryfree) | How soon can a detector recover a damaged record? | 8 |
| [R47.Crossing.Passage](#r47crossingpassage) | Can a bounded instrument remember the expansion between two readings? | 14 |
| [R47.Reading](#r47reading) | Bounded Observer · R47 | 21 |
| [R48.Convex.Balance](#r48convexbalance) | What changes if the material can redistribute? | 11 |
| [R48.Pair](#r48pair) | One clock, three signals | 26 |
| [R49.Sound](#r49sound) | Which clock can an observer hear? | 15 |
| [R49.Wave.Transport](#r49wavetransport) | R49.Wave.Transport | 15 |
| [R50.Light.Light](#r50lightlight) | A light signal that gravity cannot decode | 11 |
| [R50.Receiver](#r50receiver) | Two readings from inside an expanding world | 13 |
| [R51.Capture](#r51capture) | R51 · Can a universe keep a record of itself? | 12 |
| [R51.Stream.Order](#r51streamorder) | One fixed line, two signs, no expansion schedule | 5 |
| [R52.Branch.Reader](#r52branchreader) | A finite quantum recorder on the expanding branch | 8 |
| [R52.Loops.Loop](#r52loopsloop) | When do the operations inside a recorder become visible? | 7 |
| [R52.Trace](#r52trace) | R52 · Can a quantum observer keep a record after the signal returns? | 11 |
| [R53.Field.Response](#r53fieldresponse) | The omitted spatial waves cancel the distant signal | 12 |
| [R53.Gate](#r53gate) | R53 · When the average tells a distant observer too much | 8 |
| [R53.Rigidity.Rigidity](#r53rigidityrigidity) | Can distant energy change a local clock? | 13 |
| [R54.Assembly](#r54assembly) | Where a measurement becomes a record | 11 |
| [R54.Bias.Balance](#r54biasbalance) | R54.Bias.Balance | 6 |
| [R54.Cone.Cone](#r54conecone) | The first event that can reveal a distributed phase | 23 |
| [R54.Price.Price](#r54priceprice) | How much must a sender leave in the field? | 16 |
| [R54.Replicas.Joint](#r54replicasjoint) | When one reader, every reader and a majority disagree | 10 |
| [R54.Replicas.Replicas](#r54replicasreplicas) | When one reader, every reader and a majority disagree | 12 |
| [R55.Causal.Signal](#r55causalsignal) | A fast, accurate handover can fail a locality test | 15 |
| [R55.Contact.Contact](#r55contactcontact) | How a finite packet can give its state to a waiting body | 10 |
| [R55.Guide.Ordered](#r55guideordered) | A recorder with no timed carrier exchanges | 6 |
| [R55.Load](#r55load) | Can a measuring device carry its own result home? | 11 |
| [R55.Stress.Trace](#r55stresstrace) | What a common moving load does to a clock | 6 |
| [R56.Branch](#r56branch) | Which clock can a distant experiment trust? | 11 |
| [R56.Field.Recoil](#r56fieldrecoil) | How much can the wave move the frame? | 5 |
| [R56.Selection.Pooling](#r56selectionpooling) | Can separated clocks select a law of expansion? | 6 |
| [R56.Selection.Selection](#r56selectionselection) | Can separated clocks select a law of expansion? | 10 |
| [R56.Shear.Local](#r56shearlocal) | What the expansion rate misses | 8 |
| [R56.Shear.Shear](#r56shearshear) | What the expansion rate misses | 11 |
| [R57.Isotropy.Isotropy](#r57isotropyisotropy) | A test for a changing expansion coefficient | 9 |
| [R57.Jets.Projection](#r57jetsprojection) | R57.Jets.Projection | 18 |
| [R57.Receiver](#r57receiver) | What changes when the observer can fall with the experiment? | 6 |
| [R58.Reach.Length](#r58reachlength) | The record survives. Can the observer still read it? | 6 |
| [R58.Retention.Retention](#r58retentionretention) | A sign that persists from the first crossing | 9 |
| [R58.Use.Use](#r58useuse) | Can the stored sign do work later? | 6 |
| [R59.Cost.Cost](#r59costcost) | What does one binary read cost? | 6 |
| [R59.Limit.Limit](#r59limitlimit) | One reliable reading and a whole reliable field have different costs | 4 |
| [R59.Recoil.Edge](#r59recoiledge) | The same momentum change can cost little energy and a long wait | 4 |
| [R59.Signal.Signal](#r59signalsignal) | Checking the signal, switch and noise | 8 |
| [R60.Collect.Collect](#r60collectcollect) | One receiver, two arrivals | 3 |
| [R60.Constraint.Constraint](#r60constraintconstraint) | What geometry could carry the outgoing pulse? | 5 |
| [R60.Reserve.Reserve](#r60reservereserve) | A wave that gravity cannot identify on one slice | 7 |
| [R60.Switch.Switch](#r60switchswitch) | What the edge of the switch costs | 21 |
| [R61.Aperture.Aperture](#r61apertureaperture) | R61.Aperture.Aperture | 12 |
| [R61.Curvature.Curvature](#r61curvaturecurvature) | R61.Curvature.Curvature | 9 |
| [R61.Exchange.Exchange](#r61exchangeexchange) | When must the fields that operate the switch react? | 12 |
| [R61.Quantum.Quantum](#r61quantumquantum) | Is a full battery enough to read the sign? | 6 |
| [R61.Unmask.Unmask](#r61unmaskunmask) | Gravity distinguishes the two preparations at the first time derivative | 6 |
| [R62.Launch.Launch](#r62launchlaunch) | R62.Launch.Launch | 7 |
| [R62.Median.Interval](#r62medianinterval) | The two extreme numbers give the hidden curvature | 4 |
| [R62.Median.Median](#r62medianmedian) | The two extreme numbers give the hidden curvature | 8 |
| [R62.Meter.Meter](#r62metermeter) | A finite measurement of the recovered curvature | 7 |
| [R62.Pairs.Pairs](#r62pairspairs) | Counting in pairs recovers the curvature of the controls | 10 |
| [R62.Rank.Rank](#r62rankrank) | When spacetime curvature reveals the geometry of four fields | 6 |
| [R62.Rival.Rival](#r62rivalrival) | Can an unmarked experiment determine the curvature of its controls? | 7 |
| [R63.Cost.Cost](#r63costcost) | How much clock does a fourth-order signal need? | 6 |
| [R63.Echo.Echo](#r63echoecho) | Return the quantum stretch mode and keep the signal | 7 |
| [R63.Memory.Memory](#r63memorymemory) | A gravitating three-state memory can read a sign of curvature | 11 |
| [R63.Sampling.Sampling](#r63samplingsampling) | The gravitating clocks can measure their own correction | 8 |
| [R63.Subtract.Subtract](#r63subtractsubtract) | How much of gravity belongs to the reader? | 5 |
| [R63.Velocity.Velocity](#r63velocityvelocity) | The same spacetime can hide opposite signs of target curvature | 10 |
| [R64.Clock.Clock](#r64clockclock) | Use the volume as a clock | 8 |
| [R64.Cycle.Cycle](#r64cyclecycle) | R64.Cycle.Cycle | 10 |
| [R64.Leakage.Leakage](#r64leakageleakage) | What still escapes the memory? | 5 |
| [R64.Sound.Sound](#r64soundsound) | Which materials can carry this motion? | 5 |
| [R64.Transfer.Transfer](#r64transfertransfer) | What else moves when one stretch returns? | 7 |
| [R65.Charge.Charge](#r65chargecharge) | Three possible readings from all the waves | 7 |
| [R65.Coupled.Coupled](#r65coupledcoupled) | A memory with waves in the same energy constraint | 8 |
| [R65.History.History](#r65historyhistory) | When the final fluctuations determine an entire history | 10 |
| [R65.Weak.Weak](#r65weakweak) | A weaker drive can still write the three labels | 8 |
| [R66.Array.Array](#r66arrayarray) | How much can one receiver learn from a finite array? | 6 |
| [R66.Causal.Causal](#r66causalcausal) | What fits in the backward cone of one observer? | 13 |
| [R66.Constraint.Constraint](#r66constraintconstraint) | A local pressure test and a clock-triggered comparison | 12 |
| [R66.Medium.Medium](#r66mediummedium) | What changes if the observer can read a field? | 14 |
| [R66.Patch.Patch](#r66patchpatch) | One receiving site inside a gravitating array | 6 |
| [R66.Return.Return](#r66returnreturn) | Does a local reading force the hyperbolic law? | 11 |
| [R67.Inside-ChargeTransfer.Transfer](#r67inside-chargetransfertransfer) | The charge can move | 4 |
| [R67.Inside-Recoil.Angles.Angles](#r67inside-recoilanglesangles) | Two angular currents and nine quantum records | 9 |
| [R67.Inside-Recoil.Exposure.Exposure](#r67inside-recoilexposureexposure) | When the detector hides the answer | 3 |
| [R67.Inside-Recoil.Gravity.Gravity](#r67inside-recoilgravitygravity) | The receiver that pushes back | 13 |
| [R67.Inside-Recoil.Mix.Mix](#r67inside-recoilmixmix) | An angular shift with equal gravitational backreaction | 13 |
| [R67.Inside-Recoil.Radiation.Radiation](#r67inside-recoilradiationradiation) | When can the meter stop sending its answer into waves? | 10 |
| [R67.Inside-Recoil.Ratio.Ratio](#r67inside-recoilratioratio) | Recovering the geometry from phases | 9 |
| [R67.Inside-Recoil.Volume.Volume](#r67inside-recoilvolumevolume) | Give the clock a finite preparation | 6 |
| [R68.Ages.Ages](#r68agesages) | Which observation actually measures the journey? | 6 |
| [R68.Flight.Flight](#r68flightflight) | Recovering the age signal from a finite launch packet | 6 |
| [R68.Front.Front](#r68frontfront) | One moving reader starts and collects 8,192 clocks | 9 |
| [R68.Horizon.Horizon](#r68horizonhorizon) | Can one reader reach the whole experiment before its clock stops? | 13 |
| [R68.Lapse.Lapse](#r68lapselapse) | Can neighboring clocks choose their own order? | 16 |
| [R68.Meeting.Meeting](#r68meetingmeeting) | Two clocks, one source of gravity, no distant switch | 6 |
| [R68.Record.Record](#r68recordrecord) | The cost of copying a shared phase | 9 |
| [R68.Return.Return](#r68returnreturn) | The last possible reunion | 9 |
| [R68.Shell.Shell](#r68shellshell) | An energy-conserving contact and the question it cannot answer | 6 |
| [R68.Tensor.Tensor](#r68tensortensor) | When does geometry remember a journey? | 8 |
| [R69.Contact.Contact](#r69contactcontact) | A readout that stays switched on | 7 |
| [R69.Counter.Counter](#r69countercounter) | How a clock can count its own reunions | 12 |
| [R69.Keep.Keep](#r69keepkeep) | A record that survives the last encounter | 10 |
| [R69.Lattice.Lattice](#r69latticelattice) | Can the clocks tell which meeting this is? | 12 |
| [R69.Spectrum.Spectrum](#r69spectrumspectrum) | How much of a clock must the reader supply? | 15 |
| [R69.Stress.Stress](#r69stressstress) | How much can the encounter change its own spacetime? | 10 |
| [R70.Clock.Clock](#r70clockclock) | How much of a closed world can one clock see? | 12 |
| [R70.Front.Front](#r70frontfront) | Can the clocks themselves have a strict signal front? | 14 |
| [R70.Letters.Letters](#r70lettersletters) | When many signs carry one letter | 13 |
| [R70.Light.Light](#r70lightlight) | Light can write a bit that the metric cannot see | 18 |
| [R70.Quantum.Quantum](#r70quantumquantum) | What does an almost perfect bit cost? | 12 |
| [R70.Residue.Residue](#r70residueresidue) | What must travel back after reading a shared clock? | 16 |
| [R70.Twin.Twin](#r70twintwin) | Two spacetimes, one station and a way to tell them apart | 10 |
| [R70.Wave.Wave](#r70wavewave) | A pulse, a material clock and the geometry they produce | 9 |
| [R70.Window.Window](#r70windowwindow) | A spatial average from one observer’s history | 11 |
| [R71.Budget.Budget](#r71budgetbudget) | A detector can balance on average and still overdraw its energy supply | 16 |
| [R71.Control.Control](#r71controlcontrol) | When can a clock tell geometry from matter? | 24 |
| [R71.Inverse.Inverse](#r71inverseinverse) | Can a bounded response recover an unknown geometry? | 33 |
| [R71.Rigidity.Rigidity](#r71rigidityrigidity) | When a single comparison fixes an entire curvature profile | 7 |
| [R71.Signal.Signal](#r71signalsignal) | A quantum memory that pays for its own response | 15 |
| [R71.Source.Source](#r71sourcesource) | Can a clock measure the curvature of a source? | 18 |
| [R72.Cone.Cone](#r72conecone) | What reaches one observer first? | 14 |
| [R72.Launch.Launch](#r72launchlaunch) | A source on the far side of the ring | 19 |
| [R72.Limit.Limit](#r72limitlimit) | What survives a change of the grid? | 12 |
| [R72.Read.Read](#r72readread) | The memory needs a partner for every charge it reads | 16 |
| [R72.Ruler.Ruler](#r72rulerruler) | How a clock can calibrate an unknown field ruler | 33 |
| [R72.Station.Station](#r72stationstation) | When an accumulated reading loses the signal | 12 |
| [R73.Audit.Audit](#r73auditaudit) | Axiom report for the public declarations | 22 |
| [R73.Bridge.Bridge](#r73bridgebridge) | From the local rule to a smooth arriving wave | 8 |
| [R73.Clock.Clock](#r73clockclock) | A receiver that runs on its own clocks | 16 |
| [R73.Diamond.Diamond](#r73diamonddiamond) | Which distance lets the two routes agree? | 7 |
| [R73.Ray.Ray](#r73rayray) | Reading a turn in a universe that gravitates locally | 24 |
| [R73.Record.Record](#r73recordrecord) | A clock pays for a record that gravity can reveal | 19 |
| [R74.Action.Action](#r74actionaction) | One local action for a wave, a clock and a compensated record | 26 |
| [R74.Experiment.Experiment](#r74experimentexperiment) | What can the reader do to a passing record? | 11 |
| [R74.Meter.Meter](#r74metermeter) | The cost of reading a small gravitational difference | 24 |
| [R74.Sharp.Sharp](#r74sharpsharp) | When local gravity forces a reference clock | 19 |
| [R74.Walk.Walk](#r74walkwalk) | A wave, a record and an autonomous moving clock | 13 |
| [R74.Wire.Wire](#r74wirewire) | Which side of a measurement can send information? | 16 |
| [R75.Barrier.Barrier](#r75barrierbarrier) | Can a fluctuating geometry pay for a moving clock? | 19 |
| [R75.Feedback.Feedback](#r75feedbackfeedback) | Why a reliable clock can miss perfect arrival | 10 |
| [R75.Geometry.Geometry](#r75geometrygeometry) | When the clock changes the scale | 8 |
| [R75.Noise.Noise](#r75noisenoise) | How much of a fluctuating geometry must the observer remember? | 23 |
| [R75.Orientation.Orientation](#r75orientationorientation) | Which way does the price point? | 12 |
| [R75.Resolution.Resolution](#r75resolutionresolution) | What changes when the observer uses a finer clock? | 32 |
| [R75.Streams.Streams](#r75streamsstreams) | Pay for the noise before the first tick | 11 |
| [R76.Bridge.Bridge](#r76bridgebridge) | The second probe and the original bounded addition law | 10 |
| [R76.Contact.Contact](#r76contactcontact) | What if a rejected wave can try again? | 15 |
| [R76.Flat.Flat](#r76flatflat) | Can the clock remember which way it went? | 19 |
| [R76.Meter.Meter](#r76metermeter) | Can the clock pay for a measurement of its own motion? | 11 |
| [R76.Pair.Pair](#r76pairpair) | Two probes, one clock and a test at any time | 14 |
| [R76.Relay.Relay](#r76relayrelay) | Two extra states reproduce the phase law | 7 |
| [R76.Selection.Selection](#r76selectionselection) | What fixes the strength of the phase response? | 22 |
| [R76.Symmetry.Symmetry](#r76symmetrysymmetry) | Who supplies the sign of a clock tick? | 23 |
| [R77.Covariance.Covariance](#r77covariancecovariance) | What survives when the observer hides a level? | 20 |
| [R77.Frequency.Frequency](#r77frequencyfrequency) | What a static boundary forgets | 12 |
| [R77.Gauge.Gauge](#r77gaugegauge) | Which parts of a signed clock response are observable? | 28 |
| [R77.Inverse.Inverse](#r77inverseinverse) | How many frequencies reveal the phase gain? | 11 |
| [R77.Port.Port](#r77portport) | Separating probe strength from phase gain | 15 |
| [R77.Refinement.Refinement](#r77refinementrefinement) | The same feedback rule changes the clock when a step is resolved | 12 |
| [R77.Residence.Residence](#r77residenceresidence) | A clock can leave a large spin record while barely changing its completion rate | 22 |

## R41.ClockMessage

[Open `papers/measure-2026-12-24/R41/ClockMessage.lean`](../papers/measure-2026-12-24/R41/ClockMessage.lean) · 41 lines · [Study](../papers/measure-2026-12-24/R41/README.md) · [Compiler report](../papers/measure-2026-12-24/R41/ClockMessage-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ClockMessage.complete`](../papers/measure-2026-12-24/R41/ClockMessage.lean#L30) | — | — |
| [`ClockMessage.checked`](../papers/measure-2026-12-24/R41/ClockMessage.lean#L32) | — | — |
| [`ClockMessage.full`](../papers/measure-2026-12-24/R41/ClockMessage.lean#L35) | — | — |
| [`ClockMessage.pair`](../papers/measure-2026-12-24/R41/ClockMessage.lean#L36) | — | — |

## R41.HiddenWidth

[Open `papers/measure-2026-12-24/R41/HiddenWidth.lean`](../papers/measure-2026-12-24/R41/HiddenWidth.lean) · 37 lines · [Study](../papers/measure-2026-12-24/R41/README.md) · [Compiler report](../papers/measure-2026-12-24/R41/HiddenWidth-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`HiddenWidth.separated`](../papers/measure-2026-12-24/R41/HiddenWidth.lean#L4) | — | — |
| [`HiddenWidth.affine`](../papers/measure-2026-12-24/R41/HiddenWidth.lean#L9) | — | — |
| [`HiddenWidth.endpoint`](../papers/measure-2026-12-24/R41/HiddenWidth.lean#L29) | — | — |

## R42.Adaptive

[Open `papers/measure-2026-12-24/R42/Adaptive.lean`](../papers/measure-2026-12-24/R42/Adaptive.lean) · 42 lines · [Study](../papers/measure-2026-12-24/R42/README.md) · [Compiler report](../papers/measure-2026-12-24/R42/Adaptive-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Adaptive.bound`](../papers/measure-2026-12-24/R42/Adaptive.lean#L4) | — | — |
| [`Adaptive.decision`](../papers/measure-2026-12-24/R42/Adaptive.lean#L9) | — | — |
| [`Adaptive.times`](../papers/measure-2026-12-24/R42/Adaptive.lean#L12) | — | — |
| [`Adaptive.equal`](../papers/measure-2026-12-24/R42/Adaptive.lean#L23) | — | — |
| [`Adaptive.difference`](../papers/measure-2026-12-24/R42/Adaptive.lean#L28) | — | — |

## R42.Reuse

[Open `papers/measure-2026-12-24/R42/Reuse.lean`](../papers/measure-2026-12-24/R42/Reuse.lean) · 91 lines · [Study](../papers/measure-2026-12-24/R42/README.md) · [Compiler report](../papers/measure-2026-12-24/R42/Reuse-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Reuse.face`](../papers/measure-2026-12-24/R42/Reuse.lean#L5) | — | — |
| [`Reuse.cancel`](../papers/measure-2026-12-24/R42/Reuse.lean#L10) | — | — |
| [`Reuse.vanish`](../papers/measure-2026-12-24/R42/Reuse.lean#L20) | — | — |
| [`Reuse.order`](../papers/measure-2026-12-24/R42/Reuse.lean#L26) | — | — |
| [`Reuse.square`](../papers/measure-2026-12-24/R42/Reuse.lean#L35) | — | — |
| [`Reuse.split`](../papers/measure-2026-12-24/R42/Reuse.lean#L40) | — | — |
| [`Reuse.lines`](../papers/measure-2026-12-24/R42/Reuse.lean#L49) | — | — |
| [`Reuse.sides`](../papers/measure-2026-12-24/R42/Reuse.lean#L67) | — | — |

## R42.Stops

[Open `papers/measure-2026-12-24/R42/Stops.lean`](../papers/measure-2026-12-24/R42/Stops.lean) · 65 lines · [Study](../papers/measure-2026-12-24/R42/README.md) · [Compiler report](../papers/measure-2026-12-24/R42/Stops-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Stops.variance`](../papers/measure-2026-12-24/R42/Stops.lean#L4) | — | — |
| [`Stops.fold`](../papers/measure-2026-12-24/R42/Stops.lean#L25) | — | — |
| [`Stops.unit`](../papers/measure-2026-12-24/R42/Stops.lean#L33) | — | — |
| [`Stops.unique`](../papers/measure-2026-12-24/R42/Stops.lean#L39) | — | — |
| [`Stops.blend`](../papers/measure-2026-12-24/R42/Stops.lean#L53) | — | — |

## R42.Window

[Open `papers/measure-2026-12-24/R42/Window.lean`](../papers/measure-2026-12-24/R42/Window.lean) · 57 lines · [Study](../papers/measure-2026-12-24/R42/README.md) · [Compiler report](../papers/measure-2026-12-24/R42/Window-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Window.diameter`](../papers/measure-2026-12-24/R42/Window.lean#L5) | — | — |
| [`Window.line`](../papers/measure-2026-12-24/R42/Window.lean#L8) | — | — |
| [`Window.active`](../papers/measure-2026-12-24/R42/Window.lean#L13) | — | — |
| [`Window.distinct`](../papers/measure-2026-12-24/R42/Window.lean#L15) | — | — |
| [`Window.table`](../papers/measure-2026-12-24/R42/Window.lean#L44) | — | — |
| [`Window.checked`](../papers/measure-2026-12-24/R42/Window.lean#L45) | — | — |
| [`Window.achieved`](../papers/measure-2026-12-24/R42/Window.lean#L47) | — | — |

## R43.Probe

[Open `papers/measure-2026-12-24/R43/Probe.lean`](../papers/measure-2026-12-24/R43/Probe.lean) · 107 lines · [Study](../papers/measure-2026-12-24/R43/README.md) · [Compiler report](../papers/measure-2026-12-24/R43/Probe-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Probe.transfer`](../papers/measure-2026-12-24/R43/Probe.lean#L4) | — | — |
| [`Probe.directed`](../papers/measure-2026-12-24/R43/Probe.lean#L12) | — | — |
| [`Probe.central`](../papers/measure-2026-12-24/R43/Probe.lean#L23) | — | — |
| [`Probe.normalization`](../papers/measure-2026-12-24/R43/Probe.lean#L31) | — | — |
| [`Probe.cube`](../papers/measure-2026-12-24/R43/Probe.lean#L38) | — | — |
| [`Probe.law`](../papers/measure-2026-12-24/R43/Probe.lean#L42) | — | — |
| [`Probe.probability`](../papers/measure-2026-12-24/R43/Probe.lean#L44) | — | — |
| [`Probe.saturate`](../papers/measure-2026-12-24/R43/Probe.lean#L50) | — | — |
| [`Probe.time`](../papers/measure-2026-12-24/R43/Probe.lean#L64) | — | — |
| [`Probe.variance`](../papers/measure-2026-12-24/R43/Probe.lean#L70) | — | — |
| [`Probe.moments`](../papers/measure-2026-12-24/R43/Probe.lean#L73) | — | — |
| [`Probe.common`](../papers/measure-2026-12-24/R43/Probe.lean#L82) | — | — |
| [`Probe.event`](../papers/measure-2026-12-24/R43/Probe.lean#L90) | — | — |

## R43.Timing

[Open `papers/measure-2026-12-24/R43/Timing.lean`](../papers/measure-2026-12-24/R43/Timing.lean) · 24 lines · [Study](../papers/measure-2026-12-24/R43/README.md) · [Compiler report](../papers/measure-2026-12-24/R43/Timing-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Timing.lines`](../papers/measure-2026-12-24/R43/Timing.lean#L4) | — | — |
| [`Timing.population`](../papers/measure-2026-12-24/R43/Timing.lean#L8) | — | — |
| [`Timing.decision`](../papers/measure-2026-12-24/R43/Timing.lean#L13) | — | — |
| [`Timing.change`](../papers/measure-2026-12-24/R43/Timing.lean#L15) | — | — |
| [`Timing.resonance`](../papers/measure-2026-12-24/R43/Timing.lean#L17) | — | — |

## R46.Learner

[Open `papers/measure-2026-12-24/R46/Learner.lean`](../papers/measure-2026-12-24/R46/Learner.lean) · 132 lines · [Study](../papers/measure-2026-12-24/R46/README.md) · [Compiler report](../papers/measure-2026-12-24/R46/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`R46.cubic`](../papers/measure-2026-12-24/R46/Learner.lean#L6) | — | — |
| [`R46.partialTag`](../papers/measure-2026-12-24/R46/Learner.lean#L13) | — | — |
| [`R46.scoreBound`](../papers/measure-2026-12-24/R46/Learner.lean#L16) | — | — |
| [`R46.bias`](../papers/measure-2026-12-24/R46/Learner.lean#L24) | — | — |
| [`R46.tilt`](../papers/measure-2026-12-24/R46/Learner.lean#L50) | — | — |
| [`R46.tiltSum`](../papers/measure-2026-12-24/R46/Learner.lean#L60) | — | — |
| [`R46.ceiling`](../papers/measure-2026-12-24/R46/Learner.lean#L70) | — | — |
| [`R46.errorLower`](../papers/measure-2026-12-24/R46/Learner.lean#L79) | — | — |
| [`R46.recover`](../papers/measure-2026-12-24/R46/Learner.lean#L89) | — | — |
| [`R46.matched`](../papers/measure-2026-12-24/R46/Learner.lean#L93) | — | — |
| [`R46.factory`](../papers/measure-2026-12-24/R46/Learner.lean#L99) | — | — |

## R46.Recovery.Free

[Open `papers/measure-2026-12-24/R46/Recovery/Free.lean`](../papers/measure-2026-12-24/R46/Recovery/Free.lean) · 76 lines · [Study](../papers/measure-2026-12-24/R46/Recovery/README.md) · [Compiler report](../papers/measure-2026-12-24/R46/Recovery/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`R46.Free.spectrum`](../papers/measure-2026-12-24/R46/Recovery/Free.lean#L11) | — | — |
| [`R46.Free.propagate`](../papers/measure-2026-12-24/R46/Recovery/Free.lean#L17) | — | — |
| [`R46.Free.sameReader`](../papers/measure-2026-12-24/R46/Recovery/Free.lean#L22) | — | — |
| [`R46.Free.orthogonal`](../papers/measure-2026-12-24/R46/Recovery/Free.lean#L37) | — | — |
| [`R46.Free.collision`](../papers/measure-2026-12-24/R46/Recovery/Free.lean#L43) | — | — |
| [`R46.Free.noSecondReader`](../papers/measure-2026-12-24/R46/Recovery/Free.lean#L46) | — | — |
| [`R46.Free.record`](../papers/measure-2026-12-24/R46/Recovery/Free.lean#L52) | — | — |
| [`R46.Free.whole`](../papers/measure-2026-12-24/R46/Recovery/Free.lean#L60) | — | — |

## R47.Crossing.Passage

[Open `papers/measure-2026-12-24/R47/Crossing/Passage.lean`](../papers/measure-2026-12-24/R47/Crossing/Passage.lean) · 104 lines · [Study](../papers/measure-2026-12-24/R47/Crossing/README.md) · [Compiler report](../papers/measure-2026-12-24/R47/Crossing/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`R47Crossing.meetings`](../papers/measure-2026-12-24/R47/Crossing/Passage.lean#L11) | — | — |
| [`R47Crossing.branchGap`](../papers/measure-2026-12-24/R47/Crossing/Passage.lean#L15) | — | — |
| [`R47Crossing.openGap`](../papers/measure-2026-12-24/R47/Crossing/Passage.lean#L24) | — | — |
| [`R47Crossing.noTwoLines`](../papers/measure-2026-12-24/R47/Crossing/Passage.lean#L29) | — | — |
| [`R47Crossing.shiftLoad`](../papers/measure-2026-12-24/R47/Crossing/Passage.lean#L38) | — | — |
| [`R47Crossing.idealOutput`](../papers/measure-2026-12-24/R47/Crossing/Passage.lean#L44) | — | — |
| [`R47Crossing.normalizedPorts`](../papers/measure-2026-12-24/R47/Crossing/Passage.lean#L49) | — | — |
| [`R47Crossing.darkPort`](../papers/measure-2026-12-24/R47/Crossing/Passage.lean#L56) | — | — |
| [`R47Crossing.readable`](../papers/measure-2026-12-24/R47/Crossing/Passage.lean#L58) | — | — |
| [`R47Crossing.fluxEnergy`](../papers/measure-2026-12-24/R47/Crossing/Passage.lean#L65) | — | — |
| [`R47Crossing.halfLoads`](../papers/measure-2026-12-24/R47/Crossing/Passage.lean#L69) | — | — |
| [`R47Crossing.rescaledRate`](../papers/measure-2026-12-24/R47/Crossing/Passage.lean#L72) | — | — |
| [`R47Crossing.rescaledDrive`](../papers/measure-2026-12-24/R47/Crossing/Passage.lean#L77) | — | — |
| [`R47Crossing.normalizedMoment`](../papers/measure-2026-12-24/R47/Crossing/Passage.lean#L81) | — | — |

## R47.Reading

[Open `papers/measure-2026-12-24/R47/Reading.lean`](../papers/measure-2026-12-24/R47/Reading.lean) · 191 lines · [Study](../papers/measure-2026-12-24/R47/README.md) · [Compiler report](../papers/measure-2026-12-24/R47/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`R47.shiftPhase`](../papers/measure-2026-12-24/R47/Reading.lean#L7) | — | — |
| [`R47.phaseDifference`](../papers/measure-2026-12-24/R47/Reading.lean#L21) | — | — |
| [`R47.jointSign`](../papers/measure-2026-12-24/R47/Reading.lean#L24) | — | — |
| [`R47.parityAlias`](../papers/measure-2026-12-24/R47/Reading.lean#L27) | — | — |
| [`R47.saturated`](../papers/measure-2026-12-24/R47/Reading.lean#L31) | — | — |
| [`R47.noAlias`](../papers/measure-2026-12-24/R47/Reading.lean#L45) | — | — |
| [`R47.splitIndex`](../papers/measure-2026-12-24/R47/Reading.lean#L55) | — | — |
| [`R47.slope`](../papers/measure-2026-12-24/R47/Reading.lean#L59) | — | — |
| [`R47.affine`](../papers/measure-2026-12-24/R47/Reading.lean#L66) | — | — |
| [`R47.identification`](../papers/measure-2026-12-24/R47/Reading.lean#L76) | — | — |
| [`R47.readSquare`](../papers/measure-2026-12-24/R47/Reading.lean#L87) | — | — |
| [`R47.slopeStability`](../papers/measure-2026-12-24/R47/Reading.lean#L94) | — | — |
| [`R47.additiveGrowth`](../papers/measure-2026-12-24/R47/Reading.lean#L97) | — | — |
| [`R47.fourthOrder`](../papers/measure-2026-12-24/R47/Reading.lean#L105) | — | — |
| [`R47.noExactProduct`](../papers/measure-2026-12-24/R47/Reading.lean#L108) | — | — |
| [`R47.clockLeak`](../papers/measure-2026-12-24/R47/Reading.lean#L112) | — | — |
| [`R47.coherentCeiling`](../papers/measure-2026-12-24/R47/Reading.lean#L117) | — | — |
| [`R47.lossEnclosure`](../papers/measure-2026-12-24/R47/Reading.lean#L120) | — | — |
| [`R47.calibrated`](../papers/measure-2026-12-24/R47/Reading.lean#L138) | — | — |
| [`R47.scannedExpansion`](../papers/measure-2026-12-24/R47/Reading.lean#L151) | — | — |
| [`R47.productCriterion`](../papers/measure-2026-12-24/R47/Reading.lean#L160) | — | — |

## R48.Convex.Balance

[Open `papers/measure-2026-12-24/R48/Convex/Balance.lean`](../papers/measure-2026-12-24/R48/Convex/Balance.lean) · 149 lines · [Study](../papers/measure-2026-12-24/R48/Convex/README.md) · [Compiler report](../papers/measure-2026-12-24/R48/Convex/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`R48Balance.balance`](../papers/measure-2026-12-24/R48/Convex/Balance.lean#L14) | — | — |
| [`R48Balance.lower`](../papers/measure-2026-12-24/R48/Convex/Balance.lean#L21) | — | — |
| [`R48Balance.derivative`](../papers/measure-2026-12-24/R48/Convex/Balance.lean#L27) | — | — |
| [`R48Balance.integralResponse`](../papers/measure-2026-12-24/R48/Convex/Balance.lean#L38) | — | — |
| [`R48Balance.active`](../papers/measure-2026-12-24/R48/Convex/Balance.lean#L61) | — | — |
| [`R48Balance.calibrated`](../papers/measure-2026-12-24/R48/Convex/Balance.lean#L66) | — | — |
| [`R48Balance.primitive`](../papers/measure-2026-12-24/R48/Convex/Balance.lean#L76) | — | — |
| [`R48Balance.calibratedTotal`](../papers/measure-2026-12-24/R48/Convex/Balance.lean#L88) | — | — |
| [`R48Balance.directionalMinimum`](../papers/measure-2026-12-24/R48/Convex/Balance.lean#L112) | — | — |
| [`R48Balance.envelopeCurvature`](../papers/measure-2026-12-24/R48/Convex/Balance.lean#L126) | — | — |
| [`R48Balance.correction`](../papers/measure-2026-12-24/R48/Convex/Balance.lean#L132) | — | — |

## R48.Pair

[Open `papers/measure-2026-12-24/R48/Pair.lean`](../papers/measure-2026-12-24/R48/Pair.lean) · 202 lines · [Study](../papers/measure-2026-12-24/R48/README.md) · [Compiler report](../papers/measure-2026-12-24/R48/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`R48.sameClock`](../papers/measure-2026-12-24/R48/Pair.lean#L9) | — | — |
| [`R48.localSound`](../papers/measure-2026-12-24/R48/Pair.lean#L14) | — | — |
| [`R48.reciprocalGap`](../papers/measure-2026-12-24/R48/Pair.lean#L18) | — | — |
| [`R48.rateBounds`](../papers/measure-2026-12-24/R48/Pair.lean#L23) | — | — |
| [`R48.sinSlope`](../papers/measure-2026-12-24/R48/Pair.lean#L42) | — | — |
| [`R48.midSquare`](../papers/measure-2026-12-24/R48/Pair.lean#L55) | — | — |
| [`R48.product`](../papers/measure-2026-12-24/R48/Pair.lean#L63) | — | — |
| [`R48.comparison`](../papers/measure-2026-12-24/R48/Pair.lean#L73) | — | — |
| [`R48.avgConst`](../papers/measure-2026-12-24/R48/Pair.lean#L77) | — | — |
| [`R48.separable`](../papers/measure-2026-12-24/R48/Pair.lean#L81) | — | — |
| [`R48.witness`](../papers/measure-2026-12-24/R48/Pair.lean#L88) | — | — |
| [`R48.pairSeparation`](../papers/measure-2026-12-24/R48/Pair.lean#L93) | — | — |
| [`R48.integratedVariance`](../papers/measure-2026-12-24/R48/Pair.lean#L106) | — | — |
| [`R48.squareCompletion`](../papers/measure-2026-12-24/R48/Pair.lean#L109) | — | — |
| [`R48.positiveBranch`](../papers/measure-2026-12-24/R48/Pair.lean#L115) | — | — |
| [`R48.affineStep`](../papers/measure-2026-12-24/R48/Pair.lean#L120) | — | — |
| [`R48.acousticMargin`](../papers/measure-2026-12-24/R48/Pair.lean#L124) | — | — |
| [`R48.inversion`](../papers/measure-2026-12-24/R48/Pair.lean#L130) | — | — |
| [`R48.curvatureSign`](../papers/measure-2026-12-24/R48/Pair.lean#L135) | — | — |
| [`R48.causalLimit`](../papers/measure-2026-12-24/R48/Pair.lean#L138) | — | — |
| [`R48.choiceCost`](../papers/measure-2026-12-24/R48/Pair.lean#L141) | — | — |
| [`R48.fourth`](../papers/measure-2026-12-24/R48/Pair.lean#L147) | — | — |
| [`R48.coincide`](../papers/measure-2026-12-24/R48/Pair.lean#L150) | — | — |
| [`R48.detection`](../papers/measure-2026-12-24/R48/Pair.lean#L157) | — | — |
| [`R48.necessaryCopies`](../papers/measure-2026-12-24/R48/Pair.lean#L165) | — | — |
| [`R48.correlatedVariance`](../papers/measure-2026-12-24/R48/Pair.lean#L169) | — | — |

## R49.Sound

[Open `papers/measure-2026-12-24/R49/Sound.lean`](../papers/measure-2026-12-24/R49/Sound.lean) · 158 lines · [Study](../papers/measure-2026-12-24/R49/README.md) · [Compiler report](../papers/measure-2026-12-24/R49/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`R49.diagonal`](../papers/measure-2026-12-24/R49/Sound.lean#L7) | — | — |
| [`R49.boost`](../papers/measure-2026-12-24/R49/Sound.lean#L11) | — | — |
| [`R49.polynomial`](../papers/measure-2026-12-24/R49/Sound.lean#L15) | — | — |
| [`R49.spectral`](../papers/measure-2026-12-24/R49/Sound.lean#L18) | — | — |
| [`R49.recover`](../papers/measure-2026-12-24/R49/Sound.lean#L28) | — | — |
| [`R49.compliance`](../papers/measure-2026-12-24/R49/Sound.lean#L43) | — | — |
| [`R49.staticInverse`](../papers/measure-2026-12-24/R49/Sound.lean#L56) | — | — |
| [`R49.hiddenBound`](../papers/measure-2026-12-24/R49/Sound.lean#L61) | — | — |
| [`R49.changeOfCurrent`](../papers/measure-2026-12-24/R49/Sound.lean#L70) | — | — |
| [`R49.squareSplit`](../papers/measure-2026-12-24/R49/Sound.lean#L74) | — | — |
| [`R49.currentRoot`](../papers/measure-2026-12-24/R49/Sound.lean#L80) | — | — |
| [`R49.acousticRead`](../papers/measure-2026-12-24/R49/Sound.lean#L83) | — | — |
| [`R49.relativeEnergy`](../papers/measure-2026-12-24/R49/Sound.lean#L91) | — | — |
| [`R49.densityDerivative`](../papers/measure-2026-12-24/R49/Sound.lean#L100) | — | — |
| [`R49.integratedInverse`](../papers/measure-2026-12-24/R49/Sound.lean#L115) | — | — |

## R49.Wave.Transport

[Open `papers/measure-2026-12-24/R49/Wave/Transport.lean`](../papers/measure-2026-12-24/R49/Wave/Transport.lean) · 147 lines · [Study](../papers/measure-2026-12-24/R49/README.md) · [Compiler report](../papers/measure-2026-12-24/R49/Wave/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`R49Wave.pairFlux`](../papers/measure-2026-12-24/R49/Wave/Transport.lean#L9) | — | — |
| [`R49Wave.pairStress`](../papers/measure-2026-12-24/R49/Wave/Transport.lean#L13) | — | — |
| [`R49Wave.conserved`](../papers/measure-2026-12-24/R49/Wave/Transport.lean#L17) | — | — |
| [`R49Wave.momentDrift`](../papers/measure-2026-12-24/R49/Wave/Transport.lean#L21) | — | — |
| [`R49Wave.spectral`](../papers/measure-2026-12-24/R49/Wave/Transport.lean#L25) | — | — |
| [`R49Wave.binomialStep`](../papers/measure-2026-12-24/R49/Wave/Transport.lean#L59) | — | — |
| [`R49Wave.transfer`](../papers/measure-2026-12-24/R49/Wave/Transport.lean#L68) | — | — |
| [`R49Wave.finiteSignal`](../papers/measure-2026-12-24/R49/Wave/Transport.lean#L87) | — | — |
| [`R49Wave.coherent`](../papers/measure-2026-12-24/R49/Wave/Transport.lean#L94) | — | — |
| [`R49Wave.referenceBound`](../papers/measure-2026-12-24/R49/Wave/Transport.lean#L98) | — | — |
| [`R49Wave.sameTrial`](../papers/measure-2026-12-24/R49/Wave/Transport.lean#L102) | — | — |
| [`R49Wave.tangentGap`](../papers/measure-2026-12-24/R49/Wave/Transport.lean#L111) | — | — |
| [`R49Wave.twoArms`](../papers/measure-2026-12-24/R49/Wave/Transport.lean#L116) | — | — |
| [`R49Wave.gapPositive`](../papers/measure-2026-12-24/R49/Wave/Transport.lean#L121) | — | — |
| [`R49Wave.disjoint`](../papers/measure-2026-12-24/R49/Wave/Transport.lean#L128) | — | — |

## R50.Light.Light

[Open `papers/measure-2026-12-24/R50/Light/Light.lean`](../papers/measure-2026-12-24/R50/Light/Light.lean) · 181 lines · [Study](../papers/measure-2026-12-24/R50/Light/README.md) · [Compiler report](../papers/measure-2026-12-24/R50/Light/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`R50Light.cycle_axes`](../papers/measure-2026-12-24/R50/Light/Light.lean#L46) | — | — |
| [`R50Light.null_invariants`](../papers/measure-2026-12-24/R50/Light/Light.lean#L60) | — | — |
| [`R50Light.beam_stress`](../papers/measure-2026-12-24/R50/Light/Light.lean#L69) | Null radiation along the x axis. All transverse stresses vanish. | — |
| [`R50Light.balance`](../papers/measure-2026-12-24/R50/Light/Light.lean#L85) | Opposite beams can have unrelated polarization angles. | — |
| [`R50Light.six_fields`](../papers/measure-2026-12-24/R50/Light/Light.lean#L92) | Pointwise isotropy, with pressure equal to one third of the energy. | — |
| [`R50Light.travelling_profile`](../papers/measure-2026-12-24/R50/Light/Light.lean#L109) | — | — |
| [`R50Light.mode_work`](../papers/measure-2026-12-24/R50/Light/Light.lean#L127) | In a real curl eigenmode the skew part contributes no power. j is the source in the electric equation. | — |
| [`R50Light.phase_windows`](../papers/measure-2026-12-24/R50/Light/Light.lean#L134) | Both propagation senses, full aperture and both time windows. | — |
| [`R50Light.mean_gain`](../papers/measure-2026-12-24/R50/Light/Light.lean#L143) | — | — |
| [`R50Light.plateau_read`](../papers/measure-2026-12-24/R50/Light/Light.lean#L148) | A sign-coded plateau in the incident field survives the gain factor. | — |
| [`R50Light.two_labels`](../papers/measure-2026-12-24/R50/Light/Light.lean#L157) | The two signs may be chosen separately. The result concerns conditional means in the specified plateaus, without any stochastic or digitization assumptions. | — |

## R50.Receiver

[Open `papers/measure-2026-12-24/R50/Receiver.lean`](../papers/measure-2026-12-24/R50/Receiver.lean) · 121 lines · [Study](../papers/measure-2026-12-24/R50/README.md) · [Compiler report](../papers/measure-2026-12-24/R50/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`R50.speed_obstruction`](../papers/measure-2026-12-24/R50/Receiver.lean#L10) | — | — |
| [`R50.clock_work`](../papers/measure-2026-12-24/R50/Receiver.lean#L16) | Work in H₀ units, with the wave velocity and conformal rate as inputs. | — |
| [`R50.wave_work`](../papers/measure-2026-12-24/R50/Receiver.lean#L21) | — | — |
| [`R50.damped_norm`](../papers/measure-2026-12-24/R50/Receiver.lean#L29) | — | — |
| [`R50.expansion_bound`](../papers/measure-2026-12-24/R50/Receiver.lean#L35) | — | — |
| [`R50.signed_window`](../papers/measure-2026-12-24/R50/Receiver.lean#L50) | Signed estimate valid in either window after division by the launch magnitude. | — |
| [`R50.ball_signal`](../papers/measure-2026-12-24/R50/Receiver.lean#L60) | — | — |
| [`R50.delivery_slack`](../papers/measure-2026-12-24/R50/Receiver.lean#L64) | — | — |
| [`R50.variance_bound`](../papers/measure-2026-12-24/R50/Receiver.lean#L69) | At radius 1/2. The general variance scales as (1/(2R))^4. | — |
| [`R50.sign_margin`](../papers/measure-2026-12-24/R50/Receiver.lean#L81) | — | — |
| [`R50.local_energy_floor`](../papers/measure-2026-12-24/R50/Receiver.lean#L86) | — | — |
| [`R50.halving_cost`](../papers/measure-2026-12-24/R50/Receiver.lean#L91) | — | — |
| [`R50.min_stretch`](../papers/measure-2026-12-24/R50/Receiver.lean#L96) | Damped propagation through the preparation stage preserves an inverse bound. | — |

## R51.Capture

[Open `papers/measure-2026-12-24/R51/Capture.lean`](../papers/measure-2026-12-24/R51/Capture.lean) · 119 lines · [Study](../papers/measure-2026-12-24/R51/README.md) · [Compiler report](../papers/measure-2026-12-24/R51/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Capture.three_required`](../papers/measure-2026-12-24/R51/Capture.lean#L12) | E + i B as columns, after normalizing the common positive Gram value. | — |
| [`Capture.three_suffice`](../papers/measure-2026-12-24/R51/Capture.lean#L19) | Two opposite plane waves and one parallel electric and magnetic pair. | — |
| [`Capture.matching`](../papers/measure-2026-12-24/R51/Capture.lean#L32) | — | — |
| [`Capture.required`](../papers/measure-2026-12-24/R51/Capture.lean#L38) | — | — |
| [`Capture.material_gain`](../papers/measure-2026-12-24/R51/Capture.lean#L44) | — | — |
| [`Capture.exchange`](../papers/measure-2026-12-24/R51/Capture.lean#L50) | Conversion of a packet to internal rest energy. | — |
| [`Capture.derivative_read`](../papers/measure-2026-12-24/R51/Capture.lean#L60) | First derivative in scale recovers the material term. | — |
| [`Capture.derivative_split`](../papers/measure-2026-12-24/R51/Capture.lean#L68) | Differentiated inverse split. | — |
| [`Capture.inverse_unique`](../papers/measure-2026-12-24/R51/Capture.lean#L74) | — | — |
| [`Capture.affine_pair`](../papers/measure-2026-12-24/R51/Capture.lean#L81) | — | — |
| [`Capture.affine_error`](../papers/measure-2026-12-24/R51/Capture.lean#L91) | — | — |
| [`Capture.delayed_conversion`](../papers/measure-2026-12-24/R51/Capture.lean#L100) | — | — |

## R51.Stream.Order

[Open `papers/measure-2026-12-24/R51/Stream/Order.lean`](../papers/measure-2026-12-24/R51/Stream/Order.lean) · 75 lines · [Study](../papers/measure-2026-12-24/R51/Stream/README.md) · [Compiler report](../papers/measure-2026-12-24/R51/Stream/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`TwoClocks.ordered_histories`](../papers/measure-2026-12-24/R51/Stream/Order.lean#L13) | A single expanding trace cannot force this constancy. Two ordered, continuous traces returning the same values can. | — |
| [`TwoClocks.force_rate`](../papers/measure-2026-12-24/R51/Stream/Order.lean#L39) | — | — |
| [`TwoClocks.slope`](../papers/measure-2026-12-24/R51/Stream/Order.lean#L44) | — | — |
| [`TwoClocks.rate_gap`](../papers/measure-2026-12-24/R51/Stream/Order.lean#L51) | Upper bound for the growth of the inverse-scale difference. | — |
| [`TwoClocks.load_order`](../papers/measure-2026-12-24/R51/Stream/Order.lean#L61) | — | — |

## R52.Branch.Reader

[Open `papers/measure-2026-12-24/R52/Branch/Reader.lean`](../papers/measure-2026-12-24/R52/Branch/Reader.lean) · 66 lines · [Study](../papers/measure-2026-12-24/R52/Branch/README.md) · [Compiler report](../papers/measure-2026-12-24/R52/Branch/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ExpandingReader.root_gap`](../papers/measure-2026-12-24/R52/Branch/Reader.lean#L10) | — | — |
| [`ExpandingReader.bound_lower`](../papers/measure-2026-12-24/R52/Branch/Reader.lean#L16) | — | — |
| [`ExpandingReader.norm_transfer`](../papers/measure-2026-12-24/R52/Branch/Reader.lean#L21) | — | — |
| [`ExpandingReader.outside`](../papers/measure-2026-12-24/R52/Branch/Reader.lean#L30) | — | — |
| [`ExpandingReader.pulse_cancel`](../papers/measure-2026-12-24/R52/Branch/Reader.lean#L36) | — | — |
| [`ExpandingReader.early_copy_bound`](../papers/measure-2026-12-24/R52/Branch/Reader.lean#L39) | — | — |
| [`ExpandingReader.late_copy_bound`](../papers/measure-2026-12-24/R52/Branch/Reader.lean#L44) | — | — |
| [`ExpandingReader.two_codes`](../papers/measure-2026-12-24/R52/Branch/Reader.lean#L49) | — | — |

## R52.Loops.Loop

[Open `papers/measure-2026-12-24/R52/Loops/Loop.lean`](../papers/measure-2026-12-24/R52/Loops/Loop.lean) · 91 lines · [Study](../papers/measure-2026-12-24/R52/Loops/README.md) · [Compiler report](../papers/measure-2026-12-24/R52/Loops/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`TransferLoops.unit_defect`](../papers/measure-2026-12-24/R52/Loops/Loop.lean#L17) | The one-loop defect for two unit endpoints. | — |
| [`TransferLoops.defect_eq`](../papers/measure-2026-12-24/R52/Loops/Loop.lean#L29) | Equality holds even before imposing signs on the real weights. | — |
| [`TransferLoops.defect_nonneg`](../papers/measure-2026-12-24/R52/Loops/Loop.lean#L37) | — | — |
| [`TransferLoops.one_loop_bound`](../papers/measure-2026-12-24/R52/Loops/Loop.lean#L44) | A single moved vector certifies a quantitative lower bound. | — |
| [`TransferLoops.defect_zero_iff`](../papers/measure-2026-12-24/R52/Loops/Loop.lean#L51) | — | — |
| [`TransferLoops.defect_positive_iff`](../papers/measure-2026-12-24/R52/Loops/Loop.lean#L64) | — | — |
| [`TransferLoops.path_bound`](../papers/measure-2026-12-24/R52/Loops/Loop.lean#L71) | A finite path controls endpoint displacement, with no linearity needed. | — |

## R52.Trace

[Open `papers/measure-2026-12-24/R52/Trace.lean`](../papers/measure-2026-12-24/R52/Trace.lean) · 132 lines · [Study](../papers/measure-2026-12-24/R52/README.md) · [Compiler report](../papers/measure-2026-12-24/R52/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ScaleTrace.work`](../papers/measure-2026-12-24/R52/Trace.lean#L12) | — | — |
| [`ScaleTrace.spin_balance`](../papers/measure-2026-12-24/R52/Trace.lean#L19) | — | — |
| [`ScaleTrace.curve`](../papers/measure-2026-12-24/R52/Trace.lean#L29) | Polynomial constraint on observables with all denominators cleared. | — |
| [`ScaleTrace.tangent`](../papers/measure-2026-12-24/R52/Trace.lean#L39) | — | — |
| [`ScaleTrace.fit_three`](../papers/measure-2026-12-24/R52/Trace.lean#L49) | — | — |
| [`ScaleTrace.response_constraint`](../papers/measure-2026-12-24/R52/Trace.lean#L71) | — | — |
| [`ScaleTrace.recovered`](../papers/measure-2026-12-24/R52/Trace.lean#L75) | — | — |
| [`ScaleTrace.count_inverse`](../papers/measure-2026-12-24/R52/Trace.lean#L85) | — | — |
| [`ScaleTrace.general_curve`](../papers/measure-2026-12-24/R52/Trace.lean#L91) | The same test allowing a general positive semidefinite slope. | — |
| [`ScaleTrace.slope_rank`](../papers/measure-2026-12-24/R52/Trace.lean#L101) | — | — |
| [`ScaleTrace.general_recovery`](../papers/measure-2026-12-24/R52/Trace.lean#L106) | — | — |

## R53.Field.Response

[Open `papers/measure-2026-12-24/R53/Field/Response.lean`](../papers/measure-2026-12-24/R53/Field/Response.lean) · 115 lines · [Study](../papers/measure-2026-12-24/R53/Field/README.md) · [Compiler report](../papers/measure-2026-12-24/R53/Field/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ScalarField.shift_speed`](../papers/measure-2026-12-24/R53/Field/Response.lean#L10) | — | — |
| [`ScalarField.force_rate`](../papers/measure-2026-12-24/R53/Field/Response.lean#L19) | — | — |
| [`ScalarField.hamiltonian`](../papers/measure-2026-12-24/R53/Field/Response.lean#L31) | — | — |
| [`ScalarField.fixed_volume`](../papers/measure-2026-12-24/R53/Field/Response.lean#L39) | — | — |
| [`ScalarField.shear_source`](../papers/measure-2026-12-24/R53/Field/Response.lean#L44) | — | — |
| [`ScalarField.trace_evolution`](../papers/measure-2026-12-24/R53/Field/Response.lean#L52) | — | — |
| [`ScalarField.scalar_wave`](../papers/measure-2026-12-24/R53/Field/Response.lean#L60) | — | — |
| [`ScalarField.local_response`](../papers/measure-2026-12-24/R53/Field/Response.lean#L68) | — | — |
| [`ScalarField.cancellation`](../papers/measure-2026-12-24/R53/Field/Response.lean#L77) | — | — |
| [`ScalarField.cone_flux`](../papers/measure-2026-12-24/R53/Field/Response.lean#L83) | — | — |
| [`ScalarField.source_work`](../papers/measure-2026-12-24/R53/Field/Response.lean#L91) | — | — |
| [`ScalarField.root_match`](../papers/measure-2026-12-24/R53/Field/Response.lean#L96) | — | — |

## R53.Gate

[Open `papers/measure-2026-12-24/R53/Gate.lean`](../papers/measure-2026-12-24/R53/Gate.lean) · 95 lines · [Study](../papers/measure-2026-12-24/R53/README.md) · [Compiler report](../papers/measure-2026-12-24/R53/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`CausalGate.pair_square`](../papers/measure-2026-12-24/R53/Gate.lean#L12) | — | — |
| [`CausalGate.pair_bounds`](../papers/measure-2026-12-24/R53/Gate.lean#L24) | — | — |
| [`CausalGate.pair_identity`](../papers/measure-2026-12-24/R53/Gate.lean#L33) | — | — |
| [`CausalGate.quadratic_window`](../papers/measure-2026-12-24/R53/Gate.lean#L41) | — | — |
| [`CausalGate.meter_root`](../papers/measure-2026-12-24/R53/Gate.lean#L61) | — | — |
| [`CausalGate.signed_output`](../papers/measure-2026-12-24/R53/Gate.lean#L66) | — | — |
| [`CausalGate.causal_minimax`](../papers/measure-2026-12-24/R53/Gate.lean#L71) | — | — |
| [`CausalGate.pressure_gap`](../papers/measure-2026-12-24/R53/Gate.lean#L77) | — | — |

## R53.Rigidity.Rigidity

[Open `papers/measure-2026-12-24/R53/Rigidity/Rigidity.lean`](../papers/measure-2026-12-24/R53/Rigidity/Rigidity.lean) · 209 lines · [Study](../papers/measure-2026-12-24/R53/Rigidity/README.md) · [Compiler report](../papers/measure-2026-12-24/R53/Rigidity/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`EnergyRigidity.multiples`](../papers/measure-2026-12-24/R53/Rigidity/Rigidity.lean#L26) | The sum of n successive gaps lies between the two linear bounds. | — |
| [`EnergyRigidity.compare_slopes`](../papers/measure-2026-12-24/R53/Rigidity/Rigidity.lean#L36) | Compare arbitrary real spacings by rounding a large multiple up. | — |
| [`EnergyRigidity.upper`](../papers/measure-2026-12-24/R53/Rigidity/Rigidity.lean#L68) | — | — |
| [`EnergyRigidity.calibration`](../papers/measure-2026-12-24/R53/Rigidity/Rigidity.lean#L81) | One slope fits every admissible reference gap at its original tolerance. | — |
| [`EnergyRigidity.near_affine`](../papers/measure-2026-12-24/R53/Rigidity/Rigidity.lean#L93) | — | — |
| [`EnergyRigidity.all_gaps`](../papers/measure-2026-12-24/R53/Rigidity/Rigidity.lean#L102) | — | — |
| [`EnergyRigidity.rigid`](../papers/measure-2026-12-24/R53/Rigidity/Rigidity.lean#L112) | — | — |
| [`EnergyRigidity.short_sine`](../papers/measure-2026-12-24/R53/Rigidity/Rigidity.lean#L126) | Exact conversion between an arbitrarily short sine-quadrature test with tolerance linear in time and a bound on the rectangle frequency. | — |
| [`EnergyRigidity.short_iff`](../papers/measure-2026-12-24/R53/Rigidity/Rigidity.lean#L146) | — | — |
| [`EnergyRigidity.phase_rigidity`](../papers/measure-2026-12-24/R53/Rigidity/Rigidity.lean#L154) | — | — |
| [`EnergyRigidity.unique_slope`](../papers/measure-2026-12-24/R53/Rigidity/Rigidity.lean#L159) | Uniform approximation on the unbounded ray determines the slope uniquely. | — |
| [`EnergyRigidity.sqrt_increment`](../papers/measure-2026-12-24/R53/Rigidity/Rigidity.lean#L176) | Even one four-level rectangle detects a strictly decreasing square-root gap. | — |
| [`EnergyRigidity.root_rectangle`](../papers/measure-2026-12-24/R53/Rigidity/Rigidity.lean#L187) | — | — |

## R54.Assembly

[Open `papers/measure-2026-12-24/R54/Assembly.lean`](../papers/measure-2026-12-24/R54/Assembly.lean) · 83 lines · [Study](../papers/measure-2026-12-24/R54/README.md) · [Compiler report](../papers/measure-2026-12-24/R54/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Assembled.split`](../papers/measure-2026-12-24/R54/Assembly.lean#L11) | — | — |
| [`Assembled.positive_split`](../papers/measure-2026-12-24/R54/Assembly.lean#L15) | — | — |
| [`Assembled.collect`](../papers/measure-2026-12-24/R54/Assembly.lean#L21) | — | — |
| [`Assembled.flight_bound`](../papers/measure-2026-12-24/R54/Assembly.lean#L26) | — | — |
| [`Assembled.reflection`](../papers/measure-2026-12-24/R54/Assembly.lean#L30) | — | — |
| [`Assembled.energy_loss`](../papers/measure-2026-12-24/R54/Assembly.lean#L37) | — | — |
| [`Assembled.defect_work`](../papers/measure-2026-12-24/R54/Assembly.lean#L42) | — | — |
| [`Assembled.derivative_source`](../papers/measure-2026-12-24/R54/Assembly.lean#L46) | — | — |
| [`Assembled.omitted_shell`](../papers/measure-2026-12-24/R54/Assembly.lean#L50) | — | — |
| [`Assembled.decode_bound`](../papers/measure-2026-12-24/R54/Assembly.lean#L63) | — | — |
| [`Assembled.missing_share_stability`](../papers/measure-2026-12-24/R54/Assembly.lean#L68) | — | — |

## R54.Bias.Balance

[Open `papers/measure-2026-12-24/R54/Bias/Balance.lean`](../papers/measure-2026-12-24/R54/Bias/Balance.lean) · 133 lines · [Study](../papers/measure-2026-12-24/R54/README.md) · [Compiler report](../papers/measure-2026-12-24/R54/Bias/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Balance.line`](../papers/measure-2026-12-24/R54/Bias/Balance.lean#L21) | One axis. The first derivative has matching boundary values, as happens for compactly supported smooth potentials inside the cell or periodic data. | — |
| [`Balance.axis`](../papers/measure-2026-12-24/R54/Bias/Balance.lean#L33) | A product chart may permute the axes. Apply Fubini and then the one-dimensional fundamental theorem on each line. | — |
| [`Balance.spatial`](../papers/measure-2026-12-24/R54/Bias/Balance.lean#L62) | Each coefficient can vary separately in time. There is no time integration or matching of patch clocks in this spatial identity. | — |
| [`Balance.reconstruct`](../papers/measure-2026-12-24/R54/Bias/Balance.lean#L88) | Along each coordinate line the differentiated patches reconstruct the intended second derivative on a common drive. The partition only needs to sum to one where S is nonzero. | — |
| [`Balance.pulse_derivative`](../papers/measure-2026-12-24/R54/Bias/Balance.lean#L111) | — | — |
| [`Balance.pulse_balance`](../papers/measure-2026-12-24/R54/Bias/Balance.lean#L119) | — | — |

## R54.Cone.Cone

[Open `papers/measure-2026-12-24/R54/Cone/Cone.lean`](../papers/measure-2026-12-24/R54/Cone/Cone.lean) · 346 lines · [Study](../papers/measure-2026-12-24/R54/Cone/README.md) · [Compiler report](../papers/measure-2026-12-24/R54/Cone/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`AssemblyCone.missing_share`](../papers/measure-2026-12-24/R54/Cone/Cone.lean#L30) | A pulled-back local effect with an untouched, orthogonal share has no matrix elements between different values of that share. | — |
| [`AssemblyCone.parity_sq`](../papers/measure-2026-12-24/R54/Cone/Cone.lean#L40) | — | — |
| [`AssemblyCone.flip_twice`](../papers/measure-2026-12-24/R54/Cone/Cone.lean#L52) | — | — |
| [`AssemblyCone.parity_flip`](../papers/measure-2026-12-24/R54/Cone/Cone.lean#L57) | — | — |
| [`AssemblyCone.count_pos`](../papers/measure-2026-12-24/R54/Cone/Cone.lean#L71) | — | — |
| [`AssemblyCone.phase_factor`](../papers/measure-2026-12-24/R54/Cone/Cone.lean#L80) | — | — |
| [`AssemblyCone.read_law`](../papers/measure-2026-12-24/R54/Cone/Cone.lean#L88) | Evaluate the product measurement using only its four relevant entries. | — |
| [`AssemblyCone.blind`](../papers/measure-2026-12-24/R54/Cone/Cone.lean#L105) | Pairing each string with its flip removes all dependence on the phase. | — |
| [`AssemblyCone.normalized`](../papers/measure-2026-12-24/R54/Cone/Cone.lean#L119) | — | — |
| [`AssemblyCone.signal`](../papers/measure-2026-12-24/R54/Cone/Cone.lean#L127) | — | — |
| [`AssemblyCone.deadline_iff`](../papers/measure-2026-12-24/R54/Cone/Cone.lean#L153) | — | — |
| [`AssemblyCone.before`](../papers/measure-2026-12-24/R54/Cone/Cone.lean#L157) | — | — |
| [`AssemblyCone.detectable_iff`](../papers/measure-2026-12-24/R54/Cone/Cone.lean#L168) | — | — |
| [`AssemblyCone.abs_parity`](../papers/measure-2026-12-24/R54/Cone/Cone.lean#L179) | — | — |
| [`AssemblyCone.law_nonneg`](../papers/measure-2026-12-24/R54/Cone/Cone.lean#L184) | — | — |
| [`AssemblyCone.best_possible`](../papers/measure-2026-12-24/R54/Cone/Cone.lean#L194) | — | — |
| [`AssemblyCone.attained`](../papers/measure-2026-12-24/R54/Cone/Cone.lean#L212) | — | — |
| [`AssemblyCone.optimum`](../papers/measure-2026-12-24/R54/Cone/Cone.lean#L227) | The exact optimum at any observation time. The witness after the deadline uses one sign per station and only a parity correction at the sink. | — |
| [`AssemblyCone.causal`](../papers/measure-2026-12-24/R54/Cone/Cone.lean#L266) | — | — |
| [`AssemblyCone.send`](../papers/measure-2026-12-24/R54/Cone/Cone.lean#L276) | — | — |
| [`AssemblyCone.collect`](../papers/measure-2026-12-24/R54/Cone/Cone.lean#L283) | — | — |
| [`AssemblyCone.contact_iff`](../papers/measure-2026-12-24/R54/Cone/Cone.lean#L297) | — | — |
| [`AssemblyCone.contact_deadline`](../papers/measure-2026-12-24/R54/Cone/Cone.lean#L313) | — | — |

## R54.Price.Price

[Open `papers/measure-2026-12-24/R54/Price/Price.lean`](../papers/measure-2026-12-24/R54/Price/Price.lean) · 197 lines · [Study](../papers/measure-2026-12-24/R54/Price/README.md) · [Compiler report](../papers/measure-2026-12-24/R54/Price/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`SequentialPrice.pos_sin`](../papers/measure-2026-12-24/R54/Price/Price.lean#L26) | — | — |
| [`SequentialPrice.pos_cos`](../papers/measure-2026-12-24/R54/Price/Price.lean#L29) | — | — |
| [`SequentialPrice.pos_loss`](../papers/measure-2026-12-24/R54/Price/Price.lean#L32) | — | — |
| [`SequentialPrice.loss_eq`](../papers/measure-2026-12-24/R54/Price/Price.lean#L35) | — | — |
| [`SequentialPrice.price_eq`](../papers/measure-2026-12-24/R54/Price/Price.lean#L39) | — | — |
| [`SequentialPrice.sin_tangent`](../papers/measure-2026-12-24/R54/Price/Price.lean#L43) | — | — |
| [`SequentialPrice.global_tangent`](../papers/measure-2026-12-24/R54/Price/Price.lean#L57) | The same tangent controls every later oscillation. | — |
| [`SequentialPrice.attainable`](../papers/measure-2026-12-24/R54/Price/Price.lean#L69) | — | — |
| [`SequentialPrice.penalty`](../papers/measure-2026-12-24/R54/Price/Price.lean#L75) | If a candidate reaches the target its excess normalized product must cover the square of the phase mismatch. | — |
| [`SequentialPrice.receiver_pos`](../papers/measure-2026-12-24/R54/Price/Price.lean#L94) | — | — |
| [`SequentialPrice.optimal`](../papers/measure-2026-12-24/R54/Price/Price.lean#L104) | — | — |
| [`SequentialPrice.optimal_phase`](../papers/measure-2026-12-24/R54/Price/Price.lean#L111) | — | — |
| [`SequentialPrice.unique_phase`](../papers/measure-2026-12-24/R54/Price/Price.lean#L118) | — | — |
| [`SequentialPrice.phase_exists`](../papers/measure-2026-12-24/R54/Price/Price.lean#L128) | — | — |
| [`SequentialPrice.minimum`](../papers/measure-2026-12-24/R54/Price/Price.lean#L160) | — | — |
| [`SequentialPrice.optimal_loss`](../papers/measure-2026-12-24/R54/Price/Price.lean#L164) | — | — |

## R54.Replicas.Joint

[Open `papers/measure-2026-12-24/R54/Replicas/Joint.lean`](../papers/measure-2026-12-24/R54/Replicas/Joint.lean) · 183 lines · [Study](../papers/measure-2026-12-24/R54/Replicas/README.md) · [Compiler report](../papers/measure-2026-12-24/R54/Replicas/Joint-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Joint.pointwise`](../papers/measure-2026-12-24/R54/Replicas/Joint.lean#L24) | — | — |
| [`Joint.kernel_loss`](../papers/measure-2026-12-24/R54/Replicas/Joint.lean#L31) | — | — |
| [`Joint.joint_moments`](../papers/measure-2026-12-24/R54/Replicas/Joint.lean#L40) | X is the difference of two sign sums. Y is the difference of their squares. The moment result only needs three averages and nonnegative normalized weights. | — |
| [`Joint.arithmetic`](../papers/measure-2026-12-24/R54/Replicas/Joint.lean#L62) | — | — |
| [`Joint.billion`](../papers/measure-2026-12-24/R54/Replicas/Joint.lean#L75) | — | — |
| [`Joint.step`](../papers/measure-2026-12-24/R54/Replicas/Joint.lean#L99) | — | — |
| [`Joint.add_avg`](../papers/measure-2026-12-24/R54/Replicas/Joint.lean#L117) | — | — |
| [`Joint.moments`](../papers/measure-2026-12-24/R54/Replicas/Joint.lean#L125) | — | — |
| [`Joint.register_bound`](../papers/measure-2026-12-24/R54/Replicas/Joint.lean#L153) | — | — |
| [`Joint.register_billion`](../papers/measure-2026-12-24/R54/Replicas/Joint.lean#L162) | — | — |

## R54.Replicas.Replicas

[Open `papers/measure-2026-12-24/R54/Replicas/Replicas.lean`](../papers/measure-2026-12-24/R54/Replicas/Replicas.lean) · 198 lines · [Study](../papers/measure-2026-12-24/R54/Replicas/README.md) · [Compiler report](../papers/measure-2026-12-24/R54/Replicas/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Replicas.calibrated`](../papers/measure-2026-12-24/R54/Replicas/Replicas.lean#L26) | — | — |
| [`Replicas.interference_range`](../papers/measure-2026-12-24/R54/Replicas/Replicas.lean#L33) | — | — |
| [`Replicas.exact_visibility`](../papers/measure-2026-12-24/R54/Replicas/Replicas.lean#L45) | — | — |
| [`Replicas.power_loss`](../papers/measure-2026-12-24/R54/Replicas/Replicas.lean#L65) | — | — |
| [`Replicas.visibility_loss`](../papers/measure-2026-12-24/R54/Replicas/Replicas.lean#L74) | — | — |
| [`Replicas.marginal_bound`](../papers/measure-2026-12-24/R54/Replicas/Replicas.lean#L93) | — | — |
| [`Replicas.exact_marginal_bound`](../papers/measure-2026-12-24/R54/Replicas/Replicas.lean#L104) | — | — |
| [`Replicas.union_bound`](../papers/measure-2026-12-24/R54/Replicas/Replicas.lean#L119) | A finite joint law suffices, including correlated errors. | — |
| [`Replicas.common_bound`](../papers/measure-2026-12-24/R54/Replicas/Replicas.lean#L137) | — | — |
| [`Replicas.numerical`](../papers/measure-2026-12-24/R54/Replicas/Replicas.lean#L148) | — | — |
| [`Replicas.all_records_from_lower`](../papers/measure-2026-12-24/R54/Replicas/Replicas.lean#L161) | q is the actual probability that all records are right. A single bound on the loss for this joint event is applied after taking the union bound. | — |
| [`Replicas.all_records`](../papers/measure-2026-12-24/R54/Replicas/Replicas.lean#L172) | — | — |

## R55.Causal.Signal

[Open `papers/measure-2026-12-24/R55/Causal/Signal.lean`](../papers/measure-2026-12-24/R55/Causal/Signal.lean) · 160 lines · [Study](../papers/measure-2026-12-24/R55/Causal/README.md) · [Compiler report](../papers/measure-2026-12-24/R55/Causal/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Signal.half_contrast`](../papers/measure-2026-12-24/R55/Causal/Signal.lean#L21) | — | — |
| [`Signal.midpoint`](../papers/measure-2026-12-24/R55/Causal/Signal.lean#L27) | — | — |
| [`Signal.exact_minimum`](../papers/measure-2026-12-24/R55/Causal/Signal.lean#L32) | — | — |
| [`Signal.approximate`](../papers/measure-2026-12-24/R55/Causal/Signal.lean#L42) | Even a comparison model with residual input dependence d must pay half the remaining contrast. | — |
| [`Signal.midpoint_separation`](../papers/measure-2026-12-24/R55/Causal/Signal.lean#L48) | — | — |
| [`Signal.full_separation`](../papers/measure-2026-12-24/R55/Causal/Signal.lean#L54) | Full exchange. The false-positive and false-negative probabilities include any misses of the receiver's local measurement. | — |
| [`Signal.transfer_probability`](../papers/measure-2026-12-24/R55/Causal/Signal.lean#L63) | — | — |
| [`Signal.partial_lower`](../papers/measure-2026-12-24/R55/Causal/Signal.lean#L73) | — | — |
| [`Signal.transfer_lower`](../papers/measure-2026-12-24/R55/Causal/Signal.lean#L78) | — | — |
| [`Signal.profile_derivative`](../papers/measure-2026-12-24/R55/Causal/Signal.lean#L87) | — | — |
| [`Signal.profile_integral`](../papers/measure-2026-12-24/R55/Causal/Signal.lean#L93) | — | — |
| [`Signal.central_fraction`](../papers/measure-2026-12-24/R55/Causal/Signal.lean#L99) | — | — |
| [`Signal.central_contrast`](../papers/measure-2026-12-24/R55/Causal/Signal.lean#L106) | The bounds used for the short central slice, allowing a separate binary probability error of two parts in a billion for each input. | — |
| [`Signal.central_separation`](../papers/measure-2026-12-24/R55/Causal/Signal.lean#L115) | — | — |
| [`Signal.sharper_separation`](../papers/measure-2026-12-24/R55/Causal/Signal.lean#L124) | The exact polynomial fraction and the cubic lower sine bound improve the separation at the prescribed midpoint. | — |

## R55.Contact.Contact

[Open `papers/measure-2026-12-24/R55/Contact/Contact.lean`](../papers/measure-2026-12-24/R55/Contact/Contact.lean) · 107 lines · [Study](../papers/measure-2026-12-24/R55/Contact/README.md) · [Compiler report](../papers/measure-2026-12-24/R55/Contact/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`OrderedContact.no_flux`](../papers/measure-2026-12-24/R55/Contact/Contact.lean#L18) | In the velocity eigenbasis only the +- and -+ amplitudes contribute to normal current. Reflection cancels each complex pair. | — |
| [`OrderedContact.eigenbasis`](../papers/measure-2026-12-24/R55/Contact/Contact.lean#L25) | Write the local eigenspinors as (c,s) and (-s,c), and take the velocity matrix to interchange the two spinor entries. | — |
| [`OrderedContact.cancellation`](../papers/measure-2026-12-24/R55/Contact/Contact.lean#L37) | The correction along the other eigenvector cancels the full first-order transport defect, including rotation of the spinor. | — |
| [`OrderedContact.recursion`](../papers/measure-2026-12-24/R55/Contact/Contact.lean#L45) | One step of the higher order construction in the rotating basis. The first row is integrated, while the second row sets the next coefficient. | — |
| [`OrderedContact.normalization`](../papers/measure-2026-12-24/R55/Contact/Contact.lean#L55) | In a common real basis the imaginary correction is orthogonal in the real norm. Normalization never divides by a number below one. | — |
| [`OrderedContact.second`](../papers/measure-2026-12-24/R55/Contact/Contact.lean#L60) | Position of the second rank in a four-body ordered chamber. The two blanks may occur in either order to its right. | — |
| [`OrderedContact.residual`](../papers/measure-2026-12-24/R55/Contact/Contact.lean#L65) | Bounds for the unnormalized one-packet residual coefficient. | — |
| [`OrderedContact.network`](../papers/measure-2026-12-24/R55/Contact/Contact.lean#L78) | Conditional on the integrated residual and preparatory projection bounds. The count includes 4912 extra blank meetings. | — |
| [`OrderedContact.refined_network`](../papers/measure-2026-12-24/R55/Contact/Contact.lean#L83) | — | — |
| [`OrderedContact.obstruction`](../papers/measure-2026-12-24/R55/Contact/Contact.lean#L90) | Final norm bound from the free-flight kernel, band approximation, and the two localization tails. | — |

## R55.Guide.Ordered

[Open `papers/measure-2026-12-24/R55/Guide/Ordered.lean`](../papers/measure-2026-12-24/R55/Guide/Ordered.lean) · 57 lines · [Study](../papers/measure-2026-12-24/R55/Guide/README.md) · [Compiler report](../papers/measure-2026-12-24/R55/Guide/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`OrderedGuide.square`](../papers/measure-2026-12-24/R55/Guide/Ordered.lean#L14) | — | — |
| [`OrderedGuide.energy_current`](../papers/measure-2026-12-24/R55/Guide/Ordered.lean#L19) | — | — |
| [`OrderedGuide.momentum_pressure`](../papers/measure-2026-12-24/R55/Guide/Ordered.lean#L25) | — | — |
| [`OrderedGuide.mass_shell`](../papers/measure-2026-12-24/R55/Guide/Ordered.lean#L31) | — | — |
| [`OrderedGuide.guide_cost`](../papers/measure-2026-12-24/R55/Guide/Ordered.lean#L38) | — | — |
| [`OrderedGuide.success`](../papers/measure-2026-12-24/R55/Guide/Ordered.lean#L44) | — | — |

## R55.Load

[Open `papers/measure-2026-12-24/R55/Load.lean`](../papers/measure-2026-12-24/R55/Load.lean) · 107 lines · [Study](../papers/measure-2026-12-24/R55/README.md) · [Compiler report](../papers/measure-2026-12-24/R55/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Load.continuity`](../papers/measure-2026-12-24/R55/Load.lean#L10) | — | — |
| [`Load.momentum`](../papers/measure-2026-12-24/R55/Load.lean#L13) | — | — |
| [`Load.trace_correction`](../papers/measure-2026-12-24/R55/Load.lean#L16) | — | — |
| [`Load.current_norm`](../papers/measure-2026-12-24/R55/Load.lean#L23) | — | — |
| [`Load.spectral_cap`](../papers/measure-2026-12-24/R55/Load.lean#L35) | — | — |
| [`Load.drive_cap`](../papers/measure-2026-12-24/R55/Load.lean#L40) | — | — |
| [`Load.add_costs`](../papers/measure-2026-12-24/R55/Load.lean#L46) | — | — |
| [`Load.integrated`](../papers/measure-2026-12-24/R55/Load.lean#L56) | — | — |
| [`Load.failure_amplitude`](../papers/measure-2026-12-24/R55/Load.lean#L63) | — | — |
| [`Load.dilution`](../papers/measure-2026-12-24/R55/Load.lean#L76) | — | — |
| [`Load.stored`](../papers/measure-2026-12-24/R55/Load.lean#L79) | — | — |

## R55.Stress.Trace

[Open `papers/measure-2026-12-24/R55/Stress/Trace.lean`](../papers/measure-2026-12-24/R55/Stress/Trace.lean) · 154 lines · [Study](../papers/measure-2026-12-24/R55/Stress/README.md) · [Compiler report](../papers/measure-2026-12-24/R55/Stress/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ClockTrace.trace_jet`](../papers/measure-2026-12-24/R55/Stress/Trace.lean#L21) | Pointwise equal-clock transformation. Here lam = 3 h c\_s², u = q' - lam q and L = u + K q. The argument lap is the spatial Laplacian of q. | — |
| [`ClockTrace.clock_derivative`](../papers/measure-2026-12-24/R55/Stress/Trace.lean#L27) | Differentiating the whole observable needs no derivative of the sound speed. | — |
| [`ClockTrace.energy_rate`](../papers/measure-2026-12-24/R55/Stress/Trace.lean#L38) | The forcing has coefficient one in the norm inequality. The two dissipative terms have independent signs, and the mixed terms cancel. | — |
| [`ClockTrace.integrated_energy`](../papers/measure-2026-12-24/R55/Stress/Trace.lean#L51) | A scalar comparison lemma. Regularize by eps² and remove it by an elementary square comparison, with no division at an energy zero. | — |
| [`ClockTrace.mode_bound`](../papers/measure-2026-12-24/R55/Stress/Trace.lean#L97) | The real Fourier-mode readout bound, uniform in the frequency k. No derivative of h, K or lam is needed once the mode equations are supplied. | — |
| [`ClockTrace.trace_bound`](../papers/measure-2026-12-24/R55/Stress/Trace.lean#L124) | The composed theorem starts directly with a real-mode Raychaudhuri equation, the density-clock velocity and the background identity for K. The source s is half the sum of density and spatial stress trace. | — |

## R56.Branch

[Open `papers/measure-2026-12-24/R56/Branch.lean`](../papers/measure-2026-12-24/R56/Branch.lean) · 124 lines · [Study](../papers/measure-2026-12-24/R56/README.md) · [Compiler report](../papers/measure-2026-12-24/R56/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`FrameBranch.radicand`](../papers/measure-2026-12-24/R56/Branch.lean#L19) | — | — |
| [`FrameBranch.branch_eq`](../papers/measure-2026-12-24/R56/Branch.lean#L23) | — | — |
| [`FrameBranch.rationalized`](../papers/measure-2026-12-24/R56/Branch.lean#L30) | — | — |
| [`FrameBranch.branch_abs`](../papers/measure-2026-12-24/R56/Branch.lean#L37) | — | — |
| [`FrameBranch.remainder_eq`](../papers/measure-2026-12-24/R56/Branch.lean#L46) | Exact factorization avoids differentiating the square root at its endpoint. | — |
| [`FrameBranch.cubic_sharp`](../papers/measure-2026-12-24/R56/Branch.lean#L55) | — | — |
| [`FrameBranch.saturation`](../papers/measure-2026-12-24/R56/Branch.lean#L66) | The constant 3/4 is attained at the allowed lower endpoint. | — |
| [`FrameBranch.cubic`](../papers/measure-2026-12-24/R56/Branch.lean#L77) | — | — |
| [`FrameBranch.shifted`](../papers/measure-2026-12-24/R56/Branch.lean#L83) | — | — |
| [`FrameBranch.weighted_variance`](../papers/measure-2026-12-24/R56/Branch.lean#L98) | — | — |
| [`FrameBranch.root_average`](../papers/measure-2026-12-24/R56/Branch.lean#L106) | — | — |

## R56.Field.Recoil

[Open `papers/measure-2026-12-24/R56/Field/Recoil.lean`](../papers/measure-2026-12-24/R56/Field/Recoil.lean) · 59 lines · [Study](../papers/measure-2026-12-24/R56/Field/README.md) · [Compiler report](../papers/measure-2026-12-24/R56/Field/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Recoil.translate`](../papers/measure-2026-12-24/R56/Field/Recoil.lean#L14) | Translating a centered vector by its mean. Here x and m are squared lengths and y is the scalar product. | — |
| [`Recoil.merge`](../papers/measure-2026-12-24/R56/Field/Recoil.lean#L20) | For independent centered summands, the mixed second-moment terms combine to the trace and squared-covariance terms of the sum. | — |
| [`Recoil.fourth_bound`](../papers/measure-2026-12-24/R56/Field/Recoil.lean#L27) | m = mean length, w = contraction with third cumulant, s = covariance trace, c = trace of squared covariance, d = covariance on the mean, f = contracted fourth cumulant. | — |
| [`Recoil.numeric_cap`](../papers/measure-2026-12-24/R56/Field/Recoil.lean#L42) | — | — |
| [`Recoil.recoil_cost`](../papers/measure-2026-12-24/R56/Field/Recoil.lean#L47) | — | — |

## R56.Selection.Pooling

[Open `papers/measure-2026-12-24/R56/Selection/Pooling.lean`](../papers/measure-2026-12-24/R56/Selection/Pooling.lean) · 143 lines · [Study](../papers/measure-2026-12-24/R56/Selection/README.md) · [Compiler report](../papers/measure-2026-12-24/R56/Selection/Pooling-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`OperationalPooling.increasing`](../papers/measure-2026-12-24/R56/Selection/Pooling.lean#L24) | — | — |
| [`OperationalPooling.weight`](../papers/measure-2026-12-24/R56/Selection/Pooling.lean#L35) | Even if the weights are initially unrestricted, the weight on the right endpoint is unique and strictly between zero and one. | — |
| [`OperationalPooling.coverage`](../papers/measure-2026-12-24/R56/Selection/Pooling.lean#L54) | Sweeping all interior weights is equivalent to covering all interior energies. No continuity of the map from weights to energies is required. | — |
| [`OperationalPooling.affine`](../papers/measure-2026-12-24/R56/Selection/Pooling.lean#L85) | Eliminate the weight. The endpoint identities hold by algebra. | — |
| [`OperationalPooling.slope`](../papers/measure-2026-12-24/R56/Selection/Pooling.lean#L100) | Interior derivatives follow by local substitution of the chord. | — |
| [`OperationalPooling.selection`](../papers/measure-2026-12-24/R56/Selection/Pooling.lean#L112) | Selection on the closed interval, including the constant-rate case. | — |

## R56.Selection.Selection

[Open `papers/measure-2026-12-24/R56/Selection/Selection.lean`](../papers/measure-2026-12-24/R56/Selection/Selection.lean) · 177 lines · [Study](../papers/measure-2026-12-24/R56/Selection/README.md) · [Compiler report](../papers/measure-2026-12-24/R56/Selection/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ContactSelection.curvature`](../papers/measure-2026-12-24/R56/Selection/Selection.lean#L22) | A single nondegenerate probe pair at this energy suffices. | — |
| [`ContactSelection.rate_at`](../papers/measure-2026-12-24/R56/Selection/Selection.lean#L29) | — | — |
| [`ContactSelection.rate_derivative`](../papers/measure-2026-12-24/R56/Selection/Selection.lean#L33) | Derive h' by inverting F' where the rate is positive. | — |
| [`ContactSelection.square_derivative`](../papers/measure-2026-12-24/R56/Selection/Selection.lean#L42) | — | — |
| [`ContactSelection.selected_slope`](../papers/measure-2026-12-24/R56/Selection/Selection.lean#L51) | Pointwise slope of the inverse-square response at a tested energy. | — |
| [`ContactSelection.stability`](../papers/measure-2026-12-24/R56/Selection/Selection.lean#L62) | A uniform error bound on the scaled cancellation residual controls the deviation from the affine squared rate over the full interval. | — |
| [`ContactSelection.selection`](../papers/measure-2026-12-24/R56/Selection/Selection.lean#L86) | The pair can depend on energy. The coefficient κ must be common. | — |
| [`ContactSelection.response_secant`](../papers/measure-2026-12-24/R56/Selection/Selection.lean#L119) | A formula that also determines the response at κ = 0. | — |
| [`ContactSelection.quadratic_residual`](../papers/measure-2026-12-24/R56/Selection/Selection.lean#L149) | A quadratic correction produces an exact residual even if the two laws agree in value and slope at launch. Only local agreement is needed. | — |
| [`ContactSelection.quadratic_fails`](../papers/measure-2026-12-24/R56/Selection/Selection.lean#L160) | — | — |

## R56.Shear.Local

[Open `papers/measure-2026-12-24/R56/Shear/Local.lean`](../papers/measure-2026-12-24/R56/Shear/Local.lean) · 99 lines · [Study](../papers/measure-2026-12-24/R56/Shear/README.md) · [Compiler report](../papers/measure-2026-12-24/R56/Shear/Local-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`LocalCurvature.negative`](../papers/measure-2026-12-24/R56/Shear/Local.lean#L17) | Only positivity of S is needed for this sign implication. | — |
| [`LocalCurvature.amplitude`](../papers/measure-2026-12-24/R56/Shear/Local.lean#L23) | The smallest possible amplitude over residuals bounded by d. | — |
| [`LocalCurvature.attained`](../papers/measure-2026-12-24/R56/Shear/Local.lean#L29) | — | — |
| [`LocalCurvature.upper_bound`](../papers/measure-2026-12-24/R56/Shear/Local.lean#L45) | Quantitative upper bound with no need to assume d is small. | — |
| [`LocalCurvature.robust_negative`](../papers/measure-2026-12-24/R56/Shear/Local.lean#L53) | — | — |
| [`LocalCurvature.constant_saturation`](../papers/measure-2026-12-24/R56/Shear/Local.lean#L63) | Saturation when Ric = 2K g and the scalar profile supplies B and S. | — |
| [`LocalCurvature.constant_ratio`](../papers/measure-2026-12-24/R56/Shear/Local.lean#L68) | — | — |
| [`LocalCurvature.constant_threshold`](../papers/measure-2026-12-24/R56/Shear/Local.lean#L76) | For this family, the exact strict threshold is equivalent to K &lt; 0. | — |

## R56.Shear.Shear

[Open `papers/measure-2026-12-24/R56/Shear/Shear.lean`](../papers/measure-2026-12-24/R56/Shear/Shear.lean) · 124 lines · [Study](../papers/measure-2026-12-24/R56/Shear/README.md) · [Compiler report](../papers/measure-2026-12-24/R56/Shear/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ShearTest.mode_correction`](../papers/measure-2026-12-24/R56/Shear/Shear.lean#L20) | The scalar constraint and the shear norm determine the correction. Only the spectral gap is needed for division. | — |
| [`ShearTest.mode_sign`](../papers/measure-2026-12-24/R56/Shear/Shear.lean#L28) | — | — |
| [`ShearTest.zero_mode_amplitude`](../papers/measure-2026-12-24/R56/Shear/Shear.lean#L40) | — | — |
| [`ShearTest.derivative_r`](../papers/measure-2026-12-24/R56/Shear/Shear.lean#L52) | — | — |
| [`ShearTest.derivative_H`](../papers/measure-2026-12-24/R56/Shear/Shear.lean#L61) | — | — |
| [`ShearTest.relative_evolution`](../papers/measure-2026-12-24/R56/Shear/Shear.lean#L68) | — | — |
| [`ShearTest.dust_constraint`](../papers/measure-2026-12-24/R56/Shear/Shear.lean#L74) | — | — |
| [`ShearTest.dust_gap`](../papers/measure-2026-12-24/R56/Shear/Shear.lean#L80) | — | — |
| [`ShearTest.directional_rates`](../papers/measure-2026-12-24/R56/Shear/Shear.lean#L86) | Both directional evolution equations use the same density. | — |
| [`ShearTest.dust_continuity`](../papers/measure-2026-12-24/R56/Shear/Shear.lean#L96) | — | — |
| [`ShearTest.volume_moments`](../papers/measure-2026-12-24/R56/Shear/Shear.lean#L107) | The proper volume factor t(t+f) weights the two scalar loads. | — |

## R57.Isotropy.Isotropy

[Open `papers/measure-2026-12-24/R57/Isotropy/Isotropy.lean`](../papers/measure-2026-12-24/R57/Isotropy/Isotropy.lean) · 118 lines · [Study](../papers/measure-2026-12-24/R57/Isotropy/README.md) · [Compiler report](../papers/measure-2026-12-24/R57/Isotropy/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`IsotropicResponse.shear_shape`](../papers/measure-2026-12-24/R57/Isotropy/Isotropy.lean#L16) | — | — |
| [`IsotropicResponse.variation`](../papers/measure-2026-12-24/R57/Isotropy/Isotropy.lean#L33) | Group the differentiated exterior product, with S,T denoting the images of the two test directions under L. | — |
| [`IsotropicResponse.contraction`](../papers/measure-2026-12-24/R57/Isotropy/Isotropy.lean#L41) | Eliminate all entries of the two unknown differentiated shear maps. | — |
| [`IsotropicResponse.response`](../papers/measure-2026-12-24/R57/Isotropy/Isotropy.lean#L47) | — | — |
| [`IsotropicResponse.zero_test`](../papers/measure-2026-12-24/R57/Isotropy/Isotropy.lean#L56) | — | — |
| [`IsotropicResponse.slope`](../papers/measure-2026-12-24/R57/Isotropy/Isotropy.lean#L66) | Rate and density differentiated along the same homogeneous curve. | — |
| [`IsotropicResponse.running`](../papers/measure-2026-12-24/R57/Isotropy/Isotropy.lean#L74) | — | — |
| [`IsotropicResponse.constant_on`](../papers/measure-2026-12-24/R57/Isotropy/Isotropy.lean#L82) | — | — |
| [`IsotropicResponse.affine`](../papers/measure-2026-12-24/R57/Isotropy/Isotropy.lean#L91) | The integrated result remains valid when p vanishes or density is not a local coordinate. No division by the expansion rate in this statement. | — |

## R57.Jets.Projection

[Open `papers/measure-2026-12-24/R57/Jets/Projection.lean`](../papers/measure-2026-12-24/R57/Jets/Projection.lean) · 175 lines · [Study](../papers/measure-2026-12-24/R57/README.md) · [Compiler report](../papers/measure-2026-12-24/R57/Jets/Projection-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`JetProjection.axis_value`](../papers/measure-2026-12-24/R57/Jets/Projection.lean#L27) | — | — |
| [`JetProjection.pair_value`](../papers/measure-2026-12-24/R57/Jets/Projection.lean#L30) | — | — |
| [`JetProjection.trace_test`](../papers/measure-2026-12-24/R57/Jets/Projection.lean#L35) | — | — |
| [`JetProjection.six_directions`](../papers/measure-2026-12-24/R57/Jets/Projection.lean#L42) | — | — |
| [`JetProjection.projection`](../papers/measure-2026-12-24/R57/Jets/Projection.lean#L63) | The auxiliary vectors can vary with the chosen direction. | — |
| [`JetProjection.tr_scale`](../papers/measure-2026-12-24/R57/Jets/Projection.lean#L78) | — | — |
| [`JetProjection.mm_scale`](../papers/measure-2026-12-24/R57/Jets/Projection.lean#L81) | — | — |
| [`JetProjection.cross_scale`](../papers/measure-2026-12-24/R57/Jets/Projection.lean#L87) | Polarized cofactor with both input matrices rescaled. | — |
| [`JetProjection.current_scale`](../papers/measure-2026-12-24/R57/Jets/Projection.lean#L95) | — | — |
| [`JetProjection.scale_exists`](../papers/measure-2026-12-24/R57/Jets/Projection.lean#L99) | — | — |
| [`JetProjection.unit_current`](../papers/measure-2026-12-24/R57/Jets/Projection.lean#L102) | — | — |
| [`JetProjection.tr_pair`](../papers/measure-2026-12-24/R57/Jets/Projection.lean#L107) | — | — |
| [`JetProjection.cross_symm`](../papers/measure-2026-12-24/R57/Jets/Projection.lean#L112) | — | — |
| [`JetProjection.mm_affine`](../papers/measure-2026-12-24/R57/Jets/Projection.lean#L117) | — | — |
| [`JetProjection.mm_affine_left`](../papers/measure-2026-12-24/R57/Jets/Projection.lean#L123) | — | — |
| [`JetProjection.tr_plus`](../papers/measure-2026-12-24/R57/Jets/Projection.lean#L129) | — | — |
| [`JetProjection.cross_affine`](../papers/measure-2026-12-24/R57/Jets/Projection.lean#L132) | — | — |
| [`JetProjection.normalized_projection`](../papers/measure-2026-12-24/R57/Jets/Projection.lean#L140) | A varying common normalization. r is its directional derivative. | — |

## R57.Receiver

[Open `papers/measure-2026-12-24/R57/Receiver.lean`](../papers/measure-2026-12-24/R57/Receiver.lean) · 74 lines · [Study](../papers/measure-2026-12-24/R57/README.md) · [Compiler report](../papers/measure-2026-12-24/R57/Receiver-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideResponse.expansion`](../papers/measure-2026-12-24/R57/Receiver.lean#L12) | — | — |
| [`InsideResponse.plateau`](../papers/measure-2026-12-24/R57/Receiver.lean#L21) | — | — |
| [`InsideResponse.calibrated`](../papers/measure-2026-12-24/R57/Receiver.lean#L26) | — | — |
| [`InsideResponse.finite_difference`](../papers/measure-2026-12-24/R57/Receiver.lean#L33) | — | — |
| [`InsideResponse.lasting`](../papers/measure-2026-12-24/R57/Receiver.lean#L44) | t is the true transverse area ratio. r,tObs are measured log time and area. The estimates allow errors correlated with each other and with the sign. | — |
| [`InsideResponse.recover_sign`](../papers/measure-2026-12-24/R57/Receiver.lean#L60) | — | — |

## R58.Reach.Length

[Open `papers/measure-2026-12-24/R58/Reach/Length.lean`](../papers/measure-2026-12-24/R58/Reach/Length.lean) · 95 lines · [Study](../papers/measure-2026-12-24/R58/Reach/README.md) · [Compiler report](../papers/measure-2026-12-24/R58/Reach/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ApertureLength.width_bounds`](../papers/measure-2026-12-24/R58/Reach/Length.lean#L17) | A proper length trapped between two rescalings of a coordinate width gives upper and lower bounds for the logarithm of the reciprocal width. | — |
| [`ApertureLength.width_rate`](../papers/measure-2026-12-24/R58/Reach/Length.lean#L29) | Uniform control on a whole aperture transfers the growth coefficient of the metric exponent to the log of the reciprocal width at any diverging scale. | — |
| [`ApertureLength.log_sq_over_time`](../papers/measure-2026-12-24/R58/Reach/Length.lean#L49) | The squared log divided by time tends to zero through positive values. | — |
| [`ApertureLength.linear`](../papers/measure-2026-12-24/R58/Reach/Length.lean#L60) | Any finite linear growth coefficient gives a vanishing ratio. | — |
| [`ApertureLength.quadratic`](../papers/measure-2026-12-24/R58/Reach/Length.lean#L69) | Any strictly positive quadratic coefficient gives divergence. | — |
| [`ApertureLength.wound`](../papers/measure-2026-12-24/R58/Reach/Length.lean#L81) | At fixed proper length, two uniform metric envelopes with leading coefficient 1/4 suffice for the wound-marker threshold. | — |

## R58.Retention.Retention

[Open `papers/measure-2026-12-24/R58/Retention/Retention.lean`](../papers/measure-2026-12-24/R58/Retention/Retention.lean) · 97 lines · [Study](../papers/measure-2026-12-24/R58/Retention/README.md) · [Compiler report](../papers/measure-2026-12-24/R58/Retention/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`RetainedField.wave_symbol`](../papers/measure-2026-12-24/R58/Retention/Retention.lean#L13) | Coefficient of H'' after clearing 16 s^2 t^4. | — |
| [`RetainedField.wave_drift`](../papers/measure-2026-12-24/R58/Retention/Retention.lean#L19) | Coefficient of H' after clearing 2 s t^3. | — |
| [`RetainedField.angular_ode`](../papers/measure-2026-12-24/R58/Retention/Retention.lean#L25) | The ODE integrand is one complete angle derivative after clearing 4 (1 + z y)^(5/2), where y = sin(theta)^2. | — |
| [`RetainedField.cone_bounds`](../papers/measure-2026-12-24/R58/Retention/Retention.lean#L31) | Pointwise bounds on the integrand of the line kernel. | — |
| [`RetainedField.image_floor`](../papers/measure-2026-12-24/R58/Retention/Retention.lean#L48) | If an image has arrived and the count is at least the interval length minus one, then the total lower bound per unit charge is time independent. | — |
| [`RetainedField.early_kernel`](../papers/measure-2026-12-24/R58/Retention/Retention.lean#L56) | Upper per-charge bound on the early interval, including arbitrary arrival positions and either sign of the error source. | — |
| [`RetainedField.early_margin`](../papers/measure-2026-12-24/R58/Retention/Retention.lean#L70) | Robustness in the finite initial interval. M is nominal positive charge, E is weighted absolute contamination and x is the signed read. | — |
| [`RetainedField.late_margin`](../papers/measure-2026-12-24/R58/Retention/Retention.lean#L76) | Late-time bound after log and square-root estimates. | — |
| [`RetainedField.selector`](../papers/measure-2026-12-24/R58/Retention/Retention.lean#L83) | Remaining signed margin exceeds the saturated selector threshold. | — |

## R58.Use.Use

[Open `papers/measure-2026-12-24/R58/Use/Use.lean`](../papers/measure-2026-12-24/R58/Use/Use.lean) · 76 lines · [Study](../papers/measure-2026-12-24/R58/Use/README.md) · [Compiler report](../papers/measure-2026-12-24/R58/Use/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ClockUse.primitives`](../papers/measure-2026-12-24/R58/Use/Use.lean#L18) | In the clock variable U, these two primitives give b and the reference clock parameter. The denominator stays positive on the arc. | — |
| [`ClockUse.geodesic`](../papers/measure-2026-12-24/R58/Use/Use.lean#L35) | Target metric H² dU² + db². Derivatives here are in the free clock parameter, p = H\_U and k = H\_b. | — |
| [`ClockUse.pullback`](../papers/measure-2026-12-24/R58/Use/Use.lean#L47) | Arbitrary spacetime derivatives p,q. This includes flux and energy, and the same identity with either sign in the metric contraction. | — |
| [`ClockUse.quarter`](../papers/measure-2026-12-24/R58/Use/Use.lean#L52) | — | — |
| [`ClockUse.active_read`](../papers/measure-2026-12-24/R58/Use/Use.lean#L60) | For a reading at U - U\_f ≥ 0.09 with absolute field error ≤ 0.02. | — |
| [`ClockUse.inactive_read`](../papers/measure-2026-12-24/R58/Use/Use.lean#L67) | — | — |

## R59.Cost.Cost

[Open `papers/measure-2026-12-24/R59/Cost/Cost.lean`](../papers/measure-2026-12-24/R59/Cost/Cost.lean) · 52 lines · [Study](../papers/measure-2026-12-24/R59/Cost/README.md) · [Compiler report](../papers/measure-2026-12-24/R59/Cost/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Readout.contrast_eq`](../papers/measure-2026-12-24/R59/Cost/Cost.lean#L11) | — | — |
| [`Readout.pair_bound`](../papers/measure-2026-12-24/R59/Cost/Cost.lean#L17) | — | — |
| [`Readout.centered`](../papers/measure-2026-12-24/R59/Cost/Cost.lean#L28) | — | — |
| [`Readout.rotation`](../papers/measure-2026-12-24/R59/Cost/Cost.lean#L33) | — | — |
| [`Readout.shape_penalty`](../papers/measure-2026-12-24/R59/Cost/Cost.lean#L37) | — | — |
| [`Readout.proper_cost`](../papers/measure-2026-12-24/R59/Cost/Cost.lean#L42) | — | — |

## R59.Limit.Limit

[Open `papers/measure-2026-12-24/R59/Limit/Limit.lean`](../papers/measure-2026-12-24/R59/Limit/Limit.lean) · 59 lines · [Study](../papers/measure-2026-12-24/R59/Limit/README.md) · [Compiler report](../papers/measure-2026-12-24/R59/Limit/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ReadLimit.rare_count`](../papers/measure-2026-12-24/R59/Limit/Limit.lean#L16) | On the event of zero wrong-way extremes, the squared centered count equals (n\*q)^2. Bound that probability by the supplied second moment. | — |
| [`ReadLimit.sparse_count`](../papers/measure-2026-12-24/R59/Limit/Limit.lean#L25) | Use at least half the sparse sites, the Gaussian tail lower bound and the largest allowed correlation. | — |
| [`ReadLimit.cost`](../papers/measure-2026-12-24/R59/Limit/Limit.lean#L42) | Compress the low-mode second moment into the resource budget. | — |
| [`ReadLimit.mean_cost`](../papers/measure-2026-12-24/R59/Limit/Limit.lean#L50) | A freely calibrated uniform position has a separate cost. m is the initial RMS and J the final mean-square offset. | — |

## R59.Recoil.Edge

[Open `papers/measure-2026-12-24/R59/Recoil/Edge.lean`](../papers/measure-2026-12-24/R59/Recoil/Edge.lean) · 110 lines · [Study](../papers/measure-2026-12-24/R59/Recoil/README.md) · [Compiler report](../papers/measure-2026-12-24/R59/Recoil/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`RecoilEdge.momentum`](../papers/measure-2026-12-24/R59/Recoil/Edge.lean#L19) | Dominant extra stress suffices for the momentum inequality. | — |
| [`RecoilEdge.calibration`](../papers/measure-2026-12-24/R59/Recoil/Edge.lean#L33) | Pointwise calibration. Equality holds for h=H, 2j=-rU and V=r²U. | — |
| [`RecoilEdge.witness_deriv`](../papers/measure-2026-12-24/R59/Recoil/Edge.lean#L54) | — | — |
| [`RecoilEdge.edge_bound`](../papers/measure-2026-12-24/R59/Recoil/Edge.lean#L74) | Integrated bound. The derivative assumptions refer to the proper distance coordinate. The endpoints may have different transverse rates. | — |

## R59.Signal.Signal

[Open `papers/measure-2026-12-24/R59/Signal/Signal.lean`](../papers/measure-2026-12-24/R59/Signal/Signal.lean) · 154 lines · [Study](../papers/measure-2026-12-24/R59/Signal/README.md) · [Compiler report](../papers/measure-2026-12-24/R59/Signal/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Signal.source_margin`](../papers/measure-2026-12-24/R59/Signal/Signal.lean#L24) | Uniform wave margin on the support of the coupling. M bounds the solution and err is the absolute change from free propagation. | — |
| [`Signal.integrated_source`](../papers/measure-2026-12-24/R59/Signal/Signal.lean#L33) | Y is the sign-corrected rescaled difference restricted to the gate support. r is sqrt(t). The inner rectangle has area 0.01 \* 0.02. The outside of the gate has zero coupling. | — |
| [`Signal.operator_bound`](../papers/measure-2026-12-24/R59/Signal/Signal.lean#L66) | Bound the linear functional on arbitrary unit launch data. N is the supremum of the L² norm of the scaled difference. | — |
| [`Signal.variance_margin`](../papers/measure-2026-12-24/R59/Signal/Signal.lean#L79) | The centered Gaussian law gives variance eta/2 times the squared functional norm. Here eta = 10^-8. | — |
| [`Signal.probe_difference`](../papers/measure-2026-12-24/R59/Signal/Signal.lean#L88) | Common probe offsets cancel for opposite rotations. | — |
| [`Signal.probe_margin`](../papers/measure-2026-12-24/R59/Signal/Signal.lean#L97) | At unit gain, bound the probe variance after the independent difference noise. Assumes the Fourier integral estimate I ≤ 1.41. | — |
| [`Signal.frequency_ratios`](../papers/measure-2026-12-24/R59/Signal/Signal.lean#L107) | WKB logarithmic derivatives. X is the transverse part of the squared frequency. hp, hpp are the first and second differentiated identities from W² = k² + X, with X' = 2dX. | — |
| [`Signal.mode_rescale`](../papers/measure-2026-12-24/R59/Signal/Signal.lean#L124) | With dt phase speed W, Z = sqrt(W)Y, the expression V equals Z\_s and its t derivative is -W(1+R)Z. Here a is the extra 1/(4t²). The square root u and its derivative are supplied at the point. | — |

## R60.Collect.Collect

[Open `papers/measure-2026-12-24/R60/Collect/Collect.lean`](../papers/measure-2026-12-24/R60/Collect/Collect.lean) · 46 lines · [Study](../papers/measure-2026-12-24/R60/Collect/README.md) · [Compiler report](../papers/measure-2026-12-24/R60/Collect/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Collection.corrected`](../papers/measure-2026-12-24/R60/Collect/Collect.lean#L17) | — | — |
| [`Collection.commuting`](../papers/measure-2026-12-24/R60/Collect/Collect.lean#L31) | — | — |
| [`Collection.partition`](../papers/measure-2026-12-24/R60/Collect/Collect.lean#L37) | — | — |

## R60.Constraint.Constraint

[Open `papers/measure-2026-12-24/R60/Constraint/Constraint.lean`](../papers/measure-2026-12-24/R60/Constraint/Constraint.lean) · 68 lines · [Study](../papers/measure-2026-12-24/R60/Constraint/README.md) · [Compiler report](../papers/measure-2026-12-24/R60/Constraint/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ReadConstraint.scalar_weights`](../papers/measure-2026-12-24/R60/Constraint/Constraint.lean#L16) | For normal scalar velocity p/ψ⁶ and Euclidean gradient magnitude v. The coordinate momentum density is p. | — |
| [`ReadConstraint.square_remainder`](../papers/measure-2026-12-24/R60/Constraint/Constraint.lean#L22) | Each derivative of the weighted Hamiltonian constraint has this remainder upon testing by f²/ψ. | — |
| [`ReadConstraint.tent_forces_trace`](../papers/measure-2026-12-24/R60/Constraint/Constraint.lean#L30) | m is a lower bound on the integrated scalar-gradient contribution. A longitudinal tent with radius 64t/m has core value at least 7/8. X bounds the absolute trace multiplied by the squared conformal factor. | — |
| [`ReadConstraint.global_source`](../papers/measure-2026-12-24/R60/Constraint/Constraint.lean#L43) | Constant mean curvature then requires a global source of at least order m² times the aspect ratio. Here V = a\*t, c ≤ ψ ≤ C. | — |
| [`ReadConstraint.spectral_limit`](../papers/measure-2026-12-24/R60/Constraint/Constraint.lean#L55) | Projection onto the positive Newton eigenfunction. An eigenvalue times the coefficient reaching one is already impossible. | — |

## R60.Reserve.Reserve

[Open `papers/measure-2026-12-24/R60/Reserve/Reserve.lean`](../papers/measure-2026-12-24/R60/Reserve/Reserve.lean) · 127 lines · [Study](../papers/measure-2026-12-24/R60/Reserve/README.md) · [Compiler report](../papers/measure-2026-12-24/R60/Reserve/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ReadReserve.shares_sum`](../papers/measure-2026-12-24/R60/Reserve/Reserve.lean#L22) | A denotes the final rest amount R₁. | — |
| [`ReadReserve.share_mass`](../papers/measure-2026-12-24/R60/Reserve/Reserve.lean#L32) | — | — |
| [`ReadReserve.orthogonal`](../papers/measure-2026-12-24/R60/Reserve/Reserve.lean#L45) | The auxiliary vector (v,e+kJ) is orthogonal to (D,J), has spacelike unit norm and satisfies the temporal component bound. | — |
| [`ReadReserve.stream`](../papers/measure-2026-12-24/R60/Reserve/Reserve.lean#L65) | Use b = ±drift. The spatial flux is ((q+bk)J + b e)/2. Its displayed norm is the Euclidean square in the orthonormal frame. | — |
| [`ReadReserve.dust_split`](../papers/measure-2026-12-24/R60/Reserve/Reserve.lean#L92) | Both stream signs have positive energy and the same normal rest amount A/8 per stream. The expression on the right is its square. | — |
| [`ReadReserve.pair_total`](../papers/measure-2026-12-24/R60/Reserve/Reserve.lean#L109) | Pairwise reconstruction for any one time or spatial component. | — |
| [`ReadReserve.reconstruct`](../papers/measure-2026-12-24/R60/Reserve/Reserve.lean#L114) | Sum over all eight streams for a component Z of the residual pair. V is the matching component of the auxiliary spacelike vector. | — |

## R60.Switch.Switch

[Open `papers/measure-2026-12-24/R60/Switch/Switch.lean`](../papers/measure-2026-12-24/R60/Switch/Switch.lean) · 290 lines · [Study](../papers/measure-2026-12-24/R60/Switch/README.md) · [Compiler report](../papers/measure-2026-12-24/R60/Switch/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ReadWork.columns`](../papers/measure-2026-12-24/R60/Switch/Switch.lean#L20) | Summing the two mean-square columns and the identical low-frequency terms. r₁,r₂ are coefficients of the symmetrized mixed moments. | — |
| [`ReadWork.relative_zero`](../papers/measure-2026-12-24/R60/Switch/Switch.lean#L32) | A vanishing numerator divided by any eventually positive lower bounded function. No convergence of the denominator is required. | — |
| [`ReadWork.clock_error`](../papers/measure-2026-12-24/R60/Switch/Switch.lean#L44) | A response error controlled by an inverse clock and an independent vanishing term. | — |
| [`ReadWork.column_ratio`](../papers/measure-2026-12-24/R60/Switch/Switch.lean#L56) | A first-order error on the sum of the two constant columns becomes a small \*relative\* error even if C diverges. | — |
| [`ReadWork.normalized_work`](../papers/measure-2026-12-24/R60/Switch/Switch.lean#L74) | Main limit. d is the sum of constant-column weights, f the normalized response per column and r the total additive error. The fixed angle gain g is positive. The term δ permits independent chart convergence. | — |
| [`ReadWork.transfer`](../papers/measure-2026-12-24/R60/Switch/Switch.lean#L96) | Given the normalized limit, pass to any scale at which the coefficient C has a positive finite leading constant. Use scale 1 for the loop. | — |
| [`ReadWork.clock_top`](../papers/measure-2026-12-24/R60/Switch/Switch.lean#L118) | — | — |
| [`ReadWork.weight_floor`](../papers/measure-2026-12-24/R60/Switch/Switch.lean#L122) | — | — |
| [`ReadWork.clock_sq_over_time`](../papers/measure-2026-12-24/R60/Switch/Switch.lean#L128) | — | — |
| [`ReadWork.loop_weight`](../papers/measure-2026-12-24/R60/Switch/Switch.lean#L135) | A(t)/t tends to a finite constant in the loop case. | — |
| [`ReadWork.winding_weight`](../papers/measure-2026-12-24/R60/Switch/Switch.lean#L150) | A(t)/t² tends to 1/4 for winding. | — |
| [`ReadWork.loop_work`](../papers/measure-2026-12-24/R60/Switch/Switch.lean#L163) | The same normalized work equation yields the finite loop limit. | — |
| [`ReadWork.winding_work`](../papers/measure-2026-12-24/R60/Switch/Switch.lean#L173) | The winding asymptote and divergence. D is this protocol's extra field energy. The proof uses positivity of its leading shape energy. | — |
| [`ReadWork.finite_moments`](../papers/measure-2026-12-24/R60/Switch/Switch.lean#L193) | Turning a fixed mixed moment r and position second moment q into the first-order bound needed by column\_ratio. | — |
| [`ReadWork.gain_noise`](../papers/measure-2026-12-24/R60/Switch/Switch.lean#L203) | Product for the two-cube detector family, including the contribution of the probe momentum noise in c. This is a statement about this read. | — |
| [`ReadWork.product_floor`](../papers/measure-2026-12-24/R60/Switch/Switch.lean#L207) | — | — |
| [`ReadWork.homogeneous`](../papers/measure-2026-12-24/R60/Switch/Switch.lean#L220) | Uniform target rotation preserves every stress bilinear in derivative directions (x,y) and (u,v). | — |
| [`ReadWork.edge`](../papers/measure-2026-12-24/R60/Switch/Switch.lean#L228) | Spatially varying rotation leaves a square term and a mixed term. A constant input has x=y=0, so the square term remains. | — |
| [`ReadWork.plateau_jump`](../papers/measure-2026-12-24/R60/Switch/Switch.lean#L234) | — | — |
| [`ReadWork.full_exchange`](../papers/measure-2026-12-24/R60/Switch/Switch.lean#L242) | — | — |
| [`ReadWork.vacuum_blocks`](../papers/measure-2026-12-24/R60/Switch/Switch.lean#L250) | The scalar 2 × 2 case of U Σ U† = Σ in the sign basis. The diagonal covariance corrections are quadratic in the off-diagonal entries. The upper off-diagonal correction contains exactly one. | — |

## R61.Aperture.Aperture

[Open `papers/measure-2026-12-24/R61/Aperture/Aperture.lean`](../papers/measure-2026-12-24/R61/Aperture/Aperture.lean) · 99 lines · [Study](../papers/measure-2026-12-24/R61/README.md) · [Compiler report](../papers/measure-2026-12-24/R61/Aperture/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`DriveBall.odd0`](../papers/measure-2026-12-24/R61/Aperture/Aperture.lean#L16) | — | — |
| [`DriveBall.odd2`](../papers/measure-2026-12-24/R61/Aperture/Aperture.lean#L19) | — | — |
| [`DriveBall.even2`](../papers/measure-2026-12-24/R61/Aperture/Aperture.lean#L24) | — | — |
| [`DriveBall.fourth_order`](../papers/measure-2026-12-24/R61/Aperture/Aperture.lean#L27) | — | — |
| [`DriveBall.cone_bound`](../papers/measure-2026-12-24/R61/Aperture/Aperture.lean#L35) | — | — |
| [`DriveBall.uniform_error`](../papers/measure-2026-12-24/R61/Aperture/Aperture.lean#L41) | — | — |
| [`DriveBall.aperture`](../papers/measure-2026-12-24/R61/Aperture/Aperture.lean#L50) | — | — |
| [`DriveBall.contrast`](../papers/measure-2026-12-24/R61/Aperture/Aperture.lean#L55) | — | — |
| [`DriveBall.threshold`](../papers/measure-2026-12-24/R61/Aperture/Aperture.lean#L63) | — | — |
| [`DriveBall.charge`](../papers/measure-2026-12-24/R61/Aperture/Aperture.lean#L70) | — | — |
| [`DriveBall.recovery`](../papers/measure-2026-12-24/R61/Aperture/Aperture.lean#L75) | — | — |
| [`DriveBall.vanishing`](../papers/measure-2026-12-24/R61/Aperture/Aperture.lean#L79) | — | — |

## R61.Curvature.Curvature

[Open `papers/measure-2026-12-24/R61/Curvature/Curvature.lean`](../papers/measure-2026-12-24/R61/Curvature/Curvature.lean) · 63 lines · [Study](../papers/measure-2026-12-24/R61/README.md) · [Compiler report](../papers/measure-2026-12-24/R61/Curvature/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Response.invariant_form`](../papers/measure-2026-12-24/R61/Curvature/Curvature.lean#L13) | — | — |
| [`Response.unit_embedding`](../papers/measure-2026-12-24/R61/Curvature/Curvature.lean#L15) | — | — |
| [`Response.transport`](../papers/measure-2026-12-24/R61/Curvature/Curvature.lean#L21) | — | — |
| [`Response.launch_energy`](../papers/measure-2026-12-24/R61/Curvature/Curvature.lean#L25) | — | — |
| [`Response.blank_degeneracy`](../papers/measure-2026-12-24/R61/Curvature/Curvature.lean#L30) | — | — |
| [`Response.signed`](../papers/measure-2026-12-24/R61/Curvature/Curvature.lean#L32) | — | — |
| [`Response.consistency`](../papers/measure-2026-12-24/R61/Curvature/Curvature.lean#L37) | — | — |
| [`Response.reversible`](../papers/measure-2026-12-24/R61/Curvature/Curvature.lean#L43) | — | — |
| [`Response.order`](../papers/measure-2026-12-24/R61/Curvature/Curvature.lean#L49) | — | — |

## R61.Exchange.Exchange

[Open `papers/measure-2026-12-24/R61/Exchange/Exchange.lean`](../papers/measure-2026-12-24/R61/Exchange/Exchange.lean) · 137 lines · [Study](../papers/measure-2026-12-24/R61/Exchange/README.md) · [Compiler report](../papers/measure-2026-12-24/R61/Exchange/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`DriveExchange.legendre`](../papers/measure-2026-12-24/R61/Exchange/Exchange.lean#L16) | Velocity Legendre transform at one orthonormal frame. c and k are controller velocities, x and y are covariant field velocities. The canonical C momentum is c-K\*(M\*y-B\*x). | — |
| [`DriveExchange.frame_change`](../papers/measure-2026-12-24/R61/Exchange/Exchange.lean#L24) | The derivatives of a rotated field include the extra angular velocity r. Changing A by r restores covariant transformation. | — |
| [`DriveExchange.current_invariant`](../papers/measure-2026-12-24/R61/Exchange/Exchange.lean#L31) | — | — |
| [`DriveExchange.current_derivative`](../papers/measure-2026-12-24/R61/Exchange/Exchange.lean#L40) | One diagonal direction in normal coordinates. p,q are first partials, r,s are the corresponding second partials, a and z are A and its derivative. The product rule for the current yields JF dotted with D²F. | — |
| [`DriveExchange.commutator`](../papers/measure-2026-12-24/R61/Exchange/Exchange.lean#L47) | Two partial derivatives, with mixed second derivatives already canceled. w is dA in the ordered directions. | — |
| [`DriveExchange.stress_exchange`](../papers/measure-2026-12-24/R61/Exchange/Exchange.lean#L54) | One term in a field stress divergence and the opposite controller term. x,y denote the mu covariant derivative pair. w = ku\*cv-kv\*cu. | — |
| [`DriveExchange.power`](../papers/measure-2026-12-24/R61/Exchange/Exchange.lean#L64) | With j^t = -jt, j^x = jx, these are the two wave sources. The controller matrix maps them back to the exchanged covector. | — |
| [`DriveExchange.source_coercive`](../papers/measure-2026-12-24/R61/Exchange/Exchange.lean#L73) | Quantitative control of both current components from the sources. | — |
| [`DriveExchange.zero_sources`](../papers/measure-2026-12-24/R61/Exchange/Exchange.lean#L89) | — | — |
| [`DriveExchange.curl`](../papers/measure-2026-12-24/R61/Exchange/Exchange.lean#L104) | Curl of j/R where R=M²+B², with denominators cleared. This equality also holds at zeros, but division there is not allowed. | — |
| [`DriveExchange.angular_bound`](../papers/measure-2026-12-24/R61/Exchange/Exchange.lean#L115) | — | — |
| [`DriveExchange.chord`](../papers/measure-2026-12-24/R61/Exchange/Exchange.lean#L120) | Holonomy rotates a two-component vector. | — |

## R61.Quantum.Quantum

[Open `papers/measure-2026-12-24/R61/Quantum/Quantum.lean`](../papers/measure-2026-12-24/R61/Quantum/Quantum.lean) · 63 lines · [Study](../papers/measure-2026-12-24/R61/Quantum/README.md) · [Compiler report](../papers/measure-2026-12-24/R61/Quantum/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`QuantumPump.resonance`](../papers/measure-2026-12-24/R61/Quantum/Quantum.lean#L13) | — | — |
| [`QuantumPump.edge_loss`](../papers/measure-2026-12-24/R61/Quantum/Quantum.lean#L16) | — | — |
| [`QuantumPump.adjacent_average`](../papers/measure-2026-12-24/R61/Quantum/Quantum.lean#L20) | — | — |
| [`QuantumPump.bare_floor`](../papers/measure-2026-12-24/R61/Quantum/Quantum.lean#L24) | — | — |
| [`QuantumPump.compressed`](../papers/measure-2026-12-24/R61/Quantum/Quantum.lean#L39) | — | — |
| [`QuantumPump.reuse_loss`](../papers/measure-2026-12-24/R61/Quantum/Quantum.lean#L48) | — | — |

## R61.Unmask.Unmask

[Open `papers/measure-2026-12-24/R61/Unmask/Unmask.lean`](../papers/measure-2026-12-24/R61/Unmask/Unmask.lean) · 87 lines · [Study](../papers/measure-2026-12-24/R61/Unmask/README.md) · [Compiler report](../papers/measure-2026-12-24/R61/Unmask/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Unmask.flux_closure`](../papers/measure-2026-12-24/R61/Unmask/Unmask.lean#L16) | One component of the traced third moment. F is signed energy flux, r the inverse Lorentz factor. A stationary stream has zero F. | — |
| [`Unmask.stress_jet`](../papers/measure-2026-12-24/R61/Unmask/Unmask.lean#L31) | Difference of normal stress-trace derivatives for a scalar and the signed dust. B2 is the gradient norm squared, T its expansion contraction, W the signed fourth moment contracted with expansion. L and P are a div b and b ·… | — |
| [`Unmask.collar`](../papers/measure-2026-12-24/R61/Unmask/Unmask.lean#L41) | Outgoing collar. Strip off the common factor λ ψ⁻¹⁰. U is the first spatial derivative, V its derivative, l = ψ'/ψ. | — |
| [`Unmask.absorb`](../papers/measure-2026-12-24/R61/Unmask/Unmask.lean#L49) | The integrating factor absorbs the unknown lower-order term E. F, D are the weighted square and its derivative. | — |
| [`Unmask.edge_detection`](../papers/measure-2026-12-24/R61/Unmask/Unmask.lean#L55) | G is the exponentially weighted square, Y the weighted curvature derivative. Only data on one short face segment enter. | — |
| [`Unmask.midpoint`](../papers/measure-2026-12-24/R61/Unmask/Unmask.lean#L70) | At the symmetric midpoint U = -u', V = v', P = ψ⁻¹⁰. E is the signed stress derivative remainder divided by λ. | — |

## R62.Launch.Launch

[Open `papers/measure-2026-12-24/R62/Launch/Launch.lean`](../papers/measure-2026-12-24/R62/Launch/Launch.lean) · 65 lines · [Study](../papers/measure-2026-12-24/R62/README.md) · [Compiler report](../papers/measure-2026-12-24/R62/Launch/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`RemoteLaunch.separate`](../papers/measure-2026-12-24/R62/Launch/Launch.lean#L9) | — | — |
| [`RemoteLaunch.travel`](../papers/measure-2026-12-24/R62/Launch/Launch.lean#L16) | — | — |
| [`RemoteLaunch.odd_wave`](../papers/measure-2026-12-24/R62/Launch/Launch.lean#L24) | — | — |
| [`RemoteLaunch.full_rank`](../papers/measure-2026-12-24/R62/Launch/Launch.lean#L27) | — | — |
| [`RemoteLaunch.onto_conservation`](../papers/measure-2026-12-24/R62/Launch/Launch.lean#L36) | Pointwise conservation after differentiating the stress identity. d is the differential of the field map, z its tension. | — |
| [`RemoteLaunch.two_realizations`](../papers/measure-2026-12-24/R62/Launch/Launch.lean#L46) | Two surjective presentations of a measured bilinear form with the same kernel give a pointwise isometry via any right inverse. | — |
| [`RemoteLaunch.common_report`](../papers/measure-2026-12-24/R62/Launch/Launch.lean#L53) | — | — |

## R62.Median.Interval

[Open `papers/measure-2026-12-24/R62/Median/Interval.lean`](../papers/measure-2026-12-24/R62/Median/Interval.lean) · 75 lines · [Study](../papers/measure-2026-12-24/R62/Median/README.md) · [Compiler report](../papers/measure-2026-12-24/R62/Median/Interval-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ReadInterval.block`](../papers/measure-2026-12-24/R62/Median/Interval.lean#L14) | — | — |
| [`ReadInterval.exact_range`](../papers/measure-2026-12-24/R62/Median/Interval.lean#L19) | — | — |
| [`ReadInterval.rejection`](../papers/measure-2026-12-24/R62/Median/Interval.lean#L54) | — | — |
| [`ReadInterval.surprising_sign`](../papers/measure-2026-12-24/R62/Median/Interval.lean#L61) | — | — |

## R62.Median.Median

[Open `papers/measure-2026-12-24/R62/Median/Median.lean`](../papers/measure-2026-12-24/R62/Median/Median.lean) · 75 lines · [Study](../papers/measure-2026-12-24/R62/Median/README.md) · [Compiler report](../papers/measure-2026-12-24/R62/Median/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ReadMedian.char_factor`](../papers/measure-2026-12-24/R62/Median/Median.lean#L13) | — | — |
| [`ReadMedian.bracket`](../papers/measure-2026-12-24/R62/Median/Median.lean#L17) | — | — |
| [`ReadMedian.recover`](../papers/measure-2026-12-24/R62/Median/Median.lean#L28) | — | — |
| [`ReadMedian.derivative`](../papers/measure-2026-12-24/R62/Median/Median.lean#L33) | — | — |
| [`ReadMedian.candidates`](../papers/measure-2026-12-24/R62/Median/Median.lean#L41) | — | — |
| [`ReadMedian.no_negative_spaceform`](../papers/measure-2026-12-24/R62/Median/Median.lean#L51) | — | — |
| [`ReadMedian.error`](../papers/measure-2026-12-24/R62/Median/Median.lean#L54) | — | — |
| [`ReadMedian.double_axis`](../papers/measure-2026-12-24/R62/Median/Median.lean#L61) | — | — |

## R62.Meter.Meter

[Open `papers/measure-2026-12-24/R62/Meter/Meter.lean`](../papers/measure-2026-12-24/R62/Meter/Meter.lean) · 78 lines · [Study](../papers/measure-2026-12-24/R62/Meter/README.md) · [Compiler report](../papers/measure-2026-12-24/R62/Meter/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`SurfaceMeter.opposite`](../papers/measure-2026-12-24/R62/Meter/Meter.lean#L13) | — | — |
| [`SurfaceMeter.calibration`](../papers/measure-2026-12-24/R62/Meter/Meter.lean#L19) | — | — |
| [`SurfaceMeter.fallback`](../papers/measure-2026-12-24/R62/Meter/Meter.lean#L24) | — | — |
| [`SurfaceMeter.numerator_error`](../papers/measure-2026-12-24/R62/Meter/Meter.lean#L37) | — | — |
| [`SurfaceMeter.polarize`](../papers/measure-2026-12-24/R62/Meter/Meter.lean#L45) | — | — |
| [`SurfaceMeter.pencil`](../papers/measure-2026-12-24/R62/Meter/Meter.lean#L50) | Input bounds on unit-vector quadratic forms give a uniform generalized Rayleigh quotient error. | — |
| [`SurfaceMeter.extreme_sum`](../papers/measure-2026-12-24/R62/Meter/Meter.lean#L67) | — | — |

## R62.Pairs.Pairs

[Open `papers/measure-2026-12-24/R62/Pairs/Pairs.lean`](../papers/measure-2026-12-24/R62/Pairs/Pairs.lean) · 84 lines · [Study](../papers/measure-2026-12-24/R62/Pairs/README.md) · [Compiler report](../papers/measure-2026-12-24/R62/Pairs/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ReadPairs.unpair`](../papers/measure-2026-12-24/R62/Pairs/Pairs.lean#L11) | — | — |
| [`ReadPairs.unique_count`](../papers/measure-2026-12-24/R62/Pairs/Pairs.lean#L16) | — | — |
| [`ReadPairs.jump_bound`](../papers/measure-2026-12-24/R62/Pairs/Pairs.lean#L20) | — | — |
| [`ReadPairs.polarization`](../papers/measure-2026-12-24/R62/Pairs/Pairs.lean#L25) | — | — |
| [`ReadPairs.trace`](../papers/measure-2026-12-24/R62/Pairs/Pairs.lean#L35) | — | — |
| [`ReadPairs.straddle`](../papers/measure-2026-12-24/R62/Pairs/Pairs.lean#L38) | — | — |
| [`ReadPairs.four_d`](../papers/measure-2026-12-24/R62/Pairs/Pairs.lean#L47) | — | — |
| [`ReadPairs.tangent_test`](../papers/measure-2026-12-24/R62/Pairs/Pairs.lean#L52) | — | — |
| [`ReadPairs.stable`](../papers/measure-2026-12-24/R62/Pairs/Pairs.lean#L56) | — | — |
| [`ReadPairs.large_dimension`](../papers/measure-2026-12-24/R62/Pairs/Pairs.lean#L65) | — | — |

## R62.Rank.Rank

[Open `papers/measure-2026-12-24/R62/Rank/Rank.lean`](../papers/measure-2026-12-24/R62/Rank/Rank.lean) · 80 lines · [Study](../papers/measure-2026-12-24/R62/Rank/README.md) · [Compiler report](../papers/measure-2026-12-24/R62/Rank/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`SurfaceRank.pullback_det`](../papers/measure-2026-12-24/R62/Rank/Rank.lean#L17) | The determinant of the positive Ricci tensor h is measured as a bilinear form. J is the differential of the map to the target. | — |
| [`SurfaceRank.full_rank`](../papers/measure-2026-12-24/R62/Rank/Rank.lean#L22) | — | — |
| [`SurfaceRank.block_det`](../papers/measure-2026-12-24/R62/Rank/Rank.lean#L31) | Determinant after deleting the radial row and column of Ric(h). F = f² / 2, where f is the curvature coefficient of the connection. p,q are half the two derivatives of f. | — |
| [`SurfaceRank.exceptional`](../papers/measure-2026-12-24/R62/Rank/Rank.lean#L43) | — | — |
| [`SurfaceRank.generic_rank`](../papers/measure-2026-12-24/R62/Rank/Rank.lean#L53) | At most two exceptional positive squared radii. | — |
| [`SurfaceRank.factor`](../papers/measure-2026-12-24/R62/Rank/Rank.lean#L68) | The Newton operator bound from a source supported in the radius-two ball gives an explicit interval for the initial conformal factor. | — |

## R62.Rival.Rival

[Open `papers/measure-2026-12-24/R62/Rival/Rival.lean`](../papers/measure-2026-12-24/R62/Rival/Rival.lean) · 82 lines · [Study](../papers/measure-2026-12-24/R62/Rival/README.md) · [Compiler report](../papers/measure-2026-12-24/R62/Rival/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Rival.low_coefficients`](../papers/measure-2026-12-24/R62/Rival/Rival.lean#L19) | The constant and linear coefficients after reducing the determinant. | — |
| [`Rival.equal_cubes`](../papers/measure-2026-12-24/R62/Rival/Rival.lean#L30) | Uniqueness of the real cube root by sum of squares. | — |
| [`Rival.unique`](../papers/measure-2026-12-24/R62/Rival/Rival.lean#L37) | The three scalar observations determine all three unknowns. | — |
| [`Rival.inverse`](../papers/measure-2026-12-24/R62/Rival/Rival.lean#L52) | The inversion with its denominator cleared. | — |
| [`Rival.tangent_test`](../papers/measure-2026-12-24/R62/Rival/Rival.lean#L56) | The extra condition for a tangent receiver. | — |
| [`Rival.screw`](../papers/measure-2026-12-24/R62/Rival/Rival.lean#L63) | Unmarked flat total target in screw coordinates, multiplied by D. | — |
| [`Rival.pitch`](../papers/measure-2026-12-24/R62/Rival/Rival.lean#L71) | The helix base has positive curvature for nonzero pitch. | — |

## R63.Cost.Cost

[Open `papers/measure-2026-12-24/R63/Cost/Cost.lean`](../papers/measure-2026-12-24/R63/Cost/Cost.lean) · 71 lines · [Study](../papers/measure-2026-12-24/R63/Cost/README.md) · [Compiler report](../papers/measure-2026-12-24/R63/Cost/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ReaderCost.mean_bound`](../papers/measure-2026-12-24/R63/Cost/Cost.lean#L14) | Average the bound on 1-cos θ. u is cos θ, e is dimensionless action. | — |
| [`ReaderCost.three_levels`](../papers/measure-2026-12-24/R63/Cost/Cost.lean#L30) | Balanced opposite phases. u and v are their common real part and opposite imaginary components, p is the combined excited population. | — |
| [`ReaderCost.size_bound`](../papers/measure-2026-12-24/R63/Cost/Cost.lean#L40) | Combine a mean bound with 2G sqrt(1-χ) E ≤ χ R. Here b is the factor 2G sqrt(1-χ) and r denotes χ R. | — |
| [`ReaderCost.shell`](../papers/measure-2026-12-24/R63/Cost/Cost.lean#L50) | The lapse perturbation p ↦ p+u in the zero-radial-pressure model. The rational identity is expressed after clearing both denominators. | — |
| [`ReaderCost.positive_density`](../papers/measure-2026-12-24/R63/Cost/Cost.lean#L53) | — | — |
| [`ReaderCost.small_pressure`](../papers/measure-2026-12-24/R63/Cost/Cost.lean#L57) | — | — |

## R63.Echo.Echo

[Open `papers/measure-2026-12-24/R63/Echo/Echo.lean`](../papers/measure-2026-12-24/R63/Echo/Echo.lean) · 45 lines · [Study](../papers/measure-2026-12-24/R63/Echo/README.md) · [Compiler report](../papers/measure-2026-12-24/R63/Echo/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ShearEcho.translated`](../papers/measure-2026-12-24/R63/Echo/Echo.lean#L9) | Constant and position terms in the translated Schrödinger equation. The terms with the spatial derivative cancel directly. | — |
| [`ShearEcho.return_path`](../papers/measure-2026-12-24/R63/Echo/Echo.lean#L15) | — | — |
| [`ShearEcho.boundary`](../papers/measure-2026-12-24/R63/Echo/Echo.lean#L18) | — | — |
| [`ShearEcho.cancel`](../papers/measure-2026-12-24/R63/Echo/Echo.lean#L21) | — | — |
| [`ShearEcho.response`](../papers/measure-2026-12-24/R63/Echo/Echo.lean#L24) | — | — |
| [`ShearEcho.gain`](../papers/measure-2026-12-24/R63/Echo/Echo.lean#L29) | — | — |
| [`ShearEcho.same_shape`](../papers/measure-2026-12-24/R63/Echo/Echo.lean#L35) | — | — |

## R63.Memory.Memory

[Open `papers/measure-2026-12-24/R63/Memory/Memory.lean`](../papers/measure-2026-12-24/R63/Memory/Memory.lean) · 98 lines · [Study](../papers/measure-2026-12-24/R63/Memory/README.md) · [Compiler report](../papers/measure-2026-12-24/R63/Memory/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`MaterialRecord.work`](../papers/measure-2026-12-24/R63/Memory/Memory.lean#L10) | E is energy per initial volume. A, B and C are its V, u and r partials. | — |
| [`MaterialRecord.constraint_rate`](../papers/measure-2026-12-24/R63/Memory/Memory.lean#L16) | Derivative in τ, with dτ = dt/V, of the constraint residual. L and J are the strain derivatives of E. | — |
| [`MaterialRecord.gradient_rate`](../papers/measure-2026-12-24/R63/Memory/Memory.lean#L28) | — | — |
| [`MaterialRecord.shape_rate`](../papers/measure-2026-12-24/R63/Memory/Memory.lean#L31) | — | — |
| [`MaterialRecord.restoring`](../papers/measure-2026-12-24/R63/Memory/Memory.lean#L35) | — | — |
| [`MaterialRecord.green`](../papers/measure-2026-12-24/R63/Memory/Memory.lean#L39) | — | — |
| [`MaterialRecord.score`](../papers/measure-2026-12-24/R63/Memory/Memory.lean#L46) | — | — |
| [`MaterialRecord.symmetric_score`](../papers/measure-2026-12-24/R63/Memory/Memory.lean#L58) | — | — |
| [`MaterialRecord.residual`](../papers/measure-2026-12-24/R63/Memory/Memory.lean#L61) | — | — |
| [`MaterialRecord.mimic`](../papers/measure-2026-12-24/R63/Memory/Memory.lean#L64) | — | — |
| [`MaterialRecord.fixed_sector`](../papers/measure-2026-12-24/R63/Memory/Memory.lean#L71) | — | — |

## R63.Sampling.Sampling

[Open `papers/measure-2026-12-24/R63/Sampling/Sampling.lean`](../papers/measure-2026-12-24/R63/Sampling/Sampling.lean) · 78 lines · [Study](../papers/measure-2026-12-24/R63/Sampling/README.md) · [Compiler report](../papers/measure-2026-12-24/R63/Sampling/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`DustSampler.trace_density`](../papers/measure-2026-12-24/R63/Sampling/Sampling.lean#L14) | — | — |
| [`DustSampler.trace_subtraction`](../papers/measure-2026-12-24/R63/Sampling/Sampling.lean#L18) | — | — |
| [`DustSampler.directional_error`](../papers/measure-2026-12-24/R63/Sampling/Sampling.lean#L24) | — | — |
| [`DustSampler.echo_cancel`](../papers/measure-2026-12-24/R63/Sampling/Sampling.lean#L32) | — | — |
| [`DustSampler.echo_error`](../papers/measure-2026-12-24/R63/Sampling/Sampling.lean#L38) | — | — |
| [`DustSampler.warped_spatial`](../papers/measure-2026-12-24/R63/Sampling/Sampling.lean#L44) | — | — |
| [`DustSampler.first_integral`](../papers/measure-2026-12-24/R63/Sampling/Sampling.lean#L51) | — | — |
| [`DustSampler.signed_margin`](../papers/measure-2026-12-24/R63/Sampling/Sampling.lean#L57) | — | — |

## R63.Subtract.Subtract

[Open `papers/measure-2026-12-24/R63/Subtract/Subtract.lean`](../papers/measure-2026-12-24/R63/Subtract/Subtract.lean) · 56 lines · [Study](../papers/measure-2026-12-24/R63/Subtract/README.md) · [Compiler report](../papers/measure-2026-12-24/R63/Subtract/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ReaderSubtraction.diameter`](../papers/measure-2026-12-24/R63/Subtract/Subtract.lean#L10) | Models give total observations as functions of direction v. Each unknown nonnegative residual vanishes in a possibly different direction. The common calibrated contribution grows with slope at least m. | — |
| [`ReaderSubtraction.unique`](../papers/measure-2026-12-24/R63/Subtract/Subtract.lean#L23) | — | — |
| [`ReaderSubtraction.residual`](../papers/measure-2026-12-24/R63/Subtract/Subtract.lean#L31) | — | — |
| [`ReaderSubtraction.fluid`](../papers/measure-2026-12-24/R63/Subtract/Subtract.lean#L37) | — | — |
| [`ReaderSubtraction.dust_limit`](../papers/measure-2026-12-24/R63/Subtract/Subtract.lean#L45) | — | — |

## R63.Velocity.Velocity

[Open `papers/measure-2026-12-24/R63/Velocity/Velocity.lean`](../papers/measure-2026-12-24/R63/Velocity/Velocity.lean) · 101 lines · [Study](../papers/measure-2026-12-24/R63/Velocity/README.md) · [Compiler report](../papers/measure-2026-12-24/R63/Velocity/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`WeightVelocity.time_profile`](../papers/measure-2026-12-24/R63/Velocity/Velocity.lean#L19) | d = c⁻² and 1 + 2d = b⁻². The Lorentz factors share one time profile. | — |
| [`WeightVelocity.continuity`](../papers/measure-2026-12-24/R63/Velocity/Velocity.lean#L24) | Logarithmic derivative of the common time-dependent mass factor. | — |
| [`WeightVelocity.common_kernel`](../papers/measure-2026-12-24/R63/Velocity/Velocity.lean#L31) | The chosen expansion enforces Ric\_xx/a² = density/2. | — |
| [`WeightVelocity.weighted_square`](../papers/measure-2026-12-24/R63/Velocity/Velocity.lean#L37) | Weighted Cauchy for the precise rank-one subtraction on (t,y,z). | — |
| [`WeightVelocity.residual_floor`](../papers/measure-2026-12-24/R63/Velocity/Velocity.lean#L49) | Both tilts leave a strictly positive three-dimensional residual. | — |
| [`WeightVelocity.y_scalar`](../papers/measure-2026-12-24/R63/Velocity/Velocity.lean#L62) | — | — |
| [`WeightVelocity.z_scalar`](../papers/measure-2026-12-24/R63/Velocity/Velocity.lean#L67) | — | — |
| [`WeightVelocity.shear_kernel`](../papers/measure-2026-12-24/R63/Velocity/Velocity.lean#L73) | The shear evolution keeps the off-diagonal spatial Ricci entry zero. | — |
| [`WeightVelocity.shear_y_scalar`](../papers/measure-2026-12-24/R63/Velocity/Velocity.lean#L79) | — | — |
| [`WeightVelocity.shear_z_scalar`](../papers/measure-2026-12-24/R63/Velocity/Velocity.lean#L84) | — | — |

## R64.Clock.Clock

[Open `papers/measure-2026-12-24/R64/Clock/Clock.lean`](../papers/measure-2026-12-24/R64/Clock/Clock.lean) · 74 lines · [Study](../papers/measure-2026-12-24/R64/Clock/README.md) · [Compiler report](../papers/measure-2026-12-24/R64/Clock/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`VolumeClock.kinetic`](../papers/measure-2026-12-24/R64/Clock/Clock.lean#L14) | Velocities in lapse V. W is the logarithmic volume velocity. | — |
| [`VolumeClock.legendre`](../papers/measure-2026-12-24/R64/Clock/Clock.lean#L19) | Legendre transform in the same lapse. B is the entire potential. | — |
| [`VolumeClock.reduced_root`](../papers/measure-2026-12-24/R64/Clock/Clock.lean#L27) | Only the expanding root gives the stated sign. | — |
| [`VolumeClock.response`](../papers/measure-2026-12-24/R64/Clock/Clock.lean#L38) | Derivative of 2W/(3V) at fixed V, using the differentiated constraint. | — |
| [`VolumeClock.proper_time`](../papers/measure-2026-12-24/R64/Clock/Clock.lean#L44) | — | — |
| [`VolumeClock.force`](../papers/measure-2026-12-24/R64/Clock/Clock.lean#L48) | Coefficient of the shear kick and the two transverse equations. | — |
| [`VolumeClock.cycle`](../papers/measure-2026-12-24/R64/Clock/Clock.lean#L54) | The cyclic permutation and its cotangent lift preserve both quadratic forms. | — |
| [`VolumeClock.coercive`](../papers/measure-2026-12-24/R64/Clock/Clock.lean#L61) | Global lower bound in the optional example after the linear terms are bounded by b\*s, with s the weighted strain length. | — |

## R64.Cycle.Cycle

[Open `papers/measure-2026-12-24/R64/Cycle/Cycle.lean`](../papers/measure-2026-12-24/R64/Cycle/Cycle.lean) · 72 lines · [Study](../papers/measure-2026-12-24/R64/README.md) · [Compiler report](../papers/measure-2026-12-24/R64/Cycle/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`LoadedCycle.shape_metric`](../papers/measure-2026-12-24/R64/Cycle/Cycle.lean#L9) | — | — |
| [`LoadedCycle.common_root`](../papers/measure-2026-12-24/R64/Cycle/Cycle.lean#L12) | — | — |
| [`LoadedCycle.cyclic`](../papers/measure-2026-12-24/R64/Cycle/Cycle.lean#L15) | — | — |
| [`LoadedCycle.longitudinal`](../papers/measure-2026-12-24/R64/Cycle/Cycle.lean#L20) | — | — |
| [`LoadedCycle.symplectic`](../papers/measure-2026-12-24/R64/Cycle/Cycle.lean#L24) | — | — |
| [`LoadedCycle.refocus`](../papers/measure-2026-12-24/R64/Cycle/Cycle.lean#L29) | — | — |
| [`LoadedCycle.bias_null`](../papers/measure-2026-12-24/R64/Cycle/Cycle.lean#L35) | — | — |
| [`LoadedCycle.spacing`](../papers/measure-2026-12-24/R64/Cycle/Cycle.lean#L39) | — | — |
| [`LoadedCycle.scale`](../papers/measure-2026-12-24/R64/Cycle/Cycle.lean#L50) | — | — |
| [`LoadedCycle.carrier_cost`](../papers/measure-2026-12-24/R64/Cycle/Cycle.lean#L53) | — | — |

## R64.Leakage.Leakage

[Open `papers/measure-2026-12-24/R64/Leakage/Leakage.lean`](../papers/measure-2026-12-24/R64/Leakage/Leakage.lean) · 53 lines · [Study](../papers/measure-2026-12-24/R64/Leakage/README.md) · [Compiler report](../papers/measure-2026-12-24/R64/Leakage/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ReadingLoss.three_vectors`](../papers/measure-2026-12-24/R64/Leakage/Leakage.lean#L11) | Wrong-label probability for three unit carriers after the ideal branch phases have been removed. Holds on the underlying real space. | — |
| [`ReadingLoss.common_envelope`](../papers/measure-2026-12-24/R64/Leakage/Leakage.lean#L17) | — | — |
| [`ReadingLoss.pair_variance`](../papers/measure-2026-12-24/R64/Leakage/Leakage.lean#L31) | — | — |
| [`ReadingLoss.floor`](../papers/measure-2026-12-24/R64/Leakage/Leakage.lean#L35) | — | — |
| [`ReadingLoss.effects`](../papers/measure-2026-12-24/R64/Leakage/Leakage.lean#L44) | — | — |

## R64.Sound.Sound

[Open `papers/measure-2026-12-24/R64/Sound/Sound.lean`](../papers/measure-2026-12-24/R64/Sound/Sound.lean) · 43 lines · [Study](../papers/measure-2026-12-24/R64/Sound/README.md) · [Compiler report](../papers/measure-2026-12-24/R64/Sound/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`SoundMargin.absorb_mixed`](../papers/measure-2026-12-24/R64/Sound/Sound.lean#L8) | — | — |
| [`SoundMargin.unforced_lower`](../papers/measure-2026-12-24/R64/Sound/Sound.lean#L13) | — | — |
| [`SoundMargin.control`](../papers/measure-2026-12-24/R64/Sound/Sound.lean#L21) | — | — |
| [`SoundMargin.endpoint`](../papers/measure-2026-12-24/R64/Sound/Sound.lean#L27) | — | — |
| [`SoundMargin.unstable`](../papers/measure-2026-12-24/R64/Sound/Sound.lean#L33) | — | — |

## R64.Transfer.Transfer

[Open `papers/measure-2026-12-24/R64/Transfer/Transfer.lean`](../papers/measure-2026-12-24/R64/Transfer/Transfer.lean) · 63 lines · [Study](../papers/measure-2026-12-24/R64/Transfer/README.md) · [Compiler report](../papers/measure-2026-12-24/R64/Transfer/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Transfer.virial`](../papers/measure-2026-12-24/R64/Transfer/Transfer.lean#L12) | Remove the pulse using the time derivative D of q · v. | — |
| [`Transfer.volume`](../papers/measure-2026-12-24/R64/Transfer/Transfer.lean#L20) | Convert the square-root factor h to a linear term and a square loss. | — |
| [`Transfer.integrand`](../papers/measure-2026-12-24/R64/Transfer/Transfer.lean#L25) | The loss estimate at the end of the weighted integration by parts. | — |
| [`Transfer.clock`](../papers/measure-2026-12-24/R64/Transfer/Transfer.lean#L37) | Cost at either a displacement or momentum return on the driven axis. | — |
| [`Transfer.closedClock`](../papers/measure-2026-12-24/R64/Transfer/Transfer.lean#L42) | Stronger bound when both displacements vanish. | — |
| [`Transfer.chirpSquare`](../papers/measure-2026-12-24/R64/Transfer/Transfer.lean#L47) | Complete the square in the weighted quadratic action. | — |
| [`Transfer.chirp`](../papers/measure-2026-12-24/R64/Transfer/Transfer.lean#L52) | Consequence of integrating that estimate against rho. | — |

## R65.Charge.Charge

[Open `papers/measure-2026-12-24/R65/Charge/Charge.lean`](../papers/measure-2026-12-24/R65/Charge/Charge.lean) · 76 lines · [Study](../papers/measure-2026-12-24/R65/Charge/README.md) · [Compiler report](../papers/measure-2026-12-24/R65/Charge/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`CyclicRead.eigen`](../papers/measure-2026-12-24/R65/Charge/Charge.lean#L13) | — | — |
| [`CyclicRead.resolve`](../papers/measure-2026-12-24/R65/Charge/Charge.lean#L21) | — | — |
| [`CyclicRead.project`](../papers/measure-2026-12-24/R65/Charge/Charge.lean#L35) | Identity after Fourier analysis in one sector. d is the signal phase divided by the measured memory phase. | — |
| [`CyclicRead.correct`](../papers/measure-2026-12-24/R65/Charge/Charge.lean#L42) | — | — |
| [`CyclicRead.wrong`](../papers/measure-2026-12-24/R65/Charge/Charge.lean#L48) | — | — |
| [`CyclicRead.combine`](../papers/measure-2026-12-24/R65/Charge/Charge.lean#L59) | Combining two subsets of modes with nonnegative overlaps that have been aligned by removing a phase. | — |
| [`CyclicRead.mixedBudget`](../papers/measure-2026-12-24/R65/Charge/Charge.lean#L63) | — | — |

## R65.Coupled.Coupled

[Open `papers/measure-2026-12-24/R65/Coupled/Coupled.lean`](../papers/measure-2026-12-24/R65/Coupled/Coupled.lean) · 68 lines · [Study](../papers/measure-2026-12-24/R65/Coupled/README.md) · [Compiler report](../papers/measure-2026-12-24/R65/Coupled/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`WaveRead.orthogonal`](../papers/measure-2026-12-24/R65/Coupled/Coupled.lean#L10) | — | — |
| [`WaveRead.response`](../papers/measure-2026-12-24/R65/Coupled/Coupled.lean#L16) | — | — |
| [`WaveRead.retune`](../papers/measure-2026-12-24/R65/Coupled/Coupled.lean#L25) | — | — |
| [`WaveRead.symmetric_direction`](../papers/measure-2026-12-24/R65/Coupled/Coupled.lean#L30) | — | — |
| [`WaveRead.coefficient`](../papers/measure-2026-12-24/R65/Coupled/Coupled.lean#L34) | — | — |
| [`WaveRead.oscillator`](../papers/measure-2026-12-24/R65/Coupled/Coupled.lean#L40) | — | — |
| [`WaveRead.estimate`](../papers/measure-2026-12-24/R65/Coupled/Coupled.lean#L43) | — | — |
| [`WaveRead.integrated_phase`](../papers/measure-2026-12-24/R65/Coupled/Coupled.lean#L52) | — | — |

## R65.History.History

[Open `papers/measure-2026-12-24/R65/History/History.lean`](../papers/measure-2026-12-24/R65/History/History.lean) · 131 lines · [Study](../papers/measure-2026-12-24/R65/History/README.md) · [Compiler report](../papers/measure-2026-12-24/R65/History/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`WaveThreshold.slope`](../papers/measure-2026-12-24/R65/History/History.lean#L11) | — | — |
| [`WaveThreshold.wronskian`](../papers/measure-2026-12-24/R65/History/History.lean#L16) | — | — |
| [`WaveThreshold.contrast`](../papers/measure-2026-12-24/R65/History/History.lean#L19) | — | — |
| [`WaveThreshold.gaussian`](../papers/measure-2026-12-24/R65/History/History.lean#L25) | — | — |
| [`WaveThreshold.projected`](../papers/measure-2026-12-24/R65/History/History.lean#L33) | — | — |
| [`WaveThreshold.mean_gap`](../papers/measure-2026-12-24/R65/History/History.lean#L39) | — | — |
| [`WaveThreshold.critical`](../papers/measure-2026-12-24/R65/History/History.lean#L49) | — | — |
| [`WaveThreshold.dose`](../papers/measure-2026-12-24/R65/History/History.lean#L57) | — | — |
| [`WaveThreshold.critical_cost`](../papers/measure-2026-12-24/R65/History/History.lean#L60) | — | — |
| [`WaveThreshold.threshold`](../papers/measure-2026-12-24/R65/History/History.lean#L72) | m = \|drive\| / sqrt h, t = sqrt h / strength^4, δ can bound both the mean error after rescaling and the calibration remainder. The inputs are the two memory-only upper bounds and the calibrated lower bound. | — |

## R65.Weak.Weak

[Open `papers/measure-2026-12-24/R65/Weak/Weak.lean`](../papers/measure-2026-12-24/R65/Weak/Weak.lean) · 73 lines · [Study](../papers/measure-2026-12-24/R65/Weak/README.md) · [Compiler report](../papers/measure-2026-12-24/R65/Weak/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`WeakDrive.phase_derivative`](../papers/measure-2026-12-24/R65/Weak/Weak.lean#L11) | Motion in one canonical pair. Sum this identity over the endpoint coordinates. | — |
| [`WeakDrive.window_jet`](../papers/measure-2026-12-24/R65/Weak/Weak.lean#L22) | — | — |
| [`WeakDrive.drive_phase`](../papers/measure-2026-12-24/R65/Weak/Weak.lean#L30) | — | — |
| [`WeakDrive.tilt_and_gap`](../papers/measure-2026-12-24/R65/Weak/Weak.lean#L35) | — | — |
| [`WeakDrive.phase_scale`](../papers/measure-2026-12-24/R65/Weak/Weak.lean#L42) | — | — |
| [`WeakDrive.residual_scale`](../papers/measure-2026-12-24/R65/Weak/Weak.lean#L48) | — | — |
| [`WeakDrive.rounding`](../papers/measure-2026-12-24/R65/Weak/Weak.lean#L54) | — | — |
| [`WeakDrive.calibrated_cost`](../papers/measure-2026-12-24/R65/Weak/Weak.lean#L58) | — | — |

## R66.Array.Array

[Open `papers/measure-2026-12-24/R66/Array/Array.lean`](../papers/measure-2026-12-24/R66/Array/Array.lean) · 45 lines · [Study](../papers/measure-2026-12-24/R66/Array/README.md) · [Compiler report](../papers/measure-2026-12-24/R66/Array/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`CausalArray.chord`](../papers/measure-2026-12-24/R66/Array/Array.lean#L8) | — | — |
| [`CausalArray.critical`](../papers/measure-2026-12-24/R66/Array/Array.lean#L11) | — | — |
| [`CausalArray.short_ratio`](../papers/measure-2026-12-24/R66/Array/Array.lean#L14) | — | — |
| [`CausalArray.clock_area`](../papers/measure-2026-12-24/R66/Array/Array.lean#L23) | — | — |
| [`CausalArray.local_product`](../papers/measure-2026-12-24/R66/Array/Array.lean#L26) | — | — |
| [`CausalArray.phase_count`](../papers/measure-2026-12-24/R66/Array/Array.lean#L34) | — | — |

## R66.Causal.Causal

[Open `papers/measure-2026-12-24/R66/Causal/Causal.lean`](../papers/measure-2026-12-24/R66/Causal/Causal.lean) · 152 lines · [Study](../papers/measure-2026-12-24/R66/Causal/README.md) · [Compiler report](../papers/measure-2026-12-24/R66/Causal/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`CausalRead.radius`](../papers/measure-2026-12-24/R66/Causal/Causal.lean#L17) | — | — |
| [`CausalRead.layer_count`](../papers/measure-2026-12-24/R66/Causal/Causal.lean#L29) | Assign each selected gate one distinct touched site in the previous cone. | — |
| [`CausalRead.gate_cost`](../papers/measure-2026-12-24/R66/Causal/Causal.lean#L36) | — | — |
| [`CausalRead.accumulate`](../papers/measure-2026-12-24/R66/Causal/Causal.lean#L41) | — | — |
| [`CausalRead.square_gap`](../papers/measure-2026-12-24/R66/Causal/Causal.lean#L50) | — | — |
| [`CausalRead.event_mean`](../papers/measure-2026-12-24/R66/Causal/Causal.lean#L56) | — | — |
| [`CausalRead.bounded_action`](../papers/measure-2026-12-24/R66/Causal/Causal.lean#L60) | — | — |
| [`CausalRead.cutoff_recurrence`](../papers/measure-2026-12-24/R66/Causal/Causal.lean#L66) | A simultaneous recurrence for a low-spectrum vector increment and a high-spectrum overlap increment. | — |
| [`CausalRead.minorant_nodes`](../papers/measure-2026-12-24/R66/Causal/Causal.lean#L95) | Point constraints on the periodic minorant. Here u\*sqrt(3)=2\*pi/3. | — |
| [`CausalRead.triad_gap`](../papers/measure-2026-12-24/R66/Causal/Causal.lean#L115) | — | — |
| [`CausalRead.cone_exponent`](../papers/measure-2026-12-24/R66/Causal/Causal.lean#L119) | — | — |
| [`CausalRead.half_window`](../papers/measure-2026-12-24/R66/Causal/Causal.lean#L124) | A consequence of the one-dimensional sublevel bound: at most half of the mass lies within the spectral window. | — |
| [`CausalRead.local_floor`](../papers/measure-2026-12-24/R66/Causal/Causal.lean#L128) | — | — |

## R66.Constraint.Constraint

[Open `papers/measure-2026-12-24/R66/Constraint/Constraint.lean`](../papers/measure-2026-12-24/R66/Constraint/Constraint.lean) · 99 lines · [Study](../papers/measure-2026-12-24/R66/Constraint/README.md) · [Compiler report](../papers/measure-2026-12-24/R66/Constraint/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`LocalGravity.flat_plane`](../papers/measure-2026-12-24/R66/Constraint/Constraint.lean#L8) | — | — |
| [`LocalGravity.velocity_shift`](../papers/measure-2026-12-24/R66/Constraint/Constraint.lean#L13) | — | — |
| [`LocalGravity.momentum`](../papers/measure-2026-12-24/R66/Constraint/Constraint.lean#L18) | — | — |
| [`LocalGravity.energy`](../papers/measure-2026-12-24/R66/Constraint/Constraint.lean#L23) | — | — |
| [`LocalGravity.jet_margin`](../papers/measure-2026-12-24/R66/Constraint/Constraint.lean#L33) | — | — |
| [`LocalGravity.quiet`](../papers/measure-2026-12-24/R66/Constraint/Constraint.lean#L43) | — | — |
| [`LocalGravity.balanced_kick`](../papers/measure-2026-12-24/R66/Constraint/Constraint.lean#L55) | — | — |
| [`LocalGravity.angle_response`](../papers/measure-2026-12-24/R66/Constraint/Constraint.lean#L58) | — | — |
| [`LocalGravity.pointwise_budget`](../papers/measure-2026-12-24/R66/Constraint/Constraint.lean#L68) | — | — |
| [`LocalGravity.clock_margin`](../papers/measure-2026-12-24/R66/Constraint/Constraint.lean#L72) | — | — |
| [`LocalGravity.sign_read`](../papers/measure-2026-12-24/R66/Constraint/Constraint.lean#L77) | — | — |
| [`LocalGravity.separable`](../papers/measure-2026-12-24/R66/Constraint/Constraint.lean#L80) | — | — |

## R66.Medium.Medium

[Open `papers/measure-2026-12-24/R66/Medium/Medium.lean`](../papers/measure-2026-12-24/R66/Medium/Medium.lean) · 80 lines · [Study](../papers/measure-2026-12-24/R66/Medium/README.md) · [Compiler report](../papers/measure-2026-12-24/R66/Medium/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`LocalMaterial.volumeCorrection`](../papers/measure-2026-12-24/R66/Medium/Medium.lean#L10) | — | — |
| [`LocalMaterial.signal`](../papers/measure-2026-12-24/R66/Medium/Medium.lean#L13) | — | — |
| [`LocalMaterial.eventMargin`](../papers/measure-2026-12-24/R66/Medium/Medium.lean#L17) | — | — |
| [`LocalMaterial.distinguish`](../papers/measure-2026-12-24/R66/Medium/Medium.lean#L22) | — | — |
| [`LocalMaterial.ricci`](../papers/measure-2026-12-24/R66/Medium/Medium.lean#L26) | — | — |
| [`LocalMaterial.rejectBias`](../papers/measure-2026-12-24/R66/Medium/Medium.lean#L30) | — | — |
| [`LocalMaterial.compensatingTerm`](../papers/measure-2026-12-24/R66/Medium/Medium.lean#L34) | — | — |
| [`LocalMaterial.referenceEnergy`](../papers/measure-2026-12-24/R66/Medium/Medium.lean#L37) | — | — |
| [`LocalMaterial.cancellation`](../papers/measure-2026-12-24/R66/Medium/Medium.lean#L39) | — | — |
| [`LocalMaterial.nullMoment`](../papers/measure-2026-12-24/R66/Medium/Medium.lean#L45) | — | — |
| [`LocalMaterial.shiftedSquare`](../papers/measure-2026-12-24/R66/Medium/Medium.lean#L48) | — | — |
| [`LocalMaterial.phase`](../papers/measure-2026-12-24/R66/Medium/Medium.lean#L51) | — | — |
| [`LocalMaterial.powers`](../papers/measure-2026-12-24/R66/Medium/Medium.lean#L57) | — | — |
| [`LocalMaterial.windingVolume`](../papers/measure-2026-12-24/R66/Medium/Medium.lean#L63) | — | — |

## R66.Patch.Patch

[Open `papers/measure-2026-12-24/R66/Patch/Patch.lean`](../papers/measure-2026-12-24/R66/Patch/Patch.lean) · 50 lines · [Study](../papers/measure-2026-12-24/R66/Patch/README.md) · [Compiler report](../papers/measure-2026-12-24/R66/Patch/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`PatchRead.pulse`](../papers/measure-2026-12-24/R66/Patch/Patch.lean#L8) | — | — |
| [`PatchRead.symmetric`](../papers/measure-2026-12-24/R66/Patch/Patch.lean#L11) | — | — |
| [`PatchRead.time_change`](../papers/measure-2026-12-24/R66/Patch/Patch.lean#L18) | — | — |
| [`PatchRead.dose`](../papers/measure-2026-12-24/R66/Patch/Patch.lean#L23) | — | — |
| [`PatchRead.three_error`](../papers/measure-2026-12-24/R66/Patch/Patch.lean#L32) | — | — |
| [`PatchRead.schedule`](../papers/measure-2026-12-24/R66/Patch/Patch.lean#L39) | — | — |

## R66.Return.Return

[Open `papers/measure-2026-12-24/R66/Return/Return.lean`](../papers/measure-2026-12-24/R66/Return/Return.lean) · 222 lines · [Study](../papers/measure-2026-12-24/R66/Return/README.md) · [Compiler report](../papers/measure-2026-12-24/R66/Return/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`LocalReturn.translated`](../papers/measure-2026-12-24/R66/Return/Return.lean#L13) | — | — |
| [`LocalReturn.component`](../papers/measure-2026-12-24/R66/Return/Return.lean#L67) | — | — |
| [`LocalReturn.two_readings`](../papers/measure-2026-12-24/R66/Return/Return.lean#L100) | — | — |
| [`LocalReturn.composition`](../papers/measure-2026-12-24/R66/Return/Return.lean#L126) | — | — |
| [`LocalReturn.scale_cancel`](../papers/measure-2026-12-24/R66/Return/Return.lean#L140) | — | — |
| [`LocalReturn.held_out`](../papers/measure-2026-12-24/R66/Return/Return.lean#L145) | — | — |
| [`LocalReturn.shorter`](../papers/measure-2026-12-24/R66/Return/Return.lean#L150) | — | — |
| [`LocalReturn.extend_left`](../papers/measure-2026-12-24/R66/Return/Return.lean#L157) | — | — |
| [`LocalReturn.nine_samples`](../papers/measure-2026-12-24/R66/Return/Return.lean#L162) | — | — |
| [`LocalReturn.eight_samples`](../papers/measure-2026-12-24/R66/Return/Return.lean#L194) | — | — |
| [`LocalReturn.weighted`](../papers/measure-2026-12-24/R66/Return/Return.lean#L205) | — | — |

## R67.Inside-ChargeTransfer.Transfer

[Open `papers/measure-2026-12-24/R67/Inside-ChargeTransfer/Transfer.lean`](../papers/measure-2026-12-24/R67/Inside-ChargeTransfer/Transfer.lean) · 43 lines · [Study](../papers/measure-2026-12-24/R67/Inside-ChargeTransfer/README.md) · [Compiler report](../papers/measure-2026-12-24/R67/Inside-ChargeTransfer/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`MovingCharge.midpoint`](../papers/measure-2026-12-24/R67/Inside-ChargeTransfer/Transfer.lean#L9) | — | — |
| [`MovingCharge.complete`](../papers/measure-2026-12-24/R67/Inside-ChargeTransfer/Transfer.lean#L19) | — | — |
| [`MovingCharge.charge_pair`](../papers/measure-2026-12-24/R67/Inside-ChargeTransfer/Transfer.lean#L34) | — | — |
| [`MovingCharge.recoil`](../papers/measure-2026-12-24/R67/Inside-ChargeTransfer/Transfer.lean#L37) | — | — |

## R67.Inside-Recoil.Angles.Angles

[Open `papers/measure-2026-12-24/R67/Inside-Recoil/Angles/Angles.lean`](../papers/measure-2026-12-24/R67/Inside-Recoil/Angles/Angles.lean) · 84 lines · [Study](../papers/measure-2026-12-24/R67/Inside-Recoil/Angles/README.md) · [Compiler report](../papers/measure-2026-12-24/R67/Inside-Recoil/Angles/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`AngularRead.two_ports`](../papers/measure-2026-12-24/R67/Inside-Recoil/Angles/Angles.lean#L9) | — | — |
| [`AngularRead.total_stiff`](../papers/measure-2026-12-24/R67/Inside-Recoil/Angles/Angles.lean#L15) | — | — |
| [`AngularRead.impulse`](../papers/measure-2026-12-24/R67/Inside-Recoil/Angles/Angles.lean#L21) | — | — |
| [`AngularRead.clock_floor`](../papers/measure-2026-12-24/R67/Inside-Recoil/Angles/Angles.lean#L26) | — | — |
| [`AngularRead.even_pair`](../papers/measure-2026-12-24/R67/Inside-Recoil/Angles/Angles.lean#L39) | — | — |
| [`AngularRead.ratio`](../papers/measure-2026-12-24/R67/Inside-Recoil/Angles/Angles.lean#L52) | — | — |
| [`AngularRead.record_budget`](../papers/measure-2026-12-24/R67/Inside-Recoil/Angles/Angles.lean#L59) | — | — |
| [`AngularRead.joint_error`](../papers/measure-2026-12-24/R67/Inside-Recoil/Angles/Angles.lean#L63) | — | — |
| [`AngularRead.response_lost`](../papers/measure-2026-12-24/R67/Inside-Recoil/Angles/Angles.lean#L67) | — | — |

## R67.Inside-Recoil.Exposure.Exposure

[Open `papers/measure-2026-12-24/R67/Inside-Recoil/Exposure/Exposure.lean`](../papers/measure-2026-12-24/R67/Inside-Recoil/Exposure/Exposure.lean) · 53 lines · [Study](../papers/measure-2026-12-24/R67/Inside-Recoil/Exposure/README.md) · [Compiler report](../papers/measure-2026-12-24/R67/Inside-Recoil/Exposure/Exposure.log)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Exposure.invisible`](../papers/measure-2026-12-24/R67/Inside-Recoil/Exposure/Exposure.lean#L11) | — | — |
| [`Exposure.recover`](../papers/measure-2026-12-24/R67/Inside-Recoil/Exposure/Exposure.lean#L21) | — | — |
| [`Exposure.shift_law`](../papers/measure-2026-12-24/R67/Inside-Recoil/Exposure/Exposure.lean#L34) | — | — |

## R67.Inside-Recoil.Gravity.Gravity

[Open `papers/measure-2026-12-24/R67/Inside-Recoil/Gravity/Gravity.lean`](../papers/measure-2026-12-24/R67/Inside-Recoil/Gravity/Gravity.lean) · 108 lines · [Study](../papers/measure-2026-12-24/R67/Inside-Recoil/Gravity/README.md) · [Compiler report](../papers/measure-2026-12-24/R67/Inside-Recoil/Gravity/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`RecoilingGravity.symbol_conserved`](../papers/measure-2026-12-24/R67/Inside-Recoil/Gravity/Gravity.lean#L10) | — | — |
| [`RecoilingGravity.test_wave`](../papers/measure-2026-12-24/R67/Inside-Recoil/Gravity/Gravity.lean#L21) | — | — |
| [`RecoilingGravity.quartic`](../papers/measure-2026-12-24/R67/Inside-Recoil/Gravity/Gravity.lean#L27) | — | — |
| [`RecoilingGravity.matter_energy`](../papers/measure-2026-12-24/R67/Inside-Recoil/Gravity/Gravity.lean#L33) | — | — |
| [`RecoilingGravity.constraint`](../papers/measure-2026-12-24/R67/Inside-Recoil/Gravity/Gravity.lean#L37) | — | — |
| [`RecoilingGravity.shear`](../papers/measure-2026-12-24/R67/Inside-Recoil/Gravity/Gravity.lean#L44) | — | — |
| [`RecoilingGravity.reciprocity`](../papers/measure-2026-12-24/R67/Inside-Recoil/Gravity/Gravity.lean#L48) | — | — |
| [`RecoilingGravity.transfer`](../papers/measure-2026-12-24/R67/Inside-Recoil/Gravity/Gravity.lean#L61) | — | — |
| [`RecoilingGravity.charge_identifies`](../papers/measure-2026-12-24/R67/Inside-Recoil/Gravity/Gravity.lean#L64) | — | — |
| [`RecoilingGravity.charge_difference`](../papers/measure-2026-12-24/R67/Inside-Recoil/Gravity/Gravity.lean#L74) | — | — |
| [`RecoilingGravity.adapted_det`](../papers/measure-2026-12-24/R67/Inside-Recoil/Gravity/Gravity.lean#L78) | — | — |
| [`RecoilingGravity.velocity_fixes_mixing`](../papers/measure-2026-12-24/R67/Inside-Recoil/Gravity/Gravity.lean#L81) | — | — |
| [`RecoilingGravity.error_budget`](../papers/measure-2026-12-24/R67/Inside-Recoil/Gravity/Gravity.lean#L86) | — | — |

## R67.Inside-Recoil.Mix.Mix

[Open `papers/measure-2026-12-24/R67/Inside-Recoil/Mix/Mix.lean`](../papers/measure-2026-12-24/R67/Inside-Recoil/Mix/Mix.lean) · 115 lines · [Study](../papers/measure-2026-12-24/R67/Inside-Recoil/Mix/README.md) · [Compiler report](../papers/measure-2026-12-24/R67/Inside-Recoil/Mix/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Matched.kinetic`](../papers/measure-2026-12-24/R67/Inside-Recoil/Mix/Mix.lean#L9) | — | — |
| [`Matched.stress`](../papers/measure-2026-12-24/R67/Inside-Recoil/Mix/Mix.lean#L15) | — | — |
| [`Matched.clock_cost`](../papers/measure-2026-12-24/R67/Inside-Recoil/Mix/Mix.lean#L22) | — | — |
| [`Matched.momentum`](../papers/measure-2026-12-24/R67/Inside-Recoil/Mix/Mix.lean#L28) | — | — |
| [`Matched.constraint`](../papers/measure-2026-12-24/R67/Inside-Recoil/Mix/Mix.lean#L35) | — | — |
| [`Matched.equal_background`](../papers/measure-2026-12-24/R67/Inside-Recoil/Mix/Mix.lean#L41) | — | — |
| [`Matched.sign_power`](../papers/measure-2026-12-24/R67/Inside-Recoil/Mix/Mix.lean#L44) | — | — |
| [`Matched.moment_error`](../papers/measure-2026-12-24/R67/Inside-Recoil/Mix/Mix.lean#L47) | — | — |
| [`Matched.chord`](../papers/measure-2026-12-24/R67/Inside-Recoil/Mix/Mix.lean#L51) | — | — |
| [`Matched.price`](../papers/measure-2026-12-24/R67/Inside-Recoil/Mix/Mix.lean#L54) | — | — |
| [`Matched.error`](../papers/measure-2026-12-24/R67/Inside-Recoil/Mix/Mix.lean#L60) | — | — |
| [`Matched.finite_price`](../papers/measure-2026-12-24/R67/Inside-Recoil/Mix/Mix.lean#L68) | — | — |
| [`Matched.matched_phase`](../papers/measure-2026-12-24/R67/Inside-Recoil/Mix/Mix.lean#L96) | — | — |

## R67.Inside-Recoil.Radiation.Radiation

[Open `papers/measure-2026-12-24/R67/Inside-Recoil/Radiation/Radiation.lean`](../papers/measure-2026-12-24/R67/Inside-Recoil/Radiation/Radiation.lean) · 71 lines · [Study](../papers/measure-2026-12-24/R67/Inside-Recoil/Radiation/README.md) · [Compiler report](../papers/measure-2026-12-24/R67/Inside-Recoil/Radiation/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Radiation.interpolate_speed`](../papers/measure-2026-12-24/R67/Inside-Recoil/Radiation/Radiation.lean#L10) | — | — |
| [`Radiation.hidden_moment`](../papers/measure-2026-12-24/R67/Inside-Recoil/Radiation/Radiation.lean#L16) | — | — |
| [`Radiation.one_speed_escape`](../papers/measure-2026-12-24/R67/Inside-Recoil/Radiation/Radiation.lean#L23) | — | — |
| [`Radiation.two_speeds`](../papers/measure-2026-12-24/R67/Inside-Recoil/Radiation/Radiation.lean#L26) | — | — |
| [`Radiation.vanish_on_shell`](../papers/measure-2026-12-24/R67/Inside-Recoil/Radiation/Radiation.lean#L34) | — | — |
| [`Radiation.uniform_signal`](../papers/measure-2026-12-24/R67/Inside-Recoil/Radiation/Radiation.lean#L39) | — | — |
| [`Radiation.signal_odd`](../papers/measure-2026-12-24/R67/Inside-Recoil/Radiation/Radiation.lean#L42) | — | — |
| [`Radiation.signal_even`](../papers/measure-2026-12-24/R67/Inside-Recoil/Radiation/Radiation.lean#L46) | — | — |
| [`Radiation.trace_cost`](../papers/measure-2026-12-24/R67/Inside-Recoil/Radiation/Radiation.lean#L49) | — | — |
| [`Radiation.sharp_dual`](../papers/measure-2026-12-24/R67/Inside-Recoil/Radiation/Radiation.lean#L55) | — | — |

## R67.Inside-Recoil.Ratio.Ratio

[Open `papers/measure-2026-12-24/R67/Inside-Recoil/Ratio/Ratio.lean`](../papers/measure-2026-12-24/R67/Inside-Recoil/Ratio/Ratio.lean) · 102 lines · [Study](../papers/measure-2026-12-24/R67/Inside-Recoil/Ratio/README.md) · [Compiler report](../papers/measure-2026-12-24/R67/Inside-Recoil/Ratio/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`PhaseGrid.gain`](../papers/measure-2026-12-24/R67/Inside-Recoil/Ratio/Ratio.lean#L13) | — | — |
| [`PhaseGrid.projective`](../papers/measure-2026-12-24/R67/Inside-Recoil/Ratio/Ratio.lean#L20) | — | — |
| [`PhaseGrid.constant`](../papers/measure-2026-12-24/R67/Inside-Recoil/Ratio/Ratio.lean#L27) | — | — |
| [`PhaseGrid.next`](../papers/measure-2026-12-24/R67/Inside-Recoil/Ratio/Ratio.lean#L35) | — | — |
| [`PhaseGrid.seed`](../papers/measure-2026-12-24/R67/Inside-Recoil/Ratio/Ratio.lean#L46) | — | — |
| [`PhaseGrid.forecast`](../papers/measure-2026-12-24/R67/Inside-Recoil/Ratio/Ratio.lean#L53) | — | — |
| [`PhaseGrid.forecast_unique`](../papers/measure-2026-12-24/R67/Inside-Recoil/Ratio/Ratio.lean#L62) | — | — |
| [`PhaseGrid.wedge`](../papers/measure-2026-12-24/R67/Inside-Recoil/Ratio/Ratio.lean#L69) | — | — |
| [`PhaseGrid.five`](../papers/measure-2026-12-24/R67/Inside-Recoil/Ratio/Ratio.lean#L74) | — | — |

## R67.Inside-Recoil.Volume.Volume

[Open `papers/measure-2026-12-24/R67/Inside-Recoil/Volume/Volume.lean`](../papers/measure-2026-12-24/R67/Inside-Recoil/Volume/Volume.lean) · 52 lines · [Study](../papers/measure-2026-12-24/R67/Inside-Recoil/Volume/README.md) · [Compiler report](../papers/measure-2026-12-24/R67/Inside-Recoil/Volume/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`VolumeRead.residual_identity`](../papers/measure-2026-12-24/R67/Inside-Recoil/Volume/Volume.lean#L10) | — | — |
| [`VolumeRead.residual_bound`](../papers/measure-2026-12-24/R67/Inside-Recoil/Volume/Volume.lean#L17) | — | — |
| [`VolumeRead.blocked`](../papers/measure-2026-12-24/R67/Inside-Recoil/Volume/Volume.lean#L26) | — | — |
| [`VolumeRead.combined`](../papers/measure-2026-12-24/R67/Inside-Recoil/Volume/Volume.lean#L33) | — | — |
| [`VolumeRead.ray`](../papers/measure-2026-12-24/R67/Inside-Recoil/Volume/Volume.lean#L38) | — | — |
| [`VolumeRead.price`](../papers/measure-2026-12-24/R67/Inside-Recoil/Volume/Volume.lean#L42) | — | — |

## R68.Ages.Ages

[Open `papers/measure-2026-12-24/R68/Ages/Ages.lean`](../papers/measure-2026-12-24/R68/Ages/Ages.lean) · 42 lines · [Study](../papers/measure-2026-12-24/R68/Ages/README.md) · [Compiler report](../papers/measure-2026-12-24/R68/Ages/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`DifferenceClock.sameShift`](../papers/measure-2026-12-24/R68/Ages/Ages.lean#L9) | — | — |
| [`DifferenceClock.sameRest`](../papers/measure-2026-12-24/R68/Ages/Ages.lean#L11) | — | — |
| [`DifferenceClock.split`](../papers/measure-2026-12-24/R68/Ages/Ages.lean#L14) | — | — |
| [`DifferenceClock.invisiblePhase`](../papers/measure-2026-12-24/R68/Ages/Ages.lean#L20) | — | — |
| [`DifferenceClock.visibility`](../papers/measure-2026-12-24/R68/Ages/Ages.lean#L26) | — | — |
| [`DifferenceClock.phaseLoss`](../papers/measure-2026-12-24/R68/Ages/Ages.lean#L30) | — | — |

## R68.Flight.Flight

[Open `papers/measure-2026-12-24/R68/Flight/Flight.lean`](../papers/measure-2026-12-24/R68/Flight/Flight.lean) · 43 lines · [Study](../papers/measure-2026-12-24/R68/Flight/README.md) · [Compiler report](../papers/measure-2026-12-24/R68/Flight/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`LiftedTrip.stationary`](../papers/measure-2026-12-24/R68/Flight/Flight.lean#L9) | — | — |
| [`LiftedTrip.splitPhase`](../papers/measure-2026-12-24/R68/Flight/Flight.lean#L12) | — | — |
| [`LiftedTrip.differenceEnergy`](../papers/measure-2026-12-24/R68/Flight/Flight.lean#L16) | — | — |
| [`LiftedTrip.projection`](../papers/measure-2026-12-24/R68/Flight/Flight.lean#L23) | — | — |
| [`LiftedTrip.contrast`](../papers/measure-2026-12-24/R68/Flight/Flight.lean#L28) | — | — |
| [`LiftedTrip.overlapBudget`](../papers/measure-2026-12-24/R68/Flight/Flight.lean#L31) | — | — |

## R68.Front.Front

[Open `papers/measure-2026-12-24/R68/Front/Front.lean`](../papers/measure-2026-12-24/R68/Front/Front.lean) · 103 lines · [Study](../papers/measure-2026-12-24/R68/Front/README.md) · [Compiler report](../papers/measure-2026-12-24/R68/Front/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Front.dressed_hop`](../papers/measure-2026-12-24/R68/Front/Front.lean#L14) | — | — |
| [`Front.undo_copy`](../papers/measure-2026-12-24/R68/Front/Front.lean#L18) | — | — |
| [`Front.split_difference`](../papers/measure-2026-12-24/R68/Front/Front.lean#L23) | The two one-sided remainders at a hop, including a jump in slope. | — |
| [`Front.hop_residual`](../papers/measure-2026-12-24/R68/Front/Front.lean#L35) | — | — |
| [`Front.overlap`](../papers/measure-2026-12-24/R68/Front/Front.lean#L46) | — | — |
| [`Front.decision`](../papers/measure-2026-12-24/R68/Front/Front.lean#L51) | — | — |
| [`Front.transfer`](../papers/measure-2026-12-24/R68/Front/Front.lean#L60) | — | — |
| [`Front.rail_cost`](../papers/measure-2026-12-24/R68/Front/Front.lean#L68) | — | — |
| [`Front.positive_rail_energy`](../papers/measure-2026-12-24/R68/Front/Front.lean#L78) | Dimensionless cost in any positive generator with nearest-rail hopping. r is \|Z\|/J, a and b are Re Z/J and Im Z/J. Positivity under phase twists gives e = E/(2J) ≥ r+a. | — |

## R68.Horizon.Horizon

[Open `papers/measure-2026-12-24/R68/Horizon/Horizon.lean`](../papers/measure-2026-12-24/R68/Horizon/Horizon.lean) · 113 lines · [Study](../papers/measure-2026-12-24/R68/Horizon/README.md) · [Compiler report](../papers/measure-2026-12-24/R68/Horizon/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ClockHorizon.rate_ratio`](../papers/measure-2026-12-24/R68/Horizon/Horizon.lean#L9) | Cancelling the common energy from the two speeds per unit log scale. | — |
| [`ClockHorizon.min_scale`](../papers/measure-2026-12-24/R68/Horizon/Horizon.lean#L16) | Elimination of the end-of-preparation radius from the causal bound. | — |
| [`ClockHorizon.load_monotone`](../papers/measure-2026-12-24/R68/Horizon/Horizon.lean#L19) | — | — |
| [`ClockHorizon.deadline_load`](../papers/measure-2026-12-24/R68/Horizon/Horizon.lean#L26) | With one unit consumed, seven further units have at most eight ticks. | — |
| [`ClockHorizon.joint_budget`](../papers/measure-2026-12-24/R68/Horizon/Horizon.lean#L33) | This algebraic obstruction does not require the launch scale. | — |
| [`ClockHorizon.future_budget`](../papers/measure-2026-12-24/R68/Horizon/Horizon.lean#L43) | Necessary remaining time when the dust and radiation alone drive expansion. | — |
| [`ClockHorizon.enough_time`](../papers/measure-2026-12-24/R68/Horizon/Horizon.lean#L53) | — | — |
| [`ClockHorizon.late_return`](../papers/measure-2026-12-24/R68/Horizon/Horizon.lean#L58) | Even a prearranged input needs a late causal return for a new remote datum. | — |
| [`ClockHorizon.return_margin`](../papers/measure-2026-12-24/R68/Horizon/Horizon.lean#L64) | — | — |
| [`ClockHorizon.robust_speed`](../papers/measure-2026-12-24/R68/Horizon/Horizon.lean#L68) | Each unknown factor is small at launch momentum at least 32 times Q. | — |
| [`ClockHorizon.launch_guard`](../papers/measure-2026-12-24/R68/Horizon/Horizon.lean#L85) | — | — |
| [`ClockHorizon.return_guard`](../papers/measure-2026-12-24/R68/Horizon/Horizon.lean#L89) | — | — |
| [`ClockHorizon.first_order`](../papers/measure-2026-12-24/R68/Horizon/Horizon.lean#L94) | The packet's first-order generator scales uniformly as the volume evolves. | — |

## R68.Lapse.Lapse

[Open `papers/measure-2026-12-24/R68/Lapse/Lapse.lean`](../papers/measure-2026-12-24/R68/Lapse/Lapse.lean) · 148 lines · [Study](../papers/measure-2026-12-24/R68/Lapse/README.md) · [Compiler report](../papers/measure-2026-12-24/R68/Lapse/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`TwoLapses.signs`](../papers/measure-2026-12-24/R68/Lapse/Lapse.lean#L8) | — | — |
| [`TwoLapses.mixed_difference`](../papers/measure-2026-12-24/R68/Lapse/Lapse.lean#L17) | — | — |
| [`TwoLapses.charge_selection`](../papers/measure-2026-12-24/R68/Lapse/Lapse.lean#L24) | — | — |
| [`TwoLapses.disjoint_windows`](../papers/measure-2026-12-24/R68/Lapse/Lapse.lean#L34) | — | — |
| [`TwoLapses.skew`](../papers/measure-2026-12-24/R68/Lapse/Lapse.lean#L44) | — | — |
| [`TwoLapses.overlap`](../papers/measure-2026-12-24/R68/Lapse/Lapse.lean#L48) | — | — |
| [`TwoLapses.spacelike`](../papers/measure-2026-12-24/R68/Lapse/Lapse.lean#L54) | — | — |
| [`TwoLapses.plateau_offset`](../papers/measure-2026-12-24/R68/Lapse/Lapse.lean#L62) | — | — |
| [`TwoLapses.transfer_lower`](../papers/measure-2026-12-24/R68/Lapse/Lapse.lean#L69) | — | — |
| [`TwoLapses.required_action`](../papers/measure-2026-12-24/R68/Lapse/Lapse.lean#L76) | — | — |
| [`TwoLapses.gauge_gap`](../papers/measure-2026-12-24/R68/Lapse/Lapse.lean#L86) | — | — |
| [`TwoLapses.carrier_phase`](../papers/measure-2026-12-24/R68/Lapse/Lapse.lean#L101) | — | — |
| [`TwoLapses.delivery`](../papers/measure-2026-12-24/R68/Lapse/Lapse.lean#L110) | — | — |
| [`TwoLapses.ordered_contacts`](../papers/measure-2026-12-24/R68/Lapse/Lapse.lean#L115) | — | — |
| [`TwoLapses.consecutive`](../papers/measure-2026-12-24/R68/Lapse/Lapse.lean#L119) | — | — |
| [`TwoLapses.pair_overlap`](../papers/measure-2026-12-24/R68/Lapse/Lapse.lean#L123) | — | — |

## R68.Meeting.Meeting

[Open `papers/measure-2026-12-24/R68/Meeting/Meeting.lean`](../papers/measure-2026-12-24/R68/Meeting/Meeting.lean) · 50 lines · [Study](../papers/measure-2026-12-24/R68/Meeting/README.md) · [Compiler report](../papers/measure-2026-12-24/R68/Meeting/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideMeeting.properSpeed`](../papers/measure-2026-12-24/R68/Meeting/Meeting.lean#L9) | — | — |
| [`InsideMeeting.driftPower`](../papers/measure-2026-12-24/R68/Meeting/Meeting.lean#L15) | — | — |
| [`InsideMeeting.continuity`](../papers/measure-2026-12-24/R68/Meeting/Meeting.lean#L21) | — | — |
| [`InsideMeeting.tiltMetric`](../papers/measure-2026-12-24/R68/Meeting/Meeting.lean#L25) | — | — |
| [`InsideMeeting.restRelative`](../papers/measure-2026-12-24/R68/Meeting/Meeting.lean#L31) | — | — |
| [`InsideMeeting.ratioFloor`](../papers/measure-2026-12-24/R68/Meeting/Meeting.lean#L37) | — | — |

## R68.Record.Record

[Open `papers/measure-2026-12-24/R68/Record/Record.lean`](../papers/measure-2026-12-24/R68/Record/Record.lean) · 63 lines · [Study](../papers/measure-2026-12-24/R68/Record/README.md) · [Compiler report](../papers/measure-2026-12-24/R68/Record/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`LocalRecord.positiveSpeed`](../papers/measure-2026-12-24/R68/Record/Record.lean#L9) | — | — |
| [`LocalRecord.sameEnergy`](../papers/measure-2026-12-24/R68/Record/Record.lean#L11) | — | — |
| [`LocalRecord.relativePhase`](../papers/measure-2026-12-24/R68/Record/Record.lean#L15) | — | — |
| [`LocalRecord.unresolvedLoss`](../papers/measure-2026-12-24/R68/Record/Record.lean#L18) | — | — |
| [`LocalRecord.twirl`](../papers/measure-2026-12-24/R68/Record/Record.lean#L25) | — | — |
| [`LocalRecord.addedMass`](../papers/measure-2026-12-24/R68/Record/Record.lean#L29) | — | — |
| [`LocalRecord.firstShell`](../papers/measure-2026-12-24/R68/Record/Record.lean#L35) | — | — |
| [`LocalRecord.energyClosed`](../papers/measure-2026-12-24/R68/Record/Record.lean#L41) | — | — |
| [`LocalRecord.canSeparate`](../papers/measure-2026-12-24/R68/Record/Record.lean#L46) | — | — |

## R68.Return.Return

[Open `papers/measure-2026-12-24/R68/Return/Return.lean`](../papers/measure-2026-12-24/R68/Return/Return.lean) · 87 lines · [Study](../papers/measure-2026-12-24/R68/Return/README.md) · [Compiler report](../papers/measure-2026-12-24/R68/Return/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`OrbitReturn.defectRate`](../papers/measure-2026-12-24/R68/Return/Return.lean#L10) | — | — |
| [`OrbitReturn.volumeLaw`](../papers/measure-2026-12-24/R68/Return/Return.lean#L18) | — | — |
| [`OrbitReturn.shearRate`](../papers/measure-2026-12-24/R68/Return/Return.lean#L23) | — | — |
| [`OrbitReturn.pathRate`](../papers/measure-2026-12-24/R68/Return/Return.lean#L30) | — | — |
| [`OrbitReturn.noTurnWhenTied`](../papers/measure-2026-12-24/R68/Return/Return.lean#L39) | — | — |
| [`OrbitReturn.compactRate`](../papers/measure-2026-12-24/R68/Return/Return.lean#L42) | — | — |
| [`OrbitReturn.dilution`](../papers/measure-2026-12-24/R68/Return/Return.lean#L47) | — | — |
| [`OrbitReturn.extraPair`](../papers/measure-2026-12-24/R68/Return/Return.lean#L53) | — | — |
| [`OrbitReturn.finiteReturn`](../papers/measure-2026-12-24/R68/Return/Return.lean#L59) | — | — |

## R68.Shell.Shell

[Open `papers/measure-2026-12-24/R68/Shell/Shell.lean`](../papers/measure-2026-12-24/R68/Shell/Shell.lean) · 50 lines · [Study](../papers/measure-2026-12-24/R68/Shell/README.md) · [Compiler report](../papers/measure-2026-12-24/R68/Shell/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`EnergySector.timeBlind`](../papers/measure-2026-12-24/R68/Shell/Shell.lean#L11) | — | — |
| [`EnergySector.commonRisk`](../papers/measure-2026-12-24/R68/Shell/Shell.lean#L17) | — | — |
| [`EnergySector.discrepancy`](../papers/measure-2026-12-24/R68/Shell/Shell.lean#L22) | — | — |
| [`EnergySector.shift`](../papers/measure-2026-12-24/R68/Shell/Shell.lean#L35) | — | — |
| [`EnergySector.dilationLoss`](../papers/measure-2026-12-24/R68/Shell/Shell.lean#L37) | — | — |
| [`EnergySector.totalLoss`](../papers/measure-2026-12-24/R68/Shell/Shell.lean#L40) | — | — |

## R68.Tensor.Tensor

[Open `papers/measure-2026-12-24/R68/Tensor/Tensor.lean`](../papers/measure-2026-12-24/R68/Tensor/Tensor.lean) · 71 lines · [Study](../papers/measure-2026-12-24/R68/Tensor/README.md) · [Compiler report](../papers/measure-2026-12-24/R68/Tensor/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ShearRecord.projected`](../papers/measure-2026-12-24/R68/Tensor/Tensor.lean#L15) | — | — |
| [`ShearRecord.recover`](../papers/measure-2026-12-24/R68/Tensor/Tensor.lean#L20) | — | — |
| [`ShearRecord.unique`](../papers/measure-2026-12-24/R68/Tensor/Tensor.lean#L27) | — | — |
| [`ShearRecord.kernelTwo`](../papers/measure-2026-12-24/R68/Tensor/Tensor.lean#L33) | — | — |
| [`ShearRecord.recoverTwo`](../papers/measure-2026-12-24/R68/Tensor/Tensor.lean#L39) | — | — |
| [`ShearRecord.invisible`](../papers/measure-2026-12-24/R68/Tensor/Tensor.lean#L46) | — | — |
| [`ShearRecord.separatesAxis`](../papers/measure-2026-12-24/R68/Tensor/Tensor.lean#L56) | — | — |
| [`ShearRecord.separatesLong`](../papers/measure-2026-12-24/R68/Tensor/Tensor.lean#L59) | — | — |

## R69.Contact.Contact

[Open `papers/measure-2026-12-24/R69/Contact/Contact.lean`](../papers/measure-2026-12-24/R69/Contact/Contact.lean) · 60 lines · [Study](../papers/measure-2026-12-24/R69/Contact/README.md) · [Compiler report](../papers/measure-2026-12-24/R69/Contact/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BoundedContact.relativeRate`](../papers/measure-2026-12-24/R69/Contact/Contact.lean#L9) | — | — |
| [`BoundedContact.orbitAcceleration`](../papers/measure-2026-12-24/R69/Contact/Contact.lean#L15) | — | — |
| [`BoundedContact.source`](../papers/measure-2026-12-24/R69/Contact/Contact.lean#L21) | — | — |
| [`BoundedContact.phaseChord`](../papers/measure-2026-12-24/R69/Contact/Contact.lean#L28) | — | — |
| [`BoundedContact.price`](../papers/measure-2026-12-24/R69/Contact/Contact.lean#L34) | — | — |
| [`BoundedContact.weighted`](../papers/measure-2026-12-24/R69/Contact/Contact.lean#L40) | — | — |
| [`BoundedContact.constantContact`](../papers/measure-2026-12-24/R69/Contact/Contact.lean#L46) | — | — |

## R69.Counter.Counter

[Open `papers/measure-2026-12-24/R69/Counter/Counter.lean`](../papers/measure-2026-12-24/R69/Counter/Counter.lean) · 127 lines · [Study](../papers/measure-2026-12-24/R69/Counter/README.md) · [Compiler report](../papers/measure-2026-12-24/R69/Counter/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ClockCounter.reversible`](../papers/measure-2026-12-24/R69/Counter/Counter.lean#L25) | — | — |
| [`ClockCounter.counts`](../papers/measure-2026-12-24/R69/Counter/Counter.lean#L31) | — | — |
| [`ClockCounter.turns`](../papers/measure-2026-12-24/R69/Counter/Counter.lean#L38) | — | — |
| [`ClockCounter.rewinds`](../papers/measure-2026-12-24/R69/Counter/Counter.lean#L42) | — | — |
| [`ClockCounter.cycles`](../papers/measure-2026-12-24/R69/Counter/Counter.lean#L51) | — | — |
| [`ClockCounter.kineticBudget`](../papers/measure-2026-12-24/R69/Counter/Counter.lean#L55) | — | — |
| [`ClockCounter.returnMargin`](../papers/measure-2026-12-24/R69/Counter/Counter.lean#L61) | — | — |
| [`ClockCounter.ambiguity`](../papers/measure-2026-12-24/R69/Counter/Counter.lean#L65) | — | — |
| [`ClockCounter.resource`](../papers/measure-2026-12-24/R69/Counter/Counter.lean#L68) | — | — |
| [`ClockCounter.packetError`](../papers/measure-2026-12-24/R69/Counter/Counter.lean#L76) | — | — |
| [`ClockCounter.dimensionLimit`](../papers/measure-2026-12-24/R69/Counter/Counter.lean#L93) | — | — |
| [`ClockCounter.finiteCounter`](../papers/measure-2026-12-24/R69/Counter/Counter.lean#L104) | — | — |

## R69.Keep.Keep

[Open `papers/measure-2026-12-24/R69/Keep/Keep.lean`](../papers/measure-2026-12-24/R69/Keep/Keep.lean) · 80 lines · [Study](../papers/measure-2026-12-24/R69/Keep/README.md) · [Compiler report](../papers/measure-2026-12-24/R69/Keep/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`StoredBit.massShell`](../papers/measure-2026-12-24/R69/Keep/Keep.lean#L10) | — | — |
| [`StoredBit.positiveDenominator`](../papers/measure-2026-12-24/R69/Keep/Keep.lean#L15) | — | — |
| [`StoredBit.translation`](../papers/measure-2026-12-24/R69/Keep/Keep.lean#L18) | — | — |
| [`StoredBit.shiftedSquare`](../papers/measure-2026-12-24/R69/Keep/Keep.lean#L21) | — | — |
| [`StoredBit.onePass`](../papers/measure-2026-12-24/R69/Keep/Keep.lean#L24) | — | — |
| [`StoredBit.noPass`](../papers/measure-2026-12-24/R69/Keep/Keep.lean#L30) | — | — |
| [`StoredBit.uniformError`](../papers/measure-2026-12-24/R69/Keep/Keep.lean#L36) | — | — |
| [`StoredBit.persistentBit`](../papers/measure-2026-12-24/R69/Keep/Keep.lean#L40) | — | — |
| [`StoredBit.flip`](../papers/measure-2026-12-24/R69/Keep/Keep.lean#L49) | — | — |
| [`StoredBit.noStableRead`](../papers/measure-2026-12-24/R69/Keep/Keep.lean#L57) | — | — |

## R69.Lattice.Lattice

[Open `papers/measure-2026-12-24/R69/Lattice/Lattice.lean`](../papers/measure-2026-12-24/R69/Lattice/Lattice.lean) · 91 lines · [Study](../papers/measure-2026-12-24/R69/Lattice/README.md) · [Compiler report](../papers/measure-2026-12-24/R69/Lattice/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`WindingPacket.schurIdentity`](../papers/measure-2026-12-24/R69/Lattice/Lattice.lean#L12) | — | — |
| [`WindingPacket.schurFloor`](../papers/measure-2026-12-24/R69/Lattice/Lattice.lean#L30) | — | — |
| [`WindingPacket.tailExpansion`](../papers/measure-2026-12-24/R69/Lattice/Lattice.lean#L33) | — | — |
| [`WindingPacket.receiverTrace`](../papers/measure-2026-12-24/R69/Lattice/Lattice.lean#L36) | — | — |
| [`WindingPacket.balance`](../papers/measure-2026-12-24/R69/Lattice/Lattice.lean#L40) | — | — |
| [`WindingPacket.calibratedRate`](../papers/measure-2026-12-24/R69/Lattice/Lattice.lean#L44) | — | — |
| [`WindingPacket.overlapLoss`](../papers/measure-2026-12-24/R69/Lattice/Lattice.lean#L48) | — | — |
| [`WindingPacket.ageRate`](../papers/measure-2026-12-24/R69/Lattice/Lattice.lean#L51) | — | — |
| [`WindingPacket.rationalizedRate`](../papers/measure-2026-12-24/R69/Lattice/Lattice.lean#L56) | — | — |
| [`WindingPacket.jointFloor`](../papers/measure-2026-12-24/R69/Lattice/Lattice.lean#L63) | — | — |
| [`WindingPacket.needThree`](../papers/measure-2026-12-24/R69/Lattice/Lattice.lean#L69) | — | — |
| [`WindingPacket.doubleArc`](../papers/measure-2026-12-24/R69/Lattice/Lattice.lean#L73) | — | — |

## R69.Spectrum.Spectrum

[Open `papers/measure-2026-12-24/R69/Spectrum/Spectrum.lean`](../papers/measure-2026-12-24/R69/Spectrum/Spectrum.lean) · 135 lines · [Study](../papers/measure-2026-12-24/R69/Spectrum/README.md) · [Compiler report](../papers/measure-2026-12-24/R69/Spectrum/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`FrozenSpectrum.eliminateMomentum`](../papers/measure-2026-12-24/R69/Spectrum/Spectrum.lean#L10) | — | — |
| [`FrozenSpectrum.shellRatio`](../papers/measure-2026-12-24/R69/Spectrum/Spectrum.lean#L17) | — | — |
| [`FrozenSpectrum.resonanceEnergy`](../papers/measure-2026-12-24/R69/Spectrum/Spectrum.lean#L26) | — | — |
| [`FrozenSpectrum.shellOffset`](../papers/measure-2026-12-24/R69/Spectrum/Spectrum.lean#L33) | — | — |
| [`FrozenSpectrum.sharpSquare`](../papers/measure-2026-12-24/R69/Spectrum/Spectrum.lean#L39) | — | — |
| [`FrozenSpectrum.boundOffset`](../papers/measure-2026-12-24/R69/Spectrum/Spectrum.lean#L42) | — | — |
| [`FrozenSpectrum.noLongitudinalMatch`](../papers/measure-2026-12-24/R69/Spectrum/Spectrum.lean#L57) | — | — |
| [`FrozenSpectrum.secant`](../papers/measure-2026-12-24/R69/Spectrum/Spectrum.lean#L65) | — | — |
| [`FrozenSpectrum.convexNumerator`](../papers/measure-2026-12-24/R69/Spectrum/Spectrum.lean#L70) | — | — |
| [`FrozenSpectrum.forbidCross`](../papers/measure-2026-12-24/R69/Spectrum/Spectrum.lean#L75) | — | — |
| [`FrozenSpectrum.contrastBudget`](../papers/measure-2026-12-24/R69/Spectrum/Spectrum.lean#L80) | — | — |
| [`FrozenSpectrum.referenceBand`](../papers/measure-2026-12-24/R69/Spectrum/Spectrum.lean#L88) | — | — |
| [`FrozenSpectrum.edgeBound`](../papers/measure-2026-12-24/R69/Spectrum/Spectrum.lean#L91) | — | — |
| [`FrozenSpectrum.referenceBound`](../papers/measure-2026-12-24/R69/Spectrum/Spectrum.lean#L95) | — | — |
| [`FrozenSpectrum.referenceOptimum`](../papers/measure-2026-12-24/R69/Spectrum/Spectrum.lean#L110) | — | — |

## R69.Stress.Stress

[Open `papers/measure-2026-12-24/R69/Stress/Stress.lean`](../papers/measure-2026-12-24/R69/Stress/Stress.lean) · 92 lines · [Study](../papers/measure-2026-12-24/R69/Stress/README.md) · [Compiler report](../papers/measure-2026-12-24/R69/Stress/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`QuantumStress.kineticDifference`](../papers/measure-2026-12-24/R69/Stress/Stress.lean#L9) | — | — |
| [`QuantumStress.kineticBound`](../papers/measure-2026-12-24/R69/Stress/Stress.lean#L14) | — | — |
| [`QuantumStress.sameOrder`](../papers/measure-2026-12-24/R69/Stress/Stress.lean#L27) | — | — |
| [`QuantumStress.stressResidual`](../papers/measure-2026-12-24/R69/Stress/Stress.lean#L37) | — | — |
| [`QuantumStress.conservation`](../papers/measure-2026-12-24/R69/Stress/Stress.lean#L49) | — | — |
| [`QuantumStress.squaredWork`](../papers/measure-2026-12-24/R69/Stress/Stress.lean#L55) | — | — |
| [`QuantumStress.integratingFactor`](../papers/measure-2026-12-24/R69/Stress/Stress.lean#L60) | — | — |
| [`QuantumStress.initialExpansion`](../papers/measure-2026-12-24/R69/Stress/Stress.lean#L64) | — | — |
| [`QuantumStress.comparison`](../papers/measure-2026-12-24/R69/Stress/Stress.lean#L71) | — | — |
| [`QuantumStress.crossing`](../papers/measure-2026-12-24/R69/Stress/Stress.lean#L75) | — | — |

## R70.Clock.Clock

[Open `papers/measure-2026-12-24/R70/Clock/Clock.lean`](../papers/measure-2026-12-24/R70/Clock/Clock.lean) · 71 lines · [Study](../papers/measure-2026-12-24/R70/Clock/README.md) · [Compiler report](../papers/measure-2026-12-24/R70/Clock/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`RingEnergy.sideways`](../papers/measure-2026-12-24/R70/Clock/Clock.lean#L9) | — | — |
| [`RingEnergy.timeLaw`](../papers/measure-2026-12-24/R70/Clock/Clock.lean#L13) | — | — |
| [`RingEnergy.nullPairs`](../papers/measure-2026-12-24/R70/Clock/Clock.lean#L17) | — | — |
| [`RingEnergy.sourceBounds`](../papers/measure-2026-12-24/R70/Clock/Clock.lean#L21) | — | — |
| [`RingEnergy.diamond`](../papers/measure-2026-12-24/R70/Clock/Clock.lean#L25) | — | — |
| [`RingEnergy.bounds`](../papers/measure-2026-12-24/R70/Clock/Clock.lean#L29) | — | — |
| [`RingEnergy.uniqueJets`](../papers/measure-2026-12-24/R70/Clock/Clock.lean#L35) | — | — |
| [`RingEnergy.residual`](../papers/measure-2026-12-24/R70/Clock/Clock.lean#L38) | — | — |
| [`RingEnergy.pilot`](../papers/measure-2026-12-24/R70/Clock/Clock.lean#L41) | — | — |
| [`RingEnergy.signRecovery`](../papers/measure-2026-12-24/R70/Clock/Clock.lean#L45) | — | — |
| [`RingEnergy.noPhase`](../papers/measure-2026-12-24/R70/Clock/Clock.lean#L48) | — | — |
| [`RingEnergy.contrast`](../papers/measure-2026-12-24/R70/Clock/Clock.lean#L52) | — | — |

## R70.Front.Front

[Open `papers/measure-2026-12-24/R70/Front/Front.lean`](../papers/measure-2026-12-24/R70/Front/Front.lean) · 116 lines · [Study](../papers/measure-2026-12-24/R70/Front/README.md) · [Compiler report](../papers/measure-2026-12-24/R70/Front/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`SpinFront.remoteAmplitude`](../papers/measure-2026-12-24/R70/Front/Front.lean#L10) | — | — |
| [`SpinFront.precession`](../papers/measure-2026-12-24/R70/Front/Front.lean#L15) | — | — |
| [`SpinFront.work`](../papers/measure-2026-12-24/R70/Front/Front.lean#L24) | — | — |
| [`SpinFront.torque`](../papers/measure-2026-12-24/R70/Front/Front.lean#L32) | — | — |
| [`SpinFront.torqueWeight`](../papers/measure-2026-12-24/R70/Front/Front.lean#L38) | — | — |
| [`SpinFront.chirality`](../papers/measure-2026-12-24/R70/Front/Front.lean#L45) | — | — |
| [`SpinFront.relativeBound`](../papers/measure-2026-12-24/R70/Front/Front.lean#L51) | — | — |
| [`SpinFront.outsideSlope`](../papers/measure-2026-12-24/R70/Front/Front.lean#L58) | — | — |
| [`SpinFront.cone`](../papers/measure-2026-12-24/R70/Front/Front.lean#L64) | — | — |
| [`SpinFront.bandProbability`](../papers/measure-2026-12-24/R70/Front/Front.lean#L78) | — | — |
| [`SpinFront.flatPack`](../papers/measure-2026-12-24/R70/Front/Front.lean#L83) | — | — |
| [`SpinFront.spinAngle`](../papers/measure-2026-12-24/R70/Front/Front.lean#L88) | — | — |
| [`SpinFront.tailMoment`](../papers/measure-2026-12-24/R70/Front/Front.lean#L93) | — | — |
| [`SpinFront.strictCost`](../papers/measure-2026-12-24/R70/Front/Front.lean#L98) | — | — |

## R70.Letters.Letters

[Open `papers/measure-2026-12-24/R70/Letters/Letters.lean`](../papers/measure-2026-12-24/R70/Letters/Letters.lean) · 86 lines · [Study](../papers/measure-2026-12-24/R70/Letters/README.md) · [Compiler report](../papers/measure-2026-12-24/R70/Letters/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ClockLetters.mode_occupation`](../papers/measure-2026-12-24/R70/Letters/Letters.lean#L9) | — | — |
| [`ClockLetters.harmonic_ratio`](../papers/measure-2026-12-24/R70/Letters/Letters.lean#L12) | — | — |
| [`ClockLetters.half_support`](../papers/measure-2026-12-24/R70/Letters/Letters.lean#L18) | — | — |
| [`ClockLetters.dual_pos`](../papers/measure-2026-12-24/R70/Letters/Letters.lean#L21) | — | — |
| [`ClockLetters.dual_trace`](../papers/measure-2026-12-24/R70/Letters/Letters.lean#L27) | — | — |
| [`ClockLetters.overlap`](../papers/measure-2026-12-24/R70/Letters/Letters.lean#L30) | — | — |
| [`ClockLetters.invert_target`](../papers/measure-2026-12-24/R70/Letters/Letters.lean#L33) | — | — |
| [`ClockLetters.centered_bound`](../papers/measure-2026-12-24/R70/Letters/Letters.lean#L44) | — | — |
| [`ClockLetters.simplex_monotone`](../papers/measure-2026-12-24/R70/Letters/Letters.lean#L47) | — | — |
| [`ClockLetters.gram_spectrum`](../papers/measure-2026-12-24/R70/Letters/Letters.lean#L57) | — | — |
| [`ClockLetters.square_root_error`](../papers/measure-2026-12-24/R70/Letters/Letters.lean#L60) | — | — |
| [`ClockLetters.distinct_average`](../papers/measure-2026-12-24/R70/Letters/Letters.lean#L65) | — | — |
| [`ClockLetters.cutoff`](../papers/measure-2026-12-24/R70/Letters/Letters.lean#L68) | — | — |

## R70.Light.Light

[Open `papers/measure-2026-12-24/R70/Light/Light.lean`](../papers/measure-2026-12-24/R70/Light/Light.lean) · 137 lines · [Study](../papers/measure-2026-12-24/R70/Light/README.md) · [Compiler report](../papers/measure-2026-12-24/R70/Light/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`NullEcho.radiationBudget`](../papers/measure-2026-12-24/R70/Light/Light.lean#L11) | — | — |
| [`NullEcho.oppositeFlux`](../papers/measure-2026-12-24/R70/Light/Light.lean#L15) | — | — |
| [`NullEcho.fieldPair`](../papers/measure-2026-12-24/R70/Light/Light.lean#L19) | — | — |
| [`NullEcho.clockRate`](../papers/measure-2026-12-24/R70/Light/Light.lean#L24) | — | — |
| [`NullEcho.attenuated`](../papers/measure-2026-12-24/R70/Light/Light.lean#L28) | — | — |
| [`NullEcho.finiteGain`](../papers/measure-2026-12-24/R70/Light/Light.lean#L33) | — | — |
| [`NullEcho.minimumField`](../papers/measure-2026-12-24/R70/Light/Light.lean#L39) | — | — |
| [`NullEcho.conservation`](../papers/measure-2026-12-24/R70/Light/Light.lean#L46) | — | — |
| [`NullEcho.shear`](../papers/measure-2026-12-24/R70/Light/Light.lean#L53) | — | — |
| [`NullEcho.volume`](../papers/measure-2026-12-24/R70/Light/Light.lean#L61) | — | — |
| [`NullEcho.compact`](../papers/measure-2026-12-24/R70/Light/Light.lean#L66) | — | — |
| [`NullEcho.beamOnly`](../papers/measure-2026-12-24/R70/Light/Light.lean#L70) | — | — |
| [`NullEcho.finiteArrival`](../papers/measure-2026-12-24/R70/Light/Light.lean#L78) | — | — |
| [`NullEcho.restored`](../papers/measure-2026-12-24/R70/Light/Light.lean#L96) | — | — |
| [`NullEcho.stored`](../papers/measure-2026-12-24/R70/Light/Light.lean#L102) | — | — |
| [`NullEcho.exactChannels`](../papers/measure-2026-12-24/R70/Light/Light.lean#L107) | — | — |
| [`NullEcho.noForce`](../papers/measure-2026-12-24/R70/Light/Light.lean#L112) | — | — |
| [`NullEcho.openArrival`](../papers/measure-2026-12-24/R70/Light/Light.lean#L115) | — | — |

## R70.Quantum.Quantum

[Open `papers/measure-2026-12-24/R70/Quantum/Quantum.lean`](../papers/measure-2026-12-24/R70/Quantum/Quantum.lean) · 70 lines · [Study](../papers/measure-2026-12-24/R70/Quantum/README.md) · [Compiler report](../papers/measure-2026-12-24/R70/Quantum/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ReadNoise.fluxNormalization`](../papers/measure-2026-12-24/R70/Quantum/Quantum.lean#L9) | — | — |
| [`ReadNoise.displacement`](../papers/measure-2026-12-24/R70/Quantum/Quantum.lean#L13) | — | — |
| [`ReadNoise.rotorCancels`](../papers/measure-2026-12-24/R70/Quantum/Quantum.lean#L18) | — | — |
| [`ReadNoise.canonicalSquare`](../papers/measure-2026-12-24/R70/Quantum/Quantum.lean#L21) | — | — |
| [`ReadNoise.oscillatorCap`](../papers/measure-2026-12-24/R70/Quantum/Quantum.lean#L25) | — | — |
| [`ReadNoise.filterCap`](../papers/measure-2026-12-24/R70/Quantum/Quantum.lean#L28) | — | — |
| [`ReadNoise.varianceCap`](../papers/measure-2026-12-24/R70/Quantum/Quantum.lean#L35) | — | — |
| [`ReadNoise.gaussianError`](../papers/measure-2026-12-24/R70/Quantum/Quantum.lean#L41) | — | — |
| [`ReadNoise.twoSigns`](../papers/measure-2026-12-24/R70/Quantum/Quantum.lean#L44) | — | — |
| [`ReadNoise.cauchyPair`](../papers/measure-2026-12-24/R70/Quantum/Quantum.lean#L46) | — | — |
| [`ReadNoise.floor`](../papers/measure-2026-12-24/R70/Quantum/Quantum.lean#L49) | — | — |
| [`ReadNoise.squareLeak`](../papers/measure-2026-12-24/R70/Quantum/Quantum.lean#L54) | — | — |

## R70.Residue.Residue

[Open `papers/measure-2026-12-24/R70/Residue/Residue.lean`](../papers/measure-2026-12-24/R70/Residue/Residue.lean) · 159 lines · [Study](../papers/measure-2026-12-24/R70/Residue/README.md) · [Compiler report](../papers/measure-2026-12-24/R70/Residue/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`PhaseRelay.trianglePoint`](../papers/measure-2026-12-24/R70/Residue/Residue.lean#L12) | — | — |
| [`PhaseRelay.triangleFinite`](../papers/measure-2026-12-24/R70/Residue/Residue.lean#L17) | — | — |
| [`PhaseRelay.quadrature`](../papers/measure-2026-12-24/R70/Residue/Residue.lean#L46) | — | — |
| [`PhaseRelay.simultaneous`](../papers/measure-2026-12-24/R70/Residue/Residue.lean#L52) | — | — |
| [`PhaseRelay.bestOneWay`](../papers/measure-2026-12-24/R70/Residue/Residue.lean#L61) | — | — |
| [`PhaseRelay.contrastLimit`](../papers/measure-2026-12-24/R70/Residue/Residue.lean#L66) | — | — |
| [`PhaseRelay.contrastSplit`](../papers/measure-2026-12-24/R70/Residue/Residue.lean#L75) | — | — |
| [`PhaseRelay.cleanRequiresAll`](../papers/measure-2026-12-24/R70/Residue/Residue.lean#L79) | — | — |
| [`PhaseRelay.complementaryRoots`](../papers/measure-2026-12-24/R70/Residue/Residue.lean#L86) | — | — |
| [`PhaseRelay.returnTransfer`](../papers/measure-2026-12-24/R70/Residue/Residue.lean#L89) | — | — |
| [`PhaseRelay.oneWayFidelity`](../papers/measure-2026-12-24/R70/Residue/Residue.lean#L93) | — | — |
| [`PhaseRelay.returnAttained`](../papers/measure-2026-12-24/R70/Residue/Residue.lean#L101) | — | — |
| [`PhaseRelay.cannotBlend`](../papers/measure-2026-12-24/R70/Residue/Residue.lean#L106) | — | — |
| [`PhaseRelay.causalSwap`](../papers/measure-2026-12-24/R70/Residue/Residue.lean#L126) | — | — |
| [`PhaseRelay.spent`](../papers/measure-2026-12-24/R70/Residue/Residue.lean#L132) | — | — |
| [`PhaseRelay.decodeReversible`](../papers/measure-2026-12-24/R70/Residue/Residue.lean#L137) | — | — |

## R70.Twin.Twin

[Open `papers/measure-2026-12-24/R70/Twin/Twin.lean`](../papers/measure-2026-12-24/R70/Twin/Twin.lean) · 64 lines · [Study](../papers/measure-2026-12-24/R70/Twin/README.md) · [Compiler report](../papers/measure-2026-12-24/R70/Twin/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`TwinCheck.matchEnergy`](../papers/measure-2026-12-24/R70/Twin/Twin.lean#L11) | — | — |
| [`TwinCheck.matchMomentum`](../papers/measure-2026-12-24/R70/Twin/Twin.lean#L14) | — | — |
| [`TwinCheck.curvature`](../papers/measure-2026-12-24/R70/Twin/Twin.lean#L17) | — | — |
| [`TwinCheck.slope`](../papers/measure-2026-12-24/R70/Twin/Twin.lean#L22) | — | — |
| [`TwinCheck.localPhase`](../papers/measure-2026-12-24/R70/Twin/Twin.lean#L27) | — | — |
| [`TwinCheck.localGradient`](../papers/measure-2026-12-24/R70/Twin/Twin.lean#L32) | — | — |
| [`TwinCheck.hiddenCost`](../papers/measure-2026-12-24/R70/Twin/Twin.lean#L37) | — | — |
| [`TwinCheck.bound`](../papers/measure-2026-12-24/R70/Twin/Twin.lean#L40) | — | — |
| [`TwinCheck.separated`](../papers/measure-2026-12-24/R70/Twin/Twin.lean#L45) | — | — |
| [`TwinCheck.lostControl`](../papers/measure-2026-12-24/R70/Twin/Twin.lean#L50) | — | — |

## R70.Wave.Wave

[Open `papers/measure-2026-12-24/R70/Wave/Wave.lean`](../papers/measure-2026-12-24/R70/Wave/Wave.lean) · 69 lines · [Study](../papers/measure-2026-12-24/R70/Wave/README.md) · [Compiler report](../papers/measure-2026-12-24/R70/Wave/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`LocalWave.traceEquation`](../papers/measure-2026-12-24/R70/Wave/Wave.lean#L9) | — | — |
| [`LocalWave.constraintCompatibility`](../papers/measure-2026-12-24/R70/Wave/Wave.lean#L17) | — | — |
| [`LocalWave.slopeBudget`](../papers/measure-2026-12-24/R70/Wave/Wave.lean#L22) | — | — |
| [`LocalWave.signs`](../papers/measure-2026-12-24/R70/Wave/Wave.lean#L29) | — | — |
| [`LocalWave.localEnergy`](../papers/measure-2026-12-24/R70/Wave/Wave.lean#L33) | — | — |
| [`LocalWave.coneLoss`](../papers/measure-2026-12-24/R70/Wave/Wave.lean#L37) | — | — |
| [`LocalWave.modeIdentity`](../papers/measure-2026-12-24/R70/Wave/Wave.lean#L41) | — | — |
| [`LocalWave.modeDissipation`](../papers/measure-2026-12-24/R70/Wave/Wave.lean#L48) | — | — |
| [`LocalWave.pulseError`](../papers/measure-2026-12-24/R70/Wave/Wave.lean#L53) | — | — |

## R70.Window.Window

[Open `papers/measure-2026-12-24/R70/Window/Window.lean`](../papers/measure-2026-12-24/R70/Window/Window.lean) · 73 lines · [Study](../papers/measure-2026-12-24/R70/Window/README.md) · [Compiler report](../papers/measure-2026-12-24/R70/Window/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`CausalWindow.radialLaplacian`](../papers/measure-2026-12-24/R70/Window/Window.lean#L9) | — | — |
| [`CausalWindow.meanProjection`](../papers/measure-2026-12-24/R70/Window/Window.lean#L15) | — | — |
| [`CausalWindow.radialRange`](../papers/measure-2026-12-24/R70/Window/Window.lean#L21) | — | — |
| [`CausalWindow.hiddenRegion`](../papers/measure-2026-12-24/R70/Window/Window.lean#L27) | — | — |
| [`CausalWindow.noShortDecoder`](../papers/measure-2026-12-24/R70/Window/Window.lean#L31) | — | — |
| [`CausalWindow.slopeRemoval`](../papers/measure-2026-12-24/R70/Window/Window.lean#L36) | — | — |
| [`CausalWindow.logarithmicEcho`](../papers/measure-2026-12-24/R70/Window/Window.lean#L38) | — | — |
| [`CausalWindow.rawFunctional`](../papers/measure-2026-12-24/R70/Window/Window.lean#L41) | — | — |
| [`CausalWindow.liftInvariant`](../papers/measure-2026-12-24/R70/Window/Window.lean#L44) | — | — |
| [`CausalWindow.errorBudget`](../papers/measure-2026-12-24/R70/Window/Window.lean#L47) | — | — |
| [`CausalWindow.identifiesLaw`](../papers/measure-2026-12-24/R70/Window/Window.lean#L52) | — | — |

## R71.Budget.Budget

[Open `papers/measure-2026-12-24/R71/Budget/Budget.lean`](../papers/measure-2026-12-24/R71/Budget/Budget.lean) · 106 lines · [Study](../papers/measure-2026-12-24/R71/Budget/README.md) · [Compiler report](../papers/measure-2026-12-24/R71/Budget/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`LocalBudget.branchEnergy`](../papers/measure-2026-12-24/R71/Budget/Budget.lean#L9) | — | — |
| [`LocalBudget.branchMomentum`](../papers/measure-2026-12-24/R71/Budget/Budget.lean#L13) | — | — |
| [`LocalBudget.fieldWork`](../papers/measure-2026-12-24/R71/Budget/Budget.lean#L16) | — | — |
| [`LocalBudget.fieldForce`](../papers/measure-2026-12-24/R71/Budget/Budget.lean#L20) | — | — |
| [`LocalBudget.noFreeRepair`](../papers/measure-2026-12-24/R71/Budget/Budget.lean#L24) | — | — |
| [`LocalBudget.nullWard`](../papers/measure-2026-12-24/R71/Budget/Budget.lean#L29) | — | — |
| [`LocalBudget.totalLocal`](../papers/measure-2026-12-24/R71/Budget/Budget.lean#L35) | — | — |
| [`LocalBudget.nullPositive`](../papers/measure-2026-12-24/R71/Budget/Budget.lean#L43) | — | — |
| [`LocalBudget.componentSquares`](../papers/measure-2026-12-24/R71/Budget/Budget.lean#L46) | — | — |
| [`LocalBudget.streamBuffer`](../papers/measure-2026-12-24/R71/Budget/Budget.lean#L52) | — | — |
| [`LocalBudget.commonMode`](../papers/measure-2026-12-24/R71/Budget/Budget.lean#L57) | — | — |
| [`LocalBudget.staticCost`](../papers/measure-2026-12-24/R71/Budget/Budget.lean#L59) | — | — |
| [`LocalBudget.precharge`](../papers/measure-2026-12-24/R71/Budget/Budget.lean#L68) | — | — |
| [`LocalBudget.excess`](../papers/measure-2026-12-24/R71/Budget/Budget.lean#L73) | — | — |
| [`LocalBudget.tailRatio`](../papers/measure-2026-12-24/R71/Budget/Budget.lean#L78) | — | — |
| [`LocalBudget.variationWitness`](../papers/measure-2026-12-24/R71/Budget/Budget.lean#L84) | — | — |

## R71.Control.Control

[Open `papers/measure-2026-12-24/R71/Control/Control.lean`](../papers/measure-2026-12-24/R71/Control/Control.lean) · 148 lines · [Study](../papers/measure-2026-12-24/R71/Control/README.md) · [Compiler report](../papers/measure-2026-12-24/R71/Control/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Longitudinal.sourceDifference`](../papers/measure-2026-12-24/R71/Control/Control.lean#L9) | — | — |
| [`Longitudinal.tidalSign`](../papers/measure-2026-12-24/R71/Control/Control.lean#L15) | — | — |
| [`Longitudinal.recoverGram`](../papers/measure-2026-12-24/R71/Control/Control.lean#L18) | — | — |
| [`Longitudinal.determinant`](../papers/measure-2026-12-24/R71/Control/Control.lean#L25) | — | — |
| [`Longitudinal.denominator`](../papers/measure-2026-12-24/R71/Control/Control.lean#L29) | — | — |
| [`Longitudinal.readout`](../papers/measure-2026-12-24/R71/Control/Control.lean#L33) | — | — |
| [`Longitudinal.oneControlTwin`](../papers/measure-2026-12-24/R71/Control/Control.lean#L39) | — | — |
| [`Longitudinal.splitCost`](../papers/measure-2026-12-24/R71/Control/Control.lean#L42) | — | — |
| [`Longitudinal.extractCross`](../papers/measure-2026-12-24/R71/Control/Control.lean#L45) | — | — |
| [`Longitudinal.secondDifference`](../papers/measure-2026-12-24/R71/Control/Control.lean#L49) | — | — |
| [`Longitudinal.matrixRatio`](../papers/measure-2026-12-24/R71/Control/Control.lean#L52) | — | — |
| [`Longitudinal.calibratedSplit`](../papers/measure-2026-12-24/R71/Control/Control.lean#L59) | — | — |
| [`Longitudinal.leftRight`](../papers/measure-2026-12-24/R71/Control/Control.lean#L63) | — | — |
| [`Longitudinal.directionTransfer`](../papers/measure-2026-12-24/R71/Control/Control.lean#L66) | — | — |
| [`Longitudinal.energySlope`](../papers/measure-2026-12-24/R71/Control/Control.lean#L71) | — | — |
| [`Longitudinal.rankDrop`](../papers/measure-2026-12-24/R71/Control/Control.lean#L77) | — | — |
| [`Longitudinal.transport`](../papers/measure-2026-12-24/R71/Control/Control.lean#L82) | — | — |
| [`Longitudinal.momentum`](../papers/measure-2026-12-24/R71/Control/Control.lean#L87) | — | — |
| [`Longitudinal.persistentLine`](../papers/measure-2026-12-24/R71/Control/Control.lean#L90) | — | — |
| [`Longitudinal.crossAll`](../papers/measure-2026-12-24/R71/Control/Control.lean#L97) | — | — |
| [`Longitudinal.contraction`](../papers/measure-2026-12-24/R71/Control/Control.lean#L107) | — | — |
| [`Longitudinal.stability`](../papers/measure-2026-12-24/R71/Control/Control.lean#L110) | — | — |
| [`Longitudinal.shortSlab`](../papers/measure-2026-12-24/R71/Control/Control.lean#L115) | — | — |
| [`Longitudinal.equalWeights`](../papers/measure-2026-12-24/R71/Control/Control.lean#L119) | — | — |

## R71.Inverse.Inverse

[Open `papers/measure-2026-12-24/R71/Inverse/Inverse.lean`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean) · 710 lines · [Study](../papers/measure-2026-12-24/R71/Inverse/README.md) · [Compiler report](../papers/measure-2026-12-24/R71/Inverse/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ProbeInverse.firstStep`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L42) | — | — |
| [`ProbeInverse.secondStep`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L54) | — | — |
| [`ProbeInverse.thirdStep`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L64) | — | — |
| [`ProbeInverse.sameStep`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L70) | — | — |
| [`ProbeInverse.sameGap`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L78) | — | — |
| [`ProbeInverse.gapKernel`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L91) | The kernel consists of additive constants for profiles continuous at zero. | — |
| [`ProbeInverse.inverse`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L124) | — | — |
| [`ProbeInverse.derivativeOnZ`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L137) | — | — |
| [`ProbeInverse.thirdDerivative`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L155) | — | — |
| [`ProbeInverse.momentFTC`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L167) | — | — |
| [`ProbeInverse.integralInverse`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L188) | — | — |
| [`ProbeInverse.localMomentFTC`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L195) | — | — |
| [`ProbeInverse.allRadii`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L233) | — | — |
| [`ProbeInverse.sameDerivative`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L243) | — | — |
| [`ProbeInverse.densityAndTwist`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L255) | — | — |
| [`ProbeInverse.radiusAgreement`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L285) | — | — |
| [`ProbeInverse.responseToMetric`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L305) | Travel density and twist determine every nonnegative radius obeying the integrated trajectory identity. | — |
| [`ProbeInverse.addToDerivative`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L319) | Differentiate the actual two-radius composition, using a right derivative at zero. | — |
| [`ProbeInverse.radialLaw`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L340) | The bounded-ratio evolution forces the radial equation wherever S is positive. | — |
| [`ProbeInverse.compositionToRadial`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L355) | — | — |
| [`ProbeInverse.timeFTC`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L388) | — | — |
| [`ProbeInverse.integratedRadius`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L410) | — | — |
| [`ProbeInverse.gainDerivative`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L448) | — | — |
| [`ProbeInverse.slopeRegularity`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L459) | — | — |
| [`ProbeInverse.launchFromMotion`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L474) | Recover both nonzero launch coefficients by differentiating the radial equation. No values of the second or third derivatives of density are assumed. | — |
| [`ProbeInverse.inverseFromMotion`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L501) | The integral response and smooth positive radial dynamics determine the density, squared twist and angular scale on the entire observed segment. | — |
| [`ProbeInverse.halfReading`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L518) | — | — |
| [`ProbeInverse.measuredTransform`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L529) | — | — |
| [`ProbeInverse.compensatedInverse`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L568) | A single theorem from compensated, finite-radius integrals to uniqueness of the outward density, squared twist and angular scale. | — |
| [`ProbeInverse.reciprocalSpeed`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L605) | — | — |
| [`ProbeInverse.fromClockLeg`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L614) | — | — |
| [`ProbeInverse.clockLegInverse`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L631) | — | — |
| [`ProbeInverse.readingToHyperbolic`](../papers/measure-2026-12-24/R71/Inverse/Inverse.lean#L646) | The ratio belongs to the first reconstruction. Every rival with the same integrated record inherits the metric and the second-derivative law. | — |

## R71.Rigidity.Rigidity

[Open `papers/measure-2026-12-24/R71/Rigidity/Rigidity.lean`](../papers/measure-2026-12-24/R71/Rigidity/Rigidity.lean) · 79 lines · [Study](../papers/measure-2026-12-24/R71/Rigidity/README.md) · [Compiler report](../papers/measure-2026-12-24/R71/Rigidity/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`SingleReading.sourceComparison`](../papers/measure-2026-12-24/R71/Rigidity/Rigidity.lean#L12) | — | — |
| [`SingleReading.densityComparison`](../papers/measure-2026-12-24/R71/Rigidity/Rigidity.lean#L15) | — | — |
| [`SingleReading.kernel`](../papers/measure-2026-12-24/R71/Rigidity/Rigidity.lean#L18) | — | — |
| [`SingleReading.integralRigidity`](../papers/measure-2026-12-24/R71/Rigidity/Rigidity.lean#L26) | — | — |
| [`SingleReading.weightedCertificate`](../papers/measure-2026-12-24/R71/Rigidity/Rigidity.lean#L46) | — | — |
| [`SingleReading.finiteTolerance`](../papers/measure-2026-12-24/R71/Rigidity/Rigidity.lean#L61) | — | — |
| [`SingleReading.feedbackBound`](../papers/measure-2026-12-24/R71/Rigidity/Rigidity.lean#L65) | — | — |

## R71.Signal.Signal

[Open `papers/measure-2026-12-24/R71/Signal/Signal.lean`](../papers/measure-2026-12-24/R71/Signal/Signal.lean) · 107 lines · [Study](../papers/measure-2026-12-24/R71/Signal/README.md) · [Compiler report](../papers/measure-2026-12-24/R71/Signal/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`RingRecord.kinetic`](../papers/measure-2026-12-24/R71/Signal/Signal.lean#L9) | — | — |
| [`RingRecord.reduction`](../papers/measure-2026-12-24/R71/Signal/Signal.lean#L11) | — | — |
| [`RingRecord.expansion`](../papers/measure-2026-12-24/R71/Signal/Signal.lean#L16) | — | — |
| [`RingRecord.positivePair`](../papers/measure-2026-12-24/R71/Signal/Signal.lean#L21) | — | — |
| [`RingRecord.response`](../papers/measure-2026-12-24/R71/Signal/Signal.lean#L26) | — | — |
| [`RingRecord.velocityCharge`](../papers/measure-2026-12-24/R71/Signal/Signal.lean#L35) | — | — |
| [`RingRecord.modulated`](../papers/measure-2026-12-24/R71/Signal/Signal.lean#L42) | — | — |
| [`RingRecord.cross`](../papers/measure-2026-12-24/R71/Signal/Signal.lean#L48) | — | — |
| [`RingRecord.sqrtRate`](../papers/measure-2026-12-24/R71/Signal/Signal.lean#L53) | — | — |
| [`RingRecord.relayError`](../papers/measure-2026-12-24/R71/Signal/Signal.lean#L58) | — | — |
| [`RingRecord.inverseVelocity`](../papers/measure-2026-12-24/R71/Signal/Signal.lean#L61) | — | — |
| [`RingRecord.forwardOrder`](../papers/measure-2026-12-24/R71/Signal/Signal.lean#L66) | — | — |
| [`RingRecord.twoWidths`](../papers/measure-2026-12-24/R71/Signal/Signal.lean#L77) | — | — |
| [`RingRecord.chooseBand`](../papers/measure-2026-12-24/R71/Signal/Signal.lean#L80) | — | — |
| [`RingRecord.finalRisk`](../papers/measure-2026-12-24/R71/Signal/Signal.lean#L86) | — | — |

## R71.Source.Source

[Open `papers/measure-2026-12-24/R71/Source/Source.lean`](../papers/measure-2026-12-24/R71/Source/Source.lean) · 127 lines · [Study](../papers/measure-2026-12-24/R71/Source/README.md) · [Compiler report](../papers/measure-2026-12-24/R71/Source/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`AutonomousSource.homogeneousPower`](../papers/measure-2026-12-24/R71/Source/Source.lean#L9) | — | — |
| [`AutonomousSource.transferShares`](../papers/measure-2026-12-24/R71/Source/Source.lean#L14) | — | — |
| [`AutonomousSource.fractionalLaw`](../papers/measure-2026-12-24/R71/Source/Source.lean#L19) | — | — |
| [`AutonomousSource.warpedCurvature`](../papers/measure-2026-12-24/R71/Source/Source.lean#L24) | — | — |
| [`AutonomousSource.radialLength`](../papers/measure-2026-12-24/R71/Source/Source.lean#L29) | — | — |
| [`AutonomousSource.angularForces`](../papers/measure-2026-12-24/R71/Source/Source.lean#L34) | — | — |
| [`AutonomousSource.radialEnergy`](../papers/measure-2026-12-24/R71/Source/Source.lean#L38) | — | — |
| [`AutonomousSource.geodesicConservation`](../papers/measure-2026-12-24/R71/Source/Source.lean#L43) | — | — |
| [`AutonomousSource.twoTimes`](../papers/measure-2026-12-24/R71/Source/Source.lean#L46) | — | — |
| [`AutonomousSource.kernelDifference`](../papers/measure-2026-12-24/R71/Source/Source.lean#L49) | — | — |
| [`AutonomousSource.powerIdentification`](../papers/measure-2026-12-24/R71/Source/Source.lean#L52) | — | — |
| [`AutonomousSource.curvatureIdentification`](../papers/measure-2026-12-24/R71/Source/Source.lean#L61) | — | — |
| [`AutonomousSource.counterfeit`](../papers/measure-2026-12-24/R71/Source/Source.lean#L67) | — | — |
| [`AutonomousSource.withinBudget`](../papers/measure-2026-12-24/R71/Source/Source.lean#L75) | — | — |
| [`AutonomousSource.projectedHistory`](../papers/measure-2026-12-24/R71/Source/Source.lean#L80) | — | — |
| [`AutonomousSource.errorPair`](../papers/measure-2026-12-24/R71/Source/Source.lean#L87) | — | — |
| [`AutonomousSource.errorTriple`](../papers/measure-2026-12-24/R71/Source/Source.lean#L92) | — | — |
| [`AutonomousSource.separate`](../papers/measure-2026-12-24/R71/Source/Source.lean#L103) | — | — |

## R72.Cone.Cone

[Open `papers/measure-2026-12-24/R72/Cone/Cone.lean`](../papers/measure-2026-12-24/R72/Cone/Cone.lean) · 112 lines · [Study](../papers/measure-2026-12-24/R72/Cone/README.md) · [Compiler report](../papers/measure-2026-12-24/R72/Cone/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`FirstArrival.causalCone`](../papers/measure-2026-12-24/R72/Cone/Cone.lean#L17) | — | — |
| [`FirstArrival.firstDifference`](../papers/measure-2026-12-24/R72/Cone/Cone.lean#L29) | — | — |
| [`FirstArrival.freeMotion`](../papers/measure-2026-12-24/R72/Cone/Cone.lean#L39) | — | — |
| [`FirstArrival.subtractFree`](../papers/measure-2026-12-24/R72/Cone/Cone.lean#L45) | — | — |
| [`FirstArrival.scaledKick`](../papers/measure-2026-12-24/R72/Cone/Cone.lean#L50) | — | — |
| [`FirstArrival.scaledDrift`](../papers/measure-2026-12-24/R72/Cone/Cone.lean#L55) | — | — |
| [`FirstArrival.scaledTurn`](../papers/measure-2026-12-24/R72/Cone/Cone.lean#L59) | — | — |
| [`FirstArrival.cancelLeadingScale`](../papers/measure-2026-12-24/R72/Cone/Cone.lean#L64) | — | — |
| [`FirstArrival.readErrors`](../papers/measure-2026-12-24/R72/Cone/Cone.lean#L69) | — | — |
| [`FirstArrival.beforeTrigger`](../papers/measure-2026-12-24/R72/Cone/Cone.lean#L77) | — | — |
| [`FirstArrival.atTrigger`](../papers/measure-2026-12-24/R72/Cone/Cone.lean#L78) | — | — |
| [`FirstArrival.identify`](../papers/measure-2026-12-24/R72/Cone/Cone.lean#L80) | — | — |
| [`FirstArrival.incompatible`](../papers/measure-2026-12-24/R72/Cone/Cone.lean#L89) | — | — |
| [`FirstArrival.copyRisk`](../papers/measure-2026-12-24/R72/Cone/Cone.lean#L92) | — | — |

## R72.Launch.Launch

[Open `papers/measure-2026-12-24/R72/Launch/Launch.lean`](../papers/measure-2026-12-24/R72/Launch/Launch.lean) · 135 lines · [Study](../papers/measure-2026-12-24/R72/Launch/README.md) · [Compiler report](../papers/measure-2026-12-24/R72/Launch/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Arrival.nullLaw`](../papers/measure-2026-12-24/R72/Launch/Launch.lean#L9) | — | — |
| [`Arrival.shearIdentity`](../papers/measure-2026-12-24/R72/Launch/Launch.lean#L15) | — | — |
| [`Arrival.mixedTide`](../papers/measure-2026-12-24/R72/Launch/Launch.lean#L20) | — | — |
| [`Arrival.determinant`](../papers/measure-2026-12-24/R72/Launch/Launch.lean#L24) | — | — |
| [`Arrival.rotateNorm`](../papers/measure-2026-12-24/R72/Launch/Launch.lean#L27) | — | — |
| [`Arrival.frameConnection`](../papers/measure-2026-12-24/R72/Launch/Launch.lean#L31) | — | — |
| [`Arrival.constantLine`](../papers/measure-2026-12-24/R72/Launch/Launch.lean#L34) | — | — |
| [`Arrival.twoSamples`](../papers/measure-2026-12-24/R72/Launch/Launch.lean#L37) | — | — |
| [`Arrival.firstThreshold`](../papers/measure-2026-12-24/R72/Launch/Launch.lean#L40) | — | — |
| [`Arrival.lastThreshold`](../papers/measure-2026-12-24/R72/Launch/Launch.lean#L44) | — | — |
| [`Arrival.riseTime`](../papers/measure-2026-12-24/R72/Launch/Launch.lean#L48) | — | — |
| [`Arrival.productGap`](../papers/measure-2026-12-24/R72/Launch/Launch.lean#L52) | — | — |
| [`Arrival.timeCorrection`](../papers/measure-2026-12-24/R72/Launch/Launch.lean#L61) | — | — |
| [`Arrival.nestedError`](../papers/measure-2026-12-24/R72/Launch/Launch.lean#L66) | — | — |
| [`Arrival.cosineDefect`](../papers/measure-2026-12-24/R72/Launch/Launch.lean#L70) | — | — |
| [`Arrival.cosineBudget`](../papers/measure-2026-12-24/R72/Launch/Launch.lean#L74) | — | — |
| [`Arrival.classMargin`](../papers/measure-2026-12-24/R72/Launch/Launch.lean#L85) | — | — |
| [`Arrival.remoteInference`](../papers/measure-2026-12-24/R72/Launch/Launch.lean#L102) | — | — |
| [`Arrival.disjoint`](../papers/measure-2026-12-24/R72/Launch/Launch.lean#L109) | — | — |

## R72.Limit.Limit

[Open `papers/measure-2026-12-24/R72/Limit/Limit.lean`](../papers/measure-2026-12-24/R72/Limit/Limit.lean) · 87 lines · [Study](../papers/measure-2026-12-24/R72/Limit/README.md) · [Compiler report](../papers/measure-2026-12-24/R72/Limit/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`GridLimit.splitLag`](../papers/measure-2026-12-24/R72/Limit/Limit.lean#L11) | — | — |
| [`GridLimit.initialHalf`](../papers/measure-2026-12-24/R72/Limit/Limit.lean#L15) | — | — |
| [`GridLimit.cancelForce`](../papers/measure-2026-12-24/R72/Limit/Limit.lean#L18) | — | — |
| [`GridLimit.radialCoefficient`](../papers/measure-2026-12-24/R72/Limit/Limit.lean#L23) | — | — |
| [`GridLimit.turnCoefficient`](../papers/measure-2026-12-24/R72/Limit/Limit.lean#L28) | — | — |
| [`GridLimit.conservedTurn`](../papers/measure-2026-12-24/R72/Limit/Limit.lean#L33) | — | — |
| [`GridLimit.scoreEvolution`](../papers/measure-2026-12-24/R72/Limit/Limit.lean#L38) | — | — |
| [`GridLimit.coefficientMatch`](../papers/measure-2026-12-24/R72/Limit/Limit.lean#L45) | — | — |
| [`GridLimit.twoStations`](../papers/measure-2026-12-24/R72/Limit/Limit.lean#L49) | — | — |
| [`GridLimit.amplitudeDegeneracy`](../papers/measure-2026-12-24/R72/Limit/Limit.lean#L54) | — | — |
| [`GridLimit.recoverRatio`](../papers/measure-2026-12-24/R72/Limit/Limit.lean#L58) | — | — |
| [`GridLimit.hyperbolicTest`](../papers/measure-2026-12-24/R72/Limit/Limit.lean#L68) | — | — |

## R72.Read.Read

[Open `papers/measure-2026-12-24/R72/Read/Read.lean`](../papers/measure-2026-12-24/R72/Read/Read.lean) · 129 lines · [Study](../papers/measure-2026-12-24/R72/Read/README.md) · [Compiler report](../papers/measure-2026-12-24/R72/Read/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ChargeRead.feedToStore`](../papers/measure-2026-12-24/R72/Read/Read.lean#L29) | — | — |
| [`ChargeRead.storeToFeed`](../papers/measure-2026-12-24/R72/Read/Read.lean#L32) | — | — |
| [`ChargeRead.blankRemains`](../papers/measure-2026-12-24/R72/Read/Read.lean#L35) | — | — |
| [`ChargeRead.doubleDifference`](../papers/measure-2026-12-24/R72/Read/Read.lean#L38) | — | — |
| [`ChargeRead.involution`](../papers/measure-2026-12-24/R72/Read/Read.lean#L43) | — | — |
| [`ChargeRead.swappedInput`](../papers/measure-2026-12-24/R72/Read/Read.lean#L51) | — | — |
| [`ChargeRead.swappedOutput`](../papers/measure-2026-12-24/R72/Read/Read.lean#L54) | — | — |
| [`ChargeRead.exactCharge`](../papers/measure-2026-12-24/R72/Read/Read.lean#L57) | — | — |
| [`ChargeRead.phaseBlind`](../papers/measure-2026-12-24/R72/Read/Read.lean#L63) | — | — |
| [`ChargeRead.matchedOccupations`](../papers/measure-2026-12-24/R72/Read/Read.lean#L69) | — | — |
| [`ChargeRead.minimumEnergy`](../papers/measure-2026-12-24/R72/Read/Read.lean#L78) | — | — |
| [`ChargeRead.complement`](../papers/measure-2026-12-24/R72/Read/Read.lean#L84) | — | — |
| [`ChargeRead.recordRisk`](../papers/measure-2026-12-24/R72/Read/Read.lean#L87) | — | — |
| [`ChargeRead.partialFloor`](../papers/measure-2026-12-24/R72/Read/Read.lean#L93) | — | — |
| [`ChargeRead.clockSeparation`](../papers/measure-2026-12-24/R72/Read/Read.lean#L100) | — | — |
| [`ChargeRead.pulseFeedback`](../papers/measure-2026-12-24/R72/Read/Read.lean#L104) | — | — |

## R72.Ruler.Ruler

[Open `papers/measure-2026-12-24/R72/Ruler/Ruler.lean`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean) · 363 lines · [Study](../papers/measure-2026-12-24/R72/Ruler/README.md) · [Compiler report](../papers/measure-2026-12-24/R72/Ruler/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`FieldRuler.dB`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L18) | — | — |
| [`FieldRuler.sameStep`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L58) | — | — |
| [`FieldRuler.Leg.df`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L84) | — | — |
| [`FieldRuler.Leg.dc`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L87) | — | — |
| [`FieldRuler.Leg.dz`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L90) | — | — |
| [`FieldRuler.Leg.dj`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L93) | — | — |
| [`FieldRuler.Leg.dv`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L97) | — | — |
| [`FieldRuler.Leg.da`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L99) | — | — |
| [`FieldRuler.Leg.dfirst`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L104) | — | — |
| [`FieldRuler.Leg.dsec`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L109) | — | — |
| [`FieldRuler.Leg.denergy`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L115) | — | — |
| [`FieldRuler.Leg.snap`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L121) | — | — |
| [`FieldRuler.Leg.dtri`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L130) | — | — |
| [`FieldRuler.Leg.scaledOrigin`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L137) | — | — |
| [`FieldRuler.Leg.integrateSpeed`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L142) | — | — |
| [`FieldRuler.commonRates`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L157) | — | — |
| [`FieldRuler.pulseScale`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L162) | — | — |
| [`FieldRuler.recoverTwist`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L173) | — | — |
| [`FieldRuler.speedAndPosition`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L196) | — | — |
| [`FieldRuler.scales`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L220) | — | — |
| [`FieldRuler.clockDeterminesRuler`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L244) | Two admissible models with the same calibrated clock and uncalibrated meter agree on the entire visited range, including the meter calibration. | — |
| [`FieldRuler.matchedBackground`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L257) | — | — |
| [`FieldRuler.separation`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L263) | — | — |
| [`FieldRuler.twoTraces`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L268) | — | — |
| [`FieldRuler.scaleAmbiguity`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L274) | — | — |
| [`FieldRuler.pairBound`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L284) | The algebraic weighting step after ordering a pair of clock times. | — |
| [`FieldRuler.reversePair`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L291) | — | — |
| [`FieldRuler.adjacentTriangles`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L298) | — | — |
| [`FieldRuler.secondDifference`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L302) | — | — |
| [`FieldRuler.noiseBudget`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L305) | — | — |
| [`FieldRuler.measuredGap`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L310) | — | — |
| [`FieldRuler.comparisonCurvature`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L319) | — | — |
| [`FieldRuler.densityOfRatio`](../papers/measure-2026-12-24/R72/Ruler/Ruler.lean#L324) | — | — |

## R72.Station.Station

[Open `papers/measure-2026-12-24/R72/Station/Station.lean`](../papers/measure-2026-12-24/R72/Station/Station.lean) · 97 lines · [Study](../papers/measure-2026-12-24/R72/Station/README.md) · [Compiler report](../papers/measure-2026-12-24/R72/Station/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`LocalStation.forward`](../papers/measure-2026-12-24/R72/Station/Station.lean#L14) | — | — |
| [`LocalStation.geometric`](../papers/measure-2026-12-24/R72/Station/Station.lean#L23) | — | — |
| [`LocalStation.residualScale`](../papers/measure-2026-12-24/R72/Station/Station.lean#L32) | — | — |
| [`LocalStation.momentTransfer`](../papers/measure-2026-12-24/R72/Station/Station.lean#L46) | — | — |
| [`LocalStation.oppositeFlux`](../papers/measure-2026-12-24/R72/Station/Station.lean#L49) | — | — |
| [`LocalStation.unaffected`](../papers/measure-2026-12-24/R72/Station/Station.lean#L51) | — | — |
| [`LocalStation.anchor`](../papers/measure-2026-12-24/R72/Station/Station.lean#L54) | — | — |
| [`LocalStation.scalarCollision`](../papers/measure-2026-12-24/R72/Station/Station.lean#L57) | — | — |
| [`LocalStation.randomCollision`](../papers/measure-2026-12-24/R72/Station/Station.lean#L64) | — | — |
| [`LocalStation.branchScale`](../papers/measure-2026-12-24/R72/Station/Station.lean#L70) | — | — |
| [`LocalStation.linkMismatch`](../papers/measure-2026-12-24/R72/Station/Station.lean#L76) | — | — |
| [`LocalStation.clockBound`](../papers/measure-2026-12-24/R72/Station/Station.lean#L80) | — | — |

## R73.Audit.Audit

[Open `papers/measure-2026-12-24/R73/Audit/Audit.lean`](../papers/measure-2026-12-24/R73/Audit/Audit.lean) · 151 lines · [Study](../papers/measure-2026-12-24/R73/Audit/README.md) · [Compiler report](../papers/measure-2026-12-24/R73/Audit/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`GravityAudit.kick`](../papers/measure-2026-12-24/R73/Audit/Audit.lean#L10) | — | — |
| [`GravityAudit.skewWitness`](../papers/measure-2026-12-24/R73/Audit/Audit.lean#L15) | — | — |
| [`GravityAudit.ringPeriod`](../papers/measure-2026-12-24/R73/Audit/Audit.lean#L25) | — | — |
| [`GravityAudit.noLift`](../papers/measure-2026-12-24/R73/Audit/Audit.lean#L33) | — | — |
| [`GravityAudit.kickDot`](../papers/measure-2026-12-24/R73/Audit/Audit.lean#L40) | — | — |
| [`GravityAudit.driftIn`](../papers/measure-2026-12-24/R73/Audit/Audit.lean#L44) | — | — |
| [`GravityAudit.driftOut`](../papers/measure-2026-12-24/R73/Audit/Audit.lean#L50) | — | — |
| [`GravityAudit.completeTick`](../papers/measure-2026-12-24/R73/Audit/Audit.lean#L56) | — | — |
| [`GravityAudit.timeWeight`](../papers/measure-2026-12-24/R73/Audit/Audit.lean#L64) | — | — |
| [`GravityAudit.firstWeight`](../papers/measure-2026-12-24/R73/Audit/Audit.lean#L67) | — | — |
| [`GravityAudit.liftStep`](../papers/measure-2026-12-24/R73/Audit/Audit.lean#L70) | — | — |
| [`GravityAudit.positiveFlux`](../papers/measure-2026-12-24/R73/Audit/Audit.lean#L73) | — | — |
| [`GravityAudit.projectedNorm`](../papers/measure-2026-12-24/R73/Audit/Audit.lean#L77) | — | — |
| [`GravityAudit.orientation`](../papers/measure-2026-12-24/R73/Audit/Audit.lean#L82) | — | — |
| [`GravityAudit.diamond`](../papers/measure-2026-12-24/R73/Audit/Audit.lean#L87) | — | — |
| [`GravityAudit.wedge`](../papers/measure-2026-12-24/R73/Audit/Audit.lean#L92) | — | — |
| [`GravityAudit.allWedges`](../papers/measure-2026-12-24/R73/Audit/Audit.lean#L97) | — | — |
| [`GravityAudit.pathIndependence`](../papers/measure-2026-12-24/R73/Audit/Audit.lean#L105) | — | — |
| [`GravityAudit.chosenRoot`](../papers/measure-2026-12-24/R73/Audit/Audit.lean#L110) | — | — |
| [`GravityAudit.angularSelectsFlat`](../papers/measure-2026-12-24/R73/Audit/Audit.lean#L117) | — | — |
| [`GravityAudit.edgeSplit`](../papers/measure-2026-12-24/R73/Audit/Audit.lean#L120) | — | — |
| [`GravityAudit.sumConservation`](../papers/measure-2026-12-24/R73/Audit/Audit.lean#L124) | — | — |

## R73.Bridge.Bridge

[Open `papers/measure-2026-12-24/R73/Bridge/Bridge.lean`](../papers/measure-2026-12-24/R73/Bridge/Bridge.lean) · 73 lines · [Study](../papers/measure-2026-12-24/R73/Bridge/README.md) · [Compiler report](../papers/measure-2026-12-24/R73/Bridge/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`SmoothDiamond.normDefect`](../papers/measure-2026-12-24/R73/Bridge/Bridge.lean#L9) | — | — |
| [`SmoothDiamond.smallRoot`](../papers/measure-2026-12-24/R73/Bridge/Bridge.lean#L14) | — | — |
| [`SmoothDiamond.edgeUpdate`](../papers/measure-2026-12-24/R73/Bridge/Bridge.lean#L20) | — | — |
| [`SmoothDiamond.edgeStable`](../papers/measure-2026-12-24/R73/Bridge/Bridge.lean#L23) | — | — |
| [`SmoothDiamond.combineBounds`](../papers/measure-2026-12-24/R73/Bridge/Bridge.lean#L35) | — | — |
| [`SmoothDiamond.accumulated`](../papers/measure-2026-12-24/R73/Bridge/Bridge.lean#L45) | — | — |
| [`SmoothDiamond.scaleMargin`](../papers/measure-2026-12-24/R73/Bridge/Bridge.lean#L57) | — | — |
| [`SmoothDiamond.ratioCorrection`](../papers/measure-2026-12-24/R73/Bridge/Bridge.lean#L61) | — | — |

## R73.Clock.Clock

[Open `papers/measure-2026-12-24/R73/Clock/Clock.lean`](../papers/measure-2026-12-24/R73/Clock/Clock.lean) · 144 lines · [Study](../papers/measure-2026-12-24/R73/Clock/README.md) · [Compiler report](../papers/measure-2026-12-24/R73/Clock/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`LocalClock.sineStep`](../papers/measure-2026-12-24/R73/Clock/Clock.lean#L12) | — | — |
| [`LocalClock.neighbourOverlap`](../papers/measure-2026-12-24/R73/Clock/Clock.lean#L17) | — | — |
| [`LocalClock.phaseConcentration`](../papers/measure-2026-12-24/R73/Clock/Clock.lean#L36) | — | — |
| [`LocalClock.phaseChord`](../papers/measure-2026-12-24/R73/Clock/Clock.lean#L42) | — | — |
| [`LocalClock.timing`](../papers/measure-2026-12-24/R73/Clock/Clock.lean#L48) | — | — |
| [`LocalClock.slotOrder`](../papers/measure-2026-12-24/R73/Clock/Clock.lean#L56) | — | — |
| [`LocalClock.areaMatched`](../papers/measure-2026-12-24/R73/Clock/Clock.lean#L60) | — | — |
| [`LocalClock.clockComparison`](../papers/measure-2026-12-24/R73/Clock/Clock.lean#L69) | — | — |
| [`LocalClock.badProjection`](../papers/measure-2026-12-24/R73/Clock/Clock.lean#L81) | — | — |
| [`LocalClock.finalRisk`](../papers/measure-2026-12-24/R73/Clock/Clock.lean#L86) | — | — |
| [`LocalClock.readyConditional`](../papers/measure-2026-12-24/R73/Clock/Clock.lean#L92) | — | — |
| [`LocalClock.expansionClock`](../papers/measure-2026-12-24/R73/Clock/Clock.lean#L97) | — | — |
| [`LocalClock.boundedPilot`](../papers/measure-2026-12-24/R73/Clock/Clock.lean#L102) | — | — |
| [`LocalClock.flagSeparation`](../papers/measure-2026-12-24/R73/Clock/Clock.lean#L109) | — | — |
| [`LocalClock.levels`](../papers/measure-2026-12-24/R73/Clock/Clock.lean#L114) | — | — |
| [`LocalClock.sourceShift`](../papers/measure-2026-12-24/R73/Clock/Clock.lean#L122) | — | — |

## R73.Diamond.Diamond

[Open `papers/measure-2026-12-24/R73/Diamond/Diamond.lean`](../papers/measure-2026-12-24/R73/Diamond/Diamond.lean) · 141 lines · [Study](../papers/measure-2026-12-24/R73/Diamond/README.md) · [Compiler report](../papers/measure-2026-12-24/R73/Diamond/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`EdgeLaw.currentCross`](../papers/measure-2026-12-24/R73/Diamond/Diamond.lean#L16) | — | — |
| [`EdgeLaw.costsReverse`](../papers/measure-2026-12-24/R73/Diamond/Diamond.lean#L21) | — | — |
| [`EdgeLaw.stationaryWeight`](../papers/measure-2026-12-24/R73/Diamond/Diamond.lean#L31) | — | — |
| [`EdgeLaw.weightFlat`](../papers/measure-2026-12-24/R73/Diamond/Diamond.lean#L57) | — | — |
| [`EdgeLaw.slopeEquality`](../papers/measure-2026-12-24/R73/Diamond/Diamond.lean#L79) | — | — |
| [`EdgeLaw.contractToPole`](../papers/measure-2026-12-24/R73/Diamond/Diamond.lean#L92) | — | — |
| [`EdgeLaw.costShape`](../papers/measure-2026-12-24/R73/Diamond/Diamond.lean#L109) | — | — |

## R73.Ray.Ray

[Open `papers/measure-2026-12-24/R73/Ray/Ray.lean`](../papers/measure-2026-12-24/R73/Ray/Ray.lean) · 222 lines · [Study](../papers/measure-2026-12-24/R73/Ray/README.md) · [Compiler report](../papers/measure-2026-12-24/R73/Ray/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`EinsteinRay.nullDamping`](../papers/measure-2026-12-24/R73/Ray/Ray.lean#L11) | — | — |
| [`EinsteinRay.nullMassFlux`](../papers/measure-2026-12-24/R73/Ray/Ray.lean#L17) | — | — |
| [`EinsteinRay.areaConstraints`](../papers/measure-2026-12-24/R73/Ray/Ray.lean#L22) | — | — |
| [`EinsteinRay.gramIdentity`](../papers/measure-2026-12-24/R73/Ray/Ray.lean#L29) | — | — |
| [`EinsteinRay.advanceJump`](../papers/measure-2026-12-24/R73/Ray/Ray.lean#L32) | — | — |
| [`EinsteinRay.ratioAtJump`](../papers/measure-2026-12-24/R73/Ray/Ray.lean#L44) | — | — |
| [`EinsteinRay.jumpRate`](../papers/measure-2026-12-24/R73/Ray/Ray.lean#L50) | — | — |
| [`EinsteinRay.finiteMass`](../papers/measure-2026-12-24/R73/Ray/Ray.lean#L53) | — | — |
| [`EinsteinRay.tailMass`](../papers/measure-2026-12-24/R73/Ray/Ray.lean#L58) | — | — |
| [`EinsteinRay.transfer`](../papers/measure-2026-12-24/R73/Ray/Ray.lean#L62) | Endpoint control of a nondecreasing mass satisfying H' ≤ m H. | — |
| [`EinsteinRay.longTransfer`](../papers/measure-2026-12-24/R73/Ray/Ray.lean#L81) | — | — |
| [`EinsteinRay.shortTransfer`](../papers/measure-2026-12-24/R73/Ray/Ray.lean#L85) | — | — |
| [`EinsteinRay.paddedMass`](../papers/measure-2026-12-24/R73/Ray/Ray.lean#L89) | — | — |
| [`EinsteinRay.gravProjection`](../papers/measure-2026-12-24/R73/Ray/Ray.lean#L96) | — | — |
| [`EinsteinRay.gravityTransfer`](../papers/measure-2026-12-24/R73/Ray/Ray.lean#L105) | — | — |
| [`EinsteinRay.crossSection`](../papers/measure-2026-12-24/R73/Ray/Ray.lean#L113) | Integrating the angular feedback across the occupied slice. | — |
| [`EinsteinRay.turnBounds`](../papers/measure-2026-12-24/R73/Ray/Ray.lean#L127) | — | — |
| [`EinsteinRay.calibrationBounds`](../papers/measure-2026-12-24/R73/Ray/Ray.lean#L137) | — | — |
| [`EinsteinRay.noise`](../papers/measure-2026-12-24/R73/Ray/Ray.lean#L144) | — | — |
| [`EinsteinRay.commonGravity`](../papers/measure-2026-12-24/R73/Ray/Ray.lean#L164) | Matching one accumulated gravitational reading by varying the launch amplitude. | — |
| [`EinsteinRay.clipped`](../papers/measure-2026-12-24/R73/Ray/Ray.lean#L173) | Clipping a noisy Gram residual at zero costs at most the square-root error. | — |
| [`EinsteinRay.midpointBudget`](../papers/measure-2026-12-24/R73/Ray/Ray.lean#L183) | — | — |
| [`EinsteinRay.wronskian`](../papers/measure-2026-12-24/R73/Ray/Ray.lean#L187) | — | — |
| [`EinsteinRay.transferOrder`](../papers/measure-2026-12-24/R73/Ray/Ray.lean#L190) | — | — |

## R73.Record.Record

[Open `papers/measure-2026-12-24/R73/Record/Record.lean`](../papers/measure-2026-12-24/R73/Record/Record.lean) · 146 lines · [Study](../papers/measure-2026-12-24/R73/Record/README.md) · [Compiler report](../papers/measure-2026-12-24/R73/Record/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ClockTrace.freeCharge`](../papers/measure-2026-12-24/R73/Record/Record.lean#L15) | — | — |
| [`ClockTrace.localRoutes`](../papers/measure-2026-12-24/R73/Record/Record.lean#L22) | — | — |
| [`ClockTrace.forcedClockStep`](../papers/measure-2026-12-24/R73/Record/Record.lean#L30) | — | — |
| [`ClockTrace.forcedPrice`](../papers/measure-2026-12-24/R73/Record/Record.lean#L35) | — | — |
| [`ClockTrace.paidBothWays`](../papers/measure-2026-12-24/R73/Record/Record.lean#L43) | — | — |
| [`ClockTrace.costNonnegative`](../papers/measure-2026-12-24/R73/Record/Record.lean#L52) | — | — |
| [`ClockTrace.clockFront`](../papers/measure-2026-12-24/R73/Record/Record.lean#L57) | — | — |
| [`ClockTrace.recordArrives`](../papers/measure-2026-12-24/R73/Record/Record.lean#L60) | — | — |
| [`ClockTrace.stillInvisible`](../papers/measure-2026-12-24/R73/Record/Record.lean#L66) | — | — |
| [`ClockTrace.transferFactor`](../papers/measure-2026-12-24/R73/Record/Record.lean#L71) | — | — |
| [`ClockTrace.transferProduct`](../papers/measure-2026-12-24/R73/Record/Record.lean#L74) | — | — |
| [`ClockTrace.firstPositive`](../papers/measure-2026-12-24/R73/Record/Record.lean#L80) | — | — |
| [`ClockTrace.inverseMargin`](../papers/measure-2026-12-24/R73/Record/Record.lean#L90) | — | — |
| [`ClockTrace.boundedScale`](../papers/measure-2026-12-24/R73/Record/Record.lean#L97) | — | — |
| [`ClockTrace.boundedAddition`](../papers/measure-2026-12-24/R73/Record/Record.lean#L101) | — | — |
| [`ClockTrace.excessFactor`](../papers/measure-2026-12-24/R73/Record/Record.lean#L111) | — | — |
| [`ClockTrace.metricGlues`](../papers/measure-2026-12-24/R73/Record/Record.lean#L116) | — | — |
| [`ClockTrace.oneCarrierFails`](../papers/measure-2026-12-24/R73/Record/Record.lean#L119) | — | — |
| [`ClockTrace.readBound`](../papers/measure-2026-12-24/R73/Record/Record.lean#L121) | — | — |

## R74.Action.Action

[Open `papers/measure-2026-12-24/R74/Action/Action.lean`](../papers/measure-2026-12-24/R74/Action/Action.lean) · 219 lines · [Study](../papers/measure-2026-12-24/R74/Action/README.md) · [Compiler report](../papers/measure-2026-12-24/R74/Action/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`CutAction.scaleGap`](../papers/measure-2026-12-24/R74/Action/Action.lean#L14) | — | — |
| [`CutAction.secants`](../papers/measure-2026-12-24/R74/Action/Action.lean#L25) | — | — |
| [`CutAction.signs`](../papers/measure-2026-12-24/R74/Action/Action.lean#L31) | — | — |
| [`CutAction.affineMiddle`](../papers/measure-2026-12-24/R74/Action/Action.lean#L38) | — | — |
| [`CutAction.threeLevels`](../papers/measure-2026-12-24/R74/Action/Action.lean#L47) | — | — |
| [`CutAction.removeTilt`](../papers/measure-2026-12-24/R74/Action/Action.lean#L59) | — | — |
| [`CutAction.jointRotation`](../papers/measure-2026-12-24/R74/Action/Action.lean#L66) | — | — |
| [`CutAction.priceDerivative`](../papers/measure-2026-12-24/R74/Action/Action.lean#L69) | — | — |
| [`CutAction.priceValue`](../papers/measure-2026-12-24/R74/Action/Action.lean#L74) | — | — |
| [`CutAction.clockDerivative`](../papers/measure-2026-12-24/R74/Action/Action.lean#L77) | — | — |
| [`CutAction.pairedClock`](../papers/measure-2026-12-24/R74/Action/Action.lean#L85) | — | — |
| [`CutAction.compensation`](../papers/measure-2026-12-24/R74/Action/Action.lean#L91) | — | — |
| [`CutAction.passCost`](../papers/measure-2026-12-24/R74/Action/Action.lean#L95) | — | — |
| [`CutAction.retuneFails`](../papers/measure-2026-12-24/R74/Action/Action.lean#L99) | — | — |
| [`CutAction.vertexObstruction`](../papers/measure-2026-12-24/R74/Action/Action.lean#L104) | — | — |
| [`CutAction.eliminateClock`](../papers/measure-2026-12-24/R74/Action/Action.lean#L111) | — | — |
| [`CutAction.eliminateFrame`](../papers/measure-2026-12-24/R74/Action/Action.lean#L117) | — | — |
| [`CutAction.triangularCut`](../papers/measure-2026-12-24/R74/Action/Action.lean#L122) | — | — |
| [`CutAction.midpointEquation`](../papers/measure-2026-12-24/R74/Action/Action.lean#L135) | — | — |
| [`CutAction.powerCounterexample`](../papers/measure-2026-12-24/R74/Action/Action.lean#L141) | — | — |
| [`CutAction.noTilt`](../papers/measure-2026-12-24/R74/Action/Action.lean#L147) | — | — |
| [`CutAction.elasticity`](../papers/measure-2026-12-24/R74/Action/Action.lean#L156) | — | — |
| [`CutAction.logSlope`](../papers/measure-2026-12-24/R74/Action/Action.lean#L163) | — | — |
| [`CutAction.equalOrderImpossible`](../papers/measure-2026-12-24/R74/Action/Action.lean#L174) | — | — |
| [`CutAction.axisDerivative`](../papers/measure-2026-12-24/R74/Action/Action.lean#L181) | — | — |
| [`CutAction.singleExpansion`](../papers/measure-2026-12-24/R74/Action/Action.lean#L186) | — | — |

## R74.Experiment.Experiment

[Open `papers/measure-2026-12-24/R74/Experiment/Experiment.lean`](../papers/measure-2026-12-24/R74/Experiment/Experiment.lean) · 118 lines · [Study](../papers/measure-2026-12-24/R74/Experiment/README.md) · [Compiler report](../papers/measure-2026-12-24/R74/Experiment/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Experiment.signedBalance`](../papers/measure-2026-12-24/R74/Experiment/Experiment.lean#L10) | — | — |
| [`Experiment.priceFloor`](../papers/measure-2026-12-24/R74/Experiment/Experiment.lean#L17) | — | — |
| [`Experiment.stepFloor`](../papers/measure-2026-12-24/R74/Experiment/Experiment.lean#L23) | — | — |
| [`Experiment.lossFloor`](../papers/measure-2026-12-24/R74/Experiment/Experiment.lean#L31) | — | — |
| [`Experiment.noAbsorption`](../papers/measure-2026-12-24/R74/Experiment/Experiment.lean#L37) | — | — |
| [`Experiment.noScattering`](../papers/measure-2026-12-24/R74/Experiment/Experiment.lean#L47) | — | — |
| [`Experiment.latticeFactor`](../papers/measure-2026-12-24/R74/Experiment/Experiment.lean#L57) | — | — |
| [`Experiment.integerLock`](../papers/measure-2026-12-24/R74/Experiment/Experiment.lean#L64) | — | — |
| [`Experiment.wordForced`](../papers/measure-2026-12-24/R74/Experiment/Experiment.lean#L75) | — | — |
| [`Experiment.zeroWord`](../papers/measure-2026-12-24/R74/Experiment/Experiment.lean#L95) | — | — |
| [`Experiment.reportError`](../papers/measure-2026-12-24/R74/Experiment/Experiment.lean#L101) | — | — |

## R74.Meter.Meter

[Open `papers/measure-2026-12-24/R74/Meter/Meter.lean`](../papers/measure-2026-12-24/R74/Meter/Meter.lean) · 215 lines · [Study](../papers/measure-2026-12-24/R74/Meter/README.md) · [Compiler report](../papers/measure-2026-12-24/R74/Meter/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`PhaseMeter.budget`](../papers/measure-2026-12-24/R74/Meter/Meter.lean#L15) | — | — |
| [`PhaseMeter.nonnegative`](../papers/measure-2026-12-24/R74/Meter/Meter.lean#L19) | — | — |
| [`PhaseMeter.baseCancels`](../papers/measure-2026-12-24/R74/Meter/Meter.lean#L24) | — | — |
| [`PhaseMeter.positiveShares`](../papers/measure-2026-12-24/R74/Meter/Meter.lean#L27) | — | — |
| [`PhaseMeter.commonRedshift`](../papers/measure-2026-12-24/R74/Meter/Meter.lean#L34) | — | — |
| [`PhaseMeter.composition`](../papers/measure-2026-12-24/R74/Meter/Meter.lean#L39) | — | — |
| [`PhaseMeter.phaseSplit`](../papers/measure-2026-12-24/R74/Meter/Meter.lean#L45) | — | — |
| [`PhaseMeter.compensated`](../papers/measure-2026-12-24/R74/Meter/Meter.lean#L48) | — | — |
| [`PhaseMeter.partlyBlind`](../papers/measure-2026-12-24/R74/Meter/Meter.lean#L51) | — | — |
| [`PhaseMeter.calibrated`](../papers/measure-2026-12-24/R74/Meter/Meter.lean#L55) | — | — |
| [`PhaseMeter.overlap`](../papers/measure-2026-12-24/R74/Meter/Meter.lean#L63) | — | — |
| [`PhaseMeter.commonFailure`](../papers/measure-2026-12-24/R74/Meter/Meter.lean#L69) | — | — |
| [`PhaseMeter.biasBudget`](../papers/measure-2026-12-24/R74/Meter/Meter.lean#L75) | — | — |
| [`PhaseMeter.affineRange`](../papers/measure-2026-12-24/R74/Meter/Meter.lean#L83) | — | — |
| [`PhaseMeter.outsidePoint`](../papers/measure-2026-12-24/R74/Meter/Meter.lean#L88) | — | — |
| [`PhaseMeter.lowerDegree`](../papers/measure-2026-12-24/R74/Meter/Meter.lean#L97) | — | — |
| [`PhaseMeter.chebyshevResponse`](../papers/measure-2026-12-24/R74/Meter/Meter.lean#L132) | — | — |
| [`PhaseMeter.sideLobe`](../papers/measure-2026-12-24/R74/Meter/Meter.lean#L136) | — | — |
| [`PhaseMeter.bridgeScale`](../papers/measure-2026-12-24/R74/Meter/Meter.lean#L139) | — | — |
| [`PhaseMeter.responsePerCost`](../papers/measure-2026-12-24/R74/Meter/Meter.lean#L146) | The ratio of two prices appears as the phase response per unit of cost. | — |
| [`PhaseMeter.responseCap`](../papers/measure-2026-12-24/R74/Meter/Meter.lean#L152) | — | — |
| [`PhaseMeter.concentration`](../papers/measure-2026-12-24/R74/Meter/Meter.lean#L161) | — | — |
| [`PhaseMeter.referenceError`](../papers/measure-2026-12-24/R74/Meter/Meter.lean#L173) | — | — |
| [`PhaseMeter.coherenceBudget`](../papers/measure-2026-12-24/R74/Meter/Meter.lean#L182) | Two distinguishable pure readouts force the retained control coherence down. | — |

## R74.Sharp.Sharp

[Open `papers/measure-2026-12-24/R74/Sharp/Sharp.lean`](../papers/measure-2026-12-24/R74/Sharp/Sharp.lean) · 255 lines · [Study](../papers/measure-2026-12-24/R74/Sharp/README.md) · [Compiler report](../papers/measure-2026-12-24/R74/Sharp/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Sharp.slopeRatio`](../papers/measure-2026-12-24/R74/Sharp/Sharp.lean#L11) | — | — |
| [`Sharp.differentSlopes`](../papers/measure-2026-12-24/R74/Sharp/Sharp.lean#L14) | — | — |
| [`Sharp.isolate`](../papers/measure-2026-12-24/R74/Sharp/Sharp.lean#L19) | — | — |
| [`Sharp.maskStep`](../papers/measure-2026-12-24/R74/Sharp/Sharp.lean#L68) | — | — |
| [`Sharp.maskDetermines`](../papers/measure-2026-12-24/R74/Sharp/Sharp.lean#L72) | — | — |
| [`Sharp.oppositeMix`](../papers/measure-2026-12-24/R74/Sharp/Sharp.lean#L98) | — | — |
| [`Sharp.support`](../papers/measure-2026-12-24/R74/Sharp/Sharp.lean#L106) | — | — |
| [`Sharp.onOrbit`](../papers/measure-2026-12-24/R74/Sharp/Sharp.lean#L115) | — | — |
| [`Sharp.diagonal`](../papers/measure-2026-12-24/R74/Sharp/Sharp.lean#L128) | — | — |
| [`Sharp.complement`](../papers/measure-2026-12-24/R74/Sharp/Sharp.lean#L135) | — | — |
| [`Sharp.noFixedBar`](../papers/measure-2026-12-24/R74/Sharp/Sharp.lean#L143) | — | — |
| [`Sharp.classify`](../papers/measure-2026-12-24/R74/Sharp/Sharp.lean#L150) | — | — |
| [`Sharp.sharpPairLoss`](../papers/measure-2026-12-24/R74/Sharp/Sharp.lean#L165) | — | — |
| [`Sharp.fromMoments`](../papers/measure-2026-12-24/R74/Sharp/Sharp.lean#L171) | — | — |
| [`Sharp.pairCeiling`](../papers/measure-2026-12-24/R74/Sharp/Sharp.lean#L184) | — | — |
| [`Sharp.frequencyGap`](../papers/measure-2026-12-24/R74/Sharp/Sharp.lean#L190) | — | — |
| [`Sharp.twoFilters`](../papers/measure-2026-12-24/R74/Sharp/Sharp.lean#L207) | — | — |
| [`Sharp.rankFloor`](../papers/measure-2026-12-24/R74/Sharp/Sharp.lean#L211) | — | — |
| [`Sharp.cutLaw`](../papers/measure-2026-12-24/R74/Sharp/Sharp.lean#L215) | — | — |

## R74.Walk.Walk

[Open `papers/measure-2026-12-24/R74/Walk/Walk.lean`](../papers/measure-2026-12-24/R74/Walk/Walk.lean) · 81 lines · [Study](../papers/measure-2026-12-24/R74/Walk/README.md) · [Compiler report](../papers/measure-2026-12-24/R74/Walk/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Walk.squareDiff`](../papers/measure-2026-12-24/R74/Walk/Walk.lean#L9) | — | — |
| [`Walk.rootHeight`](../papers/measure-2026-12-24/R74/Walk/Walk.lean#L12) | — | — |
| [`Walk.ladderStep`](../papers/measure-2026-12-24/R74/Walk/Walk.lean#L14) | — | — |
| [`Walk.ladderPositive`](../papers/measure-2026-12-24/R74/Walk/Walk.lean#L17) | — | — |
| [`Walk.amplitudeRecursion`](../papers/measure-2026-12-24/R74/Walk/Walk.lean#L20) | — | — |
| [`Walk.shiftBound`](../papers/measure-2026-12-24/R74/Walk/Walk.lean#L26) | — | — |
| [`Walk.sectorBudget`](../papers/measure-2026-12-24/R74/Walk/Walk.lean#L28) | — | — |
| [`Walk.uniformRate`](../papers/measure-2026-12-24/R74/Walk/Walk.lean#L33) | — | — |
| [`Walk.speedCost`](../papers/measure-2026-12-24/R74/Walk/Walk.lean#L36) | — | — |
| [`Walk.timeFloor`](../papers/measure-2026-12-24/R74/Walk/Walk.lean#L42) | — | — |
| [`Walk.slackBound`](../papers/measure-2026-12-24/R74/Walk/Walk.lean#L47) | — | — |
| [`Walk.transferMargin`](../papers/measure-2026-12-24/R74/Walk/Walk.lean#L57) | — | — |
| [`Walk.budgetProduct`](../papers/measure-2026-12-24/R74/Walk/Walk.lean#L63) | — | — |

## R74.Wire.Wire

[Open `papers/measure-2026-12-24/R74/Wire/Wire.lean`](../papers/measure-2026-12-24/R74/Wire/Wire.lean) · 130 lines · [Study](../papers/measure-2026-12-24/R74/Wire/README.md) · [Compiler report](../papers/measure-2026-12-24/R74/Wire/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`DirectedWire.disjointOrder`](../papers/measure-2026-12-24/R74/Wire/Wire.lean#L16) | — | — |
| [`DirectedWire.conjugatePair`](../papers/measure-2026-12-24/R74/Wire/Wire.lean#L22) | — | — |
| [`DirectedWire.causalPull`](../papers/measure-2026-12-24/R74/Wire/Wire.lean#L27) | — | — |
| [`DirectedWire.offConeCommutes`](../papers/measure-2026-12-24/R74/Wire/Wire.lean#L32) | — | — |
| [`DirectedWire.pairIsometry`](../papers/measure-2026-12-24/R74/Wire/Wire.lean#L38) | — | — |
| [`DirectedWire.outsideChannel`](../papers/measure-2026-12-24/R74/Wire/Wire.lean#L42) | — | — |
| [`DirectedWire.leftSeesNoPhase`](../papers/measure-2026-12-24/R74/Wire/Wire.lean#L58) | — | — |
| [`DirectedWire.rightSeesNoPhase`](../papers/measure-2026-12-24/R74/Wire/Wire.lean#L62) | — | — |
| [`DirectedWire.bothSeePhase`](../papers/measure-2026-12-24/R74/Wire/Wire.lean#L67) | — | — |
| [`DirectedWire.independentControl`](../papers/measure-2026-12-24/R74/Wire/Wire.lean#L72) | — | — |
| [`DirectedWire.reverseEdge`](../papers/measure-2026-12-24/R74/Wire/Wire.lean#L83) | — | — |
| [`DirectedWire.signedTransport`](../papers/measure-2026-12-24/R74/Wire/Wire.lean#L90) | — | — |
| [`DirectedWire.freeCharge`](../papers/measure-2026-12-24/R74/Wire/Wire.lean#L93) | — | — |
| [`DirectedWire.oldCharge`](../papers/measure-2026-12-24/R74/Wire/Wire.lean#L100) | — | — |
| [`DirectedWire.writePrice`](../papers/measure-2026-12-24/R74/Wire/Wire.lean#L105) | — | — |
| [`DirectedWire.recoverBottom`](../papers/measure-2026-12-24/R74/Wire/Wire.lean#L109) | — | — |

## R75.Barrier.Barrier

[Open `papers/measure-2026-12-24/R75/Barrier/Barrier.lean`](../papers/measure-2026-12-24/R75/Barrier/Barrier.lean) · 138 lines · [Study](../papers/measure-2026-12-24/R75/Barrier/README.md) · [Compiler report](../papers/measure-2026-12-24/R75/Barrier/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`MetricBarrier.commonEigen`](../papers/measure-2026-12-24/R75/Barrier/Barrier.lean#L20) | — | — |
| [`MetricBarrier.propagate`](../papers/measure-2026-12-24/R75/Barrier/Barrier.lean#L25) | — | — |
| [`MetricBarrier.noEigen`](../papers/measure-2026-12-24/R75/Barrier/Barrier.lean#L30) | — | — |
| [`MetricBarrier.splitFrequency`](../papers/measure-2026-12-24/R75/Barrier/Barrier.lean#L35) | — | — |
| [`MetricBarrier.rising`](../papers/measure-2026-12-24/R75/Barrier/Barrier.lean#L51) | — | — |
| [`MetricBarrier.falling`](../papers/measure-2026-12-24/R75/Barrier/Barrier.lean#L55) | — | — |
| [`MetricBarrier.idle`](../papers/measure-2026-12-24/R75/Barrier/Barrier.lean#L59) | — | — |
| [`MetricBarrier.bothSides`](../papers/measure-2026-12-24/R75/Barrier/Barrier.lean#L63) | — | — |
| [`MetricBarrier.retainedHop`](../papers/measure-2026-12-24/R75/Barrier/Barrier.lean#L67) | — | — |
| [`MetricBarrier.matchedSign`](../papers/measure-2026-12-24/R75/Barrier/Barrier.lean#L71) | — | — |
| [`MetricBarrier.balancedPairs`](../papers/measure-2026-12-24/R75/Barrier/Barrier.lean#L74) | — | — |
| [`MetricBarrier.edgeWeight`](../papers/measure-2026-12-24/R75/Barrier/Barrier.lean#L77) | — | — |
| [`MetricBarrier.filterAverage`](../papers/measure-2026-12-24/R75/Barrier/Barrier.lean#L82) | — | — |
| [`MetricBarrier.varianceCenter`](../papers/measure-2026-12-24/R75/Barrier/Barrier.lean#L85) | — | — |
| [`MetricBarrier.twoBands`](../papers/measure-2026-12-24/R75/Barrier/Barrier.lean#L88) | — | — |
| [`MetricBarrier.floorFromBudget`](../papers/measure-2026-12-24/R75/Barrier/Barrier.lean#L92) | — | — |
| [`MetricBarrier.edgeFloor`](../papers/measure-2026-12-24/R75/Barrier/Barrier.lean#L106) | — | — |
| [`MetricBarrier.rankCost`](../papers/measure-2026-12-24/R75/Barrier/Barrier.lean#L109) | — | — |
| [`MetricBarrier.unitRise`](../papers/measure-2026-12-24/R75/Barrier/Barrier.lean#L114) | — | — |

## R75.Feedback.Feedback

[Open `papers/measure-2026-12-24/R75/Feedback/Feedback.lean`](../papers/measure-2026-12-24/R75/Feedback/Feedback.lean) · 83 lines · [Study](../papers/measure-2026-12-24/R75/Feedback/README.md) · [Compiler report](../papers/measure-2026-12-24/R75/Feedback/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Feedback.freeUntil`](../papers/measure-2026-12-24/R75/Feedback/Feedback.lean#L10) | — | — |
| [`Feedback.equalMoment`](../papers/measure-2026-12-24/R75/Feedback/Feedback.lean#L19) | — | — |
| [`Feedback.noTransfer`](../papers/measure-2026-12-24/R75/Feedback/Feedback.lean#L29) | — | — |
| [`Feedback.momentFloor`](../papers/measure-2026-12-24/R75/Feedback/Feedback.lean#L43) | — | — |
| [`Feedback.earlyDistance`](../papers/measure-2026-12-24/R75/Feedback/Feedback.lean#L47) | — | — |
| [`Feedback.pairedObstruction`](../papers/measure-2026-12-24/R75/Feedback/Feedback.lean#L50) | — | — |
| [`Feedback.localizedDefect`](../papers/measure-2026-12-24/R75/Feedback/Feedback.lean#L55) | — | — |
| [`Feedback.overallLoss`](../papers/measure-2026-12-24/R75/Feedback/Feedback.lean#L58) | — | — |
| [`Feedback.numericRisk`](../papers/measure-2026-12-24/R75/Feedback/Feedback.lean#L62) | — | — |
| [`Feedback.elapsedTime`](../papers/measure-2026-12-24/R75/Feedback/Feedback.lean#L65) | — | — |

## R75.Geometry.Geometry

[Open `papers/measure-2026-12-24/R75/Geometry/Geometry.lean`](../papers/measure-2026-12-24/R75/Geometry/Geometry.lean) · 102 lines · [Study](../papers/measure-2026-12-24/R75/Geometry/README.md) · [Compiler report](../papers/measure-2026-12-24/R75/Geometry/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Geometry.kinetic`](../papers/measure-2026-12-24/R75/Geometry/Geometry.lean#L7) | — | — |
| [`Geometry.heightKick`](../papers/measure-2026-12-24/R75/Geometry/Geometry.lean#L11) | — | — |
| [`Geometry.twoEdges`](../papers/measure-2026-12-24/R75/Geometry/Geometry.lean#L14) | — | — |
| [`Geometry.scaleAtRest`](../papers/measure-2026-12-24/R75/Geometry/Geometry.lean#L16) | — | — |
| [`Geometry.edgeConstraint`](../papers/measure-2026-12-24/R75/Geometry/Geometry.lean#L50) | — | — |
| [`Geometry.budgetRecovery`](../papers/measure-2026-12-24/R75/Geometry/Geometry.lean#L72) | — | — |
| [`Geometry.periodicLaw`](../papers/measure-2026-12-24/R75/Geometry/Geometry.lean#L79) | — | — |
| [`Geometry.apexValue`](../papers/measure-2026-12-24/R75/Geometry/Geometry.lean#L86) | — | — |

## R75.Noise.Noise

[Open `papers/measure-2026-12-24/R75/Noise/Noise.lean`](../papers/measure-2026-12-24/R75/Noise/Noise.lean) · 190 lines · [Study](../papers/measure-2026-12-24/R75/Noise/README.md) · [Compiler report](../papers/measure-2026-12-24/R75/Noise/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`MetricNoise.sheet`](../papers/measure-2026-12-24/R75/Noise/Noise.lean#L15) | — | — |
| [`MetricNoise.positive`](../papers/measure-2026-12-24/R75/Noise/Noise.lean#L18) | — | — |
| [`MetricNoise.splitContrast`](../papers/measure-2026-12-24/R75/Noise/Noise.lean#L23) | — | — |
| [`MetricNoise.pilotResidual`](../papers/measure-2026-12-24/R75/Noise/Noise.lean#L26) | — | — |
| [`MetricNoise.normalizedPilot`](../papers/measure-2026-12-24/R75/Noise/Noise.lean#L29) | — | — |
| [`MetricNoise.additiveError`](../papers/measure-2026-12-24/R75/Noise/Noise.lean#L33) | — | — |
| [`MetricNoise.commonInput`](../papers/measure-2026-12-24/R75/Noise/Noise.lean#L41) | — | — |
| [`MetricNoise.disjoint`](../papers/measure-2026-12-24/R75/Noise/Noise.lean#L44) | — | — |
| [`MetricNoise.averageError`](../papers/measure-2026-12-24/R75/Noise/Noise.lean#L49) | — | — |
| [`MetricNoise.memory`](../papers/measure-2026-12-24/R75/Noise/Noise.lean#L54) | For a single common raw input, effect traces bound all correct reports. | — |
| [`MetricNoise.exactMemory`](../papers/measure-2026-12-24/R75/Noise/Noise.lean#L66) | — | — |
| [`MetricNoise.linkSquare`](../papers/measure-2026-12-24/R75/Noise/Noise.lean#L73) | — | — |
| [`MetricNoise.pathBound`](../papers/measure-2026-12-24/R75/Noise/Noise.lean#L80) | Perron bound on a finite symmetric graph, applied in the paper to the path of allowed excess-scale differences. No spectral completeness assumption. | — |
| [`MetricNoise.pairConservation`](../papers/measure-2026-12-24/R75/Noise/Noise.lean#L109) | — | — |
| [`MetricNoise.kick`](../papers/measure-2026-12-24/R75/Noise/Noise.lean#L112) | — | — |
| [`MetricNoise.coherenceLoss`](../papers/measure-2026-12-24/R75/Noise/Noise.lean#L115) | — | — |
| [`MetricNoise.varianceFloor`](../papers/measure-2026-12-24/R75/Noise/Noise.lean#L120) | — | — |
| [`MetricNoise.recoilWeight`](../papers/measure-2026-12-24/R75/Noise/Noise.lean#L125) | — | — |
| [`MetricNoise.storedPrice`](../papers/measure-2026-12-24/R75/Noise/Noise.lean#L131) | — | — |
| [`MetricNoise.frameSuccess`](../papers/measure-2026-12-24/R75/Noise/Noise.lean#L136) | — | — |
| [`MetricNoise.noLateOffset`](../papers/measure-2026-12-24/R75/Noise/Noise.lean#L141) | — | — |
| [`MetricNoise.tagCapacity`](../papers/measure-2026-12-24/R75/Noise/Noise.lean#L149) | Count the disjoint Schmidt basis slots after the linear algebra reduction. | — |
| [`MetricNoise.hiddenCopy`](../papers/measure-2026-12-24/R75/Noise/Noise.lean#L155) | — | — |

## R75.Orientation.Orientation

[Open `papers/measure-2026-12-24/R75/Orientation/Orientation.lean`](../papers/measure-2026-12-24/R75/Orientation/Orientation.lean) · 101 lines · [Study](../papers/measure-2026-12-24/R75/Orientation/README.md) · [Compiler report](../papers/measure-2026-12-24/R75/Orientation/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Orientation.commutingValue`](../papers/measure-2026-12-24/R75/Orientation/Orientation.lean#L11) | — | — |
| [`Orientation.orientationReversal`](../papers/measure-2026-12-24/R75/Orientation/Orientation.lean#L13) | — | — |
| [`Orientation.gainSelection`](../papers/measure-2026-12-24/R75/Orientation/Orientation.lean#L17) | — | — |
| [`Orientation.quadraticLoss`](../papers/measure-2026-12-24/R75/Orientation/Orientation.lean#L23) | — | — |
| [`Orientation.offDiagonalSign`](../papers/measure-2026-12-24/R75/Orientation/Orientation.lean#L27) | — | — |
| [`Orientation.doubleSign`](../papers/measure-2026-12-24/R75/Orientation/Orientation.lean#L29) | — | — |
| [`Orientation.inverseRule`](../papers/measure-2026-12-24/R75/Orientation/Orientation.lean#L36) | — | — |
| [`Orientation.normPair`](../papers/measure-2026-12-24/R75/Orientation/Orientation.lean#L45) | — | — |
| [`Orientation.uniqueSplit`](../papers/measure-2026-12-24/R75/Orientation/Orientation.lean#L52) | — | — |
| [`Orientation.currentResponse`](../papers/measure-2026-12-24/R75/Orientation/Orientation.lean#L68) | — | — |
| [`Orientation.activeCancellation`](../papers/measure-2026-12-24/R75/Orientation/Orientation.lean#L74) | — | — |
| [`Orientation.ringStep`](../papers/measure-2026-12-24/R75/Orientation/Orientation.lean#L80) | — | — |

## R75.Resolution.Resolution

[Open `papers/measure-2026-12-24/R75/Resolution/Resolution.lean`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean) · 290 lines · [Study](../papers/measure-2026-12-24/R75/Resolution/README.md) · [Compiler report](../papers/measure-2026-12-24/R75/Resolution/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ScaleCheck.dyadicStep`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L13) | — | — |
| [`ScaleCheck.forceOne`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L20) | — | — |
| [`ScaleCheck.running`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L32) | — | — |
| [`ScaleCheck.rateClock`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L38) | — | — |
| [`ScaleCheck.workRatio`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L43) | — | — |
| [`ScaleCheck.chordIdentity`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L46) | — | — |
| [`ScaleCheck.addition`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L50) | — | — |
| [`ScaleCheck.fixedCurvatureFails`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L53) | — | — |
| [`ScaleCheck.recoverCurvature`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L59) | — | — |
| [`ScaleCheck.chargePrice`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L65) | — | — |
| [`ScaleCheck.equalResistance`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L71) | — | — |
| [`ScaleCheck.strictHarmonic`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L74) | — | — |
| [`ScaleCheck.sameResponse`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L80) | — | — |
| [`ScaleCheck.commonPower`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L84) | — | — |
| [`ScaleCheck.variance`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L90) | — | — |
| [`ScaleCheck.probeInsert`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L115) | — | — |
| [`ScaleCheck.finiteProbe`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L127) | — | — |
| [`ScaleCheck.distinctScales`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L142) | — | — |
| [`ScaleCheck.linearLimit`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L166) | — | — |
| [`ScaleCheck.finiteScaleBound`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L169) | — | — |
| [`ScaleCheck.countBound`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L178) | — | — |
| [`ScaleCheck.logClock`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L193) | — | — |
| [`ScaleCheck.thermometerIdentity`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L199) | — | — |
| [`ScaleCheck.coefficientGap`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L204) | — | — |
| [`ScaleCheck.highRoot`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L210) | — | — |
| [`ScaleCheck.rootBound`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L218) | — | — |
| [`ScaleCheck.normalizationFreedom`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L227) | — | — |
| [`ScaleCheck.identifyCoefficient`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L231) | — | — |
| [`ScaleCheck.coefficientPerturbation`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L237) | — | — |
| [`ScaleCheck.qPerturbation`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L241) | — | — |
| [`ScaleCheck.holdoutError`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L245) | — | — |
| [`ScaleCheck.rejectModel`](../papers/measure-2026-12-24/R75/Resolution/Resolution.lean#L250) | — | — |

## R75.Streams.Streams

[Open `papers/measure-2026-12-24/R75/Streams/Streams.lean`](../papers/measure-2026-12-24/R75/Streams/Streams.lean) · 80 lines · [Study](../papers/measure-2026-12-24/R75/Streams/README.md) · [Compiler report](../papers/measure-2026-12-24/R75/Streams/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Streams.incomingOutgoing`](../papers/measure-2026-12-24/R75/Streams/Streams.lean#L5) | — | — |
| [`Streams.freeCrossing`](../papers/measure-2026-12-24/R75/Streams/Streams.lean#L9) | — | — |
| [`Streams.fourPrices`](../papers/measure-2026-12-24/R75/Streams/Streams.lean#L13) | — | — |
| [`Streams.sheetPotential`](../papers/measure-2026-12-24/R75/Streams/Streams.lean#L16) | — | — |
| [`Streams.mismatch`](../papers/measure-2026-12-24/R75/Streams/Streams.lean#L20) | — | — |
| [`Streams.ceiling`](../papers/measure-2026-12-24/R75/Streams/Streams.lean#L23) | — | — |
| [`Streams.calibrated`](../papers/measure-2026-12-24/R75/Streams/Streams.lean#L28) | — | — |
| [`Streams.residual`](../papers/measure-2026-12-24/R75/Streams/Streams.lean#L31) | — | — |
| [`Streams.duration`](../papers/measure-2026-12-24/R75/Streams/Streams.lean#L37) | — | — |
| [`Streams.ceilingJoint`](../papers/measure-2026-12-24/R75/Streams/Streams.lean#L44) | — | — |
| [`Streams.localAndGlobal`](../papers/measure-2026-12-24/R75/Streams/Streams.lean#L61) | — | — |

## R76.Bridge.Bridge

[Open `papers/measure-2026-12-24/R76/Bridge/Bridge.lean`](../papers/measure-2026-12-24/R76/Bridge/Bridge.lean) · 75 lines · [Study](../papers/measure-2026-12-24/R76/Bridge/README.md) · [Compiler report](../papers/measure-2026-12-24/R76/Bridge/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ProbeBridge.sameAxis`](../papers/measure-2026-12-24/R76/Bridge/Bridge.lean#L7) | — | — |
| [`ProbeBridge.odds`](../papers/measure-2026-12-24/R76/Bridge/Bridge.lean#L10) | — | — |
| [`ProbeBridge.amplitude`](../papers/measure-2026-12-24/R76/Bridge/Bridge.lean#L15) | — | — |
| [`ProbeBridge.uhl`](../papers/measure-2026-12-24/R76/Bridge/Bridge.lean#L21) | — | — |
| [`ProbeBridge.twoReadings`](../papers/measure-2026-12-24/R76/Bridge/Bridge.lean#L27) | — | — |
| [`ProbeBridge.rapidityStep`](../papers/measure-2026-12-24/R76/Bridge/Bridge.lean#L33) | — | — |
| [`ProbeBridge.doubleProbe`](../papers/measure-2026-12-24/R76/Bridge/Bridge.lean#L40) | — | — |
| [`ProbeBridge.doubledOdds`](../papers/measure-2026-12-24/R76/Bridge/Bridge.lean#L52) | — | — |
| [`ProbeBridge.noRatios`](../papers/measure-2026-12-24/R76/Bridge/Bridge.lean#L55) | — | — |
| [`ProbeBridge.separableAxes`](../papers/measure-2026-12-24/R76/Bridge/Bridge.lean#L61) | — | — |

## R76.Contact.Contact

[Open `papers/measure-2026-12-24/R76/Contact/Contact.lean`](../papers/measure-2026-12-24/R76/Contact/Contact.lean) · 133 lines · [Study](../papers/measure-2026-12-24/R76/Contact/README.md) · [Compiler report](../papers/measure-2026-12-24/R76/Contact/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Contact.circle`](../papers/measure-2026-12-24/R76/Contact/Contact.lean#L11) | — | — |
| [`Contact.pole`](../papers/measure-2026-12-24/R76/Contact/Contact.lean#L15) | — | — |
| [`Contact.reactance`](../papers/measure-2026-12-24/R76/Contact/Contact.lean#L19) | — | — |
| [`Contact.denominator`](../papers/measure-2026-12-24/R76/Contact/Contact.lean#L31) | — | — |
| [`Contact.transmission`](../papers/measure-2026-12-24/R76/Contact/Contact.lean#L36) | — | — |
| [`Contact.matching`](../papers/measure-2026-12-24/R76/Contact/Contact.lean#L42) | — | — |
| [`Contact.point`](../papers/measure-2026-12-24/R76/Contact/Contact.lean#L52) | — | — |
| [`Contact.separated`](../papers/measure-2026-12-24/R76/Contact/Contact.lean#L55) | — | — |
| [`Contact.preserve`](../papers/measure-2026-12-24/R76/Contact/Contact.lean#L65) | — | — |
| [`Contact.cascade`](../papers/measure-2026-12-24/R76/Contact/Contact.lean#L71) | — | — |
| [`Contact.reversible`](../papers/measure-2026-12-24/R76/Contact/Contact.lean#L80) | — | — |
| [`Contact.strength`](../papers/measure-2026-12-24/R76/Contact/Contact.lean#L85) | — | — |
| [`Contact.inverseSum`](../papers/measure-2026-12-24/R76/Contact/Contact.lean#L99) | — | — |
| [`Contact.reflection`](../papers/measure-2026-12-24/R76/Contact/Contact.lean#L107) | — | — |
| [`Contact.circlePhase`](../papers/measure-2026-12-24/R76/Contact/Contact.lean#L113) | — | — |

## R76.Flat.Flat

[Open `papers/measure-2026-12-24/R76/Flat/Flat.lean`](../papers/measure-2026-12-24/R76/Flat/Flat.lean) · 233 lines · [Study](../papers/measure-2026-12-24/R76/Flat/README.md) · [Compiler report](../papers/measure-2026-12-24/R76/Flat/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Flat.rank`](../papers/measure-2026-12-24/R76/Flat/Flat.lean#L17) | — | — |
| [`Flat.meet`](../papers/measure-2026-12-24/R76/Flat/Flat.lean#L21) | — | — |
| [`Flat.reach`](../papers/measure-2026-12-24/R76/Flat/Flat.lean#L45) | — | — |
| [`Flat.bringLast`](../papers/measure-2026-12-24/R76/Flat/Flat.lean#L76) | — | — |
| [`Flat.pathBound`](../papers/measure-2026-12-24/R76/Flat/Flat.lean#L96) | — | — |
| [`Flat.frame`](../papers/measure-2026-12-24/R76/Flat/Flat.lean#L112) | — | — |
| [`Flat.equivalence`](../papers/measure-2026-12-24/R76/Flat/Flat.lean#L126) | — | — |
| [`Flat.transport`](../papers/measure-2026-12-24/R76/Flat/Flat.lean#L140) | — | — |
| [`Flat.allRoutes`](../papers/measure-2026-12-24/R76/Flat/Flat.lean#L147) | — | — |
| [`Flat.loopCriterion`](../papers/measure-2026-12-24/R76/Flat/Flat.lean#L152) | — | — |
| [`Flat.contour`](../papers/measure-2026-12-24/R76/Flat/Flat.lean#L163) | — | — |
| [`Flat.fourthGap`](../papers/measure-2026-12-24/R76/Flat/Flat.lean#L166) | — | — |
| [`Flat.localLoss`](../papers/measure-2026-12-24/R76/Flat/Flat.lean#L171) | — | — |
| [`Flat.detect`](../papers/measure-2026-12-24/R76/Flat/Flat.lean#L174) | — | — |
| [`Flat.phaseRecovery`](../papers/measure-2026-12-24/R76/Flat/Flat.lean#L180) | — | — |
| [`Flat.strictTrace`](../papers/measure-2026-12-24/R76/Flat/Flat.lean#L185) | — | — |
| [`Flat.twoRates`](../papers/measure-2026-12-24/R76/Flat/Flat.lean#L197) | — | — |
| [`Flat.stableRead`](../papers/measure-2026-12-24/R76/Flat/Flat.lean#L200) | — | — |
| [`Flat.errorRadius`](../papers/measure-2026-12-24/R76/Flat/Flat.lean#L207) | — | — |

## R76.Meter.Meter

[Open `papers/measure-2026-12-24/R76/Meter/Meter.lean`](../papers/measure-2026-12-24/R76/Meter/Meter.lean) · 111 lines · [Study](../papers/measure-2026-12-24/R76/Meter/README.md) · [Compiler report](../papers/measure-2026-12-24/R76/Meter/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Meter.drawn`](../papers/measure-2026-12-24/R76/Meter/Meter.lean#L20) | — | — |
| [`Meter.onlyHop`](../papers/measure-2026-12-24/R76/Meter/Meter.lean#L29) | — | — |
| [`Meter.inactive`](../papers/measure-2026-12-24/R76/Meter/Meter.lean#L38) | — | — |
| [`Meter.activeFactor`](../papers/measure-2026-12-24/R76/Meter/Meter.lean#L41) | — | — |
| [`Meter.idleFactor`](../papers/measure-2026-12-24/R76/Meter/Meter.lean#L47) | — | — |
| [`Meter.scalarCross`](../papers/measure-2026-12-24/R76/Meter/Meter.lean#L53) | — | — |
| [`Meter.activeValid`](../papers/measure-2026-12-24/R76/Meter/Meter.lean#L58) | — | — |
| [`Meter.idleValid`](../papers/measure-2026-12-24/R76/Meter/Meter.lean#L66) | — | — |
| [`Meter.meteredLaw`](../papers/measure-2026-12-24/R76/Meter/Meter.lean#L75) | — | — |
| [`Meter.flipLaw`](../papers/measure-2026-12-24/R76/Meter/Meter.lean#L87) | — | — |
| [`Meter.sameResponse`](../papers/measure-2026-12-24/R76/Meter/Meter.lean#L96) | — | — |

## R76.Pair.Pair

[Open `papers/measure-2026-12-24/R76/Pair/Pair.lean`](../papers/measure-2026-12-24/R76/Pair/Pair.lean) · 91 lines · [Study](../papers/measure-2026-12-24/R76/Pair/README.md) · [Compiler report](../papers/measure-2026-12-24/R76/Pair/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Paired.dark`](../papers/measure-2026-12-24/R76/Pair/Pair.lean#L6) | — | — |
| [`Paired.pureProduct`](../papers/measure-2026-12-24/R76/Pair/Pair.lean#L8) | — | — |
| [`Paired.mixture`](../papers/measure-2026-12-24/R76/Pair/Pair.lean#L13) | — | — |
| [`Paired.balanced`](../papers/measure-2026-12-24/R76/Pair/Pair.lean#L19) | — | — |
| [`Paired.pairedLaw`](../papers/measure-2026-12-24/R76/Pair/Pair.lean#L25) | — | — |
| [`Paired.certificate`](../papers/measure-2026-12-24/R76/Pair/Pair.lean#L29) | — | — |
| [`Paired.discrepancy`](../papers/measure-2026-12-24/R76/Pair/Pair.lean#L38) | — | — |
| [`Paired.matched`](../papers/measure-2026-12-24/R76/Pair/Pair.lean#L43) | — | — |
| [`Paired.robust`](../papers/measure-2026-12-24/R76/Pair/Pair.lean#L47) | — | — |
| [`Paired.feedbackScale`](../papers/measure-2026-12-24/R76/Pair/Pair.lean#L53) | — | — |
| [`Paired.incompatible`](../papers/measure-2026-12-24/R76/Pair/Pair.lean#L58) | — | — |
| [`Paired.cancellation`](../papers/measure-2026-12-24/R76/Pair/Pair.lean#L62) | — | — |
| [`Paired.randomize`](../papers/measure-2026-12-24/R76/Pair/Pair.lean#L69) | — | — |
| [`Paired.commonBit`](../papers/measure-2026-12-24/R76/Pair/Pair.lean#L75) | — | — |

## R76.Relay.Relay

[Open `papers/measure-2026-12-24/R76/Relay/Relay.lean`](../papers/measure-2026-12-24/R76/Relay/Relay.lean) · 50 lines · [Study](../papers/measure-2026-12-24/R76/Relay/README.md) · [Compiler report](../papers/measure-2026-12-24/R76/Relay/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Relay.elim`](../papers/measure-2026-12-24/R76/Relay/Relay.lean#L9) | — | — |
| [`Relay.lowDefect`](../papers/measure-2026-12-24/R76/Relay/Relay.lean#L12) | — | — |
| [`Relay.highDefect`](../papers/measure-2026-12-24/R76/Relay/Relay.lean#L15) | — | — |
| [`Relay.inversePair`](../papers/measure-2026-12-24/R76/Relay/Relay.lean#L22) | — | — |
| [`Relay.paid`](../papers/measure-2026-12-24/R76/Relay/Relay.lean#L31) | — | — |
| [`Relay.bound`](../papers/measure-2026-12-24/R76/Relay/Relay.lean#L36) | — | — |
| [`Relay.gap`](../papers/measure-2026-12-24/R76/Relay/Relay.lean#L39) | — | — |

## R76.Selection.Selection

[Open `papers/measure-2026-12-24/R76/Selection/Selection.lean`](../papers/measure-2026-12-24/R76/Selection/Selection.lean) · 193 lines · [Study](../papers/measure-2026-12-24/R76/Selection/README.md) · [Compiler report](../papers/measure-2026-12-24/R76/Selection/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Selection.repeatedEntry`](../papers/measure-2026-12-24/R76/Selection/Selection.lean#L12) | — | — |
| [`Selection.twoGains`](../papers/measure-2026-12-24/R76/Selection/Selection.lean#L20) | — | — |
| [`Selection.compatibleEntry`](../papers/measure-2026-12-24/R76/Selection/Selection.lean#L27) | — | — |
| [`Selection.orderObstruction`](../papers/measure-2026-12-24/R76/Selection/Selection.lean#L44) | — | — |
| [`Selection.mapsInterval`](../papers/measure-2026-12-24/R76/Selection/Selection.lean#L55) | — | — |
| [`Selection.sharpPreimage`](../papers/measure-2026-12-24/R76/Selection/Selection.lean#L67) | — | — |
| [`Selection.lossless`](../papers/measure-2026-12-24/R76/Selection/Selection.lean#L72) | — | — |
| [`Selection.approximate`](../papers/measure-2026-12-24/R76/Selection/Selection.lean#L88) | — | — |
| [`Selection.reciprocal`](../papers/measure-2026-12-24/R76/Selection/Selection.lean#L96) | — | — |
| [`Selection.calibrated`](../papers/measure-2026-12-24/R76/Selection/Selection.lean#L105) | — | — |
| [`Selection.orderedWeight`](../papers/measure-2026-12-24/R76/Selection/Selection.lean#L111) | — | — |
| [`Selection.moveCentral`](../papers/measure-2026-12-24/R76/Selection/Selection.lean#L119) | — | — |
| [`Selection.bothOrders`](../papers/measure-2026-12-24/R76/Selection/Selection.lean#L122) | — | — |
| [`Selection.associator`](../papers/measure-2026-12-24/R76/Selection/Selection.lean#L128) | — | — |
| [`Selection.polarization`](../papers/measure-2026-12-24/R76/Selection/Selection.lean#L134) | — | — |
| [`Selection.rateContrast`](../papers/measure-2026-12-24/R76/Selection/Selection.lean#L139) | — | — |
| [`Selection.calibration`](../papers/measure-2026-12-24/R76/Selection/Selection.lean#L144) | — | — |
| [`Selection.sharedFlag`](../papers/measure-2026-12-24/R76/Selection/Selection.lean#L157) | — | — |
| [`Selection.refreshedFlag`](../papers/measure-2026-12-24/R76/Selection/Selection.lean#L159) | — | — |
| [`Selection.referenceGap`](../papers/measure-2026-12-24/R76/Selection/Selection.lean#L162) | — | — |
| [`Selection.referenceStability`](../papers/measure-2026-12-24/R76/Selection/Selection.lean#L165) | — | — |
| [`Selection.calibratedPair`](../papers/measure-2026-12-24/R76/Selection/Selection.lean#L168) | — | — |

## R76.Symmetry.Symmetry

[Open `papers/measure-2026-12-24/R76/Symmetry/Symmetry.lean`](../papers/measure-2026-12-24/R76/Symmetry/Symmetry.lean) · 220 lines · [Study](../papers/measure-2026-12-24/R76/Symmetry/README.md) · [Compiler report](../papers/measure-2026-12-24/R76/Symmetry/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Symmetry.reverseLabels`](../papers/measure-2026-12-24/R76/Symmetry/Symmetry.lean#L14) | — | — |
| [`Symmetry.reverseProcessing`](../papers/measure-2026-12-24/R76/Symmetry/Symmetry.lean#L19) | — | — |
| [`Symmetry.changingSign`](../papers/measure-2026-12-24/R76/Symmetry/Symmetry.lean#L26) | — | — |
| [`Symmetry.bareCovariance`](../papers/measure-2026-12-24/R76/Symmetry/Symmetry.lean#L31) | — | — |
| [`Symmetry.diagonalParity`](../papers/measure-2026-12-24/R76/Symmetry/Symmetry.lean#L40) | — | — |
| [`Symmetry.doubleRead`](../papers/measure-2026-12-24/R76/Symmetry/Symmetry.lean#L48) | — | — |
| [`Symmetry.reciprocalGain`](../papers/measure-2026-12-24/R76/Symmetry/Symmetry.lean#L55) | — | — |
| [`Symmetry.stationaryVelocity`](../papers/measure-2026-12-24/R76/Symmetry/Symmetry.lean#L66) | — | — |
| [`Symmetry.localAgreement`](../papers/measure-2026-12-24/R76/Symmetry/Symmetry.lean#L73) | — | — |
| [`Symmetry.connectedSigns`](../papers/measure-2026-12-24/R76/Symmetry/Symmetry.lean#L87) | — | — |
| [`Symmetry.disagreementResidual`](../papers/measure-2026-12-24/R76/Symmetry/Symmetry.lean#L99) | — | — |
| [`Symmetry.twoShareGain`](../papers/measure-2026-12-24/R76/Symmetry/Symmetry.lean#L104) | — | — |
| [`Symmetry.plusToMinus`](../papers/measure-2026-12-24/R76/Symmetry/Symmetry.lean#L117) | — | — |
| [`Symmetry.minusToPlus`](../papers/measure-2026-12-24/R76/Symmetry/Symmetry.lean#L122) | — | — |
| [`Symmetry.pairedSectors`](../papers/measure-2026-12-24/R76/Symmetry/Symmetry.lean#L127) | — | — |
| [`Symmetry.meterSquare`](../papers/measure-2026-12-24/R76/Symmetry/Symmetry.lean#L135) | — | — |
| [`Symmetry.copyPhase`](../papers/measure-2026-12-24/R76/Symmetry/Symmetry.lean#L142) | — | — |
| [`Symmetry.distantControls`](../papers/measure-2026-12-24/R76/Symmetry/Symmetry.lean#L147) | — | — |
| [`Symmetry.depthBound`](../papers/measure-2026-12-24/R76/Symmetry/Symmetry.lean#L152) | — | — |
| [`Symmetry.calibratedContrast`](../papers/measure-2026-12-24/R76/Symmetry/Symmetry.lean#L158) | — | — |
| [`Symmetry.identify`](../papers/measure-2026-12-24/R76/Symmetry/Symmetry.lean#L164) | — | — |
| [`Symmetry.gainError`](../papers/measure-2026-12-24/R76/Symmetry/Symmetry.lean#L175) | — | — |
| [`Symmetry.pickupConfounding`](../papers/measure-2026-12-24/R76/Symmetry/Symmetry.lean#L191) | — | — |

## R77.Covariance.Covariance

[Open `papers/measure-2026-12-24/R77/Covariance/Covariance.lean`](../papers/measure-2026-12-24/R77/Covariance/Covariance.lean) · 272 lines · [Study](../papers/measure-2026-12-24/R77/Covariance/README.md) · [Compiler report](../papers/measure-2026-12-24/R77/Covariance/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Covariance.firstElimination`](../papers/measure-2026-12-24/R77/Covariance/Covariance.lean#L13) | — | — |
| [`Covariance.eightTests`](../papers/measure-2026-12-24/R77/Covariance/Covariance.lean#L20) | — | — |
| [`Covariance.phaseDefect`](../papers/measure-2026-12-24/R77/Covariance/Covariance.lean#L58) | — | — |
| [`Covariance.byInverse`](../papers/measure-2026-12-24/R77/Covariance/Covariance.lean#L64) | — | — |
| [`Covariance.allBlocks`](../papers/measure-2026-12-24/R77/Covariance/Covariance.lean#L71) | — | — |
| [`Covariance.tripleLine`](../papers/measure-2026-12-24/R77/Covariance/Covariance.lean#L89) | — | — |
| [`Covariance.primitive`](../papers/measure-2026-12-24/R77/Covariance/Covariance.lean#L98) | — | — |
| [`Covariance.potentialGauge`](../papers/measure-2026-12-24/R77/Covariance/Covariance.lean#L107) | — | — |
| [`Covariance.eliminatedStep`](../papers/measure-2026-12-24/R77/Covariance/Covariance.lean#L112) | — | — |
| [`Covariance.upperTest`](../papers/measure-2026-12-24/R77/Covariance/Covariance.lean#L120) | — | — |
| [`Covariance.contractive`](../papers/measure-2026-12-24/R77/Covariance/Covariance.lean#L141) | — | — |
| [`Covariance.reciprocal`](../papers/measure-2026-12-24/R77/Covariance/Covariance.lean#L156) | — | — |
| [`Covariance.pairDistance`](../papers/measure-2026-12-24/R77/Covariance/Covariance.lean#L167) | — | — |
| [`Covariance.locked`](../papers/measure-2026-12-24/R77/Covariance/Covariance.lean#L173) | — | — |
| [`Covariance.uniformSign`](../papers/measure-2026-12-24/R77/Covariance/Covariance.lean#L186) | — | — |
| [`Covariance.finiteBound`](../papers/measure-2026-12-24/R77/Covariance/Covariance.lean#L197) | — | — |
| [`Covariance.varCriterion`](../papers/measure-2026-12-24/R77/Covariance/Covariance.lean#L204) | — | — |
| [`Covariance.mixedHidden`](../papers/measure-2026-12-24/R77/Covariance/Covariance.lean#L214) | — | — |
| [`Covariance.mixedBlind`](../papers/measure-2026-12-24/R77/Covariance/Covariance.lean#L233) | — | — |
| [`Covariance.phaseSlip`](../papers/measure-2026-12-24/R77/Covariance/Covariance.lean#L247) | — | — |

## R77.Frequency.Frequency

[Open `papers/measure-2026-12-24/R77/Frequency/Frequency.lean`](../papers/measure-2026-12-24/R77/Frequency/Frequency.lean) · 87 lines · [Study](../papers/measure-2026-12-24/R77/Frequency/README.md) · [Compiler report](../papers/measure-2026-12-24/R77/Frequency/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`MixedScale.mixed`](../papers/measure-2026-12-24/R77/Frequency/Frequency.lean#L8) | — | — |
| [`MixedScale.static`](../papers/measure-2026-12-24/R77/Frequency/Frequency.lean#L14) | — | — |
| [`MixedScale.oppositePart`](../papers/measure-2026-12-24/R77/Frequency/Frequency.lean#L17) | — | — |
| [`MixedScale.dividedDifference`](../papers/measure-2026-12-24/R77/Frequency/Frequency.lean#L24) | — | — |
| [`MixedScale.correction`](../papers/measure-2026-12-24/R77/Frequency/Frequency.lean#L31) | — | — |
| [`MixedScale.bounds`](../papers/measure-2026-12-24/R77/Frequency/Frequency.lean#L38) | — | — |
| [`MixedScale.exactInterval`](../papers/measure-2026-12-24/R77/Frequency/Frequency.lean#L42) | — | — |
| [`MixedScale.twoRadii`](../papers/measure-2026-12-24/R77/Frequency/Frequency.lean#L53) | — | — |
| [`MixedScale.matching`](../papers/measure-2026-12-24/R77/Frequency/Frequency.lean#L56) | — | — |
| [`MixedScale.halfTest`](../papers/measure-2026-12-24/R77/Frequency/Frequency.lean#L61) | — | — |
| [`MixedScale.unique`](../papers/measure-2026-12-24/R77/Frequency/Frequency.lean#L65) | — | — |
| [`MixedScale.narrowing`](../papers/measure-2026-12-24/R77/Frequency/Frequency.lean#L68) | — | — |

## R77.Gauge.Gauge

[Open `papers/measure-2026-12-24/R77/Gauge/Gauge.lean`](../papers/measure-2026-12-24/R77/Gauge/Gauge.lean) · 183 lines · [Study](../papers/measure-2026-12-24/R77/Gauge/README.md) · [Compiler report](../papers/measure-2026-12-24/R77/Gauge/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Gauge.pathProduct`](../papers/measure-2026-12-24/R77/Gauge/Gauge.lean#L16) | — | — |
| [`Gauge.allPaths`](../papers/measure-2026-12-24/R77/Gauge/Gauge.lean#L24) | — | — |
| [`Gauge.phaseCriterion`](../papers/measure-2026-12-24/R77/Gauge/Gauge.lean#L30) | — | — |
| [`Gauge.phaseSlope`](../papers/measure-2026-12-24/R77/Gauge/Gauge.lean#L42) | — | — |
| [`Gauge.phaseIdle`](../papers/measure-2026-12-24/R77/Gauge/Gauge.lean#L47) | — | — |
| [`Gauge.parts`](../papers/measure-2026-12-24/R77/Gauge/Gauge.lean#L50) | — | — |
| [`Gauge.polar`](../papers/measure-2026-12-24/R77/Gauge/Gauge.lean#L53) | — | — |
| [`Gauge.signPair`](../papers/measure-2026-12-24/R77/Gauge/Gauge.lean#L58) | — | — |
| [`Gauge.normRule`](../papers/measure-2026-12-24/R77/Gauge/Gauge.lean#L70) | — | — |
| [`Gauge.equalSplit`](../papers/measure-2026-12-24/R77/Gauge/Gauge.lean#L74) | — | — |
| [`Gauge.scalarCompensation`](../papers/measure-2026-12-24/R77/Gauge/Gauge.lean#L77) | — | — |
| [`Gauge.orderDifference`](../papers/measure-2026-12-24/R77/Gauge/Gauge.lean#L84) | — | — |
| [`Gauge.staticBlind`](../papers/measure-2026-12-24/R77/Gauge/Gauge.lean#L87) | — | — |
| [`Gauge.contrastBound`](../papers/measure-2026-12-24/R77/Gauge/Gauge.lean#L90) | — | — |
| [`Gauge.matchOnly`](../papers/measure-2026-12-24/R77/Gauge/Gauge.lean#L92) | — | — |
| [`Gauge.sinRead`](../papers/measure-2026-12-24/R77/Gauge/Gauge.lean#L96) | — | — |
| [`Gauge.ringImag`](../papers/measure-2026-12-24/R77/Gauge/Gauge.lean#L100) | — | — |
| [`Gauge.largeLoop`](../papers/measure-2026-12-24/R77/Gauge/Gauge.lean#L103) | — | — |
| [`Gauge.loopImaginary`](../papers/measure-2026-12-24/R77/Gauge/Gauge.lean#L111) | — | — |
| [`Gauge.loopPositive`](../papers/measure-2026-12-24/R77/Gauge/Gauge.lean#L114) | — | — |
| [`Gauge.sineFactor`](../papers/measure-2026-12-24/R77/Gauge/Gauge.lean#L120) | — | — |
| [`Gauge.determinant`](../papers/measure-2026-12-24/R77/Gauge/Gauge.lean#L125) | — | — |
| [`Gauge.signal`](../papers/measure-2026-12-24/R77/Gauge/Gauge.lean#L131) | — | — |
| [`Gauge.relativePhase`](../papers/measure-2026-12-24/R77/Gauge/Gauge.lean#L135) | — | — |
| [`Gauge.timeCross`](../papers/measure-2026-12-24/R77/Gauge/Gauge.lean#L138) | — | — |
| [`Gauge.mismatchZero`](../papers/measure-2026-12-24/R77/Gauge/Gauge.lean#L142) | — | — |
| [`Gauge.positiveMargin`](../papers/measure-2026-12-24/R77/Gauge/Gauge.lean#L145) | — | — |
| [`Gauge.triangleRaise`](../papers/measure-2026-12-24/R77/Gauge/Gauge.lean#L152) | — | — |

## R77.Inverse.Inverse

[Open `papers/measure-2026-12-24/R77/Inverse/Inverse.lean`](../papers/measure-2026-12-24/R77/Inverse/Inverse.lean) · 131 lines · [Study](../papers/measure-2026-12-24/R77/Inverse/README.md) · [Compiler report](../papers/measure-2026-12-24/R77/Inverse/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Boundary.step`](../papers/measure-2026-12-24/R77/Inverse/Inverse.lean#L18) | — | — |
| [`Boundary.propagate`](../papers/measure-2026-12-24/R77/Inverse/Inverse.lean#L23) | — | — |
| [`Boundary.readGain`](../papers/measure-2026-12-24/R77/Inverse/Inverse.lean#L33) | — | — |
| [`Boundary.uniqueGain`](../papers/measure-2026-12-24/R77/Inverse/Inverse.lean#L43) | — | — |
| [`Boundary.blind`](../papers/measure-2026-12-24/R77/Inverse/Inverse.lean#L53) | — | — |
| [`Boundary.kernelAt`](../papers/measure-2026-12-24/R77/Inverse/Inverse.lean#L63) | — | — |
| [`Boundary.momentStep`](../papers/measure-2026-12-24/R77/Inverse/Inverse.lean#L71) | — | — |
| [`Boundary.masked`](../papers/measure-2026-12-24/R77/Inverse/Inverse.lean#L76) | — | — |
| [`Boundary.stable`](../papers/measure-2026-12-24/R77/Inverse/Inverse.lean#L82) | — | — |
| [`Boundary.tangent`](../papers/measure-2026-12-24/R77/Inverse/Inverse.lean#L99) | — | — |
| [`Boundary.tangentGain`](../papers/measure-2026-12-24/R77/Inverse/Inverse.lean#L111) | — | — |

## R77.Port.Port

[Open `papers/measure-2026-12-24/R77/Port/Port.lean`](../papers/measure-2026-12-24/R77/Port/Port.lean) · 148 lines · [Study](../papers/measure-2026-12-24/R77/Port/README.md) · [Compiler report](../papers/measure-2026-12-24/R77/Port/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ScalePort.oddsDouble`](../papers/measure-2026-12-24/R77/Port/Port.lean#L8) | — | — |
| [`ScalePort.inRange`](../papers/measure-2026-12-24/R77/Port/Port.lean#L15) | — | — |
| [`ScalePort.fourRap`](../papers/measure-2026-12-24/R77/Port/Port.lean#L18) | — | — |
| [`ScalePort.fourEq`](../papers/measure-2026-12-24/R77/Port/Port.lean#L26) | — | — |
| [`ScalePort.fitted`](../papers/measure-2026-12-24/R77/Port/Port.lean#L35) | — | — |
| [`ScalePort.commonOdds`](../papers/measure-2026-12-24/R77/Port/Port.lean#L49) | — | — |
| [`ScalePort.commonShift`](../papers/measure-2026-12-24/R77/Port/Port.lean#L56) | — | — |
| [`ScalePort.oneSetting`](../papers/measure-2026-12-24/R77/Port/Port.lean#L63) | — | — |
| [`ScalePort.affine`](../papers/measure-2026-12-24/R77/Port/Port.lean#L69) | — | — |
| [`ScalePort.third`](../papers/measure-2026-12-24/R77/Port/Port.lean#L76) | — | — |
| [`ScalePort.complexParts`](../papers/measure-2026-12-24/R77/Port/Port.lean#L79) | — | — |
| [`ScalePort.recover`](../papers/measure-2026-12-24/R77/Port/Port.lean#L85) | — | — |
| [`ScalePort.balancedDegeneracy`](../papers/measure-2026-12-24/R77/Port/Port.lean#L94) | — | — |
| [`ScalePort.gap`](../papers/measure-2026-12-24/R77/Port/Port.lean#L97) | — | — |
| [`ScalePort.identified`](../papers/measure-2026-12-24/R77/Port/Port.lean#L121) | — | — |

## R77.Refinement.Refinement

[Open `papers/measure-2026-12-24/R77/Refinement/Refinement.lean`](../papers/measure-2026-12-24/R77/Refinement/Refinement.lean) · 70 lines · [Study](../papers/measure-2026-12-24/R77/Refinement/README.md) · [Compiler report](../papers/measure-2026-12-24/R77/Refinement/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Refinement.unitForward`](../papers/measure-2026-12-24/R77/Refinement/Refinement.lean#L7) | — | — |
| [`Refinement.unitBackward`](../papers/measure-2026-12-24/R77/Refinement/Refinement.lean#L10) | — | — |
| [`Refinement.idleBoth`](../papers/measure-2026-12-24/R77/Refinement/Refinement.lean#L13) | — | — |
| [`Refinement.eliminate`](../papers/measure-2026-12-24/R77/Refinement/Refinement.lean#L19) | — | — |
| [`Refinement.defect`](../papers/measure-2026-12-24/R77/Refinement/Refinement.lean#L25) | — | — |
| [`Refinement.equalOnlyAtZero`](../papers/measure-2026-12-24/R77/Refinement/Refinement.lean#L29) | — | — |
| [`Refinement.ratio`](../papers/measure-2026-12-24/R77/Refinement/Refinement.lean#L37) | — | — |
| [`Refinement.half`](../papers/measure-2026-12-24/R77/Refinement/Refinement.lean#L41) | — | — |
| [`Refinement.invariant`](../papers/measure-2026-12-24/R77/Refinement/Refinement.lean#L43) | — | — |
| [`Refinement.twoForm`](../papers/measure-2026-12-24/R77/Refinement/Refinement.lean#L46) | — | — |
| [`Refinement.oddsMismatch`](../papers/measure-2026-12-24/R77/Refinement/Refinement.lean#L49) | — | — |
| [`Refinement.phaseAtFifth`](../papers/measure-2026-12-24/R77/Refinement/Refinement.lean#L56) | — | — |

## R77.Residence.Residence

[Open `papers/measure-2026-12-24/R77/Residence/Residence.lean`](../papers/measure-2026-12-24/R77/Residence/Residence.lean) · 162 lines · [Study](../papers/measure-2026-12-24/R77/Residence/README.md) · [Compiler report](../papers/measure-2026-12-24/R77/Residence/Lean-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Residence.thirdOrderLow`](../papers/measure-2026-12-24/R77/Residence/Residence.lean#L15) | — | — |
| [`Residence.thirdOrderHigh`](../papers/measure-2026-12-24/R77/Residence/Residence.lean#L23) | — | — |
| [`Residence.normChange`](../papers/measure-2026-12-24/R77/Residence/Residence.lean#L32) | — | — |
| [`Residence.budget`](../papers/measure-2026-12-24/R77/Residence/Residence.lean#L36) | — | — |
| [`Residence.conservedSplit`](../papers/measure-2026-12-24/R77/Residence/Residence.lean#L40) | — | — |
| [`Residence.signedRead`](../papers/measure-2026-12-24/R77/Residence/Residence.lean#L45) | — | — |
| [`Residence.flagInverse`](../papers/measure-2026-12-24/R77/Residence/Residence.lean#L48) | — | — |
| [`Residence.sameDiagonal`](../papers/measure-2026-12-24/R77/Residence/Residence.lean#L58) | — | — |
| [`Residence.ySignal`](../papers/measure-2026-12-24/R77/Residence/Residence.lean#L61) | — | — |
| [`Residence.evenRemainder`](../papers/measure-2026-12-24/R77/Residence/Residence.lean#L63) | — | — |
| [`Residence.liftAllowance`](../papers/measure-2026-12-24/R77/Residence/Residence.lean#L68) | — | — |
| [`Residence.scoreAllowance`](../papers/measure-2026-12-24/R77/Residence/Residence.lean#L73) | — | — |
| [`Residence.reversal`](../papers/measure-2026-12-24/R77/Residence/Residence.lean#L80) | — | — |
| [`Residence.dwellRatio`](../papers/measure-2026-12-24/R77/Residence/Residence.lean#L88) | — | — |
| [`Residence.fullRatio`](../papers/measure-2026-12-24/R77/Residence/Residence.lean#L91) | — | — |
| [`Residence.overlap`](../papers/measure-2026-12-24/R77/Residence/Residence.lean#L94) | — | — |
| [`Residence.spinResidence`](../papers/measure-2026-12-24/R77/Residence/Residence.lean#L101) | — | — |
| [`Residence.interference`](../papers/measure-2026-12-24/R77/Residence/Residence.lean#L107) | — | — |
| [`Residence.weightedPair`](../papers/measure-2026-12-24/R77/Residence/Residence.lean#L116) | — | — |
| [`Residence.idealHorizon`](../papers/measure-2026-12-24/R77/Residence/Residence.lean#L125) | — | — |
| [`Residence.leakage`](../papers/measure-2026-12-24/R77/Residence/Residence.lean#L129) | — | — |
| [`Residence.residualResidence`](../papers/measure-2026-12-24/R77/Residence/Residence.lean#L134) | — | — |
