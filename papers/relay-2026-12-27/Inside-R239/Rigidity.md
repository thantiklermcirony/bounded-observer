# The geometry required to carry two arbitrary signals unchanged

**Daniel John Murray · The Bounded Observer · R239 · Analytical manuscript for review**

[Overview](README.md) · [Physical receiver](Receiver.md) · [Flat alternatives](Limits.md) · [Symbolic checks](geometry.py) · [Formal scope](Checks.md)

## 1 · A reverse question

Give two senders freedom to change their messages. Can both messages, including their detailed waveforms, propagate through the same expanding geometry with no reshaping, even as they pass through one another? Require one fixed local encoding that works everywhere. Allow a clock-dependent encoding, extra field dimensions, cross terms, a curved space of field values and gravity sourced by the messages.

For the following class of scalar theories the question has an exact answer. **The three directions used by the clock and the two messages form a locally hyperbolic space.** Even one independent direction of transmission rules out a flat ambient field metric in this class. Yet measurements along a single receiving line have a flat imitation. The difference can be located in a second spatial derivative.

The requirement about *all* signals carries most of the physical content. A listener who needs only a yes or no, an encoder allowed to reshape the input in advance, or a listener who corrects distortion from a history, is asking a different question.

## 2 · What the theorem assumes

Use Einstein units $8\pi G=c=1$ and signature $+---$. In an expanding patch let

$$
 ds^2=e^{2\sigma(t,z)}(dt^2-dz^2)-t(dx^2+dw^2),\qquad t>0 .
$$

The two transverse coordinates have unit periods. The area of that symmetry orbit gives a physical time coordinate. The choice of symmetry, transverse shape and expanding branch is a restriction. Use a line or a sufficiently large circle in $z$. A circle requires the integrated momentum constraint in section 5. Local coefficient tests do not require a compact universe.

Take a smooth positive target metric and the two-derivative scalar action $`\frac12\int\sqrt{-g}\,h(d\Phi,d\Phi)`$ with the spacetime indices contracted by $g^{-1}$. No potential, dispersion correction or other source in the scalar equation is allowed. A receiver whose scalar source vanishes on solutions is included below. The scalar equation for transversely invariant fields is

$$
 \nabla_t\Phi_t-\nabla_z\Phi_z+t^{-1}\Phi_t=0 .
$$

Indeed the two longitudinal coefficients in the divergence are $t,-t$, independently of $\sigma$. The target metric is the rule for computing kinetic energy in the space of field values. The spacetime metric governs intervals between events.

Let $y=\log t$ in fixed area units, $u=t-z$, $v=t+z$. Require a single smooth immersion $F$ so that

$$
 \Phi(t,z)=F\big(y,p(u),q(v)\big)
$$

solves the equation for **every** smooth local choice of $p,q$. Their values and slopes can be varied independently. One can prescribe those data at a point even in a compact pulse by adjusting the rest of its profile. Allow an arbitrary ambient target dimension. Derivatives of $F$ in its three arguments are $E_y,E_+,E_-$. The first input is a logarithmic parametrization of area. No orthogonality, constant clock speed, angular metric, isometry group or curvature has been stipulated for $F$.

## 3 · Four slope tests

Expand the equation by the chain rule, multiply by $t^2$ and set $a=tp'(u), b=tq'(v)$. The resulting vector is

$$
 \mathcal R(a,b)=\nabla_y E_y
 +a(E_++2\nabla_y E_+)
 +b(E_-+2\nabla_y E_-)+4ab\nabla_+ E_- .
$$

The second derivatives of both profiles cancel because their gradients are null. Their mutual contraction is two. The clock terms from ordinary differentiation cancel the expansion term for the logarithmic clock. The remaining connection is the pullback of the ambient Levi-Civita connection. The four settings $(0,0),(1,0),(0,1),(1,1)$ at a common field point give necessary and sufficient coefficient conditions

```math
 \nabla_y E_y=0,\qquad \nabla_y E_i=-E_i/2,\qquad
 \nabla_+ E_-=0,\quad i\in\{+,-\}.
```

Four samples suffice **at a given point** under this model. The theorem requires the conditions throughout an open patch. There is no extrapolation from four events to every possible theory.

Write $h_{AB}=\langle E_A,E_B\rangle$ for the induced metric. Torsion freedom permits interchanging the coordinate derivatives on $F$. Metric compatibility gives

$$
 \partial_y h_{yy}=0,\qquad \partial_i h_{yy}=-h_{yi},\qquad
 \partial_y h_{yi}=-h_{yi}/2 .
$$

The second equation makes $h_{yi}$ independent of $y$ by the first equation. The third forces it to vanish. Thus $h_{yy}=B>0$ is constant. For $i\ne j$,

$$
 0=\partial_i h_{yj}=-h_{ij}/2,\qquad
 \partial_j h_{ii}=0,\qquad \partial_y h_{ii}=-h_{ii}.
$$

Consequently the metric is $`B\,dy^2+e^{-y}(b_+(p)dp^2+b_-(q)dq^2)`$ for positive functions of one variable. Straighten each one-dimensional factor by arc length. For circles define $2\pi f_i$ to be the circumference at $t=1$ and use angles $\theta_i$ of period $2\pi$. Locally on intervals the same expression applies with rescaled coordinates.

```math
 \boxed{h=B\,dy^2+e^{-y}(f_+^2d\theta_+^2+f_-^2d\theta_-^2).}
```

With $`r=2\sqrt B\,e^{y/2}`$ and $x_i=f_i\theta_i$ this is $4B(dr^2+dx_+^2+dx_-^2)/r^2$. All intrinsic sectional curvatures equal $-1/(4B)$. Angular identifications give a quotient. The local argument does not force circles or their periods.

Conversely the displayed metric in dimension three gives exactly the required derivatives. With extra fields, also require the normal components of the three types of derivatives above to vanish. An isometric embedding alone does not ensure their vanishing. In particular, for the convention $R(X,Y)=[\nabla_X,\nabla_Y]-\nabla_{[X,Y]}$,

$$
 R(E_y,E_i)E_y=\nabla_y(-E_i/2)-\nabla_i 0=E_i/4 .
$$

A flat ambient space would make a nonzero signal tangent vanish. This obstruction already uses just the clock and one signal. The other direction fixes the mixed geometry and tests superposition during a crossing.

## 4 · How much can a single observer check?

An array that can prepare the same local field point at several slopes can compare second derivatives. In a Euclidean isometric immersion of the forced metric denote the normal second fundamental form by $\mathrm{II}$. For $E=E_y$ and a signal tangent $V$ of unit norm, use slopes in the corresponding normalized direction. The normal residuals for no signal and for slopes $+1,-1$ are respectively

$$
 R_0=\mathrm{II}(E,E),\qquad R_\pm=R_0\pm2\mathrm{II}(E,V).
$$

The Gauss equation for the induced metric gives

```math
 1/4=\|\mathrm{II}(E,V)\|^2-\langle\mathrm{II}(E,E),\mathrm{II}(V,V)\rangle .
```

If all three residual norms are at most $\delta$, their difference bounds $`\|\mathrm{II}(E,V)\|\le\delta/2`$. If the extrinsic bending in the signal direction is at most $M$, necessarily

$$
 1\le\delta^2+4M\delta,\qquad
 \delta\ge\frac{1}{\sqrt{4M^2+1}+2M}.
$$

This is a finite separation conditional on measuring or bounding the bending. It weakens if arbitrary fine folds are allowed. It applies to exact isometric imitations. Measuring a pressure or an arrival time alone does not measure this residual.

If a free Euclidean field matches the proposed embedded values along a receiving line, time derivatives there are fixed. The missing residual is exactly the difference of the two second $z$ derivatives times $t^2$, up to sign, since the free equation fixes that derivative. At matched first jets the connection corrections to a covariant Hessian also match if the spacetime first jets agree. A centered array would approximate the spatial derivative with an error depending on a fourth derivative bound and receiver spacing. There is no model-independent finite-resolution experiment here. [The imitation](Limits.md) explains why matching at a line, even including first derivatives, is a substantially weaker criterion.


### A separation bound that needs no bending limit

Here is a stronger test for an ordinary Euclidean ambient space of any dimension. It even drops the isometry assumption. Fix the second signal and vary the first over a parameter arc of length $\ell$ in the chosen input coordinate. Assume a single twice continuously differentiable encoding $F$ on that arc and $y_0\le y\le y_0+2h$, $h>0$. In flat Cartesian field coordinates the residual for a zero slope and either unit slope is

$$
 \mathcal R(0)=F_{yy},\qquad
 \mathcal R(\pm1)=F_{yy}\pm(F_p+2F_{yp}).
$$

Suppose all have norm at most $\delta$ throughout the rectangle. Subtract the last two expressions. Thus $`\|F_{yy}\|\le\delta`$ and $`\|F_p+2F_{yp}\|\le\delta`$. Put $D(y)=F(y,p_1)-F(y,p_0)$ for the ends of the arc and require a chord of length $`d=\|D(y_0)\|>0`$ in the flat kinetic metric. Integrating in $p$ yields

```math
 \|D''\|\le 2\delta,\qquad \|D'+D/2\|\le\delta\ell/2 .
```

Set $D_j=D(y_0+jh)$ and $r=e^{-h/2}$. The first estimate bounds the second difference by $2\delta h^2$, by two integrations over a square of side $h$. The second gives $D_{j+1}=rD_j+E_j$ with $`\|E_j\|\le\delta\ell(1-r)`$ by the exponential integrating factor. Since

$$
 D_2-2D_1+D_0=(1-r)^2D_0+(r-2)E_0+E_1 ,
$$

the triangle inequality forces

$$
 \boxed{\displaystyle
 \delta\ \ge\ \frac{(1-r)^2d}{2h^2+(3-r)\ell(1-r)}.}
$$

Geometrically, the clock alone asks the chord to evolve nearly linearly. Passing the signals unchanged asks the same chord to shrink exponentially. Three clock values expose the difference. The hypotheses bound residuals on the connecting intervals too. Finitely many noisy samples without regularity control do not establish a uniform bound. If each test residual is known only at a net of covering radius $\rho$ with a verified Lipschitz constant $L$, use the largest sampled norm plus $L\rho$ as the uniform upper estimate. Two models differing in their calibration, inaccessible coordinates, topology or upstream shaping require separate comparison.

This bound has no dependence on the number of hidden Euclidean axes or on an extrinsic curvature cutoff. It vanishes with the separation $d$. That dependence is necessary. In the adjacent-frequency embedding of [the flat example](Limits.md) the residual is just $F_{yy}$ because the mixed term vanishes. At fixed radii of the intrinsic circles, all angular Cartesian amplitudes, the residual and every same-clock chord shrink at least as fast as $1/k$ with the embedding frequency $k$. Exact phase recovery from arbitrarily small coordinates supplies the missing precision. [Numerical check](turns.txt).

## 5 · The signals and the reader gravitate

The [receiver](Receiver.md) has trace-reversed stress $`2e\,dt^2/t^2`$ with $e>0$. Write $\theta_s=\theta_s(t-sz)$ for $s=\pm1$, $F_s=f_s^2(\theta_s')^2$, $L_s'=F_s$ and $A=e+B/2-1/4$. Then

$$
 \sigma=\sigma_0+A\log t+L_+(t-z)+L_-(t+z)
$$

solves all the Einstein equations. In fact, with $D=\sigma_{tt}-\sigma_{zz}$,

$$
 R_{tt}=-D+\sigma_t/t+1/(2t^2),\quad
 R_{zz}=D+\sigma_t/t,\quad R_{tz}=\sigma_z/t,\quad R_{xx}=R_{ww}=0.
$$

Here $D=-A/t^2$. These are exactly the components of

```math
 (B+2e)\,dt^2/t^2+\sum_s F_s\,d(t-sz)^2/t .
```

For a circle the two integrated $F_s$ over a period must be equal. Equal radii and matched shapes achieve that for all four sign pairs. Unequal local profiles can be completed with compensating pulses outside the observation region. For a noncompact line use the local solution without a global finite-energy claim.

All four choices of direction on the two internal circles, with each shape fixed up to reversal, give identical geometry everywhere. The clock and detector both contribute to the geometry. Their energy can be held fixed while the detector distinguishes the messages.

## 6 · A speed limit in terms of the same expansion

At a comoving receiver let overdots denote proper-time derivatives. Set $P=t^A\dot t$, $dK=t^{-A}d\tau$, and $X_s=f_s\theta_s$ with continuous lifts on the observation interval. Then $\dot t=e^{-\sigma}>0$. Differentiation gives

$$
 \dot P=-t^A \sum_s\dot X_s^2,\qquad
 \frac{dP}{dK}=-\sum_s\left(\frac{dX_s}{dK}\right)^2.
$$

Thus for two one-turn messages fully received between events 0 and 1,

$$
 \boxed{(K_1-K_0)(P_0-P_1)\ \ge\ 4\pi^2(f_+^2+f_-^2).}
$$

Indeed integrating the squared deviation of $dX/dK$ from its average gives **exactly** the excess in this inequality divided by $\Delta K$. This includes a timing penalty for spreading the two turns apart. Since $P_1>0$, the duration must strictly exceed $4\pi^2(f_+^2+f_-^2)/P_0$ in weighted time. For $A=0$ it is ordinary proper duration and $P$ is ordinary area speed. When $A\ne0$ quote the weight.

Sharpness can be checked by prescribing $X_s$ linear in $K$. Then $`P=P_0-\|\Delta X\|^2(K-K_0)/(\Delta K)^2`$ and $dt/dK=P$. When $P_1>0$ this defines invertible smooth profiles on the interval. Smooth compactly supported speeds approach the bound by tapering the ends and normalizing each integral. The same bound follows in [Lean](Record.lean) using the mean value theorem on a family of completed squares with the two differential equations as inputs.

What costs expansion is the change in the physical fields carrying the mark. It is possible to shrink the radii and preserve the winding readout in this model. A positive universal price per bit would require more input, such as a lower bound on physical radii or a specified preparation and noise model.

### A moving observer

The previous identity describes comoving matter. Its covariant acceleration has $a^z=e^{-2\sigma}\sigma_z$, so it need not be freely falling. There is a companion bound for every timelike geodesic, including transverse motion. Let $v^\mu$ be the four-velocity, $a^\mu$ its covariant acceleration and $\beta$ any constant. The time component of the geodesic equation with acceleration yields

$$
 t^{-\beta}\frac{d(t^\beta v^t)}{d\tau}
 =a^t-\sum_s f_s^2\dot\theta_s^2
 -\frac{(A-\beta)(v^t)^2+A(v^z)^2}{t}
 -\tfrac12 e^{-2\sigma}\big((v^x)^2+(v^w)^2\big).
$$

Set $\beta=\min(A,2A)$. Timelikeness gives $(v^t)^2>(v^z)^2$, so both extra terms are nonpositive. The same duration inequality follows on geodesics with exponent $\beta$ in place of $A$, provided both turns are traversed. Longitudinal rest for nonnegative $A$ and the longitudinal near-null limit for negative $A$ show this is the largest universal exponent for the pointwise inequality. This is a bound along the path. A freely falling physical copy of the entire gravitating medium has not been constructed.

## 7 · What this selects

Expansion and a demand for undistorted passage fix the exponential scale factor and local curvature relative to the clock. The scalar action, symmetry reduction, existence of both independent channels, demand for exact transport, clock norm, topology, radii and receiver remain inputs. The negative curvature is in the matter kinetic metric. There is no inference that physical space has negative spatial curvature. The calculation also does not identify these scalars with specific particles.

The construction relates to the established wave-map description of expanding symmetric universes. For context see [Rendall on Gowdy dynamics](https://arxiv.org/abs/1011.2317). The calculation here fixes the transverse shape and asks a reverse question about **additional matter**. [Symbolic replay](geometry.txt) checks the equations in this manuscript. No claim of literature priority is intended.
