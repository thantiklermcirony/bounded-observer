# When does a measurement become a record?

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../papers/records-2026-12-25/)

R117–R127. These statements concern physical readers, timing, information recovery and finite memory. The saved Lean reports cover named steps. Each study describes assumptions, written calculations and tests outside those steps.

[Reading order](../papers/records-2026-12-25/README.md) · [Reproduction](../papers/records-2026-12-25/CHECKS.md) · [Previous studies](observation.md)

**55 sources · 945 theorems and lemmas**

| Module | Purpose | Named results |
| --- | --- | ---: |
| [Inside-R117.Bridge](#inside-r117bridge) | What does a quantum observer have to repair? | 28 |
| [Inside-R117.Repair.Repair](#inside-r117repairrepair) | How many different speeds can a repaired record tolerate? | 2 |
| [Inside-R118.Access.Access](#inside-r118accessaccess) | How far can the observer reach? | 4 |
| [Inside-R118.Bridge](#inside-r118bridge) | When can an observer read a signal and still give it back? | 12 |
| [Inside-R118.Rates.Decision](#inside-r118ratesdecision) | How accurately can one packet be changed and another left alone? | 3 |
| [Inside-R118.Rates.Retention](#inside-r118ratesretention) | How accurately can one packet be changed and another left alone? | 5 |
| [Inside-R119.Action.Shear](#inside-r119actionshear) | Can the measuring material obey the same wave law as the source? | 6 |
| [Inside-R119.Field.Entropy](#inside-r119fieldentropy) | How many colors can one finite clock read? | 3 |
| [Inside-R119.Offset.Displaced](#inside-r119offsetdisplaced) | What does the reader know about the clock? | 9 |
| [Inside-R119.Scale.Scale](#inside-r119scalescale) | Can an internal quantum reference tell the two scales apart? | 9 |
| [Inside-R120.Bridge.Link](#inside-r120bridgelink) | Can the records recover the gravitational coupling used to interpret them? | 8 |
| [Inside-R120.Finite.Finite](#inside-r120finitefinite) | How much must the measuring device know about its clock? | 7 |
| [Inside-R120.Inverse.Load](#inside-r120inverseload) | Which way can an internal gravity experiment see? | 5 |
| [Inside-R120.Meter.Harmonic](#inside-r120meterharmonic) | An internal measurement with two records and no external switch | 7 |
| [Inside-R120.Meter.Meter](#inside-r120metermeter) | An internal measurement with two records and no external switch | 9 |
| [Inside-R120.Record.Clock](#inside-r120recordclock) | A record changes while the geometry expands | 10 |
| [Inside-R121.Copies.Copies](#inside-r121copiescopies) | How many internal records can one physical bit leave? | 9 |
| [Inside-R121.Freeze.Winding](#inside-r121freezewinding) | Reading gravity from a clock that has stopped moving | 9 |
| [Inside-R121.Horizon.Curvature](#inside-r121horizoncurvature) | When can different physical clocks share one time? | 7 |
| [Inside-R121.Latch.Lasting](#inside-r121latchlasting) | Can a physical pointer keep the result after the encounter? | 10 |
| [Inside-R121.Stability.Cone](#inside-r121stabilitycone) | How much must a density switch gravitate? | 9 |
| [Inside-R122.Background.Background](#inside-r122backgroundbackground) | How could an observer read a bend in time? | 19 |
| [Inside-R122.Quantum.Quantum](#inside-r122quantumquantum) | How many separated memories can one quantum signal write? | 11 |
| [Inside-R122.Relay.Relay](#inside-r122relayrelay) | The message can arrive after the reply has become impossible | 16 |
| [Inside-R122.Shell.Shell](#inside-r122shellshell) | Two separated receivers can recover gravity from what each keeps | 16 |
| [Inside-R123.Control.Control](#inside-r123controlcontrol) | A clock that prepares, compares and stores its own result | 13 |
| [Inside-R123.Crossing.Memory](#inside-r123crossingmemory) | A quantum message carried by gravitating matter | 17 |
| [Inside-R123.Crossing.Storage](#inside-r123crossingstorage) | A quantum message carried by gravitating matter | 21 |
| [Inside-R123.Crossing.Transit](#inside-r123crossingtransit) | A quantum message carried by gravitating matter | 29 |
| [Inside-R123.Deposit.Deposit](#inside-r123depositdeposit) | The two absorbers remember what their final energy records forget | 12 |
| [Inside-R123.Recoil.Recoil](#inside-r123recoilrecoil) | A moving quantum receiver and the sign of its recoil | 13 |
| [Inside-R124.Axis.Axis](#inside-r124axisaxis) | An energy-conserving reader for a phase that neither spin reveals | 20 |
| [Inside-R124.Cycle.Cycle](#inside-r124cyclecycle) | A clock that goes round, sends once and returns the payload | 16 |
| [Inside-R124.Move.Move](#inside-r124movemove) | What does recovering a phase cost the record? | 28 |
| [Inside-R124.Reference.Reference](#inside-r124referencereference) | Two internal clocks can keep the answer without telling the time | 17 |
| [Inside-R124.Shape.Cap](#inside-r124shapecap) | When do observations justify Euclidean coordinates? | 20 |
| [Inside-R124.Shape.Chords](#inside-r124shapechords) | When do observations justify Euclidean coordinates? | 10 |
| [Inside-R124.Shape.Merge](#inside-r124shapemerge) | When do observations justify Euclidean coordinates? | 31 |
| [Inside-R124.Shape.Shape](#inside-r124shapeshape) | When do observations justify Euclidean coordinates? | 42 |
| [Inside-R124.Shape.Split](#inside-r124shapesplit) | When do observations justify Euclidean coordinates? | 31 |
| [Inside-R125.Copies.Disk](#inside-r125copiesdisk) | Four readers can agree on every test. The fifth changes the answer. | 33 |
| [Inside-R125.Copies.Joint](#inside-r125copiesjoint) | Four readers can agree on every test. The fifth changes the answer. | 21 |
| [Inside-R125.Copies.Vote](#inside-r125copiesvote) | Four readers can agree on every test. The fifth changes the answer. | 10 |
| [Inside-R125.Root.Echo](#inside-r125rootecho) | The same gravitational history can write every pointer or none | 28 |
| [Inside-R125.Root.Root](#inside-r125rootroot) | The same gravitational history can write every pointer or none | 21 |
| [Inside-R125.Selection.Selection](#inside-r125selectionselection) | When two readable records select one input axis | 19 |
| [Inside-R125.Transit.Transit](#inside-r125transittransit) | When the carrier reacts but cannot tell the signs apart | 32 |
| [Inside-R126.Device.Rank](#inside-r126devicerank) | The counter, its controls and the final memory | 31 |
| [Inside-R126.Finite.Window](#inside-r126finitewindow) | How often can a finite clock report the useful time? | 43 |
| [Inside-R126.Packet.Travel](#inside-r126packettravel) | A clock comparison entirely at positive volume | 34 |
| [Inside-R126.Scattering.Scatter](#inside-r126scatteringscatter) | How much of the expanding wave can come back? | 32 |
| [Inside-R127.Mirror.Mirror](#inside-r127mirrormirror) | A long-lived record that depends on exact symmetry | 13 |
| [Inside-R127.Plateau.Tag](#inside-r127plateautag) | How often is a record there without choosing the time? | 16 |
| [Inside-R127.Return.Return](#inside-r127returnreturn) | Keeping the first result through a return | 26 |
| [Inside-R127.Visits.Visits](#inside-r127visitsvisits) | What a first record costs when the signal can return | 33 |

## Inside-R117.Bridge

[Open `papers/records-2026-12-25/Inside-R117/Bridge.lean`](../papers/records-2026-12-25/Inside-R117/Bridge.lean) · 393 lines · [Study](../papers/records-2026-12-25/Inside-R117/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R117/Bridge-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO117.chain`](../papers/records-2026-12-25/Inside-R117/Bridge.lean#L17) | — | — |
| [`BO117.forced_power`](../papers/records-2026-12-25/Inside-R117/Bridge.lean#L28) | — | — |
| [`BO117.width_mul`](../papers/records-2026-12-25/Inside-R117/Bridge.lean#L37) | — | — |
| [`BO117.width_pow`](../papers/records-2026-12-25/Inside-R117/Bridge.lean#L45) | — | — |
| [`BO117.needed_span`](../papers/records-2026-12-25/Inside-R117/Bridge.lean#L52) | — | — |
| [`BO117.kill_coeff`](../papers/records-2026-12-25/Inside-R117/Bridge.lean#L63) | — | — |
| [`BO117.kill_div`](../papers/records-2026-12-25/Inside-R117/Bridge.lean#L72) | — | — |
| [`BO117.kill_subset`](../papers/records-2026-12-25/Inside-R117/Bridge.lean#L79) | — | — |
| [`BO117.kill_leaves_term`](../papers/records-2026-12-25/Inside-R117/Bridge.lean#L86) | — | — |
| [`BO117.sparse_power`](../papers/records-2026-12-25/Inside-R117/Bridge.lean#L96) | — | — |
| [`BO117.exact_repair_budget`](../papers/records-2026-12-25/Inside-R117/Bridge.lean#L110) | — | — |
| [`BO117.port_balance`](../papers/records-2026-12-25/Inside-R117/Bridge.lean#L118) | — | — |
| [`BO117.positive_residues`](../papers/records-2026-12-25/Inside-R117/Bridge.lean#L123) | — | — |
| [`BO117.many_levels`](../papers/records-2026-12-25/Inside-R117/Bridge.lean#L148) | — | — |
| [`BO117.pair_deficit`](../papers/records-2026-12-25/Inside-R117/Bridge.lean#L163) | — | — |
| [`BO117.deficit_pays`](../papers/records-2026-12-25/Inside-R117/Bridge.lean#L177) | — | — |
| [`BO117.mean_floor`](../papers/records-2026-12-25/Inside-R117/Bridge.lean#L185) | — | — |
| [`BO117.invariant`](../papers/records-2026-12-25/Inside-R117/Bridge.lean#L197) | — | — |
| [`BO117.positive_pair`](../papers/records-2026-12-25/Inside-R117/Bridge.lean#L201) | — | — |
| [`BO117.bounded_update`](../papers/records-2026-12-25/Inside-R117/Bridge.lean#L206) | — | — |
| [`BO117.normalized_step`](../papers/records-2026-12-25/Inside-R117/Bridge.lean#L216) | — | — |
| [`BO117.polar_loop`](../papers/records-2026-12-25/Inside-R117/Bridge.lean#L223) | — | — |
| [`BO117.loop_readout`](../papers/records-2026-12-25/Inside-R117/Bridge.lean#L227) | — | — |
| [`BO117.half_contrast`](../papers/records-2026-12-25/Inside-R117/Bridge.lean#L231) | — | — |
| [`BO117.first_shift`](../papers/records-2026-12-25/Inside-R117/Bridge.lean#L246) | — | — |
| [`BO117.sumset_budget`](../papers/records-2026-12-25/Inside-R117/Bridge.lean#L279) | — | — |
| [`BO117.translated_cap`](../papers/records-2026-12-25/Inside-R117/Bridge.lean#L318) | — | — |
| [`BO117.top_mass`](../papers/records-2026-12-25/Inside-R117/Bridge.lean#L330) | — | — |

## Inside-R117.Repair.Repair

[Open `papers/records-2026-12-25/Inside-R117/Repair/Repair.lean`](../papers/records-2026-12-25/Inside-R117/Repair/Repair.lean) · 66 lines · [Study](../papers/records-2026-12-25/Inside-R117/Repair/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R117/Repair/Repair-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Repair.overlap`](../papers/records-2026-12-25/Inside-R117/Repair/Repair.lean#L14) | — | — |
| [`Repair.two_moments`](../papers/records-2026-12-25/Inside-R117/Repair/Repair.lean#L31) | — | — |

## Inside-R118.Access.Access

[Open `papers/records-2026-12-25/Inside-R118/Access/Access.lean`](../papers/records-2026-12-25/Inside-R118/Access/Access.lean) · 50 lines · [Study](../papers/records-2026-12-25/Inside-R118/Access/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R118/Access/Access-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Aperture.controlled_overlap`](../papers/records-2026-12-25/Inside-R118/Access/Access.lean#L8) | — | — |
| [`Aperture.exact_access`](../papers/records-2026-12-25/Inside-R118/Access/Access.lean#L12) | — | — |
| [`Aperture.separated`](../papers/records-2026-12-25/Inside-R118/Access/Access.lean#L25) | — | — |
| [`Aperture.projection_bound`](../papers/records-2026-12-25/Inside-R118/Access/Access.lean#L29) | — | — |

## Inside-R118.Bridge

[Open `papers/records-2026-12-25/Inside-R118/Bridge.lean`](../papers/records-2026-12-25/Inside-R118/Bridge.lean) · 132 lines · [Study](../papers/records-2026-12-25/Inside-R118/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R118/Bridge-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`BO118.next_moment`](../papers/records-2026-12-25/Inside-R118/Bridge.lean#L15) | — | — |
| [`BO118.leading_stays`](../papers/records-2026-12-25/Inside-R118/Bridge.lean#L25) | — | — |
| [`BO118.monic_test`](../papers/records-2026-12-25/Inside-R118/Bridge.lean#L39) | — | — |
| [`BO118.clock_test`](../papers/records-2026-12-25/Inside-R118/Bridge.lean#L60) | — | — |
| [`BO118.width_floor`](../papers/records-2026-12-25/Inside-R118/Bridge.lean#L70) | — | — |
| [`BO118.sector_deficit`](../papers/records-2026-12-25/Inside-R118/Bridge.lean#L79) | — | — |
| [`BO118.sector_bound`](../papers/records-2026-12-25/Inside-R118/Bridge.lean#L83) | — | — |
| [`BO118.positive_dual`](../papers/records-2026-12-25/Inside-R118/Bridge.lean#L92) | — | — |
| [`BO118.three_levels`](../papers/records-2026-12-25/Inside-R118/Bridge.lean#L98) | — | — |
| [`BO118.access_required`](../papers/records-2026-12-25/Inside-R118/Bridge.lean#L103) | — | — |
| [`BO118.finite_flight`](../papers/records-2026-12-25/Inside-R118/Bridge.lean#L109) | — | — |
| [`BO118.split_cost`](../papers/records-2026-12-25/Inside-R118/Bridge.lean#L116) | — | — |

## Inside-R118.Rates.Decision

[Open `papers/records-2026-12-25/Inside-R118/Rates/Decision.lean`](../papers/records-2026-12-25/Inside-R118/Rates/Decision.lean) · 73 lines · [Study](../papers/records-2026-12-25/Inside-R118/Rates/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R118/Rates/Decision-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ClockEight.row`](../papers/records-2026-12-25/Inside-R118/Rates/Decision.lean#L20) | — | — |
| [`ClockEight.any_clock`](../papers/records-2026-12-25/Inside-R118/Rates/Decision.lean#L29) | — | — |
| [`ClockEight.feasible`](../papers/records-2026-12-25/Inside-R118/Rates/Decision.lean#L45) | — | — |

## Inside-R118.Rates.Retention

[Open `papers/records-2026-12-25/Inside-R118/Rates/Retention.lean`](../papers/records-2026-12-25/Inside-R118/Rates/Retention.lean) · 114 lines · [Study](../papers/records-2026-12-25/Inside-R118/Rates/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R118/Rates/Retention-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Retention.deficit`](../papers/records-2026-12-25/Inside-R118/Rates/Retention.lean#L16) | — | — |
| [`Retention.nonnegative`](../papers/records-2026-12-25/Inside-R118/Rates/Retention.lean#L32) | — | — |
| [`Retention.equality_iff`](../papers/records-2026-12-25/Inside-R118/Rates/Retention.lean#L37) | — | — |
| [`Retention.strict_witness`](../papers/records-2026-12-25/Inside-R118/Rates/Retention.lean#L47) | — | — |
| [`Retention.quantitative`](../papers/records-2026-12-25/Inside-R118/Rates/Retention.lean#L63) | — | — |

## Inside-R119.Action.Shear

[Open `papers/records-2026-12-25/Inside-R119/Action/Shear.lean`](../papers/records-2026-12-25/Inside-R119/Action/Shear.lean) · 53 lines · [Study](../papers/records-2026-12-25/Inside-R119/Action/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R119/Action/Shear-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Shear.matter`](../papers/records-2026-12-25/Inside-R119/Action/Shear.lean#L9) | — | — |
| [`Shear.common`](../papers/records-2026-12-25/Inside-R119/Action/Shear.lean#L14) | — | — |
| [`Shear.two`](../papers/records-2026-12-25/Inside-R119/Action/Shear.lean#L20) | — | — |
| [`Shear.identify`](../papers/records-2026-12-25/Inside-R119/Action/Shear.lean#L26) | — | — |
| [`Shear.withheld`](../papers/records-2026-12-25/Inside-R119/Action/Shear.lean#L34) | — | — |
| [`Shear.missed`](../papers/records-2026-12-25/Inside-R119/Action/Shear.lean#L40) | — | — |

## Inside-R119.Field.Entropy

[Open `papers/records-2026-12-25/Inside-R119/Field/Entropy.lean`](../papers/records-2026-12-25/Inside-R119/Field/Entropy.lean) · 74 lines · [Study](../papers/records-2026-12-25/Inside-R119/Field/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R119/Field/Entropy-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`FieldCost.carry`](../papers/records-2026-12-25/Inside-R119/Field/Entropy.lean#L11) | — | — |
| [`FieldCost.tangent`](../papers/records-2026-12-25/Inside-R119/Field/Entropy.lean#L42) | — | — |
| [`FieldCost.mixture`](../papers/records-2026-12-25/Inside-R119/Field/Entropy.lean#L55) | — | — |

## Inside-R119.Offset.Displaced

[Open `papers/records-2026-12-25/Inside-R119/Offset/Displaced.lean`](../papers/records-2026-12-25/Inside-R119/Offset/Displaced.lean) · 92 lines · [Study](../papers/records-2026-12-25/Inside-R119/Offset/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R119/Offset/Displaced-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Displaced.edges`](../papers/records-2026-12-25/Inside-R119/Offset/Displaced.lean#L13) | — | — |
| [`Displaced.disk`](../papers/records-2026-12-25/Inside-R119/Offset/Displaced.lean#L22) | — | — |
| [`Displaced.mean_bound`](../papers/records-2026-12-25/Inside-R119/Offset/Displaced.lean#L27) | — | — |
| [`Displaced.one_must_pay`](../papers/records-2026-12-25/Inside-R119/Offset/Displaced.lean#L45) | — | — |
| [`Displaced.equalizer`](../papers/records-2026-12-25/Inside-R119/Offset/Displaced.lean#L53) | — | — |
| [`Displaced.reader_cancels`](../papers/records-2026-12-25/Inside-R119/Offset/Displaced.lean#L62) | — | — |
| [`Displaced.telescope`](../papers/records-2026-12-25/Inside-R119/Offset/Displaced.lean#L65) | — | — |
| [`Displaced.cost`](../papers/records-2026-12-25/Inside-R119/Offset/Displaced.lean#L74) | — | — |
| [`Displaced.projective_return`](../papers/records-2026-12-25/Inside-R119/Offset/Displaced.lean#L80) | — | — |

## Inside-R119.Scale.Scale

[Open `papers/records-2026-12-25/Inside-R119/Scale/Scale.lean`](../papers/records-2026-12-25/Inside-R119/Scale/Scale.lean) · 94 lines · [Study](../papers/records-2026-12-25/Inside-R119/Scale/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R119/Scale/Scale-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Scale.inverse`](../papers/records-2026-12-25/Inside-R119/Scale/Scale.lean#L15) | — | — |
| [`Scale.unique`](../papers/records-2026-12-25/Inside-R119/Scale/Scale.lean#L20) | — | — |
| [`Scale.strict_shift`](../papers/records-2026-12-25/Inside-R119/Scale/Scale.lean#L27) | — | — |
| [`Scale.visibility`](../papers/records-2026-12-25/Inside-R119/Scale/Scale.lean#L35) | — | — |
| [`Scale.compare_pairs`](../papers/records-2026-12-25/Inside-R119/Scale/Scale.lean#L44) | — | — |
| [`Scale.one_momentum`](../papers/records-2026-12-25/Inside-R119/Scale/Scale.lean#L60) | — | — |
| [`Scale.classical_invariant`](../papers/records-2026-12-25/Inside-R119/Scale/Scale.lean#L63) | — | — |
| [`Scale.scale_twins`](../papers/records-2026-12-25/Inside-R119/Scale/Scale.lean#L73) | — | — |
| [`Scale.scale_removed`](../papers/records-2026-12-25/Inside-R119/Scale/Scale.lean#L78) | — | — |

## Inside-R120.Bridge.Link

[Open `papers/records-2026-12-25/Inside-R120/Bridge/Link.lean`](../papers/records-2026-12-25/Inside-R120/Bridge/Link.lean) · 62 lines · [Study](../papers/records-2026-12-25/Inside-R120/Bridge/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R120/Bridge/Link-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`GeometryRead.chord`](../papers/records-2026-12-25/Inside-R120/Bridge/Link.lean#L10) | — | — |
| [`GeometryRead.calibration`](../papers/records-2026-12-25/Inside-R120/Bridge/Link.lean#L14) | — | — |
| [`GeometryRead.moment`](../papers/records-2026-12-25/Inside-R120/Bridge/Link.lean#L20) | — | — |
| [`GeometryRead.intercept`](../papers/records-2026-12-25/Inside-R120/Bridge/Link.lean#L28) | — | — |
| [`GeometryRead.common_law`](../papers/records-2026-12-25/Inside-R120/Bridge/Link.lean#L33) | — | — |
| [`GeometryRead.hidden_twin`](../papers/records-2026-12-25/Inside-R120/Bridge/Link.lean#L39) | — | — |
| [`GeometryRead.order_mismatch`](../papers/records-2026-12-25/Inside-R120/Bridge/Link.lean#L43) | — | — |
| [`GeometryRead.cross_check`](../papers/records-2026-12-25/Inside-R120/Bridge/Link.lean#L47) | — | — |

## Inside-R120.Finite.Finite

[Open `papers/records-2026-12-25/Inside-R120/Finite/Finite.lean`](../papers/records-2026-12-25/Inside-R120/Finite/Finite.lean) · 78 lines · [Study](../papers/records-2026-12-25/Inside-R120/Finite/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R120/Finite/Finite-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`FinitePulse.midpoint_identity`](../papers/records-2026-12-25/Inside-R120/Finite/Finite.lean#L12) | — | — |
| [`FinitePulse.midpoint_positive`](../papers/records-2026-12-25/Inside-R120/Finite/Finite.lean#L24) | — | — |
| [`FinitePulse.harmonic_menu`](../papers/records-2026-12-25/Inside-R120/Finite/Finite.lean#L30) | — | — |
| [`FinitePulse.phase_two`](../papers/records-2026-12-25/Inside-R120/Finite/Finite.lean#L39) | — | — |
| [`FinitePulse.mixed_cut`](../papers/records-2026-12-25/Inside-R120/Finite/Finite.lean#L46) | — | — |
| [`FinitePulse.return_upper`](../papers/records-2026-12-25/Inside-R120/Finite/Finite.lean#L59) | — | — |
| [`FinitePulse.return_optimal`](../papers/records-2026-12-25/Inside-R120/Finite/Finite.lean#L64) | — | — |

## Inside-R120.Inverse.Load

[Open `papers/records-2026-12-25/Inside-R120/Inverse/Load.lean`](../papers/records-2026-12-25/Inside-R120/Inverse/Load.lean) · 55 lines · [Study](../papers/records-2026-12-25/Inside-R120/Inverse/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R120/Inverse/Load-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Load.cube`](../papers/records-2026-12-25/Inside-R120/Inverse/Load.lean#L10) | — | — |
| [`Load.compensated`](../papers/records-2026-12-25/Inside-R120/Inverse/Load.lean#L28) | — | — |
| [`Load.area`](../papers/records-2026-12-25/Inside-R120/Inverse/Load.lean#L32) | — | — |
| [`Load.shear_kills_cubic`](../papers/records-2026-12-25/Inside-R120/Inverse/Load.lean#L37) | — | — |
| [`Load.lapse`](../papers/records-2026-12-25/Inside-R120/Inverse/Load.lean#L42) | — | — |

## Inside-R120.Meter.Harmonic

[Open `papers/records-2026-12-25/Inside-R120/Meter/Harmonic.lean`](../papers/records-2026-12-25/Inside-R120/Meter/Harmonic.lean) · 105 lines · [Study](../papers/records-2026-12-25/Inside-R120/Meter/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R120/Meter/Harmonic-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Harmonic.step`](../papers/records-2026-12-25/Inside-R120/Meter/Harmonic.lean#L21) | — | — |
| [`Harmonic.invariant`](../papers/records-2026-12-25/Inside-R120/Meter/Harmonic.lean#L30) | — | — |
| [`Harmonic.descend`](../papers/records-2026-12-25/Inside-R120/Meter/Harmonic.lean#L39) | — | — |
| [`Harmonic.exhaustive`](../papers/records-2026-12-25/Inside-R120/Meter/Harmonic.lean#L55) | — | — |
| [`Harmonic.odd_form`](../papers/records-2026-12-25/Inside-R120/Meter/Harmonic.lean#L71) | — | — |
| [`Harmonic.all_harmonics`](../papers/records-2026-12-25/Inside-R120/Meter/Harmonic.lean#L81) | — | — |
| [`Harmonic.growth`](../papers/records-2026-12-25/Inside-R120/Meter/Harmonic.lean#L93) | — | — |

## Inside-R120.Meter.Meter

[Open `papers/records-2026-12-25/Inside-R120/Meter/Meter.lean`](../papers/records-2026-12-25/Inside-R120/Meter/Meter.lean) · 89 lines · [Study](../papers/records-2026-12-25/Inside-R120/Meter/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R120/Meter/Meter-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Meter.target_det`](../papers/records-2026-12-25/Inside-R120/Meter/Meter.lean#L14) | — | — |
| [`Meter.sectors`](../papers/records-2026-12-25/Inside-R120/Meter/Meter.lean#L18) | — | — |
| [`Meter.two_records`](../papers/records-2026-12-25/Inside-R120/Meter/Meter.lean#L25) | — | — |
| [`Meter.calibration`](../papers/records-2026-12-25/Inside-R120/Meter/Meter.lean#L30) | — | — |
| [`Meter.injective`](../papers/records-2026-12-25/Inside-R120/Meter/Meter.lean#L34) | — | — |
| [`Meter.scale_gap`](../papers/records-2026-12-25/Inside-R120/Meter/Meter.lean#L43) | — | — |
| [`Meter.base`](../papers/records-2026-12-25/Inside-R120/Meter/Meter.lean#L50) | — | — |
| [`Meter.scaled`](../papers/records-2026-12-25/Inside-R120/Meter/Meter.lean#L58) | — | — |
| [`Meter.separate`](../papers/records-2026-12-25/Inside-R120/Meter/Meter.lean#L66) | — | — |

## Inside-R120.Record.Clock

[Open `papers/records-2026-12-25/Inside-R120/Record/Clock.lean`](../papers/records-2026-12-25/Inside-R120/Record/Clock.lean) · 69 lines · [Study](../papers/records-2026-12-25/Inside-R120/Record/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R120/Record/Clock-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`RecordClock.threshold`](../papers/records-2026-12-25/Inside-R120/Record/Clock.lean#L10) | — | — |
| [`RecordClock.full_flux`](../papers/records-2026-12-25/Inside-R120/Record/Clock.lean#L15) | — | — |
| [`RecordClock.logistic`](../papers/records-2026-12-25/Inside-R120/Record/Clock.lean#L18) | — | — |
| [`RecordClock.cross_mass`](../papers/records-2026-12-25/Inside-R120/Record/Clock.lean#L21) | — | — |
| [`RecordClock.ordered_speeds`](../papers/records-2026-12-25/Inside-R120/Record/Clock.lean#L26) | — | — |
| [`RecordClock.pair_inverse`](../papers/records-2026-12-25/Inside-R120/Record/Clock.lean#L36) | — | — |
| [`RecordClock.scale`](../papers/records-2026-12-25/Inside-R120/Record/Clock.lean#L43) | — | — |
| [`RecordClock.identification`](../papers/records-2026-12-25/Inside-R120/Record/Clock.lean#L47) | — | — |
| [`RecordClock.lost_tail`](../papers/records-2026-12-25/Inside-R120/Record/Clock.lean#L52) | — | — |
| [`RecordClock.orientation`](../papers/records-2026-12-25/Inside-R120/Record/Clock.lean#L55) | — | — |

## Inside-R121.Copies.Copies

[Open `papers/records-2026-12-25/Inside-R121/Copies/Copies.lean`](../papers/records-2026-12-25/Inside-R121/Copies/Copies.lean) · 90 lines · [Study](../papers/records-2026-12-25/Inside-R121/Copies/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R121/Copies/Copies-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Copies.spread`](../papers/records-2026-12-25/Inside-R121/Copies/Copies.lean#L12) | — | — |
| [`Copies.positive_step`](../papers/records-2026-12-25/Inside-R121/Copies/Copies.lean#L19) | — | — |
| [`Copies.square_form`](../papers/records-2026-12-25/Inside-R121/Copies/Copies.lean#L28) | — | — |
| [`Copies.positive_form`](../papers/records-2026-12-25/Inside-R121/Copies/Copies.lean#L35) | — | — |
| [`Copies.sector_square`](../papers/records-2026-12-25/Inside-R121/Copies/Copies.lean#L54) | — | — |
| [`Copies.positive_root`](../papers/records-2026-12-25/Inside-R121/Copies/Copies.lean#L58) | — | — |
| [`Copies.quarter_turn`](../papers/records-2026-12-25/Inside-R121/Copies/Copies.lean#L65) | — | — |
| [`Copies.attained`](../papers/records-2026-12-25/Inside-R121/Copies/Copies.lean#L69) | — | — |
| [`Copies.risk`](../papers/records-2026-12-25/Inside-R121/Copies/Copies.lean#L75) | — | — |

## Inside-R121.Freeze.Winding

[Open `papers/records-2026-12-25/Inside-R121/Freeze/Winding.lean`](../papers/records-2026-12-25/Inside-R121/Freeze/Winding.lean) · 73 lines · [Study](../papers/records-2026-12-25/Inside-R121/Freeze/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R121/Freeze/Winding-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Winding.same_cost`](../papers/records-2026-12-25/Inside-R121/Freeze/Winding.lean#L11) | — | — |
| [`Winding.kernel`](../papers/records-2026-12-25/Inside-R121/Freeze/Winding.lean#L14) | — | — |
| [`Winding.mass`](../papers/records-2026-12-25/Inside-R121/Freeze/Winding.lean#L20) | — | — |
| [`Winding.coefficient`](../papers/records-2026-12-25/Inside-R121/Freeze/Winding.lean#L28) | — | — |
| [`Winding.identify`](../papers/records-2026-12-25/Inside-R121/Freeze/Winding.lean#L33) | — | — |
| [`Winding.three_loads`](../papers/records-2026-12-25/Inside-R121/Freeze/Winding.lean#L39) | — | — |
| [`Winding.mass_shell`](../papers/records-2026-12-25/Inside-R121/Freeze/Winding.lean#L43) | — | — |
| [`Winding.slopes`](../papers/records-2026-12-25/Inside-R121/Freeze/Winding.lean#L52) | — | — |
| [`Winding.bounded_load`](../papers/records-2026-12-25/Inside-R121/Freeze/Winding.lean#L59) | — | — |

## Inside-R121.Horizon.Curvature

[Open `papers/records-2026-12-25/Inside-R121/Horizon/Curvature.lean`](../papers/records-2026-12-25/Inside-R121/Horizon/Curvature.lean) · 60 lines · [Study](../papers/records-2026-12-25/Inside-R121/Horizon/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R121/Horizon/Curvature-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Curvature.removes_time`](../papers/records-2026-12-25/Inside-R121/Horizon/Curvature.lean#L10) | — | — |
| [`Curvature.bent_gap`](../papers/records-2026-12-25/Inside-R121/Horizon/Curvature.lean#L13) | — | — |
| [`Curvature.lower_gap`](../papers/records-2026-12-25/Inside-R121/Horizon/Curvature.lean#L18) | — | — |
| [`Curvature.form_identity`](../papers/records-2026-12-25/Inside-R121/Horizon/Curvature.lean#L31) | — | — |
| [`Curvature.mixed_control`](../papers/records-2026-12-25/Inside-R121/Horizon/Curvature.lean#L35) | — | — |
| [`Curvature.same_boundary`](../papers/records-2026-12-25/Inside-R121/Horizon/Curvature.lean#L39) | — | — |
| [`Curvature.power_test`](../papers/records-2026-12-25/Inside-R121/Horizon/Curvature.lean#L49) | — | — |

## Inside-R121.Latch.Lasting

[Open `papers/records-2026-12-25/Inside-R121/Latch/Lasting.lean`](../papers/records-2026-12-25/Inside-R121/Latch/Lasting.lean) · 79 lines · [Study](../papers/records-2026-12-25/Inside-R121/Latch/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R121/Latch/Lasting-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Lasting.moving_center`](../papers/records-2026-12-25/Inside-R121/Latch/Lasting.lean#L11) | — | — |
| [`Lasting.root_remainder`](../papers/records-2026-12-25/Inside-R121/Latch/Lasting.lean#L14) | — | — |
| [`Lasting.speed_width`](../papers/records-2026-12-25/Inside-R121/Latch/Lasting.lean#L18) | — | — |
| [`Lasting.late_open`](../papers/records-2026-12-25/Inside-R121/Latch/Lasting.lean#L24) | — | — |
| [`Lasting.closed`](../papers/records-2026-12-25/Inside-R121/Latch/Lasting.lean#L28) | — | — |
| [`Lasting.survive`](../papers/records-2026-12-25/Inside-R121/Latch/Lasting.lean#L31) | — | — |
| [`Lasting.clean`](../papers/records-2026-12-25/Inside-R121/Latch/Lasting.lean#L34) | — | — |
| [`Lasting.on_side`](../papers/records-2026-12-25/Inside-R121/Latch/Lasting.lean#L39) | — | — |
| [`Lasting.off_side`](../papers/records-2026-12-25/Inside-R121/Latch/Lasting.lean#L46) | — | — |
| [`Lasting.stable_separation`](../papers/records-2026-12-25/Inside-R121/Latch/Lasting.lean#L53) | — | — |

## Inside-R121.Stability.Cone

[Open `papers/records-2026-12-25/Inside-R121/Stability/Cone.lean`](../papers/records-2026-12-25/Inside-R121/Stability/Cone.lean) · 68 lines · [Study](../papers/records-2026-12-25/Inside-R121/Stability/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R121/Stability/Cone-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`SwitchCone.direct_split`](../papers/records-2026-12-25/Inside-R121/Stability/Cone.lean#L10) | — | — |
| [`SwitchCone.direct_luminal`](../papers/records-2026-12-25/Inside-R121/Stability/Cone.lean#L14) | — | — |
| [`SwitchCone.null_test`](../papers/records-2026-12-25/Inside-R121/Stability/Cone.lean#L18) | — | — |
| [`SwitchCone.local_cost`](../papers/records-2026-12-25/Inside-R121/Stability/Cone.lean#L24) | — | — |
| [`SwitchCone.free_cost`](../papers/records-2026-12-25/Inside-R121/Stability/Cone.lean#L30) | — | — |
| [`SwitchCone.integrated_factor`](../papers/records-2026-12-25/Inside-R121/Stability/Cone.lean#L36) | — | — |
| [`SwitchCone.completion_margin`](../papers/records-2026-12-25/Inside-R121/Stability/Cone.lean#L40) | — | — |
| [`SwitchCone.sufficient`](../papers/records-2026-12-25/Inside-R121/Stability/Cone.lean#L45) | — | — |
| [`SwitchCone.follower_square`](../papers/records-2026-12-25/Inside-R121/Stability/Cone.lean#L55) | — | — |

## Inside-R122.Background.Background

[Open `papers/records-2026-12-25/Inside-R122/Background/Background.lean`](../papers/records-2026-12-25/Inside-R122/Background/Background.lean) · 131 lines · [Study](../papers/records-2026-12-25/Inside-R122/Background/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R122/Background/Background-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Background.enclosure`](../papers/records-2026-12-25/Inside-R122/Background/Background.lean#L11) | — | — |
| [`Background.peak`](../papers/records-2026-12-25/Inside-R122/Background/Background.lean#L17) | — | — |
| [`Background.tent_integral`](../papers/records-2026-12-25/Inside-R122/Background/Background.lean#L22) | — | — |
| [`Background.tent_improves_nec`](../papers/records-2026-12-25/Inside-R122/Background/Background.lean#L25) | — | — |
| [`Background.trap_lower`](../papers/records-2026-12-25/Inside-R122/Background/Background.lean#L31) | — | — |
| [`Background.trap_upper`](../papers/records-2026-12-25/Inside-R122/Background/Background.lean#L36) | — | — |
| [`Background.dilution`](../papers/records-2026-12-25/Inside-R122/Background/Background.lean#L41) | — | — |
| [`Background.dissipation`](../papers/records-2026-12-25/Inside-R122/Background/Background.lean#L46) | — | — |
| [`Background.filtered_oscillation`](../papers/records-2026-12-25/Inside-R122/Background/Background.lean#L50) | — | — |
| [`Background.secular_coefficient`](../papers/records-2026-12-25/Inside-R122/Background/Background.lean#L53) | — | — |
| [`Background.two_powers`](../papers/records-2026-12-25/Inside-R122/Background/Background.lean#L58) | — | — |
| [`Background.third_power`](../papers/records-2026-12-25/Inside-R122/Background/Background.lean#L67) | — | — |
| [`Background.shape`](../papers/records-2026-12-25/Inside-R122/Background/Background.lean#L70) | — | — |
| [`Background.rationalized`](../papers/records-2026-12-25/Inside-R122/Background/Background.lean#L74) | — | — |
| [`Background.affine_pass`](../papers/records-2026-12-25/Inside-R122/Background/Background.lean#L79) | — | — |
| [`Background.repeated`](../papers/records-2026-12-25/Inside-R122/Background/Background.lean#L87) | — | — |
| [`Background.ratio_identity`](../papers/records-2026-12-25/Inside-R122/Background/Background.lean#L92) | — | — |
| [`Background.price_ratio`](../papers/records-2026-12-25/Inside-R122/Background/Background.lean#L96) | — | — |
| [`Background.price_constant`](../papers/records-2026-12-25/Inside-R122/Background/Background.lean#L109) | — | — |

## Inside-R122.Quantum.Quantum

[Open `papers/records-2026-12-25/Inside-R122/Quantum/Quantum.lean`](../papers/records-2026-12-25/Inside-R122/Quantum/Quantum.lean) · 70 lines · [Study](../papers/records-2026-12-25/Inside-R122/Quantum/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R122/Quantum/Quantum-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Quantum.transit`](../papers/records-2026-12-25/Inside-R122/Quantum/Quantum.lean#L10) | — | — |
| [`Quantum.mode_moment`](../papers/records-2026-12-25/Inside-R122/Quantum/Quantum.lean#L14) | — | — |
| [`Quantum.binomial_step`](../papers/records-2026-12-25/Inside-R122/Quantum/Quantum.lean#L17) | — | — |
| [`Quantum.centered_energy`](../papers/records-2026-12-25/Inside-R122/Quantum/Quantum.lean#L20) | — | — |
| [`Quantum.propagation`](../papers/records-2026-12-25/Inside-R122/Quantum/Quantum.lean#L23) | — | — |
| [`Quantum.kernel_gap`](../papers/records-2026-12-25/Inside-R122/Quantum/Quantum.lean#L26) | — | — |
| [`Quantum.purity_cost`](../papers/records-2026-12-25/Inside-R122/Quantum/Quantum.lean#L30) | — | — |
| [`Quantum.reverse_triangle`](../papers/records-2026-12-25/Inside-R122/Quantum/Quantum.lean#L33) | — | — |
| [`Quantum.sample`](../papers/records-2026-12-25/Inside-R122/Quantum/Quantum.lean#L36) | — | — |
| [`Quantum.one_bit`](../papers/records-2026-12-25/Inside-R122/Quantum/Quantum.lean#L45) | — | — |
| [`Quantum.energy_cost`](../papers/records-2026-12-25/Inside-R122/Quantum/Quantum.lean#L49) | — | — |

## Inside-R122.Relay.Relay

[Open `papers/records-2026-12-25/Inside-R122/Relay/Relay.lean`](../papers/records-2026-12-25/Inside-R122/Relay/Relay.lean) · 243 lines · [Study](../papers/records-2026-12-25/Inside-R122/Relay/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R122/Relay/Relay-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Relay.carrier_width`](../papers/records-2026-12-25/Inside-R122/Relay/Relay.lean#L18) | — | — |
| [`Relay.earliest_reply`](../papers/records-2026-12-25/Inside-R122/Relay/Relay.lean#L24) | — | — |
| [`Relay.equality_schedule`](../papers/records-2026-12-25/Inside-R122/Relay/Relay.lean#L29) | — | — |
| [`Relay.full_reach`](../papers/records-2026-12-25/Inside-R122/Relay/Relay.lean#L36) | — | — |
| [`Relay.storage_only`](../papers/records-2026-12-25/Inside-R122/Relay/Relay.lean#L42) | — | — |
| [`Relay.smooth_slack`](../papers/records-2026-12-25/Inside-R122/Relay/Relay.lean#L48) | — | — |
| [`Relay.marginal_form`](../papers/records-2026-12-25/Inside-R122/Relay/Relay.lean#L55) | — | — |
| [`Relay.marginal_increases`](../papers/records-2026-12-25/Inside-R122/Relay/Relay.lean#L63) | — | — |
| [`Relay.marginal_strict`](../papers/records-2026-12-25/Inside-R122/Relay/Relay.lean#L84) | — | — |
| [`Relay.best_density`](../papers/records-2026-12-25/Inside-R122/Relay/Relay.lean#L104) | — | — |
| [`Relay.bracketed_optimum`](../papers/records-2026-12-25/Inside-R122/Relay/Relay.lean#L133) | — | — |
| [`Relay.angular_factor`](../papers/records-2026-12-25/Inside-R122/Relay/Relay.lean#L151) | — | — |
| [`Relay.convex_rate`](../papers/records-2026-12-25/Inside-R122/Relay/Relay.lean#L165) | — | — |
| [`Relay.integrated_rate`](../papers/records-2026-12-25/Inside-R122/Relay/Relay.lean#L180) | — | — |
| [`Relay.tolerance`](../papers/records-2026-12-25/Inside-R122/Relay/Relay.lean#L198) | — | — |
| [`Relay.any_writes`](../papers/records-2026-12-25/Inside-R122/Relay/Relay.lean#L213) | — | — |

## Inside-R122.Shell.Shell

[Open `papers/records-2026-12-25/Inside-R122/Shell/Shell.lean`](../papers/records-2026-12-25/Inside-R122/Shell/Shell.lean) · 104 lines · [Study](../papers/records-2026-12-25/Inside-R122/Shell/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R122/Shell/Shell-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Shell.power_cancels`](../papers/records-2026-12-25/Inside-R122/Shell/Shell.lean#L10) | — | — |
| [`Shell.source_limit`](../papers/records-2026-12-25/Inside-R122/Shell/Shell.lean#L15) | — | — |
| [`Shell.receiving_limit`](../papers/records-2026-12-25/Inside-R122/Shell/Shell.lean#L20) | — | — |
| [`Shell.chain_square`](../papers/records-2026-12-25/Inside-R122/Shell/Shell.lean#L25) | — | — |
| [`Shell.energy_curve`](../papers/records-2026-12-25/Inside-R122/Shell/Shell.lean#L31) | — | — |
| [`Shell.direct_scale`](../papers/records-2026-12-25/Inside-R122/Shell/Shell.lean#L36) | — | — |
| [`Shell.missing_mass`](../papers/records-2026-12-25/Inside-R122/Shell/Shell.lean#L42) | — | — |
| [`Shell.previous_loss_cancels`](../papers/records-2026-12-25/Inside-R122/Shell/Shell.lean#L45) | — | — |
| [`Shell.curvature_id`](../papers/records-2026-12-25/Inside-R122/Shell/Shell.lean#L48) | — | — |
| [`Shell.no_free_split`](../papers/records-2026-12-25/Inside-R122/Shell/Shell.lean#L52) | — | — |
| [`Shell.false_fast`](../papers/records-2026-12-25/Inside-R122/Shell/Shell.lean#L59) | — | — |
| [`Shell.record_conversion`](../papers/records-2026-12-25/Inside-R122/Shell/Shell.lean#L62) | — | — |
| [`Shell.positive_gain_unique`](../papers/records-2026-12-25/Inside-R122/Shell/Shell.lean#L67) | — | — |
| [`Shell.support_scale`](../papers/records-2026-12-25/Inside-R122/Shell/Shell.lean#L73) | — | — |
| [`Shell.same_clocks`](../papers/records-2026-12-25/Inside-R122/Shell/Shell.lean#L80) | — | — |
| [`Shell.same_curve`](../papers/records-2026-12-25/Inside-R122/Shell/Shell.lean#L83) | — | — |

## Inside-R123.Control.Control

[Open `papers/records-2026-12-25/Inside-R123/Control/Control.lean`](../papers/records-2026-12-25/Inside-R123/Control/Control.lean) · 225 lines · [Study](../papers/records-2026-12-25/Inside-R123/Control/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R123/Control/Control-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Control.parabola`](../papers/records-2026-12-25/Inside-R123/Control/Control.lean#L20) | — | — |
| [`Control.semi`](../papers/records-2026-12-25/Inside-R123/Control/Control.lean#L25) | — | — |
| [`Control.clamped_upper`](../papers/records-2026-12-25/Inside-R123/Control/Control.lean#L41) | — | — |
| [`Control.clamped`](../papers/records-2026-12-25/Inside-R123/Control/Control.lean#L83) | — | — |
| [`Control.part_bound`](../papers/records-2026-12-25/Inside-R123/Control/Control.lean#L96) | — | — |
| [`Control.sharp_L2`](../papers/records-2026-12-25/Inside-R123/Control/Control.lean#L110) | — | — |
| [`Control.pressure_margin`](../papers/records-2026-12-25/Inside-R123/Control/Control.lean#L161) | — | — |
| [`Control.mixed_pressure`](../papers/records-2026-12-25/Inside-R123/Control/Control.lean#L170) | — | — |
| [`Control.paired_roots`](../papers/records-2026-12-25/Inside-R123/Control/Control.lean#L191) | — | — |
| [`Control.response`](../papers/records-2026-12-25/Inside-R123/Control/Control.lean#L196) | — | — |
| [`Control.aggregate`](../papers/records-2026-12-25/Inside-R123/Control/Control.lean#L200) | — | — |
| [`Control.phase_bound`](../papers/records-2026-12-25/Inside-R123/Control/Control.lean#L203) | — | — |
| [`Control.leading_constant`](../papers/records-2026-12-25/Inside-R123/Control/Control.lean#L208) | — | — |

## Inside-R123.Crossing.Memory

[Open `papers/records-2026-12-25/Inside-R123/Crossing/Memory.lean`](../papers/records-2026-12-25/Inside-R123/Crossing/Memory.lean) · 230 lines · [Study](../papers/records-2026-12-25/Inside-R123/Crossing/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R123/Crossing/Memory-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Memory.affinity_nonneg`](../papers/records-2026-12-25/Inside-R123/Crossing/Memory.lean#L19) | — | — |
| [`Memory.complement`](../papers/records-2026-12-25/Inside-R123/Crossing/Memory.lean#L22) | — | — |
| [`Memory.affinity_le_one`](../papers/records-2026-12-25/Inside-R123/Crossing/Memory.lean#L30) | — | — |
| [`Memory.binary_identity`](../papers/records-2026-12-25/Inside-R123/Crossing/Memory.lean#L34) | — | — |
| [`Memory.centered_bound`](../papers/records-2026-12-25/Inside-R123/Crossing/Memory.lean#L50) | — | — |
| [`Memory.discrimination`](../papers/records-2026-12-25/Inside-R123/Crossing/Memory.lean#L61) | — | — |
| [`Memory.success`](../papers/records-2026-12-25/Inside-R123/Crossing/Memory.lean#L69) | — | — |
| [`Memory.radius_zero`](../papers/records-2026-12-25/Inside-R123/Crossing/Memory.lean#L76) | — | — |
| [`Memory.radius_one`](../papers/records-2026-12-25/Inside-R123/Crossing/Memory.lean#L81) | — | — |
| [`Memory.radius_sq`](../papers/records-2026-12-25/Inside-R123/Crossing/Memory.lean#L84) | — | — |
| [`Memory.equal_prior`](../papers/records-2026-12-25/Inside-R123/Crossing/Memory.lean#L91) | — | — |
| [`Memory.admissible`](../papers/records-2026-12-25/Inside-R123/Crossing/Memory.lean#L102) | — | — |
| [`Memory.interior_channel`](../papers/records-2026-12-25/Inside-R123/Crossing/Memory.lean#L107) | — | — |
| [`Memory.attainable`](../papers/records-2026-12-25/Inside-R123/Crossing/Memory.lean#L145) | — | — |
| [`Memory.component_gap`](../papers/records-2026-12-25/Inside-R123/Crossing/Memory.lean#L186) | — | — |
| [`Memory.outcome_affinity`](../papers/records-2026-12-25/Inside-R123/Crossing/Memory.lean#L191) | — | — |
| [`Memory.measured_success`](../papers/records-2026-12-25/Inside-R123/Crossing/Memory.lean#L201) | — | — |

## Inside-R123.Crossing.Storage

[Open `papers/records-2026-12-25/Inside-R123/Crossing/Storage.lean`](../papers/records-2026-12-25/Inside-R123/Crossing/Storage.lean) · 282 lines · [Study](../papers/records-2026-12-25/Inside-R123/Crossing/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R123/Crossing/Storage-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Storage.root_band`](../papers/records-2026-12-25/Inside-R123/Crossing/Storage.lean#L21) | — | — |
| [`Storage.cancellation`](../papers/records-2026-12-25/Inside-R123/Crossing/Storage.lean#L27) | — | — |
| [`Storage.rationalize`](../papers/records-2026-12-25/Inside-R123/Crossing/Storage.lean#L32) | — | — |
| [`Storage.denom_bounds`](../papers/records-2026-12-25/Inside-R123/Crossing/Storage.lean#L40) | — | — |
| [`Storage.pointwise`](../papers/records-2026-12-25/Inside-R123/Crossing/Storage.lean#L55) | — | — |
| [`Storage.monotone_load`](../papers/records-2026-12-25/Inside-R123/Crossing/Storage.lean#L66) | — | — |
| [`Storage.plateau`](../papers/records-2026-12-25/Inside-R123/Crossing/Storage.lean#L81) | — | — |
| [`Storage.integral_load`](../papers/records-2026-12-25/Inside-R123/Crossing/Storage.lean#L124) | — | — |
| [`Storage.variation_needed`](../papers/records-2026-12-25/Inside-R123/Crossing/Storage.lean#L144) | — | — |
| [`Storage.required_bins`](../papers/records-2026-12-25/Inside-R123/Crossing/Storage.lean#L148) | — | — |
| [`Storage.target`](../papers/records-2026-12-25/Inside-R123/Crossing/Storage.lean#L153) | — | — |
| [`Storage.example_count`](../papers/records-2026-12-25/Inside-R123/Crossing/Storage.lean#L160) | — | — |
| [`Storage.spin_alone`](../papers/records-2026-12-25/Inside-R123/Crossing/Storage.lean#L169) | — | — |
| [`Storage.bin_tolerance`](../papers/records-2026-12-25/Inside-R123/Crossing/Storage.lean#L173) | — | — |
| [`Storage.variation_jumps`](../papers/records-2026-12-25/Inside-R123/Crossing/Storage.lean#L178) | — | — |
| [`Storage.ramp_bounds`](../papers/records-2026-12-25/Inside-R123/Crossing/Storage.lean#L192) | — | — |
| [`Storage.ramp_derivative_bounds`](../papers/records-2026-12-25/Inside-R123/Crossing/Storage.lean#L201) | — | — |
| [`Storage.pressure`](../papers/records-2026-12-25/Inside-R123/Crossing/Storage.lean#L221) | — | — |
| [`Storage.ramp_first`](../papers/records-2026-12-25/Inside-R123/Crossing/Storage.lean#L230) | — | — |
| [`Storage.ramp_second`](../papers/records-2026-12-25/Inside-R123/Crossing/Storage.lean#L238) | — | — |
| [`Storage.reciprocal_variation`](../papers/records-2026-12-25/Inside-R123/Crossing/Storage.lean#L245) | — | — |

## Inside-R123.Crossing.Transit

[Open `papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean`](../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean) · 366 lines · [Study](../papers/records-2026-12-25/Inside-R123/Crossing/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R123/Crossing/Transit-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Transit.mirror`](../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean#L25) | — | — |
| [`Transit.endpoints`](../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean#L27) | — | — |
| [`Transit.amplitude`](../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean#L29) | — | — |
| [`Transit.reflection`](../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean#L37) | — | — |
| [`Transit.even_response`](../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean#L45) | — | — |
| [`Transit.parity`](../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean#L48) | — | — |
| [`Transit.root_reflection`](../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean#L52) | — | — |
| [`Transit.root_parity`](../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean#L57) | — | — |
| [`Transit.reversed_contrast`](../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean#L61) | — | — |
| [`Transit.window`](../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean#L68) | — | — |
| [`Transit.optimal_ratio`](../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean#L70) | — | — |
| [`Transit.gap_limit`](../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean#L77) | — | — |
| [`Transit.spin_error`](../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean#L84) | — | — |
| [`Transit.two_spin_errors`](../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean#L89) | — | — |
| [`Transit.pair_sq`](../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean#L101) | — | — |
| [`Transit.pair_strict`](../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean#L108) | — | — |
| [`Transit.integrated_pair`](../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean#L124) | — | — |
| [`Transit.strict_phase`](../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean#L138) | — | — |
| [`Transit.branch_split`](../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean#L163) | — | — |
| [`Transit.equal_phase_iff`](../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean#L168) | — | — |
| [`Transit.contrast_identity`](../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean#L190) | — | — |
| [`Transit.growing_denom`](../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean#L202) | — | — |
| [`Transit.pair_narrowing`](../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean#L221) | — | — |
| [`Transit.contrast_narrowing`](../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean#L233) | — | — |
| [`Transit.band_extremes`](../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean#L266) | — | — |
| [`Transit.primitive_deriv`](../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean#L282) | — | — |
| [`Transit.square_moment`](../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean#L294) | — | — |
| [`Transit.zero_split_iff`](../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean#L306) | — | — |
| [`Transit.uniform_spin_error`](../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean#L322) | Two scalar inequalities at the band edges suffice for the whole continuum of carrier loads, at every nonnegative scale. | — |

## Inside-R123.Deposit.Deposit

[Open `papers/records-2026-12-25/Inside-R123/Deposit/Deposit.lean`](../papers/records-2026-12-25/Inside-R123/Deposit/Deposit.lean) · 134 lines · [Study](../papers/records-2026-12-25/Inside-R123/Deposit/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R123/Deposit/Deposit-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Deposit.squared_composition`](../papers/records-2026-12-25/Inside-R123/Deposit/Deposit.lean#L15) | — | — |
| [`Deposit.deeper`](../papers/records-2026-12-25/Inside-R123/Deposit/Deposit.lean#L20) | — | — |
| [`Deposit.two_partitions`](../papers/records-2026-12-25/Inside-R123/Deposit/Deposit.lean#L32) | — | — |
| [`Deposit.midpoint`](../papers/records-2026-12-25/Inside-R123/Deposit/Deposit.lean#L55) | — | — |
| [`Deposit.chord_identity`](../papers/records-2026-12-25/Inside-R123/Deposit/Deposit.lean#L61) | — | — |
| [`Deposit.matched_shift`](../papers/records-2026-12-25/Inside-R123/Deposit/Deposit.lean#L69) | — | — |
| [`Deposit.gain_unique`](../papers/records-2026-12-25/Inside-R123/Deposit/Deposit.lean#L86) | — | — |
| [`Deposit.paired_totals`](../papers/records-2026-12-25/Inside-R123/Deposit/Deposit.lean#L95) | — | — |
| [`Deposit.veto`](../papers/records-2026-12-25/Inside-R123/Deposit/Deposit.lean#L100) | — | — |
| [`Deposit.bell_value`](../papers/records-2026-12-25/Inside-R123/Deposit/Deposit.lean#L104) | — | — |
| [`Deposit.speed_limit`](../papers/records-2026-12-25/Inside-R123/Deposit/Deposit.lean#L108) | — | — |
| [`Deposit.spread_price`](../papers/records-2026-12-25/Inside-R123/Deposit/Deposit.lean#L117) | — | — |

## Inside-R123.Recoil.Recoil

[Open `papers/records-2026-12-25/Inside-R123/Recoil/Recoil.lean`](../papers/records-2026-12-25/Inside-R123/Recoil/Recoil.lean) · 102 lines · [Study](../papers/records-2026-12-25/Inside-R123/Recoil/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R123/Recoil/Recoil-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Recoil.local_energy`](../papers/records-2026-12-25/Inside-R123/Recoil/Recoil.lean#L13) | — | — |
| [`Recoil.local_force`](../papers/records-2026-12-25/Inside-R123/Recoil/Recoil.lean#L18) | — | — |
| [`Recoil.reaction`](../papers/records-2026-12-25/Inside-R123/Recoil/Recoil.lean#L23) | — | — |
| [`Recoil.wrong_direction`](../papers/records-2026-12-25/Inside-R123/Recoil/Recoil.lean#L27) | — | — |
| [`Recoil.hidden_current`](../papers/records-2026-12-25/Inside-R123/Recoil/Recoil.lean#L37) | — | — |
| [`Recoil.mass_energy`](../papers/records-2026-12-25/Inside-R123/Recoil/Recoil.lean#L40) | — | — |
| [`Recoil.velocity_residual`](../papers/records-2026-12-25/Inside-R123/Recoil/Recoil.lean#L48) | — | — |
| [`Recoil.moving_bound`](../papers/records-2026-12-25/Inside-R123/Recoil/Recoil.lean#L60) | — | — |
| [`Recoil.mean_difference`](../papers/records-2026-12-25/Inside-R123/Recoil/Recoil.lean#L65) | — | — |
| [`Recoil.elastic_support`](../papers/records-2026-12-25/Inside-R123/Recoil/Recoil.lean#L68) | — | — |
| [`Recoil.record_recoil`](../papers/records-2026-12-25/Inside-R123/Recoil/Recoil.lean#L72) | — | — |
| [`Recoil.null_tail`](../papers/records-2026-12-25/Inside-R123/Recoil/Recoil.lean#L75) | — | — |
| [`Recoil.energy_centroid`](../papers/records-2026-12-25/Inside-R123/Recoil/Recoil.lean#L84) | — | — |

## Inside-R124.Axis.Axis

[Open `papers/records-2026-12-25/Inside-R124/Axis/Axis.lean`](../papers/records-2026-12-25/Inside-R124/Axis/Axis.lean) · 142 lines · [Study](../papers/records-2026-12-25/Inside-R124/Axis/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R124/Axis/Axis-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Axis.same_law`](../papers/records-2026-12-25/Inside-R124/Axis/Axis.lean#L12) | — | — |
| [`Axis.average_min`](../papers/records-2026-12-25/Inside-R124/Axis/Axis.lean#L14) | — | — |
| [`Axis.unique_average`](../papers/records-2026-12-25/Inside-R124/Axis/Axis.lean#L19) | — | — |
| [`Axis.minimax`](../papers/records-2026-12-25/Inside-R124/Axis/Axis.lean#L25) | — | — |
| [`Axis.minimax_tie`](../papers/records-2026-12-25/Inside-R124/Axis/Axis.lean#L31) | — | — |
| [`Axis.barrier`](../papers/records-2026-12-25/Inside-R124/Axis/Axis.lean#L36) | — | — |
| [`Axis.sector_floor`](../papers/records-2026-12-25/Inside-R124/Axis/Axis.lean#L39) | — | — |
| [`Axis.fourth_order`](../papers/records-2026-12-25/Inside-R124/Axis/Axis.lean#L57) | — | — |
| [`Axis.load_commutes`](../papers/records-2026-12-25/Inside-R124/Axis/Axis.lean#L67) | — | — |
| [`Axis.hop_cancellation`](../papers/records-2026-12-25/Inside-R124/Axis/Axis.lean#L71) | — | — |
| [`Axis.load_difference`](../papers/records-2026-12-25/Inside-R124/Axis/Axis.lean#L74) | — | — |
| [`Axis.comparison_error`](../papers/records-2026-12-25/Inside-R124/Axis/Axis.lean#L82) | — | — |
| [`Axis.completion_budget`](../papers/records-2026-12-25/Inside-R124/Axis/Axis.lean#L86) | — | — |
| [`Axis.device_margin`](../papers/records-2026-12-25/Inside-R124/Axis/Axis.lean#L90) | — | — |
| [`Axis.peak_cost`](../papers/records-2026-12-25/Inside-R124/Axis/Axis.lean#L94) | — | — |
| [`Axis.logical_seams`](../papers/records-2026-12-25/Inside-R124/Axis/Axis.lean#L97) | — | — |
| [`Axis.equal_gap`](../papers/records-2026-12-25/Inside-R124/Axis/Axis.lean#L101) | — | — |
| [`Axis.optimal_contrast`](../papers/records-2026-12-25/Inside-R124/Axis/Axis.lean#L105) | — | — |
| [`Axis.phase_visibility`](../papers/records-2026-12-25/Inside-R124/Axis/Axis.lean#L115) | — | — |
| [`Axis.dual_margin`](../papers/records-2026-12-25/Inside-R124/Axis/Axis.lean#L118) | — | — |

## Inside-R124.Cycle.Cycle

[Open `papers/records-2026-12-25/Inside-R124/Cycle/Cycle.lean`](../papers/records-2026-12-25/Inside-R124/Cycle/Cycle.lean) · 179 lines · [Study](../papers/records-2026-12-25/Inside-R124/Cycle/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R124/Cycle/Cycle-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Cycle.twist`](../papers/records-2026-12-25/Inside-R124/Cycle/Cycle.lean#L17) | — | — |
| [`Cycle.periodic`](../papers/records-2026-12-25/Inside-R124/Cycle/Cycle.lean#L24) | — | — |
| [`Cycle.unwind`](../papers/records-2026-12-25/Inside-R124/Cycle/Cycle.lean#L28) | — | — |
| [`Cycle.lap_counter`](../papers/records-2026-12-25/Inside-R124/Cycle/Cycle.lean#L31) | — | — |
| [`Cycle.ground_state`](../papers/records-2026-12-25/Inside-R124/Cycle/Cycle.lean#L43) | — | — |
| [`Cycle.optimal`](../papers/records-2026-12-25/Inside-R124/Cycle/Cycle.lean#L68) | — | — |
| [`Cycle.saturated`](../papers/records-2026-12-25/Inside-R124/Cycle/Cycle.lean#L79) | — | — |
| [`Cycle.sine_step`](../papers/records-2026-12-25/Inside-R124/Cycle/Cycle.lean#L86) | — | — |
| [`Cycle.sharp_sine`](../papers/records-2026-12-25/Inside-R124/Cycle/Cycle.lean#L93) | — | — |
| [`Cycle.deformed`](../papers/records-2026-12-25/Inside-R124/Cycle/Cycle.lean#L110) | — | — |
| [`Cycle.circular_chord`](../papers/records-2026-12-25/Inside-R124/Cycle/Cycle.lean#L128) | — | — |
| [`Cycle.positive_modes`](../papers/records-2026-12-25/Inside-R124/Cycle/Cycle.lean#L140) | — | — |
| [`Cycle.reflected_readout`](../papers/records-2026-12-25/Inside-R124/Cycle/Cycle.lean#L145) | — | — |
| [`Cycle.midpoint_example`](../papers/records-2026-12-25/Inside-R124/Cycle/Cycle.lean#L148) | — | — |
| [`Cycle.commensurate`](../papers/records-2026-12-25/Inside-R124/Cycle/Cycle.lean#L152) | — | — |
| [`Cycle.fluid`](../papers/records-2026-12-25/Inside-R124/Cycle/Cycle.lean#L156) | — | — |

## Inside-R124.Move.Move

[Open `papers/records-2026-12-25/Inside-R124/Move/Move.lean`](../papers/records-2026-12-25/Inside-R124/Move/Move.lean) · 449 lines · [Study](../papers/records-2026-12-25/Inside-R124/Move/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R124/Move/Move-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Move.point_identity`](../papers/records-2026-12-25/Inside-R124/Move/Move.lean#L24) | — | — |
| [`Move.point_cost`](../papers/records-2026-12-25/Inside-R124/Move/Move.lean#L27) | — | — |
| [`Move.movement`](../papers/records-2026-12-25/Inside-R124/Move/Move.lean#L34) | — | — |
| [`Move.swapped`](../papers/records-2026-12-25/Inside-R124/Move/Move.lean#L52) | — | — |
| [`Move.any_contrast`](../papers/records-2026-12-25/Inside-R124/Move/Move.lean#L65) | — | — |
| [`Move.local_identity`](../papers/records-2026-12-25/Inside-R124/Move/Move.lean#L81) | — | — |
| [`Move.deficit`](../papers/records-2026-12-25/Inside-R124/Move/Move.lean#L89) | — | — |
| [`Move.saturation`](../papers/records-2026-12-25/Inside-R124/Move/Move.lean#L101) | — | — |
| [`Move.active_geometry`](../papers/records-2026-12-25/Inside-R124/Move/Move.lean#L124) | — | — |
| [`Move.identical`](../papers/records-2026-12-25/Inside-R124/Move/Move.lean#L145) | — | — |
| [`Move.perfect_cost`](../papers/records-2026-12-25/Inside-R124/Move/Move.lean#L165) | — | — |
| [`Move.odd_distance`](../papers/records-2026-12-25/Inside-R124/Move/Move.lean#L180) | — | — |
| [`Move.odd_midpoints`](../papers/records-2026-12-25/Inside-R124/Move/Move.lean#L197) | — | — |
| [`Move.dual_point`](../papers/records-2026-12-25/Inside-R124/Move/Move.lean#L202) | — | — |
| [`Move.dual_bound`](../papers/records-2026-12-25/Inside-R124/Move/Move.lean#L213) | — | — |
| [`Move.dual_square`](../papers/records-2026-12-25/Inside-R124/Move/Move.lean#L228) | — | — |
| [`Move.expand`](../papers/records-2026-12-25/Inside-R124/Move/Move.lean#L239) | — | — |
| [`Move.variance`](../papers/records-2026-12-25/Inside-R124/Move/Move.lean#L250) | — | — |
| [`Move.grid_bound`](../papers/records-2026-12-25/Inside-R124/Move/Move.lean#L271) | — | — |
| [`Move.grid_pair`](../papers/records-2026-12-25/Inside-R124/Move/Move.lean#L287) | — | — |
| [`Move.interpolate`](../papers/records-2026-12-25/Inside-R124/Move/Move.lean#L325) | — | — |
| [`Move.odd_floor`](../papers/records-2026-12-25/Inside-R124/Move/Move.lean#L328) | — | — |
| [`Move.last_arc`](../papers/records-2026-12-25/Inside-R124/Move/Move.lean#L338) | — | — |
| [`Move.last_pair`](../papers/records-2026-12-25/Inside-R124/Move/Move.lean#L368) | — | — |
| [`Move.scaled_root`](../papers/records-2026-12-25/Inside-R124/Move/Move.lean#L384) | — | — |
| [`Move.pair_mixture`](../papers/records-2026-12-25/Inside-R124/Move/Move.lean#L389) | — | — |
| [`Move.pair_order`](../papers/records-2026-12-25/Inside-R124/Move/Move.lean#L404) | — | — |
| [`Move.switch`](../papers/records-2026-12-25/Inside-R124/Move/Move.lean#L417) | — | — |

## Inside-R124.Reference.Reference

[Open `papers/records-2026-12-25/Inside-R124/Reference/Reference.lean`](../papers/records-2026-12-25/Inside-R124/Reference/Reference.lean) · 169 lines · [Study](../papers/records-2026-12-25/Inside-R124/Reference/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R124/Reference/Reference-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Reference.same_load`](../papers/records-2026-12-25/Inside-R124/Reference/Reference.lean#L14) | — | — |
| [`Reference.only_match`](../papers/records-2026-12-25/Inside-R124/Reference/Reference.lean#L19) | — | — |
| [`Reference.mistuning`](../papers/records-2026-12-25/Inside-R124/Reference/Reference.lean#L28) | — | — |
| [`Reference.joint_budget`](../papers/records-2026-12-25/Inside-R124/Reference/Reference.lean#L36) | — | — |
| [`Reference.edge`](../papers/records-2026-12-25/Inside-R124/Reference/Reference.lean#L42) | — | — |
| [`Reference.telescoping`](../papers/records-2026-12-25/Inside-R124/Reference/Reference.lean#L47) | — | — |
| [`Reference.path`](../papers/records-2026-12-25/Inside-R124/Reference/Reference.lean#L56) | — | — |
| [`Reference.sine_split`](../papers/records-2026-12-25/Inside-R124/Reference/Reference.lean#L70) | — | — |
| [`Reference.product_limit`](../papers/records-2026-12-25/Inside-R124/Reference/Reference.lean#L79) | — | — |
| [`Reference.visibility_defect`](../papers/records-2026-12-25/Inside-R124/Reference/Reference.lean#L85) | — | — |
| [`Reference.full_cost`](../papers/records-2026-12-25/Inside-R124/Reference/Reference.lean#L95) | — | — |
| [`Reference.two_level`](../papers/records-2026-12-25/Inside-R124/Reference/Reference.lean#L100) | — | — |
| [`Reference.mixture`](../papers/records-2026-12-25/Inside-R124/Reference/Reference.lean#L104) | — | — |
| [`Reference.complementary`](../papers/records-2026-12-25/Inside-R124/Reference/Reference.lean#L110) | — | — |
| [`Reference.charged_cost`](../papers/records-2026-12-25/Inside-R124/Reference/Reference.lean#L114) | — | — |
| [`Reference.charged_attainment`](../papers/records-2026-12-25/Inside-R124/Reference/Reference.lean#L118) | — | — |
| [`Reference.pulse_ratio`](../papers/records-2026-12-25/Inside-R124/Reference/Reference.lean#L135) | — | — |

## Inside-R124.Shape.Cap

[Open `papers/records-2026-12-25/Inside-R124/Shape/Cap.lean`](../papers/records-2026-12-25/Inside-R124/Shape/Cap.lean) · 370 lines · [Study](../papers/records-2026-12-25/Inside-R124/Shape/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R124/Shape/Cap-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Cap.threshold`](../papers/records-2026-12-25/Inside-R124/Shape/Cap.lean#L16) | — | — |
| [`Cap.logloss_bounds`](../papers/records-2026-12-25/Inside-R124/Shape/Cap.lean#L22) | — | — |
| [`Cap.single_label`](../papers/records-2026-12-25/Inside-R124/Shape/Cap.lean#L31) | — | — |
| [`Cap.normalizer`](../papers/records-2026-12-25/Inside-R124/Shape/Cap.lean#L44) | — | — |
| [`Cap.gibbs_mass`](../papers/records-2026-12-25/Inside-R124/Shape/Cap.lean#L50) | — | — |
| [`Cap.gibbs_entropy`](../papers/records-2026-12-25/Inside-R124/Shape/Cap.lean#L59) | — | — |
| [`Cap.guess_one`](../papers/records-2026-12-25/Inside-R124/Shape/Cap.lean#L83) | — | — |
| [`Cap.necessary_error`](../papers/records-2026-12-25/Inside-R124/Shape/Cap.lean#L97) | — | — |
| [`Cap.clip_one`](../papers/records-2026-12-25/Inside-R124/Shape/Cap.lean#L110) | — | — |
| [`Cap.clip_sum`](../papers/records-2026-12-25/Inside-R124/Shape/Cap.lean#L114) | — | — |
| [`Cap.clip_score`](../papers/records-2026-12-25/Inside-R124/Shape/Cap.lean#L127) | — | — |
| [`Cap.jensen_error`](../papers/records-2026-12-25/Inside-R124/Shape/Cap.lean#L137) | — | — |
| [`Cap.log_tangent`](../papers/records-2026-12-25/Inside-R124/Shape/Cap.lean#L152) | — | — |
| [`Cap.spectral_floor`](../papers/records-2026-12-25/Inside-R124/Shape/Cap.lean#L168) | — | — |
| [`Cap.spectral_defect`](../papers/records-2026-12-25/Inside-R124/Shape/Cap.lean#L182) | — | — |
| [`Cap.bounded_cost_floor`](../papers/records-2026-12-25/Inside-R124/Shape/Cap.lean#L205) | — | — |
| [`Cap.test_envelope`](../papers/records-2026-12-25/Inside-R124/Shape/Cap.lean#L225) | — | — |
| [`Cap.gibbs_tight`](../papers/records-2026-12-25/Inside-R124/Shape/Cap.lean#L260) | — | — |
| [`Cap.mean_regret`](../papers/records-2026-12-25/Inside-R124/Shape/Cap.lean#L306) | — | — |
| [`Cap.uniform_error`](../papers/records-2026-12-25/Inside-R124/Shape/Cap.lean#L339) | — | — |

## Inside-R124.Shape.Chords

[Open `papers/records-2026-12-25/Inside-R124/Shape/Chords.lean`](../papers/records-2026-12-25/Inside-R124/Shape/Chords.lean) · 141 lines · [Study](../papers/records-2026-12-25/Inside-R124/Shape/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R124/Shape/Chords-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Chords.balanced_slope`](../papers/records-2026-12-25/Inside-R124/Shape/Chords.lean#L19) | — | — |
| [`Chords.midpoint_pair`](../papers/records-2026-12-25/Inside-R124/Shape/Chords.lean#L26) | — | — |
| [`Chords.subtract`](../papers/records-2026-12-25/Inside-R124/Shape/Chords.lean#L30) | — | — |
| [`Chords.grid`](../papers/records-2026-12-25/Inside-R124/Shape/Chords.lean#L38) | — | — |
| [`Chords.quarter`](../papers/records-2026-12-25/Inside-R124/Shape/Chords.lean#L48) | — | — |
| [`Chords.contraction`](../papers/records-2026-12-25/Inside-R124/Shape/Chords.lean#L68) | — | — |
| [`Chords.stability`](../papers/records-2026-12-25/Inside-R124/Shape/Chords.lean#L98) | — | — |
| [`Chords.rigidity`](../papers/records-2026-12-25/Inside-R124/Shape/Chords.lean#L115) | — | — |
| [`Chords.defect_at_summary`](../papers/records-2026-12-25/Inside-R124/Shape/Chords.lean#L122) | — | — |
| [`Chords.boundary_extension`](../papers/records-2026-12-25/Inside-R124/Shape/Chords.lean#L127) | — | — |

## Inside-R124.Shape.Merge

[Open `papers/records-2026-12-25/Inside-R124/Shape/Merge.lean`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean) · 335 lines · [Study](../papers/records-2026-12-25/Inside-R124/Shape/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R124/Shape/Merge-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Merge.exact_approx`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean#L30) | — | — |
| [`Merge.row`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean#L34) | — | — |
| [`Merge.additive`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean#L41) | — | — |
| [`Merge.pair_minimum`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean#L46) | — | — |
| [`Merge.infimum`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean#L51) | — | — |
| [`Merge.balanced_infimum`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean#L62) | — | — |
| [`Merge.symmetric_scale`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean#L67) | — | — |
| [`Merge.symmetric_midpoint`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean#L74) | — | — |
| [`Merge.approval_gap`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean#L79) | — | — |
| [`Merge.split_gap`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean#L85) | — | — |
| [`Merge.least_gap`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean#L90) | — | — |
| [`Merge.no_positive_minimum`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean#L98) | — | — |
| [`Merge.minimum_exists`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean#L106) | — | — |
| [`Merge.constant_preferences`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean#L114) | — | — |
| [`Merge.finite_collapse`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean#L123) | — | — |
| [`Merge.immediate`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean#L130) | — | — |
| [`Merge.fewer`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean#L143) | — | — |
| [`Merge.count_bound`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean#L155) | — | — |
| [`Merge.capacity`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean#L176) | — | — |
| [`Merge.supporting_order`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean#L194) | — | — |
| [`Merge.second_differences`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean#L199) | — | — |
| [`Merge.coarse_differences`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean#L203) | — | — |
| [`Merge.overhead`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean#L208) | — | — |
| [`Merge.extension`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean#L213) | — | — |
| [`Merge.tree_row`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean#L230) | — | — |
| [`Merge.tree_minimum`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean#L243) | — | — |
| [`Merge.tree_infimum`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean#L248) | — | — |
| [`Merge.same_summary_row`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean#L257) | — | — |
| [`Merge.tree_chord`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean#L265) | — | — |
| [`Merge.tree_error`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean#L280) | — | — |
| [`Merge.tree_regret`](../papers/records-2026-12-25/Inside-R124/Shape/Merge.lean#L292) | — | — |

## Inside-R124.Shape.Shape

[Open `papers/records-2026-12-25/Inside-R124/Shape/Shape.lean`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean) · 589 lines · [Study](../papers/records-2026-12-25/Inside-R124/Shape/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R124/Shape/Shape-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Shape.prob_mix`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L47) | — | — |
| [`Shape.risk_mix`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L55) | — | — |
| [`Shape.risk_nonneg`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L61) | — | — |
| [`Shape.value_le`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L66) | — | — |
| [`Shape.value_concave`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L75) | — | — |
| [`Shape.pair_symm`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L85) | — | — |
| [`Shape.pair_nonneg`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L89) | — | — |
| [`Shape.pair_zero`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L95) | — | — |
| [`Shape.bil_mix`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L107) | — | — |
| [`Shape.bil_difference`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L120) | — | — |
| [`Shape.bil_symm`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L132) | — | — |
| [`Shape.cross`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L142) | — | — |
| [`Shape.gap`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L149) | — | — |
| [`Shape.midpoint`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L156) | — | — |
| [`Shape.negative_type`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L161) | — | — |
| [`Shape.pair_witness`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L170) | — | — |
| [`Shape.directional`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L182) | — | — |
| [`Shape.exact_bound`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L189) | — | — |
| [`Shape.atom_prob`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L207) | — | — |
| [`Shape.atom_risk`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L214) | — | — |
| [`Shape.atom_bil`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L218) | — | — |
| [`Shape.pair_value`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L223) | — | — |
| [`Shape.two_point_energy`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L234) | — | — |
| [`Shape.fit_direction`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L245) | — | — |
| [`Shape.cost_dominates`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L259) | — | — |
| [`Shape.four_cost`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L270) | — | — |
| [`Shape.four_witness`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L280) | — | — |
| [`Shape.normalized_row`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L289) | — | — |
| [`Shape.signed_error`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L305) | — | — |
| [`Shape.cardinal_error`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L346) | — | — |
| [`Shape.off_diagonal`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L361) | — | — |
| [`Shape.four_positive`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L382) | — | — |
| [`Shape.small_quarters`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L403) | — | — |
| [`Shape.quarter_midpoint`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L410) | — | — |
| [`Shape.local_midpoint_error`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L451) | — | — |
| [`Shape.local_midpoint`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L457) | — | — |
| [`Shape.quarter_gap`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L462) | — | — |
| [`Shape.minimum_gap`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L496) | — | — |
| [`Shape.no_minimum`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L503) | — | — |
| [`Shape.finite_collapse`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L514) | — | — |
| [`Shape.coordinates`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L525) | — | — |
| [`Shape.cauchy`](../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean#L529) | — | — |

## Inside-R124.Shape.Split

[Open `papers/records-2026-12-25/Inside-R124/Shape/Split.lean`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean) · 361 lines · [Study](../papers/records-2026-12-25/Inside-R124/Shape/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R124/Shape/Split-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Split.row`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean#L22) | — | — |
| [`Split.purity_formula`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean#L37) | — | — |
| [`Split.uniform_mass`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean#L46) | — | — |
| [`Split.uniform_cost`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean#L49) | — | — |
| [`Split.marginal`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean#L57) | — | — |
| [`Split.split_mass`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean#L63) | — | — |
| [`Split.split_purity`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean#L70) | — | — |
| [`Split.split_cost`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean#L78) | — | — |
| [`Split.hidden_price`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean#L82) | — | — |
| [`Split.invariant_iff`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean#L87) | — | — |
| [`Split.binary`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean#L99) | — | — |
| [`Split.error_budget`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean#L106) | — | — |
| [`Split.shared_budget`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean#L113) | — | — |
| [`Split.fixed_budget`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean#L118) | — | — |
| [`Split.product_power`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean#L131) | — | — |
| [`Split.squeeze`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean#L143) | — | — |
| [`Split.bounded_multiples`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean#L157) | — | — |
| [`Split.uniform_unique`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean#L166) | — | — |
| [`Split.bits_product`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean#L179) | — | — |
| [`Split.bits_ordered`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean#L184) | — | — |
| [`Split.bits_unit`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean#L190) | — | — |
| [`Split.logarithmic`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean#L195) | — | — |
| [`Split.independent_sum`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean#L205) | — | — |
| [`Split.product_purity`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean#L214) | — | — |
| [`Split.independent_hidden`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean#L220) | — | — |
| [`Split.additive_transform`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean#L227) | — | — |
| [`Split.weights_sum`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean#L243) | — | — |
| [`Split.block`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean#L248) | — | — |
| [`Split.rational_grouping`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean#L260) | — | — |
| [`Split.error_attained`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean#L269) | — | — |
| [`Split.continuous_grouping`](../papers/records-2026-12-25/Inside-R124/Shape/Split.lean#L281) | — | — |

## Inside-R125.Copies.Disk

[Open `papers/records-2026-12-25/Inside-R125/Copies/Disk.lean`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean) · 359 lines · [Study](../papers/records-2026-12-25/Inside-R125/Copies/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R125/Copies/Disk-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Disk.tail_filter`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L30) | — | — |
| [`Disk.bit_sum`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L34) | — | — |
| [`Disk.bit_prod`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L44) | — | — |
| [`Disk.min_kernel`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L48) | — | — |
| [`Disk.sep_kernel`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L53) | — | — |
| [`Disk.tail_sum`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L64) | — | — |
| [`Disk.double_sum`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L72) | — | — |
| [`Disk.tail_squares`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L76) | — | — |
| [`Disk.distance_identity`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L90) | — | — |
| [`Disk.signed_identity`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L105) | — | — |
| [`Disk.spread_nonneg`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L110) | — | — |
| [`Disk.refined_bound`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L117) | — | — |
| [`Disk.quadratic_bound`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L124) | — | — |
| [`Disk.lin_step`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L145) | — | — |
| [`Disk.mass_step`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L157) | — | — |
| [`Disk.mean_as_lin`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L162) | — | — |
| [`Disk.mean_step`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L166) | — | — |
| [`Disk.form_step`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L181) | — | — |
| [`Disk.update_swap`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L193) | — | — |
| [`Disk.update_stationary`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L200) | — | — |
| [`Disk.run_form`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L206) | — | — |
| [`Disk.run_spread`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L215) | — | — |
| [`Disk.run_mass`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L221) | — | — |
| [`Disk.run_mean`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L227) | — | — |
| [`Disk.eval_step`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L237) | — | — |
| [`Disk.run_eval`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L248) | — | — |
| [`Disk.gap_shift`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L256) | — | — |
| [`Disk.disk_identity`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L266) | — | — |
| [`Disk.disk_lower`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L276) | — | — |
| [`Disk.linear_lower`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L283) | — | — |
| [`Disk.ratio_shift`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L288) | — | — |
| [`Disk.spread_positive`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L293) | — | — |
| [`Disk.disk_strict`](../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean#L316) | — | — |

## Inside-R125.Copies.Joint

[Open `papers/records-2026-12-25/Inside-R125/Copies/Joint.lean`](../papers/records-2026-12-25/Inside-R125/Copies/Joint.lean) · 253 lines · [Study](../papers/records-2026-12-25/Inside-R125/Copies/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R125/Copies/Joint-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Joint.radius`](../papers/records-2026-12-25/Inside-R125/Copies/Joint.lean#L20) | — | — |
| [`Joint.disk`](../papers/records-2026-12-25/Inside-R125/Copies/Joint.lean#L23) | — | — |
| [`Joint.projection`](../papers/records-2026-12-25/Inside-R125/Copies/Joint.lean#L30) | — | — |
| [`Joint.square_mean`](../papers/records-2026-12-25/Inside-R125/Copies/Joint.lean#L36) | — | — |
| [`Joint.radius_mean`](../papers/records-2026-12-25/Inside-R125/Copies/Joint.lean#L46) | — | — |
| [`Joint.rms`](../papers/records-2026-12-25/Inside-R125/Copies/Joint.lean#L51) | — | — |
| [`Joint.linear_moment`](../papers/records-2026-12-25/Inside-R125/Copies/Joint.lean#L61) | — | — |
| [`Joint.second_moment`](../papers/records-2026-12-25/Inside-R125/Copies/Joint.lean#L71) | — | — |
| [`Joint.two_moments`](../papers/records-2026-12-25/Inside-R125/Copies/Joint.lean#L107) | — | — |
| [`Joint.independent`](../papers/records-2026-12-25/Inside-R125/Copies/Joint.lean#L121) | — | — |
| [`Joint.sixteen`](../papers/records-2026-12-25/Inside-R125/Copies/Joint.lean#L126) | — | — |
| [`Joint.chord`](../papers/records-2026-12-25/Inside-R125/Copies/Joint.lean#L129) | — | — |
| [`Joint.chord_average`](../papers/records-2026-12-25/Inside-R125/Copies/Joint.lean#L136) | — | — |
| [`Joint.three_gap`](../papers/records-2026-12-25/Inside-R125/Copies/Joint.lean#L155) | — | — |
| [`Joint.three`](../papers/records-2026-12-25/Inside-R125/Copies/Joint.lean#L167) | — | — |
| [`Joint.sign_three`](../papers/records-2026-12-25/Inside-R125/Copies/Joint.lean#L177) | — | — |
| [`Joint.total`](../papers/records-2026-12-25/Inside-R125/Copies/Joint.lean#L186) | — | — |
| [`Joint.independent_chord`](../papers/records-2026-12-25/Inside-R125/Copies/Joint.lean#L206) | — | — |
| [`Joint.sixteen_joint_error`](../papers/records-2026-12-25/Inside-R125/Copies/Joint.lean#L211) | — | — |
| [`Joint.orbit_weights`](../papers/records-2026-12-25/Inside-R125/Copies/Joint.lean#L215) | — | — |
| [`Joint.orbit_sharp`](../papers/records-2026-12-25/Inside-R125/Copies/Joint.lean#L225) | — | — |

## Inside-R125.Copies.Vote

[Open `papers/records-2026-12-25/Inside-R125/Copies/Vote.lean`](../papers/records-2026-12-25/Inside-R125/Copies/Vote.lean) · 181 lines · [Study](../papers/records-2026-12-25/Inside-R125/Copies/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R125/Copies/Vote-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Vote.pair`](../papers/records-2026-12-25/Inside-R125/Copies/Vote.lean#L18) | — | — |
| [`Vote.barriers`](../papers/records-2026-12-25/Inside-R125/Copies/Vote.lean#L25) | — | — |
| [`Vote.falling`](../papers/records-2026-12-25/Inside-R125/Copies/Vote.lean#L48) | — | — |
| [`Vote.bounds`](../papers/records-2026-12-25/Inside-R125/Copies/Vote.lean#L63) | — | — |
| [`Vote.exact_five`](../papers/records-2026-12-25/Inside-R125/Copies/Vote.lean#L100) | — | — |
| [`Vote.perfect_majority`](../papers/records-2026-12-25/Inside-R125/Copies/Vote.lean#L105) | — | — |
| [`Vote.cross`](../papers/records-2026-12-25/Inside-R125/Copies/Vote.lean#L110) | — | — |
| [`Vote.five_model`](../papers/records-2026-12-25/Inside-R125/Copies/Vote.lean#L124) | — | — |
| [`Vote.bend_model`](../papers/records-2026-12-25/Inside-R125/Copies/Vote.lean#L142) | — | — |
| [`Vote.sure_model`](../papers/records-2026-12-25/Inside-R125/Copies/Vote.lean#L160) | — | — |

## Inside-R125.Root.Echo

[Open `papers/records-2026-12-25/Inside-R125/Root/Echo.lean`](../papers/records-2026-12-25/Inside-R125/Root/Echo.lean) · 270 lines · [Study](../papers/records-2026-12-25/Inside-R125/Root/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R125/Root/Echo-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Echo.cosine`](../papers/records-2026-12-25/Inside-R125/Root/Echo.lean#L21) | — | — |
| [`Echo.real_amp`](../papers/records-2026-12-25/Inside-R125/Root/Echo.lean#L25) | — | — |
| [`Echo.mean_cos`](../papers/records-2026-12-25/Inside-R125/Root/Echo.lean#L29) | — | — |
| [`Echo.scalar`](../papers/records-2026-12-25/Inside-R125/Root/Echo.lean#L37) | — | — |
| [`Echo.correct`](../papers/records-2026-12-25/Inside-R125/Root/Echo.lean#L43) | — | — |
| [`Echo.cancel`](../papers/records-2026-12-25/Inside-R125/Root/Echo.lean#L50) | — | — |
| [`Echo.matched`](../papers/records-2026-12-25/Inside-R125/Root/Echo.lean#L57) | — | — |
| [`Echo.nontrivial`](../papers/records-2026-12-25/Inside-R125/Root/Echo.lean#L67) | — | — |
| [`Echo.periodic`](../papers/records-2026-12-25/Inside-R125/Root/Echo.lean#L78) | — | — |
| [`Echo.shifted`](../papers/records-2026-12-25/Inside-R125/Root/Echo.lean#L85) | — | — |
| [`Echo.off_diagonal`](../papers/records-2026-12-25/Inside-R125/Root/Echo.lean#L94) | — | — |
| [`Echo.difference`](../papers/records-2026-12-25/Inside-R125/Root/Echo.lean#L101) | — | — |
| [`Echo.orthogonal`](../papers/records-2026-12-25/Inside-R125/Root/Echo.lean#L109) | — | — |
| [`Echo.local_phases`](../papers/records-2026-12-25/Inside-R125/Root/Echo.lean#L121) | — | — |
| [`Echo.scalar_pulse`](../papers/records-2026-12-25/Inside-R125/Root/Echo.lean#L126) | — | — |
| [`Echo.quadratic`](../papers/records-2026-12-25/Inside-R125/Root/Echo.lean#L130) | — | — |
| [`Echo.calibrate`](../papers/records-2026-12-25/Inside-R125/Root/Echo.lean#L139) | — | — |
| [`Echo.sample`](../papers/records-2026-12-25/Inside-R125/Root/Echo.lean#L145) | — | — |
| [`Echo.quadratic_phase`](../papers/records-2026-12-25/Inside-R125/Root/Echo.lean#L151) | — | — |
| [`Echo.phase_error`](../papers/records-2026-12-25/Inside-R125/Root/Echo.lean#L157) | — | — |
| [`Echo.small`](../papers/records-2026-12-25/Inside-R125/Root/Echo.lean#L172) | — | — |
| [`Echo.center`](../papers/records-2026-12-25/Inside-R125/Root/Echo.lean#L184) | — | — |
| [`Echo.meter`](../papers/records-2026-12-25/Inside-R125/Root/Echo.lean#L194) | — | — |
| [`Echo.certificate (Inside-R125.Root.Echo)`](../papers/records-2026-12-25/Inside-R125/Root/Echo.lean#L209) | — | — |
| [`Echo.product_bound`](../papers/records-2026-12-25/Inside-R125/Root/Echo.lean#L221) | — | — |
| [`Echo.separable`](../papers/records-2026-12-25/Inside-R125/Root/Echo.lean#L225) | — | — |
| [`Echo.witness`](../papers/records-2026-12-25/Inside-R125/Root/Echo.lean#L234) | — | — |
| [`Echo.distinguish`](../papers/records-2026-12-25/Inside-R125/Root/Echo.lean#L237) | — | — |

## Inside-R125.Root.Root

[Open `papers/records-2026-12-25/Inside-R125/Root/Root.lean`](../papers/records-2026-12-25/Inside-R125/Root/Root.lean) · 197 lines · [Study](../papers/records-2026-12-25/Inside-R125/Root/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R125/Root/Root-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Root.square_load`](../papers/records-2026-12-25/Inside-R125/Root/Root.lean#L16) | — | — |
| [`Root.linear_root`](../papers/records-2026-12-25/Inside-R125/Root/Root.lean#L20) | — | — |
| [`Root.excess`](../papers/records-2026-12-25/Inside-R125/Root/Root.lean#L25) | — | — |
| [`Root.density_bound`](../papers/records-2026-12-25/Inside-R125/Root/Root.lean#L31) | — | — |
| [`Root.pressure_bounds`](../papers/records-2026-12-25/Inside-R125/Root/Root.lean#L39) | — | — |
| [`Root.spectral_weights`](../papers/records-2026-12-25/Inside-R125/Root/Root.lean#L49) | — | — |
| [`Root.common_process`](../papers/records-2026-12-25/Inside-R125/Root/Root.lean#L54) | — | — |
| [`Root.pulse_variance`](../papers/records-2026-12-25/Inside-R125/Root/Root.lean#L61) | — | — |
| [`Root.density_variance`](../papers/records-2026-12-25/Inside-R125/Root/Root.lean#L64) | — | — |
| [`Root.step_bounds`](../papers/records-2026-12-25/Inside-R125/Root/Root.lean#L68) | — | — |
| [`Root.rising_slack`](../papers/records-2026-12-25/Inside-R125/Root/Root.lean#L88) | — | — |
| [`Root.falling_slack`](../papers/records-2026-12-25/Inside-R125/Root/Root.lean#L94) | — | — |
| [`Root.threshold`](../papers/records-2026-12-25/Inside-R125/Root/Root.lean#L100) | — | — |
| [`Root.potential_cancels`](../papers/records-2026-12-25/Inside-R125/Root/Root.lean#L111) | — | — |
| [`Root.transport_bound`](../papers/records-2026-12-25/Inside-R125/Root/Root.lean#L122) | — | — |
| [`Root.probability_budget`](../papers/records-2026-12-25/Inside-R125/Root/Root.lean#L139) | — | — |
| [`Root.variance_split`](../papers/records-2026-12-25/Inside-R125/Root/Root.lean#L144) | — | — |
| [`Root.meter_bound`](../papers/records-2026-12-25/Inside-R125/Root/Root.lean#L156) | — | — |
| [`Root.read_success`](../papers/records-2026-12-25/Inside-R125/Root/Root.lean#L161) | — | — |
| [`Root.read_bound`](../papers/records-2026-12-25/Inside-R125/Root/Root.lean#L164) | — | — |
| [`Root.exact_action`](../papers/records-2026-12-25/Inside-R125/Root/Root.lean#L170) | — | — |

## Inside-R125.Selection.Selection

[Open `papers/records-2026-12-25/Inside-R125/Selection/Selection.lean`](../papers/records-2026-12-25/Inside-R125/Selection/Selection.lean) · 290 lines · [Study](../papers/records-2026-12-25/Inside-R125/Selection/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R125/Selection/Selection-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Selection.two_vectors`](../papers/records-2026-12-25/Inside-R125/Selection/Selection.lean#L24) | — | — |
| [`Selection.projected`](../papers/records-2026-12-25/Inside-R125/Selection/Selection.lean#L38) | — | — |
| [`Selection.projected_optimal`](../papers/records-2026-12-25/Inside-R125/Selection/Selection.lean#L47) | — | — |
| [`Selection.cross_budget`](../papers/records-2026-12-25/Inside-R125/Selection/Selection.lean#L56) | — | — |
| [`Selection.cap`](../papers/records-2026-12-25/Inside-R125/Selection/Selection.lean#L61) | — | — |
| [`Selection.fixed_pair`](../papers/records-2026-12-25/Inside-R125/Selection/Selection.lean#L75) | — | — |
| [`Selection.frame_budget`](../papers/records-2026-12-25/Inside-R125/Selection/Selection.lean#L83) | — | — |
| [`Selection.one_trial`](../papers/records-2026-12-25/Inside-R125/Selection/Selection.lean#L86) | — | — |
| [`Selection.joint_budget`](../papers/records-2026-12-25/Inside-R125/Selection/Selection.lean#L100) | — | — |
| [`Selection.orientation`](../papers/records-2026-12-25/Inside-R125/Selection/Selection.lean#L109) | — | — |
| [`Selection.convex_witness`](../papers/records-2026-12-25/Inside-R125/Selection/Selection.lean#L122) | — | — |
| [`Selection.three_suffice`](../papers/records-2026-12-25/Inside-R125/Selection/Selection.lean#L136) | — | — |
| [`Selection.shared_axis_angle`](../papers/records-2026-12-25/Inside-R125/Selection/Selection.lean#L190) | — | — |
| [`Selection.two_records`](../papers/records-2026-12-25/Inside-R125/Selection/Selection.lean#L200) | — | — |
| [`Selection.propagation`](../papers/records-2026-12-25/Inside-R125/Selection/Selection.lean#L226) | — | — |
| [`Selection.calibration (Inside-R125.Selection.Selection)`](../papers/records-2026-12-25/Inside-R125/Selection/Selection.lean#L232) | — | — |
| [`Selection.split_fidelity`](../papers/records-2026-12-25/Inside-R125/Selection/Selection.lean#L241) | — | — |
| [`Selection.transverse`](../papers/records-2026-12-25/Inside-R125/Selection/Selection.lean#L254) | — | — |
| [`Selection.contamination`](../papers/records-2026-12-25/Inside-R125/Selection/Selection.lean#L264) | — | — |

## Inside-R125.Transit.Transit

[Open `papers/records-2026-12-25/Inside-R125/Transit/Transit.lean`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean) · 233 lines · [Study](../papers/records-2026-12-25/Inside-R125/Transit/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R125/Transit/Transit-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Transit.cancel_edge`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L14) | — | — |
| [`Transit.common_products`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L17) | — | — |
| [`Transit.common_dynamics`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L22) | — | — |
| [`Transit.bond_positive`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L26) | — | — |
| [`Transit.bond_upper`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L29) | — | — |
| [`Transit.disk_speed`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L32) | — | — |
| [`Transit.speed_limit`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L37) | — | — |
| [`Transit.energy_floor`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L42) | — | — |
| [`Transit.position_bound`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L49) | — | — |
| [`Transit.delivery_speed`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L55) | — | — |
| [`Transit.axis_probability`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L60) | — | — |
| [`Transit.local_mean`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L62) | — | — |
| [`Transit.local_contrast`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L65) | — | — |
| [`Transit.common_flavor`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L68) | — | — |
| [`Transit.prefix_error`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L71) | — | — |
| [`Transit.orbital_contrast`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L77) | — | — |
| [`Transit.snapshot_margin`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L87) | — | — |
| [`Transit.velocity_channel`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L91) | — | — |
| [`Transit.mirror_estimate`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L94) | — | — |
| [`Transit.mode_spacing`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L97) | — | — |
| [`Transit.row_budget`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L102) | — | — |
| [`Transit.finite_hold`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L130) | — | — |
| [`Transit.moving_margin`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L136) | — | — |
| [`Transit.current_factor`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L143) | — | — |
| [`Transit.current_disk`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L146) | — | — |
| [`Transit.current_sum`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L150) | — | — |
| [`Transit.direct_impulse`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L163) | — | — |
| [`Transit.gap_risk`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L171) | — | — |
| [`Transit.closed_frame`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L176) | — | — |
| [`Transit.fourth_projector`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L184) | — | — |
| [`Transit.loop_contrast`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L189) | — | — |
| [`Transit.weighted_speed`](../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean#L194) | — | — |

## Inside-R126.Device.Rank

[Open `papers/records-2026-12-25/Inside-R126/Device/Rank.lean`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean) · 362 lines · [Study](../papers/records-2026-12-25/Inside-R126/Device/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R126/Device/Rank-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Rank.flat_swap`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean#L35) | — | — |
| [`Rank.flat_product`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean#L39) | — | — |
| [`Rank.pair_inner`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean#L45) | — | — |
| [`Rank.repeat_projection`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean#L53) | — | — |
| [`Rank.symmetric`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean#L60) | — | — |
| [`Rank.project_difference`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean#L68) | — | — |
| [`Rank.diagonal_norm`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean#L72) | — | — |
| [`Rank.total_coeff`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean#L79) | — | — |
| [`Rank.total_norm`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean#L84) | — | — |
| [`Rank.cross_coeff`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean#L96) | — | — |
| [`Rank.total_common`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean#L103) | — | — |
| [`Rank.product_corner`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean#L121) | — | — |
| [`Rank.commute`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean#L130) | — | — |
| [`Rank.corner_norm`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean#L137) | — | — |
| [`Rank.pythagoras`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean#L143) | — | — |
| [`Rank.projection_score`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean#L152) | — | — |
| [`Rank.score_le`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean#L161) | — | — |
| [`Rank.cauchy`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean#L166) | — | — |
| [`Rank.product_limit`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean#L174) | — | — |
| [`Rank.terms_of_expansion`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean#L189) | — | — |
| [`Rank.amp_bound`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean#L202) | — | — |
| [`Rank.fidelity_bound`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean#L216) | — | — |
| [`Rank.pure_limit`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean#L222) | — | — |
| [`Rank.mixed_limit`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean#L232) | — | — |
| [`Rank.seventeen`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean#L246) | — | — |
| [`Rank.coordinate_sum`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean#L261) | — | — |
| [`Rank.bessel`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean#L269) | — | — |
| [`Rank.match_frame`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean#L285) | — | — |
| [`Rank.match_flat`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean#L293) | — | — |
| [`Rank.schmidt_terms`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean#L301) | — | — |
| [`Rank.rank_test`](../papers/records-2026-12-25/Inside-R126/Device/Rank.lean#L309) | — | — |

## Inside-R126.Finite.Window

[Open `papers/records-2026-12-25/Inside-R126/Finite/Window.lean`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean) · 493 lines · [Study](../papers/records-2026-12-25/Inside-R126/Finite/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R126/Finite/Window-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Window.restriction`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L23) | — | — |
| [`Window.strip_average`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L28) | — | — |
| [`Window.packing`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L38) | — | — |
| [`Window.late_event`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L46) | — | — |
| [`Window.late_pointwise`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L54) | — | — |
| [`Window.robust`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L64) | Strip-dependent drift and individual, probability-weighted excess losses. | — |
| [`Window.squared_leak`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L86) | — | — |
| [`Window.twenty_eight`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L90) | — | — |
| [`Window.ph_add`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L100) | — | — |
| [`Window.ph_zero`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L103) | — | — |
| [`Window.ph_neg`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L105) | — | — |
| [`Window.ph_pi`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L109) | — | — |
| [`Window.characteristic`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L115) | — | — |
| [`Window.half_turn`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L123) | — | — |
| [`Window.gap_zero`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L132) | — | — |
| [`Window.gap_shift`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L143) | — | — |
| [`Window.allGaps_pos`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L156) | — | — |
| [`Window.allGaps_cover`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L164) | — | — |
| [`Window.orthogonal`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L168) | — | — |
| [`Window.wave_product`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L183) | — | — |
| [`Window.parseval`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L194) | — | — |
| [`Window.frame`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L210) | — | — |
| [`Window.finite_spectrum`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L218) | — | — |
| [`Window.stationary`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L232) | — | — |
| [`Window.event_mass`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L239) | — | — |
| [`Window.clock_limit`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L246) | — | — |
| [`Window.physical_window`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L255) | — | — |
| [`Window.weighted`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L266) | Common trace-distance allowance across all strips. | — |
| [`Window.speed`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L286) | — | — |
| [`Window.shifted_inside`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L290) | — | — |
| [`Window.packet_inside`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L297) | — | — |
| [`Window.strips_separated`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L304) | — | — |
| [`Window.instants_separated`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L310) | — | — |
| [`Window.clock_dimension`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L319) | — | — |
| [`Window.trace_budget`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L324) | — | — |
| [`Window.wave_cap`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L332) | — | — |
| [`Window.spectral_dimension`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L344) | — | — |
| [`Window.arc_projection`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L358) | — | — |
| [`Window.half_turn_required`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L374) | — | — |
| [`Window.fringe`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L389) | — | — |
| [`Window.two_energy_bound`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L404) | — | — |
| [`Window.antipodal_cost`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L426) | — | — |
| [`Window.endpoints_attain`](../papers/records-2026-12-25/Inside-R126/Finite/Window.lean#L442) | — | — |

## Inside-R126.Packet.Travel

[Open `papers/records-2026-12-25/Inside-R126/Packet/Travel.lean`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean) · 476 lines · [Study](../papers/records-2026-12-25/Inside-R126/Packet/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R126/Packet/Travel-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Travel.slowness_deriv`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L31) | — | — |
| [`Travel.gain_transport`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L36) | — | — |
| [`Travel.carrier_deriv`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L47) | — | — |
| [`Travel.scale_shift`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L51) | — | — |
| [`Travel.time_deriv`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L58) | — | — |
| [`Travel.env_deriv`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L73) | — | — |
| [`Travel.env_second`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L81) | — | — |
| [`Travel.carrier_second`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L100) | — | — |
| [`Travel.scale_deriv`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L113) | — | — |
| [`Travel.transport_identity`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L119) | — | — |
| [`Travel.moving_packet`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L134) | — | — |
| [`Travel.transport_laws`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L152) | — | — |
| [`Travel.gain_second`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L167) | — | — |
| [`Travel.load_derivatives`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L179) | — | — |
| [`Travel.second_load_coeff`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L189) | — | — |
| [`Travel.first_load_coeff`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L198) | — | — |
| [`Travel.residual_norm`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L208) | — | — |
| [`Travel.mass_shift`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L229) | — | — |
| [`Travel.wave_norm`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L239) | — | — |
| [`Travel.packet_density`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L243) | — | — |
| [`Travel.mass_deriv`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L249) | — | — |
| [`Travel.mass_interval`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L260) | — | — |
| [`Travel.mass_mixing`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L281) | — | — |
| [`Travel.gate_chain`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L293) | — | — |
| [`Travel.strong_product`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L315) | — | — |
| [`Travel.interaction_bound`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L336) | — | — |
| [`Travel.duhamel`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L353) | — | — |
| [`Travel.event_bound`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L368) | — | — |
| [`Travel.wrong_answer`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L379) | — | — |
| [`Travel.star_deriv`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L395) | — | — |
| [`Travel.probability_rate`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L399) | — | — |
| [`Travel.current_rate`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L411) | — | — |
| [`Travel.continuity`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L420) | — | — |
| [`Travel.net_crossing`](../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean#L431) | — | — |

## Inside-R126.Scattering.Scatter

[Open `papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean) · 446 lines · [Study](../papers/records-2026-12-25/Inside-R126/Scattering/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Scatter.conj_deriv`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L32) | — | — |
| [`Scatter.flux_deriv`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L36) | — | — |
| [`Scatter.flux`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L45) | — | — |
| [`Scatter.continuous_f`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L58) | — | — |
| [`Scatter.continuous_b`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L61) | — | — |
| [`Scatter.budget_nn`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L64) | — | — |
| [`Scatter.budget_conj`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L67) | — | — |
| [`Scatter.step`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L71) | — | — |
| [`Scatter.unit_lower`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L102) | — | — |
| [`Scatter.back_bound`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L106) | — | — |
| [`Scatter.front_bound`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L126) | — | — |
| [`Scatter.input_output`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L140) | — | — |
| [`Scatter.conservation`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L158) | — | — |
| [`Scatter.reflection_bound`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L167) | — | — |
| [`Scatter.transmission_bound`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L181) | — | — |
| [`Scatter.deriv_X`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L212) | — | — |
| [`Scatter.deriv_Y`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L227) | — | — |
| [`Scatter.rot_unit`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L240) | — | — |
| [`Scatter.deriv_rot`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L244) | — | — |
| [`Scatter.deriv_forward`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L248) | — | — |
| [`Scatter.deriv_backward`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L259) | — | — |
| [`Scatter.budget_twist`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L271) | — | — |
| [`Scatter.column_of_wave`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L287) | — | — |
| [`Scatter.mix_deriv`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L307) | — | — |
| [`Scatter.mix_equation`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L311) | — | — |
| [`Scatter.mix_F`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L317) | — | — |
| [`Scatter.mix_B`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L324) | — | — |
| [`Scatter.flux_endpoint`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L330) | — | — |
| [`Scatter.scattering_exists`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L334) | — | — |
| [`Scatter.constant_pair`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L352) | — | — |
| [`Scatter.scattering_unique`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L379) | — | — |
| [`Scatter.certificate`](../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean#L399) | Final scalar scattering certificate. Both amplitudes are in the rotating frame. Requires a fundamental solution, not existence theory for the input wave. | — |

## Inside-R127.Mirror.Mirror

[Open `papers/records-2026-12-25/Inside-R127/Mirror/Mirror.lean`](../papers/records-2026-12-25/Inside-R127/Mirror/Mirror.lean) · 117 lines · [Study](../papers/records-2026-12-25/Inside-R127/Mirror/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R127/Mirror/Mirror-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Mirror.radial`](../papers/records-2026-12-25/Inside-R127/Mirror/Mirror.lean#L14) | — | — |
| [`Mirror.angular`](../papers/records-2026-12-25/Inside-R127/Mirror/Mirror.lean#L20) | — | — |
| [`Mirror.integral_identity`](../papers/records-2026-12-25/Inside-R127/Mirror/Mirror.lean#L26) | — | — |
| [`Mirror.relative_fringe`](../papers/records-2026-12-25/Inside-R127/Mirror/Mirror.lean#L34) | — | — |
| [`Mirror.pair_cancellation`](../papers/records-2026-12-25/Inside-R127/Mirror/Mirror.lean#L40) | — | — |
| [`Mirror.mode_mass`](../papers/records-2026-12-25/Inside-R127/Mirror/Mirror.lean#L54) | — | — |
| [`Mirror.mode_lower`](../papers/records-2026-12-25/Inside-R127/Mirror/Mirror.lean#L58) | — | — |
| [`Mirror.pair_variance`](../papers/records-2026-12-25/Inside-R127/Mirror/Mirror.lean#L69) | — | — |
| [`Mirror.internal_loss`](../papers/records-2026-12-25/Inside-R127/Mirror/Mirror.lean#L74) | — | — |
| [`Mirror.correct`](../papers/records-2026-12-25/Inside-R127/Mirror/Mirror.lean#L81) | — | — |
| [`Mirror.mixture`](../papers/records-2026-12-25/Inside-R127/Mirror/Mirror.lean#L87) | — | — |
| [`Mirror.dephased`](../papers/records-2026-12-25/Inside-R127/Mirror/Mirror.lean#L96) | — | — |
| [`Mirror.no_cross`](../papers/records-2026-12-25/Inside-R127/Mirror/Mirror.lean#L98) | — | — |

## Inside-R127.Plateau.Tag

[Open `papers/records-2026-12-25/Inside-R127/Plateau/Tag.lean`](../papers/records-2026-12-25/Inside-R127/Plateau/Tag.lean) · 245 lines · [Study](../papers/records-2026-12-25/Inside-R127/Plateau/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R127/Plateau/Tag-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Tag.selector`](../papers/records-2026-12-25/Inside-R127/Plateau/Tag.lean#L19) | — | — |
| [`Tag.select_numeric`](../papers/records-2026-12-25/Inside-R127/Plateau/Tag.lean#L34) | — | — |
| [`Tag.phase_distance`](../papers/records-2026-12-25/Inside-R127/Plateau/Tag.lean#L43) | — | — |
| [`Tag.column_sum`](../papers/records-2026-12-25/Inside-R127/Plateau/Tag.lean#L50) | — | — |
| [`Tag.bad_mass`](../papers/records-2026-12-25/Inside-R127/Plateau/Tag.lean#L62) | — | — |
| [`Tag.normalized_bad`](../papers/records-2026-12-25/Inside-R127/Plateau/Tag.lean#L71) | — | — |
| [`Tag.clock_cost`](../papers/records-2026-12-25/Inside-R127/Plateau/Tag.lean#L78) | — | — |
| [`Tag.pulse_symmetry`](../papers/records-2026-12-25/Inside-R127/Plateau/Tag.lean#L86) | — | — |
| [`Tag.integrated`](../papers/records-2026-12-25/Inside-R127/Plateau/Tag.lean#L93) | — | — |
| [`Tag.mass_lower`](../papers/records-2026-12-25/Inside-R127/Plateau/Tag.lean#L104) | — | — |
| [`Tag.scaled`](../papers/records-2026-12-25/Inside-R127/Plateau/Tag.lean#L108) | — | — |
| [`Tag.wrong_mode`](../papers/records-2026-12-25/Inside-R127/Plateau/Tag.lean#L127) | — | — |
| [`Tag.average`](../papers/records-2026-12-25/Inside-R127/Plateau/Tag.lean#L136) | — | — |
| [`Tag.mixed`](../papers/records-2026-12-25/Inside-R127/Plateau/Tag.lean#L154) | — | — |
| [`Tag.false_report`](../papers/records-2026-12-25/Inside-R127/Plateau/Tag.lean#L171) | — | — |
| [`Tag.residence`](../papers/records-2026-12-25/Inside-R127/Plateau/Tag.lean#L181) | — | — |

## Inside-R127.Return.Return

[Open `papers/records-2026-12-25/Inside-R127/Return/Return.lean`](../papers/records-2026-12-25/Inside-R127/Return/Return.lean) · 273 lines · [Study](../papers/records-2026-12-25/Inside-R127/Return/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R127/Return/Return-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Passage.leftWall`](../papers/records-2026-12-25/Inside-R127/Return/Return.lean#L17) | — | — |
| [`Passage.rightWall`](../papers/records-2026-12-25/Inside-R127/Return/Return.lean#L18) | — | — |
| [`Passage.twoImages`](../papers/records-2026-12-25/Inside-R127/Return/Return.lean#L24) | — | — |
| [`Passage.foldMass`](../papers/records-2026-12-25/Inside-R127/Return/Return.lean#L29) | — | — |
| [`Passage.uniqueSheet`](../papers/records-2026-12-25/Inside-R127/Return/Return.lean#L47) | — | — |
| [`Passage.reflectedDeriv`](../papers/records-2026-12-25/Inside-R127/Return/Return.lean#L59) | — | — |
| [`Passage.firstSpace`](../papers/records-2026-12-25/Inside-R127/Return/Return.lean#L65) | — | — |
| [`Passage.secondSpace`](../papers/records-2026-12-25/Inside-R127/Return/Return.lean#L71) | — | — |
| [`Passage.timePart`](../papers/records-2026-12-25/Inside-R127/Return/Return.lean#L77) | — | — |
| [`Passage.residual`](../papers/records-2026-12-25/Inside-R127/Return/Return.lean#L82) | — | — |
| [`Passage.roundTrip`](../papers/records-2026-12-25/Inside-R127/Return/Return.lean#L99) | — | — |
| [`Passage.twoTaps`](../papers/records-2026-12-25/Inside-R127/Return/Return.lean#L103) | — | — |
| [`Passage.eraseTwice`](../papers/records-2026-12-25/Inside-R127/Return/Return.lean#L109) | — | — |
| [`Passage.reflectedTap`](../papers/records-2026-12-25/Inside-R127/Return/Return.lean#L116) | — | — |
| [`Passage.firstTap`](../papers/records-2026-12-25/Inside-R127/Return/Return.lean#L135) | — | — |
| [`Passage.advance`](../papers/records-2026-12-25/Inside-R127/Return/Return.lean#L139) | — | — |
| [`Passage.reset`](../papers/records-2026-12-25/Inside-R127/Return/Return.lean#L143) | — | — |
| [`Passage.firstRecord`](../papers/records-2026-12-25/Inside-R127/Return/Return.lean#L151) | — | — |
| [`Passage.noAbsorber`](../papers/records-2026-12-25/Inside-R127/Return/Return.lean#L159) | — | — |
| [`Passage.insideVisit`](../papers/records-2026-12-25/Inside-R127/Return/Return.lean#L168) | — | — |
| [`Passage.foldCost`](../papers/records-2026-12-25/Inside-R127/Return/Return.lean#L184) | — | — |
| [`Passage.echoPlusWalls`](../papers/records-2026-12-25/Inside-R127/Return/Return.lean#L192) | — | — |
| [`Passage.returnBound`](../papers/records-2026-12-25/Inside-R127/Return/Return.lean#L203) | — | — |
| [`Passage.foldDuhamel`](../papers/records-2026-12-25/Inside-R127/Return/Return.lean#L213) | — | — |
| [`Passage.track`](../papers/records-2026-12-25/Inside-R127/Return/Return.lean#L225) | — | — |
| [`Passage.eventLeak`](../papers/records-2026-12-25/Inside-R127/Return/Return.lean#L236) | — | — |

## Inside-R127.Visits.Visits

[Open `papers/records-2026-12-25/Inside-R127/Visits/Visits.lean`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean) · 413 lines · [Study](../papers/records-2026-12-25/Inside-R127/Visits/README.md) · [Compiler report](../papers/records-2026-12-25/Inside-R127/Visits/Visits-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Visits.shift`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L35) | — | — |
| [`Visits.same_label`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L42) | — | — |
| [`Visits.diagonal`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L54) | — | — |
| [`Visits.separate`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L60) | — | — |
| [`Visits.family`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L80) | — | — |
| [`Visits.register_bound`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L91) | — | — |
| [`Visits.fresh`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L109) | — | — |
| [`Visits.advance`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L112) | — | — |
| [`Visits.wrap`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L123) | — | — |
| [`Visits.arbitrary_suffix`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L132) | — | — |
| [`Visits.records_first`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L147) | — | — |
| [`Visits.memory_size`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L156) | — | — |
| [`Visits.dissipation`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L172) | — | — |
| [`Visits.centered`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L181) | — | — |
| [`Visits.tangent`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L188) | — | — |
| [`Visits.loss`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L195) | — | — |
| [`Visits.spread`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L204) | — | — |
| [`Visits.allowance`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L212) | — | — |
| [`Visits.series_bound`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L224) | — | — |
| [`Visits.reversible`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L239) | — | — |
| [`Visits.average`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L251) | — | — |
| [`Visits.threshold`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L261) | — | — |
| [`Visits.thousand_binary`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L265) | — | — |
| [`Visits.blank_contraction`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L278) | — | — |
| [`Visits.blank_erasure`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L289) | — | — |
| [`Visits.blank_complement`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L293) | — | — |
| [`Visits.positive_part`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L303) | — | — |
| [`Visits.square_center`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L310) | — | — |
| [`Visits.indefinite`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L318) | — | — |
| [`Visits.collision`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L328) | — | — |
| [`Visits.dimension_step`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L342) | — | — |
| [`Visits.growth`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L351) | — | — |
| [`Visits.total_memory`](../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean#L365) | — | — |
