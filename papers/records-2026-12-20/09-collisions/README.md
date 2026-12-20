# What Survives a Collision?

T09 · 2026-12-19 · Swaps and recoil

[Read the paper](source/paper.pdf) · [Download the original kit](Energy-Flow-Research-Kit.zip) · [Reproduction guide](source/README.md)

**If collisions conserve energy and momentum, must they also preserve the flow of energy?**

A reversible gate preserves both totals and equilibrium while changing the energy current. In a smooth, strictly convex gas model, ruling out work gains from specified pair swaps after a controlled disturbance selects a shared energy law. A separate wave argument obtains a common quadratic law after removing drift by testing the energy left after recoil.

**Limits.** The swaps require access to the prepared gas and a work store. The wave proof assumes strict finite propagation, waves travelling both ways and no surplus along an unbounded sequence of source momenta for each excitation. An energy budget alone gives no emission rate.

**Where to check.** Sections 1–2 for the gate, 4–5 for the swap test, 10 and 17–18 for the wave proof and 19 for the threshold example.

## Follow the evidence

Inspect the [stream example](source/stream.py) and [recoil study](source/recoil.py) separately. The allowed operations change between them.

[Paper source](source/paper.tex) · [Original file hashes](source/SHA256SUMS.txt) · [All indexed proof statements](../PROOFS.md)

### Selected statements in Lean

These files check parts of the mathematics. The full arguments and physical assumptions require separate review.

- [Boundary](source/Boundary.lean) · [audit of 8](source/Boundary-audit.txt)
- [Longitudinal](source/Longitudinal.lean) · [audit of 7](source/Longitudinal-audit.txt)
- [Recoil](source/Recoil.lean) · [audit of 6](source/Recoil-audit.txt)
- [Work](source/Work.lean) · [audit of 11](source/Work-audit.txt)

Related reading · [Can Equilibrium Build a Ruler?](../08-equilibrium/README.md) · [The Thirty-Fourth Carrier](../10-carriers/README.md)

[All 21 papers](../README.md) · [Results and corrections](../FINDINGS.md) · [Verification](../CHECKS.md)
