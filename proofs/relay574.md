# R573–R574 · What returns reveal

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../papers/returns-2027-01-02/)

R573 tests a relation between two pairs of odds. R574 asks when a finite list of exact return probabilities fixes all later ones and when five readings exclude a nonnegative moment representation. Lean checks 43 statements in R573 and 22 in R574. The physical interpretation requires separate assumptions about the instruments.

## Guides and checks

[Research edition](../papers/returns-2027-01-02/README.md) · [Study index](../registry/studies-R574.json) · [Earlier study](relay572.md)

| Study | Guide | Overview | Replay | Named results |
| --- | --- | --- | --- | ---: |
| R573 | [Guide](../papers/returns-2027-01-02/Draft-R573/README.md) | [Overview](../papers/returns-2027-01-02/Where-we-stand-R573.md) | [Replay](../papers/returns-2027-01-02/R573-replay.txt) | 43 |
| R574 | [Guide](../papers/returns-2027-01-02/Draft-R574/README.md) | [Overview](../papers/returns-2027-01-02/Where-we-stand-R574.md) | [Replay](../papers/returns-2027-01-02/R574-replay.txt) | 22 |

**R573.** The [four-comparison argument](../papers/returns-2027-01-02/Draft-R573/Four.md) uses two specified scaling laws. The dimension result below checks their balance for unequal sizes. The [geometric reconstruction](../papers/returns-2027-01-02/Draft-R573/Metric.md) has a separate written proof.

**R574.** The [return theorem](../papers/returns-2027-01-02/Draft-R574/Returns.md) assumes a bound on the number of observable modes. The [five-reading test](../papers/returns-2027-01-02/Draft-R574/Monitor.md) excludes the moment representation of a passive reversible walk when the monitor retains positive coherence. The [four-tick comparison](../papers/returns-2027-01-02/Draft-R574/Sharp.md) and [classical memory bounds](../papers/returns-2027-01-02/Draft-R574/Memory.md) use separate written arguments and exact calculations. Lean counts the first miss as reading zero. The memory paper counts it as reading one.

The directory compares declaration names with saved axiom reports. Running Lean is a separate check.

## Lean sources

| Module | Purpose | Named results |
| --- | --- | ---: |
| [Draft-R573.Odds](#draft-r573odds) | R573 · Four bits and a ruler | 43 |
| [Draft-R574.Returns](#draft-r574returns) | R574 · Return probabilities and the five-tick test | 22 |

## Draft-R573.Odds

[Open `papers/returns-2027-01-02/Draft-R573/Odds.lean`](../papers/returns-2027-01-02/Draft-R573/Odds.lean) · 451 lines · [Study](../papers/returns-2027-01-02/Draft-R573/README.md) · [Compiler report](../papers/returns-2027-01-02/Draft-R573/Odds-log.txt)

| Declaration | Guide | Ledger |
| --- | --- | --- |
| [`Odds.p_range`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L17) | The specified binary response lies strictly between zero and one. | — |
| [`Odds.odds`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L21) | Its odds equal the square of the exponential of the input. | — |
| [`Odds.score_bound`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L28) | The absolute score of the binary reading is at most one. | — |
| [`Odds.w_deriv`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L33) | The derivative of the scale weight is the weight times its score. | — |
| [`Odds.angle_deriv`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L43) | The angle coordinate has the scale weight as its derivative. | — |
| [`Odds.w_continuous`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L50) | The scale weight varies continuously with the input. | — |
| [`Odds.w_int`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L53) | The scale weight is integrable over the real line. | — |
| [`Odds.normalization`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L67) | The total scale weight on the real line is π. | — |
| [`Odds.window_deriv`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L79) | For a continuous response, shifting a window gives a derivative fixed by its endpoints. | — |
| [`Odds.window_norm`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L97) | A response bounded by one gives an integral no larger in magnitude than the window width. | — |
| [`Odds.response_int`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L106) | Weighting a bounded continuous response gives an integrable reading. | — |
| [`Odds.matched_record`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L111) | Integrating the scored window gives the difference between two weighted readings times the slope. | — |
| [`Odds.score_integrates_to_zero`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L145) | The weighted score integrates to zero. | — |
| [`Odds.normalized_identity`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L150) | Normalize the matched reading by the total weight and a positive window width. | — |
| [`Odds.scale_dimension`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L158) | Solve the assumed scaling relation for a positive dimension and show the slope is less than two. | — |
| [`Odds.four_condition`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L166) | The specified equality of the two powers holds exactly at dimension four. | — |
| [`Odds.fisher_length`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L169) | For this binary law, the Fisher information equals the square of the scale weight. | — |
| [`Odds.p_deriv`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L181) | Differentiate the binary probability in the given log coordinate. | — |
| [`Odds.two_bit_calibration`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L191) | Solve the calibration equation when the measured factor is positive. | — |
| [`Odds.split_test`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L196) | A normalized difference of minus one third fixes the second positive input at twice the first. | — |
| [`Odds.echo_gap`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L201) | The gap between two ways of averaging squared readings is a weighted square. | — |
| [`Odds.different_shapes`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L204) | Distinct readings with both mixture weights positive make the gap strictly positive. | — |
| [`Odds.ratio_test`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L209) | Bound a nonnegative slope from two error intervals when the denominator stays positive. | — |
| [`Sweep.integral_exists`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L255) | The difference of two translated response curves is integrable. | — |
| [`Sweep.primitive_deriv`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L275) | Differentiate the translated antiderivative of the response. | — |
| [`Sweep.reverse_primitive`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L286) | Rewrite the antiderivative using the negative of its input. | — |
| [`Sweep.primitive_top`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L295) | The translated antiderivative tends to zero at positive infinity. | — |
| [`Sweep.translate`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L303) | The integrated difference of two response curves gives the difference of their shifts. | — |
| [`Sweep.paired`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L323) | A common offset cancels when paired readings are integrated over all shifts. | — |
| [`Sweep.finite_population`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L329) | The paired scaling identity survives a weighted sum over a finite population. | — |
| [`Sweep.with_drift`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L337) | Different offsets in a pair add their difference to the integrated comparison. | — |
| [`Sweep.design`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L343) | Each pair can have its own common offset in the weighted comparison. | — |
| [`Race.conditioned_balance`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L367) | The comparison gap vanishes exactly when the second odds squared equal the first odds. | — |
| [`Race.factor`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L374) | Factor the directed comparison into an odds difference and an imbalance of squared odds. | — |
| [`Race.exponent_sign`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L381) | Isolate the factor that changes sign when the second parameter crosses the squared scale ratio. | — |
| [`Race.dimension_balance`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L387) | For unequal sizes and the two specified scaling powers, squared balance selects dimension four. | — |
| [`Race.same_pair`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L398) | Subtracting crossed products from matched products gives a square. | — |
| [`Race.no_cancellation`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L400) | A positively weighted sum of squares vanishes exactly when every term vanishes. | — |
| [`Race.remove_floor`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L408) | Convert a relation between successive differences into a relation between normalized comparisons. | — |
| [`Race.floor_statistic`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L414) | Factor the comparison after imposing the ratio between the two differences. | — |
| [`Gate.directed`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L433) | Factor the directed score when one hit amplitude is a multiple of the other. | — |
| [`Gate.separate_hits`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L439) | Separate the common squared amplitude from the two factors that set the sign. | — |
| [`Gate.equal_signs`](../papers/returns-2027-01-02/Draft-R573/Odds.lean#L442) | Under the stated hit balance the two weighted sign totals agree. | — |

## Draft-R574.Returns

[Open `papers/returns-2027-01-02/Draft-R574/Returns.lean`](../papers/returns-2027-01-02/Draft-R574/Returns.lean) · 325 lines · [Study](../papers/returns-2027-01-02/Draft-R574/README.md) · [Compiler report](../papers/returns-2027-01-02/Draft-R574/Returns-log.txt)

| Declaration | Guide | Ledger |
| --- | --- | --- |
| [`ReturnLaw.vandermonde`](../papers/returns-2027-01-02/Draft-R574/Returns.lean#L15) | On a finite set, vanishing moments from degree zero through one less than its size force all weights to vanish. | — |
| [`ReturnLaw.common_support`](../papers/returns-2027-01-02/Draft-R574/Returns.lean#L49) | Two weight lists on the same finite support agree if sufficiently many moments match. | — |
| [`ReturnLaw.from_union`](../papers/returns-2027-01-02/Draft-R574/Returns.lean#L58) | For two supports of size at most n, matching the first 2n moments gives equal sums against every test function. | — |
| [`ReturnLaw.signal_eq`](../papers/returns-2027-01-02/Draft-R574/Returns.lean#L87) | Matching return probabilities through tick 2N gives matching transformed readings through degree 2N minus one. | — |
| [`ReturnLaw.exact_mass`](../papers/returns-2027-01-02/Draft-R574/Returns.lean#L101) | Under the moment representation and support bound, equal early returns fix the scaled inverse moment. | — |
| [`ReturnLaw.alternating`](../papers/returns-2027-01-02/Draft-R574/Returns.lean#L124) | An alternating binomial sum recovers a power from powers of the complement. | — |
| [`ReturnLaw.observe_moment`](../papers/returns-2027-01-02/Draft-R574/Returns.lean#L134) | For normalized weights and positive entry probability, transform the stated observations into moments. | — |
| [`ReturnLaw.observation_theorem`](../papers/returns-2027-01-02/Draft-R574/Returns.lean#L153) | With at most N atoms and a common positive entry probability, exact agreement through tick 2N fixes all later returns and the scaled inverse moment. | — |
| [`ReturnLaw.squared_balance`](../papers/returns-2027-01-02/Draft-R574/Returns.lean#L170) | Even when entry factors differ, matching transformed moments implies the stated balance with squared entry factors. | — |
| [`ReturnLaw.residual`](../papers/returns-2027-01-02/Draft-R574/Returns.lean#L182) | For positive atoms, the error in a trial inverse formula is a weighted sum of squared residuals divided by the atoms. | — |
| [`ReturnLaw.lower`](../papers/returns-2027-01-02/Draft-R574/Returns.lean#L192) | Nonnegative weights make the trial inverse formula a lower bound on the inverse moment. | — |
| [`ReturnLaw.three_tick`](../papers/returns-2027-01-02/Draft-R574/Returns.lean#L201) | Factor the difference between the matched and crossed three-tick products. | — |
| [`ReturnLaw.dilation`](../papers/returns-2027-01-02/Draft-R574/Returns.lean#L204) | Under the specified dilation, isolate the factor comparing squared conductance scaling with mass scaling. | — |
| [`ReturnLaw.two_tick`](../papers/returns-2027-01-02/Draft-R574/Returns.lean#L208) | Three linear constraints on four coefficients force two to vanish and the other two to cancel. | — |
| [`Monitor.long_reversible`](../papers/returns-2027-01-02/Draft-R574/Returns.lean#L233) | The five-reading score is nonnegative for any finite moment list with nonnegative weights. | — |
| [`Monitor.short_reversible`](../papers/returns-2027-01-02/Draft-R574/Returns.lean#L244) | The three-reading score is nonnegative for the same class of moment lists. | — |
| [`Monitor.first`](../papers/returns-2027-01-02/Draft-R574/Returns.lean#L269) | Compute the three-reading score as a polynomial of retained coherence. | — |
| [`Monitor.second`](../papers/returns-2027-01-02/Draft-R574/Returns.lean#L274) | Compute the five-reading score as a polynomial of retained coherence. | — |
| [`Monitor.determinant`](../papers/returns-2027-01-02/Draft-R574/Returns.lean#L280) | Factor the three-by-three Hankel determinant of the first five survival readings. | — |
| [`Monitor.separated`](../papers/returns-2027-01-02/Draft-R574/Returns.lean#L290) | For positive retained coherence, at least one normalized score is at most minus 5/128 times that coherence. | — |
| [`Monitor.detected`](../papers/returns-2027-01-02/Draft-R574/Returns.lean#L302) | At least one of the two scores is negative whenever retained coherence is positive. | — |
| [`Monitor.cannot_match`](../papers/returns-2027-01-02/Draft-R574/Returns.lean#L309) | No finite real moment list with nonnegative weights matches all five readings at positive coherence. | — |
