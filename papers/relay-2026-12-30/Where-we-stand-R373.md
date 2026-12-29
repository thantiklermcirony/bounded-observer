# Can matter reveal a hidden clock?

**Daniel John Murray · Bounded Observer · Research overview through R373 · 29 December 2026**

[Read the paper](Draft-R373/Witness.pdf) · [Results and proofs](Draft-R373/README.md) · [A finite experiment](Draft-R373/Four.md) · [Reproduction record](R373-replay.txt) · [Full programme through R372](Where-we-stand-R372.md) · [Public edition through R362](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md)

## The result in ordinary language

Imagine someone gives you a closed box. You can see particles in the box and ask a limited set of questions about them. Whatever controls their pace is hidden. Can you tell whether their movements and interactions all depend on one rate?

In a specified class of finite quantum systems **one, two and three particles can settle that question for every particle count**. If the particles can move between sites, experiments with one and two suffice. If the interaction changes only the energies, a third can be indispensable.

The simplest illustration uses two boxes whose hidden mechanisms respond along different axes. Every experiment performed entirely with one particle gives identical records. So does every experiment performed entirely with two, assuming a fresh hidden state for each run. With three, the probability of the same detector outcome at a chosen time is **4.55% in one box and 21.39% in the other**. This is a mathematical prediction for two constructed devices. It has not been observed in a laboratory.

What does the third particle do? It makes two effects appear together. The first experiments can establish the strength of each separately. The third reveals how the two combine. The mathematics determines an angle between possible responses without putting the apparatus into a pre-existing map of space.

## What had to be added to the founding law

The [founding theorem](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) concerns weights of journeys that return. The new [Lean argument](Draft-R373/LawPair.md) takes this rule directly into a comparison of doing two things in different orders. If the discrepancy is zero, the corresponding sums agree in every matching representation. This is a precise instance of different descriptions giving the same answer to an observer's question.

Turning that comparison into an experiment requires a rule for how a detector changes what it reads. The paper uses ideal binary projections. Its main physical model assumes a finite apparatus, identifiable two-state sites, conservation of particle number, interactions involving at most two matter sites per term, and the same dynamics from run to run. Experiments need adequate preparation, access and timing. The exact decision uses ideal probability tables and short-time limits.

No spatial coordinates or list of active neighbours is supplied. A decomposition into sites is already a substantial physical assumption. Explaining its origin remains a central task.

## Three questions that looked like one

| Question | What the new work establishes |
|---|---|
| Can the observer identify something that stays fixed? | In suitable preparations, the products of pairs of binary readings suffice to identify the preserved combinations in the model. An inaccessible part of the apparatus can still hide a coupling. |
| Does that quantity actually determine how all matter interacts with the apparatus? | A second algebraic test is needed. In a five-site example, there is only one extra conserved direction, yet ten independent directions beyond the three unavoidable ones commute with it. The [exact ranks](Draft-R373/exact.txt) expose the discrepancy. The more general experiment handles cases where this first method leaves several possibilities. |
| If all interactions share one rate, does that rate stay fixed? | A separate echo test answers this under specified conditions. One simulated common-rate model gives no echo error with one or two particles and a **23.67%** error with three. This is a different comparison from the two boxes above. |

The clock in this argument means one operator multiplying all the nontrivial matter terms. A spatially varying field or a changing environment could require more. Excluding this proposed common rate in a particular system would not by itself overturn gravity.

## What changed about the observer

[R372](Draft-R372/One-reading.md) used a pulse and an energy comparison to test whether a field scales motion and binding together. The apparatus that produced the pulse was outside that calculation. R373 allows it to be a quantum system. A [thermal example](Draft-R373/Heat.md) shows why this matters. A sample can exchange its entire state with an identical apparatus while both average energies return exactly. A record linking the two observations reveals what average readings hide. Under an entropy condition, two thermal preparations also suffice to detect energy exchange.

We built [two mathematical devices](Draft-R373/Autonomy.md) that carry their own clock and memory for specified energy comparisons. In one, a failed inspection can be retried. The second accepts an unknown interaction at the middle clock position. These devices still need a supplied energy tag. The stronger inference of the energy itself needs other trusted interventions.

The [four-setting test](Draft-R373/Four.md) gives a way to reject the whole single-rate family under a bound on hidden dynamics and other stated controls. Its conservative example calls for eight million trials and a protected reference. The figure on the cover compares two known models at a different time. The two claims should be evaluated separately.

## The remaining physical question

The aim is still one description of the world and the people who discover it. The strongest gain here is a distinction an observer can actually use. Something may remain unchanged because it governs the motion, or because several different mechanisms all respect it. We now have a test that can distinguish those explanations in a controlled class.

The next task is to remove the trusted division between the person asking a question, the detector and the clock. Can the same closed dynamics supply the needed interactions, leave a reliable record and let an observer verify its calibration without being handed the relevant parts of the answer? In parallel, a realistic gravitational account needs different rates in different places, a law for how they respond to matter, and agreement about those rates across different sorts of matter.

The choice of actual dynamics, particle spectrum, spacetime, gravity, cosmology, the origin of life and the presence of subjective experience remain open. R373 adds 33 Lean statements and seven computational reports. The main physical classification is a written proof for outside review. The new results are local research drafts.
