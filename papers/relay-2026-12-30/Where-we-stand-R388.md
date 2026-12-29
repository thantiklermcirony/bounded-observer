# Can the parts of a world discover how it moves?

**Daniel John Murray · Bounded Observer programme · Overview through R388 · 29 December 2026**

[Six studies](Draft-R388/README.md) · [The general result](Draft-R388/Motion.md) · [The simplest test](Draft-R388/Twins.md) · [Verification receipt](R388-replay.txt) · [Earlier overview](Where-we-stand-R387.md) · [Public checkpoint](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md)

## The question that connects the programme

A person trying to understand the universe has to use things that exist inside it. A clock has to move, an instrument must interact with what it measures, a memory has to change and someone has to be able to check the result. A theory of everything, as pursued here, would explain how those things are possible under the same law that governs the rest of the world.

**R388 gives a precise answer to a smaller question at the centre of that ambition.** Imagine finite quantum systems for which the only trusted comparisons are exchanges of corresponding parts. What could an observer learn about their internal structure and the rules of their motion?

Under explicit conditions the comparisons define the parts, reveal which groups interact and identify the law of motion up to a precisely described ambiguity. In some examples no ambiguity in the generator survives beyond the choice of local coordinate axes and the arbitrary zero of energy. These are statements about what an experiment could identify. They do not explain why nature chose the measured law.

## The experiment that changed the picture

In the [earlier example](Draft-R387/Boundary.md), one device has three switches arranged in a line. Another has an extra contact that closes a triangle. Ordinary readings of all three bits agree in the two devices, even with arbitrary starting words and repeated inspections. We previously separated them by manipulating a phase relative to a known axis.

Now put two blank copies of the same device together. Exchange their middle bits, wait and exchange them again. Ignore the entire second device at the end. At the specified times the chance that the first device reads 110 is **3 in 16 on the line and zero on the triangle**. Even certain errors in the exchange phases leave this answer unchanged.

The [permanent-link version](Draft-R388/Twins.md) requires no intervention between preparation and inspection. With the coupling and time chosen there, the chance of both devices returning to blank is **26.39% on the line and 68.25% on the triangle**. These are calculated probabilities with rational error bounds, awaiting an experiment. They concern a different readout from the first test.

There is a catch that matters to a theory of observers. We have to know what it means to exchange the middle parts of the two devices. If we change our model of the contact along with our model of the device, we can make the ambiguity return.

## How to define a part without a drawing of the inside

Imagine someone offers three operations, claiming each exchanges a different part between copies. The operations together exchange the entire system. Each can be reversed. Applied in different orders to two copies they behave perfectly. That can still be a false decomposition.

[The test with a third copy](Draft-R388/Parts.md) asks whether the supposed exchanges of **different** parts can use a shared copy without interfering. Under exact channel comparisons, both relevant placements of the exchanges and the full exchange requirement force a decomposition into genuine factors of the quantum system. Even the size of each factor can be recovered.

This removes the need to draw the inside first. It does require identifiable whole copies, access to the full range of states and an ability to verify the exchange operations. A nearly perfect average can hide a failure on a whole sector of states. The proof retains that counterexample.

## Which parts interact, and which motions could remain invisible?

[Two sets of exchange readings](Draft-R388/Contacts.md) give a way to identify whether any chosen group of parts occurs together in an interaction. A true three-part interaction can imitate the leading pattern of changes produced by three pairwise interactions. Including the actual values of the readings that stayed unchanged separates those examples. The paper gives a finite test with explicit limits on timing and sample size.

The [general motion theorem](Draft-R388/Motion.md) grants additional resources, including controlled comparisons between paths, many copies, initially unpolarized systems and calibrated times. It then identifies the full family of laws that can give the same results. A shared change of internal axes cannot matter. A common motion can also be invisible if it keeps respecting the interactions of every kind of carrier throughout the evolution. There is a finite linear calculation for the remaining ambiguity.

A [smaller experiment](Draft-R388/Three.md) shows how one kind of matter can help calibrate another. A single unpolarized two-state system has no visible rotation under exchanges with identical copies. With two kinds turning about different axes, the measurements can reveal both rates and the relative angle. There can still be doubt about which kind owns which rate. One additional copy and four exchange readings can settle that. When the axes line up, a common shift can remain invisible however many copies are added.

## What must pay for the marks?

The [charge calculation](Draft-R388/Bank.md) takes seriously the physical cost of making records. Suppose that each mark requires one unit of a conserved quantity. If the interactions touching marks are pairwise and the ordered routes of the specified clock are reproduced, an entire connected order of marks must share at least one supplier with enough consecutive charge levels. A long chain pays a time cost growing quadratically with its length at a fixed limit on interaction strength per site. Let three sites interact in one term and a distributed version of the same clock can run in time proportional to length.

The result depends on how the marks, suppliers and interactions are physically defined. It does not say that memory in general requires one central store, or that all records require a particular charge. In fact exact charge conservation alone leaves more than one possible interference law. That failed route to greater uniqueness is kept.

## Where the whole programme stands

The [founding law](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/THE_ONE_LAW.md) starts with comparisons of possible journeys, their composition and reversal, and positivity across copies. Under its stated assumptions the formal work relates the comparison data to finite matrix realizations. This gives mathematical structure to the words “go out, come back and compare”. A common matrix description leaves many physical rules of change available.

| Part of the world | Strongest relevant foothold | Missing step |
|---|---|---|
| Quantum structure | The [representation theorem](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal/README.md) characterizes finite matrix realizations of return data under explicit assumptions. The [interference bound](Draft-R380/Frame.lean) makes that structure testable with given controls. | Identify the available states, actual physical evolution and interactions. [R387](Draft-R387/Order.md) derives the rules of a particular clock from two additional demands on observations. Explain the origin of those demands and of the marks themselves. |
| Observers, instruments and shared facts | [Calibration](Where-we-stand-R368.md), [the measured boundary](Where-we-stand-R370.md) and [records that force an explanation](Where-we-stand-R375.md) distinguish what a bounded observer can recover from what remains hidden. | [R388](Draft-R388/Parts.md) trades a given factorization for full exchange comparisons. Derive those comparisons, the supply of copies and the preparation of reusable instruments. |
| Time, information and thermodynamics | [Event clocks](Where-we-stand-R376.md), [prediction](Where-we-stand-R377.md) and R378 quantify the benefit of memory and the cost of reliable reuse. | Derive preparation, operation, correction and restoration in a common dynamics. The [R380 reader](Draft-R380/Reader.md) counts its initialized memory. [Conserved marks](Draft-R388/Bank.md) impose a cost in one hardware model. Derive a general supply and cost of reliable records. |
| Space, gravity and horizons | [Distance](Where-we-stand-R365.md) and [clocks responding to a source](Where-we-stand-R371.md) locate missing physical information. The [R382 bound](Draft-R382/Onset.md) and [R383 fast model](Draft-R383/Waves.md) separate mechanisms with similar spatial patterns. | Supply the finite origin of a shared causal geometry and its response to matter. [Distinct interaction graphs](Draft-R387/Boundary.md) can survive even perfect recovery of the clock order. The continuum cone argument and the balance premise in the gravity work remain conditional. |
| Matter, interactions and constants | [Matter as a reference](Where-we-stand-R373.md) and [shared particle experiments](Where-we-stand-R374.md) show why comparing across systems can reveal dynamics hidden within each. | [Shared motions](Draft-R388/Motion.md) are now classifiable for specified families. Select the actual particle spectrum, interactions and parameter values by the same law. |
| Cosmology | The [programme map](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md) records conditional geometric results and counterexamples. | Reconstruct a quantitative cosmic history, account for the initial conditions required by the observer models and check predictions against independent measurements. |
| Life and adaptation | [Adaptive records](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/adaptation) give examples in which history changes response. | Demonstrate when the content of a record is necessary for the carrier's persistence at matched resources, then explain its origin. |
| Experience, language and other people | A person can retain a compressed account of past events, model alternatives and exchange evidence. [IDA](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/ida) distinguishes reports from physiological signals. | Explain the origin of a self-model, emotion and subjective experience. Quantum fidelity makes no claim about consciousness. |

## What was checked

The [R388 verification receipt](R388-replay.txt) records compilation of 16 named Lean statements in three modules and reproduction of six calculation logs. The [guide](Draft-R388/README.md) identifies exactly which parts are formal. They include the algebraic step from agreement of exchange trajectories to hidden motion, invariant subspaces, the projection argument and several identities used in the tests. The full physical interpretations and theorems remain written mathematics.

Checks include all 343 grid points required for the exact three-carrier polynomial proof, 1,568 clock return examples, 1,024 phased exchanges, 3,055 ordered routes in the charge calculation, and numerical tests of mixed two- and three-level systems. These results check the calculations under their supplied assumptions. We have no laboratory validation of this edition and no independent referee report. The [public register](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/claims.md) concerns the previous public checkpoint.

## The next question

A shared observer has to discover how to recognize the same operation, use a clock, acquire a second system and store the comparison. Here those capabilities are given. Even a clock in the permanent-link experiment still needs a timed inspection. The general identification result treats time as already calibrated for different kinds of matter.

A particularly sharp next question is whether two different kinds of system can establish a **common time scale and local rate of propagation from the same exchange records** with their own bounded clocks running inside the experiment. If a change of the hidden timing mechanism can reproduce all the records, we need to exhibit that ambiguity. If it cannot, the first observable that breaks the ambiguity would supply a bridge between dynamics and geometry. Neither an inferred interaction graph nor a successful fit of an equation already establishes the spacetime of our universe.

Extract the whole archive before following local links. R363 through R388 are local research drafts. The public research repository and profile remain at R362.
