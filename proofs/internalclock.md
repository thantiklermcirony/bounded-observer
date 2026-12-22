# A record without an outside clock

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../papers/memory-2026-12-23/Inside-Absorption/)

R22. Forty-one new local proofs of conditional statements on clocks, memory and finite prediction. Identical R20 dependencies retain their original entries. Physical realization and spectral reconstruction are written arguments.

[Paper](../papers/memory-2026-12-23/Inside-Absorption/Internal-record.pdf) · [Proof guide](../papers/memory-2026-12-23/Inside-Absorption/Checks.md) · [Interactive](https://thantiklermcirony.github.io/bounded-observer/records/Inside-Absorption/index.html)

| Module | Purpose | Named results |
| --- | --- | ---: |
| [Bias](#bias) | Bias | 3 |
| [Clockwork](#clockwork) | Clockwork | 4 |
| [Contact](#contact) | Contact | 6 |
| [Ends](#ends) | Ends | 3 |
| [Inside](#inside) | Inside | 3 |
| [InternalRecord](#internalrecord) | InternalRecord | 1 |
| [Price](#price) | Price | 4 |
| [Reading](#reading) | Reading | 5 |
| [Route](#route) | Route | 7 |
| [Slope](#slope) | Slope | 5 |

## Bias

[Open `papers/memory-2026-12-23/Inside-Absorption/Bias.lean`](../papers/memory-2026-12-23/Inside-Absorption/Bias.lean) · 52 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Bias.upper`](../papers/memory-2026-12-23/Inside-Absorption/Bias.lean#L6) | a and b are square roots of lower and upper bounds on the ratio of exit to entrance weight for each clock mode. | — |
| [`Bias.variation`](../papers/memory-2026-12-23/Inside-Absorption/Bias.lean#L20) | — | — |
| [`Bias.sharp`](../papers/memory-2026-12-23/Inside-Absorption/Bias.lean#L35) | — | — |

## Clockwork

[Open `papers/memory-2026-12-23/Inside-Absorption/Clockwork.lean`](../papers/memory-2026-12-23/Inside-Absorption/Clockwork.lean) · 51 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Clockwork.coupled`](../papers/memory-2026-12-23/Inside-Absorption/Clockwork.lean#L12) | D applies the prefix selected by the hand. H and G are the coupled and empty-clock generators on the same space. | — |
| [`Clockwork.read`](../papers/memory-2026-12-23/Inside-Absorption/Clockwork.lean#L22) | On a clock layer the whole vector is the same prefix times one scalar. The clock's timing law is arbitrary. | — |
| [`Clockwork.conditional`](../papers/memory-2026-12-23/Inside-Absorption/Clockwork.lean#L34) | — | — |
| [`Clockwork.keeps`](../papers/memory-2026-12-23/Inside-Absorption/Clockwork.lean#L40) | — | — |

## Contact

[Open `papers/memory-2026-12-23/Inside-Absorption/Contact.lean`](../papers/memory-2026-12-23/Inside-Absorption/Contact.lean) · 67 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Contact.rest`](../papers/memory-2026-12-23/Inside-Absorption/Contact.lean#L15) | — | — |
| [`Contact.all`](../papers/memory-2026-12-23/Inside-Absorption/Contact.lean#L21) | — | — |
| [`Contact.cross`](../papers/memory-2026-12-23/Inside-Absorption/Contact.lean#L26) | — | — |
| [`Contact.tagged`](../papers/memory-2026-12-23/Inside-Absorption/Contact.lean#L33) | — | — |
| [`Contact.twoPhases`](../papers/memory-2026-12-23/Inside-Absorption/Contact.lean#L40) | — | — |
| [`Contact.visibility`](../papers/memory-2026-12-23/Inside-Absorption/Contact.lean#L54) | — | — |

## Ends

[Open `papers/memory-2026-12-23/Inside-Absorption/Ends.lean`](../papers/memory-2026-12-23/Inside-Absorption/Ends.lean) · 58 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Ends.move`](../papers/memory-2026-12-23/Inside-Absorption/Ends.lean#L12) | Real polynomial of the hand sending the inlet to the exit. Here adjoin is the polynomial algebra. | — |
| [`Ends.certificate`](../papers/memory-2026-12-23/Inside-Absorption/Ends.lean#L20) | — | — |
| [`Ends.criterion`](../papers/memory-2026-12-23/Inside-Absorption/Ends.lean#L29) | The exit and the entrance agree on every stationary compression iff they agree on a single squared polynomial of the hand. | — |

## Inside

[Open `papers/memory-2026-12-23/Inside-Absorption/Inside.lean`](../papers/memory-2026-12-23/Inside-Absorption/Inside.lean) · 89 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside.units`](../papers/memory-2026-12-23/Inside-Absorption/Inside.lean#L10) | — | — |
| [`Inside.equilibrium`](../papers/memory-2026-12-23/Inside-Absorption/Inside.lean#L39) | — | — |
| [`Inside.prediction`](../papers/memory-2026-12-23/Inside-Absorption/Inside.lean#L63) | One bound for all conserved totals at one internal reading. e is a defect per unit slope on adjacent count states. | — |

## InternalRecord

[Open `papers/memory-2026-12-23/Inside-Absorption/InternalRecord.lean`](../papers/memory-2026-12-23/Inside-Absorption/InternalRecord.lean) · 43 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InternalRecord.one`](../papers/memory-2026-12-23/Inside-Absorption/InternalRecord.lean#L17) | — | — |

## Price

[Open `papers/memory-2026-12-23/Inside-Absorption/Price.lean`](../papers/memory-2026-12-23/Inside-Absorption/Price.lean) · 84 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Price.random`](../papers/memory-2026-12-23/Inside-Absorption/Price.lean#L11) | In the two equally likely flip eigenstates, the tagged amplitude gets either sign. Their average has the ideal count law. | — |
| [`Price.contrast`](../papers/memory-2026-12-23/Inside-Absorption/Price.lean#L23) | — | — |
| [`Price.relativeNonneg`](../papers/memory-2026-12-23/Inside-Absorption/Price.lean#L30) | — | — |
| [`Price.optimal`](../papers/memory-2026-12-23/Inside-Absorption/Price.lean#L47) | A normalized tilted reference with zero expected score certifies a global minimum, even when some rival probabilities vanish. | — |

## Reading

[Open `papers/memory-2026-12-23/Inside-Absorption/Reading.lean`](../papers/memory-2026-12-23/Inside-Absorption/Reading.lean) · 88 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Reading.average`](../papers/memory-2026-12-23/Inside-Absorption/Reading.lean#L9) | — | — |
| [`Reading.steady`](../papers/memory-2026-12-23/Inside-Absorption/Reading.lean#L42) | — | — |
| [`Reading.spread`](../papers/memory-2026-12-23/Inside-Absorption/Reading.lean#L48) | — | — |
| [`Reading.accumulate`](../papers/memory-2026-12-23/Inside-Absorption/Reading.lean#L57) | — | — |
| [`Reading.finite`](../papers/memory-2026-12-23/Inside-Absorption/Reading.lean#L75) | — | — |

## Route

[Open `papers/memory-2026-12-23/Inside-Absorption/Route.lean`](../papers/memory-2026-12-23/Inside-Absorption/Route.lean) · 73 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Route.record`](../papers/memory-2026-12-23/Inside-Absorption/Route.lean#L13) | T is the all-middle branch divided by its predicted amplitude. The norm test ranges over all inputs, including phase superpositions. | — |
| [`Route.minimum`](../papers/memory-2026-12-23/Inside-Absorption/Route.lean#L22) | — | — |
| [`Route.blind`](../papers/memory-2026-12-23/Inside-Absorption/Route.lean#L31) | — | — |
| [`Route.tolerance`](../papers/memory-2026-12-23/Inside-Absorption/Route.lean#L37) | — | — |
| [`Route.size`](../papers/memory-2026-12-23/Inside-Absorption/Route.lean#L48) | — | — |
| [`Route.price`](../papers/memory-2026-12-23/Inside-Absorption/Route.lean#L52) | — | — |
| [`Route.attain`](../papers/memory-2026-12-23/Inside-Absorption/Route.lean#L60) | — | — |

## Slope

[Open `papers/memory-2026-12-23/Inside-Absorption/Slope.lean`](../papers/memory-2026-12-23/Inside-Absorption/Slope.lean) · 142 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Slope.mass`](../papers/memory-2026-12-23/Inside-Absorption/Slope.lean#L13) | A single 11 pair always leaves the all-1 state at a full turn. Hence the central coefficient must be bounded in absolute value. | — |
| [`Slope.gradient`](../papers/memory-2026-12-23/Inside-Absorption/Slope.lean#L24) | — | — |
| [`Slope.shrink`](../papers/memory-2026-12-23/Inside-Absorption/Slope.lean#L83) | — | — |
| [`Slope.span`](../papers/memory-2026-12-23/Inside-Absorption/Slope.lean#L112) | — | — |
| [`Slope.oscillation`](../papers/memory-2026-12-23/Inside-Absorption/Slope.lean#L121) | — | — |
