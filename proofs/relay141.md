# R141–R144 · Reading and comparing records

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../papers/relay-2026-12-25/)

Selected implications for two readers, an internal comparison and the effects of recording a route. See each study for the boundary between Lean statements, written arguments, calculations and physical interpretation.

[R141 guide](../papers/relay-2026-12-25/R141.md) · [R142 guide](../papers/relay-2026-12-25/R142.md) · [R142 checks](../papers/relay-2026-12-25/Inside-R142/Checks.md) · [R143 guide](../papers/relay-2026-12-25/R143.md) · [R143 checks](../papers/relay-2026-12-25/Inside-R143/Checks.md) · [R144 guide](../papers/relay-2026-12-25/R144.md) · [R144 checks](../papers/relay-2026-12-25/Inside-R144/Checks.md)

| Module | Purpose | Named results |
| --- | --- | ---: |
| [Inside-R141.Delay.RelayGap](#inside-r141delayrelaygap) | Two records taken at different times | 8 |
| [Inside-R142.Probe.RayRead](#inside-r142proberayread) | How much can a one-port spectrum tell us about a hidden record? | 4 |
| [Inside-R142.Probe.ReadingCost](#inside-r142probereadingcost) | How much can a one-port spectrum tell us about a hidden record? | 8 |
| [Inside-R142.Trace.RouteTest](#inside-r142traceroutetest) | A finite test for hidden histories | 5 |
| [Inside-R143.Speed.Arrival](#inside-r143speedarrival) | How fast can an answer come home? | 4 |
| [Inside-R143.Time.TimeCost](#inside-r143timetimecost) | How soon can a distant change be read at home? | 6 |
| [Inside-R144.Echo.SpinEcho](#inside-r144echospinecho) | A switch heard in half the single-carrier time | 6 |

## Inside-R141.Delay.RelayGap

[Open `papers/relay-2026-12-25/Inside-R141/Delay/RelayGap.lean`](../papers/relay-2026-12-25/Inside-R141/Delay/RelayGap.lean) · 77 lines · [Study](../papers/relay-2026-12-25/Inside-R141/Delay/README.md) · [Compiler report](../papers/relay-2026-12-25/Inside-R141/Delay/RelayGap-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`RelayGap.adjacentMinor`](../papers/relay-2026-12-25/Inside-R141/Delay/RelayGap.lean#L13) | Consecutive tail determinants for tridiagonal hopping with nonzero links. | — |
| [`RelayGap.onePort`](../papers/relay-2026-12-25/Inside-R141/Delay/RelayGap.lean#L29) | A root of the whole determinant cannot be a root of the first minor. | — |
| [`RelayGap.twoPorts`](../papers/relay-2026-12-25/Inside-R141/Delay/RelayGap.lean#L37) | A shift on the entering site subtracts delta times the minor. | — |
| [`RelayGap.signedContrast`](../papers/relay-2026-12-25/Inside-R141/Delay/RelayGap.lean#L46) | Squared real quadratures of amplitudes in the two parity sectors. | — |
| [`RelayGap.bothRates`](../papers/relay-2026-12-25/Inside-R141/Delay/RelayGap.lean#L49) | — | — |
| [`RelayGap.chanceAfterDelay`](../papers/relay-2026-12-25/Inside-R141/Delay/RelayGap.lean#L52) | — | — |
| [`RelayGap.twoLookCost`](../papers/relay-2026-12-25/Inside-R141/Delay/RelayGap.lean#L58) | Late failures of the second inspection plus those of the first. | — |
| [`RelayGap.waitingCost`](../papers/relay-2026-12-25/Inside-R141/Delay/RelayGap.lean#L62) | An endpoint plus m-1 interior slots in an averaged uniform path. | — |

## Inside-R142.Probe.RayRead

[Open `papers/relay-2026-12-25/Inside-R142/Probe/RayRead.lean`](../papers/relay-2026-12-25/Inside-R142/Probe/RayRead.lean) · 56 lines · [Study](../papers/relay-2026-12-25/Inside-R142/Probe/README.md) · [Compiler report](../papers/relay-2026-12-25/Inside-R142/Probe/RayRead-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`RayRead.harmonic`](../papers/relay-2026-12-25/Inside-R142/Probe/RayRead.lean#L12) | A reciprocal mean is the optimal constant in a weighted squared error. | — |
| [`RayRead.inside`](../papers/relay-2026-12-25/Inside-R142/Probe/RayRead.lean#L29) | A bias of at most c times the variance keeps the estimated radius at most one. | — |
| [`RayRead.two`](../papers/relay-2026-12-25/Inside-R142/Probe/RayRead.lean#L35) | Two perpendicular readings give a relative bound after controlling the radial error. | — |
| [`RayRead.three`](../papers/relay-2026-12-25/Inside-R142/Probe/RayRead.lean#L46) | Three projections of a centred planar vector at 120 degree spacings. | — |

## Inside-R142.Probe.ReadingCost

[Open `papers/relay-2026-12-25/Inside-R142/Probe/ReadingCost.lean`](../papers/relay-2026-12-25/Inside-R142/Probe/ReadingCost.lean) · 75 lines · [Study](../papers/relay-2026-12-25/Inside-R142/Probe/README.md) · [Compiler report](../papers/relay-2026-12-25/Inside-R142/Probe/ReadingCost-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ReadingCost.join`](../papers/relay-2026-12-25/Inside-R142/Probe/ReadingCost.lean#L12) | Intermediate sites combine as series resistances in each real coordinate. | — |
| [`ReadingCost.minimize`](../papers/relay-2026-12-25/Inside-R142/Probe/ReadingCost.lean#L20) | The optimal loop potential and cost, one real quadrature at a time. | — |
| [`ReadingCost.chord`](../papers/relay-2026-12-25/Inside-R142/Probe/ReadingCost.lean#L28) | Pointwise chord, with equality at both endpoints. | — |
| [`ReadingCost.tangent`](../papers/relay-2026-12-25/Inside-R142/Probe/ReadingCost.lean#L34) | Pointwise supporting line at the mean. | — |
| [`ReadingCost.sixSettings`](../papers/relay-2026-12-25/Inside-R142/Probe/ReadingCost.lean#L42) | — | — |
| [`ReadingCost.toggle`](../papers/relay-2026-12-25/Inside-R142/Probe/ReadingCost.lean#L47) | A pair of independent arrivals toggles the bit in either order. | — |
| [`ReadingCost.schedule`](../papers/relay-2026-12-25/Inside-R142/Probe/ReadingCost.lean#L52) | The residual bound after sampling a truncated response. | — |
| [`ReadingCost.tagLoss`](../papers/relay-2026-12-25/Inside-R142/Probe/ReadingCost.lean#L60) | — | — |

## Inside-R142.Trace.RouteTest

[Open `papers/relay-2026-12-25/Inside-R142/Trace/RouteTest.lean`](../papers/relay-2026-12-25/Inside-R142/Trace/RouteTest.lean) · 86 lines · [Study](../papers/relay-2026-12-25/Inside-R142/Trace/README.md) · [Compiler report](../papers/relay-2026-12-25/Inside-R142/Trace/RouteTest-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`RouteTest.chain`](../papers/relay-2026-12-25/Inside-R142/Trace/RouteTest.lean#L18) | — | — |
| [`RouteTest.pull`](../papers/relay-2026-12-25/Inside-R142/Trace/RouteTest.lean#L26) | Transport a test state backwards. Coming back to the initial state identifies the test state. | — |
| [`RouteTest.closePair`](../papers/relay-2026-12-25/Inside-R142/Trace/RouteTest.lean#L42) | Checking loops of length n+m enforces agreement of two arrivals. | — |
| [`RouteTest.allArrivals`](../papers/relay-2026-12-25/Inside-R142/Trace/RouteTest.lean#L51) | A finite loop test controls arrivals by arbitrarily long walks. | — |
| [`RouteTest.pathIndependent`](../papers/relay-2026-12-25/Inside-R142/Trace/RouteTest.lean#L68) | — | — |

## Inside-R143.Speed.Arrival

[Open `papers/relay-2026-12-25/Inside-R143/Speed/Arrival.lean`](../papers/relay-2026-12-25/Inside-R143/Speed/Arrival.lean) · 71 lines · [Study](../papers/relay-2026-12-25/Inside-R143/Speed/README.md) · [Compiler report](../papers/relay-2026-12-25/Inside-R143/Speed/Arrival-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Arrival.deficit`](../papers/relay-2026-12-25/Inside-R143/Speed/Arrival.lean#L12) | Every position before k contributes at least the threshold deficit. | — |
| [`Arrival.before`](../papers/relay-2026-12-25/Inside-R143/Speed/Arrival.lean#L27) | Tail bound from a lower second moment and a bound on the excess above M. | — |
| [`Arrival.moment`](../papers/relay-2026-12-25/Inside-R143/Speed/Arrival.lean#L40) | Remove the unknown boundary occupation p from a supplied moment estimate. | — |
| [`Arrival.late`](../papers/relay-2026-12-25/Inside-R143/Speed/Arrival.lean#L52) | A single inequality for the probability that the excitation lies below k at inspection. | — |

## Inside-R143.Time.TimeCost

[Open `papers/relay-2026-12-25/Inside-R143/Time/TimeCost.lean`](../papers/relay-2026-12-25/Inside-R143/Time/TimeCost.lean) · 112 lines · [Study](../papers/relay-2026-12-25/Inside-R143/Time/README.md) · [Compiler report](../papers/relay-2026-12-25/Inside-R143/Time/TimeCost-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`TimeCost.step`](../papers/relay-2026-12-25/Inside-R143/Time/TimeCost.lean#L16) | — | — |
| [`TimeCost.cont`](../papers/relay-2026-12-25/Inside-R143/Time/TimeCost.lean#L24) | — | — |
| [`TimeCost.zero`](../papers/relay-2026-12-25/Inside-R143/Time/TimeCost.lean#L28) | — | — |
| [`TimeCost.leg`](../papers/relay-2026-12-25/Inside-R143/Time/TimeCost.lean#L32) | Iterating a cut inequality costs one time integral per layer. | — |
| [`TimeCost.twoLegs`](../papers/relay-2026-12-25/Inside-R143/Time/TimeCost.lean#L53) | Each integration moves one transfer from the return leg to the outward leg. | — |
| [`TimeCost.twoWay`](../papers/relay-2026-12-25/Inside-R143/Time/TimeCost.lean#L76) | A derivative given by a controlled time integral bounds the full change. | — |

## Inside-R144.Echo.SpinEcho

[Open `papers/relay-2026-12-25/Inside-R144/Echo/SpinEcho.lean`](../papers/relay-2026-12-25/Inside-R144/Echo/SpinEcho.lean) · 76 lines · [Study](../papers/relay-2026-12-25/Inside-R144/Echo/README.md) · [Compiler report](../papers/relay-2026-12-25/Inside-R144/Echo/SpinEcho-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`SpinEcho.start`](../papers/relay-2026-12-25/Inside-R144/Echo/SpinEcho.lean#L11) | — | — |
| [`SpinEcho.finish`](../papers/relay-2026-12-25/Inside-R144/Echo/SpinEcho.lean#L16) | — | — |
| [`SpinEcho.other`](../papers/relay-2026-12-25/Inside-R144/Echo/SpinEcho.lean#L22) | — | — |
| [`SpinEcho.generator`](../papers/relay-2026-12-25/Inside-R144/Echo/SpinEcho.lean#L28) | Adjoint dynamics of an arbitrary finite set of active spin bonds. | — |
| [`SpinEcho.squared`](../papers/relay-2026-12-25/Inside-R144/Echo/SpinEcho.lean#L51) | Orthogonal weighted strings. Absorb the real coefficients into the summands. | — |
| [`SpinEcho.readout`](../papers/relay-2026-12-25/Inside-R144/Echo/SpinEcho.lean#L66) | — | — |
