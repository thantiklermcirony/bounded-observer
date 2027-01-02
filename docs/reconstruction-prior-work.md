# Prior work on reconstruction from closed trips

**2 January 2027 · Editorial clarification for the December papers**

The December papers asked whether the reconstruction result was already known. The current edition withdraws any suggestion of priority for the general reconstruction principle. An earlier treatment by Jacob McNamara and Zhencheng Wang was posted on 1 July 2026. See [*Wormholes as red herrings*, Theorem 1.1, §§4 and 6.1](https://arxiv.org/pdf/2607.01322) and the [submission record](https://arxiv.org/abs/2607.01322).

## What to compare

McNamara and Wang reconstruct a unitary functorial quantum field theory under assumptions on closed-manifold partition functions, including reflection positivity. They establish uniqueness up to unitary isomorphism. The one-dimensional example is especially relevant here.

| In the Bounded Observer formulation | Point of comparison in their formulation |
|---|---|
| A closed trip and its numerical weight | A closed line with sources and its partition function |
| Multiplication for separate loops | Factorization on disjoint components |
| Reversal, gluing and a nonnegative form for mixtures with exchanged endpoints | Reflection and positivity under cutting and gluing |
| A finite matrix for each allowed trip and a trace for each loop | A one-dimensional reconstruction with a state space at a cut |

This is a comparison of mathematical structure. A full identification of the allowed sources, boundaries and compositions in the two presentations would require a dictionary in both directions. The Lean development in this repository treats a specified finite-record formulation. It does not formalize the general field-theory theorem.

## What readers can check here

* [Original law and proof](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) and [December exposition](../papers/one-law-2026-12-17/THE_ONE_LAW.md). Read the first item of the priority discussion in §17 with the clarification above. The dated sources are preserved.
* [R553](../papers/relay-2027-01-01b/Draft-R553/Flags.md) asks which comparison operations impose the record condition. [R554](../papers/relay-2027-01-02/Draft-R554/Markers.md) tests whether separate calibrations suffice for joint responses.
* [R570](../papers/relay-2027-01-02/Draft-R570/Clock.md) asks which interventions distinguish programs with identical returns.

The reconstruction result alone leaves the physical realization of the operations and the selection of a dynamics open.
