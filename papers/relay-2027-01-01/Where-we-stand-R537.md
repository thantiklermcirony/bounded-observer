# What can the reader inside the experiment know?

**Daniel John Murray · Bounded Observer · R537 · 1 January 2027 · Local research edition**

[Illustrated paper](R537-The-clock-inside.pdf) · [Try the experiment offline](R537-try-the-clock.html) · [Technical papers and proofs](Draft-R537/README.md) · [Replay log](R537-replay.txt)

Suppose two recorders show the same photographs at every scheduled inspection. Did they run the same way in between? A third recorder has to check. Its physical limits matter too.

## Same photographs, different tests

R536 asked how many witnesses a source can supply. R537 gives the reader its own two-level phase reference, requires a perfect record to pass every time and makes the test conserve a specified energy. Change only the energies generating the three recorded snapshots. The snapshots stay identical. The best possible probability of catching a one-tick mistake changes.

| Witness energies in reference-gap units | First possible detection | Chance of detection with three witnesses |
|---|---:|---:|
| 0, 1, 2 | 1 witness | 48.22% |
| 0, 4, 11 | 3 witnesses | 0.20% |
| 0, 10, 23 | 7 witnesses | 0% |
| 0, 4, 8 | Never | 0% |

When every total is a multiple of four, the one-unit clock cannot bridge two totals. With only the three-tick symmetry imposed, all four examples instead give 66.40% detection. These are different physical restrictions on the reader. [Derivation and exact criteria](Draft-R537/Clock.md)

## One finite experiment

The [eight-stage circuit](Draft-R537/Whole.md) fits a source, reference, converter, comparator, two marks and controller into one reversible evolution. Its active space has 480 dimensions. There is a stationary description with the same readings conditional on controller position. A reader allowed to use that position can consult the notebook. A reader required to use one invariant measurement and keep the preparation register sealed even at launch gains **nothing beyond guessing the more common verdict**. Section 5 gives the exact cost of relaxing that last restriction.

Two different sources achieve different limits on the same three-witness check, using converters designed for each source. The minus source tops out at 93.2847%. The plus source reaches 97.3766%. Removing the shared phase while preserving the local energy populations drops the same circuits to 70.11% and 68.70%. Even a high pass rate can coexist with zero probability of producing the exact ideal three-record product with energy-diagonal auxiliary supplies. The check has limited resolving power. [Exact comparison](Draft-R537/Joint.md) · [Cost of perfect production](Draft-R537/Energy.md)

Without another copy, the inverse circuit restores every register. If another reader takes a perfect copy out of reach, the original inverse restores the minus circuit only 87.47% of the time. Any redesigned unitary on the remaining registers tops out at 93.28%. A narrower requirement, restoring just the source, has [different costs](Draft-R537/Renew.md).

## What would change the conclusion?

A measured score of 95.3% with less than two percentage points of total uncertainty would exclude the minus-source model under its stated controls. Extra phase access, a different measurement or a failed preparation could invalidate that comparison. The [proposed check](Draft-R537/Joint.md) requires independent preparations. Reversing one circuit repeatedly does not supply them.

The [two-route timing example](Draft-R537/Metric.md) gives a separate way to test a change in relative propagation without assuming a calibrated clock speed. A relative change alone cannot establish common expansion.

## What remains assumed

The construction supplies the energy spectrum, interactions, preparation, controller and accessible operations. The One Law admits the model. The calculation has yet to explain which dynamics a physical world chooses. The next question is whether an observer with no answer built into its measuring device can reconstruct any of that dynamics.

The [23 formal statements](Draft-R537/Questions.in) cover specific algebraic bounds, overlap, cycles and relative timing. The full physical arguments, including the sealed-reader result, are on paper with computational checks. The controls are simulations. No laboratory test or external peer review is reported.
