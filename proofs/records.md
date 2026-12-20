# Records, motion and gravity

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../papers/records-2026-12-20/)

Thirteen separate models with selected local axiom reports. Search includes five public helpers outside those reports. The shared Ladder file and imported InsideKernel sources are indexed once. The site check verifies the records without compiling these models.

[All papers](../papers/records-2026-12-20/README.md) · [Entries with reports](../papers/records-2026-12-20/PROOFS.md) · [Reproduction](../papers/records-2026-12-20/CHECKS.md)

| Module | Purpose | Named results |
| --- | --- | ---: |
| [01-echo.source.Cut](#01-echosourcecut) | Recovering edge weights from cuts | 5 |
| [01-echo.source.Echo](#01-echosourceecho) | 01-echo.source.Echo | 6 |
| [01-echo.source.Latch](#01-echosourcelatch) | 01-echo.source.Latch | 3 |
| [01-echo.source.Optics](#01-echosourceoptics) | A finite null pencil before its first caustic | 12 |
| [01-echo.source.Quantum](#01-echosourcequantum) | Which records determine a unique chance rule? | 9 |
| [01-echo.source.Shell](#01-echosourceshell) | Even return moments and first arrival at a shell | 7 |
| [01-echo.source.Thermometer](#01-echosourcethermometer) | 01-echo.source.Thermometer | 4 |
| [02-star.source.Coherence](#02-starsourcecoherence) | 02-star.source.Coherence | 5 |
| [02-star.source.Flux](#02-starsourceflux) | Exact equilibrium and window response on a finite graph | 13 |
| [02-star.source.Marginal](#02-starsourcemarginal) | Response of the boundary mass in a finite symmetric model | 5 |
| [02-star.source.Order](#02-starsourceorder) | Endpoint order on a flat edge | 7 |
| [02-star.source.Radial](#02-starsourceradial) | Static perfect fluid and a radial residual | 4 |
| [02-star.source.TwoApart](#02-starsourcetwoapart) | 02-star.source.TwoApart | 6 |
| [03-clocks.source.Balance](#03-clockssourcebalance) | Virtual motion with fixed exterior mass | 6 |
| [03-clocks.source.Current](#03-clockssourcecurrent) | The finite canonical bracket and a local current | 6 |
| [03-clocks.source.Diamond](#03-clockssourcediamond) | 03-clocks.source.Diamond | 5 |
| [03-clocks.source.Faces](#03-clockssourcefaces) | Normal shifts, moving cell means and their cotangent pairing | 9 |
| [03-clocks.source.Gravity](#03-clockssourcegravity) | Pointwise algebra for spherical perfect-fluid motion | 10 |
| [03-clocks.source.Lift](#03-clockssourcelift) | Endpoint transport and the derivative of a lift | 6 |
| [03-clocks.source.Mixed](#03-clockssourcemixed) | 03-clocks.source.Mixed | 2 |
| [03-clocks.source.Sampling](#03-clockssourcesampling) | Gap-two obstruction to independent canonical time sampling | 6 |
| [03-clocks.source.Shell](#03-clockssourceshell) | Local identities for moving spherical shells | 7 |
| [04-sound.source.Acoustic](#04-soundsourceacoustic) | Work from the sum of two acoustic speeds | 7 |
| [04-sound.source.Bridge](#04-soundsourcebridge) | Joining the index and work arguments | 1 |
| [04-sound.source.Cut](#04-soundsourcecut) | Nonlinear splicing of local face histories | 7 |
| [04-sound.source.Frames](#04-soundsourceframes) | Two tilted radial readings and a mass law | 9 |
| [04-sound.source.Index](#04-soundsourceindex) | Extreme lags and signed slopes | 4 |
| [04-sound.source.Rest](#04-soundsourcerest) | 04-sound.source.Rest | 1 |
| [05-return.source.Crowd](#05-returnsourcecrowd) | 05-return.source.Crowd | 10 |
| [05-return.source.Energy](#05-returnsourceenergy) | 05-return.source.Energy | 6 |
| [05-return.source.Moments](#05-returnsourcemoments) | Recovering the two signed slopes from one preparation | 25 |
| [05-return.source.Reach](#05-returnsourcereach) | Echo ranks and the subspace accessible from a cut | 17 |
| [05-return.source.Ruler](#05-returnsourceruler) | 05-return.source.Ruler | 7 |
| [05-return.source.Select](#05-returnsourceselect) | Selection of a single Laurent monomial | 4 |
| [05-return.source.Slopes](#05-returnsourceslopes) | 05-return.source.Slopes | 7 |
| [05-return.source.Static](#05-returnsourcestatic) | 05-return.source.Static | 7 |
| [06-1909.source.Contrast](#06-1909sourcecontrast) | 06-1909.source.Contrast | 14 |
| [06-1909.source.Cost](#06-1909sourcecost) | 06-1909.source.Cost | 13 |
| [06-1909.source.Exterior](#06-1909sourceexterior) | 06-1909.source.Exterior | 10 |
| [06-1909.source.Lift](#06-1909sourcelift) | 06-1909.source.Lift | 6 |
| [07-distance.source.Echo](#07-distancesourceecho) | 07-distance.source.Echo | 20 |
| [07-distance.source.Hidden](#07-distancesourcehidden) | Hidden Fisher directions and local scalar curvature | 13 |
| [07-distance.source.Local](#07-distancesourcelocal) | 07-distance.source.Local | 4 |
| [07-distance.source.Pair](#07-distancesourcepair) | 07-distance.source.Pair | 9 |
| [07-distance.source.Phase](#07-distancesourcephase) | 07-distance.source.Phase | 3 |
| [07-distance.source.Relay](#07-distancesourcerelay) | 07-distance.source.Relay | 5 |
| [08-equilibrium.source.Clocks](#08-equilibriumsourceclocks) | Co-moving beats and canonical Fisher calibration | 6 |
| [08-equilibrium.source.Collisions](#08-equilibriumsourcecollisions) | 08-equilibrium.source.Collisions | 9 |
| [08-equilibrium.source.Records](#08-equilibriumsourcerecords) | 08-equilibrium.source.Records | 9 |
| [08-equilibrium.source.Scale](#08-equilibriumsourcescale) | 08-equilibrium.source.Scale | 5 |
| [09-collisions.source.Boundary](#09-collisionssourceboundary) | 09-collisions.source.Boundary | 8 |
| [09-collisions.source.Longitudinal](#09-collisionssourcelongitudinal) | 09-collisions.source.Longitudinal | 7 |
| [09-collisions.source.Recoil](#09-collisionssourcerecoil) | 09-collisions.source.Recoil | 6 |
| [09-collisions.source.Work](#09-collisionssourcework) | 09-collisions.source.Work | 11 |
| [10-carriers.source.Crowd](#10-carrierssourcecrowd) | 10-carriers.source.Crowd | 8 |
| [10-carriers.source.Memory](#10-carrierssourcememory) | 10-carriers.source.Memory | 9 |
| [10-carriers.source.Prices](#10-carrierssourceprices) | 10-carriers.source.Prices | 7 |
| [10-carriers.source.Sharing](#10-carrierssourcesharing) | 10-carriers.source.Sharing | 4 |
| [11-signal.source.Aperture](#11-signalsourceaperture) | 11-signal.source.Aperture | 5 |
| [11-signal.source.Echo](#11-signalsourceecho) | 11-signal.source.Echo | 9 |
| [11-signal.source.Hybrid](#11-signalsourcehybrid) | 11-signal.source.Hybrid | 6 |
| [11-signal.source.Ladder](#11-signalsourceladder) | 11-signal.source.Ladder | 12 |
| [12-repeatability.source.Probe](#12-repeatabilitysourceprobe) | 12-repeatability.source.Probe | 7 |
| [12-repeatability.source.Return](#12-repeatabilitysourcereturn) | 12-repeatability.source.Return | 5 |
| [12-repeatability.source.Single](#12-repeatabilitysourcesingle) | 12-repeatability.source.Single | 8 |
| [12-repeatability.source.Threshold](#12-repeatabilitysourcethreshold) | 12-repeatability.source.Threshold | 3 |
| [12-repeatability.source.Tilts](#12-repeatabilitysourcetilts) | 12-repeatability.source.Tilts | 10 |
| [13-seven.source.Coast](#13-sevensourcecoast) | 13-seven.source.Coast | 29 |
| [13-seven.source.Flux](#13-sevensourceflux) | 13-seven.source.Flux | 10 |
| [13-seven.source.Streams](#13-sevensourcestreams) | 13-seven.source.Streams | 20 |

## 01-echo.source.Cut

[Open `papers/records-2026-12-20/01-echo/source/Cut.lean`](../papers/records-2026-12-20/01-echo/source/Cut.lean) · 82 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Cut.split_pair`](../papers/records-2026-12-20/01-echo/source/Cut.lean#L20) | Without symmetry this identity determines the sum of the two directions. | — |
| [`Cut.reconstruct`](../papers/records-2026-12-20/01-echo/source/Cut.lean#L41) | Recover any off-diagonal edge with three cut readings. | — |
| [`Cut.rigidity`](../papers/records-2026-12-20/01-echo/source/Cut.lean#L47) | Equal singleton and pair readings force equal off-diagonal weights. | — |
| [`Cut.all_cuts`](../papers/records-2026-12-20/01-echo/source/Cut.lean#L55) | The same test certifies equality of every cut. | — |
| [`Cut.stability`](../papers/records-2026-12-20/01-echo/source/Cut.lean#L66) | Uniform errors a for singletons and b for pairs cost at most a + b/2 per edge. | — |

## 01-echo.source.Echo

[Open `papers/records-2026-12-20/01-echo/source/Echo.lean`](../papers/records-2026-12-20/01-echo/source/Echo.lean) · 83 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Echo.defect`](../papers/records-2026-12-20/01-echo/source/Echo.lean#L16) | — | — |
| [`Echo.telescope`](../papers/records-2026-12-20/01-echo/source/Echo.lean#L23) | — | — |
| [`Echo.finite_count`](../papers/records-2026-12-20/01-echo/source/Echo.lean#L37) | — | — |
| [`Echo.mean_count`](../papers/records-2026-12-20/01-echo/source/Echo.lean#L42) | — | — |
| [`Echo.calibration_iff`](../papers/records-2026-12-20/01-echo/source/Echo.lean#L53) | A change of sector weights is observable with one return statistic exactly when the two sector values differ by a common affine calibration. Testing all single-sector differences is sufficient. | — |
| [`Echo.equal_cells`](../papers/records-2026-12-20/01-echo/source/Echo.lean#L69) | — | — |

## 01-echo.source.Latch

[Open `papers/records-2026-12-20/01-echo/source/Latch.lean`](../papers/records-2026-12-20/01-echo/source/Latch.lean) · 50 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Latch.room`](../papers/records-2026-12-20/01-echo/source/Latch.lean#L12) | — | — |
| [`Latch.response`](../papers/records-2026-12-20/01-echo/source/Latch.lean#L15) | — | — |
| [`Latch.no_swap`](../papers/records-2026-12-20/01-echo/source/Latch.lean#L33) | — | — |

## 01-echo.source.Optics

[Open `papers/records-2026-12-20/01-echo/source/Optics.lean`](../papers/records-2026-12-20/01-echo/source/Optics.lean) · 192 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`OpticalBalance.tail_deriv`](../papers/records-2026-12-20/01-echo/source/Optics.lean#L27) | — | — |
| [`OpticalBalance.kernel_deriv`](../papers/records-2026-12-20/01-echo/source/Optics.lean#L32) | — | — |
| [`OpticalBalance.kernel_second`](../papers/records-2026-12-20/01-echo/source/Optics.lean#L45) | — | — |
| [`OpticalBalance.rate_is_slope`](../papers/records-2026-12-20/01-echo/source/Optics.lean#L59) | — | — |
| [`OpticalBalance.corrected_iff`](../papers/records-2026-12-20/01-echo/source/Optics.lean#L66) | σ₂ denotes the contracted shear squared. R and T are the null contractions. The added integral J removes the exact optical contribution. | — |
| [`OpticalBalance.uncorrected_residual`](../papers/records-2026-12-20/01-echo/source/Optics.lean#L81) | Without the added integral even null Einstein data leave an optical residual. | — |
| [`OpticalBalance.shear_obstruction`](../papers/records-2026-12-20/01-echo/source/Optics.lean#L90) | — | — |
| [`OpticalBalance.affine_iff`](../papers/records-2026-12-20/01-echo/source/Optics.lean#L106) | — | — |
| [`OpticalBalance.segment_iff`](../papers/records-2026-12-20/01-echo/source/Optics.lean#L135) | The functions in the two integrands can be continuous extensions of the densities on the segment. The optical equations need only hold inside it. | — |
| [`OpticalBalance.wave_deriv`](../papers/records-2026-12-20/01-echo/source/Optics.lean#L159) | — | — |
| [`OpticalBalance.wave_second`](../papers/records-2026-12-20/01-echo/source/Optics.lean#L164) | — | — |
| [`OpticalBalance.vacuum_wave_not_affine`](../papers/records-2026-12-20/01-echo/source/Optics.lean#L171) | — | — |

## 01-echo.source.Quantum

[Open `papers/records-2026-12-20/01-echo/source/Quantum.lean`](../papers/records-2026-12-20/01-echo/source/Quantum.lean) · 224 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| Private [`RecordTest.sandwich`](../papers/records-2026-12-20/01-echo/source/Quantum.lean#L33) | — | — |
| Private [`RecordTest.trace_identity`](../papers/records-2026-12-20/01-echo/source/Quantum.lean#L61) | — | — |
| [`RecordTest.defect_iff`](../papers/records-2026-12-20/01-echo/source/Quantum.lean#L74) | Vanishing of the defect means exactly that the compressed trip is scalar. | — |
| [`RecordTest.forced`](../papers/records-2026-12-20/01-echo/source/Quantum.lean#L96) | The forward implication for a single trip. | — |
| Private [`RecordTest.state_ok`](../papers/records-2026-12-20/01-echo/source/Quantum.lean#L115) | — | — |
| [`RecordTest.ratio_admissible`](../papers/records-2026-12-20/01-echo/source/Quantum.lean#L152) | The trace ratio always gives one admissible rule, even when others exist. | — |
| Private [`RecordTest.polarize`](../papers/records-2026-12-20/01-echo/source/Quantum.lean#L163) | — | — |
| [`RecordTest.defect_iff_forced`](../papers/records-2026-12-20/01-echo/source/Quantum.lean#L184) | A single trip has its value forced if and only if its loop defect vanishes. | — |
| [`RecordTest.unique_chance_iff`](../papers/records-2026-12-20/01-echo/source/Quantum.lean#L209) | Full criterion, with existence included. No share-one assumption is needed. | — |

## 01-echo.source.Shell

[Open `papers/records-2026-12-20/01-echo/source/Shell.lean`](../papers/records-2026-12-20/01-echo/source/Shell.lean) · 97 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ShellEcho.root_echo`](../papers/records-2026-12-20/01-echo/source/Shell.lean#L21) | — | — |
| [`ShellEcho.even_echo`](../papers/records-2026-12-20/01-echo/source/Shell.lean#L27) | Symmetry allows the returning walk to be split into two equal halves. | — |
| [`ShellEcho.shell_excess`](../papers/records-2026-12-20/01-echo/source/Shell.lean#L34) | The excess is a squared norm if the new amplitude is orthogonal to the core response. The shell can have arbitrary real weights. | — |
| [`ShellEcho.shell_count`](../papers/records-2026-12-20/01-echo/source/Shell.lean#L44) | — | — |
| [`ShellEcho.unchanged_before`](../papers/records-2026-12-20/01-echo/source/Shell.lean#L58) | Until the added couplings act on the core response, the two walks agree. | — |
| [`ShellEcho.first_arrival`](../papers/records-2026-12-20/01-echo/source/Shell.lean#L69) | — | — |
| [`ShellEcho.root_shell_count`](../papers/records-2026-12-20/01-echo/source/Shell.lean#L78) | For a root probe, the diagonal moment difference counts each shell vertex once when the added coupling first delivers unit amplitude there. | — |

## 01-echo.source.Thermometer

[Open `papers/records-2026-12-20/01-echo/source/Thermometer.lean`](../papers/records-2026-12-20/01-echo/source/Thermometer.lean) · 83 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Thermometer.bracket`](../papers/records-2026-12-20/01-echo/source/Thermometer.lean#L15) | — | — |
| [`Thermometer.gap_bound`](../papers/records-2026-12-20/01-echo/source/Thermometer.lean#L29) | — | — |
| [`Thermometer.calibrated_iff`](../papers/records-2026-12-20/01-echo/source/Thermometer.lean#L48) | — | — |
| [`Thermometer.clock_bound`](../papers/records-2026-12-20/01-echo/source/Thermometer.lean#L64) | — | — |

## 02-star.source.Coherence

[Open `papers/records-2026-12-20/02-star/source/Coherence.lean`](../papers/records-2026-12-20/02-star/source/Coherence.lean) · 63 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Coherence.pure`](../papers/records-2026-12-20/02-star/source/Coherence.lean#L17) | — | — |
| [`Coherence.same_diagonal`](../papers/records-2026-12-20/02-star/source/Coherence.lean#L28) | — | — |
| [`Coherence.energy`](../papers/records-2026-12-20/02-star/source/Coherence.lean#L32) | — | — |
| [`Coherence.obstruction`](../papers/records-2026-12-20/02-star/source/Coherence.lean#L38) | No function of the common diagonal estimates both energies with absolute error below the magnitude of the exchange coefficient. | — |
| [`Coherence.repair`](../papers/records-2026-12-20/02-star/source/Coherence.lean#L53) | — | — |

## 02-star.source.Flux

[Open `papers/records-2026-12-20/02-star/source/Flux.lean`](../papers/records-2026-12-20/02-star/source/Flux.lean) · 247 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`GraphFlux.green`](../papers/records-2026-12-20/02-star/source/Flux.lean#L30) | Discrete Green identity. Each pair of off-diagonal terms is exchanged using symmetry. No division by a vertex degree is involved. | — |
| [`GraphFlux.combine`](../papers/records-2026-12-20/02-star/source/Flux.lean#L52) | Joining the inside and outside sums does not require symmetry. | — |
| [`GraphFlux.transfer`](../papers/records-2026-12-20/02-star/source/Flux.lean#L61) | — | — |
| [`GraphFlux.residual`](../papers/records-2026-12-20/02-star/source/Flux.lean#L66) | Exact defect for arbitrary fields, including fields away from equilibrium. | — |
| [`GraphFlux.balance`](../papers/records-2026-12-20/02-star/source/Flux.lean#L79) | The equation is needed only at vertices where the window is nonzero. | — |
| [`GraphFlux.all_windows_iff`](../papers/records-2026-12-20/02-star/source/Flux.lean#L94) | A zero integral against every window supported in S detects every coordinate in S. In particular delta windows suffice for the converse. | — |
| [`GraphFlux.closed_total`](../papers/records-2026-12-20/02-star/source/Flux.lean#L115) | A closed finite graph cannot support a net nonzero source in equilibrium. An interior equation leaves the exterior free to supply the opposite flux. | — |
| [`GraphFlux.local_obstruction`](../papers/records-2026-12-20/02-star/source/Flux.lean#L123) | If the field perturbation vanishes off the source and LW vanishes on the source, there is no response. A constant window near the source has this property. | — |
| [`GraphFlux.point_response`](../papers/records-2026-12-20/02-star/source/Flux.lean#L139) | For a concentrated perturbation the response sees only LW at the source. | — |
| [`GraphFlux.two_window_obstruction`](../papers/records-2026-12-20/02-star/source/Flux.lean#L151) | This version applies to windows with nonzero Laplacian at the source. The same point-supported field cannot realize two incompatible window ratios. Here q is the strength of a source at r, so its two weighted sums are qW(r)… | — |
| [`GraphFlux.ball_value`](../papers/records-2026-12-20/02-star/source/Flux.lean#L170) | — | — |
| [`GraphFlux.interior_moment`](../papers/records-2026-12-20/02-star/source/Flux.lean#L182) | — | — |
| [`GraphFlux.nested_ball_obstruction`](../papers/records-2026-12-20/02-star/source/Flux.lean#L216) | A compact disturbance with nonzero net source cannot obey the same law at two enclosing radii. The field may spread beyond the source. It only needs to vanish before the boundary layer of the smaller ball. | — |

## 02-star.source.Marginal

[Open `papers/records-2026-12-20/02-star/source/Marginal.lean`](../papers/records-2026-12-20/02-star/source/Marginal.lean) · 90 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Marginal.coupling`](../papers/records-2026-12-20/02-star/source/Marginal.lean#L17) | Local rescaling covariance forces the inverse source coupling. | — |
| [`Marginal.curvature`](../papers/records-2026-12-20/02-star/source/Marginal.lean#L28) | The continuum identification is algebraic given the conformal scalar curvature formula, the equilibrium equation, and the proper volume rule. | — |
| [`Marginal.reciprocity`](../papers/records-2026-12-20/02-star/source/Marginal.lean#L36) | — | — |
| [`Marginal.marginal`](../papers/records-2026-12-20/02-star/source/Marginal.lean#L44) | — | — |
| [`Marginal.mass_derivative`](../papers/records-2026-12-20/02-star/source/Marginal.lean#L64) | Differentiate the nonlinear equilibrium itself. The clock multiplier χ/ψ is obtained without differentiating the solution of the adjoint equation. | — |

## 02-star.source.Order

[Open `papers/records-2026-12-20/02-star/source/Order.lean`](../papers/records-2026-12-20/02-star/source/Order.lean) · 79 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`EdgeOrder.mu_pos`](../papers/records-2026-12-20/02-star/source/Order.lean#L24) | — | — |
| [`EdgeOrder.usual_residual`](../papers/records-2026-12-20/02-star/source/Order.lean#L28) | — | — |
| [`EdgeOrder.usual_negative`](../papers/records-2026-12-20/02-star/source/Order.lean#L38) | — | — |
| [`EdgeOrder.swapped_residual`](../papers/records-2026-12-20/02-star/source/Order.lean#L45) | — | — |
| [`EdgeOrder.blend_residual`](../papers/records-2026-12-20/02-star/source/Order.lean#L53) | — | — |
| [`EdgeOrder.blend_exact_iff`](../papers/records-2026-12-20/02-star/source/Order.lean#L61) | The result holds for all real blend weights and hence for convex weights. | — |
| [`EdgeOrder.equal_density`](../papers/records-2026-12-20/02-star/source/Order.lean#L66) | — | — |

## 02-star.source.Radial

[Open `papers/records-2026-12-20/02-star/source/Radial.lean`](../papers/records-2026-12-20/02-star/source/Radial.lean) · 93 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`StaticRadial.energy_response`](../papers/records-2026-12-20/02-star/source/Radial.lean#L17) | Coordinate energy under a change in conformal factor at fixed coordinate particle density. Pressure p = n ε'(n) - ε(n). | — |
| [`StaticRadial.hydrostatic`](../papers/records-2026-12-20/02-star/source/Radial.lean#L33) | A locally constant redshifted chemical potential implies the hydrostatic equation at the point. | — |
| [`StaticRadial.flux_deriv`](../papers/records-2026-12-20/02-star/source/Radial.lean#L50) | — | — |
| [`StaticRadial.regular_center`](../papers/records-2026-12-20/02-star/source/Radial.lean#L63) | If the flux extends continuously to zero at a regular center, the trace-free spatial residual vanishes at every positive radius. | — |

## 02-star.source.TwoApart

[Open `papers/records-2026-12-20/02-star/source/TwoApart.lean`](../papers/records-2026-12-20/02-star/source/TwoApart.lean) · 68 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`TwoApart.forced`](../papers/records-2026-12-20/02-star/source/TwoApart.lean#L8) | — | — |
| [`TwoApart.coeff_deriv`](../papers/records-2026-12-20/02-star/source/TwoApart.lean#L16) | — | — |
| [`TwoApart.cubic`](../papers/records-2026-12-20/02-star/source/TwoApart.lean#L28) | — | — |
| [`TwoApart.obstruct`](../papers/records-2026-12-20/02-star/source/TwoApart.lean#L33) | — | — |
| [`TwoApart.jacobi_constraints`](../papers/records-2026-12-20/02-star/source/TwoApart.lean#L42) | — | — |
| [`TwoApart.jacobi_fails`](../papers/records-2026-12-20/02-star/source/TwoApart.lean#L56) | — | — |

## 03-clocks.source.Balance

[Open `papers/records-2026-12-20/03-clocks/source/Balance.lean`](../papers/records-2026-12-20/03-clocks/source/Balance.lean) · 91 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Balance.thermodynamic`](../papers/records-2026-12-20/03-clocks/source/Balance.lean#L13) | — | — |
| [`Balance.isolated`](../papers/records-2026-12-20/03-clocks/source/Balance.lean#L21) | — | — |
| [`Balance.work`](../papers/records-2026-12-20/03-clocks/source/Balance.lean#L28) | — | — |
| [`Balance.derivative_freedom`](../papers/records-2026-12-20/03-clocks/source/Balance.lean#L38) | If δΓ permits a derivative of the test displacement, the same integrated cancellation admits a correction k to the boundary work. Here w = A p, dw denotes its derivative, s = bμθ, and j = A' p. | — |
| [`Balance.radar`](../papers/records-2026-12-20/03-clocks/source/Balance.lean#L45) | Local inversion of the two oriented area-radius rates. | — |
| [`Balance.order_effect`](../papers/records-2026-12-20/03-clocks/source/Balance.lean#L59) | For a positive middle shell and nonnegative neighbouring cells, the response at face i strictly increases along the virtual displacement of face i+1. d is the change in the intervening density per displacement. The hypotheses… | — |

## 03-clocks.source.Current

[Open `papers/records-2026-12-20/03-clocks/source/Current.lean`](../papers/records-2026-12-20/03-clocks/source/Current.lean) · 102 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ChainCurrent.site_split`](../papers/records-2026-12-20/03-clocks/source/Current.lean#L32) | Split each site into its incoming and outgoing contributions before changing the index of summation. | — |
| [`ChainCurrent.bracket_eq`](../papers/records-2026-12-20/03-clocks/source/Current.lean#L45) | Exact for the supplied gradients on the finite chain. | — |
| [`ChainCurrent.weighted_continuity`](../papers/records-2026-12-20/03-clocks/source/Current.lean#L59) | Summation by parts, allowing an inhomogeneous Hamiltonian smearing M. | — |
| [`ChainCurrent.continuity`](../papers/records-2026-12-20/03-clocks/source/Current.lean#L77) | The unit smearing gives the change of any weighted sum of site energies. | — |
| [`ChainCurrent.local_continuity`](../papers/records-2026-12-20/03-clocks/source/Current.lean#L84) | For a single site, the time derivative is the difference of the two neighboring bond currents, using the sign convention above. | — |
| [`ChainCurrent.total_conserved`](../papers/records-2026-12-20/03-clocks/source/Current.lean#L90) | — | — |

## 03-clocks.source.Diamond

[Open `papers/records-2026-12-20/03-clocks/source/Diamond.lean`](../papers/records-2026-12-20/03-clocks/source/Diamond.lean) · 66 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`LocalCircuit.reads_unchanged`](../papers/records-2026-12-20/03-clocks/source/Diamond.lean#L31) | — | — |
| Private [`LocalCircuit.phase_step`](../papers/records-2026-12-20/03-clocks/source/Diamond.lean#L39) | — | — |
| Private [`LocalCircuit.momentum_step`](../papers/records-2026-12-20/03-clocks/source/Diamond.lean#L43) | — | — |
| [`LocalCircuit.diamond`](../papers/records-2026-12-20/03-clocks/source/Diamond.lean#L48) | Windows may overlap. Neither centre belongs to the other window. | — |
| [`LocalCircuit.schedule_swap`](../papers/records-2026-12-20/03-clocks/source/Diamond.lean#L57) | Swapping adjacent independent events is safe in any larger schedule. | — |

## 03-clocks.source.Faces

[Open `papers/records-2026-12-20/03-clocks/source/Faces.lean`](../papers/records-2026-12-20/03-clocks/source/Faces.lean) · 136 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`MovingFaces.normal_deriv`](../papers/records-2026-12-20/03-clocks/source/Faces.lean#L19) | — | — |
| [`MovingFaces.tilted_deriv`](../papers/records-2026-12-20/03-clocks/source/Faces.lean#L33) | Under endpoint time displacements t\*l and t\*r, the gap changes by t\*(r-l). | — |
| [`MovingFaces.midpoint_mean`](../papers/records-2026-12-20/03-clocks/source/Faces.lean#L43) | With prescribed face values, a piecewise-linear profile through this midpoint has mean c by the two trapezoidal areas. | — |
| [`MovingFaces.moving_mean`](../papers/records-2026-12-20/03-clocks/source/Faces.lean#L48) | The derivative includes the change of the cell width in the denominator. The integral is oriented and the width stays positive near zero. | — |
| [`MovingFaces.shift_from_normal`](../papers/records-2026-12-20/03-clocks/source/Faces.lean#L80) | The two face advances use the mean lapse and opposite normal variations. | — |
| [`MovingFaces.shift_eq`](../papers/records-2026-12-20/03-clocks/source/Faces.lean#L86) | — | — |
| [`MovingFaces.cell_deriv`](../papers/records-2026-12-20/03-clocks/source/Faces.lean#L95) | — | — |
| [`MovingFaces.cell_split`](../papers/records-2026-12-20/03-clocks/source/Faces.lean#L105) | — | — |
| [`MovingFaces.cotangent_pairing`](../papers/records-2026-12-20/03-clocks/source/Faces.lean#L112) | — | — |

## 03-clocks.source.Gravity

[Open `papers/records-2026-12-20/03-clocks/source/Gravity.lean`](../papers/records-2026-12-20/03-clocks/source/Gravity.lean) · 145 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`SphericalMotion.lapse`](../papers/records-2026-12-20/03-clocks/source/Gravity.lean#L19) | ∂\_x(N μ)=0 and p\_x=n μ\_x imply the radial lapse equation. | — |
| [`SphericalMotion.compatibility`](../papers/records-2026-12-20/03-clocks/source/Gravity.lean#L29) | Expansion of ∂\_t M\_x = ∂\_x(∂\_t M). Mixed denotes the common value. The identities supplied are the ordinary derivatives of M\_x=4πR²ρR\_x and ∂\_t M = -4π N R²pU, with ∂\_t R = NU. | — |
| [`SphericalMotion.first_law`](../papers/records-2026-12-20/03-clocks/source/Gravity.lean#L51) | Local barotropic first law and the moving-coordinate normalization. | — |
| [`SphericalMotion.geometric_rate`](../papers/records-2026-12-20/03-clocks/source/Gravity.lean#L58) | Log derivative of Γ = 4π R² n R\_x, for unit shell label density. | — |
| [`SphericalMotion.gamma_rate`](../papers/records-2026-12-20/03-clocks/source/Gravity.lean#L67) | — | — |
| [`SphericalMotion.gamma_motion`](../papers/records-2026-12-20/03-clocks/source/Gravity.lean#L75) | — | — |
| [`SphericalMotion.radial_scale`](../papers/records-2026-12-20/03-clocks/source/Gravity.lean#L84) | Consistency with the comoving mixed time-space equation. | — |
| [`SphericalMotion.acceleration_product`](../papers/records-2026-12-20/03-clocks/source/Gravity.lean#L105) | Differentiated Γ² = 1 + U² - 2GM/R gives a product. One must not cancel U on a static region. | — |
| [`SphericalMotion.acceleration`](../papers/records-2026-12-20/03-clocks/source/Gravity.lean#L116) | — | — |
| [`SphericalMotion.turnaround`](../papers/records-2026-12-20/03-clocks/source/Gravity.lean#L126) | The continuous acceleration residual must vanish at every accumulation point of moving events. This covers isolated turnarounds but does not assume motion accumulates in a stationary region. | — |

## 03-clocks.source.Lift

[Open `papers/records-2026-12-20/03-clocks/source/Lift.lean`](../papers/records-2026-12-20/03-clocks/source/Lift.lean) · 87 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`MovingLift.transport_same`](../papers/records-2026-12-20/03-clocks/source/Lift.lean#L22) | — | — |
| [`MovingLift.transport_comp`](../papers/records-2026-12-20/03-clocks/source/Lift.lean#L26) | — | — |
| [`MovingLift.path_independent`](../papers/records-2026-12-20/03-clocks/source/Lift.lean#L37) | — | — |
| [`MovingLift.closed_path`](../papers/records-2026-12-20/03-clocks/source/Lift.lean#L43) | — | — |
| [`MovingLift.lift_derivative`](../papers/records-2026-12-20/03-clocks/source/Lift.lean#L58) | Product rule for the field obtained by evaluating DR on V. | — |
| [`MovingLift.lift_commutator`](../papers/records-2026-12-20/03-clocks/source/Lift.lean#L70) | The convention is D(lift V)\[W\] minus D(lift W)\[V\]. The two Hessian terms cancel by symmetry of the second Frechet derivative for a C² map. | — |

## 03-clocks.source.Mixed

[Open `papers/records-2026-12-20/03-clocks/source/Mixed.lean`](../papers/records-2026-12-20/03-clocks/source/Mixed.lean) · 25 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`MixedResidual.identity`](../papers/records-2026-12-20/03-clocks/source/Mixed.lean#L11) | — | — |
| [`MixedResidual.iff_zero`](../papers/records-2026-12-20/03-clocks/source/Mixed.lean#L19) | — | — |

## 03-clocks.source.Sampling

[Open `papers/records-2026-12-20/03-clocks/source/Sampling.lean`](../papers/records-2026-12-20/03-clocks/source/Sampling.lean) · 97 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`TiltSampling.impulse_values`](../papers/records-2026-12-20/03-clocks/source/Sampling.lean#L21) | — | — |
| [`TiltSampling.gap_two`](../papers/records-2026-12-20/03-clocks/source/Sampling.lean#L31) | — | — |
| [`TiltSampling.leading`](../papers/records-2026-12-20/03-clocks/source/Sampling.lean#L48) | — | — |
| [`TiltSampling.coeff_pos`](../papers/records-2026-12-20/03-clocks/source/Sampling.lean#L56) | — | — |
| [`TiltSampling.signed_nonzero`](../papers/records-2026-12-20/03-clocks/source/Sampling.lean#L61) | — | — |
| [`TiltSampling.no_local_commutation`](../papers/records-2026-12-20/03-clocks/source/Sampling.lean#L73) | An O(t^7) remainder precludes exact commutation on any right neighborhood of zero, however small the allowed tilts. | — |

## 03-clocks.source.Shell

[Open `papers/records-2026-12-20/03-clocks/source/Shell.lean`](../papers/records-2026-12-20/03-clocks/source/Shell.lean) · 109 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`MovingShell.face_iff`](../papers/records-2026-12-20/03-clocks/source/Shell.lean#L20) | — | — |
| [`MovingShell.unique_face`](../papers/records-2026-12-20/03-clocks/source/Shell.lean#L37) | — | — |
| [`MovingShell.cell_cancel`](../papers/records-2026-12-20/03-clocks/source/Shell.lean#L47) | Left and right now denote the two faces of one cell. At the left face this cell is on the right, and conversely at the right face. | — |
| [`MovingShell.cell_derivative`](../papers/records-2026-12-20/03-clocks/source/Shell.lean#L56) | — | — |
| [`MovingShell.mass_rate_iff`](../papers/records-2026-12-20/03-clocks/source/Shell.lean#L67) | The reverse implication loses the acceleration precisely at U=0. | — |
| [`MovingShell.mass_cancel`](../papers/records-2026-12-20/03-clocks/source/Shell.lean#L81) | The differentiated mass relation cancels even at U=0. No division by velocity or radial slope is used. The radius must be nonzero. | — |
| [`MovingShell.mass_derivative`](../papers/records-2026-12-20/03-clocks/source/Shell.lean#L89) | — | — |

## 04-sound.source.Acoustic

[Open `papers/records-2026-12-20/04-sound/source/Acoustic.lean`](../papers/records-2026-12-20/04-sound/source/Acoustic.lean) · 119 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Acoustic.principal`](../papers/records-2026-12-20/04-sound/source/Acoustic.lean#L17) | — | — |
| [`Acoustic.spectrum`](../papers/records-2026-12-20/04-sound/source/Acoustic.lean#L28) | — | — |
| [`Acoustic.sound_trace`](../papers/records-2026-12-20/04-sound/source/Acoustic.lean#L40) | — | — |
| [`Acoustic.path_derivative`](../papers/records-2026-12-20/04-sound/source/Acoustic.lean#L51) | Along v(t)=tV and q'(t)=v V/g^2. H=n μ and r=n/g is constant. The time-like derivative used here is differentiation in state space. | — |
| [`Acoustic.quadratic_upper`](../papers/records-2026-12-20/04-sound/source/Acoustic.lean#L65) | — | — |
| [`Acoustic.error_bound`](../papers/records-2026-12-20/04-sound/source/Acoustic.lean#L86) | — | — |
| [`Acoustic.reciprocal`](../papers/records-2026-12-20/04-sound/source/Acoustic.lean#L105) | — | — |

## 04-sound.source.Bridge

[Open `papers/records-2026-12-20/04-sound/source/Bridge.lean`](../papers/records-2026-12-20/04-sound/source/Bridge.lean) · 46 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ObserverBridge.two_channels`](../papers/records-2026-12-20/04-sound/source/Bridge.lean#L14) | — | — |

## 04-sound.source.Cut

[Open `papers/records-2026-12-20/04-sound/source/Cut.lean`](../papers/records-2026-12-20/04-sound/source/Cut.lean) · 199 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`FaceSplice.strip`](../papers/records-2026-12-20/04-sound/source/Cut.lean#L26) | Variation of a sum under changes confined to the other side. The bound on variation of F only applies at fixed own-site input. | — |
| [`FaceSplice.splice_bound`](../papers/records-2026-12-20/04-sound/source/Cut.lean#L49) | Exact finite bound using isolation only on the spliced history. | — |
| [`FaceSplice.face_bound`](../papers/records-2026-12-20/04-sound/source/Cut.lean#L78) | A bounded rate change and a narrow communication window suffice. The local command can be large because it cancels in the splice. | — |
| [`FaceSplice.mix_bound`](../papers/records-2026-12-20/04-sound/source/Cut.lean#L107) | An interior mass residual interpolates two adjacent prefix sums. | — |
| [`FaceSplice.shell_bound`](../papers/records-2026-12-20/04-sound/source/Cut.lean#L119) | The face itself contributes only the fraction a/c of its residual. | — |
| [`FaceSplice.prefix_width`](../papers/records-2026-12-20/04-sound/source/Cut.lean#L129) | Windows of radius r on a line have at most r exposed sites on each side. | — |
| [`FaceSplice.material_face`](../papers/records-2026-12-20/04-sound/source/Cut.lean#L166) | Nonlinear shell estimate. The residual at a material face is the prefix strictly before it, plus a/c of the residual assigned to that face. | — |

## 04-sound.source.Frames

[Open `papers/records-2026-12-20/04-sound/source/Frames.lean`](../papers/records-2026-12-20/04-sound/source/Frames.lean) · 147 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`RadialFrames.inverse_tilt`](../papers/records-2026-12-20/04-sound/source/Frames.lean#L24) | — | — |
| [`RadialFrames.boost`](../papers/records-2026-12-20/04-sound/source/Frames.lean#L30) | The two components of the flux covector in one finite boost. | — |
| [`RadialFrames.residual`](../papers/records-2026-12-20/04-sound/source/Frames.lean#L36) | — | — |
| [`RadialFrames.tilted_iff`](../papers/records-2026-12-20/04-sound/source/Frames.lean#L44) | The original reading and one nonzero boost test both components. | — |
| [`RadialFrames.work_iff`](../papers/records-2026-12-20/04-sound/source/Frames.lean#L52) | — | — |
| [`RadialFrames.pair_of_flux`](../papers/records-2026-12-20/04-sound/source/Frames.lean#L77) | — | — |
| [`RadialFrames.pair_gap`](../papers/records-2026-12-20/04-sound/source/Frames.lean#L86) | — | — |
| [`RadialFrames.multiplier`](../papers/records-2026-12-20/04-sound/source/Frames.lean#L97) | The same b applies to two stress states, one at rest and one moving. | — |
| [`RadialFrames.unique_flux`](../papers/records-2026-12-20/04-sound/source/Frames.lean#L117) | Only the two sample states need be available at every geometry. One fixed speed and its opposite suffice. | — |

## 04-sound.source.Index

[Open `papers/records-2026-12-20/04-sound/source/Index.lean`](../papers/records-2026-12-20/04-sound/source/Index.lean) · 99 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`LaurentIndex.extreme_lag`](../papers/records-2026-12-20/04-sound/source/Index.lean#L17) | The two extreme coefficients are the only pair spanning this lag. | — |
| [`LaurentIndex.singleton_support`](../papers/records-2026-12-20/04-sound/source/Index.lean#L35) | Nonzero finite Laurent sequences with zero off-origin autocorrelation have exactly one nonzero coefficient, including for negative exponents. | — |
| [`LaurentIndex.unit_monomial`](../papers/records-2026-12-20/04-sound/source/Index.lean#L57) | Unit zero-lag weight also fixes the norm of the one coefficient. | — |
| [`LaurentIndex.signed_cancellation`](../papers/records-2026-12-20/04-sound/source/Index.lean#L82) | The sum lies strictly between -1 and 1. Neither slope may be zero. | — |

## 04-sound.source.Rest

[Open `papers/records-2026-12-20/04-sound/source/Rest.lean`](../papers/records-2026-12-20/04-sound/source/Rest.lean) · 42 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Centre.zero_start`](../papers/records-2026-12-20/04-sound/source/Rest.lean#L12) | — | — |

## 05-return.source.Crowd

[Open `papers/records-2026-12-20/05-return/source/Crowd.lean`](../papers/records-2026-12-20/05-return/source/Crowd.lean) · 90 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ThirdTick.room`](../papers/records-2026-12-20/05-return/source/Crowd.lean#L16) | — | — |
| [`ThirdTick.ring_room`](../papers/records-2026-12-20/05-return/source/Crowd.lean#L19) | — | — |
| [`ThirdTick.two_identities`](../papers/records-2026-12-20/05-return/source/Crowd.lean#L26) | — | — |
| [`ThirdTick.unit`](../papers/records-2026-12-20/05-return/source/Crowd.lean#L35) | — | — |
| [`ThirdTick.first`](../papers/records-2026-12-20/05-return/source/Crowd.lean#L44) | — | — |
| [`ThirdTick.second`](../papers/records-2026-12-20/05-return/source/Crowd.lean#L45) | — | — |
| [`ThirdTick.third`](../papers/records-2026-12-20/05-return/source/Crowd.lean#L47) | — | — |
| [`ThirdTick.splits`](../papers/records-2026-12-20/05-return/source/Crowd.lean#L51) | — | — |
| [`ThirdTick.witness`](../papers/records-2026-12-20/05-return/source/Crowd.lean#L55) | — | — |
| [`ThirdTick.both_allowed`](../papers/records-2026-12-20/05-return/source/Crowd.lean#L67) | — | — |

## 05-return.source.Energy

[Open `papers/records-2026-12-20/05-return/source/Energy.lean`](../papers/records-2026-12-20/05-return/source/Energy.lean) · 84 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`AcousticEnergy.antisymmetry`](../papers/records-2026-12-20/05-return/source/Energy.lean#L10) | — | — |
| [`AcousticEnergy.trace_bound`](../papers/records-2026-12-20/05-return/source/Energy.lean#L15) | — | — |
| [`AcousticEnergy.characteristic`](../papers/records-2026-12-20/05-return/source/Energy.lean#L32) | d(f/μ)/dn along μU constant. Inputs are the chain rule and local thermodynamics. | — |
| [`AcousticEnergy.transfer`](../papers/records-2026-12-20/05-return/source/Energy.lean#L44) | Any finite endpoint bound can be transported up the density path. | — |
| [`AcousticEnergy.dilute`](../papers/records-2026-12-20/05-return/source/Energy.lean#L59) | Exact and approximate results in one statement. Small low-density endpoints follow on paper from bounded traces and the rest anchor. | — |
| [`AcousticEnergy.selected`](../papers/records-2026-12-20/05-return/source/Energy.lean#L70) | — | — |

## 05-return.source.Moments

[Open `papers/records-2026-12-20/05-return/source/Moments.lean`](../papers/records-2026-12-20/05-return/source/Moments.lean) · 345 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`TwoPole.variance`](../papers/records-2026-12-20/05-return/source/Moments.lean#L33) | — | — |
| [`TwoPole.variance_pos`](../papers/records-2026-12-20/05-return/source/Moments.lean#L38) | — | — |
| [`TwoPole.numerator_sum`](../papers/records-2026-12-20/05-return/source/Moments.lean#L43) | — | — |
| [`TwoPole.numerator_product`](../papers/records-2026-12-20/05-return/source/Moments.lean#L49) | — | — |
| [`TwoPole.recovery`](../papers/records-2026-12-20/05-return/source/Moments.lean#L55) | — | — |
| [`TwoPole.zero_drift`](../papers/records-2026-12-20/05-return/source/Moments.lean#L62) | Reciprocity is a vanishing mixed minor, even for unequal weights. | — |
| [`TwoPole.balanced_example`](../papers/records-2026-12-20/05-return/source/Moments.lean#L68) | The first moment alone can be zero without reciprocity. | — |
| [`TwoPole.moment_bound`](../papers/records-2026-12-20/05-return/source/Moments.lean#L80) | — | — |
| [`TwoPole.product_error`](../papers/records-2026-12-20/05-return/source/Moments.lean#L88) | — | — |
| [`TwoPole.minor_error`](../papers/records-2026-12-20/05-return/source/Moments.lean#L105) | — | — |
| [`TwoPole.minor_bounds`](../papers/records-2026-12-20/05-return/source/Moments.lean#L114) | — | — |
| [`TwoPole.ratio_error`](../papers/records-2026-12-20/05-return/source/Moments.lean#L126) | — | — |
| [`TwoPole.stability`](../papers/records-2026-12-20/05-return/source/Moments.lean#L138) | No upper bound on measured magnitudes is needed. A positive measured determinant allows direct a posteriori error bounds even with small weights. | — |
| [`TwoPole.reject_zero`](../papers/records-2026-12-20/05-return/source/Moments.lean#L153) | — | — |
| [`TwoPole.orthogonal`](../papers/records-2026-12-20/05-return/source/Moments.lean#L172) | — | — |
| [`TwoPole.square_fitted`](../papers/records-2026-12-20/05-return/source/Moments.lean#L178) | — | — |
| [`TwoPole.square_sum`](../papers/records-2026-12-20/05-return/source/Moments.lean#L190) | — | — |
| [`TwoPole.guard_identity`](../papers/records-2026-12-20/05-return/source/Moments.lean#L199) | — | — |
| [`TwoPole.guard_nonneg`](../papers/records-2026-12-20/05-return/source/Moments.lean#L204) | — | — |
| [`TwoPole.guard_zero`](../papers/records-2026-12-20/05-return/source/Moments.lean#L209) | — | — |
| [`TwoPole.two_distinct`](../papers/records-2026-12-20/05-return/source/Moments.lean#L223) | — | — |
| [`TwoPole.exactly_two`](../papers/records-2026-12-20/05-return/source/Moments.lean#L236) | — | — |
| [`TwoPole.remote_bound`](../papers/records-2026-12-20/05-return/source/Moments.lean#L262) | A polynomial test for any two proposed real roots. They need not have been fitted to this exact measure. | — |
| [`TwoPole.square_error`](../papers/records-2026-12-20/05-return/source/Moments.lean#L279) | — | — |
| [`TwoPole.noisy_guard`](../papers/records-2026-12-20/05-return/source/Moments.lean#L308) | — | — |

## 05-return.source.Reach

[Open `papers/records-2026-12-20/05-return/source/Reach.lean`](../papers/records-2026-12-20/05-return/source/Reach.lean) · 271 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`EchoReach.start`](../papers/records-2026-12-20/05-return/source/Reach.lean#L23) | — | — |
| [`EchoReach.step`](../papers/records-2026-12-20/05-return/source/Reach.lean#L30) | One layer adds precisely the images of vectors already accessible. | — |
| [`EchoReach.grows`](../papers/records-2026-12-20/05-return/source/Reach.lean#L46) | — | — |
| [`EchoReach.frozen`](../papers/records-2026-12-20/05-return/source/Reach.lean#L50) | — | — |
| [`EchoReach.growth`](../papers/records-2026-12-20/05-return/source/Reach.lean#L61) | Until the first equality, every step increases dimension by at least one. | — |
| [`EchoReach.horizon`](../papers/records-2026-12-20/05-return/source/Reach.lean#L78) | If the ambient dimension is d and the initial span has rank r, the accessible subspace stabilizes by d-r, regardless of visibility. | — |
| [`EchoReach.plateau`](../papers/records-2026-12-20/05-return/source/Reach.lean#L87) | Dimension equality at consecutive depths suffices to stop early. | — |
| [`EchoReach.column_span`](../papers/records-2026-12-20/05-return/source/Reach.lean#L99) | — | — |
| [`EchoReach.echo_rank`](../papers/records-2026-12-20/05-return/source/Reach.lean#L115) | — | — |
| [`EchoReach.stop_from_echoes`](../papers/records-2026-12-20/05-return/source/Reach.lean#L119) | — | — |
| [`EchoReach.echo_horizon`](../papers/records-2026-12-20/05-return/source/Reach.lean#L124) | — | — |
| [`EchoReach.match_columns`](../papers/records-2026-12-20/05-return/source/Reach.lean#L138) | Equal Gram matrices give a map carrying each column to its mate. Its behaviour off the span is arbitrary and will not be used. | — |
| [`EchoReach.gram_entry`](../papers/records-2026-12-20/05-return/source/Reach.lean#L165) | — | — |
| [`EchoReach.all_later`](../papers/records-2026-12-20/05-return/source/Reach.lean#L174) | The finite Gram test determines every later coherent moment. This version takes the Gram data as input and needs no assumption on the dynamics. | — |
| [`EchoReach.lag`](../papers/records-2026-12-20/05-return/source/Reach.lean#L214) | A lossless step makes the forward half of the Gram matrix Toeplitz. | — |
| [`EchoReach.gram_from_moments`](../papers/records-2026-12-20/05-return/source/Reach.lean#L225) | Complex time differences determine the entire finite Gram matrix. | — |
| [`EchoReach.finite_certificate`](../papers/records-2026-12-20/05-return/source/Reach.lean#L244) | A measured rank plateau and the moments through its final column determine every future coherent echo, even across different ambient sizes. | — |

## 05-return.source.Ruler

[Open `papers/records-2026-12-20/05-return/source/Ruler.lean`](../papers/records-2026-12-20/05-return/source/Ruler.lean) · 99 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Radial.inversion`](../papers/records-2026-12-20/05-return/source/Ruler.lean#L8) | — | — |
| [`Radial.rest`](../papers/records-2026-12-20/05-return/source/Ruler.lean#L31) | — | — |
| [`Radial.rest_calibrated`](../papers/records-2026-12-20/05-return/source/Ruler.lean#L39) | The continuous extension when the leading-order work defect vanishes. | — |
| [`Radial.closure`](../papers/records-2026-12-20/05-return/source/Ruler.lean#L45) | — | — |
| [`Radial.residual`](../papers/records-2026-12-20/05-return/source/Ruler.lean#L50) | — | — |
| [`Radial.one_port`](../papers/records-2026-12-20/05-return/source/Ruler.lean#L57) | — | — |
| [`Radial.iteration`](../papers/records-2026-12-20/05-return/source/Ruler.lean#L82) | — | — |

## 05-return.source.Select

[Open `papers/records-2026-12-20/05-return/source/Select.lean`](../papers/records-2026-12-20/05-return/source/Select.lean) · 164 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`LocalSelection.pole_bound`](../papers/records-2026-12-20/05-return/source/Select.lean#L26) | A fixed numerator F cannot cancel an arbitrarily large order of pole. In fact an exponent greater than the degree of F already suffices. | — |
| [`LocalSelection.same_roots_off_zero`](../papers/records-2026-12-20/05-return/source/Select.lean#L50) | The only possible unmatched roots are at the origin. Balance them with powers of X, then use complex factorization. | — |
| [`LocalSelection.one_side`](../papers/records-2026-12-20/05-return/source/Select.lean#L84) | Clear the selected entry and the denominators on an infinite set. | — |
| [`LocalSelection.multiplier_is_monomial`](../papers/records-2026-12-20/05-return/source/Select.lean#L100) | A multiplier with a fixed nonzero Laurent witness is a single monomial. The functions need no differentiability or global extensions. | — |

## 05-return.source.Slopes

[Open `papers/records-2026-12-20/05-return/source/Slopes.lean`](../papers/records-2026-12-20/05-return/source/Slopes.lean) · 66 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Delayed.pairing`](../papers/records-2026-12-20/05-return/source/Slopes.lean#L17) | — | — |
| [`Delayed.compression`](../papers/records-2026-12-20/05-return/source/Slopes.lean#L21) | — | — |
| [`Delayed.polynomial`](../papers/records-2026-12-20/05-return/source/Slopes.lean#L27) | — | — |
| [`Delayed.drift`](../papers/records-2026-12-20/05-return/source/Slopes.lean#L33) | — | — |
| [`Delayed.reciprocal`](../papers/records-2026-12-20/05-return/source/Slopes.lean#L37) | — | — |
| [`Delayed.biased`](../papers/records-2026-12-20/05-return/source/Slopes.lean#L46) | — | — |
| [`Delayed.all_slopes`](../papers/records-2026-12-20/05-return/source/Slopes.lean#L53) | — | — |

## 05-return.source.Static

[Open `papers/records-2026-12-20/05-return/source/Static.lean`](../papers/records-2026-12-20/05-return/source/Static.lean) · 59 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`StaticCost.section_map`](../papers/records-2026-12-20/05-return/source/Static.lean#L13) | — | — |
| [`StaticCost.adjoint_lift`](../papers/records-2026-12-20/05-return/source/Static.lean#L18) | — | — |
| [`StaticCost.metric`](../papers/records-2026-12-20/05-return/source/Static.lean#L21) | — | — |
| [`StaticCost.orthogonal`](../papers/records-2026-12-20/05-return/source/Static.lean#L25) | — | — |
| [`StaticCost.fixed`](../papers/records-2026-12-20/05-return/source/Static.lean#L29) | — | — |
| [`StaticCost.compressed`](../papers/records-2026-12-20/05-return/source/Static.lean#L39) | — | — |
| [`StaticCost.symmetric`](../papers/records-2026-12-20/05-return/source/Static.lean#L44) | — | — |

## 06-1909.source.Contrast

[Open `papers/records-2026-12-20/06-1909/source/Contrast.lean`](../papers/records-2026-12-20/06-1909/source/Contrast.lean) · 175 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ShellContrast.section_sum`](../papers/records-2026-12-20/06-1909/source/Contrast.lean#L14) | — | — |
| [`ShellContrast.local_contrast`](../papers/records-2026-12-20/06-1909/source/Contrast.lean#L22) | — | — |
| [`ShellContrast.contrast_pair`](../papers/records-2026-12-20/06-1909/source/Contrast.lean#L31) | — | — |
| [`ShellContrast.entropy_mix`](../papers/records-2026-12-20/06-1909/source/Contrast.lean#L39) | The local and remote marginal terms cancel separately. | — |
| [`ShellContrast.four_records`](../papers/records-2026-12-20/06-1909/source/Contrast.lean#L47) | If the entropy loss is an area term plus a remainder, its mixed difference is the mutual-information contrast plus the mixed remainder. Here z is the positive area calibration times the fourth power of radius. | — |
| [`ShellContrast.information_bound`](../papers/records-2026-12-20/06-1909/source/Contrast.lean#L54) | — | — |
| [`ShellContrast.mixed_limit`](../papers/records-2026-12-20/06-1909/source/Contrast.lean#L62) | — | — |
| [`ShellContrast.finite_scale`](../papers/records-2026-12-20/06-1909/source/Contrast.lean#L74) | — | — |
| [`ShellContrast.chord`](../papers/records-2026-12-20/06-1909/source/Contrast.lean#L84) | Use a chord from zero to a strictly positive small mass. Neither density intervention has to be possible at the point of zero mass. | — |
| [`ShellContrast.chord_bound`](../papers/records-2026-12-20/06-1909/source/Contrast.lean#L95) | — | — |
| [`ShellContrast.mass_bound`](../papers/records-2026-12-20/06-1909/source/Contrast.lean#L111) | — | — |
| [`ShellContrast.selected`](../papers/records-2026-12-20/06-1909/source/Contrast.lean#L134) | — | — |
| [`ShellContrast.rival_debit`](../papers/records-2026-12-20/06-1909/source/Contrast.lean#L145) | — | — |
| [`ShellContrast.rival_cost`](../papers/records-2026-12-20/06-1909/source/Contrast.lean#L155) | Algebra of the leading entropy deficit in the two-bit rival, given the second-order entropy Taylor coefficient. | — |

## 06-1909.source.Cost

[Open `papers/records-2026-12-20/06-1909/source/Cost.lean`](../papers/records-2026-12-20/06-1909/source/Cost.lean) · 177 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`StaticGibbs.rest_radius`](../papers/records-2026-12-20/06-1909/source/Cost.lean#L20) | — | — |
| [`StaticGibbs.radius_slope`](../papers/records-2026-12-20/06-1909/source/Cost.lean#L23) | — | — |
| [`StaticGibbs.first_slope`](../papers/records-2026-12-20/06-1909/source/Cost.lean#L32) | — | — |
| [`StaticGibbs.tilt_curvature`](../papers/records-2026-12-20/06-1909/source/Cost.lean#L38) | The second derivative in the tilt coordinate, at rest. | — |
| [`StaticGibbs.boost_susceptibility`](../papers/records-2026-12-20/06-1909/source/Cost.lean#L55) | — | — |
| [`StaticGibbs.isentropic`](../papers/records-2026-12-20/06-1909/source/Cost.lean#L68) | For temperature T, chemical potential m, entropy per particle s and density n, the enthalpy density is H=n(m+sT). Here h is dp/dρ at fixed s. dq is the log density perturbation and du the areal velocity perturbation. g denotes… | — |
| [`StaticGibbs.score_pair`](../papers/records-2026-12-20/06-1909/source/Cost.lean#L82) | — | — |
| [`StaticGibbs.score_cost`](../papers/records-2026-12-20/06-1909/source/Cost.lean#L97) | — | — |
| [`StaticGibbs.projection`](../papers/records-2026-12-20/06-1909/source/Cost.lean#L106) | Perturbations with equal charge readings split orthogonally at the Gibbs tangent. The second term is the exact excess cost. | — |
| [`StaticGibbs.minimum`](../papers/records-2026-12-20/06-1909/source/Cost.lean#L123) | — | — |
| [`StaticGibbs.calibrated_minimum`](../papers/records-2026-12-20/06-1909/source/Cost.lean#L134) | At unit volume, the normalized Gibbs tangent attains the specified minimum against every normalized competitor with the same charges. | — |
| [`StaticGibbs.heat_gap`](../papers/records-2026-12-20/06-1909/source/Cost.lean#L150) | A free energy channel lowers the density cost by a computable square. A,B,C are the entries of the covariance of energy and particle count. | — |
| [`StaticGibbs.heat_optimum`](../papers/records-2026-12-20/06-1909/source/Cost.lean#L158) | — | — |

## 06-1909.source.Exterior

[Open `papers/records-2026-12-20/06-1909/source/Exterior.lean`](../papers/records-2026-12-20/06-1909/source/Exterior.lean) · 94 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`TwoTilts.tilt`](../papers/records-2026-12-20/06-1909/source/Exterior.lean#L9) | — | — |
| [`TwoTilts.detect`](../papers/records-2026-12-20/06-1909/source/Exterior.lean#L15) | — | — |
| [`TwoTilts.radial`](../papers/records-2026-12-20/06-1909/source/Exterior.lean#L22) | — | — |
| [`TwoTilts.ratio`](../papers/records-2026-12-20/06-1909/source/Exterior.lean#L27) | — | — |
| [`TwoTilts.angular`](../papers/records-2026-12-20/06-1909/source/Exterior.lean#L38) | — | — |
| [`TwoTilts.first_integral`](../papers/records-2026-12-20/06-1909/source/Exterior.lean#L44) | Write F=(C-1)/r^2. Then r^4 F'=r^2 C' - 2r(C-1). | — |
| [`TwoTilts.second_integral`](../papers/records-2026-12-20/06-1909/source/Exterior.lean#L54) | — | — |
| [`TwoTilts.family`](../papers/records-2026-12-20/06-1909/source/Exterior.lean#L66) | — | — |
| [`TwoTilts.invisible_radial`](../papers/records-2026-12-20/06-1909/source/Exterior.lean#L72) | — | — |
| [`TwoTilts.hill`](../papers/records-2026-12-20/06-1909/source/Exterior.lean#L77) | — | — |

## 06-1909.source.Lift

[Open `papers/records-2026-12-20/06-1909/source/Lift.lean`](../papers/records-2026-12-20/06-1909/source/Lift.lean) · 72 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`LiftCost.attainable`](../papers/records-2026-12-20/06-1909/source/Lift.lean#L13) | — | — |
| [`LiftCost.split`](../papers/records-2026-12-20/06-1909/source/Lift.lean#L22) | — | — |
| [`LiftCost.lower`](../papers/records-2026-12-20/06-1909/source/Lift.lean#L38) | — | — |
| [`LiftCost.attained`](../papers/records-2026-12-20/06-1909/source/Lift.lean#L45) | — | — |
| [`LiftCost.ratio`](../papers/records-2026-12-20/06-1909/source/Lift.lean#L50) | — | — |
| [`LiftCost.uniform_obstruction`](../papers/records-2026-12-20/06-1909/source/Lift.lean#L59) | — | — |

## 07-distance.source.Echo

[Open `papers/records-2026-12-20/07-distance/source/Echo.lean`](../papers/records-2026-12-20/07-distance/source/Echo.lean) · 276 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`EchoCalibration.cost_nonneg`](../papers/records-2026-12-20/07-distance/source/Echo.lean#L19) | — | — |
| [`EchoCalibration.zero_cost`](../papers/records-2026-12-20/07-distance/source/Echo.lean#L23) | — | — |
| [`EchoCalibration.expand`](../papers/records-2026-12-20/07-distance/source/Echo.lean#L33) | — | — |
| [`EchoCalibration.min_error`](../papers/records-2026-12-20/07-distance/source/Echo.lean#L42) | — | — |
| [`EchoCalibration.pythagoras`](../papers/records-2026-12-20/07-distance/source/Echo.lean#L48) | — | — |
| [`EchoCalibration.zero_residual`](../papers/records-2026-12-20/07-distance/source/Echo.lean#L54) | — | — |
| [`EchoCalibration.rank_test`](../papers/records-2026-12-20/07-distance/source/Echo.lean#L60) | — | — |
| [`EchoCalibration.calibration`](../papers/records-2026-12-20/07-distance/source/Echo.lean#L64) | — | — |
| [`EchoCalibration.observe_err`](../papers/records-2026-12-20/07-distance/source/Echo.lean#L84) | — | — |
| [`EchoCalibration.common_readout`](../papers/records-2026-12-20/07-distance/source/Echo.lean#L93) | — | — |
| [`EchoCalibration.bin_bound`](../papers/records-2026-12-20/07-distance/source/Echo.lean#L107) | Fisher contraction in a single output bin, by expanding a square. | — |
| [`EchoCalibration.contraction`](../papers/records-2026-12-20/07-distance/source/Echo.lean#L128) | — | — |
| [`EchoCalibration.robust`](../papers/records-2026-12-20/07-distance/source/Echo.lean#L138) | — | — |
| [`EchoCalibration.quadratic_bound`](../papers/records-2026-12-20/07-distance/source/Echo.lean#L150) | Optimize a translated quadratic bound, including identical retained costs. | — |
| [`EchoCalibration.sharp`](../papers/records-2026-12-20/07-distance/source/Echo.lean#L181) | A stochastic receiver cannot bias the slope when it preserves delay information. For lossy receivers this bounds the bias by the residual times the change in inverse information. | — |
| [`EchoCalibration.residual_loss`](../papers/records-2026-12-20/07-distance/source/Echo.lean#L196) | If the retained residual can be measured, only the loss of residual information appears in the sharp bound. | — |
| [`EchoCalibration.residual_monotone`](../papers/records-2026-12-20/07-distance/source/Echo.lean#L210) | — | — |
| [`EchoCalibration.binary_slope`](../papers/records-2026-12-20/07-distance/source/Echo.lean#L221) | The two complementary bins of any informative binary detector give the ratio of event derivatives. | — |
| [`EchoCalibration.binary_converse`](../papers/records-2026-12-20/07-distance/source/Echo.lean#L231) | Every informative binary event having slope r forces a single delay tangent. Test singletons, then pair each blind atom with an active one. | — |
| [`EchoCalibration.proper`](../papers/records-2026-12-20/07-distance/source/Echo.lean#L252) | Recover the proper radial factor from independently calibrated response and reciprocal clock readings, on one static ray with positive travel time. | — |

## 07-distance.source.Hidden

[Open `papers/records-2026-12-20/07-distance/source/Hidden.lean`](../papers/records-2026-12-20/07-distance/source/Hidden.lean) · 162 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`HiddenFisher.contraction`](../papers/records-2026-12-20/07-distance/source/Hidden.lean#L40) | — | — |
| [`HiddenFisher.normalized`](../papers/records-2026-12-20/07-distance/source/Hidden.lean#L57) | — | — |
| [`HiddenFisher.firstMoment`](../papers/records-2026-12-20/07-distance/source/Hidden.lean#L61) | — | — |
| [`HiddenFisher.secondMoment`](../papers/records-2026-12-20/07-distance/source/Hidden.lean#L66) | — | — |
| [`HiddenFisher.invert`](../papers/records-2026-12-20/07-distance/source/Hidden.lean#L77) | — | — |
| [`HiddenFisher.lowerGap`](../papers/records-2026-12-20/07-distance/source/Hidden.lean#L81) | — | — |
| [`HiddenFisher.upperGap`](../papers/records-2026-12-20/07-distance/source/Hidden.lean#L86) | — | — |
| [`HiddenFisher.bounds`](../papers/records-2026-12-20/07-distance/source/Hidden.lean#L94) | — | — |
| [`HiddenFisher.sharp`](../papers/records-2026-12-20/07-distance/source/Hidden.lean#L100) | — | — |
| [`HiddenFisher.totalFormula`](../papers/records-2026-12-20/07-distance/source/Hidden.lean#L111) | — | — |
| [`HiddenFisher.totalBounds`](../papers/records-2026-12-20/07-distance/source/Hidden.lean#L120) | — | — |
| [`HiddenFisher.cancellation`](../papers/records-2026-12-20/07-distance/source/Hidden.lean#L135) | — | — |
| [`HiddenFisher.accuracy`](../papers/records-2026-12-20/07-distance/source/Hidden.lean#L140) | — | — |

## 07-distance.source.Local

[Open `papers/records-2026-12-20/07-distance/source/Local.lean`](../papers/records-2026-12-20/07-distance/source/Local.lean) · 33 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`LocalTest.nine`](../papers/records-2026-12-20/07-distance/source/Local.lean#L8) | — | — |
| [`LocalTest.eight`](../papers/records-2026-12-20/07-distance/source/Local.lean#L11) | — | — |
| [`LocalTest.concentric`](../papers/records-2026-12-20/07-distance/source/Local.lean#L17) | — | — |
| [`LocalTest.reunion`](../papers/records-2026-12-20/07-distance/source/Local.lean#L20) | — | — |

## 07-distance.source.Pair

[Open `papers/records-2026-12-20/07-distance/source/Pair.lean`](../papers/records-2026-12-20/07-distance/source/Pair.lean) · 75 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`PairedRecords.direction`](../papers/records-2026-12-20/07-distance/source/Pair.lean#L16) | — | — |
| [`PairedRecords.length_one`](../papers/records-2026-12-20/07-distance/source/Pair.lean#L22) | — | — |
| [`PairedRecords.orthogonal`](../papers/records-2026-12-20/07-distance/source/Pair.lean#L27) | — | — |
| [`PairedRecords.radial`](../papers/records-2026-12-20/07-distance/source/Pair.lean#L33) | — | — |
| [`PairedRecords.drop`](../papers/records-2026-12-20/07-distance/source/Pair.lean#L39) | — | — |
| [`PairedRecords.cross_identity`](../papers/records-2026-12-20/07-distance/source/Pair.lean#L44) | — | — |
| [`PairedRecords.sharp_pair`](../papers/records-2026-12-20/07-distance/source/Pair.lean#L48) | — | — |
| [`PairedRecords.plane`](../papers/records-2026-12-20/07-distance/source/Pair.lean#L54) | Four diagonal values of a quadratic form and one pooled comparison. | — |
| [`PairedRecords.error`](../papers/records-2026-12-20/07-distance/source/Pair.lean#L59) | — | — |

## 07-distance.source.Phase

[Open `papers/records-2026-12-20/07-distance/source/Phase.lean`](../papers/records-2026-12-20/07-distance/source/Phase.lean) · 41 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`OneBit.commute`](../papers/records-2026-12-20/07-distance/source/Phase.lean#L9) | — | — |
| [`OneBit.unique`](../papers/records-2026-12-20/07-distance/source/Phase.lean#L21) | — | — |
| [`OneBit.phase`](../papers/records-2026-12-20/07-distance/source/Phase.lean#L31) | — | — |

## 07-distance.source.Relay

[Open `papers/records-2026-12-20/07-distance/source/Relay.lean`](../papers/records-2026-12-20/07-distance/source/Relay.lean) · 79 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`CostRelay.affine_scalar`](../papers/records-2026-12-20/07-distance/source/Relay.lean#L14) | — | — |
| [`CostRelay.coordinate`](../papers/records-2026-12-20/07-distance/source/Relay.lean#L19) | Differencing squared distances against one common anchor turns a nonlinear expression into an affine expression. | — |
| [`CostRelay.cost_equation`](../papers/records-2026-12-20/07-distance/source/Relay.lean#L30) | — | — |
| [`CostRelay.unique_row`](../papers/records-2026-12-20/07-distance/source/Relay.lean#L48) | — | — |
| [`CostRelay.identify`](../papers/records-2026-12-20/07-distance/source/Relay.lean#L60) | Even two unrelated record spaces have the same transition row. | — |

## 08-equilibrium.source.Clocks

[Open `papers/records-2026-12-20/08-equilibrium/source/Clocks.lean`](../papers/records-2026-12-20/08-equilibrium/source/Clocks.lean) · 74 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ThermalClocks.phase_squared`](../papers/records-2026-12-20/08-equilibrium/source/Clocks.lean#L17) | — | — |
| [`ThermalClocks.phase_positive`](../papers/records-2026-12-20/08-equilibrium/source/Clocks.lean#L22) | — | — |
| [`ThermalClocks.phase_formula`](../papers/records-2026-12-20/08-equilibrium/source/Clocks.lean#L31) | — | — |
| [`ThermalClocks.beat_ratio`](../papers/records-2026-12-20/08-equilibrium/source/Clocks.lean#L41) | The difference of the two phase rates, in units of the rest beat. The packets have the same speed and distinct rest energies. | — |
| [`ThermalClocks.canonical_fisher`](../papers/records-2026-12-20/08-equilibrium/source/Clocks.lean#L57) | In a fixed direction u, g is its squared clock norm, μ is mean energy, A is the mean of (p · u)(v · g\_C u), B is the mean of (p · u)². The centred canonical drift score is β(p · u) at rest. The two inputs are the integrated… | — |
| [`ThermalClocks.canonical_normalization`](../papers/records-2026-12-20/08-equilibrium/source/Clocks.lean#L61) | — | — |

## 08-equilibrium.source.Collisions

[Open `papers/records-2026-12-20/08-equilibrium/source/Collisions.lean`](../papers/records-2026-12-20/08-equilibrium/source/Collisions.lean) · 103 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Thermal.diss_nonneg`](../papers/records-2026-12-20/08-equilibrium/source/Collisions.lean#L12) | — | — |
| [`Thermal.vanishing`](../papers/records-2026-12-20/08-equilibrium/source/Collisions.lean#L16) | — | — |
| [`Thermal.static_balance`](../papers/records-2026-12-20/08-equilibrium/source/Collisions.lean#L29) | — | — |
| [`Thermal.reset`](../papers/records-2026-12-20/08-equilibrium/source/Collisions.lean#L35) | — | — |
| [`Thermal.grazing`](../papers/records-2026-12-20/08-equilibrium/source/Collisions.lean#L47) | The derivative of the incident and outgoing sums gives equality along a supported tangent direction. | — |
| [`Thermal.constant`](../papers/records-2026-12-20/08-equilibrium/source/Collisions.lean#L53) | — | — |
| [`Thermal.antipodes`](../papers/records-2026-12-20/08-equilibrium/source/Collisions.lean#L60) | The functions are one coordinate of the current and the linear comparison on a periodic constant-energy path joining opposite momenta. | — |
| [`Thermal.normals`](../papers/records-2026-12-20/08-equilibrium/source/Collisions.lean#L73) | Two nonparallel normals force the derivative with respect to the shell label to vanish. This is the parity-free step. | — |
| [`Thermal.dispersion`](../papers/records-2026-12-20/08-equilibrium/source/Collisions.lean#L83) | E(t) is the energy at t p, q=pᵀCp. The input is the chain rule for the current restricted to a straight radial line. | — |

## 08-equilibrium.source.Records

[Open `papers/records-2026-12-20/08-equilibrium/source/Records.lean`](../papers/records-2026-12-20/08-equilibrium/source/Records.lean) · 64 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ThermalRecord.angular`](../papers/records-2026-12-20/08-equilibrium/source/Records.lean#L6) | — | — |
| [`ThermalRecord.bit_unique`](../papers/records-2026-12-20/08-equilibrium/source/Records.lean#L8) | — | — |
| [`ThermalRecord.bit_line`](../papers/records-2026-12-20/08-equilibrium/source/Records.lean#L19) | — | — |
| [`ThermalRecord.two_steps`](../papers/records-2026-12-20/08-equilibrium/source/Records.lean#L25) | — | — |
| [`ThermalRecord.bit_metric`](../papers/records-2026-12-20/08-equilibrium/source/Records.lean#L34) | — | — |
| [`ThermalRecord.cancel`](../papers/records-2026-12-20/08-equilibrium/source/Records.lean#L37) | — | — |
| [`ThermalRecord.distance`](../papers/records-2026-12-20/08-equilibrium/source/Records.lean#L42) | — | — |
| [`ThermalRecord.curvature`](../papers/records-2026-12-20/08-equilibrium/source/Records.lean#L47) | — | — |
| [`ThermalRecord.lapse`](../papers/records-2026-12-20/08-equilibrium/source/Records.lean#L52) | — | — |

## 08-equilibrium.source.Scale

[Open `papers/records-2026-12-20/08-equilibrium/source/Scale.lean`](../papers/records-2026-12-20/08-equilibrium/source/Scale.lean) · 45 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`ThermalScale.two_radii`](../papers/records-2026-12-20/08-equilibrium/source/Scale.lean#L7) | — | — |
| [`ThermalScale.rest_unique`](../papers/records-2026-12-20/08-equilibrium/source/Scale.lean#L14) | — | — |
| [`ThermalScale.correction`](../papers/records-2026-12-20/08-equilibrium/source/Scale.lean#L21) | — | — |
| [`ThermalScale.quadratic_form`](../papers/records-2026-12-20/08-equilibrium/source/Scale.lean#L27) | — | — |
| [`ThermalScale.undo`](../papers/records-2026-12-20/08-equilibrium/source/Scale.lean#L33) | — | — |

## 09-collisions.source.Boundary

[Open `papers/records-2026-12-20/09-collisions/source/Boundary.lean`](../papers/records-2026-12-20/09-collisions/source/Boundary.lean) · 88 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`WaveBoundary.endpoints`](../papers/records-2026-12-20/09-collisions/source/Boundary.lean#L12) | — | — |
| [`WaveBoundary.interior`](../papers/records-2026-12-20/09-collisions/source/Boundary.lean#L18) | — | — |
| [`WaveBoundary.all_radii`](../papers/records-2026-12-20/09-collisions/source/Boundary.lean#L27) | — | — |
| [`WaveBoundary.shape`](../papers/records-2026-12-20/09-collisions/source/Boundary.lean#L51) | — | — |
| [`WaveBoundary.shifted`](../papers/records-2026-12-20/09-collisions/source/Boundary.lean#L55) | — | — |
| [`WaveBoundary.front`](../papers/records-2026-12-20/09-collisions/source/Boundary.lean#L58) | — | — |
| [`WaveBoundary.velocity`](../papers/records-2026-12-20/09-collisions/source/Boundary.lean#L65) | — | — |
| [`WaveBoundary.two_components`](../papers/records-2026-12-20/09-collisions/source/Boundary.lean#L70) | On the selected line a rest eigenstate stays an eigenstate. M is the magnitude at rest, z the absolute linear shift, and x the tested radius times the boundary speed. | — |

## 09-collisions.source.Longitudinal

[Open `papers/records-2026-12-20/09-collisions/source/Longitudinal.lean`](../papers/records-2026-12-20/09-collisions/source/Longitudinal.lean) · 135 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Longitudinal.transverse`](../papers/records-2026-12-20/09-collisions/source/Longitudinal.lean#L19) | Component equations for the radial and transverse currents yield the numerator of the derivative of their ratio. | — |
| [`Longitudinal.grazing_second`](../papers/records-2026-12-20/09-collisions/source/Longitudinal.lean#L29) | Write r\_out = r + k h² + o(h²) and p·q = l h² + o(h²) for unit tangential transfer. The hypotheses are the coefficients from energy conservation, the momentum triangle, and the current pairing. The conclusion is the second… | — |
| [`Longitudinal.forced_ode`](../papers/records-2026-12-20/09-collisions/source/Longitudinal.lean#L45) | Multiply the scalar response by m v r. This form also applies when the longitudinal response is small but nonzero. | — |
| [`Longitudinal.defect_sign`](../papers/records-2026-12-20/09-collisions/source/Longitudinal.lean#L53) | — | — |
| [`Longitudinal.vanish`](../papers/records-2026-12-20/09-collisions/source/Longitudinal.lean#L67) | A continuous function on \[0,∞) with u(0)=0 and u u' ≤ 0 on the open ray vanishes there, by monotonicity of its square. | — |
| [`Longitudinal.amplitude`](../papers/records-2026-12-20/09-collisions/source/Longitudinal.lean#L91) | The scalar condition on every positive radius fixes j(r)=r. No derivative bound at zero or division at zero is required. | — |
| [`Longitudinal.shell`](../papers/records-2026-12-20/09-collisions/source/Longitudinal.lean#L106) | Radial integration of H H' = r with a prescribed rest energy. | — |

## 09-collisions.source.Recoil

[Open `papers/records-2026-12-20/09-collisions/source/Recoil.lean`](../papers/records-2026-12-20/09-collisions/source/Recoil.lean) · 54 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Recoil.drift`](../papers/records-2026-12-20/09-collisions/source/Recoil.lean#L9) | — | — |
| [`Recoil.lower`](../papers/records-2026-12-20/09-collisions/source/Recoil.lean#L14) | F is the initial top frequency, G the final top frequency, H the rest value. Here t = Q-r. Use the three-point convexity inequality. | — |
| [`Recoil.price`](../papers/records-2026-12-20/09-collisions/source/Recoil.lean#L22) | Arbitrarily large final momenta with no gain force the price floor. Feed in the secant bound, whose matrix inputs are proved on paper. | — |
| [`Recoil.guarantee`](../papers/records-2026-12-20/09-collisions/source/Recoil.lean#L31) | — | — |
| [`Recoil.centered`](../papers/records-2026-12-20/09-collisions/source/Recoil.lean#L37) | — | — |
| [`Recoil.converse`](../papers/records-2026-12-20/09-collisions/source/Recoil.lean#L45) | — | — |

## 09-collisions.source.Work

[Open `papers/records-2026-12-20/09-collisions/source/Work.lean`](../papers/records-2026-12-20/09-collisions/source/Work.lean) · 75 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Streamed.price`](../papers/records-2026-12-20/09-collisions/source/Work.lean#L12) | The changes in total price are independent of drift for equal total momentum. uP and uQ stand for the pairings in an arbitrary frame. | — |
| [`Streamed.swap`](../papers/records-2026-12-20/09-collisions/source/Work.lean#L15) | — | — |
| [`Streamed.conditional`](../papers/records-2026-12-20/09-collisions/source/Work.lean#L19) | — | — |
| [`Streamed.streamed`](../papers/records-2026-12-20/09-collisions/source/Work.lean#L24) | — | — |
| [`Streamed.equal_price`](../papers/records-2026-12-20/09-collisions/source/Work.lean#L27) | — | — |
| [`Streamed.single_anchor`](../papers/records-2026-12-20/09-collisions/source/Work.lean#L32) | — | — |
| [`Streamed.anchor_error`](../papers/records-2026-12-20/09-collisions/source/Work.lean#L36) | — | — |
| [`Streamed.counter`](../papers/records-2026-12-20/09-collisions/source/Work.lean#L44) | — | — |
| [`Streamed.mismatch`](../papers/records-2026-12-20/09-collisions/source/Work.lean#L48) | — | — |
| [`Streamed.crowd`](../papers/records-2026-12-20/09-collisions/source/Work.lean#L51) | — | — |
| [`Streamed.hidden`](../papers/records-2026-12-20/09-collisions/source/Work.lean#L54) | — | — |

## 10-carriers.source.Crowd

[Open `papers/records-2026-12-20/10-carriers/source/Crowd.lean`](../papers/records-2026-12-20/10-carriers/source/Crowd.lean) · 75 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Crowd.fast_lower`](../papers/records-2026-12-20/10-carriers/source/Crowd.lean#L11) | — | — |
| [`Crowd.daughter_lower`](../papers/records-2026-12-20/10-carriers/source/Crowd.lean#L18) | — | — |
| [`Crowd.blocked`](../papers/records-2026-12-20/10-carriers/source/Crowd.lean#L26) | — | — |
| [`Crowd.released`](../papers/records-2026-12-20/10-carriers/source/Crowd.lean#L33) | — | — |
| [`Crowd.kick`](../papers/records-2026-12-20/10-carriers/source/Crowd.lean#L42) | — | — |
| [`Crowd.recoil`](../papers/records-2026-12-20/10-carriers/source/Crowd.lean#L47) | — | — |
| [`Crowd.many`](../papers/records-2026-12-20/10-carriers/source/Crowd.lean#L54) | — | — |
| [`Crowd.kick_bound`](../papers/records-2026-12-20/10-carriers/source/Crowd.lean#L60) | — | — |

## 10-carriers.source.Memory

[Open `papers/records-2026-12-20/10-carriers/source/Memory.lean`](../papers/records-2026-12-20/10-carriers/source/Memory.lean) · 94 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`FiniteMemory.closed`](../papers/records-2026-12-20/10-carriers/source/Memory.lean#L27) | — | — |
| [`FiniteMemory.changing`](../papers/records-2026-12-20/10-carriers/source/Memory.lean#L34) | — | — |
| [`FiniteMemory.repeat_closed`](../papers/records-2026-12-20/10-carriers/source/Memory.lean#L39) | — | — |
| [`FiniteMemory.output`](../papers/records-2026-12-20/10-carriers/source/Memory.lean#L53) | — | — |
| [`FiniteMemory.reset`](../papers/records-2026-12-20/10-carriers/source/Memory.lean#L57) | — | — |
| [`FiniteMemory.tagged`](../papers/records-2026-12-20/10-carriers/source/Memory.lean#L62) | — | — |
| [`FiniteMemory.budget`](../papers/records-2026-12-20/10-carriers/source/Memory.lean#L65) | — | — |
| [`FiniteMemory.positive_neutral`](../papers/records-2026-12-20/10-carriers/source/Memory.lean#L68) | — | — |
| [`FiniteMemory.positive_pair`](../papers/records-2026-12-20/10-carriers/source/Memory.lean#L76) | — | — |

## 10-carriers.source.Prices

[Open `papers/records-2026-12-20/10-carriers/source/Prices.lean`](../papers/records-2026-12-20/10-carriers/source/Prices.lean) · 78 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Prices.pair`](../papers/records-2026-12-20/10-carriers/source/Prices.lean#L11) | — | — |
| [`Prices.bracket`](../papers/records-2026-12-20/10-carriers/source/Prices.lean#L14) | — | — |
| [`Prices.cap`](../papers/records-2026-12-20/10-carriers/source/Prices.lean#L21) | — | — |
| [`Prices.ends`](../papers/records-2026-12-20/10-carriers/source/Prices.lean#L33) | — | — |
| [`Prices.rigidity`](../papers/records-2026-12-20/10-carriers/source/Prices.lean#L40) | — | — |
| [`Prices.offsets`](../papers/records-2026-12-20/10-carriers/source/Prices.lean#L63) | — | — |
| [`Prices.uncalibrated`](../papers/records-2026-12-20/10-carriers/source/Prices.lean#L66) | — | — |

## 10-carriers.source.Sharing

[Open `papers/records-2026-12-20/10-carriers/source/Sharing.lean`](../papers/records-2026-12-20/10-carriers/source/Sharing.lean) · 56 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Sharing.make_shell`](../papers/records-2026-12-20/10-carriers/source/Sharing.lean#L12) | The continuous cost of the opposite deflections is zero at zero. A lower curvature bound and a big enough group provide a root. | — |
| [`Sharing.share`](../papers/records-2026-12-20/10-carriers/source/Sharing.lean#L29) | Quantitative form. Here n is the size of an even group. | — |
| [`Sharing.any_even`](../papers/records-2026-12-20/10-carriers/source/Sharing.lean#L44) | — | — |
| [`Sharing.tangent`](../papers/records-2026-12-20/10-carriers/source/Sharing.lean#L48) | — | — |

## 11-signal.source.Aperture

[Open `papers/records-2026-12-20/11-signal/source/Aperture.lean`](../papers/records-2026-12-20/11-signal/source/Aperture.lean) · 44 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Aperture.trace`](../papers/records-2026-12-20/11-signal/source/Aperture.lean#L11) | Momentum Hessian trace in three dimensions. | — |
| [`Aperture.combine`](../papers/records-2026-12-20/11-signal/source/Aperture.lean#L17) | Combine three directional Robertson bounds without sqrt. | — |
| [`Aperture.radius`](../papers/records-2026-12-20/11-signal/source/Aperture.lean#L23) | — | — |
| [`Aperture.tail`](../papers/records-2026-12-20/11-signal/source/Aperture.lean#L28) | — | — |
| [`Aperture.disk`](../papers/records-2026-12-20/11-signal/source/Aperture.lean#L34) | — | — |

## 11-signal.source.Echo

[Open `papers/records-2026-12-20/11-signal/source/Echo.lean`](../papers/records-2026-12-20/11-signal/source/Echo.lean) · 79 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Echo.outward`](../papers/records-2026-12-20/11-signal/source/Echo.lean#L12) | a,b are the two closing speeds for the protected record and c,d the two closing speeds for the fastest pulse. | — |
| [`Echo.ratio`](../papers/records-2026-12-20/11-signal/source/Echo.lean#L17) | — | — |
| [`Echo.factor`](../papers/records-2026-12-20/11-signal/source/Echo.lean#L25) | — | — |
| [`Echo.unit`](../papers/records-2026-12-20/11-signal/source/Echo.lean#L29) | — | — |
| [`Echo.equal_race`](../papers/records-2026-12-20/11-signal/source/Echo.lean#L45) | — | — |
| [`Echo.certificate`](../papers/records-2026-12-20/11-signal/source/Echo.lean#L52) | — | — |
| [`Echo.recover`](../papers/records-2026-12-20/11-signal/source/Echo.lean#L58) | — | — |
| [`Echo.pure_check`](../papers/records-2026-12-20/11-signal/source/Echo.lean#L63) | — | — |
| [`Echo.trial`](../papers/records-2026-12-20/11-signal/source/Echo.lean#L66) | — | — |

## 11-signal.source.Hybrid

[Open `papers/records-2026-12-20/11-signal/source/Hybrid.lean`](../papers/records-2026-12-20/11-signal/source/Hybrid.lean) · 89 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`HybridWave.bounds`](../papers/records-2026-12-20/11-signal/source/Hybrid.lean#L16) | — | — |
| [`HybridWave.mass_floor`](../papers/records-2026-12-20/11-signal/source/Hybrid.lean#L25) | — | — |
| [`HybridWave.moving_price`](../papers/records-2026-12-20/11-signal/source/Hybrid.lean#L33) | — | — |
| [`HybridWave.curvature`](../papers/records-2026-12-20/11-signal/source/Hybrid.lean#L41) | — | — |
| [`HybridWave.upper_speed`](../papers/records-2026-12-20/11-signal/source/Hybrid.lean#L56) | — | — |
| [`HybridWave.pair_surplus`](../papers/records-2026-12-20/11-signal/source/Hybrid.lean#L68) | — | — |

## 11-signal.source.Ladder

[Open `papers/records-2026-12-20/11-signal/source/Ladder.lean`](../papers/records-2026-12-20/11-signal/source/Ladder.lean) · 146 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`EchoLadder.positive`](../papers/records-2026-12-20/11-signal/source/Ladder.lean#L18) | — | — |
| [`EchoLadder.order`](../papers/records-2026-12-20/11-signal/source/Ladder.lean#L21) | — | — |
| [`EchoLadder.echo`](../papers/records-2026-12-20/11-signal/source/Ladder.lean#L33) | Cancellation of constant clock-rate factors. | — |
| [`EchoLadder.tick_factor`](../papers/records-2026-12-20/11-signal/source/Ladder.lean#L42) | — | — |
| [`EchoLadder.tick_test`](../papers/records-2026-12-20/11-signal/source/Ladder.lean#L47) | Returning N+1 or more ticks after an interval of N gives a fixed gain. | — |
| [`EchoLadder.telescope`](../papers/records-2026-12-20/11-signal/source/Ladder.lean#L52) | Product rule for variable measured echo factors on a finite chain. | — |
| [`EchoLadder.ceiling`](../papers/records-2026-12-20/11-signal/source/Ladder.lean#L66) | — | — |
| [`EchoLadder.growth`](../papers/records-2026-12-20/11-signal/source/Ladder.lean#L74) | The common multiplier can itself be a block of several handoffs. | — |
| [`EchoLadder.reach`](../papers/records-2026-12-20/11-signal/source/Ladder.lean#L90) | For every target below c, a finite length suffices. The witnesses for different lengths need not extend one another. | — |
| [`EchoLadder.close_front`](../papers/records-2026-12-20/11-signal/source/Ladder.lean#L110) | If a bounds all admitted endpoints and does not exceed c, repeatable finite chains force equality of the two fronts. | — |
| [`EchoLadder.cap_example`](../papers/records-2026-12-20/11-signal/source/Ladder.lean#L122) | — | — |
| [`EchoLadder.fourth_exceeds`](../papers/records-2026-12-20/11-signal/source/Ladder.lean#L126) | — | — |

## 12-repeatability.source.Probe

[Open `papers/records-2026-12-20/12-repeatability/source/Probe.lean`](../papers/records-2026-12-20/12-repeatability/source/Probe.lean) · 60 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Probe.residue_bound`](../papers/records-2026-12-20/12-repeatability/source/Probe.lean#L11) | — | — |
| [`Probe.quarter`](../papers/records-2026-12-20/12-repeatability/source/Probe.lean#L17) | — | — |
| [`Probe.kernel_bound`](../papers/records-2026-12-20/12-repeatability/source/Probe.lean#L20) | — | — |
| [`Probe.resolvent_bound`](../papers/records-2026-12-20/12-repeatability/source/Probe.lean#L25) | — | — |
| [`Probe.weighted_window`](../papers/records-2026-12-20/12-repeatability/source/Probe.lean#L31) | — | — |
| [`Probe.scaled`](../papers/records-2026-12-20/12-repeatability/source/Probe.lean#L41) | — | — |
| [`Probe.finite_test`](../papers/records-2026-12-20/12-repeatability/source/Probe.lean#L45) | — | — |

## 12-repeatability.source.Return

[Open `papers/records-2026-12-20/12-repeatability/source/Return.lean`](../papers/records-2026-12-20/12-repeatability/source/Return.lean) · 100 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Return.triangular`](../papers/records-2026-12-20/12-repeatability/source/Return.lean#L13) | — | — |
| [`Return.support_bound`](../papers/records-2026-12-20/12-repeatability/source/Return.lean#L35) | — | — |
| [`Return.last_run`](../papers/records-2026-12-20/12-repeatability/source/Return.lean#L53) | — | — |
| [`Return.repeatable`](../papers/records-2026-12-20/12-repeatability/source/Return.lean#L62) | — | — |
| [`Return.same_limit`](../papers/records-2026-12-20/12-repeatability/source/Return.lean#L76) | End-to-end implication, using the earlier finite echo theorem. | — |

## 12-repeatability.source.Single

[Open `papers/records-2026-12-20/12-repeatability/source/Single.lean`](../papers/records-2026-12-20/12-repeatability/source/Single.lean) · 127 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`OneSource.exact_split`](../papers/records-2026-12-20/12-repeatability/source/Single.lean#L16) | The initial energy is E. Along an admissible path r gives the energy retained by the parent branch and d gives the two daughters' total cost. | — |
| [`OneSource.no_excess`](../papers/records-2026-12-20/12-repeatability/source/Single.lean#L25) | No exact event on this path precludes a strictly positive endpoint surplus. | — |
| [`OneSource.increment_limit`](../papers/records-2026-12-20/12-repeatability/source/Single.lean#L34) | A direct route if the increment limit is already available. The absence of a split is only required at arbitrarily large P. | — |
| [`OneSource.secant`](../papers/records-2026-12-20/12-repeatability/source/Single.lean#L44) | A convex recoil profile evaluated at t = 0, 1, T. | — |
| [`OneSource.support_bound`](../papers/records-2026-12-20/12-repeatability/source/Single.lean#L55) | For f(t)=F(Pn-tk), a=h(n), b=h(n-εk), the two support error bounds and no endpoint surplus suffice for a finite-P estimate. | — |
| [`OneSource.endpoint_limit`](../papers/records-2026-12-20/12-repeatability/source/Single.lean#L68) | Endpoint inequalities alone suffice, even when a threshold equality is allowed. Here h(ε) denotes h\_W(n-εk) and v is the projected derivative v·k. No increment limit for F is assumed. | — |
| [`OneSource.front_pair`](../papers/records-2026-12-20/12-repeatability/source/Single.lean#L91) | The secant proof needs no separate limit assumption about F. Here h(ε) denotes h\_W(n-εk), and v is the projected derivative v·k. The admissible path r may differ from the straight recoil profile f in the interior, as long as… | — |
| [`OneSource.finite_slope_gap`](../papers/records-2026-12-20/12-repeatability/source/Single.lean#L109) | Collinear finite test. The half-momentum moving daughter costs at most bP/2+M, the stationary partner at most M. Reverse orientation for an antiparticle test, with a and b denoting the reversed slopes. | — |

## 12-repeatability.source.Threshold

[Open `papers/records-2026-12-20/12-repeatability/source/Threshold.lean`](../papers/records-2026-12-20/12-repeatability/source/Threshold.lean) · 62 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Threshold.finite_grid`](../papers/records-2026-12-20/12-repeatability/source/Threshold.lean#L12) | Under a speed cap a complete set of intermediate possible ceilings gives one state per distinct feasibility pattern. | — |
| [`Threshold.all_bands`](../papers/records-2026-12-20/12-repeatability/source/Threshold.lean#L25) | A hypothetical cap allows choosing one sender between each pair of thresholds, with 1 as the test that succeeds for every chosen sender. The cut may have a different state for each available ceiling. | — |
| [`Threshold.cost`](../papers/records-2026-12-20/12-repeatability/source/Threshold.lean#L47) | — | — |

## 12-repeatability.source.Tilts

[Open `papers/records-2026-12-20/12-repeatability/source/Tilts.lean`](../papers/records-2026-12-20/12-repeatability/source/Tilts.lean) · 157 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Tilts.normalization`](../papers/records-2026-12-20/12-repeatability/source/Tilts.lean#L32) | Rest-subtracted unit-velocity contrast times the inverse Lorentz factor squared. | — |
| [`Tilts.timelike`](../papers/records-2026-12-20/12-repeatability/source/Tilts.lean#L38) | — | — |
| [`Tilts.readings`](../papers/records-2026-12-20/12-repeatability/source/Tilts.lean#L45) | The six axial and three bisector readings include the same rest reading. | — |
| [`Tilts.inversion`](../papers/records-2026-12-20/12-repeatability/source/Tilts.lean#L59) | — | — |
| [`Tilts.axis_zero`](../papers/records-2026-12-20/12-repeatability/source/Tilts.lean#L65) | — | — |
| [`Tilts.nine_force_metric`](../papers/records-2026-12-20/12-repeatability/source/Tilts.lean#L85) | — | — |
| [`Tilts.nine_iff`](../papers/records-2026-12-20/12-repeatability/source/Tilts.lean#L100) | The unknown coefficient of g is -H.tt. | — |
| [`Tilts.axial_errors`](../papers/records-2026-12-20/12-repeatability/source/Tilts.lean#L119) | Error bounds for the two axial coefficients, given unnormalized differences. | — |
| [`Tilts.mixed_error`](../papers/records-2026-12-20/12-repeatability/source/Tilts.lean#L128) | — | — |
| [`Tilts.missing_xy`](../papers/records-2026-12-20/12-repeatability/source/Tilts.lean#L138) | Omitting the xy bisector leaves an undetectable shear. | — |

## 13-seven.source.Coast

[Open `papers/records-2026-12-20/13-seven/source/Coast.lean`](../papers/records-2026-12-20/13-seven/source/Coast.lean) · 382 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Coast.current`](../papers/records-2026-12-20/13-seven/source/Coast.lean#L21) | The current is half the anticommutator. | — |
| [`Coast.intercept`](../papers/records-2026-12-20/13-seven/source/Coast.lean#L28) | Recover the commutator with the intercept from the three slopes. Here x,y,z already include their momentum factors. | — |
| [`Coast.edge`](../papers/records-2026-12-20/13-seven/source/Coast.lean#L45) | The mixed term is central if the squares at two vertices and their sum are central. The sum is twice the operator at their midpoint. | — |
| [`Coast.swap`](../papers/records-2026-12-20/13-seven/source/Coast.lean#L54) | — | — |
| [`Coast.own`](../papers/records-2026-12-20/13-seven/source/Coast.lean#L57) | — | — |
| [`Coast.across`](../papers/records-2026-12-20/13-seven/source/Coast.lean#L64) | — | — |
| [`Coast.diagonal`](../papers/records-2026-12-20/13-seven/source/Coast.lean#L74) | The missing diagonal commutes with each vertex of the cycle. This supplies the other diagonal as well, by relabelling. | — |
| [`Coast.eight_samples`](../papers/records-2026-12-20/13-seven/source/Coast.lean#L86) | Four vertices and the four successive edge midpoints suffice. | — |
| [`Coast.face`](../papers/records-2026-12-20/13-seven/source/Coast.lean#L102) | Four corners of a face determine its mixed term. | — |
| [`Coast.slope_square`](../papers/records-2026-12-20/13-seven/source/Coast.lean#L116) | A slope square commutes with the intercept and the other slopes. | — |
| [`Coast.central_plus`](../papers/records-2026-12-20/13-seven/source/Coast.lean#L135) | — | — |
| [`Coast.add_square`](../papers/records-2026-12-20/13-seven/source/Coast.lean#L143) | — | — |
| [`Coast.add_anti`](../papers/records-2026-12-20/13-seven/source/Coast.lean#L148) | — | — |
| [`Coast.scale`](../papers/records-2026-12-20/13-seven/source/Coast.lean#L158) | — | — |
| [`Coast.scale_square`](../papers/records-2026-12-20/13-seven/source/Coast.lean#L164) | — | — |
| [`Coast.scale_anti`](../papers/records-2026-12-20/13-seven/source/Coast.lean#L169) | — | — |
| [`Coast.seven_samples`](../papers/records-2026-12-20/13-seven/source/Coast.lean#L177) | The seven points 0, eᵢ, eᵢ+eⱼ suffice in each irreducible block. The slopes may absorb any nonzero measurement spacing. | — |
| [`Coast.shift`](../papers/records-2026-12-20/13-seven/source/Coast.lean#L200) | — | — |
| [`Coast.unique_shift`](../papers/records-2026-12-20/13-seven/source/Coast.lean#L208) | A noncommuting channel fixes the scalar shift at that momentum. | — |
| [`Coast.global_shift`](../papers/records-2026-12-20/13-seven/source/Coast.lean#L223) | A nonzero channel at one point pins the difference of two fitted affine calibrations everywhere. e0 and e1 are their differences at the active point and an arbitrary point, respectively. The third test is the midpoint equation… | — |
| [`Coast.axis`](../papers/records-2026-12-20/13-seven/source/Coast.lean#L259) | — | — |
| [`Coast.mixed`](../papers/records-2026-12-20/13-seven/source/Coast.lean#L266) | — | — |
| [`Coast.coefficients`](../papers/records-2026-12-20/13-seven/source/Coast.lean#L273) | Exact recovery at η=0, with finite error bounds for all coefficients. | — |
| [`Coast.with_weight`](../papers/records-2026-12-20/13-seven/source/Coast.lean#L285) | — | — |
| [`Coast.error`](../papers/records-2026-12-20/13-seven/source/Coast.lean#L291) | — | — |
| [`Coast.ten_samples`](../papers/records-2026-12-20/13-seven/source/Coast.lean#L308) | — | — |
| [`Coast.chord`](../papers/records-2026-12-20/13-seven/source/Coast.lean#L321) | Each frequency separation d is the absolute energy difference. j is the modulus of one current entry. | — |
| [`Coast.echo_bound`](../papers/records-2026-12-20/13-seven/source/Coast.lean#L335) | Sum over internal matrix entries and the three current components. | — |
| [`Coast.conditioned`](../papers/records-2026-12-20/13-seven/source/Coast.lean#L344) | Given the conditioning and norm estimates, the scalar residual is bounded by π ε L/(tρ), with L bounding √(1+\|p\|²). | — |

## 13-seven.source.Flux

[Open `papers/records-2026-12-20/13-seven/source/Flux.lean`](../papers/records-2026-12-20/13-seven/source/Flux.lean) · 113 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Flux.reweight`](../papers/records-2026-12-20/13-seven/source/Flux.lean#L17) | — | — |
| [`Flux.two_cuts`](../papers/records-2026-12-20/13-seven/source/Flux.lean#L22) | Each comparison leaves one invisible component, but the same difference cannot point along two independent normals. | — |
| [`Flux.signed_swap`](../papers/records-2026-12-20/13-seven/source/Flux.lean#L29) | Recombine positive and negative readings to test a signed relation. | — |
| [`Flux.extend`](../papers/records-2026-12-20/13-seven/source/Flux.lean#L44) | A fixed map that fits four anchors must fit any replacement of them. | — |
| [`Flux.rest`](../papers/records-2026-12-20/13-seven/source/Flux.lean#L54) | — | — |
| [`Flux.curl`](../papers/records-2026-12-20/13-seven/source/Flux.lean#L57) | — | — |
| [`Flux.no_tilt`](../papers/records-2026-12-20/13-seven/source/Flux.lean#L65) | — | — |
| [`Flux.integrate`](../papers/records-2026-12-20/13-seven/source/Flux.lean#L78) | E along a radial segment is differentiable. Once a E v = D p is known, the displayed first-order identity integrates exactly. | — |
| [`Flux.phase_test`](../papers/records-2026-12-20/13-seven/source/Flux.lean#L95) | — | — |
| [`Flux.remaining_scalar`](../papers/records-2026-12-20/13-seven/source/Flux.lean#L98) | — | — |

## 13-seven.source.Streams

[Open `papers/records-2026-12-20/13-seven/source/Streams.lean`](../papers/records-2026-12-20/13-seven/source/Streams.lean) · 300 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Streams.common_value`](../papers/records-2026-12-20/13-seven/source/Streams.lean#L22) | For a symmetric jump, two nonorthogonal normal eigenvectors agree in price. | — |
| [`Streams.three_normals`](../papers/records-2026-12-20/13-seven/source/Streams.lean#L32) | The spanning hypothesis gives the coordinates in a transverse vector e with l(e)=1 and three independent normals in ker l. It also works if the restricted metric is degenerate. | — |
| [`Streams.projected_jump`](../papers/records-2026-12-20/13-seven/source/Streams.lean#L63) | — | — |
| [`Streams.independent`](../papers/records-2026-12-20/13-seven/source/Streams.lean#L72) | Choose h spacelike and orthogonal to both beams. Choose x where they differ. | — |
| [`Streams.rectangle`](../papers/records-2026-12-20/13-seven/source/Streams.lean#L92) | A rectangular change lies on both ray lines and must therefore vanish. | — |
| [`Streams.marginal`](../papers/records-2026-12-20/13-seven/source/Streams.lean#L110) | Index each direction once, at its prescribed weight. The response to adding one direction is independent of all the others. | — |
| [`Streams.finite_beams`](../papers/records-2026-12-20/13-seven/source/Streams.lean#L126) | — | — |
| [`Streams.stress_law`](../papers/records-2026-12-20/13-seven/source/Streams.lean#L137) | Once isolated ray weights have a common price k, the geometric class depends only on the summed projected stress and the empty offset. | — |
| [`Streams.pair_flux`](../papers/records-2026-12-20/13-seven/source/Streams.lean#L155) | — | — |
| [`Streams.scattering`](../papers/records-2026-12-20/13-seven/source/Streams.lean#L164) | Rotate a fraction of the oppositely directed transverse momenta from the y axis to the z axis. The energy component of g(e1,.) is zero. | — |
| [`Streams.copies`](../papers/records-2026-12-20/13-seven/source/Streams.lean#L170) | — | — |
| [`Streams.linear_weights`](../papers/records-2026-12-20/13-seven/source/Streams.lean#L184) | An additive single-stream function bounded on the unit interval is linear on positive weights. No extrapolation to negative energy is needed. | — |
| [`Streams.scatter_linear`](../papers/records-2026-12-20/13-seven/source/Streams.lean#L214) | — | — |
| [`Streams.spectator`](../papers/records-2026-12-20/13-seven/source/Streams.lean#L225) | A spectator travels along one incoming direction. The other incident beam and the two outgoing beams have the same individual response p. The two readings q and t are for spectator plus beam, and spectator alone. | — |
| [`Streams.spectator_linear`](../papers/records-2026-12-20/13-seven/source/Streams.lean#L230) | — | — |
| [`Streams.beam_labels`](../papers/records-2026-12-20/13-seven/source/Streams.lean#L240) | Each packet in a single direction may have a different species label. This list may include repeated labels. | — |
| [`Streams.carry_price`](../papers/records-2026-12-20/13-seven/source/Streams.lean#L251) | Covariance rescales both the density and the response by the same positive factor. A linear law on one ray then fixes another. | — |
| [`Streams.exchange_flux`](../papers/records-2026-12-20/13-seven/source/Streams.lean#L260) | Two streams swap transverse momenta. Each stream is conserved in total particle number. A nonzero exchanged flux is enough. | — |
| [`Streams.one_transfer`](../papers/records-2026-12-20/13-seven/source/Streams.lean#L265) | — | — |
| [`Streams.species`](../papers/records-2026-12-20/13-seven/source/Streams.lean#L271) | Equality propagates along a path of allowed collisions. | — |
