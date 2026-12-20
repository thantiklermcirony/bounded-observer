# Can the Next Observer Always Follow?

T12 · 2026-12-19 · Continuation and interfaces

[Read the paper](source/paper.pdf) · [Download the original kit](Observer-Repeatability-and-Gravity-Kit.zip) · [Reproduction guide](source/README.md)

**When can a finite run of successful echoes rule out a last possible success?**

If one quantum record of dimension d captures the relevant possibilities for continuing a run through tests shared across stages, d consecutive successes imply that every finite length is possible. A separate probe tests whether a particle can lose energy to a pair. For gravity, 30 specified changes of matter across interfaces at every stress in the domain constrain the assumed local response to the Einstein form with two free constants.

**Limits.** A small display can hide a larger countdown. The theorem gives no minimum success probability. The probe requires coupling to every pair channel. The gravity argument assumes smooth spacetime, a continuous frame-independent response of curvature contrasts to local stress alone, conserved stress and physically available interfaces.

**Where to check.** Theorem 1 in Section 2 and the counterexample in Section 4, Theorem 4 in Section 8 and Theorem 6 in Sections 14–19 with failure tests in Section 20.

## Follow the evidence

The [countdown](source/countdown.pdf) explains the hidden-state loophole. The [field argument](source/field.tex) uses a separate assumption about how stress determines curvature.

[Paper source](source/paper.tex) · [Original file hashes](source/SHA256SUMS.txt) · [All indexed proof statements](../PROOFS.md)

### Selected statements in Lean

These files check parts of the mathematics. The full arguments and physical assumptions require separate review.

- [Ladder](source/Ladder.lean) · [audit of 12](source/Ladder-audit.txt)
- [Probe](source/Probe.lean) · [audit of 7](source/Probe-audit.txt)
- [Return](source/Return.lean) · [audit of 5](source/Return-audit.txt)
- [Single](source/Single.lean) · [audit of 8](source/Single-audit.txt)
- [Threshold](source/Threshold.lean) · [audit of 3](source/Threshold-audit.txt)
- [Tilts](source/Tilts.lean) · [audit of 10](source/Tilts-audit.txt)

Related reading · [Can a Record Catch the Fastest Signal?](../11-signal/README.md) · [What Can Seven Measurements Decide?](../13-seven/README.md)

[All 21 papers](../README.md) · [Results and corrections](../FINDINGS.md) · [Verification](../CHECKS.md)
