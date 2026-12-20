# Can matter actually make the quiet control?

[Tensor test](TensorChoice.md) · [Frequency sweep](Sweep.md) · [Positive beams](Mass.md) · [Calculation](Fixture.py) · [Output](Fixture.txt)

In a classical model a meter can be given five sets of straight elastic elements. Each contains a clock, a store of energy and a programmed change of its relaxed length. The resulting mass density, momentum flux and pressures can realize the entire mixed control in the tensor test. The material calculation uses no tensor projection. Whether the field is quiet under that control remains an independent question.

**[P] A construction and a cost.** In the classical continuum model below, all five sets can start at rest, make either signed pulse, then restore their positions, velocities, strains and stored energies. Their clock readings can still differ. Every signal along the elements travels below the wave speed. The programmed pattern can move at the wave speed because the settings are distributed beforehand.

For the weakening pulse of [Sweep](Sweep.md), the answer to whether the switches can keep up depends on what they do.

* In a model that converts stored energy to streams at fixed velocities, the total absolute energy converted must grow at least as the square root of the frequency.
* In the elastic machine the peak **power** and the total absolute work can both stay bounded. The rate of change of the relaxed length grows as the square root of the frequency.
* A slightly smaller pulse keeps even that rate bounded and still tests continuity of the radiated energy at zero stress. It loses the strongest binary visibility test.

We give an additional obstruction for an autonomous quantum machine with bounded power observables in section 7. A classical clock carrying a program of arbitrarily fine resolution is a substantial assumption.

## 1. Five directions suffice and four do not

Use dimensionless units with limiting speed one. The target change, in the lab frame, is

$$
 S^{00}=\partial_i\partial_jF_{ij},\qquad
 S^{0i}=-\partial_t\partial_j F_{ij},\qquad
 S^{ij}=\partial_t^2F_{ij}.
$$

For the exact compact control of [TensorChoice, section 2](TensorChoice.md), choose the handle along $e_1$ and length $l>0$. Write $x=l\partial_1 f$, $y=l\partial_2 f$, $z=l\partial_3 f$ just in this table. The control $F=If+l(e_1\nabla f^{\mathsf T}+\nabla f e_1^{\mathsf T})/2$ is a sum of five rank-one terms $g nn^{\mathsf T}$.

| Unit direction $n$ | Weight $g$ |
|---|---|
| $e_1$ | $f+x-(y+z)/2$ |
| $e_2$ | $f-y/2$ |
| $e_3$ | $f-z/2$ |
| $(e_1+e_2)/\sqrt2$ | $y$ |
| $(e_1+e_3)/\sqrt2$ | $z$ |

The mixed components are essential. All five profiles must run together with the **same** choice of overall sign. Rotating the whole ensemble implements a rotated test. A sixth direction $(e_2+e_3)/\sqrt2$ would allow arbitrary symmetric controls by the same algebra.

For a nonzero smooth compact radial spatial profile times a nonzero time envelope, the values of $F$ span the four-dimensional space $`\{cI+e_1v^{\mathsf T}+ve_1^{\mathsf T}\}`$. A nonzero extremum supplies the identity direction. At a radius with nonzero derivative the differences across opposite points supply all three gradient directions. If four fixed dyads spanned these values, each would belong to that space. Its restriction to the plane perpendicular to $e_1$ would have to be a multiple of the two-dimensional identity. A projected dyad has rank at most one, forcing its projection to vanish. Then all four directions would be parallel. This proves minimality **only for fixed uniaxial elements**. The same count applies to reproducing the pressures throughout the run since compact time support makes $F$ unique given its second time derivative.

For a line in direction $n$, let $s$ be distance along the line and hold the transverse coordinates fixed. In the next sections $E,J,P$ are the line's total energy density, longitudinal momentum density and longitudinal pressure per unit transverse area. The required entries are
$$
 E=16+g_{ss},\qquad J=-g_{ts},\qquad P=g_{tt}. \tag{1}
$$
The flux in ordinary space is $Jn$ and the spatial stress is $Pnn^{\mathsf T}$. Equation (1) gives $E_t+J_s=J_t+P_s=0$ exactly. The changes have zero total energy, energy dipole, momentum and angular momentum by spatial integration. Their mass second moment is $`2\int F_{ij}\,d^3x`$. The pressure actually changes even if a particular field never responds.

Choose $f$ smooth, with nonzero integral, radial in space and even in time, supported strictly inside the unit ball and $|t|<1$. For instance use a product of positive smooth compact bumps, one of them radial. Scale it so on every line
$$
 |E-16|,\ |J|,\ |P|,\ |E_s|,\ |J_s|,\ |P_s|\le1/16 . \tag{2}
$$
One explicit prescription takes $l=1$ and divides the starting bump by $48$ times the larger of one and the suprema of all mixed time and unit directional derivatives through order four. The coefficient sums in the table are at most three. Both signs obey (2). The exact zero-variance test is invariant under any nonzero overall rescaling.

## 2. A local dynamical law with a clock and energy account

Use one continuum of straight rods in each direction. Each rod initially occupies a chord of the unit ball. A material coordinate $\xi$ measures initial length. Write its current axial position as $X(t,\xi)$ and let

```math
 v=X_t,\quad \gamma=(1-v^2)^{-1/2},\quad
 \nu=\gamma X_\xi,\qquad D=\gamma\,d/dt
```

on the moving element. Here $\nu$ is proper length per initial length, $D$ is differentiation in proper time. Each element has an internal cyclic coordinate $\tau$ of period 16 and a conjugate variable $b$. Its relaxed length per unit initial length is $1+a(\xi,\tau)$, also allowed to depend on the transverse label and fixed sign. The function $a$ is part of the prepared material. No external work is supplied through a changing parameter during the run.

Choose rest energy per initial length and an action density

```math
 e=10+H(b)+U(\nu-1-a),\quad
 H(b)=b+(3-b)_+^4,\qquad
 \mathcal L=b\,\partial_t\tau-\gamma^{-1}e . \tag{3}
```

The constant ten covers passive material and hardware, including the stored setting. The initial clock energy is six. Take $U(0)=U'(0)=0$, $U''=4$ for absolute argument at most $1/16$, tapering smoothly and nonnegatively to zero by $1/4$, with $U''\le4$. A smooth even cutoff times four suffices. Thus $|U'|\le1$. All intended histories stay on $H(b)=b$ and the quadratic part $U(y)=2y^2$.

Varying the internal pair in (3), with pressure $p=-\partial_\nu e$, gives

```math
 D\tau=H'(b),\qquad Db=-p\,\partial_\tau a,\qquad De=-pD\nu .
```

In the operating range $D\tau=1$, $p=4(1+a-\nu)$ and $Db=-pDa$. Compression against load can cost energy, while resetting the relaxed length with no load costs none in this ideal law. No kinetic cost for an extra moving cam has been included.

The lab densities of this material are
$$
 E=(e/\nu+p)\gamma^2-p,\quad J=(e/\nu+p)\gamma^2v,
 \quad P=(e/\nu+p)\gamma^2v^2+p . \tag{4}
$$
In fact $\partial\mathcal L/\partial X_t=\gamma v(e+p\nu)=X_\xi J$ and $\partial\mathcal L/\partial X_\xi=p=P-vJ$. The position equation is therefore $`(X_\xi J)_t+\partial_\xi p=0`$, equivalent to longitudinal momentum balance. The energy from the Legendre transform is $\gamma(e+p\nu v^2)=X_\xi E$. The flux across a moving endpoint is $J-vE=pv$. This verifies the energy and momentum assignments directly from the action.

**Signal speeds.** At rest, freezing the local coefficients, proper strain evolves by $D\nu=\nu\partial_s v$ to first order. The momentum equation has inertial density $e/\nu+p$ and pressure derivative $-U''$ with respect to $\nu$. The internal variables have ordinary differential equations along the element. The longitudinal squared characteristic speed is
$$
 c_s^2=\frac{\nu^2 U''}{e+p\nu}.
$$
The transported clock and material labels have zero relative speed. In lab coordinates the sound velocities are $(v\pm c_s)/(1\pm v c_s)$ by transforming the time and distance increments. The operating branch is strictly inside the sound cone bound. Even the extended law with $|a|\le1/8$ has $e\ge12$. For $\nu\le11/8$, $e-\nu |p|\ge12-11/8$. Above that length $U'$ is constant and nonnegative, so $e-\nu|p|$ stays at its value at $11/8$. Therefore the energy flux is future causal for every timelike observer, and $4(11/8)^2<12-11/8$ bounds the sound speed below one wherever $U''\ne0$.

The five families pass through one another without collisions. Their ends are free, since all changes vanish before the ends. Add a stationary alignment structure of unit density on the ball and zero stress. It receives no transverse load on these solutions. With all five families installed the positive reference density is 81, the mass is $108\pi$, and the reference stress and flux vanish. Unused lines stay at rest. Fixed straight directions, no friction, no buckling on the intended path and perfect isolation between families are model assumptions. The action describes longitudinal motions. There is no proof of stability to transverse manufacturing errors.

## 3. Finding the program, including the return trip

Equation (3) specifies how the machine runs. The inverse problem is to prepare its material settings. For the desired histories (1) first solve the algebraic relations (4) by
$$
 v=\frac{2J}{E+P+\sqrt{(E+P)^2-4J^2}},\qquad
 p=P-vJ,\qquad e/\nu=E-vJ .
$$
Integrate $X_t=v(t,X)$ starting at $X(-3,\xi)=\xi$, then set $\nu=\gamma X_\xi$. Define along this path

```math
 a=\nu-1+p/4,\qquad b=\nu(E-vJ)-10-p^2/8,\qquad
 \tau(t,\xi)=\int_{-3}^t \gamma^{-1}(u,\xi)\,du . \tag{5}
```

Here the lab functions on the right are evaluated at the moving position. The clock is strictly increasing. Invert it on each element to tabulate $a$ as a function of the material label and local hand reading. This is done **before** the run. The program may include both signs with a prearranged common selector. It does not consult distant values of $J$ or $P$ during the experiment.

Check the equations rather than prescribing forces by hand. The position equation is exactly the already verified conservation of (1). For the internal equation take the energy balance in moving coordinates $`(X_\xi E)_t+\partial_\xi(pv)=0`$, subtract $v$ times the momentum balance and use $X_\xi(E-vJ)=e/\gamma$. This gives $De=-pD\nu$. Differentiating $e=10+b+p^2/8$ and using $a=\nu-1+p/4$ gives precisely $Db=-pDa$. The same fixed local action thus generates the intended trajectory with its energy exchange. The use of the future target during design does not permit a late choice to affect a distant element.

**Margins.** Equation (2) implies $|v|<1/100$. Differentiating $J(1+v^2)=(E+P)v$ bounds
$$
 |v_s|\le\frac{(1+v^2)|J_s|+|v|(|E_s|+|P_s|)}{E+P-2vJ}<1/100 .
$$
Thus $X_\xi=\exp\int v_s(t,X)dt$ stays between $e^{-0.06}$ and $e^{0.06}$ on $[-3,3]$. In particular $0.9<\nu<1.1$, $|p|<0.064$, $|a|<1/8$ and $`4<b<8`$. The spring extension $-p/4$ has magnitude below $1/16$. These checks validate the operating range assumed above.

**Return and records.** For a time-even $g$ on a line, $v$ is odd about the same time. Uniqueness of the trajectory equation retraces every path. This also works when the time centre depends on the transverse coordinates, provided it is constant along that rod. At the end $X=\xi$, $v=p=0$, $\nu=1$, $a=0$ and $b=6$. Extend the settings by zero through the unused part of the clock period. The rods can be loaded and synchronized by signals sent sufficiently early. The two signs need not leave the same proper times $\tau$ or the same stored programs. Clock readings, routing, labels and any field emitted during the run can retain records. Mechanical return alone is insufficient for coherent erasure.

The control has been made at the level of its **entire signed stress**. A physical quantum coupling of that stress to the six ports and a readout of its variance are additional inputs. In particular, measuring the lack of a classical pressure signal would not implement the tensor test.

## 4. What the travelling experiment demands

Let $u=t-x_1$ and choose a smooth nonnegative normalized envelope $w$ from [Sweep, section 2](Sweep.md), even in $u$ at fixed position. For example in the variables $(u,x)$ take the normalized autocorrelation of a real nonnegative bump supported in $|u|<1/4$, $|x|<1/4$. The shear from $(t,x)$ has unit determinant and preserves autocorrelation under change of variables. The resulting support has $|t|<1$, $|x|<1/2$, and the Fourier transform is nonnegative everywhere.

Use the $e_2$ rods, so $s=x_2$, and put

```math
 g=\eta\,\Omega^{-m} w(t,x)\cos(\Omega u),\quad
 F=g e_2 e_2^{\mathsf T},\quad \Omega\ge1,\quad m\ge2 .
```

Here $m$ denotes the decay exponent of the command and $\eta>0$ is fixed. For (2) it suffices to take $\eta\le1/(64C)$ with $C$ the larger of one and the suprema of derivatives of $w$ in $t,s$ through order three. A derivative along the rod never differentiates the carrier phase. The programmed flash travels in direction 1. The matter and its sound travel along direction 2. Each rod has reversal time $x_1$, so section 3 gives exact return. The profiles become more complex with frequency even though the reference, the duration and all energy density bounds are fixed.

**Peak power and total work.** The signed power of the internal supply per element in its own time is $Db$. For a sum of absolute exchanges use

```math
 {\cal B}=\int |Db|\,d\xi\,d^2x_\perp\,d\tau
         =\int |Db|\,\nu^{-1}\,dt\,d^3x .
```

The Jacobian is $`d\xi\,d\tau=ds\,dt/\nu`$. A change from lab to material descriptions therefore does not hide a divergent cost.

For fixed $m\ge2$ the following bounds are uniform on the fixed support. We have $J,J_s=O(\Omega^{1-m})$, $P,P_s=O(\Omega^{2-m})$ and $P_t=O(\Omega^{3-m})$. Differentiating the velocity relation gives $v,v_s=O(\Omega^{1-m})$ and $v_t=O(\Omega^{2-m})$, including the term $vP_t=O(\Omega^{4-2m})$. Hence $\nu-1,D\nu=O(\Omega^{1-m})$ by (5) and the trajectory Jacobian. The dominant terms are

```math
 \begin{aligned}
 p&=-\eta\Omega^{2-m}w\cos(\Omega u)+O(\Omega^{1-m}),\\
 Dp&=\eta\Omega^{3-m}w\sin(\Omega u)+O(\Omega^{2-m}),\\
 Da&=Dp/4+D\nu,\\
 Db&=\frac{\eta^2}{8}\Omega^{5-2m}w^2\sin(2\Omega u)+O(\Omega^{4-2m}).
 \end{aligned}
```

The absolute sine averages to $2/\pi$ on integration against a fixed smooth weight. Partitioning $u$ into periods and bounding the variation of the weight proves this directly. Consequently

```math
 \lim_{\Omega\to\infty}\Omega^{2m-5}{\cal B}
       =\frac{\eta^2}{4\pi}\int w^2\,dt\,d^3x . \tag{6}
```

The limit is strictly positive. The peak absolute power has the same exponent as the integrated absolute work because the support is fixed and the expansion gives a matching upper bound. The peak setting rate has exponent $3-m$ by the nonzero leading oscillation on an open patch.

| Decay $m$ | Peak signed stress change | Peak setting rate | Peak absolute clock power and total absolute work |
|---:|---:|---:|---:|
| $2$ | order one | $\Omega$ | $\Omega$ |
| $5/2$ | $\Omega^{-1/2}$ | $\Omega^{1/2}$ | order one |
| $3$ | $\Omega^{-1}$ | order one | $\Omega^{-1}$ |

For $m=5/2$ bounded work and bounded local power coexist with a setting that changes ever faster over a smaller excursion. More generally if the pressure is a smooth function of finitely many local variables with uniformly bounded first derivatives on the operating region, bounding all their proper time rates bounds $Dp$ by the chain rule. A material realizing this longitudinal history in its energy rest frame would violate that bound. The setting in (3) has no separate inertia penalty for rapid changes. Giving it inertia or limiting the spatial or temporal bandwidth can change the answer.

### Which selection test survives?

Use the field family $M=r^4[A(r^2)\Pi+irB(r^2)J]$ of [TensorChoice](TensorChoice.md), now only for predicting the response of a candidate field to the already constructed matter. Write $D$ for the degree of a nonzero $A$ in this paragraph. Rescaling [the patch estimate](Sweep.md) by $\eta^2\Omega^{5-2m}$ gives
$$
 \mathcal W\ge\frac{\eta^2}{320000}\Omega^{4-2m}
       \inf_{|r-\Omega|\le1/4} A(r^2),\qquad
 \mathrm{Var}\ge\frac{\eta^2}{400000}\Omega^{3-2m}
       \inf_{|r-\Omega|\le1/4} A(r^2).
$$
The infimum grows as $\Omega^{2D}$. For $m=5/2$ the original energy and variance tests both survive. For $m=3$ even the setting rate is bounded, yet for $D=1$ the energy lower bound stays strictly positive while the stress goes to zero. For higher degree it diverges. Continuity of the energy coefficient at zero stress still forces $A$ constant, hence $B=0$ by positivity. **Just boundedness** of the energy coefficient on this smaller sequence would leave degree one open. The variance lower bound for degree one also goes to zero here. Section 5 shows that these are genuine limitations.

The statements are about a quadratic coefficient of an additional field interaction. The closed action (3) omits radiation reaction. It cannot make a source emit net positive energy and still restore every energy account exactly in an isolated run.

## 5. A lower bound for every fixed-velocity transport design

The elastic mechanism matters. Consider a different class of designs made of streams with velocities $v$ and stores at rest, with any passive support whose stress does not change. In the following equations $v$ is a vector, $|v|\le1$. Let $h_v$ be the **change** in moving energy density, $R_v=(\partial_t+v\cdot\nabla)h_v$ its local transfer rate, and use a sum over species, or an integral when absolutely convergent. Assume compact histories with no unaccounted boundary impulses and
$$
 S^{ij}=\sum_v v_i v_j h_v .
$$
All velocity changes must be counted as transfers between populations in this model. It does not cover a spring that changes its pressure in place.

Follow the front $u=t-x_1$. Set $`H(u)=\int S^{22}(u+x_1,x)\,d^3x`$. In these variables the transport derivative becomes $(1-v_1)\partial_u+v\cdot\nabla_x$. Integration removes the spatial derivative. Therefore

```math
 H'(u)=\sum_v\int \frac{v_2^2}{1-v_1}R_v(u+x_1,x)\,d^3x,
 \qquad 0\le\frac{v_2^2}{1-v_1}\le1+v_1\le2 . \tag{7}
```

At $v=e_1$ the species contributes no transverse stress and the ratio can be set to zero. Increasing the beam speeds toward one cannot defeat this bound.

At frequency $\Omega$ the Fourier magnitude of $H'$ is $\Omega^3|\widehat g(\Omega,\Omega e_1)|$. The resonant term of the envelope contributes $\eta\Omega^{-m}/2$, and the opposite sideband adds a nonnegative amount. Hence

```math
 \sum_v\int|R_v|\,dt\,d^3x\ge\frac\eta4\Omega^{3-m}.
```

The fixed-velocity mechanism of [Mass, section 3](Mass.md) attains that exponent. With speeds $\pm1/2$ along the rod each beam requires rate $2P_t-E_t/2$ and the store twice its negative. The densities remain uniformly bounded. Thus the original $m=5/2$ sweep demands unbounded conversion in this class, whereas $m=3$ has bounded conversion even pointwise.

### A limit on the binary test when the rate is capped

For this class put $`B_2=\sum_v\|R_v\|_{L^2(dt\,d^3x)}`$, with a common duration $L$. Let $S$ here denote the spatial stress change and $Z(k)=\Pi(k)\widehat S(r,k)$ on $r=|k|$. In the spatial Fourier measure of Sweep, write $I_j=\int r^j |Z(k)|^2d^3k/(2\pi)^3$. Then

```math
 I_0\le L\|S\|_2^2,\qquad I_2\le4L B_2^2,\qquad I_1\le\sqrt{I_0 I_2}.
```

For the middle bound the Fourier transport law gives $r(1-n\cdot v)\widehat h_v=i\widehat R_v$, $n=k/r$. The projected dyad has norm at most $|v-(v\cdot n)n|^2\le2(1-n\cdot v)$. Thus $r|Z|\le2\sum_v|\widehat R_v(r,k)|$. Apply the triangle inequality in spatial Fourier norm, Cauchy–Schwarz in time and spatial Plancherel. The first and last bounds follow by the same time estimate and ordinary Cauchy–Schwarz respectively.

For the concrete rival $A(r^2)=1+r^2$, $B=0$, the emitted energy coefficient is $(I_0+I_2)/2$. It stays bounded at bounded $B_2$ and bounded stress norm. The variance is $(I_{-1}+I_1)/2$ and tends to zero as the stress norm tends to zero at bounded $B_2$ on a fixed compact region. For $I_{-1}$ split at $r=1$, using $I_0$ above and the finite spacetime volume times $`\|S\|_2^2`$ as a pointwise bound on $|\widehat S|^2$ below. Hence binary visibility continuity under Gaussian statistics on this restricted class would **accept** the rival. The $m=3$ pulse itself is in this class and has the same stress whether made by rods or streams. If one also required $B_2\to0$, even energy continuity would accept this rival. The order of the resource and continuity requirements is consequential.

## 6. The sharp edge is another distinct resource

For [Sweep, section 3](Sweep.md) take $g=\eta W(x)b_3(u)$ on the $e_2$ rods. Use a smooth nonnegative radial unit-integral $W$ supported in radius $1/2$ and smooth $b_3$ by convolution with a nonnegative even unit-integral kernel $\phi_\delta(u)=\delta^{-1}\phi(u/\delta)$ supported in $[-\delta,\delta]$, $0<\delta<1/4$. Use a common time shift to centre the pulse inside $[-3,3]$. Reversal is about the local midpoint. The estimates (2) use at most two temporal derivatives, so a fixed sufficiently small $\eta$ works at every width.

The third derivative of the unsmoothed $b_3$ consists of four point masses at successive integers with coefficients $(1,-3,3,-1)$. After smoothing, the integrated absolute derivative is eight while the peak grows as $1/\delta$. In (7), $H'$ is exactly this smoothed derivative times $\eta$. If the changes occupy spatial volume $V$, the peak of $\sum_v|R_v|$ is at least $`3\eta\|\phi\|_\infty/(2V\delta)`$. In addition $`B_2\ge\eta\sqrt{20}\,\|\phi\|_2/(2\sqrt{V\delta})`$ by applying spatial Cauchy–Schwarz to (7) in front coordinates. Beam designs can have bounded integrated conversion, but cannot have bounded peak conversion for this sequence.

For the elastic rods the integrated absolute work is also bounded. In (5) and its first time derivatives all denominators stay separated from zero. The only unbounded derivative entering $Db$ is proportional to the smoothed third derivative above, through $P_t$ and $v_t$. Its integral in spacetime is uniformly bounded. Yet **peak elastic power diverges too**. At the centre of a rod with $s=0$ and $W>0$, symmetry gives $J=v=0$ throughout. In the first edge layer of duration $2\delta$ the pressure rises from zero to $\eta W$, while $D\nu=O(\delta)$ there since $J_s$ is proportional to the smoothed first derivative of $b_3$ at onset. Integrating $Db=-pD\nu-p Dp/4$ gives a change tending to $-(\eta W)^2/8$. Peak power is therefore at least a positive constant times $1/\delta$ for small widths. A bounded stress step does not imply a bounded-power switch.

## 7. An autonomous quantum clock faces another bound

The elastic model uses a classical hand with a continuously specified program. Here is a conditional obstruction to reproducing its **power history** with a fixed quantum energy and meter budget. It is stronger than asking for the stress alone.

Let the autonomous generator be nonnegative, including controls, with initial mean energy at most $E_0$ above its lower bound. Suppose a time-independent operator $O_\Omega$ of norm at most $K$ reads the spatial Fourier component of the signed clock power per volume, so its expectation, up to a time-independent baseline, is

```math
 P_\Omega(t)=\int e^{-2i\Omega x_1}\,\nu^{-1}Db(t,x)\,d^3x .
```

One can combine two bounded real readings into this complex notation. Require the agreement over the pulse and a guard interval on both sides. No external time dependence of the observable is allowed. We do **not** infer a bounded power operator from a bounded classical power.

For a shift $a=\pi/(2\Omega)$ the distance of the evolving vector from its shifted value is at most $\sqrt{2E_0 a/\hbar}$. This follows from the spectral theorem and $1-\cos x\le |x|$, and works with mixed states by purification. The change of the expectation is at most $2K$ times this distance. If the pulse has duration $L$ and each guard has length at least $a$, the Fourier exponential changes sign on that shift. Subtract the two translated readings over the union of their supports to obtain

```math
 \left|\int e^{2i\Omega t}P_\Omega(t)\,dt\right|
 \le K(L+a)\sqrt{\pi E_0/(\hbar\Omega)} . \tag{8}
```

Only the designated pulse is integrated. Later cycles are outside the guards. The same bound applies with an added integrated error for an approximate reading.

For $m=5/2$ the left side tends to $`\eta^2\int w^2\,dt\,d^3x/16`$ by the expansion in section 4 and cancellation of the oscillatory term at four times the frequency. It is positive. Thus $E_0$ must grow at least linearly in $\Omega$ if $K$ stays bounded and that feature of the history is reproduced with vanishing error. Increasing the norm budget, using an unbounded observable, or implementing the same stress with a different power history are separate possibilities.

The combined lesson is conditional. A causal material stress exists for the exact test and the weakening waves, without assuming the field projection under test. The controls still require a choice of resolution, energy accounting and preparation. The existence of the classical trajectories does not grant unlimited experimental access, a coherent quantum realization or a measurement of the proposed null.

**Checks.** Run [Fixture.py](Fixture.py) with Python 3.9 or later. It verifies the five-direction decomposition, the boost and action identities on rational examples, the bound margins and the exponents. A floating-point calculation at the central element uses a compact polynomial envelope $(1-t^2)^6(1-s^2)^6$ inside the two unit intervals for a separate check of the power asymptotic. This finite-smoothness example is not used in the spectral argument. The constitutive, Fourier and causality arguments are written proofs. [Transcript](Fixture.txt).
