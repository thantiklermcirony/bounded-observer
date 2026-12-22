# Proof and replay guide

[Overview](README.md) · [Paper](Inside-echo.pdf) · [Source](Paper.tex) · [Interactive experiment](index.html) · [Verifier](verify.py) · [Inventory](SHA256SUMS.txt)

## Where the assumptions enter

The paper uses ordinary finite complex quantum theory and a fixed clock. It does not assume a site decomposition in the reconstruction. The exact operator identity uses faithfulness on the tested space. The thermodynamic, noise and statistical calculations use a maximally mixed reset. All memories in the protocol need accurately timed control. The continuous path identification also needs the spectral condition on pages 10–12.

## Which claims have formal checks?

| Paper | Lean scope | Mathematical work outside Lean |
|---|---|---|
| 2–3, forward test | [Echo.twoTests](Echo.lean#L27) proves the ring equivalence for one interruption with two explicit implications from faithfulness. The raw pair and insertion expressions are scaled by 2 and 4. | Quantum probabilities, trace faithfulness, iteration of shifts over the entire list. |
| 4–5, slots and rival | [Word.twoSlots](Word.lean#L21) and related identities handle disjoint pairs before multiplication by the phase. [Word.dimension](Word.lean#L30) counts a finite basis given equivalent word fibres. | Spectral decomposition, basis equivalences from flips, matrix units and sector construction. |
| 6–7, use of the port | [Pulse.storeMinus](Pulse.lean#L28) and companion identities check the quarter turns with the two square-root denominators suppressed. [Word.conditionalProjection](Word.lean#L44) checks the compression behind the history law. | State preparation sequence, entropy cost and induction over adaptive histories. |
| 8, one-bit stability | [Recovery.randomWrite](Recovery.lean#L12) checks unnormalised branches. [Recovery.oneCycle](Recovery.lean#L25) proves the bound in a real inner product space. Its hypotheses include the projection inequality, mirror norms, orthogonal splitting, invariance and the pulse error estimate. | Identifying the matrix operations and deriving those hypotheses and the operational success probability. |
| 9, approximate dimension | [Noise.combined](Noise.lean#L12) sums over reversed delays. [Noise.gramBound](Noise.lean#L26) combines the scalar rank estimates. | Product conjugation, Hilbert–Schmidt estimates and the Gram rank argument. |
| 10–12, hidden frequencies | [Spectrum.speed](Spectrum.lean#L14), [Spectrum.totalGap](Spectrum.lean#L29) and [Probe.mask](Probe.lean#L27) check the odd-square mean, weighted cost gap and finite cosine integrals. | Spectral theorem, Fourier inversion, sampling and concentration, and the interpolation argument. |
| 13–15, continuous paths | [Window.link](Window.lean#L36) checks the simplified norm ratio. [Window.resolved](Window.lean#L11), [Window.plateau](Window.lean#L16), [Window.optimal](Window.lean#L24) and [Window.excess](Window.lean#L28) check the time-window algebra and the finite weight bound. | Orthogonal polynomials, both operator representations, mode dynamics, tag overlap and time averaging. |

The 52 statements include intermediate algebra and bounds. The whole reconstruction has a paper proof with formalised parts. It is not a single fully formalised physical theorem.

## Independent calculations

- [experiment.py](experiment.py) enumerates normalised branch probabilities via projections, pulses and matrix exponentials. It tests both specified alternatives and 162 additional Hamiltonians on a fixed grid. [Results](experiment.txt)
- [register.py](register.py) checks all words through five slots, all 32 transcripts in the five-read example, 80 read starts per slot count, and detector unitaries for two to four slots. The curve samples illustrate the analytic interval bound. [Results](register.txt)
- [paths.py](paths.py) checks the polynomial norm formula with exact rational arithmetic, two tridiagonal spectral families through 128 slots and matrix identities through six slots. [Results](paths.txt)
- [probe.py](probe.py) compares grid sampling with continuous quadrature and tests individual lines. The proof of the filter integral is in Probe.lean. [Results](probe.txt)
- [Interactive experiment](index.html) uses closed formulas locally. The noise sliders give one-sided correlation inputs. Its probabilities are theoretical.

## Reproduction

    python -B verify.py --portable
    python -B verify.py
    python -B verify.py --lean
    python -B print_paper.py

Start inside the unpacked study. The first checks the inventory, local links and printed reports. The second reruns all four calculations and checks transcripts. The third also compiles the eight modules in a clean temporary directory with warnings treated as errors.

Use Python 3.12, NumPy 2.3.5, SciPy 1.17.0, leanprover/lean4:v4.37.0-rc2 and [Mathlib 6ab08a03](https://github.com/leanprover-community/mathlib4/tree/6ab08a033f29692d52a38863426c26b85ddbd89e) with the corresponding built dependencies on LEAN_PATH. The reports use propext alone or propext, Classical.choice and Quot.sound. The optional [typesetting script](print_paper.py) requires pdfLaTeX, pypdf and ReportLab. It writes outside the checked folder by default. Keep assertions enabled. Running other tools that add files to the checked folder may invalidate the inventory.

## Theorem index

### Echo · 6

[antiReturn](Echo.lean#L11) · [echoSquare](Echo.lean#L18) · [twoTests](Echo.lean#L27) · [errorTransfer](Echo.lean#L52) · [oppositeGap](Echo.lean#L57) · [translate](Echo.lean#L60) · [Report](Echo-log.txt)

### Noise · 8

[defect](Noise.lean#L6) · [nonnegativeScore](Noise.lean#L9) · [combined](Noise.lean#L12) · [wordError](Noise.lean#L19) · [gramBound](Noise.lean#L26) · [delay](Noise.lean#L33) · [recovered](Noise.lean#L39) · [halfPercent](Noise.lean#L44) · [Report](Noise-log.txt)

### Probe · 5

[vanish](Probe.lean#L8) · [overlap](Probe.lean#L13) · [mask](Probe.lean#L27) · [remaining](Probe.lean#L35) · [secondMoment](Probe.lean#L39) · [Report](Probe-log.txt)

### Pulse · 8

[inverse](Pulse.lean#L7) · [turn](Pulse.lean#L12) · [record](Pulse.lean#L19) · [storePlus](Pulse.lean#L24) · [storeMinus](Pulse.lean#L28) · [read](Pulse.lean#L33) · [independent](Pulse.lean#L38) · [meanSuccess](Pulse.lean#L43) · [Report](Pulse-log.txt)

### Recovery · 5

[difference](Recovery.lean#L8) · [randomWrite](Recovery.lean#L12) · [oneCycle](Recovery.lean#L25) · [shifted](Recovery.lean#L42) · [readGuarantee](Recovery.lean#L46) · [Report](Recovery-log.txt)

### Spectrum · 6

[oddSquares](Spectrum.lean#L6) · [speed](Spectrum.lean#L14) · [firstAlias](Spectrum.lean#L22) · [totalGap](Spectrum.lean#L29) · [sampleIrrational](Spectrum.lean#L46) · [finiteCutoff](Spectrum.lean#L55) · [Report](Spectrum-log.txt)

### Window · 6

[recombine](Window.lean#L5) · [resolved](Window.lean#L11) · [plateau](Window.lean#L16) · [optimal](Window.lean#L24) · [excess](Window.lean#L28) · [link](Window.lean#L36) · [Report](Window-log.txt)

### Word · 8

[pairSquare](Word.lean#L7) · [flipOwn](Word.lean#L13) · [passOther](Word.lean#L17) · [twoSlots](Word.lean#L21) · [wrap](Word.lean#L26) · [dimension](Word.lean#L30) · [conditionalProjection](Word.lean#L44) · [selectiveErase](Word.lean#L51) · [Report](Word-log.txt)
