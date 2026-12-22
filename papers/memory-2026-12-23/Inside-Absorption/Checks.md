# How to check the internal record

[Overview](README.md) · [Paper](Internal-record.pdf) · [Typesetting source](Paper.tex) · [Verify](verify.py) · [File hashes](SHA256SUMS.txt)

## Where the formal claim starts and ends

Read [InternalRecord.one](InternalRecord.lean) first. The expression at the entrance evaluates the **future bit effect pulled back through the specified circuit**. The bit physically at the entrance can still be zero. The assumption called `ready` computes the pulled-back quantity from the prepared input. The proof transfers that value to the measured exit and applies the two-sided finite bound. It also proves the denominator at the exit is positive.

The data in [Reading.Run](Reading.lean) include an invariant comparison distribution and a bound on each step's action on count functions. [Slope.Line](Slope.lean) describes the finite range of feasible counts. A finite experiment can be extended mathematically by ideal steps after the last physical contact. The proof only uses the steps through the requested reading.

| Part | Status |
|---|---|
| Return test, worst-case bias, pair interference, pure branch rank and finite prediction | Lean proves the stated algebra under explicit hypotheses. The spectral and gate constructions that supply those hypotheses are written out in the paper. |
| From the conserved group to the ensemble bound | Three R20 sources are reproduced byte for byte in the r20 directory. They contribute 22 of the 63 declarations checked here. |
| Uniform random flag and optimal contrast | Lean checks the two-sign average and the discrete relative entropy argument given a normalized tilt with zero score. The stationary-state reduction, existence of the tilt and physical implementation are written proofs. |
| Sharp final-count capacity and the alternative mixed implementation | Written proofs with finite checks. They have different requirements on initial purity and what the apparatus must reproduce. |
| Statistical comparison and dynamics | [Apparatus calculation](apparatus.py) and [report](apparatus.txt) cover 85,320 adjacent count cases, a 45,360-dimensional Hamiltonian, the 216-state reference, 264 clocks and exact binomial tails. |
| Preparation | [Cost calculation](price.py) and [report](price.txt) compare the complete reduced maps in 21 small charge sectors, optimize six contrasts and check the pure-capacity threshold through 80 sites. |

## Reproduce

Work in a clean copy of this directory. The verifier checks the complete file list, so keep temporary files outside it and run Python with assertions enabled. The portable pass needs only Python. The next two passes used Python 3.12, NumPy 2.3.5 and SciPy 1.17.0. They compare the printed numerical transcripts exactly. Different libraries may round a final digit differently.

    python -B verify.py --portable
    python -B verify.py
    python -B verify.py --lean

The final command compiles the 13 modules in order into an empty temporary directory with warnings treated as errors. Use Lean `leanprover/lean4:v4.37.0-rc2` and Mathlib at [6ab08a03](https://github.com/leanprover-community/mathlib4/tree/6ab08a033f29692d52a38863426c26b85ddbd89e). Put the compiled library directories for Mathlib and its dependencies on LEAN_PATH. No other Bounded Observer modules are needed. Every printed report lists propext, Classical.choice and Quot.sound. The portable pass checks stored reports. Only the compiler pass replays the Lean proofs.

[Rebuild the paper](print_paper.py) using pdfLaTeX with Latin Modern, Python, pypdf and ReportLab. The default output goes to the parent directory. The diagram is drawn from the exact three-position example. PDF metadata may vary between installations.

    python -B print_paper.py

## Proof index

41 new declarations and 22 reused. Each theorem link points to its first line. Only the direct conditional theorem joins the endpoint comparison to the finite prediction. The auxiliary results have their own hypotheses.

### PairSource · 8 from R20

[clearOf](r20/PairSource.lean#L24) · [inside](r20/PairSource.lean#L31) · [balance](r20/PairSource.lean#L39) · [additive](r20/PairSource.lean#L44) · [product](r20/PairSource.lean#L54) · [diagonal](r20/PairSource.lean#L67) · [canAdd](r20/PairSource.lean#L77) · [canMultiply](r20/PairSource.lean#L85) · [Report](r20/PairSource-log.txt)

### Prepare · 8 from R20

[root](r20/Prepare.lean#L11) · [factor](r20/Prepare.lean#L20) · [contract](r20/Prepare.lean#L26) · [repeated](r20/Prepare.lean#L35) · [prior](r20/Prepare.lean#L46) · [numerical](r20/Prepare.lean#L52) · [loglaw](r20/Prepare.lean#L54) · [together](r20/Prepare.lean#L65) · [Report](r20/Prepare-log.txt)

### Room · 6 from R20

[gap](r20/Room.lean#L16) · [finite](r20/Room.lean#L24) · [lipschitz](r20/Room.lean#L37) · [tangent](r20/Room.lean#L51) · [pooled](r20/Room.lean#L75) · [stationarity](r20/Room.lean#L126) · [Report](r20/Room-log.txt)

### Route · 7

[record](Route.lean#L13) · [minimum](Route.lean#L22) · [blind](Route.lean#L31) · [tolerance](Route.lean#L37) · [size](Route.lean#L48) · [price](Route.lean#L52) · [attain](Route.lean#L60) · [Report](Route-log.txt)

### Contact · 6

[rest](Contact.lean#L15) · [all](Contact.lean#L21) · [cross](Contact.lean#L26) · [tagged](Contact.lean#L33) · [twoPhases](Contact.lean#L40) · [visibility](Contact.lean#L54) · [Report](Contact-log.txt)

### Slope · 5

[mass](Slope.lean#L13) · [gradient](Slope.lean#L24) · [shrink](Slope.lean#L83) · [span](Slope.lean#L112) · [oscillation](Slope.lean#L121) · [Report](Slope-log.txt)

### Reading · 5

[average](Reading.lean#L9) · [steady](Reading.lean#L42) · [spread](Reading.lean#L48) · [accumulate](Reading.lean#L57) · [finite](Reading.lean#L75) · [Report](Reading-log.txt)

### Inside · 3

[units](Inside.lean#L10) · [equilibrium](Inside.lean#L39) · [prediction](Inside.lean#L63) · [Report](Inside-log.txt)

### Clockwork · 4

[coupled](Clockwork.lean#L12) · [read](Clockwork.lean#L22) · [conditional](Clockwork.lean#L34) · [keeps](Clockwork.lean#L40) · [Report](Clockwork-log.txt)

### Ends · 3

[move](Ends.lean#L12) · [certificate](Ends.lean#L20) · [criterion](Ends.lean#L29) · [Report](Ends-log.txt)

### Bias · 3

[upper](Bias.lean#L6) · [variation](Bias.lean#L20) · [sharp](Bias.lean#L35) · [Report](Bias-log.txt)

### InternalRecord · 1

[one](InternalRecord.lean#L17) · [Report](InternalRecord-log.txt)

### Price · 4

[random](Price.lean#L11) · [contrast](Price.lean#L23) · [relativeNonneg](Price.lean#L30) · [optimal](Price.lean#L47) · [Report](Price-log.txt)
