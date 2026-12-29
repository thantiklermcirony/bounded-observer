# What can we discover about a world from inside it?

**Daniel John Murray · Bounded Observer · Programme review through R396 · 29 December 2026**

[Start with the experiment](Draft-R396/Fringes.md) · [Strongest reconstruction](Draft-R396/Reachable.md) · [The memory result](Draft-R396/Return.md) · [Study guide and proof scope](Draft-R396/README.md) · [Replay](R396-replay.txt) · [Previous review](Where-we-stand-R395.md) · [Public edition through R362](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md)

## The question that holds this project together

Can one account of the world explain both the things we measure and the observers who learn to measure them? A clock must tick under the same physics as its owner. A memory needs a physical carrier. To find out whether two accounts agree, someone must be able to bring the relevant records together. Every scientific picture of a world has to be made by some part of that world.

The programme tries to work backwards from those facts. Begin with operations, comparisons and records. Ask which structures any adequate description of those records must have. Count the extra assumptions each time the argument moves from a descriptive language to a physical law. Its long-term goal is a theory of everything, including the conditions that let people model their surroundings and themselves.

R396 changes what we know about one central question. **How could an observer establish which things in a quantum description are actually distinct parts?** This is an advance in reconstructing a world from within an assumed finite quantum model. The task of explaining why our universe supplies that model, these experiments and their particular outcomes remains open.

## The experiment in everyday terms

Imagine two buttons on a sealed instrument. Pressing either one changes an answer. Pressing them together makes the answer trace out a very particular pattern in time. One explanation is that the buttons turn the same thing in two incompatible ways. Another is that two separate mechanisms each carry a piece of the response.

It is tempting to record the pattern more accurately. In the example in [Fringes, section 5](Draft-R396/Fringes.md), the two explanations give exactly the same curve at every time. Better timing of that same observation could never decide between them.

Instead, ask the second question halfway through the first answer's round trip, and let the device finish. Discard the answer to the second question. In the example with initially compatible questions, the separate mechanisms still return the first answer with certainty. With the shared quantum degree of freedom, the first answer now agrees with its earlier value only half the time. The timing of an intervention has revealed a difference that the uninterrupted records concealed.

| Mechanism with the same uninterrupted curves | Agreement after inserting the second read | Change in sign correlation |
|---|---:|---:|
| Two independent motions in the example | 100% | 0 |
| Equal tracial mixture of the examples | 75% | 1/2 |
| Two incompatible rotations of one visible quantum bit, with commuting readouts | 50% | 1 |

The table describes synthetic examples under ideal conditions. If the questions themselves are incompatible the direction of the effect can reverse. The baseline comparison accounts for that. After the stated preliminary tests, the absolute change measures one quarter of the squared norm of the difference between the two orders of the visible generators. For an arbitrary state the norm carries the state weight at the midpoint. This is a physical question about interventions. A conscious witness is unnecessary.

## What is forced, and at what cost?

There are several results here because it matters which resources an observer has.

| Resource | What the argument gives | What can still go wrong |
|---|---|---|
| One waiting time, a strength calibration and a table of flips and returns | [A dimension and algebra rule](Draft-R396/Controls.md) for any graph of tested pairs | Running all controls three times as fast can imitate the table if the calibration is dropped. |
| Two exact timing intervals, a maximally mixed start and an intermediate measurement | [Identification of the visible controls](Draft-R396/Fringes.md) without a bound on their strength | Arbitrarily fast alternatives can come close to a fixed finite menu at finite precision. |
| Choice of the first and second read times | [Recurrences from delayed questions](Draft-R396/Delays.md) for an unknown initial state of full support | A seven-dimensional example in [the checks](Draft-R396/delays.txt) can imitate the single-frequency tables if the preparation changes with the delay. |
| A randomly chosen sequence made from the very same operations | [Identification on the reachable space](Draft-R396/Reachable.md) even when starting in a single pure state | The exact conclusion may depend on very rare sequences. |
| A calibrated continuous random clock | [Control of the weight at incorrect frequencies](Draft-R396/RandomTimes.md) and a finite test for specified fast alternatives | A small amount of weight can still sit at very high energy. Digitizing the timing distribution changes the guarantee. |

For a pattern of $n$ disjoint linked pairs on $2n$ labels, the strongest exact result gives $n$ quantum bits, possibly carried on a larger system. For another graph the answer can differ. Its binary adjacency matrix has an even rank $2r$. With $m$ labels the accessible dimension must be a multiple of $2^{m-r}$. Four controls with no links require at least sixteen dimensions. Joining them into two disjoint pairs reduces this to four. The mathematics explains which degrees of freedom can be shared under the tested constraints. It does not select the graph of nature.

The control algebra is extracted inside finite quantum mechanics. Even in the simplest case, the device may contain other degrees of freedom that commute with the questions and visible controls. Attributing their individual motions to the observer's observations would add claims that the evidence could never distinguish. Nothing in the calculation turns the number of controls into the dimension of space.

## Why this matters for a bounded observer

A distinction may be unreachable. It may instead be reachable after a sequence the observer is overwhelmingly unlikely to attempt. These situations are logically different. In a 24-state [calculation](Draft-R396/reachable.txt), the last state first acquired weight after 23 steps. Under a schedule averaging just one preliminary step its weight was about $1.44\times10^{-29}$. In a separate construction in [Reachable, section 3](Draft-R396/Reachable.md), each additional hidden step doubles a lower bound on the number of trials for a particular randomized test. A different sequence of operations could change that cost.

The point carries across the programme. Reliable measurements can be quite correct while leaving two different accounts of the world equally viable. The first useful question is which new action would force the accounts to disagree. In this case there is an exact answer. Ask a question halfway through a return. The next question is whether the same world can supply anyone with the means to do it.

## What happens when the source is gone?

R394 and R395 asked a complementary question. What can a person establish if all that remains of the event is a memory? The model gives each source clock a single reader bit and limits both the strength of contact and the time available. R395 still used an additional contact to observe a source that already had one. [R396 removes that contact](Draft-R396/Return.md). Each reader touches only its own clock. The observer inspects just one reader at the end.

Averaged over a published distribution of trials, the intended law gives the smallest probability that a marked reader retains its initial orientation. At finite size, equality determines the source Hamiltonian up to an arbitrary energy origin. This is an identification theorem for a specified reference law and a specified apparatus. A single probability is a property of the distribution of many possible launches. One launch yields only a bit.

There is also a sharp quantitative limit when the number of clocks grows. In one example with unit field, thermal reader polarization and exposure 0.5 per clock, a source with the intended law costs about 0.43378 nats per clock in excess free energy in thermal units. At vanishing discrepancy in the large-system limit, the best cost guarantee drops to about 0.23736. There are alternative laws that differ extensively at extreme configurations while the difference in their observed probabilities is exponentially small. Exact identification at each finite size and persistent uncertainty at attainable precision can coexist.

Even the number of experiments an observer could choose matters. For that example the [schedule calculation](Draft-R396/schedule.txt) gives a threshold of 0.05761349 for the natural log of the number of elementary settings divided by the number of clocks. Using every subset of the optimal size would require about 0.683025. The full leading guarantee needs only the smaller exponential rate. Under [one-bit inspection](Draft-R396/ScheduleReturn.md), a linear number of settings gives a weaker positive guarantee, about 0.19678 in the example. With fewer than linearly many settings in the asymptotic sense, the guarantee per clock is zero. The number of available settings, the trials needed to estimate a probability and the work required to build the instrument are different resources.

The [clock comparison](Draft-R396/Agreement.md), [two fields](Draft-R396/Fields.md) and [three-setting challenge](Draft-R396/SpeedTest.md) ask how a common law can be inferred or challenged. They use different controls. It would be a mistake to concatenate them with the binary reconstruction as though every required measurement, interaction and counterterm had already been built from the same apparatus.

## Where the whole programme stands

| Question | Ground gained | Decisive missing step |
|---|---|---|
| Why quantum descriptions? | The [finite representation work](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal/README.md) characterizes return data under stated composition, positivity and finiteness conditions. [Rigidity](Draft-R391/Rigidity.md) and [Infer](Draft-R393/Infer.md) ask how separate quantum parts become identifiable. | [R396](Draft-R396/Reachable.md) recovers factors for a specified pattern of records. Explain the physical origin of that pattern and of the allowed operations. |
| Why a common time and motion? | [Time](Draft-R389/Time.md) gives a coordinate under replay conditions. [Network](Draft-R392/Network.md) derives a candidate interaction under a minimum-cost condition. [Pairs](Draft-R394/Pairs.md) constrains alternatives by timed tests. | Produce the calibration and a common time standard from the same law. Show which dynamics remain distinguishable after the cost of doing so is included. |
| Why geometry and gravity? | [R390](Draft-R390/Permanent.md) infers distances in certain networks. [The earlier public review](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md) distinguishes conditional cones and gravitational balance. [Spread](Draft-R394/Spread.md) relates graph access to what can be established. | Derive a common causal geometry, its dimensionality and its response to matter without assuming the desired stage or balance. |
| Which matter and constants? | [Shared measurements](Where-we-stand-R374.md) and [the classification of motion](Draft-R388/Motion.md) put restrictions on compatible descriptions. | Select the particle content, interactions and measured parameters. Extracting two-level systems from binary records does not identify an electron or determine its mass. |
| Why this cosmic history? | The programme separates possible evolution from the conditions under which observers could reconstruct it. | Supply cosmological initial conditions or a justified selection rule, evolve them and compare quantitative consequences with independent data. |
| Why life and memory? | [One record of the past](Draft-R392/History.md) can supply a shared calibration under restrictions. [Adaptation](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/adaptation) studies responses that depend on history. | Show when maintaining a record is necessary for its physical carrier to persist, controlling for resources. Explain the emergence of such systems. |
| Why experience and emotional meaning? | The work identifies limits to storing and exchanging distinctions. [IDA](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/ida) distinguishes signals from subjective reports. | Explain how a physical self-model arises and what, if anything, connects these limits to felt experience. Memory capacity alone gives no such implication. |

## Which assumptions still carry the greatest weight?

The public [founding argument](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/THE_ONE_LAW.md) starts with more than the statement that observers have limits. It has a rule for joining and reversing trips, an identity, complex return weights and explicit consistency conditions. R396 additionally supplies finite complex matrices, a time parameter, unitary evolution, addition of static controls, a specified measurement instrument and repeated launches. The reconstruction has removed a prior choice of sites and dimension for the named scenario. It leaves the experimental capabilities to be explained.

The use of an inner product for distances between operators is not the assumption that everyday space is Euclidean. The former follows from the chosen representation and lets us calculate differences in records. The latter concerns the physical geometry of rods, signals and trajectories. Nothing here refutes Euclidean measurement where it works. What would be unjustified is to infer a global physical geometry from a coordinate system used to keep track of the answers.

## The next decisive test

Give the clock, setting selector, measured device and memory just one time-independent law, with no externally supplied sequence of launches. Can the clock set the delays, can the memory retain both answers, and can the observer check the comparison without an outside scheduler? Count the time, preparation, energy and capacity used. Require the same construction to handle the independent-mechanism rival, the fast alternative and the hidden path. Demonstrate an advantage using attainable records, or prove a lower bound on the resource that prevents it.

The answer matters even if the ultimate theory takes a different form. A theory that reconstructs an instrument's components from ideal data has explained part of how we know. A theory that also explains why such instruments and the people who use them arise under the same laws would address the larger human question.

## Evidence and public status

[The new replay](R396-replay.txt) checks 14 synthetic calculation logs and 88 named supporting Lean results in six files. [The guide](Draft-R396/README.md) states the boundaries of each proof. The graph check enumerates all 1,099 labelled graphs with one through five controls. The general theorems remain written arguments subject to independent review. No physical data or external scientific confirmation are claimed. A numerical completion percentage for a theory of everything would have no defensible denominator.

The [public research repository](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe) and [profile](https://github.com/thantiklermcirony/thantiklermcirony/tree/06327e82a08b22030f38f0e1080e2b44f0dc7093) cover R362. R363 through R396 are local review drafts. [R389](Where-we-stand-R389.md) records earlier dependencies and [R395](Where-we-stand-R395.md) gives the previous state of the memory experiment. Extract the local review archive before following its relative links.
