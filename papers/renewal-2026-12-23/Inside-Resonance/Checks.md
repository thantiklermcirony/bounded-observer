# Proof and replay guide

[Overview](README.md) · [Paper](Inside-resonance.pdf) · [Source](Paper.tex) · [Interactive comparison](index.html) · [Results](compare.txt) · [Verifier](verify.py) · [Inventory](SHA256SUMS.txt)

## Read the bridge in three steps

1. [Composition.calibrated](Composition.lean#L56) calls the R22 variation bound. [Composition.coordinate](Composition.lean#L7) gives the exact tanh expression. [Composition.within](Composition.lean#L33) proves the two-step inequality and equality test given positive extrema. [Composition.attained](Composition.lean#L66) supplies a two-label equality case. The passage from arrays of weights to their extrema and their common maximizers is written on page 2.
2. [Sectors.endpoint](Sectors.lean#L11) proves equality of the two sums for any complex matrix with the stated energy blocks and a sign constant within each block. [Sectors.witness](Sectors.lean#L67) constructs two stationary outer products, giving opposite endpoint weights when there are different signs at one energy. These are unnormalized. The physical probabilities use a factor 1/2 to normalize each outer product, the squared basis amplitude 1/N and the bit prior 1/2. Positivity, postselection and the general complex-vector dichotomy are written arguments.
3. [Prefixes.equivalent](Prefixes.lean#L40) equates absence of the integer relation to constancy of signs. [Prefixes.equal_readings](Prefixes.lean#L73) and [Prefixes.flipped_readings](Prefixes.lean#L78) connect this equivalence to both matrix results. [Loss.identity](Loss.lean#L8) proves the loss formula from counts supplied for each order, with [Loss.optimal](Loss.lean#L28) characterizing saturation. The subgroup counts, the information identity and the reduction of quantum guessing to stabilizers are written proofs. The earlier 19-page study in the cumulative archive supplies the quantum reduction.

[compare.py](compare.py) tests both routes with exact arithmetic, including the probabilities of every hand pattern and the reduced tables for the three witnesses. It also checks the distinction between fixed and optimized initial probabilities. None of these are measurements on a physical device.

[Decision.lower](Decision.lean#L10) and [Decision.optimal](Decision.lean#L23) prove the equal-prior optimum once the common sign-word description is supplied. The proof that this describes arbitrary quantum decisions is on page 8. [decision.py](decision.py) enumerates the measured distributions, checks 80 exact decision problems and exhausts count-based rules through four copies. [Decision results](decision.txt)

## Reproduction

    python -B verify.py --portable
    python -B verify.py
    python -B verify.py --lean
    python -B print_paper.py

Start inside the unpacked study. The first command checks hashes, references and the 28 stored reports. The second also repeats the calculations. The third repeats the proofs in an empty temporary build directory with warnings treated as errors. The printed reports use at most propext, Classical.choice and Quot.sound. Three theorems are copied unchanged from R22 in Bias.lean. The remaining 25 declarations belong to this study.

The arithmetic uses the Python 3.12 standard library. For Lean use leanprover/lean4:v4.37.0-rc2 and [Mathlib 6ab08a03](https://github.com/leanprover-community/mathlib4/tree/6ab08a033f29692d52a38863426c26b85ddbd89e) with the corresponding compiled dependencies on LEAN_PATH. The optional [typesetting script](print_paper.py) requires pdfLaTeX, pypdf and ReportLab. It writes outside the checked directory by default. Keep assertions enabled.

## Theorem index

### Bias · 3

[upper](Bias.lean#L6) · [variation](Bias.lean#L20) · [sharp](Bias.lean#L35) · [Report](Bias-log.txt)

### Composition · 5

[coordinate](Composition.lean#L7) · [compose](Composition.lean#L23) · [within](Composition.lean#L33) · [calibrated](Composition.lean#L56) · [attained](Composition.lean#L66) · [Report](Composition-log.txt)

### Decision · 4

[lower](Decision.lean#L10) · [optimal](Decision.lean#L23) · [pure](Decision.lean#L34) · [twenty](Decision.lean#L44) · [Report](Decision-log.txt)

### Loss · 4

[identity](Loss.lean#L8) · [optimal](Loss.lean#L28) · [eight](Loss.lean#L37) · [extra](Loss.lean#L41) · [Report](Loss-log.txt)

### Prefixes · 7

[inverse](Prefixes.lean#L12) · [binary](Prefixes.lean#L26) · [difference](Prefixes.lean#L30) · [excluded](Prefixes.lean#L34) · [equivalent](Prefixes.lean#L40) · [equal_readings](Prefixes.lean#L73) · [flipped_readings](Prefixes.lean#L78) · [Report](Prefixes-log.txt)

### Sectors · 5

[endpoint](Sectors.lean#L11) · [criterion](Sectors.lean#L26) · [still](Sectors.lean#L44) · [contrast](Sectors.lean#L50) · [witness](Sectors.lean#L67) · [Report](Sectors-log.txt)
