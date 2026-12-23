# A source on the far side of the ring

**R72 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Earlier rotating source](../../R71/Source/README.md) · [Tidal reading](../../R71/Control/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Launch.lean) · [Compiler](Lean-log.txt)

One compact source sends two differently oriented pulses around opposite sides of a ring. The receiver begins in a quiet region almost half a circuit away. Either pulse on its own gives the same gravitational readings for all four candidate field geometries. When the pulses overlap, parallel transport rotates their relative direction. The receiver measures this rotation using the gravity produced by the signals themselves.

**Result.** In the classical model below, one station can recover the curvature label $q=1,0,-1,-2$ by rounding a local score. Its worst error in curvature units is less than $0.37$ with the specified tolerances. Neither the source amplitude, the emission time in the receiver's clock, the relative arrival delay nor the exact angle between the launched directions has to be transmitted. The station triggers twice on accumulated local readings.

The setup uses one small preparation region rather than a spatially synchronized array. It assumes prepared initial data, a nearly orthogonal pair of drive directions and sensitive local gravitational measurements. The detector here is a test apparatus. A finite quantum measurement and its backreaction require a separate argument.

## 1. The same Einstein system with a remote launch

Use the [R71 wave map](../../R71/Source/README.md) with material clock $\log t$, longitudinal period $2\pi$, $t\ge1$ and quiet transverse polarization. The metric and matter target are

$$
ds^2=e^{2\sigma}(-dt^2+dx^2)+t(dy^2+dz^2),\qquad
G_{\rm field}=r_0^2 g,\qquad r_0=1/4096 .
$$

Take $g$ to be a complete two-dimensional metric of constant Gaussian curvature $q$, or use a totally geodesic plane carrying that metric. Its physical sectional curvature is $q/r_0^2$. All inner products of field derivatives below use $g$ unless indicated. In area time the equations are

$$
\nabla_t U_t-\nabla_x U_x=-U_t/t,\qquad
\sigma_t=\frac1{4t}+\frac{r_0^2 t}2(|U_t|^2+|U_x|^2),\qquad
\sigma_x=r_0^2 t\langle U_t,U_x\rangle.
$$

Set the field to the same point everywhere at $t=1$. Choose an oriented tangent pair of unit vectors $e_1,e_2$ at that point with angle $\pi/2+\delta$, $|\delta|\le0.10$. Either orientation of the plane can be used. Define $w=1/32768$, $T_0=11/4$ and

$$
d_i=\pi-\ell_i w,\qquad 3\le\ell_i\le3.35 .
$$

On $-\pi\le x\le\pi$ prescribe
$$
U_t(1,x)=\frac{2\sqrt{T_0}}w\left[
f((x-d_1)/w)e_1+g_2((-x-d_2)/w)e_2\right].
$$

Each profile equals a peak in $[0.75,0.85]$ times the same unit shape. It vanishes off $[0,2]$, equals one after normalization on $[1/2,3/2]$, and rises on the first half-unit as $10z^3-15z^4+6z^5$ with $z$ twice the argument. Reflect for the falling side. These are $C^2$ data in a single regular tangent chart. No angle is assigned to the polar origin of the target. The two lobes fit within distance $3.35w$ of the antipode. The emitter's full spatial extent in these coordinates is at most $6.7w$.

The initial momentum density is zero **pointwise** since $U_x=0$, so $\sigma(1,x)$ can be zero. The compatibility equations conserve zero total momentum. The integrated excess initial rate is

```math
\int_{-\pi}^\pi(\sigma_t-1/4)dx
=\frac{2r_0^2 T_0}w\int_0^2(f^2+g_2^2)\,da
\le 8r_0^2 T_0(0.85)^2/w <0.032 .
```

The rates can be high inside the source. Outside the initial data the constraint and wave equations give no instantaneous signal at the station. The total initial power distribution is identical for the four choices of $q$. Replacing either lobe by zero confines the entire map to a single geodesic. Its scalar equation and stress are then independent of $q$. The two independent directions are essential.

## 2. Read only what arrives

At $x=0$ the clock comparison supplies $N=e^\sigma=d\tau/dt$. The signed comoving acceleration gives $\sigma_x/N$ and a local longitudinal geodesic-deviation measurement gives $\mathcal T=(\sigma_{tt}-\sigma_{xx})/N^2$ with the [R71 sign convention](../../R71/Control/README.md). The gravity equations and metric compatibility yield

$$
L_\pm=r_0^2|U_t\pm U_x|^2=\frac2t(\sigma_t-1/(4t)\pm\sigma_x),
\qquad
Z=r_0^2(|U_t|^2-|U_x|^2)=-2(N^2\mathcal T+1/(4t^2)).
$$

The receiver accumulates $`I_\pm=\int_1^t \sqrt{u/T_0}\sqrt{L_\pm(u)}\,du/(2r_0)`$. It records two values at each trigger,

$$
F=\frac{T_0 I_+ I_-}t,\qquad
\Theta=\arcsin\left(\frac{Z}{\sqrt{L_+L_-}}\right).
$$

The first trigger occurs when $\min(I_+,I_-)$ reaches 0.23 and the second at 0.36. Allow the true trigger values to differ by at most 0.002 each. Write $\Delta$ for late minus early. Use the score
$$
\boxed{\widehat q=\frac{\widehat{\Delta\Theta}}{\widehat{\Delta F}}}.
$$

Require errors in the recorded angles at most 0.001 radian each and error in the area difference at most 0.0002. These are end-to-end measurement budgets, including drift, sampling and accumulation. No estimate of the individual arrival times enters the score. Turning this into a finite apparatus would require meeting these budgets over a short overlap and distinguishing weak early flux from noise. The area normalization and the physical scale $r_0$ are specified in advance.

## 3. Transport through the collision

Use coordinates $a=(t-1+x-d_1)/w$ and $b=(t-1-x-d_2)/w$, with $`P=\sqrt{t/T_0}\,U_a`$, $`Q=\sqrt{t/T_0}\,U_b`$. Then
$$
\nabla_b P=-\eta Q,\qquad \nabla_a Q=-\eta P,\qquad
\eta=w/(4t).
$$

On the station trajectory $a-b$ is constant with magnitude at most 0.35. The desired collision lies within $0\le a,b\le1.1$. No wrapped contribution can arrive there. Indeed the backward null endpoints on the lift lie between $-d_2-1.1w$ and $d_1+1.1w$, strictly inside $(-\pi,\pi)$. Within this rectangle $1.4\le t/T_0\le1.61$.

Choose an oriented orthonormal target frame parallel along $b=0$, then propagate it parallel along the $b$ curves. Write its connection as $\omega$ and use $J$ for positive right-angle rotation of components. With $[P,Q]$ the oriented determinant, the convention $\langle R(e,Je)e,Je\rangle=-q$ gives

```math
\omega_b=0,\quad\omega_a(a,0)=0,\qquad
\partial_b\omega_a=q\,T_0[P,Q]/t.
```

Here the connection subscripts denote directional components. It follows that $P_b=-\eta Q$ and $Q_a+\omega_a JQ=-\eta P$. Define

```math
\gamma(a,b)=q\int_0^a\int_0^b (T_0/t)[P,Q]\,db'\,da' .
```

In particular the two components of the leading rays are $f(a)e_1$ and $g_2(b)\mathrm{Rot}(-\gamma)e_2$ in this frame. The directions on the incoming axes are exact up to scalar lengths because before overlap the maps each run on one geodesic through the common origin. A continuous, parallel frame on the parameter rectangle is sufficient even if an angular chart fails.

## 4. From the remote initial data to the two triggers

**Travel error.** The unscaled null variables $X=U_t+U_x$ and $Y=U_t-U_x$ obey $(\nabla_t-\nabla_x)X=-(X+Y)/(2t)$ and the interchanged equation. Their maximum norm cannot increase. In a parallel frame, the transport equation for $X$ has a damping coefficient $1/(2t)$ and a forcing bounded by that coefficient times the current maximum of $|Y|$. Integration along characteristics, or a first-exit argument with a strictly larger increasing bound, gives the claim. Thus $|P|,|Q|\le H=1.8$ through the whole interval since $`0.85\sqrt{1+\pi}<H`$. These characteristic bounds also keep first derivatives finite, and the characteristic equations differentiated in space propagate regularity on the compact time interval for these data.

For fixed $0\le a\le L=1.1$ the incoming $P$ starts at $b_0=-(d_1+d_2)/w-a$. Over $b_0\le b\le0$, the opposite derivative $Q$ along its incoming line has initial norm bounded by 0.85 on a $b$ interval of length at most 2, zero otherwise. The other lobe cannot reach that line for $b<0$. Before $a=0$ and $b=0$ the common region with $a,b<0$ is quiet. Integrating $\nabla_a Q$ therefore adds at most $(w/4)LH$ to the bound on $Q$ along that incoming part. Interchange the directions for the other edge.

Write $z=w/4$. Integrating once up to the collision and then through the rectangle, using a rotating frame for $Q$, gives
$$
|P-f(a)e_1|,\ |Q-g_2(b)\mathrm{Rot}(-\gamma)e_2|
\le z\left[2(0.85)+(6.3/w+L)zLH+LH\right]<0.00007=\varepsilon .
$$

This uses the whole opposing train while it separates from the initially launched lobe. Simply imposing a pure one-way wave at both incoming edges would omit this error.

**Integrated local readings.** At the station $dI_+=|P|da$ and $dI_-=|Q|db$. Let $A(a)=\int_0^a f(v)dv$ and $B(b)=\int_0^b g_2(v)dv$ for positive arguments, zero otherwise. Until both rays arrive the absent derivative can receive leakage bounded by $zH$ times the length since first arrival in scaled coordinates. Thus both running integrals differ from $A,B$ respectively by at most $L\varepsilon+0.35^2 zH<0.00015$. This includes the portion of the earlier wave sampled before the later one arrives.

The unit profile integrates to $a-1/4$ on its plateau. When either coordinate is at most $1/2$ its ideal integral is at most $0.85/4$. When both coordinates reach at least $3/4$, the smaller ideal integral is at least $0.75/2$. The trigger tolerances and integrated error therefore force both readings onto the two plateaus, before either coordinate passes $1.1$. The maximum of either integral is below 0.724. At the later reading $F<0.188$.

Between triggers both derivatives of the local integrals with respect to their scaled arguments lie in $[0.75-\varepsilon,0.85+\varepsilon]$. Since the minimum advances at least 0.126, both integrals advance at least 0.11. Writing $a_0,b_0$ for the earlier integral values with $a_0$ smaller, and $c_0,d_0$ for the corresponding later values, the product change satisfies
$$
c_0d_0-a_0b_0=(c_0-a_0)d_0+a_0(d_0-b_0)
\ge (0.358-0.232)0.358+0.228(0.11).
$$
Divide by at most $1.61$ and subtract at most $Lw/1.4^2$ for the change of the time denominator. In particular $\Delta F>0.043$.

## 5. Curvature from the angular difference

At either sample let $\mathcal R$ be its rectangle from the collision origin and define the positive proxy area

```math
J_{\mathcal R}=\int_{\mathcal R}(T_0/t) f(a)g_2(b)\,da\,db.
```

The actual signed area in the expression for $\gamma$ differs from the integral of $(T_0/t)fg_2\cos(\delta-\gamma)$ by at most $2L^2H\varepsilon/1.4$. The bound follows by expanding the determinant difference one factor at a time. The proxy area differs from $F$ by at most $2(0.724)(0.00015)/1.4+Lw/1.4^2$. The two errors together are less than 0.0005 per rectangle. Every subrectangle of the later sample thus has $|\gamma|\le 2(0.188+0.0005)$ since the absolute oriented area is bounded by the positive proxy plus these errors. Therefore $|\gamma-\delta|<0.48$, with $1-\cos(\gamma-\delta)\le0.12$.

Subtract the rectangles before applying the cosine bound. The integrand on the earlier rectangle is exactly the same at both evaluations, so its contribution cancels. With $\mathcal D$ the added region, $`J_*=\int_\mathcal D(T_0/t) f g_2`$ and $J_{\rm eff}=\int_\mathcal D(T_0/t) f g_2\cos(\delta-\gamma)$, the combined errors give

```math
|\Delta\gamma-q\Delta F|\le 2(0.001+0.12J_*),
\qquad J_*\le\Delta F+0.001.
```

The receiver observes the normalized dot product of the two rays. Its leading value is $\sin(\gamma-\delta)$. Perturbing either vector by norm at most $\varepsilon$ on a plateau changes its angle by at most $\arcsin(\varepsilon/0.75)$. Thus the principal arcsine gives
$$
|\Theta-(\gamma-\delta)|\le 2\arcsin(\varepsilon/0.75)<0.00030 .
$$
The unknown angular offset cancels between the two readings. Its smaller effect inside the cosine has already been included. With the allowed instrumentation errors the overall bound is
$$
|\widehat q-q|\le
\frac{2[0.001+0.12(\Delta F+0.001)]+0.0026+2(0.0002)}{\Delta F-0.0002}
<0.37 .
$$

The fractional bound decreases for $\Delta F>0.043$. The true label is within 0.37 and any other candidate is more than 0.63 away. Up to an orientation choice the sign convention can also be checked at weak amplitude. In flat space the leading relative angle is unchanged. Positive curvature turns the two initially perpendicular directions toward one another.

## 6. What the answer measures and how to fool it

For a smooth two-dimensional target with $|K_g|\le2$ on the image, the connection identity replaces $q$ in the integral with the varying curvature $K_g(U)$. The same proof bounds the score within 0.37 of the weighted average of $K_g$ on $\mathcal D$ using weight $(T_0/t) f g_2$. No single reading identifies arbitrary spatial variations of the target metric. In a higher-dimensional target, curvature can rotate the incoming plane out of itself. The scalar frame proof then needs a new hypothesis or a different detector.

**A flat alternative with a hidden polarization.** The quiet-polarization and fixed incoming directions are real restrictions. In a flat target the additional gravitational polarization $B_{\rm grav}$ contributes to the longitudinal records exactly like one more flat coordinate $\sqrt2 B_{\rm grav}/r_0$ with the same damped propagation law. Use three orthonormal component labels with the third reserved for this hidden field. Use equal front positions, equal 0.8 profiles and the following first and second lobe directions at launch,
$$
E_1=(0.6,0,0.8),\qquad E_2(b)=(0,\sqrt{1-h(b)^2},h(b)).
$$

For $b$ on the relevant first part of the profile, prescribe

```math
h(b)=\frac{\sin F_0(b)}{0.8},\qquad
F_0(b)=\frac{T_0}{1+d_1+wb}\left[\int_0^b g_2(z)\,dz\right]^2 .
```

This is a spatial pattern in the initial velocity, specified before the waves propagate. The two material directions are still orthogonal. The hidden share varies. Both total launch norms and all initial longitudinal metric data equal those of two unpolarized lobes of the same strength. Since $a=b$ at the receiver, both samples occur by $b=0.25+0.36215/0.8<0.71$. After 0.71 one can replace the argument of $F_0$ by a smooth saturation with slope decreasing from one to zero within 0.02, hence never exceeding 0.73. Then $F_0<0.11$ throughout and the directions are regular.

For this flat product the incoming errors hold componentwise in vector norm with the same proof, since the transport frame is constant. The leading dot product is $\sin F_0$, giving $|\Theta-F_0|<0.00030$. The integrated-ray bounds give $|F-F_0|<0.00016$ per sample. Even allowing the stated instrument error, $|\widehat q-1|<0.08$ in a system with **flat** matter. Reversing the sign of $h$ counterfeits the unit hyperbolic reading instead. This fools the two-sample score. Equality of every observable is not claimed. Transverse monitoring or independent knowledge of the incoming directions and polarization would test this alternative.

## 7. Scope and reproduction

The source is localized along the ring. It remains uniform in the transverse directions. Both lobes start on one local initial slice and need controlled overlap, approximately orthogonal directions and prescribed shapes. This removes the need to synchronize separate launch stations or to initialize the receiver with part of the source. It does not explain how a finite laboratory builds the initial data. The local measurements still need a calibrated clock, local acceleration and tidal sensors, and an orientation-independent estimate of two small integrals. The calculation supplies a finite margin for these estimates. It does not supply a quantum implementation of the sensors, transfer to a permanent memory, or physical evidence for any of the four field geometries.

The [script](check.py) verifies the analytic inequalities with outward-rounded Arb arithmetic and checks the three local gravitational identities symbolically. It also integrates the parallel-frame characteristic equations on four paired pulse configurations for each curvature at two resolutions. Those simulations prescribe the leading profiles on characteristic lines padded by half a width, rather than evolving the long incoming Cauchy flight numerically. The travel bound in section 4 treats that flight analytically. The [Lean file](Launch.lean) checks 19 reductions including the null equations, transport signs, trigger algebra, instrument error and the implication from a cosine budget to robust discrimination. The geometric transport argument, estimates on the continuum and hidden-source construction are written mathematics.
