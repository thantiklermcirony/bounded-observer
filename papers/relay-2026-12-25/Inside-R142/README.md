# What changes when the reader is inside the experiment?

**Daniel John Murray · Bounded Observer R142 · 25 December 2026 · Research in progress**

[Try the receiver](index.html) · [Replay the checks](Checks.md) · [Earlier study of two readings at different times](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-25/R141.md)

Two messages come to a station. It has to answer one question. Do the messages agree? We can build the comparison into the same reversible dynamics that brings the messages home. In our model the station can calculate the right answer without changing the motion of either message relative to the same lanes with no calculation.

**Ask the station to remember the order as well and something observable changes.** In a coherent experiment, the chance of finding a completed comparison at very early times has half its original leading coefficient if a marker perfectly distinguishes the two direct orders. This holds at any equal travel distance in the model. It does not imply twice the travel time.

This distinction gives an inverse problem. If we can watch only the starting point, can we tell whether different histories ending together leave identical internal states? We give two tests, show how each can fail and calculate what it takes to distinguish a readable record from a change of phase.

## What the apparatus has to do

| Question | Result | Where to check |
|---|---|---|
| Who compares two distant files? | A returning carrier reads each file. A local reversible receiver produces a ready signal and the sign product. Under one flat coupling profile readiness averages 96.79% at two links per arm and 512 steps. | [Serial construction](Relay/README.md) |
| What if the two messages move independently? | The comparison alone preserves the free position law. The two possible direct orders become competing routes. Recording their difference alters interference. | [Independent readers](Readers/README.md) |
| Could a local observer detect route dependence? | Up to $2R-1$ prechosen return probabilities suffice in the calibrated model below. The number is independent of the size of the internal memory. Precision can be prohibitive. | [Finite return test](Trace/README.md) |
| Could a different instrument give a larger signal? | One ideal spectral threshold tests exact agreement. Two settings can test for readable information. Six estimate the complex overlap. | [Spectral test](Probe/README.md) |
| Which part has experimental support? | Seven published optical settings constrain two-route discrimination. A simple calibration model misses some plotted values. | [Optical evidence and failed fit](Evidence/README.md) |

## One calculation ties the tests together

Let $\xi$ be a prepared unit vector and $U$ the internal operation from taking one route and undoing the other. Write $\mu=\langle\xi,U\xi\rangle$. Three quantities in these experiments ask different questions about the same complex number.

* How often does the receiver finish at the earliest order? For balanced direct arrivals the coefficient relative to free transport is $`(1+\mathrm{Re}\,\mu)/2`$.
* How well could the routes be distinguished in isolation? With equal prior probabilities and full access to the pure marker, optimal success is $(1+\sqrt{1-|\mu|^2})/2$.
* Does going around the loop return the **same vector**, including phase? The squared departure is $`d=2(1-\mathrm{Re}\,\mu)`$. For a single cycle the loss in reciprocal spectral threshold lies between $d/(R_c+4\gamma)$ and $d/(R_c+\gamma d)$, where $R_c$ and $\gamma$ are the calibrated cycle and approach weights defined in the [probe derivation](Probe/README.md).

On the smallest square use a marker bit initially zero. A flip and a flip multiplied by $i$ both give $\mu=0$. Their isolated output states are indistinguishable from one another up to phase. Yet they realize the two **opposite endpoints** of the threshold interval. More than $\mu$ alone matters once the device permits repeated trips.

| Update on one route | Best order guess | Both messages present at $t=\pi/2$ | Drive to reach energy 2.5 |
|---|---:|---:|---:|
| Identity | 50% | 100% | 1.323529 |
| Flip | 100% | 50% | 1.488327 |
| Flip times $i$ | 100% | 44.34% | 1.511765 |
| Minus identity | 50% | 0% | 1.700000 |

The square has unit hopping and zero site energies with $\hbar=1$. The columns describe separate experiments. The last row is a warning against reading information content directly from a disturbance. A phase alone can completely prevent completion. These are model predictions.

## Exactly what can be inferred at the starting point?

Use a known finite connected simple graph with positive real hopping strengths and at least one edge. On each hop the internal state undergoes a fixed unitary update, reversed by its adjoint. Common scalar site energies are known. For the return experiment tune the origin strictly below every other site. Let $R$ be the largest shortest-path distance from it in hops.

For a fixed preparation, the following conditions are equivalent under these assumptions.

1. Every pair of walks from the origin to a common endpoint transports the same vector.
2. Every position probability at every time equals the corresponding probability with the updates removed.
3. The origin probability agrees with that reference at the [specified finite settings](Trace/README.md).
4. The [rank-one drive threshold](Probe/README.md) for that preparation at any one chosen energy above the bare spectrum equals the reference threshold.

The fourth test can also be used without the energy detuning. It needs a stronger control that can address the entire prepared vector. The third can miss a perfectly readable bit on an undetuned triangle. With a complex bare reference even detuning can fail. These counterexamples rule out using an arbitrary return trace to infer the absence of a record.

## Can the unknown phase of the apparatus fool us?

A [second result](Probe/Rays.md) changes what the reader needs to know. Allow arbitrary unknown fixed link phases. On the calibrated single loop, test for agreement **up to phase**. One drive reading can always be imitated by a phase. Two quarter-turn-separated settings suffice in a specified range. Outside that range we exhibit an exact collision. Three equally spaced settings work throughout. With the ability to isolate one independent loop at a time the test extends to a network. The ability to switch links without changing the other operations is an extra physical assumption.

## Scope

The result brings the comparison into the dynamics. The preparation, the calibration and reading the final answer still need physical justification. The finite test uses exact probabilities or known error bounds over repeated preparations. The serial and independent constructions answer different questions and have different initial states. Neither requires Euclidean coordinates. Both assume quantum evolution, the coupling graph, and internal states capable of storing orthogonal alternatives.

This gives a testable restriction on a class of quantum devices. It leaves open the selection of that class, the physical interactions and the geometry of the world. It gives no rule for assigning experience to a stored bit. The [verification guide](Checks.md) separates the 17 Lean statements from the written proofs and simulations.
