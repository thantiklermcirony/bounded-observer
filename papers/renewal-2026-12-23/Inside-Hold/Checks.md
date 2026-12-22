# Proof and replay guide

[Overview](README.md) · [Paper](Inside-hold.pdf) · [Source](Paper.tex) · [Interactive receiver](index.html) · [Verifier](verify.py) · [Inventory](SHA256SUMS.txt)

## Scope of the formal proof

There are 42 statements in eight Lean files. The main [finite interval theorem](Hold.lean#L28) combines a real rotation identity with return-amplitude bounds. The [mean theorem](Hold.lean#L12) takes a finite mode decomposition as input. The [five-read theorem](Hold.lean#L45) takes bounds on the rejected vector of each individual measurement. No single statement proves the complete paper, the physical existence of this apparatus or the full Bounded Observer programme.

| Pages | Checked in Lean | Additional written mathematics |
|---|---|---|
| 2–3 | [Edge.one](Edge.lean#L43) derives the response from commutation, two unit rows and within-cell and link norm identities. [Edge.oldValue](Edge.lean#L61) separates the starting bias. | Physical charge subspace, Pauli representation, conversion to Majoranas, generator, covariance and the first two rows of the exponential. |
| 4–5 | [Modes.tail](Modes.lean#L17) and [Modes.one](Modes.lean#L32) bound the mean from orthogonal-mode data. [Hold.mean](Hold.lean#L12) gives the two sides. | Spectral theorem, bidiagonal singular values, dephasing, boundary mode formula, first-link taper and its limiting eigenvectors. |
| 6–8 | [Interval.window](Interval.lean#L16), [Interval.longCase](Interval.lean#L23) and [Interval.smallCase](Interval.lean#L43) combine return estimates and bound the final interpolation. [Tuning.detuned](Tuning.lean#L26) gives the mismatched cap from the single-mode estimate. | Half-line spectral density, integration by parts, finite propagation estimate, resolvent comparison, matrix rounding and derivative bounds. The exact numerical grid is checked separately with integers. |
| 9 | [Repeat.many](Repeat.lean#L21) proves a telescoping equality for the surviving vector. [Repeat.one](Repeat.lean#L33) bounds the total error. | Relate rejected vectors to physical projectors in the Heisenberg picture. Regard a complex purification as a real inner product space. |
| 10 | [Ready.selected](Ready.lean#L31) and [Ready.noTime](Ready.lean#L50) give selection and wrong-pass bounds for a finite distribution. | Independence conditional on time, integral version and accounting for the extra reference systems. |
| 11–12 | [Price.one](Price.lean#L55) proves the six-weight inequality and its sum. [Hold.corner](Hold.lean#L56) simplifies the two-pair case. | Rotate within degenerate energy spaces, identify projection ranks and construct the saturating energy bases. The infimum allows increasing tracial ancillary dimension. |
| 13–15 | [Tuning.reference](Tuning.lean#L37) checks cancellation of a shared sign. | Equilibrium preparation, the unitary symmetry of histories, information accounting, test design and interpretation. |

## Calculation paths

Run from a fresh, unchanged folder. Python 3.12 was used with NumPy 2.3.5 and SciPy 1.17.0. Floating-point formatting can vary by system.

- [hold.py](hold.py) compares the complete physical tensor product for one to three dimers with the skew rotation and with the scalar return formula. It also tests the original timed law and an independent spectral average. [Transcript](hold.txt)
- [exact.py](exact.py) certifies one-read success throughout [60, 140] for seven ideal dimers. It uses the standard library only, with rational and integer arithmetic. The quoted 5,121-point minimum includes both endpoints. The column and interpolation error proof is on page 8. [Transcript](exact.txt)
- [clock.py](clock.py) works with singular modes, tracial initial memory, truncated models and the full 256-state sector. It calculates every correct branch of the five-read experiment, the frequency perturbation, the tapered coupling limit and the larger interval. Sampling the long chain is a cross-check. Its interval guarantee follows independently from page 6. [Transcript](clock.txt)
- [price.py](price.py) constructs 52 full Fourier energy bases with several ancillary dimensions. It compares dephased errors with the exact counting formula and the extremal bound. [Transcript](price.txt)
- [Interactive example](index.html) independently diagonalises the small tridiagonal matrices in the browser using Jacobi rotations. The curves are stand-alone observations. The sequential table uses the separate conditioned calculation.

## Reproduction

    python -B verify.py --portable
    python -B verify.py
    python -B verify.py --lean
    python -B print_paper.py

The portable check verifies inventory, hashes, local references and recorded Lean dependencies. The second adds four transcript comparisons. The third recompiles all eight modules in a temporary folder with warnings treated as errors. Use leanprover/lean4:v4.37.0-rc2 and [Mathlib 6ab08a03](https://github.com/leanprover-community/mathlib4/tree/6ab08a033f29692d52a38863426c26b85ddbd89e) with the corresponding built dependencies on LEAN_PATH. All 42 reports list propext, Classical.choice and Quot.sound. These are Lean proof dependencies.

The optional [typesetting script](print_paper.py) requires the numerical dependencies, pdfLaTeX, pypdf and ReportLab. It writes outside the checked folder by default. Keep assertions enabled. The study contains no human data or measured hardware results.

## Theorem index

### Edge · 5

[rows](Edge.lean#L14) · [drift](Edge.lean#L25) · [one](Edge.lean#L43) · [sign](Edge.lean#L55) · [oldValue](Edge.lean#L61) · [Report](Edge-log.txt)

### Hold · 4

[mean](Hold.lean#L12) · [one](Hold.lean#L28) · [readFive](Hold.lean#L45) · [corner](Hold.lean#L56) · [Report](Hold-log.txt)

### Interval · 8

[det](Interval.lean#L6) · [window](Interval.lean#L16) · [longCase](Interval.lean#L23) · [stepBound](Interval.lean#L29) · [interpolate](Interval.lean#L38) · [smallCase](Interval.lean#L43) · [average](Interval.lean#L49) · [decay](Interval.lean#L53) · [Report](Interval-log.txt)

### Modes · 6

[oneMode](Modes.lean#L6) · [tail](Modes.lean#L17) · [tangent](Modes.lean#L29) · [one](Modes.lean#L32) · [width](Modes.lean#L49) · [floor](Modes.lean#L60) · [Report](Modes-log.txt)

### Price · 6

[line](Price.lean#L9) · [ordered](Price.lean#L18) · [cell](Price.lean#L43) · [one](Price.lean#L55) · [onePair](Price.lean#L66) · [corner](Price.lean#L70) · [Report](Price-log.txt)

### Ready · 4

[falsePass](Ready.lean#L6) · [accept](Ready.lean#L19) · [selected](Ready.lean#L31) · [noTime](Ready.lean#L50) · [Report](Ready-log.txt)

### Repeat · 3

[step](Repeat.lean#L11) · [many](Repeat.lean#L21) · [one](Repeat.lean#L33) · [Report](Repeat-log.txt)

### Tuning · 6

[trapped](Tuning.lean#L6) · [slow](Tuning.lean#L21) · [detuned](Tuning.lean#L26) · [reference](Tuning.lean#L37) · [shape](Tuning.lean#L41) · [cap](Tuning.lean#L44) · [Report](Tuning-log.txt)
