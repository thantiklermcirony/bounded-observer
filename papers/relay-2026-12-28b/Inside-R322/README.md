# What a clock can leave out

**Daniel John Murray · The Bounded Observer · R322 · 28 December 2026 · Research for review**

[Try the clock](index.html) · [Same tick, opposite signs](Alias.md) · [The reserve](Reserve.md) · [Cubical moves](Move.md) · [Lean](Hidden.lean) · [Reproduce](Checks.md)

Imagine recording absolutely everything a system does every time your clock ticks. Could another system produce the very same record and still have a different law of motion? In the example here **even the complete operation between consecutive readings is the same**. Yet one model's ground energy rises under the specified spatial deformation and the other's falls, measured against an identical homogeneous reference.

## Three changes of access

Take two 16-state systems and one common starting state. The available spatial configurations set the endpoints of a bond to either sign of the chosen squeeze. With the original clock and amplitude, the two systems apply exactly the same unitary for every allowed configuration. An observer may change their choice at every tick, keep records, use extra reference systems and repeat the test. All their protocol statistics agree as long as they only access that operation and common controls at tick boundaries.

| Available operation | Best success with equally likely models |
|---|---:|
| Whole ticks at the original amplitude, any number of trials | 50% |
| Allow a half tick and a suitable coherent input | 100% in one ideal trial |
| Keep the whole tick and permit one smaller amplitude and its coherent input | 100% in one ideal trial |

The [proof](Alias.md) constructs the two inputs. At the first example's original amplitude the energy changes are $+2/7$ and $-1/7$. At the retuned amplitude they are $+1/7$ and $-1/14$. In both comparisons the same model is higher. One can keep the clock and infer the difference by changing the question.

The restriction is real. Direct spectroscopy, measuring the energy of a switch or using a continuously coupled probe can disclose extra information. The [same proof](Alias.md) gives a converse. At a fixed clock interval, complete unitaries with a common phase reference cannot conceal a sufficiently small energy difference between overlapping ground states. The counterexample uses an exact turn of phase. Its weaker-deformation examples require longer ticks.

## Why this matters to gravity

The [reserve calculation](Reserve.md) distinguishes keeping the total number of states fixed from keeping every state active. An orbital can remain empty at no flat cost and still affect a quadratic energy response through mixing. The construction needs an independent mixed coupling to reproduce the ratio on two specified gravitational probes. Its sign is not selected by the state count.

The [cubical calculation](Move.md) changes the physical arrangement instead. Both three-dimensional boundaries in one example have 80 vertices, 208 edges, 192 squares, 64 cubes and 129 positive photon modes. Their photon ground energies differ. Another pair even has the same edge-valence histogram and the same first five spectral moments. The sixth moment separates them. Their half-sums have disjoint, numerically certified intervals. These are two model studies with different degrees of freedom. No single dynamics coupling the finite reserve to the cubical moves is assumed.

## Status

The [20 Lean statements](Hidden-log.txt) cover supporting count identities, energy and phase algebra, the overlap bound and coherent cancellation. The model interpretations, the lift to the full many-body unitary, wave spectra and access restrictions require the arguments on paper. All numerical tests are synthetic. The result establishes an ambiguity in inferring an energy law from a restricted clock and a way to remove it in this family. It leaves open whether the required controls can be built by the same dynamics as the observer and what physically determines the sign of the gravitational coupling.
