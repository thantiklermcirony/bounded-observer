[All studies](../../ORDER.md) · [Original source](../../collection/Return-Law/Handed.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Does a handed interaction bypass the return limit?

[Chapter guide](README.md) · [Earlier transfer theorem](../Area-Detector/Transfer.md) · [Checks](../../collection/Return-Law/handed.py) · [Results](../../collection/Return-Law/handed.txt)

**Yes or no according to what carries the clock.** If both the ordinary kinetic coefficients and a handed derivative coupling are functions of the geometrical area itself, the sharp two-field cost for returning all coefficients is unchanged. The handed term adds a second hyperbolic plane. The two planes compete for exactly the same speed budget. If only the frozen local equations must return, a constant offset of the handed coupling is invisible in the classical setting below and the cost falls.

A more substantial change occurs if the changing response is driven by a **physical scalar clock**. We give an Einstein–Maxwell example with positive energy. Along an exact clock background the fields can make the same closed circuit while the orbit area grows only twofold. For smooth finite pulses in the coupled nonlinear equations, a local signed electromagnetic reading at the recovered calibration is within 0.0052 of the target unit vector. The clock and its coupling pay a quantitative cost. The result rules out treating the previous area ratio as universal for passive positive-energy matter. It is a classical model with a specified interaction law. It makes no prediction that this interaction exists in nature.

## 1. A derivative term sensitive to direction

Use the geometry and gravity normalization $K$ in [Room](../Area-Detector/Room.md) on an **oriented** base patch or a circle before repeated arrivals. We do not use the orientation-reversing glide with two even scalars. Let $t=R$ increase from $t_0$ to $t_0T$, where $R$ is the area density of two marked symmetry orbits. Use $s=\log(t/t_0)$, $S=\log T$, a dot for $d/ds$, $u=\phi_t$, $v=\phi_x$. For two real fields take the matter density in the area gauge to be

```math
 {\cal L}=\tfrac12(u^T M u-v^T M v)+u^T B v,\qquad
 M=M^T>0,\quad M(t_0)=I,\quad B=\beta J,\quad
 J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
```

The first term is the conformally invariant base kinetic density. The last term is the two-form $`\tfrac12 B_{ij}\,d\phi^i\wedge d\phi^j`$ with orientation $dt\wedge dx$. For now $M,B$ depend on $R$. The conjugate momentum is $Mu+Bv$ and the Hamiltonian density is $(u^TMu+v^TMv)/2$. This additional term leaves the base stress and trace unchanged. It does contribute to the **transverse** pressure when the area varies in the action.

With primes denoting $R$ derivatives, the transverse pressures obey
$$
 p_y=p_z=\tfrac12(u+v)^T(M'-B')(u-v)
$$
up to the common positive scale of [Transfer §1](../Area-Detector/Transfer.md). The base rest density is $`\|u+v\|_M\|u-v\|_M/(2R)`$. The dominant energy condition for all gradients, including null limits, is therefore exactly

```math
 \boxed{\|M^{-1/2}(\dot M-\dot B)M^{-1/2}\|_{\rm op}\le1.} \tag{1}
```

The plus sign gives the transpose and the same bound. Dropping the pressure contribution from the handed term would falsely allow arbitrarily fast turning.

The wave equation and direct front matrices for directions $\epsilon=\pm1$ are
$$
 M(\phi_{tt}-\phi_{xx})+M' u+B'v=0,\qquad
 \dot U_\epsilon=-\tfrac12 M^{-1}(\dot M-\epsilon\dot B)U_\epsilon,\qquad
 U_\epsilon(0)=I .
$$
For example at a right-moving step the singular derivatives obey $v=-u$. Matching the delta coefficient gives the displayed transport. The identity $U_\epsilon^T M U_\epsilon=I$ follows by differentiation. Thus for orthonormal initial input $a$ and output $b$ the normalized front magnitude is $|a^TU_\epsilon^Tb|/|U_\epsilon^Tb|$. The vector $U_\epsilon^Tb$ has logarithmic-time derivative $-\tfrac12 U_\epsilon^T(\dot M+\epsilon\dot B)U_\epsilon$ times itself. Its direction has speed at most $1/2$ by (1). **Without a return requirement**, complete alignment needs $S\ge\pi$ and is attained by $M=I$, $\beta=s$, $U_\epsilon=Q(\epsilon s/2)$, where $Q$ denotes planar rotation. The angular bound remains valid for any finite number of fields with antisymmetric $B$.

This part assumes the stress obtained by varying the two orbit lengths in the reduced area law. One formal realization on a marked sector uses angular labels $Y^1=y,Y^2=z$ and $R=(\det[\partial Y^i\cdot\partial Y^j])^{-1/2}$. Use a kinetic weight $M/R$ in the four-dimensional scalar density and wedge the added two-form with $dY^1\wedge dY^2$. On this sector the label equations are transverse divergences of orbit-independent functions. This statement supplies no stability off that sector, as the [winding counterexample](../Area-Detector/Lift.md) warns. Section 4 uses independent dynamical matter and a different stress law.

## 2. Two hyperbolic planes and one clock budget

Write $M=mG$ with $m=\sqrt{\det M}$, $\det G=1$. Put
$$
 p^2=\tfrac12\mathrm{tr}[(G^{-1}\dot G)^2],
 \qquad q^2=\frac{\dot m^2+\dot\beta^2}{m^2}.
$$
The matrix of (1) is the sum of a scalar $(\dot m/m)I$, a traceless symmetric matrix with eigenvalues $\pm p$, and a skew matrix $-(\dot\beta/m)J$. This follows from $A^TJA=(\det A)J$. The squared Frobenius norm is $2(p^2+q^2)$ and the determinant is $q^2-p^2$. The two singular values are $p+q$ and $|p-q|$, so
$$
 \boxed{p+q\le1.} \tag{2}
$$
The first speed belongs to the determinant-one hyperbolic plane of [Transfer §3](../Area-Detector/Transfer.md). The second is the upper half-plane with horizontal coordinate $\beta$, vertical coordinate $m>0$ and line element $(d\beta^2+dm^2)/m^2$. Both have curvature $-1$. The determinant is now an active resource. The two speeds add because the largest singular value controls the energy condition.

Write $G=Q(\varphi/2)\mathrm{diag}(e^r,e^{-r})Q(-\varphi/2)$. In the positive orthonormal frame $M^{1/2}U_\epsilon$ is a rotation with angle increment
$$
 d\theta_\epsilon=\tfrac12(1-\cosh r)d\varphi
                   +\frac{\epsilon}{2m}d\beta .
$$
Indeed the symmetric part of the frame derivative cancels the $\dot M$ term. The remaining frame contribution is the skew part of $(dG^{1/2})G^{-1/2}$, as in chapter 24. The skew coupling contributes $M^{-1/2}J M^{-1/2}=J/m$. When **both** $M,B$ return, the net signed angles are

```math
 \theta_\pm=(-{\cal A}_G\pm{\cal A}_H)/2\pmod{2\pi},
 \qquad {\cal A}_H=\oint d\beta/m .
```

Here $\mathcal A_G$ has orientation $`\sinh r\,dr\wedge d\varphi`$ and $\mathcal A_H$ has orientation $d\beta\wedge dm/m^2$. Both count signed area with multiplicity. The area in the second plane reverses its contribution with the direction of propagation. Thus two directions can separate geometric effects that are indistinguishable in a single signed front measurement.

Define $f(a)=\sqrt{4\pi a+a^2}$ for $a\ge0$. The sharp minimal log budget for **prescribed signed rotations** is
$$
 \boxed{ S_{\min}=\min_{\tilde\theta_\pm=\theta_\pm\bmod 2\pi}
 \big[f(|\tilde\theta_++\tilde\theta_-|)
       +f(|\tilde\theta_+-\tilde\theta_-|)\big] .} \tag{3}
$$
The minimization ranges over independent real lifts of the angles. Necessity follows from (2) and the signed hyperbolic isoperimetric bound in [Transfer §3](../Area-Detector/Transfer.md), using [Osserman's survey](https://www.math.stonybrook.edu/~bishop/classes/math638.F20/Osserman-Isoperimetric.pdf#page=42). For sufficiency draw a disk boundary through the base point in each plane, with the required area and orientation. Traverse them concurrently at constant speeds proportional to their lengths. The two speeds add to one and their angles add as required. A loop of zero area may be constant. The minimum concerns endpoint values. Imposing smooth rest outside the interval gives the same infimum by reparametrization with short ramps.

For complete alignment in just one direction, the sum of absolute areas is at least $\pi$. By subadditivity of $f$, $S\ge f(\pi)=\pi\sqrt5$. This is sharp using either plane alone. More generally the largest magnitude at fixed $S$ is still $`\sin(\min\{\pi/2,(\sqrt{4\pi^2+S^2}-2\pi)/2\})`$. Requiring the opposite direction to be unchanged instead costs **$3\pi$** since both absolute areas must then reach at least $\pi/2$. A signed output can distinguish a pair of equal quarter turns from a pair of opposite quarter turns. Measurement of just the absolute cross amplitude cannot.

## 3. What counts as returning the material?

For real single-valued fields with periodic spatial data, a constant shift in $\beta$ changes the spatial integral of the Lagrangian by a time boundary term because

```math
 \int u^T Jv\,dx = \tfrac12\partial_t\int \phi^T J\phi_x\,dx .
```

It shifts canonical momenta while leaving frozen local classical field equations and stress unchanged. This is not an assertion of equivalence in sectors with boundaries, nontrivial flux, compact field winding or a quantum topological angle. If the protocol tests only the recovered kinetic response $M$ and allows such an offset, the path in the second plane can be open. Its integrated turn is now $\Omega/2$ with $\Omega=\int d\beta/m$. The minimal second-plane length for fixed $\Omega$ is $|\Omega|$, attained by $m=1$ and monotone $\beta$. Thus in (3) **only the second $f$ is replaced by the identity function**. We compare the actual endpoint rotations in a fixed pair of field axes.

| Desired endpoint rotations | Return $M,B$ | Return $M$ with constant offset allowed |
|---|---:|---:|
| $(\pi/2,\pi/2)$ | $\pi\sqrt5$ | $\pi\sqrt5$ |
| $(\pi/2,-\pi/2)$ | $\pi\sqrt5$ | $\pi$ |
| $(\pi/2,0)$ | $3\pi$ | $2\pi$ |

The entries are log budgets. The minima follow by checking the absolute sum and difference of the lifts, which can only shift by multiples of $2\pi$ of matching parity. In particular an observation consistent with $S=2\pi$ need not signal a flat response geometry. The calibration convention and the direction comparison both matter.

## 4. Replacing the area law by a dynamical scalar changes the bound

We now keep the two transverse directions isotropic in a **four-dimensional Einstein theory**. Use the marked oriented torus and the light cone of the ordinary Einstein metric, with signature $(-,+,+,+)$. Set the transverse coordinate volume to unity, choose $K,k>0$, and write $F_i=dA_i$ for two Maxwell fields. Introduce a real scalar $\chi$ with smooth prescribed functions $m(\chi)>0,\beta(\chi)$. Use the action

```math
 \begin{aligned}
 I={}&\int\sqrt{-g}\left[K{\cal R}-\frac{k}{2}|d\chi|^2
        -\frac{m(\chi)}4\sum_{i=1}^2 F_{i,\mu\nu} F_i^{\mu\nu}\right]d^4x
       +\frac12\sum_{i=1}^2\int\beta(\chi) F_i\wedge F_i .
 \end{aligned}
```

Axion-induced polarization rotation and a varying electromagnetic kinetic coefficient have established precedents, for example [Ni](https://arxiv.org/abs/1410.0126). Here both couplings follow one chosen clock field. The added four-form is metric independent **at fixed $\chi$**. Stress comes from a positive canonical scalar and positive multiples of Maxwell stresses. The former has future-causal energy flux by the sum of squares, and for each Maxwell field $|\mathbf E\times\mathbf B|\le(|\mathbf E|^2+|\mathbf B|^2)/2$ in every orthonormal frame. Thus the total dominant energy condition holds regardless of the slopes of $m,\beta$. In particular no inequality like (1) for these slopes follows. Locally the Maxwell equations retain their light characteristics since the topological term contributes only first derivatives of the potentials by the Bianchi identity, and $m>0$. No background pseudoscalar gradient or source is externally switched.

Take
$$
 g=e^{2\sigma}(-dt^2+dx^2)+t(dy^2+dz^2),\quad
 A_1=(\phi^1dy+\phi^2dz)/\sqrt2,\qquad
 A_2=(-\phi^2dy+\phi^1dz)/\sqrt2 .
$$
Both $\chi,\phi$ depend only on $t,x$. The two electromagnetic contributions have equal summed transverse pressures and vanishing summed transverse shear by the quarter-turn pairing. The mixed base–orbit stresses vanish. The Maxwell equations for each orbit potential reduce to the same two-component system up to this rotation, while the base-potential equations are transverse divergences and vanish. The base trace remains zero, permitting the area gauge used above. With orientation $dt\wedge dx\wedge dy\wedge dz$, each $F_i\wedge F_i$ has coefficient $u^T Jv$. The Maxwell term loses its factor of $t$ because one inverse orbit metric appears. The reduced matter density is

```math
 {\cal L}_{\rm red} = \tfrac{k t}2(\chi_t^2-\chi_x^2)
       +\tfrac m2(|u|^2-|v|^2)+\beta u^T Jv .
```

An observer can use the components of $F_i$ contracted with the marked axes, with null vectors fixed by the area frame and local calibration. This needs a known polarization frame. No absolute electromagnetic potential is read. The coordinate normalization of $u,v$ can use the area covector and its base Hodge dual, or cancel out of a ratio of the two components. Only the reduced sector and marked clocks are used below.

At vanishing electromagnetic field take $\bar\chi=\chi_0+a\log(t/t_0)$, with $a>0$. The scalar equation $`(t\bar\chi_t)_t=0`$ holds exactly. The gravitational constraint is
$$
 \sigma_t=E/(2K)-1/(4t),\qquad \sigma_x=P/(2K),
$$
where
$$
 E=\tfrac{kt}2(\chi_t^2+\chi_x^2)+\tfrac m2(|u|^2+|v|^2),\qquad
 P=kt\chi_t\chi_x+m u\cdot v .
$$
The homogeneous scalar's excess change in the log lapse over the vacuum value is
$$
 C_\chi=\bar\sigma(t_0 T)-\bar\sigma(t_0)+\tfrac14 S
       = k a^2 S/(4K).
$$
At first order in the Maxwell wave the reaction on $\chi$ and the metric vanishes. The two directional rotations are $\pm\int d\beta/(2m)$ in the orthonormal polarization frame. Thus any fully returned $m,\beta$ giving a quarter turn still requires hyperbolic length at least $\pi\sqrt5$. If
$$
 \Lambda=\sup_{\bar\chi}\frac{\sqrt{m_\chi^2+\beta_\chi^2}}{m},
$$
the available length is at most $\Lambda a S$. Eliminating $a$ gives a sharp **cost trade** for this clock background,
$$
 \boxed{ C_\chi S\ \ge\ \frac{5k\pi^2}{4K\Lambda^2}. } \tag{4}
$$
This time the right side depends on the microscopic coupling per unit of clock field. The combination $k/\Lambda^2$ is invariant under constant changes of clock-field units. A bound on $S$ alone would discard a physical resource.

### An explicit saturating law

Put $t_0=1$, $\chi_0=0$, $a=k=1$, $S=\log 2$, $`r_*=1/\sqrt5`$, $`y_*=(1+r_*)/(1-r_*)`$, $\varphi=2\pi\chi/\log2$. Prescribe the couplings once and for all by

```math
 \beta+i m=i y_*\frac{1-r_* e^{i\varphi}}{1+r_* e^{i\varphi}} .
```

This is a circle through $\beta=0,m=1$, with $`1\le m\le y_*^2`$. Its speed in the upper half-plane per unit $\varphi$ is $`2r_* /(1-r_*^2)=\sqrt5/2`$. Its Euclidean centre is $`(0,y_*(1+r_*^2)/(1-r_*^2))`$ and radius is $`2y_* r_* /(1-r_*^2)`$. For a circle centred at height $c$ of radius $`d<c`$, $\oint d\beta/m=2\pi(c/\sqrt{c^2-d^2}-1)$ in the positive orientation. This follows by using $\beta=d\sin\vartheta$, $m=c-d\cos\vartheta$ and integrating $1/(c-d\cos\vartheta)$ by the tangent half-angle substitution. Our path gives $\oint d\beta/m=\pi$, hence opposite quarter turns, with $\Lambda=\pi\sqrt5/\log2<10.14$. The electromagnetic coefficients return. The scalar reading itself advances by $\log2$.

This is an alternative class of matter laws to §1. Substituting $\chi=\log t$ in the matter density **before** varying the metric would incorrectly give the pressure of §1. A wave changes $\chi$ at quadratic order, so it also takes more than the linearized argument to justify a finite pulse.

## 5. A finite classical pulse with the scalar and gravity responding

Retain the saturating law and set $t_{\max}=2.001$. Define
$$
 \begin{gathered}
 D_\pm=\partial_t\pm\partial_x,\quad
 d_\pm=\chi_t\mp\chi_x,\qquad z_\pm=\sqrt m(u\mp v),\qquad
 C_\pm=(m_\chi I\pm\beta_\chi J)/m .
 \end{gathered}
$$
The quantities $z_\pm$ are calibrated right and left combinations of electric and magnetic components. The full equations, retaining all feedback, are

```math
 \begin{aligned}
 D_\pm z_\pm&=\pm\frac{\beta_\chi}{2m}d_\mp Jz_\pm-\frac{d_\pm}{2}C_\pm z_\mp,\\
 D_\pm d_\pm&=-\frac{d_++d_-}{2t}+\frac{z_+^T C_+ z_-}{2kt}.
 \end{aligned} \tag{5}
```

For verification the electromagnetic wave equation has additional terms $m_\chi(\chi_t u-\chi_x v)+\beta_\chi J(\chi_t v-\chi_x u)$ on the left of $m(u_t-v_x)$. The scalar is driven by $m_\chi(|u|^2-|v|^2)/2+\beta_\chi u^T Jv$. These give (5), including the cancellation of the symmetric part when differentiating $\sqrt m$. In particular the scalar is driven by a product of waves of opposite directions.

The two null energy combinations obey
$$
 E_\pm=E\mp P=\tfrac{kt}2 d_\pm^2+\tfrac12|z_\pm|^2,\qquad
 D_\pm E_\pm=-\tfrac k2 d_+d_- .
$$
Taking their difference verifies $P_t=E_x$. The absolute source is at most $\max(E_+,E_-)/t$, so the spatial supremum of both energies is bounded by $t$ times its value at $t=1$. This also ensures smooth evolution over every fixed finite interval for smooth data in this example. Indeed (5) with $\chi_t=(d_++d_-)/2$ is a semilinear characteristic system with smooth coefficients on bounded ranges. Integrating on characteristics gives local existence by contraction, the energy bound controls the first derivatives, and successive spatial derivatives obey linear estimates with controlled lower-order forcing. The gradient identities propagate by (5) and the field definition at launch. The integrated metric constraints recover $\sigma$ from the smooth stress. The remaining area equation follows from the diffeomorphism identity since the area gradient never vanishes. These are arguments in the exact symmetric sector.

### A smooth preparation

Use a circle of length 12 with a marked origin or an equivalent large cover. At $t=1$ set $\chi=0,\chi_t=1$. Put a right-moving pulse on $[-w,0]$ with $w=10^{-4}$,
$$
 z_+=e_1 f(-x/w),\quad z_-=0,\qquad e_1=(1,0)^T .
$$
Take $f$ smooth, supported inside $(0,1)$, bounded in magnitude by one, equal to one on a nonempty subinterval and of integral zero. For example subtract the translate by $1/2$ of a positive smooth plateau supported inside $(0,1/2)$ from the original plateau. Place a reflected left-moving copy at $x=6$. Set the other electromagnetic data to zero. Zero integrals allow periodic orbit potentials with these derivatives. The two pulses cancel the integrated momentum, hence the Einstein constraints admit a periodic $\sigma$. With $P_t=E_x$ this remains true. The two pulses cannot meet over the interval considered. Each adds at most $w/4$ to the integrated initial area-time energy. There is no uniform bound here on high derivatives as $w$ shrinks.

Initially $\sup E_\pm=1$. Consequently,

```math
 |d_\pm|\le\sqrt2<d_*=1.415,\qquad |z_\pm|\le\sqrt{2t_{\max}}<Z_*=2.001 .
```

Follow the right pulse in the strip $0\le t-1-x\le w$. A backward left characteristic exits across the leading edge or meets the initial data in at most $w/2$ time. There it has $z_-=0,d_-=1/t,\chi=\log t$. This uses the domain of dependence of (5). The nonuniform initial conformal factor has no effect on these area-coordinate equations.

### Bounds through the recovered calibration

On the whole strip, $`\|C_\pm\|=\Lambda<10.14`$. The first term of each electromagnetic equation is skew and preserves norm. Integrating the left equation over its short segment gives

```math
 |z_-|\le w d_* \Lambda Z_*/4<0.00072.
```

Along this same segment, $D_-\chi=d_+$. Hence

```math
 |\chi-\log t|\le w(d_*+1)/2<0.000121 .
```

Use the scalar equation for $d_-$ and subtract the homogeneous solution. Its error is at most $`(w/2)(d_*+1+\Lambda Z_*^2/2)<0.0012`$. In the $d_+$ equation keep the damping term $-(d_+-1/t)/(2t)$ on the left. Its error is at most

```math
 (t_{\max}-1)(0.0012+\Lambda Z_*\,0.00072)/2<0.008 .
```

Both $d_\pm$ remain positive, so the local clock gradient stays timelike. On each right characteristic the unique event with $\chi=\log2$ lies strictly between $t=1.999$ and $t=2.001$ by the offset bound. These events form a spacelike reading surface piece inside the strip.

Since $D_+\chi=d_-$, the integrated rotation in the first term of the $z_+$ equation is **exactly** $\int_0^{\log2}\beta_\chi d\chi/(2m)=\pi/2$ at the specified scalar reading, even though the scalar is disturbed. Variation of constants in that rotating frame gives

```math
 \boxed{
 |z_+(\chi=\log2)-Q(\pi/2)z_+(1)|
 \ \le\ (t_{\max}-1)d_* \Lambda\,0.00072/2 <0.0052 .
 }
```

The two values in the difference lie on the same right characteristic. For every ray initially on the positive plateau the second component exceeds 0.9948. A nonnegative normalized average over that part of the reading surface preserves the bound. Reversing the launch reverses this reading and leaves $\chi$ and $\sigma$ unchanged. The result is a field amplitude with a fixed incident normalization. It does not give a quantum error probability or implement an instantaneous comparison across the region.

One can also check the gravitational cost during the pulse. Along the same right ray,
$$
 D_+(\sigma+\tfrac14\log t)=E_-/(2K).
$$
Subtract the homogeneous derivative $1/(4Kt)$. The absolute change in the integrated difference from the launching point is bounded by

```math
 \frac{(t_{\max}-1)[(2+t_{\max}\,0.0012)0.0012+0.00072^2]}{4K}
 <0.00061/K .
```

This is a difference of log factors along the ray. It does not require a choice of absolute initial lapse. The positive energy and the constraints have been kept in the solution all the way to the observation.

## 6. What the example rules out

Changing only the **direction dependence** inside the geometrical response law leaves the full return threshold unchanged. Changing **which physical degree of freedom sets the coefficients** removes the universal expansion threshold while preserving causal waves and positive matter energy. At fixed scalar sensitivity the required length reappears as the energy–time constraint (4). The covariant scalar theory introduces an independent field, a deliberately selected coupling circle, and a prepared timelike gradient. Only the electromagnetic coefficients return. Neither the material clock nor the complete spacetime returns to its initial state.

The numerical [checks](../../collection/Return-Law/handed.py) integrate the two directional transport equations directly, including a case with both areas nonzero, and enclose the finite-pulse error margins in rationals. The finite-pulse proof uses the characteristic inequalities for the continuum. The script does not simulate a quantum clock or infer the existence of a physical medium with these couplings.

## 7. Fixed receiver location and fixed theory

**An interval can be picked before launching.** Choose the positive plateau of $f$ to include $[1/8,3/8]$. The first clock-offset estimate in §5 is too coarse to guarantee that a preselected small region catches that plateau. Reinsert the improved bound on $d_+$ into $D_-\chi=d_+$ along the short left characteristic. This yields

```math
 |\chi-\log t|<(w/2)\,0.008=4\cdot10^{-7}
```

in the strip. Put a receiver at any fixed position
$$
 1-5w/16\le x\le 1-3w/16 .
$$
Both times $2\pm 10^{-6}$ are inside the strip there and their background readings bracket $\log2$ by more than $4\cdot10^{-7}$. The scalar increases strictly, so the crossing between these times is unique on this part of the worldline. Its ray label $(t-1-x)/w$ lies between $3/16-0.01$ and $5/16+0.01$, strictly inside the positive plateau. This preselected interval therefore gives the promised sign at its local clock reading without first locating the crest. The scalar is homogeneous just ahead of the strip by finite speed, so no earlier false crossing occurs there.

**Can a fixed action make the area cost arbitrarily small?** Keep the couplings of §4, $t_0=k=1$ and the two-pulse shape. For each desired $`1<T\le2`$ set the initial clock velocity to $a=\log2/\log T$ and change no constant of the theory. The homogeneous clock reaches the same electromagnetic calibration at $T$. In the smooth pulse proof, take $t_{\max}=2.001$ as before and replace $`d_*,Z_*`$ by upper bounds on $\sqrt{a^2+1}$ and $\sqrt{(a^2+1)t_{\max}}$, respectively. For each fixed $a$, the strip estimates give
$$
 |z_-|=O_a(w),\quad |d_\pm-a/t|=O_a(w),\quad
 |\chi-a\log t|=O_a(w^2).
$$
Indeed the same skew estimate gives the first bound, the short left integration followed by the damped right integration gives the second, and repeating the short left integration gives the third. These arguments require no bound uniform in $a$. For sufficiently small $w$ the field clocks are timelike on the strip. A fixed receiver at $x=T-1-w/4$ has a reset within $O_a(w^2)$ of $T$ by the bracket argument. Its calibrated output tends to $e_2$ for incident $e_1$. The log cost along its ray tends to $k(\log 2)^2/(4K\log T)$ by the metric estimate of §5 with background derivative $ka^2/(4Kt)$. Consequently the area factor can approach one along a suitable sequence of initial conditions and shrinking pulses. The clock cost diverges. This construction offers no fixed-bandwidth, fixed-energy or fixed-precision route to free transfer.
