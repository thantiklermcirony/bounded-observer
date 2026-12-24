[All studies](../README.md) · [Original source](../../../papers/records-2026-12-25/Inside-R125/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# The fifth reader

**Daniel John Murray · Bounded Observer R125 · 25 December 2026 · Research in progress**

[Try the six experiments offline](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R125/index.html) · [Replay the calculations and Lean checks](Checks.md)

A pair of spins carries one sign that neither spin reveals alone. Sixteen registers record it. Each gets the sign right three times out of four. Pick any four registers, compare them with the true sign, and their entire distribution agrees with four independent readings.

**Could the majority be right on every trial?** Yes. **What changes if every group of five also passes?** A tie or defeat becomes unavoidable, with a sharp minimum probability of **1 in 9,360**. With all sixteen errors independent, the probability rises to **2.713%**.

The bound concerns a strict majority. A decoder that knows the preparation can sometimes do better, even reading a unanimous vote backwards.

## A route through the results

| Question | Result and derivation |
|---|---|
| Where does the fifth reading enter? | [Exact experiment](Copies/README.md) constructs three distributions and proves the tradeoff between a detectable fifth-order discrepancy and majority failure. |
| Is sixteen special? | [Threshold theorem](Copies/Threshold.md) gives the limiting fraction of a large population that can pass every joint independence test while a correct majority is certain. At 75% accuracy the boundary is 13.3975%. The theorem separates the two strict sides. |
| What does preparation cost? | [Resource bounds](Copies/Cost.md) and [entropy rate correction](Copies/Expansion.md) count initially clean bits under free randomized permutations. A 4,096-reader construction saves 842 clean bits while matching independence through order 64. Its global total variation from independent records is below $2^{-111}$. |
| Can one device record two incompatible questions? | [Joint measurement](Copies/Joint.md) treats one qubit and two groups of sixteen, one per perpendicular axis. At 75% average accuracy the minimum average probability of two readers in the scored group being wrong together is $7/60$. Independent identical errors give $1/16$. |
| When do the readouts agree on one question? | [Common axis](Selection/README.md) and [calibration](Selection/Calibration.md) show that above 85.3553…% success for two distinct recipients per sharp question, one projective measurement with copying can meet all the guarantees. Other statistics can still differ. |
| What carries the sign? | [Moving writer](Transit/README.md), [speed](Transit/Speed.md), [forces](Transit/Bonds.md) and [the loop](Transit/Loop.md) describe a single excitation in a finite chain. Mechanical response can be identical for both signs while interference reveals the sign. |
| Can gravity reveal a record? | [Homogeneous cell](Root/README.md), [matter and pressure](Root/Matter.md) and [cost of reversal](Root/Price.md) give a counterexample and a necessary action bound. [Correlations](Root/Correlations.md) holds the writer fixed. Even with its load history, four named pointers can miss the difference. Five can reveal it with the true sign available. Six suffice when a fair sign is hidden. |
| Can we recover the count? | [Count meter](Root/Echo.md) changes the coupling so each pointer contributes to the density. The model gives a coherent measurement and a test against a purely classical count relay. [Inverse problem](Root/Inverse.md) asks which laws give the same signal. |

## What the clock adds

Two adjustable loads enter the material density additively. If the generator is affine in that density, the contributions cancel in a mixed phase comparison. A nonlinear generator can leave a measurable interaction. Two opposite pulses of an expanding square-root model let a 17-level meter distinguish all seventeen counts. At exact calibration, the analytic error bound is below $7.86\times10^{-20}$. A 1% pointer scale error raises the worst simulated count error to 2.08%.

A separate experiment with a single pulse tests the response law. For a square root, the calibrated mixed-derivative ratio $F''F''''/(F''')^2$ is **5/3**. Fixed linear gains and independent local phases cancel. An exact value throughout an interval identifies a square root of an affine argument up to an additional affine term. A finite list of measurements admits other laws. A direct quantum interaction can imitate the coherent probe.

## What remains open

These mathematical results assume quantum probabilities and specified operations. The statistical construction, spatial chain and homogeneous gravitational model answer different questions. The repeated number 85.3553…% follows from the same algebraic contrast and supplies no independent evidence for a common physical cause.

The next test is to include the clock, switching mechanism, reference and final comparison in the same constrained dynamics. Does changing physical clocks preserve the mixed phase when the same physical events are compared? Unification in a local relativistic system and physical confirmation remain open.
