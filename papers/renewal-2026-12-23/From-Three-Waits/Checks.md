# Proofs, verification and limits

[Paper](Three-waits.pdf) · [Overview](README.md) · [Program](check.py) · [Output](results.txt) · [Verifier](verify.py) · [Hashes](SHA256SUMS.txt)

## What the combined theorem means

[OneContact.one](OneContact.lean) proves the prediction for **every function of the count** in a finite spectral description. It takes as data the weights and squared frequencies of the two observables, signed expansions for the changes of the first two moments, a tracial expansion for the jump witness, and the path overlaps of the increasing and decreasing transitions. The same weights must cover the signed expansions. The jump witness has zero second coefficient. Path matrices have diagonal sums equal to the numbers of opportunities.

The formal proof uses the measured zero residual to propagate the jump restriction and both moments to the selected delay. Equal calibrated probe scores force the Gram matrix to be scalar. It then reconstructs the expectation of an arbitrary count function by interpolation at the three remaining jumps. The formal expression uses f(x) = 1 − cos(t√x) and h(x) = sin(t√x)/√x in the application. Their scalar arguments are squared frequencies, with h(0) defined by continuity. The Lean statement allows more general functions because only the common spectral support matters. Here f in the spectral expression differs from the output test function F.

**Written interfaces.** The paper derives the tracial and signed spectral expansions, the absence of a first-order multi-site jump, the reduction of the Hamiltonian to count-changing terms and the moment coefficients. The term with reversed hidden overlaps may be transposed inside the sum so both contractions use G. These physical reductions are outside the combined Lean statement. The surprise criterion, clock inversion, memory bounds, hidden evolution and forecast have separate lemmas. The operator construction and its interpretation in the three comparisons are not a single end-to-end formalization.

## Independent reproduction

Work in a fresh extraction, from this directory. Keep added files outside it. The verifier expects a complete file inventory and Python assertions enabled.

    python -B verify.py --portable
    python -B verify.py
    python -B verify.py --lean

The portable pass uses only Python. It checks hashes, local Markdown file references, theorem line references, declaration lists and stored reports. The second pass runs [check.py](check.py) and [boundaries.py](boundaries.py) and compares both numerical transcripts. The calculations were replayed with Python 3.12, NumPy 2.3.5 and SciPy 1.17.0. Printed digits can be sensitive to versions.

The third pass also starts with an empty temporary directory and compiles eight Lean modules with warnings as errors. Use Lean `leanprover/lean4:v4.37.0-rc2` and [Mathlib 6ab08a03](https://github.com/leanprover-community/mathlib4/tree/6ab08a033f29692d52a38863426c26b85ddbd89e). Put the built Mathlib and dependency libraries on LEAN_PATH. The offline package supplies all project dependencies. Every compiler report names propext, Classical.choice and Quot.sound.

[Paper.tex](Paper.tex) and [print_paper.py](print_paper.py) rebuild the paper with pdfLaTeX, Latin Modern, pypdf and ReportLab. The default destination is outside this directory. Open [index.html](index.html) for the two interactive comparisons. It requires no network.

    python -B print_paper.py

## Calculations

| Check | Scope |
|---|---|
| Joint count law | Every sharp-sector count effect for n = 2, 3, 4 at times 0.19, π/4, π/2 and 2.9 in two accepted Hamiltonians. Each matrix includes the off-diagonal entries within the sector. |
| Controls at n = 4 | Single sign, missing edges, simultaneous contacts and mixed frequencies. The detector uses the first two moments. Numerical checks recover the Gram-matrix variance by reversing phases and compare it to the spectrum. |
| Hidden motion | Seven rates of the invisible generator and four delays, using full 18-dimensional matrices. The integrated labelled measurement recovers the rate magnitude. |
| [Boundary controls](boundaries.py) | [Two explicit failures](boundaries.txt) isolate the sharp initial count and fresh hidden state requirements. |
| Noncommuting memory | A four-state memory in the central total sector, with correct initial rates but multiple visible frequencies. |
| Timing | Exact rational comparison of the residual identity in 975 cases and binomial error calculations for a proposed experiment. The 2% error model is a fixed relative error in each timer's change probability with independent trials. |
| Scope of the comparison | The passive-record bound does not require a Markov process. A violation may instead reveal disturbance, preparation differences, nonstationarity or faulty clock scaling. |

## Proof index

There are 37 new declarations and seven reused from R22. The links below open each theorem at its first line.

### WitnessScore · 4

[strict](WitnessScore.lean#L8) · [conservation](WitnessScore.lean#L24) · [resonance](WitnessScore.lean#L53) · [geometric](WitnessScore.lean#L58) · [Report](WitnessScore-log.txt)

### ThreeWaits · 7

[split](ThreeWaits.lean#L11) · [detect](ThreeWaits.lean#L17) · [data](ThreeWaits.lean#L27) · [exactTest](ThreeWaits.lean#L38) · [recover](ThreeWaits.lean#L51) · [stability](ThreeWaits.lean#L72) · [transport](ThreeWaits.lean#L85) · [Report](ThreeWaits-log.txt)

### CountMotion · 6

[fourth](CountMotion.lean#L10) · [evenSteps](CountMotion.lean#L15) · [noLeak](CountMotion.lean#L39) · [probabilities](CountMotion.lean#L55) · [countRate](CountMotion.lean#L61) · [predict](CountMotion.lean#L68) · [Report](CountMotion-log.txt)

### Route · 7 from R22

[record](Route.lean#L13) · [minimum](Route.lean#L22) · [blind](Route.lean#L31) · [tolerance](Route.lean#L37) · [size](Route.lean#L48) · [price](Route.lean#L52) · [attain](Route.lean#L60) · [Report](Route-log.txt)

### OneContact · 5

[move](OneContact.lean#L31) · [identify](OneContact.lean#L57) · [count](OneContact.lean#L69) · [one](OneContact.lean#L84) · [hidden](OneContact.lean#L110) · [Report](OneContact-log.txt)

### HiddenTurn · 3

[ladder](HiddenTurn.lean#L11) · [blind](HiddenTurn.lean#L22) · [resolve](HiddenTurn.lean#L49) · [Report](HiddenTurn-log.txt)

### TimingControl · 7

[triangle](TimingControl.lean#L6) · [stationary](TimingControl.lean#L13) · [ceiling](TimingControl.lean#L24) · [model](TimingControl.lean#L30) · [noise](TimingControl.lean#L33) · [robustNull](TimingControl.lean#L37) · [robustModel](TimingControl.lean#L44) · [Report](TimingControl-log.txt)

### Uneven · 5

[twins](Uneven.lean#L7) · [reverse](Uneven.lean#L17) · [support](Uneven.lean#L24) · [range](Uneven.lean#L44) · [tv](Uneven.lean#L55) · [Report](Uneven-log.txt)
