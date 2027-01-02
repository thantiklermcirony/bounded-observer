# R563 · What a finite observer can discover about its own network

**2 January 2027 · Local working edition · [Reading order](Draft-R563/README.md) · [Main argument](Draft-R563/Threshold.md) · [Replay](R563-replay.txt)**

Imagine three marks on a sheet. Under one rule, making the marks more consistent eventually puts all three on top of each other. In the model tested here, adding enough layers keeps the marks apart. A reader that lives on those same connections can test how close the marks are to obeying a common rule. The better separated marks can leave the reader waiting longer to discover a small disagreement.

## The result to challenge first

Use the [original five-door model](Draft-R560/Microscopic.md) with the whole determinant and three colors. Let the layer count grow in proportion to the base-two logarithm of the total consistency penalty coefficient. The estimated transition is pinned between **0.01485752 and 0.01498241** for that ratio, in the large-penalty limit. The exact formula is a maximization over phase triples. The numerical maximizer remains unknown. This is a theoretical threshold for a family of models. It is not a dimension, a measured constant or evidence for a particle.

| With ratio strictly below the threshold | With ratio strictly above it and below 1/4 |
|---|---|
| Relative doors approach scalar matrices | Three distinct joint phase vectors survive |
| Mean of the limiting scaled error law is 8 | Mean of the limiting scaled error law is 9 |
| Waiting scale grows as the square root of the penalty coefficient | Waiting scale grows proportionally to the penalty coefficient |

The [reader](Draft-R563/Inside.md) uses one known starting position, fully mixed internal registers, protected storage, random mixing at two ports and reversible pulses. With selective access and timed sampling, [the first possible alarm](Draft-R563/Response.md) measures the actual ring action up to a known factor. Without those timing and selection controls it can still detect a failure of the common alphabet. A missing alarm after a finite time is inconclusive. The [three-color calculations](Draft-R563/threshold.txt) check the original matrices and example perturbations. No equilibrated transition or physical experiment has been recorded.

## What changed after reviewing the other notes

* The [alternative determinant](Draft-R563/Phase.md) has a defensible phase calculation under a specified regulator, including a logarithmic exception for odd size. It leaves out the extensive bulk factor of the original stack. [Keeping that factor](Draft-R563/Scale.md) changes the conclusion.
* [Equal growth](Draft-R563/Comparison.md) does not force the dictionary between two observers to preserve neighbors. A phase-difference identity works on one circle too. The regular quadratic calculation alone does not rule out every gravitational mechanism.
* [Perfect fresh reports](Draft-R563/History.md) in an isolated reversible reader need room for all histories. Correlations before a reset count. This refines the proposed argument for an entropy deficit and gives no cosmological initial condition.

## Research decision

Keep the original determinant and test whether separated records can form a growing operational geometry. Three distinct points alone cannot establish a four-dimensional world. Quantify the number and location of distinct phase groups as the number of colors grows. Require a decoder that preserves nearby moves across readers. The decisive failure would be a model that produces many distinct labels but cannot support a common local geometry. A second target is a finite-parameter equilibrium test that can distinguish the two laws above despite slow mixing.

The earlier [R562 paper](Draft-R562/paper/SharpLifetimes.pdf) on quantum channels remains separate. This archive includes R560 through R563 so that the dependencies are available offline. Fourteen new Lean declarations check specified parts. The central transition and waiting-time theorems are written proofs pending independent review. The construction assumes quantum dynamics, link structure, mixing, the spin tables and a special initial position. It leaves open the physical choice of dynamics, spacetime, gravity, matter, cosmic history, life and subjective experience. No new publication or submission accompanies this edition.
