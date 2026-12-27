# R264 · What can seven records recover?

**Daniel John Murray · The Bounded Observer · Local research edition · 27 December 2026 UTC**

[Open the interactive comparison](index.html) · [Delivery and the switch](Delivery.md) · [Formal source](Record.lean) · [Replay](Checks.md)

What does it take to learn something from an earlier emission if the evidence is spread across several records? This study combines the independent ten-qubit example *Names behind the edge* with the first-contact model from R263. The link is conditional on transferring an internal label unchanged and knowing which labels arrived.

## Three results to inspect

1. **Access.** For the eighth output in the stated ten-qubit preparation, six earlier outputs can supply a Bell partner with probability above 95%. Five cannot. Seven permit approximately 98.85265%. [How the bounds work](Turns.md) and [the numerical comparisons](dual.txt).
2. **Delivery.** At equal individual reliability, shipping all seven together gives better recovery when delivery is poor. Independent delivery wins above approximately 77.48%. The change occurs only once for the computed signs. [The proof and timing conditions](Delivery.md) and [all numerical thresholds](delivery.txt).
3. **Effort.** Strong two-body interactions can preserve an [exact decoder using twice as many gates as outputs](Parity.md). A different construction gives an [explicit cost when the preparation is known](Effort.md). A [uniformly random state](Typical.md) can be easy to recover in principle and very expensive in gates.

## A correction shared with the other investigation

Changing the earlier outputs changed one fixed joint test dramatically. Their best recovery probability is invariant under a known unitary, and every measurement restricted to the other registers is unchanged. The other investigation incorporated this correction. No communication through a causal boundary has been demonstrated.

[The scalar score audit](Bounds.md) uses the original ten reported rows and their displayed precision. [The subset study](turn.txt) regenerates one state from its specified preparation. The new results concern one target qubit at a time. No assumption of simultaneous recovery of several partners has been made.

## Status

These are model calculations. The example is a finite quantum circuit. It contains no gravitational horizon, physical falling observer or field equation. The cost of preparing a state, the access needed to use it and the time needed to retrieve it must all be specified before interpreting the bounds as physical predictions. The 39 selected Lean statements cover specified algebraic steps. The analytic arguments and numerical instances require separate review.
