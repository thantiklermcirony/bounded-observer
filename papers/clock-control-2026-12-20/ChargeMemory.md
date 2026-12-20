# A record that can be read twice in a gravitating room

[Illustrated guide](One-Reference-Many-Readers.pdf) · [Earlier sign test](OneSign.md) · [Initial constraints](ClosedRoom.md) · [Phase comparison](Copies.md) · [Replay](Copies.py) · [Numbers](Copies.txt) · [Lean algebra](Copies.lean)

**21 December 2026 · Conditional construction.** Can a gravitational distinction be transferred into a lasting record by the same material dynamics that carry a clock and let someone read it? We give a route within the specified classical field theory. A second material gate loads a massless field. A later interaction copies its integrated momentum into each of two fresh fields. The original integrated momentum survives the reaction. A massive companion lets each reader also see a local difference after the wave fronts pass.

The conserved number is a scalar shift charge, distinct from electric charge and from total energy. **The source, conservation and copy identities are exact for smooth solutions.** The proposed local realization in the dynamical metric is [D]. It retains the regularity and short-pulse issues of [One sign](OneSign.md). Section 6 solves a flat radial test with a prescribed initial drive. Section 7 gives a separate autonomous quantum clock and a transfer bound for homogeneous modes. A global integral alone would be an inadequate answer for a local observer.

## 1. What the room supplies

Use the compact, boundary-free classical Einstein–Maxwell–scalar preparations of [the room](ClosedRoom.md). They already assume spacetime dimension, gravity, matter and a material coordinate patch $Y=(\tau,\mathbf y)$ about a reference event. The two worlds agree on the scalar readings to fourth order. A calibrated fifth-order response in [the earlier sign test](OneSign.md) produces a first source $S$ of known sign $\sigma=\pm1$ from the same measuring potential in each world. In the absence of a second coupling the two pointers of masses 1 and 2 obey $P_1 b_1=P_2 b_2=S$, where $P_\mu=\Box_g+\mu^2$. The first switch opens on a spacetime box of linear scale $h$. Its coefficient scales as $h^{a-2}$, with $a=0$ or $2$. Use its positive scale

$$
 L_h=\lambda A I h^{7+a}/(8\pi).
$$

Here $\lambda=1/128$, $A$ is the fifth-order coefficient and $I$ is the first window integral in scaled coordinates. The apparatus supplies the common midpoint and the switch resolution. The source is settled before the second gate. We work in each actual metric, including stress from all the added fields.

Choose a second length $\delta$, small in the original mass units. Hold it fixed as $h$ tends to zero. Use a smooth window $0\le W\le1$ of $(\tau/\delta,\mathbf y/\delta)$, supported on $2<\tau/\delta<3$, $|\mathbf y|<\delta/8$ and positive in a smaller box. The coordinate norm is used to specify an apparatus in the supplied chart, not to infer a fundamental spatial metric. Use smooth north and anchor cutoffs as in [the material reading](MaterialRead.md). We require a single patch, uniform time orientation, no other activations and a causal margin through $\tau=24\delta$. The metric in this chart approaches Minkowski at the centre. On the interval of the experiment take $h$ small enough compared with $\delta$ that the load window lies strictly inside the future of the entire first pulse.

**Explicit analytical inputs for the estimates below.**

1. The scaled sign, source and volume estimates of [One sign, sections 3–5](OneSign.md) hold through the first pulse. The first potential does not reactivate. At the end of the pulse the data approach the bare, smooth data in field $H^6$ and velocity $H^5$ as there proposed.
2. In a common convex causal neighbourhood the metrics, inverse metrics and chart transformations have uniform regularity for the energy and kernel bounds below. Use bounded metric derivatives through fourth order in a regular gauge and uniform cone and normal-coordinate margins. The receiving estimates use $\delta$ small first and $h$ sufficiently small depending on $\delta$. For fixed $\delta$ no gate has derivatives depending on $h$ after the first pulse.
3. The retarded inverses $G_\mu$ of $P_\mu$ satisfy the short-diamond bounds of [One sign, section 4](OneSign.md), here also for mass 0. Specifically their bounded-source operator norms are $O(\delta^2)$, and for timelike pairs in the diamond
$$
 G_i G_j(x,x')=(1+\varepsilon_{ij}(x,x'))/(8\pi),\qquad
 |\varepsilon_{ij}|\le C\delta^2
$$
for the mass pairs $(1,2)$ and $(0,1)$. Kernel composition and integration use spacetime volume. Only the second bound refers to an interior kernel value. The single propagator has a singular front.

For the third input the same normal-coordinate construction gives the stated orders if its uniform estimates hold. The cone measure has mass $O(\delta^2)$ on each retarded row. The cone error series then multiplies the bounded-source norm by at most $1/(1-C\delta^2)$. For a pair the front product is the transported interior kernel plus two terms each with one cone integral. In normal coordinates the volume transport is $1+O(\delta^2)$ because the first metric derivatives vanish at the vertex. The remaining left and right errors are bounded by the same convergent series using row and column norms respectively. All three masses are bounded lower-order terms. The underlying local kernel identities are discussed by [Bär, Ginoux and Pfäffle](https://arxiv.org/pdf/0806.1036#page=44). This reference supplies background, not a proof of the scale-uniform coupled problem posed here.

## 2. Transfer the first signal without prescribing a load

Give a neutral, massless scalar $u$ its canonical kinetic term and blank initial data. During loading add one nonnegative potential, with $B=b_1-b_2$,

$$
 V_{\rm load}=\tfrac12\kappa W(B-u)^2,\qquad
 T=\kappa W(B-u),\qquad \kappa>0.
$$

The coefficient $\kappa$ is fixed. All fields, including the material labels in $W$, are varied. The equations for the three active pointers are

$$
 P_1 b_1=S-T,\qquad P_2 b_2=S+T,\qquad \Box_g u=T.
$$

The opposite signs are essential. Write $D=B-u$. Exactly on the loading box,

$$
 D=R-(G_1+G_2+G_0)T,\qquad R=3G_1G_2 S .
$$

This uses the resolvent identity $G_1-G_2=3G_1G_2$ for the **same actual metric**. It does not identify a solution of Einstein's equations with a different one after switching off the apparatus. Later forcing contributes nothing to the earlier box by causality.

**[P] Sign given the inputs.** The source and pair-kernel bounds give $3L_h/4\le\sigma R\le420 L_h$ as in the earlier sign estimate. Choose $\delta$ so the norm of $\kappa(G_1+G_2+G_0)W$ is at most $1/1024$. The sup of $|D|$ on the box is at most $420 L_h/(1-1/1024)<421L_h$. In particular

$$
 L_h/4\le\sigma D\le421L_h .
$$

Let $`V_W=\int W\,d{\rm vol}_g`$, of order $\delta^4$. On a complete spacelike cut after loading and before reading, with future unit normal $n$ and induced measure $d\Sigma$, the charge

```math
 Q=\int n^\mu\partial_\mu u\,d\Sigma=\int T\,d{\rm vol}_g,\qquad
 \frac{\kappa V_W L_h}{4}\le\sigma Q\le421\kappa V_W L_h
```

has the required sign. The second equality is the divergence theorem with zero initial momentum. A local cut closed outside the support gives the same result. The sign has been loaded by the two incoming waves. No sign-dependent blank or replacement of the fields by two oscillators is required.

## 3. A reader which preserves the charge

**[P] Exact copy identity.** Add two readers, each with a massless scalar $w_i$ and a scalar $v_i$ of mass 1, all blank. Use two smooth nonnegative functions $f_i(\tau)$ of height at most one on disjoint intervals $(4\delta,5\delta)$ and $(6\delta,7\delta)$, rescalings of fixed nonzero bumps. Use material cutoffs equal to one over the entire causal support of the new fields during the reads. A speed bound $3/2$ in the local chart suffices with a plateau of radius $9\delta$ during those gates. Smoothly turn off outside a larger tube on the same material branch. Define $F_i$ as the gated function, including its cutoff. The crucial design is to **replace** the kinetic term of $u$ by

```math
 \tfrac12 g^{\mu\nu}J_\mu J_\nu,\qquad
 J=du+\sum_i F_i(w_i+v_i)\,d\tau .
```

The other reader kinetic terms and their mass potentials are canonical. The square includes its quadratic term. Dropping it would change the result. All coefficients are local functions of fields. In particular $\tau$ is a real gauge-invariant function of matter with a smooth extension on the gated patch. The change is triangular on field differentials, since $\tau$ does not depend on any pointer. The positive field-space kinetic metric stays positive definite. The interaction carries stress and exerts forces on the markers. It is not a prescribed external clock.

The exact Euler–Lagrange equations for these fields are

$$
 \nabla_\mu J^\mu=T,\qquad
 \Box_g w_i=F_i J^\mu\partial_\mu\tau,\qquad
 (\Box_g+1)v_i=F_i J^\mu\partial_\mu\tau .
$$

After loading $T=0$. The flux $`Q=\int n_\mu J^\mu\,d\Sigma`$ is conserved even **during** a read. At the end of each read the original kinetic term returns, so the integral of the ordinary normal derivative of $u$ is restored. Its profile can change.

Put $`g_i=\int f_i(s)\,ds`$. On the support of the current the cutoff is one. In material coordinates $`\sqrt{|g|}J^\tau\,d^3y`$ is exactly the normal flux element through the time slice. Integrating the massless reader equation therefore gives

```math
 Q_i=\int n^\mu\partial_\mu w_i\,d\Sigma
     =\int f_i(\tau) J^\tau\,d{\rm vol}_g
     =g_i Q .
```

The time slices need only cover the support during the read. A compact boundary-free completion, or absence of current through the side, supplies the flux statement. Nothing requires the density to be everywhere positive. If only part of the support is covered, the missing weighted flux must be subtracted. Replacing $J$ by $du$ during the read misses the reciprocal response. Both changes can spoil the conclusion.

This identity works for any finite number of blank massless readers with their supports covered. A longer experiment requires its own spacetime and energy budget. After all gates the charges stay constant on subsequent compact Cauchy cuts for as long as the smooth source-free evolution lasts. This is a conditional duration statement. Recurrence of the material gates, boundary leakage or explicit breaking of the shift symmetry can destroy it.

## 4. Bring the copy to one event

A person cannot read the whole slice at once. The paired fields address that problem. Their local difference satisfies

$$
 w_i-v_i=G_0 G_1 [F_i J^\tau].
$$

At the centre at $\tau=22\delta$ the entire support of either read source is strictly in the chronological past for a sufficiently small patch. To see the margin, the latest source is at time at most $7\delta$, within radius $(1/8+5\cdot3/2)\delta$ by finite propagation from the loading box. Even a coordinate light cone containing speeds below $2/3$ reaches that ball in the remaining time. The same holds in a small receiving neighbourhood.

**[P] Local sign given the analytical inputs.** A kernel close to a constant would be insufficient if positive and negative parts of the current could grow arbitrarily large compared with $Q$. Here is an energy estimate to exclude that possibility. Take the spatial $L^2$ norms of the normal and tangential components of $J$, the first derivatives of all the readers and the values of the massive companions. Denote the square root of the summed squared norms by $E$. The other foreground pointers $b_1,b_2$ enter this estimate only through $T$.

In addition to the divergence equation we have on the covered region

```math
 dJ=\sum_i f_i\,d(w_i+v_i)\wedge d\tau .
```

The time derivative of a narrow window cancels because $d\tau\wedge d\tau=0$. Where the spatial cutoff varies, the new fields vanish during the read. To obtain the energy estimate take the divergence of $J_\mu J_\nu-g_{\mu\nu}J^2/2$. This gives $`T J_\nu+J^\mu(dJ)_{\mu\nu}`$. Add the canonical wave stress divergences, each equal to its source times its field gradient. Contract with the future slice normal and integrate over the slab. The deformation tensor of the normal and the lapse are bounded by the chart hypotheses. Each term other than the forcing is bounded by a constant times the summed energy density using $2|ab|\le a^2+b^2$. The forcing is bounded on a slice by $`C\|T\|_2 E`$. This yields

```math
 E(t)\le C\int_0^t(\|T(s)\|_2+E(s))\,ds
       \le C' L_h \delta^{5/2},\qquad 0\le t\le7\delta .
```

One can first use $\sqrt{E^2+\epsilon^2}$ and pass to zero. The second estimate follows by integration with an exponential factor, since the load lasts $\delta$, has amplitude $O(L_h)$ and volume on each slice $O(\delta^3)$. The number of readers is fixed. Constants in this estimate can be chosen independently of the gate width for bounded height, uniform chart bounds and fixed rescaled shapes.

Spatial Cauchy–Schwarz on support of volume $O(\delta^3)$ now gives

```math
 \int |F_i J^\tau|\,d{\rm vol}_g\le C'' g_i L_h\delta^4
 \le C'''g_i|Q|.
```

Use the pair-kernel estimate of section 1. Thus for sufficiently small $\delta$ and then sufficiently small $h$,

$$
 |8\pi(w_i-v_i)-g_i Q|\le C\delta^2 g_i |Q|\le g_i |Q|/2 .
$$

Each local sign agrees with the original one. An additive error on the **difference** smaller than $g_i|Q|/(16\pi)$ preserves it. This result allows an interval of read times on the same small diamond. It does not say a point detector can recover the sign arbitrarily late. The protected integral can persist after the local signal disperses.

**[D] Coupled realization.** To make the assumed uniform estimates plausible, first fix a small $\delta$. In the bare limit the new pointers vanish identically, the first switch is removed and the added terms and their first variations vanish along the solution. All initial constraints are unchanged. After the first pulse the remaining potential and the positive definite metric on field space are fixed smooth functions of the fields, with cutoffs off the tested patch. In the wave reduction invert that field-space metric. The scalar principal part is the common metric wave operator. Gauge invariance of $\tau$ and the cutoffs preserves the gauge identities. Derivatives of the field-space metric appear at lower order. The material reaction and gravitational stress must be retained in solving this system. With the post-pulse convergence of section 1, continuous dependence on a finite development of the smooth bare solution would give common low-derivative bounds by choosing $h$ small for this $\delta$. One needs only bounds a fixed amount larger than the bare ones, even if the required threshold for $h$ depends badly on $\delta$. The gauge reduction, uniform existence and kernel hypotheses through the original shrinking pulse still require an independent audit. No numerical lower limit for $h$ in the gravitating system follows.

## 5. What a copy costs

After the gates, on a cut of proper volume $\mathcal V$, the kinetic energy in normal derivatives of $u$ and the massless records alone obeys

$$
 E_{\rm normal}\ \ge\ \frac{Q^2+\sum_i Q_i^2}{2\mathcal V}
 =\frac{Q^2}{2\mathcal V}\left(1+\sum_i g_i^2\right).
$$

This follows by spatial Cauchy–Schwarz separately for each field. A smaller volume known to contain the support can replace the full volume. In the coupled model this is a slice estimate. There is no assumed global time-translation energy. Each extra reader uses fresh fields. If the allowed total normal energy and volume are fixed and each copy must have magnitude at least $`q_*>0`$, their count is at most $`(2\mathcal V E_{\rm normal}-Q^2)/q_*^2`$. To reset one charge to zero in a closed room requires integrated symmetry breaking equal to its negative, or transfer to another sector when only the sum is conserved. A strictly source-free field with its own preserved shift symmetry cannot reset that way.

For bounded $f_i$ with fixed rescaled shape, $Q$ is of order $\delta^4h^{7+a}$ and $Q_i$ of order $\delta^5h^{7+a}$. At fixed $\delta$, halving $h$ reduces the scale of a copy by 128 or 512. If the integrated initial blank or leak error is comparable to this signal the signs can no longer be guaranteed. Persistence does not increase separation.

### A quantized version of one mode

**[P] Restricted comparison.** Take only homogeneous modes in a fixed flat box of unit volume, with a supplied clock. Keep just one massless reader $w$ and no companion. For $L=(\dot u+f w)^2/2+\dot w^2/2$ the canonical momenta are $Q=\dot u+fw$ and $P=\dot w$. The prescribed-clock Hamiltonian is $(Q^2+P^2)/2-fwQ$. It is an externally driven reduction. Its unbounded linear drive is unsuitable as a complete autonomous energy model. Quantize the two canonical pairs on the real line with independent initial states. The Heisenberg equations on the usual smooth rapidly decreasing domain give exactly

$$
 Q_{\rm out}=Q_{\rm in},\qquad P_{\rm out}=P_{\rm in}+g Q_{\rm in}.
$$

For example in the joint momentum representation, evolution transports the wavefunction along $P(t)=P(0)+Q\int_0^t f$ with the accumulated phase from the quadratic kinetic terms. It preserves the norm. Two independent blanks coupled this way have output covariance $`g_1g_2\,\mathrm{Var}(Q)`$ and single variances $\mathrm{Var}(P_i)+g_i^2\mathrm{Var}(Q)$. Even an exactly conserved quantity can transmit uncertainty shared by all readers. The conserved observable commutes with both outputs. The conjugate coordinate $u$ changes, and copying an arbitrary unknown quantum state is not accomplished by this map.

For a centered blank require its root mean square momentum uncertainty to be at most $g q/2$ for a nominal positive magnitude $q$ and gain $g>0$. Then $\Delta w\ge\hbar/(g q)$ by the canonical uncertainty relation. This is a precision criterion on the blank, not a general bound on binary classification error. At $q$ proportional to the earlier classical $|Q|$, fixed gain and fixed coordinate spread cannot satisfy it down to arbitrary scale. No quantization of the metric or of the switching lab has been assumed. A finite-dimensional cyclic memory would require different canonical relations. The [finite phase device](Copies.md) uses distinct resources and a different restriction on operations.

## 6. A flat test with two readers

The [calculation](Copies.py) evolves radial waves in three flat spatial dimensions. It prescribes a positive or negative first source in place of the curvature experiment. All later pointer forces and the return term in $\partial_t u=J^t-\sum_i f_i(w_i+v_i)$ are included. In this calibration $\tau=t$ and the metric and gates are fixed. There is no dynamical clock stress or gravity in the computation.

Take $B(x)=(\max(1-x^2,0))^6$ for this finite regularity numerical test. Drive the two initial pointers by $\sigma 10^8 B((t-0.055)/0.045) B(r/0.04)$. Use a load window $B((t-0.215)/0.035)B(r/0.04)$ with $\kappa=1$. Centre the two time windows at 0.31 and 0.39 with half width 0.02. Normalize each to integral $1/40$. These finite test shapes and scales differ from the asymptotic existence example. The read functions here can exceed one. The exact flux identity allows this.

The code evolves radius times each field, with vanishing values at zero and radius 1.2, a centred second difference and fourth-order Runge–Kutta. The outer boundary is beyond continuum support through time one. Reconstruct the central value by extrapolating the first two radii. We report $R_i=8\pi(w_i-v_i)(1,0)/Q_i$. The leading short-diamond prediction would be one. It is not an equality at finite time.

| Inverse grid spacing | Original $Q$ at 0.25 | $Q_1/Q$ | $Q_2/Q$ | $R_1$ | $R_2$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 200 | 0.00000287655048 | 0.025000 | 0.025000 | 0.944978 | 0.965429 |
| 400 | 0.00000287661415 | 0.025000 | 0.025000 | 0.944981 | 0.965432 |
| 800 | 0.00000287662548 | 0.025000 | 0.025000 | 0.944982 | 0.965433 |

The first coarse trial with time step half a spatial step missed the $10^{-9}$ ratio tolerance by about $1.2\times10^{-10}$. The replay uses a quarter step on all three grids with the same acceptance threshold. Reversing the drive reversed the charges. Disabling the load left the new fields zero. On the coarse grid the final canonical momentum profile changed by a relative $2.85\times10^{-4}$ in the radial array norm when the return term was restored. The original integrated charge stayed within its tolerance. Convergence of these numbers checks the test case only.

**Open physical issues.** The sign depends on a calibrated fifth-order discrimination, a particular massless degree of freedom and engineered interactions. The autonomous selection of the gravitational input, a fixed-resolution solution at arbitrarily small scales, the quantized clocks and the full coupled estimates remain unresolved. A failure of this design leaves the exact flux identity as a conditional statement about fields satisfying its equations. A system with no massless shift symmetry need not store anything this way.

## 7. Give the quantum reader its own clock

**[P] An autonomous scattering device for the homogeneous modes.** The previous prescribed drive leaves an important question. Who pays for the copies? Keep the clock as a dynamical coordinate $r$ of unit inertia. Use one stored mode $u$ and $m$ blank modes $w_i$ on the real line, in units with $\hbar=1$. The classical kinetic Lagrangian, with no time-dependent coefficients, is

$$
 L=\tfrac12\left[\dot r^2+\left(\dot u+
   \sum_i f_i(r)w_i\dot r\right)^2+\sum_i\dot w_i^2\right].
$$

This is a new finite-mode model with the same kinetic square as the field reader. It retains reaction on the clock. The clock is free outside the apparatus. Its kinetic term is an input, and the position of the meter along that clock is programmed. This calculation does not include propagation to a point, mass companions, clock potentials or Einstein dynamics.

Take smooth nondecreasing $G_i$ equal to zero on the left and one on the right with compactly supported derivatives $f_i=G_i'$. The derivatives can have disjoint supports. Change coordinates to

$$
 U=u+\sum_i G_i(r)w_i .
$$

The Jacobian is one. The square becomes $(\dot U-\sum_i G_i\dot w_i)^2$. Translation in $U$ and in each $w_i$ at fixed $U$ gives conserved momenta $Q,P_i$. With $k_r$ the new momentum of $r$ the Hamiltonian is

$$
 H=\tfrac12\left[k_r^2+Q^2+\sum_i(P_i+G_i(r)Q)^2\right].
$$

It is bounded below. Use the kinetic Laplace–Beltrami quantization without a curvature potential. The kinetic metric has determinant one, and the inverse has no mixed $r$ component. Thus the displayed expression with momentum derivatives has no ordering correction. Equivalently define the operator by Fourier transformation in $U,w_i$. It is the direct integral of one-dimensional Schrödinger operators with smooth real bounded potentials at each fixed $(Q,P)$. This defines a positive self-adjoint dynamics. Here bounded refers to each fixed momentum sector. The joint Hamiltonian is unbounded above.

On the incoming side, measured reader momenta at fixed original $u$ are $P_i$. On the transmitted side they are $P_i+Q$, by the chain rule. The original stored momentum is $Q$ on both sides. The same quantities at the end are the ordinary velocities since the gates are off. The transformation does not remove the physical record by a change of coordinates. It specifies precisely which momentum the free output instrument reads.

### A threshold and a success guarantee

Use incoming right-moving scattering states with support $1\le|Q|\le2$, $|P_i|\le1/4$. For a chosen sign take the corresponding sign sector of $Q$. Let $k>0$ be the incoming clock momentum. These are restrictions on spectral support. Normalizable incident packets can be used, without claiming compact support in position too. On transmission every reader has the sign of $Q$ with margin at least $3/4$. Energy conservation requires the squared outgoing momentum to be

$$
 k_{\rm out}^2=k^2-\sum_i(2P_i Q+Q^2).
$$

Each summand is at least $1/2$. If $m\ge2k^2$ there is no outgoing right-moving current, including at zero final momentum. There is no distant classically allowed region beyond this final plateau to tunnel into. The exact threshold depends on the actual momenta. It can block even two readers.

For two readers with $10\le k\le11$, put
$$
 D(r)=\sum_i[2P_i QG_i(r)+Q^2G_i(r)^2],\qquad K(r)=\sqrt{k^2-D(r)} .
$$
Each summand has total variation at most $`\int_0^1(1+8x)\,dx=5`$ because $|2Q(P_i+xQ)|\le1+8x$. Consequently $K^2\ge90$ and $`\int |K'|/(2K)\,dr\le10/(4\cdot90)=1/36`$.

The scattering estimate used here is a case of [Visser's one-dimensional bounds](https://arxiv.org/abs/quant-ph/9901030). To see it directly, put $\phi'=K$ and write the stationary wave and its derivative as
$$
 \psi=(A e^{i\phi}+B e^{-i\phi})/\sqrt K,\qquad
 \psi'=i\sqrt K(A e^{i\phi}-B e^{-i\phi}).
$$
The equation $\psi''+K^2\psi=0$ gives $A'=(K'/2K)e^{-2i\phi}B$ and $B'=(K'/2K)e^{2i\phi}A$. Normalize the transmitted wave to unit flux so $B=0$ on the right and $|A|^2-|B|^2=1$ everywhere. The change of $\mathrm{arsinh}|B|$ is bounded by the integral above, using the derivative bound almost everywhere, including by continuity through zeros. The reflected fraction on the left is $|B|^2/|A|^2$. Hence
$$
 R\le\tanh^2(1/36)<1/1296,\qquad
 \Pr(\text{both signs delivered})\ge1295/1296 .
$$

This includes reflected runs as failures. The bound applies to incoming packets by integrating the flux-normalized transmission probabilities in orthogonal spectral channels. It is an asymptotic scattering result, with the output defined on the transmitted side. There is no uniform deadline for arbitrary incoming packets. The support assumptions guarantee a common finite upper bound $(121+4+2/16)/2$ on the initial energy. They do not give free preparation or a reusable blank. Reader copies are of a commuting momentum, with correlations and possible entanglement. The full conjugate state is not copied.

**A scale check.** For magnitudes in $[q,2q]$, blanks in $[-q/4,q/4]$ and $k$ rescaled by $q$, all dimensionless bounds above still hold. Distinct outputs now require precision on the scale $q$ and the spread of a conjugate blank is at least $2/q$ in these units. The mean speed of the incident clock scales with $q$. Alternatively gains can grow as $1/q$ to keep a fixed output with a small signal. That changes the apparatus and the kinetic coupling. The proof offers no uniform precision at fixed coupling from a vanishing signal.

**Independent numerical check.** The [replay](Copies.py) uses two successive cubic rises $3s^2-2s^3$ over halves of a region, with $s$ running from zero to one in each half. Their first derivatives are continuous, sufficient for the scattering calculation. It propagates the wave and its derivative across constant midpoint slices, matches both asymptotic velocities and checks reflected plus transmitted flux. It covers $|Q|=1,1.5,2$, each $P_i=-1/4,0,1/4$, $k=10,11$, and simultaneous reversal of the three mode momenta. The same 54 settings per sign are used at three widths and two resolutions.

| Total width | Largest reflected fraction, 64 slices | Largest reflected fraction, 256 slices |
| ---: | ---: | ---: |
| 0.025 | 0.000681654 | 0.000681657 |
| 0.25 | 0.000076815 | 0.000076850 |
| 2 | 0.000000701 | 0.000000720 |

The uniform upper bound is about 0.000772. The table is a grid comparison, with the largest relative discretization variation in the smallest reflected fractions. The script also checks that the output is closed at $(Q,P_1,P_2,k)=(2,1/4,1/4,3)$ and at the threshold $(1,-1/4,-1/4,1)$. A sign error after confirmed transmission with these spectral supports, or reflected flux above the bound for the specified monotone profiles, contradicts the model or its implementation assumptions.

The derivation resolves the cost of an internal clock for this particular homogeneous copy. The remaining challenge is to establish a controlled limit from the propagating fields to such a quantum mode, or identify why that limit fails. The initial pulse in a small region is inhomogeneous. Discarding all its other modes without an estimate could hide the entire cost of making the charge accessible.

## 8. Put the spatial modes back

**[P] A finite spatial bridge.** The transformation of section 7 has a field counterpart. With the read gates fully covering the support and no massive companions, $U=u+\sum_iG_i(\tau)w_i$ makes $`J=dU-\sum_iG_i(\tau)\,dw_i`$. The conjugate reader currents at fixed $U$ are $dw_i-G_i J$ and are conserved during reading. This is also a direct way to see the integrated copy rule. Now quantize a spatial version while leaving gravity aside.

Choose any finite connected graph with positive edge weights $c_{ab}$, $L$ sites of unit inertia and no preferred embedding. At each site $a$ place the variables $r_a,U_a,w_{ia}$ of section 7. Use the sum of the site Hamiltonians there and the additional nonnegative spatial energy
$$
 \frac12\sum_{ab\ \mathrm{edges}} c_{ab}
 \left[(r_a-r_b)^2+
 \left(U_a-U_b-\sum_i\bar G_{iab}(w_{ia}-w_{ib})\right)^2+
 \sum_i(w_{ia}-w_{ib})^2\right],
$$
where $\bar G_{iab}=(G_i(r_a)+G_i(r_b))/2$. This discretization is a choice. The charge calculation will not depend on this particular edge average. Use the nonnegative quadratic form on smooth compactly supported wavefunctions and its Friedrichs extension. The coefficients are smooth with bounded gate values. The form is invariant under uniform translation of $U$ or of any one reader across the graph. The closure has the same invariance. The associated translation generators $\mathcal Q=\sum_a Q_a$ and $\mathcal P_i=\sum_a P_{ia}$ therefore commute with time evolution, including spectral projections. Local momenta need not be conserved.

The measured reader momentum at fixed original fields, summed over the graph, is exactly
$$
 \mathcal P_i^{\rm lab}=\mathcal P_i+\sum_a G_i(r_a)Q_a .
$$
This chain rule holds on the natural smooth core and equivalently by conjugating the translation groups. The projector onto **all** clocks in the final plateau commutes with the conserved charges and with this momentum. On its range the output is $\mathcal P_i+\mathcal Q$. This is an equal-time statement about the transmitted part of the state. It gives the same sign guarantee for total momenta with the initial supports of section 7, even with arbitrary inhomogeneous modes and even if those modes become entangled with the clocks. A projection onto the early plateau instead gives the blank. For partial crossing the missing term is $\sum_a(1-G_i(r_a))Q_a$. A spatially incomplete observation may miss even the sign. For example $Q_1=2,Q_2=-1$ have positive sum but a gate covering only site 2 writes a negative increment.

**Where this stops.** The algebra makes no lower bound on the probability that all clocks arrive. The classical local read in section 4 is still a separate result. The graph has finitely many sites but unbounded local Hilbert spaces. No identification with a finite-dimensional loop algebra or continuum quantum gravity follows.

**An explicit stress test of ignoring spatial modes.** In a different controlled limit prescribe a simultaneous, instantaneous change on every site from $G=0$ to a constant vector $g$. This calculation supplies work externally. It asks how much the discarded oscillators change if they have no time to adjust. Hold the zero modes separate. Each positive graph frequency $\omega$ has oscillator configuration $X=(U,w)$ and conjugate $P$. Put $M X=(U-g\cdot w,w)$, $A=M^tM$. The new mode energy is
$$
 \tfrac12[P^t A^{-1}P+\omega^2 X^t A X].
$$
Both endpoint vacua have frequency $\omega$ in their respective canonical coordinates. The initial vacuum has covariances $I/(2\omega)$ and $\omega I/2$. Integrating the two normalized Gaussians gives squared overlap $2^{m+1}/\det(I+A)=1/(1+|g|^2/4)$. The determinant reduces to a two-dimensional shear since only the component parallel to $g$ enters. Subtracting the common ground energy from the post-change expectation gives $`\omega\,|g|^2/2`$. The endpoint change is sudden in the canonical $U,w$ description. In the original variables it implements a momentum shear, so the overlap tests a physical excitation of the original free output modes.

There are $L-1$ positive graph frequencies. For two unit gains the probability **all** those initially empty modes are still empty is $(2/3)^{L-1}$. This says nothing about the sign failing conditional on complete crossing. It rules out treating a sudden change as leaving the nonuniform modes in their vacuum. For a unit-weight path the frequencies are $2\sin(\pi j/(2L))$ for $`1\le j<L`$, by diagonalizing on $\cos(\pi j(a+1/2)/L)$ for zero-based site label $a$. The total excess is $\cot(\pi/(4L))-1$ by the finite sine sum. At 64 sites the survival probability is about $8.06\times10^{-12}$ and the energy excess about 80.48 in graph units. The [calculation](Copies.txt) checks the determinants and independent eigenvalue sums at six sizes, plus 120 nonuniform weighted examples of the shift and charge identities.

These two statements can hold together. The stored distinction is protected by a symmetry once the clocks cross. Getting the clocks across can involve every mode. An externally imposed sudden change, a distributed set of dynamical clocks and the one-clock scattering calculation are different experiments. A slow switch has time to change the excitation cost. Controlling that cost and the probability of complete coverage at fixed resources is the next physical question.
