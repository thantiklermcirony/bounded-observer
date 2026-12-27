# R271 · What the observer brings

**Daniel John Murray · The Bounded Observer · 27 December 2026 UTC · Ongoing research**

[Interactive comparison](index.html) · [How a distance becomes an experiment](Access.md) · [The exact memory theorem](Memory.md) · [The entropy theorem](Entropy.md) · [Context](Context.md) · [Reproduce](Checks.md)

Imagine two descriptions of a falling observer. One describes a system directly, the other uses a map built from the radiation outside. At what point could a record reveal a difference?

The earlier calculation compared a reduced state with a uniformly mixed one. We reproduced all 16 mean values from three circuits. The number is the exact best score **when the agent can use one clean bit to mark a joint projection**, given access to the input and partner systems, an intact pointer, unit total weight and full control. A different memory changes the answer even at the same number of collected signals.

## The seven-output comparison

The score is total variation. Zero means identical record distributions and one means perfectly distinguishable. For two equally likely alternatives a score of 0.5 gives a 75% chance of a correct decision. The 0.5 line is a chosen benchmark.

| Available memory or operation | Mean score at seven outputs |
|---|---:|
| Two or three initially pure levels | 0.41594 |
| Four initially pure levels | 0.60838 |
| Arbitrarily many levels with one bit of entropy deficit, supremum | 0.53350 |
| Unrestricted reset with unit total weight | 0.74585 |

At six selected outputs even the unrestricted unit-total score stays below 0.5 in these circuits. At eight the dimension count alone forces a score of at least 0.75 for the optimal projective comparison. The place at which the chosen line is crossed depends on the observer's preparation.

**An explicit reversal.** A 1,024-level memory consisting of one pure bit and uniform padding still scores about 0.416 at seven outputs. With the same total dimension and only 0.906 to 0.920 bits of initial entropy deficit, a different distribution over the memory levels reaches 0.510 in every circuit. See [the construction](Entropy.md) and [its replay](bridge.txt). This is a separate preparation chosen for each known circuit. It is not obtained by rearranging the first memory.

## What this closes

* [Access](Access.md) identifies the experiment behind the distance, gives a sharp bound for controlled resets, and explains why dividing by the final total changes the question. Preserving total probability for every one-clean-bit intervention requires an isometric map.
* [Memory](Memory.md) gives the exact value of every pure apparatus size. Four levels beat two exactly when the effect has at least three distinct eigenvalues.
* [Entropy](Entropy.md) gives the minimum initial entropy deficit in the sense of an infimum at any specified score. A large memory allows a distribution of probabilities that a single pure bit cannot reproduce.
* [Context](Context.md) separates the mathematical assumptions from the physical problem and records earlier work.

The [17 Lean statements](Record.lean) cover selected identities and inequalities. The full optimization and attainability proofs are on paper. The results concern one finite model with specified access. They do not establish that an observer near a physical horizon could carry out the controls, that the interior dynamics is unique or that negentropy generates physical laws.
