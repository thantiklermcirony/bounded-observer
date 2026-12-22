# One reading, three futures

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../papers/memory-2026-12-23/Inside-Delay/)

R20. Fifty-one local checks on finite groups, product states and recovery of the generator. The physical assumptions and statistical arguments are given separately.

[Study](../papers/memory-2026-12-23/Inside-Delay/README.md) · [Proof guide](../papers/memory-2026-12-23/Inside-Delay/Checks.md) · [Finite group](../papers/memory-2026-12-23/Inside-Delay/Room.md) · [Trial](../papers/memory-2026-12-23/Inside-Delay/Trial.md)

| Module | Purpose | Named results |
| --- | --- | ---: |
| [Agreement](#agreement) | Agreement | 1 |
| [ClockLaw](#clocklaw) | ClockLaw | 3 |
| [FieldLaw](#fieldlaw) | FieldLaw | 5 |
| [PairSource](#pairsource) | PairSource | 8 |
| [Prepare](#prepare) | Prepare | 8 |
| [RandomDelay](#randomdelay) | RandomDelay | 4 |
| [Room](#room) | Room | 6 |
| [Sector](#sector) | Sector | 6 |
| [ThreeBits](#threebits) | ThreeBits | 6 |
| [WaitMap](#waitmap) | WaitMap | 4 |

## Agreement

[Open `papers/memory-2026-12-23/Inside-Delay/Agreement.lean`](../papers/memory-2026-12-23/Inside-Delay/Agreement.lean) · 49 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Agreement.one`](../papers/memory-2026-12-23/Inside-Delay/Agreement.lean#L13) | A usable equivalence between interventions on the same laboratory. The premise expressed as moments follows from a vanishing mean square return defect at times having an accumulation point. The analytic step and measurement… | — |

## ClockLaw

[Open `papers/memory-2026-12-23/Inside-Delay/ClockLaw.lean`](../papers/memory-2026-12-23/Inside-Delay/ClockLaw.lean) · 66 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ClockLaw.cancel`](../papers/memory-2026-12-23/Inside-Delay/ClockLaw.lean#L9) | — | — |
| [`ClockLaw.inverse`](../papers/memory-2026-12-23/Inside-Delay/ClockLaw.lean#L33) | — | — |
| [`ClockLaw.one`](../papers/memory-2026-12-23/Inside-Delay/ClockLaw.lean#L47) | End-to-end conditional statement, starting with a spectral waiting rule, a generated support and the specified measurement statistics. | — |

## FieldLaw

[Open `papers/memory-2026-12-23/Inside-Delay/FieldLaw.lean`](../papers/memory-2026-12-23/Inside-Delay/FieldLaw.lean) · 114 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`FieldLaw.step`](../papers/memory-2026-12-23/Inside-Delay/FieldLaw.lean#L19) | — | — |
| [`FieldLaw.allPowers`](../papers/memory-2026-12-23/Inside-Delay/FieldLaw.lean#L25) | — | — |
| [`FieldLaw.subtract`](../papers/memory-2026-12-23/Inside-Delay/FieldLaw.lean#L42) | — | — |
| [`FieldLaw.differences`](../papers/memory-2026-12-23/Inside-Delay/FieldLaw.lean#L49) | — | — |
| [`FieldLaw.one`](../papers/memory-2026-12-23/Inside-Delay/FieldLaw.lean#L62) | Exact agreement at every controlled setting forces agreement on the full lab algebra on a single common, invariant support. | — |

## PairSource

[Open `papers/memory-2026-12-23/Inside-Delay/PairSource.lean`](../papers/memory-2026-12-23/Inside-Delay/PairSource.lean) · 102 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`PairSource.clearOf`](../papers/memory-2026-12-23/Inside-Delay/PairSource.lean#L24) | — | — |
| [`PairSource.inside`](../papers/memory-2026-12-23/Inside-Delay/PairSource.lean#L31) | — | — |
| [`PairSource.balance`](../papers/memory-2026-12-23/Inside-Delay/PairSource.lean#L39) | — | — |
| [`PairSource.additive`](../papers/memory-2026-12-23/Inside-Delay/PairSource.lean#L44) | — | — |
| [`PairSource.product`](../papers/memory-2026-12-23/Inside-Delay/PairSource.lean#L54) | The last hypothesis on a zero diagonal entry follows from positivity. | — |
| [`PairSource.diagonal`](../papers/memory-2026-12-23/Inside-Delay/PairSource.lean#L67) | — | — |
| [`PairSource.canAdd`](../papers/memory-2026-12-23/Inside-Delay/PairSource.lean#L77) | — | — |
| [`PairSource.canMultiply`](../papers/memory-2026-12-23/Inside-Delay/PairSource.lean#L85) | — | — |

## Prepare

[Open `papers/memory-2026-12-23/Inside-Delay/Prepare.lean`](../papers/memory-2026-12-23/Inside-Delay/Prepare.lean) · 97 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Prepare.root`](../papers/memory-2026-12-23/Inside-Delay/Prepare.lean#L11) | — | — |
| [`Prepare.factor`](../papers/memory-2026-12-23/Inside-Delay/Prepare.lean#L20) | — | — |
| [`Prepare.contract`](../papers/memory-2026-12-23/Inside-Delay/Prepare.lean#L26) | — | — |
| [`Prepare.repeated`](../papers/memory-2026-12-23/Inside-Delay/Prepare.lean#L35) | — | — |
| [`Prepare.prior`](../papers/memory-2026-12-23/Inside-Delay/Prepare.lean#L46) | — | — |
| [`Prepare.numerical`](../papers/memory-2026-12-23/Inside-Delay/Prepare.lean#L52) | — | — |
| [`Prepare.loglaw`](../papers/memory-2026-12-23/Inside-Delay/Prepare.lean#L54) | — | — |
| [`Prepare.together`](../papers/memory-2026-12-23/Inside-Delay/Prepare.lean#L65) | The same interaction selects both bases and all gap ratios, including the sign of the scale once the first energy step and probability order are fixed. | — |

## RandomDelay

[Open `papers/memory-2026-12-23/Inside-Delay/RandomDelay.lean`](../papers/memory-2026-12-23/Inside-Delay/RandomDelay.lean) · 83 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`RandomDelay.square`](../papers/memory-2026-12-23/Inside-Delay/RandomDelay.lean#L16) | — | — |
| [`RandomDelay.nonneg`](../papers/memory-2026-12-23/Inside-Delay/RandomDelay.lean#L25) | — | — |
| [`RandomDelay.zero`](../papers/memory-2026-12-23/Inside-Delay/RandomDelay.lean#L29) | — | — |
| [`RandomDelay.one`](../papers/memory-2026-12-23/Inside-Delay/RandomDelay.lean#L54) | Algebraic certificate on the dynamically generated support. K and H are skew generators. The operator integral giving R and the statistical interpretation of both correlators are separate physical hypotheses. | — |

## Room

[Open `papers/memory-2026-12-23/Inside-Delay/Room.lean`](../papers/memory-2026-12-23/Inside-Delay/Room.lean) · 175 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Room.gap`](../papers/memory-2026-12-23/Inside-Delay/Room.lean#L16) | — | — |
| [`Room.finite`](../papers/memory-2026-12-23/Inside-Delay/Room.lean#L24) | — | — |
| [`Room.lipschitz`](../papers/memory-2026-12-23/Inside-Delay/Room.lean#L37) | — | — |
| [`Room.tangent`](../papers/memory-2026-12-23/Inside-Delay/Room.lean#L51) | — | — |
| [`Room.pooled`](../papers/memory-2026-12-23/Inside-Delay/Room.lean#L75) | For random conserved shells, the only persistent obstruction to the mean prediction in this model is variance of the conserved density. | — |
| [`Room.stationarity`](../papers/memory-2026-12-23/Inside-Delay/Room.lean#L126) | Stationarity in weak form. No independent draws within a group. | — |

## Sector

[Open `papers/memory-2026-12-23/Inside-Delay/Sector.lean`](../papers/memory-2026-12-23/Inside-Delay/Sector.lean) · 100 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Sector.subset`](../papers/memory-2026-12-23/Inside-Delay/Sector.lean#L28) | — | — |
| [`Sector.closed`](../papers/memory-2026-12-23/Inside-Delay/Sector.lean#L32) | — | — |
| [`Sector.extend`](../papers/memory-2026-12-23/Inside-Delay/Sector.lean#L39) | — | — |
| [`Sector.invariant`](../papers/memory-2026-12-23/Inside-Delay/Sector.lean#L55) | — | — |
| [`Sector.fills`](../papers/memory-2026-12-23/Inside-Delay/Sector.lean#L71) | — | — |
| [`Sector.inside`](../papers/memory-2026-12-23/Inside-Delay/Sector.lean#L80) | Agreement on generators propagates through the entire reachable algebra. | — |

## ThreeBits

[Open `papers/memory-2026-12-23/Inside-Delay/ThreeBits.lean`](../papers/memory-2026-12-23/Inside-Delay/ThreeBits.lean) · 57 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ThreeBits.floor`](../papers/memory-2026-12-23/Inside-Delay/ThreeBits.lean#L21) | — | — |
| [`ThreeBits.attained`](../papers/memory-2026-12-23/Inside-Delay/ThreeBits.lean#L23) | — | — |
| [`ThreeBits.transverse`](../papers/memory-2026-12-23/Inside-Delay/ThreeBits.lean#L25) | — | — |
| [`ThreeBits.separation`](../papers/memory-2026-12-23/Inside-Delay/ThreeBits.lean#L32) | Lower bound on the diagonal form after averaging opposite controls. The Pauli reduction to this form is proved separately in the paper. | — |
| [`ThreeBits.reverse`](../papers/memory-2026-12-23/Inside-Delay/ThreeBits.lean#L44) | — | — |
| [`ThreeBits.rare`](../papers/memory-2026-12-23/Inside-Delay/ThreeBits.lean#L47) | An adversary may hide arbitrarily much energy in a rare sector. | — |

## WaitMap

[Open `papers/memory-2026-12-23/Inside-Delay/WaitMap.lean`](../papers/memory-2026-12-23/Inside-Delay/WaitMap.lean) · 64 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`WaitMap.stays`](../papers/memory-2026-12-23/Inside-Delay/WaitMap.lean#L26) | — | — |
| [`WaitMap.identity`](../papers/memory-2026-12-23/Inside-Delay/WaitMap.lean#L31) | — | — |
| [`WaitMap.reflects`](../papers/memory-2026-12-23/Inside-Delay/WaitMap.lean#L41) | — | — |
| [`WaitMap.reads`](../papers/memory-2026-12-23/Inside-Delay/WaitMap.lean#L54) | — | — |
