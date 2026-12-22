[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Atlas/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can influence be one-way?

**Daniel John Murray · The Bounded Observer · 22 December 2026 · Research in progress**

[Try the three experiments](../../collection/00-ATLAS.html) · [Single-law Lean theorem](../../collection/Inside-Atlas/AtlasLaw.lean#L39) · [Combined theorem](../../collection/Inside-Atlas/AtlasLaw.lean#L51) · [Reproduce](Checks.md) · [Earlier distance result](../Inside-Local/README.md) · [Programme map](../../collection/00-EXPLORE.html)

Start with two actions that initially commute. Alice can change a reading at Bob’s end by applying hers and waiting. Can Bob ever do the same in return?

**Yes, if a finite closed system repeats a fixed unitary tick and the experiments permit the necessary inputs and readouts. The first response puts a deadline on the reverse one.** In this result both clocks run forward. We can derive the deadline before specifying a graph, assigning positions, choosing an equilibrium state or counting links.

## 1. The deadline

Move Alice's action forward one tick at a time by conjugation. Count the independent operators the sequence produces. Call that count $r$. It can be obtained from a finite table of complex trace overlaps. This is a property of what Alice's action does across all inputs. It can be far larger than the number of states visited on a particular preparation.

Write $a$ and $b$ for the first possible responses from Alice to Bob and Bob to Alice in two separate experiments. If either response exists, both exist and

$$
\boxed{a+b\le r.}
$$

For instance, if $r=7$ and Alice's first influence arrives at tick two, Bob must be able to influence Alice by tick five. Each direction may need its own initial state. A change in probability suffices. This result does not guarantee a perfect bit, a physical reflection or a reply that starts after receipt of the first message.

[Proof and finite-precision version](Deadline.md) · [Lean deadline](../../collection/Inside-Atlas/RoundTrip.lean#L62) · [Measured expectations](../../collection/Inside-Atlas/Actual.lean#L62)

The distinction between possible response and a guaranteed observation is central. The proof allows access to all relevant preparations. A one-way appearance in a restricted laboratory can survive for a very long time. A device discarding an environment can also appear one-way. Those facts alone do not identify which part of the model fails.

## 2. Reconstructing a map

The earlier [two-preparation bound](../Inside-Local/Range.md) took a map as input. We can now start instead with a marked list of elementary actions, a repeatable tick and loop readings. We group actions by conflicts, certify the available controls and draw arrows using a one-tick experiment. The resulting sites are the finest commuting grouping of the given elementary actions. With the calibrated controls, the first possible arrival equals the shortest directed walk. The graph is unique relative to that interface and clock.

| What the observer changes | What follows |
|---|---|
| Rotates all matrices by the same change of basis | Every loop value and reconstructed arrow stays the same. |
| Allows an intervention between pulses | A previously silent route can open. On a three-qubit line, one middle Hadamard produces a perfect two-tick bit. |
| Accesses that line only after every second tick | The accessible tick becomes the identity. All cross-site arrows disappear. |
| Keeps the arrow strengths but changes how supports occur together | The [two devices](Routes.md) agree on every pairwise weight and produce different binary responses. |

[Reconstruction from words](Reconstruction.md) · [All lengths in Lean](../../collection/Inside-Atlas/Play.lean#L69) · [One tilted control](Mixer.md) · [How to measure the strength](Routes.md)

## 3. What the starting state can hide

- [Arbitrary stationary entanglement](Entangled.md) is allowed in the previous distance bound for a unitary sender whose isolated state visits at most two independent directions. This removes the need for a product blank in that case.
- [A locally separating reference](Faithful.md) distinguishes every local operator under test. In that case Alice's state readings alone can exclude influence at larger distances on **every** input. Full trace readings give another route to the same bound.
- [Weak links](Tolerance.md) can accumulate into a perfect bit. A link acting only in a rare sector can be nearly invisible in a global average. Under a specified two-qubit promise, detecting a possible perfect bit by tick 32 requires 2,799 ideal probes for at most a 5% worst-case miss rate. At tick 1,024 it takes 2,864,480. These numbers depend on the state budget, available echo tests and the zero false alarm condition.

## 4. How to read the single proof

The [starting law](../../collection/One-Proof/InsideKernel/Law.lean#L107) uses composition, reversal, complex weights, multiplication on disjoint loops and positivity under finite exchanges. Its [finite representation](../../collection/One-Proof/InsideKernel/Law.lean#L257) is the common mathematical input. [AtlasLaw.one](../../collection/Inside-Atlas/AtlasLaw.lean#L39) obtains one matrix representation, then proves a [report](../../collection/Inside-Atlas/AtlasLaw.lean#L11) about that same representation. It includes a finite order for every chosen unitary tick, the reverse deadline, the route criterion and the range limit with supplied support data. [AtlasLaw.joint](../../collection/Inside-Atlas/AtlasLaw.lean#L51) carries the report into both sides of the earlier comparison theorem, including the equal-dimension case.

A single theorem can include implications with additional hypotheses. For example the calibration tests are conditions on the actions the observer can actually implement. The initial exchange law does not assert that any prescribed kit is available, or single out one physical tick. There is a concrete difference between reconstructing dynamics from a sufficiently rich table and deriving nature's dynamics with no such table.

**80 new Lean statements** were checked. The separate analytical results include the arbitrary-dimensional product-control proof, optimal control settings, finite-error strength estimate, sampling limits and stochastic readout. [Checks and transcripts](Checks.md) list each part and its evidence. All numerical data here are simulated or enumerated. This chapter contains no hardware results.

## 5. The next test of the framework

[Forecast a reverse response](Deadline.md) on an independently operated device. Use only forward overlaps and forward contrasts to set a lower bound before opening the reverse measurements. For the model to fail that test, even the upper confidence limit on every reverse reading through the deadline must lie below the certified lower bound. The experiment must also control drift, preparation error and any coupling to discarded degrees of freedom.

This is a test of the stated finite reversible model, consistent with ordinary quantum mechanics. It would not on its own establish which microscopic law governs nature. The next derivation must explain which elementary actions and which tick a physical observer can implement from within the same system. Selection of matter, interactions, spacetime, gravity, cosmological history, life and subjective experience remains unresolved at the level of a single universal derivation.
