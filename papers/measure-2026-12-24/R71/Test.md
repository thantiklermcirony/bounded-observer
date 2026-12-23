# Proposed blind test of the two-region response

[Guide](README.md) · [Exact inverse](Inverse/README.md) · [Quantum readout](Signal/Robust.md) · [Reference calculations](Signal/results.txt)

**Status.** A proposed independent replication. The event ranges below were derived from the known model and checked on synthetic data. No blind external trial or physical measurement has taken place.

## What to distinguish

In radial units compare a spherical, flat and two hyperbolic control surfaces with curvature parameters $1,0,-1,-2$. Use the field law and area clock in [Dynamics](Signal/Dynamics.md). Fix one winding, the radial calibration and an increasing launch with central speed anywhere from 5.94 to 6.06. Hold the detector profile fixed across the labels. The test allows a different launch speed for each label.

The first weighting $J$ alone admits the value 0.0896 for all four labels. A deliberately misleading set of speeds is approximately 5.95367, 5.97617, 6.00601 and 6.04536 in that order. The [display](Demo/index.html) solves for the matches more precisely.

## Freeze the rule before exposing labels

1. Prepare a separate implementation of the second-order radial equation or of the corresponding field equations. For the latter, verify the helical symmetry and longitudinal constraint before using the reduced predictions. Document numerical and measurement uncertainty independently.
2. Keep the labels and launch speeds hidden from the decoder. Include endpoint speeds, a matching set for the first weighting and additional interior speeds. Record all valid measurements in the specified time window $15/64\le s\le1/4$. Do not adjust parameters after classifying.
3. Form $10^6 C$ from the weighted difference $J(1.3)/2-J(0.65)$. A direct central-trajectory test uses this real number. A quantum test uses the Fourier measurement with the fixed coefficients and initial register of [the apparatus](Signal/Robust.md).
4. Use the nearest specified interval, with circular period 1250 in these units. For a direct test expand each interval by the independently established absolute uncertainty. Mark overlap as inconclusive and a result outside every allowed interval as a model or implementation failure.

| Frozen curvature parameter | Allowed central range in millionths |
|---:|---:|
| $+1$ | 294–315 |
| $0$ | 449–481 |
| $-1$ | 661–708 |
| $-2$ | 951–1019 |

The smallest gap is 134 millionths. Direct errors below 67 millionths keep the worst-case ranges separate. In the quantum calculation the allowed common phase bias is equivalent to six millionths of the scalar response. An additional 60 millionths of Fourier error fits inside the remaining margin. A rare wrong outcome is possible. For $n$ trials each meeting the assumptions, the chance of any error under the bound is at most $n$ times the per-trial upper bound, capped at one. Independence is unnecessary for that union bound. A solver check cannot validate a quantum tail probability experimentally.

## Negative controls and interpretation

- With zero twist the freely moving source has constant speed. Once both regions are traversed the ideal compensated reading is zero. The reconstruction requires nonzero twist.
- Test a varying curvature with the same integrated reading as the hyperbolic reference using [the crossing family](Rigidity/README.md). Report the richer class as unresolved even if the four-label decoder returns a confident label.
- Test an independent change in calibration of the inner response. Arbitrary changes are outside the six-millionth phase-bias model. An intended radial coordinate must be tied to an independent physical standard.
- For the local clock comparison use [the extra timing](Source/README.md) and include the static polarization counterfeit. A time-dependent perturbation is outside that cancellation.

A test of the model in nature would first need to identify a real system with these couplings and calibration, and measure its source, reference and detector errors. A simulator deliberately built to implement the equations is evidence about that implementation. It cannot establish that the same law is fundamental.
