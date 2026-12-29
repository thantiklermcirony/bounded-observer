# What does an observer's record tell us about the world?

**Daniel John Murray · Bounded Observer programme through R397 · 30 December 2026 · Local review**

[The R397 study](Draft-R397/README.md) · [Reproduction report](R397-replay.txt) · [Previous overview](Where-we-stand-R396.md) · [Public programme through R362](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md)

## What is being explained?

Can a piece of the world with a limited memory infer the laws of the world that made it? An observer has to pay for a clock, make a mark, keep it long enough to compare it with another mark and sometimes change the very thing being measured. Those costs and disturbances have to be possible within the theory.

The aim remains one defensible framework that explains microscopic dynamics, matter, spacetime, gravity, cosmic history and how observers like ourselves arise within it. The strongest new result concerns the inverse problem. Under specific conditions we can work backwards from changes in records to possible generators, their sizes and their energies. The forward question remains. Why would a world containing observers produce those conditions?

## The experiment in everyday terms

Imagine a sealed box with three lamps. Look at all three together, wait half a period and look again. Two different boxes give the same probabilities when you count changes for individual lamps and pairs, even if you vary the delay. Each lamp changes half the time at the chosen delay. Each pair changes together three times in sixteen on average.

Now count how many changed in the same interval. For the ideal boxes in [the calculation](Draft-R397/Changes.md) the predictions are exact.

| Outcome after half a period | Positive cycle | Negative cycle |
|---|---:|---:|
| None change | 1/16 | 0 |
| Exactly one changes | 6/16 | 9/16 |
| Exactly two change | 9/16 | 6/16 |
| All three change | 0 | 1/16 |
| Irreducible dimension in the model | 16 | 32 |
| Numbers of states at successive energy levels | 4, 8, 4 | 4, 12, 12, 4 |

The zeroes are particularly useful. If one sees all three change in an ideal trial the positive candidate is excluded. Seeing none change excludes the negative one. With equal prior probabilities and the stated fixed-block trial law, waiting for either conclusive event and guessing if it has not happened after 96 intervals gives error about 0.001019. A missed flash, a different preparation, hidden switching between blocks or an inaccurate clock can change this calculation. An ordinary box of lamps or a software simulation could be programmed to print the same frequencies.

The surprising part is how the predictions are linked. The same sign around the triangle that determines whether three changes are possible also fixes the number of energy levels under the assumptions. A second instrument can read the difference with just one long contact, without ever seeing the three changes. [Loop](Draft-R397/Loop.md) shows the construction and its failures at short duration. Three observations of one model should count as one connected calculation when weighing the evidence.

## What had to be put in

1. The device obeys finite complex quantum mechanics. The work on [finite return records](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal/README.md) explains a route to this description with precise hypotheses. Here the quantum description is a starting point. Identifying all the required physical interventions from that earlier characterization is still work to do.
2. There is a common time coordinate, one fixed generator, repeatable binary Lüders measurements and a preparation or continuing history that supports the inferences. Each of these can fail. Repeated answers alone cannot establish the readout rule against arbitrary hidden apparatus.
3. The triangle example has a specific return curve with one common nonzero frequency and equal stationary and oscillating weights. The [input tests](Draft-R397/Pair.md) include self-interruption and two joint delays that rule out a direct double reversal. Physical boundedness by itself supplies none of their numerical values.
4. One irreducible block means one part of the system that cannot be split further while preserving the questions and dynamics. A mixture of parts can defeat an inference about a single block. For instance, three pair responses each equal to one third cannot coexist in one such block. They are possible as averages of three different blocks.

The starting point requires no spatial coordinates, site labels for microscopic constituents, upper energy limit or known Hilbert space dimension. Inner products enter the proof through the positivity of operator squares. These inner products describe relations among questions. Inferring that the room has a particular spatial metric from them would insert an extra physical identification.

## The strongest advance since the public release

[The general decision argument](Draft-R397/Order.md) goes further than the lamps example. It drops the specified frequency, its weight, the ban on simultaneous direct changes and the need to specify the size of the system. It asks a more useful question. **Can the observer tell, from forward measurements, whether the observed questions admit a particular simple law of motion?**

The answer on paper is yes for a finite complex quantum device with one fixed Hamiltonian, simultaneous compatible questions, repeatable binary Lüders reads, a clock and an exact supply of probabilities starting from the maximally mixed state. A law here means that within each inseparable part, the questions can be represented by rotating vectors using anticommuting matrices. Pairs of these matrices generate the motion. Physicists call this a quadratic Majorana representation. It is a mathematical form shared by a class of systems. Identifying the actual elementary particles of our universe is a further problem.

The route to it is short enough to describe.

1. Compare each question with itself on two grids of delays. From the correlations, infer how many independent versions of the moving question have been encountered. Once an entire additional layer on both grids adds no independent direction, there can be no more. This works because two incommensurate time steps explore a dense set of delays and the device has finite dimension.
2. Test triples of those questions at different times. For each triple a squared error can be calculated from means of products of at most six binary answers. An exact zero is meaningful because the reference state sees every direction in the device. The [calculation](Draft-R397/order.txt) deliberately includes a failure which simpler checks miss.
3. Some of the algebra asks for times in the wrong order. Expand each earlier question in a later set of measured questions spanning the same space. The signs of coefficients belong in the analysis of many experiments. Every physical reading is taken in chronological order.
4. [The reconstruction](Draft-R397/Spectrum.md) shows what a pass means. The motion of the questions has a real matrix of overlaps as a function of time. The frequencies and independent directions in that matrix constrain the smallest irreducible system, the rotations in its generator and the multiplicities of its energies. The observer can recover that matrix up to conventions for the signs, on a fixed block, by deciding which intermediate measurements to include.

Six is a bound on the length of each record needed for the decision. It says nothing about how many different settings or repetitions are required. Our [small numerical example](Draft-R397/order.py) uses 1,800 ordered product means just to check one identity after calibration. The exact rank and equality decisions have no uniform precision guarantee here. The longer experiments needed to reconstruct signs around large cycles are separate from the decision.

### A way to make the answer come out wrong

A useful explanation should tell us when to abandon it. Ask the same question three times at equal intervals, discard the middle answer and compare the outside answers. In the reconstructed class the probability that the outside answers agree is at least one half, even for a mixture of blocks. The intervening measurement matters.

The [counterexamples](Draft-R397/Tones.md) are small. One six-dimensional system predicts agreement only one quarter of the time. A coupled four-dimensional system predicts that the outside answers **never agree** at the specified delay. Both obey finite quantum mechanics. Both are incompatible with the proposed simpler representation for their questions. This refutes any claim that the form follows automatically from being a bounded quantum system. It gives a concrete reason to study which additional conditions can arise physically.

### A way to see what a complete record misses

Take two other systems whose complete records of changes have identical probability laws at every delay. The second reverses the first motion. Reading everything together at each step removes information needed to tell them apart. Now ask the first question at both ends. Optionally ask the second and third questions in between. Compare four schedules with neither, one or both of these interruptions. A particular difference between the four outer correlations is **+1/8 in one direction and −1/8 in the other**. The [simulation](Draft-R397/tones.txt) also gives a single schedule that separates their predicted means.

Changing the measurement changes the evolution of the measured state. The question of which world is compatible with an observation depends on what the observer actually did between the start and finish. That is a precise resolution of this example of apparently lost information. It says nothing about the physical origin of time's arrow or whether consciousness causes measurement.

## How the intervening studies fit together

[The public overview through R362](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md) records the earlier foundations and claims. The later studies concentrate on who can obtain the evidence, what it costs and which different mechanisms would look identical. [The R374 review](Where-we-stand-R374.md) and [R388 review](Where-we-stand-R388.md) mark intermediate stages. [R389](Draft-R389/Time.md) examines time, [R390](Draft-R390/Permanent.md) distance, and [R391](Draft-R391/Rigidity.md) conditions for identifying a joint system. [R392](Draft-R392/History.md) asks what can be learned from a single history. [R393](Draft-R393/Infer.md) and [R394](Draft-R394/Pairs.md) constrain how sources can be assembled and compared. [R395](Where-we-stand-R395.md) and [R396](Draft-R396/Return.md) follow a memory after the source is gone. [R396](Draft-R396/Reachable.md) also recovers part of the machinery behind timed controls. R397 moves to one fixed generator and asks what the observer can recover as it runs.

The hardware question remains real. [One continuing tape](Draft-R397/Tape.md) can replace repeated preparations for some limiting statements but may miss entire parts of a device. [A finite clock](Draft-R397/Clock.md) can implement a prescribed finite sequence under explicit bounds. [A constant weak contact](Draft-R397/Meter.md) can reveal a property of a particular two-question model without knowing its internal state. These results use different resources. Treating them as one autonomous experiment would require proving that the same resources can coexist with the source and its dynamics.

## Where the whole programme stands

| Question | Ground gained | Decisive missing step |
|---|---|---|
| Why quantum descriptions? | The [finite representation work](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal/README.md) characterizes return data under stated composition, positivity and finiteness conditions. [Rigidity](Draft-R391/Rigidity.md) and [Infer](Draft-R393/Infer.md) ask how separate quantum parts become identifiable. | [R397](Draft-R397/Order.md) recognizes a family of generators by ideal records. Explain the physical origin of that pattern and of the allowed operations. |
| Why a common time and motion? | [Time](Draft-R389/Time.md) gives a coordinate under replay conditions. [Network](Draft-R392/Network.md) derives a candidate interaction under a minimum-cost condition. [Pairs](Draft-R394/Pairs.md) constrains alternatives by timed tests. | Produce the calibration and a common time standard from the same law. Show which dynamics remain distinguishable after the cost of doing so is included. |
| Why geometry and gravity? | [R390](Draft-R390/Permanent.md) infers distances in certain networks. [The earlier public review](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md) distinguishes conditional cones and gravitational balance. [Spread](Draft-R394/Spread.md) relates graph access to what can be established. | Derive a common causal geometry, its dimensionality and its response to matter without assuming the desired stage or balance. |
| Which matter and constants? | [Shared measurements](Where-we-stand-R374.md) and [the classification of motion](Draft-R388/Motion.md) put restrictions on compatible descriptions. | Select the particle content, interactions and measured parameters. Extracting two-level systems from binary records does not identify an electron or determine its mass. |
| Why this cosmic history? | The programme separates possible evolution from the conditions under which observers could reconstruct it. | Supply cosmological initial conditions or a justified selection rule, evolve them and compare quantitative consequences with independent data. |
| Why life and memory? | [One record of the past](Draft-R392/History.md) can supply a shared calibration under restrictions. [Adaptation](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/adaptation) studies responses that depend on history. | Show when maintaining a record is necessary for its physical carrier to persist, controlling for resources. Explain the emergence of such systems. |
| Why experience and emotional meaning? | The work identifies limits to storing and exchanging distinctions. [IDA](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/ida) distinguishes signals from subjective reports. | Explain how a physical self-model arises and what, if anything, connects these limits to felt experience. Memory capacity alone gives no such implication. |

## What would move this from reconstruction towards a theory of nature?

**First, close the gap between exact and attainable records.** Find error bars for the triple tests that include the conditioning of the measured basis, clock accuracy, preparation drift and the number of trials. A credible finite result would give a lower bound on disagreement with the whole proposed class for some records, and predict unseen records to a stated accuracy for others. Near-zero spectral weights and arbitrarily high hidden frequencies can defeat unqualified conclusions from a finite grid.

**Second, distinguish the dynamics that the observer needs from those merely allowed.** The four-state failure already shows that finite quantum mechanics and commuting questions do not select the quadratic class. Ask whether an observer that can repeatedly build and calibrate its own records has to satisfy stronger conditions. Seek a competing observer that remains functional in a failing world at the same resource cost. A successful competitor would narrow the programme more than another fitted example.

**Third, reconnect this test to the world outside the model.** Identify an independently characterized apparatus, specify its timing, preparation, competing explanations and error thresholds before collecting data, then predict held-out measurements. For the gravity branch the corresponding task is to obtain the same causal geometry for matter, clocks and records, together with its response law. The present algebra does not achieve that. An experimental confirmation of one record law would still leave the broader physical selection problem open.

## What this means for us

The most direct lesson is practical. Two observers can record every change available to them and agree perfectly while a different, carefully placed question would separate their accounts. Before drawing a conclusion from agreement, find the interventions under which the rival descriptions disagree. This is a way of locating a limit on inference, including our own. The psychological meaning of a memory, a feeling of uncertainty and the experience of being the observer remain questions of their own.

## Evidence and public status

The [public research repository](https://github.com/thantiklermcirony/bounded-observer) and [profile](https://github.com/thantiklermcirony) were updated through R362. This local review contains subsequent work through R397. Its [study guide](Draft-R397/README.md) separates the machine-checked statements from the written arguments. [Replay report](R397-replay.txt) records 12 synthetic calculations and compilation of seven Lean sources with 151 named reports. These support algebraic steps. The general decision procedure, classification, identification from interrupted records, dimension results and error analyses require independent review. No new physical measurements were made here.

A complete unification still requires a justified chain joining these conditional branches and confronting physical observations. The work has made the candidate easier to interrogate. The fact that a proposed simplification can fail in a four-state universe is now part of the result.
