# The Thirty-Fourth Carrier

T10 · 2026-12-19 · Many-carrier threshold

[Read the paper](source/paper.pdf) · [Download the original kit](Stable-Observer-Research-Kit.zip) · [Reproduction guide](source/README.md)

**Can a memory keep working even when a group of its carriers can release energy by emitting a pair?**

A model memory records recoil and returns to service. In a separate example at momentum 3 per carrier, energy and momentum forbid pair emission for up to 33 carriers. An explicit configuration balances both at 34. In the wave model, protection against all tested pairs near the two speed limits on each of three independent axes forces one drift and one spatial geometry.

**Limits.** The threshold depends on the model and the chosen momentum. The geometry result requires independent carriers that can share recoil, a wave generator linear in momentum plus a constant, and access to all relevant pair momenta. The six limiting velocities describe entire families of preparations.

**Where to check.** Sections 1–2 for memory, 5–6 for the exact threshold, 7–12 for shared recoil and geometry and 13–14 for ambiguities and finite tests.

## Follow the evidence

The [carrier threshold](source/threshold.py) and [working memory example](source/observer.py) address different meanings of stability.

[Paper source](source/paper.tex) · [Original file hashes](source/SHA256SUMS.txt) · [All indexed proof statements](../PROOFS.md)

### Selected statements in Lean

These files check parts of the mathematics. The full arguments and physical assumptions require separate review.

- [Crowd](source/Crowd.lean) · [audit of 8](source/Crowd-audit.txt)
- [Memory](source/Memory.lean) · [audit of 9](source/Memory-audit.txt)
- [Prices](source/Prices.lean) · [audit of 7](source/Prices-audit.txt)
- [Sharing](source/Sharing.lean) · [audit of 4](source/Sharing-audit.txt)

Related reading · [What Survives a Collision?](../09-collisions/README.md) · [Can a Record Catch the Fastest Signal?](../11-signal/README.md)

[All 21 papers](../README.md) · [Results and corrections](../FINDINGS.md) · [Verification](../CHECKS.md)
