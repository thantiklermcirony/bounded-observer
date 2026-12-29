# How would we know when we understand the world?

**Daniel John Murray · Bounded Observer programme through R408 · 30 December 2026 · Local research edition**

[Try the two devices](Draft-R408/index.html) · [Read the short paper](Draft-R407/Snapshots.pdf) · [Check the new proofs](Draft-R408/README.md) · [Replay](R408-replay.txt) · [R407 overview](Where-we-stand-R407.md) · [Public programme through R362](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md)

## The question that holds the programme together

Suppose we eventually write down one set of laws for the whole universe. Those laws must also explain how a small part of the universe can build a clock, keep a memory, perform an experiment and work out something true about the whole. We are that small part. The goal is to explain both the world and our ability to learn about it with the same physical assumptions.

The most useful new result concerns a danger in deciding that the job is finished. **Every limited account can be accurate, and still no single account of the same kind can explain all of them together.** That statement now has explicit quantum devices, inequalities, counterexamples and experimental decision rules. It applies to a defined class of explanations. In this example ordinary quantum mechanics accounts for everything the devices do.

## A discovery you can try on a screen

Open the [interactive comparison](Draft-R408/index.html). Two sealed devices accept a qubit. Each can be restarted so that an observer can choose when to read it. Give the devices any input, even half of an entangled pair. At the four scheduled instants, 57, 58, 59 and 60, they agree exactly on every possible output measurement. The numbers are times in units of π/60 for this theoretical model.

Choose **57⅓**. Device B always gives back zero. The visible qubit carries no information about what you put into it. Choose **57⅔**. The device gives back the original state, including its entanglement with a partner the observer kept outside. For this Bell-pair comparison, the models predict about **26.12%** for device A and **100%** for B. These are probabilities computed from their different Hamiltonians. They have not been measured in a laboratory.

How could a box whose output was completely fixed subsequently restore an unknown input? It could retain a quantum memory elsewhere in the device. A notebook filled with the results of ordinary measurements could not do that perfectly. Once the visible system is fully reset, a notebook can only tell the device what to prepare. Preparing from that classical information cannot restore entanglement with the outside partner.

Now return to the four scheduled times. Every choice of three has a working explanation in which the visible qubit travels forward and the box keeps only classical notes. That is true even if one repeats the experiment until all the channel probabilities are known exactly. **All four together rule out every common explanation of that kind.** No contradiction remains once the hidden memory is allowed to be quantum. What fails is the inference from separate explanations to one common explanation.

## Four different questions, with different answers

| Question | Answer and scope |
| --- | --- |
| Could this happen only at three or four times? | [R407](Draft-R407/Hierarchy.md) constructs it at every finite order from three upward. For any chosen order there is a device with that property. The simulator can keep as many ordinary labels as it likes. |
| Can a closed finite device conceal this from all pairs forever? | [No, under a fixed Hamiltonian](Draft-R407/Recurrence.md). An eventual return close to identity makes a two-time test sufficient. A continuous spectrum or a dissipative reservoir changes what is possible. |
| If we know four channels approximately, can we certify the existence of the shorter explanations too? | [Yes on an explicit open region](Draft-R408/Reserve.md). In the new four-time design, an error up to 0.009 in each signed Pauli mean is small enough. A deliberately random part of the output allows exact classical simulations for every shorter choice even after these errors. |
| Can exact measurements at any finite set of times settle the intervening motion? | [No without further physical information](Draft-R408/Interval.md). Even a finite closed system can hide an incompatible pair between any finite list of readings. A separately established spectral-width bound makes a positive result possible. |

The last result is particularly relevant for an observer inside the world. A device can be finite without its fastest hidden motion being bounded by anything the reader has measured. A finite list of observations does not automatically provide its own guarantee of completeness. The reader needs independent access to a physical constraint on the device. Explaining how that constraint could itself be learned is now part of the programme.

## What changed in the experiment

The methods below are proposals for a laboratory. Each makes a different demand. The launch counts are sufficient designs with different assumptions and statistical guarantees. They are not estimates of the minimum number required.

| Design | What a successful result would certify | Planned independent launches |
| --- | --- | ---: |
| [R407 binary score](Draft-R407/Design.md) | Exclude one common classical memory for four specified channels. Shorter simulations follow from the proposed model. | 80,000 |
| [R408 four-time tomography](Draft-R408/Sampling.md) | Exclude the common tree and certify that each shorter choice drawn from those four really has a classical simulation. | 13,104,000 |
| [R408 interval test](Draft-R408/Interval.md) | Exclude the four-time tree and certify every triple across the specified interval with a separately established spectral-width limit. | 288,000,000 |

The second and third rows use orthogonal axes and deliberate noise. They have a different target from the first. The last row uses 16 actual sampling times. The intervening calculations bound entire curves. All plans require trusted preparation, reliable readout, independent launches, no leakage of the intended setting to the dynamics and quantified calibration error. Their substantial cost is important. No apparatus or existing data have yet been shown to satisfy the plans.

## The path from the founding rule

[The founding representation theorem](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal) identifies return data obeying the specified rules with finite matrix realizations. It is a result about a mathematical representation. The question for a theory of everything is why the actual physical systems, interactions, states and observers in that representation are the ones we encounter.

* [R402](Draft-R402/README.md) asks when two clocks are forced to agree. [R403](Draft-R403/README.md) shows how choosing to leave a clock unread can preserve a more revealing future comparison.
* [R404](Draft-R404/README.md) and [R405](Draft-R405/README.md) distinguish a memory connection from independent repetitions and deduce a delayed return at minimum memory. A larger device can give the same early result and a different later one.
* [R406](Draft-R406/README.md) follows the energy, supply of fresh inputs and retained partners. A register can look unchanged after using up its original correlations with what comes next. Four coherent comparisons under a stationary preparation can also identify the occupied interaction up to a spectator.
* [R407](Draft-R407/README.md) removes intermediate interventions and asks which descriptions survive when the reader can only choose when to look. [R408](Draft-R408/README.md) turns this into a two-sided test with explicit error tolerance and shows how an unmeasured motion could defeat a wider claim.

These studies constrain different ways of learning from the same world. They also expose a recurring dependency. The choices the observer can make, the time resolution, the source of the next input and the system retained from the last one have to be supplied by real physical processes. The mathematical conditions do not, on their own, select one universal dynamics.

## Where a single theory still has to earn its conclusions

| Discipline | What the programme has in hand | The outstanding physical question |
| --- | --- | --- |
| Quantum theory and record keeping | The representation result, [clock constructions](Draft-R407/Clock.md), [resource costs](Draft-R407/Costs.md) and contrasting data models | What selects the elementary systems, state, allowed couplings and measurements? Can a reader certify the clock bound using those same resources? |
| Matter, fields and interactions | [Motion](Draft-R388/Motion.md), [charge](Draft-R404/Charge.md) and [shared wave responses](Draft-R405/Ports.md) in restricted settings | What selects the observed particles, their interactions and numerical scales, with a controlled passage to measured physics? |
| Spacetime and gravity | [Local reconstruction](Draft-R390/Permanent.md), [transport constraints](Draft-R404/Transport.md), [conditional balance](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/clock-control-2026-12-20/BALANCE.md) and a [published correction](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/clock-control-2026-12-20/AreaNotice.md) | Why do different clocks and forms of matter share one geometry? What fixes the dimension, the causal structure and the nonlinear response to energy? |
| Cosmology | Finite records can fail to identify global histories. R408 makes one analogous failure explicit in a laboratory model. | What dynamics and boundary conditions account for astronomical observations and tell us which rival histories are distinguishable? |
| Life, adaptation and thermodynamics | [Repair](Draft-R398/Repair.md), [preparation costs](Draft-R400/Main.md) and [use of correlations](Draft-R406/Loans.md) | When do physical systems arise that maintain and correct their own records? A task that requires memory leaves their origin open. |
| Human experience | Operational distinctions between available information, action and report, including the [IDA branch](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/ida) | Why is anything felt? There is no deduction here of subjective experience, emotional meaning or a treatment. |

The Euclidean geometry of the measurement axes in these calculations belongs to the qubit representation. It tells us nothing by itself about the geometry of space. What we have removed in the example is a specific unjustified inference about the existence of a common classical account. A larger programme must identify each proposed assumption just as precisely and show what changes when it is removed.

## What nature has checked

The [public evidence review](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md#where-measurements-have-already-pushed-back) retains earlier comparisons with measured data and interpretations that failed. [Beyer and colleagues](https://arxiv.org/pdf/2611.17268#page=5) report a related three-time effect. Their experiment is separate from these higher-order proposals. The [literature comparison](Draft-R407/Context.md) also credits the existing qubit measurement and recovery results. No independent priority, referee or laboratory claim is made for our new work.

Across [R406](R406-replay.txt), [R407](R407-replay.txt) and [R408](R408-replay.txt), 22 calculation transcripts and 29 supporting Lean statements reproduce. The larger operator and physical arguments are written proofs. All new numerical examples are synthetic. A complete mathematical reconstruction of the laws of nature would require much more than those individual checks.

## The next decisive problem

A bound on all energies of a hidden device can be difficult to establish from inside it. Could we replace that strong premise by an independently measurable limit on the energy actually occupied in a launch, including the clock, preparation and reference? Can the reader establish such a limit without already assuming the law of motion being tested? That question joins the resource work to the physical meaning of observation. A counterexample would tell us which kind of external assumption cannot be avoided.

The [project](https://github.com/thantiklermcirony/bounded-observer) and [profile](https://github.com/thantiklermcirony) currently carry the public edition through R362. Later results in this archive are local drafts. The number of studies gives no meaningful percentage of the distance to a theory of everything.
