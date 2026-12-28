# How much can observers learn from inside?

**Daniel John Murray · Bounded Observer · R348 · 28 December 2026 · Ongoing research**

[Programme overview](Overview.md) · [Try the two experiments](index.html) · [Five-page paper](Sharp.pdf) · [Reproduce the results](Checks.md)

Imagine two observers who know everything they can test individually. Would combining their notebooks tell them whether they act on separate parts of the world? In [one exact example](Together.md), every private comparison agrees, and every comparison of single actions agrees. The observers can settle the question by comparing the same two actions in opposite orders. The answer ranges from +1 to −1.

## What can now be closed mathematically?

| Question | Result | Assumptions that matter |
|---|---|---|
| Can the programme's starting law put a finite limit on learning? | [Return.lean](Return.lean) proves finite_observer. At one table, a column test certifies all future comparisons of the same duration. | Nonzero law, a reversible tick, a finite list of actions with an idle, exact complex returns. |
| Must we first separate the apparatus from what it observes? | [The recovered algebra](Returns.md) allows the observer to test for a subsystem split after collecting the data. | Specified controls, with unitaries or suitable adjoints for the star conclusion. |
| Can a known opening be learned faster? | [The shorter proof](Sharp.md) reduces the R347 bound from 2m + 1 to **m + 1**. For every m this many calls can be necessary. | A repeated joint unitary, full-support memory, independent tester and complete coherent records. |
| What still escapes all equal-duration comparisons? | [Hidden cycle phases](Cycles.md) classify the remaining freedom in the tick of the trace model. Comparing different durations can resolve it. | Absolute trace scale, an additional stable relative phase and access to the specified comparisons. |

## Where the proof stops

The equal-duration return result follows from the actual founding law with an explicit clock and interface. The two new Lean files check 33 statements. The full interpretation, sharp signal bound and phase classification remain paper arguments. These are finite mathematical models. The [near-singular control](../Inside-R347/Stopping.md) explains why finite measurement accuracy is a separate problem.

In the [shorter test](short.txt), a model fitted through five calls recovered a complete observer state after 45. In the [two-observer replay](sparse.txt), 1,072 exact queries were sufficient in an example whose complete last table has 9,765,625 positions. These calculations concern the information required under specific access assumptions. They do not grant a physical observer the means to obtain it.

The next question is where the clock, control and reference come from when the observer must live in the same finite system. [R347](../Inside-R347/README.md) remains available with its earlier sufficient bound, full memory results, experimental design and counterexamples.
