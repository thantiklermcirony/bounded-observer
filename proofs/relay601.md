# R575–R601 · What the reader changes

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../papers/reader-2027-01-03/)

The studies ask which properties an observer can infer from a record and how the reader changes the system being measured. Lean checks particular implications under the hypotheses in each source. The studies give separate arguments for the physical models, error budgets and numerical experiments.

## Guides and checks

[Research edition](../papers/reader-2027-01-03/README.md) · [Study index](../registry/studies-R601.json) · [Earlier studies](relay574.md)

**27 studies · 104 Lean files · 693 public theorems and lemmas**

Each study links to its assumptions and replay. Select a module for the statement previews, then a declaration for its full hypotheses. The two supplements count under their own study. A module name in parentheses distinguishes a reused name in a separate Lean environment.

| Study | Question | Replay | Modules and supplements | Public results |
| --- | --- | --- | --- | ---: |
| R575 | [How much memory is hidden in five ticks?](../papers/reader-2027-01-03/Draft-R575/README.md) | [R575](../papers/reader-2027-01-03/R575-replay.txt) | [Three](#draft-r575three) | 5 |
| R576 | [What survives a change of direction?](../papers/reader-2027-01-03/Draft-R576/README.md) | [R576](../papers/reader-2027-01-03/R576-replay.txt) | [Clock](#draft-r576clock) · [CutPort](#draft-r576cutport) · [Direction](#draft-r576direction) · [Echo](#draft-r576echo) · [RestStep](#draft-r576reststep) | 43 |
| R577 | [How to find what ordinary observations miss](../papers/reader-2027-01-03/Draft-R577/README.md) | [R577](../papers/reader-2027-01-03/R577-replay.txt) | [FilterPath](#draft-r577filterpath) · [Sign](#draft-r577sign) | 12 |
| R578 | [Can clocks choose a common geometry?](../papers/reader-2027-01-03/Draft-R578/README.md) | [R578](../papers/reader-2027-01-03/R578-replay.txt) · [Exchange](../papers/reader-2027-01-03/R578-exchange-replay.txt) | [Dual](#draft-r578dual) · [Mass](#draft-r578mass) · [Rates](#draft-r578rates) · [Transfer (supplement)](#r578-exchangetransfer) | 15 |
| R579 | [Can the observer tell a response from a memory?](../papers/reader-2027-01-03/Draft-R579/README.md) | [R579](../papers/reader-2027-01-03/R579-replay.txt) | [Contact](#draft-r579contact) · [EdgeBudget](#draft-r579edgebudget) · [Edges](#draft-r579edges) · [Fresh](#draft-r579fresh) · [Memory](#draft-r579memory) · [Moving](#draft-r579moving) · [PairCounts](#draft-r579paircounts) · [Recoil](#draft-r579recoil) | 49 |
| R580 | [When does communication require a common speed?](../papers/reader-2027-01-03/Draft-R580/README.md) | [R580](../papers/reader-2027-01-03/R580-replay.txt) | [Ceilings](#draft-r580ceilings) · [Labels](#draft-r580labels) · [Orbit](#draft-r580orbit) · [Port](#draft-r580port) · [Return](#draft-r580return) · [Witness](#draft-r580witness) | 26 |
| R581 | [Which records can settle the question?](../papers/reader-2027-01-03/Draft-R581/README.md) | [R581](../papers/reader-2027-01-03/R581-replay.txt) | [Balance](#draft-r581balance) · [Fold](#draft-r581fold) | 12 |
| R582 | [How fast can a passive world carry a message?](../papers/reader-2027-01-03/Draft-R582/README.md) | [R582](../papers/reader-2027-01-03/R582-replay.txt) | [Bandwidth](#draft-r582bandwidth) · [Common](#draft-r582common) · [Weights](#draft-r582weights) | 15 |
| R583 | [What can a record identify?](../papers/reader-2027-01-03/Draft-R583/README.md) | [R583](../papers/reader-2027-01-03/R583-replay.txt) | [Activation](#draft-r583activation) · [Contact](#draft-r583contact) · [Cycle](#draft-r583cycle) · [Omission](#draft-r583omission) · [Reload](#draft-r583reload) · [Selection](#draft-r583selection) | 29 |
| R584 | [What can survival tell us about the physics inside a device?](../papers/reader-2027-01-03/Draft-R584/README.md) | [R584](../papers/reader-2027-01-03/R584-replay.txt) | [Audit](#draft-r584audit) · [Common](#draft-r584common) · [Embedding](#draft-r584embedding) · [Network](#draft-r584network) · [Record](#draft-r584record) · [Waiting](#draft-r584waiting) | 38 |
| R585 | [How much can a local observer infer about a whole system?](../papers/reader-2027-01-03/Draft-R585/README.md) | [R585](../papers/reader-2027-01-03/R585-replay.txt) | [Balance](#draft-r585balance) · [Contact](#draft-r585contact) · [Horizon](#draft-r585horizon) · [Switches](#draft-r585switches) · [Visits](#draft-r585visits) | 28 |
| R586 | [From measured switches to a law and a distance](../papers/reader-2027-01-03/Draft-R586/README.md) | [R586](../papers/reader-2027-01-03/R586-replay.txt) | [RecordLaw](#draft-r586recordlaw) · [Steps](#draft-r586steps) · [Three](#draft-r586three) | 20 |
| R587 | [What observers can agree on](../papers/reader-2027-01-03/Draft-R587/README.md) | [R587](../papers/reader-2027-01-03/R587-replay.txt) | [Common](#draft-r587common) · [Signal](#draft-r587signal) | 17 |
| R588 | [From comparisons to a law of motion](../papers/reader-2027-01-03/Draft-R588/README.md) | [R588](../papers/reader-2027-01-03/R588-replay.txt) | [Perfect](#draft-r588perfect) · [Radius](#draft-r588radius) · [Readers](#draft-r588readers) | 18 |
| R589 | [Readers inside the law they measure](../papers/reader-2027-01-03/Draft-R589/README.md) | [R589](../papers/reader-2027-01-03/R589-replay.txt) | [Echo](#draft-r589echo) · [Pointer](#draft-r589pointer) · [Reversal](#draft-r589reversal) · [Witness](#draft-r589witness) | 25 |
| R590 | [What can a moving observer settle?](../papers/reader-2027-01-03/Draft-R590/README.md) | [R590](../papers/reader-2027-01-03/R590-replay.txt) | [Angles](#draft-r590angles) · [Compare](#draft-r590compare) · [Grid](#draft-r590grid) | 19 |
| R591 | [What a wave requires of gravity](../papers/reader-2027-01-03/Draft-R591/README.md) | [R591](../papers/reader-2027-01-03/R591-replay.txt) | [Freedom](#draft-r591freedom) · [Relative](#draft-r591relative) | 14 |
| R592 | [Which local changes would select the Einstein equation?](../papers/reader-2027-01-03/Draft-R592/README.md) | [R592](../papers/reader-2027-01-03/R592-replay.txt) | [Front](#draft-r592front) · [Patch](#draft-r592patch) | 13 |
| R593 | [What a probe can reveal by changing its world](../papers/reader-2027-01-03/Draft-R593/README.md) | [R593](../papers/reader-2027-01-03/R593-replay.txt) | [Angular](#draft-r593angular) · [Bands](#draft-r593bands) · [Records](#draft-r593records) | 20 |
| R594 | [What can gravity tell an observer about moving matter?](../papers/reader-2027-01-03/Draft-R594/README.md) | [R594](../papers/reader-2027-01-03/R594-replay.txt) | [Alternatives](#draft-r594alternatives) · [Kernel](#draft-r594kernel) · [Marks](#draft-r594marks) · [Species](#draft-r594species) | 33 |
| R595 | [When the reader gravitates](../papers/reader-2027-01-03/Draft-R595/README.md) | [R595](../papers/reader-2027-01-03/R595-replay.txt) | [Intervals](#draft-r595intervals) · [Matter](#draft-r595matter) · [Spectral](#draft-r595spectral) | 25 |
| R596 | [The message that tells you how to read](../papers/reader-2027-01-03/Draft-R596/README.md) | [R596](../papers/reader-2027-01-03/R596-replay.txt) | [Cost](#draft-r596cost) · [Readout](#draft-r596readout) · [Side](#draft-r596side) · [Volume](#draft-r596volume) | 29 |
| R597 | [A spatial record and its limits](../papers/reader-2027-01-03/Draft-R597/README.md) | [R597](../papers/reader-2027-01-03/R597-replay.txt) | [FilterFive](#draft-r597filterfive) · [Optics](#draft-r597optics) · [Period](#draft-r597period) · [WaveBounds](#draft-r597wavebounds) | 32 |
| R598 | [What the material can learn about its observer](../papers/reader-2027-01-03/Draft-R598/README.md) | [R598](../papers/reader-2027-01-03/R598-replay.txt) | [Charge](#draft-r598charge) · [Dicke](#draft-r598dicke) · [Limit](#draft-r598limit) · [Nine](#draft-r598nine) · [ReaderStrain](#draft-r598readerstrain) | 35 |
| R599 | [Which wavelengths can the observer afford?](../papers/reader-2027-01-03/Draft-R599/README.md) | [R599](../papers/reader-2027-01-03/R599-replay.txt) | [Carrier](#draft-r599carrier) · [Control](#draft-r599control) · [Mix](#draft-r599mix) · [Prefix](#draft-r599prefix) | 39 |
| R600 | [A record in three dimensions](../papers/reader-2027-01-03/Draft-R600/README.md) | [R600](../papers/reader-2027-01-03/R600-replay.txt) | [Discrete](#draft-r600discrete) · [Ratio](#draft-r600ratio) · [Slice](#draft-r600slice) · [Transport](#draft-r600transport) · [Transverse](#draft-r600transverse) · [Rows (supplement)](#r600-readerrows) | 46 |
| R601 | [Three comparisons and a seventh possibility](../papers/reader-2027-01-03/Draft-R601/README.md) | [R601](../papers/reader-2027-01-03/R601-replay.txt) | [Decision](#draft-r601decision) · [Launch](#draft-r601launch) · [Parity](#draft-r601parity) · [Signs](#draft-r601signs) | 36 |

**Read the scope of each result.** The [direction count](../papers/reader-2027-01-03/Draft-R576/Direction.md) requires the stated sector hypotheses. The [pressure test](../papers/reader-2027-01-03/Draft-R592/Pressure.md) uses specified changes in a gravitational model. The [finite-wave decision](../papers/reader-2027-01-03/Draft-R601/Decision.md) depends on calibrated responses or explicit bounds on the unknown terms. The formal statements support parts of those arguments. The physical assumptions and experimental errors need independent checks.

The directory builder checks the source files and saved reports against each study manifest. It compares theorem and lemma names with the axiom requests and checks each report in order. Replaying Lean itself is a separate step. Select the replay for the saved results.

| Module | Purpose | Named results |
| --- | --- | ---: |
| [Draft-R575.Three](#draft-r575three) | Polynomial constraint on a three-state return model | 5 |
| [Draft-R576.Clock](#draft-r576clock) | How many return detectors test the local clock? | 9 |
| [Draft-R576.CutPort](#draft-r576cutport) | Two cuts of a paired equilibrium experiment | 6 |
| [Draft-R576.Direction](#draft-r576direction) | When does one retained bit select three directions? | 9 |
| [Draft-R576.Echo](#draft-r576echo) | From finite return records to a wave law | 8 |
| [Draft-R576.RestStep](#draft-r576reststep) | Commuting records and recurrence at every tick | 11 |
| [Draft-R577.FilterPath](#draft-r577filterpath) | Stability of a three-step path | 5 |
| [Draft-R577.Sign](#draft-r577sign) | A pulse that would reveal a fourth direction | 7 |
| [Draft-R578.Dual](#draft-r578dual) | Two complementary clock readings suffice | 2 |
| [Draft-R578.Mass](#draft-r578mass) | Anticommutation, dispersion and a fourth pulse | 4 |
| [Draft-R578.Rates](#draft-r578rates) | A common propagation law from relative clock readings | 5 |
| [Draft-R579.Contact](#draft-r579contact) | How far does one two-state receiver fix the motion of its senders? | 4 |
| [Draft-R579.EdgeBudget](#draft-r579edgebudget) | Finite bounds on repeated energy shifts | 9 |
| [Draft-R579.Edges](#draft-r579edges) | What the fastest parts of a wave remember | 5 |
| [Draft-R579.Fresh](#draft-r579fresh) | Is the instrument answering this question or the previous one? | 5 |
| [Draft-R579.Memory](#draft-r579memory) | One bit of hidden memory per independent setting | 4 |
| [Draft-R579.Moving](#draft-r579moving) | A shared speed geometry from one exchange | 9 |
| [Draft-R579.PairCounts](#draft-r579paircounts) | Sharp bounds on disagreements from two marginal counts | 9 |
| [Draft-R579.Recoil](#draft-r579recoil) | Can the fastest carrier radiate an extra record? | 4 |
| [Draft-R580.Ceilings](#draft-r580ceilings) | Minimum edge cost and Gram inequalities | 4 |
| [Draft-R580.Labels](#draft-r580labels) | Three delays can identify the dynamics behind a record | 4 |
| [Draft-R580.Orbit](#draft-r580orbit) | Testing a permanent subspace condition with finitely many iterates | 4 |
| [Draft-R580.Port](#draft-r580port) | Interpolation on a finite grid and two-state matrix identities | 5 |
| [Draft-R580.Return](#draft-r580return) | Memory paths, cycles and order bounds | 4 |
| [Draft-R580.Witness](#draft-r580witness) | Mixtures and repeated trials | 5 |
| [Draft-R581.Balance](#draft-r581balance) | Comparing the clock and the record weight | 5 |
| [Draft-R581.Fold](#draft-r581fold) | Two-step detector bounds and a relative phase | 7 |
| [Draft-R582.Bandwidth](#draft-r582bandwidth) | Gaps, bandwidth and passivity | 5 |
| [Draft-R582.Common](#draft-r582common) | When separate clocks can belong to one world | 6 |
| [Draft-R582.Weights](#draft-r582weights) | Does the preparation actually tell time? | 4 |
| [Draft-R583.Activation](#draft-r583activation) | Energy ordering across sectors | 5 |
| [Draft-R583.Contact](#draft-r583contact) | Can an uncorrelated observer exchange a record and remain completely passive? | 5 |
| [Draft-R583.Cycle](#draft-r583cycle) | Sign of the work in one cycle | 3 |
| [Draft-R583.Omission](#draft-r583omission) | What can remain hidden if every laboratory misses one qubit? | 6 |
| [Draft-R583.Reload](#draft-r583reload) | Tail bounds and the cost of missing mass | 5 |
| [Draft-R583.Selection](#draft-r583selection) | Identifying the generator with a known size limit | 5 |
| [Draft-R584.Audit](#draft-r584audit) | Testing a forecast without assuming that a rare event is impossible | 8 |
| [Draft-R584.Common](#draft-r584common) | What can one law deliver at every site? | 5 |
| [Draft-R584.Embedding](#draft-r584embedding) | Weighted comparisons and cancellations | 6 |
| [Draft-R584.Network](#draft-r584network) | Can every site in one world have the locally best interaction? | 6 |
| [Draft-R584.Record](#draft-r584record) | Separation and overlap of six-symbol records | 5 |
| [Draft-R584.Waiting](#draft-r584waiting) | The first failure is an observable | 8 |
| [Draft-R585.Balance](#draft-r585balance) | When local equilibrium selects the whole clock | 6 |
| [Draft-R585.Contact](#draft-r585contact) | One pointer attains the best signal at the first informative visit | 5 |
| [Draft-R585.Horizon](#draft-r585horizon) | How long can a system hide almost all its available energy? | 5 |
| [Draft-R585.Switches](#draft-r585switches) | Six switches, one temperature, two different answers | 6 |
| [Draft-R585.Visits](#draft-r585visits) | Parity and timing margins | 6 |
| [Draft-R586.RecordLaw](#draft-r586recordlaw) | Projection and the first surviving echo coefficient | 4 |
| [Draft-R586.Steps](#draft-r586steps) | Finite masks, leakage and separation | 9 |
| [Draft-R586.Three](#draft-r586three) | Three readings test whether a free law is actually present | 7 |
| [Draft-R587.Common](#draft-r587common) | Graph distances, phases and counts | 12 |
| [Draft-R587.Signal](#draft-r587signal) | Interrupted propagation and two delays | 5 |
| [Draft-R588.Perfect](#draft-r588perfect) | Two-spin prediction and threshold inequalities | 8 |
| [Draft-R588.Radius](#draft-r588radius) | Counting shells and bounding the range | 5 |
| [Draft-R588.Readers](#draft-r588readers) | Exactly which comparisons are sufficient? | 5 |
| [Draft-R589.Echo](#draft-r589echo) | Can an observer reconstruct an affine clock from arrival order? | 7 |
| [Draft-R589.Pointer](#draft-r589pointer) | Exactly when a one-axis contact can read a direction of motion | 7 |
| [Draft-R589.Reversal](#draft-r589reversal) | Propagation of an identity from a spanning set | 5 |
| [Draft-R589.Witness](#draft-r589witness) | Mixtures and repeated trials | 6 |
| [Draft-R590.Angles](#draft-r590angles) | Angular defect and first variation | 6 |
| [Draft-R590.Compare](#draft-r590compare) | Expansion, extrapolation and recovery of curvature | 6 |
| [Draft-R590.Grid](#draft-r590grid) | A clock that counts the crossings inside its own trip | 7 |
| [Draft-R591.Freedom](#draft-r591freedom) | Dimension bounds under competing tensor ranks | 9 |
| [Draft-R591.Relative](#draft-r591relative) | Recovering a sign with a shared unknown origin | 5 |
| [Draft-R592.Front](#draft-r592front) | How many light fronts would fix the metric response? | 8 |
| [Draft-R592.Patch](#draft-r592patch) | Pressure, tilt and a finite comparison | 5 |
| [Draft-R593.Angular](#draft-r593angular) | Taylor coefficients and angular resolution | 7 |
| [Draft-R593.Bands](#draft-r593bands) | Decoding with prescribed integer intervals | 5 |
| [Draft-R593.Records](#draft-r593records) | Stress inversion, constraints and resolution | 8 |
| [Draft-R594.Alternatives](#draft-r594alternatives) | Equal populations or alternatives in superposition? | 4 |
| [Draft-R594.Kernel](#draft-r594kernel) | Cancellation, transverse polynomials and derivative isolation | 10 |
| [Draft-R594.Marks](#draft-r594marks) | Arrival windows, calibration and transport | 12 |
| [Draft-R594.Species](#draft-r594species) | Mass scaling and regrouping at fixed velocity | 7 |
| [Draft-R595.Intervals](#draft-r595intervals) | Phase intervals, dephasing and variance | 8 |
| [Draft-R595.Matter](#draft-r595matter) | Material energy, pressure, sound speed and conversion | 11 |
| [Draft-R595.Spectral](#draft-r595spectral) | Cosine separation and frequency brackets | 6 |
| [Draft-R596.Cost](#draft-r596cost) | The part no common phase correction can remove | 8 |
| [Draft-R596.Readout](#draft-r596readout) | What one cell cannot learn on its own | 6 |
| [Draft-R596.Side](#draft-r596side) | Conditional phases and coarse measurements | 6 |
| [Draft-R596.Volume](#draft-r596volume) | Constraint, clock and finite comparison | 9 |
| [Draft-R597.FilterFive](#draft-r597filterfive) | Five-site filtering and minimum span | 9 |
| [Draft-R597.Optics](#draft-r597optics) | Optical recovery of energy and pressure | 9 |
| [Draft-R597.Period](#draft-r597period) | Periodicity and the net signal | 6 |
| [Draft-R597.WaveBounds](#draft-r597wavebounds) | Attenuation and the cost of protecting a signal | 8 |
| [Draft-R598.Charge](#draft-r598charge) | Reference loss and pair spread | 3 |
| [Draft-R598.Dicke](#draft-r598dicke) | Transport between charge sectors | 6 |
| [Draft-R598.Limit](#draft-r598limit) | Minimum weights and alias bounds | 4 |
| [Draft-R598.Nine](#draft-r598nine) | A cancelled wave returns, and nine sites can remove it again | 12 |
| [Draft-R598.ReaderStrain](#draft-r598readerstrain) | Strain, placement and compression bounds | 10 |
| [Draft-R599.Carrier](#draft-r599carrier) | Recovering a record in the presence of a repeating carrier | 8 |
| [Draft-R599.Control](#draft-r599control) | The time needed to bring a distributed quantum record home | 9 |
| [Draft-R599.Mix](#draft-r599mix) | Two spatial harmonics expose the total hidden in a dense record | 15 |
| [Draft-R599.Prefix](#draft-r599prefix) | Partial sums and periodic carrier modes | 7 |
| [Draft-R600.Discrete](#draft-r600discrete) | Keeping a phase record in three dimensions | 10 |
| [Draft-R600.Ratio](#draft-r600ratio) | Identify the six gases without an absolute gain | 5 |
| [Draft-R600.Slice](#draft-r600slice) | Spreading a pressure signal across a slice | 11 |
| [Draft-R600.Transport](#draft-r600transport) | Finite-angle correction and amplification | 6 |
| [Draft-R600.Transverse](#draft-r600transverse) | Tilted long waves leave a second copy in the twisted geometry | 11 |
| [Draft-R601.Decision](#draft-r601decision) | A finite room, three transverse waves and an unknown gain | 11 |
| [Draft-R601.Launch](#draft-r601launch) | An exact nonlinear launch for the transverse test | 10 |
| [Draft-R601.Parity](#draft-r601parity) | Which harmonics can a transverse wave write? | 7 |
| [Draft-R601.Signs](#draft-r601signs) | Three comparisons for six histories | 8 |
| [R578-Exchange.Transfer](#r578-exchangetransfer) | Reusing an energy standard in three settings | 4 |
| [R600-reader.Rows](#r600-readerrows) | Sampling identities for a noiseless reader | 3 |

## Draft-R575.Three

[Open `papers/reader-2027-01-03/Draft-R575/Three.lean`](../papers/reader-2027-01-03/Draft-R575/Three.lean) · 98 lines · [Study](../papers/reader-2027-01-03/Draft-R575/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R575/Three-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`MissTest.trace_bound`](../papers/reader-2027-01-03/Draft-R575/Three.lean#L31) | `(A : Op) (h : nonneg A) : 0 ≤ tr A ^ 2 - 3*minor A` | — |
| [`MissTest.recurrence`](../papers/reader-2027-01-03/Draft-R575/Three.lean#L44) | `(A : Op) (u v : Row) (n : ℕ) : seq A u v (n+3) = tr A * seq A u v (n+2) - minor A * seq A u v (n+1) + det A.a A.b A.c * seq A u v n` | — |
| [`MissTest.factor`](../papers/reader-2027-01-03/Draft-R575/Three.lean#L58) | `(p q r : Row) (t b d : ℝ) : let w : Row := ⟨t*r.x-b*q.x+d*p.x,t*r.y-b*q.y+d*p.y,t*r.z-b*q.z+d*p.z⟩ det p q w ^ 2 - 3 * det p q r * det p r w = det p q r ^ 2 * (t^2 - 3*b)` | — |
| [`MissTest.test_nonneg`](../papers/reader-2027-01-03/Draft-R575/Three.lean#L69) | `(A : Op) (u v : Row) (h : nonneg A) : 0 ≤ test (seq A u v)` | — |
| [`MissTest.no_three`](../papers/reader-2027-01-03/Draft-R575/Three.lean#L85) | `(A : Op) (u v : Row) (h : nonneg A) (s0 : seq A u v 0 = 1) (s1 : seq A u v 1 = 3/4) (s2 : seq A u v 2 = 11/16) (s3 : seq A u v 3 = 19/64) (s4 : seq A u v 4 = 27/256) (s5 : seq A u v 5 = 99/1024) : False` | — |

## Draft-R576.Clock

[Open `papers/reader-2027-01-03/Draft-R576/Clock.lean`](../papers/reader-2027-01-03/Draft-R576/Clock.lean) · 156 lines · [Argument](../papers/reader-2027-01-03/Draft-R576/Clock.md) · [Study](../papers/reader-2027-01-03/Draft-R576/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R576/Clock-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`PortClock.symmetric`](../papers/reader-2027-01-03/Draft-R576/Clock.lean#L19) | `(P : ι → ι → ℝ) (π f g : ι → ℝ) (rev : ∀ i j, π i * P i j = π j * P j i) : pair π (lap P f) g = pair π f (lap P g)` | — |
| [`PortClock.potential`](../papers/reader-2027-01-03/Draft-R576/Clock.lean#L38) | `[DecidableEq ι] (P : ι → ι → ℝ) (π φ g τ : ι → ℝ) (o : ι) (hπ : 0 < π o) (rev : ∀ i j, π i * P i j = π j * P j i) (center : ∑ i, π i * φ i = 0) (localEq : g = lap P φ) (hit : ∀ i, lap P τ i = 1 - if i = o then 1 / π o else 0)…` | — |
| [`PortClock.recover`](../papers/reader-2027-01-03/Draft-R576/Clock.lean#L59) | `(P : ι → ι → ℝ) (φ g A : ι → ℝ) (localEq : g = lap P φ) (measured : ∀ i, A i = -2 * φ i) (i : ι) : g i = -lap P A i / 2` | — |
| [`PortClock.coverage`](../papers/reader-2027-01-03/Draft-R576/Clock.lean#L69) | `[DecidableEq ι] (P : ι → ι → ℝ) (π φ g A : ι → ℝ) (time : ι → ι → ℝ) (missing : ι) (hπ : ∀ i, 0 < π i) (rev : ∀ i j, π i * P i j = π j * P j i) (center : ∑ i, π i * φ i = 0) (localEq : g = lap P φ) (hit : ∀ o i, lap P (time o)…` | — |
| [`PortClock.unpaired`](../papers/reader-2027-01-03/Draft-R576/Clock.lean#L101) | `(π A J : ι → ℝ) (d B : ℝ) (hd : 0 < d) (norm : ∑ i, π i = 1) (center : ∑ i, π i * A i = 0) (eqn : ∀ i, J i = B + A i / d) : (∀ i j, J i = J j) ↔ (∀ i, A i = 0)` | — |
| [`PortClock.stopped`](../papers/reader-2027-01-03/Draft-R576/Clock.lean#L120) | `(t z g h u : ℝ) (rev : 2*u=t-z) (drift : t=u+2*(g+h)) (ordinary : z=2*h) : t=4*g+2*h` | — |
| [`PortClock.dispersion`](../papers/reader-2027-01-03/Draft-R576/Clock.lean#L124) | `(T T₂ M Q α B : ℝ) (ht : 0 < T) (renewal : -B*T + α^2*(T₂ + T)/2 + Q/24 - α*M/2 = 0) : B = Q / (24*T) - α*((M/2-α*T₂)/T) - α^2*((T₂-T)/(2*T))` | — |
| [`PortClock.orthogonal`](../papers/reader-2027-01-03/Draft-R576/Clock.lean#L130) | `(a b u v r s : ℝ) (hu : 0 < u) (hv : 0 < v) (balance : a*u=b*v) (hr : r=u*(1+v)/(1+u*v)) (hs : s=v*(1-u)/(1+u*v)) : a*r*(1-r)=b*s*(1+s)` | — |
| [`PortClock.hidden`](../papers/reader-2027-01-03/Draft-R576/Clock.lean#L139) | `(x y u v : ℝ) (hu : u < 1) (hv : 0 < v) : ((x-u*y)/(1-u))^2-(x^2-u*y^2)/(1-u)=u*(x-y)^2/(1-u)^2 ∧ ((v*x+y)/(1+v))^2-(v*x^2+y^2)/(1+v)= -v*(x-y)^2/(1+v)^2` | — |

## Draft-R576.CutPort

[Open `papers/reader-2027-01-03/Draft-R576/CutPort.lean`](../papers/reader-2027-01-03/Draft-R576/CutPort.lean) · 91 lines · [Study](../papers/reader-2027-01-03/Draft-R576/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R576/CutPort-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`CutPort.score_eq`](../papers/reader-2027-01-03/Draft-R576/CutPort.lean#L19) | `(a b c d sites edges : ℝ) : score a b c d sites edges = slope a b c d * edges + offset b c d * sites` | — |
| [`CutPort.readout_eq`](../papers/reader-2027-01-03/Draft-R576/CutPort.lean#L25) | `{l r p q : ℝ} (h : l ≠ r) (hp : 0 < p) (hq : 0 < q) : readout l r p = readout l r q ↔ p = q` | — |
| [`CutPort.dilation_eq`](../papers/reader-2027-01-03/Draft-R576/CutPort.lean#L36) | `{l r p u : ℝ} (h : l ≠ r) (hp : 0 < p) (hu : u ≠ 0) (x : ℝ) : readout l r (p * Real.exp (u*x)) = readout l r p ↔ x = 0` | — |
| [`CutPort.two_cuts`](../papers/reader-2027-01-03/Draft-R576/CutPort.lean#L48) | `(a b c d : ℝ) {p q u v : ℝ} (hp : 0 < p) (hq : 0 < q) (hu : u ≠ 0) (hv : v ≠ 0) : (readout (1/144) (1/162) (p * Real.exp (u*score a b c d 18 270)) = readout (1/144) (1/162) p ∧ readout (1/81) (1/162) (q * Real.exp (v*score a b…` | — |
| [`CutPort.remaining_family`](../papers/reader-2027-01-03/Draft-R576/CutPort.lean#L66) | `(a b c d : ℝ) : (∀ sites edges : ℝ, score a b c d sites edges = 0) ↔ (a = -4*b/3 ∧ d = -5*b/6 - 15*c/8)` | — |
| [`CutPort.prices`](../papers/reader-2027-01-03/Draft-R576/CutPort.lean#L79) | `{n g n' g' : ℝ} (h : n + 15*g = n' + 15*g') (k : 81*(n + 23*g) = 81*(n' + 23*g')) : n = n' ∧ g = g'` | — |

## Draft-R576.Direction

[Open `papers/reader-2027-01-03/Draft-R576/Direction.lean`](../papers/reader-2027-01-03/Draft-R576/Direction.lean) · 204 lines · [Argument](../papers/reader-2027-01-03/Draft-R576/Direction.md) · [Study](../papers/reader-2027-01-03/Draft-R576/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R576/Direction-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Direction.chart_inj`](../papers/reader-2027-01-03/Draft-R576/Direction.lean#L27) | `(K : V →ₗ[ℝ] E →ₗ[ℂ] E) (p : E) (hp : p ≠ 0) (hs : ∀ u, (K u).IsSymmetric) (hr : Regular K) : Function.Injective (chart K p)` | — |
| [`Direction.count`](../papers/reader-2027-01-03/Draft-R576/Direction.lean#L52) | `(K : V →ₗ[ℝ] E →ₗ[ℂ] E) (p : E) (hp : p ≠ 0) (hs : ∀ u, (K u).IsSymmetric) (hr : Regular K) : finrank ℝ V + 1 ≤ 2 * finrank ℂ E` | — |
| [`Direction.polar`](../papers/reader-2027-01-03/Draft-R576/Direction.lean#L60) | `(K : V →ₗ[ℝ] E →ₗ[ℂ] E) (p : E) (ha : Straight K p) (u v : V) : ∃ c : ℂ, K u (K v p) + K v (K u p) = c • p` | — |
| [`Direction.onto`](../papers/reader-2027-01-03/Draft-R576/Direction.lean#L70) | `(K : V →ₗ[ℝ] E →ₗ[ℂ] E) (p : E) (hp : p ≠ 0) (hs : ∀ u, (K u).IsSymmetric) (hr : Regular K) (hc : 2 * finrank ℂ E = finrank ℝ V + 1) : Function.Surjective (chart K p)` | — |
| [`Direction.collision`](../papers/reader-2027-01-03/Draft-R576/Direction.lean#L79) | `(K : V →ₗ[ℝ] E →ₗ[ℂ] E) (p : E) (hp : p ≠ 0) (hr : Regular K) (hd : 2 ≤ finrank ℝ V) (hc : 2 * finrank ℂ E = finrank ℝ V + 1) : ∃ u w : V, u ≠ 0 ∧ K u p + I • K w p = 0` | — |
| [`Direction.chart_full`](../papers/reader-2027-01-03/Draft-R576/Direction.lean#L100) | `(K : V →ₗ[ℝ] E →ₗ[ℂ] E) (p : E) (ho : Function.Surjective (chart K p)) (D : E →ₗ[ℂ] E) (hf : ∀ v, ∃ a : ℂ, D (K v p) = a • p) (x : E) : ∃ c : ℂ, D x = c • p` | — |
| [`Direction.one_line`](../papers/reader-2027-01-03/Draft-R576/Direction.lean#L126) | `(K : V →ₗ[ℝ] E →ₗ[ℂ] E) (p : E) (ha : Straight K p) (ho : Function.Surjective (chart K p)) (u w : V) (ht : K u p + I • K w p = 0) (x : E) : ∃ c : ℂ, (K u + I • K w) x = c • p` | — |
| [`Direction.small`](../papers/reader-2027-01-03/Draft-R576/Direction.lean#L139) | `(K : V →ₗ[ℝ] E →ₗ[ℂ] E) (p : E) (hp : p ≠ 0) (hs : ∀ u, (K u).IsSymmetric) (hr : Regular K) (ha : Straight K p) (hd : 2 ≤ finrank ℝ V) (hc : 2 * finrank ℂ E = finrank ℝ V + 1) : finrank ℂ E ≤ 2` | — |
| [`Direction.two_records`](../papers/reader-2027-01-03/Draft-R576/Direction.lean#L181) | `(K : V →ₗ[ℝ] E →ₗ[ℂ] E) (J : V →ₗ[ℝ] F →ₗ[ℂ] F) (p : E) (q : F) (hp : p ≠ 0) (hq : q ≠ 0) (hs : ∀ u, (K u).IsSymmetric) (hj : ∀ u, (J u).IsSymmetric) (hr : Regular K) (hj' : Regular J) (ha : Straight K p) (hd : 2 ≤ finrank ℝ…` | — |

## Draft-R576.Echo

[Open `papers/reader-2027-01-03/Draft-R576/Echo.lean`](../papers/reader-2027-01-03/Draft-R576/Echo.lean) · 159 lines · [Argument](../papers/reader-2027-01-03/Draft-R576/Echo.md) · [Study](../papers/reader-2027-01-03/Draft-R576/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R576/Echo-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Echo.adj_read`](../papers/reader-2027-01-03/Draft-R576/Echo.lean#L16) | `(J : Matrix n m ℂ) (U : Matrix n n ℂ) : (read J U)ᴴ = read J Uᴴ` | — |
| [`Echo.residual (Draft-R576.Echo)`](../papers/reader-2027-01-03/Draft-R576/Echo.lean#L23) | `(J X : Matrix n m ℂ) (h : Jᴴ * J = 1) : (X - J * (Jᴴ * X))ᴴ * (X - J * (Jᴴ * X)) = Xᴴ * X - (Jᴴ * X)ᴴ * (Jᴴ * X)` | — |
| [`Echo.squares`](../papers/reader-2027-01-03/Draft-R576/Echo.lean#L39) | `(J : Matrix n m ℂ) (U : Matrix n n ℂ) (hJ : Jᴴ * J = 1) (hu : Uᴴ * U = 1) (hv : U * Uᴴ = 1) : defect J U = (spill J U)ᴴ * spill J U + (read J U - (read J U)ᴴ)ᴴ * (read J U - (read J U)ᴴ)` | — |
| [`Echo.positive`](../papers/reader-2027-01-03/Draft-R576/Echo.lean#L63) | `(J : Matrix n m ℂ) (U : Matrix n n ℂ) (hJ : Jᴴ * J = 1) (hu : Uᴴ * U = 1) (hv : U * Uᴴ = 1) : (defect J U).PosSemidef` | — |
| [`Echo.zero_test`](../papers/reader-2027-01-03/Draft-R576/Echo.lean#L69) | `(J : Matrix n m ℂ) (U : Matrix n n ℂ) (hJ : Jᴴ * J = 1) (hu : Uᴴ * U = 1) (hv : U * Uᴴ = 1) : (defect J U).trace = 0 ↔ spill J U = 0 ∧ read J U = (read J U)ᴴ` | — |
| [`Echo.all_times`](../papers/reader-2027-01-03/Draft-R576/Echo.lean#L83) | `(J : Matrix n m ℂ) (U : Matrix n n ℂ) (hJ : Jᴴ * J = 1) (hu : Uᴴ * U = 1) (hv : U * Uᴴ = 1) (ht : (defect J U).trace = 0) (k : ℕ) : read J (U^k) = wave (read J U) k` | — |
| [`Echo.echo_closes`](../papers/reader-2027-01-03/Draft-R576/Echo.lean#L107) | `(J : Matrix n m ℂ) (U : Matrix n n ℂ) (hJ : Jᴴ * J = 1) (hu : Uᴴ * U = 1) (hv : U * Uᴴ = 1) : U * mark J * U * J = J ↔ (defect J U).trace = 0` | — |
| [`Echo.complete_test`](../papers/reader-2027-01-03/Draft-R576/Echo.lean#L132) | `(J : Matrix n m ℂ) (U : Matrix n n ℂ) (hJ : Jᴴ * J = 1) (hu : Uᴴ * U = 1) (hv : U * Uᴴ = 1) : (defect J U).trace = 0 ↔ ∀ k : ℕ, read J (U^k) = wave (read J U) k` | — |

## Draft-R576.RestStep

[Open `papers/reader-2027-01-03/Draft-R576/RestStep.lean`](../papers/reader-2027-01-03/Draft-R576/RestStep.lean) · 127 lines · [Study](../papers/reader-2027-01-03/Draft-R576/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R576/RestStep-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`RestStep.adj`](../papers/reader-2027-01-03/Draft-R576/RestStep.lean#L14) | `(a b : ℝ) (U M : Matrix n n ℂ) (hm : Mᴴ = M) : (step a b U M)ᴴ = (a : ℂ) • Uᴴ - ((b : ℂ) * I) • M` | — |
| [`RestStep.cosine`](../papers/reader-2027-01-03/Draft-R576/RestStep.lean#L19) | `(a b : ℝ) (U M : Matrix n n ℂ) (hm : Mᴴ = M) : step a b U M + (step a b U M)ᴴ = (a : ℂ) • (U+Uᴴ)` | — |
| [`RestStep.identity`](../papers/reader-2027-01-03/Draft-R576/RestStep.lean#L25) | `(a b : ℝ) (U M : Matrix n n ℂ) (hs : a^2 + b^2 = 1) (hu : Uᴴ * U = 1) (hm : Mᴴ = M) (hi : M*M = 1) : (step a b U M)ᴴ * step a b U M = 1 + ((a : ℂ) * ((b : ℂ) * I)) • (Uᴴ * M - M * U)` | — |
| [`RestStep.forced`](../papers/reader-2027-01-03/Draft-R576/RestStep.lean#L43) | `(a b : ℝ) (U M : Matrix n n ℂ) (ha : a ≠ 0) (hb : b ≠ 0) (hs : a^2 + b^2 = 1) (hu : Uᴴ * U = 1) (hm : Mᴴ = M) (hi : M*M = 1) : (step a b U M)ᴴ * step a b U M = 1 ↔ Uᴴ*M = M*U` | — |
| [`RestStep.commute`](../papers/reader-2027-01-03/Draft-R576/RestStep.lean#L52) | `(U M : Matrix n n ℂ) (he : Uᴴ * M = M * U) (hi : M*M = 1) : M * (U+Uᴴ) = (U+Uᴴ) * M` | — |
| [`RestStep.records`](../papers/reader-2027-01-03/Draft-R576/RestStep.lean#L61) | `(a b : ℝ) (U M T : Matrix n n ℂ) (hu : T*U=U*T) (hm : T*M=M*T) : T * step a b U M = step a b U M * T` | — |
| [`RestStep.miss_sq`](../papers/reader-2027-01-03/Draft-R576/RestStep.lean#L69) | `(M : Matrix n n ℂ) (h : Mᴴ*M = 1) (k : M*Mᴴ = 1) : miss M = (M-Mᴴ)ᴴ * (M-Mᴴ)` | — |
| [`RestStep.saturation`](../papers/reader-2027-01-03/Draft-R576/RestStep.lean#L75) | `(M : Matrix n n ℂ) (h : Mᴴ*M = 1) (k : M*Mᴴ = 1) : (miss M).trace = 0 ↔ Mᴴ = M` | — |
| [`RestStep.from_two`](../papers/reader-2027-01-03/Draft-R576/RestStep.lean#L79) | `(a b : ℝ) (U M : Matrix n n ℂ) (ha : a ≠ 0) (hb : b ≠ 0) (hs : a^2 + b^2 = 1) (hu : Uᴴ * U = 1) (h : Mᴴ*M = 1) (k : M*Mᴴ = 1) (hw : (step a b U M)ᴴ * step a b U M = 1) (hc : (miss M).trace = 0) : M*M = 1 ∧ Uᴴ*M = M*U ∧ step a…` | — |
| [`RestStep.recurrence`](../papers/reader-2027-01-03/Draft-R576/RestStep.lean#L95) | `(W : Matrix n n ℂ) (h : Wᴴ * W = 1) (k : W * Wᴴ = 1) (n : ℕ) : W^n + (Wᴴ)^n = cosineSteps (W + Wᴴ) n` | — |
| [`RestStep.all_ticks`](../papers/reader-2027-01-03/Draft-R576/RestStep.lean#L105) | `(a b : ℝ) (U M : Matrix n n ℂ) (h : Mᴴ*M = 1) (k : M*Mᴴ = 1) (hw : (step a b U M)ᴴ * step a b U M = 1) (hk : step a b U M * (step a b U M)ᴴ = 1) (hc : (miss M).trace = 0) (n : ℕ) : (step a b U M)^n + ((step a b U M)ᴴ)^n =…` | — |

## Draft-R577.FilterPath

[Open `papers/reader-2027-01-03/Draft-R577/FilterPath.lean`](../papers/reader-2027-01-03/Draft-R577/FilterPath.lean) · 68 lines · [Study](../papers/reader-2027-01-03/Draft-R577/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R577/FilterPath-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`FilterPath.contract`](../papers/reader-2027-01-03/Draft-R577/FilterPath.lean#L12) | `(H : E →ₗ[ℝ] E) (h : exact H) (z : E) : ‖z - H z‖ ≤ ‖z‖` | — |
| [`FilterPath.transfer`](../papers/reader-2027-01-03/Draft-R577/FilterPath.lean#L16) | `(H : E →ₗ[ℝ] E) (h : exact H) (x y : E) : ‖y - H y‖ ≤ ‖x - H x‖ + ‖y - x‖` | — |
| [`FilterPath.partial_bound`](../papers/reader-2027-01-03/Draft-R577/FilterPath.lean#L24) | `(a b c : ℝ) : a^2 + (b+a)^2 + (c+(b+a))^2 ≤ 6*(a^2+b^2+c^2)` | — |
| [`FilterPath.three`](../papers/reader-2027-01-03/Draft-R577/FilterPath.lean#L29) | `(H U V : E →ₗ[ℝ] E) (f : E) (h : exact H) (u : ∀ z, ‖U z‖ = ‖z‖) (v : ∀ z, ‖V z‖ = ‖z‖) : ‖f - H f‖^2 + ‖U f - H (U f)‖^2 + ‖V (U f) - H (V (U f))‖^2 ≤ 6 * (‖f‖^2 - ‖H (V (H (U (H f))))‖^2)` | — |
| [`FilterPath.bound`](../papers/reader-2027-01-03/Draft-R577/FilterPath.lean#L59) | `(p S a : ℝ) (frame : 2*p ≤ a) (test : a ≤ 6*(1-S)) : p ≤ 3*(1-S)` | — |

## Draft-R577.Sign

[Open `papers/reader-2027-01-03/Draft-R577/Sign.lean`](../papers/reader-2027-01-03/Draft-R577/Sign.lean) · 133 lines · [Argument](../papers/reader-2027-01-03/Draft-R577/Sign.md) · [Study](../papers/reader-2027-01-03/Draft-R577/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R577/Sign-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Ordered.nonneg`](../papers/reader-2027-01-03/Draft-R577/Sign.lean#L15) | `(u : E) : 0 ≤ power u` | — |
| [`Ordered.pair`](../papers/reader-2027-01-03/Draft-R577/Sign.lean#L24) | `(y z : E) : power (y+z) + power (y-z) = 2*(power y + power z)` | — |
| [`Ordered.reduce_loss`](../papers/reader-2027-01-03/Draft-R577/Sign.lean#L29) | `(s : ℝ) (A X : E →ₗ[ℝ] E) (m v w : E) (hm : power m = 1) (hx : X m = -w) : loss s A X m v = (s^2+1)*(s^2 + 4*power v) - power (s^2 • A m - (2:ℝ) • X v) - s^2 * power (w + (2:ℝ) • A v)` | — |
| [`Ordered.certificate`](../papers/reader-2027-01-03/Draft-R577/Sign.lean#L51) | `(s : ℝ) (A X : E →ₗ[ℝ] E) (m h v w : E) (ha : A.IsSymmetric) (hx : X.IsSymmetric) (hm : power m = 1) (hh : power h = 1) (hw : X m = -w) (hv : X h = -v) : loss s A X m v + power ((s^2 • A m - (2:ℝ) • X v) - (s^2+1) • h) + s^2 *…` | — |
| [`Ordered.bound`](../papers/reader-2027-01-03/Draft-R577/Sign.lean#L66) | `(s δ : ℝ) (A X : E →ₗ[ℝ] E) (m h v w : E) (ha : A.IsSymmetric) (hx : X.IsSymmetric) (hm : power m = 1) (hh : power h = 1) (hw : X m = -w) (hv : X h = -v) (test : -δ ≤ loss s A X m v) : 8*s^2*⟪v,A w⟫_ℝ ≤…` | — |
| [`Ordered.three`](../papers/reader-2027-01-03/Draft-R577/Sign.lean#L78) | `[FiniteDimensional ℝ V] (F : V →ₗ[ℝ] ℝ × ℝ × ℝ) (onto : Function.Surjective F) (s δ : ℝ) (A : E →ₗ[ℝ] E) (K : V →ₗ[ℝ] E →ₗ[ℝ] E) (m h r l : E) (ha : A.IsSymmetric) (hx : ∀ x, (K x).IsSymmetric) (hm : power m = 1) (hh : power h…` | — |
| [`Ordered.eighth`](../papers/reader-2027-01-03/Draft-R577/Sign.lean#L107) | `(A X : E →ₗ[ℝ] E) (m h : E) (ha : A.IsSymmetric) (hx : X.IsSymmetric) (hm : power m = 1) (hh : power h = 1) (sat : ⟪h,A m⟫_ℝ = 1) (test : ∀ s : ℝ, 0 ≤ loss s A X m (-(X h))) : ⟪-(X h), A (-(X m))⟫_ℝ ≤ 1/8` | — |

## Draft-R578.Dual

[Open `papers/reader-2027-01-03/Draft-R578/Dual.lean`](../papers/reader-2027-01-03/Draft-R578/Dual.lean) · 52 lines · [Argument](../papers/reader-2027-01-03/Draft-R578/Dual.md) · [Study](../papers/reader-2027-01-03/Draft-R578/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R578/Dual-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`DualClock.opposite`](../papers/reader-2027-01-03/Draft-R578/Dual.lean#L7) | `(B C : Mat) (p m : ℂ) (h : trace (B+C) = 0) (hp : (1+B)*(1+C) = p • (1 : Mat)) (hm : (1-B)*(1-C) = m • (1 : Mat)) : B+C = 0 ∧ B*B = (1-p) • (1 : Mat)` | — |
| [`DualClock.two_tilts`](../papers/reader-2027-01-03/Draft-R578/Dual.lean#L28) | `(B M N : Mat) (p m : ℂ) (hn : N*M = 1) (hn' : M*N = 1) (ht : trace B = 0) (hp : (1+B)*M*(1+B) = p • M) (hm : (1-B)*M*(1-B) = m • M) : B*M + M*B = 0 ∧ (M+B)*(M+B) = M*M+(1-p) • (1 : Mat)` | — |

## Draft-R578.Mass

[Open `papers/reader-2027-01-03/Draft-R578/Mass.lean`](../papers/reader-2027-01-03/Draft-R578/Mass.lean) · 55 lines · [Study](../papers/reader-2027-01-03/Draft-R578/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R578/Mass-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`ClockMass.residual`](../papers/reader-2027-01-03/Draft-R578/Mass.lean#L10) | `(B M : Mat) (q : ℂ) (hb : B.IsHermitian) (hm : M.IsHermitian) (hs : B*B = q • (1 : Mat)) : trace ((B*M+M*B).conjTranspose * (B*M+M*B)) = 2 * (trace (B*M*B*M) + q * trace (M*M))` | — |
| [`ClockMass.anticommute`](../papers/reader-2027-01-03/Draft-R578/Mass.lean#L28) | `(B M : Mat) (q : ℂ) (hb : B.IsHermitian) (hm : M.IsHermitian) (hs : B*B = q • (1 : Mat)) (ht : trace (B*M*B*M) + q * trace (M*M) = 0) : B*M+M*B = 0` | — |
| [`ClockMass.dispersion`](../papers/reader-2027-01-03/Draft-R578/Mass.lean#L35) | `(B M : Mat) (q : ℂ) (hb : B.IsHermitian) (hm : M.IsHermitian) (hs : B*B = q • (1 : Mat)) (ht : trace (B*M*B*M) + q * trace (M*M) = 0) : (M+B)*(M+B) = M*M + q • (1 : Mat)` | — |
| [`ClockMass.fourth`](../papers/reader-2027-01-03/Draft-R578/Mass.lean#L44) | `(A B C X : Mat) (xa : X*A = -(A*X)) (xb : X*B = -(B*X)) (xc : X*C = -(C*X)) (xx : X*X = 1) : X*(A*B*C)*X = -(A*B*C)` | — |

## Draft-R578.Rates

[Open `papers/reader-2027-01-03/Draft-R578/Rates.lean`](../papers/reader-2027-01-03/Draft-R578/Rates.lean) · 111 lines · [Argument](../papers/reader-2027-01-03/Draft-R578/Rates.md) · [Study](../papers/reader-2027-01-03/Draft-R578/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R578/Rates-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`ClockRates.multiplicity_pow`](../papers/reader-2027-01-03/Draft-R578/Rates.lean#L10) | `(F : ℝ[X]) (x : ℝ) (hf : F ≠ 0) (n : ℕ) : rootMultiplicity x (F ^ n) = n * rootMultiplicity x F` | — |
| [`ClockRates.finite_test`](../papers/reader-2027-01-03/Draft-R578/Rates.lean#L18) | `{ι : Type*} [Fintype ι] {n : ℕ} (F P : ℝ[X]) (f : ι → ℝ) (inj : Function.Injective f) (hF : F.natDegree = n) (hP : P.natDegree + 2 ≤ 2*n) (many : 2*n*n < Fintype.card ι) (test : ∀ i, (P.eval (f i))^n * (F.eval (f i))^2 =…` | — |
| [`ClockRates.at_least_half`](../papers/reader-2027-01-03/Draft-R578/Rates.lean#L33) | `{n : ℕ} (F P : ℝ[X]) (x : ℝ) (hf : F ≠ 0) (hp : P ≠ 0) (same : P^n * F^2 = F^(2*n)) (mem : x ∈ F.roots) : n ≤ 2 * F.roots.count x` | — |
| [`ClockRates.two_speeds`](../papers/reader-2027-01-03/Draft-R578/Rates.lean#L48) | `{n : ℕ} (F P : ℝ[X]) (x y : ℝ) (hne : x ≠ y) (hf : F ≠ 0) (hp : P ≠ 0) (hn : 0 < n) (deg : F.natDegree = n) (same : P^n * F^2 = F^(2*n)) (mx : x ∈ F.roots) (my : y ∈ F.roots) (center : F.roots.sum = 0) : ∃ k : ℕ, n = 2*k ∧ y =…` | — |
| [`ClockRates.sampled`](../papers/reader-2027-01-03/Draft-R578/Rates.lean#L86) | `{ι : Type*} [Fintype ι] {n : ℕ} (F P : ℝ[X]) (f : ι → ℝ) (inj : Function.Injective f) (hF : F.natDegree = n) (hP : P.natDegree + 2 ≤ 2*n) (many : 2*n*n < Fintype.card ι) (test : ∀ i, (P.eval (f i))^n * (F.eval (f i))^2 =…` | — |

## Draft-R579.Contact

[Open `papers/reader-2027-01-03/Draft-R579/Contact.lean`](../papers/reader-2027-01-03/Draft-R579/Contact.lean) · 79 lines · [Argument](../papers/reader-2027-01-03/Draft-R579/Contact.md) · [Study](../papers/reader-2027-01-03/Draft-R579/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R579/Contact-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`ContactLaw.residual`](../papers/reader-2027-01-03/Draft-R579/Contact.lean#L11) | `(A B : Mat) (ha : A.IsHermitian) (hb : B.IsHermitian) : trace ((A*B+B*A).conjTranspose * (A*B+B*A)) + 4*trace (B*(1-A*A)*B) = trace (B*((4:ℂ) • B - triple A B))` | — |
| [`ContactLaw.reverse`](../papers/reader-2027-01-03/Draft-R579/Contact.lean#L35) | `(A B : Mat) (ha : A.IsHermitian) (hb : B.IsHermitian) (small : (1-A*A).PosSemidef) (h : triple A B = (4:ℂ) • B) : A*B+B*A = 0` | — |
| [`ContactLaw.reduce`](../papers/reader-2027-01-03/Draft-R579/Contact.lean#L48) | `(A B : Mat) (ac : A*B+B*A=0) (h : triple A B = (4:ℂ) • B) : A*A*B=B` | — |
| [`ContactLaw.same_square`](../papers/reader-2027-01-03/Draft-R579/Contact.lean#L60) | `(A B : Mat) (ha : A.IsHermitian) (hb : B.IsHermitian) (sa : (1-A*A).PosSemidef) (sb : (1-B*B).PosSemidef) (ab : triple A B = (4:ℂ) • B) (ba : triple B A = (4:ℂ) • A) : A*B+B*A=0 ∧ A*A=B*B ∧ A*A*A=A` | — |

## Draft-R579.EdgeBudget

[Open `papers/reader-2027-01-03/Draft-R579/EdgeBudget.lean`](../papers/reader-2027-01-03/Draft-R579/EdgeBudget.lean) · 141 lines · [Study](../papers/reader-2027-01-03/Draft-R579/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R579/EdgeBudget-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`EdgeBudget.interval`](../papers/reader-2027-01-03/Draft-R579/EdgeBudget.lean#L7) | `(m : ℕ → ℝ) (a : ℝ) (i n : ℕ) (hin : i ≤ n) (step : ∀ j, j < n → a ≤ m (j+1) - m j) : ((n : ℝ) - (i : ℝ)) * a ≤ m n - m i` | — |
| [`EdgeBudget.budget`](../papers/reader-2027-01-03/Draft-R579/EdgeBudget.lean#L23) | `(m : ℕ → ℝ) (a low high : ℝ) (n : ℕ) (first : low ≤ m 0) (last : m n ≤ high) (step : ∀ j, j < n → a ≤ m (j+1) - m j) : (n : ℝ) * a ≤ high - low` | — |
| [`EdgeBudget.ladder`](../papers/reader-2027-01-03/Draft-R579/EdgeBudget.lean#L31) | `(a low : ℝ) (n : ℕ) : let m : ℕ → ℝ := fun j => low + (j : ℝ) * a (∀ j, j < n → m (j+1) - m j = a) ∧ (n : ℝ) * a = m n - m 0` | — |
| [`EdgeBudget.repeated`](../papers/reader-2027-01-03/Draft-R579/EdgeBudget.lean#L42) | `(m : ℕ → ℝ) (s : Finset ℝ) (n : ℕ) (small : s.card ≤ n) (visit : ∀ j, j ≤ n → m j ∈ s) : ∃ i j, i < j ∧ j ≤ n ∧ m i = m j` | — |
| [`EdgeBudget.rising`](../papers/reader-2027-01-03/Draft-R579/EdgeBudget.lean#L56) | `(m : ℕ → ℝ) (s : Finset ℝ) (n : ℕ) (a : ℝ) (small : s.card ≤ n) (visit : ∀ j, j ≤ n → m j ∈ s) (step : ∀ j, j < n → a ≤ m (j+1) - m j) : a ≤ 0` | — |
| [`EdgeBudget.falling`](../papers/reader-2027-01-03/Draft-R579/EdgeBudget.lean#L66) | `(m : ℕ → ℝ) (s : Finset ℝ) (n : ℕ) (a : ℝ) (small : s.card ≤ n) (visit : ∀ j, j ≤ n → m j ∈ s) (step : ∀ j, j < n → a ≤ m j - m (j+1)) : a ≤ 0` | — |
| [`EdgeBudget.containment`](../papers/reader-2027-01-03/Draft-R579/EdgeBudget.lean#L80) | `(lo hi : ℕ → ℝ) (s : Finset ℝ) (n : ℕ) (l u L U : ℝ) (small : s.card ≤ n) (visit : ∀ j, j ≤ n → lo j ∈ s ∧ hi j ∈ s) (move : ∀ j, j < n → L + lo (j+1) ≤ l + lo j ∧ u + hi j ≤ U + hi (j+1)) : L ≤ l ∧ u ≤ U` | — |
| [`EdgeBudget.finite_bounds`](../papers/reader-2027-01-03/Draft-R579/EdgeBudget.lean#L96) | `(lo hi : ℕ → ℝ) (n : ℕ) (l u L U low high : ℝ) (edges : low ≤ lo n ∧ lo 0 ≤ high ∧ low ≤ hi 0 ∧ hi n ≤ high) (move : ∀ j, j < n → L + lo (j+1) ≤ l + lo j ∧ u + hi j ≤ U + hi (j+1)) : (n : ℝ) * (L-l) ≤ high-low ∧ (n : ℝ) *…` | — |
| [`EdgeBudget.returned`](../papers/reader-2027-01-03/Draft-R579/EdgeBudget.lean#L112) | `(lo hi : ℕ → ℝ) (n : ℕ) (l u L U : ℝ) (hn : 0 < n) (restore : lo 0 ≤ lo n ∧ hi n ≤ hi 0) (move : ∀ j, j < n → L + lo (j+1) ≤ l + lo j ∧ u + hi j ≤ U + hi (j+1)) : L ≤ l ∧ u ≤ U` | — |

## Draft-R579.Edges

[Open `papers/reader-2027-01-03/Draft-R579/Edges.lean`](../papers/reader-2027-01-03/Draft-R579/Edges.lean) · 66 lines · [Argument](../papers/reader-2027-01-03/Draft-R579/Edges.md) · [Study](../papers/reader-2027-01-03/Draft-R579/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R579/Edges-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`MovingEdges.square_test`](../papers/reader-2027-01-03/Draft-R579/Edges.lean#L10) | `(A B : Mat) : (A+B)*(A+B) = (A-B)*(A-B) ↔ A*B+B*A = 0` | — |
| [`MovingEdges.compressed_test`](../papers/reader-2027-01-03/Draft-R579/Edges.lean#L18) | `(A B : Mat) : (1+B)*A*(1+B) = (1-B)*A*(1-B) ↔ A*B+B*A = 0` | — |
| [`MovingEdges.calibrated`](../papers/reader-2027-01-03/Draft-R579/Edges.lean#L26) | `(A B : Mat) (hs : B*B = 1) (hp : (1+B)*A*(1+B) = 0) (hm : (1-B)*A*(1-B) = 0) : (A+B)*(A+B) = A*A + 1` | — |
| [`MovingEdges.phase_average`](../papers/reader-2027-01-03/Draft-R579/Edges.lean#L34) | `(U : Mat) (hu : U.conjTranspose * U = 1) (z : ℂ) (hz : star z * z = 1) (hs : trace U = z * Fintype.card ι) : U = z • (1 : Mat)` | — |
| [`MovingEdges.finite_band`](../papers/reader-2027-01-03/Draft-R579/Edges.lean#L47) | `(m r g s : ℝ) (hm : m > r) (hr : r ≥ 0) (hg : g > 0) (hs : s ≥ 0) : m^2+r^2 ≥ 2*Real.sqrt (m^2*r^2+g^2*s^2) ↔ 2*g*s ≤ m^2-r^2` | — |

## Draft-R579.Fresh

[Open `papers/reader-2027-01-03/Draft-R579/Fresh.lean`](../papers/reader-2027-01-03/Draft-R579/Fresh.lean) · 45 lines · [Argument](../papers/reader-2027-01-03/Draft-R579/Fresh.md) · [Study](../papers/reader-2027-01-03/Draft-R579/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R579/Fresh-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`FreshAssignment.exact_mean`](../papers/reader-2027-01-03/Draft-R579/Fresh.lean#L10) | `(p q a b : ℝ) : mean p q a b = 1 + (a+b)*(p-q)/2` | — |
| [`FreshAssignment.null`](../papers/reader-2027-01-03/Draft-R579/Fresh.lean#L15) | `(p q a b : ℝ) (hp : p ≤ q) (h : 0 ≤ a+b) : mean p q a b ≤ 1` | — |
| [`FreshAssignment.missing`](../papers/reader-2027-01-03/Draft-R579/Fresh.lean#L23) | `(p q a b r s : ℝ) (hp : p ≤ q) (h : 0 ≤ a+b) (hr : 0 ≤ r) (hs : 0 ≤ s) : mean (p-r) (q+s) a b ≤ 1` | — |
| [`FreshAssignment.equal_iff_switch`](../papers/reader-2027-01-03/Draft-R579/Fresh.lean#L31) | `(past now : Bool) : delayed past = immediate now ↔ past ≠ now` | — |
| [`FreshAssignment.first_disagreement`](../papers/reader-2027-01-03/Draft-R579/Fresh.lean#L35) | `{n : ℕ} (past now : Fin n → Bool) : (∃ i, delayed (past i) ≠ immediate (now i)) ↔ ∃ i, past i = now i` | — |

## Draft-R579.Memory

[Open `papers/reader-2027-01-03/Draft-R579/Memory.lean`](../papers/reader-2027-01-03/Draft-R579/Memory.lean) · 105 lines · [Argument](../papers/reader-2027-01-03/Draft-R579/Memory.md) · [Study](../papers/reader-2027-01-03/Draft-R579/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R579/Memory-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`ObserverCapacity.kink`](../papers/reader-2027-01-03/Draft-R579/Memory.lean#L10) | `(x z : ℤ) : (\|((x:ℝ)+1)-z\| + \|((x:ℝ)-1)-z\|)/2 = \|(x:ℝ)-z\| + if x=z then 1 else 0` | — |
| [`ObserverCapacity.fibre`](../papers/reader-2027-01-03/Draft-R579/Memory.lean#L27) | `{ι : Type*} [Fintype ι] (x : ι → ℤ) (p l c r : ι → ℝ) (hl : ∀ i, 0 ≤ l i) (hr : ∀ i, 0 ≤ r i) (mass : ∑ i, p i = 1) (same : ∀ i, l i + c i + r i = p i) (law : ∀ f : ℤ → ℝ, (∑ i, p i * ((f (x i+1)+f (x i-1))/2)) = ∑ i, (l i*f…` | — |
| [`ObserverCapacity.capacity`](../papers/reader-2027-01-03/Draft-R579/Memory.lean#L53) | `{ι κ : Type*} [Fintype ι] [Fintype κ] (p : ι → ℝ) (g : κ → ι → ℝ) (hp : ∀ i, 0 < p i) (hg : ∀ j i, 0 < g j i) (mass : ∑ i, p i = 1) (chain : ∀ i, p i ≤ ∏ j, g j i) (a : ℝ) (ha : 0 < a) (cost : (∑ j, ∑ i, p i*g j i) ≤…` | — |
| [`ObserverCapacity.one_bit`](../papers/reader-2027-01-03/Draft-R579/Memory.lean#L88) | `{ι κ : Type*} [Fintype ι] [Fintype κ] (p : ι → ℝ) (g : κ → ι → ℝ) (hp : ∀ i, 0 < p i) (hg : ∀ j i, 0 < g j i) (mass : ∑ i, p i = 1) (chain : ∀ i, p i ≤ ∏ j, g j i) (cost : ∀ j, ∑ i, p i*g j i ≤ 1/2) : 2^Fintype.card κ ≤…` | — |

## Draft-R579.Moving

[Open `papers/reader-2027-01-03/Draft-R579/Moving.lean`](../papers/reader-2027-01-03/Draft-R579/Moving.lean) · 108 lines · [Argument](../papers/reader-2027-01-03/Draft-R579/Moving.md) · [Study](../papers/reader-2027-01-03/Draft-R579/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R579/Moving-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`MovingReference.pass`](../papers/reader-2027-01-03/Draft-R579/Moving.lean#L13) | `(U A B : Mat) (ha : U*A=A*U) (hb : U*B=B*U) : U*bracket A B = bracket A B*U` | — |
| [`MovingReference.test_preserved`](../papers/reader-2027-01-03/Draft-R579/Moving.lean#L19) | `(U A B : Mat) (q : ℂ) (ha : U*A=A*U) (hb : U*B=B*U) : U*test A B q = test A B q*U` | — |
| [`MovingReference.split`](../papers/reader-2027-01-03/Draft-R579/Moving.lean#L24) | `(A B C D : Mat) (ha : A*D=D*A) (hb : B*C=C*B) : bracket (A+C) (B+D) = bracket A B + bracket C D` | — |
| [`MovingReference.additive`](../papers/reader-2027-01-03/Draft-R579/Moving.lean#L30) | `(A B C D : Mat) (q : ℂ) (ad : A*D=D*A) (bc : B*C=C*B) (bd : B*D=D*B) : test (A+C) (B+D) q = test A B q + test C D q` | — |
| [`MovingReference.nested`](../papers/reader-2027-01-03/Draft-R579/Moving.lean#L40) | `(A B : Mat) (q : ℂ) (hb : B*B = q • (1 : Mat)) (ba : B*A = -(A*B)) : bracket B (bracket B A) = (4*q) • A` | — |
| [`MovingReference.quintic`](../papers/reader-2027-01-03/Draft-R579/Moving.lean#L52) | `(A B : Mat) (p q : ℂ) (ha : A*A = p • (1 : Mat)) (hb : B*B = q • (1 : Mat)) (ba : B*A = -(A*B)) : bracket B (bracket A (bracket A (bracket B A))) = (16*p*q) • A` | — |
| [`MovingReference.separation`](../papers/reader-2027-01-03/Draft-R579/Moving.lean#L70) | `(A B : Mat) (q t : ℂ) (hb : B*B = q • (1 : Mat)) (ba : B*A = -(A*B)) : test A B t = (4*(q-t)) • A` | — |
| [`MovingReference.square`](../papers/reader-2027-01-03/Draft-R579/Moving.lean#L75) | `(A B : Mat) (p q t : ℂ) (ha : A*A = p • (1 : Mat)) (hb : B*B = q • (1 : Mat)) (ba : B*A = -(A*B)) : test A B t * test A B t = ((4*(q-t))^2*p) • (1 : Mat)` | — |
| [`MovingReference.speed_equal`](../papers/reader-2027-01-03/Draft-R579/Moving.lean#L83) | `(X Y : Mat) (p q t : ℂ) (hp : p ≠ 0) (E F : Mat →ₗ[ℂ] ℂ) (comm : X*Y=Y*X) (same : E (X+Y) = F (X+Y)) (same2 : E ((X+Y)*(X+Y)) = F ((X+Y)*(X+Y))) (reset : E Y = F Y) (reset2 : E (Y*Y) = F (Y*Y)) (product : E (X*Y) = E X * E Y)…` | — |

## Draft-R579.PairCounts

[Open `papers/reader-2027-01-03/Draft-R579/PairCounts.lean`](../papers/reader-2027-01-03/Draft-R579/PairCounts.lean) · 122 lines · [Study](../papers/reader-2027-01-03/Draft-R579/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R579/PairCounts-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`PairCounts.table_iff`](../papers/reader-2027-01-03/Draft-R579/PairCounts.lean#L19) | `(N k l z : ℕ) : (∃ b c d : ℕ, Table N k l z b c d) ↔ Feasible N k l z` | — |
| [`PairCounts.extreme_table`](../papers/reader-2027-01-03/Draft-R579/PairCounts.lean#L28) | `{N k l : ℕ} (hk : k ≤ N) (hl : l ≤ N) : Table N k l (floorCell N k l) (k-floorCell N k l) (l-floorCell N k l) (N-(k+l))` | — |
| [`PairCounts.positive`](../papers/reader-2027-01-03/Draft-R579/PairCounts.lean#L33) | `{r x y : ℝ} (hr : 0 ≤ r) (hr1 : r < 1) (hx : -1 ≤ x) (hy : y ≤ 1) : 0 < factor r x y` | — |
| [`PairCounts.table_product`](../papers/reader-2027-01-03/Draft-R579/PairCounts.lean#L39) | `{N k l a b c d : ℕ} (h : Table N k l a b c d) (r : ℝ) : factor r 1 1 ^ a * factor r 1 (-1) ^ b * factor r (-1) 1 ^ c * factor r (-1) (-1) ^ d = product r k l a` | — |
| [`PairCounts.ratio`](../papers/reader-2027-01-03/Draft-R579/PairCounts.lean#L51) | `{N k l z : ℕ} (h : Feasible N k l z) (r : ℝ) : product r k l (floorCell N k l) = product r k l z * (1-r^2)^(z-floorCell N k l)` | — |
| [`PairCounts.lower`](../papers/reader-2027-01-03/Draft-R579/PairCounts.lean#L61) | `{N k l z : ℕ} (h : Feasible N k l z) {r : ℝ} (hr : 0 ≤ r) (hr1 : r < 1) : product r k l (floorCell N k l) ≤ product r k l z` | — |
| [`PairCounts.attained`](../papers/reader-2027-01-03/Draft-R579/PairCounts.lean#L71) | `{N k l : ℕ} (hk : k ≤ N) (hl : l ≤ N) {r : ℝ} (hr : 0 ≤ r) (hr1 : r < 1) : IsLeast {v : ℝ \| ∃ z, Feasible N k l z ∧ v = product r k l z} (product r k l (floorCell N k l))` | — |
| [`PairCounts.one_step`](../papers/reader-2027-01-03/Draft-R579/PairCounts.lean#L81) | `{Ω : Type*} [Fintype Ω] (p x y : Ω → ℝ) (hn : ∑ i, p i = 1) (h : (∑ i, p i*x i) ≤ ∑ i, p i*y i) {r : ℝ} (hr : 0 ≤ r) : (∑ i, p i*factor r (x i) (y i)) ≤ 1` | — |
| [`PairCounts.first_crossings`](../papers/reader-2027-01-03/Draft-R579/PairCounts.lean#L98) | `(A e : ℕ → ℝ) (B : ℝ) (N : ℕ) (init : A 0 = 1) (last : 0 ≤ A N) (step : ∀ i < N, A (i+1) + B*e i ≤ A i) : B * ∑ i ∈ Finset.range N, e i ≤ 1` | — |

## Draft-R579.Recoil

[Open `papers/reader-2027-01-03/Draft-R579/Recoil.lean`](../papers/reader-2027-01-03/Draft-R579/Recoil.lean) · 45 lines · [Argument](../papers/reader-2027-01-03/Draft-R579/Recoil.md) · [Study](../papers/reader-2027-01-03/Draft-R579/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R579/Recoil-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`SameBranch.chain`](../papers/reader-2027-01-03/Draft-R579/Recoil.lean#L7) | `(d c : ℕ → ℝ) (n : ℕ) (he : ∀ j, j < n → d j ≤ d 0) (h : ∀ j, j < n → 0 ≤ d j + c j - c (j+1)) : c n ≤ c 0 + (n : ℝ)*d 0` | — |
| [`SameBranch.finite_band`](../papers/reader-2027-01-03/Draft-R579/Recoil.lean#L17) | `(d c : ℕ → ℝ) (n : ℕ) (W : ℝ) (he : ∀ j, j < n → d j ≤ d 0) (h : ∀ j, j < n → 0 ≤ d j + c j - c (j+1)) (hc : c 0 - c n ≤ W) : -(n : ℝ)*d 0 ≤ W` | — |
| [`SameBranch.unstable`](../papers/reader-2027-01-03/Draft-R579/Recoil.lean#L24) | `(d c : ℕ → ℝ) (W : ℝ) (he : ∀ j, d j ≤ d 0) (hc : ∀ j, c 0 - c j ≤ W) (hn : d 0 < 0) : ∃ j, d j + c j - c (j+1) < 0` | — |
| [`SameBranch.on_shell`](../papers/reader-2027-01-03/Draft-R579/Recoil.lean#L32) | `{h : ℝ} (hh : 0 < h) (F : ℝ → ℝ) (hf : ContinuousOn F (Icc 0 h)) (h0 : 0 < F 0) (h1 : F h < 0) : ∃ s : ℝ, 0 < s ∧ s < h ∧ F s = 0 ∧ s < 4*h-2*s ∧ 4*h-2*s < 4*h` | — |

## Draft-R580.Ceilings

[Open `papers/reader-2027-01-03/Draft-R580/Ceilings.lean`](../papers/reader-2027-01-03/Draft-R580/Ceilings.lean) · 49 lines · [Study](../papers/reader-2027-01-03/Draft-R580/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R580/Ceilings-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`BellCeiling.minimum`](../papers/reader-2027-01-03/Draft-R580/Ceilings.lean#L4) | `(m n u v : ℕ) (x : m+1=u ∨ u+1=m) (y : n+1=v ∨ v+1=n) : 4 ≤ (m+1)*(n+1) + (u+1)*(v+1)` | — |
| [`BellCeiling.caseA`](../papers/reader-2027-01-03/Draft-R580/Ceilings.lean#L15) | `(t s : ℝ) (h : t^2+s^2=1) : valid (1/2-(t^2/4+1/12+s^2/6)) (1/2-(1/6+1/12)) ((1+s)^2/72)` | — |
| [`BellCeiling.caseB`](../papers/reader-2027-01-03/Draft-R580/Ceilings.lean#L24) | `(t s : ℝ) (h : t^2+s^2=1) : valid (1/2-(1/16+3/16)) (1/2-(3/16+t^2/16+s^2/4)) (3*(1+t)^2/256)` | — |
| [`BellCeiling.caseC`](../papers/reader-2027-01-03/Draft-R580/Ceilings.lean#L33) | `(t s : ℝ) (h : t^2+s^2=1) : valid (1/2-(t^2+s^2)/4) (1/2-(s^2/4+t^2/36+2/9)) ((t*s/3)^2)` | — |

## Draft-R580.Labels

[Open `papers/reader-2027-01-03/Draft-R580/Labels.lean`](../papers/reader-2027-01-03/Draft-R580/Labels.lean) · 59 lines · [Argument](../papers/reader-2027-01-03/Draft-R580/Labels.md) · [Study](../papers/reader-2027-01-03/Draft-R580/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R580/Labels-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`RecordLabels.prod`](../papers/reader-2027-01-03/Draft-R580/Labels.lean#L13) | `(S W K L R T : Mat) (u : S*S.conjTranspose=1) (h : K*S=W*L) (g : R*S=W*T) : K * R.conjTranspose = W*(L*T.conjTranspose)*W.conjTranspose` | — |
| [`RecordLabels.scalar`](../papers/reader-2027-01-03/Draft-R580/Labels.lean#L21) | `(S W K L R T : Mat) (P : Mat → Prop) (cmp : compares W P) (u : S*S.conjTranspose=1) (h : K*S=W*L) (g : R*S=W*T) (p : P (K*R.conjTranspose)) (q : P (L*T.conjTranspose)) : ∃ z : ℂ, K*R.conjTranspose=z • (1:Mat)` | — |
| [`RecordLabels.parallel`](../papers/reader-2027-01-03/Draft-R580/Labels.lean#L27) | `(A B : Mat) (a c : ℂ) (ne : a ≠ 0) (h : A*A.conjTranspose=a • (1:Mat)) (k : B*A.conjTranspose=c • (1:Mat)) : B=(c/a) • A` | — |
| [`RecordLabels.three`](../papers/reader-2027-01-03/Draft-R580/Labels.lean#L39) | `(S W A B C : Mat) (P : Mat → Prop) (cmp : compares W P) (u : S*S.conjTranspose=1) (h : A*S=W*B) (g : B*S=W*C) (n : A≠0) (p : P (A*A.conjTranspose)) (q : P (B*B.conjTranspose)) (r : P (B*A.conjTranspose)) (t : P…` | — |

## Draft-R580.Orbit

[Open `papers/reader-2027-01-03/Draft-R580/Orbit.lean`](../papers/reader-2027-01-03/Draft-R580/Orbit.lean) · 88 lines · [Study](../papers/reader-2027-01-03/Draft-R580/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R580/Orbit-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`PortOrbit.decreasing`](../papers/reader-2027-01-03/Draft-R580/Orbit.lean#L13) | `(n : ℕ) : safe T L (n+1) ≤ safe T L n` | — |
| [`PortOrbit.member`](../papers/reader-2027-01-03/Draft-R580/Orbit.lean#L19) | `(v : V) (n : ℕ) : v ∈ safe T L n ↔ ∀ j ≤ n, T^[j] v ∈ L` | — |
| [`PortOrbit.stable`](../papers/reader-2027-01-03/Draft-R580/Orbit.lean#L41) | `(n : ℕ) (size : finrank F L ≤ n) : safe T L (n+1) = safe T L n` | — |
| [`PortOrbit.forever`](../papers/reader-2027-01-03/Draft-R580/Orbit.lean#L68) | `(v : V) (n : ℕ) (size : finrank F L ≤ n) (test : ∀ j ≤ n, T^[j] v ∈ L) : ∀ j : ℕ, T^[j] v ∈ L` | — |

## Draft-R580.Port

[Open `papers/reader-2027-01-03/Draft-R580/Port.lean`](../papers/reader-2027-01-03/Draft-R580/Port.lean) · 65 lines · [Study](../papers/reader-2027-01-03/Draft-R580/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R580/Port-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`TransferPort.cayley`](../papers/reader-2027-01-03/Draft-R580/Port.lean#L10) | `(A : Mat) : A*A = trace A • A - det A • (1:Mat)` | — |
| [`TransferPort.difference`](../papers/reader-2027-01-03/Draft-R580/Port.lean#L17) | `(W S K : Mat) (hw : W*K = K*S) : (trace W - trace S) • (W*K) = (det W - det S) • K` | — |
| [`TransferPort.no_line`](../papers/reader-2027-01-03/Draft-R580/Port.lean#L28) | `(W K : Mat) (hk : K ≠ 0) (irr : ∀ c : F, c^2 - trace W*c + det W ≠ 0) (c : F) : W*K ≠ c • K` | — |
| [`TransferPort.matched`](../papers/reader-2027-01-03/Draft-R580/Port.lean#L40) | `(W S K : Mat) (hk : K ≠ 0) (hw : W*K=K*S) (irr : ∀ c : F, c^2 - trace W*c + det W ≠ 0) : trace W = trace S ∧ det W = det S` | — |
| [`TransferPort.axis_grid`](../papers/reader-2027-01-03/Draft-R580/Port.lean#L52) | `{ι : Type*} [Fintype ι] (p : Polynomial F) (r m : ℕ) (f : ι → F) (distinct : Function.Injective f) (vanish : ∀ i, Polynomial.eval (f i) p = 0) (radius : p.natDegree ≤ 2 * (r+m)) (samples : 2 * (r+m) < Fintype.card ι) : p = 0` | — |

## Draft-R580.Return

[Open `papers/reader-2027-01-03/Draft-R580/Return.lean`](../papers/reader-2027-01-03/Draft-R580/Return.lean) · 58 lines · [Study](../papers/reader-2027-01-03/Draft-R580/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R580/Return-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`RecoilCycle.walk`](../papers/reader-2027-01-03/Draft-R580/Return.lean#L7) | `(x : ℕ → G) (g : G) (i n : ℕ) (step : ∀ j < i+n, x j = x (j+1) * g) : x i = x (i+n) * g^n` | — |
| [`RecoilCycle.short_cycle`](../papers/reader-2027-01-03/Draft-R580/Return.lean#L19) | `(x : ℕ → G) (g : G) (d : ℕ) (s : Finset G) (size : s.card ≤ d) (visit : ∀ i ≤ d, x i ∈ s) (step : ∀ j < d, x j = x (j+1) * g) : ∃ k : ℕ, 0 < k ∧ k ≤ d ∧ g^k = 1` | — |
| [`RecoilCycle.size_needed`](../papers/reader-2027-01-03/Draft-R580/Return.lean#L40) | `(x : ℕ → G) (g : G) (d : ℕ) (s : Finset G) (size : s.card ≤ d) (visit : ∀ i ≤ d, x i ∈ s) (step : ∀ j < d, x j = x (j+1) * g) : orderOf g ≤ d` | — |
| [`RecoilCycle.no_shift`](../papers/reader-2027-01-03/Draft-R580/Return.lean#L47) | `(x : ℕ → G) (g : G) (d L : ℕ) (s : Finset G) (size : s.card ≤ d) (visit : ∀ i ≤ d, x i ∈ s) (step : ∀ j < d, x j = x (j+1) * g) (period : g^L = 1) (small : ∀ k : ℕ, 0 < k → k ≤ d → k.Coprime L) : g = 1` | — |

## Draft-R580.Witness

[Open `papers/reader-2027-01-03/Draft-R580/Witness.lean`](../papers/reader-2027-01-03/Draft-R580/Witness.lean) · 42 lines · [Study](../papers/reader-2027-01-03/Draft-R580/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R580/Witness-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`DelayWitness.overlap`](../papers/reader-2027-01-03/Draft-R580/Witness.lean#L6) | `(x y e c : ℝ) (hc : 0 ≤ c) (h : e ≤ x^2+y^2+2*c*x*y) : e ≤ (1+c)*(x^2+y^2)` | — |
| [`DelayWitness.mixture`](../papers/reader-2027-01-03/Draft-R580/Witness.lean#L10) | `(p c : ℝ) (hc : 0 ≤ c) (square : c^2=43/128) (test : 2*p ≤ 1+c) : p < 79/100` | — |
| [`DelayWitness.streak`](../papers/reader-2027-01-03/Draft-R580/Witness.lean#L17) | `(a : ℕ → ℝ) (p : ℝ) (n : ℕ) (hp : 0 ≤ p) (start : a 0 ≤ 1) (step : ∀ j < n, a (j+1) ≤ a j * p) : a n ≤ p^n` | — |
| [`DelayWitness.five`](../papers/reader-2027-01-03/Draft-R580/Witness.lean#L27) | `(a : ℕ → ℝ) (start : a 0 ≤ 1) (step : ∀ j < 5, a (j+1) ≤ a j * (43/128)) : a 5 < 1/100` | — |
| [`DelayWitness.twenty`](../papers/reader-2027-01-03/Draft-R580/Witness.lean#L32) | `(a : ℕ → ℝ) (start : a 0 ≤ 1) (step : ∀ j < 20, a (j+1) ≤ a j * (79/100)) : a 20 < 1/100` | — |

## Draft-R581.Balance

[Open `papers/reader-2027-01-03/Draft-R581/Balance.lean`](../papers/reader-2027-01-03/Draft-R581/Balance.lean) · 70 lines · [Study](../papers/reader-2027-01-03/Draft-R581/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R581/Balance-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`InsideClock.overlap_scalar`](../papers/reader-2027-01-03/Draft-R581/Balance.lean#L12) | `(P Q : J → M) (h : Mix Q) (K R : M) (p : ∀ j, (P j).conjTranspose = P j) (q : ∀ j, (Q j).conjTranspose = Q j) (a : ∀ j, K*P j=Q j*K) (b : ∀ j, R*P j=Q j*R) : ∃ z : ℂ, K*R.conjTranspose=z • (1:M)` | — |
| [`InsideClock.tangent`](../papers/reader-2027-01-03/Draft-R581/Balance.lean#L23) | `(P : J → M) (h : Mix P) (A H : M) (b : ℂ) (t : ∀ j, A*P j-P j*A=b • (H*P j-P j*H)) : ∃ z : ℂ, A-b • H=z • (1:M)` | — |
| [`InsideClock.separates`](../papers/reader-2027-01-03/Draft-R581/Balance.lean#L35) | `(A B : M) (h : ∀ C, trace (C*A)=trace (C*B)) : A=B` | — |
| [`InsideClock.cyclic`](../papers/reader-2027-01-03/Draft-R581/Balance.lean#L42) | `(P D R : M) (h : ∀ C, trace (R*(P*C))=trace (R*(C*D))) : R*P=D*R` | — |
| [`InsideClock.lock`](../papers/reader-2027-01-03/Draft-R581/Balance.lean#L49) | `(P D : J → M) (h : Mix P) (G V R : M) (l : V*G=1) (r : G*V=1) (a : ∀ j, G*P j=D j*G) (e : ∀ j C, trace (R*(P j*C))=trace (R*(C*D j))) : ∃ z : ℂ, R=z • G` | — |

## Draft-R581.Fold

[Open `papers/reader-2027-01-03/Draft-R581/Fold.lean`](../papers/reader-2027-01-03/Draft-R581/Fold.lean) · 56 lines · [Study](../papers/reader-2027-01-03/Draft-R581/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R581/Fold-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`MatchedWalk.overlap`](../papers/reader-2027-01-03/Draft-R581/Fold.lean#L8) | `(A B D : M) (a : A * A.conjTranspose = 1) (b : B.conjTranspose * B = 1) : trace ((-B*A).conjTranspose * (-B*D*A)) = trace D` | — |
| [`MatchedWalk.defect`](../papers/reader-2027-01-03/Draft-R581/Fold.lean#L15) | `(A B D : M) : (-B*A) - (-B*D*A) = -B*(1-D)*A` | — |
| [`MatchedWalk.trace_preserved`](../papers/reader-2027-01-03/Draft-R581/Fold.lean#L19) | `(A B L : M) (a : A * A.conjTranspose = 1) (b : B.conjTranspose * B = 1) : trace ((B*L*A).conjTranspose * (B*L*A)) = trace (L.conjTranspose*L)` | — |
| [`MatchedWalk.tangent`](../papers/reader-2027-01-03/Draft-R581/Fold.lean#L30) | `(q a w p : ℝ) (h : (w*q)^2 ≤ p) : 2*a*w*q ≤ a^2+p` | — |
| [`MatchedWalk.price`](../papers/reader-2027-01-03/Draft-R581/Fold.lean#L34) | `(q a w p : ℝ) (ha : 0 < a) (hw : 0 < w) (h : (w*q)^2 ≤ p) : q ≤ a/w + (p-a^2)/(2*a*w)` | — |
| [`MatchedWalk.under_cap`](../papers/reader-2027-01-03/Draft-R581/Fold.lean#L40) | `(q a w : ℝ) (hw : 0 ≤ w) (hq : 0 ≤ q) (cap : q ≤ 1) (bound : w ≤ a) : (w*q)^2 ≤ a^2` | — |
| [`MatchedWalk.profile`](../papers/reader-2027-01-03/Draft-R581/Fold.lean#L45) | `(a w : ℝ) (ha : 0 < a) (hw : a < w) : (w*(a/w))^2 = a^2` | — |

## Draft-R582.Bandwidth

[Open `papers/reader-2027-01-03/Draft-R582/Bandwidth.lean`](../papers/reader-2027-01-03/Draft-R582/Bandwidth.lean) · 57 lines · [Study](../papers/reader-2027-01-03/Draft-R582/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R582/Bandwidth-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`PassiveClock.gap`](../papers/reader-2027-01-03/Draft-R582/Bandwidth.lean#L7) | `(r u v a b : ℝ) (comparison : a+r*v ≤ b+r*u) : r*(v-u) ≤ b-a` | — |
| [`PassiveClock.interval_sum`](../papers/reader-2027-01-03/Draft-R582/Bandwidth.lean#L10) | `(n : ℕ) (lo hi : ℕ → ℝ) : hi n - lo 0 = (∑ i ∈ range (n+1), (hi i-lo i)) + ∑ i ∈ range n, (lo (i+1)-hi i)` | — |
| [`PassiveClock.bound`](../papers/reader-2027-01-03/Draft-R582/Bandwidth.lean#L19) | `(n : ℕ) (pos : 0 < n) (lo hi : ℕ → ℝ) (w r u v : ℝ) (hr : 0 ≤ r) (hu : w ≤ v-u) (front : lo 0 ≤ hi 0) (back : lo n ≤ hi n) (inside : ∀ i, 0 < i → i < n → w ≤ hi i-lo i) (pairs : ∀ i, i < n → hi i+r*v ≤ lo (i+1)+r*u) :…` | — |
| [`PassiveClock.attain_passivity`](../papers/reader-2027-01-03/Draft-R582/Bandwidth.lean#L44) | `(m h k p q : ℝ) (hm : 0 ≤ m) (order : h+1 ≤ k) (low : 0 ≤ p) (high : q ≤ m) : m*h-p ≤ m*k-q` | — |
| [`PassiveClock.next_copy`](../papers/reader-2027-01-03/Draft-R582/Bandwidth.lean#L49) | `(m : ℝ) : m*(m+1) - (m*(m+2)-(m+1)) = 1` | — |

## Draft-R582.Common

[Open `papers/reader-2027-01-03/Draft-R582/Common.lean`](../papers/reader-2027-01-03/Draft-R582/Common.lean) · 105 lines · [Argument](../papers/reader-2027-01-03/Draft-R582/Common.md) · [Study](../papers/reader-2027-01-03/Draft-R582/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R582/Common-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`CommonTime.extend`](../papers/reader-2027-01-03/Draft-R582/Common.lean#L10) | `(b : Basis J ℂ M) (D : M →ₗ[ℂ] M) (G : M) (w : ℂ) (h : ∀ j, D (G*b j) = w • (G*b j) + G*D (b j)) (Y : M) : D (G*Y) = w • (G*Y) + G*D Y` | — |
| [`CommonTime.column`](../papers/reader-2027-01-03/Draft-R582/Common.lean#L20) | `(o j : ι) (A : M) : A * single j o 1 = ∑ k, A k j • (single k o 1 : M)` | — |
| [`CommonTime.intertwines`](../papers/reader-2027-01-03/Draft-R582/Common.lean#L33) | `(D : M →ₗ[ℂ] M) (G : M) (o : ι) (w : ℂ) (h : ∀ Y, D (G*Y) = w • (G*Y) + G*D Y) : extract D o * G - G * extract D o = w • G` | — |
| [`CommonTime.adjointPartner`](../papers/reader-2027-01-03/Draft-R582/Common.lean#L48) | `(K G : M) (r : ℝ) (h : K*G.conjTranspose-G.conjTranspose*K=(- (r:ℂ)) • G.conjTranspose) : K.conjTranspose*G-G*K.conjTranspose=(r:ℂ) • G` | — |
| [`CommonTime.recover`](../papers/reader-2027-01-03/Draft-R582/Common.lean#L56) | `(b : Basis J ℂ M) (D : M →ₗ[ℂ] M) (o : ι) (G : L → M) (w : L → ℝ) (h : ∀ k j, D (G k*b j) = (w k:ℂ) • (G k*b j) + G k*D (b j)) (adj : ∀ k, ∃ l, G l = (G k).conjTranspose ∧ w l = -w k) : ∃ H : M, H.conjTranspose=H ∧ ∀ k, H*G…` | — |
| [`CommonTime.fromTable`](../papers/reader-2027-01-03/Draft-R582/Common.lean#L77) | `[Fintype J] (b : Basis J ℂ M) (o : ι) (G : L → M) (w : L → ℝ) (q : J → ℝ) (support : ∀ k j l, (b.repr (G k * b j)) l ≠ 0 → q l = w k + q j) (adj : ∀ k, ∃ l, G l = (G k).conjTranspose ∧ w l = -w k) : ∃ H : M, H.conjTranspose=H…` | — |

## Draft-R582.Weights

[Open `papers/reader-2027-01-03/Draft-R582/Weights.lean`](../papers/reader-2027-01-03/Draft-R582/Weights.lean) · 52 lines · [Argument](../papers/reader-2027-01-03/Draft-R582/Weights.md) · [Study](../papers/reader-2027-01-03/Draft-R582/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R582/Weights-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`ClockWeight.triangle`](../papers/reader-2027-01-03/Draft-R582/Weights.lean#L9) | `(A B : M) (r : ℝ) : trace ((A - (r:ℂ) • B).conjTranspose*(A - (r:ℂ) • B)) = trace (A.conjTranspose*A) - (r:ℂ)*trace (A.conjTranspose*B) - (r:ℂ)*trace (B.conjTranspose*A) + (r:ℂ)^2*trace (B.conjTranspose*B)` | — |
| [`ClockWeight.cyclic`](../papers/reader-2027-01-03/Draft-R582/Weights.lean#L18) | `(R G : M) (h : R.conjTranspose=R) : trace ((R*G).conjTranspose*(G*R))=trace ((G*R).conjTranspose*(R*G))` | — |
| [`ClockWeight.three_readings`](../papers/reader-2027-01-03/Draft-R582/Weights.lean#L24) | `(R G : M) (h : R.conjTranspose=R) (r : ℝ) : trace ((R*G).conjTranspose*(R*G)) - 2*(r:ℂ)*trace ((R*G).conjTranspose*(G*R)) + (r:ℂ)^2*trace ((G*R).conjTranspose*(G*R)) = 0 ↔ R*G=(r:ℂ) • (G*R)` | — |
| [`ClockWeight.split`](../papers/reader-2027-01-03/Draft-R582/Weights.lean#L32) | `(R G : M) (h : R.conjTranspose=R) (r : ℝ) : trace (R*R*(G*G.conjTranspose)) - 2*(r:ℂ)*trace (R*G*R*G.conjTranspose) + (r:ℂ)^2*trace (R*R*(G.conjTranspose*G))=0 ↔ R*G=(r:ℂ) • (G*R)` | — |

## Draft-R583.Activation

[Open `papers/reader-2027-01-03/Draft-R583/Activation.lean`](../papers/reader-2027-01-03/Draft-R583/Activation.lean) · 76 lines · [Study](../papers/reader-2027-01-03/Draft-R583/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R583/Activation-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Activation.depth`](../papers/reader-2027-01-03/Draft-R583/Activation.lean#L11) | `(q r : ℝ) (hq : 0 < q) (q1 : q ≤ 1) (hr : 1 ≤ r) (k : ℕ) : ordered q r k ↔ q * r^k ≤ 1` | — |
| [`Activation.only_extremes`](../papers/reader-2027-01-03/Draft-R583/Activation.lean#L27) | `(q r : ℝ) (hr : 1 ≤ r) (hq : 0 < q) (k j l a b : ℕ) (jl : j < l) (bk : b ≤ k+1) (old : ordered q r k) (higher : weight q r j a < weight q r l b) : a = 0 ∧ b = k+1` | — |
| [`Activation.cannot_jump`](../papers/reader-2027-01-03/Draft-R583/Activation.lean#L50) | `(q r : ℝ) (hq : 0 < q) (q1 : q ≤ 1) (hr : 1 ≤ r) (k : ℕ) (old : ordered q r k) (kp : 1 ≤ k) : q^2 * r^(k+1) ≤ 1` | — |
| [`Activation.swap_gain`](../papers/reader-2027-01-03/Draft-R583/Activation.lean#L63) | `(gap q r : ℝ) (k : ℕ) (hg : 0 < gap) (active : 1 < q*r^k) : 0 < gap * (weight q r 1 k - weight q r 0 0)` | — |
| [`Activation.example_first`](../papers/reader-2027-01-03/Draft-R583/Activation.lean#L68) | `: (1:ℚ)/5 * 2^2 ≤ 1 ∧ 1 < (1:ℚ)/5 * 2^3` | — |

## Draft-R583.Contact

[Open `papers/reader-2027-01-03/Draft-R583/Contact.lean`](../papers/reader-2027-01-03/Draft-R583/Contact.lean) · 53 lines · [Argument](../papers/reader-2027-01-03/Draft-R583/Contact.md) · [Study](../papers/reader-2027-01-03/Draft-R583/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R583/Contact-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Port.enough`](../papers/reader-2027-01-03/Draft-R583/Contact.lean#L7) | `(a s : ℝ) (pos : 0 < s) : ∃ n : ℕ, a - (n:ℝ)*s < 0` | — |
| [`Port.one_line`](../papers/reader-2027-01-03/Draft-R583/Contact.lean#L12) | `(a b : ℝ) (ordered : a ≤ b) (cycles : ∀ n : ℕ, 0 ≤ ((n:ℝ)+1)*a - (n:ℝ)*b) : a = b ∧ 0 ≤ a` | — |
| [`Port.none_neutral`](../papers/reader-2027-01-03/Draft-R583/Contact.lean#L22) | `(a v : ℝ) (hv : 0 ≤ v) (cycles : ∀ n : ℕ, 0 ≤ a - (n:ℝ)*v) : v = 0` | — |
| [`Port.release`](../papers/reader-2027-01-03/Draft-R583/Contact.lean#L28) | `(w r norm : ℝ) (hw : w < 0) (hr : r < 1) (hn : 0 < norm) : 0 < -w * (1-r) * norm` | — |
| [`Port.autonomous`](../papers/reader-2027-01-03/Draft-R583/Contact.lean#L36) | `[DecidableEq ι] (H : M) (a : B) (step : H * single 1 0 (1:B) - single 1 0 (1:B) * H = single 1 0 a) (herm : H 1 0 = (H 0 1).conjTranspose) : H 0 1 = 0 ∧ H 1 0 = 0 ∧ H 1 1 = H 0 0 + a` | — |

## Draft-R583.Cycle

[Open `papers/reader-2027-01-03/Draft-R583/Cycle.lean`](../papers/reader-2027-01-03/Draft-R583/Cycle.lean) · 50 lines · [Study](../papers/reader-2027-01-03/Draft-R583/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R583/Cycle-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Cycle.unitary`](../papers/reader-2027-01-03/Draft-R583/Cycle.lean#L7) | `(R L : M) (hR : R.conjTranspose = R) (rr : R*R = 1 - L.conjTranspose*L - L*L.conjTranspose) (ll : L*L = 0) (rl : R*L = 0) (lr : L*R = 0) : (R + L + L.conjTranspose).conjTranspose * (R + L + L.conjTranspose) = 1` | — |
| [`Cycle.balance`](../papers/reader-2027-01-03/Draft-R583/Cycle.lean#L19) | `(H R L : M) (gap : ℝ) (hH : H.conjTranspose = H) (silent : R*H = H*R) (step : L*H-H*L=(gap:ℂ) • L) : (R+L+L.conjTranspose)*H - H*(R+L+L.conjTranspose) = (gap:ℂ) • (L-L.conjTranspose)` | — |
| [`Cycle.gain`](../papers/reader-2027-01-03/Draft-R583/Cycle.lean#L30) | `(H R L : M) (gap : ℝ) (hH : H.conjTranspose = H) (hR : R.conjTranspose = R) (rr : R*R = 1 - L.conjTranspose*L - L*L.conjTranspose) (ll : L*L = 0) (rl : R*L = 0) (lr : L*R = 0) (silent : R*H = H*R) (step : L*H-H*L=(gap:ℂ) • L)…` | — |

## Draft-R583.Omission

[Open `papers/reader-2027-01-03/Draft-R583/Omission.lean`](../papers/reader-2027-01-03/Draft-R583/Omission.lean) · 90 lines · [Argument](../papers/reader-2027-01-03/Draft-R583/Omission.md) · [Study](../papers/reader-2027-01-03/Draft-R583/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R583/Omission-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Omission.sandwich`](../papers/reader-2027-01-03/Draft-R583/Omission.lean#L9) | `(i j : Fin 2) (X : Q) : single i i (1:ℂ) * X * single j j 1 = X i j • single i j 1` | — |
| [`Omission.recover_unit`](../papers/reader-2027-01-03/Draft-R583/Omission.lean#L20) | `(A : Subalgebra ℂ Q) (p : ∀ i, single i i (1:ℂ) ∈ A) (X : Q) (hx : X ∈ A) (i j : Fin 2) (b : X i j ≠ 0) : single i j (1:ℂ) ∈ A` | — |
| [`Omission.all_units`](../papers/reader-2027-01-03/Draft-R583/Omission.lean#L29) | `(A : Subalgebra ℂ Q) (starClosed : ∀ X : Q, X ∈ A → X.conjTranspose ∈ A) (p : ∀ i, single i i (1:ℂ) ∈ A) (X : Q) (hx : X ∈ A) (i j : Fin 2) (ij : i ≠ j) (b : X i j ≠ 0) : ∀ a b, single a b (1:ℂ) ∈ A` | — |
| [`Omission.proper_diagonal`](../papers/reader-2027-01-03/Draft-R583/Omission.lean#L44) | `(A : Subalgebra ℂ Q) (starClosed : ∀ X : Q, X ∈ A → X.conjTranspose ∈ A) (p : ∀ i, single i i (1:ℂ) ∈ A) (miss : ∃ a b, single a b (1:ℂ) ∉ A) : ∀ X : Q, X ∈ A → ∀ i j, i ≠ j → X i j = 0` | — |
| [`Omission.support_iff`](../papers/reader-2027-01-03/Draft-R583/Omission.lean#L58) | `(D : Matrix (Bits ι) (Bits ι) ℂ) : (∀ i x y, x i = y i → D x y = 0) ↔ (∀ x y, y ≠ flip x → D x y = 0)` | — |
| [`Omission.stationary_support`](../papers/reader-2027-01-03/Draft-R583/Omission.lean#L75) | `[Fintype (Bits ι)] [DecidableEq (Bits ι)] (D : Matrix (Bits ι) (Bits ι) ℂ) (E : Bits ι → ℂ) (h : diagonal E * D = D * diagonal E) (x y : Bits ι) (nonzero : D x y ≠ 0) : E x = E y` | — |

## Draft-R583.Reload

[Open `papers/reader-2027-01-03/Draft-R583/Reload.lean`](../papers/reader-2027-01-03/Draft-R583/Reload.lean) · 65 lines · [Study](../papers/reader-2027-01-03/Draft-R583/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R583/Reload-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Reload.tail`](../papers/reader-2027-01-03/Draft-R583/Reload.lean#L8) | `(f w : ℕ → ℝ) (p : ℝ) (h0 : f 0 = 1) (hb : ∀ i, f i - f (i+1) ≤ w i * (1-p)) (d : ℕ) : 1 - f d ≤ (∑ j ∈ range d, w j) * (1-p)` | — |
| [`Reload.cap`](../papers/reader-2027-01-03/Draft-R583/Reload.lean#L17) | `(s p t : ℝ) (hs : 0 < s) (h : 1 - t ≤ s*(1-p)) : p ≤ (1 - 1/s) + t/s` | — |
| [`Reload.tight`](../papers/reader-2027-01-03/Draft-R583/Reload.lean#L23) | `(f w : ℕ → ℝ) (p : ℝ) (h0 : f 0 = 1) (hb : ∀ i, f i - f (i+1) ≤ w i * (1-p)) (d : ℕ) (eq : 1 - f d = (∑ j ∈ range d, w j) * (1-p)) (i : ℕ) (hi : i < d) : f i - f (i+1) = w i * (1-p)` | — |
| [`Reload.missing_mass`](../papers/reader-2027-01-03/Draft-R583/Reload.lean#L33) | `(s p t l a : ℝ) (hs : 0 < s) (ht' : 0 ≤ t) (ha : 0 ≤ a) (has : a ≤ s) (hl : 1-l ≤ a*(1-p)) (hu : l-t ≤ (s-a)*(1-p)) : \|l - (1-a/s)\| ≤ t + \|s*(1-p)-1\|` | — |
| [`Reload.gap_cost`](../papers/reader-2027-01-03/Draft-R583/Reload.lean#L47) | `(c x y w k a r : ℝ) (hk : 0 < k) (hw : Real.pi ≤ w) (hg : k*w ≤ c) (hx : a*Real.pi/2 ≤ x) (hy : r*a*Real.pi/2 ≤ y) : Real.pi*(k+(1+r)*a/2) ≤ c+x+y ∧ (c+x+y = Real.pi*(k+(1+r)*a/2) → w = Real.pi)` | — |

## Draft-R583.Selection

[Open `papers/reader-2027-01-03/Draft-R583/Selection.lean`](../papers/reader-2027-01-03/Draft-R583/Selection.lean) · 55 lines · [Argument](../papers/reader-2027-01-03/Draft-R583/Selection.md) · [Study](../papers/reader-2027-01-03/Draft-R583/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R583/Selection-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Selection.all_equal`](../papers/reader-2027-01-03/Draft-R583/Selection.lean#L6) | `{ι : Type*} [Fintype ι] (s x : ι → ℝ) (b : ℝ) (hs : ∀ i, 0 < s i) (hx : ∀ i, x i ≤ b) (eq : ∑ i, s i * x i = ∑ i, s i * b) (i : ι) : x i = b` | — |
| [`Selection.local_budget`](../papers/reader-2027-01-03/Draft-R583/Selection.lean#L16) | `{ι : Type*} [Fintype ι] (s x l : ι → ℝ) (hs : ∀ i, 0 < s i) (hx : ∀ i, l i ≤ x i) (i : ι) : x i - l i ≤ (∑ j, s j * (x j-l j)) / s i` | — |
| [`Selection.distinct_caps`](../papers/reader-2027-01-03/Draft-R583/Selection.lean#L23) | `(r : ℝ) (hr : 0 < r) (hr' : r < 1) (n : ℕ) : (1 - r^n) / (1 - r^(n+1)) < (1 - r^(n+1)) / (1 - r^(n+2))` | — |
| [`Selection.balanced`](../papers/reader-2027-01-03/Draft-R583/Selection.lean#L33) | `(a s : ℝ) (hs : s ≤ 1) (ha : 0 ≤ a) (hb : a ≤ 1) (h : 4*a*(1-a)*s=1) : a = 1/2 ∧ s=1` | — |
| [`Selection.weighted_minimum`](../papers/reader-2027-01-03/Draft-R583/Selection.lean#L43) | `{ι : Type*} [Fintype ι] (s x l : ι → ℝ) (hs : ∀ i, 0 < s i) (hx : ∀ i, l i ≤ x i) (eq : ∑ j, s j * x j = ∑ j, s j * l j) (i : ι) : x i = l i` | — |

## Draft-R584.Audit

[Open `papers/reader-2027-01-03/Draft-R584/Audit.lean`](../papers/reader-2027-01-03/Draft-R584/Audit.lean) · 85 lines · [Argument](../papers/reader-2027-01-03/Draft-R584/Audit.md) · [Study](../papers/reader-2027-01-03/Draft-R584/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R584/Audit-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Audit.clipped_telescope`](../papers/reader-2027-01-03/Draft-R584/Audit.lean#L7) | `(R : ℕ → ℝ) (v : ℕ → ℝ) (h0 : R 0 = 1) (h : ∀ j, R j - R (j+1) ≤ v j * (1-R 1)) (n : ℕ) : 1-R n ≤ (∑ j ∈ range n, v j)*(1-R 1)` | — |
| [`Audit.weighted_cap`](../papers/reader-2027-01-03/Draft-R584/Audit.lean#L13) | `(k p a d z K : ℝ) (ha : 0 < a) (hK : a*K=a-1) (h : 1-z ≤ a*(1-(k+p/d))) : k+p/d ≤ K+z/a` | — |
| [`Audit.split_loss`](../papers/reader-2027-01-03/Draft-R584/Audit.lean#L20) | `(k p v g y l o d z H K c : ℝ) (hd : 0 < d) : g - (y*k-o+l*p) + H*z = (g+o-K*v) + k*(v-y) + v*(K+c*z-k-p/d) + (v/d-l)*p + (H-v*c)*z` | — |
| [`Audit.tail_fee`](../papers/reader-2027-01-03/Draft-R584/Audit.lean#L26) | `(H J s loss gap : ℝ) (h : J < H) (hu : loss ≤ J*s) (hg : gap = H*s-loss) : s ≤ gap / (H-J)` | — |
| [`Audit.drift`](../papers/reader-2027-01-03/Draft-R584/Audit.lean#L32) | `(b e p k : ℝ) (hp : 0 ≤ p) (hk : p ≤ k) : (b-e)*p ≤ max (b-e) 0 * k` | — |
| [`Audit.effort`](../papers/reader-2027-01-03/Draft-R584/Audit.lean#L36) | `(m n k s u b e : ℝ) (hn : 0 < n) (hb : s ≤ m+(b-e)*u) (hu : 0 ≤ u) (hu' : u ≤ n*k) : s / n ≤ m/n + max (b-e) 0*k` | — |
| [`Audit.average`](../papers/reader-2027-01-03/Draft-R584/Audit.lean#L43) | `{ι : Type*} (s : Finset ι) (w d r : ι → ℝ) (h : ∀ i, 0 ≤ w i) (h' : ∀ i, (d i)^2 ≤ r i) : (∑ i ∈ s, w i*d i)^2 ≤ (∑ i ∈ s, w i)*(∑ i ∈ s, w i*r i)` | — |
| [`Audit.comparison`](../papers/reader-2027-01-03/Draft-R584/Audit.lean#L58) | `(m n z u t L b : ℝ) (hL : 0 ≤ L) (ht : 0 ≤ t) (hn : 0 < n) (hd : z^2 ≤ n*(L*(1+t))^2*u) (hr : u/n ≤ m/n+b) : z/n ≤ L*(1+t)*Real.sqrt (m/n+b)` | — |

## Draft-R584.Common

[Open `papers/reader-2027-01-03/Draft-R584/Common.lean`](../papers/reader-2027-01-03/Draft-R584/Common.lean) · 81 lines · [Argument](../papers/reader-2027-01-03/Draft-R584/Common.md) · [Study](../papers/reader-2027-01-03/Draft-R584/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R584/Common-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Common.transfer_price`](../papers/reader-2027-01-03/Draft-R584/Common.lean#L8) | `{ι : Type*} (s : Finset ι) (b w f : ι → ℝ) (c p L m W δ g : ℝ) (pos : ∀ i ∈ s, 0 ≤ b i) (tot : ∑ i ∈ s, b i = 1) (width : ∀ i ∈ s, w i ≤ W) (cap : ∀ i ∈ s, L * f i - m * w i ≤ g) (hp : p ≤ ∑ i ∈ s, b i * f i) (hc : (m-1)*W + ∑…` | — |
| [`Common.variance`](../papers/reader-2027-01-03/Draft-R584/Common.lean#L32) | `(s lo hi b : ℝ) (h : s ≤ (b-lo)*(hi-b)) : 4*s ≤ (hi-lo)^2` | — |
| [`Common.flip_average`](../papers/reader-2027-01-03/Draft-R584/Common.lean#L36) | `{ι : Type*} (s : Finset ι) (w flips : ι → ℝ) (b W q n p : ℝ) (hb : 0 ≤ b) (hw : ∀ i ∈ s, 0 ≤ w i) (hf : ∀ i ∈ s, flips i ≤ 2*b) (var : 4 * (∑ i ∈ s, w i) ≤ W^2) (d : 2*n*q*p ≤ ∑ i ∈ s, w i * flips i) : 4*n*q*p ≤ b*W^2` | — |
| [`Common.positive_order`](../papers/reader-2027-01-03/Draft-R584/Common.lean#L47) | `(b n q p W L c m : ℝ) (hn : 0 < n) (hq : 0 < q) (hp : 0 ≤ p) (h1 : p ≤ 1) (hm : 1 < m) (hW : 0 ≤ W) (hL : 0 < L) (cap : 4*n*q*p ≤ b*W^2) (hc : (m-1)*W ≤ c) (gain : 0 < L*p-c) : 4*n*q*(m-1)^2 < b*L^2` | — |
| [`Common.swap_gain`](../papers/reader-2027-01-03/Draft-R584/Common.lean#L71) | `(L m y f η d p c : ℝ) (hL : 0 ≤ L) (hp : (1-η)*f ≤ p) (hc : c ≤ m*y+d) : L*f-m*y-(L*f*η+d) ≤ L*p-c` | — |

## Draft-R584.Embedding

[Open `papers/reader-2027-01-03/Draft-R584/Embedding.lean`](../papers/reader-2027-01-03/Draft-R584/Embedding.lean) · 74 lines · [Study](../papers/reader-2027-01-03/Draft-R584/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R584/Embedding-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Embedding.shift`](../papers/reader-2027-01-03/Draft-R584/Embedding.lean#L9) | `(σ B : M) (r : ℂ) (h : σ*B = r • (B*σ)) (n : ℕ) : σ*B^n = r^n • (B^n * σ)` | — |
| [`Embedding.reverse`](../papers/reader-2027-01-03/Draft-R584/Embedding.lean#L18) | `(σ B : M) (r : ℝ) (hσ : σ.conjTranspose = σ) (h : σ*B = (r:ℂ) • (B*σ)) : B.conjTranspose * σ = (r:ℂ) • (σ*B.conjTranspose)` | — |
| [`Embedding.reversePow`](../papers/reader-2027-01-03/Draft-R584/Embedding.lean#L22) | `(σ B : M) (r : ℂ) (h : B * σ = r • (σ * B)) (n : ℕ) : B^n*σ = r^n • (σ * B^n)` | — |
| [`Embedding.row`](../papers/reader-2027-01-03/Draft-R584/Embedding.lean#L31) | `(σ B : M) (r : ℝ) (hr : 0 < r) (hσ : σ.conjTranspose = σ) (h : σ*B = (r:ℂ) • (B*σ)) (j : ℕ) : ((r:ℂ)^j)⁻¹ • (B.conjTranspose^j * (σ*(1-B.conjTranspose*B)) * B^j) = σ * (B.conjTranspose^j * B^j) - σ * (B.conjTranspose^(j+1) *…` | — |
| [`Embedding.comparison`](../papers/reader-2027-01-03/Draft-R584/Embedding.lean#L40) | `(σ B : M) (r : ℝ) (hr : 0 < r) (hσ : σ.conjTranspose = σ) (h : σ*B = (r:ℂ) • (B*σ)) (n : ℕ) : ∑ j ∈ range n, ((r:ℂ)^j)⁻¹ • (B.conjTranspose^j * (σ*(1-B.conjTranspose*B)) * B^j) = σ * (1 - B.conjTranspose^n * B^n)` | — |
| [`Embedding.mixed`](../papers/reader-2027-01-03/Draft-R584/Embedding.lean#L48) | `(σ B L : M) (r : ℝ) (hσ : σ.conjTranspose = σ) (h : σ*B = (r:ℂ) • (B*σ)) (hl : L*σ=σ*L) (i j : ℕ) (hne : (r:ℂ)^i ≠ (r:ℂ)^j) : (B.conjTranspose^i * (σ*L) * B^j).trace = 0` | — |

## Draft-R584.Network

[Open `papers/reader-2027-01-03/Draft-R584/Network.lean`](../papers/reader-2027-01-03/Draft-R584/Network.lean) · 63 lines · [Argument](../papers/reader-2027-01-03/Draft-R584/Network.md) · [Study](../papers/reader-2027-01-03/Draft-R584/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R584/Network-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Network.pole`](../papers/reader-2027-01-03/Draft-R584/Network.lean#L6) | `(z l d b : ℂ) (hz : z ≠ 0) (hp : 1+z ≠ 0) (hm : 1-z ≠ 0) (hl : l ≠ 0) (hd : d ≠ 0) : -(b*l*z/(1+z)^2) * (1+z⁻¹) / (d*l/(1-z)) = -(b/d)*((1-z)/(1+z))` | — |
| [`Network.no_cancel`](../papers/reader-2027-01-03/Draft-R584/Network.lean#L13) | `{ι : Type*} (s : Finset ι) (w a d t : ι → ℝ) (ne : s.Nonempty) (hw : ∀ i ∈ s, 0 < w i) (ha : ∀ i ∈ s, 0 < a i) (hd : ∀ i ∈ s, 0 < d i) (ht : ∀ i ∈ s, 0 < t i) : (∑ i ∈ s, -(w i * a i / d i) * t i) ≠ 0` | — |
| [`Network.no_extra_strings`](../papers/reader-2027-01-03/Draft-R584/Network.lean#L21) | `{ι : Type*} (s : Finset ι) (p x : ι → ℝ) (hp : ∀ i ∈ s, 0 < p i) (v : ℝ) (hv : v = 1) (eq : v/2 + ∑ i ∈ s, p i * (x i)^2 = 1/2) (i : ι) (hi : i ∈ s) : x i = 0` | — |
| [`Network.singleton`](../papers/reader-2027-01-03/Draft-R584/Network.lean#L30) | `(x y : ℂ) (hx : x ≠ 0) (h : x*y+y*x = 0) : y = 0` | — |
| [`Network.mismatch`](../papers/reader-2027-01-03/Draft-R584/Network.lean#L34) | `(a b s t m n : ℝ) (ha : a ≤ 1/2) (hb : b ≤ 1/2) (hs : 0 < s) (ht : 0 < t) (left : (m-1+a)*s = (n-b)*t) (right : (n-1+b)*t = (m-a)*s) : a = 1/2 ∧ b = 1/2` | — |
| [`Network.aggregate`](../papers/reader-2027-01-03/Draft-R584/Network.lean#L49) | `(m w p a c k : ℝ) (hw : 0 < w) (hk : 0 < k) (hp : 0 < p) (hp' : p < 1) (ha : a ≤ 1/2) (upper : c ≤ (m-1+(1+p)*k*a)*w) (lower : (m-1+k)*w ≤ c) : False` | — |

## Draft-R584.Record

[Open `papers/reader-2027-01-03/Draft-R584/Record.lean`](../papers/reader-2027-01-03/Draft-R584/Record.lean) · 53 lines · [Study](../papers/reader-2027-01-03/Draft-R584/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R584/Record-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`RecordBound.null_score`](../papers/reader-2027-01-03/Draft-R584/Record.lean#L12) | `(v : Fin 6 → ℝ) (h : v 1 ≤ 2*v 0) (k : v 4 ≤ 2*v 3) : score v ≤ 0` | — |
| [`RecordBound.oscillation`](../papers/reader-2027-01-03/Draft-R584/Record.lean#L17) | `(f g : Fin 6 → ℝ) (h : ∑ i, f i = ∑ i, g i) : score g - score f ≤ 3*dist f g` | — |
| [`RecordBound.sharp`](../papers/reader-2027-01-03/Draft-R584/Record.lean#L25) | `(v : Fin 6 → ℝ) (h : ∑ i, v i = 1) (u : v 1 ≤ 2*v 0) (w : v 4 ≤ 2*v 3) : dist ideal alternative = 7/93 ∧ 7/93 ≤ dist v alternative` | — |
| [`RecordBound.overlap`](../papers/reader-2027-01-03/Draft-R584/Record.lean#L34) | `: ∃ g : Fin 6 → ℝ, (∑ i, g i) = 1 ∧ (∀ i, 0 ≤ g i) ∧ dist ideal g = 7/186 ∧ dist g alternative = 7/186` | — |
| [`RecordBound.separation`](../papers/reader-2027-01-03/Draft-R584/Record.lean#L44) | `(u v δ : ℝ) (h : δ < 7/186) (hu : u ≤ 3*δ) (hv : 21/93 - 3*δ ≤ v) : u < v` | — |

## Draft-R584.Waiting

[Open `papers/reader-2027-01-03/Draft-R584/Waiting.lean`](../papers/reader-2027-01-03/Draft-R584/Waiting.lean) · 88 lines · [Argument](../papers/reader-2027-01-03/Draft-R584/Waiting.md) · [Study](../papers/reader-2027-01-03/Draft-R584/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R584/Waiting-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Waiting.read_nonneg`](../papers/reader-2027-01-03/Draft-R584/Waiting.lean#L14) | `(X σ : M) (pos : σ.PosSemidef) : 0 ≤ read X σ` | — |
| [`Waiting.add_branch`](../papers/reader-2027-01-03/Draft-R584/Waiting.lean#L17) | `(X A B σ : M) (r : ℝ) (eq : σ = A * σ * A.conjTranspose + (r:ℂ) • (B * σ * B.conjTranspose)) : read X σ = read (X*A) σ + r * read (X*B) σ` | — |
| [`Waiting.consecutive`](../papers/reader-2027-01-03/Draft-R584/Waiting.lean#L28) | `(A K B σ : M) (r : ℝ) (pos : σ.PosSemidef) (eq : σ = A * σ * A.conjTranspose + (r:ℂ) • (B * σ * B.conjTranspose)) (j : ℕ) : r * first K B σ (j+1) ≤ first K B σ j` | — |
| [`Waiting.sum_branches`](../papers/reader-2027-01-03/Draft-R584/Waiting.lean#L36) | `(X K B σ : M) (h : K.conjTranspose * K + B.conjTranspose * B = 1) : read (K*X) σ + read (B*X) σ = read X σ` | — |
| [`Waiting.telescope`](../papers/reader-2027-01-03/Draft-R584/Waiting.lean#L46) | `(K B σ : M) (h : K.conjTranspose * K + B.conjTranspose * B = 1) (n : ℕ) : ∑ j ∈ range n, first K B σ j = σ.trace.re - read (B^n) σ` | — |
| [`Waiting.unit_mass`](../papers/reader-2027-01-03/Draft-R584/Waiting.lean#L56) | `(K B σ : M) (h : K.conjTranspose * K + B.conjTranspose * B = 1) (tr : σ.trace.re = 1) (n : ℕ) (last : B^n = 0) : ∑ j ∈ range n, first K B σ j = 1` | — |
| [`Waiting.weights_nonneg`](../papers/reader-2027-01-03/Draft-R584/Waiting.lean#L65) | `(r : ℝ) (hr : 0 ≤ r) (f : ℕ → ℝ) (h : ∀ i, r * f (i+1) ≤ f i) (i : ℕ) : 0 ≤ weight r f i` | — |
| [`Waiting.recover`](../papers/reader-2027-01-03/Draft-R584/Waiting.lean#L69) | `(r : ℝ) (hr : 0 < r) (f : ℕ → ℝ) (j n : ℕ) (hj : j ≤ n) (hn : f n = 0) : (∑ i ∈ Ico j n, weight r f i) / r^j = f j` | — |

## Draft-R585.Balance

[Open `papers/reader-2027-01-03/Draft-R585/Balance.lean`](../papers/reader-2027-01-03/Draft-R585/Balance.lean) · 53 lines · [Argument](../papers/reader-2027-01-03/Draft-R585/Balance.md) · [Study](../papers/reader-2027-01-03/Draft-R585/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R585/Balance-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Balance.mono`](../papers/reader-2027-01-03/Draft-R585/Balance.lean#L6) | `(f : ℝ → ℝ) (hf : StrictMono f) (x y : ℝ) : 0 ≤ (x-y)*(f x-f y)` | — |
| [`Balance.spectrum`](../papers/reader-2027-01-03/Draft-R585/Balance.lean#L12) | `{ι : Type*} (s : Finset ι) (w x y : ι → ℝ) (f : ℝ → ℝ) (hf : StrictMono f) (hw : ∀ j ∈ s, 0 ≤ w j) (cancel : ∑ j ∈ s, w j * ((x j-y j)*(f (x j)-f (y j))) = 0) (i : ι) (hi : i ∈ s) (hp : 0 < w i) : x i = y i` | — |
| [`Balance.ratio`](../papers/reader-2027-01-03/Draft-R585/Balance.lean#L24) | `(p q r : ℝ) (hp : 0 < p) (hq : 0 < q) (hr : r*p=q) : (q-p)/(q+p) = (r-1)/(r+1)` | — |
| [`Balance.stability`](../papers/reader-2027-01-03/Draft-R585/Balance.lean#L30) | `(c x z e d : ℝ) (hc : 0 < c) (hx : 0 ≤ x) (lower : c*x^2 ≤ z) (upper : z ≤ d*e*x) : x = 0 ∨ x ≤ d*e/c` | — |
| [`Balance.slope`](../papers/reader-2027-01-03/Draft-R585/Balance.lean#L39) | `(x tail c z : ℝ) (hc : 0 < c) (h : 2*tail ≤ x) (hl : c*(x-tail) ≤ z) : c*x ≤ 2*z` | — |
| [`Balance.clock`](../papers/reader-2027-01-03/Draft-R585/Balance.lean#L43) | `(v a b c : ℝ) (hv : v ≠ 0) (h : a*v=c) (k : b*v=c) : a=b` | — |

## Draft-R585.Contact

[Open `papers/reader-2027-01-03/Draft-R585/Contact.lean`](../papers/reader-2027-01-03/Draft-R585/Contact.lean) · 35 lines · [Argument](../papers/reader-2027-01-03/Draft-R585/Contact.md) · [Study](../papers/reader-2027-01-03/Draft-R585/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R585/Contact-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Contact.odd_sum`](../papers/reader-2027-01-03/Draft-R585/Contact.lean#L7) | `(n : ℕ) : ∑ r ∈ range n, (2*r+1) = n^2` | — |
| [`Contact.coefficient`](../papers/reader-2027-01-03/Draft-R585/Contact.lean#L14) | `(n : ℕ) (a s d : ℝ) : (a/2)*(4*s)^n*d = (2*s)^n * (2:ℝ)^n * (a/2)*d` | — |
| [`Contact.volume`](../papers/reader-2027-01-03/Draft-R585/Contact.lean#L19) | `(a x b : ℝ) (p : a ≤ x+b) (q : x-b ≤ a) : \|a-x\| ≤ b` | — |
| [`Contact.uniform_five`](../papers/reader-2027-01-03/Draft-R585/Contact.lean#L24) | `(j : ℝ) : ((3:ℝ)/128)/2 * (4*(5*j))^5 * ((1:ℝ)/5)^5 = 12*j^5` | — |
| [`Contact.random_five`](../papers/reader-2027-01-03/Draft-R585/Contact.lean#L27) | `: ((3:ℝ)/8)*120*((1:ℝ)/5)^5 = 0.0144` | — |

## Draft-R585.Horizon

[Open `papers/reader-2027-01-03/Draft-R585/Horizon.lean`](../papers/reader-2027-01-03/Draft-R585/Horizon.lean) · 48 lines · [Argument](../papers/reader-2027-01-03/Draft-R585/Horizon.md) · [Study](../papers/reader-2027-01-03/Draft-R585/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R585/Horizon-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Horizon.series_tail`](../papers/reader-2027-01-03/Draft-R585/Horizon.lean#L5) | `{ι : Type*} (s : Finset ι) (c : ι → ℕ) (w : ι → ℝ) (D : ℕ) (h : ∀ i ∈ s, 0 ≤ w i) (hb : ∀ i ∈ s, D ≤ c i) : 2^D * ∑ i ∈ s, w i ≤ ∑ i ∈ s, (2:ℝ)^(c i) * w i` | — |
| [`Horizon.measurements`](../papers/reader-2027-01-03/Draft-R585/Horizon.lean#L12) | `(a b c e d : ℝ) (he : e ≤ 1) (hd : 0 ≤ d) (h : d ≤ e/8) (u : \|a-c\| ≤ 2*d+d^2) (v : \|b-c\| ≤ 2*d+d^2) : \|a-b\| ≤ e` | — |
| [`Horizon.flat_compare`](../papers/reader-2027-01-03/Draft-R585/Horizon.lean#L18) | `{ι : Type*} (s : Finset ι) (E p : ι → ℝ) (h : ∀ i ∈ s, ∀ j ∈ s, (E i-E j)*(p i-p j) ≤ 0) : (s.card:ℝ)*(∑ i ∈ s, E i*p i) ≤ (∑ i ∈ s, E i)*(∑ i ∈ s, p i)` | — |
| [`Horizon.cap`](../papers/reader-2027-01-03/Draft-R585/Horizon.lean#L30) | `{ι : Type*} (s : Finset ι) (E p u : ι → ℝ) (a : ℝ) (h : ∀ i ∈ s, 0 ≤ (E i-a)*(p i-u i)) (mass : ∑ i ∈ s, p i = ∑ i ∈ s, u i) : ∑ i ∈ s, E i*u i ≤ ∑ i ∈ s, E i*p i` | — |
| [`Horizon.accessible`](../papers/reader-2027-01-03/Draft-R585/Horizon.lean#L38) | `(g x y R M : ℝ) (h : x ≤ 2*g*R) (h' : y ≤ x) (h'' : M ≤ 1) (he : 0 ≤ y) : M*y ≤ 2*g*R` | — |

## Draft-R585.Switches

[Open `papers/reader-2027-01-03/Draft-R585/Switches.lean`](../papers/reader-2027-01-03/Draft-R585/Switches.lean) · 72 lines · [Argument](../papers/reader-2027-01-03/Draft-R585/Switches.md) · [Study](../papers/reader-2027-01-03/Draft-R585/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R585/Switches-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Switches.work`](../papers/reader-2027-01-03/Draft-R585/Switches.lean#L6) | `(a b c d : ℝ) (hc : c^2 = 1) : -(a+b+c+d) + (c*a+c*b+c+d) = -(a+b)*(1-c) ∧ (c=1 ∨ c= -1)` | — |
| [`Switches.separate`](../papers/reader-2027-01-03/Draft-R585/Switches.lean#L16) | `(a b c : ℝ) : (((a*c+b*c)/2 + (-(a+b)/2))/2) = -(a+b)*(1-c)/4` | — |
| [`Switches.witness`](../papers/reader-2027-01-03/Draft-R585/Switches.lean#L19) | `{ι : Type*} (s : Finset ι) (p a b c : ι → ℝ) (h : ∑ i ∈ s, p i = 1) : (∑ i ∈ s, p i * ((1+(((a i*c i+b i*c i)/2 + (-(a i+b i)/2))/2))/2)) = 1/2 + (∑ i ∈ s, p i * (-(a i+b i)*(1-c i)))/8` | — |
| [`Switches.local_ratio`](../papers/reader-2027-01-03/Draft-R585/Switches.lean#L28) | `: (139/200 + 5/200 : ℝ) = 4*(31/200+5/200) ∧ (16/41 + 4/41 : ℝ) = 4*(1/41+4/41)` | — |
| [`Switches.gains`](../papers/reader-2027-01-03/Draft-R585/Switches.lean#L32) | `: (4*(31/200-5/200) : ℝ) = 13/25 ∧ (4*(1/41-4/41) : ℝ) = -12/41 ∧ (1/2+(13/25)/8 : ℝ) = 113/200` | — |
| [`Switches.recurrence`](../papers/reader-2027-01-03/Draft-R585/Switches.lean#L37) | `(n : ℕ) (m : ℕ → ℝ) (t e : ℝ) (ht : 0 < t) (he : 0 ≤ e) (first : m 0 = 0) (last : m n = 0) (eq : ∀ j, 0 < j → j < n → \|m j - (t/(1+t^2))*(m (j-1)+m (j+1))\| ≤ e) (i : ℕ) (hi : i ≤ n) : (1-t)^2 * \|m i\| ≤ (1+t^2) * e` | — |

## Draft-R585.Visits

[Open `papers/reader-2027-01-03/Draft-R585/Visits.lean`](../papers/reader-2027-01-03/Draft-R585/Visits.lean) · 49 lines · [Study](../papers/reader-2027-01-03/Draft-R585/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R585/Visits-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Visits.parity_zero`](../papers/reader-2027-01-03/Draft-R585/Visits.lean#L7) | `{ι : Type*} [Fintype ι] (p : ι → ℝ) : ∑ i, (p i + -p i) = 0` | — |
| [`Visits.parity_odd`](../papers/reader-2027-01-03/Draft-R585/Visits.lean#L10) | `{ι : Type*} (s : Finset ι) (f g : ι → ℝ) (a d : ℝ) (change : ∀ i ∈ s, g i - f i = -a*d) : ∑ i ∈ s, f i - ∑ i ∈ s, g i = s.card * a*d` | — |
| [`Visits.full_gap`](../papers/reader-2027-01-03/Draft-R585/Visits.lean#L21) | `: (16:ℝ)*(3/128)*1 = 3/8` | — |
| [`Visits.timing`](../papers/reader-2027-01-03/Draft-R585/Visits.lean#L23) | `{ι : Type*} (s : Finset ι) (loss : ι → ℝ) (hc : s.card = 10) (bound : ∀ i ∈ s, loss i ≤ 3.2*0.1^2/2) : 0.84 ≤ Real.exp (-(∑ i ∈ s, loss i))` | — |
| [`Visits.margins`](../papers/reader-2027-01-03/Draft-R585/Visits.lean#L32) | `(g x y d : ℝ) (low : 0.84 ≤ d) (h : \|g - 1/2\| ≤ 0.023) (small : \|x-g\| ≤ 0.01) (large : \|y-(g+3/8*d)\| ≤ 0.01) : x ≤ 0.54 ∧ 0.77 ≤ y` | — |
| [`Visits.trace_product`](../papers/reader-2027-01-03/Draft-R585/Visits.lean#L38) | `(Q U F : ℂ) (q : Q = U * F) : star Q * Q = (star U * U) * (star F * F)` | — |

## Draft-R586.RecordLaw

[Open `papers/reader-2027-01-03/Draft-R586/RecordLaw.lean`](../papers/reader-2027-01-03/Draft-R586/RecordLaw.lean) · 86 lines · [Study](../papers/reader-2027-01-03/Draft-R586/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R586/RecordLaw-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`RecordLaw.projection`](../papers/reader-2027-01-03/Draft-R586/RecordLaw.lean#L8) | `{ι V : Type*} [Fintype ι] [AddCommGroup V] [Module ℝ V] (g : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (faith : ∀ z, g z z = 0 → z = 0) (sym : ∀ v w, g v w = g w v) (p : ι → V) (x : V) (unit : g x x = 1) (coords : ∀ i, g (p i) (∑ j, g (p j) x • p j)…` | — |
| [`RecordLaw.noEarlier`](../papers/reader-2027-01-03/Draft-R586/RecordLaw.lean#L44) | `(u : ℕ → ℝ) (d n : ℕ) (h : ∀ k < d, u k = 0) (hn : n < 2*d) : echo u n = 0` | — |
| [`RecordLaw.first`](../papers/reader-2027-01-03/Draft-R586/RecordLaw.lean#L53) | `(u : ℕ → ℝ) (d : ℕ) (h : ∀ k < d, u k = 0) : echo u (2*d) = (-1:ℝ)^d * (u d)^2` | — |
| [`RecordLaw.detects`](../papers/reader-2027-01-03/Draft-R586/RecordLaw.lean#L67) | `{ι : Type*} [Fintype ι] (u : ι → ℕ → ℝ) (d : ℕ) (h : ∀ i, ∀ k < d, u i k = 0) (a : ι) (ha : u a d ≠ 0) : (∀ n < 2*d, (∑ i, echo (u i) n) = 0) ∧ (∑ i, echo (u i) (2*d)) ≠ 0` | — |

## Draft-R586.Steps

[Open `papers/reader-2027-01-03/Draft-R586/Steps.lean`](../papers/reader-2027-01-03/Draft-R586/Steps.lean) · 60 lines · [Study](../papers/reader-2027-01-03/Draft-R586/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R586/Steps-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Steps.echo`](../papers/reader-2027-01-03/Draft-R586/Steps.lean#L6) | `{ι : Type*} (s : Finset ι) (x : ι → ℝ) (d : ℕ) : (∑ i ∈ s, ((-1:ℝ)^d*x i)*(x i)) = (-1:ℝ)^d * ∑ i ∈ s, (x i)^2` | — |
| [`Steps.survives`](../papers/reader-2027-01-03/Draft-R586/Steps.lean#L14) | `{ι : Type*} (s : Finset ι) (x : ι → ℝ) (i : ι) (hi : i ∈ s) (h : x i ≠ 0) : 0 < ∑ j ∈ s, (x j)^2` | — |
| [`Steps.odd_overlap`](../papers/reader-2027-01-03/Draft-R586/Steps.lean#L19) | `(u : ℝ) : 1/3*((1-u)/2)+2/3*(1-(1-u)/2) = (1 - (-1/3)*u)/2` | — |
| [`Steps.masks`](../papers/reader-2027-01-03/Draft-R586/Steps.lean#L22) | `(a b : ℝ) : (-(a+b)/2 + 3*(a+b/3)/2 = a) ∧ (3*(a+b)/2 - 3*(a+b/3)/2 = b)` | — |
| [`Steps.detect`](../papers/reader-2027-01-03/Draft-R586/Steps.lean#L27) | `(v u x : ℝ) (h : v = u + x) (hx : 0 < x) : u < v` | — |
| [`Steps.missing`](../papers/reader-2027-01-03/Draft-R586/Steps.lean#L30) | `{ι : Type*} (s : Finset ι) (v : ι → ℝ) (h : ∀ i ∈ s, 0 ≤ v i) (cancel : ∑ j ∈ s, v j = 0) (i : ι) (hi : i ∈ s) : v i = 0` | — |
| [`Steps.leakage`](../papers/reader-2027-01-03/Draft-R586/Steps.lean#L34) | `{ι : Type*} (s : Finset ι) (w m : ι → ℝ) (hw : ∀ i ∈ s, 0 ≤ w i) (hm : ∀ i ∈ s, 1 ≤ m i) : ∑ i ∈ s, w i ≤ (∑ i ∈ s, 2*m i*w i)/2` | — |
| [`Steps.hidden_count`](../papers/reader-2027-01-03/Draft-R586/Steps.lean#L42) | `: (1+10+30+40+25+6:ℕ) = 112 ∧ (1+2+1:ℕ) = 4` | — |
| [`Steps.separating`](../papers/reader-2027-01-03/Draft-R586/Steps.lean#L45) | `(a b x y : ℝ) (hs : a^2+b^2=5/4) (hu : a*x+b*y=0) (hv : b*x-a*y=0) : x=0 ∧ y=0` | — |

## Draft-R586.Three

[Open `papers/reader-2027-01-03/Draft-R586/Three.lean`](../papers/reader-2027-01-03/Draft-R586/Three.lean) · 57 lines · [Argument](../papers/reader-2027-01-03/Draft-R586/Three.md) · [Study](../papers/reader-2027-01-03/Draft-R586/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R586/Three-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Three.interrupt`](../papers/reader-2027-01-03/Draft-R586/Three.lean#L10) | `(a b : R) (ha : a*a=1) (hb : b*b=1) : twice a (a+b*a*b) = (twice a b)^2` | — |
| [`Three.central`](../papers/reader-2027-01-03/Draft-R586/Three.lean#L20) | `(a b : R) (ha : a*a=1) : a * twice a b = twice a b * a` | — |
| [`Three.compression`](../papers/reader-2027-01-03/Draft-R586/Three.lean#L26) | `(a b : R) (ha : a*a=1) : (1+a)*b*(1+a) = (1+a)*twice a b` | — |
| [`Three.rotation`](../papers/reader-2027-01-03/Draft-R586/Three.lean#L33) | `(a b c : R) : a*b*c-c*(a*b) = a*(twice b c) - twice a c*b` | — |
| [`Three.variance`](../papers/reader-2027-01-03/Draft-R586/Three.lean#L40) | `(r g : ℝ) : r - 2*g*g + g*g = r - g^2` | — |
| [`Three.bound`](../papers/reader-2027-01-03/Draft-R586/Three.lean#L43) | `(x e h : ℝ) (hb : x^2 ≤ h + e*x) : x^2 ≤ 2*h+e^2` | — |
| [`Three.opposite`](../papers/reader-2027-01-03/Draft-R586/Three.lean#L47) | `(x : ℝ) (h : x^2=1) : ((1+x)/2)^2+((1-x)/2)^2 = 1` | — |

## Draft-R587.Common

[Open `papers/reader-2027-01-03/Draft-R587/Common.lean`](../papers/reader-2027-01-03/Draft-R587/Common.lean) · 147 lines · [Study](../papers/reader-2027-01-03/Draft-R587/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R587/Common-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Common.other_class`](../papers/reader-2027-01-03/Draft-R587/Common.lean#L7) | `{ι κ : Type*} (R : Finset ι) (phase : ι → κ) (mixed : ∃ a ∈ R, ∃ b ∈ R, phase a ≠ phase b) (i : ι) : ∃ j ∈ R, phase i ≠ phase j` | — |
| [`Common.diameter_two`](../papers/reader-2027-01-03/Draft-R587/Common.lean#L16) | `{ι κ : Type*} (R : Finset ι) (phase : ι → κ) (d : ι → ι → ℕ) (tri : ∀ i k j, d i j ≤ d i k + d k j) (mixed : ∃ a ∈ R, ∃ b ∈ R, phase a ≠ phase b) (edge : ∀ i ∈ R, ∀ j ∈ R, phase i ≠ phase j → d i j ≤ 1) (i j : ι) (hi : i ∈ R)…` | — |
| [`Common.diameter_four`](../papers/reader-2027-01-03/Draft-R587/Common.lean#L28) | `{ι κ : Type*} (R S : Finset ι) (f g : ι → κ) (d : ι → ι → ℕ) (tri : ∀ i k j, d i j ≤ d i k + d k j) (mf : ∃ a ∈ R, ∃ b ∈ R, f a ≠ f b) (mg : ∃ a ∈ S, ∃ b ∈ S, g a ≠ g b) (ef : ∀ i ∈ R, ∀ j ∈ R, f i ≠ f j → d i j ≤ 1) (eg : ∀ i…` | — |
| [`Common.square_product`](../papers/reader-2027-01-03/Draft-R587/Common.lean#L40) | `{K : Type*} [CommGroup K] (a b c d w x y z : K) : ((a*w)*(d*z))/((b*x)*(c*y)) = ((a*d)/(b*c))*((w*z)/(x*y))` | — |
| [`Common.quarter`](../papers/reader-2027-01-03/Draft-R587/Common.lean#L46) | `{K : Type*} [Group K] [DecidableEq K] (a b c d : K) (h : a*d ≠ b*c) : (1:ℝ)/4 ≤ ((if a = 1 then 0 else 1) + (if b = 1 then 0 else 1) + (if c = 1 then 0 else 1) + (if d = 1 then 0 else 1))/4` | — |
| [`Common.half_per_square`](../papers/reader-2027-01-03/Draft-R587/Common.lean#L53) | `{K : Type*} [Group K] (z a b : K) (h : a ≠ b) (p q r s : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q) (hr : 0 ≤ r) (hs : 0 ≤ s) (ha : z*a ≠ 1 → 1/4 ≤ p ∧ 1/4 ≤ q) (hb : z*b ≠ 1 → 1/4 ≤ r ∧ 1/4 ≤ s) : 1/2 ≤ p + q + r + s` | — |
| [`Common.circle_orthogonal`](../papers/reader-2027-01-03/Draft-R587/Common.lean#L64) | `(x y a b c d : ℝ) (h0 : x^2+y^2=1) (h1 : (x+a)^2+(y+b)^2=1) (h2 : (x+c)^2+(y+d)^2=1) (h3 : (x+a+c)^2+(y+b+d)^2=1) : a*c+b*d=0` | — |
| [`Common.independent_pair`](../papers/reader-2027-01-03/Draft-R587/Common.lean#L71) | `(a b c d : ℝ) (hu : 0 < a^2+b^2) (hv : 0 < c^2+d^2) (ho : a*c+b*d=0) : a*d-b*c ≠ 0` | — |
| [`Common.two_increments`](../papers/reader-2027-01-03/Draft-R587/Common.lean#L79) | `{ι : Type*} (s : Finset ι) (x y : ι → ℝ) (nz : ∀ i ∈ s, 0 < x i ^ 2 + y i ^ 2) (orth : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → x i*x j + y i*y j = 0) : s.card ≤ 2` | — |
| [`Common.slice_capacity`](../papers/reader-2027-01-03/Draft-R587/Common.lean#L95) | `{ι : Type*} (s : Finset ι) (x y : ι → ℝ) (a b : ℝ) (nz : ∀ i ∈ s, 0 < x i ^ 2 + y i ^ 2) (base : a^2 + b^2 = 1) (single : ∀ i ∈ s, (a+x i)^2 + (b+y i)^2 = 1) (pair : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → (a+x i+x j)^2 + (b+y i+y j)^2 = 1)…` | — |
| [`Common.row_capacity`](../papers/reader-2027-01-03/Draft-R587/Common.lean#L106) | `{σ ρ : Type*} [DecidableEq ρ] (Ω : Finset σ) (R : Finset ρ) (w : σ → ℝ) (active : σ → Finset ρ) (hw : ∀ s ∈ Ω, 0 ≤ w s) (total : ∑ s ∈ Ω, w s = 1) (cap : ∀ s ∈ Ω, (active s).card ≤ 2) : ∑ r ∈ R, ∑ s ∈ Ω, w s * (if r ∈ active s…` | — |
| [`Common.square_budget`](../papers/reader-2027-01-03/Draft-R587/Common.lean#L124) | `{ι ρ : Type*} (V : Finset ι) (R : Finset ρ) (f : ι → ρ → ℝ) (row : ∀ i ∈ V, ∑ r ∈ R, f i r ≤ 2) (col : ∀ r ∈ R, 1/2 ≤ ∑ i ∈ V, f i r) : R.card ≤ 4 * V.card` | — |

## Draft-R587.Signal

[Open `papers/reader-2027-01-03/Draft-R587/Signal.lean`](../papers/reader-2027-01-03/Draft-R587/Signal.lean) · 62 lines · [Study](../papers/reader-2027-01-03/Draft-R587/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R587/Signal-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Signal.interrupted`](../papers/reader-2027-01-03/Draft-R587/Signal.lean#L9) | `(a b : R) (ha : a*a=1) (hb : b*b=1) : a*(a-b*a*b)+(a-b*a*b)*a = (a-b*a*b)*(a-b*a*b)` | — |
| [`Signal.commute`](../papers/reader-2027-01-03/Draft-R587/Signal.lean#L21) | `(a b : R) (hb : b*b=1) : a-b*a*b=0 ↔ a*b=b*a` | — |
| [`Signal.inner_step`](../papers/reader-2027-01-03/Draft-R587/Signal.lean#L32) | `(s f g : R) (hs : g*s=s*g) : g*(f*s)-(f*s)*g = (g*f-f*g)*s` | — |
| [`Signal.route`](../papers/reader-2027-01-03/Draft-R587/Signal.lean#L38) | `(a b c d x y z w : ℂ) (he : a*b=c*d) (ha : a ≠ 0) (hb : b ≠ 0) : (a*b*(y-x) - c*d*(w-z) = 0) ↔ x+w=y+z` | — |
| [`Signal.two_delays`](../papers/reader-2027-01-03/Draft-R587/Signal.lean#L49) | `(a b h e f : ℝ) (hn : h ≠ 0) : (4*(a+b*h^2+e) - (a+b*(2*h)^2+f))/3 = a+(4*e-f)/3 ∧ ((a+b*(2*h)^2+f)-(a+b*h^2+e))/(3*h^2)=b+(f-e)/(3*h^2)` | — |

## Draft-R588.Perfect

[Open `papers/reader-2027-01-03/Draft-R588/Perfect.lean`](../papers/reader-2027-01-03/Draft-R588/Perfect.lean) · 76 lines · [Study](../papers/reader-2027-01-03/Draft-R588/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R588/Perfect-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Perfect.orthogonal`](../papers/reader-2027-01-03/Draft-R588/Perfect.lean#L15) | `: ∀ s x y : Bool, plus (times (conjP (unit s false x)) (unit s false y)) (times (conjP (unit s true x)) (unit s true y)) = if x = y then ((4,0):C) else ((0,0):C)` | — |
| [`Perfect.exhaustive`](../papers/reader-2027-01-03/Draft-R588/Perfect.lean#L29) | `: ∀ s a b c d p : Bool, weight (signal s a b c d p) = if xor (xor (xor a b) p) (xor c d) = (!s) then 64 else 0` | — |
| [`Perfect.resolved`](../papers/reader-2027-01-03/Draft-R588/Perfect.lean#L34) | `: ∀ s x u y : Bool, weight (route s x u y) = 4` | — |
| [`Perfect.pathSquare`](../papers/reader-2027-01-03/Draft-R588/Perfect.lean#L37) | `(z w : C) : weight (times z w) = weight z * weight w` | — |
| [`Perfect.resolvedPair`](../papers/reader-2027-01-03/Draft-R588/Perfect.lean#L41) | `(s a b c d u v : Bool) : weight (path s a b c d u v) = 16` | — |
| [`Perfect.productAngle`](../papers/reader-2027-01-03/Draft-R588/Perfect.lean#L45) | `(x : ℝ) : 1 - 4/27*(1-x^2)*(2-2*x)^2 = (2*x+1)^2 * (4*x^2-12*x+11)/27` | — |
| [`Perfect.peak`](../papers/reader-2027-01-03/Draft-R588/Perfect.lean#L48) | `(x : ℝ) : 4/27*(1-x^2)*(2-2*x)^2 = 1 ↔ x = -1/2` | — |
| [`Perfect.retained`](../papers/reader-2027-01-03/Draft-R588/Perfect.lean#L63) | `(p d q e : ℝ) (hp : 0 < p) : q ≤ (1+p*min d e)/2 ↔ (2*q-1)/p ≤ d ∧ (2*q-1)/p ≤ e` | — |

## Draft-R588.Radius

[Open `papers/reader-2027-01-03/Draft-R588/Radius.lean`](../papers/reader-2027-01-03/Draft-R588/Radius.lean) · 65 lines · [Study](../papers/reader-2027-01-03/Draft-R588/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R588/Radius-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`LocalRadius.noDouble`](../papers/reader-2027-01-03/Draft-R588/Radius.lean#L7) | `(i j : ℕ) (h : i%2 = j%2) (h₁ : i ≤ j+1) (h₂ : j ≤ i+1) : i=j` | — |
| [`LocalRadius.restored`](../papers/reader-2027-01-03/Draft-R588/Radius.lean#L11) | `(n : ℕ) (h : 0<n) (e : Even n) : 2≤n` | — |
| [`LocalRadius.shellCount`](../papers/reader-2027-01-03/Draft-R588/Radius.lean#L16) | `(r m : ℕ) (charges : ℕ → Finset ℕ) (access : ∀ j ∈ range (r/2+1), charges j ⊆ range m) (disjoint : ∀ j ∈ range (r/2+1), ∀ k ∈ range (r/2+1), j ≠ k → Disjoint (charges j) (charges k)) (funded : ∀ j ∈ range (r/2+1), (if 2*j = r…` | — |
| [`LocalRadius.diameter`](../papers/reader-2027-01-03/Draft-R588/Radius.lean#L44) | `{ι : Type*} (d : ι → ι → ℕ) (tri : ∀ a b c, d a c ≤ d a b+d b c) (l : ℕ) (x i p q j y : ι) (h1 : d x i ≤ l) (h2 : d i p ≤ l) (edge : d p q ≤ 1) (h3 : d q j ≤ l) (h4 : d j y ≤ l) : d x y ≤ 4*l+1` | — |
| [`LocalRadius.flux`](../papers/reader-2027-01-03/Draft-R588/Radius.lean#L54) | `(a b : ℂ) (ha : a ≠ 0) (hb : b ≠ 0) (h : a*b = -(b*a)) : False` | — |

## Draft-R588.Readers

[Open `papers/reader-2027-01-03/Draft-R588/Readers.lean`](../papers/reader-2027-01-03/Draft-R588/Readers.lean) · 81 lines · [Argument](../papers/reader-2027-01-03/Draft-R588/Readers.md) · [Study](../papers/reader-2027-01-03/Draft-R588/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R588/Readers-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Parity.sharedBit`](../papers/reader-2027-01-03/Draft-R588/Readers.lean#L13) | `(a b c d : Bool) (h : a.toNat + b.toNat = c.toNat + d.toNat) (x : xor a c = true) (y : xor a d = true) : False` | — |
| [`Parity.missedBit`](../papers/reader-2027-01-03/Draft-R588/Readers.lean#L19) | `(a b : Bool) (h : ¬(a=true ∧ b=true)) : (xor a b).toNat = a.toNat + b.toNat` | — |
| [`Parity.needed`](../papers/reader-2027-01-03/Draft-R588/Readers.lean#L28) | `(hp : separatesPairs q) : intersects q` | — |
| [`Parity.enough`](../papers/reader-2027-01-03/Draft-R588/Readers.lean#L42) | `(hp : intersects q) : separatesPairs q` | — |
| [`Parity.criterion`](../papers/reader-2027-01-03/Draft-R588/Readers.lean#L73) | `: separatesPairs q ↔ intersects q` | — |

## Draft-R589.Echo

[Open `papers/reader-2027-01-03/Draft-R589/Echo.lean`](../papers/reader-2027-01-03/Draft-R589/Echo.lean) · 59 lines · [Argument](../papers/reader-2027-01-03/Draft-R589/Echo.md) · [Study](../papers/reader-2027-01-03/Draft-R589/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R589/Echo-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Echo.anchor`](../papers/reader-2027-01-03/Draft-R589/Echo.lean#L4) | `(y : ℝ) (large : 1<y) (race : 4*y^3-3*y=(2*y^2-1)^2) : 4*y^3-4*y-1=0` | — |
| [`Echo.one_anchor`](../papers/reader-2027-01-03/Draft-R589/Echo.lean#L9) | `(x y : ℝ) (hx : 1<x) (hy : 1<y) (a : 4*x^3-4*x-1=0) (b : 4*y^3-4*y-1=0) : x=y` | — |
| [`Echo.square_norm`](../papers/reader-2027-01-03/Draft-R589/Echo.lean#L19) | `(a b c : ℚ) : N (a^2+b*c/2) (2*a*b+2*b*c+c^2/4) (b^2+2*a*c+c^2) = N a b c ^2` | — |
| [`Echo.obstruction`](../papers/reader-2027-01-03/Draft-R589/Echo.lean#L24) | `(q : ℚ) : q^2 ≠ 85/4` | — |
| [`Echo.no_root`](../papers/reader-2027-01-03/Draft-R589/Echo.lean#L33) | `(a b c : ℚ) (u : a^2+b*c/2=1) (v : 2*a*b+2*b*c+c^2/4=1) (w : b^2+2*a*c+c^2=4) : False` | — |
| [`Echo.ratio (Draft-R589.Echo)`](../papers/reader-2027-01-03/Draft-R589/Echo.lean#L40) | `(y : ℝ) (a : 4*y^3-4*y-1=0) : ((2*y^2-1)*y)^2-1 = (y^2-1)*(4*y^2+y+1)` | — |
| [`Echo.bracket`](../papers/reader-2027-01-03/Draft-R589/Echo.lean#L45) | `(g : ℝ → ℝ) (mono : Monotone g) (x u v b : ℝ) (l : u ≤ x) (r : x ≤ v) (h : v-u ≤ b) (a : g u = u + g 0) (c : g v = v + g 0) : \|g x - (x+g 0)\| ≤ b` | — |

## Draft-R589.Pointer

[Open `papers/reader-2027-01-03/Draft-R589/Pointer.lean`](../papers/reader-2027-01-03/Draft-R589/Pointer.lean) · 88 lines · [Argument](../papers/reader-2027-01-03/Draft-R589/Pointer.md) · [Study](../papers/reader-2027-01-03/Draft-R589/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R589/Pointer-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Pointer.square`](../papers/reader-2027-01-03/Draft-R589/Pointer.lean#L19) | `(a z B c : ℝ) : H a z B c * H a z B c = L a z B c • (1 : M) + D a z B c` | — |
| [`Pointer.split`](../papers/reader-2027-01-03/Draft-R589/Pointer.lean#L25) | `(a z B c : ℝ) : D a z B c * D a z B c = R a z B c • (1 : M)` | — |
| [`Pointer.anti`](../papers/reader-2027-01-03/Draft-R589/Pointer.lean#L31) | `(a z B c : ℝ) : D a z B c * J = -(J * D a z B c)` | — |
| [`Pointer.flip`](../papers/reader-2027-01-03/Draft-R589/Pointer.lean#L37) | `(a z B c : ℝ) : D a z B c * J * D a z B c = - (R a z B c • J)` | — |
| [`Pointer.parameters`](../papers/reader-2027-01-03/Draft-R589/Pointer.lean#L41) | `(a d b B c x : ℝ) (ha : a^2=2*x/3) (hd : d^2=x/3) (hb : b^2+x=19/8) (hdb : d*b= -5/8) (hs : B^2+c^2=11/8) (hp : x*B^2=189/128) : L a (b+d) B c=5/2 ∧ R a (b+d) B c=9/4 ∧ L (-a) (b-d) B c=5 ∧ R (-a) (b-d) B c=16` | — |
| [`Pointer.plus_phase`](../papers/reader-2027-01-03/Draft-R589/Pointer.lean#L62) | `(y : ℝ) (h : (y^2-5/2)^2=9/4) : Real.sin (y*Real.pi)=0 ∧ Real.cos (y*Real.pi)=(y^2-5/2)/(3/2)` | — |
| [`Pointer.minus_phase`](../papers/reader-2027-01-03/Draft-R589/Pointer.lean#L71) | `(y : ℝ) (h : (y^2-5)^2=16) : Real.sin (y*Real.pi)=0 ∧ Real.cos (y*Real.pi)= -1` | — |

## Draft-R589.Reversal

[Open `papers/reader-2027-01-03/Draft-R589/Reversal.lean`](../papers/reader-2027-01-03/Draft-R589/Reversal.lean) · 92 lines · [Study](../papers/reader-2027-01-03/Draft-R589/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R589/Reversal-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Reversal.symm`](../papers/reader-2027-01-03/Draft-R589/Reversal.lean#L11) | `(f : V → ℝ) (u x : V) : gap f u x = gap f x u` | — |
| [`Reversal.cocycle`](../papers/reader-2027-01-03/Draft-R589/Reversal.lean#L16) | `(f : V → ℝ) (u v x : V) : gap f (u+v) x = gap f u (v+x) - gap f u v + gap f v x` | — |
| [`Reversal.propagate`](../papers/reader-2027-01-03/Draft-R589/Reversal.lean#L28) | `{f g : V → ℝ} (hf : f 0=0) (hg : g 0=0) {S : Set V} (hyp : ∀ u ∈ S, localRule f g u) (u : V) (hu : u ∈ Submodule.span ℝ S) : localRule f g u` | — |
| [`Reversal.unique`](../papers/reader-2027-01-03/Draft-R589/Reversal.lean#L53) | `{f g : V → ℝ} (hf : f 0=0) (hg : g 0=0) {S : Set V} (hyp : ∀ u ∈ S, localRule f g u) (full : Submodule.span ℝ S = ⊤) (f2 : ∀ u, f (u+u) = 4 * f u) (g2 : ∀ u, g (u+u) = 4 * g u) : f=g ∧ ∀ u, ∃ a : V →ₗ[ℝ] ℝ, (∀ x, gap f u x =…` | — |
| [`Reversal.mixed (Draft-R589.Reversal)`](../papers/reader-2027-01-03/Draft-R589/Reversal.lean#L80) | `(a b u v : ℝ) (ha : a<1) (hb : b<1) (diag : a/(1-a)=b/(1-b)) (crossEq : u/(1-a)=v/(1-b)) : a=b ∧ u=v` | — |

## Draft-R589.Witness

[Open `papers/reader-2027-01-03/Draft-R589/Witness.lean`](../papers/reader-2027-01-03/Draft-R589/Witness.lean) · 49 lines · [Study](../papers/reader-2027-01-03/Draft-R589/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R589/Witness-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Witness.triangle_budget`](../papers/reader-2027-01-03/Draft-R589/Witness.lean#L7) | `{A B C D : Type*} [PseudoMetricSpace A] [PseudoMetricSpace B] [PseudoMetricSpace C] [PseudoMetricSpace D] (read : A → B) (erase : A → C) (out : B → D) (x y u v : A) (δ η : ℝ) (nearX : dist x u ≤ δ) (nearY : dist y v ≤ δ) (ce :…` | — |
| [`Witness.overlap`](../papers/reader-2027-01-03/Draft-R589/Witness.lean#L23) | `(q : ℝ) (lo : 99098158/100000000 ≤ q) : 1-q^2 ≤ (135/1000:ℝ)^2` | — |
| [`Witness.window`](../papers/reader-2027-01-03/Draft-R589/Witness.lean#L27) | `(d a b : ℝ) (hd : d ≤ 135/1000) (ha : a ≤ 4/1000) (hb : b ≤ 1/1000) : d+a+b ≤ 14/100` | — |
| [`Witness.survival`](../papers/reader-2027-01-03/Draft-R589/Witness.lean#L31) | `(d e : ℝ) (hn : 0 ≤ d) (hd : d ≤ 14/100) (he : e ≤ d^2) : 9804/10000 ≤ 1-e` | — |
| [`Witness.must_keep`](../papers/reader-2027-01-03/Draft-R589/Witness.lean#L35) | `(d q η : ℝ) (hd : d ≤ 14/100) (hel : q ≤ (1+η+4*d)/2) (want : 9/10 ≤ q) : 24/100 ≤ η` | — |
| [`Witness.erased`](../papers/reader-2027-01-03/Draft-R589/Witness.lean#L40) | `(d q : ℝ) (hd : d ≤ 14/100) (hel : q ≤ (1+4*d)/2) : q ≤ 78/100` | — |

## Draft-R590.Angles

[Open `papers/reader-2027-01-03/Draft-R590/Angles.lean`](../papers/reader-2027-01-03/Draft-R590/Angles.lean) · 51 lines · [Study](../papers/reader-2027-01-03/Draft-R590/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R590/Angles-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`EchoAngle.transfer`](../papers/reader-2027-01-03/Draft-R590/Angles.lean#L5) | `(u v slope : ℝ) (hu : u ≠ 0) (hv : v ≠ 0) : (v*slope*u) / (v*u) = slope` | — |
| [`EchoAngle.flat`](../papers/reader-2027-01-03/Draft-R590/Angles.lean#L9) | `(a b c s : ℝ) (hs : c^2 - s^2 = 1) : (b*c-a)^2 - (b*s)^2 = a^2+b^2-2*a*b*c ∧ (b-a*c)^2 - (a*s)^2 = a^2+b^2-2*a*b*c` | — |
| [`EchoAngle.first_variation`](../papers/reader-2027-01-03/Draft-R590/Angles.lean#L16) | `(a b c s l K H Ha Hb : ℝ) (hl : l ≠ 0) (h0 : l^2=a^2+b^2-2*a*b*c) (hh : 6*l*H=K*s^2*a^2*b^2) (h1 : l^2*Ha+(a-b*c)*H=K*s^2*a*b^2*l/3) (h2 : l^2*Hb+(b-a*c)*H=K*s^2*a^2*b*l/3) : a*Ha+b*Hb=3*H` | — |
| [`EchoAngle.defect`](../papers/reader-2027-01-03/Draft-R590/Angles.lean#L24) | `(a b s l K H Ha Hb beta gamma : ℝ) (ha : a ≠ 0) (hb : b ≠ 0) (hs : s ≠ 0) (hh : 6*l*H=K*s^2*a^2*b^2) (dh : a*Ha+b*Hb=3*H) (h1 : b*s*beta = -l*Ha) (h2 : a*s*gamma=l*Hb) : gamma-beta=K*a*b*s/2` | — |
| [`EchoAngle.scale`](../papers/reader-2027-01-03/Draft-R590/Angles.lean#L33) | `(a b s K r : ℝ) (ha : a ≠ 0) (hb : b ≠ 0) (hs : s ≠ 0) (hr : r ≠ 0) : 4*(K*a*b*s/2)/((r*a)*(2*r*b*s))=K/r^2` | — |
| [`EchoAngle.complete`](../papers/reader-2027-01-03/Draft-R590/Angles.lean#L39) | `(ric scalar g stress trace k : ℝ) (hk : k ≠ 0) (law : stress - trace*g/4 = k*(ric - scalar*g/4)) : ric - scalar*g/2 + ((trace/k + scalar)/4)*g = stress/k` | — |

## Draft-R590.Compare

[Open `papers/reader-2027-01-03/Draft-R590/Compare.lean`](../papers/reader-2027-01-03/Draft-R590/Compare.lean) · 96 lines · [Study](../papers/reader-2027-01-03/Draft-R590/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R590/Compare-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Compare.expansion`](../papers/reader-2027-01-03/Draft-R590/Compare.lean#L11) | `(a b c d u t : ℝ) (hw : weight c d t ≠ 0) : first a b c d u t = 1+t*(a+b)+t^2*top a b c d u t / weight c d t` | — |
| [`Compare.witnessed`](../papers/reader-2027-01-03/Draft-R590/Compare.lean#L21) | `(a b c d u f g v t : ℝ) (hc : weight c d t ≠ 0) (hf : weight f g t ≠ 0) : (first a b c d u t - first b a f g v t)*weight c d t*weight f g t = t^2*poly a b c d u f g v t` | — |
| [`Compare.extrapolate`](../papers/reader-2027-01-03/Draft-R590/Compare.lean#L30) | `(a b c d u f g v : ℝ) : (u-b*c)-(v-a*f) = 4*poly a b c d u f g v 1 - 6*poly a b c d u f g v 2 + 4*poly a b c d u f g v 3 - poly a b c d u f g v 4` | — |
| [`Compare.equal_curvature`](../papers/reader-2027-01-03/Draft-R590/Compare.lean#L37) | `(a b c d u f g v : ℝ) (tie : ∀ t : ℝ, t ∈ ({1,2,3,4} : Set ℝ) → weight c d t ≠ 0 ∧ weight f g t ≠ 0 ∧ first a b c d u t = first b a f g v t) : u-b*c = v-a*f` | — |
| [`Compare.recover`](../papers/reader-2027-01-03/Draft-R590/Compare.lean#L56) | `(A B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (e : V) (ha : A e e=1) (hb : B e e=1) (same : ∀ x y, curvature A e x y = curvature B e x y) : A=B` | — |
| [`Compare.mixed_basis`](../papers/reader-2027-01-03/Draft-R590/Compare.lean#L70) | `{S T : Set V} (A B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (s : Submodule.span ℝ S = ⊤) (t : Submodule.span ℝ T = ⊤) (same : ∀ x ∈ S, ∀ y ∈ T, A x y=B x y) : A=B` | — |

## Draft-R590.Grid

[Open `papers/reader-2027-01-03/Draft-R590/Grid.lean`](../papers/reader-2027-01-03/Draft-R590/Grid.lean) · 61 lines · [Argument](../papers/reader-2027-01-03/Draft-R590/Grid.md) · [Study](../papers/reader-2027-01-03/Draft-R590/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R590/Grid-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Diamond.along`](../papers/reader-2027-01-03/Draft-R590/Grid.lean#L10) | `(a : ℕ → ℕ → R) (u j : ℕ) (h : ∀ i < u, a (i+1) j = a i j + 1) : a u j - a 0 j = (u:R)` | — |
| [`Diamond.volume`](../papers/reader-2027-01-03/Draft-R590/Grid.lean#L18) | `(a b : ℕ → ℕ → R) (u v : ℕ) (ha : ∀ i < u, ∀ j < v, a (i+1) j = a i j + 1) (hb : ∀ i ≤ u, ∀ j < v, b i (j+1) = b i j + a i j) : diff b u v = (u:R) * v` | — |
| [`Diamond.reunion`](../papers/reader-2027-01-03/Draft-R590/Grid.lean#L32) | `(f : ℕ → ℕ → R) (u v : ℕ) (m c : R) : (m + 2*f 0 0 - f u 0) + (c - f 0 v) + f u v - (m+c+f 0 0) = diff f u v` | — |
| [`Diamond.total`](../papers/reader-2027-01-03/Draft-R590/Grid.lean#L37) | `(d : ℕ → R) (c : R) (h : ∀ n, d (n+1) - d n = c) (n : ℕ) : d n - d 0 = (n:R)*c` | — |
| [`Diamond.dilation`](../papers/reader-2027-01-03/Draft-R590/Grid.lean#L45) | `(u v : ℝ) (pos : u+v ≠ 0) : 1-((u-v)/(u+v))^2 = 4*u*v/(u+v)^2` | — |
| [`Diamond.stamps`](../papers/reader-2027-01-03/Draft-R590/Grid.lean#L50) | `(d : ℚ) : (4 + 6*d + d/4) - (4 + d + 6*d/19) = 375*d/76` | — |
| [`Diamond.aliasing`](../papers/reader-2027-01-03/Draft-R590/Grid.lean#L53) | `: (4 : ZMod 10007) = 10011` | — |

## Draft-R591.Freedom

[Open `papers/reader-2027-01-03/Draft-R591/Freedom.lean`](../papers/reader-2027-01-03/Draft-R591/Freedom.lean) · 111 lines · [Study](../papers/reader-2027-01-03/Draft-R591/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R591/Freedom-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Freedom.four`](../papers/reader-2027-01-03/Draft-R591/Freedom.lean#L16) | `(n : ℕ) (h : 3 ≤ n) : 24 * (n.choose 4 : ℤ) = n * ((n:ℤ)-1) * ((n:ℤ)-2) * ((n:ℤ)-3)` | — |
| [`Freedom.three`](../papers/reader-2027-01-03/Draft-R591/Freedom.lean#L25) | `(n : ℕ) (h : 2 ≤ n) : 6 * (n.choose 3 : ℤ) = n * ((n:ℤ)-1) * ((n:ℤ)-2)` | — |
| [`Freedom.margin`](../papers/reader-2027-01-03/Draft-R591/Freedom.lean#L33) | `(m : ℕ) : lower (8*m+23) - cap (8*m+23) m = 449 + 569*(m:ℤ) + 236*(m:ℤ)^2 + 32*(m:ℤ)^3` | — |
| [`Freedom.exceeds`](../papers/reader-2027-01-03/Draft-R591/Freedom.lean#L49) | `(m : ℕ) : cap (8*m+23) m < lower (8*m+23)` | — |
| [`Freedom.no_extra_constraint`](../papers/reader-2027-01-03/Draft-R591/Freedom.lean#L54) | `(m : ℕ) (size : ℤ) (full : lower (8*m+23) ≤ size) (obstruction : Prop) (limit : obstruction → size ≤ cap (8*m+23) m) : ¬ obstruction` | — |
| [`Freedom.endpoint`](../papers/reader-2027-01-03/Draft-R591/Freedom.lean#L59) | `: lower 23 = 115699 ∧ metric 23 = 127900 ∧ cap 23 0 = 115250` | — |
| [`Freedom.margin2`](../papers/reader-2027-01-03/Draft-R591/Freedom.lean#L67) | `(m : ℕ) : lower (8*m+26) - cap2 (8*m+26) m = 3590 + 2355*(m:ℤ) + 492*(m:ℤ)^2 + 32*(m:ℤ)^3` | — |
| [`Freedom.exceeds2`](../papers/reader-2027-01-03/Draft-R591/Freedom.lean#L83) | `(m : ℕ) : cap2 (8*m+26) m < lower (8*m+26)` | — |
| [`Freedom.excludes_rank`](../papers/reader-2027-01-03/Draft-R591/Freedom.lean#L90) | `{M A O S : Type*} [AddCommGroup M] [Module ℝ M] [AddCommGroup A] [Module ℝ A] [AddCommGroup O] [Module ℝ O] [AddCommGroup S] [Module ℝ S] [FiniteDimensional ℝ M] [FiniteDimensional ℝ A] [FiniteDimensional ℝ S] (ob : M →ₗ[ℝ] O)…` | — |

## Draft-R591.Relative

[Open `papers/reader-2027-01-03/Draft-R591/Relative.lean`](../papers/reader-2027-01-03/Draft-R591/Relative.lean) · 51 lines · [Study](../papers/reader-2027-01-03/Draft-R591/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R591/Relative-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Relative.decode`](../papers/reader-2027-01-03/Draft-R591/Relative.lean#L7) | `(x y s : ℂ) (hs : s^2=1) : (-I*(I*s*x), I*x, -I*(I*s*y), I*y) = (s*x, s*(I*s*x), s*y, s*(I*s*y))` | — |
| [`Relative.orthogonal`](../papers/reader-2027-01-03/Draft-R591/Relative.lean#L20) | `(x y : ℂ) : star x*x + star (I*x)*(-I*x) + star y*y + star (I*y)*(-I*y) = 0` | — |
| [`Relative.equal_weights`](../papers/reader-2027-01-03/Draft-R591/Relative.lean#L25) | `(a b c d : ℂ) (orth : star a*c + star b*d = 0) (aa : ‖a‖=‖c‖) (bb : ‖b‖=‖d‖) : ‖a‖=‖b‖` | — |
| [`Relative.visibility_two`](../papers/reader-2027-01-03/Draft-R591/Relative.lean#L31) | `(x y : ℝ) (hn : x^2+y^2=1) : x*y ≤ 1/2 ∧ (x*y=1/2 ↔ x=y)` | — |
| [`Relative.contrast`](../papers/reader-2027-01-03/Draft-R591/Relative.lean#L43) | `(i j : ℝ) : ((i+j)^2-(i-j)^2)/4 = i*j` | — |

## Draft-R592.Front

[Open `papers/reader-2027-01-03/Draft-R592/Front.lean`](../papers/reader-2027-01-03/Draft-R592/Front.lean) · 70 lines · [Argument](../papers/reader-2027-01-03/Draft-R592/Front.md) · [Study](../papers/reader-2027-01-03/Draft-R592/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R592/Front-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Front.polarize`](../papers/reader-2027-01-03/Draft-R592/Front.lean#L9) | `(C : V → V → V → ℝ) (sym : ∀ a b c, C a b c = C a c b) (add1 : ∀ a b c d, C (a+b) c d = C a c d + C b c d) (add2 : ∀ a b c d, C a (b+c) d = C a b d + C a c d) (add3 : ∀ a b c d, C a b (c+d) = C a b c + C a b d) (diagonal : ∀ a…` | — |
| [`Front.tangent`](../papers/reader-2027-01-03/Draft-R592/Front.lean#L22) | `(a b r : ℝ) (hr : r ≠ 0) (h : a*r = b*r) : a=b` | — |
| [`Front.nine`](../papers/reader-2027-01-03/Draft-R592/Front.lean#L28) | `(m a b c x y z r s t : ℝ) (hf : let q := wave m a b c x y z r s t q 1 0 0=0 ∧ q (-1) 0 0=0 ∧ q 0 1 0=0 ∧ q 0 (-1) 0=0 ∧ q 0 0 1=0 ∧ q 0 0 (-1)=0 ∧ q (3/5) (4/5) 0=0 ∧ q (3/5) 0 (4/5)=0 ∧ q 0 (3/5) (4/5)=0) : a = -m ∧ b = -m ∧…` | — |
| [`Front.front_determinant`](../papers/reader-2027-01-03/Draft-R592/Front.lean#L41) | `(a b c : ℝ) : (c*b*a + b*c*a) * (-c)*(-b)*(-a) = -2*(a*b*c)^2` | — |
| [`Front.running`](../papers/reader-2027-01-03/Draft-R592/Front.lean#L44) | `(a b h rate : ℝ) (hb : b ≠ 0) (codazzi : rate=h*(a-b)) : rate/b = h*(a/b-1)` | — |
| [`Front.uniform`](../papers/reader-2027-01-03/Draft-R592/Front.lean#L49) | `(a b h rate : ℝ) (hb : b ≠ 0) (codazzi : rate=h*(a-b)) (same : a/b=1) : rate=0` | — |
| [`Front.density`](../papers/reader-2027-01-03/Draft-R592/Front.lean#L54) | `(b h y p rho xdot rhodot : ℝ) (rate : xdot = 2*h*y) (response : rho+p = -2*b*y) (energy : rhodot = -3*h*(rho+p)) : rhodot=3*b*xdot` | — |
| [`Front.timing`](../papers/reader-2027-01-03/Draft-R592/Front.lean#L60) | `(s t : ℝ) : (s^2+t^2)/2-((s+t)/2)^2 = (s-t)^2/4` | — |

## Draft-R592.Patch

[Open `papers/reader-2027-01-03/Draft-R592/Patch.lean`](../papers/reader-2027-01-03/Draft-R592/Patch.lean) · 53 lines · [Study](../papers/reader-2027-01-03/Draft-R592/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R592/Patch-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Patch.pressure`](../papers/reader-2027-01-03/Draft-R592/Patch.lean#L11) | `(a b c x y z : ℝ) : ∃ u v w r s t : ℝ, u-(u+v+w)=a ∧ v-(u+v+w)=b ∧ w-(u+v+w)=c ∧ r=x ∧ s=y ∧ t=z` | — |
| [`Patch.pair`](../papers/reader-2027-01-03/Draft-R592/Patch.lean#L16) | `(p q u v : ℝ) (hp : p ≠ 0) (h : p*u=0) (k : p*v+q*u=0) : v=0` | — |
| [`Patch.patch`](../papers/reader-2027-01-03/Draft-R592/Patch.lean#L22) | `(a b c x y z : ℝ) (nonzero : a ≠ 0 ∨ b ≠ 0 ∨ c ≠ 0) (rangeEq : ∀ u v w r s t : ℝ, a*(u*x+r*y+s*z) + b*(r*x+v*y+t*z) + c*(s*x+t*y+w*z)=0) : x=0 ∧ y=0 ∧ z=0` | — |
| [`Patch.tilt`](../papers/reader-2027-01-03/Draft-R592/Patch.lean#L40) | `(x t v : ℝ) (hv : v ≠ 0) (hx : x=0) (ht : x=v*t) : t=0` | — |
| [`Patch.nonzero`](../papers/reader-2027-01-03/Draft-R592/Patch.lean#L43) | `(k p g : ℝ) (hp : p ≠ 0) (h : p=k*g) : k ≠ 0` | — |

## Draft-R593.Angular

[Open `papers/reader-2027-01-03/Draft-R593/Angular.lean`](../papers/reader-2027-01-03/Draft-R593/Angular.lean) · 48 lines · [Study](../papers/reader-2027-01-03/Draft-R593/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R593/Angular-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Angular.hierarchy`](../papers/reader-2027-01-03/Draft-R593/Angular.lean#L4) | `(k a e m n p x y w : ℝ) (he : e ≠ 0) (hn : n ≠ 0) (hp : p ≠ 0) (forcing : n*x = k*(a*m/e)) (inverse : p*y = -2*x) (observation : 2*w=y) : w = -(k*a*m)/(n*p*e)` | — |
| [`Angular.coefficient`](../papers/reader-2027-01-03/Draft-R593/Angular.lean#L17) | `: -(1/3:ℝ)*(1/2)*(1/3)*(64/21)/(3*4*2^3) = -1/567` | — |
| [`Angular.axis`](../papers/reader-2027-01-03/Draft-R593/Angular.lean#L20) | `(s q : ℝ) (shell : s=4) (fourth : q=4) : q - 2*s + 4 = 0` | — |
| [`Angular.lines`](../papers/reader-2027-01-03/Draft-R593/Angular.lean#L23) | `(a b c d : ℝ) (mass : a+b+c+d=4) (hxy : a+b-c-d=0) (hxz : a-b+c-d=0) (hyz : a-b-c+d=0) : a=1 ∧ b=1 ∧ c=1 ∧ d=1` | — |
| [`Angular.bias`](../papers/reader-2027-01-03/Draft-R593/Angular.lean#L28) | `(a b c d : ℝ) (x : a+b-c-d=0) (y : a-b+c-d=0) (z : a-b-c+d=0) : a=b ∧ a=c ∧ a=d` | — |
| [`Angular.distinct`](../papers/reader-2027-01-03/Draft-R593/Angular.lean#L32) | `(axial oblique err : ℤ) (h : 8875664814597989 ≤ axial) (g : oblique ≤ 8875662703949631) (e : err ≤ 1000000000) : oblique + err < axial - err` | — |
| [`Angular.count`](../papers/reader-2027-01-03/Draft-R593/Angular.lean#L37) | `(r : ℕ) : (2*r+4)*(2*r+3) - (2*r+2)*(2*r+1) = 2*(4*r+5)` | — |

## Draft-R593.Bands

[Open `papers/reader-2027-01-03/Draft-R593/Bands.lean`](../papers/reader-2027-01-03/Draft-R593/Bands.lean) · 57 lines · [Study](../papers/reader-2027-01-03/Draft-R593/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R593/Bands-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Bands.known`](../papers/reader-2027-01-03/Draft-R593/Bands.lean#L26) | `: ∀ i j : Fin 14, i ≠ j → i.val / 7 = j.val / 7 → separated i j 3000000000000 = true` | — |
| [`Bands.all`](../papers/reader-2027-01-03/Draft-R593/Bands.lean#L29) | `: ∀ i j : Fin 14, i ≠ j → separated i j 1800000000000 = true` | — |
| [`Bands.shifted`](../papers/reader-2027-01-03/Draft-R593/Bands.lean#L32) | `: ∀ i : Fin 7, (band ⟨i.val + 7, by omega⟩).2+58000000000000 < (band ⟨i.val, by omega⟩).1` | — |
| [`Bands.disjoint`](../papers/reader-2027-01-03/Draft-R593/Bands.lean#L38) | `{i j : Fin 14} {e : ℕ} {y : ℝ} (h : separated i j e = true) (u : compatible i e y) (v : compatible j e y) : False` | — |
| [`Bands.unique`](../papers/reader-2027-01-03/Draft-R593/Bands.lean#L48) | `{i j : Fin 14} {y : ℝ} (u : compatible i 1800000000000 y) (v : compatible j 1800000000000 y) : i=j` | — |

## Draft-R593.Records

[Open `papers/reader-2027-01-03/Draft-R593/Records.lean`](../papers/reader-2027-01-03/Draft-R593/Records.lean) · 79 lines · [Study](../papers/reader-2027-01-03/Draft-R593/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R593/Records-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Records.ambiguity`](../papers/reader-2027-01-03/Draft-R593/Records.lean#L6) | `{E R S : Type*} [AddCommGroup E] [Module ℝ E] [FiniteDimensional ℝ E] [AddCommGroup R] [Module ℝ R] [AddCommGroup S] [Module ℝ S] (curv : E →ₗ[ℝ] R) (stress : E →ₗ[ℝ] S) (joint : Function.Injective (curv.prod stress)) :…` | — |
| [`Records.records`](../papers/reader-2027-01-03/Draft-R593/Records.lean#L20) | `(r s d : ℕ) (upper : s ≤ 20) (balance : s + d = r) (small : d < 2) : r ≤ 21 ∧ 8 ≤ 30-(r+1)` | — |
| [`Records.resolution`](../papers/reader-2027-01-03/Draft-R593/Records.lean#L23) | `{W E S Z : Type*} [AddCommGroup W] [Module ℝ W] [AddCommGroup E] [Module ℝ E] [AddCommGroup S] [Module ℝ S] [AddCommGroup Z] [Module ℝ Z] (geom : W →ₗ[ℝ] E) (pressure : W →ₗ[ℝ] S) (charge : S →ₗ[ℝ] Z) (inject :…` | — |
| [`Records.two_rows`](../papers/reader-2027-01-03/Draft-R593/Records.lean#L36) | `(x y a b : ℝ) (f : x + y/4 = a + b/4) (g : x + 4*y = a + 4*b) : x=a ∧ y=b` | — |
| [`Records.constraint`](../papers/reader-2027-01-03/Draft-R593/Records.lean#L40) | `(t rho s w q D k : ℝ) (rho' t' q' : ℝ) (en : rho' = -t*rho - w) (traceEq : t' = k*(3*rho-s)/2 - t^2) (sq : q' = 2*k*w+k*(rho-s)*t - 2*t*q) (defect : D = t^2-q-2*k*rho) : 2*t*t'-q'-2*k*rho' = -2*t*D` | — |
| [`Records.tidal`](../papers/reader-2027-01-03/Draft-R593/Records.lean#L49) | `(x y z : ℝ) : let a := x - (x+y+z)/2 let b := y - (x+y+z)/2 let c := z - (x+y+z)/2 a - (a+b+c) = x ∧ b - (a+b+c) = y ∧ c - (a+b+c) = z` | — |
| [`Records.restored`](../papers/reader-2027-01-03/Draft-R593/Records.lean#L59) | `(x y : ℝ) (full : x=1) (orth : x^2+y^2=1) : y=0` | — |
| [`Records.perfect`](../papers/reader-2027-01-03/Draft-R593/Records.lean#L62) | `(a b : ℝ) (norm : a^2+b^2=1) (score : (a+Real.sqrt 6*b)^2=7) : a^2=1/7` | — |

## Draft-R594.Alternatives

[Open `papers/reader-2027-01-03/Draft-R594/Alternatives.lean`](../papers/reader-2027-01-03/Draft-R594/Alternatives.lean) · 58 lines · [Argument](../papers/reader-2027-01-03/Draft-R594/Alternatives.md) · [Study](../papers/reader-2027-01-03/Draft-R594/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R594/Alternatives-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Alternatives.combine`](../papers/reader-2027-01-03/Draft-R594/Alternatives.lean#L9) | `{ι : Type*} [Fintype ι] (a b r : ι → ℝ) (c t : ℝ) (hc : 0 < c) (ht : 0 ≤ t) (ha : ∑ i, (a i)^2 ≤ t^2) (hb : ∑ i, (b i)^2 ≤ c^2) (hr : ∀ i, r i ≤ (a i+b i)^2) : ∑ i, r i ≤ (t+c)^2` | — |
| [`Alternatives.sharp`](../papers/reader-2027-01-03/Draft-R594/Alternatives.lean#L38) | `{m c t p : ℝ} (dim : c=m-1) (comp : p=1-t^2) (dimpos : 0 < m) : ((t+c)/m)^2+(m-1)*((t-1)/m)^2+p/m=1` | — |
| [`Alternatives.perfect`](../papers/reader-2027-01-03/Draft-R594/Alternatives.lean#L45) | `(t c p : ℝ) (hc : 0 ≤ c) (ht : 0 ≤ t) (hp : t^2+p=1) (nonneg : 0 ≤ p) (score : (1+c)^2 ≤ (t+c)^2) : p=0` | — |
| [`Alternatives.phases`](../papers/reader-2027-01-03/Draft-R594/Alternatives.lean#L51) | `(p m u v : ℝ) (hp : p=(u+v)/2) (hu : u ≤ 1-m) (hv : v ≤ 1-m) : p ≤ 1-m` | — |

## Draft-R594.Kernel

[Open `papers/reader-2027-01-03/Draft-R594/Kernel.lean`](../papers/reader-2027-01-03/Draft-R594/Kernel.lean) · 72 lines · [Study](../papers/reader-2027-01-03/Draft-R594/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R594/Kernel-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Kernel.same`](../papers/reader-2027-01-03/Draft-R594/Kernel.lean#L12) | `(a : ℕ) : metric (a+2)=metric a` | — |
| [`Kernel.telescope`](../papers/reader-2027-01-03/Draft-R594/Kernel.lean#L17) | `(x : ℝ) (a : ℕ) : sumJet x a = metric a - ((a:ℝ)+1)*x^a` | — |
| [`Kernel.cancel`](../papers/reader-2027-01-03/Draft-R594/Kernel.lean#L27) | `(a : ℕ) : (-1:ℝ)^a * metric a = metric a` | — |
| [`Kernel.response`](../papers/reader-2027-01-03/Draft-R594/Kernel.lean#L32) | `(x w q : ℝ) (a : ℕ) : w*q*metric a - (-1:ℝ)^a*w*q*sumJet x a = (-1:ℝ)^a*((a:ℝ)+1)*q*w*x^a` | — |
| [`Kernel.mixed`](../papers/reader-2027-01-03/Draft-R594/Kernel.lean#L38) | `(q x y : ℝ) : (q*y-2*q*x*y*x)+2*q*y*x^2=q*y` | — |
| [`Kernel.span4`](../papers/reader-2027-01-03/Draft-R594/Kernel.lean#L41) | `(x y : ℝ) : (x^2-y^2)*x^2+(x*y)*(x*y)=x^4 ∧ (x*y)*x^2=x^3*y ∧ (x*y)*(x*y)=x^2*y^2 ∧ (x*y)*y^2=x*y^3 ∧ (y^2-x^2)*y^2+(x*y)*(x*y)=y^4` | — |
| [`Kernel.span3`](../papers/reader-2027-01-03/Draft-R594/Kernel.lean#L47) | `(x y : ℝ) : (x^2-y^2)*x+(x*y)*y=x^3 ∧ (x*y)*x=x^2*y ∧ (x*y)*y=x*y^2 ∧ (y^2-x^2)*y+(x*y)*x=y^3` | — |
| [`Kernel.isolation`](../papers/reader-2027-01-03/Draft-R594/Kernel.lean#L52) | `{a N d m : ℕ} (small : m ≤ a+1) (gap : (a+1)*d < N-a) : m*d < N-a` | — |
| [`Kernel.onlyOne`](../papers/reader-2027-01-03/Draft-R594/Kernel.lean#L56) | `{N a b q : ℕ} (ok : a < N) (weight : 1+b+q ≤ a+1) (degree : N-b ≤ N-a) : b=a ∧ q=0` | — |
| [`Kernel.count`](../papers/reader-2027-01-03/Draft-R594/Kernel.lean#L60) | `(d : ℕ) (h : 5 ≤ d) : 2*d-4-(d-4) = d` | — |

## Draft-R594.Marks

[Open `papers/reader-2027-01-03/Draft-R594/Marks.lean`](../papers/reader-2027-01-03/Draft-R594/Marks.lean) · 93 lines · [Study](../papers/reader-2027-01-03/Draft-R594/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R594/Marks-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Marks.all`](../papers/reader-2027-01-03/Draft-R594/Marks.lean#L17) | `: ∀ i j : Fin 5, i ≠ j → separated i j 3000000000000000000 = true` | — |
| [`Marks.disjoint`](../papers/reader-2027-01-03/Draft-R594/Marks.lean#L23) | `{i j : Fin 5} {e : ℕ} {y : ℝ} (h : separated i j e = true) (u : compatible i e y) (v : compatible j e y) : False` | — |
| [`Marks.unique`](../papers/reader-2027-01-03/Draft-R594/Marks.lean#L33) | `{i j : Fin 5} {y : ℝ} (u : compatible i 3000000000000000000 y) (v : compatible j 3000000000000000000 y) : i=j` | — |
| [`Marks.observed`](../papers/reader-2027-01-03/Draft-R594/Marks.lean#L38) | `{i : Fin 5} {x r t e : ℝ} (hx : compatible i 0 x) (hr : \|r\| ≤ 10^18) (ht : \|t\| ≤ 10^18) (he : \|e\| ≤ 10^18) : compatible i 3000000000000000000 (x+r+t+e)` | — |
| [`Marks.input`](../papers/reader-2027-01-03/Draft-R594/Marks.lean#L47) | `: 3*(9/8:ℝ)^2 - (3/4)^2 = (1/3)*(9+45/64)` | — |
| [`Marks.constraint`](../papers/reader-2027-01-03/Draft-R594/Marks.lean#L49) | `(b d x y z : ℝ) (h : b = x*y+y*z+z*x) : (x+y+z)^2-(x^2+y^2+z^2)-d^2/2 = 2*(b-d^2/4)` | — |
| [`Marks.transport`](../papers/reader-2027-01-03/Draft-R594/Marks.lean#L53) | `(l m r x y z u k : ℝ) : l*x*(k*r*y*z*u)+m*y*(-k*r*x*z*u)+r*z*(k*(m-l)*x*y*u) = 0` | — |
| [`Marks.control`](../papers/reader-2027-01-03/Draft-R594/Marks.lean#L56) | `(x y m l k u z r : ℝ) : (-k*r*y*z*u,k*r*x*z*u,k*(l-m)*y*x*u) = (-k*r*z*y*u,k*r*z*x*u,-k*(m-l)*x*y*u)` | — |
| [`Marks.shifted`](../papers/reader-2027-01-03/Draft-R594/Marks.lean#L61) | `(c s d : ℝ) (unit : c^2+s^2=1) : (d^2*c^2-d^2*s^2)*(d*(c^2-s^2)) + 2*(d*c)*(d*s)*(d*2*s*c) = d^3` | — |
| [`Marks.twist`](../papers/reader-2027-01-03/Draft-R594/Marks.lean#L67) | `(s q a k b : ℝ) : k*b*s*q*(1+a)/2 - (-k*b*s*q*(1-a)/2) = k*b*s*q` | — |
| [`Marks.union_gap`](../papers/reader-2027-01-03/Draft-R594/Marks.lean#L73) | `: ∀ i j : Fin 6, i ≠ j → (extended i).2 + 2 * 10^18 < (extended j).1 ∨ (extended j).2 + 2 * 10^18 < (extended i).1` | — |
| [`Marks.original_gap`](../papers/reader-2027-01-03/Draft-R594/Marks.lean#L77) | `: ∀ i j : Fin 6, i ≠ 1 → j ≠ 1 → i ≠ j → (extended i).2 + 4 * 10^18 < (extended j).1 ∨ (extended j).2 + 4 * 10^18 < (extended i).1` | — |

## Draft-R594.Species

[Open `papers/reader-2027-01-03/Draft-R594/Species.lean`](../papers/reader-2027-01-03/Draft-R594/Species.lean) · 57 lines · [Study](../papers/reader-2027-01-03/Draft-R594/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R594/Species-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Species.shell`](../papers/reader-2027-01-03/Draft-R594/Species.lean#L5) | `(e m p s : ℝ) (mass : e^2=m^2+p) : (s*e)^2=(s*m)^2+s^2*p` | — |
| [`Species.velocity`](../papers/reader-2027-01-03/Draft-R594/Species.lean#L8) | `(e p s : ℝ) (hs : s ≠ 0) : (s*p)/(s*e) = p/e` | — |
| [`Species.normalize`](../papers/reader-2027-01-03/Draft-R594/Species.lean#L11) | `(x e c g : ℝ) (he : e ≠ 0) : ((e*c)*e-x*(e*g))/e^2 = c-(x/e)*g` | — |
| [`Species.split`](../papers/reader-2027-01-03/Draft-R594/Species.lean#L14) | `(w u v e s r : ℝ) (eq : u*s+v*r=w) : u*(s*e)+v*(r*e)=w*e` | — |
| [`Species.invisible`](../papers/reader-2027-01-03/Draft-R594/Species.lean#L17) | `{I J : Type*} [Fintype I] [Fintype J] [DecidableEq J] (x y : I → J) (a b : I → ℝ) (matchWeights : ∀ j, (∑ i, if x i=j then a i else 0) = ∑ i, if y i=j then b i else 0) (response : J → ℝ) : ∑ i, a i * response (x i) = ∑ i, b i…` | — |
| [`Species.supported`](../papers/reader-2027-01-03/Draft-R594/Species.lean#L32) | `{X : Type*} [Fintype X] (p q : X → ℝ) (hp : ∀ x, 0 ≤ p x) (hq : ∀ x, 0 ≤ q x) (zero : (∑ x, p x*q x)=0) {x : X} (pos : 0 < q x) : p x=0` | — |
| [`Species.separated`](../papers/reader-2027-01-03/Draft-R594/Species.lean#L41) | `{X : Type*} [Fintype X] (p q b : X → ℝ) (x : X) (atx : b x ≠ 0) (outside : ∀ y, y ≠ x → (p y-q y)*b y=0) (obs : ∑ y, p y*b y=∑ y, q y*b y) : p x=q x` | — |

## Draft-R595.Intervals

[Open `papers/reader-2027-01-03/Draft-R595/Intervals.lean`](../papers/reader-2027-01-03/Draft-R595/Intervals.lean) · 80 lines · [Study](../papers/reader-2027-01-03/Draft-R595/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R595/Intervals-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Intervals.durations`](../papers/reader-2027-01-03/Draft-R595/Intervals.lean#L40) | `: ∀ i j : Fin 6, i ≠ j → sep phase (1289*10^22) i j` | — |
| [`Intervals.precision`](../papers/reader-2027-01-03/Draft-R595/Intervals.lean#L41) | `: ∀ i : Fin 6, (phase i).2 < (phase i).1+17*10^11` | — |
| [`Intervals.nearest`](../papers/reader-2027-01-03/Draft-R595/Intervals.lean#L42) | `: (phase 2).2 < (phase 1).1+258*10^23` | — |
| [`Intervals.normalized`](../papers/reader-2027-01-03/Draft-R595/Intervals.lean#L43) | `: ∀ i j : Fin 6, i ≠ j → sep adjusted (27*10^26) i j` | — |
| [`Intervals.physical`](../papers/reader-2027-01-03/Draft-R595/Intervals.lean#L44) | `: ∀ i j : Fin 6, i ≠ j → sep binary (81*10^26) i j` | — |
| [`Intervals.unique`](../papers/reader-2027-01-03/Draft-R595/Intervals.lean#L49) | `{b : Table} {e : ℕ} {i j : Fin 6} {x : ℝ} (h : ∀ k l : Fin 6, k ≠ l → sep b e k l) (u : fits b e i x) (v : fits b e j x) : i=j` | — |
| [`Intervals.dephased`](../papers/reader-2027-01-03/Draft-R595/Intervals.lean#L59) | `{I : Type*} [Fintype I] (p : I → ℝ) (m : I → Fin 6 → ℝ) (closed : ∀ i, ∑ j, m i j=1) (norm : ∑ i, p i=1) : (∑ j, ∑ i, p i*m i j)/6=(1:ℝ)/6` | — |
| [`Intervals.variance`](../papers/reader-2027-01-03/Draft-R595/Intervals.lean#L66) | `(w d : ℝ) (positive : 0 < d) (short : d < 258/10^9) (limit : Real.pi / 2 ≤ w*d) : 6000000 < w` | — |

## Draft-R595.Matter

[Open `papers/reader-2027-01-03/Draft-R595/Matter.lean`](../papers/reader-2027-01-03/Draft-R595/Matter.lean) · 84 lines · [Study](../papers/reader-2027-01-03/Draft-R595/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R595/Matter-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Matter.meanLaunch`](../papers/reader-2027-01-03/Draft-R595/Matter.lean#L11) | `: e 1 (1/16)=1 ∧ p 1 (1/16)=5/64` | — |
| [`Matter.frozen`](../papers/reader-2027-01-03/Draft-R595/Matter.lean#L14) | `(a : ℝ) : e (3/8) a=999/1024 ∧ p (3/8) a=0` | — |
| [`Matter.budget`](../papers/reader-2027-01-03/Draft-R595/Matter.lean#L17) | `{r : ℝ} (hr : \|r\| ≤ 1756406/100000) : 0 < 1/16+r/320 ∧ 1/16+r/320 < 1/8` | — |
| [`Matter.firstLaw`](../papers/reader-2027-01-03/Draft-R595/Matter.lean#L22) | `(d a z : ℝ) : dr d a * (-z*d) + z*(d*e d a + p d a)=0` | — |
| [`Matter.shift`](../papers/reader-2027-01-03/Draft-R595/Matter.lean#L27) | `(d a : ℝ) : p d a + (d*e d a-3*p d a)/2-d/2 = (d*(e d a-1)-p d a)/2` | — |
| [`Matter.sound`](../papers/reader-2027-01-03/Draft-R595/Matter.lean#L31) | `(d a : ℝ) (d0 : 3/8 ≤ d) (d1 : d ≤ 1) (a0 : 0 ≤ a) (a1 : a ≤ 1/8) : 0 ≤ dp d a ∧ dp d a < dr d a ∧ 0 ≤ p d a ∧ p d a < d*e d a` | — |
| [`Matter.torque`](../papers/reader-2027-01-03/Draft-R595/Matter.lean#L48) | `(k s h q : ℝ) (rel : 3*q= -4*h*k*s + h/2*(9/2*k*s)) : -q/4=7*h*k*s/48` | — |
| [`Matter.fourth`](../papers/reader-2027-01-03/Draft-R595/Matter.lean#L52) | `: 7*(1/3:ℝ)*2*(3/4)/48=7/96` | — |
| [`Matter.conversion`](../papers/reader-2027-01-03/Draft-R595/Matter.lean#L54) | `(N c w z q : ℝ) (hw : w ≠ 0) : (-N*q)+w*(N*q/w)+z*c=z*c` | — |
| [`Matter.momentum`](../papers/reader-2027-01-03/Draft-R595/Matter.lean#L57) | `(w : ℝ) : (w+(w:ℝ),w-w)=(1+(w-1/2)+(w-1/2),(w-1/2)-(w-1/2))` | — |
| [`Matter.odds`](../papers/reader-2027-01-03/Draft-R595/Matter.lean#L61) | `(A B C u : ℝ) (hi : 0 < B) (hi' : B ≤ C) (hp : 0 ≤ A) (pr : A ≤ 1/u - 1) (hl : 1/u - 1 ≤ C) (hu : 0 < u) : 1/(1+C) ≤ u ∧ u ≤ 1/(1+A)` | — |

## Draft-R595.Spectral

[Open `papers/reader-2027-01-03/Draft-R595/Spectral.lean`](../papers/reader-2027-01-03/Draft-R595/Spectral.lean) · 64 lines · [Study](../papers/reader-2027-01-03/Draft-R595/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R595/Spectral-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Spectral.separates`](../papers/reader-2027-01-03/Draft-R595/Spectral.lean#L7) | `{ι κ : Type*} [Fintype ι] [Fintype κ] (d c : ι → ℝ) (r p : κ → ℝ) (R : ℝ) (band : ∀ j, \|r j\| ≤ R) (nonneg : ∀ j, 0 ≤ p j) (norm : ∑ j, p j=1) (dual : ∀ x : ℝ, \|x\| ≤ R → 0 < ∑ i, c i * Real.cos (d i*x)) (zeros : ∀ i, ∑ j, p j *…` | — |
| [`Spectral.stable`](../papers/reader-2027-01-03/Draft-R595/Spectral.lean#L30) | `(m t x e r : ℝ) (small : r<1) (good : e < (1-r)*m) (wt : m ≤ t) (move : \|x-t\| ≤ e+r*\|x-t\|) : 0 < x` | — |
| [`Spectral.midpoint`](../papers/reader-2027-01-03/Draft-R595/Spectral.lean#L36) | `(x d : ℝ) : Real.cos (d*x) + Real.cos (d*(-x)) = 2*Real.cos (d*x) ∧ Real.sin (d*x)+Real.sin (d*(-x))=0` | — |
| [`Spectral.width`](../papers/reader-2027-01-03/Draft-R595/Spectral.lean#L42) | `: (1756406/100000:ℝ)/(1756404/100000)-1 < 12/10000000` | — |
| [`Spectral.decode`](../papers/reader-2027-01-03/Draft-R595/Spectral.lean#L45) | `(p c r : ℝ) (err : \|c\| ≤ 4/10^13) (shift : \|r\| ≤ 1756406/100000000) (h : 1-p ≤ (5*\|c\|+\|r\|)^2) : 99969/100000 < p` | — |
| [`Spectral.susceptibility`](../papers/reader-2027-01-03/Draft-R595/Spectral.lean#L51) | `(D c a v : ℝ) : (D-c)^2*(a-v)=((D-c)*(2*D^2*(D-c)*(a-v)))/(2*D^2) ∨ D=0` | — |

## Draft-R596.Cost

[Open `papers/reader-2027-01-03/Draft-R596/Cost.lean`](../papers/reader-2027-01-03/Draft-R596/Cost.lean) · 83 lines · [Argument](../papers/reader-2027-01-03/Draft-R596/Cost.md) · [Study](../papers/reader-2027-01-03/Draft-R596/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R596/Cost-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Cost.commonPhase`](../papers/reader-2027-01-03/Draft-R596/Cost.lean#L9) | `(z a b : ℂ) (hz : Complex.normSq z = 1) : ((1-(z*a).re)+(1-(z*b).re))/2 = (2-Complex.normSq a-Complex.normSq b)/4 + Complex.normSq (a-b)/8 + Complex.normSq (1-z*((a+b)/2))/2` | — |
| [`Cost.commonLower`](../papers/reader-2027-01-03/Draft-R596/Cost.lean#L21) | `(z a b : ℂ) (hz : Complex.normSq z = 1) : (2-Complex.normSq a-Complex.normSq b)/4 + Complex.normSq (a-b)/8 ≤ ((1-(z*a).re)+(1-(z*b).re))/2` | — |
| [`Cost.spread`](../papers/reader-2027-01-03/Draft-R596/Cost.lean#L28) | `(c d s : ℝ) (hc : 0 ≤ c) (hd : 0 ≤ d) (h : s^2 ≤ c*d) : 2*s ≤ c+d` | — |
| [`Cost.sharp`](../papers/reader-2027-01-03/Draft-R596/Cost.lean#L34) | `(v c d s a b t : ℝ) (hv : 0 ≤ v) (hc : 0 ≤ c) (hd : 0 ≤ d) (h : s^2 ≤ c*d) : 2*v*s+v^2*(a-b)^2 ≤ max (loss v c a t) (loss v d b t)` | — |
| [`Cost.equalCost`](../papers/reader-2027-01-03/Draft-R596/Cost.lean#L44) | `(v s a b : ℝ) : loss v s a ((a+b)/2) = 2*v*s+v^2*(a-b)^2 ∧ loss v s b ((a+b)/2) = 2*v*s+v^2*(a-b)^2` | — |
| [`Cost.interior`](../papers/reader-2027-01-03/Draft-R596/Cost.lean#L48) | `(v s a b k c : ℝ) (hv : 0 ≤ v) (hx : c ≤ s) (ha : a ≤ k) (hb : k ≤ b) : loss v c k ((a+b)/2) ≤ 2*v*s+v^2*(a-b)^2` | — |
| [`Cost.finiteBound`](../papers/reader-2027-01-03/Draft-R596/Cost.lean#L55) | `(N v u c k : ℝ) (hu : u ≤ 4*v^2) : 2*v*c*N + k^2*(4*v^2*(N-1)+u) ≤ N*loss v c k 0` | — |
| [`Cost.dominant`](../papers/reader-2027-01-03/Draft-R596/Cost.lean#L60) | `(v s a b : ℝ) (hv : 0 ≤ v) (hv' : v ≤ 602787/10^9) (hs : s ≤ 10332/1000) (hab : \|a-b\| ≤ 122491/10000) : 2*v*s+v^2*(a-b)^2 < 12511/10^6` | — |

## Draft-R596.Readout

[Open `papers/reader-2027-01-03/Draft-R596/Readout.lean`](../papers/reader-2027-01-03/Draft-R596/Readout.lean) · 64 lines · [Argument](../papers/reader-2027-01-03/Draft-R596/Readout.md) · [Study](../papers/reader-2027-01-03/Draft-R596/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R596/Readout-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Readout.overlapBound`](../papers/reader-2027-01-03/Draft-R596/Readout.lean#L7) | `{E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] (r w a b c d : E) (h : ⟪r,w⟫_ℂ = ⟪a,b⟫_ℂ + ⟪c,d⟫_ℂ) (ha : ‖a‖ ≤ 1) (hd : ‖d‖ ≤ 1) : ‖⟪r,w⟫_ℂ‖ ≤ ‖b‖ + ‖c‖` | — |
| [`Readout.conflict`](../papers/reader-2027-01-03/Draft-R596/Readout.lean#L19) | `(u v e p q : ℝ) (a : 321/1000 ≤ u + p) (b : 337/1000 ≤ v + q) (p0 : p ≤ 28/1000) (q0 : q ≤ 28/1000) (nonneg : 0 ≤ e) (mass : u^2 + v^2 ≤ e^2) (small : e ≤ 25/(615/10)+7/1000) : False` | — |
| [`Readout.evenMode`](../papers/reader-2027-01-03/Draft-R596/Readout.lean#L31) | `(n y : ℝ) (hn : 1000 ≤ n) (h : n^2*y ≤ 25*n+3000) : y ≤ 28/1000` | — |
| [`Readout.oddMode`](../papers/reader-2027-01-03/Draft-R596/Readout.lean#L37) | `(n e : ℝ) (hn : 1000 ≤ n) (h : (615/10)*n^2*(e-7000/n^2) ≤ 25*n^2) : e ≤ 25/(615/10)+7/1000` | — |
| [`Readout.againstAny`](../papers/reader-2027-01-03/Draft-R596/Readout.lean#L49) | `(n f g : ℝ) (hn : 0 < n) (raw : 289 < n*f) (assisted : n*g < 93) : 3*g < f` | — |
| [`Readout.limiting`](../papers/reader-2027-01-03/Draft-R596/Readout.lean#L54) | `: (820:ℝ) < (615/10)^2 * ((32196/100000)^2 + (33795/100000)^2)` | — |

## Draft-R596.Side

[Open `papers/reader-2027-01-03/Draft-R596/Side.lean`](../papers/reader-2027-01-03/Draft-R596/Side.lean) · 45 lines · [Study](../papers/reader-2027-01-03/Draft-R596/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R596/Side-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Side.independent`](../papers/reader-2027-01-03/Draft-R596/Side.lean#L6) | `{L G M : Type*} [Fintype L] [DecidableEq M] (p : G → L → ℝ) (q : L → M) (j k : G) (same : ∀ x, p j x = p k x) (s : M) : ∑ x, (if q x=s then p j x else 0) = ∑ x, (if q x=s then p k x else 0)` | — |
| [`Side.feedforward`](../papers/reader-2027-01-03/Draft-R596/Side.lean#L12) | `(x y r t : ℝ) : t*((x+r)^2-(y+r)^2) = t*(x^2+2*r*x)-t*(y^2+2*r*y)` | — |
| [`Side.split`](../papers/reader-2027-01-03/Draft-R596/Side.lean#L15) | `(x y r s k t : ℝ) : k*((x+r)^2-(y+r)^2)-t*((x+s)^2-(y+s)^2) = (k-t)*(x^2-y^2)+2*(x-y)*(k*r-t*s)` | — |
| [`Side.clipped`](../papers/reader-2027-01-03/Draft-R596/Side.lean#L20) | `(z a : ℝ) (ha : 0 < a) (hz : a ≤ z) : 5^10*a^8*(z-a)^2 ≤ 4^8*z^10` | — |
| [`Side.comparison`](../papers/reader-2027-01-03/Draft-R596/Side.lean#L31) | `(n a b : ℝ) (hn : 0 < n) (lower : 289 ≤ n*a) (upper : n*b ≤ 232) : b < a` | — |
| [`Side.limitGap`](../papers/reader-2027-01-03/Draft-R596/Side.lean#L36) | `(a b : ℝ) (ha : 569 ≤ a) (hb : b ≤ 501) : b < a` | — |

## Draft-R596.Volume

[Open `papers/reader-2027-01-03/Draft-R596/Volume.lean`](../papers/reader-2027-01-03/Draft-R596/Volume.lean) · 71 lines · [Study](../papers/reader-2027-01-03/Draft-R596/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R596/Volume-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Volume.constraint`](../papers/reader-2027-01-03/Draft-R596/Volume.lean#L5) | `(κ V H p W : ℝ) (k : 0 < κ) (v : 0 < V) : κ/(2*V) * (p - 3/2*H^2) + W = 0 ↔ H^2 = 2/3*p + 4*V/(3*κ)*W` | — |
| [`Volume.logClock`](../papers/reader-2027-01-03/Draft-R596/Volume.lean#L13) | `(κ V H θ f : ℝ) (k : 0 < κ) (ht : 0 < θ) (v : 0 < V) (h : H = 2*V*θ/(3*κ)) : 2*V*f/(3*κ*H)=f/θ` | — |
| [`Volume.slope`](../papers/reader-2027-01-03/Draft-R596/Volume.lean#L18) | `(κ V H f h : ℝ) (k : 0 < κ) (hp : 0 < H) (eq : 2*H*h=4*V*f/(3*κ)) : h=2*V*f/(3*κ*H)` | — |
| [`Volume.rootConcave`](../papers/reader-2027-01-03/Draft-R596/Volume.lean#L23) | `(H f Haa : ℝ) (h : 0 < H) (hf : f ≠ 0) (der : H*Haa + f^2=0) : Haa < 0` | — |
| [`Volume.adjusted`](../papers/reader-2027-01-03/Draft-R596/Volume.lean#L28) | `(κ a b s H : ℝ) (h : 3*H^2=s^2+κ*(9+b+(a-1/16)*(25/64))) : 3*H^2-s^2=κ*(8+b+999/1024+a*(1-3/8)^2)` | — |
| [`Volume.compareScale`](../papers/reader-2027-01-03/Draft-R596/Volume.lean#L33) | `(n m V₀ ℏ : ℝ) (hn : n*m=1) : 1/((n*V₀)*(m/ℏ))=ℏ/V₀` | — |
| [`Volume.shiftPhase`](../papers/reader-2027-01-03/Draft-R596/Volume.lean#L40) | `(x y z : ℝ) : (x+z)^2-(y+z)^2=(x^2-y^2)+2*z*(x-y)` | — |
| [`Volume.recordGap`](../papers/reader-2027-01-03/Draft-R596/Volume.lean#L43) | `(p q n : ℝ) (hn : 0 < n) (h : 2500 < n*p) (k : n*q < 100) : 25*q < p` | — |
| [`Volume.finiteBudget`](../papers/reader-2027-01-03/Draft-R596/Volume.lean#L48) | `(r x y a b : ℝ) (hr : 0 < r) (hr' : r ≤ 10^10) (h : 59 ≤ x) (h' : y ≤ 96/10) (ha : x-8-3/10^12*r ≤ r*a) (hb : r*b ≤ y+3/10^12*r) (hb' : 0 ≤ b) : 2500 < r^2*a^2 ∧ r^2*b^2 < 100` | — |

## Draft-R597.FilterFive

[Open `papers/reader-2027-01-03/Draft-R597/FilterFive.lean`](../papers/reader-2027-01-03/Draft-R597/FilterFive.lean) · 64 lines · [Study](../papers/reader-2027-01-03/Draft-R597/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R597/FilterFive-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`FilterFive.signal`](../papers/reader-2027-01-03/Draft-R597/FilterFive.lean#L8) | `: p 1=1` | — |
| [`FilterFive.factor`](../papers/reader-2027-01-03/Draft-R597/FilterFive.lean#L10) | `(z : ℂ) : p z*(1+z^50)=1+z^250` | — |
| [`FilterFive.order`](../papers/reader-2027-01-03/Draft-R597/FilterFive.lean#L12) | `(z : ℂ) (h : IsPrimitiveRoot z 500) : z^250 = -1` | — |
| [`FilterFive.rejects`](../papers/reader-2027-01-03/Draft-R597/FilterFive.lean#L18) | `(z : ℂ) (h : IsPrimitiveRoot z 500) : p z=0` | — |
| [`FilterFive.phi`](../papers/reader-2027-01-03/Draft-R597/FilterFive.lean#L26) | `: Nat.totient 500 = 200` | — |
| [`FilterFive.span`](../papers/reader-2027-01-03/Draft-R597/FilterFive.lean#L32) | `(z : ℂ) (h : IsPrimitiveRoot z 500) (f : ℚ[X]) (hf : f ≠ 0) (hz : aeval z f = 0) : 200 ≤ f.natDegree` | — |
| [`FilterFive.smallest`](../papers/reader-2027-01-03/Draft-R597/FilterFive.lean#L40) | `(z : ℂ) (h : IsPrimitiveRoot z 500) (f : ℚ[X]) (hs : f.eval 1=1) (hz : aeval z f = 0) : 200 ≤ f.natDegree` | — |
| [`FilterFive.passband`](../papers/reader-2027-01-03/Draft-R597/FilterFive.lean#L46) | `(z : ℂ) (hu : ‖1+z^250‖ ≤ 1571/1000000) (hd : 19/10 ≤ ‖1+z^50‖) : ‖p z‖ < 83/100000` | — |
| [`FilterFive.signCode`](../papers/reader-2027-01-03/Draft-R597/FilterFive.lean#L51) | `(x : ℝ) : x-x+x-x+x=x ∧ x^2+(-x)^2+x^2+(-x)^2+x^2=5*x^2` | — |

## Draft-R597.Optics

[Open `papers/reader-2027-01-03/Draft-R597/Optics.lean`](../papers/reader-2027-01-03/Draft-R597/Optics.lean) · 76 lines · [Study](../papers/reader-2027-01-03/Draft-R597/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R597/Optics-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Optics.initial`](../papers/reader-2027-01-03/Draft-R597/Optics.lean#L12) | `(r : ℝ) : (9/8)^2-(3/4)^2+2*(9/8)*c r=(8+45/64+r)/3` | — |
| [`Optics.recoverEnergy`](../papers/reader-2027-01-03/Draft-R597/Optics.lean#L15) | `(r : ℝ) : 1-9*d r=r` | — |
| [`Optics.recoverPressure`](../papers/reader-2027-01-03/Draft-R597/Optics.lean#L17) | `(r p : ℝ) : 5/64+6*u r p=p-9*d r` | — |
| [`Optics.recoverBias`](../papers/reader-2027-01-03/Draft-R597/Optics.lean#L21) | `(r p b : ℝ) : score (d r) (u r p) (rate r p b)=2/3*b` | — |
| [`Optics.equation`](../papers/reader-2027-01-03/Draft-R597/Optics.lean#L26) | `(r p y a : ℝ) (hr : r=y*(999/1024+a*(y-3/8)^2)) (hp : p=2*a*y^2*(y-3/8)) : 2*(999/1024)*y^2+(p-2*r)*y-p*(3/8)=0` | — |
| [`Optics.uniqueness`](../papers/reader-2027-01-03/Draft-R597/Optics.lean#L30) | `(a b m p r : ℝ) (ha : 0 < a) (hb : 0 < b) (hm : 0 < m) (hp : 0 ≤ p) (h₁ : 2*m*a^2+(p-2*r)*a-p*(3/8)=0) (h₂ : 2*m*b^2+(p-2*r)*b-p*(3/8)=0) : a=b` | — |
| [`Optics.changes`](../papers/reader-2027-01-03/Draft-R597/Optics.lean#L38) | `(x y z i j k : ℝ) : score (x+i) (y+j) (z+k)-score x y z = k+27/4*i-8/3*(2*x+i)*i-3/4*j` | — |
| [`Optics.stability`](../papers/reader-2027-01-03/Draft-R597/Optics.lean#L42) | `(x y z i j k : ℝ) (hx : \|x\| ≤ 1/8) (hi : \|i\| ≤ 1/200) (hj : \|j\| ≤ 1/200) (hk : \|k\| ≤ 1/200) : \|score (x+i) (y+j) (z+k)-score x y z\| < 1/18` | — |
| [`Optics.compensated`](../papers/reader-2027-01-03/Draft-R597/Optics.lean#L60) | `: (69/64:ℝ)*(-25/69)+25/64=0 ∧ (9/32:ℝ)*(-25/69)+5/4=845/736 ∧ (1/3:ℝ)*(3/4)*(845/736)/2=845/5888` | — |

## Draft-R597.Period

[Open `papers/reader-2027-01-03/Draft-R597/Period.lean`](../papers/reader-2027-01-03/Draft-R597/Period.lean) · 70 lines · [Study](../papers/reader-2027-01-03/Draft-R597/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R597/Period-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Period.march`](../papers/reader-2027-01-03/Draft-R597/Period.lean#L6) | `(s : ℕ → α) (nextStep : ∀ i j, s i=s j → s (i+1)=s (j+1)) (i j : ℕ) (start : s i=s j) (k : ℕ) : s (i+k)=s (j+k)` | — |
| [`Period.shift`](../papers/reader-2027-01-03/Draft-R597/Period.lean#L12) | `(s : ℕ → α) {p : ℕ} (period : ∀ i, s (i+p)=s i) (k n : ℕ) : s (n+p*k)=s n` | — |
| [`Period.bounded`](../papers/reader-2027-01-03/Draft-R597/Period.lean#L18) | `[Fintype α] (s : ℕ → α) {p : ℕ} (hp : 0 < p) (period : ∀ i, s (i+p)=s i) (step : ∀ i j, s i=s j → s (i+1)=s (j+1)) : ∃ t : ℕ, 0<t ∧ t≤Fintype.card α ∧ ∀ n, s (n+t)=s n` | — |
| [`Period.repeats`](../papers/reader-2027-01-03/Draft-R597/Period.lean#L38) | `(f : ℕ → ℤ) {p : ℕ} (period : ∀ i, f (i+p)=f i) (k : ℕ) : ∑ i ∈ range (p*k), f i = (k:ℤ)*∑ i ∈ range p, f i` | — |
| [`Period.net`](../papers/reader-2027-01-03/Draft-R597/Period.lean#L47) | `(f : ℕ → ℤ) {p t : ℕ} (a : ∀ i, f (i+p)=f i) (b : ∀ i, f (i+t)=f i) (unit : ∑ i ∈ range p, f i = 1) : p ∣ t` | — |
| [`Period.predictor`](../papers/reader-2027-01-03/Draft-R597/Period.lean#L54) | `(x y : ℤ) (r : ℝ) (a : \|(x:ℝ)-r\| < 1/2) (b : \|(y:ℝ)-r\| < 1/2) : x=y` | — |

## Draft-R597.WaveBounds

[Open `papers/reader-2027-01-03/Draft-R597/WaveBounds.lean`](../papers/reader-2027-01-03/Draft-R597/WaveBounds.lean) · 52 lines · [Study](../papers/reader-2027-01-03/Draft-R597/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R597/WaveBounds-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`WaveBounds.energy`](../papers/reader-2027-01-03/Draft-R597/WaveBounds.lean#L5) | `(x y : ℝ) : (x+y)^2 ≤ 2*(x^2+y^2)` | — |
| [`WaveBounds.obstruction`](../papers/reader-2027-01-03/Draft-R597/WaveBounds.lean#L8) | `(a b q : ℝ) (h : q ≤ a+b) (pos : 0 ≤ q) (low : 2*(2359/100)*(789/100000-22/1000000*(2401/100+2/1000))^2 ≤ q^2) : (252/10000:ℝ)^2 < (a^2+b^2)/2` | — |
| [`WaveBounds.nonlinear`](../papers/reader-2027-01-03/Draft-R597/WaveBounds.lean#L13) | `(a b : ℝ) (h : 252/10000 < a) (e : a-b ≤ 42/10000) : 441/1000000 < b^2` | — |
| [`WaveBounds.common`](../papers/reader-2027-01-03/Draft-R597/WaveBounds.lean#L18) | `(x y d : ℝ) (h : d^2 ≤ x*y) (hd : 13 < d) (a : 0 ≤ x) (b : 0 ≤ y) : 26 < x+y` | — |
| [`WaveBounds.scale`](../papers/reader-2027-01-03/Draft-R597/WaveBounds.lean#L24) | `(r : ℝ) (h : r ≠ 0) : (2*r)/(1000000*r)=1/500000` | — |
| [`WaveBounds.attenuation`](../papers/reader-2027-01-03/Draft-R597/WaveBounds.lean#L27) | `(z b : ℝ) (hz : \|z\| ≤ 83/100000) (hu : b ≤ 12) : b*z^2 < 83/10^7` | — |
| [`WaveBounds.improvement`](../papers/reader-2027-01-03/Draft-R597/WaveBounds.lean#L33) | `(a b : ℝ) (hlo : 441/10^6 < a) (hup : b < 25/10^6) : 17*b < a` | — |
| [`WaveBounds.protectedCost`](../papers/reader-2027-01-03/Draft-R597/WaveBounds.lean#L36) | `(a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (ht : a^2 ≤ 62/100000000) (h : b ≤ a+42/10000+3/10^12) : b^2 < 25/10^6` | — |

## Draft-R598.Charge

[Open `papers/reader-2027-01-03/Draft-R598/Charge.lean`](../papers/reader-2027-01-03/Draft-R598/Charge.lean) · 55 lines · [Study](../papers/reader-2027-01-03/Draft-R598/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R598/Charge-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`NetRecord.sameRate`](../papers/reader-2027-01-03/Draft-R598/Charge.lean#L8) | `(u x a : ℂ) (hn : a ≠ 0) (h : u*a = x*a) : u=x` | — |
| [`NetRecord.pairSpread`](../papers/reader-2027-01-03/Draft-R598/Charge.lean#L11) | `(p x : ι → ℝ) (h : ∑ i, p i = 1) : ∑ i, ∑ j, p i*p j*(x i-x j)^2 = 2*((∑ i, p i*x i^2)-(∑ i, p i*x i)^2)` | — |
| [`NetRecord.failure`](../papers/reader-2027-01-03/Draft-R598/Charge.lean#L21) | `(p x : ι → ℝ) (A : ι → ι → ℝ) (C N L : ℝ) (hp : ∀ i, 0 ≤ p i) (hn : 0 < N) (hc : 0 ≤ C) (hm : ∀ i j, C*(x i-x j)^2 ≤ L) (norm : ∑ i, p i = 1) (cap : ∀ i j, A i j ≤ Real.exp (-(C*(x i-x j)^2/N))) : 2*((∑ i, p i*x i^2)-(∑ i, p…` | — |

## Draft-R598.Dicke

[Open `papers/reader-2027-01-03/Draft-R598/Dicke.lean`](../papers/reader-2027-01-03/Draft-R598/Dicke.lean) · 44 lines · [Study](../papers/reader-2027-01-03/Draft-R598/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R598/Dicke-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`ManySectors.blockTotal`](../papers/reader-2027-01-03/Draft-R598/Dicke.lean#L5) | `(x : ℝ) : (6626 - 4*x) + (1220 + 9*x) + (6626 - 4*x) = 14472 + x` | — |
| [`ManySectors.carrierPair`](../papers/reader-2027-01-03/Draft-R598/Dicke.lean#L9) | `(x y : ℝ) : (14472+x) + (-14473+y) = (x - 1/2)+(y - 1/2)` | — |
| [`ManySectors.sectorRatio`](../papers/reader-2027-01-03/Draft-R598/Dicke.lean#L13) | `(k m : ℝ) : 4*(m-k)*(k+1) = (m+1)^2 - (2*k+1-m)^2` | — |
| [`ManySectors.singular`](../papers/reader-2027-01-03/Draft-R598/Dicke.lean#L17) | `(s a x y : ℝ) (hs : 0 ≤ s) (ha : 0 ≤ a) : a^2*(x-y)^2 ≤ 2*((s*x-a*y)^2 + (s*y-a*x)^2)` | — |
| [`ManySectors.transport`](../papers/reader-2027-01-03/Draft-R598/Dicke.lean#L23) | `{ι : Type*} [Fintype ι] (s x y : ι → ℝ) (a e : ℝ) (hs : ∀ i, 0 ≤ s i) (ha : 0 ≤ a) (h : ∑ i, (s i*x i - a*y i)^2 ≤ e) (h' : ∑ i, (s i*y i - a*x i)^2 ≤ e) : a^2 * ∑ i, (x i - y i)^2 ≤ 4*e` | — |
| [`ManySectors.population`](../papers/reader-2027-01-03/Draft-R598/Dicke.lean#L33) | `(q a b m : ℝ) (hq : q ≥ 0) (h : a ≤ q*b) (hb : b ≤ m) : a ≤ q*m` | — |

## Draft-R598.Limit

[Open `papers/reader-2027-01-03/Draft-R598/Limit.lean`](../papers/reader-2027-01-03/Draft-R598/Limit.lean) · 58 lines · [Study](../papers/reader-2027-01-03/Draft-R598/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R598/Limit-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`SpatialLimits.minWeight`](../papers/reader-2027-01-03/Draft-R598/Limit.lean#L5) | `(a b t f : ℝ) (ha : 0 < a) (h : a*t^2 ≤ b) (hf : 0 ≤ f) (hu : f ≤ 1) (ht : t^2 ≤ 1) : (1-b/a)*f ≤ 1-t^2` | — |
| [`SpatialLimits.separated`](../papers/reader-2027-01-03/Draft-R598/Limit.lean#L12) | `{ι κ : Type*} [Fintype ι] [Fintype κ] [DecidableEq κ] (p w m : ι → ℝ) (X : κ → ℝ) (K : ι → κ → κ → ℝ) (d : ℝ) (h : ∀ j, m j ≤ w j) (hp : ∀ j, 0 ≤ p j) (expansion : ∀ j, m j * p j = ∑ a, ∑ b, K j a b * (X a * X b)) (kernel : ∀…` | — |
| [`SpatialLimits.receiver`](../papers/reader-2027-01-03/Draft-R598/Limit.lean#L31) | `{ι : Type*} [Fintype ι] (a b : ι → ℝ) (ha : ∀ i, 0 ≤ a i) (hb : ∀ i, 0 ≤ b i) (H : ∑ i, a i = 1) (J : ∑ i, b i = 1) : ∑ i, Real.sqrt (a i * b i) ≤ 1` | — |
| [`SpatialLimits.aliasFloor`](../papers/reader-2027-01-03/Draft-R598/Limit.lean#L42) | `(N a M : ℝ) (hn : 0 < N) (ha : 0 ≤ a) (hm : a ≤ M) : a/(N+M) ≤ 1-Real.exp (-(a/N))` | — |

## Draft-R598.Nine

[Open `papers/reader-2027-01-03/Draft-R598/Nine.lean`](../papers/reader-2027-01-03/Draft-R598/Nine.lean) · 111 lines · [Argument](../papers/reader-2027-01-03/Draft-R598/Nine.md) · [Study](../papers/reader-2027-01-03/Draft-R598/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R598/Nine-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Nine.optical`](../papers/reader-2027-01-03/Draft-R598/Nine.lean#L12) | `(A β : ℝ) : rate A β - rate 0 β = 255/512*A + 625/124416*A^2` | — |
| [`Nine.halfPeriod`](../papers/reader-2027-01-03/Draft-R598/Nine.lean#L17) | `(z : ℂ) (h : IsPrimitiveRoot z 500) : z^250 = -1` | — |
| [`Nine.returns`](../papers/reader-2027-01-03/Draft-R598/Nine.lean#L24) | `(z : ℂ) (h : IsPrimitiveRoot z 500) : 1+z^50+z^100+z^150+z^200 ≠ 0` | — |
| [`Nine.positive`](../papers/reader-2027-01-03/Draft-R598/Nine.lean#L31) | `(z : ℂ) (h : IsPrimitiveRoot z 500) : z^300+z^500+z^700+z^900+z^1100=0` | — |
| [`Nine.negative`](../papers/reader-2027-01-03/Draft-R598/Nine.lean#L41) | `(z : ℂ) (h : IsPrimitiveRoot z 500) : 1+z^150+z^1250+z^1400=0` | — |
| [`Nine.localCancel`](../papers/reader-2027-01-03/Draft-R598/Nine.lean#L48) | `(z A B : ℂ) (h : IsPrimitiveRoot z 500) : A*(z^300+z^500+z^700+z^900+z^1100)+B*(1+z^150+z^1250+z^1400)=0` | — |
| [`Nine.net`](../papers/reader-2027-01-03/Draft-R598/Nine.lean#L53) | `(x : ℝ) : 5*x+4*(-x)=x` | — |
| [`Nine.sharpWindow`](../papers/reader-2027-01-03/Draft-R598/Nine.lean#L55) | `(z : ℂ) (h : IsPrimitiveRoot z 500) : 1-z^150-z^1100+z^1250 ≠ 0` | — |
| [`Nine.narrow`](../papers/reader-2027-01-03/Draft-R598/Nine.lean#L78) | `(r : ℝ) (hu : r ≤ 33754/100000) (π₀ : ℝ) (hp : 3141/1000 ≤ π₀) : 1*(2*π₀/1000)+2*r < 109*(2*π₀/1000)` | — |
| [`Nine.tidalGap`](../papers/reader-2027-01-03/Draft-R598/Nine.lean#L82) | `(u v e₀ e₁ d₀ d₁ ε : ℝ) (hu : \|e₀\| ≤ ε) (hv : \|e₁\| ≤ ε) (hw : \|d₀\| ≤ ε) (hx : \|d₁\| ≤ ε) (hg : 4*128*ε < v-u) : u + 128*(e₁-e₀) < v + 128*(d₁-d₀)` | — |
| [`Nine.precision`](../papers/reader-2027-01-03/Draft-R598/Nine.lean#L88) | `: (4*128*80:ℝ)<42353 ∧ (4*128*160:ℝ)<86864` | — |
| [`Nine.radius`](../papers/reader-2027-01-03/Draft-R598/Nine.lean#L90) | `(v d p : ℝ) (hv : v ≤ 1634/1000) (hd : 223/100 ≤ d) (hp : 3141/1000 ≤ p) : 2*(v-1)/d < 57/100 ∧ 57/100 < 92*(2*p/1000)` | — |

## Draft-R598.ReaderStrain

[Open `papers/reader-2027-01-03/Draft-R598/ReaderStrain.lean`](../papers/reader-2027-01-03/Draft-R598/ReaderStrain.lean) · 92 lines · [Study](../papers/reader-2027-01-03/Draft-R598/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R598/ReaderStrain-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`ReaderStrain.weylBound`](../papers/reader-2027-01-03/Draft-R598/ReaderStrain.lean#L6) | `(a w p : ℝ) (ha : 0 ≤ a) (hp : 0 ≤ p) (h : a * w ≤ 2 * Real.sqrt p * Real.sqrt (1 - w ^ 2)) (hw : 0 ≤ w) (hw1 : w ≤ 1) : (a ^ 2 + 4 * p) * w ^ 2 ≤ 4 * p` | — |
| [`ReaderStrain.supportLine`](../papers/reader-2027-01-03/Draft-R598/ReaderStrain.lean#L16) | `(u v s : ℝ) (hu : 0 ≤ u) (h : 1 ≤ u*v) : 2*s ≤ s^2 * u + v` | — |
| [`ReaderStrain.budget`](../papers/reader-2027-01-03/Draft-R598/ReaderStrain.lean#L22) | `{ι : Type*} (S : Finset ι) (u v : ι → ℝ) (t s : ℝ) (hu : ∀ i ∈ S, 0 ≤ u i) (h : ∀ i ∈ S, 1 ≤ u i*v i) (he : (∑ i ∈ S, u i) + (∑ i ∈ S, v i) ≤ 2*t*S.card) (hs : 1 < s) (cap : 0 ≤ s^2 - 2*t*s + 1) : (∑ i ∈ S, v i) ≤ s*S.card` | — |
| [`ReaderStrain.firstCap`](../papers/reader-2027-01-03/Draft-R598/ReaderStrain.lean#L34) | `: (0 : ℝ) ≤ (521/100)^2 - 2*(27/10)*(521/100)+1` | — |
| [`ReaderStrain.secondCap`](../papers/reader-2027-01-03/Draft-R598/ReaderStrain.lean#L36) | `: (0 : ℝ) ≤ (121/10)^2 - 2*(121/20)*(121/10)+1` | — |
| [`ReaderStrain.choosePlacement`](../papers/reader-2027-01-03/Draft-R598/ReaderStrain.lean#L39) | `{ι : Type*} (S : Finset ι) (h : S.Nonempty) (q : ι → ℝ) (s : ℝ) (bound : ∑ i ∈ S, q i ≤ s*S.card) : ∃ i ∈ S, q i ≤ s` | — |
| [`ReaderStrain.tangent`](../papers/reader-2027-01-03/Draft-R598/ReaderStrain.lean#L47) | `(x a w : ℝ) (hx : 0 ≤ x) (ha : 0 < a) (h : (x+a)*w^2 ≤ x) : (1+a)^2*w^2 ≤ a*x+1` | — |
| [`ReaderStrain.meanOverlap`](../papers/reader-2027-01-03/Draft-R598/ReaderStrain.lean#L52) | `{ι : Type*} (S : Finset ι) (x w : ι → ℝ) (a : ℝ) (hx : ∀ i ∈ S, 0 ≤ x i) (ha : 0 < a) (h : ∀ i ∈ S, (x i+a)*(w i)^2 ≤ x i) (cap : ∑ i ∈ S, x i ≤ (S.card:ℝ)) : (1+a)*(∑ i ∈ S, w i)^2 ≤ (S.card:ℝ)^2` | — |
| [`ReaderStrain.compression`](../papers/reader-2027-01-03/Draft-R598/ReaderStrain.lean#L68) | `(s : ℝ) (h : 1+s ≠ 0) : (1/(1+s)-3/8)^2 - (1-3/8:ℝ)^2 + 5/4*s = s^2 * (5/4/(1+s) + 1/(1+s)^2)` | — |
| [`ReaderStrain.averageCompression`](../papers/reader-2027-01-03/Draft-R598/ReaderStrain.lean#L75) | `(s : ℝ) (hp : 1+s ≠ 0) (hm : 1-s ≠ 0) (h : 1-s^2 ≠ 0) : ((1/(1+s)-3/8)^2+(1/(1-s)-3/8)^2-2*(1-3/8:ℝ)^2)/2 - 9/4*s^2 = s^4 * (5/4/(1-s^2) + (3-s^2)/(1-s^2)^2)` | — |

## Draft-R599.Carrier

[Open `papers/reader-2027-01-03/Draft-R599/Carrier.lean`](../papers/reader-2027-01-03/Draft-R599/Carrier.lean) · 64 lines · [Argument](../papers/reader-2027-01-03/Draft-R599/Carrier.md) · [Study](../papers/reader-2027-01-03/Draft-R599/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R599/Carrier-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Carrier.exactBranch`](../papers/reader-2027-01-03/Draft-R599/Carrier.lean#L5) | `(x y z : ℂ) (σ : ℝ) (h : σ ≤ ‖x+y‖) (nearest : ‖x^2-z‖ ≤ ‖y^2-z‖) : σ * ‖x-y‖ ≤ 2 * ‖y^2-z‖` | — |
| [`Carrier.spectral`](../papers/reader-2027-01-03/Draft-R599/Carrier.lean#L14) | `{ι : Type*} [Fintype ι] (p a b : ι → ℝ) (σ : ℝ) (hp : ∀ i, 0 ≤ p i) (ha : ∀ i, 0 ≤ a i) (hs : 0 ≤ σ) (h : ∀ i, σ * a i ≤ 2 * b i) : σ^2*(∑ i, p i*(a i)^2) ≤ 4*(∑ i, p i*(b i)^2)` | — |
| [`Carrier.flipPair`](../papers/reader-2027-01-03/Draft-R599/Carrier.lean#L24) | `(x y : ℝ) : (x+y)^2-(x-y)^2=4*x*y` | — |
| [`Carrier.pairedFloor`](../papers/reader-2027-01-03/Draft-R599/Carrier.lean#L27) | `{ι : Type*} [Fintype ι] (x : ι → ℝ) (b : ι → ℝ) (r : ℝ) (hr : 0 < r) (h : ∀ i, 0 < b i) (bound : ∀ i, b i ≤ (Real.cos (x i))^2) : 0 < r * ∏ i, (Real.cos (x i))^2` | — |
| [`Carrier.exchangeStep`](../papers/reader-2027-01-03/Draft-R599/Carrier.lean#L33) | `(M k : ℝ) (hm : 250000 ≤ M) (hr : \|k-M/2\| ≤ 10001) : (45/100)*M ≤ M-1-k` | — |
| [`Carrier.bias`](../papers/reader-2027-01-03/Draft-R599/Carrier.lean#L37) | `(α β : ℝ) (m : ℕ → ℂ) (n p : ℕ) (h : ∀ j, n ≤ j → j < p → ‖m (j+1)-m j‖ ≤ α/β) (le : n ≤ p) : ‖m p - m n‖ ≤ (p-n:ℕ)*(α/β)` | — |
| [`Carrier.parityBound`](../papers/reader-2027-01-03/Draft-R599/Carrier.lean#L47) | `(F G e o t u : ℝ) (hs : e+o=1) (h : F=t+u) (k : G=t-u) (ht : t ≤ e^2+o^2) : 2*e*o ≤ max (1-F) (1-G)` | — |
| [`Carrier.phaseParity`](../papers/reader-2027-01-03/Draft-R599/Carrier.lean#L53) | `(k M odd : ℤ) : (k-2*odd) - (k-M) = M - 2*odd` | — |

## Draft-R599.Control

[Open `papers/reader-2027-01-03/Draft-R599/Control.lean`](../papers/reader-2027-01-03/Draft-R599/Control.lean) · 70 lines · [Argument](../papers/reader-2027-01-03/Draft-R599/Control.md) · [Study](../papers/reader-2027-01-03/Draft-R599/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R599/Control-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`LocalCompression.transverse`](../papers/reader-2027-01-03/Draft-R599/Control.lean#L6) | `(A C L P R : ℝ) (eq : 2*A*C + A^2 = R+L) : -(2*A+C)*A + (R-P)/2 = -(3*A^2+L+P)/2` | — |
| [`LocalCompression.volume`](../papers/reader-2027-01-03/Draft-R599/Control.lean#L10) | `(A C V : ℝ) : (2*A+C)^2*V - ((A^2+2*C*A)*V)*3 = (A-C)^2*V` | — |
| [`LocalCompression.keyRatio`](../papers/reader-2027-01-03/Draft-R599/Control.lean#L14) | `(Y K r F d : ℝ) (h : F=Y*(1+2*r)) (dy : d=(F-3*Y)/2-K) : Y*(r-1)=d+K` | — |
| [`LocalCompression.damping`](../papers/reader-2027-01-03/Draft-R599/Control.lean#L18) | `(r s : ℝ) (hr : 83/100 ≤ r) (hs : s ≤ 45/400) : 1/2 < r - s*(2+r)` | — |
| [`LocalCompression.barrier`](../papers/reader-2027-01-03/Draft-R599/Control.lean#L23) | `(E W : ℝ) (caps : (1-45/400)*E ≤ W) (start : W ≤ (1+36/400)*(14/100)) : E < 18/100` | — |
| [`LocalCompression.halfInteger`](../papers/reader-2027-01-03/Draft-R599/Control.lean#L27) | `(i k s : ℤ) : (k+s) - (i+1)/2 = (k-i/2)+s-i%2` | — |
| [`LocalCompression.splitCoefficients`](../papers/reader-2027-01-03/Draft-R599/Control.lean#L31) | `(a b x y : ℝ) (unit : a^2+b^2=1) : (a*x+b*y)^2 + (-b*x+a*y)^2 = x^2+y^2` | — |
| [`LocalCompression.affinity`](../papers/reader-2027-01-03/Draft-R599/Control.lean#L35) | `{ι : Type*} [Fintype ι] (a b x : ι → ℝ) (ha : ∑ i, (a i)^2 = 1) (hb : ∑ i, (b i)^2 = 1) : (∑ i, x i*((a i)^2-(b i)^2))^2 ≤ (2-2*∑ i, a i*b i)*(2*∑ i, (x i)^2*((a i)^2+(b i)^2))` | — |
| [`LocalCompression.coverage`](../papers/reader-2027-01-03/Draft-R599/Control.lean#L55) | `(M a e v R : ℝ) (h : v*(M-a)*(M-1) ≤ e*(M^2*a+R*(M-a)*(M-1))) : (v-e*R)*(M-1)*M ≤ a*((v-e*R)*(M-1)+e*M^2)` | — |

## Draft-R599.Mix

[Open `papers/reader-2027-01-03/Draft-R599/Mix.lean`](../papers/reader-2027-01-03/Draft-R599/Mix.lean) · 103 lines · [Argument](../papers/reader-2027-01-03/Draft-R599/Mix.md) · [Study](../papers/reader-2027-01-03/Draft-R599/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R599/Mix-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`OpticalMix.sqCarrier`](../papers/reader-2027-01-03/Draft-R599/Mix.lean#L5) | `(c d e t : ℝ) (he : e^2=1) (ht : t^2=1/4) : e * (e*c+d*t)^2 = e*(c^2+d^2/4) + 2*c*d*t` | — |
| [`OpticalMix.source`](../papers/reader-2027-01-03/Draft-R599/Mix.lean#L9) | `(s : ℝ) : (1229^2-1220^2) + s*(6622^2-6626^2) = 22041 - 52992*s` | — |
| [`OpticalMix.detCarrier`](../papers/reader-2027-01-03/Draft-R599/Mix.lean#L12) | `(s : ℝ) : (9-4*s)*(22041+52992*s)-(9+4*s)*(22041-52992*s)=777528*s` | — |
| [`OpticalMix.sample`](../papers/reader-2027-01-03/Draft-R599/Mix.lean#L15) | `(M R n a b c d : ℝ) : ((M/2-(n+R))/2*a + (n+R+M/2)/2*b - ((M/2-(n-R))/2*d + (n-R+M/2)/2*c)) = M*(a+b-c-d)/4 + R*(b-a-d+c)/2 + n*(b-a+d-c)/2` | — |
| [`OpticalMix.populations`](../papers/reader-2027-01-03/Draft-R599/Mix.lean#L20) | `(M n r : ℤ) (h : 4 ∣ M) (h' : 2 ∣ n-r) (hm : 250000 ≤ M) (hn : \|n\| ≤ 10000) (hr : \|r\| ≤ 17) : ∃ i j : ℤ, 0 ≤ i ∧ i ≤ M/2 ∧ 0 ≤ j ∧ j ≤ M/2 ∧ i+j-M/2=n ∧ i-j=r` | — |
| [`OpticalMix.sectorParity`](../papers/reader-2027-01-03/Draft-R599/Mix.lean#L27) | `(A B C D E F G H : ℤ) : (A-E+B-F+C-G+D-H) + 2*(E+F+G+H) = A+B+C+D+E+F+G+H` | — |
| [`OpticalMix.residues`](../papers/reader-2027-01-03/Draft-R599/Mix.lean#L30) | `(x y : ℤ) (h : 64 ∣ x-y) (g : 25 ∣ x-y) : 1600 ∣ x-y` | — |
| [`OpticalMix.cancel`](../papers/reader-2027-01-03/Draft-R599/Mix.lean#L33) | `(a b c d R n : ℝ) : a*(b*R+d*n)-b*(a*R+c*n)=(a*d-b*c)*n` | — |
| [`OpticalMix.bestSlope`](../papers/reader-2027-01-03/Draft-R599/Mix.lean#L36) | `(a b c d s : ℝ) : (a^2+b^2)*((c+s*a)^2+(d+s*b)^2) = (a*d-b*c)^2 + (a*c+b*d+s*(a^2+b^2))^2` | — |
| [`OpticalMix.minimizer`](../papers/reader-2027-01-03/Draft-R599/Mix.lean#L40) | `(a b c d : ℝ) (h : 0 < a^2+b^2) : (a^2+b^2)*((c+(-(a*c+b*d)/(a^2+b^2))*a)^2+ (d+(-(a*c+b*d)/(a^2+b^2))*b)^2) = (a*d-b*c)^2` | — |
| [`OpticalMix.variance`](../papers/reader-2027-01-03/Draft-R599/Mix.lean#L45) | `{ι : Type*} [Fintype ι] (p x : ι → ℝ) (u : ∑ i, p i=1) : ∑ i, ∑ j, p i*p j*(x i-x j)^2 = 2*((∑ i, p i*x i^2)-(∑ i, p i*x i)^2)` | — |
| [`OpticalMix.cutoff`](../papers/reader-2027-01-03/Draft-R599/Mix.lean#L56) | `: (1/512:ℝ) < (3/8) * 6.28/1000 ∧ (250000:ℝ)*(2/10^9)^2/(2*(1/10^7)^2)=50` | — |
| [`OpticalMix.pointerForm`](../papers/reader-2027-01-03/Draft-R599/Mix.lean#L60) | `{ι : Type*} [Fintype ι] (c : ℝ) (e x : ι → ℝ) : ∑ i, ∑ j, x i * (c * e i * e j) * x j = c * (∑ i, e i * x i)^2` | — |
| [`OpticalMix.momentGram`](../papers/reader-2027-01-03/Draft-R599/Mix.lean#L69) | `{ι : Type*} [Fintype ι] (p x : ι → ℝ) (a : ∀ i, 0 ≤ p i) (g : ℕ → ℝ) (h : ∀ k ≤ 16, ∑ i, p i * x i ^ k = g k) (j k : ℕ) (hj : j ≤ 8) (hk : k ≤ 8) : ∑ i, (Real.sqrt (p i) * x i ^ j) * (Real.sqrt (p i) * x i ^ k) = g (j+k)` | — |
| [`OpticalMix.parityRead`](../papers/reader-2027-01-03/Draft-R599/Mix.lean#L79) | `(a b c d t : ℝ) (h : t^2=1/2) : ((a+t*b-t*d) + (1+2*t)*(t*b+c+t*d) + (a-t*b+t*d) + (2*t-1)*(t*b-c+t*d))/2 = a+b+c+d ∧ (1^2+(1+2*t)^2+1^2+(2*t-1)^2)/4 = 2` | — |

## Draft-R599.Prefix

[Open `papers/reader-2027-01-03/Draft-R599/Prefix.lean`](../papers/reader-2027-01-03/Draft-R599/Prefix.lean) · 60 lines · [Study](../papers/reader-2027-01-03/Draft-R599/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R599/Prefix-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`LongWaves.step`](../papers/reader-2027-01-03/Draft-R599/Prefix.lean#L10) | `(w : ℕ → ℤ) (n : ℤ) (N : ℕ) (q : ℝ) (i : ℕ) : pos w n N q (i+1) - pos w n N q i = (w i:ℝ)-(n:ℝ)/N` | — |
| [`LongWaves.periodic`](../papers/reader-2027-01-03/Draft-R599/Prefix.lean#L15) | `(w : ℕ → ℤ) (n : ℤ) {N : ℕ} (q : ℝ) (hn : 0 < N) (net : running w N = n) : pos w n N q N = pos w n N q 0` | — |
| [`LongWaves.mod_one`](../papers/reader-2027-01-03/Draft-R599/Prefix.lean#L25) | `(w : ℕ → ℤ) (n : ℤ) (N : ℕ) (q : ℝ) (i : ℕ) : (∃ a : ℤ, pos w n N q i + (i:ℝ)*(n:ℝ)/N + q = (a:ℝ))` | — |
| [`LongWaves.sum_mode`](../papers/reader-2027-01-03/Draft-R599/Prefix.lean#L31) | `{N : ℕ} (z : ℂ) (h : z^N=1) (h' : z ≠ 1) : (∑ i ∈ range N, z^i) = 0` | — |
| [`LongWaves.observed`](../papers/reader-2027-01-03/Draft-R599/Prefix.lean#L37) | `(a u v : ℂ) (h : 2*‖u-a‖ < ‖a‖) (b : 2*‖v‖ < ‖a‖) : ‖v‖ < ‖u‖` | — |
| [`LongWaves.remnant`](../papers/reader-2027-01-03/Draft-R599/Prefix.lean#L44) | `(p q : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q) (he : p^2 ≤ q) (h : 2 * Real.sqrt q < 1) : 0 < 1 - 2*p` | — |
| [`LongWaves.budget`](../papers/reader-2027-01-03/Draft-R599/Prefix.lean#L49) | `(x y k : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (h : k^2 ≤ x*y) : 2*k ≤ x+y` | — |

## Draft-R600.Discrete

[Open `papers/reader-2027-01-03/Draft-R600/Discrete.lean`](../papers/reader-2027-01-03/Draft-R600/Discrete.lean) · 77 lines · [Argument](../papers/reader-2027-01-03/Draft-R600/Discrete.md) · [Study](../papers/reader-2027-01-03/Draft-R600/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R600/Discrete-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`LocalRecord.exact_net`](../papers/reader-2027-01-03/Draft-R600/Discrete.lean#L9) | `(m n b : ℤ) : 2*(k2 m n b - m) + 9*(k9 m n b - m) = n` | — |
| [`LocalRecord.route_a`](../papers/reader-2027-01-03/Draft-R600/Discrete.lean#L14) | `(m n b : ℤ) : k2 m (n+1) b = k2 m n b - 4 ∧ k9 m (n+1) b = k9 m n b + 1` | — |
| [`LocalRecord.route_b`](../papers/reader-2027-01-03/Draft-R600/Discrete.lean#L19) | `(m n b : ℤ) : k2 m (n+1) (b+1) = k2 m n b + 5 ∧ k9 m (n+1) (b+1) = k9 m n b - 1` | — |
| [`LocalRecord.linear_combination`](../papers/reader-2027-01-03/Draft-R600/Discrete.lean#L24) | `(u v : ℝ) : 689*(-4*u + v) + 697*(5*u - v) = 729*u - 8*v` | — |
| [`LocalRecord.first_and_third`](../papers/reader-2027-01-03/Draft-R600/Discrete.lean#L27) | `: (729:ℝ)*2-8*9=1386 ∧ (729:ℝ)*2^3-8*9^3=0` | — |
| [`LocalRecord.odd_product`](../papers/reader-2027-01-03/Draft-R600/Discrete.lean#L30) | `(x y : ℝ) : 729^2*2^6*x + (8:ℝ)^2*9^6*x - 2*729*8*(2*9)^3*y = 5832^2 * (2*x - 2*y)` | — |
| [`LocalRecord.triangular`](../papers/reader-2027-01-03/Draft-R600/Discrete.lean#L34) | `(j : ℝ) (hj : 1 ≤ j) : (2*j^3+j)/3 * (3/j^2) ≥ 2*j` | — |
| [`LocalRecord.indicator_variance`](../papers/reader-2027-01-03/Draft-R600/Discrete.lean#L40) | `(n k p : ℝ) (hn : 4 ≤ n) (hk : n/4 ≤ k) (hk' : k ≤ n) (hp : 0 ≤ p) : (n-k)/(k*(n-1)) * (1-p) ≤ 4/n` | — |
| [`LocalRecord.moments`](../papers/reader-2027-01-03/Draft-R600/Discrete.lean#L51) | `{ι : Type*} (s : Finset ι) (a b f : ι → ℝ) (m : ℝ) : (∑ i ∈ s, (a i ^ 2 - b i ^ 2) * (f i - m))^2 ≤ (∑ i ∈ s, (a i - b i)^2) * (∑ i ∈ s, ((a i + b i)*(f i - m))^2)` | — |
| [`LocalRecord.overlap`](../papers/reader-2027-01-03/Draft-R600/Discrete.lean#L61) | `(d v b : ℝ) (hv : 0 < v) (h : d^2 ≤ 4*(1-b)*(2*v+d^2/2)) : d^2/(8*v+2*d^2) ≤ 1-b` | — |

## Draft-R600.Ratio

[Open `papers/reader-2027-01-03/Draft-R600/Ratio.lean`](../papers/reader-2027-01-03/Draft-R600/Ratio.lean) · 34 lines · [Argument](../papers/reader-2027-01-03/Draft-R600/Ratio.md) · [Study](../papers/reader-2027-01-03/Draft-R600/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R600/Ratio-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`RoomRatio.translation`](../papers/reader-2027-01-03/Draft-R600/Ratio.lean#L5) | `(gain x y c z : ℂ) (hg : gain ≠ 0) (hc : c ≠ 0) (hz : z ≠ 0) : ((gain * x * z) * (gain * y / z)) / (gain * c)^2 = (x*y)/c^2` | — |
| [`RoomRatio.tilt`](../papers/reader-2027-01-03/Draft-R600/Ratio.lean#L9) | `(a b : ℝ) (h : a ≤ b) (ha : a < 1/3) (hb : b < 1/3) : (1-a)/(1-3*a) ≤ (1-b)/(1-3*b)` | — |
| [`RoomRatio.separate`](../papers/reader-2027-01-03/Draft-R600/Ratio.lean#L14) | `(a b d e : ℝ) (he : 0 ≤ e) (hu : e < 1) (h : b * d * (1 + e)^2 < a * (1 - e)^2) : b * d * (1+e) / (1-e) < a * (1-e) / (1+e)` | — |
| [`RoomRatio.nearPair`](../papers/reader-2027-01-03/Draft-R600/Ratio.lean#L20) | `: (229925447:ℝ)*(2499/2497)*(1+1/1000)^2 < 231045797*(1-1/1000)^2` | — |
| [`RoomRatio.sharpTolerance`](../papers/reader-2027-01-03/Draft-R600/Ratio.lean#L24) | `: (229925447:ℝ)*(1+1215/1000000)^2 < 231045797*(1-1215/1000000)^2 ∧ (231045849:ℝ)*(1-1216/1000000)^2 < 229925384*(1+1216/1000000)^2` | — |

## Draft-R600.Slice

[Open `papers/reader-2027-01-03/Draft-R600/Slice.lean`](../papers/reader-2027-01-03/Draft-R600/Slice.lean) · 81 lines · [Argument](../papers/reader-2027-01-03/Draft-R600/Slice.md) · [Study](../papers/reader-2027-01-03/Draft-R600/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R600/Slice-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`SliceCode.centered`](../papers/reader-2027-01-03/Draft-R600/Slice.lean#L6) | `(N t v q : ℝ) (_hN : N ≠ 0) (h : t=N*q) : v-2*q*t+N*q^2 = v-t^2/N` | — |
| [`SliceCode.source`](../papers/reader-2027-01-03/Draft-R600/Slice.lean#L12) | `(y : ℝ) : ((25/64)*y+3*(5/4)*y)/6=(265/384)*y` | — |
| [`SliceCode.varianceSum`](../papers/reader-2027-01-03/Draft-R600/Slice.lean#L15) | `{ι : Type*} [Fintype ι] (a : ι → ℝ) (s r : ℝ) (h : ∑ i, a i=s) (mean : s=Fintype.card ι*r) : ∑ i, (a i-r)^2 = (∑ i, (a i)^2)-s*r` | — |
| [`SliceCode.sourceGrid`](../papers/reader-2027-01-03/Draft-R600/Slice.lean#L24) | `(s j d : ℤ) : 1220*(s*j)-s*(1220*j)+0*d=0` | — |
| [`SliceCode.addPair`](../papers/reader-2027-01-03/Draft-R600/Slice.lean#L26) | `(q c d t : ℝ) (hd : d ≠ 0) : q-c+(t-q+c)/(2*d^2)*(2*d^2)=t` | — |
| [`SliceCode.cubic`](../papers/reader-2027-01-03/Draft-R600/Slice.lean#L31) | `(x r t : ℝ) : (3*x*t*r + (t^2-1)*x^3)+x^3-3*x*t*(r+t*x^2)+2*t^2*x^3=0` | — |
| [`SliceCode.quartic`](../papers/reader-2027-01-03/Draft-R600/Slice.lean#L34) | `(x r t b : ℝ) : (b-x^4+6*x^2*t^2*r+t^3*x^4)+x^4 -4*x*t*(3*x*t*r+t^2*x^3)+6*x^2*t^2*(r+t*x^2)-3*x^4*t^3=b` | — |
| [`SliceCode.squareCost`](../papers/reader-2027-01-03/Draft-R600/Slice.lean#L38) | `(x r t y : ℝ) : (y-2*x^2*(1-t)*r+x^4*(1-t)^2)+ 2*x^2*(1-t)*(r-x^2*(1-t))+x^4*(1-t)^2=y` | — |
| [`SliceCode.degreeBarrier`](../papers/reader-2027-01-03/Draft-R600/Slice.lean#L42) | `(P : Polynomial ℝ) (S : Finset ℝ) (v : ℝ) (size : S.card = 31) (deg : P.natDegree ≤ 30) (roots : ∀ x ∈ S, P.eval x = 0) (top : P.coeff 30 = 31*v) : v=0` | — |
| [`SliceCode.noFraction`](../papers/reader-2027-01-03/Draft-R600/Slice.lean#L58) | `(y : ℝ) (A : ℝ) (hA : 1 < A) (hy : y ≤ 0 ∨ 1220 ≤ y) : y ≠ 1220/A` | — |
| [`SliceCode.threshold`](../papers/reader-2027-01-03/Draft-R600/Slice.lean#L68) | `: (1+(32:ℚ)/6000)^29<2` | — |

## Draft-R600.Transport

[Open `papers/reader-2027-01-03/Draft-R600/Transport.lean`](../papers/reader-2027-01-03/Draft-R600/Transport.lean) · 40 lines · [Study](../papers/reader-2027-01-03/Draft-R600/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R600/Transport-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`Room.singularResidual`](../papers/reader-2027-01-03/Draft-R600/Transport.lean#L5) | `(x : ℝ) (hx : 0 ≤ x) : \|1 - x * (3 - x^2) / 2\| ≤ (x^2 - 1)^2` | — |
| [`Room.polynomialLift`](../papers/reader-2027-01-03/Draft-R600/Transport.lean#L12) | `{ι : Type*} [Fintype ι] (x : ι → ℝ) (hx : ∀ i, 0 ≤ x i) (w : ι → ℝ) (hw : ∀ i, 0 ≤ w i) : ∑ i, w i * (1 - x i * (3 - x i ^ 2) / 2) ^ 2 ≤ ∑ i, w i * (x i ^ 2 - 1) ^ 4` | — |
| [`Room.cubicCancel`](../papers/reader-2027-01-03/Draft-R600/Transport.lean#L23) | `(x y : ℂ) : (7 * (1+x) - (1+8*x+y-x))/6 = 1-y/6` | — |
| [`Room.correctBoth`](../papers/reader-2027-01-03/Draft-R600/Transport.lean#L26) | `(a b c d : ℂ) : (7*(1+a+b) - (1+8*a+c-a+d))/6 - 1 = (7*b-c-d)/6` | — |
| [`Room.amplification`](../papers/reader-2027-01-03/Draft-R600/Transport.lean#L29) | `(x : ℝ) (hx : 0 ≤ x) (hx1 : x ≤ 1) : 1/4 ≤ 1+x-7*x^2/4` | — |
| [`Room.fixedAngle`](../papers/reader-2027-01-03/Draft-R600/Transport.lean#L32) | `(x : ℝ) : (1-3*x/2)^2 + 4*x*(1-x) = 1+x-7*x^2/4` | — |

## Draft-R600.Transverse

[Open `papers/reader-2027-01-03/Draft-R600/Transverse.lean`](../papers/reader-2027-01-03/Draft-R600/Transverse.lean) · 68 lines · [Argument](../papers/reader-2027-01-03/Draft-R600/Transverse.md) · [Study](../papers/reader-2027-01-03/Draft-R600/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R600/Transverse-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`TiltedLaunch.normalProjection`](../papers/reader-2027-01-03/Draft-R600/Transverse.lean#L6) | `(a u t : ℝ) : a * (1 / 2 - 3 / 2 * (1-u)) + (1-u)*t = -(1 - 3 / 2 * u)*a + (1-u)*t` | — |
| [`TiltedLaunch.extremePair`](../papers/reader-2027-01-03/Draft-R600/Transverse.lean#L10) | `(a u t : ℝ) : t - (a * (1 / 2 - 3 / 2 * (1-u)) + (1-u)*t) - u*t = (1 - 3 / 2 * u)*a` | — |
| [`TiltedLaunch.firstImage`](../papers/reader-2027-01-03/Draft-R600/Transverse.lean#L14) | `(u : ℝ) : (3/4:ℝ)/(2*(9/8))*(-3/2)*u/2 = -u/4` | — |
| [`TiltedLaunch.traceBound`](../papers/reader-2027-01-03/Draft-R600/Transverse.lean#L17) | `(u t : ℝ) (ht : u^2/8 ≤ t) : 1/19 ≤ t + (1-3*u/2)^2` | — |
| [`TiltedLaunch.tiltedPower`](../papers/reader-2027-01-03/Draft-R600/Transverse.lean#L21) | `(u : ℝ) : (1-3*u/2)^2 + 4*(1-u)*u = 1 + u - 7/4*u^2` | — |
| [`TiltedLaunch.allDirections`](../papers/reader-2027-01-03/Draft-R600/Transverse.lean#L24) | `(u : ℝ) (hu : 0 ≤ u) (hv : u ≤ 1) : 1/4 ≤ (1-3*u/2)^2 + 4*(1-u)*u` | — |
| [`TiltedLaunch.hiddenPrincipal`](../papers/reader-2027-01-03/Draft-R600/Transverse.lean#L29) | `: (1:ℝ) - 3*(2/3)/2 = 0` | — |
| [`TiltedLaunch.noBlindAngle`](../papers/reader-2027-01-03/Draft-R600/Transverse.lean#L31) | `(a b u : ℝ) (ha : (18/1000000:ℝ)^2 ≤ a^2) (hb : (4315/1000000:ℝ)^2 ≤ b^2) : (179/10000000:ℝ)^2 < (a*(1-3*u/2))^2 + (b*u)^2/2` | — |
| [`TiltedLaunch.gaugeTrace`](../papers/reader-2027-01-03/Draft-R600/Transverse.lean#L39) | `(theta density a b t : ℝ) (hb : b ≠ 0) : theta + a*t - a*((density+b*t)/b) = theta - a*(density/b)` | — |
| [`TiltedLaunch.harmonicTail`](../papers/reader-2027-01-03/Draft-R600/Transverse.lean#L44) | `(r x y : ℝ) (h : x ≤ y + r) (hs : 3*r ≤ x) : x ≤ 3*y/2` | — |
| [`TiltedLaunch.shell3`](../papers/reader-2027-01-03/Draft-R600/Transverse.lean#L47) | `(k : ℕ) (hk : 0 < k) : (2*k+1)^3 - (2*k-1)^3 = 24*k^2 + 2` | — |

## Draft-R601.Decision

[Open `papers/reader-2027-01-03/Draft-R601/Decision.lean`](../papers/reader-2027-01-03/Draft-R601/Decision.lean) · 63 lines · [Argument](../papers/reader-2027-01-03/Draft-R601/Decision.md) · [Study](../papers/reader-2027-01-03/Draft-R601/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R601/Decision-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`FiniteRoom.rowOdd`](../papers/reader-2027-01-03/Draft-R601/Decision.lean#L4) | `(x c k : ℝ) (hc : x ≤ c) (hk : 0 ≤ k) : 0 ≤ 0 - k*(x-c)` | — |
| [`FiniteRoom.rowEven`](../papers/reader-2027-01-03/Draft-R601/Decision.lean#L7) | `(x c k : ℝ) (hx : \|x\| ≤ 1) (hc : \|c\| ≤ 1) (hk : 0 ≤ k) (hk' : k ≤ 1) : 0 ≤ 2 - k*(x+c)` | — |
| [`FiniteRoom.rowControl`](../papers/reader-2027-01-03/Draft-R601/Decision.lean#L12) | `(x c k : ℝ) (hx : \|x\| ≤ 1) (hc : \|c\| ≤ 1) (hk : 0 ≤ k) (hk' : 2*k ≤ 1) : \|k*(x+c)\| ≤ 2 - k*(x+c)` | — |
| [`FiniteRoom.quotient`](../papers/reader-2027-01-03/Draft-R601/Decision.lean#L17) | `(P C p e f q : ℂ) (hp : P=p+e) (hc : p=q*(C-f)) : P-q*C=e-q*f` | — |
| [`FiniteRoom.disk`](../papers/reader-2027-01-03/Draft-R601/Decision.lean#L22) | `(a b : ℝ) (h : a^2+b^2 ≤ 1) : b^2 ≤ 2*(1+a)` | — |
| [`FiniteRoom.productLower`](../papers/reader-2027-01-03/Draft-R601/Decision.lean#L25) | `(a r s l u q : ℝ) (eq : q*l=r) (h : q ≠ 0) : (a-r+u)*(s-l)-2*r*u/q = (a-r)*(s-l)+(s-3*l)*u` | — |
| [`FiniteRoom.decision`](../papers/reader-2027-01-03/Draft-R601/Decision.lean#L32) | `(a r s l u : ℝ) (ha : r<a) (hs : 3*l<s) (hl : 0 ≤ l) (hu : 0 ≤ u) : 0 < (a-r)*(s-l)+(s-3*l)*u` | — |
| [`FiniteRoom.kernel`](../papers/reader-2027-01-03/Draft-R601/Decision.lean#L38) | `(x y : ℝ) (h : (1-x)^2+y^2 ≤ 1) : x^2+y^2 ≤ 2*x` | — |
| [`FiniteRoom.average`](../papers/reader-2027-01-03/Draft-R601/Decision.lean#L41) | `(x y a b : ℝ) (h : a+b ≠ 0) : y-(x+y)/(a+b)*b = (x+y)/(a+b)*a-x` | — |
| [`FiniteRoom.three`](../papers/reader-2027-01-03/Draft-R601/Decision.lean#L46) | `(p a b c x : ℝ) : (150*(p+a*x+b*x^2+c*x^3) -25*(p+a*(9*x)+b*(9*x)^2+c*(9*x)^3) +3*(p+a*(25*x)+b*(25*x)^2+c*(25*x)^3))/128 = p+225*c*x^3` | — |
| [`FiniteRoom.periodicIndex`](../papers/reader-2027-01-03/Draft-R601/Decision.lean#L50) | `(n : ℤ) : (500 ∣ 248*n) ↔ (125 ∣ n)` | — |

## Draft-R601.Launch

[Open `papers/reader-2027-01-03/Draft-R601/Launch.lean`](../papers/reader-2027-01-03/Draft-R601/Launch.lean) · 67 lines · [Argument](../papers/reader-2027-01-03/Draft-R601/Launch.md) · [Study](../papers/reader-2027-01-03/Draft-R601/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R601/Launch-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`ExactLaunch.initial_current`](../papers/reader-2027-01-03/Draft-R601/Launch.lean#L4) | `(mu d gamma v : ℝ) (h : d*gamma=1) : d*mu*gamma^2*v = mu*gamma*v` | — |
| [`ExactLaunch.momentum`](../papers/reader-2027-01-03/Draft-R601/Launch.lean#L8) | `(a b c : ℝ) (h : a^2 + b^2 ≠ 0) : a*(a^2*c/(a^2+b^2)) + b*(a*b*c/(a^2+b^2)) = a*c` | — |
| [`ExactLaunch.shape`](../papers/reader-2027-01-03/Draft-R601/Launch.lean#L12) | `(a b c : ℝ) (h : a^2 + b^2 ≠ 0) : (a^2*c/(a^2+b^2))^2 + 2*(a*b*c/(a^2+b^2))^2 + (b^2*c/(a^2+b^2))^2 = c^2` | — |
| [`ExactLaunch.hamiltonian`](../papers/reader-2027-01-03/Draft-R601/Launch.lean#L18) | `(H s z X Y Z U : ℝ) : ((3*H+X+Y+Z)^2 - ((H+X+s*z)^2 + (H+Y-s*z)^2 + (H+Z)^2 + 2*U^2)) - ((3*H)^2-((H+s*z)^2+(H-s*z)^2+H^2)) = 2*(2*H*(X+Y+Z)-s*z*(X-Y)+X*Y+X*Z+Y*Z-U^2)` | — |
| [`ExactLaunch.mean_bound`](../papers/reader-2027-01-03/Draft-R601/Launch.lean#L24) | `(t a d c : ℝ) (hl : -(1/50) ≤ t) (ht : t ≤ 1/50) (hd : 0 ≤ d) (hc : a*c ≤ a^2/25) (ha : a ≠ 0) (he : (9/4 + t/3)*t = d+3*a^2/8-a*c) : a^2/7 < t` | — |
| [`ExactLaunch.averaged`](../papers/reader-2027-01-03/Draft-R601/Launch.lean#L34) | `(H E B : ℝ) (he : 2*(H+B)*E=B^2-2*H*B) : 2*H*(E+B)+(E-B)*B+E*B=0` | — |
| [`ExactLaunch.side`](../papers/reader-2027-01-03/Draft-R601/Launch.lean#L38) | `(H E B s Z d : ℝ) (he : 2*(H+B)*E=B^2-2*H*B) (hf : d*(2*H+E)=s*(E-2*B)) : 2*H*(E+B+d*Z)-s*Z*(E-2*B)+(E-B)*B+E*(B+d*Z)=0` | — |
| [`ExactLaunch.width`](../papers/reader-2027-01-03/Draft-R601/Launch.lean#L44) | `(H a Y : ℝ) (hy : Y^2 = a^2/8 + Real.sqrt (H^4+a^4/64)) : Y^2*(Y^2-a^2/4)=H^4` | — |
| [`ExactLaunch.moments`](../papers/reader-2027-01-03/Draft-R601/Launch.lean#L49) | `(H U F : ℝ) (h : 2*(H+U)*F=3*U^2) : 2*(H+U)*F=3*((U-H)*(H+U)+H^2)` | — |
| [`ExactLaunch.phase_reverse`](../papers/reader-2027-01-03/Draft-R601/Launch.lean#L53) | `(p q r t : ℝ) : ((p*t+q*t^2+r*t^3) - (p*(-t)+q*(-t)^2+r*(-t)^3))/2 = p*t+r*t^3` | — |

## Draft-R601.Parity

[Open `papers/reader-2027-01-03/Draft-R601/Parity.lean`](../papers/reader-2027-01-03/Draft-R601/Parity.lean) · 57 lines · [Argument](../papers/reader-2027-01-03/Draft-R601/Parity.md) · [Study](../papers/reader-2027-01-03/Draft-R601/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R601/Parity-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`TiltedPower.classRule`](../papers/reader-2027-01-03/Draft-R601/Parity.lean#L12) | `{a m : ℤ} (p : Path a m) : -a-2 ≤ m ∧ m ≤ a+2 ∧ (a-m)%2 = 0` | — |
| [`TiltedPower.scalarRule`](../papers/reader-2027-01-03/Draft-R601/Parity.lean#L18) | `{a j : ℤ} (p : Path a (2*j)) : 2*\|j\|-2 ≤ a ∧ a%2 = 0` | — |
| [`TiltedPower.excisedPath`](../papers/reader-2027-01-03/Draft-R601/Parity.lean#L26) | `{a b m l K : ℤ} (p : Path a l) (outside : K < \|l\|) (ret : \|m-l\| ≤ b) : 2*K-\|m\| ≤ a+b` | — |
| [`TiltedPower.firstRow`](../papers/reader-2027-01-03/Draft-R601/Parity.lean#L34) | `(x : ℝ) : x - (x/3)/6 = 17/18*x` | — |
| [`TiltedPower.schurFirst`](../papers/reader-2027-01-03/Draft-R601/Parity.lean#L37) | `: (17:ℝ)/18 + 1/12/2 = 71/72` | — |
| [`TiltedPower.conformal`](../papers/reader-2027-01-03/Draft-R601/Parity.lean#L40) | `(z t : ℝ) : (1-z)^2+4*z*t = 1-2*z*(1-2*t)+z^2` | — |
| [`TiltedPower.tailStep`](../papers/reader-2027-01-03/Draft-R601/Parity.lean#L43) | `(x : ℝ) (p : ℕ) : x^(p+1)*((p:ℝ)+1-p*x) = ((p:ℝ)+1)*x^(p+1)*(1-x)^2 + x^(p+2)*((p:ℝ)+2-(p+1)*x)` | — |

## Draft-R601.Signs

[Open `papers/reader-2027-01-03/Draft-R601/Signs.lean`](../papers/reader-2027-01-03/Draft-R601/Signs.lean) · 71 lines · [Argument](../papers/reader-2027-01-03/Draft-R601/Signs.md) · [Study](../papers/reader-2027-01-03/Draft-R601/README.md) · [Compiler report](../papers/reader-2027-01-03/Draft-R601/Signs-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`ReaderSigns.tree`](../papers/reader-2027-01-03/Draft-R601/Signs.lean#L12) | `: ∀ k : Fin 6, identify (ask k) = k.val` | — |
| [`ReaderSigns.needsEachCut`](../papers/reader-2027-01-03/Draft-R601/Signs.lean#L14) | `(j : Nat) (hj : 1 ≤ j) (hu : j ≤ 5) : ∃ k l : Fin 6, k ≠ l ∧ ∀ i, i ≠ j → ask k i = ask l i` | — |
| [`ReaderSigns.twoBitsInsufficient`](../papers/reader-2027-01-03/Draft-R601/Signs.lean#L25) | `(f : Fin 6 → Bool × Bool) : ¬ Function.Injective f` | — |
| [`ReaderSigns.channel`](../papers/reader-2027-01-03/Draft-R601/Signs.lean#L30) | `(a b u v x y z w : ℂ) (ha : a ≠ 0) (hb : b ≠ 0) (hu : u ≠ 0) (hv : v ≠ 0) (hy : y ≠ 0) (hz : z ≠ 0) : (a * v * x) * (b * u * w) / ((a * u * y) * (b * v * z)) = x*w/(y*z)` | — |
| [`ReaderSigns.discSector`](../papers/reader-2027-01-03/Draft-R601/Signs.lean#L35) | `(x y : ℝ) (h : (x-1)^2+y^2 ≤ (3/8:ℝ)^2) : 0 < x ∧ \|y\| ≤ (41/100:ℝ)*x` | — |
| [`ReaderSigns.twoFactors`](../papers/reader-2027-01-03/Draft-R601/Signs.lean#L42) | `(x y u v : ℝ) (hx : 0 < x) (hu : 0 < u) (hy : \|y\| ≤ 41/100*x) (hv : \|v\| ≤ 41/100*u) : \|x*v+y*u\| < x*u-y*v` | — |
| [`ReaderSigns.fourFactors`](../papers/reader-2027-01-03/Draft-R601/Signs.lean#L54) | `(a b c d : ℝ) (hab : \|b\| < a) (hcd : \|d\| < c) : 0 < a*c - b*d` | — |
| [`ReaderSigns.cancelCubic`](../papers/reader-2027-01-03/Draft-R601/Signs.lean#L60) | `(a b t : ℝ) : (4*(a+b*(t/2)^2)-(a+b*t^2))/3 = a` | — |

## R578-Exchange.Transfer

[Open `papers/reader-2027-01-03/R578-Exchange/Transfer.lean`](../papers/reader-2027-01-03/R578-Exchange/Transfer.lean) · 52 lines · [Study](../papers/reader-2027-01-03/R578-Exchange/README.md) · [Compiler report](../papers/reader-2027-01-03/R578-Exchange/Transfer-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`RecordTransfer.preserve`](../papers/reader-2027-01-03/R578-Exchange/Transfer.lean#L7) | `(U W H P Q : Mat) (move : Q = U*P*W) (inv : W*U = 1) (comm : H*U = U*H) : trace (Q*(H*H)) = trace (P*(H*H))` | — |
| [`RecordTransfer.three`](../papers/reader-2027-01-03/R578-Exchange/Transfer.lean#L17) | `(a b c x y z : ℂ) (xy : x ≠ y) (xz : x ≠ z) (yz : y ≠ z) (h : a+b*x+c*x^2 = 0) (k : a+b*y+c*y^2 = 0) (l : a+b*z+c*z^2 = 0) : c = 0` | — |
| [`RecordTransfer.expand_moment`](../papers/reader-2027-01-03/R578-Exchange/Transfer.lean#L26) | `(P A B : Mat) (s : ℂ) : trace (P*((A+s • B)*(A+s • B))) = trace (P*(A*A)) + trace (P*(A*B+B*A))*s + trace (P*(B*B))*s^2` | — |
| [`RecordTransfer.transfer`](../papers/reader-2027-01-03/R578-Exchange/Transfer.lean#L32) | `(P Q A B : Mat) (x y z : ℂ) (xy : x ≠ y) (xz : x ≠ z) (yz : y ≠ z) (move : ∀ s : ℂ, s = x ∨ s = y ∨ s = z → ∃ U W : Mat, Q = U*P*W ∧ W*U = 1 ∧ (A+s • B)*U = U*(A+s • B)) : trace (P*(B*B)) = trace (Q*(B*B))` | — |

## R600-reader.Rows

[Open `papers/reader-2027-01-03/R600-reader/Rows.lean`](../papers/reader-2027-01-03/R600-reader/Rows.lean) · 30 lines · [Study](../papers/reader-2027-01-03/R600-reader/README.md) · [Compiler report](../papers/reader-2027-01-03/R600-reader/Rows-log.txt)

| Declaration | Statement preview | Ledger |
| --- | --- | --- |
| [`RowReadout.opposite`](../papers/reader-2027-01-03/R600-reader/Rows.lean#L10) | `(d : Int) (h : 1 ≤ d) (hu : d ≤ 499) : same d ↔ d = 250` | — |
| [`RowReadout.noThird`](../papers/reader-2027-01-03/R600-reader/Rows.lean#L20) | `(a b c : Int) (ha : 0 ≤ a) (hab : a < b) (hbc : b < c) (hc : c < 500) (ab : same (b-a)) (ac : same (c-a)) : False` | — |
| [`RowReadout.errorBudget`](../papers/reader-2027-01-03/R600-reader/Rows.lean#L26) | `: (2 * 650^2 : Nat) < 920^2` | — |
