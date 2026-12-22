# How long can a laboratory predict itself?

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../papers/memory-2026-12-23/Inside-Protocol/)

R16. Nine local checks of the intervention and duration estimates under the stated bounds. The physical reduction is written separately.

[Study](../papers/memory-2026-12-23/Inside-Protocol/README.md) · [Local checks](../papers/memory-2026-12-23/Inside-Protocol/Checks.md) · [Reading order](../papers/memory-2026-12-23/README.md)

| Module | Purpose | Named results |
| --- | --- | ---: |
| [DurationTest](#durationtest) | DurationTest | 4 |
| [Protocol](#protocol) | Protocol | 5 |

## DurationTest

[Open `papers/memory-2026-12-23/Inside-Protocol/DurationTest.lean`](../papers/memory-2026-12-23/Inside-Protocol/DurationTest.lean) · 73 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`DurationTest.boundedPhase`](../papers/memory-2026-12-23/Inside-Protocol/DurationTest.lean#L6) | — | — |
| [`DurationTest.boundedRisk`](../papers/memory-2026-12-23/Inside-Protocol/DurationTest.lean#L19) | — | — |
| [`DurationTest.linear`](../papers/memory-2026-12-23/Inside-Protocol/DurationTest.lean#L32) | — | — |
| [`DurationTest.duration`](../papers/memory-2026-12-23/Inside-Protocol/DurationTest.lean#L45) | The bound depends on total duration even for a very fine schedule. | — |

## Protocol

[Open `papers/memory-2026-12-23/Inside-Protocol/Protocol.lean`](../papers/memory-2026-12-23/Inside-Protocol/Protocol.lean) · 83 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Protocol.accumulate`](../papers/memory-2026-12-23/Inside-Protocol/Protocol.lean#L11) | — | — |
| [`Protocol.combine`](../papers/memory-2026-12-23/Inside-Protocol/Protocol.lean#L24) | — | — |
| [`Protocol.transfer`](../papers/memory-2026-12-23/Inside-Protocol/Protocol.lean#L39) | — | — |
| [`Protocol.budget`](../papers/memory-2026-12-23/Inside-Protocol/Protocol.lean#L48) | A finite wait on the doubled system bounds the entropy budget, given the independently derived relation between its slope and that budget. | — |
| [`Protocol.forecast`](../papers/memory-2026-12-23/Inside-Protocol/Protocol.lean#L61) | The probability-distance and preparation comparisons are explicit inputs. The proof combines them with the R14 and R15 scalar estimates. | — |
