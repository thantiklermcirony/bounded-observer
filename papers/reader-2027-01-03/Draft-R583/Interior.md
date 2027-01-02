# What an interior clock can resolve

**Bounded Observer R583 · 2 January 2027 · Written results and synthetic checks**  
[Earlier boundary ambiguity](../Draft-R581/Transport.md) · [Calculation](interior.py) · [Transcript](interior.txt)

A clock falling straight through a static spherical region sees its longitudinal geometry. Give it a known sideways momentum and have it send each time stamp in two directions. In a regular crossing, **one continuous record now determines both the longitudinal geometry and the areas of the spheres**. No camera in the interior is required.

A finite observer gets a different result. In a bounded class obeying the dominant energy condition, the metric can be estimated uniformly. Local curvature can still differ by a fixed amount between indistinguishable interiors. A smooth average of curvature can be recovered **faster than the metric itself**. The distinction matters for inferring a gravitational source from a carried record.

## 1. Clock and light assumptions

Use light speed one. Assume spherical symmetry, Lorentzian geometry, freely falling test clocks, radial light propagation, proper clock readings, a known angular momentum per unit mass, negligible recoil and delays, and access to a synchronized stationary spherical array at the launching boundary. Its clocks supply one wall time. The clock moving through the interior need not stay at the angular location of the launching device. The array and radial aiming capability are significant resources. We do not count each receiving element as a separate trial.

First take the **static** metric in optical coordinates

$$
 ds^2=f(x)(-dt^2+dx^2)+r(x)^2d\Omega^2,\qquad 0\le x\le L,\quad f(0)=1,\quad f,r>0 ,
$$

where $d\Omega^2$ is the unit sphere metric. The optical coordinate $x$ is fixed by radial light travel relative to the labelled wall and its time unit. It is generally different from proper radial distance. The area of an orbit sphere is $4\pi r^2$.

At each proper time $\tau$ the travelling clock emits radial pulses both ways. The direct pulse returns at wall time $v=t+x$. A radial reflector at the far boundary returns the other at $u+2L$ where $u=t-x$. Measure $2L$ once by sending light across and back. The wall subtracts this known delay from the second record. The reflector needs no synchronized clock. Assume pulse labels and directions can be distinguished. The two numbers determine the event coordinates

$$
 t=(v+u)/2,\qquad x=(v-u)/2 .
$$

An equivalent ideal arrangement has an outgoing radial tag from the near wall at $u$ and a reply received at $v$. The finite sampling result below uses the first arrangement, with the send times scheduled on the traveller.

## 2. A single sideways launch

Use a dot for differentiation with respect to $\tau$. In an equatorial plane write the azimuth as $\varphi$. Time translation and rotational symmetry give constants $E=f\dot t$ and $\ell=r^2\dot\varphi$. A unit timelike tangent has

$$
 f\dot u\dot v=1+\ell^2/r^2,\qquad
 f^2\dot x^2=E^2-f(1+\ell^2/r^2).
$$

Require $\ell\ne0$ and positive $\dot x$ through a full crossing. The result is immediate but operationally useful,

$$
 \boxed{f(x(\tau))=\frac{2E}{\dot u+\dot v},\qquad
 r(x(\tau))=\frac{|\ell|}{\sqrt{f\dot u\dot v-1}} .}
$$

The coordinate $x(\tau)$ increases strictly, so these formulae identify both functions everywhere. Even the launch constants can be calibrated. At the wall $E=(\dot u(0)+\dot v(0))/2$ and $\ell^2=r(0)^2(\dot u(0)\dot v(0)-1)$ given the wall radius. The sign does not enter. With only radial launches $\ell=0$, all such clock and radial light records are independent of $r(x)$ for fixed $f$. An interior with a smaller sphere makes a moving clock spend more of its unit tangent on the angular component. That is what the two arrival rates measure. Conditioning deteriorates as the sideways motion tends to zero.

**Prediction at a second launch.** Once the two functions are recovered, a clock with energy $E_2$ and momentum $\ell_2$ can cross monotonically with a strictly positive speed precisely when $E_2^2>\max f(1+\ell_2^2/r^2)$. On such a crossing, both time curves follow by integrating $d\tau/dx=f/\sqrt{E_2^2-f(1+\ell_2^2/r^2)}$ and $dt/dx=E_2/\sqrt{E_2^2-f(1+\ell_2^2/r^2)}$. An independently held-out crossing can test the assumed description.

For a radial launch with $E^2>\sup f$ a useful exact identity involves just the direct arrival. Set $q=1/\dot v=E-\sqrt{E^2-f}$, $\phi=\frac12\log f$ and let $R_2$ denote the scalar curvature of the longitudinal two-metric in the convention of [R581](../Draft-R581/Transport.md). Differentiation gives

$$
 \dot q=\phi'(x),\qquad R_2=-2\phi''(x)/f=-2\ddot q/(E-q).
$$

Thus a clock derivative contains local curvature. Three time derivatives of an arrival trace are expensive for a finite observer. Section 4 quantifies the issue.

## 3. If the geometry changes during the measurement

In a region covered by radial radar tags use $u$ for wall transmission and $v$ for return, with a timestamped reply at the event. Assume the tags define regular null coordinates on the radial quotient and $u=v$ equals proper time at the wall. The assumed spherical metric is now

```math
 ds^2=-F(u,v)\,du\,dv+r(u,v)^2d\Omega^2,\qquad F>0,\qquad F|_{u=v}=1 .
```

No time translation symmetry is assumed. Define $A=du/d\tau>0$, $B=dv/d\tau>0$. At any common radar event, clocks with different squared angular momenta obey

$$
 A B=\frac1F+\frac{\ell^2}{F r^2}.
$$

With two momenta the intercept and slope give $F$ and $r$ directly. With three or more momenta the rate products must lie on **one straight line with positive intercept and slope**, independent of radial launch speed. Equality of radar coordinates is on the spherical quotient. The actual clocks need not collide. These are kinematic consequences even if an applied force alters the radial speeds while preserving each stated angular momentum.

**A single family is enough with free motion.** At fixed $\ell\ne0$ assume a smooth family of free clocks fills a region without multiple velocities at the same radar coordinates. Assume continuous readings, so $A,B$ are known smooth fields on this region. Require every characteristic of the vector field $A\partial_u-B\partial_v$ in the region to reach the calibrated wall. Then the entire metric there is uniquely determined. The prescription is

$$
 \partial_u(FA)-\partial_v(FB)=0,\qquad
 r^2=\ell^2/(FAB-1).
$$

Indeed the first equation transports $\log F$ along the stated characteristics with derivative $\partial_v B-\partial_u A$ and boundary value zero. These characteristics are spacelike since their squared norm is $FAB$. They are mathematical paths for reconstructing the field after the records have been collected. No signal propagates on them. The reconstruction requires $FAB>1$.

**Proof and consistency test.** Set $M=1+\ell^2/r^2$. Normalization is $M=FAB$. The $u$ geodesic equation is

$$
 \dot A+(\partial_u\log F)A^2-\partial_v M/F=0 .
$$

This follows from the equatorial geodesic Lagrangian $(-F\dot u\dot v+r^2\dot\varphi^2)/2$ with $r^2\dot\varphi=\ell$. Divide by $A$, use $\dot A=A\partial_u A+B\partial_v A$ and substitute $M=FAB$. The result is $[\partial_u(FA)-\partial_v(FB)]/F=0$. The $v$ equation gives its negative. Conversely the transport equation, $FAB>1$ and $\dot\varphi=\ell/r^2$ supply all three geodesic equations and normalization. The reconstructed metric realizes the given radial histories with suitable angular lifts. Any additional angular data and wall radius must agree independently.

The distinction between one crossing and a family matters. In a changing region a single trajectory only samples one curve. Even a family can have holes, multiple branches or missing wall data. For fixed $\ell=0$ normalization alone gives $F=1/(AB)$ and leaves $r$ invisible to these radial clocks. This section concerns continuous data. The finite precision results below are for static geometry.

The [calculation](interior.py) tests one time-dependent example in $t=(u+v)/2$, $x=(v-u)/2$. It uses $P=2.5+0.1x$, $Q=0.7-0.1t$, $F=1+0.1x(1+0.3t)$, $FA=P-Q$ and $FB=P+Q$. The requisite divergence vanishes because $P_x+Q_t=0$. For $\ell=0.9$ the radial and angular geodesic constraints are regular on the test region. We integrate the reconstruction backwards from 50 events to the wall and check the resulting rate products at four other angular momenta per event. These are identities on a generated example. They are not observations of nature.

## 4. Sharp static resolution with bounded errors

Fix $L=4$ and $\chi(x)=x^2(4-x)^2$. The weak curvature observable will be

```math
 \mathcal I=\int_0^4 \chi(x) f(x) R_2(x)\,dx
           =-\int_0^4 \chi''(x)\log f(x)\,dx.
```

The second equality follows by two integrations by parts since $\chi$ and $\chi'$ vanish at both ends. The weight $`f\,dx`$ is longitudinal spacetime volume per unit coordinate time. For a direct product with a sphere of constant curvature $K$, if Einstein's equation holds with $8\pi G=1$ and zero cosmological constant, the two angular pressures equal $-R_2/2$. Then $-\mathcal I/2$ is the corresponding weighted pressure. This inference requires the field equation. A variable sphere radius adds terms to the angular pressure.

**Measurement model.** Grant all the ordinary boundary launch and exit records of [R581, section 2](../Draft-R581/Transport.md), including elapsed proper time. A deterministic investigator may also request $N$ paired pulse events as in section 1, each at a known carried proper time during a geodesic crossing, with freely chosen launch parameters and adaptive timing. The two arrival labels have errors each bounded by $\epsilon$, possibly correlated and adversarial. Coordinate calibration, launch data, pulse matching and the carried times used for scheduling are exact. The protocol excludes local curvature triggers, direct interior velocity measurements, wave scattering, interactions between probes and retiming based on undisclosed interior data. No angular readout is needed. Use fixed time and length units.

Consider the following class,

$$
 1\le f\le2,\quad f(0)=f(4)=1,\quad f\in C^2,\qquad
 r=1/\sqrt{500},\qquad |R_2|/2\le K=500 .
$$

With the source above the energy density is $K$ and longitudinal pressure $-K$, so the final inequality is exactly the remaining dominant energy condition. The source is allowed to depend on the metric, just as in R581. We do not prescribe a common matter model. For large $N$ and small $\epsilon$, minimizing the worst absolute error over these procedures gives the following orders, with supremum norm for functions of the fixed optical coordinate.

| Target | Sharp order of worst error |
|---|---:|
| Longitudinal metric factor $f$ | $\Theta(N^{-2}+\epsilon^{2/3})$ |
| Smooth weighted curvature $\mathcal I$ | $\Theta(N^{-3}+\epsilon)$ |
| Pointwise curvature profile $R_2$ in supremum norm | $\Theta(1)$ |

The orders are sharp up to constants. The upper estimates for $f$ and $\mathcal I$ hold more generally for uniformly bounded $C^2$ profiles $f,r$ bounded above and away from zero, with a known skew launch having a uniform positive crossing margin $E^2-f(1+\ell^2/r^2)\ge c_0>0$. In that case the same upper estimate as for $f$ applies to $r$. The table makes no separate lower-bound claim for $r$. In the stated product class the needed $C^2$ control follows from $|(\log f)''|\le 2Kf\le4K$ and Rolle's theorem applied to $\log f$ between the walls. The fixed launch $E=2.5$, $\ell=1/\sqrt{500}$ has margin at least $2.25$.

### Upper estimates

On the chosen launch let $D$ be the full carried duration, supplied by the prior boundary observations. Write $Y=(u,v)$ as a function of $\tau$ on $[0,D]$. Both $D$ and $1/D$ are bounded uniformly. The velocity formulae of section 2 show that $\dot Y$ is a uniformly $C^2$ function of $x$ and $\dot x$ is bounded away from zero. Consequently $Y$ has uniformly bounded derivatives through order three in $\tau$.

Use a uniform grid of carried times with step $h$ comparable to $\max(N^{-1},\epsilon^{1/3})$, choosing an even number of intervals and at most $N$ events. On consecutive two-interval panels use the quadratic interpolant $\hat Y$ through the three noisy values. Share panel endpoints. Fix the two limiting positions $x(0)=0$ and $x(D)=4$ from the known walls. Taylor expansion with bounded third derivative gives, with the derivatives taken panel by panel,

```math
 \|\hat Y-Y\|_\infty=O(h^3+\epsilon)=O(h^3),\quad
 \|\dot{\hat Y}-\dot Y\|_\infty=O(h^2+\epsilon/h)=O(h^2).
```

For instance in local coordinates $z=-1,0,1$ the interpolant through $a,b,c$ is $b+(c-a)z/2+((a+c)/2-b)z^2$. This bounds its response to the errors and to the third-order Taylor remainders explicitly. For sufficiently fine resolution $\hat x=(\hat v-\hat u)/2$ remains strictly increasing and the recovered rational expressions stay uniformly away from singularities. The inverse formulae are Lipschitz there. The change from exact to estimated position costs $O(h^3)$ using the true profiles' derivative bounds. Thus the estimates on the optical interval have error $O(h^2)$, including either one-sided choice at panel boundaries.

For $\mathcal I$ insert the same estimated functions in

```math
 \mathcal I=\int_0^D \!-\chi''(x)
   \log\left(\frac{2E}{\dot u+\dot v}\right)
   \frac{\dot v-\dot u}{2}\,d\tau .
```

This is an integral of a smooth function $H(Y,\dot Y)$ on the relevant compact range. In the Taylor difference of integrals, the linear term in $e=\hat Y-Y$ is $O(h^3)$ and all quadratic remainders cost $O(h^4)$. The only apparently larger term is $`\int H_{\dot Y}(Y,\dot Y)\cdot\dot e\,d\tau`$. Integrate it by parts. The coefficient on the true curve has bounded derivative and $e$ is continuous, so all internal endpoint contributions cancel. The outer boundary and integral contributions are $O(h^3)$ again. This proves the stated rate. The estimate uses the observed trace and its first derivative only. The $\log(2E)$ term actually integrates to zero because $\chi'$ agrees at the walls.

The trivial zero estimate suffices for the bounded-curvature upper estimate. The following examples show why its order cannot be improved uniformly.

### Equal boundary data, different interiors

Use the outer cells $[0,1]$ and $[3,4]$ of R581, with $f=2^{\sin^6(\pi x)}$. Set $f=1$ elsewhere except on $[1,1.5]$. Divide that interval into $M$ cells of length $a=1/(2M)$. With local variable $z\in[0,1]$ on each cell and $c=\log(2)/4$ use either of

```math
 \log f=c a^2 b(z)\quad\text{or}\quad c a^2 b(1-z),
 \qquad
 b(z)=\begin{cases}\sin^6(2\pi z),&0\le z\le1/2,\\0,&1/2<z\le1.\end{cases}
```

The joins are $C^5$. Since $|(\sin^6 y)''|\le30$, every cell has $|R_2|/2\le60\pi^2 c<500$ and the outer cells obey the same bound. Each orientation has exactly the same integrals of every continuous function of $f$. As in R581, all boundary launches either turn or stall in the unchanged outer region, or cross with their integrals and outgoing data unchanged. The product sphere is fixed, so the angular evolution depends only on elapsed affine parameter and initial angular data.

Flipping a cell produces three distinct scales.

1. At the first quarter of the cell the difference in $f$ is $e^{ca^2}-1\ge ca^2$.
2. At that same optical location one curvature is zero and the other is $`24\pi^2 c\,e^{-ca^2}`$, bounded below by a positive constant independent of cell size.
3. The two bumps have equal mass $5/32$ in local units, with centers of mass $1/4$ and $3/4$. As $\chi''$ is quadratic, its even terms about the cell center $x_c$ cancel. Thus each left-to-right flip changes $\mathcal I$ in the same direction by exactly

```math
 \frac{5c}{64}\,|\chi'''(x_c)|\,a^4 .
```

On the selected interval $12\le|\chi'''|\le24$. Contributions from different flipped cells reinforce one another.

**Finite pulse lower bound.** Take $M=2N$ and run the procedure with every bump on the left and no errors. Flip all cells whose interiors contained no requested event. At least $N$ remain available. For every recorded event the partial integrals up to its emission are unchanged because all modified cells encountered were traversed in full. Light flight depends just on optical position. Thus every pair of reported times and every adaptive choice is unchanged. Any estimator returns the same answer in the two worlds. At least half their separation is an error in one of them. This gives the three lower orders $N^{-2}$, $N^{-3}$ and one.

**Timing error lower bound.** Compare all-left with all-right. We show that every permitted record differs by at most $C a^3$ per arrival, uniformly over launch energies and momenta, even for events inside flipped cells. For a crossing from either side put $m^2=1+\ell^2 K$, $e=E/m>\sqrt2$. On the central cells use distance $y$ measured along the direction of travel. Then

$$
 \frac{dt}{dy}=\frac{1}{\sqrt{1-f/e^2}},\qquad
 E\frac{d\tau}{dy}=\frac{f}{\sqrt{1-f/e^2}} .
$$

Throughout the altered cells $1\le f\le\exp(c)<2$. Both displayed functions and their derivatives in $f$ are uniformly bounded, and the second is at least one. The $O(a^2)$ perturbation over a partial cell therefore changes $t$ and $E\tau$ by $O(a^3)$ at fixed position. The scaled carried time agrees exactly at the ends of the cell. Inverting it at a fixed requested $\tau$ changes position by $O(a^3)$ and hence both arrivals by $O(a^3)$. This holds even arbitrarily close to the outer trapping threshold because the slow portions of the journey are identical.

Choose $M$ with $a$ comparable to $\epsilon^{1/3}$ and $Ca^3\le2\epsilon$. For every requested reply report the midpoint of the two permissible time pairs. This is a common transcript within the error budget however many events are requested. All $M$ cells contribute, giving the lower orders $\epsilon^{2/3}$, $\epsilon$ and one. Together with the finite-pulse lower bounds this proves the table since the maximum of two positive terms is comparable to their sum.

This is deterministic worst-case recovery. Independent random timing errors, randomized designs for integrated quantities, a known equation of state, stronger curvature regularity or genuine local tide measurements are different problems.

## 5. At what scale does curvature become visible?

Let $k(s)=315(1-s^2)^4/256$ on $|s|\le1$ and zero outside. This is a nonnegative $C^3$ function of integral one. Set $k_\sigma(s)=k(s/\sigma)/\sigma$. Ask for the entire smoothed curvature density profile

```math
 J_\sigma(z)=\int_0^4 k_\sigma(x-z) f(x)R_2(x)\,dx,
 \qquad 1/2\le z\le 2,\qquad 0<\sigma\le1/4.
```

In the same product class and measurement model the sharp order of deterministic worst-case supremum error is

```math
 \boxed{\displaystyle
 \Theta\!\left(\min\left\{1,\frac{N^{-3}+\epsilon}{\sigma^3}\right\}\right) .}
```

The constants are uniform in $\sigma$. Hence the whole local average profile becomes uniformly recoverable along a refining experiment precisely when **$N\sigma$ grows without bound and $\epsilon/\sigma^3$ tends to zero**. This is a scale in the optical coordinate, for the weighted curvature density specified here. It is neither a minimum length in nature nor a limit on other measurement types.

**Upper bound.** Set $h$ as in section 4. For $`\sigma<h`$ use the uniform bound on $f R_2$. Otherwise use the same integral estimator with $k_\sigma(x-z)$ in place of $\chi$. The kernel's second and third derivatives are bounded by constants times $\sigma^{-3}$ and $\sigma^{-4}$. Its true and estimated supports together occupy $O(\sigma)$ in carried time since $\dot x$ is bounded below and the position error is $O(h^3)$. Replacing the estimated position by the true one in the kernel costs $O(h^3/\sigma^3)$ by the third derivative bound. In the remaining integrand, linearize the factor depending on the velocities. The quadratic remainder contributes $O(h^4/\sigma^2)$. Integrate the linear velocity error by parts against its true coefficient including the kernel. That coefficient's derivative is $O(\sigma^{-4})$ over length $O(\sigma)$, giving $O(h^3/\sigma^3)$ uniformly in $z$.

**Lower bound.** Use $M=\lceil\max(2N,8/\sigma)\rceil$ cells as above. At least half are untouched. The third derivative $`k'''(s)=(315/256)\,48s(1-s^2)(3-7s^2)`$ is bounded below by a positive constant for $1/4\le s\le1/2$. For each untouched cell there is an interval of centers $z$ for which the whole cell is inside $[z+\sigma/4,z+\sigma/2]$. Its length is $\sigma/4-a\ge3\sigma/16$, and it is contained in the prescribed range of centers. Integrating the count of eligible cells over $z$ gives some center with at least a constant times $M\sigma$ eligible cells. Flip just these cells. A bump and its reflection have the same mass and their first moments differ by $5/64$ in local units. The lower bound on $k'''$ therefore forces a change of at least a constant times $a^4/\sigma^4$ per flip, all in the same direction. Summing gives a gap of order at least $(a/\sigma)^3$, as required since $a$ is comparable to $\min(N^{-1},\sigma)$.

For the error lower bound replace $2N$ in $M$ by a sufficiently large constant times $\epsilon^{-1/3}$ and consider every cell eligible for the center search. Make the same selected flips. The common midpoint replies of section 4 still work, since flipping only some cells also preserves every complete-cell integral. This gives the second scale. The [numerical controls](interior.txt) test the cubic change for five cell widths at $\sigma=1/8$.

## 6. Reproduction and scope

Run **python -B interior.py** with Python 3.11 and NumPy. [Source](interior.py) · [Output](interior.txt)

* A smooth example with changing sphere radius checks the exact inverse at 1,001 events. The synthetic launch uses $E=2.5$, $\ell=0.7$ and then noisy paired readings on uniform proper-time grids. At 128 intervals with error budget $(0.25/128)^3$, the largest sampled errors are about 0.000669 for $f$ and 0.000175 for $r$. The weak integral error is about $1.81\times10^{-6}$. A particular smooth curve can converge faster than the worst-case guarantee.
* The flipped profiles check the bump moments and integrated curvature separation. At 64 cells the sampled timing difference is approximately $3.76\times10^{-8}$ while the curvature separation at a quarter-cell remains about 41.046 in the chosen units. The timing calculation is a finite grid illustration of the uniform bound proved above.
* The changing geometry checks geodesic residuals and characteristic inversion. It supplies a smooth field of measured rates as input. It does not estimate the field from a sparse noisy family.

For context, see [Perlick on radar time and distance](https://arxiv.org/abs/0708.0170), [Coll, Ferrando and Morales on two-dimensional positioning and metric information](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.73.084017) and [Perlick on light propagation in static spherical geometries](https://arxiv.org/abs/gr-qc/0307072). This note combines a specific clock protocol with the equal-boundary examples of R581. No historical priority is claimed.

The principal distinction is between distinguishing a chosen pair, reconstructing a smooth average and resolving arbitrarily local structure. The latter can fail even when the other two are possible. The protocol assumes a spacetime and particular clocks. It does not derive a Lorentzian metric from finite quantum records, select a matter action, establish Einstein's equation or show that an arbitrary astronomical interior can be instrumented this way.
