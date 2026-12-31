# Can everyone be right in pairs and wrong together?

**Bounded Observer · R513 · 31 December 2026 · Research notes for review**

[Try the four-site example](R513-network.html) · [Read the proof guide](Draft-R513/README.md) · [Read the counterexample](How-long-can-agreement-last.md) · [Replay receipt](R513-replay.txt)

Suppose you check six distances drawn on four surveyors' separate maps. Each surveyor can redraw the same landmark in a different place and make an individual route fit. A common map has a harder job. It must use the same landmark each time. Our calculation concerns the consistency of quantum comparisons. The maps are only an analogy.

## The test

Four sites have a separate check on each of the six links. Each check favors opposite directions. Keep the same direction at a given site across every use. At an allowed mismatch of **½**, every one of the seven simple loops can be fitted separately. Fitting all the links at once requires at least **⅔**. The proof is short. At the smaller limit, each pair of unit vectors would have dot product at most $-1/2$. The squared length of the four vectors' sum would then be at most $4-6=-2$. A common fit is impossible. Four directions to the corners of a regular tetrahedron attain the true threshold.

The hard part is justifying why the measured record comparisons obey this vector constraint, and showing which vector solutions can be realized. The [network proof](Draft-R513/Network.md) does both under the stated pair assumptions. The mismatch is a dimensionless cost in this example. These fractions are neither confidence scores nor physical constants.

## What exact agreement would buy

For completely connected qubit records with a common comparison rule, the stated assumptions and exact agreement give an algebra for all the qubits at once. The [capacity result](Draft-R513/Capacity.md) says that the neutral self-comparison mean has an upper limit of $b\le 2^{-n}$ for $n$ sites. That limit halves with each additional site. There is no assertion about the ratio of two arbitrary measurements made on different devices.

## The strongest objection survives

We still assume that the same comparison laws work on inputs assembled from different partners. A competing model can have a positive comparison table and match all individual pairs while failing that requirement. The [supplement](How-long-can-agreement-last.md) shows how to hide the failure from every three-input comparison, and then how four inputs expose it. With more sites the first revealing test can be delayed still further.

This gives a practical stopping rule for a specified finite comparison model. Start with a basis of reachable records. Test the two output branches of every basis pair against the current span, including self-comparisons of independently repeated outputs. A squared norm larger than the projection prediction reveals a new direction. Add it and repeat. At exact equality for all basis pairs, bilinearity makes the span closed under every finite comparison tree. In finite dimension the list can grow only finitely many times. This uses R511's positive comparison form and stationary branches. Physical noise prevents an inference of exact zero, and extra gates or uncontrolled apparatus memory need separate tests.

The new branch is relevant to the broader programme because it supplies a way to challenge shared meaning. It leaves the origin of the common rule open. No new laws of spacetime, matter or experience follow from these notes.

Six supporting Lean statements, two numerical suites and the independent supplement are provided. The full mathematical reconstructions remain written arguments. All examples are synthetic. No hardware data or external scientific review have been obtained.
