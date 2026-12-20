# How the Star Answers

T04 · 2026-12-19 · Sound and pressure work

[Read the paper](source/paper.pdf) · [Download the original kit](Sound-and-Gravity-Research-Kit.zip) · [Reproduction guide](source/README.md)

**Can the inward and outward speeds of sound reveal a shortfall in pressure work?**

For this spherical fluid model, equal and opposite speeds along a family of preparations force ordinary pressure work given a zero baseline at rest. Four simulated pulse tests recovered a deliberately imposed 5.12% shortfall as 5.119%.

**Limits.** The extra transfer depends only on the specified local state. Four samples cannot determine an arbitrary function. Two travelling channels can enforce speed symmetry under the stated conditions, but a hidden third channel can defeat it.

**Where to check.** Sections 3–5 give the reconstruction and simulation. Section 6 retests the previous rival. Sections 7–10a examine hidden channels and a simulated six-qubit test.

## Follow the evidence

The [pulse data](source/traces.csv) test the reconstruction. The [walk experiment](source/echo.py) addresses hidden channels separately.

[Paper source](source/paper.tex) · [Original file hashes](source/SHA256SUMS.txt) · [All indexed proof statements](../PROOFS.md)

### Selected statements in Lean

These files check parts of the mathematics. The full arguments and physical assumptions require separate review.

- [Acoustic](source/Acoustic.lean) · [audit of 7](source/Acoustic-audit.txt)
- [Bridge](source/Bridge.lean) · [audit of 1](source/Bridge-audit.txt)
- [Cut](source/Cut.lean) · [audit of 7](source/Cut-audit.txt)
- [Frames](source/Frames.lean) · [audit of 9](source/Frames-audit.txt)
- [Index](source/Index.lean) · [audit of 4](source/Index-audit.txt)
- [Rest](source/Rest.lean) · [audit of 1](source/Rest-audit.txt)

Related reading · [When the Clocks Move](../03-clocks/README.md) · [The Third Return](../05-return/README.md)

[All 21 papers](../README.md) · [Results and corrections](../FINDINGS.md) · [Verification](../CHECKS.md)
