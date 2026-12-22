# Proof and replay guide

[Overview](README.md) · [Paper](Inside-answer.pdf) · [Source](Paper.tex) · [Verification](verify.py) · [Inventory](SHA256SUMS.txt)

## Where the formal result begins

The finite labels are explicit. The 108 coordinates are three ternary sites, a two-level carrier and a neutral bit. The model specifies an oriented pair, a spectator and a signed swap that has zero action outside its active subspace. The reversal flag changes the sign only at visible charge three. No sign or address is supplied to the encoder and decoder.

* [Routing](Routing.lean) checks the basis labels, charge, six addresses, signs of the encoder overlap, uniqueness of decoder inputs and the number of addresses active on a word outside charge three. The finite enumerations use the Lean kernel.
* [Gates](Gates.lean) defines actual real linear maps on those coordinates. The encoder and decoder are partial isometries. In the formal algebra their zero extensions are used, so no arbitrary action on unused directions enters the conclusion.
* [Clean.one](Clean.lean#L55) computes the product of three signed exchanges and two fixed maps for arbitrary real amplitudes on both initial charge levels. The final sign is independent of those amplitudes. The physical pulses at π/2 contribute a common additional factor of i.
* [Ground.one](Ground.lean#L89) proves that zero energy of the forward sum of squares is equivalent to a history with the prescribed input and returned amplitudes. [Answer.one](Answer.lean#L46) gives the endpoint ratio for a state having nonzero entrance amplitude. The ground-space result also implies that zero entrance gives the zero vector. [Existence](Answer.lean#L59) rules out an empty condition.
* [Bounds](Bounds.lean) supplies the active-support sum, the one-contact estimate, a contradiction from the two contact mass requirements, scalar dimension and cycle steps, the recursive error inequality and the six-position sum. The full lower-bound and spectral arguments are written mathematics. In particular interpreting the pulse schedule, comparing the output states, the cycle argument about possible meter dimensions and the passage to Gibbs weights require the paper.
* [Access.criterion](Access.lean#L57) proves that equality on squares of real degree-limited amplitudes is equivalent to equality on the corresponding products up to twice the degree. [Meter.one](Meter.lean#L82) gives the result across total-charge choices and [Meter.width](Meter.lean#L37) gives the interval criterion. D is the difference of two expectation functionals. Repeated labels are allowed in the formal words. In the sign model repeated factors cancel in pairs. The physical interpretation of the amplitude space and the coherent routing that realizes each product are proved on pages 9–10.
* [Control](Control.lean) checks the two-dimensional rotation equations and recursive operation count. The exact register schedules are generated and independently applied numerically, without a Lean proof of compilation.

The formal files start with these finite operators. The earlier quotient from the programme's [exchange law](https://github.com/thantiklermcirony/bounded-observer/blob/f37e6b11d740dbf4be793412d338a82ace1d63e8/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257) to finite matrices is upstream. None of the nine files derives the meter or the hidden sign ensemble from positivity alone.

## Reproduce

Leave the directory contents unchanged. Use Python 3.12, assertions enabled. The portable pass uses only the standard library. Numerical replay uses NumPy 2.3.5. Printed digits can vary across systems.

    python -B verify.py --portable
    python -B verify.py
    python -B verify.py --lean

The last command also builds all nine modules in a fresh temporary directory, checking the theorem inventory and compiler reports. Use leanprover/lean4:v4.37.0-rc2 and [Mathlib 6ab08a03](https://github.com/leanprover-community/mathlib4/tree/6ab08a033f29692d52a38863426c26b85ddbd89e) with the built Mathlib and dependency libraries on LEAN_PATH. Sixty reports name propext, Classical.choice and Quot.sound. One count identity needs no axioms. These are proof dependencies within Lean.

For a fresh rendering of the paper run the [print script](print_paper.py) with pdfLaTeX, pypdf and ReportLab. It writes outside this package by default.

## Calculations and controls

| Question | Program | Record |
|---|---|---|
| Do all addresses, independent sign schedules, the ground spaces and thermal states give the stated results? | [Matrices](reader.py) | [Output](reader.txt) |
| Which products fit the meter, and does the optimal one-contact preparation attain the bound? | [Sign products](windows.py) | [Output](windows.txt) |
| Can the two controls be built with individual and pair operations? | [Compiler and evaluator](local.py) | [Output](local.txt) |

The exported [encoder](controls/encoder.json) and [decoder](controls/decoder.json) run in list order. Locations 0,1,2 are the ternary sites, 3 is the charge cell, 4 is the tag. An R entry gives the active positions, the two ordered local configurations and the signed angle in units of π/64. The two input amplitudes are multiplied by the real rotation matrix with first row (cos θ, −sin θ). A Z entry lists i,x,j,y. It changes the sign if position i equals x and position j differs from y. The evaluator constructs their action on every basis state directly from these instructions and compares the output with the specified map on its input subspace. It also checks each full control for unitarity and charge conservation.

## Theorem index

### Routing · 7

[addresses](Routing.lean#L46) · [levels](Routing.lean#L48) · [paths](Routing.lean#L52) · [distinctInput](Routing.lean#L57) · [orthogonal](Routing.lean#L65) · [disjoint](Routing.lean#L70) · [coverage](Routing.lean#L76) · [Report](Routing-log.txt)

### Gates · 8

[half](Gates.lean#L13) · [signSq](Gates.lean#L17) · [atKet](Gates.lean#L25) · [act](Gates.lean#L38) · [injectFront](Gates.lean#L58) · [injectBack](Gates.lean#L62) · [encode](Gates.lean#L66) · [decode](Gates.lean#L70) · [Report](Gates-log.txt)

### Clean · 6

[first](Clean.lean#L6) · [last](Clean.lean#L11) · [middle](Clean.lean#L15) · [compare](Clean.lean#L26) · [record](Clean.lean#L46) · [one](Clean.lean#L55) · [Report](Clean-log.txt)

### Ground · 9

[positive](Ground.lean#L8) · [equal](Ground.lean#L11) · [atSlot](Ground.lean#L25) · [start](Ground.lean#L28) · [minimum](Ground.lean#L55) · [attain](Ground.lean#L60) · [forced](Ground.lean#L63) · [ends](Ground.lean#L83) · [one](Ground.lean#L89) · [Report](Ground-log.txt)

### Answer · 6

[support](Answer.lean#L10) · [read](Answer.lean#L15) · [present](Answer.lean#L34) · [phase](Answer.lean#L43) · [one](Answer.lean#L46) · [existsReader](Answer.lean#L59) · [Report](Answer-log.txt)

### Bounds · 10

[six](Bounds.lean#L6) · [cover](Bounds.lean#L8) · [total](Bounds.lean#L19) · [noTwo](Bounds.lean#L29) · [distance](Bounds.lean#L40) · [oneUse](Bounds.lean#L44) · [width](Bounds.lean#L56) · [corner](Bounds.lean#L61) · [step](Bounds.lean#L69) · [gap](Bounds.lean#L76) · [Report](Bounds-log.txt)

### Access · 7

[append](Access.lean#L9) · [mono](Access.lean#L17) · [term](Access.lean#L22) · [product](Access.lean#L26) · [read](Access.lean#L45) · [criterion](Access.lean#L57) · [family](Access.lean#L78) · [Report](Access-log.txt)

### Meter · 8

[signWord](Meter.lean#L11) · [binaryHit](Meter.lean#L19) · [relative](Meter.lean#L25) · [range](Meter.lean#L32) · [width](Meter.lean#L37) · [born](Meter.lean#L62) · [statistics](Meter.lean#L71) · [one](Meter.lean#L82) · [Report](Meter-log.txt)

### Control · 4

[matchCase](Control.lean#L10) · [rejectCase](Control.lean#L16) · [cost](Control.lean#L28) · [totals](Control.lean#L33) · [Report](Control-log.txt)
