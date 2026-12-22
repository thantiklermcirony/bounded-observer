[All studies](../../ORDER.md) · [Original source](../../collection/Area-Detector/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce chapter 24

[Chapter guide](README.md) · [Verifier](../../collection/Area-Detector/verify.py) · [Checksums](../../collection/Area-Detector/SHA256SUMS.txt) · [Earlier edition](../Material-Signal/Checks.md)

Extract the 24 folders together. From Area-Detector, use Python with assertions enabled. The tested version was 3.12.14.

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py

To compile [AreaDetector.lean](../../collection/Area-Detector/AreaDetector.lean), use Lean 4.37.0-rc2 and compiled Mathlib at revision 6ab08a033f29692d52a38863426c26b85ddbd89e on the Lean search path.

    python -B verify.py --lean

The longer recursive option reruns previous editions. Allow several gigabytes for older simulations.

    python -B verify.py --lean --previous

Packaging compares the 788 preceding files to Bounded-Observer-Material-Signal.zip, SHA-256 e1e04a81aaa322cad0fae560595a21c801d64d8bc18c97c4120747f10e862cd4. The current verifier checks the archive contents against the manifest, this chapter's local document links, the Lean dependency log, all five calculation outputs and 6,356 entries in the interactive arrays. Earlier files are verified by content unless the recursive option is chosen. Numerical libraries and platforms can differ in the last printed digits.

## What the checks cover

| Calculation and output | Evidence |
|---|---|
| [transfer.py](../../collection/Area-Detector/transfer.py) · [results](../../collection/Area-Detector/transfer.txt) | Rational intervals for the expansion factors, small-width error and flat comparison. Numerical integration of the original transport equation tests 257 samples for each extremal law against the explicit solution, norm and order condition. |
| [records.py](../../collection/Area-Detector/records.py) · [results](../../collection/Area-Detector/records.txt) | Exact rational bounds on simultaneous sign error and additional energy. Independent numerical evaluation of the travelling mean in position space and the quantum noise in cosine modes. |
| [metric.py](../../collection/Area-Detector/metric.py) · [results](../../collection/Area-Detector/metric.txt) | Finite series and analytic bounds for the fluctuations of the spatially averaged logarithmic metric change, plus a timing and precision trade. |
| [lift.py](../../collection/Area-Detector/lift.py) · [results](../../collection/Area-Detector/lift.txt) | Algebraic checks of the classical change of variables, clock costs and failed principal-speed examples. |
| [dilation.py](../../collection/Area-Detector/dilation.py) · [results](../../collection/Area-Detector/dilation.txt) | Rational margins on switch closure, retained response, worldline noise and error exponents. |

[Lean dependencies](../../collection/Area-Detector/AreaDetector-log.txt) are recorded for 29 statements in this chapter. Selected real-number implications include flux factorization, the affine stress correction, energy and readout margins, the explicit shear path, the transfer and isoperimetric bounds conditional on the geometric premises, the higher-dimensional frequency gap, and resource inequalities. The earlier chapters include 604 recorded statements. The controls of the [figure](../../collection/Area-Detector/index.html) were exercised separately at all 707 area factors, 201 times and seven presets, with visual inspection at two widths.

The formal statements do not prove the full differential equations, the hyperbolic transport or isoperimetric theorems, operator domains, field quantization, classical lift or nonlinear scaling argument. Those are written arguments for review. No physical data or empirical confirmation are claimed.
