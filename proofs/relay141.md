# R141–R147 · Reading and comparing records

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../papers/relay-2026-12-25/)

Selected implications for two readers, an internal comparison and the effects of recording a route. The later studies check steps in a return-time bound, conditions for a shared signal cone and estimates for transmission with decay. See each study for the boundary between Lean statements, written arguments, calculations and physical interpretation.

[R141 guide](../papers/relay-2026-12-25/R141.md) · [R141 checks](../papers/relay-2026-12-25/Inside-R141/Checks.md) · [R142 guide](../papers/relay-2026-12-25/R142.md) · [R142 checks](../papers/relay-2026-12-25/Inside-R142/Checks.md) · [R143 guide](../papers/relay-2026-12-25/R143.md) · [R143 checks](../papers/relay-2026-12-25/Inside-R143/Checks.md) · [R144 guide](../papers/relay-2026-12-25/R144.md) · [R144 checks](../papers/relay-2026-12-25/Inside-R144/Checks.md) · [R145 guide](../papers/relay-2026-12-25/R145.md) · [R145 checks](../papers/relay-2026-12-25/Inside-R145/Checks.md) · [R146 guide](../papers/relay-2026-12-25/R146.md) · [R146 checks](../papers/relay-2026-12-25/Inside-R146/Checks.md) · [R147 guide](../papers/relay-2026-12-25/R147.md) · [R147 checks](../papers/relay-2026-12-25/Inside-R147/Checks.md)

**10 sources · 70 theorems and lemmas**

| Module | Purpose | Named results |
| --- | --- | ---: |
| [Inside-R141.Delay.RelayGap](#inside-r141delayrelaygap) | Two records taken at different times | 8 |
| [Inside-R142.Probe.RayRead](#inside-r142proberayread) | How much can a one-port spectrum tell us about a hidden record? | 4 |
| [Inside-R142.Probe.ReadingCost](#inside-r142probereadingcost) | How much can a one-port spectrum tell us about a hidden record? | 8 |
| [Inside-R142.Trace.RouteTest](#inside-r142traceroutetest) | A finite test for hidden histories | 5 |
| [Inside-R143.Speed.Arrival](#inside-r143speedarrival) | How fast can an answer come home? | 4 |
| [Inside-R143.Time.TimeCost](#inside-r143timetimecost) | How soon can a distant change be read at home? | 6 |
| [Inside-R144.Echo.SpinEcho](#inside-r144echospinecho) | A switch heard in half the single-carrier time | 6 |
| [Inside-R145.Budget.ReturnBudget](#inside-r145budgetreturnbudget) | What would an early answer cost? | 6 |
| [Inside-R146.Stability](#inside-r146stability) | When does stability force a common signal cone? | 11 |
| [Inside-R147.Escape](#inside-r147escape) | Can a wave carry a message even if it always decays? | 12 |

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

## Inside-R145.Budget.ReturnBudget

[Open `papers/relay-2026-12-25/Inside-R145/Budget/ReturnBudget.lean`](../papers/relay-2026-12-25/Inside-R145/Budget/ReturnBudget.lean) · 68 lines · [Study](../papers/relay-2026-12-25/Inside-R145/Budget/README.md) · [Compiler report](../papers/relay-2026-12-25/Inside-R145/Budget/ReturnBudget-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ReturnBudget.cancel`](../papers/relay-2026-12-25/Inside-R145/Budget/ReturnBudget.lean#L11) | Subtract a term invisible on the common idle algebra. | — |
| [`ReturnBudget.support`](../papers/relay-2026-12-25/Inside-R145/Budget/ReturnBudget.lean#L16) | — | — |
| [`ReturnBudget.entropy`](../papers/relay-2026-12-25/Inside-R145/Budget/ReturnBudget.lean#L29) | — | — |
| [`ReturnBudget.binary`](../papers/relay-2026-12-25/Inside-R145/Budget/ReturnBudget.lean#L33) | — | — |
| [`ReturnBudget.price`](../papers/relay-2026-12-25/Inside-R145/Budget/ReturnBudget.lean#L48) | Resource inequality after data processing and the two propagation estimates. | — |
| [`ReturnBudget.deficit`](../papers/relay-2026-12-25/Inside-R145/Budget/ReturnBudget.lean#L58) | — | — |

## Inside-R146.Stability

[Open `papers/relay-2026-12-25/Inside-R146/Stability.lean`](../papers/relay-2026-12-25/Inside-R146/Stability.lean) · 150 lines · [Study](../papers/relay-2026-12-25/Inside-R146/README.md) · [Compiler report](../papers/relay-2026-12-25/Inside-R146/Stability-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Stability.opening`](../papers/relay-2026-12-25/Inside-R146/Stability.lean#L16) | Exact energy and momentum matching on an arbitrary continuous energy path. | — |
| [`Stability.protectedCost`](../papers/relay-2026-12-25/Inside-R146/Stability.lean#L32) | Exclude only crossings with strict endpoint inequalities, so that threshold equalities alone need not count as open channels. | — |
| [`Stability.orderAt`](../papers/relay-2026-12-25/Inside-R146/Stability.lean#L43) | — | — |
| [`Stability.along`](../papers/relay-2026-12-25/Inside-R146/Stability.lean#L47) | — | — |
| [`Stability.shared`](../papers/relay-2026-12-25/Inside-R146/Stability.lean#L54) | — | — |
| [`Stability.triangle`](../papers/relay-2026-12-25/Inside-R146/Stability.lean#L59) | — | — |
| [`Stability.crossing`](../papers/relay-2026-12-25/Inside-R146/Stability.lean#L65) | Affine leading ray energies, in units of the incoming momentum. Incoming slope x, forward emission slope y and backward slope z. | — |
| [`Stability.unresolved`](../papers/relay-2026-12-25/Inside-R146/Stability.lean#L75) | When a continuous finite-scale residual at zero backward fraction differs by at most eps from its leading value, a failed crossing bounds the possible slope gap. | — |
| [`Stability.scalarSquare`](../papers/relay-2026-12-25/Inside-R146/Stability.lean#L87) | A basis with two opposite eigenvalues forces a scalar square. | — |
| [`Stability.clifford`](../papers/relay-2026-12-25/Inside-R146/Stability.lean#L98) | Polarization of the scalar-square law. | — |
| [`Stability.allRays`](../papers/relay-2026-12-25/Inside-R146/Stability.lean#L107) | Basis and pair sums suffice for all real linear combinations. Apply with S the subspace of scalar matrices. | — |

## Inside-R147.Escape

[Open `papers/relay-2026-12-25/Inside-R147/Escape.lean`](../papers/relay-2026-12-25/Inside-R147/Escape.lean) · 120 lines · [Study](../papers/relay-2026-12-25/Inside-R147/README.md) · [Compiler report](../papers/relay-2026-12-25/Inside-R147/Escape-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Escape.pair`](../papers/relay-2026-12-25/Inside-R147/Escape.lean#L10) | — | — |
| [`Escape.resolvent`](../papers/relay-2026-12-25/Inside-R147/Escape.lean#L15) | — | — |
| [`Escape.noExterior`](../papers/relay-2026-12-25/Inside-R147/Escape.lean#L19) | — | — |
| [`Escape.pointwise`](../papers/relay-2026-12-25/Inside-R147/Escape.lean#L26) | The square-root numerator, after division by two, lies in \[0,1\]. | — |
| [`Escape.cap`](../papers/relay-2026-12-25/Inside-R147/Escape.lean#L33) | Uniform L1 estimate for normalized distributions under a one-sided cap. | — |
| [`Escape.loss`](../papers/relay-2026-12-25/Inside-R147/Escape.lean#L53) | Loss bound after rescaling. Here u=q^3 and e bounds the approximation error. | — |
| [`Escape.highCost`](../papers/relay-2026-12-25/Inside-R147/Escape.lean#L60) | — | — |
| [`Escape.aperture`](../papers/relay-2026-12-25/Inside-R147/Escape.lean#L65) | A probability cannot evade loss by mixing many different frequencies. | — |
| [`Escape.compare`](../papers/relay-2026-12-25/Inside-R147/Escape.lean#L83) | — | — |
| [`Escape.shared`](../papers/relay-2026-12-25/Inside-R147/Escape.lean#L88) | — | — |
| [`Escape.line`](../papers/relay-2026-12-25/Inside-R147/Escape.lean#L97) | — | — |
| [`Escape.work`](../papers/relay-2026-12-25/Inside-R147/Escape.lean#L102) | — | — |
