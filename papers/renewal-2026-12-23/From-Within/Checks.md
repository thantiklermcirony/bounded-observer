# How to audit the result

[Start here](README.md) · [Paper](From-within.pdf) · [Source](Paper.tex) · [Live calculation](index.html) · [Manifest](SHA256SUMS.txt) · [Compiler inventory](replay.txt)

## Follow one result

1. [Exchange positivity](InsideKernel/Law.lean#L257) supplies a finite representation. [Ports.one](Ports.lean#L96) obtains matrix units, a common integer multiplicity and the dimension formula in that representation. Word tests for the label projections and common marker are inputs. The formal version requires the selected repeatable words to satisfy star p times p equals p in the word monoid. All joint labels are given. It does not infer how many questions to pose.
2. [Within.one](Within.lean#L57) obtains that representation for the full label set and forms the overlap from actual matrix blocks. In the application the chosen index is the all-middle word. Each ordered placement is moved to this common corner. The bottom of the theorem is a forecast conditional on the data specified in the same source.
3. [Within.recover](Within.lean#L49) takes the support weights and erasure measurement in their operator expansion. A vanishing gap and a lower support of two imply that every active weight is at size two. Given this, the stated phase correlations and frame recover a scalar Gram matrix. In the uniform sign experiment each column of the frame has entries equal to the sign for a pair divided by the square root of the number of settings. Distinct columns have vanishing overlap by averaging an unmatched sign.
4. [OneContact.one](OneContact.lean#L84) uses the recovered Gram condition, the spectral expansions and moment coefficients, the tracial jump witness and count overlaps to obtain every function of the final count. The data must cover the same frequencies. In the paper insert f(x) = 1 − cos(t√x) and h(x) = sin(t√x)/√x with continuous extension at zero.
5. [Pulse](Pulse.lean) checks the phase identities once the three roles and interval moments on page 10 are supplied. [Filtered](Filtered.lean) checks the even leakage inequality, symmetric cancellation, support-size polynomial and summed budget for the imperfect-readings extension. Both are separate from the main forecast.

**What is outside the combined theorem.** For any Gram matrix the forecast follows under its stated interface hypotheses. It does not construct that interface for arbitrary laboratory data. The paper supplies the operator and probability arguments. These include constructing the tensor coordinates from matrix units, continuity of time translations, the tracial measurement rule, the frequency expansions, operation of the replacement and phase controls, the lower support bound, identification of the count-changing terms, the curvature reductions, the history argument and the filtering calculation. General physical existence, stability against arbitrary noise and identification of the complete generator remain open.

## Rebuild from an extraction

Use an unmodified directory. The inventory check rejects extra files. Put generated outputs elsewhere. Python 3.12 and NumPy 2.3.5 were used. The first command uses only the standard library. The second also checks the four numerical transcripts. The third adds a clean Lean build in a temporary directory.

    python -B verify.py --portable
    python -B verify.py
    python -B verify.py --lean

Install Lean 4.37.0-rc2 with the toolchain leanprover/lean4:v4.37.0-rc2. Place built [Mathlib 6ab08a03](https://github.com/leanprover-community/mathlib4/tree/6ab08a033f29692d52a38863426c26b85ddbd89e) and its dependency libraries on LEAN_PATH. [Builder](rebuild.py) follows the bundled import graph. The [inventory](replay.txt) lists 28 Lean source hashes. The 17 InsideKernel sources match the [published exchange-law source](https://github.com/thantiklermcirony/bounded-observer/tree/f37e6b11d740dbf4be793412d338a82ace1d63e8/papers/one-law-2026-12-17/formal/InsideKernel) modulo line endings. The remaining 11 modules contain 58 reported theorems, 29 from the preceding three-wait study and 29 new here. Their compiler reports list only propext, Classical.choice and Quot.sound. The 27-file build and the independent final filtering module were replayed from clean project caches. A single rebuild command covers both.

To typeset the [paper source](Paper.tex) with pdfLaTeX, reportlab and pypdf, run the following command. The chart and page headings come from the [print script](print_paper.py).

    python -B print_paper.py

## Calculation log

| Check | Script | Record |
|---|---|---|
| Matrix units, two-interval trace estimates, phase masks, intentional failures, simple exchange | [Trial](trial.py) | [Trial output](trial.txt) |
| Six points in the disk and all sixteen two-reading effects at selected delays | [Family](family.py) | [Family output](family.txt) |
| Minimum integer thresholds for two ideal simple hypotheses | [Threshold](threshold.py) | [Threshold output](threshold.txt) |
| Filtered support bound and rare fast interaction | [Multiple frequencies](blur.py) | [Filter output](blur.txt) |

The simulations test finite examples. The proof of equality for histories of arbitrary length is on page 9. Testing every pair of count outcomes at two times in the script checks selected instances of that proof.

## Formal index

### Ports · 6

[compareWords](Ports.lean#L15) · [sharp](Ports.lean#L24) · [completeFamily](Ports.lean#L46) · [build](Ports.lean#L59) · [extract](Ports.lean#L80) · [one](Ports.lean#L96) · [Report](Ports-log.txt)

### Response · 6

[twoRates](Response.lean#L13) · [oneRate](Response.lean#L19) · [excess](Response.lean#L34) · [certify](Response.lean#L43) · [tail](Response.lean#L60) · [spacing](Response.lean#L78) · [Report](Response-log.txt)

### Masks · 5

[decode](Masks.lean#L13) · [energy](Masks.lean#L21) · [diagonal](Masks.lean#L43) · [probed](Masks.lean#L61) · [fourSettings](Masks.lean#L73) · [Report](Masks-log.txt)

### Within · 2

[recover](Within.lean#L49) · [one](Within.lean#L57) · [Report](Within-log.txt)

### Pulse · 5

[threeReadings](Pulse.lean#L14) · [spread](Pulse.lean#L24) · [disk](Pulse.lean#L29) · [endpoints](Pulse.lean#L35) · [realize](Pulse.lean#L40) · [Report](Pulse-log.txt)

### Filtered · 5

[difference](Filtered.lean#L8) · [suppressed](Filtered.lean#L14) · [cancel](Filtered.lean#L27) · [bounds](Filtered.lean#L35) · [budget](Filtered.lean#L50) · [Report](Filtered-log.txt)

### ThreeWaits · 7

[split](ThreeWaits.lean#L11) · [detect](ThreeWaits.lean#L17) · [data](ThreeWaits.lean#L27) · [exactTest](ThreeWaits.lean#L38) · [recover](ThreeWaits.lean#L51) · [stability](ThreeWaits.lean#L72) · [transport](ThreeWaits.lean#L85) · [Report](ThreeWaits-log.txt)

### CountMotion · 6

[fourth](CountMotion.lean#L10) · [evenSteps](CountMotion.lean#L15) · [noLeak](CountMotion.lean#L39) · [probabilities](CountMotion.lean#L55) · [countRate](CountMotion.lean#L61) · [predict](CountMotion.lean#L68) · [Report](CountMotion-log.txt)

### OneContact · 5

[move](OneContact.lean#L31) · [identify](OneContact.lean#L57) · [count](OneContact.lean#L69) · [one](OneContact.lean#L84) · [hidden](OneContact.lean#L110) · [Report](OneContact-log.txt)

### Route · 7

[record](Route.lean#L13) · [minimum](Route.lean#L22) · [blind](Route.lean#L31) · [tolerance](Route.lean#L37) · [size](Route.lean#L48) · [price](Route.lean#L52) · [attain](Route.lean#L60) · [Report](Route-log.txt)

### WitnessScore · 4

[strict](WitnessScore.lean#L8) · [conservation](WitnessScore.lean#L24) · [resonance](WitnessScore.lean#L53) · [geometric](WitnessScore.lean#L58) · [Report](WitnessScore-log.txt)
