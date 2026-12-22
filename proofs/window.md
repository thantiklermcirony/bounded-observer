# Can a memory tell what wrote it?

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../papers/window-2026-12-22/)

R15. A short-wait test under the thermal assumptions, two exact returns and a sharp transition bound. The 72 statements were replayed locally with the earlier dependencies compiled separately. The physical test remains open.

[Paper](../papers/window-2026-12-22/Which-law.pdf) · [Proof guide](../papers/window-2026-12-22/Checks.md) · [Combined theorem](../papers/window-2026-12-22/WindowLaw.lean#L75) · [Proposed experiment](../papers/window-2026-12-22/Trial.md)

| Module | Purpose | Named results |
| --- | --- | ---: |
| [ArcLine](#arcline) | ArcLine | 4 |
| [ExchangeCut](#exchangecut) | ExchangeCut | 7 |
| [FiniteLag](#finitelag) | FiniteLag | 4 |
| [LocalEcho](#localecho) | LocalEcho | 7 |
| [LocalSwap](#localswap) | LocalSwap | 2 |
| [NoDirect](#nodirect) | NoDirect | 5 |
| [OutsideWrite](#outsidewrite) | OutsideWrite | 5 |
| [PortLimit](#portlimit) | PortLimit | 6 |
| [SwapTest](#swaptest) | SwapTest | 3 |
| [ThirdTick](#thirdtick) | ThirdTick | 7 |
| [TwoSlopes](#twoslopes) | TwoSlopes | 6 |
| [TwoWaits](#twowaits) | TwoWaits | 4 |
| [VisibleGap](#visiblegap) | VisibleGap | 4 |
| [WindowLaw](#windowlaw) | WindowLaw | 4 |
| [WindowRead](#windowread) | WindowRead | 4 |

## ArcLine

[Open `papers/window-2026-12-22/ArcLine.lean`](../papers/window-2026-12-22/ArcLine.lean) · 58 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ArcLine.chord`](../papers/window-2026-12-22/ArcLine.lean#L8) | — | — |
| [`ArcLine.tilt`](../papers/window-2026-12-22/ArcLine.lean#L13) | — | — |
| [`ArcLine.arc`](../papers/window-2026-12-22/ArcLine.lean#L21) | — | — |
| [`ArcLine.ceiling`](../papers/window-2026-12-22/ArcLine.lean#L38) | — | — |

## ExchangeCut

[Open `papers/window-2026-12-22/ExchangeCut.lean`](../papers/window-2026-12-22/ExchangeCut.lean) · 94 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ExchangeCut.reverse`](../papers/window-2026-12-22/ExchangeCut.lean#L21) | — | — |
| [`ExchangeCut.herm`](../papers/window-2026-12-22/ExchangeCut.lean#L28) | — | — |
| [`ExchangeCut.left`](../papers/window-2026-12-22/ExchangeCut.lean#L37) | — | — |
| [`ExchangeCut.right`](../papers/window-2026-12-22/ExchangeCut.lean#L41) | — | — |
| [`ExchangeCut.twice`](../papers/window-2026-12-22/ExchangeCut.lean#L45) | — | — |
| [`ExchangeCut.cut`](../papers/window-2026-12-22/ExchangeCut.lean#L50) | — | — |
| [`ExchangeCut.factor`](../papers/window-2026-12-22/ExchangeCut.lean#L71) | — | — |

## FiniteLag

[Open `papers/window-2026-12-22/FiniteLag.lean`](../papers/window-2026-12-22/FiniteLag.lean) · 85 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`FiniteLag.skew`](../papers/window-2026-12-22/FiniteLag.lean#L13) | — | — |
| [`FiniteLag.linear`](../papers/window-2026-12-22/FiniteLag.lean#L28) | — | — |
| [`FiniteLag.coeff`](../papers/window-2026-12-22/FiniteLag.lean#L39) | — | — |
| [`FiniteLag.box`](../papers/window-2026-12-22/FiniteLag.lean#L45) | — | — |

## LocalEcho

[Open `papers/window-2026-12-22/LocalEcho.lean`](../papers/window-2026-12-22/LocalEcho.lean) · 101 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`LocalEcho.spectral`](../papers/window-2026-12-22/LocalEcho.lean#L20) | — | — |
| [`LocalEcho.asWord`](../papers/window-2026-12-22/LocalEcho.lean#L29) | — | — |
| [`LocalEcho.first`](../papers/window-2026-12-22/LocalEcho.lean#L39) | — | — |
| [`LocalEcho.second`](../papers/window-2026-12-22/LocalEcho.lean#L52) | — | — |
| [`LocalEcho.static`](../papers/window-2026-12-22/LocalEcho.lean#L66) | — | — |
| [`LocalEcho.derivative`](../papers/window-2026-12-22/LocalEcho.lean#L74) | — | — |
| [`LocalEcho.predicts`](../papers/window-2026-12-22/LocalEcho.lean#L85) | — | — |

## LocalSwap

[Open `papers/window-2026-12-22/LocalSwap.lean`](../papers/window-2026-12-22/LocalSwap.lean) · 51 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`LocalSwap.expand`](../papers/window-2026-12-22/LocalSwap.lean#L15) | — | — |
| [`LocalSwap.reconstruct`](../papers/window-2026-12-22/LocalSwap.lean#L31) | — | — |

## NoDirect

[Open `papers/window-2026-12-22/NoDirect.lean`](../papers/window-2026-12-22/NoDirect.lean) · 72 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`NoDirect.subtract`](../papers/window-2026-12-22/NoDirect.lean#L13) | — | — |
| [`NoDirect.estimate`](../papers/window-2026-12-22/NoDirect.lean#L21) | — | — |
| [`NoDirect.speed`](../papers/window-2026-12-22/NoDirect.lean#L42) | — | — |
| [`NoDirect.third`](../papers/window-2026-12-22/NoDirect.lean#L49) | — | — |
| [`NoDirect.overlap`](../papers/window-2026-12-22/NoDirect.lean#L57) | — | — |

## OutsideWrite

[Open `papers/window-2026-12-22/OutsideWrite.lean`](../papers/window-2026-12-22/OutsideWrite.lean) · 70 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`OutsideWrite.staticPair`](../papers/window-2026-12-22/OutsideWrite.lean#L8) | — | — |
| [`OutsideWrite.zeroPredicts`](../papers/window-2026-12-22/OutsideWrite.lean#L12) | — | — |
| [`OutsideWrite.writes`](../papers/window-2026-12-22/OutsideWrite.lean#L22) | If two preparations already agree on the tested operation, a later difference requires a strictly positive short-lag score. | — |
| [`OutsideWrite.bounded`](../papers/window-2026-12-22/OutsideWrite.lean#L31) | — | — |
| [`OutsideWrite.fixed`](../papers/window-2026-12-22/OutsideWrite.lean#L45) | — | — |

## PortLimit

[Open `papers/window-2026-12-22/PortLimit.lean`](../papers/window-2026-12-22/PortLimit.lean) · 80 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`PortLimit.read`](../papers/window-2026-12-22/PortLimit.lean#L13) | — | — |
| [`PortLimit.row`](../papers/window-2026-12-22/PortLimit.lean#L21) | — | — |
| [`PortLimit.vanish`](../papers/window-2026-12-22/PortLimit.lean#L29) | — | — |
| [`PortLimit.bound`](../papers/window-2026-12-22/PortLimit.lean#L36) | — | — |
| [`PortLimit.pair`](../papers/window-2026-12-22/PortLimit.lean#L53) | — | — |
| [`PortLimit.third`](../papers/window-2026-12-22/PortLimit.lean#L64) | — | — |

## SwapTest

[Open `papers/window-2026-12-22/SwapTest.lean`](../papers/window-2026-12-22/SwapTest.lean) · 68 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`SwapTest.faithful`](../papers/window-2026-12-22/SwapTest.lean#L9) | — | — |
| [`SwapTest.flipTest`](../papers/window-2026-12-22/SwapTest.lean#L30) | — | — |
| [`SwapTest.localCriterion`](../papers/window-2026-12-22/SwapTest.lean#L51) | — | — |

## ThirdTick

[Open `papers/window-2026-12-22/ThirdTick.lean`](../papers/window-2026-12-22/ThirdTick.lean) · 75 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ThirdTick.copy`](../papers/window-2026-12-22/ThirdTick.lean#L24) | — | — |
| [`ThirdTick.row`](../papers/window-2026-12-22/ThirdTick.lean#L28) | — | — |
| [`ThirdTick.formula`](../papers/window-2026-12-22/ThirdTick.lean#L34) | — | — |
| [`ThirdTick.chance`](../papers/window-2026-12-22/ThirdTick.lean#L40) | — | — |
| [`ThirdTick.prediction`](../papers/window-2026-12-22/ThirdTick.lean#L47) | — | — |
| [`ThirdTick.separation`](../papers/window-2026-12-22/ThirdTick.lean#L51) | — | — |
| [`ThirdTick.sharp`](../papers/window-2026-12-22/ThirdTick.lean#L58) | — | — |

## TwoSlopes

[Open `papers/window-2026-12-22/TwoSlopes.lean`](../papers/window-2026-12-22/TwoSlopes.lean) · 92 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`TwoSlopes.slope`](../papers/window-2026-12-22/TwoSlopes.lean#L18) | — | — |
| [`TwoSlopes.gap`](../papers/window-2026-12-22/TwoSlopes.lean#L28) | — | — |
| [`TwoSlopes.order`](../papers/window-2026-12-22/TwoSlopes.lean#L34) | — | — |
| [`TwoSlopes.exactGap`](../papers/window-2026-12-22/TwoSlopes.lean#L38) | — | — |
| [`TwoSlopes.stability`](../papers/window-2026-12-22/TwoSlopes.lean#L51) | — | — |
| [`TwoSlopes.paired`](../papers/window-2026-12-22/TwoSlopes.lean#L63) | — | — |

## TwoWaits

[Open `papers/window-2026-12-22/TwoWaits.lean`](../papers/window-2026-12-22/TwoWaits.lean) · 69 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`TwoWaits.inverse`](../papers/window-2026-12-22/TwoWaits.lean#L17) | — | — |
| [`TwoWaits.closed`](../papers/window-2026-12-22/TwoWaits.lean#L32) | — | — |
| [`TwoWaits.global`](../papers/window-2026-12-22/TwoWaits.lean#L46) | — | — |
| [`TwoWaits.two`](../papers/window-2026-12-22/TwoWaits.lean#L57) | — | — |

## VisibleGap

[Open `papers/window-2026-12-22/VisibleGap.lean`](../papers/window-2026-12-22/VisibleGap.lean) · 84 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`VisibleGap.weights`](../papers/window-2026-12-22/VisibleGap.lean#L20) | — | — |
| [`VisibleGap.detailed`](../papers/window-2026-12-22/VisibleGap.lean#L31) | — | — |
| [`VisibleGap.both`](../papers/window-2026-12-22/VisibleGap.lean#L38) | — | — |
| [`VisibleGap.test`](../papers/window-2026-12-22/VisibleGap.lean#L63) | — | — |

## WindowLaw

[Open `papers/window-2026-12-22/WindowLaw.lean`](../papers/window-2026-12-22/WindowLaw.lean) · 85 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`WindowLaw.visible`](../papers/window-2026-12-22/WindowLaw.lean#L25) | — | — |
| [`WindowLaw.general`](../papers/window-2026-12-22/WindowLaw.lean#L52) | — | — |
| [`WindowLaw.summary`](../papers/window-2026-12-22/WindowLaw.lean#L69) | — | — |
| [`WindowLaw.one`](../papers/window-2026-12-22/WindowLaw.lean#L75) | — | — |

## WindowRead

[Open `papers/window-2026-12-22/WindowRead.lean`](../papers/window-2026-12-22/WindowRead.lean) · 73 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`WindowRead.product`](../papers/window-2026-12-22/WindowRead.lean#L11) | — | — |
| [`WindowRead.shortEnough`](../papers/window-2026-12-22/WindowRead.lean#L32) | — | — |
| [`WindowRead.interval`](../papers/window-2026-12-22/WindowRead.lean#L44) | — | — |
| [`WindowRead.check`](../papers/window-2026-12-22/WindowRead.lean#L56) | — | — |
