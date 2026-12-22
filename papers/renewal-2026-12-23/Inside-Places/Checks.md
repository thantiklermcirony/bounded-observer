# Proof and replay guide

[Overview](README.md) · [Paper](Inside-places.pdf) · [Source](Paper.tex) · [Experiment](Trial.md) · [Interactive study](index.html)

## Coverage

Lean checks the stated mathematical components. The tensor-product arguments, operational use of a coherent label, clock classification from the previous paper, site reconstruction, continuous integration and attainability by quantum controls still need formalization to claim one end-to-end checked theorem. Physical applicability is a separate issue.

| Paper | Compiled component | Remaining written step |
|---|---|---|
| 3 | [Partition](Partition.lean) proves uniqueness along paths and conservative edge thresholds | Reduction from observed marginals, real-analytic genericity |
| 4–5 | [OneUse](OneUse.lean) and [ThreeReadings](ThreeReadings.lean) check odds composition and the relation between distance and gain | Copied configurations, the cyclic stability theorem from the preceding paper |
| 6–8 | [Motion](Motion.lean) proves an angular speed bound through unit-vector paths. [Resolution](Resolution.lean) provides an algebraic check. [Signs](Signs.lean) verifies sign cancellation, inner products and orthogonality. [OneUse](OneUse.lean) excludes the product solution at early times | Reduction of a general strategy to coherent unit vectors, physical preparation, readout and separability argument |
| 9 | No direct formalization | Commuting relative pulses and simultaneous sign reversal |
| 10 | [Six](Six.lean) computes the six compatible divisions, projections and code separation with kernel reduction | Identification with Schmidt rank and logarithmic support |
| 11 | [ClockWords](ClockWords.lean) gives phase progression and finite exponential uniqueness by elimination. [ThreeReadings](ThreeReadings.lean) rules out non-unit common rescaling | Step bound, packet extraction and physical interpretation |
| 12 | [EchoSides](EchoSides.lean) proves the weighted response floor and the Bloch inequality | Coherent order comparison and support characterization |
| 13–14 | No direct formalization | Global fields, recurrence, matrix-algebra certificate and failure cases |
| 16–19 | [Exposure](Exposure.lean) bounds all three transfer regimes and verifies the finite rotation update | Rate bound from the quantum generator, time integral, Gram-preserving controls and limiting schedules |
| 20 | [Register](Register.lean) proves the dimension inequality, integer threshold and summation of exposure costs | The passive image is common and Bessel's inequality supplies the column bounds |

## Replays

- [sites.py](sites.py) and [results](sites.txt) test global changes of basis and two refusal cases. The numerical implementation uses floating-point thresholds on these examples. The exact certificate on paper includes all identities. No universal stability guarantee follows.
- [boundary.py](boundary.py) and [results](boundary.txt) test 96 full-rank random references and all orientations of the six-site example. The script uses one-based site names in reports. Its log terms are in units (log 2)/2.
- [optimal.py](optimal.py) and [results](optimal.txt) construct the full input, all conditional states and a simultaneous optimal readout for one to six pairs. The last column measures the passive clock's trace distance at the first perfect active time.
- [chains.py](chains.py) and [results](chains.txt) test two-site networks and parallel pulse schedules.
- [decoder.py](decoder.py) and [results](decoder.txt) implement the four-qubit trial decoder. Its fixed-duration final row differs from an optimally stopped strategy.
- [exposure.py](exposure.py) and [results](exposure.txt) propagate finite schedules and test each required common isometry by Gram equality. No pulse synthesis for these isometries is assumed in the numerical check.

## Reproduction

    python -B verify.py --portable
    python -B verify.py
    python -B verify.py --lean
    python -B print_paper.py

Start inside a fresh copy of the study. Portable mode checks the manifest, local references and stored reports. Normal mode repeats all six calculations. The third command also compiles the eleven modules into a new temporary directory, promotes warnings to errors, and checks the 52 printed reports. The allowed dependencies are propext, Classical.choice and Quot.sound. No project library is needed for the replay.

The recorded run used Python 3.12, NumPy 2.3.5, SciPy 1.17.0, leanprover/lean4:v4.37.0-rc2 and [Mathlib 6ab08a03](https://github.com/leanprover-community/mathlib4/tree/6ab08a033f29692d52a38863426c26b85ddbd89e) with its compiled dependencies on LEAN_PATH. The verifier compares numerical transcripts exactly. Differences in floating-point math across machines can change a final digit. The [typesetting script](print_paper.py) uses pdfLaTeX, pypdf and ReportLab. Its default output is outside the checked study. Keep assertions enabled.

## Theorem index

### ClockWords · 4

[phase](ClockWords.lean#L8) · [isolate](ClockWords.lean#L18) · [packets](ClockWords.lean#L48) · [commonWeight](ClockWords.lean#L57) · [Report](ClockWords-log.txt)

### EchoSides · 5

[row](EchoSides.lean#L9) · [detection](EchoSides.lean#L27) · [bloch](EchoSides.lean#L40) · [sharp](EchoSides.lean#L43) · [repeats](EchoSides.lean#L46) · [Report](EchoSides-log.txt)

### Exposure · 7

[early](Exposure.lean#L7) · [middle](Exposure.lean#L12) · [late](Exposure.lean#L17) · [cap](Exposure.lean#L22) · [pulse](Exposure.lean#L34) · [equalParts](Exposure.lean#L43) · [oneShot](Exposure.lean#L47) · [Report](Exposure-log.txt)

### Motion · 4

[step](Motion.lean#L8) · [travel](Motion.lean#L15) · [readout](Motion.lean#L25) · [limit](Motion.lean#L35) · [Report](Motion-log.txt)

### OneUse · 5

[blocks](OneUse.lean#L9) · [orthogonal](OneUse.lean#L17) · [bias](OneUse.lean#L25) · [envelope](OneUse.lean#L31) · [aligned](OneUse.lean#L40) · [Report](OneUse-log.txt)

### Partition · 5

[propagate](Partition.lean#L9) · [unique](Partition.lean#L20) · [safe](Partition.lean#L31) · [present](Partition.lean#L36) · [inferred](Partition.lean#L44) · [Report](Partition-log.txt)

### Register · 3

[memory](Register.lean#L10) · [exact](Register.lean#L21) · [finiteCost](Register.lean#L32) · [Report](Register-log.txt)

### Resolution · 5

[bound](Resolution.lean#L8) · [witness](Resolution.lean#L36) · [attained](Resolution.lean#L46) · [overlap](Resolution.lean#L54) · [speed](Resolution.lean#L57) · [Report](Resolution-log.txt)

### Signs · 4

[cancellation](Signs.lean#L12) · [simplex](Signs.lean#L18) · [norm](Signs.lean#L26) · [decoder](Signs.lean#L33) · [Report](Signs-log.txt)

### Six · 5

[code](Six.lean#L27) · [separation](Six.lean#L29) · [count](Six.lean#L32) · [oriented](Six.lean#L34) · [switch](Six.lean#L36) · [Report](Six-log.txt)

### ThreeReadings · 5

[contrast](ThreeReadings.lean#L10) · [link](ThreeReadings.lean#L14) · [identified](ThreeReadings.lean#L19) · [moment](ThreeReadings.lean#L24) · [shiftUnique](ThreeReadings.lean#L27) · [Report](ThreeReadings-log.txt)
