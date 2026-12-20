# From a Switch to a Star

T02 · 2026-12-19 · Static spherical fluid

[Read the paper](source/paper.pdf) · [Download the original kit](Switch-to-Star-Research-Kit.zip) · [Reproduction guide](source/README.md)

**Can one local scale account for both how far a signal travels and how much a boundary stores in a star at rest?**

With the chosen scale equation and matter energy, spherical equilibrium reproduces the Tolman–Oppenheimer–Volkoff equations. For five simulated stars, every reported discrepancy on the finest integer grid was below 0.053%.

**Limits.** Spherical packing and the scale law are inputs. The two scalar fields can miss deformations outside spherical symmetry. The failure of a particular moving update is narrower than a general impossibility result. When the Clocks Move revisits it with moving boundaries.

**Where to check.** Sections 4–8 derive the equations and compare the numerical solutions. Sections 9 and 13–15 give the counterexamples.

## Follow the evidence

The [star solver](source/tov.py) supplies a reference for the [comparison table](source/comparison.csv). Agreement in equilibrium leaves the motion of the boundary undetermined.

[Paper source](source/paper.tex) · [Original file hashes](source/SHA256SUMS.txt) · [All indexed proof statements](../PROOFS.md)

### Selected statements in Lean

These files check parts of the mathematics. The full arguments and physical assumptions require separate review.

- [Coherence](source/Coherence.lean) · [audit of 5](source/Coherence-audit.txt)
- [Flux](source/Flux.lean) · [audit of 13](source/Flux-audit.txt)
- [Marginal](source/Marginal.lean) · [audit of 5](source/Marginal-audit.txt)
- [Order](source/Order.lean) · [audit of 7](source/Order-audit.txt)
- [Radial](source/Radial.lean) · [audit of 4](source/Radial-audit.txt)
- [TwoApart](source/TwoApart.lean) · [audit of 6](source/TwoApart-audit.txt)

Related reading · [What the Echo Can Prove](../01-echo/README.md) · [When the Clocks Move](../03-clocks/README.md)

[All 21 papers](../README.md) · [Results and corrections](../FINDINGS.md) · [Verification](../CHECKS.md)
