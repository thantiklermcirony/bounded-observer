# Proof and replay guide

[Overview](README.md) · [Paper](Inside-engine.pdf) · [Source](Paper.tex) · [Interactive experiment](index.html) · [Verifier](verify.py) · [Inventory](SHA256SUMS.txt)

## Main result

[ClockLaw.chooseSpectrum](ClockLaw.lean#L48) consumes a lower bound for the count-based optimum, a strictly increasing integer spectrum, a primitive gap lattice, and centring of the extreme levels. Above the stated threshold it concludes the precise list of signed integer frequencies. [Reader.internalEight](Reader.lean#L55) and [Release.identify](Release.lean#L26) give the two eight-state implications. The measurement interpretation, physical estimates and hypotheses must still be justified before applying them.

The paper labels energies by residue for the measurement and sorts them for counting. The Lean files use a sequence of integers on natural indices. Only the first n enter the count. A finite strictly increasing list can be extended by unit steps after its last member. The Lean quantity probability sums the multiplicity of each ordered pair's total over all ordered pairs and divides by n cubed. A class of size r therefore contributes r squared in the numerator.

## Scope of formal verification

| Paper | Lean check | Outside the formalisation |
|---|---|---|
| 2–5 | [Decision.success](Decision.lean#L17) bounds the squared amplitudes of any block readout with column norms at most one. [Decision.matching](Decision.lean#L34) certifies saturation with aligned phases and the stated scale. | Vectorising the sign, Fourier moments, phase average, the readout representation, Fourier isometry and entropy identities. |
| 6 | [Counting.four](Counting.lean#L68) partitions all collisions. [Triples.countLaw](Triples.lean#L95) proves the exact count including missing reflected triples. [ClockLaw.optimal](ClockLaw.lean#L30) and [ClockLaw.discrete](ClockLaw.lean#L37) prove the ceiling, equality case and finite gap. | Applying the result to a physical ensemble with the tested capacity. |
| 7 | [Spacing.equivalent](Spacing.lean#L46) characterises progressions and [Selection.centred](Selection.lean#L39) recovers the centred lines. | The identification of first ray return with the gap lattice and the continuous operator reconstruction. |
| 8–9 | [Purity.mass](Purity.lean#L31), [Purity.fidelity](Purity.lean#L37) and [Purity.pairError](Purity.lean#L43) establish the scalar concentration and error estimates. | The multi-line optimal measurement, swap interpretation, averaging and trace distance. |
| 10–14 | [Reader.record](Reader.lean#L10) and [Reader.forcedLoss](Reader.lean#L16) check the aggregation. [Reader.tailFactor](Reader.lean#L45) checks the integer factorial bound. [Reader.certified](Reader.lean#L51) checks the sufficient score inequality. | The Hamiltonian, path reduction, norm estimates, periodic averaging, resolvent, integration and the walk expansion. |
| 15–16 | [Release.outcome](Release.lean#L6) controls projected probabilities. [Release.allStarts](Release.lean#L15) and [Release.allSparse](Release.lean#L22) combine the supplied error estimates. | Propagator estimates and physical interpretation. Binomial tails are calculated with exact fractions. |

This gives 54 Lean statements, including helpers. The paper is not a complete formalisation of quantum dynamics or a test on physical clocks.

## Reproducible calculations

* [compare.py](compare.py) enumerates integer spectra and equal sums. It checks the optimal measurement against a positive-operator upper bound and an independent product-basis read, then computes the larger-clock counterexamples. [Output](compare.txt)
* [realise.py](realise.py) builds both sign Hamiltonians, their vectorised packets and the tick tests. It verifies identical integer-time matrices despite a continuous difference. [Output](realise.txt)
* [motion.py](motion.py) evolves the exact reduced finite matrix including the detuned paths, using the symmetry reduction on page 11. The 257 samples are illustrative. [Output](motion.txt)
* [full.py](full.py) constructs the complete Hamiltonian for smaller instances and compares every offset against the reduction. It also tests the two swap preparations. [Output](full.txt)
* [certificate.py](certificate.py) uses rational arithmetic for the tail, loss sum and probability thresholds. The interval claim also relies on the analytic estimates on pages 12–13. [Output](certificate.txt)
* [release.py](release.py) compares coherent inputs with the averaged interaction for small complete matrices, then checks the conservative rational bounds for the large design. [Output](release.txt)
* The [offline comparison](index.html) computes the sector counts, conditional distribution and expanded spectra in the browser. Its headline scores are ideal measurement limits, separate from the finite detector.

## Reproduction

    python -B verify.py --portable
    python -B verify.py
    python -B verify.py --lean
    python -B print_paper.py

Start inside the unpacked study. The first checks the inventory, local links and printed reports. The second reruns all six calculations and checks transcripts. The third also compiles the nine modules in a clean temporary directory with warnings treated as errors.

Use Python 3.12, NumPy 2.3.5, SciPy 1.17.0, leanprover/lean4:v4.37.0-rc2 and [Mathlib 6ab08a03](https://github.com/leanprover-community/mathlib4/tree/6ab08a033f29692d52a38863426c26b85ddbd89e) with the corresponding built dependencies on LEAN_PATH. The reports use propext alone or propext, Classical.choice and Quot.sound. The optional [typesetting script](print_paper.py) requires pdfLaTeX, pypdf and ReportLab. It writes outside the checked folder by default. Keep assertions enabled. Running other tools that add files to the checked folder may invalidate the inventory.

## Theorem index

### ClockLaw · 6

[count](ClockLaw.lean#L16) · [exactGap](ClockLaw.lean#L26) · [optimal](ClockLaw.lean#L30) · [discrete](ClockLaw.lean#L37) · [chooseSpectrum](ClockLaw.lean#L48) · [eight](ClockLaw.lean#L56) · [Report](ClockLaw-log.txt)

### Counting · 7

[partition](Counting.lean#L20) · [flip12](Counting.lean#L29) · [flip34](Counting.lean#L34) · [swap](Counting.lean#L41) · [diag](Counting.lean#L48) · [diagonal](Counting.lean#L59) · [four](Counting.lean#L68) · [Report](Counting-log.txt)

### Decision · 4

[rowBound](Decision.lean#L8) · [success](Decision.lean#L17) · [matching](Decision.lean#L34) · [packed](Decision.lean#L42) · [Report](Decision-log.txt)

### Purity · 5

[concentration](Purity.lean#L5) · [unique](Purity.lean#L15) · [mass](Purity.lean#L31) · [fidelity](Purity.lean#L37) · [pairError](Purity.lean#L43) · [Report](Purity-log.txt)

### Reader · 8

[difference](Reader.lean#L5) · [record](Reader.lean#L10) · [forcedLoss](Reader.lean#L16) · [approximate](Reader.lean#L33) · [tailFactor](Reader.lean#L45) · [allowance](Reader.lean#L48) · [certified](Reader.lean#L51) · [internalEight](Reader.lean#L55) · [Report](Reader-log.txt)

### Release · 5

[outcome](Release.lean#L6) · [allowance](Release.lean#L12) · [allStarts](Release.lean#L15) · [allSparse](Release.lean#L22) · [identify](Release.lean#L26) · [Report](Release-log.txt)

### Selection · 5

[noLoss](Selection.lean#L17) · [fundamental](Selection.lean#L28) · [centred](Selection.lean#L39) · [deficit](Selection.lean#L47) · [sharp](Selection.lean#L53) · [Report](Selection-log.txt)

### Spacing · 7

[middle](Spacing.lean#L16) · [step](Spacing.lean#L22) · [forced](Spacing.lean#L29) · [sufficient](Spacing.lean#L39) · [equivalent](Spacing.lean#L46) · [unique](Spacing.lean#L49) · [parallel](Spacing.lean#L53) · [Report](Spacing-log.txt)

### Triples · 7

[sumJ](Triples.lean#L8) · [addMissing](Triples.lean#L28) · [restrict](Triples.lean#L51) · [count](Triples.lean#L59) · [doubleSum](Triples.lean#L80) · [six](Triples.lean#L86) · [countLaw](Triples.lean#L95) · [Report](Triples-log.txt)
