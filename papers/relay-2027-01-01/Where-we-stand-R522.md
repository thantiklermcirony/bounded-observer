# When can a finite observer justify a continuous law?

**Daniel John Murray · Bounded Observer R522 · Local research edition · 31 December 2026**

[Experiment with the clocks](R522-clock.html) · [Research guide](Draft-R522/README.md) · [Proof status](Draft-R522/Kernels.md) · [Proposed tests](Draft-R522/Trial.md)

Imagine a clock face with three marks. One press moves the hand to the next mark. After three presses it comes home. Now a colleague says they have built a finer button. Press it three times and the result is exactly the same as one press of the original.

The obvious objection is that the new button might just count to three in secret. We found the precise cost of that explanation in the programme's calibrated quantum clock.

## What the counter costs

The earlier model has two parts. An active two-level record changes under a set of twelve available transformations. The other part provides room for information the old controls leave alone. In the four-level case that partner has two levels. The new button is allowed to affect **both** parts. The three presses have to be identical operations on the entire device and the coarse return must work on every input.

Under these assumptions **a purely finite list of transformations cannot do the job with only two partner levels**. The original buttons together with the new one can approximate every rotation of the active record as closely as desired while restoring the partner in the limit. With three partner levels, a clock that just counts internally becomes possible.

| Identical smaller presses per original tick | Smallest partner permitting a purely finite explanation |
|---:|---:|
| 2 | 1 |
| 3 | 3 |
| 5 | 1 |
| 6 | 3 |
| 9 | 9 |
| 27 | 27 |

Five can be easier than three. On a three-position clock, five backward steps equal one forward step. No extra memory is needed. For a general subdivision the minimum size is the largest power of three dividing the number of presses, counting one as a power of three. [Proof](Draft-R522/Root.md) · [Matched finite devices](Draft-R522/Witness.md)

This result uses the earlier tetrahedral operations. A lone three-position dial has no such implication. We are also using an already calibrated complex quantum state space with a notion of distance between operations. What follows is how much of that space the available controls can reach.

## A different question about time

The ability to approximate a rotation by combining buttons leaves open whether the clock itself moves consistently as the ticks get finer. For that, divide every tick into three again, and repeat. Measure the average probability that a state still passes a check against its starting state after one small step. Use the calibrated set of inputs, including the partner.

In four levels there is a sharp boundary. **If that average stays strictly above 70% at every sufficiently fine level, one fixed continuous evolution accounts for every step.** Conversely, if the whole sequence comes from one continuous evolution, that average tends to 100%.

Another sequence can agree with the first clock through absolutely any finite number of levels and then start alternating. Every three-step identity still holds. Its return tends to 70%. The [interactive example](R522-clock.html) shows both continuations. The [proof](Draft-R522/Flow.md) shows why the boundary has this value and gives a sufficient error budget when returns are imperfect.

No finite experiment establishes what every future level will do. Two consecutive high scores already rule out a particular ambiguity between those levels. That is the part a finite observer can actually test.

## Why this matters for two observers

The previous research asked how two people could learn the same fact without an outside observer supplying a dictionary. The clock result tells us which changes of description a reliable message may have to survive.

Two of the resulting four-level control groups both let a researcher prepare every pure state. If we judged them by that capability alone, we would miss a physical difference. Send two carriers through the same unknown operation and lose their order. One group permits **three** perfectly distinguishable messages, the other **two**, assuming the stated joint preparations and measurements. Let the two carriers undergo unrelated unknown actions and both drop to **one**, meaning no message at all. [Paired test](Draft-R522/Two.md)

For one specified comparison of ninth-root devices a calibrated pair has at least an 11.70% chance of failing its return test in the unequal-step model. Zero failures in 25 fresh independent trials has probability below 4.46% under that alternative. This is an ideal test design. The [experiment plan](Draft-R522/Trial.md) explains how calibration uncertainty changes the calculation.

The communication calculation also exposes a cost. A simple writer can leave its own local state exactly as it was and still be correlated with a message that has gone away. Demand that those correlations be removed, with no other system to take them, and that particular closed writer loses its ability to send a distinguishable signal. [Writer](Draft-R522/Source.md) · [How the reader finds the start](Draft-R522/Arrival.md)

## What this changes for the programme

R521 showed how successful reconstruction can coexist with an untested premise. R522 puts that lesson to work. A finite counter, a continuous set of possible controls, and one continuous law of evolution are three distinct explanations. The mathematics now specifies when they can be separated in this model.

The deeper question is whether a physical observer could actually maintain the premises. The proof does not derive the finer button, stability over every call, the ceiling on hidden memory, or the supply of fresh neutral records. It does not turn an internal qubit axis into a physical direction, and it does not yet select the observed particles, interactions, constants, cosmology, life or experience. The calculations use constructed models, with no new measurements of nature.

The next step is to bring the counter and the observer into the same accounting. A finite counter needs room to track a subdivision. A device with infinitely many possible transformations could still follow the alternating example and fail to produce continuous motion. A finite apparatus must also prepare its inputs, read a result and clear or retain its memory. A sharp test would compare two closed implementations given the same finite storage and the same allowance for discarded records, with all timing and reset costs charged. That would ask whether the missing regularity is a consequence of physical operation, or another independent premise.
