[All studies](../../ORDER.md) · [Original source](../../collection/Return-Law/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce chapter 25

[Research guide](README.md) · [Verifier](../../collection/Return-Law/verify.py) · [Checksums](../../collection/Return-Law/SHA256SUMS.txt) · [Earlier checks](../Area-Detector/Checks.md)

Extract the 25 folders together. From Return-Law, use Python with assertions enabled. The tested version was 3.12.14.

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py

To compile [ReturnLaw.lean](../../collection/Return-Law/ReturnLaw.lean), use Lean 4.37.0-rc2 and compiled Mathlib at revision 6ab08a033f29692d52a38863426c26b85ddbd89e on the Lean search path.

    python -B verify.py --lean

The longer recursive command reruns the earlier chapters. Allow several gigabytes for older simulations.

    python -B verify.py --lean --previous

Packaging compares all 811 preceding files byte for byte with Bounded-Observer-Area-Detector.zip, SHA-256 f72e54932f617c0233069209e6881c411bbaef1c3060ff1111d1f3329bf6cd26. The new verifier checks the manifest, chapter links, Lean dependency log, seven saved outputs, 4,551 numerical entries of the [interactive comparison](../../collection/Return-Law/index.html) and the finite reading displayed in that comparison. The controls were exercised separately across all 710 area settings, 97 choices of step count and five buttons. Earlier chapters are checked by content unless recursive replay is requested. The saved comparisons use exact printed text, so a different numerical platform may require inspecting the last digits.

| Calculation and result | Coverage |
|---|---|
| [geometry.py](../../collection/Return-Law/geometry.py) · [output](../../collection/Return-Law/geometry.txt) | Radial integrals, limited sensitivity, simultaneous blocks, incomplete calibration. |
| [returnlaw.py](../../collection/Return-Law/returnlaw.py) · [output](../../collection/Return-Law/returnlaw.txt) | Binary products up to 500 steps. Gap series through 8,192 in six dimensions up to 32. Tolerances and false reset. |
| [cost.py](../../collection/Return-Law/cost.py) · [output](../../collection/Return-Law/cost.txt) | Rational margins, clock cost, response and the finite launch. Checks the inverse kinetic entry and its derivative by a matrix exponential and integrates the scalar equation for five laws. |
| [bothways.py](../../collection/Return-Law/bothways.py) · [output](../../collection/Return-Law/bothways.txt) | Reconstructs the two material matrices, reintegrates both propagation directions and checks the two-sign calibration identities including a misleading one-direction test. |
| [handed.py](../../collection/Return-Law/handed.py) · [output](../../collection/Return-Law/handed.txt) | Directional transport, area and speed. Rational estimates for a classical pulse with a separate gravitating clock. |
| [fluctuations.py](../../collection/Return-Law/fluctuations.py) · [output](../../collection/Return-Law/fluctuations.txt) | Seven-field perturbation, two coupled meters, timing failures, energy and flux obstruction. |
| [meter.py](../../collection/Return-Law/meter.py) · [output](../../collection/Return-Law/meter.txt) | Rational bounds for high modes, three Gaussian estimates and the positive receiver. Independent integration of 25 canonical propagators, signed time filter and point-probe phase. |

## Scope of the formal checks

[Forty recorded Lean statements](../../collection/Return-Law/ReturnLaw-log.txt) accompany the 633 entries of the prior edition. The theorem integratedQuarterTurn derives the squared threshold from arc length, radial cost and speed **hypotheses**. Other statements check the sharp algebraic gap, equality condition, sensitivity cap, gain defects, clock budget, shear stress, drift cancellation, error margins and two-law separation. The verifier rejects proof placeholders and checks the reported axioms.

The calculus of variations, transport equations, complex interpolation, field-theoretic and gravitational reductions, spectral limits and probability estimates are written arguments for review. Neither the Lean file nor a simulation certifies those full arguments or the physical assumptions. The finite launch in the interactive page compares the specific endpoint laws. It does not classify all possible drivers. No result in this chapter is a laboratory observation.
