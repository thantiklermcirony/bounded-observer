# The Third Return

T05 · 2026-12-19 · Finite walks and spherical gravity

[Read the paper](source/paper.pdf) · [Download the original kit](Third-Return-Research-Kit.zip) · [Reproduction guide](source/README.md)

**How long can two networks return identical echoes while carrying long waves at different speeds?**

For a lossless, translation-invariant walk of finite range with d internal states per site, exact returns through tick d at one port fix all later returns there. The wait can be necessary for d ≥ 3. In the three-state example, the central click probability at tick three is 1/4 in one world and zero in the other.

**Limits.** This needs amplitudes with a phase reference at every reachable displacement. Invisible modes remain unconstrained. A separate route to spherical gravity adds a mass rule, scale comparisons and work balance. The energy argument for work requires calibrated costs and accessible dilute states.

**Where to check.** Sections 2–5 prove the waiting bound. Sections 7–9 reconstruct a radial ruler and test the mass law. Sections 10a–11 cover hidden modes, pressure work and the moving fluid equations.

## Follow the evidence

Compare the [third tick](source/third.csv) with the [energy study](source/energy.csv). One concerns return amplitudes and the other adds calibrated preparation costs.

[Paper source](source/paper.tex) · [Original file hashes](source/SHA256SUMS.txt) · [All indexed proof statements](../PROOFS.md)

### Selected statements in Lean

These files check parts of the mathematics. The full arguments and physical assumptions require separate review.

- [Crowd](source/Crowd.lean) · [audit of 10](source/Crowd-audit.txt)
- [Energy](source/Energy.lean) · [audit of 6](source/Energy-audit.txt)
- [Moments](source/Moments.lean) · [audit of 25](source/Moments-audit.txt)
- [Reach](source/Reach.lean) · [audit of 17](source/Reach-audit.txt)
- [Ruler](source/Ruler.lean) · [audit of 7](source/Ruler-audit.txt)
- [Select](source/Select.lean) · [audit of 4](source/Select-audit.txt)
- [Slopes](source/Slopes.lean) · [audit of 7](source/Slopes-audit.txt)
- [Static](source/Static.lean) · [audit of 7](source/Static-audit.txt)

Related reading · [How the Star Answers](../04-sound/README.md) · [The 1909 Test](../06-1909/README.md)

[All 21 papers](../README.md) · [Results and corrections](../FINDINGS.md) · [Verification](../CHECKS.md)
