# What does it take for a world to keep a record of itself?

**Daniel John Murray · Bounded Observer programme through R398 · 30 December 2026 · Local review**

[Interactive example](Draft-R398/index.html) · [Combined theorem](Draft-R398/Strip.md) · [Proof guide](Draft-R398/README.md) · [Replay](R398-replay.txt) · [R397 overview](Where-we-stand-R397.md) · [Public overview through R362](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md)

## The short answer

A device suffers one of two possible events. It must recover an unknown quantum state. Halfway through, the event has disappeared from the sensor. A single record survives inside the device. Its own continuing motion uses that record to restore the state. If we erase the only record at that moment, even a replacement recovery procedure with access to everything left in the device cannot do the job perfectly.

In our example we can quantify that loss precisely. The undisturbed device restores its original entanglement with a reference with fidelity one. Erasing the bit leaves the best possible fidelity at one half. That number measures how well an arbitrary quantum state is preserved, including its correlations. It is not a survival probability for a person or a living organism.

This is progress on an original question of the programme. **When is a record of past events causally necessary for the system that carries it?** For the specified task, changing just the record changes what any later physical action could recover. The device has a physically indispensable memory. We designed its event rule, preparation and recovery target. Deriving the historical appearance of such systems is still open.

[Try the erasure comparison](Draft-R398/index.html). The controls also show how the allowed energy range changes when a mark must travel through additional transitions. The page evaluates mathematical predictions. No scientific instrument is connected.

## A clock hidden in a changed answer

Imagine checking a two-position flag. You know its initial position. You ask that it be found in the opposite position whether the first inspection occurs after one tick, two ticks or three. You never peek between launch and that inspection.

For a fixed finite quantum system satisfying this demand exactly, the initial state and the states at those three later times can all be distinguished perfectly by a suitable measurement. This is true even though the flag itself gives the same answer at the three later times. The reason is simple. The initial state and each later one occupy disjoint spaces. Moving any two sampled times back by the earlier time preserves that distinction. The required memory has forced an internal clock with at least four distinguishable positions.

The ability to distinguish those positions is mathematical. We still have to pay for an apparatus capable of reading them. [The initial price theorem](Draft-R398/Price.md) goes further and finds the minimum initial free energy above the Gibbs equilibrium of the same Hamiltonian. At equality, a sequence of equally spaced energies and their probabilities follow from the task. No cyclic period or upper energy bound was supplied to that calculation. [The imperfect version](Draft-R398/Imperfect.md) gives a weaker bound when small probabilities of seeing the old mark remain. It retains exact preparation in the ready space.

The price is an initial state cost. A supply of fresh low-entropy memory, creating a calibration, designing the interaction and paying for repeated operation are different questions. In particular, at the exact minimum, every pair of the inferred time positions has a direct matrix element of the generator. A device with only local links between those same positions faces a different problem.

## When moving the mark takes work

If one physical interaction can flip three labels together, their number tells us very little. If each interaction can change just one, then at least three transitions are required to change all of them. We count the fewest necessary transitions before putting any physical distance on the diagram. This is one way to avoid assuming a spatial ruler before doing the measurement.

[The propagation argument](Draft-R398/Copies.md) shows that exact arrival at several possible first-inspection times requires a minimum range of energies. At that minimum the energy probabilities have a striking form. Ask for three transitions and two possible times, one tick and two ticks. The relative probabilities at the seven energy levels, from lowest to highest, must be

**1, 3, 6, 7, 6, 3, 1** out of 27.

That is exactly the distribution obtained by adding three independent rolls with faces 0, 1 and 2. The model assumes no dice and no independence of three physical parts. The same law of energy measurements can come from three clocks or from motion along a single connected line. A recurring statistical pattern alone can leave several possible physical explanations.

[The combined theorem](Draft-R398/Strip.md) adds the stage where the input is gone, the record is present and the damage is still pending. Require that stage to be distinguishable from all the specified clear times, including the final one. The minimum energy range rises by a precisely calculable amount. A rectangular network with only neighbouring transitions attains the bound. The device has a single fixed Hamiltonian. It requires no operator to open a gate at the midpoint or launch the repair.

| What can be changed in the calculation? | Consequence |
|---|---|
| Erase the event record halfway through | Best entanglement fidelity drops from 1 to 1/2 |
| Keep the timing and spectrum but remove the possible damage | The same record becomes unnecessary for payload recovery |
| Allow a single interaction to change multiple labels | The claimed number of necessary transitions can decrease |
| Optimize only initial free energy for a cyclic task with several steps | [Very high energies with tiny initial weights](Draft-R398/Tails.md) can approach a cheaper limit |
| Change the physical questions while retaining their combined answers | [An apparently blank memory can contain useful coherence](Draft-R398/Encoding.md) |

The second row is crucial. A speed limit, an energy spectrum and even a clock can be identical in two machines whose need for a record is completely different. An intervention reveals a distinction that counting energy levels misses.

## Why allowing a tiny error changes the answer

[The finite-precision propagation study](Draft-R398/Front.md) distinguishes reaching an arrival region perfectly from being highly likely to reach it. The resource here is the full energy width multiplied by the time to the first inspection, in units of the reduced Planck constant. On long chains the minimum of that quantity per required transition tends to 2 at any fixed nonzero allowed error below certainty. Perfect arrival at a single time requires at least π per transition.

There is also a finite example with 512 required transitions and 4,096 available levels. Its calculated miss probability is below one in 100,000 throughout a window from one tick to four ticks. The mathematical guarantee uses a rational bound. A separate numerical calculation samples 31 times. No trial is continuously monitored. Reading a chain repeatedly as a signal travels through it changes the physical experiment.

These results concern the best achievable performance under explicit restrictions on matrix elements and energy ranges. They leave open the origin of those restrictions. The number 2 is dimensionless, and no value of the speed of light in ordinary units follows from it.

## The result that changed the direction of the work

[R397](Where-we-stand-R397.md) had identified a particularly simple description of some moving quantum questions. It was tempting to ask whether a world capable of keeping records would have to obey this description. That proposal fails for a sharply blank physical record with the persistence required here.

* If a specified elementary sign begins blank and must be changed at either of two possible first inspections, one tick and two ticks later, the [simpler class](Draft-R398/Stay.md) cannot guarantee success above 75% at both times. If we actually read at both times and require it to stay changed, the ceiling drops to 25% for the joint event. The coupled device in the branch requiring a change scores 100% under the ideal assumptions.
* [A separate phase challenge](Draft-R398/Challenge.md) tests a genuinely new bit chosen after preparation. With a trusted blank read first, the simpler model has success one half. The four-state example that previously counted as a failure of that model writes the bit perfectly. For an independently justified additive error allowance of two percentage points, eleven successes in eleven prespecified trials have probability below 0.001 under the restricted class. There has been no such laboratory trial here.
* [The exchange and correction example](Draft-R398/Four.md) restores a classical record after single memory-bit flips at specified boundaries. It needs clean slots for the error information. Reusing them without a reset eventually fails. The [calculation](Draft-R398/four.txt) preserves that failure.
* [The encoding study](Draft-R398/Encoding.md) shows why it would be wrong to exclude all writable memories from the simple class. A pair can have a definite answer to the question “do the two signs agree?” while neither physical sign is fixed. That combined blank can be written perfectly using coherence already present. Treating the combined question as a new elementary measurement changes what is being tested.

Finite quantum physics allows both the examples and their rivals. The programme has gained a selection rule for a class of tasks, an exclusion for a proposed simplification and a precise exception to that exclusion. It has yet to justify why particular questions are elementary to a physical observer. That requires a theory of which interactions are available, which preparations can be made and how other observers can read the result.

## Where the whole programme stands

| Question | Ground gained | Decisive missing step |
|---|---|---|
| Why quantum descriptions? | The [finite representation work](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal/README.md) characterizes return data under stated composition, positivity and finiteness conditions. [Rigidity](Draft-R391/Rigidity.md) and [Infer](Draft-R393/Infer.md) ask how separate quantum parts become identifiable. | The [R397 representation](Draft-R397/Order.md) can fail for an actual writable sign. Determine what picks out the physically available questions. |
| Why a common time and motion? | [Time](Draft-R389/Time.md) gives a coordinate under replay conditions. [Network](Draft-R392/Network.md) derives a candidate interaction under a minimum-cost condition. [R398](Draft-R398/Price.md) derives an optimal internal clock from a persistent change under a specified cost. | Produce the calibration and a common time standard from the same law. Show which dynamics remain distinguishable after the cost of doing so is included. |
| Why geometry and gravity? | [R390](Draft-R390/Permanent.md) infers distances in certain networks. [The earlier public review](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md) distinguishes conditional cones and gravitational balance. [R398](Draft-R398/Copies.md) relates reach to energy range and independent access. | Derive a common causal geometry, its dimensionality and its response to matter without assuming the desired stage or balance. |
| Which matter and constants? | [Shared measurements](Where-we-stand-R374.md) and [the classification of motion](Draft-R388/Motion.md) put restrictions on compatible descriptions. | Select the particle content, interactions and measured parameters. Extracting two-level systems from binary records does not identify an electron or determine its mass. |
| Why this cosmic history? | The programme separates possible evolution from the conditions under which observers could reconstruct it. | Supply cosmological initial conditions or a justified selection rule, evolve them and compare quantitative consequences with independent data. |
| Why life and memory? | [One record of the past](Draft-R392/History.md) can supply a shared calibration under restrictions. [Adaptation](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/adaptation) studies responses that depend on history. | [R398](Draft-R398/Repair.md) gives a case of indispensable recovery information. Explain how such systems form and sustain themselves with actual resource flows. |
| Why experience and emotional meaning? | The work identifies limits to storing and exchanging distinctions. [IDA](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/ida) distinguishes signals from subjective reports. | Explain how a physical self-model arises and what, if anything, connects these limits to felt experience. Memory capacity alone gives no such implication. |

## The next decisive comparison

The strongest link to pursue now is between access to a record and the geometry inferred by its readers. The propagation bounds supply the transition count. What can observers learn about that count if all they have are their own contacts and return statistics? A return probability can vanish because a path is absent or because amplitudes cancel. Distinguishing those causes is necessary before using the inferred graph as physical geometry. Two independently moving readers would then have to infer compatible distances from the same dynamics, with their own clocks and finite precision included.

For the observer branch, the clearest test is to begin with a naturally occurring error and an independently specified recovery target. Compare retaining, replacing and withholding a candidate record while holding the available resources and initial preparation as constant as the task permits. The examples show what that logic means in finite quantum mechanics. Their existence cannot by itself establish why life began or why it feels like anything to be a person.

## What was checked

The [research guide](Draft-R398/README.md) identifies the scope of all three Lean sources. The [replay report](R398-replay.txt) records 27 supporting statements compiled with warnings as errors and eight synthetic calculation logs. The energy, propagation, recovery and assembly theorems have written arguments. The formal work covers selected algebraic steps. Independent mathematical review and physical validation are outstanding.

The [public project](https://github.com/thantiklermcirony/bounded-observer) and [profile](https://github.com/thantiklermcirony) are current through R362. R363–R398 are local review drafts. [The earlier overview](Where-we-stand-R397.md) gives the route through the intervening studies. The programme remains open as a proposed physical unification.
