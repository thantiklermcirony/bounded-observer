# What makes a shared fact possible?

**Daniel John Murray · Bounded Observer R524 · 31 December 2026 · Ongoing research**

[Try the two displays](R524-answers.html) · [Read the argument](Draft-R524/Commands.md) · [Start from the One Law](Draft-R524/Returns.md) · [Proof inventory](Draft-R524/Kernels.md) · [Replay](R524-replay.txt)

Imagine that the only evidence left from an experiment is a light flashing on and off. You have its complete history. A second observer has a perfect copy. Both of you agree on every reading.

**What was the light telling you?** Agreement alone cannot answer that.

Suppose a fresh fair coin was tossed before each new reading. One possible rule is that the light comes on for heads. Another is that it changes for heads. A reader with the previous reading can recover every answer under the second rule. With an initially fair light, both rules give exactly the same probabilities for every possible recording, however many times you repeat the experiment.

Keep the coin record and the rules become distinguishable. For example, if the light was on and the next toss is tails, the first rule turns it off. The second leaves it on. The observer needs one more relationship to say what the measurement means.

## The result that surprised us

Ask a receiver to handle 16 such commands perfectly. Restrict it to a fixed readout and reversible steps selected by the commands. Give it no way to reset, receive feedback from the reader, or send the old display away.

| What the reader uses | Minimum receiver size | Same count in bits |
|---|---:|---:|
| The latest reading alone | 131,072 states | 17 |
| The change since the preceding reading | 2 states | 1 |

These are sharp minima in the specified model. Both devices can be built as mathematical permutations. The first device has to keep distinguishable histories somewhere because its visible update overwrites the old answer. The second can undo every step given the command. Its reader needs the previous reading. Neither calculation includes the reader's full notebook.

Allow a fresh carrier to take the previous answer away each round. The first receiver can now also stay at two states. The other 16 bits of capacity went into the carriers. This is why a theory of a bounded observer has to say what crosses the boundary.

There is a further prediction. When an absolute receiver uses exactly the minimum capacity and has been perfect for 16 questions, the probability of another correct answer is one half under continued independent fair questioning, averaged over earlier questions. An observer retaining those specific earlier questions can make a different prediction. [Derivation and failure cases](Draft-R524/Commands.md).

## How far back does this reach?

[The One Law](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257) puts a consistency condition on mixtures of journeys with exchanged endpoints. Under its algebraic assumptions, this is equivalent to a representation by finite complex matrices whose traces reproduce the return weights.

R524 now uses that theorem directly. Select the marks that refer to a successful step and a prepared start. Supply two finite calibration equalities on those marks. The [new Lean proof](Draft-R524/Returns.lean) bounds the combined weight of successful histories of **every length** by the weight of staying put. In the calibrated experiment the bound becomes the receiver capacity inequality. The [paper](Draft-R524/Returns.md) says exactly where the probabilities enter.

The calibration assumptions have real content. Take two successful step marks that both act as identity on a one-dimensional space, with the chosen launch also equal to identity. Every exchange test of the founding law passes. The total over binary sequences now doubles each round, because the two supposed alternatives count the same outcome twice. The step calibration fails. This example rules out claiming that the founding law by itself singles out a properly calibrated experiment.

The stronger ambiguity can occur inside a single machine. Equip it with both displays. All unmarked return weights then refer to exactly the same dynamics. Inserting a mark that asks whether a particular display stayed on under a tails command gives different answers. What an observer tests has to be carried by the mathematical description.

## A check on the direction of the programme

A useful outside reading asked whether we could derive the conditions that make physical description possible. Here is what survives that demand.

| Starting question | Supplied so far | What follows in the stated setting |
|---|---|---|
| Where is space? | No metric, coordinates or spatial dimension in this argument. | The capacity result survives removing them. No spatial geometry is selected. |
| Where is time? | Ordered composition and repeated readings. The motion model also specifies a reversal. | [Direction and preparation](Draft-R524/Arrow.md) can be separated. A duration, a universal arrow and a clock shared by all observers remain open. |
| What counts as the same object or reading? | Named operations and stable marks. | Calibration can be tested by short return identities. The bare dynamics permits inequivalent readouts. |
| Why can observers agree? | Access to particular pairs of records and channels. | The R523 clock comparison can reveal an exact relation even when individual settings are uncertain. A common systematic mistake can also survive copying. |
| Why complex matrices? | Composition, adjoints, complex weights and the exchange positivity law. | A finite representation follows. The universal validity of those premises and the operational meaning of the matrices are still to be explained. |
| Why this world and these observers? | Specific devices and rules for controlled trials. | Bounds and proposed tests follow. No unique dynamics, matter content, cosmology, origin of life or subjective experience follows yet. |

## Where this changes the next experiment

A complete [passive finite history](Draft-R524/Histories.md) can be reproduced with a sufficiently large reversible model tailored to that history distribution. With a time-symmetric start, a prescribed string even has an exact [minimum size](Draft-R524/Capacity.md) computable from its overlaps. A successful replay is weak evidence for a unique physics.

We tested the first objection to fresh choices. What if the questioner and receiver had a common past? The [correlated source calculation](R524-source.md) shows that the capacity bound survives even a string prearranged with the receiver, provided the combined initial display and question string are uniform. The cost of a prearranged answer can be in the correlation itself.

A live feedback path is different. In a two-question example, a source allowed to see the first reply can raise success on both from 25% to 31.25%. Every joint frequency of the initial light and the two questions stays the same. Playing the questions back independently removes that advantage. This is a concrete reason to retain how the questions were generated along with the answers.

The next challenge is a complete internal cycle. Include the physical source, the reader and any records that survive resetting the receiver. Specify how an independent observer can check what was carried across a boundary. The protocols are proposals. The [core replay receipt](R524-replay.txt) covers named mathematical statements and simulations. The [source calculation](R524-source.py) has a [separate transcript](R524-source.txt). The entire theory remains open.
