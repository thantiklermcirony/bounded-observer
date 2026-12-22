# Proof and replay guide

[Overview](README.md) · [Paper](Inside-again.pdf) · [Source](Paper.tex) · [Interactive experiment](index.html) · [Verifier](verify.py) · [Inventory](SHA256SUMS.txt)

## What the proof covers

[KeepLaw.eightTicks](KeepLaw.lean#L45) bounds the score given the combinatorial form of the available information. [ThreeRates.unique](ThreeRates.lean#L38) selects the least squared speed among positive admissible binary rates for eight ticks. The quantum reduction and the proof that every maximizing spectrum has the required additive decomposition are written arguments. The modules below support individual steps. There is no single Lean derivation from the physical preparation to the measured probabilities.

| Pages | Lean | Scope and further checks |
|---|---|---|
| 2–5 | Untouched, Signature, KeepLaw | Fixed points, signatures, phase dependence and classical guessing. The preparation, Fourier transform and physical attainability are in the paper. |
| 6–10 | Packing, Divisors, Factor, ThreeRates | Shift counts, bound, the coset step and the three-rate minimization. [levels.py](levels.py) checks explicit constructions through 96 ticks. [binary.py](binary.py) checks 360 examples and searches through seven binary factors. [Levels](levels.txt) · [Rates](binary.txt) |
| 11–12 | Budget | Meter allocation under the stated spectral bound. The unitary reduction and attaining pointer are in the paper. [matrix.py](matrix.py) implements the measurements and checks the reduced states. [Transcript](matrix.txt) |
| 13–14 | Reset | Returning a product, the linear bound and the equal-gap case. [renew.py](renew.py) checks exact rational primal and dual bounds on the tradeoff curves after the classical reduction. [Vertices](renew.txt) |
| 15–16 | Parity | Algebra for the detector, disturbance and repeat trials. [parity.py](parity.py) checks the full model. [Transcript](parity.txt) |
| 17–18 | Blind, KeepLaw | Pair selection, the common effective map obstruction and the calibration bound. The norm estimate supplying the last scalar inequality is written. |

The [interactive](index.html) uses reported counts and the certified piecewise curves. Meter purity and output correlation are varied in two separate experiments.

## Reproduction

    python -B verify.py --portable
    python -B verify.py
    python -B verify.py --lean
    python -B print_paper.py

Start inside the unpacked study. The first checks the inventory, local links and printed reports. The second reruns all five calculations and checks transcripts. The third also compiles the eleven modules in a clean temporary directory with warnings treated as errors.

Use Python 3.12, NumPy 2.3.5, SciPy 1.17.0, leanprover/lean4:v4.37.0-rc2 and [Mathlib 6ab08a03](https://github.com/leanprover-community/mathlib4/tree/6ab08a033f29692d52a38863426c26b85ddbd89e) with the corresponding built dependencies on LEAN_PATH. All 61 reports use at most propext, Classical.choice and Quot.sound. The optional [typesetting script](print_paper.py) requires pdfLaTeX, pypdf and ReportLab. It writes outside the checked folder by default. Keep assertions enabled. Running other tools that add files to the checked folder may invalidate the inventory.

## Theorem index

### Blind · 6

[endpoints](Blind.lean#L6) · [opposite](Blind.lean#L10) · [reflection](Blind.lean#L14) · [obstruction](Blind.lean#L20) · [common](Blind.lean#L30) · [gain](Blind.lean#L42) · [Report](Blind-log.txt)

### Budget · 6

[allocate](Budget.lean#L6) · [threshold](Budget.lean#L19) · [flat](Budget.lean#L31) · [memoryCost](Budget.lean#L41) · [commonBlock](Budget.lean#L45) · [strictGap](Budget.lean#L48) · [Report](Budget-log.txt)

### Divisors · 6

[order](Divisors.lean#L14) · [oneShift](Divisors.lean#L18) · [exchange](Divisors.lean#L26) · [ceiling](Divisors.lean#L36) · [bound](Divisors.lean#L41) · [eight](Divisors.lean#L51) · [Report](Divisors-log.txt)

### Factor · 3

[partner](Factor.lean#L10) · [translated](Factor.lean#L35) · [digit](Factor.lean#L44) · [Report](Factor-log.txt)

### KeepLaw · 7

[classPayoff](KeepLaw.lean#L9) · [attain](KeepLaw.lean#L22) · [sumPayoff](KeepLaw.lean#L36) · [eightTicks](KeepLaw.lean#L45) · [advantage](KeepLaw.lean#L53) · [screen](KeepLaw.lean#L58) · [front](KeepLaw.lean#L64) · [Report](KeepLaw-log.txt)

### Packing · 2

[pairUnique](Packing.lean#L14) · [pack](Packing.lean#L33) · [Report](Packing-log.txt)

### Parity · 8

[projection](Parity.lean#L6) · [erased](Parity.lean#L11) · [undisturbed](Parity.lean#L18) · [success](Parity.lean#L23) · [support](Parity.lean#L26) · [eightLeak](Parity.lean#L29) · [twenty](Parity.lean#L32) · [oneTrial](Parity.lean#L34) · [Report](Parity-log.txt)

### Reset · 8

[first](Reset.lean#L8) · [cost](Reset.lean#L12) · [independent](Reset.lean#L18) · [upper](Reset.lean#L25) · [straight](Reset.lean#L30) · [achieved](Reset.lean#L33) · [straightEight](Reset.lean#L37) · [positiveEvent](Reset.lean#L41) · [Report](Reset-log.txt)

### Signature · 4

[same](Signature.lean#L28) · [blocks](Signature.lean#L43) · [forbid](Signature.lean#L55) · [phase](Signature.lean#L63) · [Report](Signature-log.txt)

### ThreeRates · 5

[feasible](ThreeRates.lean#L9) · [minimal](ThreeRates.lean#L15) · [unique](ThreeRates.lean#L38) · [grid](ThreeRates.lean#L49) · [levels](ThreeRates.lean#L54) · [Report](ThreeRates-log.txt)

### Untouched · 6

[expand](Untouched.lean#L8) · [variance](Untouched.lean#L14) · [invariantTrace](Untouched.lean#L23) · [nonneg](Untouched.lean#L32) · [commute](Untouched.lean#L40) · [fromEnsemble](Untouched.lean#L51) · [Report](Untouched-log.txt)
