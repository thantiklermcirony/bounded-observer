# Can Equilibrium Build a Ruler?

T08 · 2026-12-19 · Gas and ray models

[Read the paper](source/paper.pdf) · [Download the original kit](Equilibrium-Ruler-Research-Kit.zip) · [Reproduction guide](source/README.md)

**Can a gas in thermal balance tell an observer which distances agree with a moving clock?**

Different energy laws can give identical equilibrium readings. In the model gas, if the leading collision entropy term vanishes after three independent temperature disturbances, sufficiently varied collisions with a common target force one quadratic relation between squared energy and momentum for all participating species. In the corresponding ray model, six exact yes-or-no probabilities at a known drift determine the spatial ruler. Five cannot guarantee it.

**Limits.** The extra condition concerns a disturbed gas with smooth, strictly convex energies and controlled preparation. Applying the detector result requires access to rays obeying that law. Each probability can require many trials. The clock comparisons use synthetic data.

**Where to check.** Sections 1–3 and 5 for the gas, 7–8 for the six probabilities and 12–13 for clocks and counting errors.

## Follow the evidence

The [input clock data](source/clock-data.csv) are the previous simulation. Treat the [new comparison](source/match.py) as a check of consistency on the same examples.

[Paper source](source/paper.tex) · [Original file hashes](source/SHA256SUMS.txt) · [All indexed proof statements](../PROOFS.md)

### Selected statements in Lean

These files check parts of the mathematics. The full arguments and physical assumptions require separate review.

- [Clocks](source/Clocks.lean) · [audit of 6](source/Clocks-audit.txt)
- [Collisions](source/Collisions.lean) · [audit of 9](source/Collisions-audit.txt)
- [Records](source/Records.lean) · [audit of 9](source/Records-audit.txt)
- [Scale](source/Scale.lean) · [audit of 5](source/Scale-audit.txt)

Related reading · [How Far Apart Are Two Records?](../07-distance/README.md) · [What Survives a Collision?](../09-collisions/README.md)

[All 21 papers](../README.md) · [Results and corrections](../FINDINGS.md) · [Verification](../CHECKS.md)
