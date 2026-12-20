# How Far Apart Are Two Records?

T07 · 2026-12-19 · Statistical curvature

[Read the paper](source/paper.pdf) · [Download the original kit](Record-Distance-Research-Kit.zip) · [Reproduction guide](source/README.md)

**Can distances from one starting point reveal the curvature hidden by discarded records?**

Two families match every radial distance yet have opposite signs of statistical curvature at the centre. In three dimensions, eight exact comparisons between full and reduced records are necessary and sufficient in the worst case to recover the correction to half the scalar curvature. Nine suffice for three coordinate planes.

**Limits.** Each comparison returns a limiting coefficient. The count assumes a known frame and vanishing first derivatives of the hidden conditional probabilities at the point. It does not count individual trials. A travelling clock provides an independent test of whether the statistical distance measures space.

**Where to check.** Sections 3–6 give the examples and sharp count. Sections 10–14 treat the separate problem of identifying links over time. Sections 15–18 compare the ruler with clocks.

## Follow the evidence

The [eight comparisons](source/eight.py) concern statistical curvature. The [clock readings](source/reunion.csv) are carried into the next paper for a different test.

[Paper source](source/paper.tex) · [Original file hashes](source/SHA256SUMS.txt) · [All indexed proof statements](../PROOFS.md)

### Selected statements in Lean

These files check parts of the mathematics. The full arguments and physical assumptions require separate review.

- [Echo](source/Echo.lean) · [audit of 20](source/Echo-audit.txt)
- [Hidden](source/Hidden.lean) · [audit of 13](source/Hidden-audit.txt)
- [Local](source/Local.lean) · [audit of 4](source/Local-audit.txt)
- [Pair](source/Pair.lean) · [audit of 9](source/Pair-audit.txt)
- [Phase](source/Phase.lean) · [audit of 3](source/Phase-audit.txt)
- [Relay](source/Relay.lean) · [audit of 5](source/Relay-audit.txt)

Related reading · [The 1909 Test](../06-1909/README.md) · [Can Equilibrium Build a Ruler?](../08-equilibrium/README.md)

[All 21 papers](../README.md) · [Results and corrections](../FINDINGS.md) · [Verification](../CHECKS.md)
