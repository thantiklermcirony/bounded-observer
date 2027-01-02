# R592 · Which local changes would select the Einstein equation?

**Local research edition · 2 January 2027 UTC · Conditional mathematics and simulation**

[Overview](../Where-we-stand-R592.md) · [Interactive comparisons](../R592-pressure.html) · [Strict replay](../R592-replay.txt) · [Previous step](../Draft-R591/README.md)

**Start with [Pressure](Pressure.md).** Suppose total stress and curvature obey at least eight independent smooth local algebraic relations of the specified kind. Certain repeatable variations in pressure and shear then force $T=kG+\lambda g^{-1}$ with both coefficients constant on the tested region and $k\ne0$. The test only uses finite orders at each event. The ability to make the variations is a physical assumption. We give a realization in a known theory and an analytic counterexample to a weaker test.

## Reading routes

| Question | Main argument | Supporting calculations |
|---|---|---|
| How does the finite pressure test work? | [Combined theorem and counterexample](Pressure.md) | [Patch.lean](Patch.lean) · [Pressure ranks](pressure.txt) |
| How many orientations suffice for an implicit relation? | [38 resolving orientations](ThirtyEight.md) | [Integer certificate](orientations.py) · [Replay](orientations.txt) |
| Can a closed universe supply these preparations? | [Four fields, compact examples and a global obstruction](Constraints.md) | [Preparations and four background evolutions](constraints.txt) |
| Can we allow two unknown stress components at fixed curvature? | [Simultaneous lift and an alternative high-order route](Relation.md) | [Mixed derivative tests](relation.txt) |
| Can a massive vector or spinor replace a scalar? | [Stress span and preparation costs](Vector.md) | [Monomial checks](vector.txt) |
| What does a single probe require? | [Codazzi equation, orbit argument and analytic kernel](One.md) | [Exact ranks](orbit.txt) · [Polarization](Front.lean) |
| What can light and gravitational fronts tell us? | [Nine ideal normals or four contacts](Front.md) | [Tensor checks](front.txt) |
| How can timing conceal a varying response? | [Isotropic background, propagation, timing and cancellation](Sky.md) | [Numerical controls](sky.txt) |
| Can a single local port read the earlier quantum signal? | [Stationary receiver](Collector.md) | [CPU Aer and NumPy](collector.txt) |

## Hypotheses are alternatives

* **Pressure route.** Use [Pressure](Pressure.md) with [ThirtyEight](ThirtyEight.md), including its resolving, repetition and first tangential derivative conditions. The proof uses sections 3–5 of [Relation](Relation.md), without its high-order probe count. The separate ten-orientation result in [Constraints](Constraints.md) assumes a trace-free graph.
* **Source route.** Replace pressure controls by the independent first and spare probe experiments of [R591](../Draft-R591/Response.md). [Relation](Relation.md) handles implicit laws in this version. For its count, one responding Proca companion gives sufficient order 54 and a classical Dirac companion gives 63, checked in [pressure.py](pressure.py). The 46 and 55 in [Vector](Vector.md) concern the explicit graph. Nonzero coupling needs a separate witness on this route.
* **One probe.** Keep the explicit graph. Generic curvature rank throughout a dense subset or agreement on the specified fronts gives two ways to finish [One](One.md). [Sky](Sky.md) studies what the weaker necessary conditions alone allow on an exceptional background. A varying coefficient there would conflict with the stronger routes if their premises were established.
* **Finite receiver.** The [one-port protocol](Collector.md) operates on four specified rails with a supplied controller. The pressure theorem does not follow from the receiver or from a quantum circuit replay.

## Reproduce

Run in this directory with assertions enabled. The base command checks the manifest and all numerical scripts except the Aer receiver. In a matching Mathlib environment point the environment variable QISKIT_PYTHON at the separate local Qiskit interpreter for the full comparison.

    python -B verify.py
    python -B verify.py --strict --qiskit --lean

Reference environments use Python 3.11.9 with NumPy 2.3.3, a separate Python 3.11.9 with Qiskit 2.6.3, Aer 0.18.4 and NumPy 2.4.6, and Lean with Mathlib 4.37.0-rc2. The scripts require no hardware jobs. Non-strict mode reports transcript differences. Strict mode also checks the text output. Each calculation has a same-named .txt file. [Front.lean](Front.lean) and [Patch.lean](Patch.lean) check thirteen algebraic steps with the printed axiom reports. The general geometric, analytic and operational proofs are on paper. The rank certificates run in Python. Different implementations may alter floating-point transcripts.

## Open tests

The central gap is whether one autonomous physical dynamics of bounded records has the geometry, local relation and state controls assumed here. In particular, vary the preparation subject to the full stress of the source, controller and compensators. The next proof must either produce those degrees of freedom or calculate the missing ones. It must justify why extra fields, memory and higher derivatives can be excluded on the tested scales. No empirical confirmation, complete Lean derivation, microscopic particle selection or proof of a theory of everything is claimed.
