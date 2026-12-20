# Lean statements by paper

[Reading guide](README.md) · [Statement headers and audit lines](statements.csv)

**951 distinct theorem names in 80 files** across 15 of the 18 packages. The first three papers have no Lean source in these packets. The count covers this supplement only.

To check a result, follow its paper guide for the model assumptions. For packages 04–17, extract the linked ZIP and open the indicated file at the given line. Package 18 links directly to each declaration. For example, [the two-panel bound](18-boundary/Locality.lean#L124) combines information inequalities supplied as hypotheses. Its quantum entropy argument is in the [boundary study](18-boundary/README.md).

| Package | Paper guide | Files | Statements | Source |
| --- | --- | ---: | ---: | --- |
| 01 | [The sky in 28 bits](01-sky/README.md) | 0 | 0 | [ZIP](downloads/Bounded-Observer-Sky-Experiment-public.zip) |
| 02 | [The future we imagined](02-emotion/README.md) | 0 | 0 | [ZIP](downloads/Bounded-Observer-The-Emotional-Observer-public.zip) |
| 03 | [When the tide turns](03-tide/README.md) | 0 | 0 | [ZIP](downloads/Bounded-Observer-The-First-Observer-public.zip) |
| [04](#package-04) | [When matter must remember](04-matter/README.md) | 5 | 83 | [ZIP](downloads/Bounded-Observer-When-Matter-Must-Remember.zip) |
| [05](#package-05) | [The first reader](05-reader/README.md) | 5 | 68 | [ZIP](downloads/Bounded-Observer-The-First-Reader.zip) |
| [06](#package-06) | [When motion first matters](06-motion/README.md) | 1 | 11 | [ZIP](downloads/Bounded-Observer-When-Motion-First-Matters.zip) |
| [07](#package-07) | [When three can remember](07-three/README.md) | 3 | 57 | [ZIP](downloads/Bounded-Observer-When-Three-Can-Remember.zip) |
| [08](#package-08) | [What a planet can force](08-planet/README.md) | 2 | 71 | [ZIP](downloads/Bounded-Observer-What-a-Planet-Can-Force.zip) |
| [09](#package-09) | [The measure from inside](09-measure/README.md) | 9 | 129 | [ZIP](downloads/Bounded-Observer-The-Measure-From-Inside.zip) |
| [10](#package-10) | [Where the record goes](10-record/README.md) | 6 | 38 | [ZIP](downloads/Bounded-Observer-Where-the-Record-Goes.zip) |
| [11](#package-11) | [The ninth tick](11-ninth/README.md) | 9 | 72 | [ZIP](downloads/Bounded-Observer-The-Ninth-Tick.zip) |
| [12](#package-12) | [When matter answers](12-answer/README.md) | 5 | 48 | [ZIP](downloads/Bounded-Observer-When-Matter-Answers.zip) |
| [13](#package-13) | [A ruler from recoil](13-recoil/README.md) | 7 | 61 | [ZIP](downloads/Bounded-Observer-A-Ruler-From-Recoil.zip) |
| [14](#package-14) | [The second target](14-target/README.md) | 4 | 48 | [ZIP](downloads/Bounded-Observer-The-Second-Target.zip) |
| [15](#package-15) | [What a collision reveals](15-collision/README.md) | 7 | 71 | [ZIP](downloads/Bounded-Observer-What-a-Collision-Reveals.zip) |
| [16](#package-16) | [Energy in motion](16-energy/README.md) | 7 | 76 | [ZIP](downloads/Bounded-Observer-Energy-in-Motion.zip) |
| [17](#package-17) | [Signals at the edge](17-signals/README.md) | 8 | 87 | [ZIP](downloads/Bounded-Observer-Signals-at-the-Edge.zip) |
| [18](#package-18) | [The least room depends on what the boundary can do](18-boundary/README.md) | 2 | 31 | [Files](18-boundary/) |

## What was checked

For every file, this inventory compared the SHA-256 digest, theorem names in source order, declaration count and successful compiler exit recorded in its saved report. The reports name Lean 4.37.0-rc2. Of the 951 declarations, 30 have no reported axiom dependencies. The rest list only combinations of `propext`, `Classical.choice` and `Quot.sound`. Building this index reads those reports without rerunning Lean.

Most reports pin Mathlib revision `6ab08a033f29692d52a38863426c26b85ddbd89e`. In package 05 the four files in `Proof-audit.txt` use the Lean standard library. The remaining file, `Trace.lean`, imports `InsideKernel.Law`. Its separate `Trace-audit.txt` gives the dependency digest `5839b26e87418c83733501f9d321b897ec01d612d92292de918ef786fab818aa` for `Law.lean`.

There are 75 namespaces. These occur in more than one file — `Band`, `Frame`, `Modes`, `Repair`, `Response`. Use the package and file to locate the intended model. The full theorem names are unique here. Repeated earlier ZIPs embedded in later papers and imported library declarations are excluded. A shared name for a file or namespace does not imply a shared model.

Each CSV row gives the relative source and report paths, one-based lines, the written theorem header with whitespace normalized, the source digest and the reported axioms. When the archive column is populated, both paths start inside that ZIP. Otherwise they start beside this index. Section variables, notation and definitions belong to the source file. Read it before applying a statement.

The named statements cover selected implications. A successful check leaves the paper’s remaining arguments, numerical work and physical interpretation to be assessed separately.

## Package 04

[When matter must remember](04-matter/README.md) · [Download sources](downloads/Bounded-Observer-When-Matter-Must-Remember.zip) · Open `When-Matter-Must-Remember/`

### Blank.lean

18 statements · `Proof-audit.txt`

- `Blank.orient` · line 36 · report 38
- `Blank.determinant` · line 43 · report 39
- `Blank.blank_step` · line 49 · report 40
- `Blank.cone_sign` · line 59 · report 41
- `Blank.raw_cone` · line 72 · report 42
- `Blank.growth_identity` · line 87 · report 43
- `Blank.growth` · line 92 · report 44
- `Blank.cone_estimate` · line 99 · report 45
- `Blank.gain_ok` · line 109 · report 46
- `Blank.damp_cone` · line 116 · report 47
- `Blank.normalized_barrier` · line 124 · report 48
- `Blank.persistence` · line 150 · report 49
- `Blank.p_nonneg` · line 194 · report 50
- `Blank.erasure_post` · line 201 · report 51
- `Blank.post_upper` · line 217 · report 52
- `Blank.erasure_step` · line 228 · report 53
- `Blank.erasure_geometric` · line 245 · report 54
- `Blank.erasure_decay` · line 260 · report 55

### Charge.lean

26 statements · `Proof-audit.txt`

- `Charge.intact_turn` · line 36 · report 59
- `Charge.ready_turn` · line 43 · report 60
- `Charge.ready_intact` · line 46 · report 61
- `Charge.initial_quiet` · line 50 · report 62
- `Charge.between_intact` · line 55 · report 63
- `Charge.written_bounds` · line 60 · report 64
- `Charge.trace_bounds` · line 64 · report 65
- `Charge.challenge_bounds` · line 69 · report 66
- `Charge.after_write` · line 74 · report 67
- `Charge.after_blank` · line 79 · report 68
- `Charge.after_challenge` · line 84 · report 69
- `Charge.reset_ready` · line 89 · report 70
- `Charge.ready_forever` · line 97 · report 71
- `Charge.every_cycle` · line 103 · report 72
- `Charge.required` · line 114 · report 73
- `Charge.exact_requirement` · line 118 · report 74
- `Charge.no_common_value` · line 124 · report 75
- `Charge.erased_fails` · line 132 · report 76
- `Charge.wrong_sign_fails` · line 137 · report 77
- `Charge.both_swapped_fail` · line 144 · report 78
- `Charge.flip_keeps_square_and_fails` · line 149 · report 79
- `Charge.deposit_bounds` · line 163 · report 80
- `Charge.fixed_deposit` · line 169 · report 81
- `Charge.guaranteed_sign` · line 175 · report 82
- `Charge.writing_window` · line 185 · report 83
- `Charge.retention_window` · line 200 · report 84

### Modes.lean

12 statements · `Proof-audit.txt`

- `Modes.mode_change` · line 24 · report 6
- `Modes.positive_energy` · line 33 · report 7
- `Modes.sign_recorded` · line 36 · report 8
- `Modes.matched_cone` · line 40 · report 9
- `Modes.scale_cone` · line 45 · report 10
- `Modes.cone_lower` · line 51 · report 11
- `Modes.Q_bounds` · line 58 · report 12
- `Modes.matched_identity` · line 66 · report 13
- `Modes.matched_growth` · line 71 · report 14
- `Modes.matched_damped` · line 75 · report 15
- `Modes.swapped_loss` · line 83 · report 16
- `Modes.swapped_damped` · line 89 · report 17

### Persistence.lean

14 statements · `Proof-audit.txt`

- `Modes.cutoff_pos` · line 31 · report 21
- `Modes.energy_nonneg` · line 35 · report 22
- `Modes.scale_Q` · line 38 · report 23
- `Modes.scale_energy` · line 42 · report 24
- `Modes.factor_ok` · line 57 · report 25
- `Modes.orbit_follows` · line 72 · report 26
- `Modes.normalized_barrier` · line 82 · report 27
- `Modes.matched_step` · line 97 · report 28
- `Modes.persistence` · line 110 · report 29
- `Modes.uniform_floor` · line 122 · report 30
- `Modes.normalized_factor_bound` · line 129 · report 31
- `Modes.swapped_step` · line 133 · report 32
- `Modes.geometric_decay` · line 142 · report 33
- `Modes.decay_to_zero` · line 152 · report 34

### Storage.lean

13 statements · `Proof-audit.txt`

- `Storage.both_stores` · line 16 · report 88
- `Storage.low_iff` · line 20 · report 89
- `Storage.high_iff` · line 27 · report 90
- `Storage.viable_iff` · line 38 · report 91
- `Storage.low_phase` · line 47 · report 92
- `Storage.high_phase` · line 51 · report 93
- `Storage.persistent_iff` · line 55 · report 94
- `Storage.return_and_repeat` · line 63 · report 95
- `Storage.common_iff` · line 70 · report 96
- `Storage.swapped` · line 80 · report 97
- `Storage.boundary_offsets` · line 85 · report 98
- `Storage.overlap_iff` · line 92 · report 99
- `Storage.many_iff` · line 103 · report 100

## Package 05

[The first reader](05-reader/README.md) · [Download sources](downloads/Bounded-Observer-The-First-Reader.zip) · Open `The-First-Reader/`

### Arrival.lean

29 statements · `Proof-audit.txt`

- `Arrival.split` · line 18 · report 32
- `Arrival.agree` · line 27 · report 33
- `Arrival.mono` · line 34 · report 34
- `Arrival.constant` · line 42 · report 35
- `Arrival.extend` · line 48 · report 36
- `Arrival.add` · line 53 · report 37
- `Arrival.transpose` · line 59 · report 38
- `Arrival.shares` · line 73 · report 39
- `Arrival.load_grows` · line 104 · report 40
- `Arrival.binary` · line 111 · report 41
- `Arrival.full_row` · line 122 · report 42
- `Arrival.across` · line 137 · report 43
- `Arrival.enough` · line 147 · report 44
- `Arrival.must_have` · line 169 · report 45
- `Arrival.take_slots` · line 191 · report 46
- `Arrival.matches_counts` · line 199 · report 47
- `Arrival.avoids_all_windows` · line 224 · report 48
- `Arrival.avoidance_iff` · line 235 · report 49
- `Arrival.noclip` · line 243 · report 50
- `Arrival.force_iff` · line 256 · report 51
- `Arrival.reader_by_deadline` · line 279 · report 52
- `Arrival.fixed_window` · line 291 · report 53
- `Arrival.robust_iff` · line 311 · report 54
- `Arrival.no_common_action` · line 339 · report 55
- `Arrival.exposure_iff` · line 343 · report 56
- `Arrival.flipped_fails` · line 348 · report 57
- `Arrival.zeroed_fails` · line 353 · report 58
- `Arrival.response_iff` · line 362 · report 59
- `Arrival.response_forced_iff` · line 370 · report 60

### Join.lean

9 statements · `Proof-audit.txt`

- `Join.cover` · line 20 · report 64
- `Join.lower` · line 36 · report 65
- `Join.interval_count` · line 46 · report 66
- `Join.block_count` · line 60 · report 67
- `Join.prefix_union` · line 66 · report 68
- `Join.tail_count` · line 73 · report 69
- `Join.equal_counts` · line 81 · report 70
- `Join.block_pass` · line 88 · report 71
- `Join.attain` · line 101 · report 72

### Lower.lean

5 statements · `Proof-audit.txt`

- `Lower.impossible` · line 15 · report 24
- `Lower.twenty_fails` · line 28 · report 25
- `Lower.flip_drains` · line 31 · report 26
- `Lower.lost_by_seven` · line 35 · report 27
- `Lower.missing_cue` · line 45 · report 28

### Reader.lean

15 statements · `Proof-audit.txt`

- `Reader.drop_unknown` · line 33 · report 6
- `Reader.bounds` · line 37 · report 7
- `Reader.learns_sign` · line 47 · report 8
- `Reader.hit_gain` · line 51 · report 9
- `Reader.probe_cost` · line 55 · report 10
- `Reader.step_bound` · line 69 · report 11
- `Reader.first_ok` · line 94 · report 12
- `Reader.paid` · line 100 · report 13
- `Reader.invariant` · line 113 · report 14
- `Reader.never_empty` · line 124 · report 15
- `Reader.by_twenty` · line 131 · report 16
- `Reader.capped_step` · line 140 · report 17
- `Reader.weak_unresolved` · line 146 · report 18
- `Reader.strong_exposed` · line 151 · report 19
- `Reader.rescue` · line 157 · report 20

### Trace.lean

10 statements · `Trace-audit.txt`

- `Initial.ordinary` · line 12 · report 6
- `Initial.all_traces` · line 30 · report 7
- `Initial.other_law` · line 35 · report 8
- `Initial.gate_fixed` · line 45 · report 9
- `Initial.first_hits` · line 55 · report 10
- `Initial.second_zero_column` · line 59 · report 11
- `Initial.second_stays` · line 65 · report 12
- `Initial.second_misses` · line 73 · report 13
- `Initial.prepared_value` · line 80 · report 14
- `Initial.prepared_separates` · line 84 · report 15

## Package 06

[When motion first matters](06-motion/README.md) · [Download sources](downloads/Bounded-Observer-When-Motion-First-Matters.zip) · Open `When-Motion-First-Matters/`

### Traps.lean

11 statements · `Proof-audit.txt`

- `Traps.high_gain` · line 37 · report 6
- `Traps.low_gain` · line 48 · report 7
- `Traps.high_mass` · line 59 · report 8
- `Traps.low_mass` · line 72 · report 9
- `Traps.high_angle` · line 83 · report 10
- `Traps.low_angle` · line 110 · report 11
- `Traps.high_step` · line 125 · report 12
- `Traps.low_step` · line 132 · report 13
- `Traps.high_forever` · line 144 · report 14
- `Traps.low_forever` · line 153 · report 15
- `Traps.decay_to_zero` · line 166 · report 16

## Package 07

[When three can remember](07-three/README.md) · [Download sources](downloads/Bounded-Observer-When-Three-Can-Remember.zip) · Open `When-Three-Can-Remember/`

### Assembly.lean

15 statements · `Proof-audit.txt`

- `Assembly.decompose` · line 26 · report 6
- `Assembly.nonnegative` · line 32 · report 7
- `Assembly.negative_mode` · line 38 · report 8
- `Assembly.psd_iff` · line 43 · report 9
- `Assembly.pair_lower` · line 50 · report 10
- `Assembly.pair_nonnegative` · line 56 · report 11
- `Assembly.cell_square` · line 60 · report 12
- `Assembly.cell_lower` · line 66 · report 13
- `Assembly.pair_total_lower` · line 71 · report 14
- `Assembly.total_lower` · line 78 · report 15
- `Assembly.total_nonnegative` · line 84 · report 16
- `Assembly.example_negative` · line 90 · report 17
- `Assembly.cell_choice` · line 96 · report 18
- `Assembly.small_displacement` · line 112 · report 19
- `Assembly.negative_iff` · line 127 · report 20

### Load.lean

11 statements · `Proof-audit.txt`

- `Load.clear_du` · line 23 · report 24
- `Load.half_square` · line 31 · report 25
- `Load.quarter_square` · line 34 · report 26
- `Load.dp_lower` · line 37 · report 27
- `Load.dp_top` · line 43 · report 28
- `Load.du_lower_strong` · line 47 · report 29
- `Load.du_lower` · line 56 · report 30
- `Load.du_top` · line 61 · report 31
- `Load.dp_base` · line 69 · report 32
- `Load.du_base` · line 75 · report 33
- `Load.wrong_direction` · line 85 · report 34

### Onset.lean

31 statements · `Proof-audit.txt`

- `Onset.denom` · line 25 · report 38
- `Onset.completed_square` · line 28 · report 39
- `Onset.reply_value` · line 36 · report 40
- `Onset.reply_minimizes` · line 41 · report 41
- `Onset.reply_strict` · line 47 · report 42
- `Onset.energy_bound` · line 54 · report 43
- `Onset.sharp_bound` · line 62 · report 44
- `Onset.reversed_bound` · line 68 · report 45
- `Onset.g_rewrite` · line 73 · report 46
- `Onset.g_factor` · line 80 · report 47
- `Onset.above_critical` · line 87 · report 48
- `Onset.below_critical` · line 93 · report 49
- `Onset.coefficient_pos` · line 101 · report 50
- `Onset.threshold` · line 105 · report 51
- `Onset.order_iff` · line 111 · report 52
- `Onset.optimum_exists` · line 121 · report 53
- `Onset.gap` · line 133 · report 54
- `Onset.unique_minimum` · line 143 · report 55
- `Onset.barrier` · line 150 · report 56
- `Onset.tilt_nonneg` · line 161 · report 57
- `Onset.unit_sum` · line 164 · report 58
- `Onset.moments` · line 172 · report 59
- `Onset.uniform_coordinates` · line 182 · report 60
- `Onset.negative_energy_iff` · line 199 · report 61
- `Onset.optimum_attained` · line 218 · report 62
- `Onset.local_square` · line 245 · report 63
- `Onset.local_rigidity` · line 251 · report 64
- `Onset.local_lower` · line 268 · report 65
- `Onset.two_boundary` · line 274 · report 66
- `Onset.two_nonnegative` · line 277 · report 67
- `Onset.three_negative` · line 284 · report 68

## Package 08

[What a planet can force](08-planet/README.md) · [Download sources](downloads/Bounded-Observer-What-a-Planet-Can-Force.zip) · Open `What-a-Planet-Can-Force/`

### Drive.lean

39 statements · `Proof-audit.txt`

- `Drive.center_bound` · line 23 · report 6
- `Drive.pair_identity` · line 30 · report 7
- `Drive.square_bound` · line 37 · report 8
- `Drive.pair_bound` · line 41 · report 9
- `Drive.pair_conservative` · line 47 · report 10
- `Drive.difference_rhs` · line 52 · report 11
- `Drive.range_rate` · line 56 · report 12
- `Drive.free_bounds` · line 67 · report 13
- `Drive.stuck_bounds` · line 75 · report 14
- `Drive.weights_bootstrap` · line 80 · report 15
- `Drive.weights_refined` · line 83 · report 16
- `Drive.weighted_sum` · line 86 · report 17
- `Drive.speed_bound` · line 92 · report 18
- `Drive.range_norm` · line 98 · report 19
- `Drive.filter_norm` · line 105 · report 20
- `Drive.range_square` · line 109 · report 21
- `Drive.filter_square` · line 114 · report 22
- `Drive.bootstrap` · line 119 · report 23
- `Drive.prefix_bound` · line 124 · report 24
- `Drive.prefix_stronger` · line 132 · report 25
- `Drive.contact` · line 140 · report 26
- `Drive.contact_stronger` · line 144 · report 27
- `Drive.score_identity` · line 150 · report 28
- `Drive.capacity` · line 155 · report 29
- `Drive.boundary` · line 161 · report 30
- `Drive.sup_filter` · line 177 · report 31
- `Drive.motion_bound` · line 180 · report 32
- `Drive.span_floor` · line 185 · report 33
- `Drive.score_upper` · line 189 · report 34
- `Drive.no_onset` · line 196 · report 35
- `Drive.excursion_spread` · line 202 · report 36
- `Drive.excursion_return` · line 207 · report 37
- `Drive.excursion_guard` · line 213 · report 38
- `Drive.perturbed_spread` · line 220 · report 39
- `Drive.perturbed_filter` · line 228 · report 40
- `Drive.perturbed_comparison` · line 233 · report 41
- `Drive.perturbed_bootstrap` · line 238 · report 42
- `Drive.perturbed_prefix` · line 243 · report 43
- `Drive.perturbed_contact` · line 251 · report 44

### Link.lean

32 statements · `Proof-audit.txt`

- `Link.weight_sum` · line 20 · report 48
- `Link.upper_tilt` · line 22 · report 49
- `Link.reflection` · line 26 · report 50
- `Link.force_limit` · line 30 · report 51
- `Link.displacement_row` · line 36 · report 52
- `Link.small_motion` · line 38 · report 53
- `Link.initial_delay` · line 43 · report 54
- `Link.tilt_retention` · line 48 · report 55
- `Link.displacement_floor` · line 55 · report 56
- `Link.matched_cubic` · line 61 · report 57
- `Link.drift_quarter` · line 67 · report 58
- `Link.cross_product` · line 69 · report 59
- `Link.partials` · line 74 · report 60
- `Link.jacobian_rows` · line 84 · report 61
- `Link.comparison_input` · line 87 · report 62
- `Link.comparison_coefficient` · line 91 · report 63
- `Link.kappa_change` · line 94 · report 64
- `Link.product_difference` · line 96 · report 65
- `Link.average_correction` · line 99 · report 66
- `Link.blind_failure` · line 105 · report 67
- `Link.preparation` · line 112 · report 68
- `Link.upper_faces` · line 120 · report 69
- `Link.upper_face_rate` · line 126 · report 70
- `Link.lower_displacement_face` · line 133 · report 71
- `Link.lower_tilt_face` · line 138 · report 72
- `Link.matched_entry` · line 143 · report 73
- `Link.continuous_rate` · line 146 · report 74
- `Link.continuous_contact` · line 155 · report 75
- `Link.informed_upper` · line 163 · report 76
- `Link.informed_derivative` · line 170 · report 77
- `Link.weak_right_force` · line 175 · report 78
- `Link.weak_right_delay` · line 180 · report 79

## Package 09

[The measure from inside](09-measure/README.md) · [Download sources](downloads/Bounded-Observer-The-Measure-From-Inside.zip) · Open `The-Measure-From-Inside/`

### Access.lean

11 statements · `Proof-audit.txt`

- `Access.product_induction` · line 14 · report 133
- `Access.product_deficit` · line 19 · report 134
- `Access.witness_sufficient` · line 23 · report 135
- `Access.witness_circle` · line 38 · report 136
- `Access.signed_weights_exist` · line 42 · report 137
- `Access.avg_unit` · line 59 · report 138
- `Access.avg_le` · line 61 · report 139
- `Access.avg_abs` · line 76 · report 140
- `Access.four_points` · line 92 · report 141
- `Access.witness_bound` · line 99 · report 142
- `Access.finite_calls` · line 121 · report 143

### Common.lean

11 statements · `Proof-audit.txt`

- `Common.gram_purity` · line 10 · report 102
- `Common.leading_controls` · line 14 · report 103
- `Common.defect_lower_bound` · line 22 · report 104
- `Common.defect_zero` · line 26 · report 105
- `Common.mixed_purity` · line 38 · report 106
- `Common.balanced_example` · line 42 · report 107
- `Common.marginal` · line 44 · report 108
- `Common.equal_reading_chance` · line 47 · report 109
- `Common.disjoint_success` · line 49 · report 110
- `Common.half_support_penalty` · line 52 · report 111
- `Common.coherent_control` · line 55 · report 112

### Finite.lean

14 statements · `Proof-audit.txt`

- `FiniteRoute.pauli_pair` · line 10 · report 116
- `FiniteRoute.norm_error` · line 14 · report 117
- `FiniteRoute.defect_error` · line 19 · report 118
- `FiniteRoute.leading_minor` · line 22 · report 119
- `FiniteRoute.split_defect` · line 26 · report 120
- `FiniteRoute.balanced_miss` · line 29 · report 121
- `FiniteRoute.eleven_trials` · line 32 · report 122
- `FiniteRoute.sign_formula` · line 34 · report 123
- `FiniteRoute.common_source` · line 37 · report 124
- `FiniteRoute.charge_overlap` · line 40 · report 125
- `FiniteRoute.approximate_overlap` · line 43 · report 126
- `FiniteRoute.hazard_bias` · line 46 · report 127
- `FiniteRoute.equal_control` · line 49 · report 128
- `FiniteRoute.vote_gain` · line 52 · report 129

### Frame.lean

14 statements · `Proof-audit.txt`

- `Frame.determinant_interval` · line 16 · report 76
- `Frame.projected_modes` · line 19 · report 77
- `Frame.diagonal_unique` · line 29 · report 78
- `Frame.diagonal_exists` · line 40 · report 79
- `Frame.off_diagonal` · line 50 · report 80
- `Frame.rejected` · line 57 · report 81
- `Frame.five_rays` · line 66 · report 82
- `Frame.four_rays_pair` · line 73 · report 83
- `Frame.scalar_clock` · line 76 · report 84
- `Frame.separate_scale` · line 82 · report 85
- `Frame.compose_shifts` · line 85 · report 86
- `Frame.raw_sum_fails` · line 88 · report 87
- `Frame.null_clock` · line 94 · report 88
- `Frame.aperture` · line 98 · report 89

### Gravity.lean

6 statements · `Proof-audit.txt`

- `Gravity.mixed_partials` · line 69 · report 93
- `Gravity.mixed_excluded` · line 147 · report 94
- `Gravity.hidden_at_eight` · line 154 · report 95
- `Gravity.charged_slope` · line 160 · report 96
- `Gravity.missed_oblique` · line 168 · report 97
- `Gravity.four_directions` · line 179 · report 98

### Matter.lean

24 statements · `Proof-audit.txt`

- `Matter.erased_alternates` · line 25 · report 33
- `Matter.erased_root` · line 44 · report 34
- `Matter.complement_even` · line 49 · report 35
- `Matter.half_mass` · line 52 · report 36
- `Matter.parity_loss` · line 57 · report 37
- `Matter.cubic_obstruction` · line 60 · report 38
- `Matter.sum_two_three` · line 63 · report 39
- `Matter.sum_one_four` · line 67 · report 40
- `Matter.balanced_products` · line 71 · report 41
- `Matter.small_sine_factor` · line 75 · report 42
- `Matter.balanced_gap` · line 78 · report 43
- `Matter.rival_gap` · line 81 · report 44
- `Matter.dimension_step` · line 85 · report 45
- `Matter.gap_ratio` · line 88 · report 46
- `Matter.stability_constant` · line 92 · report 47
- `Matter.trace_free_ratio` · line 97 · report 48
- `Matter.momentum_checks` · line 104 · report 49
- `Matter.normalized_fifth` · line 109 · report 50
- `Matter.triangle_product` · line 113 · report 51
- `Matter.triangle_bound` · line 119 · report 52
- `Matter.heron_identity` · line 130 · report 53
- `Matter.average_cross_upper` · line 134 · report 54
- `Matter.large_family_gap` · line 140 · report 55
- `Matter.family_bound` · line 148 · report 56

### Phases.lean

13 statements · `Proof-audit.txt`

- `Phases.repeated_pair` · line 17 · report 60
- `Phases.support_transfer` · line 22 · report 61
- `Phases.absolute_transfer` · line 32 · report 62
- `Phases.two_product_cycle` · line 37 · report 63
- `Phases.output_cycle` · line 47 · report 64
- `Phases.pinned_coefficient` · line 53 · report 65
- `Phases.gauge_path` · line 56 · report 66
- `Phases.gauge_path_units` · line 61 · report 67
- `Phases.adjacent_orbits` · line 64 · report 68
- `Phases.orbit_solution` · line 78 · report 69
- `Phases.orbit_unit` · line 84 · report 70
- `Phases.trace_zero_diagonal` · line 87 · report 71
- `Phases.two_adjacent_needed` · line 92 · report 72

### Quantum.lean

24 statements · `Proof-audit.txt`

- `Quantum.swapFirst` · line 34 · report 6
- `Quantum.echo_single` · line 37 · report 7
- `Quantum.echo_K` · line 42 · report 8
- `Quantum.symmetric` · line 47 · report 9
- `Quantum.recurrence` · line 52 · report 10
- `Quantum.triple` · line 64 · report 11
- `Quantum.four` · line 71 · report 12
- `Quantum.minor` · line 82 · report 13
- `Quantum.diagonal_zero` · line 87 · report 14
- `Quantum.split_pivot` · line 92 · report 15
- `Quantum.factor` · line 100 · report 16
- `Quantum.recovered` · line 121 · report 17
- `Quantum.square_bright` · line 135 · report 18
- `Quantum.bright_re` · line 140 · report 19
- `Quantum.bright_slope` · line 143 · report 20
- `Quantum.bright_im` · line 168 · report 21
- `Quantum.separate_re` · line 174 · report 22
- `Quantum.amplified_score` · line 187 · report 23
- `Quantum.split_forbidden` · line 200 · report 24
- `Quantum.split_recovery` · line 212 · report 25
- `Quantum.split_if_negative` · line 222 · report 26
- `Quantum.pair_signature` · line 239 · report 27
- `Quantum.three_score_obstruction` · line 242 · report 28
- `Quantum.sharp_error` · line 254 · report 29

### Web.lean

12 statements · `Proof-audit.txt`

- `Web.every_cut_cancels` · line 12 · report 147
- `Web.obstruction` · line 18 · report 148
- `Web.each_error` · line 26 · report 149
- `Web.two_partners` · line 32 · report 150
- `Web.prefix_relation` · line 37 · report 151
- `Web.square_witness` · line 42 · report 152
- `Web.square_sharp` · line 45 · report 153
- `Web.ball_gap` · line 51 · report 154
- `Web.ball_sharp` · line 55 · report 155
- `Web.odd_even_test` · line 61 · report 156
- `Web.phase_square` · line 66 · report 157
- `Web.same_weights` · line 69 · report 158

## Package 10

[Where the record goes](10-record/README.md) · [Download sources](downloads/Bounded-Observer-Where-the-Record-Goes.zip) · Open `Where-the-Record-Goes/`

### Angle.lean

5 statements · `Proof-audit.txt`

- `Angle.even_unit` · line 19 · report 47
- `Angle.one_term` · line 28 · report 48
- `Angle.first_coefficient` · line 40 · report 49
- `Angle.nonvanishing` · line 53 · report 50
- `Angle.split_modes` · line 71 · report 51

### Cone.lean

4 statements · `Proof-audit.txt`

- `EchoCone.descend` · line 9 · report 16
- `EchoCone.count` · line 19 · report 17
- `EchoCone.higher` · line 31 · report 18
- `EchoCone.plane` · line 46 · report 19

### Forward.lean

6 statements · `Proof-audit.txt`

- `Forward.branch_sum` · line 14 · report 23
- `Forward.prior_cut` · line 24 · report 24
- `Forward.adaptive_step` · line 33 · report 25
- `Forward.extra_resource` · line 40 · report 26
- `Forward.cut_penalty` · line 48 · report 27
- `Forward.robust_sum` · line 56 · report 28

### Front.lean

7 statements · `Proof-audit.txt`

- `Front.even_empty` · line 15 · report 6
- `Front.parity_append` · line 24 · report 7
- `Front.lone` · line 32 · report 8
- `Front.upper` · line 66 · report 9
- `Front.hits` · line 85 · report 10
- `Front.shift_iff` · line 109 · report 11
- `Front.every_face` · line 137 · report 12

### PhaseLoss.lean

12 statements · `Proof-audit.txt`

- `PhaseLoss.determinant` · line 13 · report 32
- `PhaseLoss.trace_sum` · line 16 · report 33
- `PhaseLoss.straddle` · line 18 · report 34
- `PhaseLoss.spectral_extremes` · line 33 · report 35
- `PhaseLoss.purity_gap` · line 49 · report 36
- `PhaseLoss.sign_echo` · line 54 · report 37
- `PhaseLoss.sign_decision` · line 56 · report 38
- `PhaseLoss.obstruction` · line 63 · report 39
- `PhaseLoss.minimax_shift` · line 70 · report 40
- `PhaseLoss.reconstruct_degree` · line 76 · report 41
- `PhaseLoss.reconstruct_pair` · line 82 · report 42
- `PhaseLoss.stable_failure` · line 84 · report 43

### Ruler.lean

4 statements · `Proof-audit.txt`

- `Ruler.crease` · line 9 · report 55
- `Ruler.residual` · line 18 · report 56
- `Ruler.fails` · line 25 · report 57
- `Ruler.axis` · line 39 · report 58

## Package 11

[The ninth tick](11-ninth/README.md) · [Download sources](downloads/Bounded-Observer-The-Ninth-Tick.zip) · Open `The-Ninth-Tick/`

### Carrier.lean

10 statements · `Proof-audit.txt`

- `Carrier.step_balance` · line 30 · report 6
- `Carrier.balance` · line 36 · report 7
- `Carrier.nonnegative` · line 41 · report 8
- `Carrier.decreases` · line 47 · report 9
- `Carrier.first_escape` · line 50 · report 10
- `Carrier.survival24` · line 54 · report 11
- `Carrier.survival100` · line 57 · report 12
- `Carrier.guess` · line 63 · report 13
- `Carrier.blind` · line 72 · report 14
- `Carrier.robust` · line 75 · report 15

### Clock.lean

4 statements · `Proof-audit.txt`

- `Wait.accumulate` · line 12 · report 70
- `Wait.duplicate_bound` · line 24 · report 71
- `Wait.queue` · line 36 · report 72
- `Wait.frequency_sum` · line 47 · report 73

### Lifetime.lean

4 statements · `Proof-audit.txt`

- `Residence.weighted` · line 13 · report 19
- `Residence.sum_rule` · line 25 · report 20
- `Residence.lifetime` · line 36 · report 21
- `Residence.tail_bound` · line 56 · report 22

### Ninth.lean

5 statements · `Proof-audit.txt`

- `Ninth.only_two` · line 10 · report 97
- `Ninth.phase_bound` · line 27 · report 98
- `Ninth.order_contrast` · line 31 · report 99
- `Ninth.five` · line 35 · report 100
- `Ninth.four` · line 36 · report 101

### Repair.lean

10 statements · `Proof-audit.txt`

- `Repair.norm_one` · line 11 · report 57
- `Repair.leg_bound` · line 16 · report 58
- `Repair.cross_square` · line 22 · report 59
- `Repair.cross_bound` · line 29 · report 60
- `Repair.xy_floor` · line 35 · report 61
- `Repair.interpolate` · line 45 · report 62
- `Repair.pole_lower` · line 48 · report 63
- `Repair.pair_error` · line 58 · report 64
- `Repair.linear_floor` · line 63 · report 65
- `Repair.clock_balance` · line 67 · report 66

### Resource.lean

16 statements · `Proof-audit.txt`

- `Resource.recover` · line 62 · report 26
- `Resource.exact_capacity` · line 65 · report 27
- `Resource.tape_count` · line 80 · report 28
- `Resource.full_recall` · line 88 · report 29
- `Resource.xor_reuses` · line 95 · report 30
- `Resource.overwrite_error` · line 98 · report 31
- `Resource.xor_uncorrected` · line 101 · report 32
- `Resource.finite_permutation_quotient` · line 104 · report 33
- `Resource.spectral_budget` · line 112 · report 34
- `Resource.actual_error` · line 135 · report 35
- `Resource.reverse_lane` · line 140 · report 36
- `Resource.gap_step` · line 144 · report 37
- `Resource.gap_read` · line 150 · report 38
- `Resource.upstream` · line 157 · report 39
- `Resource.reconstruct` · line 165 · report 40
- `Resource.preserved` · line 179 · report 41

### Source.lean

8 statements · `Proof-audit.txt`

- `Response.symmetric` · line 24 · report 86
- `Response.calibration` · line 28 · report 87
- `Response.beam` · line 33 · report 88
- `Response.six` · line 42 · report 89
- `Response.one_channel` · line 56 · report 90
- `Response.metric_charge` · line 66 · report 91
- `Response.affine` · line 69 · report 92
- `Response.three_types` · line 72 · report 93

### Stretch.lean

6 statements · `Proof-audit.txt`

- `StretchAudit.common_mass_unit` · line 9 · report 77
- `StretchAudit.split_compact` · line 15 · report 78
- `StretchAudit.flux_beta` · line 21 · report 79
- `StretchAudit.bending_clock` · line 25 · report 80
- `StretchAudit.schwarzschild_response` · line 30 · report 81
- `StretchAudit.second_bend` · line 35 · report 82

### Wave.lean

9 statements · `Proof-audit.txt`

- `Wave.pauli_identity` · line 10 · report 45
- `Wave.four_probabilities` · line 14 · report 46
- `Wave.node_square` · line 20 · report 47
- `Wave.node_zero` · line 26 · report 48
- `Wave.velocity_bound` · line 31 · report 49
- `Wave.velocity_uniform` · line 37 · report 50
- `Wave.corner_factor` · line 42 · report 51
- `Wave.trace_variance` · line 46 · report 52
- `Wave.clock_deficit` · line 50 · report 53

## Package 12

[When matter answers](12-answer/README.md) · [Download sources](downloads/Bounded-Observer-When-Matter-Answers.zip) · Open `When-Matter-Answers/`

### Field.lean

7 statements · `Proof-audit.txt`

- `StaggeredField.reversible` · line 12 · report 6
- `StaggeredField.work` · line 18 · report 7
- `StaggeredField.split` · line 23 · report 8
- `StaggeredField.lower_bound` · line 28 · report 9
- `StaggeredField.group_speed` · line 33 · report 10
- `StaggeredField.trace_response` · line 38 · report 11
- `StaggeredField.front` · line 41 · report 12

### Launch.lean

16 statements · `Proof-audit.txt`

- `Launch.normal_inverse` · line 31 · report 16
- `Launch.latch_inverse` · line 35 · report 17
- `Launch.armed_inverse` · line 39 · report 18
- `Launch.armed_forward` · line 44 · report 19
- `Launch.write_flag` · line 49 · report 20
- `Launch.keep_return` · line 52 · report 21
- `Launch.release_difference` · line 56 · report 22
- `Launch.wrong_flag` · line 60 · report 23
- `Launch.early_activation` · line 63 · report 24
- `Launch.before_first_lap` · line 66 · report 25
- `Launch.time_recovery` · line 73 · report 26
- `Launch.phase_after_launch` · line 80 · report 27
- `Launch.captured_mass` · line 99 · report 28
- `Launch.partial_sum_cap` · line 108 · report 29
- `Launch.norm_balance` · line 118 · report 30
- `Launch.actuator_tick_eight` · line 121 · report 31

### Mirror.lean

9 statements · `Proof-audit.txt`

- `Mirror.sandwich` · line 10 · report 35
- `Mirror.mass_monotone` · line 16 · report 36
- `Mirror.strict_mass` · line 19 · report 37
- `Mirror.gap_sum` · line 22 · report 38
- `Mirror.telescope` · line 26 · report 39
- `Mirror.transfer` · line 28 · report 40
- `Mirror.symmetric` · line 34 · report 41
- `Mirror.conserved` · line 38 · report 42
- `Mirror.transverse` · line 49 · report 43

### Response.lean

10 statements · `Proof-audit.txt`

- `Response.relation` · line 20 · report 47
- `Response.crossing_sum` · line 39 · report 48
- `Response.uniform` · line 47 · report 49
- `Response.wave_unique` · line 56 · report 50
- `Response.variance_price` · line 65 · report 51
- `Response.saturation` · line 69 · report 52
- `Response.next_tick` · line 75 · report 53
- `Response.channel_error` · line 78 · report 54
- `Response.diagonal_reflection` · line 81 · report 55
- `Response.trace_direction` · line 87 · report 56

### Ward.lean

6 statements · `Proof-audit.txt`

- `Ward.projector_contrast` · line 8 · report 60
- `Ward.elastic_failure` · line 12 · report 61
- `Ward.slope_bound` · line 17 · report 62
- `Ward.curl_zero` · line 21 · report 63
- `Ward.spin_adjust` · line 24 · report 64
- `Ward.transpose_defect` · line 27 · report 65

## Package 13

[A ruler from recoil](13-recoil/README.md) · [Download sources](downloads/Bounded-Observer-A-Ruler-From-Recoil.zip) · Open `A-Ruler-From-Recoil/`

### Band.lean

7 statements · `Proof-audit.txt`

- `Band.parameter` · line 11 · report 6
- `Band.independent` · line 18 · report 7
- `Band.erase` · line 26 · report 8
- `Band.probe_error` · line 31 · report 9
- `Band.degree_four` · line 40 · report 10
- `Band.orientation` · line 42 · report 11
- `Band.static_wave` · line 46 · report 12

### Collision.lean

8 statements · `Proof-audit.txt`

- `Collision.all_lines` · line 15 · report 16
- `Collision.normals` · line 51 · report 17
- `Collision.massless_sign` · line 59 · report 18
- `Collision.centered` · line 63 · report 19
- `Collision.proper_time` · line 67 · report 20
- `Collision.charge_balance` · line 70 · report 21
- `Collision.reaction_offsets` · line 75 · report 22
- `Collision.rounding` · line 79 · report 23

### Interior.lean

12 statements · `Proof-audit.txt`

- `Interior.radial_metric` · line 16 · report 27
- `Interior.radial_derivative` · line 20 · report 28
- `Interior.time_equation` · line 24 · report 29
- `Interior.radial_equation` · line 28 · report 30
- `Interior.angular_equation` · line 32 · report 31
- `Interior.pressure_derivative` · line 36 · report 32
- `Interior.enthalpy` · line 40 · report 33
- `Interior.barotropic` · line 44 · report 34
- `Interior.sound` · line 49 · report 35
- `Interior.komar` · line 54 · report 36
- `Interior.denominator_growth` · line 59 · report 37
- `Interior.radial_certificate` · line 64 · report 38

### Mass.lean

10 statements · `Proof-audit.txt`

- `Mass.cut_identity` · line 15 · report 42
- `Mass.gradient_pair` · line 19 · report 43
- `Mass.shell` · line 21 · report 44
- `Mass.minimum` · line 30 · report 45
- `Mass.fixed_state` · line 41 · report 46
- `Mass.static_energy` · line 44 · report 47
- `Mass.radial_identity` · line 50 · report 48
- `Mass.angular_difference` · line 56 · report 49
- `Mass.ratio_hull` · line 60 · report 50
- `Mass.resolved` · line 76 · report 51

### Readout.lean

9 statements · `Proof-audit.txt`

- `Readout.front_mass` · line 10 · report 55
- `Readout.local_bias` · line 15 · report 56
- `Readout.trace_pair` · line 18 · report 57
- `Readout.squared_fidelity` · line 22 · report 58
- `Readout.determinant_loss` · line 25 · report 59
- `Readout.block_population` · line 29 · report 60
- `Readout.pure_pair_overlap` · line 32 · report 61
- `Readout.loss_inner` · line 35 · report 62
- `Readout.adaptive_step` · line 39 · report 63

### Recoil.lean

6 statements · `Proof-audit.txt`

- `Recoil.projected` · line 11 · report 67
- `Recoil.virtual_step` · line 17 · report 68
- `Recoil.rotation` · line 28 · report 69
- `Recoil.exact_jump` · line 34 · report 70
- `Recoil.nonzero_exchange` · line 38 · report 71
- `Recoil.incompatible` · line 42 · report 72

### Screen.lean

9 statements · `Proof-audit.txt`

- `Screen.conserved_split` · line 11 · report 76
- `Screen.static_inertia_polynomial` · line 16 · report 77
- `Screen.lapse` · line 24 · report 78
- `Screen.shift_longitudinal` · line 29 · report 79
- `Screen.shift_transverse` · line 34 · report 80
- `Screen.plane_trace` · line 39 · report 81
- `Screen.longitudinal` · line 42 · report 82
- `Screen.rotation` · line 47 · report 83
- `Screen.energy` · line 50 · report 84

## Package 14

[The second target](14-target/README.md) · [Download sources](downloads/Bounded-Observer-The-Second-Target.zip) · Open `The-Second-Target/`

### Flux.lean

14 statements · `Proof-audit.txt`

- `Flux.duration_bound` · line 18 · report 6
- `Flux.cone` · line 41 · report 7
- `Flux.excess_bound` · line 48 · report 8
- `Flux.infimum` · line 63 · report 9
- `Flux.endpoint_infimum` · line 72 · report 10
- `Flux.electric_eigenvalue` · line 85 · report 11
- `Flux.translation_kernel` · line 88 · report 12
- `Flux.quadrupole_B` · line 94 · report 13
- `Flux.quadrupole_norm` · line 97 · report 14
- `Flux.quadrupole_mean` · line 100 · report 15
- `Flux.quadrupole_extra` · line 103 · report 16
- `Flux.equatorial_peak` · line 109 · report 17
- `Flux.axis_moments` · line 124 · report 18
- `Flux.pulse_energy` · line 135 · report 19

### Mobile.lean

11 statements · `Proof-audit.txt`

- `Mobile.uniform_lower` · line 10 · report 23
- `Mobile.resolvent_order` · line 19 · report 24
- `Mobile.impossible_sector` · line 32 · report 25
- `Mobile.factorial_step` · line 39 · report 26
- `Mobile.variational_sandwich` · line 46 · report 27
- `Mobile.cutoff_constant` · line 52 · report 28
- `Mobile.axial_change` · line 55 · report 29
- `Mobile.required_line` · line 65 · report 30
- `Mobile.additive_axes` · line 71 · report 31
- `Mobile.mixed_error` · line 79 · report 32
- `Mobile.no_affine` · line 84 · report 33

### Targets.lean

19 statements · `Proof-audit.txt`

- `TwoTargets.loss_identity` · line 16 · report 37
- `TwoTargets.charge_identity` · line 21 · report 38
- `TwoTargets.loss_bound` · line 26 · report 39
- `TwoTargets.two_signs` · line 34 · report 40
- `TwoTargets.intersection` · line 38 · report 41
- `TwoTargets.slice_contradiction` · line 54 · report 42
- `TwoTargets.energy_identity` · line 58 · report 43
- `TwoTargets.cone_sign` · line 62 · report 44
- `TwoTargets.inverse_component` · line 66 · report 45
- `TwoTargets.inverse_bound` · line 69 · report 46
- `TwoTargets.resolution_cost` · line 78 · report 47
- `TwoTargets.extra_difference` · line 83 · report 48
- `TwoTargets.extra_increases` · line 90 · report 49
- `TwoTargets.budget_split` · line 96 · report 50
- `TwoTargets.split_positive` · line 107 · report 51
- `TwoTargets.no_gain` · line 113 · report 52
- `TwoTargets.photon_cost` · line 118 · report 53
- `TwoTargets.no_radiation` · line 124 · report 54
- `TwoTargets.finite_recoil` · line 129 · report 55

### Velocity.lean

4 statements · `Proof-audit.txt`

- `Velocity.period_obstruction` · line 15 · report 59
- `Velocity.analytic_budget` · line 39 · report 60
- `Velocity.fourier_budget` · line 49 · report 61
- `Velocity.drift` · line 55 · report 62

## Package 15

[What a collision reveals](15-collision/README.md) · [Download sources](downloads/Bounded-Observer-What-a-Collision-Reveals.zip) · Open `What-a-Collision-Reveals/`

### Decision.lean

17 statements · `Proof-audit.txt`

- `Decision.binomial` · line 18 · report 6
- `Decision.monotonic` · line 25 · report 7
- `Decision.errors` · line 29 · report 8
- `Decision.audit_sound` · line 43 · report 9
- `Decision.minimal` · line 61 · report 10
- `Decision.phase_bounds` · line 75 · report 11
- `Decision.phase_axis` · line 81 · report 12
- `Decision.axis` · line 100 · report 13
- `Decision.diagonal` · line 108 · report 14
- `Decision.weight_floor` · line 117 · report 15
- `Decision.density_floor` · line 124 · report 16
- `Decision.ratio_identity` · line 132 · report 17
- `Decision.ratio_bound` · line 139 · report 18
- `Decision.conditional_fraction` · line 142 · report 19
- `Decision.acceptance_floor` · line 152 · report 20
- `Decision.geometric_blocks` · line 157 · report 21
- `Decision.cap` · line 172 · report 22

### Escape.lean

7 statements · `Proof-audit.txt`

- `Escape.localization` · line 9 · report 26
- `Escape.no_threshold_state` · line 15 · report 27
- `Escape.symmetry` · line 32 · report 28
- `Escape.remainder` · line 37 · report 29
- `Escape.exterior` · line 44 · report 30
- `Escape.cutoff` · line 48 · report 31
- `Escape.diagonal` · line 54 · report 32

### Frame.lean

4 statements · `Proof-audit.txt`

- `Frame.quadratic` · line 10 · report 36
- `Frame.propagate` · line 22 · report 37
- `Frame.third_derivative` · line 36 · report 38
- `Frame.gram_obstruction` · line 47 · report 39

### Geometry.lean

14 statements · `Proof-audit.txt`

- `Geometry.two_radii` · line 13 · report 43
- `Geometry.centered_variance` · line 16 · report 44
- `Geometry.hidden_pair` · line 20 · report 45
- `Geometry.spatial_polarization` · line 24 · report 46
- `Geometry.shell_completion` · line 27 · report 47
- `Geometry.zero_block` · line 33 · report 48
- `Geometry.cancel_radical` · line 45 · report 49
- `Geometry.projected_vertex` · line 52 · report 50
- `Geometry.conformal_shift` · line 55 · report 51
- `Geometry.relative_drift` · line 60 · report 52
- `Geometry.rotation_equation` · line 65 · report 53
- `Geometry.transport_norm` · line 70 · report 54
- `Geometry.null_profile` · line 75 · report 55
- `Geometry.plane_ricci` · line 81 · report 56

### Ladder.lean

12 statements · `Proof-audit.txt`

- `Ladder.spectral_path` · line 14 · report 60
- `Ladder.lower_lifts` · line 20 · report 61
- `Ladder.ellipsoid` · line 31 · report 62
- `Ladder.negative_sheet` · line 37 · report 63
- `Ladder.finite_shift` · line 47 · report 64
- `Ladder.cut_loss` · line 54 · report 65
- `Ladder.compressed_bound` · line 57 · report 66
- `Ladder.angular_escape` · line 63 · report 67
- `Ladder.odd_shell` · line 77 · report 68
- `Ladder.current_miss` · line 82 · report 69
- `Ladder.phase_unit` · line 87 · report 70
- `Ladder.finite_accuracy` · line 92 · report 71

### Stress.lean

10 statements · `Proof-audit.txt`

- `Stress.symmetric` · line 22 · report 75
- `Stress.contraction` · line 34 · report 76
- `Stress.recover_linear_flux` · line 58 · report 77
- `Stress.axial_product` · line 64 · report 78
- `Stress.origin` · line 79 · report 79
- `Stress.derivative` · line 97 · report 80
- `Stress.division_iff` · line 106 · report 81
- `Stress.energy_balance` · line 132 · report 82
- `Stress.stress_symmetry` · line 145 · report 83
- `Stress.momentum_balance` · line 150 · report 84

### Transfer.lean

7 statements · `Proof-audit.txt`

- `Transfer.ray_exclusion` · line 17 · report 88
- `Transfer.shift_violation` · line 38 · report 89
- `Transfer.thresholds` · line 44 · report 90
- `Transfer.contact_energy` · line 51 · report 91
- `Transfer.disk_energy` · line 55 · report 92
- `Transfer.scattering_probability` · line 61 · report 93
- `Transfer.commutator_step` · line 71 · report 94

## Package 16

[Energy in motion](16-energy/README.md) · [Download sources](downloads/Bounded-Observer-Energy-in-Motion.zip) · Open `Energy-in-Motion/`

### Average.lean

7 statements · `Proof-audit.txt`

- `Average.mass_shell` · line 10 · report 6
- `Average.gram_pair` · line 15 · report 7
- `Average.three_samples` · line 25 · report 8
- `Average.restricted_curvature` · line 38 · report 9
- `Average.gram_triple` · line 51 · report 10
- `Average.constant_on_path` · line 58 · report 11
- `Average.directional_gap` · line 102 · report 12

### Band.lean

8 statements · `Proof-audit.txt`

- `Band.reserve` · line 13 · report 16
- `Band.several` · line 24 · report 17
- `Band.quiet` · line 34 · report 18
- `Band.sign_at_edge` · line 38 · report 19
- `Band.distinct` · line 41 · report 20
- `Band.finite_samples` · line 44 · report 21
- `Band.blend` · line 53 · report 22
- `Band.endpoint` · line 61 · report 23

### Center.lean

8 statements · `Proof-audit.txt`

- `Center.curl` · line 11 · report 27
- `Center.phase_curl` · line 15 · report 28
- `Center.plane_product` · line 22 · report 29
- `Center.window` · line 25 · report 30
- `Center.two_noise` · line 33 · report 31
- `Center.finite_cut` · line 40 · report 32
- `Center.velocity` · line 44 · report 33
- `Center.nonzero_momentum` · line 49 · report 34

### Detector.lean

20 statements · `Proof-audit.txt`

- `Detector.free_squares` · line 16 · report 38
- `Detector.free_reserve` · line 25 · report 39
- `Detector.free_second_leg` · line 32 · report 40
- `Detector.weight_first` · line 42 · report 41
- `Detector.weight_second` · line 50 · report 42
- `Detector.gradient_ratio` · line 59 · report 43
- `Detector.hessian_diagonal` · line 68 · report 44
- `Detector.hessian_transverse` · line 80 · report 45
- `Detector.relative_weight_bound` · line 94 · report 46
- `Detector.translated_weight` · line 100 · report 47
- `Detector.sharp_hessian` · line 116 · report 48
- `Detector.uniform_hessian` · line 122 · report 49
- `Detector.weighted_product` · line 133 · report 50
- `Detector.directional_budget` · line 150 · report 51
- `Detector.conservative_width` · line 159 · report 52
- `Detector.improved_width` · line 170 · report 53
- `Detector.retained_reserve` · line 179 · report 54
- `Detector.current_bound` · line 194 · report 55
- `Detector.adjusted_effect` · line 222 · report 56
- `Detector.finite_transfer` · line 236 · report 57

### Pole.lean

8 statements · `Proof-audit.txt`

- `Pole.cyclic` · line 14 · report 61
- `Pole.ward_injective` · line 21 · report 62
- `Pole.shifted_gap` · line 37 · report 63
- `Pole.interpolate_residue` · line 43 · report 64
- `Pole.residue_nonzero` · line 50 · report 65
- `Pole.null_cross` · line 55 · report 66
- `Pole.transverse` · line 60 · report 67
- `Pole.negative_packet` · line 66 · report 68

### Scale.lean

11 statements · `Proof-audit.txt`

- `Scale.row_bound` · line 14 · report 72
- `Scale.partial_geometric` · line 40 · report 73
- `Scale.low_scale` · line 51 · report 74
- `Scale.relative_decay` · line 56 · report 75
- `Scale.scaled_support` · line 61 · report 76
- `Scale.mass_difference` · line 70 · report 77
- `Scale.coercive` · line 77 · report 78
- `Scale.common_frame` · line 83 · report 79
- `Scale.transverse` · line 89 · report 80
- `Scale.null_gain` · line 92 · report 81
- `Scale.opposite_signs` · line 98 · report 82

### Trio.lean

14 statements · `Proof-audit.txt`

- `Trio.shared_leg` · line 15 · report 86
- `Trio.diagonal` · line 19 · report 87
- `Trio.trace_cancel` · line 23 · report 88
- `Trio.fixed_energy_obstruction` · line 35 · report 89
- `Trio.jacobian` · line 40 · report 90
- `Trio.mixed_value` · line 46 · report 91
- `Trio.positive_mixing` · line 52 · report 92
- `Trio.midpoint` · line 60 · report 93
- `Trio.regular_part` · line 65 · report 94
- `Trio.invariant_derivative` · line 74 · report 95
- `Trio.quotient` · line 80 · report 96
- `Trio.off_shell` · line 86 · report 97
- `Trio.diagonal_correction` · line 90 · report 98
- `Trio.jacobi` · line 98 · report 99

## Package 17

[Signals at the edge](17-signals/README.md) · [Download sources](downloads/Bounded-Observer-Signals-at-the-Edge.zip) · Open `Signals-at-the-Edge/`

### Analytic.lean

7 statements · `Proof-audit.txt`

- `Analytic.opposite_boosts` · line 13 · report 6
- `Analytic.center_direction` · line 18 · report 7
- `Analytic.mixed_one` · line 25 · report 8
- `Analytic.mixed_sum` · line 29 · report 9
- `Analytic.margin` · line 34 · report 10
- `Analytic.projected_splice` · line 40 · report 11
- `Analytic.residue_isolates` · line 45 · report 12

### Apparatus.lean

17 statements · `Proof-audit.txt`

- `Apparatus.symmetry` · line 15 · report 16
- `Apparatus.orthogonal_null` · line 20 · report 17
- `Apparatus.bin_leakage` · line 28 · report 18
- `Apparatus.mode_projection` · line 31 · report 19
- `Apparatus.one_anticommutation` · line 36 · report 20
- `Apparatus.separated_counts` · line 41 · report 21
- `Apparatus.vacuum_subtraction` · line 48 · report 22
- `Apparatus.mass_budget` · line 57 · report 23
- `Apparatus.two_terms` · line 65 · report 24
- `Apparatus.averaged_bound` · line 70 · report 25
- `Apparatus.approximation_floor` · line 74 · report 26
- `Apparatus.cone_coefficients` · line 77 · report 27
- `Apparatus.clifford_cross` · line 98 · report 28
- `Apparatus.mass_compression` · line 107 · report 29
- `Apparatus.leg_mass` · line 116 · report 30
- `Apparatus.positive_branch` · line 120 · report 31
- `Apparatus.kg_normalization` · line 124 · report 32

### Balance.lean

10 statements · `Proof-audit.txt`

- `Balance.ward_twice` · line 13 · report 36
- `Balance.zero_transfer` · line 16 · report 37
- `Balance.even_cancellation` · line 19 · report 38
- `Balance.fifth_error` · line 22 · report 39
- `Balance.survives` · line 32 · report 40
- `Balance.next_order` · line 35 · report 41
- `Balance.experimental_noise` · line 39 · report 42
- `Balance.positive_series_step` · line 45 · report 43
- `Balance.residue_fraction` · line 49 · report 44
- `Balance.mixed_channel` · line 55 · report 45

### Orders.lean

9 statements · `Proof-audit.txt`

- `Orders.derivative_vanishes` · line 11 · report 49
- `Orders.derivative_reconstruction` · line 17 · report 50
- `Orders.pole_factor` · line 24 · report 51
- `Orders.vertex_contraction` · line 29 · report 52
- `Orders.contracted_pole` · line 32 · report 53
- `Orders.transverse_trace` · line 36 · report 54
- `Orders.timelike_vertex` · line 39 · report 55
- `Orders.transverse_vector` · line 42 · report 56
- `Orders.reduced_freedom` · line 44 · report 57

### Overlap.lean

10 statements · `Proof-audit.txt`

- `Overlap.spectator_gap` · line 11 · report 61
- `Overlap.cross_determinant` · line 27 · report 62
- `Overlap.arm_bound` · line 31 · report 63
- `Overlap.covariant_norm` · line 35 · report 64
- `Overlap.restore_pair` · line 41 · report 65
- `Overlap.resolvent` · line 45 · report 66
- `Overlap.mixed_transport` · line 54 · report 67
- `Overlap.rest_factor` · line 58 · report 68
- `Overlap.diagonal` · line 61 · report 69
- `Overlap.ray_norm` · line 64 · report 70

### Repair.lean

12 statements · `Proof-audit.txt`

- `Repair.transverse` · line 17 · report 74
- `Repair.invariant_square` · line 34 · report 75
- `Repair.rest_norm` · line 38 · report 76
- `Repair.spectator_divergence` · line 42 · report 77
- `Repair.commute_transfer` · line 47 · report 78
- `Repair.cone_cost` · line 53 · report 79
- `Repair.shell_cost` · line 58 · report 80
- `Repair.strip_gain` · line 63 · report 81
- `Repair.smaller_term` · line 66 · report 82
- `Repair.form_pay` · line 69 · report 83
- `Repair.restore` · line 75 · report 84
- `Repair.vanish_with_coupling` · line 80 · report 85

### Soft.lean

12 statements · `Proof-audit.txt`

- `Soft.commutator_expansion` · line 13 · report 89
- `Soft.rank_cancel` · line 16 · report 90
- `Soft.pinch_imaginary` · line 20 · report 91
- `Soft.partial_poles` · line 24 · report 92
- `Soft.even_moment` · line 28 · report 93
- `Soft.transverse_moment` · line 35 · report 94
- `Soft.phase_independent` · line 44 · report 95
- `Soft.leading_ratio` · line 47 · report 96
- `Soft.same_mass` · line 52 · report 97
- `Soft.speed_bound` · line 58 · report 98
- `Soft.timelike_impossible` · line 64 · report 99
- `Soft.source_cancellation` · line 69 · report 100

### Uniform.lean

10 statements · `Proof-audit.txt`

- `Uniform.scalar_cost` · line 12 · report 104
- `Uniform.weaker_weight` · line 17 · report 105
- `Uniform.height_volume` · line 27 · report 106
- `Uniform.signal_at_half` · line 30 · report 107
- `Uniform.exponent_two` · line 33 · report 108
- `Uniform.critical_response` · line 36 · report 109
- `Uniform.critical_growth` · line 41 · report 110
- `Uniform.two_source_test` · line 46 · report 111
- `Uniform.bound_growth` · line 51 · report 112
- `Uniform.dyadic_tail` · line 56 · report 113

## Package 18

[The least room depends on what the boundary can do](18-boundary/README.md)

### Clock.lean

13 statements · [Source](18-boundary/Clock.lean) · [Report](18-boundary/Proof-audit.txt)

- [`Clock.compose`](18-boundary/Clock.lean#L19) · [report 6](18-boundary/Proof-audit.txt#L6)
- [`Clock.trace_preserved`](18-boundary/Clock.lean#L24) · [report 7](18-boundary/Proof-audit.txt#L7)
- [`Clock.weights`](18-boundary/Clock.lean#L29) · [report 8](18-boundary/Proof-audit.txt#L8)
- [`Clock.admissible_ratio`](18-boundary/Clock.lean#L34) · [report 9](18-boundary/Proof-audit.txt#L9)
- [`Clock.survival`](18-boundary/Clock.lean#L38) · [report 10](18-boundary/Proof-audit.txt#L10)
- [`Clock.degrade`](18-boundary/Clock.lean#L45) · [report 11](18-boundary/Proof-audit.txt#L11)
- [`Clock.conditional_order`](18-boundary/Clock.lean#L50) · [report 12](18-boundary/Proof-audit.txt#L12)
- [`Clock.attained_lower_bound`](18-boundary/Clock.lean#L55) · [report 13](18-boundary/Proof-audit.txt#L13)
- [`Clock.crossing_min`](18-boundary/Clock.lean#L59) · [report 14](18-boundary/Proof-audit.txt#L14)
- [`Clock.height_slope`](18-boundary/Clock.lean#L65) · [report 15](18-boundary/Proof-audit.txt#L15)
- [`Clock.envelope_cusp`](18-boundary/Clock.lean#L72) · [report 16](18-boundary/Proof-audit.txt#L16)
- [`Clock.entropy_cusp`](18-boundary/Clock.lean#L98) · [report 17](18-boundary/Proof-audit.txt#L17)
- [`Clock.bit_cusp`](18-boundary/Clock.lean#L117) · [report 18](18-boundary/Proof-audit.txt#L18)

### Locality.lean

18 statements · [Source](18-boundary/Locality.lean) · [Report](18-boundary/Proof-audit.txt)

- [`Locality.rectangle_zero`](18-boundary/Locality.lean#L12) · [report 22](18-boundary/Proof-audit.txt#L22)
- [`Locality.rectangle_reverse`](18-boundary/Locality.lean#L16) · [report 23](18-boundary/Proof-audit.txt#L23)
- [`Locality.rectangle_circuit`](18-boundary/Locality.lean#L20) · [report 24](18-boundary/Proof-audit.txt#L24)
- [`Locality.integrate`](18-boundary/Locality.lean#L34) · [report 25](18-boundary/Proof-audit.txt#L25)
- [`Locality.broadcast`](18-boundary/Locality.lean#L44) · [report 26](18-boundary/Proof-audit.txt#L26)
- [`Locality.layers`](18-boundary/Locality.lean#L48) · [report 27](18-boundary/Proof-audit.txt#L27)
- [`Locality.panel_inverse`](18-boundary/Locality.lean#L59) · [report 28](18-boundary/Proof-audit.txt#L28)
- [`Locality.panel_injective`](18-boundary/Locality.lean#L66) · [report 29](18-boundary/Proof-audit.txt#L29)
- [`Locality.recover_offset`](18-boundary/Locality.lean#L70) · [report 30](18-boundary/Proof-audit.txt#L30)
- [`Locality.square_metric`](18-boundary/Locality.lean#L76) · [report 31](18-boundary/Proof-audit.txt#L31)
- [`Locality.panel_separation`](18-boundary/Locality.lean#L80) · [report 32](18-boundary/Proof-audit.txt#L32)
- [`Locality.rim_separation`](18-boundary/Locality.lean#L86) · [report 33](18-boundary/Proof-audit.txt#L33)
- [`Locality.cones_disjoint`](18-boundary/Locality.lean#L93) · [report 34](18-boundary/Proof-audit.txt#L34)
- [`Locality.two_registers`](18-boundary/Locality.lean#L101) · [report 35](18-boundary/Proof-audit.txt#L35)
- [`Locality.readable`](18-boundary/Locality.lean#L109) · [report 36](18-boundary/Proof-audit.txt#L36)
- [`Locality.one_panel`](18-boundary/Locality.lean#L115) · [report 37](18-boundary/Proof-audit.txt#L37)
- [`Locality.two_panels`](18-boundary/Locality.lean#L124) · [report 38](18-boundary/Proof-audit.txt#L38)
- [`Locality.cost`](18-boundary/Locality.lean#L132) · [report 39](18-boundary/Proof-audit.txt#L39)
