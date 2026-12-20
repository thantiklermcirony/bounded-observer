# The 1909 Test

T06 · 2026-12-19 · Retrospective calculation

[Read the paper](source/paper.pdf) · [Download the original kit](1909-Test-Research-Kit.zip) · [Reproduction guide](source/README.md)

**Using astronomical numbers available before 1910, how much would the model bend starlight at the Sun’s edge?**

In a static spherical exterior, two changes of observer under the proposed information rule, together with asymptotic flatness, select the Schwarzschild exterior. With the 1905 inputs, the leading deflection is 1.742 arcseconds versus 0.871 from the clock effect alone.

**Limits.** This was a retrospective calculation designed with the later results known. It assumes light follows the metric and requires boundary entropy calibrated through fourth order in radius. Even correlations tending to zero can change the answer if they decay too slowly.

**Where to check.** Sections 2–5a treat preparation cost separately. Sections 6–9 set the information condition and give a counterexample. Sections 10–13 derive the exterior, bending and timing comparisons.

## Follow the evidence

The [calculation](source/sky.py) and [values](source/sky.csv) make the two bending contributions inspectable. The paper uses historical inputs in a modern argument.

[Paper source](source/paper.tex) · [Original file hashes](source/SHA256SUMS.txt) · [All indexed proof statements](../PROOFS.md)

### Selected statements in Lean

These files check parts of the mathematics. The full arguments and physical assumptions require separate review.

- [Contrast](source/Contrast.lean) · [audit of 14](source/Contrast-audit.txt)
- [Cost](source/Cost.lean) · [audit of 13](source/Cost-audit.txt)
- [Exterior](source/Exterior.lean) · [audit of 10](source/Exterior-audit.txt)
- [Lift](source/Lift.lean) · [audit of 6](source/Lift-audit.txt)

Related reading · [The Third Return](../05-return/README.md) · [How Far Apart Are Two Records?](../07-distance/README.md)

[All 21 papers](../README.md) · [Results and corrections](../FINDINGS.md) · [Verification](../CHECKS.md)
