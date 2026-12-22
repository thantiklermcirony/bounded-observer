# What was checked

[Overview](README.md) · [Typeset paper](Inside-supply.pdf) · [Source](Paper.tex) · [Interactive comparison](index.html) · [Verifier](verify.py) · [Inventory](SHA256SUMS.txt)

## Boundaries of the Lean proof

**67 statements across 14 files.** The 21 in Routing, Gates and Clean are reproduced from *What can a meter learn and return?* The other 46 are new to this study. The files formalise parts of the argument. They do not form a Lean proof of the entire paper or a derivation of the physics from the programme's first axiom.

| Claim | Formal part | What still uses the written proof |
|---|---|---|
| A record costs a fixed reference probability | [Readout.reference](Readout.lean#L26), [Readout.one](Readout.lean#L46), [Capacity.optimal](Capacity.lean#L69) | Obtain the stochastic matrix in the input eigenbasis from a charge-conserving unitary, remove coherences across total charge and count the neutral output labels. |
| A device can be read and restored | [Clean.one](Clean.lean#L55), [Exchange.one](Exchange.lean#L21), [Exchange.many](Exchange.lean#L55) | The finite real maps act on active paths. The old word is carried as an index and the old tag is retained. Exchange.extract only collects coefficients of the proved returned product vector. The tensor extension to auxiliary swaps, complex amplitudes and the whole Hamiltonian is written out on pp. 4–6. |
| One design can serve many inputs | [Capacity.pack](Capacity.lean#L47), [Common.one](Common.lean#L19), [Common.fit](Common.lean#L48) | Identify invariant matrices using ordered pair counts, complete an orthonormal basis and estimate shell sizes. Common.one works for arbitrary families of finite-dimensional complex linear maps. |
| The early interval has low error | [Window.early](Window.lean#L7), [Window.one](Window.lean#L38) | Derive the reflected half-line solution, Fourier norm and truncation bound. Enter those bounds and the valid path probabilities in Lean. |
| The entire-word success has a sharp limiting rate | [Spectral.tails](Spectral.lean#L40) and the bounds above | The overlap coupling, domination of rank-one terms in each charge sector, Stirling estimate, law of large numbers and central limit arguments are written mathematics. No claim of a formally verified limit. |
| Four-site diagnostic | [Pairs.detect](Pairs.lean#L22), [Pairs.tolerance](Pairs.lean#L29), [Pairs.outage](Pairs.lean#L46) | Derive the moments from the quantum preparation and disjoint pair measurement. Lean proves finite mixture statements. The integral version uses nonnegative variance. |
| Uniform local views with hidden order | [Unseen.reduce](Unseen.lean#L9), [Unseen.tail](Unseen.lean#L28), [Blind.advice](Blind.lean#L27), [Blind.shifts](Blind.lean#L44) | Identify the indicator basis of the marginals, the forbidden tail and the charge sectors, then apply the dimension counts. Lean uses Mathlib's convex hull theorem and verifies the average-success bound. |
| First response in the pair model | [Onset.delay](Onset.lean#L19), [Onset.cancel](Onset.lean#L28), [Onset.fourth](Onset.lean#L61) | The support growth lemma assumes a step inside the touched set. Page 14 proves why the partial trace needs this. Lean checks the Jacobi cancellation for commuting controls, a path count and the four-dimensional example for h=1. Page 15 derives the general chain coefficient. |
| Exact timed receiver | [PairMeter.unit](PairMeter.lean#L11), [PairMeter.square](PairMeter.lean#L22), [PairMeter.law](PairMeter.lean#L31), [PairMeter.ceiling](PairMeter.lean#L43), [PairMeter.value](PairMeter.lean#L51) | Lean checks the controls, the square of the reduced matrix, the two-sector probability formula, the binary mixture bound and its information value. Pages 16–17 derive the reduction, the exponential, the fixed-sector spectral bound for the other task and the final state. |

## Independent computations

- [supply.py](supply.py) and [transcript](supply.txt) use integer eigenvalue numerators for rational strength and exact fractional cuts. Dense matrices check 144 charge blocks through six sites. The lower bound searches a finite list of clock lengths. The leakage term is rounded up by capping its exponent at 512. Decimal rows are rounded for display.
- [checks.py](checks.py) and [transcript](checks.txt) reuse the matrix definitions from the previous paper in [meter.py](meter.py). They test forward and backward actions, 2,592 return labels, 155 sampled times via sine transforms, full reduced states through three sites and the two disjoint pair moments. The finite-time guarantee uses the analytical bound.
- [hidden.py](hidden.py) and [transcript](hidden.txt) verify all integer inequalities on the radius, moment and available space. They also count all words of the explicit four-letter grouping by convolution. The 32-site existence proof uses convex reduction. It constructs no list of the individual support words.
- [arrival.py](arrival.py) and [transcript](arrival.txt) compute nested commutators by excitation sector for h from 1 to 7. All matrix entries use small Gaussian integers within exact binary floating-point range. The trace reported is for one off-diagonal direction, including the sum over the two tag states. Multiply by the conjugate phase, include the other direction, divide by twice the ternary dimension and use the Taylor factorial to get the paper's coefficient.

- [swap.py](swap.py) and [transcript](swap.txt) build the 18-dimensional receiver independently of the two-dimensional calculation. The test uses both signs for the source and the coupling, five strengths, and 101 read times. It checks the full source and tag state at the peak.

## Replay

With Python 3.12 and assertions enabled, run from the unmodified extracted folder. The portable check uses only the standard library. Calculations use NumPy 2.3.5 and SciPy 1.17.0. Rendering the paper is optional. Numerical formatting can vary on other systems.

    python -B verify.py --portable
    python -B verify.py
    python -B verify.py --lean
    python -B print_paper.py

The third command also compiles each module in order into a clean temporary directory with warnings treated as errors. Use leanprover/lean4:v4.37.0-rc2 and [Mathlib 6ab08a03](https://github.com/leanprover-community/mathlib4/tree/6ab08a033f29692d52a38863426c26b85ddbd89e) with Mathlib's build and its dependencies on LEAN_PATH. All 67 reports are checked against the compiler. Onset.cancel uses propext alone. The remaining 66 list propext, Classical.choice and Quot.sound. The [rendering script](print_paper.py) uses pdfLaTeX, pypdf and ReportLab and places its output outside the checked directory by default.

## Theorem index

### Blind · 4

[average](Blind.lean#L8) · [worst](Blind.lean#L16) · [advice](Blind.lean#L27) · [shifts](Blind.lean#L44) · [Report](Blind-log.txt)

### Capacity · 4

[ceiling](Capacity.lean#L12) · [floor](Capacity.lean#L36) · [pack](Capacity.lean#L47) · [optimal](Capacity.lean#L69) · [Report](Capacity-log.txt)

### Clean · 6

[first](Clean.lean#L6) · [last](Clean.lean#L11) · [middle](Clean.lean#L15) · [compare](Clean.lean#L26) · [record](Clean.lean#L46) · [one](Clean.lean#L55) · [Report](Clean-log.txt)

### Common · 4

[combine](Common.lean#L8) · [one](Common.lean#L19) · [fit](Common.lean#L48) · [qualifies](Common.lean#L59) · [Report](Common-log.txt)

### Exchange · 5

[putBack](Exchange.lean#L12) · [one](Exchange.lean#L21) · [extracts](Exchange.lean#L42) · [many](Exchange.lean#L55) · [phaseSq](Exchange.lean#L69) · [Report](Exchange-log.txt)

### Gates · 8

[half](Gates.lean#L13) · [signSq](Gates.lean#L17) · [atKet](Gates.lean#L25) · [act](Gates.lean#L38) · [injectFront](Gates.lean#L58) · [injectBack](Gates.lean#L62) · [encode](Gates.lean#L66) · [decode](Gates.lean#L70) · [Report](Gates-log.txt)

### Onset · 6

[count](Onset.lean#L12) · [delay](Onset.lean#L19) · [cancel](Onset.lean#L28) · [paths](Onset.lean#L36) · [survives](Onset.lean#L41) · [fourth](Onset.lean#L61) · [Report](Onset-log.txt)

### PairMeter · 6

[unit](PairMeter.lean#L11) · [square](PairMeter.lean#L22) · [law](PairMeter.lean#L31) · [best](PairMeter.lean#L38) · [ceiling](PairMeter.lean#L43) · [value](PairMeter.lean#L51) · [Report](PairMeter-log.txt)

### Pairs · 5

[variance](Pairs.lean#L10) · [detect](Pairs.lean#L22) · [tolerance](Pairs.lean#L29) · [exampleValues](Pairs.lean#L41) · [outage](Pairs.lean#L46) · [Report](Pairs-log.txt)

### Readout · 3

[bounded](Readout.lean#L12) · [reference](Readout.lean#L26) · [one](Readout.lean#L46) · [Report](Readout-log.txt)

### Routing · 7

[addresses](Routing.lean#L46) · [levels](Routing.lean#L48) · [paths](Routing.lean#L52) · [distinctInput](Routing.lean#L57) · [orthogonal](Routing.lean#L65) · [disjoint](Routing.lean#L70) · [coverage](Routing.lean#L76) · [Report](Routing-log.txt)

### Spectral · 3

[plus](Spectral.lean#L11) · [minus](Spectral.lean#L22) · [tails](Spectral.lean#L40) · [Report](Spectral-log.txt)

### Unseen · 3

[reduce](Unseen.lean#L9) · [tail](Unseen.lean#L28) · [record](Unseen.lean#L38) · [Report](Unseen-log.txt)

### Window · 3

[early](Window.lean#L7) · [window](Window.lean#L23) · [one](Window.lean#L38) · [Report](Window-log.txt)
