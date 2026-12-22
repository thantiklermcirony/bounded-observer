# Proof and replay guide

[Overview](README.md) · [Paper](Inside-time-law.pdf) · [Source](Paper.tex) · [Experiment](Trial.md) · [Interactive](index.html) · [Verifier](verify.py) · [Hashes](SHA256SUMS.txt)

## The most useful statements to inspect

[Orbit.one](Orbit.lean#L46) is the central formal equivalence. Give each letter a probability and a phase measured in turns. The theorem equates a uniform bound on two-word rotation tests with a single linear function of log probabilities modulo whole turns. It builds the tests on integer combinations of differences from one chosen letter. The paper uses positive probabilities. Lean's logarithm is total, so the formal real-variable statement also accepts inputs without that physical meaning.

[Single.boundary](Single.lean#L62) is a distinct endpoint. For the stated family of binary-channel formulas all separate-operation bounds hold exactly when the average error is at least one half. A decoder above one half can exchange its output labels. [Single.criterion](Single.lean#L30) checks the exact inequality and [Single.example_five](Single.lean#L58) the numbers on page 19. The physical reduction and the fact that any nonconstant channel admits a binary test are written arguments.

## Proof map

| Pages | Modules | Checked components and remaining work |
|---|---|---|
| 2–4 | Amplify, Joint | Repetition and power bounds, factorization of populations, the coherence split and equality in Cauchy–Schwarz. The operator tests yielding the matrix constraints are derived in the paper. |
| 5–6 | Gain, Turns, TimeLaw, Orbit | Scalar circle optimization, the short-interval argument, the phase tests, and the integer word relation. The comparison of small physical rotations to these scalar expressions is written. |
| 7–9 | Transfer, Gain | Weighted norm comparison, bounds for overlaps, multiplication of gain limits. The matrix decompositions, Lipschitz extension and maximization over discrete or dense log groups are written proofs. |
| 10 | Joining | Frequency shift, success constraint, filter normalization, common parameter for two systems. Linear independence of the exponential sums and the measurement construction are written. |
| 11–12 | ThreePairs | Exact scalar bounds and binomial estimates in the ideal comparison. The projector and noisy trials are calculated separately. |
| 13–17 | OneBit, Wire | Majorization and probability estimates, matched mass, binary filtering, rational error and separation bounds. The state conversion, central limit, isometry and communication arguments are written. |
| 18–19 | Single | Gain inequality for the two weights, the ideal scalar rates, mixture, decision criterion and bound for every link. Matrix and statistical checks are separate. |

This is a collection of 66 Lean statements plus written proofs. The full quantum channel classification and communication theorem have not been formalized end to end. The calculations supply checks on examples. They are not the source of the asymptotic claims.

## Independent calculations

* [channels.py](channels.py) and [results](channels.txt) test finite gains for 3,600 random product operations and optimizing small rotations. The random tests do not exhaust the possible channels.
* [joining.py](joining.py) and [results](joining.txt) check joining maps and two-copy mixed-state examples.
* [trials.py](trials.py) and [results](trials.txt) check local projectors, near-equal weights, the late imitation and a separate noise model.
* [message.py](message.py) and [results](message.txt) enumerate the small matching maps and evaluate binomial peaks without constructing exponentially large state vectors. The larger resource estimates use integer counts.
* [wire.py](wire.py) and [results](wire.txt) check the finite-cost 2-to-1 example and statistical tails.
* [single.py](single.py) and [results](single.txt) build the complete two-qubit channels, including unequal conditional decoding error rates.
* [calibrate.py](calibrate.py) and [results](calibrate.txt) check the gate conventions and sensitivity of the [blind trial](Trial.md).

## Reproduction

    python -B verify.py --portable
    python -B verify.py
    python -B verify.py --lean
    python -B print_paper.py

Start inside a fresh copy of the study. Portable mode checks the manifest, local references and stored reports. Normal mode repeats all seven calculations. The third command also compiles the twelve modules into a new temporary directory, promotes warnings to errors, and checks the 66 printed reports. Each uses propext, Classical.choice and Quot.sound. No project library is needed for the replay.

The recorded run used Python 3.12, NumPy 2.3.5, SciPy 1.17.0, leanprover/lean4:v4.37.0-rc2 and [Mathlib 6ab08a03](https://github.com/leanprover-community/mathlib4/tree/6ab08a033f29692d52a38863426c26b85ddbd89e) with its compiled dependencies on LEAN_PATH. The verifier compares numerical transcripts exactly. Differences in floating-point math across machines can change a final digit. The [typesetting script](print_paper.py) uses pdfLaTeX, pypdf and ReportLab. Its default output is outside the checked study. Keep assertions enabled.

## Theorem index

### Amplify · 5

[upper](Amplify.lean#L7) · [detected](Amplify.lean#L13) · [ratio](Amplify.lean#L24) · [rare](Amplify.lean#L41) · [marginal](Amplify.lean#L49) · [Report](Amplify-log.txt)

### Gain · 5

[disk](Gain.lean#L4) · [sharp](Gain.lean#L28) · [spiral](Gain.lean#L37) · [solve](Gain.lean#L49) · [product](Gain.lean#L61) · [Report](Gain-log.txt)

### Joining · 4

[no_shift](Joining.lean#L8) · [upper](Joining.lean#L16) · [filter](Joining.lean#L21) · [shared](Joining.lean#L33) · [Report](Joining-log.txt)

### Joint · 5

[product](Joint.lean#L18) · [branches](Joint.lean#L32) · [pure](Joint.lean#L46) · [diagonal_test](Joint.lean#L56) · [hadamard](Joint.lean#L59) · [Report](Joint-log.txt)

### OneBit · 7

[dominates](OneBit.lean#L5) · [interval](OneBit.lean#L8) · [matched](OneBit.lean#L11) · [overlap](OneBit.lean#L17) · [dilute](OneBit.lean#L28) · [loss](OneBit.lean#L35) · [separates](OneBit.lean#L38) · [Report](OneBit-log.txt)

### Orbit · 4

[testSet](Orbit.lean#L13) · [read](Orbit.lean#L27) · [lift](Orbit.lean#L31) · [one](Orbit.lean#L46) · [Report](Orbit-log.txt)

### Single · 8

[separated](Single.lean#L8) · [ideal](Single.lean#L18) · [mixture](Single.lean#L24) · [criterion](Single.lean#L30) · [detects](Single.lean#L44) · [any_link](Single.lean#L51) · [example_five](Single.lean#L58) · [boundary](Single.lean#L62) · [Report](Single-log.txt)

### ThreePairs · 7

[values](ThreePairs.lean#L9) · [logbound](ThreePairs.lean#L12) · [root](ThreePairs.lean#L19) · [aligned](ThreePairs.lean#L24) · [split](ThreePairs.lean#L36) · [missed](ThreePairs.lean#L40) · [falseAlarm](ThreePairs.lean#L47) · [Report](ThreePairs-log.txt)

### TimeLaw · 5

[center](TimeLaw.lean#L9) · [near](TimeLaw.lean#L25) · [slope](TimeLaw.lean#L42) · [finite](TimeLaw.lean#L53) · [one](TimeLaw.lean#L66) · [Report](TimeLaw-log.txt)

### Transfer · 4

[identity](Transfer.lean#L11) · [estimate](Transfer.lean#L22) · [cross](Transfer.lean#L49) · [mixture](Transfer.lean#L56) · [Report](Transfer-log.txt)

### Turns · 6

[small](Turns.lean#L17) · [squeeze](Turns.lean#L29) · [tie](Turns.lean#L37) · [line](Turns.lean#L53) · [residual](Turns.lean#L82) · [common](Turns.lean#L89) · [Report](Turns-log.txt)

### Wire · 6

[guard](Wire.lean#L5) · [lattice](Wire.lean#L12) · [constant](Wire.lean#L19) · [majority](Wire.lean#L24) · [distinguish](Wire.lean#L27) · [lift](Wire.lean#L36) · [Report](Wire-log.txt)
