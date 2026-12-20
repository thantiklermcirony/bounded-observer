# Can the laboratory keep one sign after the pulse?

[The compact laboratory](ClosedRoom.md) · [What the waves reveal](MaterialRead.md) · [Exact bounds](OneSign.py) · [Output](OneSign.txt) · [Lean algebra](RoomRead.lean)

**21 December 2026 · Conditional two-state test.** If two known worlds look identical through order four, can a device inside them retain a distinction after the switch turns off? Here is a case where one pair of fields suffices, with no array of thousands of channels. This is a test of **one calibrated alternative**, a much smaller question than reconstructing an arbitrary geometry. The pair is a transient classical record. We do not equate it with a permanent memory, a brain, or awareness.

The route uses a common midpoint calibration, a positive interaction potential and the waves remaining inside the light cone after the fronts pass. With the assumptions below, the difference between the pointers keeps its sign throughout a small time interval independent of the sampling scale. Its magnitude has order $h^7$ with a stiff switch and $h^9$ with bounded interaction coefficient. A fixed absolute error can hide either record. The calculation identifies a concrete failure mode for this design.

**Status.** The fifth-order signal and the estimates conditional on a regular wave evolution are mathematical arguments. Section 3 lays out the proposed uniform estimates for the actual coupled solutions. We keep this physical construction at [D] pending a separate check of that step and the local kernel argument. The [checks](OneSign.txt) verify finite arithmetic and symbols. They do not solve the nonlinear evolution.

## 1. Choose the two worlds before measuring

Use the fourth-order counterexample in [MaterialRead, section 2](MaterialRead.md), with opposite small changes from a common analytic background. Use coordinates $(t,x^1,x^2,z)$ normal at the initial event, Gaussian in time. The inverse metric changes at cubic order by

```math
 \Delta g^{ij}=-\sigma\,\epsilon\,H^{ij}(t+z)^3/6,\qquad
 H^{11}=1,\quad H^{22}=-1,\qquad \sigma\in\{-1,1\}.
```

All other polarization components vanish. Take $\epsilon>0$. The null direction, trace and transversality obey the required identities. The sign is a change in a curvature derivative. Choose the same scalar Cauchy functions in both preparations. One of the pilots, denoted by $\psi$, has vanishing value and first derivative, with real second derivatives $\partial_{11}\psi=\partial_{tt}\psi=p>0$, all others zero. The other pilot slots can supply the rest of the calibration. Use the gauge-invariant reading $f=\mathrm{Re}(\bar\eta\psi)/|\eta|$.

Write $J$ for the common midpoint of the two bare Taylor polynomials of $f$ in the material coordinates $Y$, through degree five. This **known polynomial** is part of the apparatus, the same for either choice. Put $R=f-J(Y)$. Then in the absence of the receiver

$$
 R=\sigma A P(Y^0,Y^3)+O(|Y|^6),\qquad A=\epsilon p/6,\qquad
 P(t,z)=\frac{t^2z^3+t^3z^2+t^4z}{2}+\frac{t^5}{10}.
$$

To check this, compare the real pilot equations through degree three in position. The cubic change of inverse metric contracts with the central Hessian. Its connection contraction at degree two vanishes by transversality and zero trace. Terms of degree three multiplying the first derivative vanish at this order because that derivative is zero at the centre. A change of the differentiated potential beginning at degree three multiplies a field with zero central value. All lower scalar derivatives through fourth order agree. The signed fifth-order difference from the midpoint therefore has zero Cauchy traces and flat wave operator $\sigma A(t+z)^3$. Differentiation verifies $P$ and the two zero traces. The linearization of $Y$ at the pole is the identity. Changes in $Y$ at fifth order cannot enter through the zero first derivative of this pilot. Multiplication by the common anchor phase preserves the leading real difference. This also explains why the result can be used in a wave-coordinate gauge with the same linear frame.

Put $y=Y/h$. On the box $`2<y^0<3`$, $|y^i|<1/8$, we have $`2<P(y^0,y^3)<33`$. Indeed $|y^3/y^0|\le1/16$. The [script](OneSign.py) bounds the terms separately. Thus the difference has a known sign on a whole region.

## 2. A positive, reciprocal switch

Let $W$ be a fixed smooth nonnegative bump on that box with $W\le1$ and $`I=\int W(y)\,d^4y>0`$. Use the same north and anchor gates as in [MaterialRead](MaterialRead.md). Use two real neutral fields $b_1,b_2$ of masses 1 and 2 with blank initial data. Add to the ordinary mass potentials the single term

```math
 V=\frac{\lambda h^{a-2}}{2}\,W(Y/h)\,(R-b_1-b_2)^2,\qquad
 \lambda=1/128,\qquad a\in\{0,2\}.
```

The gate is off near the initial slice. All fields in this expression are varied, including the rods and the clock. The interaction is gauge invariant, nonnegative and identical in the two worlds. Write $D=R-b_1-b_2$. The exact source of both pointers is $S=\lambda h^{a-2} W D$. The force on the pilot has opposite sign. The switch depends on matter, so differentiating the gate also gives forces. No time-dependent external control is invoked after initialization.

At $a=0$ the coefficient grows as $h^{-2}$. At $a=2$ it is bounded. Both designs still use a switch with progressively finer material resolution. The midpoint must be set to the needed accuracy. For example an unknown constant offset comparable to $A h^5$ competes directly with the signal. The sign of the metric perturbation is never wired into the switch.

## 3. Short pulse and reciprocal disturbance

Here are the local estimates used in the rest of the calculation. They are given explicitly to separate the evolution issue from the sign test.

**[D]** Compare the solution with the switch to its own bare solution for each of the two signs. Use the wave and potential gauges of [MaterialRead, section 5](MaterialRead.md), with the same initial gauges for the comparison, and rescale wave coordinates as $x=h v$. Divide the differences of the ordinary fields from that bare solution, and the pointer fields themselves, by $h^5$. Work on a fixed scaled cone up to time 4 with a margin. At the reference event the material chart has identity differential. In these coordinates the bare $R/h^5$ extends smoothly to $h=0$ with value $\sigma A P(v^0,v^3)$ on bounded sets. This follows from Taylor's formula including the five known zero lower orders.

* The change in $R/h^5$ is a smooth function of the scaled differences, by integrating the first derivative along a segment. At the limiting event its differential selects the real pilot alone. In particular $dJ(0)=0$. The change in $Y/h$ is $O(h^4)$ on bounded sets of scaled differences.
* The physical force from differentiating $D$ is $O(h^{a+3})$. Differentiating the window instead gives $O(h^{a+7})$. In the scaled equations divide forces by $h^3$. The interaction stress is $O(h^{a+8})$, and each pointer kinetic stress is $O(h^8)$. Ordinary first-derivative differences are $O(h^4)$ before dividing by $h^3$. The change of the principal coefficient acting on bare second derivatives costs $O(h^5)$ before division.
* Consequently the limiting system for the scaled differences has constant wave principal part. At $a=0$ each pointer receives $\lambda W d$, and the real pilot difference receives $-\lambda W d$, where $d$ is the limiting $D/h^5$. All other scaled differences have zero source and zero initial data. At $a=2$ these forces vanish in the limit. This includes the disturbance of the measuring fields at the order relevant to the experiment.

In the limiting system write $\mathcal R$ for the flat retarded inverse. For $a=0$,

$$
 d=\sigma A P-3\lambda\mathcal R(Wd).
$$

At $a=2$ simply take $d=\sigma A P$. During the unit time of activation the flat wave kernel has integrated mass at most $1/2$ from the beginning of the pulse. This is the integral of the time separation. Thus for $a=0$ the sup norm of $d/A$ on the box is at most $33/(1-3/256)$ and the correction to $\sigma P$ is bounded by $99/253=9/23$. The signed response $\sigma d/A$ stays between $3/2$ and 34 on the support. The sign has survived the leading response of the pilot to its own measurement.

For use below we require convergence on the scaled cone in $C^6$ and a common $C^4$ bound for the physical metric on a small unscaled neighbourhood. The proposed justification is as follows. On bounded sets the scaled coefficients above are uniformly smooth in the unknowns and in $h$ down to zero. The second-order principal metric is the bare metric plus $h^5$ times its scaled difference. The limiting forced linear waves are smooth on the fixed slab. Apply local first-order wave energy estimates in spatial Sobolev order 12, with a difference estimate one order lower about the limiting solution. Smooth data and the finite slab give a continuation bound while the lower norm stays close to the limiting one. Sobolev embedding leaves the required six derivatives. Finite propagation confines the differences to a spatial ball of radius $O(h)$ at time $4h$. This argument uses the [local energy theory](https://www.math.cmu.edu/~iantice/notes/quasilinear_hyperbolic_systems.pdf) and the common hyperbolic reduction, including gauge propagation, as in the previous note.

At time $4h$ the switch is off. A physical derivative of order $j$ of a difference is $O(h^{5-j})$ on a volume $O(h^3)$. Hence the differences in the $H^6$ field and $H^5$ velocity norms are $O(h^{1/2})$. The fixed uncoupled-from-the-switch evolution, still including gravity, then has a common local time by the same estimates, now applied in physical units. The data approach the smooth bare ones. The material clock stays increasing on a sufficiently small region, and the north gate excludes other activations. Embedding in three spatial dimensions and the equations for time derivatives give the stated $C^4$ bound. During the pulse it follows from the scaled estimate directly. We assume the gauges and nested domains have the margins in this argument. The estimates need no uniform sixth-derivative pointwise bound in physical coordinates.

In particular, for sufficiently small $h$ the assumptions give

```math
 1\le \sigma D/(A h^5)\le35,\qquad
 \tfrac12\le d\mathrm{vol}_g/d^4Y\le2
```

throughout the active region. The constants lost in taking this limit have not been evaluated, so this gives no numerical threshold for $h$ in the coupled system.

## 4. A local bound after the fronts have passed

**Conditional kernel argument.** The two pointer equations in the actual geometry give, exactly,

$$
 b_1-b_2=3K S,\qquad K=P_1^{-1}P_2^{-1},\qquad P_m=\Box_g+m^2 ,
$$

with retarded inverses. A bound is needed in a fixed small region as $h$ varies. Merely taking the flat limit at time $5h$ would not show persistence. Here is a local argument that uses only bounded low derivatives of the metric. It is useful to audit separately.

Work on a common small causally convex diamond in a geodesically convex normal neighbourhood with smooth metrics, bounded $C^4$ norms, common coordinate and cone margins and a common normal radius. All kernel integrals use the metric volume. Compositions below are retarded, with every intervening point in the diamond. In four spacetime dimensions use the first two Riesz kernels transported from the tangent space. In the interior of the future cone $R_4$ is $1/(8\pi)$, with zero outside. $R_2$ is a positive measure on the cone with flat normalization $\delta(t-r)/(4\pi r)$. Write $U$ for the square root of the inverse normal volume density, so $U=1$ at the vertex. The leading transport identity in [Bär, Ginoux and Pfäffle, sections 1.4 and 2.2](https://arxiv.org/pdf/0806.1036#page=44) gives, with derivatives at the future endpoint,

$$
 P_m(U R_2)=1_{\rm op}+(P_m U)R_2,\qquad
 P_m(U R_4)=U R_2+(P_m U)R_4 .
$$

Here $1_{\rm op}$ is the identity kernel. The coefficients multiplying the lower Riesz distributions follow from the same first transport equation for $U$ in both formulas. We use the future cone for propagation from a source irrespective of the choice of sign label for the two Riesz distributions.

Set $G_R=U R_2$, $H_R=U R_4$. Denote by $G_L$ the transpose of the past-cone version of $G_R$. The scalar operator is formally self-adjoint. Thus

$$
 G_L P_1=1_{\rm op}+E_L,\quad
 P_2 G_R=1_{\rm op}+E_R,\quad
 P_1 H_R=G_R+F.
$$

No symmetry convention for the two normal coordinate charts is needed. Shrink the common diamond until $3/4\le U\le5/4$ in both orientations. There is a common constant $B$ bounding the absolute ratios $(P_m U)/U$ and the absolute values $|P_m U|$ in the two formulas. Indeed the geodesic flow solves an ordinary differential equation with bounded derivatives through order three under the $C^4$ metric bound. Two derivatives of the Jacobian of the exponential map use three derivatives of that flow. Shrinking the domain keeps the Jacobian away from zero. The resulting measure bounds are

$$
 |E_L|\le B G_L,\qquad |E_R|\le B G_R,\qquad |F|\le B/(8\pi).
$$

The row integrals of $G_L$ and column integrals of $G_R$ are at most $C T^2$ on a diamond of coordinate duration $T$. Use normal coordinates at the fixed endpoint, bounded volume factors and the radius integral of the flat cone measure. Time orientation and a uniform cone margin bound the normal radii by a common multiple of $T$. Choose $BC T^2\le 1/32$. This choice is independent of $h$ under the stated common bounds.

Now use the same composition $G_L P_1 H_R$ in two ways. It yields

$$
 G_L G_R= H_R+E_L H_R-G_L F .
$$

The identity first acts on smooth sources supported away from the initial boundary. It also defines the bounded kernel representative on the right. In units of $1/(8\pi)$ the difference from $H_R$ is at most $(5/4+1)/32=9/128$. Consequently the product has absolute size at most $4/3$ in those units, and size at least $2/3$ with positive sign for a timelike pair.

Finally,

$$
 K=(1_{\rm op}+E_L)^{-1}G_L G_R(1_{\rm op}+E_R)^{-1}.
$$

For the left error use its row norm, for the right error its column norm. Both inverse series converge in the corresponding norms. Equivalently, apply the left identity to a smooth forced solution and its time-reversed adjoint to a test function on the right, then sum the two series. This avoids differentiating a summed error kernel. All terms containing an error together change the bounded product by at most $(4/3)((32/31)^2-1)$ in the same units. Thus inside the cone

$$
 \frac{1}{16\pi}\le K(x,x')\le \frac{1}{4\pi}.
$$

The kernel inequalities may be taken almost everywhere. They give the pointwise inequalities for smooth one-sign sources at strictly timelike receiving events by continuity of the solution. This proof uses a *pair* of propagators. A single wave kernel has a singular front and does not satisfy the same bound.

## 5. A finite time interval and a finite noise test

**[P] Implication given the bounds.** Fix a smaller open receiving region strictly inside the chronological future of the initial event and within the common diamond. It can contain the material worldline $Y^i=0$ for a closed interval $`0<T_1\le Y^0\le T_2`$ with $`T_1<T_2`$. Choose it close enough to the reference event and away from the null directions for both bare solutions. With common chart margins, for sufficiently small $h$ every point of that region is strictly timelike after the entire source box for both perturbed solutions. This choice gives a nonzero duration independent of $h$. The front of the pulse has passed.

Use the volume and sign bounds of section 3 and the kernel bounds of section 4. Put

```math
 L_h=\frac{\lambda A I}{8\pi}\,h^{7+a}.
```

Then throughout that receiving region,

$$
 \frac34 L_h\ \le\ \sigma(b_1-b_2)\ \le\ 420 L_h .
$$

The lower coefficient is $3$ times the lower kernel factor $1/2$, lower source factor one and lower volume factor $1/2$. The upper coefficient is $3\cdot2\cdot35\cdot2$. The exponent comes from $h^{a-2}$ in the coupling, $h^5$ for the hidden distinction and $h^4$ in the volume element. Averages with nonnegative weights of total one have the same bounds. An ideal read is possible at any chosen time in the interval. Repeated destructive measurements have not been modelled.

If each pointer is read with absolute error at most $3L_h/16$, the sign is still correct. In the converse direction the **difference** always lies within $420L_h$ of zero. For any fixed positive absolute uncertainty on this difference, both preparations admit the measured value zero once $h$ is small enough. No deterministic classifier of that one noisy difference can then guarantee a correct decision. The same argument applies to an entire trace with independent adversarial pointwise error bounds. It says nothing about averaging known random noise or reading other fields. At a given scale, switching to a more sensitive amplifier would require a physical model and a new budget.

| Switch | Conditional size of the record | Sufficient absolute tolerance at half the scale |
| --- | --- | --- |
| Coefficient growing as inverse area of the sampling scale | Order $h^7$ | Divide by 128 |
| Bounded coefficient | Order $h^9$ | Divide by 512 |

The factors describe how the sufficient bound changes. They are not exact ratios of observed fields. The [flat check](OneSign.txt) additionally integrates the polynomial against a specified product window and bounds the reciprocal correction. Its finite-order test weight is proportional to $(1-r^2)^{20}$ in each affinely normalized coordinate $-1\le r\le1$. From the series in [MaterialRead, section 8](MaterialRead.md), the flat pair kernel up to proper time $1/2$ in mass units is at least $27/32$ of its leading value. Successive absolute terms have ratio at most $5/(16(j+1)(j+2))$. The exact calculation and [Lean file](RoomRead.lean) check selected consequences of the proposed estimates, not the Lorentzian analysis.

## 6. Can a closed store amplify the sign?

**[P] A conditional example with a cost.** Separate the loading process from the storage process. Suppose a device has loaded $q$ with the pointer difference to absolute error at most $3L_h/8$. Set $s=\sigma q(0)$, so $s\ge3L_h/8$ and $s\le(420+3/8)L_h$. Suppose $s\le1/4$ and $0\le\sigma p(0)\le s/2$, allowing zero speed. The preparation, isolation and calibration of this one degree of freedom are extra assumptions. In particular the load cannot be generated by an arbitrary read whose noise already hides the two signs.

After loading let the store evolve in isolation with the dimensionless Hamiltonian

$
 E(q,p)=p^2/2+(q^2-1)^2/4,\qquad q'=p,\qquad p'=q-q^3 .
$

This is a classical double well with a barrier at zero. The blank near the top already carries energy. A small displacement chooses which side receives that energy. Exactly,

$
 \frac{23}{64}s^2 \le \frac14-E(q(0),p(0))
 =\frac{s^2}2-\frac{s^4}4-\frac{p(0)^2}2\le\frac{s^2}2 .
$

Energy conservation therefore keeps the sign forever in this ideal model. Even an added continuous force whose *cumulative net work at every time* remains strictly below $23s^2/64$ cannot bring the trajectory to zero. A bound only on net work at the end of a run would be insufficient. At zero initial speed, an inward kick supplying slightly more than the barrier deficit can reverse the sign. Thus the protection against adverse energy injection becomes small with the input.

Let $\tau$ be the first time $x=\sigma q$ reaches $1/2$ in the isolated model. Before that crossing $3x/4\le x''\le x$. The integral formula for $x''-k^2x$ has nonnegative kernel $\sinh(k(t-u))/k$ for $0\le u\le t$. Comparing with $k=\sqrt3/2$ and $k=1$ gives

$
 s\cosh(\sqrt3\,t/2)\le x(t)\le s(\cosh t+\tfrac12\sinh t)\le s e^t,\qquad
 \log\frac{1}{2s}\le\tau\le \frac{2}{\sqrt3}\log\frac{1}{s}.
$

The lower comparison ensures the threshold is reached. Until then the output grows monotonically. It can return close to zero later. The sign is preserved, while a large visible displacement is temporary. The [exact checks](OneSign.py) cover the energy and acceleration inequalities. The time comparison is a written argument.

For the loaded states above the barrier margin has order $h^{14+2a}$ and the time to a visible output grows logarithmically in $1/h$. Each halving reduces the scale of the protective energy margin by a factor of 16,384 for the stiff switch and 262,144 for the bounded coefficient. A fixed energy in the blank is compatible with this severe precision cost. The tiny wave itself does not supply the energy of the large excursion.

**A more general check.** Suppose the only input is a scalar record $z$ with $|z|\le420 L_h$, and a device with the same blank in both runs loads it by a map of Lipschitz constant $K_0$. Suppose the isolated evolution has vector-field Lipschitz bound $k(t)$ along the comparison and the final read has Lipschitz constant $K_1$. By integrating the difference inequality, the output separation is at most

$
 840\,K_0K_1 L_h \exp\!\left(\int_0^t k(u)\,du\right).
$

For fixed gains and bounded time-integrated instability the separation goes to zero. A constant output gap in this class requires the integrated instability to grow at least logarithmically, or a change in the input or gain assumptions. This is a statement about this specified interface, not a universal limit on every measurement strategy.

## 7. An autonomous way to load the store in a finite model

**[P] Reciprocal transfer.** We can remove the assumed loading operation from the preceding example for a specified class of signals. The system below includes the clock, signal and store in one time-independent Hamiltonian. Its signal is carried by oscillators. Extending the same result to the gravitating fields of sections 1–5 is a separate question.

Use canonical signal coordinates $(u_i,v_i)$ with unit kinetic coefficients, frequencies $\omega_i\ge1$ and $B=\sum_i c_i u_i$. Take $\sum_i c_i^2\le2$. Denote by $B_0(t)$ the signal with its free evolution from the same initial state. Suppose one has a calibrated interval

```math
 0<m\le\sigma B_0(t)\le M,\qquad 0\le t\le1,\qquad M\le1/8.
```

Take a unit-mass clock $(r,\pi)$ starting at $(0,1)$. Its position controls two disjoint gates. Let $g$ be $\sin^2(2\pi_{\rm circ} r)$ on $[0,1/2]$ and zero elsewhere, where $\pi_{\rm circ}$ denotes the circle constant. Its integral is $w=1/4$ and the integral of $|g'|$ is 2. Let $\chi$ increase from zero to one on $[1/2,5/8]$ by $3u^2-2u^3$ with $u=8(r-1/2)$, and remain constant on each side. Use

$$
 \mathcal H=\frac12\sum_i(v_i^2+\omega_i^2 u_i^2)+\frac{\pi^2+p^2}{2}
 +g(r)pB+\frac14+\chi(r)\left(-\frac{q^2}2+\frac{q^4}4\right).
$$

The clock momentum is denoted by $\pi$ only in this section. The piecewise functions are continuously differentiable with locally Lipschitz derivatives. The Hamiltonian is constant along solutions. For a globally bounded-below loading interaction one can replace $B$ in the interaction by a smooth bounded saturation equal to the identity on $|B|\le1/4$. Completing the square in $p$ then gives a finite lower bound. The bounds below stay strictly within the identity interval during loading, so we use this version. The store potential is a convex combination of the constant blank energy and the double well.

**A uniform input tolerance.** Start the blank with $|q(0)|, |p(0)|\le e=m w/64$. These bounds do not encode the sign of the input. During loading $p$ stays constant, $q'=p+gB$ and $\pi'=-g'p B$. The signal equations are

$$
 u_i''+\omega_i^2u_i=-c_i g p .
$$

This term is the reciprocal force. For $t\le1$, the sine propagator bounded by elapsed time gives $`|B-B_0|\le(\sum_i c_i^2)e\,t^2/2\le e`$. This proves $|B|<1/4$ by continuation from the initial value. While the clock speed exceeds $1/2$, changing variables to $r$ bounds the speed change by $4e$ using $|B|\le1$. The clock therefore stays between speeds $1/2$ and $3/2$ and finishes the first gate by time one. Both continuation estimates are strict. In particular $3m/4\le\sigma B\le M+m/4$ while $g$ is active. At its end the signed position $s_0$ satisfies

$$
 m w/4\le -2e+(2/3)w(3m/4)\le s_0
 \le 2e+2w(M+m/4)\le 3w M\le 3/32 .
$$

The signed speed may have either sign, with magnitude at most $s_0/16$. The gate has physically loaded a position without specifying a particular initial sign for the blank.

**Switch to storage.** As $\chi$ rises there is no coupling to $B$. For $`0<x=\sigma q<1`$, the clock accelerates or coasts because $\chi'\ge0$ and $-q^2/2+q^4/4\le0$. This part lasts at most $1/4$ unit of time. Here $0\le x''=\chi(x-x^3)\le x$. The initial speed bound gives $x\ge(63/64)s_0$ and $x\le(17/16)\exp(1/4)s_0 <(3/2)s_0$. These strict bounds justify $`0<x<1`$ throughout the ramp. Hence the final speed has magnitude at most $(1/16+3/8)s_0=7s_0/16$. At release let $s=x$. We have $`0<s\le1/4`$ and $|p|\le s/2$. The clock continues forward forever, so neither gate reopens.

The barrier argument of section 6 uses only the magnitude of the release speed. For a possibly inward initial speed the lower growth comparison becomes $s\cosh(k t)-(s/2k)\sinh(k t)$ for $k=\sqrt3/2$, which is at least $(s/5)\exp(k t)$. Thus the sign is protected in the isolated model and the first crossing obeys

$$
 \log(1/(2s))\le\tau\le (2/\sqrt3)\log(5/(2s)).
$$

There is no dissipative reset. The clock and carriers need not return to their initial states. The input tolerance shrinks with $m$. The finite energy of the clock and the stored blank is therefore compatible with loss of reliability at strictly fixed absolute precision.

**Numerical check.** Take frequencies 1 and 2, $c=(1,-1)$, zero carrier velocities and initial positions $\sigma(3\alpha,2\alpha)$. The free difference is $\sigma\alpha(3\cos t-2\cos(2t))$. On $[0,1]$ it has signed values between $m=\alpha/2$ and $M=5\alpha$, since $\cos(2t)\le\cos t$ and $\cos t\ge1/2$. The [replay](OneSign.py) checks both signs and all four corners of the permitted blank-error square for each amplitude. It integrates both gates with reaction, monitors the scaled total energy at the end of the gates, and then evolves the protected degree of freedom to its first threshold. Times are in the model's oscillator units, measured from release.

| Input amplitude | Range of signed release position divided by amplitude | First crossing time |
| --- | --- | --- |
| $2^{-7}$ | 0.2896 to 0.2959 | 6.036 to 6.070 |
| $2^{-14}$ | 0.2896 to 0.2959 | 10.888 to 10.922 |
| $2^{-21}$ | 0.2896 to 0.2959 | 15.740 to 15.774 |
| $2^{-35}$ | 0.2896 to 0.2959 | 25.444 to 25.478 |

This is a test of two prescribed modes. In particular no step has identified the curved-space record with these oscillators. Such an identification would have to control the additional stress, the local coupling to the clock and the change induced in the signal by a nonzero initial pointer momentum.

## 8. What would break the argument?

* The midpoint is extra information. A lower-order error larger than the target distinction may produce the same sign in both rooms. No universal or uncalibrated classifier follows.
* The scaled system must control the unscaled metric and its derivatives on a common diamond. Failure of that passage or of the two-sided kernel estimate removes the claimed fixed-duration guarantee.
* The record is a difference of physical field values. Its sign persists on the specified interval, with no attractor or permanent storage mechanism. Its separation collapses with the size of the experiment.
* Equal exterior initial data do not by themselves give a device that can select the two gravitational preparations from one common past. Nor do these assumed classical equations explain why the universe would choose them.

The next physical test is whether a local reciprocal interaction can load the store from the gravitating waves without spoiling their sign, retaining the budget and the barrier margin. A fair comparison includes the resources used for the midpoint, the switch, the read and any reset.
