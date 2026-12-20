# Selected formal statements in the 13 theory papers

[Programme proof directory](../../proofs/README.md) · [Papers](README.md) · [Check procedure](CHECKS.md)

There are **566 entries under 554 distinct names** in the original audit logs. The 12 statements in the EchoLadder namespace appear in T11 and T12. The index counts names within this supplement only. A name can cover just one algebraic step. It cannot stand for an entire article. This list excludes imported dependencies, including the reused InsideKernel sources in T05.

Open a declaration to inspect the actual assumptions. Its companion audit shows which axioms Lean reported. The [programme search index](../../proofs/records.md) lists 559 distinct public theorem and lemma declarations plus six private helpers across 70 distinct files. Five public helpers lack a separate printed axiom report. The reading guides link all 71 module copies including the repeated Ladder file.

| Study | Modules | Entries |
|---|---:|---:|
| [T01](#t01) · [What the Echo Can Prove](01-echo/README.md) | 7 | 37 |
| [T02](#t02) · [From a Switch to a Star](02-star/README.md) | 6 | 40 |
| [T03](#t03) · [When the Clocks Move](03-clocks/README.md) | 9 | 55 |
| [T04](#t04) · [How the Star Answers](04-sound/README.md) | 6 | 29 |
| [T05](#t05) · [The Third Return](05-return/README.md) | 8 | 83 |
| [T06](#t06) · [The 1909 Test](06-1909/README.md) | 4 | 43 |
| [T07](#t07) · [How Far Apart Are Two Records?](07-distance/README.md) | 6 | 54 |
| [T08](#t08) · [Can Equilibrium Build a Ruler?](08-equilibrium/README.md) | 4 | 29 |
| [T09](#t09) · [What Survives a Collision?](09-collisions/README.md) | 4 | 32 |
| [T10](#t10) · [The Thirty-Fourth Carrier](10-carriers/README.md) | 4 | 28 |
| [T11](#t11) · [Can a Record Catch the Fastest Signal?](11-signal/README.md) | 4 | 32 |
| [T12](#t12) · [Can the Next Observer Always Follow?](12-repeatability/README.md) | 6 | 45 |
| [T13](#t13) · [What Can Seven Measurements Decide?](13-seven/README.md) | 3 | 59 |

## T01

[What the Echo Can Prove](01-echo/README.md) · [PDF](01-echo/source/paper.pdf)

### Cut

[Source](01-echo/source/Cut.lean) · [Axiom report](01-echo/source/Cut-audit.txt)

- [Cut.split_pair](01-echo/source/Cut.lean#L20)
- [Cut.reconstruct](01-echo/source/Cut.lean#L41)
- [Cut.rigidity](01-echo/source/Cut.lean#L47)
- [Cut.all_cuts](01-echo/source/Cut.lean#L55)
- [Cut.stability](01-echo/source/Cut.lean#L66)

### Echo

[Source](01-echo/source/Echo.lean) · [Axiom report](01-echo/source/Echo-audit.txt)

- [Echo.defect](01-echo/source/Echo.lean#L16)
- [Echo.telescope](01-echo/source/Echo.lean#L23)
- [Echo.finite_count](01-echo/source/Echo.lean#L37)
- [Echo.mean_count](01-echo/source/Echo.lean#L42)
- [Echo.calibration_iff](01-echo/source/Echo.lean#L53)
- [Echo.equal_cells](01-echo/source/Echo.lean#L69)

### Latch

[Source](01-echo/source/Latch.lean) · [Axiom report](01-echo/source/Latch-audit.txt)

- [Latch.room](01-echo/source/Latch.lean#L12)
- [Latch.response](01-echo/source/Latch.lean#L15)
- [Latch.no_swap](01-echo/source/Latch.lean#L33)

### Optics

[Source](01-echo/source/Optics.lean) · [Axiom report](01-echo/source/Optics-audit.txt)

- [OpticalBalance.kernel_second](01-echo/source/Optics.lean#L45)
- [OpticalBalance.rate_is_slope](01-echo/source/Optics.lean#L59)
- [OpticalBalance.corrected_iff](01-echo/source/Optics.lean#L66)
- [OpticalBalance.uncorrected_residual](01-echo/source/Optics.lean#L81)
- [OpticalBalance.shear_obstruction](01-echo/source/Optics.lean#L90)
- [OpticalBalance.affine_iff](01-echo/source/Optics.lean#L106)
- [OpticalBalance.segment_iff](01-echo/source/Optics.lean#L135)
- [OpticalBalance.vacuum_wave_not_affine](01-echo/source/Optics.lean#L171)

### Quantum

[Source](01-echo/source/Quantum.lean) · [Axiom report](01-echo/source/Quantum-audit.txt)

- [RecordTest.defect_iff](01-echo/source/Quantum.lean#L74)
- [RecordTest.ratio_admissible](01-echo/source/Quantum.lean#L152)
- [RecordTest.defect_iff_forced](01-echo/source/Quantum.lean#L184)
- [RecordTest.unique_chance_iff](01-echo/source/Quantum.lean#L209)

### Shell

[Source](01-echo/source/Shell.lean) · [Axiom report](01-echo/source/Shell-audit.txt)

- [ShellEcho.root_echo](01-echo/source/Shell.lean#L21)
- [ShellEcho.even_echo](01-echo/source/Shell.lean#L27)
- [ShellEcho.shell_excess](01-echo/source/Shell.lean#L34)
- [ShellEcho.shell_count](01-echo/source/Shell.lean#L44)
- [ShellEcho.unchanged_before](01-echo/source/Shell.lean#L58)
- [ShellEcho.first_arrival](01-echo/source/Shell.lean#L69)
- [ShellEcho.root_shell_count](01-echo/source/Shell.lean#L78)

### Thermometer

[Source](01-echo/source/Thermometer.lean) · [Axiom report](01-echo/source/Thermometer-audit.txt)

- [Thermometer.bracket](01-echo/source/Thermometer.lean#L15)
- [Thermometer.gap_bound](01-echo/source/Thermometer.lean#L29)
- [Thermometer.calibrated_iff](01-echo/source/Thermometer.lean#L48)
- [Thermometer.clock_bound](01-echo/source/Thermometer.lean#L64)


## T02

[From a Switch to a Star](02-star/README.md) · [PDF](02-star/source/paper.pdf)

### Coherence

[Source](02-star/source/Coherence.lean) · [Axiom report](02-star/source/Coherence-audit.txt)

- [Coherence.pure](02-star/source/Coherence.lean#L17)
- [Coherence.same_diagonal](02-star/source/Coherence.lean#L28)
- [Coherence.energy](02-star/source/Coherence.lean#L32)
- [Coherence.obstruction](02-star/source/Coherence.lean#L38)
- [Coherence.repair](02-star/source/Coherence.lean#L53)

### Flux

[Source](02-star/source/Flux.lean) · [Axiom report](02-star/source/Flux-audit.txt)

- [GraphFlux.green](02-star/source/Flux.lean#L30)
- [GraphFlux.combine](02-star/source/Flux.lean#L52)
- [GraphFlux.transfer](02-star/source/Flux.lean#L61)
- [GraphFlux.residual](02-star/source/Flux.lean#L66)
- [GraphFlux.balance](02-star/source/Flux.lean#L79)
- [GraphFlux.all_windows_iff](02-star/source/Flux.lean#L94)
- [GraphFlux.closed_total](02-star/source/Flux.lean#L115)
- [GraphFlux.local_obstruction](02-star/source/Flux.lean#L123)
- [GraphFlux.point_response](02-star/source/Flux.lean#L139)
- [GraphFlux.two_window_obstruction](02-star/source/Flux.lean#L151)
- [GraphFlux.ball_value](02-star/source/Flux.lean#L170)
- [GraphFlux.interior_moment](02-star/source/Flux.lean#L182)
- [GraphFlux.nested_ball_obstruction](02-star/source/Flux.lean#L216)

### Marginal

[Source](02-star/source/Marginal.lean) · [Axiom report](02-star/source/Marginal-audit.txt)

- [Marginal.coupling](02-star/source/Marginal.lean#L17)
- [Marginal.curvature](02-star/source/Marginal.lean#L28)
- [Marginal.reciprocity](02-star/source/Marginal.lean#L36)
- [Marginal.marginal](02-star/source/Marginal.lean#L44)
- [Marginal.mass_derivative](02-star/source/Marginal.lean#L64)

### Order

[Source](02-star/source/Order.lean) · [Axiom report](02-star/source/Order-audit.txt)

- [EdgeOrder.mu_pos](02-star/source/Order.lean#L24)
- [EdgeOrder.usual_residual](02-star/source/Order.lean#L28)
- [EdgeOrder.usual_negative](02-star/source/Order.lean#L38)
- [EdgeOrder.swapped_residual](02-star/source/Order.lean#L45)
- [EdgeOrder.blend_residual](02-star/source/Order.lean#L53)
- [EdgeOrder.blend_exact_iff](02-star/source/Order.lean#L61)
- [EdgeOrder.equal_density](02-star/source/Order.lean#L66)

### Radial

[Source](02-star/source/Radial.lean) · [Axiom report](02-star/source/Radial-audit.txt)

- [StaticRadial.energy_response](02-star/source/Radial.lean#L17)
- [StaticRadial.hydrostatic](02-star/source/Radial.lean#L33)
- [StaticRadial.flux_deriv](02-star/source/Radial.lean#L50)
- [StaticRadial.regular_center](02-star/source/Radial.lean#L63)

### TwoApart

[Source](02-star/source/TwoApart.lean) · [Axiom report](02-star/source/TwoApart-audit.txt)

- [TwoApart.jacobi_constraints](02-star/source/TwoApart.lean#L42)
- [TwoApart.jacobi_fails](02-star/source/TwoApart.lean#L56)
- [TwoApart.forced](02-star/source/TwoApart.lean#L8)
- [TwoApart.coeff_deriv](02-star/source/TwoApart.lean#L16)
- [TwoApart.cubic](02-star/source/TwoApart.lean#L28)
- [TwoApart.obstruct](02-star/source/TwoApart.lean#L33)


## T03

[When the Clocks Move](03-clocks/README.md) · [PDF](03-clocks/source/paper.pdf)

### Balance

[Source](03-clocks/source/Balance.lean) · [Axiom report](03-clocks/source/Balance-audit.txt)

- [Balance.order_effect](03-clocks/source/Balance.lean#L59)
- [Balance.thermodynamic](03-clocks/source/Balance.lean#L13)
- [Balance.isolated](03-clocks/source/Balance.lean#L21)
- [Balance.work](03-clocks/source/Balance.lean#L28)
- [Balance.derivative_freedom](03-clocks/source/Balance.lean#L38)
- [Balance.radar](03-clocks/source/Balance.lean#L45)

### Current

[Source](03-clocks/source/Current.lean) · [Axiom report](03-clocks/source/Current-audit.txt)

- [ChainCurrent.site_split](03-clocks/source/Current.lean#L32)
- [ChainCurrent.bracket_eq](03-clocks/source/Current.lean#L45)
- [ChainCurrent.weighted_continuity](03-clocks/source/Current.lean#L59)
- [ChainCurrent.continuity](03-clocks/source/Current.lean#L77)
- [ChainCurrent.local_continuity](03-clocks/source/Current.lean#L84)
- [ChainCurrent.total_conserved](03-clocks/source/Current.lean#L90)

### Diamond

[Source](03-clocks/source/Diamond.lean) · [Axiom report](03-clocks/source/Diamond-audit.txt)

- [LocalCircuit.reads_unchanged](03-clocks/source/Diamond.lean#L31)
- [LocalCircuit.diamond](03-clocks/source/Diamond.lean#L48)
- [LocalCircuit.schedule_swap](03-clocks/source/Diamond.lean#L57)

### Faces

[Source](03-clocks/source/Faces.lean) · [Axiom report](03-clocks/source/Faces-audit.txt)

- [MovingFaces.normal_deriv](03-clocks/source/Faces.lean#L19)
- [MovingFaces.tilted_deriv](03-clocks/source/Faces.lean#L33)
- [MovingFaces.midpoint_mean](03-clocks/source/Faces.lean#L43)
- [MovingFaces.moving_mean](03-clocks/source/Faces.lean#L48)
- [MovingFaces.shift_from_normal](03-clocks/source/Faces.lean#L80)
- [MovingFaces.shift_eq](03-clocks/source/Faces.lean#L86)
- [MovingFaces.cell_deriv](03-clocks/source/Faces.lean#L95)
- [MovingFaces.cell_split](03-clocks/source/Faces.lean#L105)
- [MovingFaces.cotangent_pairing](03-clocks/source/Faces.lean#L112)

### Gravity

[Source](03-clocks/source/Gravity.lean) · [Axiom report](03-clocks/source/Gravity-audit.txt)

- [SphericalMotion.lapse](03-clocks/source/Gravity.lean#L19)
- [SphericalMotion.compatibility](03-clocks/source/Gravity.lean#L29)
- [SphericalMotion.first_law](03-clocks/source/Gravity.lean#L51)
- [SphericalMotion.geometric_rate](03-clocks/source/Gravity.lean#L58)
- [SphericalMotion.gamma_rate](03-clocks/source/Gravity.lean#L67)
- [SphericalMotion.gamma_motion](03-clocks/source/Gravity.lean#L75)
- [SphericalMotion.radial_scale](03-clocks/source/Gravity.lean#L84)
- [SphericalMotion.acceleration_product](03-clocks/source/Gravity.lean#L105)
- [SphericalMotion.acceleration](03-clocks/source/Gravity.lean#L116)
- [SphericalMotion.turnaround](03-clocks/source/Gravity.lean#L126)

### Lift

[Source](03-clocks/source/Lift.lean) · [Axiom report](03-clocks/source/Lift-audit.txt)

- [MovingLift.transport_same](03-clocks/source/Lift.lean#L22)
- [MovingLift.transport_comp](03-clocks/source/Lift.lean#L26)
- [MovingLift.path_independent](03-clocks/source/Lift.lean#L37)
- [MovingLift.closed_path](03-clocks/source/Lift.lean#L43)
- [MovingLift.lift_derivative](03-clocks/source/Lift.lean#L58)
- [MovingLift.lift_commutator](03-clocks/source/Lift.lean#L70)

### Mixed

[Source](03-clocks/source/Mixed.lean) · [Axiom report](03-clocks/source/Mixed-audit.txt)

- [MixedResidual.identity](03-clocks/source/Mixed.lean#L11)
- [MixedResidual.iff_zero](03-clocks/source/Mixed.lean#L19)

### Sampling

[Source](03-clocks/source/Sampling.lean) · [Axiom report](03-clocks/source/Sampling-audit.txt)

- [TiltSampling.impulse_values](03-clocks/source/Sampling.lean#L21)
- [TiltSampling.gap_two](03-clocks/source/Sampling.lean#L31)
- [TiltSampling.leading](03-clocks/source/Sampling.lean#L48)
- [TiltSampling.coeff_pos](03-clocks/source/Sampling.lean#L56)
- [TiltSampling.signed_nonzero](03-clocks/source/Sampling.lean#L61)
- [TiltSampling.no_local_commutation](03-clocks/source/Sampling.lean#L73)

### Shell

[Source](03-clocks/source/Shell.lean) · [Axiom report](03-clocks/source/Shell-audit.txt)

- [MovingShell.face_iff](03-clocks/source/Shell.lean#L20)
- [MovingShell.unique_face](03-clocks/source/Shell.lean#L37)
- [MovingShell.cell_cancel](03-clocks/source/Shell.lean#L47)
- [MovingShell.cell_derivative](03-clocks/source/Shell.lean#L56)
- [MovingShell.mass_rate_iff](03-clocks/source/Shell.lean#L67)
- [MovingShell.mass_cancel](03-clocks/source/Shell.lean#L81)
- [MovingShell.mass_derivative](03-clocks/source/Shell.lean#L89)


## T04

[How the Star Answers](04-sound/README.md) · [PDF](04-sound/source/paper.pdf)

### Acoustic

[Source](04-sound/source/Acoustic.lean) · [Axiom report](04-sound/source/Acoustic-audit.txt)

- [Acoustic.principal](04-sound/source/Acoustic.lean#L17)
- [Acoustic.spectrum](04-sound/source/Acoustic.lean#L28)
- [Acoustic.sound_trace](04-sound/source/Acoustic.lean#L40)
- [Acoustic.path_derivative](04-sound/source/Acoustic.lean#L51)
- [Acoustic.quadratic_upper](04-sound/source/Acoustic.lean#L65)
- [Acoustic.error_bound](04-sound/source/Acoustic.lean#L86)
- [Acoustic.reciprocal](04-sound/source/Acoustic.lean#L105)

### Bridge

[Source](04-sound/source/Bridge.lean) · [Axiom report](04-sound/source/Bridge-audit.txt)

- [ObserverBridge.two_channels](04-sound/source/Bridge.lean#L14)

### Cut

[Source](04-sound/source/Cut.lean) · [Axiom report](04-sound/source/Cut-audit.txt)

- [FaceSplice.strip](04-sound/source/Cut.lean#L26)
- [FaceSplice.splice_bound](04-sound/source/Cut.lean#L49)
- [FaceSplice.face_bound](04-sound/source/Cut.lean#L78)
- [FaceSplice.mix_bound](04-sound/source/Cut.lean#L107)
- [FaceSplice.shell_bound](04-sound/source/Cut.lean#L119)
- [FaceSplice.prefix_width](04-sound/source/Cut.lean#L129)
- [FaceSplice.material_face](04-sound/source/Cut.lean#L166)

### Frames

[Source](04-sound/source/Frames.lean) · [Axiom report](04-sound/source/Frames-audit.txt)

- [RadialFrames.inverse_tilt](04-sound/source/Frames.lean#L24)
- [RadialFrames.boost](04-sound/source/Frames.lean#L30)
- [RadialFrames.residual](04-sound/source/Frames.lean#L36)
- [RadialFrames.tilted_iff](04-sound/source/Frames.lean#L44)
- [RadialFrames.work_iff](04-sound/source/Frames.lean#L52)
- [RadialFrames.pair_of_flux](04-sound/source/Frames.lean#L77)
- [RadialFrames.pair_gap](04-sound/source/Frames.lean#L86)
- [RadialFrames.multiplier](04-sound/source/Frames.lean#L97)
- [RadialFrames.unique_flux](04-sound/source/Frames.lean#L117)

### Index

[Source](04-sound/source/Index.lean) · [Axiom report](04-sound/source/Index-audit.txt)

- [LaurentIndex.extreme_lag](04-sound/source/Index.lean#L17)
- [LaurentIndex.singleton_support](04-sound/source/Index.lean#L35)
- [LaurentIndex.unit_monomial](04-sound/source/Index.lean#L57)
- [LaurentIndex.signed_cancellation](04-sound/source/Index.lean#L82)

### Rest

[Source](04-sound/source/Rest.lean) · [Axiom report](04-sound/source/Rest-audit.txt)

- [Centre.zero_start](04-sound/source/Rest.lean#L12)


## T05

[The Third Return](05-return/README.md) · [PDF](05-return/source/paper.pdf)

### Crowd

[Source](05-return/source/Crowd.lean) · [Axiom report](05-return/source/Crowd-audit.txt)

- [ThirdTick.room](05-return/source/Crowd.lean#L16)
- [ThirdTick.ring_room](05-return/source/Crowd.lean#L19)
- [ThirdTick.two_identities](05-return/source/Crowd.lean#L26)
- [ThirdTick.unit](05-return/source/Crowd.lean#L35)
- [ThirdTick.first](05-return/source/Crowd.lean#L44)
- [ThirdTick.second](05-return/source/Crowd.lean#L45)
- [ThirdTick.third](05-return/source/Crowd.lean#L47)
- [ThirdTick.splits](05-return/source/Crowd.lean#L51)
- [ThirdTick.witness](05-return/source/Crowd.lean#L55)
- [ThirdTick.both_allowed](05-return/source/Crowd.lean#L67)

### Energy

[Source](05-return/source/Energy.lean) · [Axiom report](05-return/source/Energy-audit.txt)

- [AcousticEnergy.antisymmetry](05-return/source/Energy.lean#L10)
- [AcousticEnergy.trace_bound](05-return/source/Energy.lean#L15)
- [AcousticEnergy.characteristic](05-return/source/Energy.lean#L32)
- [AcousticEnergy.transfer](05-return/source/Energy.lean#L44)
- [AcousticEnergy.dilute](05-return/source/Energy.lean#L59)
- [AcousticEnergy.selected](05-return/source/Energy.lean#L70)

### Moments

[Source](05-return/source/Moments.lean) · [Axiom report](05-return/source/Moments-audit.txt)

- [TwoPole.orthogonal](05-return/source/Moments.lean#L172)
- [TwoPole.square_fitted](05-return/source/Moments.lean#L178)
- [TwoPole.square_sum](05-return/source/Moments.lean#L190)
- [TwoPole.guard_identity](05-return/source/Moments.lean#L199)
- [TwoPole.guard_nonneg](05-return/source/Moments.lean#L204)
- [TwoPole.guard_zero](05-return/source/Moments.lean#L209)
- [TwoPole.two_distinct](05-return/source/Moments.lean#L223)
- [TwoPole.exactly_two](05-return/source/Moments.lean#L236)
- [TwoPole.remote_bound](05-return/source/Moments.lean#L262)
- [TwoPole.square_error](05-return/source/Moments.lean#L279)
- [TwoPole.noisy_guard](05-return/source/Moments.lean#L308)
- [TwoPole.variance](05-return/source/Moments.lean#L33)
- [TwoPole.variance_pos](05-return/source/Moments.lean#L38)
- [TwoPole.numerator_sum](05-return/source/Moments.lean#L43)
- [TwoPole.numerator_product](05-return/source/Moments.lean#L49)
- [TwoPole.recovery](05-return/source/Moments.lean#L55)
- [TwoPole.zero_drift](05-return/source/Moments.lean#L62)
- [TwoPole.balanced_example](05-return/source/Moments.lean#L68)
- [TwoPole.moment_bound](05-return/source/Moments.lean#L80)
- [TwoPole.product_error](05-return/source/Moments.lean#L88)
- [TwoPole.minor_error](05-return/source/Moments.lean#L105)
- [TwoPole.minor_bounds](05-return/source/Moments.lean#L114)
- [TwoPole.ratio_error](05-return/source/Moments.lean#L126)
- [TwoPole.stability](05-return/source/Moments.lean#L138)
- [TwoPole.reject_zero](05-return/source/Moments.lean#L153)

### Reach

[Source](05-return/source/Reach.lean) · [Axiom report](05-return/source/Reach-audit.txt)

- [EchoReach.start](05-return/source/Reach.lean#L23)
- [EchoReach.step](05-return/source/Reach.lean#L30)
- [EchoReach.grows](05-return/source/Reach.lean#L46)
- [EchoReach.frozen](05-return/source/Reach.lean#L50)
- [EchoReach.growth](05-return/source/Reach.lean#L61)
- [EchoReach.horizon](05-return/source/Reach.lean#L78)
- [EchoReach.plateau](05-return/source/Reach.lean#L87)
- [EchoReach.column_span](05-return/source/Reach.lean#L99)
- [EchoReach.echo_rank](05-return/source/Reach.lean#L115)
- [EchoReach.stop_from_echoes](05-return/source/Reach.lean#L119)
- [EchoReach.echo_horizon](05-return/source/Reach.lean#L124)
- [EchoReach.match_columns](05-return/source/Reach.lean#L138)
- [EchoReach.gram_entry](05-return/source/Reach.lean#L165)
- [EchoReach.all_later](05-return/source/Reach.lean#L174)
- [EchoReach.lag](05-return/source/Reach.lean#L214)
- [EchoReach.gram_from_moments](05-return/source/Reach.lean#L225)
- [EchoReach.finite_certificate](05-return/source/Reach.lean#L244)

### Ruler

[Source](05-return/source/Ruler.lean) · [Axiom report](05-return/source/Ruler-audit.txt)

- [Radial.one_port](05-return/source/Ruler.lean#L57)
- [Radial.iteration](05-return/source/Ruler.lean#L82)
- [Radial.inversion](05-return/source/Ruler.lean#L8)
- [Radial.rest](05-return/source/Ruler.lean#L31)
- [Radial.rest_calibrated](05-return/source/Ruler.lean#L39)
- [Radial.closure](05-return/source/Ruler.lean#L45)
- [Radial.residual](05-return/source/Ruler.lean#L50)

### Select

[Source](05-return/source/Select.lean) · [Axiom report](05-return/source/Select-audit.txt)

- [LocalSelection.pole_bound](05-return/source/Select.lean#L26)
- [LocalSelection.same_roots_off_zero](05-return/source/Select.lean#L50)
- [LocalSelection.one_side](05-return/source/Select.lean#L84)
- [LocalSelection.multiplier_is_monomial](05-return/source/Select.lean#L100)

### Slopes

[Source](05-return/source/Slopes.lean) · [Axiom report](05-return/source/Slopes-audit.txt)

- [Delayed.pairing](05-return/source/Slopes.lean#L17)
- [Delayed.compression](05-return/source/Slopes.lean#L21)
- [Delayed.polynomial](05-return/source/Slopes.lean#L27)
- [Delayed.drift](05-return/source/Slopes.lean#L33)
- [Delayed.reciprocal](05-return/source/Slopes.lean#L37)
- [Delayed.biased](05-return/source/Slopes.lean#L46)
- [Delayed.all_slopes](05-return/source/Slopes.lean#L53)

### Static

[Source](05-return/source/Static.lean) · [Axiom report](05-return/source/Static-audit.txt)

- [StaticCost.section_map](05-return/source/Static.lean#L13)
- [StaticCost.adjoint_lift](05-return/source/Static.lean#L18)
- [StaticCost.metric](05-return/source/Static.lean#L21)
- [StaticCost.orthogonal](05-return/source/Static.lean#L25)
- [StaticCost.fixed](05-return/source/Static.lean#L29)
- [StaticCost.compressed](05-return/source/Static.lean#L39)
- [StaticCost.symmetric](05-return/source/Static.lean#L44)


## T06

[The 1909 Test](06-1909/README.md) · [PDF](06-1909/source/paper.pdf)

### Contrast

[Source](06-1909/source/Contrast.lean) · [Axiom report](06-1909/source/Contrast-audit.txt)

- [ShellContrast.section_sum](06-1909/source/Contrast.lean#L14)
- [ShellContrast.local_contrast](06-1909/source/Contrast.lean#L22)
- [ShellContrast.contrast_pair](06-1909/source/Contrast.lean#L31)
- [ShellContrast.entropy_mix](06-1909/source/Contrast.lean#L39)
- [ShellContrast.four_records](06-1909/source/Contrast.lean#L47)
- [ShellContrast.information_bound](06-1909/source/Contrast.lean#L54)
- [ShellContrast.mixed_limit](06-1909/source/Contrast.lean#L62)
- [ShellContrast.finite_scale](06-1909/source/Contrast.lean#L74)
- [ShellContrast.chord](06-1909/source/Contrast.lean#L84)
- [ShellContrast.chord_bound](06-1909/source/Contrast.lean#L95)
- [ShellContrast.mass_bound](06-1909/source/Contrast.lean#L111)
- [ShellContrast.selected](06-1909/source/Contrast.lean#L134)
- [ShellContrast.rival_debit](06-1909/source/Contrast.lean#L145)
- [ShellContrast.rival_cost](06-1909/source/Contrast.lean#L155)

### Cost

[Source](06-1909/source/Cost.lean) · [Axiom report](06-1909/source/Cost-audit.txt)

- [StaticGibbs.rest_radius](06-1909/source/Cost.lean#L20)
- [StaticGibbs.radius_slope](06-1909/source/Cost.lean#L23)
- [StaticGibbs.first_slope](06-1909/source/Cost.lean#L32)
- [StaticGibbs.tilt_curvature](06-1909/source/Cost.lean#L38)
- [StaticGibbs.boost_susceptibility](06-1909/source/Cost.lean#L55)
- [StaticGibbs.isentropic](06-1909/source/Cost.lean#L68)
- [StaticGibbs.score_pair](06-1909/source/Cost.lean#L82)
- [StaticGibbs.score_cost](06-1909/source/Cost.lean#L97)
- [StaticGibbs.projection](06-1909/source/Cost.lean#L106)
- [StaticGibbs.minimum](06-1909/source/Cost.lean#L123)
- [StaticGibbs.calibrated_minimum](06-1909/source/Cost.lean#L134)
- [StaticGibbs.heat_gap](06-1909/source/Cost.lean#L150)
- [StaticGibbs.heat_optimum](06-1909/source/Cost.lean#L158)

### Exterior

[Source](06-1909/source/Exterior.lean) · [Axiom report](06-1909/source/Exterior-audit.txt)

- [TwoTilts.tilt](06-1909/source/Exterior.lean#L9)
- [TwoTilts.detect](06-1909/source/Exterior.lean#L15)
- [TwoTilts.radial](06-1909/source/Exterior.lean#L22)
- [TwoTilts.ratio](06-1909/source/Exterior.lean#L27)
- [TwoTilts.angular](06-1909/source/Exterior.lean#L38)
- [TwoTilts.first_integral](06-1909/source/Exterior.lean#L44)
- [TwoTilts.second_integral](06-1909/source/Exterior.lean#L54)
- [TwoTilts.family](06-1909/source/Exterior.lean#L66)
- [TwoTilts.invisible_radial](06-1909/source/Exterior.lean#L72)
- [TwoTilts.hill](06-1909/source/Exterior.lean#L77)

### Lift

[Source](06-1909/source/Lift.lean) · [Axiom report](06-1909/source/Lift-audit.txt)

- [LiftCost.ratio](06-1909/source/Lift.lean#L50)
- [LiftCost.uniform_obstruction](06-1909/source/Lift.lean#L59)
- [LiftCost.attainable](06-1909/source/Lift.lean#L13)
- [LiftCost.split](06-1909/source/Lift.lean#L22)
- [LiftCost.lower](06-1909/source/Lift.lean#L38)
- [LiftCost.attained](06-1909/source/Lift.lean#L45)


## T07

[How Far Apart Are Two Records?](07-distance/README.md) · [PDF](07-distance/source/paper.pdf)

### Echo

[Source](07-distance/source/Echo.lean) · [Axiom report](07-distance/source/Echo-audit.txt)

- [EchoCalibration.cost_nonneg](07-distance/source/Echo.lean#L19)
- [EchoCalibration.zero_cost](07-distance/source/Echo.lean#L23)
- [EchoCalibration.expand](07-distance/source/Echo.lean#L33)
- [EchoCalibration.min_error](07-distance/source/Echo.lean#L42)
- [EchoCalibration.pythagoras](07-distance/source/Echo.lean#L48)
- [EchoCalibration.zero_residual](07-distance/source/Echo.lean#L54)
- [EchoCalibration.rank_test](07-distance/source/Echo.lean#L60)
- [EchoCalibration.calibration](07-distance/source/Echo.lean#L64)
- [EchoCalibration.observe_err](07-distance/source/Echo.lean#L84)
- [EchoCalibration.common_readout](07-distance/source/Echo.lean#L93)
- [EchoCalibration.bin_bound](07-distance/source/Echo.lean#L107)
- [EchoCalibration.contraction](07-distance/source/Echo.lean#L128)
- [EchoCalibration.robust](07-distance/source/Echo.lean#L138)
- [EchoCalibration.quadratic_bound](07-distance/source/Echo.lean#L150)
- [EchoCalibration.sharp](07-distance/source/Echo.lean#L181)
- [EchoCalibration.residual_loss](07-distance/source/Echo.lean#L196)
- [EchoCalibration.residual_monotone](07-distance/source/Echo.lean#L210)
- [EchoCalibration.binary_slope](07-distance/source/Echo.lean#L221)
- [EchoCalibration.binary_converse](07-distance/source/Echo.lean#L231)
- [EchoCalibration.proper](07-distance/source/Echo.lean#L252)

### Hidden

[Source](07-distance/source/Hidden.lean) · [Axiom report](07-distance/source/Hidden-audit.txt)

- [HiddenFisher.contraction](07-distance/source/Hidden.lean#L40)
- [HiddenFisher.normalized](07-distance/source/Hidden.lean#L57)
- [HiddenFisher.firstMoment](07-distance/source/Hidden.lean#L61)
- [HiddenFisher.secondMoment](07-distance/source/Hidden.lean#L66)
- [HiddenFisher.invert](07-distance/source/Hidden.lean#L77)
- [HiddenFisher.lowerGap](07-distance/source/Hidden.lean#L81)
- [HiddenFisher.upperGap](07-distance/source/Hidden.lean#L86)
- [HiddenFisher.bounds](07-distance/source/Hidden.lean#L94)
- [HiddenFisher.sharp](07-distance/source/Hidden.lean#L100)
- [HiddenFisher.totalFormula](07-distance/source/Hidden.lean#L111)
- [HiddenFisher.totalBounds](07-distance/source/Hidden.lean#L120)
- [HiddenFisher.cancellation](07-distance/source/Hidden.lean#L135)
- [HiddenFisher.accuracy](07-distance/source/Hidden.lean#L140)

### Local

[Source](07-distance/source/Local.lean) · [Axiom report](07-distance/source/Local-audit.txt)

- [LocalTest.nine](07-distance/source/Local.lean#L8)
- [LocalTest.eight](07-distance/source/Local.lean#L11)
- [LocalTest.concentric](07-distance/source/Local.lean#L17)
- [LocalTest.reunion](07-distance/source/Local.lean#L20)

### Pair

[Source](07-distance/source/Pair.lean) · [Axiom report](07-distance/source/Pair-audit.txt)

- [PairedRecords.direction](07-distance/source/Pair.lean#L16)
- [PairedRecords.length_one](07-distance/source/Pair.lean#L22)
- [PairedRecords.orthogonal](07-distance/source/Pair.lean#L27)
- [PairedRecords.radial](07-distance/source/Pair.lean#L33)
- [PairedRecords.drop](07-distance/source/Pair.lean#L39)
- [PairedRecords.cross_identity](07-distance/source/Pair.lean#L44)
- [PairedRecords.sharp_pair](07-distance/source/Pair.lean#L48)
- [PairedRecords.plane](07-distance/source/Pair.lean#L54)
- [PairedRecords.error](07-distance/source/Pair.lean#L59)

### Phase

[Source](07-distance/source/Phase.lean) · [Axiom report](07-distance/source/Phase-audit.txt)

- [OneBit.commute](07-distance/source/Phase.lean#L9)
- [OneBit.unique](07-distance/source/Phase.lean#L21)
- [OneBit.phase](07-distance/source/Phase.lean#L31)

### Relay

[Source](07-distance/source/Relay.lean) · [Axiom report](07-distance/source/Relay-audit.txt)

- [CostRelay.affine_scalar](07-distance/source/Relay.lean#L14)
- [CostRelay.coordinate](07-distance/source/Relay.lean#L19)
- [CostRelay.cost_equation](07-distance/source/Relay.lean#L30)
- [CostRelay.unique_row](07-distance/source/Relay.lean#L48)
- [CostRelay.identify](07-distance/source/Relay.lean#L60)


## T08

[Can Equilibrium Build a Ruler?](08-equilibrium/README.md) · [PDF](08-equilibrium/source/paper.pdf)

### Clocks

[Source](08-equilibrium/source/Clocks.lean) · [Axiom report](08-equilibrium/source/Clocks-audit.txt)

- [ThermalClocks.phase_squared](08-equilibrium/source/Clocks.lean#L17)
- [ThermalClocks.phase_positive](08-equilibrium/source/Clocks.lean#L22)
- [ThermalClocks.phase_formula](08-equilibrium/source/Clocks.lean#L31)
- [ThermalClocks.beat_ratio](08-equilibrium/source/Clocks.lean#L41)
- [ThermalClocks.canonical_fisher](08-equilibrium/source/Clocks.lean#L57)
- [ThermalClocks.canonical_normalization](08-equilibrium/source/Clocks.lean#L61)

### Collisions

[Source](08-equilibrium/source/Collisions.lean) · [Axiom report](08-equilibrium/source/Collisions-audit.txt)

- [Thermal.diss_nonneg](08-equilibrium/source/Collisions.lean#L12)
- [Thermal.vanishing](08-equilibrium/source/Collisions.lean#L16)
- [Thermal.static_balance](08-equilibrium/source/Collisions.lean#L29)
- [Thermal.reset](08-equilibrium/source/Collisions.lean#L35)
- [Thermal.grazing](08-equilibrium/source/Collisions.lean#L47)
- [Thermal.constant](08-equilibrium/source/Collisions.lean#L53)
- [Thermal.antipodes](08-equilibrium/source/Collisions.lean#L60)
- [Thermal.normals](08-equilibrium/source/Collisions.lean#L73)
- [Thermal.dispersion](08-equilibrium/source/Collisions.lean#L83)

### Records

[Source](08-equilibrium/source/Records.lean) · [Axiom report](08-equilibrium/source/Records-audit.txt)

- [ThermalRecord.angular](08-equilibrium/source/Records.lean#L6)
- [ThermalRecord.bit_unique](08-equilibrium/source/Records.lean#L8)
- [ThermalRecord.bit_line](08-equilibrium/source/Records.lean#L19)
- [ThermalRecord.two_steps](08-equilibrium/source/Records.lean#L25)
- [ThermalRecord.bit_metric](08-equilibrium/source/Records.lean#L34)
- [ThermalRecord.cancel](08-equilibrium/source/Records.lean#L37)
- [ThermalRecord.distance](08-equilibrium/source/Records.lean#L42)
- [ThermalRecord.curvature](08-equilibrium/source/Records.lean#L47)
- [ThermalRecord.lapse](08-equilibrium/source/Records.lean#L52)

### Scale

[Source](08-equilibrium/source/Scale.lean) · [Axiom report](08-equilibrium/source/Scale-audit.txt)

- [ThermalScale.two_radii](08-equilibrium/source/Scale.lean#L7)
- [ThermalScale.rest_unique](08-equilibrium/source/Scale.lean#L14)
- [ThermalScale.correction](08-equilibrium/source/Scale.lean#L21)
- [ThermalScale.quadratic_form](08-equilibrium/source/Scale.lean#L27)
- [ThermalScale.undo](08-equilibrium/source/Scale.lean#L33)


## T09

[What Survives a Collision?](09-collisions/README.md) · [PDF](09-collisions/source/paper.pdf)

### Boundary

[Source](09-collisions/source/Boundary.lean) · [Axiom report](09-collisions/source/Boundary-audit.txt)

- [WaveBoundary.two_components](09-collisions/source/Boundary.lean#L70)
- [WaveBoundary.endpoints](09-collisions/source/Boundary.lean#L12)
- [WaveBoundary.interior](09-collisions/source/Boundary.lean#L18)
- [WaveBoundary.all_radii](09-collisions/source/Boundary.lean#L27)
- [WaveBoundary.shape](09-collisions/source/Boundary.lean#L51)
- [WaveBoundary.shifted](09-collisions/source/Boundary.lean#L55)
- [WaveBoundary.front](09-collisions/source/Boundary.lean#L58)
- [WaveBoundary.velocity](09-collisions/source/Boundary.lean#L65)

### Longitudinal

[Source](09-collisions/source/Longitudinal.lean) · [Axiom report](09-collisions/source/Longitudinal-audit.txt)

- [Longitudinal.transverse](09-collisions/source/Longitudinal.lean#L19)
- [Longitudinal.grazing_second](09-collisions/source/Longitudinal.lean#L29)
- [Longitudinal.forced_ode](09-collisions/source/Longitudinal.lean#L45)
- [Longitudinal.defect_sign](09-collisions/source/Longitudinal.lean#L53)
- [Longitudinal.vanish](09-collisions/source/Longitudinal.lean#L67)
- [Longitudinal.amplitude](09-collisions/source/Longitudinal.lean#L91)
- [Longitudinal.shell](09-collisions/source/Longitudinal.lean#L106)

### Recoil

[Source](09-collisions/source/Recoil.lean) · [Axiom report](09-collisions/source/Recoil-audit.txt)

- [Recoil.drift](09-collisions/source/Recoil.lean#L9)
- [Recoil.lower](09-collisions/source/Recoil.lean#L14)
- [Recoil.price](09-collisions/source/Recoil.lean#L22)
- [Recoil.guarantee](09-collisions/source/Recoil.lean#L31)
- [Recoil.centered](09-collisions/source/Recoil.lean#L37)
- [Recoil.converse](09-collisions/source/Recoil.lean#L45)

### Work

[Source](09-collisions/source/Work.lean) · [Axiom report](09-collisions/source/Work-audit.txt)

- [Streamed.price](09-collisions/source/Work.lean#L12)
- [Streamed.swap](09-collisions/source/Work.lean#L15)
- [Streamed.conditional](09-collisions/source/Work.lean#L19)
- [Streamed.streamed](09-collisions/source/Work.lean#L24)
- [Streamed.equal_price](09-collisions/source/Work.lean#L27)
- [Streamed.single_anchor](09-collisions/source/Work.lean#L32)
- [Streamed.anchor_error](09-collisions/source/Work.lean#L36)
- [Streamed.counter](09-collisions/source/Work.lean#L44)
- [Streamed.mismatch](09-collisions/source/Work.lean#L48)
- [Streamed.crowd](09-collisions/source/Work.lean#L51)
- [Streamed.hidden](09-collisions/source/Work.lean#L54)


## T10

[The Thirty-Fourth Carrier](10-carriers/README.md) · [PDF](10-carriers/source/paper.pdf)

### Crowd

[Source](10-carriers/source/Crowd.lean) · [Axiom report](10-carriers/source/Crowd-audit.txt)

- [Crowd.fast_lower](10-carriers/source/Crowd.lean#L11)
- [Crowd.daughter_lower](10-carriers/source/Crowd.lean#L18)
- [Crowd.blocked](10-carriers/source/Crowd.lean#L26)
- [Crowd.released](10-carriers/source/Crowd.lean#L33)
- [Crowd.kick](10-carriers/source/Crowd.lean#L42)
- [Crowd.recoil](10-carriers/source/Crowd.lean#L47)
- [Crowd.many](10-carriers/source/Crowd.lean#L54)
- [Crowd.kick_bound](10-carriers/source/Crowd.lean#L60)

### Memory

[Source](10-carriers/source/Memory.lean) · [Axiom report](10-carriers/source/Memory-audit.txt)

- [FiniteMemory.closed](10-carriers/source/Memory.lean#L27)
- [FiniteMemory.changing](10-carriers/source/Memory.lean#L34)
- [FiniteMemory.repeat_closed](10-carriers/source/Memory.lean#L39)
- [FiniteMemory.output](10-carriers/source/Memory.lean#L53)
- [FiniteMemory.reset](10-carriers/source/Memory.lean#L57)
- [FiniteMemory.tagged](10-carriers/source/Memory.lean#L62)
- [FiniteMemory.budget](10-carriers/source/Memory.lean#L65)
- [FiniteMemory.positive_neutral](10-carriers/source/Memory.lean#L68)
- [FiniteMemory.positive_pair](10-carriers/source/Memory.lean#L76)

### Prices

[Source](10-carriers/source/Prices.lean) · [Axiom report](10-carriers/source/Prices-audit.txt)

- [Prices.pair](10-carriers/source/Prices.lean#L11)
- [Prices.bracket](10-carriers/source/Prices.lean#L14)
- [Prices.cap](10-carriers/source/Prices.lean#L21)
- [Prices.ends](10-carriers/source/Prices.lean#L33)
- [Prices.rigidity](10-carriers/source/Prices.lean#L40)
- [Prices.offsets](10-carriers/source/Prices.lean#L63)
- [Prices.uncalibrated](10-carriers/source/Prices.lean#L66)

### Sharing

[Source](10-carriers/source/Sharing.lean) · [Axiom report](10-carriers/source/Sharing-audit.txt)

- [Sharing.make_shell](10-carriers/source/Sharing.lean#L12)
- [Sharing.share](10-carriers/source/Sharing.lean#L29)
- [Sharing.any_even](10-carriers/source/Sharing.lean#L44)
- [Sharing.tangent](10-carriers/source/Sharing.lean#L48)


## T11

[Can a Record Catch the Fastest Signal?](11-signal/README.md) · [PDF](11-signal/source/paper.pdf)

### Aperture

[Source](11-signal/source/Aperture.lean) · [Axiom report](11-signal/source/Aperture-audit.txt)

- [Aperture.trace](11-signal/source/Aperture.lean#L11)
- [Aperture.combine](11-signal/source/Aperture.lean#L17)
- [Aperture.radius](11-signal/source/Aperture.lean#L23)
- [Aperture.tail](11-signal/source/Aperture.lean#L28)
- [Aperture.disk](11-signal/source/Aperture.lean#L34)

### Echo

[Source](11-signal/source/Echo.lean) · [Axiom report](11-signal/source/Echo-audit.txt)

- [Echo.outward](11-signal/source/Echo.lean#L12)
- [Echo.ratio](11-signal/source/Echo.lean#L17)
- [Echo.factor](11-signal/source/Echo.lean#L25)
- [Echo.unit](11-signal/source/Echo.lean#L29)
- [Echo.equal_race](11-signal/source/Echo.lean#L45)
- [Echo.certificate](11-signal/source/Echo.lean#L52)
- [Echo.recover](11-signal/source/Echo.lean#L58)
- [Echo.pure_check](11-signal/source/Echo.lean#L63)
- [Echo.trial](11-signal/source/Echo.lean#L66)

### Hybrid

[Source](11-signal/source/Hybrid.lean) · [Axiom report](11-signal/source/Hybrid-audit.txt)

- [HybridWave.bounds](11-signal/source/Hybrid.lean#L16)
- [HybridWave.mass_floor](11-signal/source/Hybrid.lean#L25)
- [HybridWave.moving_price](11-signal/source/Hybrid.lean#L33)
- [HybridWave.curvature](11-signal/source/Hybrid.lean#L41)
- [HybridWave.upper_speed](11-signal/source/Hybrid.lean#L56)
- [HybridWave.pair_surplus](11-signal/source/Hybrid.lean#L68)

### Ladder

[Source](11-signal/source/Ladder.lean) · [Axiom report](11-signal/source/Ladder-audit.txt)

- [EchoLadder.positive](11-signal/source/Ladder.lean#L18)
- [EchoLadder.order](11-signal/source/Ladder.lean#L21)
- [EchoLadder.echo](11-signal/source/Ladder.lean#L33)
- [EchoLadder.tick_factor](11-signal/source/Ladder.lean#L42)
- [EchoLadder.tick_test](11-signal/source/Ladder.lean#L47)
- [EchoLadder.telescope](11-signal/source/Ladder.lean#L52)
- [EchoLadder.ceiling](11-signal/source/Ladder.lean#L66)
- [EchoLadder.growth](11-signal/source/Ladder.lean#L74)
- [EchoLadder.reach](11-signal/source/Ladder.lean#L90)
- [EchoLadder.close_front](11-signal/source/Ladder.lean#L110)
- [EchoLadder.cap_example](11-signal/source/Ladder.lean#L122)
- [EchoLadder.fourth_exceeds](11-signal/source/Ladder.lean#L126)


## T12

[Can the Next Observer Always Follow?](12-repeatability/README.md) · [PDF](12-repeatability/source/paper.pdf)

### Ladder

[Source](12-repeatability/source/Ladder.lean) · [Axiom report](12-repeatability/source/Ladder-audit.txt)

- [EchoLadder.positive](12-repeatability/source/Ladder.lean#L18)
- [EchoLadder.order](12-repeatability/source/Ladder.lean#L21)
- [EchoLadder.echo](12-repeatability/source/Ladder.lean#L33)
- [EchoLadder.tick_factor](12-repeatability/source/Ladder.lean#L42)
- [EchoLadder.tick_test](12-repeatability/source/Ladder.lean#L47)
- [EchoLadder.telescope](12-repeatability/source/Ladder.lean#L52)
- [EchoLadder.ceiling](12-repeatability/source/Ladder.lean#L66)
- [EchoLadder.growth](12-repeatability/source/Ladder.lean#L74)
- [EchoLadder.reach](12-repeatability/source/Ladder.lean#L90)
- [EchoLadder.close_front](12-repeatability/source/Ladder.lean#L110)
- [EchoLadder.cap_example](12-repeatability/source/Ladder.lean#L122)
- [EchoLadder.fourth_exceeds](12-repeatability/source/Ladder.lean#L126)

### Probe

[Source](12-repeatability/source/Probe.lean) · [Axiom report](12-repeatability/source/Probe-audit.txt)

- [Probe.residue_bound](12-repeatability/source/Probe.lean#L11)
- [Probe.quarter](12-repeatability/source/Probe.lean#L17)
- [Probe.kernel_bound](12-repeatability/source/Probe.lean#L20)
- [Probe.resolvent_bound](12-repeatability/source/Probe.lean#L25)
- [Probe.weighted_window](12-repeatability/source/Probe.lean#L31)
- [Probe.scaled](12-repeatability/source/Probe.lean#L41)
- [Probe.finite_test](12-repeatability/source/Probe.lean#L45)

### Return

[Source](12-repeatability/source/Return.lean) · [Axiom report](12-repeatability/source/Return-audit.txt)

- [Return.triangular](12-repeatability/source/Return.lean#L13)
- [Return.support_bound](12-repeatability/source/Return.lean#L35)
- [Return.last_run](12-repeatability/source/Return.lean#L53)
- [Return.repeatable](12-repeatability/source/Return.lean#L62)
- [Return.same_limit](12-repeatability/source/Return.lean#L76)

### Single

[Source](12-repeatability/source/Single.lean) · [Axiom report](12-repeatability/source/Single-audit.txt)

- [OneSource.exact_split](12-repeatability/source/Single.lean#L16)
- [OneSource.no_excess](12-repeatability/source/Single.lean#L25)
- [OneSource.increment_limit](12-repeatability/source/Single.lean#L34)
- [OneSource.secant](12-repeatability/source/Single.lean#L44)
- [OneSource.support_bound](12-repeatability/source/Single.lean#L55)
- [OneSource.endpoint_limit](12-repeatability/source/Single.lean#L68)
- [OneSource.front_pair](12-repeatability/source/Single.lean#L91)
- [OneSource.finite_slope_gap](12-repeatability/source/Single.lean#L109)

### Threshold

[Source](12-repeatability/source/Threshold.lean) · [Axiom report](12-repeatability/source/Threshold-audit.txt)

- [Threshold.finite_grid](12-repeatability/source/Threshold.lean#L12)
- [Threshold.all_bands](12-repeatability/source/Threshold.lean#L25)
- [Threshold.cost](12-repeatability/source/Threshold.lean#L47)

### Tilts

[Source](12-repeatability/source/Tilts.lean) · [Axiom report](12-repeatability/source/Tilts-audit.txt)

- [Tilts.normalization](12-repeatability/source/Tilts.lean#L32)
- [Tilts.timelike](12-repeatability/source/Tilts.lean#L38)
- [Tilts.readings](12-repeatability/source/Tilts.lean#L45)
- [Tilts.inversion](12-repeatability/source/Tilts.lean#L59)
- [Tilts.axis_zero](12-repeatability/source/Tilts.lean#L65)
- [Tilts.nine_force_metric](12-repeatability/source/Tilts.lean#L85)
- [Tilts.nine_iff](12-repeatability/source/Tilts.lean#L100)
- [Tilts.axial_errors](12-repeatability/source/Tilts.lean#L119)
- [Tilts.mixed_error](12-repeatability/source/Tilts.lean#L128)
- [Tilts.missing_xy](12-repeatability/source/Tilts.lean#L138)


## T13

[What Can Seven Measurements Decide?](13-seven/README.md) · [PDF](13-seven/source/paper.pdf)

### Coast

[Source](13-seven/source/Coast.lean) · [Axiom report](13-seven/source/Coast-audit.txt)

- [Coast.current](13-seven/source/Coast.lean#L21)
- [Coast.intercept](13-seven/source/Coast.lean#L28)
- [Coast.edge](13-seven/source/Coast.lean#L45)
- [Coast.swap](13-seven/source/Coast.lean#L54)
- [Coast.own](13-seven/source/Coast.lean#L57)
- [Coast.across](13-seven/source/Coast.lean#L64)
- [Coast.diagonal](13-seven/source/Coast.lean#L74)
- [Coast.eight_samples](13-seven/source/Coast.lean#L86)
- [Coast.face](13-seven/source/Coast.lean#L102)
- [Coast.slope_square](13-seven/source/Coast.lean#L116)
- [Coast.central_plus](13-seven/source/Coast.lean#L135)
- [Coast.add_square](13-seven/source/Coast.lean#L143)
- [Coast.add_anti](13-seven/source/Coast.lean#L148)
- [Coast.scale](13-seven/source/Coast.lean#L158)
- [Coast.scale_square](13-seven/source/Coast.lean#L164)
- [Coast.scale_anti](13-seven/source/Coast.lean#L169)
- [Coast.seven_samples](13-seven/source/Coast.lean#L177)
- [Coast.shift](13-seven/source/Coast.lean#L200)
- [Coast.unique_shift](13-seven/source/Coast.lean#L208)
- [Coast.global_shift](13-seven/source/Coast.lean#L223)
- [Coast.axis](13-seven/source/Coast.lean#L259)
- [Coast.mixed](13-seven/source/Coast.lean#L266)
- [Coast.coefficients](13-seven/source/Coast.lean#L273)
- [Coast.with_weight](13-seven/source/Coast.lean#L285)
- [Coast.error](13-seven/source/Coast.lean#L291)
- [Coast.ten_samples](13-seven/source/Coast.lean#L308)
- [Coast.chord](13-seven/source/Coast.lean#L321)
- [Coast.echo_bound](13-seven/source/Coast.lean#L335)
- [Coast.conditioned](13-seven/source/Coast.lean#L344)

### Flux

[Source](13-seven/source/Flux.lean) · [Axiom report](13-seven/source/Flux-audit.txt)

- [Flux.reweight](13-seven/source/Flux.lean#L17)
- [Flux.two_cuts](13-seven/source/Flux.lean#L22)
- [Flux.signed_swap](13-seven/source/Flux.lean#L29)
- [Flux.extend](13-seven/source/Flux.lean#L44)
- [Flux.rest](13-seven/source/Flux.lean#L54)
- [Flux.curl](13-seven/source/Flux.lean#L57)
- [Flux.no_tilt](13-seven/source/Flux.lean#L65)
- [Flux.integrate](13-seven/source/Flux.lean#L78)
- [Flux.phase_test](13-seven/source/Flux.lean#L95)
- [Flux.remaining_scalar](13-seven/source/Flux.lean#L98)

### Streams

[Source](13-seven/source/Streams.lean) · [Axiom report](13-seven/source/Streams-audit.txt)

- [Streams.common_value](13-seven/source/Streams.lean#L22)
- [Streams.three_normals](13-seven/source/Streams.lean#L32)
- [Streams.projected_jump](13-seven/source/Streams.lean#L63)
- [Streams.independent](13-seven/source/Streams.lean#L72)
- [Streams.rectangle](13-seven/source/Streams.lean#L92)
- [Streams.marginal](13-seven/source/Streams.lean#L110)
- [Streams.finite_beams](13-seven/source/Streams.lean#L126)
- [Streams.stress_law](13-seven/source/Streams.lean#L137)
- [Streams.pair_flux](13-seven/source/Streams.lean#L155)
- [Streams.scattering](13-seven/source/Streams.lean#L164)
- [Streams.copies](13-seven/source/Streams.lean#L170)
- [Streams.linear_weights](13-seven/source/Streams.lean#L184)
- [Streams.scatter_linear](13-seven/source/Streams.lean#L214)
- [Streams.spectator](13-seven/source/Streams.lean#L225)
- [Streams.spectator_linear](13-seven/source/Streams.lean#L230)
- [Streams.beam_labels](13-seven/source/Streams.lean#L240)
- [Streams.carry_price](13-seven/source/Streams.lean#L251)
- [Streams.exchange_flux](13-seven/source/Streams.lean#L260)
- [Streams.one_transfer](13-seven/source/Streams.lean#L265)
- [Streams.species](13-seven/source/Streams.lean#L271)
