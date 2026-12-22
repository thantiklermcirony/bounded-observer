# Can an observer tell which law is running?

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../papers/witness-2026-12-22/)

Follow-up to R13. Thirty-two results on testing a candidate generator with accessible returns, including error bounds. The parity example has a written proof and a numerical check. Local Lean replay with the R13 prerequisites compiled separately.

[Paper](../papers/witness-2026-12-22/README.md) · [Replay](../papers/witness-2026-12-22/Checks.md) · [Combined theorem](../papers/witness-2026-12-22/WitnessLaw.lean#L56)

| Module | Purpose | Named results |
| --- | --- | ---: |
| [ClockRisk](#clockrisk) | ClockRisk | 5 |
| [EchoMean](#echomean) | EchoMean | 4 |
| [NoiseFloor](#noisefloor) | NoiseFloor | 6 |
| [PhaseBudget](#phasebudget) | PhaseBudget | 4 |
| [SquareRead](#squareread) | SquareRead | 3 |
| [WeightTest](#weighttest) | WeightTest | 7 |
| [WitnessLaw](#witnesslaw) | WitnessLaw | 3 |

## ClockRisk

[Open `papers/witness-2026-12-22/ClockRisk.lean`](../papers/witness-2026-12-22/ClockRisk.lean) · 78 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ClockRisk.exactTest`](../papers/witness-2026-12-22/ClockRisk.lean#L12) | — | — |
| [`ClockRisk.split`](../papers/witness-2026-12-22/ClockRisk.lean#L36) | — | — |
| [`ClockRisk.entry`](../papers/witness-2026-12-22/ClockRisk.lean#L43) | — | — |
| [`ClockRisk.predicts`](../papers/witness-2026-12-22/ClockRisk.lean#L51) | — | — |
| [`ClockRisk.stable`](../papers/witness-2026-12-22/ClockRisk.lean#L60) | — | — |

## EchoMean

[Open `papers/witness-2026-12-22/EchoMean.lean`](../papers/witness-2026-12-22/EchoMean.lean) · 76 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`EchoMean.markedRead`](../papers/witness-2026-12-22/EchoMean.lean#L12) | — | — |
| [`EchoMean.panel`](../papers/witness-2026-12-22/EchoMean.lean#L28) | — | — |
| [`EchoMean.expected`](../papers/witness-2026-12-22/EchoMean.lean#L49) | — | — |
| [`EchoMean.moment`](../papers/witness-2026-12-22/EchoMean.lean#L64) | A power sum of the hidden probabilities is itself a return ratio. | — |

## NoiseFloor

[Open `papers/witness-2026-12-22/NoiseFloor.lean`](../papers/witness-2026-12-22/NoiseFloor.lean) · 116 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`NoiseFloor.swing`](../papers/witness-2026-12-22/NoiseFloor.lean#L8) | — | — |
| [`NoiseFloor.price`](../papers/witness-2026-12-22/NoiseFloor.lean#L16) | — | — |
| [`NoiseFloor.single`](../papers/witness-2026-12-22/NoiseFloor.lean#L22) | — | — |
| [`NoiseFloor.cauchy`](../papers/witness-2026-12-22/NoiseFloor.lean#L55) | — | — |
| [`NoiseFloor.combined`](../papers/witness-2026-12-22/NoiseFloor.lean#L74) | — | — |
| [`NoiseFloor.stableSquare`](../papers/witness-2026-12-22/NoiseFloor.lean#L95) | — | — |

## PhaseBudget

[Open `papers/witness-2026-12-22/PhaseBudget.lean`](../papers/witness-2026-12-22/PhaseBudget.lean) · 99 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`PhaseBudget.width`](../papers/witness-2026-12-22/PhaseBudget.lean#L6) | — | — |
| [`PhaseBudget.budget`](../papers/witness-2026-12-22/PhaseBudget.lean#L41) | — | — |
| [`PhaseBudget.chord`](../papers/witness-2026-12-22/PhaseBudget.lean#L64) | — | — |
| [`PhaseBudget.phaseBound`](../papers/witness-2026-12-22/PhaseBudget.lean#L84) | — | — |

## SquareRead

[Open `papers/witness-2026-12-22/SquareRead.lean`](../papers/witness-2026-12-22/SquareRead.lean) · 64 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`SquareRead.identity`](../papers/witness-2026-12-22/SquareRead.lean#L17) | — | — |
| [`SquareRead.nonneg`](../papers/witness-2026-12-22/SquareRead.lean#L29) | — | — |
| [`SquareRead.equivalent`](../papers/witness-2026-12-22/SquareRead.lean#L33) | — | — |

## WeightTest

[Open `papers/witness-2026-12-22/WeightTest.lean`](../papers/witness-2026-12-22/WeightTest.lean) · 107 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`WeightTest.good`](../papers/witness-2026-12-22/WeightTest.lean#L8) | — | — |
| [`WeightTest.sharp`](../papers/witness-2026-12-22/WeightTest.lean#L12) | — | — |
| [`WeightTest.left`](../papers/witness-2026-12-22/WeightTest.lean#L25) | — | — |
| [`WeightTest.right`](../papers/witness-2026-12-22/WeightTest.lean#L37) | — | — |
| [`WeightTest.expand`](../papers/witness-2026-12-22/WeightTest.lean#L54) | — | — |
| [`WeightTest.nonneg`](../papers/witness-2026-12-22/WeightTest.lean#L73) | — | — |
| [`WeightTest.detect`](../papers/witness-2026-12-22/WeightTest.lean#L78) | — | — |

## WitnessLaw

[Open `papers/witness-2026-12-22/WitnessLaw.lean`](../papers/witness-2026-12-22/WitnessLaw.lean) · 65 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`WitnessLaw.certify`](../papers/witness-2026-12-22/WitnessLaw.lean#L26) | — | — |
| [`WitnessLaw.summary`](../papers/witness-2026-12-22/WitnessLaw.lean#L50) | — | — |
| [`WitnessLaw.one`](../papers/witness-2026-12-22/WitnessLaw.lean#L56) | — | — |
