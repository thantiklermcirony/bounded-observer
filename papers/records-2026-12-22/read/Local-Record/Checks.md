[All studies](../../ORDER.md) · [Original source](../../collection/Local-Record/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce chapter 26

[Guide](README.md) · [Verifier](../../collection/Local-Record/verify.py) · [Checksums](../../collection/Local-Record/SHA256SUMS.txt) · [Preceding edition](../Return-Law/Checks.md)

Keep the 26 folders together when extracting the archive. From Local-Record run Python with assertions enabled. The tested version was 3.12.14.

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py

To recompile [LocalRecord.lean](../../collection/Local-Record/LocalRecord.lean), use Lean 4.37.0-rc2 with compiled Mathlib at revision 6ab08a033f29692d52a38863426c26b85ddbd89e on the Lean search path.

    python -B verify.py --lean

Optional recursive replay of the earlier chapters needs several gigabytes for older simulations.

    python -B verify.py --lean --previous

Packaging compares all 840 files of the previous edition with Bounded-Observer-Return-Law.zip, SHA-256 339cbba7b5eb6d34a98741df7c5b54cd105309d6c415e99e53e8d37d4c01f8fa. The verifier checks the manifest, local links, dependency log, five calculation outputs and all 3,264 embedded numerical entries of the [interactive page](../../collection/Local-Record/index.html). Earlier chapters are checked by content unless the recursive option is selected. Printed results are compared exactly, so library or platform differences in the last digits may require inspection. The page controls were tested separately across 101 clock laws, 251 window parameters, 301 shrinkage exponents and nine buttons.

| Calculation and saved output | Checks |
|---|---|
| [gravity.py](../../collection/Local-Record/gravity.py) · [results](../../collection/Local-Record/gravity.txt) | Rational enclosure of the duration comparison, five numerical integrations, local energy and curvature responses, and Taylor coefficients through fourth order for the clock dimension test. |
| [lift.py](../../collection/Local-Record/lift.py) · [results](../../collection/Local-Record/lift.txt) | Inequalities for the clock back reaction, writing, read gate and gravitational cost. Checks 14 nonconstant radial modes for the optional filter. The script bounds terms in a written nonlinear argument. It does not simulate the full Einstein equations. |
| [relay.py](../../collection/Local-Record/relay.py) · [results](../../collection/Local-Record/relay.txt) | Rational signal and error margins and an independent numerical integration of the canonical wave equations on each stage through mode 32. Compares 1,025 sampled phases with the all-mode bounds. |
| [drift.py](../../collection/Local-Record/drift.py) · [results](../../collection/Local-Record/drift.txt) | Bounds for the two harmonics, spatial profile tolerances, repeated readings and a separate mode calculation through mode 40. |
| [aperture.py](../../collection/Local-Record/aperture.py) · [results](../../collection/Local-Record/aperture.txt) | Noise versus width including interior and endpoint windows, finite Fourier sums with tail bounds, freely rotating scalar comparison and detector cost scaling. |

## What is formal and what remains a written argument?

The [new dependency log](../../collection/Local-Record/LocalRecord-log.txt) has 40 Lean entries. The previous chapters have 673. The theorem allEffectsLimit derives convergence of optimal contrasts from a subsequence bound and attainable limiting tests. Theorem hiddenStates specializes this to guessing. Additional proofs cover invariance along the fibres of a noisy momentum measurement, finite total variation, the two direction ratios, inversion estimates, the relay and disturbance inequalities. The verifier rejects placeholders and checks the reported axioms.

Preparing the field representation, proving the hypothesis on weak limits, the oscillator swap and Gaussian limit, evolution through nonlinear coupling, operator domains, causality and reconstruction of the gravitational constraints are written arguments. No check here establishes uniqueness of the laws, empirical validity or experimental feasibility. Independent mathematical and physical review remains necessary.
