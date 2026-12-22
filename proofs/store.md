# Can a memory measure the law that moves it?

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../papers/memory-2026-12-23/Inside-Store/)

R18. Thirty-two local checks including the conservation obstruction, timing mixtures and reversal identities. Preparation and readout remain assumptions.

[Study](../papers/memory-2026-12-23/Inside-Store/README.md) · [Local checks](../papers/memory-2026-12-23/Inside-Store/Checks.md) · [Reading order](../papers/memory-2026-12-23/README.md)

| Module | Purpose | Named results |
| --- | --- | ---: |
| [ClockRead](#clockread) | ClockRead | 8 |
| [GapRead](#gapread) | GapRead | 16 |
| [StoreGate](#storegate) | StoreGate | 4 |
| [StoreTime](#storetime) | StoreTime | 4 |

## ClockRead

[Open `papers/memory-2026-12-23/Inside-Store/ClockRead.lean`](../papers/memory-2026-12-23/Inside-Store/ClockRead.lean) · 101 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ClockRead.blind`](../papers/memory-2026-12-23/Inside-Store/ClockRead.lean#L9) | One and the same exchange conserving each bare total cannot distinguish them. | — |
| [`ClockRead.detune`](../papers/memory-2026-12-23/Inside-Store/ClockRead.lean#L15) | — | — |
| [`ClockRead.variance`](../papers/memory-2026-12-23/Inside-Store/ClockRead.lean#L23) | — | — |
| [`ClockRead.readings`](../papers/memory-2026-12-23/Inside-Store/ClockRead.lean#L44) | — | — |
| [`ClockRead.sign`](../papers/memory-2026-12-23/Inside-Store/ClockRead.lean#L57) | — | — |
| [`ClockRead.separation`](../papers/memory-2026-12-23/Inside-Store/ClockRead.lean#L64) | — | — |
| [`ClockRead.incompatible`](../papers/memory-2026-12-23/Inside-Store/ClockRead.lean#L74) | Even different timing mixtures cannot give equal positive clock activity, equal rates of joint ticks and equal detector records. | — |
| [`ClockRead.oneClock`](../papers/memory-2026-12-23/Inside-Store/ClockRead.lean#L83) | — | — |

## GapRead

[Open `papers/memory-2026-12-23/Inside-Store/GapRead.lean`](../papers/memory-2026-12-23/Inside-Store/GapRead.lean) · 227 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`GapRead.cancel`](../papers/memory-2026-12-23/Inside-Store/GapRead.lean#L10) | Within an isolated pair, d is population transferred, j is the change in mean interaction energy, and b is the initial total energy. | — |
| [`GapRead.mix`](../papers/memory-2026-12-23/Inside-Store/GapRead.lean#L14) | — | — |
| [`GapRead.identify`](../papers/memory-2026-12-23/Inside-Store/GapRead.lean#L23) | — | — |
| [`GapRead.invisible`](../papers/memory-2026-12-23/Inside-Store/GapRead.lean#L28) | — | — |
| [`GapRead.uncertainty`](../papers/memory-2026-12-23/Inside-Store/GapRead.lean#L31) | Residual tolerance r includes any omitted energy change. | — |
| [`GapRead.sameGaps`](../papers/memory-2026-12-23/Inside-Store/GapRead.lean#L40) | Every active star measurement fixes a gap to the same anchor. The remaining offset cannot be read from these data. | — |
| [`GapRead.compare`](../papers/memory-2026-12-23/Inside-Store/GapRead.lean#L55) | — | — |
| [`GapRead.blank`](../papers/memory-2026-12-23/Inside-Store/GapRead.lean#L66) | Zero memory splitting. A nonzero relative gain is enough to test a balanced pair. The transferred fraction is an observed control. | — |
| [`GapRead.three`](../papers/memory-2026-12-23/Inside-Store/GapRead.lean#L77) | A three-level geometric mark has precisely one residual energy gap. | — |
| [`GapRead.nullTest`](../papers/memory-2026-12-23/Inside-Store/GapRead.lean#L103) | A finite readout tests the ideal unbounded-copy premise, in the three-level model only, conditional on a closed energy account. | — |
| [`GapRead.reversed`](../papers/memory-2026-12-23/Inside-Store/GapRead.lean#L111) | Reverse the bit labels in a second run. A stable splitting cancels, even when neither its value nor the common gain is known. | — |
| [`GapRead.reversedTest`](../papers/memory-2026-12-23/Inside-Store/GapRead.lean#L125) | — | — |
| [`GapRead.recover`](../papers/memory-2026-12-23/Inside-Store/GapRead.lean#L141) | — | — |
| [`GapRead.allLevels`](../papers/memory-2026-12-23/Inside-Store/GapRead.lean#L152) | — | — |
| [`GapRead.bitUnits`](../papers/memory-2026-12-23/Inside-Store/GapRead.lean#L174) | Alternatively a common nonzero bit splitting k can serve as the unit. Each edge may have a different gain g, stable across reversal. | — |
| [`GapRead.one`](../papers/memory-2026-12-23/Inside-Store/GapRead.lean#L195) | One implication chain from the reconstruction through conditional gap recovery and the spectral condition to the ordering criterion. | — |

## StoreGate

[Open `papers/memory-2026-12-23/Inside-Store/StoreGate.lean`](../papers/memory-2026-12-23/Inside-Store/StoreGate.lean) · 61 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`StoreGate.blind`](../papers/memory-2026-12-23/Inside-Store/StoreGate.lean#L17) | — | — |
| [`StoreGate.transfer`](../papers/memory-2026-12-23/Inside-Store/StoreGate.lean#L22) | — | — |
| [`StoreGate.select`](../papers/memory-2026-12-23/Inside-Store/StoreGate.lean#L39) | — | — |
| [`StoreGate.one`](../papers/memory-2026-12-23/Inside-Store/StoreGate.lean#L46) | The joint energy control and clock detuning must be justified physically. | — |

## StoreTime

[Open `papers/memory-2026-12-23/Inside-Store/StoreTime.lean`](../papers/memory-2026-12-23/Inside-Store/StoreTime.lean) · 66 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`StoreTime.relative`](../papers/memory-2026-12-23/Inside-Store/StoreTime.lean#L17) | Conservation turns a joint waiting phase into a relative phase. | — |
| [`StoreTime.same`](../papers/memory-2026-12-23/Inside-Store/StoreTime.lean#L28) | — | — |
| [`StoreTime.averages`](../papers/memory-2026-12-23/Inside-Store/StoreTime.lean#L32) | — | — |
| [`StoreTime.ceiling`](../papers/memory-2026-12-23/Inside-Store/StoreTime.lean#L42) | — | — |
