# When the Clocks Move

T03 · 2026-12-19 · Moving spherical boundary

[Read the paper](source/paper.pdf) · [Download the original kit](Moving-Clocks-Research-Kit.zip) · [Reproduction guide](source/README.md)

**Can a clock carried by a contracting layer tell how much energy enters the region inside it?**

With the assumed spherical mass formula, echoes from both directions and area readings recover enclosed mass. A simulated rival matches equilibrium, total mass and small vibrations, yet at one layer its mass gain falls about 3.6% short of the pressure work.

**Limits.** The local work argument assumes a specific response to displacements. How the Star Answers, section 6, later shows that the strong rival permits faster-than-light or nonreal sound speeds in other states. The 3.6% example remains a test of the measurement method.

**Where to check.** Sections 1–4a give the assumptions and equations, 8–9a compare the echoes and work, and 10–13 revisit the earlier moving-boundary problem.

## Follow the evidence

Read [the rival](source/rival.tex) with the [subsequent sound check](../04-sound/source/evidence.tex#L63). The [work table](source/work_test.csv) records the synthetic distinction.

[Paper source](source/paper.tex) · [Original file hashes](source/SHA256SUMS.txt) · [All indexed proof statements](../PROOFS.md)

### Selected statements in Lean

These files check parts of the mathematics. The full arguments and physical assumptions require separate review.

- [Balance](source/Balance.lean) · [audit of 6](source/Balance-audit.txt)
- [Current](source/Current.lean) · [audit of 6](source/Current-audit.txt)
- [Diamond](source/Diamond.lean) · [audit of 3](source/Diamond-audit.txt)
- [Faces](source/Faces.lean) · [audit of 9](source/Faces-audit.txt)
- [Gravity](source/Gravity.lean) · [audit of 10](source/Gravity-audit.txt)
- [Lift](source/Lift.lean) · [audit of 6](source/Lift-audit.txt)
- [Mixed](source/Mixed.lean) · [audit of 2](source/Mixed-audit.txt)
- [Sampling](source/Sampling.lean) · [audit of 6](source/Sampling-audit.txt)
- [Shell](source/Shell.lean) · [audit of 7](source/Shell-audit.txt)

Related reading · [From a Switch to a Star](../02-star/README.md) · [How the Star Answers](../04-sound/README.md)

[All 21 papers](../README.md) · [Results and corrections](../FINDINGS.md) · [Verification](../CHECKS.md)
