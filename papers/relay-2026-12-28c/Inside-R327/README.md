# What must be prepared for a surprise to come on time?

**Daniel John Murray · The Bounded Observer · R327 · 28 December 2026 · Working study for review**

[Checks and replay](Checks.md) · [Inventory](SHA256SUMS.txt)

A counter that waits for the sixth tick needs both space and a starting position. The second requirement makes a measurable difference.

[The delayed disagreement theorem](Delay.md) bounds the initial entropy deficit of a finite hidden memory. If a fixed unitary device reproduces a target unitary exactly for the first five ticks and fails its Bell comparison with probability 75% on tick six, its launch needs at least **1.939 bits of order** relative to the uniform state, rounded to the nearest thousandth. An eight-level construction attains the exact bound. The proof also gives a sharp limit for every prescribed launch spectrum.

[Allow earlier errors](Noise.md) · [Test with a finite number of readings](Design.md) · [Synthetic checks](delay.txt)

## A separate test in space

[How far must an edge reader see?](Stair.md) asks what an observer can infer from a fixed number of consecutive steps along a digitized boundary. No fixed range gives the exact prescribed length for all slopes in this model. Eight columns suffice for 0.1% worst-case accuracy. Seven cannot achieve it. [Calculation](stair.txt)

These are two different questions. The first fixes the tick and varies the launch. The second fixes a target length and varies the reader. The shared lesson is to specify what the observer can prepare or access before claiming the observed regularity determines the law.

Twelve Lean statements cover subspace growth and scalar estimates. The quantum interpretation, finite-error argument and geometric theorem are written proofs. The examples are synthetic. This study does not derive a fundamental dynamics, a physical energy price, a choice of metric or an account of human experience.
