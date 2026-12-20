# Can a Record Catch the Fastest Signal?

T11 · 2026-12-19 · Echo timing and speed limits

[Read the paper](source/paper.pdf) · [Download the original kit](Signal-and-Record-Research-Kit.zip) · [Reproduction guide](source/README.md) · [Offline lab](source/Echo-Lab.html)

**Can a readable record travel as fast as the first disturbance and still be protected against emission?**

In a coupled wave model the signal limit is 1, a packet can carry a bit at about 0.9034, and protection against pair emission ends at 0.8. The paper gives a timing test using one clock. If swapping the outward and return carriers gives the same time ratio at two distinct platform speeds, the two limiting speeds agree in each direction under the stated model.

**Limits.** The two platforms must use the same limiting channels and control delays. A second argument needs arbitrarily long successful chains of receding observers. A finite chain alone bounds the possible gap. The timing data are synthetic.

**Where to check.** Sections 2–5 for the timing test and forecast, 6 for the chain, 12–15 for counterexamples and 18 for the proposed experiment.

## Follow the evidence

Read the [speed comparison](source/hybrid.py) beside the [timing verdicts](source/verdicts.csv). An audible return and a limit set by pair emission need separate checks.

[Paper source](source/paper.tex) · [Original file hashes](source/SHA256SUMS.txt) · [All indexed proof statements](../PROOFS.md)

### Selected statements in Lean

These files check parts of the mathematics. The full arguments and physical assumptions require separate review.

- [Aperture](source/Aperture.lean) · [audit of 5](source/Aperture-audit.txt)
- [Echo](source/Echo.lean) · [audit of 9](source/Echo-audit.txt)
- [Hybrid](source/Hybrid.lean) · [audit of 6](source/Hybrid-audit.txt)
- [Ladder](source/Ladder.lean) · [audit of 12](source/Ladder-audit.txt)

Related reading · [The Thirty-Fourth Carrier](../10-carriers/README.md) · [Can the Next Observer Always Follow?](../12-repeatability/README.md)

[All 21 papers](../README.md) · [Results and corrections](../FINDINGS.md) · [Verification](../CHECKS.md)
