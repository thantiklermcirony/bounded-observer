# R237–R251 · What a finite detector can distinguish

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../papers/relay-2026-12-27/)

R237–R244 ask how a detector can gather an answer and how much memory it needs. R245–R246 test proposed causal geometry with finite measurements. R247–R250 follow energy and information through a moving detector, a receiver and hidden modes. R251 asks what equilibrium charge measurements reveal about motion. Each study separates formal steps from the physical assumptions and calculations.

[Read the collection](../papers/relay-2026-12-27/README.md) · [Replay the checks](../papers/relay-2026-12-27/CHECKS.md) · [Find a study](#guides-and-checks) · [Browse declarations](#lean-sources)

## What the formal steps establish

**Decision time.** [`Record237.reference_gap`](../papers/relay-2026-12-27/Inside-R237/Record.lean#L96) shows that knowing the sign gives a strictly higher success probability on the two curves between the limits of no information and perfect discrimination. The [receiver argument](../papers/relay-2026-12-27/Inside-R237/Deadline.md) explains how the two curves arise and which operations are needed to reach them.

**Memory.** [`Record243.excursion_count`](../papers/relay-2026-12-27/Inside-R243/Record.lean#L387) counts the extra distinct values that shifts in both directions force in a finite set. [`Record243.all_trips`](../papers/relay-2026-12-27/Inside-R243/Record.lean#L360) extends a prescribed phase rule to every journey staying in range. The [dimension formula](../papers/relay-2026-12-27/Inside-R243/Journeys.md) also requires the visibility bound and a construction attaining it.

**Finite detector.** [`Record245.rank_leak`](../papers/relay-2026-12-27/Inside-R245/Record.lean#L218) bounds an off-diagonal entry in a matrix of deficient rank. [`Record245.ray_leak`](../papers/relay-2026-12-27/Inside-R245/Record.lean#L241) applies it to a sum of d exponential modes. At some nonzero offset within d steps of the centre, the response reaches at least 1/d of its central magnitude. The [geometric test](../papers/relay-2026-12-27/Inside-R245/README.md) needs an accessible line with calibrated increments.

**Monitored returns.** [`Record250.capacity_bound`](../papers/relay-2026-12-27/Inside-R250/Record.lean#L53) bounds the dimension of the hidden space from below given the matrix identities and the probability accounting. [`Record250.return_floor`](../papers/relay-2026-12-27/Inside-R250/Record.lean#L112) bounds the return probability given the spectral prefix inequalities. The [spectral argument](../papers/relay-2026-12-27/Inside-R250/Return.md) and [attainment for one array](../papers/relay-2026-12-27/Inside-R250/Sharp.md) require additional mathematics.

**Charge response.** [`Record251.balance_window`](../papers/relay-2026-12-27/Inside-R251/Record.lean#L30) bounds a filtered sum when the complete sum vanishes and omitted terms have known bounds. [`Record251.exact_speed`](../papers/relay-2026-12-27/Inside-R251/Record.lean#L80) forces every line with positive weight to share the same scaled frequency when the moment expression vanishes. The [three measurements](../papers/relay-2026-12-27/Inside-R251/Static.md) concern the lines reached by a particular probe. The [counterexample](../papers/relay-2026-12-27/Inside-R251/Clocks.md) shows why the ground state and mean kick costs alone can miss different dynamics.

The directory checks each source against its saved list of axiom dependencies. Use the study checks below to recompile the statements.

## Guides and checks

| Guide | Study | Replay | Named results |
| --- | --- | --- | ---: |
| [R237](../papers/relay-2026-12-27/R237.md) | [One answer at one event](../papers/relay-2026-12-27/Inside-R237/README.md) | [Checks](../papers/relay-2026-12-27/Inside-R237/Checks.md) | 21 |
| [R238](../papers/relay-2026-12-27/R238.md) | [The reference is part of the universe](../papers/relay-2026-12-27/Inside-R238/README.md) | [Checks](../papers/relay-2026-12-27/Inside-R238/Checks.md) | 27 |
| [R239](../papers/relay-2026-12-27/R239.md) | [Which laws can deliver the same message?](../papers/relay-2026-12-27/Inside-R239/README.md) | [Checks](../papers/relay-2026-12-27/Inside-R239/Checks.md) | 41 |
| [R240](../papers/relay-2026-12-27/R240.md) | [What must the world support if the question comes later?](../papers/relay-2026-12-27/Inside-R240/README.md) | [Checks](../papers/relay-2026-12-27/Inside-R240/Checks.md) | 29 |
| [R241](../papers/relay-2026-12-27/R241.md) | [What survives when the observer can choose later?](../papers/relay-2026-12-27/Inside-R241/README.md) | [Checks](../papers/relay-2026-12-27/Inside-R241/Checks.md) | 15 |
| [R242](../papers/relay-2026-12-27/R242.md) | [The observer's measuring grid](../papers/relay-2026-12-27/Inside-R242/README.md) | [Checks](../papers/relay-2026-12-27/Inside-R242/Checks.md) | 35 |
| [R243](../papers/relay-2026-12-27/R243.md) | [Go out. Come back. How far?](../papers/relay-2026-12-27/Inside-R243/README.md) | [Checks](../papers/relay-2026-12-27/Inside-R243/Checks.md) | 26 |
| [R244](../papers/relay-2026-12-27/R244.md) | [After the pulse, the rods remember](../papers/relay-2026-12-27/Inside-R244/README.md) | [Checks](../papers/relay-2026-12-27/Inside-R244/Checks.md) | 25 |
| [R245](../papers/relay-2026-12-27/R245.md) | [Can a finite detector carry an exact light cone?](../papers/relay-2026-12-27/Inside-R245/README.md) | [Checks](../papers/relay-2026-12-27/Inside-R245/Checks.md) | 19 |
| [R246](../papers/relay-2026-12-27/R246.md) | [Between the measured directions](../papers/relay-2026-12-27/Inside-R246/README.md) | [Checks](../papers/relay-2026-12-27/Inside-R246/Checks.md) | 9 |
| [R247](../papers/relay-2026-12-27/R247.md) | [Who paid for the light?](../papers/relay-2026-12-27/Inside-R247/README.md) | [Checks](../papers/relay-2026-12-27/Inside-R247/Checks.md) | 19 |
| [R248](../papers/relay-2026-12-27/R248.md) | [How fast can a record travel?](../papers/relay-2026-12-27/Inside-R248/README.md) | [Checks](../papers/relay-2026-12-27/Inside-R248/Checks.md) | 16 |
| [R249](../papers/relay-2026-12-27/R249.md) | [From one site to one readable memory](../papers/relay-2026-12-27/Inside-R249/README.md) | [Checks](../papers/relay-2026-12-27/Inside-R249/Checks.md) | 16 |
| [R250](../papers/relay-2026-12-27/R250.md) | [How much space does silence require?](../papers/relay-2026-12-27/Inside-R250/README.md) | [Checks](../papers/relay-2026-12-27/Inside-R250/Checks.md) | 22 |
| [R251](../papers/relay-2026-12-27/R251.md) | [One ground state, different clocks](../papers/relay-2026-12-27/Inside-R251/README.md) | [Checks](../papers/relay-2026-12-27/Inside-R251/Checks.md) | 23 |

## Lean sources

**15 sources · 343 theorems and lemmas**

| Module | Purpose | Named results |
| --- | --- | ---: |
| [Inside-R237.Record](#inside-r237record) | One answer at one event | 21 |
| [Inside-R238.Record](#inside-r238record) | The reference is part of the universe | 27 |
| [Inside-R239.Record](#inside-r239record) | Which laws can deliver the same message? | 41 |
| [Inside-R240.Record](#inside-r240record) | What must the world support if the question comes later? | 29 |
| [Inside-R241.Record](#inside-r241record) | What survives when the observer can choose later? | 15 |
| [Inside-R242.Record](#inside-r242record) | The observer's measuring grid | 35 |
| [Inside-R243.Record](#inside-r243record) | Go out. Come back. How far? | 26 |
| [Inside-R244.Record](#inside-r244record) | After the pulse, the rods remember | 25 |
| [Inside-R245.Record](#inside-r245record) | Can a finite detector carry an exact light cone? | 19 |
| [Inside-R246.Record](#inside-r246record) | Between the measured directions | 9 |
| [Inside-R247.Record](#inside-r247record) | Who paid for the light? | 19 |
| [Inside-R248.Record](#inside-r248record) | How fast can a record travel? | 16 |
| [Inside-R249.Record](#inside-r249record) | From one site to one readable memory | 16 |
| [Inside-R250.Record](#inside-r250record) | How much space does silence require? | 22 |
| [Inside-R251.Record](#inside-r251record) | One ground state, different clocks | 23 |

## Inside-R237.Record

[Open `papers/relay-2026-12-27/Inside-R237/Record.lean`](../papers/relay-2026-12-27/Inside-R237/Record.lean) · 183 lines · [Study](../papers/relay-2026-12-27/Inside-R237/README.md) · [Compiler report](../papers/relay-2026-12-27/Inside-R237/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record237.same_record`](../papers/relay-2026-12-27/Inside-R237/Record.lean#L27) | — | — |
| [`Record237.best_signal`](../papers/relay-2026-12-27/Inside-R237/Record.lean#L33) | — | — |
| [`Record237.optimal_reading`](../papers/relay-2026-12-27/Inside-R237/Record.lean#L39) | — | — |
| [`Record237.sharp_constant`](../papers/relay-2026-12-27/Inside-R237/Record.lean#L43) | — | — |
| [`Record237.minimum_completion`](../papers/relay-2026-12-27/Inside-R237/Record.lean#L56) | — | — |
| [`Record237.more_records`](../papers/relay-2026-12-27/Inside-R237/Record.lean#L67) | — | — |
| [`Record237.parity_identity`](../papers/relay-2026-12-27/Inside-R237/Record.lean#L74) | — | — |
| [`Record237.hidden_distance`](../papers/relay-2026-12-27/Inside-R237/Record.lean#L77) | — | — |
| [`Record237.known_threshold`](../papers/relay-2026-12-27/Inside-R237/Record.lean#L82) | — | — |
| [`Record237.hidden_threshold`](../papers/relay-2026-12-27/Inside-R237/Record.lean#L93) | — | — |
| [`Record237.reference_gap`](../papers/relay-2026-12-27/Inside-R237/Record.lean#L96) | — | — |
| [`Record237.overlap_merge`](../papers/relay-2026-12-27/Inside-R237/Record.lean#L103) | — | — |
| [`Record237.spectral_leak`](../papers/relay-2026-12-27/Inside-R237/Record.lean#L109) | — | — |
| [`Record237.cell_leak`](../papers/relay-2026-12-27/Inside-R237/Record.lean#L114) | — | — |
| [`Record237.required_exposure`](../papers/relay-2026-12-27/Inside-R237/Record.lean#L121) | — | — |
| [`Record237.cone_budget`](../papers/relay-2026-12-27/Inside-R237/Record.lean#L129) | — | — |
| [`Record237.gate_41`](../papers/relay-2026-12-27/Inside-R237/Record.lean#L134) | — | — |
| [`Record237.carrier_form`](../papers/relay-2026-12-27/Inside-R237/Record.lean#L137) | — | — |
| [`Record237.time_weight`](../papers/relay-2026-12-27/Inside-R237/Record.lean#L143) | — | — |
| [`Record237.rate_phase`](../papers/relay-2026-12-27/Inside-R237/Record.lean#L148) | — | — |
| [`Record237.dyadic_margin`](../papers/relay-2026-12-27/Inside-R237/Record.lean#L154) | — | — |

## Inside-R238.Record

[Open `papers/relay-2026-12-27/Inside-R238/Record.lean`](../papers/relay-2026-12-27/Inside-R238/Record.lean) · 230 lines · [Study](../papers/relay-2026-12-27/Inside-R238/README.md) · [Compiler report](../papers/relay-2026-12-27/Inside-R238/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record238.same_step`](../papers/relay-2026-12-27/Inside-R238/Record.lean#L22) | — | — |
| [`Record238.five_circles`](../papers/relay-2026-12-27/Inside-R238/Record.lean#L28) | — | — |
| [`Record238.charge_span`](../papers/relay-2026-12-27/Inside-R238/Record.lean#L39) | — | — |
| [`Record238.energy_floor`](../papers/relay-2026-12-27/Inside-R238/Record.lean#L44) | — | — |
| [`Record238.circle_pair`](../papers/relay-2026-12-27/Inside-R238/Record.lean#L49) | — | — |
| [`Record238.sector_coherence`](../papers/relay-2026-12-27/Inside-R238/Record.lean#L54) | — | — |
| [`Record238.path_edge`](../papers/relay-2026-12-27/Inside-R238/Record.lean#L57) | — | — |
| [`Record238.sine_mode`](../papers/relay-2026-12-27/Inside-R238/Record.lean#L62) | — | — |
| [`Record238.path_bound`](../papers/relay-2026-12-27/Inside-R238/Record.lean#L68) | — | — |
| [`Record238.path_saturated`](../papers/relay-2026-12-27/Inside-R238/Record.lean#L97) | — | — |
| [`Record238.right_end`](../papers/relay-2026-12-27/Inside-R238/Record.lean#L118) | — | — |
| [`Record238.weight_positive`](../papers/relay-2026-12-27/Inside-R238/Record.lean#L123) | — | — |
| [`Record238.sine_rec`](../papers/relay-2026-12-27/Inside-R238/Record.lean#L133) | — | — |
| [`Record238.best_reference`](../papers/relay-2026-12-27/Inside-R238/Record.lean#L142) | — | — |
| [`Record238.optimal_reference`](../papers/relay-2026-12-27/Inside-R238/Record.lean#L147) | — | — |
| [`Record238.clock_force`](../papers/relay-2026-12-27/Inside-R238/Record.lean#L154) | — | — |
| [`Record238.positive_energy`](../papers/relay-2026-12-27/Inside-R238/Record.lean#L157) | — | — |
| [`Record238.one_shift`](../papers/relay-2026-12-27/Inside-R238/Record.lean#L160) | — | — |
| [`Record238.two_shift`](../papers/relay-2026-12-27/Inside-R238/Record.lean#L164) | — | — |
| [`Record238.common_reversal`](../papers/relay-2026-12-27/Inside-R238/Record.lean#L170) | — | — |
| [`Record238.opposite_alignment`](../papers/relay-2026-12-27/Inside-R238/Record.lean#L174) | — | — |
| [`Record238.flag_projector`](../papers/relay-2026-12-27/Inside-R238/Record.lean#L178) | — | — |
| [`Record238.no_absolute_sign`](../papers/relay-2026-12-27/Inside-R238/Record.lean#L181) | — | — |
| [`Record238.dilation_increment`](../papers/relay-2026-12-27/Inside-R238/Record.lean#L184) | — | — |
| [`Record238.circle_limit`](../papers/relay-2026-12-27/Inside-R238/Record.lean#L187) | — | — |
| [`Record238.witness`](../papers/relay-2026-12-27/Inside-R238/Record.lean#L190) | — | — |
| [`Record238.read_interval`](../papers/relay-2026-12-27/Inside-R238/Record.lean#L196) | — | — |

## Inside-R239.Record

[Open `papers/relay-2026-12-27/Inside-R239/Record.lean`](../papers/relay-2026-12-27/Inside-R239/Record.lean) · 369 lines · [Study](../papers/relay-2026-12-27/Inside-R239/README.md) · [Compiler report](../papers/relay-2026-12-27/Inside-R239/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record239.four_jets`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L24) | — | — |
| [`Record239.all_jets`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L35) | — | — |
| [`Record239.perpendicular`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L47) | — | — |
| [`Record239.no_cross_term`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L52) | — | — |
| [`Record239.warp_product`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L55) | — | — |
| [`Record239.curvature_component`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L58) | — | — |
| [`Record239.ambient_flat_impossible`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L61) | — | — |
| [`Record239.ricci_tt`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L70) | — | — |
| [`Record239.ricci_zz`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L77) | — | — |
| [`Record239.ricci_tz`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L82) | — | — |
| [`Record239.minimal_warp`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L85) | — | — |
| [`Record239.crossed_energy`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L90) | — | — |
| [`Record239.expansion_cost`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L95) | — | — |
| [`Record239.squared_speed_budget`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L99) | — | — |
| [`Record239.integrated_cost`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L106) | — | — |
| [`Record239.two_turn_cost`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L113) | — | — |
| [`Record239.deadline`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L120) | — | — |
| [`Record239.constant_velocity`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L126) | — | — |
| [`Record239.orientation`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L131) | — | — |
| [`Record239.opposite`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L136) | — | — |
| [`Record239.exact_gain`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L138) | — | — |
| [`Record239.quarter_turn`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L149) | — | — |
| [`Record239.two_signs`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L153) | — | — |
| [`Record239.tilt_error`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L163) | — | — |
| [`Record239.error_bound`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L171) | — | — |
| [`Record239.duration_drop`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L179) | A continuous proper-time form. No integral inequality is assumed. X,Y are lifted signal distances, P is the corrected expansion, K is the elapsed weighted time. | — |
| [`Record239.chord_floor`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L210) | Scalar projection of the chord argument along the initial chord. r is the contraction, d is the initial separation. | — |
| [`Record239.chord_invisible`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L222) | — | — |
| [`Record239.gauss_floor`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L231) | — | — |
| [`Record239.rate_floor`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L239) | The odd parts of two normalized equation residuals are bounded. The two rate coefficients use the same kinetic law. | — |
| [`Record239.exact_two_rates`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L255) | — | — |
| [`Record239.odd_residual`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L266) | — | — |
| [`Record239.balanced_residual`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L271) | — | — |
| [`Record239.clock_split`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L274) | — | — |
| [`Record239.curvature_split`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L277) | — | — |
| [`Record239.transverse_norm`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L283) | — | — |
| [`Record239.overlap_cannot_cancel`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L287) | — | — |
| [`Record239.projection_at_light`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L294) | — | — |
| [`Record239.fast_root`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L297) | — | — |
| [`Record239.no_real_frequency`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L310) | — | — |
| [`Record239.no_projection_fix`](../papers/relay-2026-12-27/Inside-R239/Record.lean#L319) | — | — |

## Inside-R240.Record

[Open `papers/relay-2026-12-27/Inside-R240/Record.lean`](../papers/relay-2026-12-27/Inside-R240/Record.lean) · 463 lines · [Study](../papers/relay-2026-12-27/Inside-R240/README.md) · [Compiler report](../papers/relay-2026-12-27/Inside-R240/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record240.squeeze_zero`](../papers/relay-2026-12-27/Inside-R240/Record.lean#L21) | — | — |
| [`Record240.square_root_selection`](../papers/relay-2026-12-27/Inside-R240/Record.lean#L36) | — | — |
| [`Record240.null_to_concave`](../papers/relay-2026-12-27/Inside-R240/Record.lean#L106) | The quadratic test on polarizations implies the curvature bound. No division by derivatives is needed. | — |
| [`Record240.negative_second`](../papers/relay-2026-12-27/Inside-R240/Record.lean#L113) | — | — |
| [`Record240.endpoint_capacity`](../papers/relay-2026-12-27/Inside-R240/Record.lean#L119) | Extend the axial test from strictly subcritical loads to the boundary. | — |
| [`Record240.response_from_wave_tests`](../papers/relay-2026-12-27/Inside-R240/Record.lean#L136) | From all null polarization tests and all strictly subcritical balanced axial tests to one response function on the entire interval. | — |
| [`Record240.load_ceiling`](../papers/relay-2026-12-27/Inside-R240/Record.lean#L152) | — | — |
| [`Record240.square_null`](../papers/relay-2026-12-27/Inside-R240/Record.lean#L159) | — | — |
| [`Record240.square_axial`](../papers/relay-2026-12-27/Inside-R240/Record.lean#L169) | — | — |
| [`Record240.area_variation`](../papers/relay-2026-12-27/Inside-R240/Record.lean#L179) | — | — |
| [`Record240.null_squares`](../papers/relay-2026-12-27/Inside-R240/Record.lean#L184) | — | — |
| [`Record240.oblique_maximum`](../papers/relay-2026-12-27/Inside-R240/Record.lean#L190) | — | — |
| [`Record240.spatial_gap`](../papers/relay-2026-12-27/Inside-R240/Record.lean#L197) | — | — |
| [`Record240.balanced_frame_minimum`](../papers/relay-2026-12-27/Inside-R240/Record.lean#L202) | — | — |
| [`Record240.factorization`](../papers/relay-2026-12-27/Inside-R240/Record.lean#L206) | — | — |
| [`Record240.equal_load`](../papers/relay-2026-12-27/Inside-R240/Record.lean#L214) | — | — |
| [`Record240.pressure_test`](../papers/relay-2026-12-27/Inside-R240/Record.lean#L219) | — | — |
| [`Record240.mixed_modes`](../papers/relay-2026-12-27/Inside-R240/Record.lean#L232) | — | — |
| [`Record240.root_product`](../papers/relay-2026-12-27/Inside-R240/Record.lean#L235) | — | — |
| [`Record240.speed_margin`](../papers/relay-2026-12-27/Inside-R240/Record.lean#L242) | — | — |
| [`Record240.corner_change`](../papers/relay-2026-12-27/Inside-R240/Record.lean#L250) | — | — |
| [`Record240.four_corners`](../papers/relay-2026-12-27/Inside-R240/Record.lean#L260) | — | — |
| [`Record240.toggle_average`](../papers/relay-2026-12-27/Inside-R240/Record.lean#L266) | — | — |
| [`Record240.focus_rearranged`](../papers/relay-2026-12-27/Inside-R240/Record.lean#L271) | — | — |
| [`Record240.early_exclusion`](../papers/relay-2026-12-27/Inside-R240/Record.lean#L279) | — | — |
| [`Record240.interval_minimum`](../papers/relay-2026-12-27/Inside-R240/Record.lean#L288) | — | — |
| [`Record240.reduced_capacity_lower`](../papers/relay-2026-12-27/Inside-R240/Record.lean#L313) | — | — |
| [`Record240.response_upper`](../papers/relay-2026-12-27/Inside-R240/Record.lean#L370) | — | — |
| [`Record240.near_selection_from_tests`](../papers/relay-2026-12-27/Inside-R240/Record.lean#L414) | — | — |

## Inside-R241.Record

[Open `papers/relay-2026-12-27/Inside-R241/Record.lean`](../papers/relay-2026-12-27/Inside-R241/Record.lean) · 240 lines · [Study](../papers/relay-2026-12-27/Inside-R241/README.md) · [Compiler report](../papers/relay-2026-12-27/Inside-R241/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record241.constant_zero_slope`](../papers/relay-2026-12-27/Inside-R241/Record.lean#L22) | — | — |
| [`Record241.oblique`](../papers/relay-2026-12-27/Inside-R241/Record.lean#L41) | — | — |
| [`Record241.determinant_response`](../papers/relay-2026-12-27/Inside-R241/Record.lean#L54) | — | — |
| [`Record241.tangent_test`](../papers/relay-2026-12-27/Inside-R241/Record.lean#L109) | For a concave response squared, one saturated tangent fixes the whole interval between calibration and the observed point. | — |
| [`Record241.crossing_identity`](../papers/relay-2026-12-27/Inside-R241/Record.lean#L134) | In signal coordinates d and e are the two positive cross factors. E is the oriented geometric area density times tension, H the focusing density with the pure rod contribution removed. | — |
| [`Record241.speed_cost`](../papers/relay-2026-12-27/Inside-R241/Record.lean#L140) | A lower speed threshold recovers a geometric area floor. | — |
| [`Record241.speed_splits`](../papers/relay-2026-12-27/Inside-R241/Record.lean#L153) | — | — |
| [`Record241.oblique_rank`](../papers/relay-2026-12-27/Inside-R241/Record.lean#L161) | The coefficients of the oblique rank polynomial on the branch connected to a vacuum with positive transverse coefficient. | — |
| [`Record241.coherent_deficit`](../papers/relay-2026-12-27/Inside-R241/Record.lean#L170) | — | — |
| [`Record241.prefix_cost`](../papers/relay-2026-12-27/Inside-R241/Record.lean#L177) | Real finite prefix test. R is the measured residual. C is the correlation with the part of the output driven by future data. | — |
| [`Record241.forbidden_swap`](../papers/relay-2026-12-27/Inside-R241/Record.lean#L183) | — | — |
| [`Record241.split_budget`](../papers/relay-2026-12-27/Inside-R241/Record.lean#L192) | Weighted angular bounds with matched reference and tested capacity. The coefficients are normalized to T = 1. | — |
| [`Record241.rank_two_gap`](../papers/relay-2026-12-27/Inside-R241/Record.lean#L206) | The two positive and two negative spectral entries can be padded with zeros. The norm gap is a sum of two squares and a cross term. | — |
| [`Record241.rank_three_failure`](../papers/relay-2026-12-27/Inside-R241/Record.lean#L212) | — | — |
| [`Record241.mixed_identity`](../papers/relay-2026-12-27/Inside-R241/Record.lean#L215) | — | — |

## Inside-R242.Record

[Open `papers/relay-2026-12-27/Inside-R242/Record.lean`](../papers/relay-2026-12-27/Inside-R242/Record.lean) · 689 lines · [Study](../papers/relay-2026-12-27/Inside-R242/README.md) · [Compiler report](../papers/relay-2026-12-27/Inside-R242/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record242.compression_forces_flat`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L22) | F is static collinear energy. G is the mean of two opposite transverse tilts. Its first limit is taken at a regular material plane. | — |
| [`Record242.bias_chord`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L76) | Concavity across both signed signal biases at an affine vacuum selects the same chord for the tangent response. | — |
| [`Record242.response_affine`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L88) | — | — |
| [`Record242.density_monotone`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L124) | The energy is convex along a positive-density half-line on which the vacuum energy has already been subtracted. | — |
| [`Record242.speed_bound`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L151) | — | — |
| [`Record242.phase_cost`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L168) | — | — |
| [`Record242.hyperbolic_limit`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L176) | — | — |
| [`Record242.equal_speeds`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L183) | — | — |
| [`Record242.two_cut`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L188) | — | — |
| [`Record242.weak_conversion`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L192) | — | — |
| [`Record242.angle_bound`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L196) | — | — |
| [`Record242.weight_pos`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L204) | — | — |
| [`Record242.beta_range`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L207) | — | — |
| [`Record242.area_derivative`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L212) | — | — |
| [`Record242.clock_value`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L221) | — | — |
| [`Record242.vertex_value`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L233) | — | — |
| [`Record242.three_readings`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L247) | Reading a collision coefficient requires the stated scattering limit. The applications to tree amplitudes and geometry are conditional. | — |
| [`Record242.earlier_later`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L275) | Cross-multiplied monotonicity of predicted signal ratios. | — |
| [`Record242.interval_order`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L288) | — | — |
| [`Record242.reference_change`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L298) | — | — |
| [`Record242.regulation_cost`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L313) | — | — |
| [`Record242.common_speeds`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L329) | Equality of arithmetic and harmonic squared speeds selects all active speeds at once, for any finite number of positive blocks. | — |
| [`Record242.selected_tension`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L357) | — | — |
| [`Record242.gain_ceiling`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L365) | A repeatable response seen through one reversible change of scale. | — |
| [`Record242.fixed_scale`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L380) | — | — |
| [`Record242.one_scale_rigidity`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L392) | — | — |
| [`Record242.no_blind_density`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L432) | A single positive reading rules out any blind density. | — |
| [`Record242.reciprocal_chord`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L457) | A common spatial test at two optimally chosen slopes. | — |
| [`Record242.excess_bound`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L480) | Reverse order after division by density. | — |
| [`Record242.one_contact`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L508) | — | — |
| [`Record242.curvature_residual`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L523) | — | — |
| [`Record242.paired_blanks`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L526) | — | — |
| [`Record242.from_two_blanks`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L535) | Starting with the two tangent tests, the light ceiling and two matched blank readings, determine the speed at every positive area. | — |
| [`Record242.signal_count`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L598) | In a tree the edges joining signal vertices form a forest. With exactly two external signals, a four-signal vertex is impossible. | — |
| [`Record242.calibrated_prediction`](../papers/relay-2026-12-27/Inside-R242/Record.lean#L617) | The full comparison after the field and scattering reductions. The last input states the low-energy limit in vertex units. | — |

## Inside-R243.Record

[Open `papers/relay-2026-12-27/Inside-R243/Record.lean`](../papers/relay-2026-12-27/Inside-R243/Record.lean) · 511 lines · [Study](../papers/relay-2026-12-27/Inside-R243/README.md) · [Compiler report](../papers/relay-2026-12-27/Inside-R243/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record243.whole_blind`](../papers/relay-2026-12-27/Inside-R243/Record.lean#L21) | Every reversible source leaves the unweighted loop unchanged. | — |
| [`Record243.full_visibility`](../papers/relay-2026-12-27/Inside-R243/Record.lean#L27) | Saturating the return forces matrix equality. | — |
| [`Record243.loop_phase`](../papers/relay-2026-12-27/Inside-R243/Record.lean#L40) | From the original exchange law, with no matrix dimension supplied. | — |
| [`Record243.fine_phase`](../papers/relay-2026-12-27/Inside-R243/Record.lean#L72) | — | — |
| [`Record243.finite_scan`](../papers/relay-2026-12-27/Inside-R243/Record.lean#L80) | A nonzero normalized response can be tuned to a forbidden phase. | — |
| [`Record243.determinant_join`](../papers/relay-2026-12-27/Inside-R243/Record.lean#L109) | The local determinant survives arbitrary base coordinates once the two metric densities have been normalized. | — |
| [`Record243.read_coefficient`](../papers/relay-2026-12-27/Inside-R243/Record.lean#L116) | — | — |
| [`Record243.finite_tilt`](../papers/relay-2026-12-27/Inside-R243/Record.lean#L124) | — | — |
| [`Record243.no_surplus`](../papers/relay-2026-12-27/Inside-R243/Record.lean#L133) | A single interior zero of a nonnegative concave excess leaves no freedom anywhere on a positive interval containing that point. | — |
| [`Record243.measured_contact`](../papers/relay-2026-12-27/Inside-R243/Record.lean#L160) | — | — |
| [`Record243.gibbs_tangent`](../papers/relay-2026-12-27/Inside-R243/Record.lean#L192) | Scalar Gibbs tangent, valid also on a zero eigenvalue with Lean's totalized logarithm. | — |
| [`Record243.spectral_bound`](../papers/relay-2026-12-27/Inside-R243/Record.lean#L203) | — | — |
| [`Record243.aggregate_cost`](../papers/relay-2026-12-27/Inside-R243/Record.lean#L219) | — | — |
| [`Record243.response_obstruction`](../papers/relay-2026-12-27/Inside-R243/Record.lean#L242) | Positive response in an interior timelike window forbids an unweighted finite record with the exact Weyl loop at every strength. | — |
| [`Record243.packet_ratio`](../papers/relay-2026-12-27/Inside-R243/Record.lean#L259) | — | — |
| [`Record243.parity_balance`](../papers/relay-2026-12-27/Inside-R243/Record.lean#L272) | — | — |
| [`Record243.pulse_test`](../papers/relay-2026-12-27/Inside-R243/Record.lean#L282) | — | — |
| [`Record243.scan_slip`](../papers/relay-2026-12-27/Inside-R243/Record.lean#L286) | — | — |
| [`Record243.path_cost`](../papers/relay-2026-12-27/Inside-R243/Record.lean#L295) | The graded exponential comparison after summing the walk expansion. The input is the partition estimate without normalization. | — |
| [`Record243.missing_weight`](../papers/relay-2026-12-27/Inside-R243/Record.lean#L323) | A near-perfect harmonic bound limits the population hidden in an exceptional direction. c is the real harmonic, w the population. | — |
| [`Record243.visible_cost`](../papers/relay-2026-12-27/Inside-R243/Record.lean#L327) | — | — |
| [`Record243.shifted_loss`](../papers/relay-2026-12-27/Inside-R243/Record.lean#L342) | Observable loop loss as the exceptional population is probed. | — |
| [`Record243.all_trips`](../papers/relay-2026-12-27/Inside-R243/Record.lean#L360) | The single-displacement tests imply every word with bounded excursion. | — |
| [`Record243.excursion_count`](../papers/relay-2026-12-27/Inside-R243/Record.lean#L387) | Every occupied grade has enough lower and upper neighbors. Counting extreme grades costs one vacant direction per step. | — |
| [`Record243.seven_directions`](../papers/relay-2026-12-27/Inside-R243/Record.lean#L449) | Witness threshold after the spectral leakage and first-harmonic estimates. L bounds off-bin mass and e is the squared loop defect. | — |
| [`Record243.recurrence_window`](../papers/relay-2026-12-27/Inside-R243/Record.lean#L467) | A finite power test propagates algebraically through an annihilating recurrence. The sequence can be a sum of the two finite spectra. | — |

## Inside-R244.Record

[Open `papers/relay-2026-12-27/Inside-R244/Record.lean`](../papers/relay-2026-12-27/Inside-R244/Record.lean) · 306 lines · [Study](../papers/relay-2026-12-27/Inside-R244/README.md) · [Compiler report](../papers/relay-2026-12-27/Inside-R244/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record244.one_root`](../papers/relay-2026-12-27/Inside-R244/Record.lean#L20) | A square remainder at a finite crossing. | — |
| [`Record244.gap_sum`](../papers/relay-2026-12-27/Inside-R244/Record.lean#L26) | — | — |
| [`Record244.one_scale`](../papers/relay-2026-12-27/Inside-R244/Record.lean#L47) | — | — |
| [`Record244.recover_fraction`](../papers/relay-2026-12-27/Inside-R244/Record.lean#L81) | — | — |
| [`Record244.full_function`](../papers/relay-2026-12-27/Inside-R244/Record.lean#L88) | — | — |
| [`Record244.shear_balance`](../papers/relay-2026-12-27/Inside-R244/Record.lean#L98) | — | — |
| [`Record244.unforced_ratio`](../papers/relay-2026-12-27/Inside-R244/Record.lean#L104) | — | — |
| [`Record244.read_order`](../papers/relay-2026-12-27/Inside-R244/Record.lean#L109) | — | — |
| [`Record244.bounded_inference`](../papers/relay-2026-12-27/Inside-R244/Record.lean#L113) | — | — |
| [`Record244.commute`](../papers/relay-2026-12-27/Inside-R244/Record.lean#L128) | — | — |
| [`Record244.divide_once`](../papers/relay-2026-12-27/Inside-R244/Record.lean#L133) | — | — |
| [`Record244.common_return`](../papers/relay-2026-12-27/Inside-R244/Record.lean#L144) | — | — |
| [`Record244.edge_bound`](../papers/relay-2026-12-27/Inside-R244/Record.lean#L166) | — | — |
| [`Record244.small_path`](../papers/relay-2026-12-27/Inside-R244/Record.lean#L172) | Rational certificate for the norm comparison in Short. | — |
| [`Record244.sparse_loss`](../papers/relay-2026-12-27/Inside-R244/Record.lean#L201) | — | — |
| [`Record244.internal_slope`](../papers/relay-2026-12-27/Inside-R244/Record.lean#L207) | Subtract moving endpoint terms before interpreting an action slope. | — |
| [`Record244.slope_at_rest`](../papers/relay-2026-12-27/Inside-R244/Record.lean#L216) | — | — |
| [`Record244.signed_slope`](../papers/relay-2026-12-27/Inside-R244/Record.lean#L222) | — | — |
| [`Record244.total_action`](../papers/relay-2026-12-27/Inside-R244/Record.lean#L228) | — | — |
| [`Record244.time_budget`](../papers/relay-2026-12-27/Inside-R244/Record.lean#L235) | — | — |
| [`Record244.clock_remembers`](../papers/relay-2026-12-27/Inside-R244/Record.lean#L242) | — | — |
| [`Record244.no_double_reset`](../papers/relay-2026-12-27/Inside-R244/Record.lean#L248) | — | — |
| [`Record244.isolated_mode`](../papers/relay-2026-12-27/Inside-R244/Record.lean#L254) | Independent restricted modes give the endpoint rank argument. | — |
| [`Record244.slope_residual`](../papers/relay-2026-12-27/Inside-R244/Record.lean#L264) | The source action can be recovered only with endpoint data. | — |
| [`Record244.focus_sum`](../papers/relay-2026-12-27/Inside-R244/Record.lean#L268) | — | — |

## Inside-R245.Record

[Open `papers/relay-2026-12-27/Inside-R245/Record.lean`](../papers/relay-2026-12-27/Inside-R245/Record.lean) · 291 lines · [Study](../papers/relay-2026-12-27/Inside-R245/README.md) · [Compiler report](../papers/relay-2026-12-27/Inside-R245/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record245.exact_support`](../papers/relay-2026-12-27/Inside-R245/Record.lean#L37) | — | — |
| [`Record245.all_pairs`](../papers/relay-2026-12-27/Inside-R245/Record.lean#L48) | — | — |
| [`Record245.all_rectangles`](../papers/relay-2026-12-27/Inside-R245/Record.lean#L57) | — | — |
| [`Record245.principal_fails`](../papers/relay-2026-12-27/Inside-R245/Record.lean#L69) | — | — |
| [`Record245.no_real_period`](../papers/relay-2026-12-27/Inside-R245/Record.lean#L73) | — | — |
| [`Record245.dot_monotone`](../papers/relay-2026-12-27/Inside-R245/Record.lean#L75) | — | — |
| [`Record245.four_axes`](../papers/relay-2026-12-27/Inside-R245/Record.lean#L89) | — | — |
| [`Record245.additive_representatives`](../papers/relay-2026-12-27/Inside-R245/Record.lean#L97) | — | — |
| [`Record245.next_reading`](../papers/relay-2026-12-27/Inside-R245/Record.lean#L103) | — | — |
| [`Record245.moments`](../papers/relay-2026-12-27/Inside-R245/Record.lean#L114) | — | — |
| [`Record245.separation`](../papers/relay-2026-12-27/Inside-R245/Record.lean#L123) | — | — |
| [`Record245.cap_budget`](../papers/relay-2026-12-27/Inside-R245/Record.lean#L126) | — | — |
| [`Record245.mixed_test`](../papers/relay-2026-12-27/Inside-R245/Record.lean#L136) | — | — |
| [`Record245.no_phase_alias`](../papers/relay-2026-12-27/Inside-R245/Record.lean#L138) | — | — |
| [`Record245.finite_window`](../papers/relay-2026-12-27/Inside-R245/Record.lean#L155) | A finite exponential sum with nonzero bases cannot have a full block of zeros unless all earlier entries vanish. No distinctness of frequencies is needed. | — |
| [`Record245.finite_break`](../papers/relay-2026-12-27/Inside-R245/Record.lean#L194) | If two independent phase labels realize the two sign patterns along rays from an occupied point, finite spectra contradict the rectangle law. | — |
| [`Record245.rank_leak`](../papers/relay-2026-12-27/Inside-R245/Record.lean#L218) | Even for a non-Hermitian complex table, low rank forces a large reading. | — |
| [`Record245.ray_leak`](../papers/relay-2026-12-27/Inside-R245/Record.lean#L241) | Finite sums of nonzero exponential modes factor through the mode index. | — |
| [`Record245.error_test`](../papers/relay-2026-12-27/Inside-R245/Record.lean#L264) | — | — |

## Inside-R246.Record

[Open `papers/relay-2026-12-27/Inside-R246/Record.lean`](../papers/relay-2026-12-27/Inside-R246/Record.lean) · 87 lines · [Study](../papers/relay-2026-12-27/Inside-R246/README.md) · [Compiler report](../papers/relay-2026-12-27/Inside-R246/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record246.spread`](../papers/relay-2026-12-27/Inside-R246/Record.lean#L21) | — | — |
| [`Record246.spread_bounds`](../papers/relay-2026-12-27/Inside-R246/Record.lean#L24) | — | — |
| [`Record246.direction`](../papers/relay-2026-12-27/Inside-R246/Record.lean#L37) | — | — |
| [`Record246.pointwise_error`](../papers/relay-2026-12-27/Inside-R246/Record.lean#L51) | — | — |
| [`Record246.net_radius`](../papers/relay-2026-12-27/Inside-R246/Record.lean#L57) | — | — |
| [`Record246.net_inner`](../papers/relay-2026-12-27/Inside-R246/Record.lean#L61) | — | — |
| [`Record246.shell`](../papers/relay-2026-12-27/Inside-R246/Record.lean#L64) | — | — |
| [`Record246.edge_sum`](../papers/relay-2026-12-27/Inside-R246/Record.lean#L69) | — | — |
| [`Record246.endpoint_weight`](../papers/relay-2026-12-27/Inside-R246/Record.lean#L72) | — | — |

## Inside-R247.Record

[Open `papers/relay-2026-12-27/Inside-R247/Record.lean`](../papers/relay-2026-12-27/Inside-R247/Record.lean) · 263 lines · [Study](../papers/relay-2026-12-27/Inside-R247/README.md) · [Compiler report](../papers/relay-2026-12-27/Inside-R247/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record247.score_bound`](../papers/relay-2026-12-27/Inside-R247/Record.lean#L29) | — | — |
| [`Record247.level_mono`](../papers/relay-2026-12-27/Inside-R247/Record.lean#L49) | — | — |
| [`Record247.level_drop`](../papers/relay-2026-12-27/Inside-R247/Record.lean#L54) | — | — |
| [`Record247.finite_return`](../papers/relay-2026-12-27/Inside-R247/Record.lean#L62) | The success probability is compared to the unconditioned final state. | — |
| [`Record247.recoil_bound`](../papers/relay-2026-12-27/Inside-R247/Record.lean#L84) | — | — |
| [`Record247.continuous_rungs`](../papers/relay-2026-12-27/Inside-R247/Record.lean#L105) | A continuous path of usable energy suffices. No monotonicity is needed. | — |
| [`Record247.one_ray`](../papers/relay-2026-12-27/Inside-R247/Record.lean#L144) | — | — |
| [`Record247.quiet`](../papers/relay-2026-12-27/Inside-R247/Record.lean#L150) | — | — |
| [`Record247.middle`](../papers/relay-2026-12-27/Inside-R247/Record.lean#L156) | — | — |
| [`Record247.fast`](../papers/relay-2026-12-27/Inside-R247/Record.lean#L161) | — | — |
| [`Record247.recoil_identity`](../papers/relay-2026-12-27/Inside-R247/Record.lean#L168) | — | — |
| [`Record247.mismatch`](../papers/relay-2026-12-27/Inside-R247/Record.lean#L173) | — | — |
| [`Record247.restored`](../papers/relay-2026-12-27/Inside-R247/Record.lean#L176) | — | — |
| [`Record247.kinetic_payment`](../papers/relay-2026-12-27/Inside-R247/Record.lean#L179) | — | — |
| [`Record247.finite_mass`](../papers/relay-2026-12-27/Inside-R247/Record.lean#L184) | — | — |
| [`Record247.strict_witness`](../papers/relay-2026-12-27/Inside-R247/Record.lean#L193) | A common strict test direction forces pairwise obtuse vectors to be independent. | — |
| [`Record247.timing_obstruction`](../papers/relay-2026-12-27/Inside-R247/Record.lean#L224) | — | — |
| [`Record247.timing_sign`](../papers/relay-2026-12-27/Inside-R247/Record.lean#L233) | — | — |
| [`Record247.parity_flip`](../papers/relay-2026-12-27/Inside-R247/Record.lean#L240) | — | — |

## Inside-R248.Record

[Open `papers/relay-2026-12-27/Inside-R248/Record.lean`](../papers/relay-2026-12-27/Inside-R248/Record.lean) · 242 lines · [Study](../papers/relay-2026-12-27/Inside-R248/README.md) · [Compiler report](../papers/relay-2026-12-27/Inside-R248/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record248.arrival`](../papers/relay-2026-12-27/Inside-R248/Record.lean#L25) | — | — |
| [`Record248.count_escapes`](../papers/relay-2026-12-27/Inside-R248/Record.lean#L28) | — | — |
| [`Record248.test_vector`](../papers/relay-2026-12-27/Inside-R248/Record.lean#L37) | Positive vector certificate for any real symmetric nonnegative kernel. | — |
| [`Record248.lower_certificate`](../papers/relay-2026-12-27/Inside-R248/Record.lean#L66) | — | — |
| [`Record248.corrected_mode`](../papers/relay-2026-12-27/Inside-R248/Record.lean#L80) | — | — |
| [`Record248.lag_estimate`](../papers/relay-2026-12-27/Inside-R248/Record.lean#L95) | Amplitude after full blocks with a lag allowance. | — |
| [`Record248.mode_cancellation`](../papers/relay-2026-12-27/Inside-R248/Record.lean#L127) | First-order correction of a phased eigenmode gives a quadratic residual. | — |
| [`Record248.phase_loss`](../papers/relay-2026-12-27/Inside-R248/Record.lean#L138) | Scalar survival under independently repeated phase averaging. | — |
| [`Record248.endpoints`](../papers/relay-2026-12-27/Inside-R248/Record.lean#L147) | Separating uncertainty in phase from the finite width penalty. | — |
| [`Record248.paired_loss`](../papers/relay-2026-12-27/Inside-R248/Record.lean#L160) | — | — |
| [`Record248.gaussian_residue`](../papers/relay-2026-12-27/Inside-R248/Record.lean#L165) | An integer pair representing each nontrivial Gaussian integer power. | — |
| [`Record248.no_exact_plane`](../papers/relay-2026-12-27/Inside-R248/Record.lean#L177) | — | — |
| [`Record248.shared_reference`](../papers/relay-2026-12-27/Inside-R248/Record.lean#L193) | A common rebasing at the input and at each step transports through the full run. | — |
| [`Record248.shifted_link`](../papers/relay-2026-12-27/Inside-R248/Record.lean#L202) | — | — |
| [`Record248.centered_variance`](../papers/relay-2026-12-27/Inside-R248/Record.lean#L205) | — | — |
| [`Record248.paired_cosines`](../papers/relay-2026-12-27/Inside-R248/Record.lean#L219) | — | — |

## Inside-R249.Record

[Open `papers/relay-2026-12-27/Inside-R249/Record.lean`](../papers/relay-2026-12-27/Inside-R249/Record.lean) · 204 lines · [Study](../papers/relay-2026-12-27/Inside-R249/README.md) · [Compiler report](../papers/relay-2026-12-27/Inside-R249/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record249.clock_powers`](../papers/relay-2026-12-27/Inside-R249/Record.lean#L27) | The entire embedded trajectory has the scalar clock evolution. This is the algebraic intertwining needed by the Hamiltonian construction. | — |
| [`Record249.latch_weight`](../papers/relay-2026-12-27/Inside-R249/Record.lean#L38) | — | — |
| [`Record249.split_flux`](../papers/relay-2026-12-27/Inside-R249/Record.lean#L43) | Norm of an edge when translation and emission are counted together. | — |
| [`Record249.acceleration_defects`](../papers/relay-2026-12-27/Inside-R249/Record.lean#L53) | — | — |
| [`Record249.entrance_residence`](../papers/relay-2026-12-27/Inside-R249/Record.lean#L65) | — | — |
| [`Record249.deficit_to_late`](../papers/relay-2026-12-27/Inside-R249/Record.lean#L86) | — | — |
| [`Record249.critical_split`](../papers/relay-2026-12-27/Inside-R249/Record.lean#L94) | — | — |
| [`Record249.joint_success`](../papers/relay-2026-12-27/Inside-R249/Record.lean#L97) | — | — |
| [`Record249.finite_threshold`](../papers/relay-2026-12-27/Inside-R249/Record.lean#L101) | — | — |
| [`Record249.piled_history`](../papers/relay-2026-12-27/Inside-R249/Record.lean#L106) | — | — |
| [`Record249.energy_floor`](../papers/relay-2026-12-27/Inside-R249/Record.lean#L119) | — | — |
| [`Record249.discretization`](../papers/relay-2026-12-27/Inside-R249/Record.lean#L127) | — | — |
| [`Record249.clock_deficit`](../papers/relay-2026-12-27/Inside-R249/Record.lean#L138) | Error remaining after the two entrance sites have been integrated out. | — |
| [`Record249.cost_scalar`](../papers/relay-2026-12-27/Inside-R249/Record.lean#L159) | A weighted geometric-mean inequality for the discarded dimensions. | — |
| [`Record249.volume_floor`](../papers/relay-2026-12-27/Inside-R249/Record.lean#L164) | — | — |
| [`Record249.escape_count`](../papers/relay-2026-12-27/Inside-R249/Record.lean#L177) | — | — |

## Inside-R250.Record

[Open `papers/relay-2026-12-27/Inside-R250/Record.lean`](../papers/relay-2026-12-27/Inside-R250/Record.lean) · 237 lines · [Study](../papers/relay-2026-12-27/Inside-R250/README.md) · [Compiler report](../papers/relay-2026-12-27/Inside-R250/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record250.survival`](../papers/relay-2026-12-27/Inside-R250/Record.lean#L38) | Sum over all injection times, retaining only branches still hidden. | — |
| [`Record250.surviving_trace`](../papers/relay-2026-12-27/Inside-R250/Record.lean#L47) | — | — |
| [`Record250.capacity_bound`](../papers/relay-2026-12-27/Inside-R250/Record.lean#L53) | — | — |
| [`Record250.tangent`](../papers/relay-2026-12-27/Inside-R250/Record.lean#L70) | — | — |
| [`Record250.weighted`](../papers/relay-2026-12-27/Inside-R250/Record.lean#L79) | Summation by parts. Only strict changes of weight need prefix data. | — |
| [`Record250.flat_bound`](../papers/relay-2026-12-27/Inside-R250/Record.lean#L96) | The candidate y can have a long constant tail. Majorization is only required where y drops, and both totals must agree. | — |
| [`Record250.return_floor`](../papers/relay-2026-12-27/Inside-R250/Record.lean#L112) | — | — |
| [`Record250.same_axis`](../papers/relay-2026-12-27/Inside-R250/Record.lean#L123) | For a two-stage loss a\*b is forced when both occupy the same one-dimensional slot. | — |
| [`Record250.strict_overlap`](../papers/relay-2026-12-27/Inside-R250/Record.lean#L128) | — | — |
| [`Record250.reset_budget`](../papers/relay-2026-12-27/Inside-R250/Record.lean#L135) | — | — |
| [`Record250.no_click_test`](../papers/relay-2026-12-27/Inside-R250/Record.lean#L140) | — | — |
| [`Record250.rotation`](../papers/relay-2026-12-27/Inside-R250/Record.lean#L146) | A site rotation is norm preserving for all inputs. | — |
| [`Record250.programmed_null`](../papers/relay-2026-12-27/Inside-R250/Record.lean#L150) | — | — |
| [`Record250.paired_axes`](../papers/relay-2026-12-27/Inside-R250/Record.lean#L152) | — | — |
| [`Record250.cosine_pair`](../papers/relay-2026-12-27/Inside-R250/Record.lean#L154) | — | — |
| [`Record250.two_modes`](../papers/relay-2026-12-27/Inside-R250/Record.lean#L163) | Each of the two overlap weights of a two-mode device occurs twice. | — |
| [`Record250.one_extra`](../papers/relay-2026-12-27/Inside-R250/Record.lean#L170) | Two planes in three dimensions. t is the sum of their squared overlaps. | — |
| [`Record250.two_site_value`](../papers/relay-2026-12-27/Inside-R250/Record.lean#L179) | Sorted low and high escape weights of the clipped two-site step. | — |
| [`Record250.calibrated_test`](../papers/relay-2026-12-27/Inside-R250/Record.lean#L185) | — | — |
| [`Record250.geometric`](../papers/relay-2026-12-27/Inside-R250/Record.lean#L191) | Geometric-sum cancellation controls the coherent zero bin. | — |
| [`Record250.coherent_tail`](../papers/relay-2026-12-27/Inside-R250/Record.lean#L198) | — | — |
| [`Record250.coherent_reject`](../papers/relay-2026-12-27/Inside-R250/Record.lean#L208) | — | — |

## Inside-R251.Record

[Open `papers/relay-2026-12-27/Inside-R251/Record.lean`](../papers/relay-2026-12-27/Inside-R251/Record.lean) · 210 lines · [Study](../papers/relay-2026-12-27/Inside-R251/README.md) · [Compiler report](../papers/relay-2026-12-27/Inside-R251/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record251.pair_weight`](../papers/relay-2026-12-27/Inside-R251/Record.lean#L24) | — | — |
| [`Record251.balance_window`](../papers/relay-2026-12-27/Inside-R251/Record.lean#L30) | Remove all lines outside a chosen window. | — |
| [`Record251.high_fee`](../papers/relay-2026-12-27/Inside-R251/Record.lean#L39) | — | — |
| [`Record251.low_fee`](../papers/relay-2026-12-27/Inside-R251/Record.lean#L45) | — | — |
| [`Record251.missing_weight`](../papers/relay-2026-12-27/Inside-R251/Record.lean#L51) | — | — |
| [`Record251.integer_closure`](../papers/relay-2026-12-27/Inside-R251/Record.lean#L60) | — | — |
| [`Record251.speed_score`](../papers/relay-2026-12-27/Inside-R251/Record.lean#L69) | The two different measured moments force the score for every test speed. | — |
| [`Record251.exact_speed`](../papers/relay-2026-12-27/Inside-R251/Record.lean#L80) | — | — |
| [`Record251.two_velocities`](../papers/relay-2026-12-27/Inside-R251/Record.lean#L92) | — | — |
| [`Record251.no_change`](../papers/relay-2026-12-27/Inside-R251/Record.lean#L100) | — | — |
| [`Record251.passive_kicks`](../papers/relay-2026-12-27/Inside-R251/Record.lean#L105) | — | — |
| [`Record251.kick_derivative`](../papers/relay-2026-12-27/Inside-R251/Record.lean#L108) | — | — |
| [`Record251.speed_penalty`](../papers/relay-2026-12-27/Inside-R251/Record.lean#L117) | — | — |
| [`Record251.clock_mismatch`](../papers/relay-2026-12-27/Inside-R251/Record.lean#L130) | — | — |
| [`Record251.thermal_sign`](../papers/relay-2026-12-27/Inside-R251/Record.lean#L136) | Gibbs absorption factors do not need a temperature formula. | — |
| [`Record251.cubic_spread`](../papers/relay-2026-12-27/Inside-R251/Record.lean#L141) | In the cubic example the two equal-weight response speeds differ by a factor controlled by the boundary phase. | — |
| [`Record251.mixed_charges`](../papers/relay-2026-12-27/Inside-R251/Record.lean#L146) | — | — |
| [`Record251.finite_window`](../papers/relay-2026-12-27/Inside-R251/Record.lean#L148) | — | — |
| [`Record251.unchanged_first`](../papers/relay-2026-12-27/Inside-R251/Record.lean#L154) | — | — |
| [`Record251.inverse_pair`](../papers/relay-2026-12-27/Inside-R251/Record.lean#L156) | — | — |
| [`Record251.one_ratio`](../papers/relay-2026-12-27/Inside-R251/Record.lean#L165) | — | — |
| [`Record251.paired_cost`](../papers/relay-2026-12-27/Inside-R251/Record.lean#L172) | — | — |
| [`Record251.energy_cut`](../papers/relay-2026-12-27/Inside-R251/Record.lean#L180) | — | — |
