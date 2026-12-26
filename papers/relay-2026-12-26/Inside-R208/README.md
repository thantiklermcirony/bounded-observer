# What can a laboratory inside the world learn?

**Daniel John Murray · The Bounded Observer · R208 · 26 December 2026 · Ongoing research**

[Explore two experiments offline](index.html) · [Numerical results](Tests.md) · [Reproduce the work](Checks.md)

A clock, a detector and the particle under study all obey physical laws. Usually, an observer trying to identify the particle's law gets to take the other two for granted. **How much can the observer still learn when some of the instrument's own workings are unknown?**

## Start with a difference no pair can see

Imagine two four-level systems with the same energy levels. An observer can connect through three specified transitions. Give the observer any two. Every allowed experiment on that pair agrees in the two systems. Even an unlimited number of repeats cannot help. The reason is precise. The signs of the basis states can be renamed to make one system look exactly like the other through those contacts.

Connect all three and the transitions form a closed path with an internal link. Its sign survives every consistent renaming. A fixed device can now store the answer on a spin. A sufficiently long exit gives **over 99% correct decisions throughout a specified waiting window** in the model. Shorten the exit and the answer can disappear. [Derivation and controls](Triangle.md)

There is an experimental point of comparison. In two real superconducting circuits a particle had two routes to the same site. With separately measured link strengths the standard interference calculation distinguishes the reported loop signs from their reversals. [See the data and the misses](LoopData.md). Those experiments did not implement our spin memory.

## The main argument

Read the following as a sequence of implications. Each step states the additional physical information it needs.

1. **Get complex correlations from local records.** [Fixed probes](Static.md) assumes a quantum system with a positive energy generator, a ground state and specified bounded contacts. All probe couplings stay on. Only finitely many probes are prepared in each experiment. A family of binary records determines the ground-state correlations in every order.
2. **Learn the instrument's scale.** [Calibration](Calibration.md) replaces known couplings, separate clock readings and quarter-turn preparations with a known design, unknown geometric strength ratios and two real measurement bases. The common read time may be random under the stated independence and tail conditions. The probes determine its distribution and the target dynamics in units of the root mean square time. The absolute unit remains free. A [worked inversion](Tests.md) separates two unknown times and recovers opposite responses hidden in the average.
3. **Identify what the observer can reach.** [Reconstruction](World.md) identifies the accessible quantum system up to a unitary change of basis. If translated single insertions and the vacuum span that space, correlations through order three suffice. Recovering the clock distribution can require many additional probe slots. Invisible sectors remain unrestricted.
4. **Compare laboratories.** [Energy cone](Cone.md) starts with additive displacement labels and one positive time direction. If matched records cover the energy signs and the frame changes are sufficiently rich, a full-dimensional cone of stable directions has Lorentzian shape, up to scale. The dimension of spacetime is an input.
5. **Ask whether this is also the boundary of influence.** [Signal cone](Signal.md) requires those comparisons to carry whole local algebras to their named regions. Add exact commutation of sufficiently distant rooms on one plane. The closed convex cone of future response directions at unbounded distances equals the energy cone. A nontrivial local vacuum response must reach arbitrarily far. Its size may be too small for a real detector.
6. **Read a clock scale from matter.** [The first excitation](Threshold.md) assumes a unique translation-invariant vacuum and enough local operators to reach the space. The energy and momentum spectrum must fill the whole future cone if there is no gap. With a positive gap, its square as measured along different time directions determines the metric in clock units. The total spectrum contains every invariant mass above twice the first threshold. Extra particles can remain hidden in that continuum.

Steps four through six use a common displacement and region dictionary, including the relation of each local clock unit to its displacement labels. Calibration within a single device does not establish the dictionary or the frame comparisons. A large symmetry group **alone** can leave only a single ray of positive time. [The counterexample](Signal.md) shows why the interior condition matters.

## How could the apparatus operate?

* [Clock](Clock.md) uses moving packets on local chains to execute an ordered finite list of gates while an unknown target evolves. The positive Hamiltonian needs no operator switching during the trial. Clock bandwidth, gate design and prepared packets are supplied.
* [Exchange](Exchange.md) addresses R207's preparation problem in a massive field theory. Under the listed assumptions a sequence of linear local couplings exchanges a selected packet with a register. The implementation requires shared phase information, a particular particle spectrum and sufficient time for communication.
* [One extra site](Example.md) gives a second, autonomous graph model. A single added site converts the limiting spin reading into a linear measure of contact energy, even with a bounded hidden network. Equal path lengths lose that information.

These are complementary constructions. They do not establish that a single relativistic field creates the apparatus, prepares the initial state and fixes its own couplings.

## What this rules out

An exact match of the complete ideal records rules out two inequivalent dynamics on the accessible space **within the specified class**. A match of finite noisy records does considerably less. One of the worked calibration settings needs about 14 billion trials on average for a single useful coincidence. Exact knowledge of the records is a strong assumption.

The remaining selection question is why a world with internally reproducible records should have one particular matter content, interaction law and gravitational coupling. No selection theorem is claimed here. [The verification inventory](Checks.md) separates 106 Lean declarations, eight numerical programs and the arguments still on paper.
