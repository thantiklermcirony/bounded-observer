[All studies](../../ORDER.md) · [Original source](../../collection/Area-Detector/Dilation.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A readable sign at vanishing signal energy in an expanding Einstein model

[Guide](README.md) · [The seven-field action](../Material-Signal/Einstein.md) · [Why unit scale fails](../Material-Signal/Quantum.md) · [Arithmetic](../../collection/Area-Detector/dilation.py) · [Results](../../collection/Area-Detector/dilation.txt)

**Question.** Can the noise limit in chapter 23 be beaten without changing the gravitational coupling, Planck's constant, the field content or even the prescribed interaction?

**Yes in a specified approximation.** Keep the same three-dimensional Einstein–scalar initial value problem, including its smooth clock switch. Change the size of the whole initial slice and the preparation of two fields. A weak signal writes a lasting classical sign. In the quantum theory of the two signal fields on that same classical development, a receiver on a single material worldline can distinguish the signs with error tending to zero. Even the **total initial energy in the coherent signal** tends to zero. The size, duration and total energy of the supporting universe all diverge. Section 8 proves the dividing condition in this family. The signal energy times the duration must grow without bound. A delayed clock disturbance shuts the interaction off.

We solve the classical backreaction exactly in the sense of a small-data existence argument. We quantize the signal and receiving field with geometry, timing and support supplied by that solution. Their means agree exactly with the corresponding classical fields. Section 7 estimates omitted quantum sources. The result does not include a quantized metric, a solution of the renormalized semiclassical equation or a physical model of the final measuring electronics.

## 1. One action and the price of changing scale

Use exactly [Einstein §§1–2](../Material-Signal/Einstein.md), including the explicit smooth step for $c$. In particular
$$
 V=\tfrac12 b c(T)w(X)(A-B)^2,\qquad b=1/500,\qquad \kappa=1/25.
$$
Near the upper edge $T_e=2.23$ put $d=0.03$, $u=(T_e-T)/d$. For $`0<u<1`$ the descending step is $c(T)=1/(1+\exp(1/u-1/(1-u)))$. Its value is zero for $u\le0$. We operate in this part of the existing response curve.

Take a dimensionless size multiplier $L>1$ in the original units. Write
$$
 s=(1+2\log L)^{-1},\quad \lambda=L^{-2/3},\quad
 g=L^2\bar g,\quad T=T_e-ds+dsP,\quad A=\sigma\lambda U,\quad B=\sigma\lambda V_B
$$
where $\sigma=\pm1$ denotes the message. This paper uses $P$ for a rescaled clock. Let $y=(4,0,0)$ be the receiver. Choose a smooth periodic $0\le F\le1$ which vanishes within distance $9/2$ of $y$ and equals one beyond distance $19/4$. Both radii fit inside the period-16 chart. The portion $F$ of the clock velocity is the delayed shutdown signal. It is the same for both messages.

Launch on the flat torus with physical spatial metric $L^2\delta$ and $K=-(H/L)\gamma$, $H=1/5$. Let $\bar n=L n$ for physical unit normal $n$. Set $X=x$, $\bar n X=0$, initially $P=D=U=V_B=0$ and
$$
 \bar n P=F+s,\quad
 \bar n D=\sqrt{3-d^2s^2(F+s)^2-\lambda^2 f^2},
 \qquad\bar n U=f,\quad\bar n V_B=0 .
$$
Here $f$ is exactly the chapter 23 smooth radial launch profile. Only the source changes under reversal. The integrated initial normal-frame matter energy and its coherent signal contribution are

```math
 E_{\rm all}=12288L,\qquad E_A=\tfrac12 L\lambda^2\int f^2\,dx
          =\tfrac12 L^{-1/3}\int f^2\,dx .
```

The local energy density is $3/L^2$ and the momentum zero, so both constraints hold exactly. These are initial energies on a closed slice. Compactness on the scale of the whole slice need not tend to zero. Changing only the sign cannot affect the metric, reference fields or stress by the same internal reflection symmetry as before.

Simply stretching the metric would multiply the dimensionless squared mass by $L^2$. Our choice of clock offset and velocity counters that factor. Define $C_s(P)=L^2c(T)$. For $P<1$ in the operating range,
$$
 C_s=\frac{\exp E_s}{1+L^{-2}\exp E_s},\quad
 E_s=-\frac{P}{s(1-P)}+\frac{s(1-P)}{1-s(1-P)} .
$$
It vanishes smoothly for $P\ge1$. The clock value sits within $O(1/\log L)$ of cutoff. Its variation in the active early receiver is $O((\log L)^{-2})$. Fine control of this initial offset and velocity is a resource. No law here prepares those data spontaneously.

## 2. Control through the moving edge

After dividing out the common scale, the trace-reversed Einstein equations for $\bar g$ have ordinary gradients of $D,X$, clock gradient $`ds\,\partial P`$ and signal gradients $\lambda\partial(U,V_B)$. The rescaled potential is $\lambda^2 b C_s w(U-V_B)^2/2$. The wave equations are
$$
 \bar\Box U=bC_s w(U-V_B),\qquad \bar\Box V_B=-bC_s w(U-V_B),
$$
$$
 \bar\Box P=\frac{\lambda^2 b}{2d^2s^2} C_s'(P)w(U-V_B)^2,\qquad
 \bar\Box X^i=\frac{\lambda^2 b}{2}C_s w_{,i}(U-V_B)^2,\qquad
 \bar\Box D=0 .
$$
The factor $s^{-2}$ in the timing force matters. Small signal stress alone would not control it.

At zero $s$ the limiting geometry is the [chapter 23 expanding solution](../Material-Signal/Einstein.md) $g_0=a^2(-d\eta^2+dx^2)$, with $X=x$, $`D=\sqrt3\,T_0(\eta)`$, $T_0'=a^{-2}$, $W=a''/a=(1-a^{-4})/50$. Define $P_0$ to solve the free scalar equation on $g_0$ with initial velocity $F$ and zero displacement. The equation for $aP_0$ has positive retarded iteration from $S_\eta F$, where $S_t=\sin(t\sqrt{-\Delta})/\sqrt{-\Delta}$ has the positive spherical kernel. Thus $P_0\ge0$. It is zero throughout the receiver through $\eta=33/8$ by finite speed.

On any fixed future interval the following estimates hold as $s\downarrow0$, in smooth coordinates common at launch, with any fixed finite number of derivatives:

```math
 (\bar g,D,X)=(g_0,\sqrt3\,T_0,x)+O(s^2),\qquad
 P=P_0+sT_0+O(s^2).
```

Here and below the limiting clock $T_0$ is a known function, not the prepared physical $T$.

**Why a steep switch does not invalidate this estimate.** Work first in a common hyperbolic reduction as in [Einstein §3](../Material-Signal/Einstein.md). Bootstrap the background fields within $s^{3/2}$ of the displayed approximants in a high wave energy norm, say spatial $H^{m+1}$ and velocity $H^m$, $m\ge8$. In particular $P\ge-s$ for small $s$. On this range $C_s$ is bounded independently of $s$ and its $`j`$th derivative is $O_j(s^{-j})$. For $P\ge0$ the exponential suppression in $P/[s(1-P)]$ absorbs all extra powers of $(1-P)^{-1}$. For $-s\le P\le0$ the denominator stays bounded away from zero. Only this part of the response curve and its zero extension are visited.

The normalized signals have bounded $H^1$ and $L^2$ velocity by the linear energy estimate with bounded potential on a finite interval. For each higher spatial differentiation order $j$, the undifferentiated potential still multiplies the highest signal derivative with a bounded coefficient. Every derivative hitting the potential costs at most a power of $1/s$ and multiplies lower-order signal derivatives. Up through order $m-1$ the differentiated potential is bounded in sup norm by Sobolev embedding and the chain rule. At order $m$ use its $L^2$ bound times the already controlled signal sup norm for the top term. Principal-part commutators have uniformly bounded energy coefficients by the background bootstrap, solving for second time derivatives as in [Future §3](../Material-Signal/Future.md). Gronwall at each level gives polynomial growth in $1/s$, with $H^2,H^3$ displacement bounded respectively by $O(s^{-1}),O(s^{-2})$. Time derivatives of any fixed order follow from the equations.

Every such polynomial in the background forcing is multiplied by $\lambda^2=\exp[-4(1/s-1)/6]$. The clock kinetic source itself is $O(s^2)$. The usual wave difference estimate against the smooth background first gives $O(s^2)$ for $\bar g,D,X$ including the change in initial velocity. The comparison wave for $P$ then has a uniformly smooth limiting profile, forcing error $O(s^2)$ and matching data. This improves the bootstrap and proves continuation to the chosen fixed time for sufficiently small $s$. One can use spare derivatives and then lower the comparison norm. On this interval use $X=x$ and $`D=\sqrt3\,T_0(\eta)`$ as material coordinates, possible by the estimates above. The coordinate change preserves the orders because its displacement from the background is $O(s^2)$. In particular $x=y$ is a timelike worldline there.

## 3. Why the clock closes and stays closed

For any centre on the covering space and every sphere of radius $\eta\ge5$, the area fraction outside the periodic balls of radius $R=19/4$ is at least $1-(R/8)^2>0.64$. Indeed the balls enlarged to radius 8 have disjoint interiors. For an intersecting ball at centre distance $r>0$ the cap fraction is $[R^2-(r-\eta)^2]/(4r\eta)$. If the enlarged ball gives a partial cap too, the fraction ratio is at most $(R/8)^2$. If it contains the whole sphere the original cap fraction is at most $(1-\sqrt{1-R^2/\eta^2})/2<0.345<(R/8)^2$, by maximizing over $r$. A concentric ball contributes nothing. Sum the comparison over all images.

It follows that $S_\eta F\ge0.64\eta$ for $\eta\ge5$. Dropping only the positive integral through time 5 in the retarded expression for $aP_0$ gives a lower comparison by the spatially constant solution $z''=Wz$ with $z(5)=0.64\cdot5$, $z'(5)=0.64$. Thus
$$
 P_0(\eta,x)\ge z/a
 =0.64\left[\frac5{a(5)}+(a(5)-5a'(5))(T_0(\eta)-T_0(5))\right]>1.2 .
$$
Here $a(5)<2.6$ and $`5a'(5)<a(5)`$. The whole finite-sized detector has therefore switched off by $\eta=5$, with a uniform margin on each fixed later interval.

To pass to the nonlinear infinite future, choose a fixed late joining slice as in [Future §§1–4](../Material-Signal/Future.md). The physical clock in those energy estimates is $T$, whose derivative is $`ds\,\partial P`$. In the auxiliary future with the potential off, $P$ itself is a free scalar on the controlled metric. The individual scalar estimate there bounds its subsequent change in sup norm by a fixed constant times the Sobolev norm of its joining derivatives. Those derivatives can be made arbitrarily small by first taking the joining slice sufficiently late on the background. Indeed the nonconstant modes of $aP_0$ have bounded oscillator energy since $k^2>W$ and $W$ increases, while the constant velocity of $P_0$ decays as $a^{-2}$. Next decrease $s$ so the finite-interval comparison holds to that slice. The coordinate change to the late gauge has bounded initial lapse and shift in conformal units. The margin $P>1$ persists for all future times. This proves that the free continuation solves the actual equations. The same argument gives future completeness under the hypotheses of that energy proof.

## 4. Quantitative mean before and after shutdown

Write $q_s=C_s(P)w(x)$ on the actual solution. Uniformly on the receiver through $\eta=33/8$,
$$
 C_s(P)=e^{-T_0}+O(s).
$$
Everywhere up to $\eta=5$ it is at most $e^{-T_0}+O(s)$, by monotonicity and $P_0\ge0$. In particular $q_s\ge1/10$ on the inner ball $|x-y|\le1/8$ for $31/8\le\eta\le33/8$, and $q_s\le1/2$ after $\eta=5/2$. On earlier times $q_s\le1.1$ for sufficiently small $s$.

Use a comparison problem with this **same function** $q_s$ and background metric $g_0$. Denote by $v=a(\widetilde U-\widetilde V_B)$ and $r=a\widetilde V_B$ the comparison fields. Their flat wave right-hand sides are
$$
 (W-2ba^2 q_s)v,\qquad Wr+J,\qquad J=ba^2 q_s v .
$$
The first coefficient is nonnegative from $\eta=5/2$ onward by the [bounds](../../collection/Area-Detector/dilation.txt). Until that time the coupling term times $v$ is zero, since the source cannot reach the receiver before 2.75. The positive-kernel proof of [Memory §§1–3](../Material-Signal/Memory.md) therefore applies. On the inner ball and interval above $v\ge1/88$, whence $J\ge3b/880$. This gives three lower bounds.

* On $x=y$, $4\le\eta\le33/8$, the last $1/8$ of the cone lies in that active region, so $r\ge(3b/880)(1/8)^2/2>5\cdot10^{-8}$.
* On $x=y$, $11/2\le\eta\le6$, the whole inner source is strictly inside the later cone. The two-wave convolution is $1/(8\pi)$ there, so $r\ge0.018\int_{\rm inner}J/(8\pi)>9\cdot10^{-12}$. The direct flat retarded response to the whole source at these times would be zero since the gate is off by 5 and the receiver radius is only $1/4$.
* The asymptotic uniform value of $\widetilde V_B$ is $`\int a J(T_*-T_0)\,d\eta\,dx/4096>5\cdot10^{-12}`$ by the inner source alone. All remaining contributions are nonnegative.

**Transfer to the exact gravitational solution.** Through time 6 the difference of the two wave systems has the same bounded potential. Its inhomogeneous term is the difference of their wave operators applied to the actual normalized fields. The coefficient error $O(s^2)$ times the $O(s^{-1})$ bound on second derivatives costs $O(s)$ in spatial $L^2$ and $O(1)$ in $H^1$ using the third derivative bound. The initial velocity mismatch in material coordinates is $O(s^2)$. Thus the displacement difference is $O(s)$ in $H^1$ and $O(1)$ in $H^2$. In the differentiated equation the additional factor $O(s^{-1})$ from differentiating the potential multiplies the $O(s)$ low-order difference. Interpolation gives $o(1)$ in sup norm, for example via $H^{7/4}$ in three dimensions.

For the infinite-time value only the spatial mean needs comparison. At any fixed late time the same difference estimate holds in $H^1$. The normalized scalar has uniformly bounded first-derivative energy on a fixed joining slice. The order-zero version of the damped scalar energy of [Future §3](../Material-Signal/Future.md) controls the $L^2$ velocity thereafter by a uniform decreasing exponential with no commutator requiring large higher norms. Its time integral bounds the error of the spatial mean from its limit. The comparison solution has the same uniform tail bound. In the late gauge use the common background reparametrization of conformal time for the comparison metric. On every fixed late interval the joining data and wave coefficients still converge in the respective norms by the gauge construction. Send the comparison time to infinity after taking the small-$`s`$ limit of the fixed-time error. For each individual $s$, higher-order convergence makes the limiting scalar spatially constant. Consequently the exact classical future reading has signed magnitude above $2.5\cdot10^{-12}\lambda$ for all sufficiently large $L$.

## 5. Read it on one worldline

On the common classical $(\bar g,T,X,D)$, the signal sector is exactly quadratic. Take a centered Gaussian solution of that linear system, and translate its mean by the classical solution with the selected sign. Its coherent mean includes the actual deformed metric and the actual reaction on the clocks. This is possible because the two signs have identical geometry and labels. The initial displacement is confined to the original source. With $g=L^2\bar g$, the quadratic action for the signal perturbation is $L^2$ times the normalized one. Equivalently the symplectic form scales by $L^2$. The centered field thus has the form $`\sqrt{\hbar}\,\xi_s/L`$ with $\xi_s$ canonically normalized to unit commutator on the barred geometry.

Choose one time interval $I$ from §4, of length $\Delta=1/8$ or $1/2$. For a normalized nonnegative smooth function $p_I$ supported inside $I$ observe

```math
 Y_I=\int p_I(\eta)a(\eta) B(\eta,y)\,d\eta.
```

Use $p_I$ given by the convolution of two unit-integral boxes each of width $w_I=3\Delta/8$ with any smooth nonnegative normalized bump of width $\Delta/8$, translated to the midpoint. The parameter and the weighting are functions of the local $D$ by §2. The duration in proper time grows in proportion to $L$. No simultaneous comparison between distant locations enters this observable. Its restriction to a timelike curve is a distribution paired with a smooth function, as in [Fewster's worldline treatment](https://arxiv.org/abs/gr-qc/9910060). A sign-sensitive calibration is assumed. The result concerns one choice of interval per preparation, with no assertion of negligible disturbance between sequential quantum measurements.

For sufficiently large $L$, the preceding mean bounds and the variance estimates below imply

| Window | Signed mean greater than | Standard deviation less than | Sufficient $L\lambda/\sqrt{\hbar}$ for error below $10^{-8}$ |
|---|---:|---:|---:|
| While writing | $2.5\cdot10^{-8}\lambda$ | $32\sqrt{\hbar}/L$ | $8\cdot10^9$ |
| After shutdown | $4.5\cdot10^{-12}\lambda$ | $10\sqrt{\hbar}/L$ | $1.4\cdot10^{13}$ |

Indeed each sufficient ratio gives over six standard deviations. The Gaussian tail is below $10^{-8}$. Since $L\lambda=L^{1/3}$, both bounds eventually apply for fixed $\hbar>0$. **The last column alone is insufficient** to certify a particular size. The nonlinear and convergence estimates also require an unknown lower threshold on $L$.

## 6. A vacuum preparation and a variance estimate without a frequency cutoff

For the two normalized fluctuations put $\gamma_s=\bar g/a^2$, $r_s=a\xi_s$ as a two-vector. Their equation is

```math
 -\Box_{\gamma_s}r_s=M_s r_s,\qquad
 M_s=-a^{-1}(\Box_{\gamma_s} a)I-ba^2 q_s
 \begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
```

On $[0,6]$ the metric tends smoothly to Minkowski and $`\|M_s\|\le0.021`$ for sufficiently small $s$ by §4. Although derivatives of $M_s$ can grow, the bound on its value is uniform. Use an auxiliary past through $\eta=-0.01$ to prepare the Cauchy data. Extend the classical solution slightly backward near launch, smoothly cutting $\gamma_s-m$ and $M_s$ to zero before $-0.01$, with $m$ the Minkowski metric. The forward estimates near launch apply on this short reversed interval as well. In particular $P_0$ vanishes on the receiver there. Outside it the product $C_sw$ is identically zero even if $P_0$ is negative. The cutoff preserves the bound $0.021$, by choosing a sufficiently short extension. The auxiliary waves are ordinary flat waves near the past endpoint.

In each field take independent torus vacuum modes with coordinate and momentum variances $1/(2k), k/2$ at that endpoint, $k=|2\pi n/16|$ for $n\ne0$ and replace $k$ by 1 for the zero mode. This defines a Hadamard preparation by propagation of the vacuum short-distance structure, see [Sahlmann and Verch](https://arxiv.org/abs/math-ph/0008029). It specifies the initial quantum correlations without assuming that anyone can produce them at zero cost.

**Spatial tests.** For the equation without $M_s$, a unit spatial $L^2$ impulse has velocity and gradient with combined $L^2$ norm at most $1.01$ throughout this interval. Indeed the energy with coefficients $\sqrt{-\gamma_s}(-\gamma_s^{00},\gamma_s^{ij})$ changes at rate at most $O(s^2)$ times itself by spatial integration by parts. Conversion of a source or test between volume and coordinate densities also tends uniformly to one. Choose $s$ small enough that the combined factors cost at most $1.01$. Displacement costs at most $1.01$ times elapsed time. The estimate applies backward too. Propagate an observation impulse backward to pair symplectically with the initial data. For a unit test the free variance is bounded by
$$
 (1.01)^2(8/3+6.01^2)/2<4.5^2
$$
since $1/k\le8/3$ on nonzero modes for the velocity term and for displacement measured by the gradient. Retain the zero displacement separately. Inserting $M_s$ by retarded iteration increases the standard-deviation bound by a factor at most $1/[1-0.021(1.01)(6.01)^2/2]$. Thus every equal-time $L^2$ vector test $z$ of $r_s$ has standard deviation below $`8\|z\|_2`$ for nonzero $z$.

**Worldline tests.** In the flat free limit the time average of each oscillator gains a Fourier factor bounded by $\min(1,(2/(w_I k))^2)$. Group nonzero modes by $j=\max|n_i|$, with at most $26j^2$ members, and bound even $3/k$ by $8/j$. The zero mode contributes at most $(1+6.01^2)/(2\cdot4096)$. Thus the free variance is at most

```math
 \frac{(1+6.01^2)/2+208\sum_{j\ge1}j\min\{1,(16/(3w_Ij))^4\}}{4096}.
```

The [rational bound](../../collection/Area-Detector/dilation.py) is below 661 for the first window and 42 for the second. For the potential correction use the free advanced solution for the worldline test. Its flat kernel at time $t$ is $p_I(t+|x-y|)/(4\pi|x-y|)$ with no image overlap since $6.01<8$. Its spatial $L^2$ norm is at most $1/\sqrt{4\pi w_I}$, strictly below 2 and 1 respectively. The correction to the standard deviation therefore costs at most $6.01\cdot0.021\cdot8$ times 2 or 1 for small $s$. These strict bounds, with slack for the convergence of the free part, give 32 and 10 in §5.

For clarity, the two free estimates used here pass to the nearby metrics **before** inserting the potential. One direct continuity proof uses the densitized free operator. Freeze its spatial matrix $A=\sqrt{-\gamma_s}\gamma_s^{ij}$ on the curve. Subtract a spatially cut off Coulomb kernel

```math
 \frac{p_I(t)}{4\pi\sqrt{\det A(t)}\,|A(t)^{-1/2}(x-y)|}
```

from the advanced solution. This removes the delta. The remaining source has a leading homogeneous term of degree $-2$ in the frozen radial coordinates and an $O(|x-y|^{-1})$ remainder by Taylor expansion, including the mixed time-space terms. Remove the degree $-2$ term by a second cutoff correction. For the nonconstant angular part invert the sphere Laplacian on zero-mean functions, with the sign of the source. For the constant part use $\Delta\log r=1/r^2$ in dimension three. There is no new flux delta at zero from these terms. Time derivatives and coefficient errors leave at worst $O((1+|\log r|)/r)$ in the source. This is continuous in $s$ down to zero in time-integrated spatial $L^2$ by dominated convergence. The two corrections are continuous in spatial $L^2$, supported in the time window and vanish on the initial slice. The residual free advanced solution converges in energy by the wave estimate, using smooth approximation of its forcing. This proves both convergence of the free initial pairing and uniform-in-time spatial $L^2$ convergence of the advanced kernel. It also gives the tested Duhamel identity by duality. A pointwise equal-time quantum field would not be justified by this reasoning.

## 7. How much gravitational source has been omitted?

First, exactly within this quantum calculation, subtract the expectation for the **centered state on the same classical development**. In the displaced state the change of every quadratic stress and force expectation is precisely the classical coherent contribution, including the forces on $T,X$. This follows by expanding the square, because the centered linear terms vanish. It holds with the same local subtraction in both states. The centered state used for comparison lives on the specified geometry. Solving a second spacetime for zero signal is a different operation.

Here is a finite-interval error estimate for the centered contribution and fluctuations. Average stress components in a physical orthonormal frame with fixed smooth compactly supported coordinate densities in $0<\eta<6$. Equivalently use normalized spacetime averages with co-scaling support. In the following bounds $\mathcal P$ means some polynomial in $1+\log L$, which may differ between terms. Use a fixed-length Hadamard subtraction for the two quadratic scalars, with no independent cosmological or Newton term counted as signal energy. For the local finite geometric terms take the usual dimension-four combinations of curvature, the squared-mass matrix and derivatives. This choice, including the treatment of lower-dimensional renormalizations, is an assumption. For context on scaling ambiguities see [Hollands and Wald](https://arxiv.org/abs/gr-qc/0103074).

```math
 \begin{aligned}
 |\langle T^{AB}\rangle_{\rm ren}-T^{AB}_{\rm coherent}|
   &\le \mathcal P\,\hbar L^{-4},\\
 \mathrm{sd}(T^{AB}_{\rm ren})
   &\le \mathcal P\,(\lambda\sqrt{\hbar}L^{-3}+\hbar L^{-4}).
 \end{aligned}
```

The same power bounds hold for the forces from the potential on the unscaled background scalars. Differentiating the gate with respect to the physical $T$ contributes additional powers of $1/s$. The classical background scale is $L^{-2}$ and the natural coherent stress scale $\lambda^2 L^{-2}=L^{-10/3}$. Both omitted terms vanish even relative to the latter scale. This is an absolute estimate compared with a characteristic scale. It gives no fractional bound relative to an identically zero component.

**Argument for the polynomial factors.** In normalized coordinates, derivatives of every fixed order of the potential have at most polynomial growth in $1/s$, and the principal metric is uniformly smooth and close to flat. The following details explain why propagation of the normalized fluctuation state does not turn these powers into an uncontrolled exponential.

1. For the flat incoming positive frequency modes of frequency $k$ use the geometric optics expansion of the normalized wave equation on this finite strip. The phase with initial plane wave direction $\omega$ solves the null eikonal equation. Characteristic flow on the cover is a smooth perturbation of straight flow for the fixed duration, so its projection from initial positions at fixed direction has Jacobian uniformly close to the identity. There are no caustics of this congruence. The phase is the linear spatial phase plus a periodic correction and has time derivative bounded away from zero with the incoming sign. Substituting $k^{-1/2}e^{ik\phi}\sum_{j=0}^N k^{-j}a_j$ into the equation gives at each order the transport operator $2\nabla\phi\cdot\nabla+\Box\phi$ on the next coefficient with the wave operator including the potential on the preceding one as forcing, up to a factor of $i$. The initial terms match the plane wave since the past is flat. Transport coefficients are uniformly smooth. All amplitude derivatives of fixed order cost only polynomial factors by induction. After $N$ steps the residual is of order $k^{-N-1/2}$ before differentiation. The triangular wave estimate of §2 applied to the error gives any prescribed inverse power in any fixed differentiability norm by taking $N$ sufficiently large. The single zero mode obeys the same polynomial bounds directly.
2. For fluctuations of a spacetime-smeared Wick square, the vacuum creation pair has phases of the **same** temporal sign. Integrating by parts in time gains arbitrarily many powers of $(1+k+k')^{-1}$ with polynomial constants. For an expansion remainder paired with a leading term, choose enough inverse powers of the remainder frequency and integrate against the other frequency. This gives a square-summable matrix in the two three-dimensional mode indices. A single mode paired with the classical mean is bounded by the same argument. This proves polynomial bounds on the two fluctuation coefficients. Only the centered creation terms act on the incoming vacuum after subtracting the expectation.
3. For the local expectation one can estimate a time split at a fixed spatial point, after applying the required derivatives at both entries. Use a smooth cutoff in the separation equal to one near zero, supported within a common normal neighborhood. For the two-point function the temporal Fourier tail **opposite** the incoming first-argument phase decays faster than any fixed power with polynomial constants. This is the same nonstationary phase estimate as in step 2 with frequency $k+|\omega_{\rm split}|$. For the finite Hadamard parametrix the corresponding estimate follows by restricting its inverse-distance and logarithmic boundary values to the timelike split. They are smooth multiples of powers of $(\tau-i0)^{-1}$ and $\log[-(\tau-i0)^2]$ and their derivatives in the positive-frequency convention. The smooth factors have polynomial bounds by the finite transport recursion. Local cutoff gives rapid decay on the opposite side by convolution, or by differentiating the logarithm. For the **other** Fourier tail interchange the entries, keeping the same split variable. Their antisymmetric difference is the causal propagator minus its local singular expansion. It is bounded in any fixed finite $C^j$ norm on the split with polynomial constants when enough terms are retained. Indeed the retarded and advanced local expansions use the same transport coefficients. The remaining forcing is a sufficiently high power of squared geodesic distance times a smooth transport coefficient inside the cone, extended by zero. Taking the truncation high enough makes this forcing $C^{j+4}$ with polynomial bounds. The local wave energy estimate on a smaller causal diamond gives the claimed remainder bound, also for finitely many source-point derivatives by differentiating the forcing. This controls both Fourier tails of the subtracted kernel by integrable bounds with polynomial constants. Fourier inversion at zero gives the normalized coincidence estimate. This argument only uses a short timelike split for each local expectation, not pointwise stress variance.

Finally a normalized fluctuation field carries $\sqrt\hbar/L$, an orthonormal derivative adds $1/L$, and the physical squared mass carries $L^{-2}$. The homothety in the local logarithmic subtraction adds at most another factor of $\log L$ since squared geodesic distances scale by $L^2$. This proves the displayed estimates in the stated prescription.

**Limit of the result.** These are source residuals on an existing family of exact classical solutions. A small residual does not prove existence or stability for the full renormalized backreaction equation. Quantum fluctuations in the clocks, metric and support are omitted. A sequence of longer and larger preparations also cannot certify arbitrarily reliable reading in one fixed finite laboratory. The comparison shows precisely how a cost can migrate from the signal to the resources used to observe it.

## 8. What has to grow if the error is to vanish?

The power $2/3$ is an illustrative choice. Keep the same theory, clock and centered Gaussian preparation with any $\lambda(L)>0$ tending to zero faster than every inverse power of $\log L$. This condition ensures that all the smallness estimates in §§2–6 continue to hold. The stress estimates in §7 retain their two terms with the actual $\lambda$. Define

```math
 \Theta=\frac{E_A L}{\hbar}
       =\frac{\lambda^2 L^2\|f\|_2^2}{2\hbar}.
```

Here $L$ is the physical length per initial coordinate unit in the chosen system of units. Proper duration of either worldline measurement is also comparable to $L$.

In this family, **arbitrarily reliable reading is possible if and only if $\Theta\to\infty$**. The necessity holds even if an observer is granted the entire quantum signal and receiver fields in a single preparation. Sufficiency uses only one worldline.

For necessity, the two initial pure Gaussian displacements have opposite canonical momentum shifts $\pm L^2\lambda f$ for $A$ because the initial physical volume factor is $L^3$ and $nA=\pm\lambda f/L$. Their squared overlap is the squared modulus of the centered Gaussian characteristic function,
$$
 q=\exp\left[-4L^4\lambda^2\mathrm{Var}(A(f))/\hbar^2\right]
 \ge \exp[-512\Theta] ,
$$
by the spatial-test bound of §6 at launch. The background carries no independent sign. For equal priors the minimum error is $(1-\sqrt{1-q})/2\ge q/4$. Indeed the difference of the pure-state projectors has trace zero and eigenvalues $\pm\sqrt{1-q}$ on their span. Choosing the positive eigenspace maximizes the excess success probability, the usual [binary quantum discrimination bound](https://arxiv.org/abs/quant-ph/0010114). Any common evolution and later decision induces a measurement on these same inputs. The lower bound applies also to any common ancilla independent of the sign. Conversely §5 and the Gaussian tail bound, using $`\|f\|_2^2<4.2`$, give for sufficiently large $L$

```math
 \tfrac14 e^{-512\Theta}\ \le\ P_{\rm error}^{\rm optimal}
 \ \le\ P_{\rm error}^{\rm worldline}
 \ \le\ \begin{cases}
 e^{-10^{-19}\Theta} & \text{while writing},\\
 e^{-4\cdot10^{-26}\Theta} & \text{after shutdown}.
 \end{cases}
```

The constants are loose. The implication for the exponent is two-sided. When $\Theta\to0$ even optimal success tends to one half by the square-root formula.

For power laws $\lambda=L^{-\alpha}$ with $\alpha>0$ the range giving both vanishing coherent launch energy and vanishing error is exactly $1/2<\alpha<1$. A bounded product of energy and duration prevents vanishing error in this family. The result concerns this specified vacuum preparation, waveform and resource accounting. It is not a universal energy bound for cognition or a complete accounting of reading and erasing a memory.

**Simpler finite-time variant.** Set $F=0$ and keep the rest of the launch prescription. In §2 replace $P$ by $s\theta$ and solve for $\theta$. Its forcing is proportional to $\lambda^2 s^{-4}\partial_\theta C_s(s\theta)$, and $C_s(s\theta)$ extends smoothly to $s=0$ with limit $e^{-\theta}$. Ordinary fixed-time smooth dependence now suffices. The while-writing row and both directions of the criterion follow without any moving edge or long-time argument. This version leaves a small interaction active and supplies no claim of an exactly switched-off record.
