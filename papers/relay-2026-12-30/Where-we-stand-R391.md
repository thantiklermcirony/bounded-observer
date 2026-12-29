# Which parts of the world can an observer identify?

**Daniel John Murray · The Bounded Observer · Programme overview through R391 · 29 December 2026**

[Start here](Draft-R391/README.md) · [Main result](Draft-R391/Rigidity.md) · [Single-system construction](Draft-R391/Parts.md) · [Trial calculation](Draft-R391/trial.txt) · [Verification](R391-replay.txt) · [Prior overview](Where-we-stand-R390.md)

## The big question

We live inside the world we want to understand. Whatever its laws are, they must also make it possible for parts of that world to remember, to compare what happened, to discover when they are mistaken, and to build a better picture of the whole. The aim is one theory that accounts for both the world and the observers doing the accounting.

Consider a question a child could ask of a box with several buttons. **How many different things am I touching?** Even perfect agreement among observers can leave the answer open. A shared measuring device could be supplying the pattern they all see.

The previous [six-site calculation](Draft-R390/Six.md) found hidden links by comparing two copies at named endpoints. This time we start with a single device, a list of binary questions and a way to wait. No drawing of the inside is supplied. No qubits, physical distances or spatial coordinates are assigned to the buttons. We still assume a finite quantum description, a reproducible source, stable operations and a law for elapsed time.

## The strongest result

In the [first version](Draft-R391/Parts.md), ask A, then B, then A again. When an ideal measuring device works as assumed, the chance that the outer answers differ can identify groups of three questions acting like the three axes of a qubit. The motion supplies a second test. It can force different groups to agree on how to orient their complex numbers, up to a common reversal along each interacting component. The same calculation can expose a coupling to hidden hardware.

In the [stronger version](Draft-R391/Rigidity.md), the device can scramble hidden information after each answer. We require repeatability and a calibration state that every individual question leaves unchanged when its answer is ignored, including the hidden part. A test on the observed motion then forces the algebra of the visible measurements. A written argument covers generic independently variable local fields and interactions on **any finite connected graph**. We checked the small ranks the argument needs by exact computation.

Two limits sharpen that result. With a highly symmetric interaction the rank test can be inconclusive. And a device that resets three internal systems after each reading can imitate every observation of one moving qubit while its own three questions commute. The reset breaks the calibration condition. This tells us precisely why checking that an answer repeats does not suffice.

## What could be checked in a laboratory?

Choose randomly among three schedules. Measure X, wait, measure Z. Or measure Z, wait, measure Z. Or measure X followed immediately by Z. Multiply the two signs, reversing the score on the last schedule. With the specified source condition and repeatability, two commuting initial probes cannot produce more than two thirds positive scores in expectation. A particular ideal rotation predicts about 73.57%.

For 1,200 independent fresh trials, [flag incompatibility at 841 positives](Draft-R391/trial.py). The false-flag probability is below 0.623% and the miss probability for that ideal rotation is below 0.308%. The device and source assumptions would have to be defended in the experiment. A positive result would test a claim about the two probes. Ordinary quantum mechanics also predicts it.

## What else has become connected?

| Question | Answer available under stated assumptions |
|---|---|
| Can a clock miss all the motion? | [Yes.](Draft-R391/Window.md) Every whole tick can look still while every half tick reverses a reading. Two distributions of waits in one interval can recover the motion of a closed model, with a separate check for hidden drift. |
| Can equilibrium reveal what the motion cannot? | [Three distinct energy levels](Draft-R391/Sectors.md) in one component can identify the temperature scale and reveal a mixture of orientations if the entire source is completely passive. Two levels can fail. A [local alternative](Draft-R391/Heat.md) can orient one bond under a weaker preparation assumption with two copies. |
| Can the observations count the copies? | [Exchange records](Draft-R391/Exchange.md) can demand substantial memory. Three levels can imitate all exchanges of three maximally mixed qubits when the starting state is unrestricted. A stronger preparation condition and an extra slot can force a tensor representation. |
| Can we tell if the reader carried the interaction? | With [four independent copies](Draft-R391/Bypass.md) and separate routing of specimens and sockets, three contrasts isolate a pure specimen term. A common control shared across copies can defeat the inference. |

## Where the whole programme stands

The [founding law](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/THE_ONE_LAW.md) starts with comparisons of possible journeys, their composition and reversal, and positivity across copies. Under its stated assumptions the formal work relates the comparison data to finite matrix realizations. This gives mathematical structure to the words “go out, come back and compare”. A common matrix description leaves many physical rules of change available. Each row below separates the relevant mathematical result from the further step needed for a unified physical account.

| Part of the world | Strongest relevant foothold | Missing step |
|---|---|---|
| Quantum structure | The [representation theorem](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal/README.md) characterizes finite matrix realizations of return data under explicit assumptions. The [interference bound](Draft-R380/Frame.lean) makes that structure testable with given controls. | The [fixed generator result](Draft-R389/Motion.md) leaves the available states and the actual interactions to be explained. [R387](Draft-R387/Order.md) derives the rules of a particular clock from two additional demands on observations. Explain the origin of those demands and of the marks themselves. |
| Observers, instruments and shared facts | [Calibration](Where-we-stand-R368.md), [the measured boundary](Where-we-stand-R370.md) and [records that force an explanation](Where-we-stand-R375.md) distinguish what a bounded observer can recover from what remains hidden. | [R391](Draft-R391/Rigidity.md) can identify parts on a single system with a trusted calibration condition. [R390](Draft-R390/Inside.md) provides a finite reader given access. Derive the supply of copies and preparation of reusable instruments. |
| Time, information and thermodynamics | [Event clocks](Where-we-stand-R376.md), [prediction](Where-we-stand-R377.md) and [memory disturbance](Draft-R378/Quantum.md) quantify the benefit of memory and the cost of reliable reuse. | Explain why the [replay assumptions](Draft-R389/Time.md) should hold for physical instruments and derive preparation, operation, correction and restoration in a common dynamics. The [R380 reader](Draft-R380/Reader.md) counts its initialized memory. [Conserved marks](Draft-R388/Bank.md) impose a cost in one hardware model. Derive a general supply and cost of reliable records. |
| Space, gravity and horizons | [Distance](Where-we-stand-R365.md) and [clocks responding to a source](Where-we-stand-R371.md) locate missing physical information. The [R382 bound](Draft-R382/Onset.md) and [R383 fast model](Draft-R383/Waves.md) separate mechanisms with similar spatial patterns. | Explain why a [recovered interaction graph](Draft-R390/Permanent.md) should admit a shared causal geometry and how that geometry responds to matter. [Distinct interaction graphs](Draft-R387/Boundary.md) can survive even perfect recovery of the clock order. The continuum cone argument and the balance premise in the gravity work remain conditional. |
| Matter, interactions and constants | [Matter as a reference](Where-we-stand-R373.md) and [shared particle experiments](Where-we-stand-R374.md) show why comparing across systems can reveal dynamics hidden within each. | [Shared motions](Draft-R388/Motion.md) are now classifiable for specified families. Select the actual particle spectrum, interactions and parameter values by the same law. |
| Cosmology | The [programme map](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md) records conditional geometric results and counterexamples. | Reconstruct a quantitative cosmic history, account for the initial conditions required by the observer models and check predictions against independent measurements. |
| Life and adaptation | [Adaptive records](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/adaptation) give examples in which history changes response. | Demonstrate when the content of a record is necessary for the carrier's persistence at matched resources, then explain its origin. |
| Experience, language and other people | A person can retain a compressed account of past events, model alternatives and exchange evidence. [IDA](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/ida) distinguishes reports from physiological signals. | Explain the origin of a self-model, emotion and subjective experience. Quantum fidelity makes no claim about consciousness. |

## How close is the theory?

There is a precise distinction between recognizing a law and explaining why that law exists. Take two spins with the candidate interactions XX + 2YY + 3ZZ and the local fields in the [rank calculation](Draft-R391/Rigidity.md). The same rank remains full under sufficiently small coefficient changes because a nonzero determinant stays nonzero nearby. Vary just the strength of XX. Relative to the unchanged YY term, this produces physically different models. Their short-time responses to a local Z question differ. Each allows an observer to recognize its own motion by the same procedure.

**That is a concrete family of alternatives to uniqueness.** Finding the right Hamiltonian from a record is a substantial inverse problem. Giving many different worlds the ability to discover their own Hamiltonian leaves the selection of our world unsolved. No honest percentage or number of remaining proofs follows from the number of studies.

The highest-value next step is to make the origin of calibration a consequence of the same physical process that supplies the observations. The [finite reader](Draft-R390/Inside.md) puts a clock, control and memory under one motion. Can a reader powered and reset within that process meet the state condition above? Can a rival that cheats with hidden resets be excluded using an independently measured cost, or can both devices work at the same cost? A negative answer would be valuable. It would show what additional input an observer must obtain before claiming to have identified a physical part.

A complete programme would also have to take the recovered interactions to geometry and gravity, select the particles and constants, explain the history that makes stable records and life possible, and establish what can be said about experience. Formal verification of a model is only one of those requirements.

## Evidence and version

[Verification](R391-replay.txt) covers eight calculation logs and nine named Lean statements. The [guide](Draft-R391/README.md) distinguishes these from written proofs. The new network induction and thermal interpretation require outside scrutiny. The numerical examples are synthetic. No physical observations or external peer review of these results are claimed.

[Public research edition](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md) · [Public profile](https://github.com/thantiklermcirony/thantiklermcirony/tree/06327e82a08b22030f38f0e1080e2b44f0dc7093). These cover R362. R363 to R391 are local research drafts. Extract the whole review copy to preserve the links.
