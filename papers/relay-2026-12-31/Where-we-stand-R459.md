# Can we count things we cannot see?

**Daniel John Murray · Bounded Observer · R459 · 30 December 2026 · Local research draft**

[Eight studies](R452-R459.md) · [Read the arguments](Draft-R459/README.md) · [Verification](R459-replay.txt)

The last study found that different arrangements of neighbours can deliver the same final record. We turned the question around. Suppose you can touch one part of the world over and over again. Can you work out what must be on the other side?

## The surprise

Imagine a meter with four marks. At the first setting each mark appears a quarter of the time. Two hidden spins explain the readings. Three can do it too. So can four, with the last spin influencing the other three but never touching the meter. In these examples even the cleverest sequence of operations on the probe gives the same statistics at that setting.

Change how the hidden system is prepared by cooling it, leaving the interactions fixed. One explanation gives itself away. Cool it again and the other does too.

![When different systems give themselves away](Draft-R459/Heat.svg)

These are [specific mathematical models](Draft-R459/Heat.md). At the third setting a single yes-or-no probe suffices in repeated trials to distinguish the two selected systems. [The proposed test](Draft-R459/Accuracy.md) states its error allowance and how many repetitions it would need. There are no physical observations yet.

## What became exact

* **What the observer can know.** With enough control and exact readings, [the algebra of the contacts](Draft-R459/Probe.md) predicts every permitted probe experiment. It can have several physical realizations.
* **What counts as a part.** If the hidden parts are qubits interacting in pairs, [even several moving in lockstep](Draft-R459/Boundary.md) can be counted when the probe meets them in incompatible directions. With only one direction there are true ambiguities.
* **What it costs to hide extra parts.** To imitate a smaller system giving equally likely, equally spaced readings on a binary grid, a larger active system must have [a minimum amount of correlation](Draft-R459/Price.md). Double the number of readings and the minimum halves. The proof also constructs a system that pays exactly that amount.
* **When the ambiguity can be broken.** If the hidden system is prepared in equilibrium under a fixed energy law that preserves the readings, [temperature places a limit on how often the answers can coincide](Draft-R459/Heat.md). With no extra degrees of freedom outside the active spins, exact data at successive settings recover all the coupling strengths. [All 461 small synthetic cases](Draft-R459/robust.txt) tested gave the right list.

## What this changes for the whole programme

It separates a law that predicts everything a particular observer can do from a claim that there is only one physical world behind the predictions. The first can be complete in the stated model even while the second remains undecided. A proposed derivation of geometry has to say which observations distinguish the arrangements it rules out.

The immediate obstacle is physical calibration. A strong hidden interaction [can defeat any fixed finite temperature schedule](Draft-R459/Accuracy.md) to arbitrary accuracy. We can give finite guarantees if we know an energy scale. Where does an observer inside the same system get that knowledge, the clock and the cooling standard? That is the link back to the [energy](Draft-R455/Stream.md), [local storage](Draft-R456/Edges.md) and [timing](Draft-R458/Main.md) results.

The models assume finite quantum mechanics. They do not select a universal dynamics, particle content, gravitational law or account of experience. The [20 Lean checks](Draft-R459/Price-log.txt) cover selected steps. General proofs remain open to review.
