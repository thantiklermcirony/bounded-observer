# Can the world tell an observer what had to happen first?

**Daniel John Murray · Bounded Observer · Programme overview through R387 · 29 December 2026**

[The central result](Draft-R387/Order.md) · [The combined Lean theorem](Draft-R387/Shape.lean) · [Five studies and their scope](Draft-R387/README.md) · [Verification](R387-replay.txt) · [Previous overview](Where-we-stand-R386.md) · [Public edition](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md)

## The goal

Can a single law explain both how the world behaves and how a part of the world can discover that behaviour? A complete answer would have to explain the physics of a measuring instrument, the evidence it can collect, the ways that evidence can mislead it, and the people who interpret and exchange the evidence. The mathematical results here address one part of this question.

## What changed

Imagine a panel of lights. In the previous [clock study](Draft-R386/Count.md) we supplied a rule book saying which lights had to be on before another could light up. We also specified that a given light always switched with the same strength when allowed. That left a precise question about how to choose the strengths.

**This time we take away the rule book.** We allow an unknown connected collection of distinct binary records. Each mark varies, one changes at a time and the dynamics obey a fixed finite quantum law. A new requirement says that whenever two preparations have the same average count, the average must start accelerating in the same way. This must work even for preparations in which different possibilities can interfere.

Under that requirement, there has to be a blank record and a full one. There has to be an order of prerequisites. Every record consistent with that order exists, and every one-mark change consistent with it is available. No distances, angles or coordinate system enter this argument. [The combined Lean theorem](Draft-R387/Shape.lean) checks the structural argument once the local rule for completing squares has been supplied. The [written proof](Draft-R387/Order.md) derives that rule from the quantum condition.

There is a second, independent choice. Compare an instrument that counts how far it has progressed with one that also records which route it took. If the first gains the maximum possible benefit from interference among the routes, each mark has one transition strength across all the situations where it can change. This recovers the model previously assumed. The mark strengths are then fixed by the order and one overall clock rate. Each mark can have at most **two immediate prerequisites and two immediate successors**. In a specified encoding, interactions involving at most three sites at once can realize the motion.

This is a conditional explanation of one physical model. We have strengthened the tests as we removed assumptions about the mechanism. We do not know that nature must meet these tests. There is no basis here for an estimate of how many days or proofs remain before a theory of everything.

## Two observations that change the conclusion

**Record the route.** In [a two-switch example](Draft-R387/Order.md#5-two-switches-that-settle-the-logical-issue), two mechanisms both pass the test of the average. Both pass through a middle count and finish at the specified times with probability 25%. Let the apparatus also distinguish which switch moved first. The predicted joint probabilities become 12.5% and 20.5%. The comparison includes the cost of rejected attempts. These are predictions for a finite experiment, with no claim of a laboratory test.

**Change a phase.** A chain and a collection of independent switches can agree on every sequence of count measurements from blank. More patience with the same instrument cannot resolve that ambiguity. In [the return experiment](Draft-R387/Returns.md), the only final answer is whether the panel has returned to blank. What changes is what the observer can do between leaving and returning.

With eight marks, three additional binary switches suffice if each can touch four marks. If each can touch only one mark, seven are needed. Both cases assume a common count phase acting on the system, known controls, precise timing, a fresh blank for every trial and potentially long sequences. Knowing which mark can be addressed already assumes some knowledge of parts of the world. The experiment does not explain where those parts came from.

## Where the inference stops

| What the observer can do | What follows under the specific assumptions |
|---|---|
| Count from blank, including repeated adaptive questions | Many different orders agree on every answer. |
| [Read one chosen mark per preparation](Draft-R387/Singles.md) | For the listed shapes, exact individual traces recover the shape up to renaming. They can miss which physical label belongs where. |
| [Interchange two chosen rotations](Draft-R387/Rectangle.md) | For rectangular components, a failure to return reveals direct dependencies with a quantitative guarantee. |
| [Use distinct phase codes and a blank detector](Draft-R387/Returns.md) | All named dependencies are recoverable throughout the characterized class. Recognizing that a system belongs to the class is a separate task. |
| [Know every legal move and every legal history](Draft-R387/Boundary.md) | Some physical contacts are forced if each mark is one qubit. Different larger physical networks can still agree perfectly. |

A line and a triangle illustrate the last row. In one example ordinary word readings on **every** starting word still fail to distinguish them. With a deliberately prepared state outside the legal history and a calibrated phase measurement, the predicted chances of a positive answer are **55/64 versus 9/64**. This depends on the external operations having a fixed physical meaning in both realizations. Observers confined to the ordinary history cannot simply assume that access.

That is the practical lesson for the larger programme. Two observers can agree completely about their records and still disagree about what carries those records. Before claiming that an experiment has uncovered the physical geometry of the world, we must explain which operations an observer inside that world can actually perform and what those operations cost.

## Where the whole programme stands

The [founding law](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/THE_ONE_LAW.md) starts with comparisons of possible journeys, their composition and reversal, and positivity across copies. Under its stated assumptions the formal work relates the comparison data to finite matrix realizations. This gives mathematical structure to the words “go out, come back and compare”. A common matrix description leaves many physical rules of change available.

| Part of the world | Strongest relevant foothold | Missing step |
|---|---|---|
| Quantum structure | The [representation theorem](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal/README.md) characterizes finite matrix realizations of return data under explicit assumptions. The [interference bound](Draft-R380/Frame.lean) makes that structure testable with given controls. | Identify the available states, actual physical evolution and interactions. [R387](Draft-R387/Order.md) derives the rules of a particular clock from two additional demands on observations. Explain the origin of those demands and of the marks themselves. |
| Observers, instruments and shared facts | [Calibration](Where-we-stand-R368.md), [the measured boundary](Where-we-stand-R370.md) and [records that force an explanation](Where-we-stand-R375.md) distinguish what a bounded observer can recover from what remains hidden. | Explain how the graph, orientation standards and initialized instruments of the [one-trigger devices](Draft-R386/README.md) arise physically. |
| Time, information and thermodynamics | [Event clocks](Where-we-stand-R376.md), [prediction](Where-we-stand-R377.md) and R378 quantify the benefit of memory and the cost of reliable reuse. | Derive preparation, operation, correction and restoration in a common dynamics. The [R380 reader](Draft-R380/Reader.md) counts its initialized memory. Derive its physical supply and cost. |
| Space, gravity and horizons | [Distance](Where-we-stand-R365.md) and [clocks responding to a source](Where-we-stand-R371.md) locate missing physical information. The [R382 bound](Draft-R382/Onset.md) and [R383 fast model](Draft-R383/Waves.md) separate mechanisms with similar spatial patterns. | Supply the finite origin of a shared causal geometry and its response to matter. [Distinct interaction graphs](Draft-R387/Boundary.md) can survive even perfect recovery of the clock order. The continuum cone argument and the balance premise in the gravity work remain conditional. |
| Matter, interactions and constants | [Matter as a reference](Where-we-stand-R373.md) and [shared particle experiments](Where-we-stand-R374.md) show why comparing across systems can reveal dynamics hidden within each. | Select the actual particle spectrum, interactions and parameter values by the same law. |
| Cosmology | The [programme map](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md) records conditional geometric results and counterexamples. | Reconstruct a quantitative cosmic history, account for the initial conditions required by the observer models and check predictions against independent measurements. |
| Life and adaptation | [Adaptive records](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/adaptation) give examples in which history changes response. | Demonstrate when the content of a record is necessary for the carrier's persistence at matched resources, then explain its origin. |
| Experience, language and other people | A person can retain a compressed account of past events, model alternatives and exchange evidence. [IDA](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/ida) distinguishes reports from physiological signals. | Explain the origin of a self-model, emotion and subjective experience. Quantum fidelity makes no claim about consciousness. |

## What was checked

The [R387 receipt](R387-replay.txt) records a clean replay of 18 selected Lean statements across four modules and four calculation logs. [The guide](Draft-R387/README.md) separates the machine-checked argument from the written physics and mathematics.

The finite checks include all 4,096 edge choices of a three-bit cube. Among 2,367 connected supports with all bits varying, the local square rule selected exactly the 19 labelled partial orders. The search did not assume that the blank record existed. The ideal reversible query recovered 407 small orders in 11,764 trials. It works for orders outside the clock class if perfect conditional toggles are supplied. Of these 407 naturally numbered examples, 81 admitted the required positive fixed strengths. The separate tests include 65,808 choices of control columns, 2,211 pairs of component shapes, and 6,872 compression checks for rectangles. These are mathematical and computational checks. They have no independent experimental confirmation.

The [earlier reading order](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/reading-order.md) and [claims register](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/claims.md) apply to the public checkpoint. Negative results are retained. One crude control sequence in [this edition](Draft-R387/returns.txt) got a binary answer wrong with about 99% probability. Finer, symmetric sequences performed much better in the same small calculation.

## Which problem should come next?

The most consequential assumption in this study is that we can identify individual marks and change the relative phases of groups of them. If the programme is to explain where an observer sits in nature, the observer, its switches and its standards of phase need a common physical realization. Can a finite apparatus with just a local trigger, like the [earlier device](Draft-R386/Corner.md), supply a control that distinguishes the line and triangle using only the dynamics that made the records? If a joint change of basis of the apparatus and world preserves every outcome, identify what extra comparison between physical systems could break it. A second check is whether a weaker operational requirement can select the interference test or exhibit a family of equally usable clocks that violates it.

Extract the complete archive before following local links. R363 through R387 are local research drafts. The public repository and profile remain at R362.
