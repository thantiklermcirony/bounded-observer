# R309–R326 · What can the apparatus itself reveal?

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../papers/relay-2026-12-28b/)

R309–R316 ask what an observer can infer from an exchange and what a physical clock must do to control another system. R317–R323 compare laws that agree on restricted measurements and ask when a change of apparatus separates them. R324–R325 study what counts of hidden states tell us about dynamics and the return of a recording device. R326 checks algebraic identities used to audit estimates from shared observations. Lean covers selected mathematical steps. Each study describes its model, additional arguments and tests.

[Read the collection](../papers/relay-2026-12-28b/README.md) · [Find a study](#guides-and-checks) · [Browse declarations](#lean-sources) · [Earlier studies](relay252.md)

## What does the proof establish?

**An extreme reading.** [`Corner309.equality_iff`](../papers/relay-2026-12-28b/Inside-R309/Corner.lean#L29) shows that two vectors of equal length reach the lower bound on their projected inner product exactly when both are fully visible and opposite. [R309](../papers/relay-2026-12-28b/Inside-R309/README.md) asks how far this constrains the motion that produced the reading.

**A clock controlling another system.** [`Gate315.minimum_points`](../papers/relay-2026-12-28b/Inside-R315/Gate.lean#L70) requires at least 146 points to span an interval under the stated endpoint and gap bounds. [R315](../papers/relay-2026-12-28b/Inside-R315/Gate.md) explains which clock model gives those bounds.

**A switch that moves during the experiment.** [`Switch323.measured_uniqueness`](../papers/relay-2026-12-28b/Inside-R323/Switch.lean#L99) derives uniqueness for a linear measurement map with zero kernel. [R323](../papers/relay-2026-12-28b/Inside-R323/Two.md) gives the separate reconstruction argument. The [two-candidate example](../papers/relay-2026-12-28b/Inside-R323/Simple.md) has its own preparation and readout conditions.

**Counting copies and recovering a record.** [`Cut324.integer_room`](../papers/relay-2026-12-28b/Inside-R324/Cut.lean#L206) applies [`InsideKernel.Reconstruction.only_a_whole_can_be_counted`](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L445) from the original One Law library. It characterises the counted matrices as nonnegative integer multiples of the identity. The imported theorem is indexed once in its original library. In [R325](../papers/relay-2026-12-28b/Inside-R325/README.md), [`Cycle325.three_lengths`](../papers/relay-2026-12-28b/Inside-R325/Cycle.lean#L44) restricts a nonnegative list with first three moments 1, a and a² to the values 0 and a. [`Actuate325.marked_return`](../papers/relay-2026-12-28b/Inside-R325/Actuate.lean#L45) bounds a sum of squares for nonnegative weights with equal row sums. The study explains how this inequality enters a return probability.

**Do two estimates share their observations?** [`Reference326.repeated_term`](../papers/relay-2026-12-28b/Inside-R326/Reference.lean#L11) and [`Reference326.batch_term`](../papers/relay-2026-12-28b/Inside-R326/Reference.lean#L17) isolate the contributions of self-pairs and pairs within the same batch, respectively. In [R326](../papers/relay-2026-12-28b/Inside-R326/Evidence.md) the initial prediction failed in all 400 comparisons. The exploratory analysis that followed cannot determine how the original data were processed.

## Checking the directory

The builder matches declaration names, axiom queries and saved compiler reports. Follow the study checks for a fresh Lean replay. [R324](../papers/relay-2026-12-28b/Inside-R324/Checks.md#lean) first requires `lake build InsideKernel.Law` in the pinned One Law project.

## Guides and checks

| Guide | Study | Replay | Named results |
| --- | --- | --- | ---: |
| [R309](../papers/relay-2026-12-28b/R309.md) | [A turn reveals what a perfect echo hides](../papers/relay-2026-12-28b/Inside-R309/README.md) | [Checks](../papers/relay-2026-12-28b/Inside-R309/Checks.md) | 4 |
| [R310](../papers/relay-2026-12-28b/R310.md) | [Can the observer tell what the instrument did?](../papers/relay-2026-12-28b/Inside-R310/README.md) | [Checks](../papers/relay-2026-12-28b/Inside-R310/Checks.md) | 18 |
| [R311](../papers/relay-2026-12-28b/R311.md) | [A change of coordinates that the empty room can detect](../papers/relay-2026-12-28b/Inside-R311/README.md) | [Checks](../papers/relay-2026-12-28b/Inside-R311/Checks.md) | 14 |
| [R312](../papers/relay-2026-12-28b/R312.md) | [What did the room forget?](../papers/relay-2026-12-28b/Inside-R312/README.md) | [Checks](../papers/relay-2026-12-28b/Inside-R312/Checks.md) | 33 |
| [R313](../papers/relay-2026-12-28b/R313.md) | [One answer or a record you can keep using?](../papers/relay-2026-12-28b/Inside-R313/README.md) | [Checks](../papers/relay-2026-12-28b/Inside-R313/Checks.md) | 21 |
| [R314](../papers/relay-2026-12-28b/R314.md) | [Which end of the signal sets the clock?](../papers/relay-2026-12-28b/Inside-R314/README.md) | [Checks](../papers/relay-2026-12-28b/Inside-R314/Checks.md) | 28 |
| [R315](../papers/relay-2026-12-28b/R315.md) | [Can a clock do more than report a number?](../papers/relay-2026-12-28b/Inside-R315/README.md) | [Checks](../papers/relay-2026-12-28b/Inside-R315/Checks.md) | 24 |
| [R316](../papers/relay-2026-12-28b/R316.md) | [What does the light give away about the clock?](../papers/relay-2026-12-28b/Inside-R316/README.md) | [Checks](../papers/relay-2026-12-28b/Inside-R316/Checks.md) | 20 |
| [R317](../papers/relay-2026-12-28b/R317.md) | [Can the light and the clock live in the same calculation?](../papers/relay-2026-12-28b/Inside-R317/README.md) | [Checks](../papers/relay-2026-12-28b/Inside-R317/Checks.md) | 20 |
| [R318](../papers/relay-2026-12-28b/R318.md) | [How long must the observer wait?](../papers/relay-2026-12-28b/Inside-R318/README.md) | [Checks](../papers/relay-2026-12-28b/Inside-R318/Checks.md) | 27 |
| [R319](../papers/relay-2026-12-28b/R319.md) | [How much can one detector miss?](../papers/relay-2026-12-28b/Inside-R319/README.md) | [Checks](../papers/relay-2026-12-28b/Inside-R319/Checks.md) | 10 |
| [R320](../papers/relay-2026-12-28b/R320.md) | [Same clocks, different answer](../papers/relay-2026-12-28b/Inside-R320/README.md) | [Checks](../papers/relay-2026-12-28b/Inside-R320/Checks.md) | 20 |
| [R321](../papers/relay-2026-12-28b/R321.md) | [Can we explain the difference by changing the ruler?](../papers/relay-2026-12-28b/Inside-R321/README.md) | [Checks](../papers/relay-2026-12-28b/Inside-R321/Checks.md) | 11 |
| [R322](../papers/relay-2026-12-28b/R322.md) | [What a clock can leave out](../papers/relay-2026-12-28b/Inside-R322/README.md) | [Checks](../papers/relay-2026-12-28b/Inside-R322/Checks.md) | 20 |
| [R323](../papers/relay-2026-12-28b/R323.md) | [When the switch is inside the world](../papers/relay-2026-12-28b/Inside-R323/README.md) | [Checks](../papers/relay-2026-12-28b/Inside-R323/Checks.md) | 26 |
| [R324](../papers/relay-2026-12-28b/R324.md) | [When does one flux count once?](../papers/relay-2026-12-28b/Inside-R324/README.md) | [Checks](../papers/relay-2026-12-28b/Inside-R324/Checks.md) | 26 |
| [R325](../papers/relay-2026-12-28b/R325.md) | [Does counting a record tell us its energy?](../papers/relay-2026-12-28b/Inside-R325/README.md) | [Checks](../papers/relay-2026-12-28b/Inside-R325/Checks.md) | 26 |
| [R326](../papers/relay-2026-12-28b/R326.md) | [Can we tell whether two readings share a history?](../papers/relay-2026-12-28b/Inside-R326/README.md) | [Checks](../papers/relay-2026-12-28b/Inside-R326/Checks.md) | 7 |

## Lean sources

**28 sources · 355 theorems and lemmas**

| Module | Purpose | Named results |
| --- | --- | ---: |
| [Inside-R309.Corner](#inside-r309corner) | A turn reveals what a perfect echo hides | 4 |
| [Inside-R310.Instrument](#inside-r310instrument) | Projection bounds, equality and stability along a path | 10 |
| [Inside-R310.Origin](#inside-r310origin) | Distinguishing input sectors and resolving the origin of a shift | 8 |
| [Inside-R311.Balance](#inside-r311balance) | A change of coordinates that the empty room can detect | 14 |
| [Inside-R312.Grouping](#inside-r312grouping) | Weight ratios under regrouping | 8 |
| [Inside-R312.Record](#inside-r312record) | Recovering a missing clock weight from a joined reading | 15 |
| [Inside-R312.Residual](#inside-r312residual) | Exact costs and attainable bounds for the residual | 10 |
| [Inside-R313.Precision](#inside-r313precision) | Precision limits for one response and pairs of weights | 14 |
| [Inside-R313.Query](#inside-r313query) | Rank needed to answer every later query | 7 |
| [Inside-R314.Locality](#inside-r314locality) | Local balance, feasible responses and directional errors | 14 |
| [Inside-R314.Rods](#inside-r314rods) | Moment differences and bounds on the average response | 14 |
| [Inside-R315.Gate](#inside-r315gate) | Clock spacing and the 146-point lower bound | 11 |
| [Inside-R315.Trine](#inside-r315trine) | Trace bounds and error probabilities for the three-direction test | 13 |
| [Inside-R316.Ledger](#inside-r316ledger) | What does the light give away about the clock? | 20 |
| [Inside-R317.Coupled](#inside-r317coupled) | Can the light and the clock live in the same calculation? | 20 |
| [Inside-R318.Amplitude](#inside-r318amplitude) | Amplitude, density and the quartic cost | 14 |
| [Inside-R318.Deadline](#inside-r318deadline) | Static response, frequency bands and finite waiting time | 13 |
| [Inside-R319.Parity](#inside-r319parity) | How much can one detector miss? | 10 |
| [Inside-R320.Slice](#inside-r320slice) | Same clocks, different answer | 20 |
| [Inside-R321.Rays](#inside-r321rays) | Can we explain the difference by changing the ruler? | 11 |
| [Inside-R322.Hidden](#inside-r322hidden) | What a clock can leave out | 20 |
| [Inside-R323.Record](#inside-r323record) | Memory levels, forced residues and interference | 8 |
| [Inside-R323.Switch](#inside-r323switch) | Commutators, energy conservation and conditional uniqueness | 18 |
| [Inside-R324.Cut](#inside-r324cut) | When does one flux count once? | 26 |
| [Inside-R325.Actuate](#inside-r325actuate) | Switch detuning, copying and return bounds | 10 |
| [Inside-R325.Cycle](#inside-r325cycle) | Three moments and the possible values of a positive transfer | 10 |
| [Inside-R325.Seam](#inside-r325seam) | Recovering ranks from power sums and interchanging space and time | 6 |
| [Inside-R326.Reference](#inside-r326reference) | Can we tell whether two readings share a history? | 7 |

## Inside-R309.Corner

[Open `papers/relay-2026-12-28b/Inside-R309/Corner.lean`](../papers/relay-2026-12-28b/Inside-R309/Corner.lean) · 62 lines · [Study](../papers/relay-2026-12-28b/Inside-R309/README.md) · [Compiler report](../papers/relay-2026-12-28b/Inside-R309/Corner-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Corner309.deficit`](../papers/relay-2026-12-28b/Inside-R309/Corner.lean#L14) | The deficit splits into two discarded components and the visible sum. | — |
| [`Corner309.lower`](../papers/relay-2026-12-28b/Inside-R309/Corner.lean#L23) | The projected real inner product cannot be smaller than minus the energy. | — |
| [`Corner309.equality_iff`](../papers/relay-2026-12-28b/Inside-R309/Corner.lean#L29) | Attainment requires both vectors to be fully visible and opposite. | — |
| [`Corner309.stability`](../papers/relay-2026-12-28b/Inside-R309/Corner.lean#L48) | Quantitative stability of the opposite-vector conclusion. | — |

## Inside-R310.Instrument

[Open `papers/relay-2026-12-28b/Inside-R310/Instrument.lean`](../papers/relay-2026-12-28b/Inside-R310/Instrument.lean) · 113 lines · [Study](../papers/relay-2026-12-28b/Inside-R310/README.md) · [Compiler report](../papers/relay-2026-12-28b/Inside-R310/Instrument-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Instrument310.deficit`](../papers/relay-2026-12-28b/Inside-R310/Instrument.lean#L15) | Exact identity for any reference energy. The five terms are nonnegative when both vectors obey the energy cap. | — |
| [`Instrument310.lower`](../papers/relay-2026-12-28b/Inside-R310/Instrument.lean#L24) | — | — |
| [`Instrument310.controls`](../papers/relay-2026-12-28b/Inside-R310/Instrument.lean#L30) | Every individual shortfall has the same observable upper bound. | — |
| [`Instrument310.one_side`](../papers/relay-2026-12-28b/Inside-R310/Instrument.lean#L43) | A sharper bound on the combined losses on one side needs only the opposite side's cap. The undivided form also covers zero reference energy. | — |
| [`Instrument310.equality_iff`](../papers/relay-2026-12-28b/Inside-R310/Instrument.lean#L57) | The lower endpoint requires saturation of both caps, no projection loss on either side and opposite vectors. These conditions also suffice. | — |
| [`Instrument310.stability_identity`](../papers/relay-2026-12-28b/Inside-R310/Instrument.lean#L76) | The exact remainder in the bound for the full sum. | — |
| [`Instrument310.stability`](../papers/relay-2026-12-28b/Inside-R310/Instrument.lean#L86) | — | — |
| [`Instrument310.path_deficit`](../papers/relay-2026-12-28b/Inside-R310/Instrument.lean#L92) | The shortfall from one quarter is exactly the squared bias. | — |
| [`Instrument310.path_bound`](../papers/relay-2026-12-28b/Inside-R310/Instrument.lean#L96) | — | — |
| [`Instrument310.path_equality_iff`](../papers/relay-2026-12-28b/Inside-R310/Instrument.lean#L99) | — | — |

## Inside-R310.Origin

[Open `papers/relay-2026-12-28b/Inside-R310/Origin.lean`](../papers/relay-2026-12-28b/Inside-R310/Origin.lean) · 135 lines · [Study](../papers/relay-2026-12-28b/Inside-R310/README.md) · [Compiler report](../papers/relay-2026-12-28b/Inside-R310/Origin-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Origin310.unique_origin`](../papers/relay-2026-12-28b/Inside-R310/Origin.lean#L17) | For a fixed displacement class, y selects exactly one possible origin. | — |
| [`Origin310.diagonal_at`](../papers/relay-2026-12-28b/Inside-R310/Origin.lean#L29) | Diagonal output tests allow even a nonlinear pairing that vanishes at the zero pair. Both arguments must have the same displacement support. | — |
| [`Origin310.diagonal_kraus`](../papers/relay-2026-12-28b/Inside-R310/Origin.lean#L42) | In a single sector the sum over separate origins equals the coherent answer for measurements diagonal in y. | — |
| [`Origin310.single_shift`](../papers/relay-2026-12-28b/Inside-R310/Origin.lean#L65) | — | — |
| [`Origin310.sector_kraus`](../papers/relay-2026-12-28b/Inside-R310/Origin.lean#L70) | — | — |
| [`Origin310.packet`](../papers/relay-2026-12-28b/Inside-R310/Origin.lean#L79) | Every output of an arbitrary coherent wave packet. Only completeness and support of the splitting are needed, even with many displacements. | — |
| [`Origin310.resolve_input`](../papers/relay-2026-12-28b/Inside-R310/Origin.lean#L95) | With a fixed origin and output, only one displacement can contribute. | — |
| [`Origin310.random_origin`](../papers/relay-2026-12-28b/Inside-R310/Origin.lean#L107) | Random origins with an unsplit input give an incoherent sum of the coherent sector answers. This does not assert coherence between sectors. | — |

## Inside-R311.Balance

[Open `papers/relay-2026-12-28b/Inside-R311/Balance.lean`](../papers/relay-2026-12-28b/Inside-R311/Balance.lean) · 199 lines · [Study](../papers/relay-2026-12-28b/Inside-R311/README.md) · [Compiler report](../papers/relay-2026-12-28b/Inside-R311/Balance-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Balance311.densities`](../papers/relay-2026-12-28b/Inside-R311/Balance.lean#L15) | — | — |
| [`Balance311.sixth`](../papers/relay-2026-12-28b/Inside-R311/Balance.lean#L21) | The positive longitudinal magnitude exceeds a sixth of the mixed magnitude by exactly one third of the shear weight parameter. | — |
| [`Balance311.mismatch`](../papers/relay-2026-12-28b/Inside-R311/Balance.lean#L27) | The discrepancy of the two inferences also measures the longitudinal slope. | — |
| [`Balance311.pair_polynomial`](../papers/relay-2026-12-28b/Inside-R311/Balance.lean#L35) | Polynomial division of the boosted response. Q denotes tr(Q²), N denotes the squared norm of Qn, r is the squared longitudinal shift and w the squared transverse shift. The denominator has been cleared. | — |
| [`Balance311.invariant_ratios`](../papers/relay-2026-12-28b/Inside-R311/Balance.lean#L50) | — | — |
| [`Balance311.no_pure_slope`](../papers/relay-2026-12-28b/Inside-R311/Balance.lean#L55) | A common coefficient and two nonnegative pure slopes force all three to vanish. | — |
| [`Balance311.contact_conditions`](../papers/relay-2026-12-28b/Inside-R311/Balance.lean#L59) | — | — |
| [`Balance311.contact_shift`](../papers/relay-2026-12-28b/Inside-R311/Balance.lean#L66) | The required change of both local terms for a prescribed shift is unique. | — |
| [`Balance311.pitch_difference`](../papers/relay-2026-12-28b/Inside-R311/Balance.lean#L73) | No derivative is required to compare two pitches for a single positive mass. | — |
| [`Balance311.finite_pitch`](../papers/relay-2026-12-28b/Inside-R311/Balance.lean#L83) | — | — |
| [`Balance311.inverse_remainder`](../papers/relay-2026-12-28b/Inside-R311/Balance.lean#L94) | Two exact remainders follow from the same identity, with a double root at the mean or simple roots at the two endpoints. | — |
| [`Balance311.mean_range`](../papers/relay-2026-12-28b/Inside-R311/Balance.lean#L103) | — | — |
| [`Balance311.inverse_bounds`](../papers/relay-2026-12-28b/Inside-R311/Balance.lean#L117) | The inverse moment at fixed mean and finite positive support. Zero weights are allowed if total weight is positive. | — |
| [`Balance311.inverse_extremes`](../papers/relay-2026-12-28b/Inside-R311/Balance.lean#L143) | Equality at the lower endpoint requires a single mass on positive weight. Equality at the upper endpoint requires support on the two allowed endpoints. | — |

## Inside-R312.Grouping

[Open `papers/relay-2026-12-28b/Inside-R312/Grouping.lean`](../papers/relay-2026-12-28b/Inside-R312/Grouping.lean) · 115 lines · [Study](../papers/relay-2026-12-28b/Inside-R312/README.md) · [Compiler report](../papers/relay-2026-12-28b/Inside-R312/Grouping-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Grouping312.factor`](../papers/relay-2026-12-28b/Inside-R312/Grouping.lean#L11) | Eliminate the two primitive exponents in favour of the inferred coefficient and the deviation from the required ratio. | — |
| [`Grouping312.exact_ratio`](../papers/relay-2026-12-28b/Inside-R312/Grouping.lean#L18) | On the exact ratio line, precisely two coefficients give zero defect. | — |
| [`Grouping312.tolerance`](../papers/relay-2026-12-28b/Inside-R312/Grouping.lean#L32) | The full quadratic constraint implies a simpler linear error budget. Nonnegativity of both tolerances follows from the absolute error bounds. | — |
| [`Grouping312.leaf_positive`](../papers/relay-2026-12-28b/Inside-R312/Grouping.lean#L52) | — | — |
| [`Grouping312.normalized`](../papers/relay-2026-12-28b/Inside-R312/Grouping.lean#L57) | — | — |
| [`Grouping312.cross_ratio`](../papers/relay-2026-12-28b/Inside-R312/Grouping.lean#L67) | Cells one and three are in separate groups in the first tree and in the same group in the second. Their cross ratio eliminates the root split. | — |
| [`Grouping312.ratio_iff`](../papers/relay-2026-12-28b/Inside-R312/Grouping.lean#L76) | — | — |
| [`Grouping312.all_four_iff`](../papers/relay-2026-12-28b/Inside-R312/Grouping.lean#L86) | Equal responses at all four leaves require both the midpoint identity and a compatible second root split. The two conditions also suffice. | — |

## Inside-R312.Record

[Open `papers/relay-2026-12-28b/Inside-R312/Record.lean`](../papers/relay-2026-12-28b/Inside-R312/Record.lean) · 191 lines · [Study](../papers/relay-2026-12-28b/Inside-R312/README.md) · [Compiler report](../papers/relay-2026-12-28b/Inside-R312/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record312.increment_positive`](../papers/relay-2026-12-28b/Inside-R312/Record.lean#L33) | — | — |
| [`Record312.length_formula`](../papers/relay-2026-12-28b/Inside-R312/Record.lean#L45) | — | — |
| [`Record312.symmetric_length`](../papers/relay-2026-12-28b/Inside-R312/Record.lean#L54) | All symmetric multisets have the same visible mean length. | — |
| [`Record312.symmetric_weight`](../papers/relay-2026-12-28b/Inside-R312/Record.lean#L59) | — | — |
| [`Record312.symmetric_lapse`](../papers/relay-2026-12-28b/Inside-R312/Record.lean#L73) | The weighted average of the identical unit lapses is one. | — |
| [`Record312.joined_formula`](../papers/relay-2026-12-28b/Inside-R312/Record.lean#L80) | — | — |
| [`Record312.response_difference`](../papers/relay-2026-12-28b/Inside-R312/Record.lean#L90) | — | — |
| [`Record312.adjacent_spacing`](../papers/relay-2026-12-28b/Inside-R312/Record.lean#L97) | — | — |
| [`Record312.response_strict`](../papers/relay-2026-12-28b/Inside-R312/Record.lean#L103) | — | — |
| [`Record312.joined_injective`](../papers/relay-2026-12-28b/Inside-R312/Record.lean#L110) | — | — |
| [`Record312.hidden_count`](../papers/relay-2026-12-28b/Inside-R312/Record.lean#L120) | Any label sufficient for this one continuation must distinguish every j. | — |
| [`Record312.length_difference`](../papers/relay-2026-12-28b/Inside-R312/Record.lean#L132) | The observed mean determines the signed difference for known n and x. | — |
| [`Record312.index_range`](../papers/relay-2026-12-28b/Inside-R312/Record.lean#L140) | — | — |
| [`Record312.recover_exact`](../papers/relay-2026-12-28b/Inside-R312/Record.lean#L148) | The visible difference and a label of exactly the stated size recover the three multiplicities. The ordering of cells is not reconstructed. | — |
| [`Record312.hidden_suffices`](../papers/relay-2026-12-28b/Inside-R312/Record.lean#L155) | One decoder works for every admissible multiset. It only sees the arithmetic mean and the finite label, with n and x fixed in advance. | — |

## Inside-R312.Residual

[Open `papers/relay-2026-12-28b/Inside-R312/Residual.lean`](../papers/relay-2026-12-28b/Inside-R312/Residual.lean) · 153 lines · [Study](../papers/relay-2026-12-28b/Inside-R312/README.md) · [Compiler report](../papers/relay-2026-12-28b/Inside-R312/Residual-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Residual312.row_substitution`](../papers/relay-2026-12-28b/Inside-R312/Residual.lean#L22) | The two conservation equations identify the row before squaring. | — |
| [`Residual312.complete_square`](../papers/relay-2026-12-28b/Inside-R312/Residual.lean#L34) | The omitted term q need only cancel linearly after summation. | — |
| [`Residual312.row_cost`](../papers/relay-2026-12-28b/Inside-R312/Residual.lean#L42) | — | — |
| [`Residual312.split_square`](../papers/relay-2026-12-28b/Inside-R312/Residual.lean#L67) | A matched residual may drop any component whose weighted real pairing with the trace sums to zero. No pairing is required between distinct energies. | — |
| [`Residual312.exact_cost`](../papers/relay-2026-12-28b/Inside-R312/Residual.lean#L80) | — | — |
| [`Residual312.matched_cost`](../papers/relay-2026-12-28b/Inside-R312/Residual.lean#L88) | — | — |
| [`Residual312.sharp`](../papers/relay-2026-12-28b/Inside-R312/Residual.lean#L99) | Applies to either residual identity. Equality requires zero remainder in each measured row, irrespective of the splitting used. | — |
| [`Residual312.upper_bound`](../papers/relay-2026-12-28b/Inside-R312/Residual.lean#L116) | — | — |
| [`Residual312.matched_bound`](../papers/relay-2026-12-28b/Inside-R312/Residual.lean#L123) | — | — |
| [`Residual312.attained`](../papers/relay-2026-12-28b/Inside-R312/Residual.lean#L134) | A nonzero row attains both bounds. With E = k = 1, choose ρ = J = -1, p = T = 1 and σ = 3. This is an algebraic example, with no spectral model. | — |

## Inside-R313.Precision

[Open `papers/relay-2026-12-28b/Inside-R313/Precision.lean`](../papers/relay-2026-12-28b/Inside-R313/Precision.lean) · 193 lines · [Study](../papers/relay-2026-12-28b/Inside-R313/README.md) · [Compiler report](../papers/relay-2026-12-28b/Inside-R313/Precision-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Precision313.denominator`](../papers/relay-2026-12-28b/Inside-R313/Precision.lean#L21) | — | — |
| [`Precision313.pair_weights`](../papers/relay-2026-12-28b/Inside-R313/Precision.lean#L27) | — | — |
| [`Precision313.one_weight`](../papers/relay-2026-12-28b/Inside-R313/Precision.lean#L35) | — | — |
| [`Precision313.tail`](../papers/relay-2026-12-28b/Inside-R313/Precision.lean#L44) | — | — |
| [`Precision313.product_bound`](../papers/relay-2026-12-28b/Inside-R313/Precision.lean#L50) | — | — |
| [`Precision313.pair_error`](../papers/relay-2026-12-28b/Inside-R313/Precision.lean#L56) | — | — |
| [`Precision313.contrast`](../papers/relay-2026-12-28b/Inside-R313/Precision.lean#L66) | At fixed radius the largest coefficient occurs at opposite endpoints. The numerator and denominator cannot attain their separate extrema together. | — |
| [`Precision313.sharp_bound`](../papers/relay-2026-12-28b/Inside-R313/Precision.lean#L87) | A sharp uniform error estimate, valid even at k = 0. | — |
| [`Precision313.attained`](../papers/relay-2026-12-28b/Inside-R313/Precision.lean#L99) | — | — |
| [`Precision313.uniform_bound`](../papers/relay-2026-12-28b/Inside-R313/Precision.lean#L110) | — | — |
| [`Precision313.even_range`](../papers/relay-2026-12-28b/Inside-R313/Precision.lean#L120) | An even number of geometric terms keeps the polynomial in the probability interval without any clipping. | — |
| [`Precision313.first_overshoots`](../papers/relay-2026-12-28b/Inside-R313/Precision.lean#L141) | A truncation with an odd number of terms can leave that interval. | — |
| [`Precision313.one_error`](../papers/relay-2026-12-28b/Inside-R313/Precision.lean#L146) | — | — |
| [`Precision313.one_bound`](../papers/relay-2026-12-28b/Inside-R313/Precision.lean#L152) | — | — |

## Inside-R313.Query

[Open `papers/relay-2026-12-28b/Inside-R313/Query.lean`](../papers/relay-2026-12-28b/Inside-R313/Query.lean) · 118 lines · [Study](../papers/relay-2026-12-28b/Inside-R313/README.md) · [Compiler report](../papers/relay-2026-12-28b/Inside-R313/Query-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Query313.pivot`](../papers/relay-2026-12-28b/Inside-R313/Query.lean#L13) | Removing a row x and a query y leaves a pure row factor and a pure column factor multiplying the original response. | — |
| [`Query313.kernel_zero`](../papers/relay-2026-12-28b/Inside-R313/Query.lean#L25) | The two lists may be chosen independently. Each must consist of distinct positive numbers. No order relation between the lists is assumed. | — |
| [`Query313.all_queries`](../papers/relay-2026-12-28b/Inside-R313/Query.lean#L67) | Vanishing at all positive queries can be tested at the row weights. | — |
| [`Query313.independent_rows`](../papers/relay-2026-12-28b/Inside-R313/Query.lean#L78) | — | — |
| [`Query313.full_rank`](../papers/relay-2026-12-28b/Inside-R313/Query.lean#L91) | — | — |
| [`Query313.shared_rank`](../papers/relay-2026-12-28b/Inside-R313/Query.lean#L97) | — | — |
| [`Query313.factor_size`](../papers/relay-2026-12-28b/Inside-R313/Query.lean#L102) | Any real linear factorization must carry at least the full row rank. | — |

## Inside-R314.Locality

[Open `papers/relay-2026-12-28b/Inside-R314/Locality.lean`](../papers/relay-2026-12-28b/Inside-R314/Locality.lean) · 179 lines · [Study](../papers/relay-2026-12-28b/Inside-R314/README.md) · [Compiler report](../papers/relay-2026-12-28b/Inside-R314/Locality-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Locality314.balance`](../papers/relay-2026-12-28b/Inside-R314/Locality.lean#L19) | Common transition terms cancel between the two probes. | — |
| [`Locality314.forced_response`](../papers/relay-2026-12-28b/Inside-R314/Locality.lean#L24) | — | — |
| [`Locality314.silent`](../papers/relay-2026-12-28b/Inside-R314/Locality.lean#L36) | — | — |
| [`Locality314.signed_error`](../papers/relay-2026-12-28b/Inside-R314/Locality.lean#L41) | Retaining the sign of the measured defect gives a tighter certificate. | — |
| [`Locality314.robust`](../papers/relay-2026-12-28b/Inside-R314/Locality.lean#L50) | — | — |
| [`Locality314.feasible`](../papers/relay-2026-12-28b/Inside-R314/Locality.lean#L61) | The minimum possible common tolerance for a given signed defect is exactly \|2B+δ\|/8, including for either sign of the comparison coefficient. | — |
| [`Locality314.unique_optimizer`](../papers/relay-2026-12-28b/Inside-R314/Locality.lean#L82) | At that minimum every entry is forced, even when the signed defect is nonzero. | — |
| [`Locality314.quarter`](../papers/relay-2026-12-28b/Inside-R314/Locality.lean#L100) | Explicit zero-defect optimizer, with X = -Y = B/4. | — |
| [`Locality314.sharp_zero`](../papers/relay-2026-12-28b/Inside-R314/Locality.lean#L112) | The linear bound on B is attained by the displayed optimizer. | — |
| [`Locality314.single_axis`](../papers/relay-2026-12-28b/Inside-R314/Locality.lean#L129) | — | — |
| [`Locality314.isotropic_total`](../papers/relay-2026-12-28b/Inside-R314/Locality.lean#L132) | — | — |
| [`Locality314.cell_balance`](../papers/relay-2026-12-28b/Inside-R314/Locality.lean#L139) | The isotropic three-orientation contact sum for either probe gives the required one-third law before the common transitions are added. | — |
| [`Locality314.axial_entries`](../papers/relay-2026-12-28b/Inside-R314/Locality.lean#L150) | — | — |
| [`Locality314.axial_defect`](../papers/relay-2026-12-28b/Inside-R314/Locality.lean#L155) | — | — |

## Inside-R314.Rods

[Open `papers/relay-2026-12-28b/Inside-R314/Rods.lean`](../papers/relay-2026-12-28b/Inside-R314/Rods.lean) · 157 lines · [Study](../papers/relay-2026-12-28b/Inside-R314/README.md) · [Compiler report](../papers/relay-2026-12-28b/Inside-R314/Rods-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Rods314.reduction`](../papers/relay-2026-12-28b/Inside-R314/Rods.lean#L16) | — | — |
| [`Rods314.obstruction`](../papers/relay-2026-12-28b/Inside-R314/Rods.lean#L22) | — | — |
| [`Rods314.point_split`](../papers/relay-2026-12-28b/Inside-R314/Rods.lean#L29) | The pointwise decomposition of the two nonnegative contributions. | — |
| [`Rods314.point_nonnegative`](../papers/relay-2026-12-28b/Inside-R314/Rods.lean#L35) | — | — |
| [`Rods314.point_positive`](../papers/relay-2026-12-28b/Inside-R314/Rods.lean#L39) | — | — |
| [`Rods314.moment_difference`](../papers/relay-2026-12-28b/Inside-R314/Rods.lean#L43) | — | — |
| [`Rods314.polar_quadratic`](../papers/relay-2026-12-28b/Inside-R314/Rods.lean#L53) | — | — |
| [`Rods314.polar_separate`](../papers/relay-2026-12-28b/Inside-R314/Rods.lean#L59) | Even arbitrary separate corrections cancel in the mixed response. | — |
| [`Rods314.diagonal_correction`](../papers/relay-2026-12-28b/Inside-R314/Rods.lean#L64) | — | — |
| [`Rods314.average_difference`](../papers/relay-2026-12-28b/Inside-R314/Rods.lean#L73) | Reduce the first moment identity using the assumed dispersion and the mean of r/u. The exceptional zero mode may have measure zero. | — |
| [`Rods314.average_lower`](../papers/relay-2026-12-28b/Inside-R314/Rods.lean#L85) | A positive lower bound using only an energy ceiling and one moment. | — |
| [`Rods314.average_second_nonnegative`](../papers/relay-2026-12-28b/Inside-R314/Rods.lean#L98) | — | — |
| [`Rods314.quantitative`](../papers/relay-2026-12-28b/Inside-R314/Rods.lean#L106) | — | — |
| [`Rods314.integrated_lower`](../papers/relay-2026-12-28b/Inside-R314/Rods.lean#L120) | Combine the comparisons with the assumed shear moment identity. The input hM is where the integration-by-parts argument is needed. | — |

## Inside-R315.Gate

[Open `papers/relay-2026-12-28b/Inside-R315/Gate.lean`](../papers/relay-2026-12-28b/Inside-R315/Gate.lean) · 110 lines · [Study](../papers/relay-2026-12-28b/Inside-R315/README.md) · [Compiler report](../papers/relay-2026-12-28b/Inside-R315/Gate-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Gate315.chain`](../papers/relay-2026-12-28b/Inside-R315/Gate.lean#L11) | — | — |
| [`Gate315.diameter`](../papers/relay-2026-12-28b/Inside-R315/Gate.lean#L22) | — | — |
| [`Gate315.finite_diameter`](../papers/relay-2026-12-28b/Inside-R315/Gate.lean#L29) | Finite version. The first and last labels may coincide for n = 0. | — |
| [`Gate315.radius_lower`](../papers/relay-2026-12-28b/Inside-R315/Gate.lean#L47) | — | — |
| [`Gate315.alpha_upper`](../papers/relay-2026-12-28b/Inside-R315/Gate.lean#L55) | — | — |
| [`Gate315.minimum_gaps`](../papers/relay-2026-12-28b/Inside-R315/Gate.lean#L60) | With the specified outward rounding, 144 gaps are insufficient. | — |
| [`Gate315.minimum_points`](../papers/relay-2026-12-28b/Inside-R315/Gate.lean#L70) | The point count includes both ends of the chain. | — |
| [`Gate315.log_upper`](../papers/relay-2026-12-28b/Inside-R315/Gate.lean#L78) | A six-term lower estimate of the exponential certifies the log bound. | — |
| [`Gate315.step_error`](../papers/relay-2026-12-28b/Inside-R315/Gate.lean#L83) | — | — |
| [`Gate315.sufficient_spacing`](../papers/relay-2026-12-28b/Inside-R315/Gate.lean#L87) | — | — |
| [`Gate315.path_ceiling`](../papers/relay-2026-12-28b/Inside-R315/Gate.lean#L91) | — | — |

## Inside-R315.Trine

[Open `papers/relay-2026-12-28b/Inside-R315/Trine.lean`](../papers/relay-2026-12-28b/Inside-R315/Trine.lean) · 145 lines · [Study](../papers/relay-2026-12-28b/Inside-R315/README.md) · [Compiler report](../papers/relay-2026-12-28b/Inside-R315/Trine-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Trine315.balanced`](../papers/relay-2026-12-28b/Inside-R315/Trine.lean#L14) | Scalar support of three balanced readings. The endpoint is attained for example at (1, -1, 0). | — |
| [`Trine315.score`](../papers/relay-2026-12-28b/Inside-R315/Trine.lean#L28) | — | — |
| [`Trine315.projected`](../papers/relay-2026-12-28b/Inside-R315/Trine.lean#L35) | A real two-direction quadratic bound supplies both diagonal caps and the determinant test. This includes the singular case x = 4. | — |
| [`Trine315.trace_cap_iff`](../papers/relay-2026-12-28b/Inside-R315/Trine.lean#L52) | The larger eigenvalue of the real two-by-two Gram matrix is at most four exactly when the remaining determinant is nonnegative, given the two diagonal caps. | — |
| [`Trine315.trace_cap`](../papers/relay-2026-12-28b/Inside-R315/Trine.lean#L61) | — | — |
| [`Trine315.projection_to_trace`](../papers/relay-2026-12-28b/Inside-R315/Trine.lean#L66) | — | — |
| [`Trine315.expand_pass`](../papers/relay-2026-12-28b/Inside-R315/Trine.lean#L77) | — | — |
| [`Trine315.false_pass`](../papers/relay-2026-12-28b/Inside-R315/Trine.lean#L85) | — | — |
| [`Trine315.missed_pass`](../papers/relay-2026-12-28b/Inside-R315/Trine.lean#L89) | — | — |
| [`Trine315.tail_derivative`](../papers/relay-2026-12-28b/Inside-R315/Trine.lean#L94) | The endpoint calculations control whole intervals of binomial parameters. | — |
| [`Trine315.tail_mono`](../papers/relay-2026-12-28b/Inside-R315/Trine.lean#L108) | — | — |
| [`Trine315.false_pass_range`](../papers/relay-2026-12-28b/Inside-R315/Trine.lean#L117) | — | — |
| [`Trine315.missed_pass_range`](../papers/relay-2026-12-28b/Inside-R315/Trine.lean#L121) | — | — |

## Inside-R316.Ledger

[Open `papers/relay-2026-12-28b/Inside-R316/Ledger.lean`](../papers/relay-2026-12-28b/Inside-R316/Ledger.lean) · 169 lines · [Study](../papers/relay-2026-12-28b/Inside-R316/README.md) · [Compiler report](../papers/relay-2026-12-28b/Inside-R316/Ledger-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Ledger316.cancel`](../papers/relay-2026-12-28b/Inside-R316/Ledger.lean#L16) | — | — |
| [`Ledger316.symmetric_floor`](../papers/relay-2026-12-28b/Inside-R316/Ledger.lean#L20) | — | — |
| [`Ledger316.cyclic`](../papers/relay-2026-12-28b/Inside-R316/Ledger.lean#L26) | — | — |
| [`Ledger316.uncertainty`](../papers/relay-2026-12-28b/Inside-R316/Ledger.lean#L31) | — | — |
| [`Ledger316.two_speeds`](../papers/relay-2026-12-28b/Inside-R316/Ledger.lean#L36) | — | — |
| [`Ledger316.balanced`](../papers/relay-2026-12-28b/Inside-R316/Ledger.lean#L41) | — | — |
| [`Ledger316.offset`](../papers/relay-2026-12-28b/Inside-R316/Ledger.lean#L50) | — | — |
| [`Ledger316.independent_offsets`](../papers/relay-2026-12-28b/Inside-R316/Ledger.lean#L60) | — | — |
| [`Ledger316.squares`](../papers/relay-2026-12-28b/Inside-R316/Ledger.lean#L76) | — | — |
| [`Ledger316.tilt_floor`](../papers/relay-2026-12-28b/Inside-R316/Ledger.lean#L83) | — | — |
| [`Ledger316.stagger`](../papers/relay-2026-12-28b/Inside-R316/Ledger.lean#L91) | — | — |
| [`Ledger316.attained`](../papers/relay-2026-12-28b/Inside-R316/Ledger.lean#L99) | — | — |
| [`Ledger316.strict_floor`](../papers/relay-2026-12-28b/Inside-R316/Ledger.lean#L107) | — | — |
| [`Ledger316.angular_spread`](../papers/relay-2026-12-28b/Inside-R316/Ledger.lean#L113) | — | — |
| [`Ledger316.signed_rule`](../papers/relay-2026-12-28b/Inside-R316/Ledger.lean#L117) | — | — |
| [`Ledger316.time_cost`](../papers/relay-2026-12-28b/Inside-R316/Ledger.lean#L122) | Unit time suffices for a normalized derivative only when its negative mass vanishes. | — |
| [`Ledger316.radius_cost`](../papers/relay-2026-12-28b/Inside-R316/Ledger.lean#L129) | — | — |
| [`Ledger316.shortest_clock`](../papers/relay-2026-12-28b/Inside-R316/Ledger.lean#L134) | — | — |
| [`Ledger316.four_channels`](../papers/relay-2026-12-28b/Inside-R316/Ledger.lean#L137) | — | — |
| [`Ledger316.combined_time`](../papers/relay-2026-12-28b/Inside-R316/Ledger.lean#L142) | — | — |

## Inside-R317.Coupled

[Open `papers/relay-2026-12-28b/Inside-R317/Coupled.lean`](../papers/relay-2026-12-28b/Inside-R317/Coupled.lean) · 153 lines · [Study](../papers/relay-2026-12-28b/Inside-R317/README.md) · [Compiler report](../papers/relay-2026-12-28b/Inside-R317/Coupled-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Coupled317.determinant`](../papers/relay-2026-12-28b/Inside-R317/Coupled.lean#L16) | — | — |
| [`Coupled317.traced`](../papers/relay-2026-12-28b/Inside-R317/Coupled.lean#L21) | — | — |
| [`Coupled317.complement_pos`](../papers/relay-2026-12-28b/Inside-R317/Coupled.lean#L26) | — | — |
| [`Coupled317.effective`](../papers/relay-2026-12-28b/Inside-R317/Coupled.lean#L32) | — | — |
| [`Coupled317.contrast_from_rates`](../papers/relay-2026-12-28b/Inside-R317/Coupled.lean#L44) | — | — |
| [`Coupled317.relaxed`](../papers/relay-2026-12-28b/Inside-R317/Coupled.lean#L49) | — | — |
| [`Coupled317.susceptibility`](../papers/relay-2026-12-28b/Inside-R317/Coupled.lean#L54) | — | — |
| [`Coupled317.kernel_bounds`](../papers/relay-2026-12-28b/Inside-R317/Coupled.lean#L63) | — | — |
| [`Coupled317.kernel_increases`](../papers/relay-2026-12-28b/Inside-R317/Coupled.lean#L75) | — | — |
| [`Coupled317.aggregate`](../papers/relay-2026-12-28b/Inside-R317/Coupled.lean#L82) | — | — |
| [`Coupled317.sign`](../papers/relay-2026-12-28b/Inside-R317/Coupled.lean#L89) | — | — |
| [`Coupled317.no_fit`](../papers/relay-2026-12-28b/Inside-R317/Coupled.lean#L92) | — | — |
| [`Coupled317.longitudinal_price`](../papers/relay-2026-12-28b/Inside-R317/Coupled.lean#L95) | — | — |
| [`Coupled317.denominators`](../papers/relay-2026-12-28b/Inside-R317/Coupled.lean#L98) | — | — |
| [`Coupled317.rank_one`](../papers/relay-2026-12-28b/Inside-R317/Coupled.lean#L106) | — | — |
| [`Coupled317.cancellation`](../papers/relay-2026-12-28b/Inside-R317/Coupled.lean#L109) | — | — |
| [`Coupled317.over_one`](../papers/relay-2026-12-28b/Inside-R317/Coupled.lean#L114) | — | — |
| [`Coupled317.fixed_difference`](../papers/relay-2026-12-28b/Inside-R317/Coupled.lean#L119) | — | — |
| [`Coupled317.lapse_ratio`](../papers/relay-2026-12-28b/Inside-R317/Coupled.lean#L122) | — | — |
| [`Coupled317.rate_from_split`](../papers/relay-2026-12-28b/Inside-R317/Coupled.lean#L125) | — | — |

## Inside-R318.Amplitude

[Open `papers/relay-2026-12-28b/Inside-R318/Amplitude.lean`](../papers/relay-2026-12-28b/Inside-R318/Amplitude.lean) · 108 lines · [Study](../papers/relay-2026-12-28b/Inside-R318/README.md) · [Compiler report](../papers/relay-2026-12-28b/Inside-R318/Amplitude-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Amplitude318.shell`](../papers/relay-2026-12-28b/Inside-R318/Amplitude.lean#L13) | — | — |
| [`Amplitude318.hard_pin`](../papers/relay-2026-12-28b/Inside-R318/Amplitude.lean#L16) | — | — |
| [`Amplitude318.two_or_more`](../papers/relay-2026-12-28b/Inside-R318/Amplitude.lean#L21) | — | — |
| [`Amplitude318.box_cost`](../papers/relay-2026-12-28b/Inside-R318/Amplitude.lean#L27) | — | — |
| [`Amplitude318.partition`](../papers/relay-2026-12-28b/Inside-R318/Amplitude.lean#L36) | — | — |
| [`Amplitude318.density`](../papers/relay-2026-12-28b/Inside-R318/Amplitude.lean#L42) | — | — |
| [`Amplitude318.low_density`](../papers/relay-2026-12-28b/Inside-R318/Amplitude.lean#L48) | — | — |
| [`Amplitude318.fourth_gap`](../papers/relay-2026-12-28b/Inside-R318/Amplitude.lean#L53) | — | — |
| [`Amplitude318.quartic_bound`](../papers/relay-2026-12-28b/Inside-R318/Amplitude.lean#L57) | — | — |
| [`Amplitude318.total_gain`](../papers/relay-2026-12-28b/Inside-R318/Amplitude.lean#L63) | — | — |
| [`Amplitude318.reciprocal`](../papers/relay-2026-12-28b/Inside-R318/Amplitude.lean#L67) | — | — |
| [`Amplitude318.trial_constant`](../papers/relay-2026-12-28b/Inside-R318/Amplitude.lean#L73) | — | — |
| [`Amplitude318.scaled_ratio`](../papers/relay-2026-12-28b/Inside-R318/Amplitude.lean#L80) | — | — |
| [`Amplitude318.crossover`](../papers/relay-2026-12-28b/Inside-R318/Amplitude.lean#L85) | — | — |

## Inside-R318.Deadline

[Open `papers/relay-2026-12-28b/Inside-R318/Deadline.lean`](../papers/relay-2026-12-28b/Inside-R318/Deadline.lean) · 112 lines · [Study](../papers/relay-2026-12-28b/Inside-R318/README.md) · [Compiler report](../papers/relay-2026-12-28b/Inside-R318/Deadline-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Deadline318.static_excess`](../papers/relay-2026-12-28b/Inside-R318/Deadline.lean#L15) | — | — |
| [`Deadline318.high`](../papers/relay-2026-12-28b/Inside-R318/Deadline.lean#L18) | — | — |
| [`Deadline318.domination`](../papers/relay-2026-12-28b/Inside-R318/Deadline.lean#L27) | — | — |
| [`Deadline318.phase`](../papers/relay-2026-12-28b/Inside-R318/Deadline.lean#L40) | — | — |
| [`Deadline318.second_difference`](../papers/relay-2026-12-28b/Inside-R318/Deadline.lean#L46) | — | — |
| [`Deadline318.shell_count`](../papers/relay-2026-12-28b/Inside-R318/Deadline.lean#L49) | — | — |
| [`Deadline318.average`](../papers/relay-2026-12-28b/Inside-R318/Deadline.lean#L53) | — | — |
| [`Deadline318.rate`](../papers/relay-2026-12-28b/Inside-R318/Deadline.lean#L56) | — | — |
| [`Deadline318.band_bound`](../papers/relay-2026-12-28b/Inside-R318/Deadline.lean#L61) | — | — |
| [`Deadline318.step_bound`](../papers/relay-2026-12-28b/Inside-R318/Deadline.lean#L75) | — | — |
| [`Deadline318.remaining`](../papers/relay-2026-12-28b/Inside-R318/Deadline.lean#L82) | — | — |
| [`Deadline318.ramp_cost`](../papers/relay-2026-12-28b/Inside-R318/Deadline.lean#L85) | — | — |
| [`Deadline318.weight_limit`](../papers/relay-2026-12-28b/Inside-R318/Deadline.lean#L91) | — | — |

## Inside-R319.Parity

[Open `papers/relay-2026-12-28b/Inside-R319/Parity.lean`](../papers/relay-2026-12-28b/Inside-R319/Parity.lean) · 109 lines · [Study](../papers/relay-2026-12-28b/Inside-R319/README.md) · [Compiler report](../papers/relay-2026-12-28b/Inside-R319/Parity-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Parity319.finite_orbit`](../papers/relay-2026-12-28b/Inside-R319/Parity.lean#L16) | If two readers agree on the first d iterates, they agree on all of them. | — |
| [`Parity319.lift_power`](../papers/relay-2026-12-28b/Inside-R319/Parity.lean#L34) | — | — |
| [`Parity319.lift_polynomial`](../papers/relay-2026-12-28b/Inside-R319/Parity.lean#L42) | — | — |
| [`Parity319.transfer_null`](../papers/relay-2026-12-28b/Inside-R319/Parity.lean#L50) | — | — |
| [`Parity319.coprime_zero`](../papers/relay-2026-12-28b/Inside-R319/Parity.lean#L59) | — | — |
| [`Parity319.detector_order`](../papers/relay-2026-12-28b/Inside-R319/Parity.lean#L68) | With coprime annihilators, one lift identity fails before the dimension is exhausted. | — |
| [`Parity319.crossed_floor`](../papers/relay-2026-12-28b/Inside-R319/Parity.lean#L81) | — | — |
| [`Parity319.four_floor`](../papers/relay-2026-12-28b/Inside-R319/Parity.lean#L84) | — | — |
| [`Parity319.trace_floor`](../papers/relay-2026-12-28b/Inside-R319/Parity.lean#L87) | — | — |
| [`Parity319.radius`](../papers/relay-2026-12-28b/Inside-R319/Parity.lean#L93) | — | — |

## Inside-R320.Slice

[Open `papers/relay-2026-12-28b/Inside-R320/Slice.lean`](../papers/relay-2026-12-28b/Inside-R320/Slice.lean) · 324 lines · [Study](../papers/relay-2026-12-28b/Inside-R320/README.md) · [Compiler report](../papers/relay-2026-12-28b/Inside-R320/Slice-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Slice320.complete_square`](../papers/relay-2026-12-28b/Inside-R320/Slice.lean#L26) | — | — |
| [`Slice320.remainder_nonneg`](../papers/relay-2026-12-28b/Inside-R320/Slice.lean#L35) | — | — |
| [`Slice320.split_cost`](../papers/relay-2026-12-28b/Inside-R320/Slice.lean#L40) | — | — |
| [`Slice320.cost_nonneg`](../papers/relay-2026-12-28b/Inside-R320/Slice.lean#L54) | — | — |
| [`Slice320.extract`](../papers/relay-2026-12-28b/Inside-R320/Slice.lean#L61) | — | — |
| [`Slice320.single_component`](../papers/relay-2026-12-28b/Inside-R320/Slice.lean#L85) | — | — |
| [`Slice320.retain`](../papers/relay-2026-12-28b/Inside-R320/Slice.lean#L94) | — | — |
| [`Slice320.weighted`](../papers/relay-2026-12-28b/Inside-R320/Slice.lean#L100) | — | — |
| [`Slice320.disjoint_test`](../papers/relay-2026-12-28b/Inside-R320/Slice.lean#L112) | Two disjoint label alphabets with the same compressed first moment cannot both have zero finite-contrast cost for a nonzero detector. | — |
| [`Slice320.cost_response`](../papers/relay-2026-12-28b/Inside-R320/Slice.lean#L150) | — | — |
| [`Slice320.response_separation`](../papers/relay-2026-12-28b/Inside-R320/Slice.lean#L159) | — | — |
| [`Slice320.residual_expand`](../papers/relay-2026-12-28b/Inside-R320/Slice.lean#L181) | — | — |
| [`Slice320.residual_positive`](../papers/relay-2026-12-28b/Inside-R320/Slice.lean#L189) | — | — |
| [`Slice320.loss_squares`](../papers/relay-2026-12-28b/Inside-R320/Slice.lean#L192) | — | — |
| [`Slice320.calibrated_loss`](../papers/relay-2026-12-28b/Inside-R320/Slice.lean#L203) | — | — |
| [`Slice320.loss_nonneg`](../papers/relay-2026-12-28b/Inside-R320/Slice.lean#L213) | — | — |
| [`Slice320.zero_loss`](../papers/relay-2026-12-28b/Inside-R320/Slice.lean#L220) | — | — |
| [`Slice320.orthogonal_readable`](../papers/relay-2026-12-28b/Inside-R320/Slice.lean#L237) | — | — |
| [`Slice320.encode_slice`](../papers/relay-2026-12-28b/Inside-R320/Slice.lean#L253) | — | — |
| [`Slice320.two_profiles`](../papers/relay-2026-12-28b/Inside-R320/Slice.lean#L278) | Observable summed compliance deficit for two independent positive profiles with readable columns, each column calibrated to have mean one. | — |

## Inside-R321.Rays

[Open `papers/relay-2026-12-28b/Inside-R321/Rays.lean`](../papers/relay-2026-12-28b/Inside-R321/Rays.lean) · 143 lines · [Study](../papers/relay-2026-12-28b/Inside-R321/README.md) · [Compiler report](../papers/relay-2026-12-28b/Inside-R321/Rays-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Rays321.recover_cross`](../papers/relay-2026-12-28b/Inside-R321/Rays.lean#L26) | — | — |
| [`Rays321.pair_wedge`](../papers/relay-2026-12-28b/Inside-R321/Rays.lean#L30) | — | — |
| [`Rays321.left_blend`](../papers/relay-2026-12-28b/Inside-R321/Rays.lean#L37) | — | — |
| [`Rays321.right_blend`](../papers/relay-2026-12-28b/Inside-R321/Rays.lean#L42) | — | — |
| [`Rays321.four_readings`](../papers/relay-2026-12-28b/Inside-R321/Rays.lean#L47) | — | — |
| [`Rays321.common_frame`](../papers/relay-2026-12-28b/Inside-R321/Rays.lean#L54) | — | — |
| [`Rays321.discrepancy`](../papers/relay-2026-12-28b/Inside-R321/Rays.lean#L60) | — | — |
| [`Rays321.raw_gap`](../papers/relay-2026-12-28b/Inside-R321/Rays.lean#L68) | — | — |
| [`Rays321.separated_intervals`](../papers/relay-2026-12-28b/Inside-R321/Rays.lean#L77) | — | — |
| [`Rays321.three_four_check`](../papers/relay-2026-12-28b/Inside-R321/Rays.lean#L86) | — | — |
| [`Rays321.signed_tests`](../papers/relay-2026-12-28b/Inside-R321/Rays.lean#L93) | Even the freedom to choose an unobserved sign at each sample does not allow all these tests to pass. | — |

## Inside-R322.Hidden

[Open `papers/relay-2026-12-28b/Inside-R322/Hidden.lean`](../papers/relay-2026-12-28b/Inside-R322/Hidden.lean) · 163 lines · [Study](../papers/relay-2026-12-28b/Inside-R322/README.md) · [Compiler report](../papers/relay-2026-12-28b/Inside-R322/Hidden-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Hidden322.count`](../papers/relay-2026-12-28b/Inside-R322/Hidden.lean#L12) | — | — |
| [`Hidden322.surplus`](../papers/relay-2026-12-28b/Inside-R322/Hidden.lean#L15) | — | — |
| [`Hidden322.corner`](../papers/relay-2026-12-28b/Inside-R322/Hidden.lean#L18) | — | — |
| [`Hidden322.flat_squeeze`](../papers/relay-2026-12-28b/Inside-R322/Hidden.lean#L20) | — | — |
| [`Hidden322.coupling`](../papers/relay-2026-12-28b/Inside-R322/Hidden.lean#L25) | — | — |
| [`Hidden322.roots`](../papers/relay-2026-12-28b/Inside-R322/Hidden.lean#L30) | — | — |
| [`Hidden322.opposite`](../papers/relay-2026-12-28b/Inside-R322/Hidden.lean#L33) | — | — |
| [`Hidden322.population`](../papers/relay-2026-12-28b/Inside-R322/Hidden.lean#L37) | — | — |
| [`Hidden322.phase_alias`](../papers/relay-2026-12-28b/Inside-R322/Hidden.lean#L42) | — | — |
| [`Hidden322.both_shifts`](../papers/relay-2026-12-28b/Inside-R322/Hidden.lean#L47) | — | — |
| [`Hidden322.overlap_bound`](../papers/relay-2026-12-28b/Inside-R322/Hidden.lean#L62) | — | — |
| [`Hidden322.same_phase`](../papers/relay-2026-12-28b/Inside-R322/Hidden.lean#L71) | — | — |
| [`Hidden322.same_protocol`](../papers/relay-2026-12-28b/Inside-R322/Hidden.lean#L80) | — | — |
| [`Hidden322.no_wrap`](../papers/relay-2026-12-28b/Inside-R322/Hidden.lean#L89) | — | — |
| [`Hidden322.hidden_between`](../papers/relay-2026-12-28b/Inside-R322/Hidden.lean#L99) | — | — |
| [`Hidden322.coherent_probability`](../papers/relay-2026-12-28b/Inside-R322/Hidden.lean#L105) | — | — |
| [`Hidden322.coherent_cancel`](../papers/relay-2026-12-28b/Inside-R322/Hidden.lean#L112) | — | — |
| [`Hidden322.half_overlap`](../papers/relay-2026-12-28b/Inside-R322/Hidden.lean#L119) | — | — |
| [`Hidden322.retuned`](../papers/relay-2026-12-28b/Inside-R322/Hidden.lean#L128) | — | — |
| [`Hidden322.control_amplitude`](../papers/relay-2026-12-28b/Inside-R322/Hidden.lean#L133) | — | — |

## Inside-R323.Record

[Open `papers/relay-2026-12-28b/Inside-R323/Record.lean`](../papers/relay-2026-12-28b/Inside-R323/Record.lean) · 110 lines · [Study](../papers/relay-2026-12-28b/Inside-R323/README.md) · [Compiler report](../papers/relay-2026-12-28b/Inside-R323/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record323.index_sum`](../papers/relay-2026-12-28b/Inside-R323/Record.lean#L16) | — | — |
| [`Record323.square_sum`](../papers/relay-2026-12-28b/Inside-R323/Record.lean#L24) | — | — |
| [`Record323.scatter_shift`](../papers/relay-2026-12-28b/Inside-R323/Record.lean#L32) | — | — |
| [`Record323.forced_residue`](../papers/relay-2026-12-28b/Inside-R323/Record.lean#L52) | — | — |
| [`Record323.spare_state`](../papers/relay-2026-12-28b/Inside-R323/Record.lean#L60) | — | — |
| [`Record323.tangent_variance`](../papers/relay-2026-12-28b/Inside-R323/Record.lean#L78) | — | — |
| [`Record323.tangent_interference`](../papers/relay-2026-12-28b/Inside-R323/Record.lean#L85) | — | — |
| [`Record323.silent_edge`](../papers/relay-2026-12-28b/Inside-R323/Record.lean#L91) | — | — |

## Inside-R323.Switch

[Open `papers/relay-2026-12-28b/Inside-R323/Switch.lean`](../papers/relay-2026-12-28b/Inside-R323/Switch.lean) · 153 lines · [Study](../papers/relay-2026-12-28b/Inside-R323/README.md) · [Compiler report](../papers/relay-2026-12-28b/Inside-R323/Switch-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Switch323.step_one`](../papers/relay-2026-12-28b/Inside-R323/Switch.lean#L29) | — | — |
| [`Switch323.step_two`](../papers/relay-2026-12-28b/Inside-R323/Switch.lean#L32) | — | — |
| [`Switch323.step_three`](../papers/relay-2026-12-28b/Inside-R323/Switch.lean#L37) | — | — |
| [`Switch323.first_diagonal`](../papers/relay-2026-12-28b/Inside-R323/Switch.lean#L42) | — | — |
| [`Switch323.matching_three`](../papers/relay-2026-12-28b/Inside-R323/Switch.lean#L46) | — | — |
| [`Switch323.matching_four`](../papers/relay-2026-12-28b/Inside-R323/Switch.lean#L51) | — | — |
| [`Switch323.frozen`](../papers/relay-2026-12-28b/Inside-R323/Switch.lean#L56) | — | — |
| [`Switch323.energy`](../papers/relay-2026-12-28b/Inside-R323/Switch.lean#L62) | — | — |
| [`Switch323.trace_swap`](../papers/relay-2026-12-28b/Inside-R323/Switch.lean#L66) | — | — |
| [`Switch323.double_zero`](../papers/relay-2026-12-28b/Inside-R323/Switch.lean#L71) | — | — |
| [`Switch323.tested_limit`](../papers/relay-2026-12-28b/Inside-R323/Switch.lean#L81) | — | — |
| [`Switch323.block_balance`](../papers/relay-2026-12-28b/Inside-R323/Switch.lean#L93) | — | — |
| [`Switch323.measured_uniqueness`](../papers/relay-2026-12-28b/Inside-R323/Switch.lean#L99) | — | — |
| [`Switch323.stability`](../papers/relay-2026-12-28b/Inside-R323/Switch.lean#L104) | — | — |
| [`Switch323.extract_second`](../papers/relay-2026-12-28b/Inside-R323/Switch.lean#L109) | — | — |
| [`Switch323.two_times`](../papers/relay-2026-12-28b/Inside-R323/Switch.lean#L116) | — | — |
| [`Switch323.rank_cost`](../papers/relay-2026-12-28b/Inside-R323/Switch.lean#L122) | — | — |
| [`Switch323.aligned`](../papers/relay-2026-12-28b/Inside-R323/Switch.lean#L127) | — | — |

## Inside-R324.Cut

[Open `papers/relay-2026-12-28b/Inside-R324/Cut.lean`](../papers/relay-2026-12-28b/Inside-R324/Cut.lean) · 292 lines · [Study](../papers/relay-2026-12-28b/Inside-R324/README.md) · [Compiler report](../papers/relay-2026-12-28b/Inside-R324/Cut-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Cut324.discrepancy`](../papers/relay-2026-12-28b/Inside-R324/Cut.lean#L19) | — | — |
| [`Cut324.product_bound`](../papers/relay-2026-12-28b/Inside-R324/Cut.lean#L27) | — | — |
| [`Cut324.flat`](../papers/relay-2026-12-28b/Inside-R324/Cut.lean#L35) | — | — |
| [`Cut324.integer_weight`](../papers/relay-2026-12-28b/Inside-R324/Cut.lean#L47) | — | — |
| [`Cut324.purity`](../papers/relay-2026-12-28b/Inside-R324/Cut.lean#L62) | — | — |
| [`Cut324.small`](../papers/relay-2026-12-28b/Inside-R324/Cut.lean#L70) | — | — |
| [`Cut324.large`](../papers/relay-2026-12-28b/Inside-R324/Cut.lean#L75) | — | — |
| [`Cut324.variance_bound`](../papers/relay-2026-12-28b/Inside-R324/Cut.lean#L92) | — | — |
| [`Cut324.near_integer`](../papers/relay-2026-12-28b/Inside-R324/Cut.lean#L105) | — | — |
| [`Cut324.swap_floor`](../papers/relay-2026-12-28b/Inside-R324/Cut.lean#L140) | — | — |
| [`Cut324.repeated`](../papers/relay-2026-12-28b/Inside-R324/Cut.lean#L146) | — | — |
| [`Cut324.recover_shift`](../papers/relay-2026-12-28b/Inside-R324/Cut.lean#L148) | — | — |
| [`Cut324.integral_root`](../papers/relay-2026-12-28b/Inside-R324/Cut.lean#L153) | — | — |
| [`Cut324.all_splits`](../papers/relay-2026-12-28b/Inside-R324/Cut.lean#L161) | — | — |
| [`Cut324.close_root`](../papers/relay-2026-12-28b/Inside-R324/Cut.lean#L173) | — | — |
| [`Cut324.square_excess`](../papers/relay-2026-12-28b/Inside-R324/Cut.lean#L180) | — | — |
| [`Cut324.difference`](../papers/relay-2026-12-28b/Inside-R324/Cut.lean#L183) | — | — |
| [`Cut324.shared_fit`](../papers/relay-2026-12-28b/Inside-R324/Cut.lean#L189) | — | — |
| [`Cut324.identity_coeff`](../papers/relay-2026-12-28b/Inside-R324/Cut.lean#L201) | — | — |
| [`Cut324.integer_room`](../papers/relay-2026-12-28b/Inside-R324/Cut.lean#L206) | — | — |
| [`Cut324.two_copies`](../papers/relay-2026-12-28b/Inside-R324/Cut.lean#L210) | — | — |
| [`Cut324.power_count`](../papers/relay-2026-12-28b/Inside-R324/Cut.lean#L214) | — | — |
| [`Cut324.divisible_return`](../papers/relay-2026-12-28b/Inside-R324/Cut.lean#L218) | — | — |
| [`Cut324.unit_divides`](../papers/relay-2026-12-28b/Inside-R324/Cut.lean#L238) | — | — |
| [`Cut324.inverse_return`](../papers/relay-2026-12-28b/Inside-R324/Cut.lean#L244) | — | — |
| [`Cut324.two_is_distinct`](../papers/relay-2026-12-28b/Inside-R324/Cut.lean#L258) | — | — |

## Inside-R325.Actuate

[Open `papers/relay-2026-12-28b/Inside-R325/Actuate.lean`](../papers/relay-2026-12-28b/Inside-R325/Actuate.lean) · 109 lines · [Study](../papers/relay-2026-12-28b/Inside-R325/README.md) · [Compiler report](../papers/relay-2026-12-28b/Inside-R325/Actuate-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Actuate325.time_ratio`](../papers/relay-2026-12-28b/Inside-R325/Actuate.lean#L13) | — | — |
| [`Actuate325.bias_curvature`](../papers/relay-2026-12-28b/Inside-R325/Actuate.lean#L19) | — | — |
| [`Actuate325.detuning`](../papers/relay-2026-12-28b/Inside-R325/Actuate.lean#L23) | — | — |
| [`Actuate325.load_ratio`](../papers/relay-2026-12-28b/Inside-R325/Actuate.lean#L30) | — | — |
| [`Actuate325.one_word`](../papers/relay-2026-12-28b/Inside-R325/Actuate.lean#L38) | — | — |
| [`Actuate325.marked_return`](../papers/relay-2026-12-28b/Inside-R325/Actuate.lean#L45) | — | — |
| [`Actuate325.residual_norm`](../papers/relay-2026-12-28b/Inside-R325/Actuate.lean#L59) | — | — |
| [`Actuate325.residual_inner`](../papers/relay-2026-12-28b/Inside-R325/Actuate.lean#L65) | — | — |
| [`Actuate325.angle_constraint`](../papers/relay-2026-12-28b/Inside-R325/Actuate.lean#L72) | — | — |
| [`Actuate325.guessing_witness`](../papers/relay-2026-12-28b/Inside-R325/Actuate.lean#L80) | — | — |

## Inside-R325.Cycle

[Open `papers/relay-2026-12-28b/Inside-R325/Cycle.lean`](../papers/relay-2026-12-28b/Inside-R325/Cycle.lean) · 126 lines · [Study](../papers/relay-2026-12-28b/Inside-R325/README.md) · [Compiler report](../papers/relay-2026-12-28b/Inside-R325/Cycle-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Cycle325.floor_nonneg`](../papers/relay-2026-12-28b/Inside-R325/Cycle.lean#L18) | — | — |
| [`Cycle325.expansion`](../papers/relay-2026-12-28b/Inside-R325/Cycle.lean#L22) | — | — |
| [`Cycle325.variance_identity`](../papers/relay-2026-12-28b/Inside-R325/Cycle.lean#L34) | — | — |
| [`Cycle325.three_lengths`](../papers/relay-2026-12-28b/Inside-R325/Cycle.lean#L44) | — | — |
| [`Cycle325.full_returns`](../papers/relay-2026-12-28b/Inside-R325/Cycle.lean#L60) | — | — |
| [`Cycle325.bounded_floor`](../papers/relay-2026-12-28b/Inside-R325/Cycle.lean#L71) | — | — |
| [`Cycle325.small_label`](../papers/relay-2026-12-28b/Inside-R325/Cycle.lean#L92) | — | — |
| [`Cycle325.large_label`](../papers/relay-2026-12-28b/Inside-R325/Cycle.lean#L98) | — | — |
| [`Cycle325.matched`](../papers/relay-2026-12-28b/Inside-R325/Cycle.lean#L103) | — | — |
| [`Cycle325.normalize_frame`](../papers/relay-2026-12-28b/Inside-R325/Cycle.lean#L108) | — | — |

## Inside-R325.Seam

[Open `papers/relay-2026-12-28b/Inside-R325/Seam.lean`](../papers/relay-2026-12-28b/Inside-R325/Seam.lean) · 142 lines · [Study](../papers/relay-2026-12-28b/Inside-R325/README.md) · [Compiler report](../papers/relay-2026-12-28b/Inside-R325/Seam-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Seam325.step_back`](../papers/relay-2026-12-28b/Inside-R325/Seam.lean#L14) | — | — |
| [`Seam325.vanish`](../papers/relay-2026-12-28b/Inside-R325/Seam.lean#L49) | — | — |
| [`Seam325.rank_from_powers`](../papers/relay-2026-12-28b/Inside-R325/Seam.lean#L75) | — | — |
| [`Seam325.joined`](../papers/relay-2026-12-28b/Inside-R325/Seam.lean#L98) | — | — |
| [`Seam325.swap_time`](../papers/relay-2026-12-28b/Inside-R325/Seam.lean#L103) | — | — |
| [`Seam325.circle_ranks`](../papers/relay-2026-12-28b/Inside-R325/Seam.lean#L112) | — | — |

## Inside-R326.Reference

[Open `papers/relay-2026-12-28b/Inside-R326/Reference.lean`](../papers/relay-2026-12-28b/Inside-R326/Reference.lean) · 46 lines · [Study](../papers/relay-2026-12-28b/Inside-R326/README.md) · [Compiler report](../papers/relay-2026-12-28b/Inside-R326/Reference-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Reference326.single_overlap`](../papers/relay-2026-12-28b/Inside-R326/Reference.lean#L8) | — | — |
| [`Reference326.repeated_term`](../papers/relay-2026-12-28b/Inside-R326/Reference.lean#L11) | — | — |
| [`Reference326.batch_term`](../papers/relay-2026-12-28b/Inside-R326/Reference.lean#L17) | — | — |
| [`Reference326.joint_pair`](../papers/relay-2026-12-28b/Inside-R326/Reference.lean#L23) | — | — |
| [`Reference326.grow`](../papers/relay-2026-12-28b/Inside-R326/Reference.lean#L26) | — | — |
| [`Reference326.ordered_twice`](../papers/relay-2026-12-28b/Inside-R326/Reference.lean#L29) | — | — |
| [`Reference326.joint_five`](../papers/relay-2026-12-28b/Inside-R326/Reference.lean#L32) | — | — |
