# The same spacetime can hide opposite signs of target curvature

**R63 · Two exact dynamical counterexamples**  
[Exact interval checks](check.py) · [Transcript](results.txt) · [Lean algebra](Velocity.lean) · [Compiler log](Lean-log.txt)

Suppose the entire gravitational history on an open region is known, along with the dust rest density, its speed relative to the chosen slices, the direction invisible to the wave map and the number of massive particles. Does this determine the geometry of the three active fields?

**No. The direction of the dust flow still matters.** In the first construction the same spacetime, at the same event, admits wave maps with target scalar curvature below $-25$ or above $15$. These inequalities persist on a common finite interval. Every intermediate scalar value between the endpoint readings at that event is possible as well, by varying the flow direction continuously. The dust is pressureless, timelike, geodesic and separately conserved in every case. The different fields compensate its different momentum. No extra matter is added.

This is a failure of identification from the specified information. Tracking the massive particles, measuring their momentum, or independently restricting the target could distinguish the alternatives.

## 1. Completing the field equations

Use $8\pi G=1$, signature $(-+++)$, no cosmological constant, and

```math
 \mathrm{Ric}(g)=q+\rho(g/2+u^\flat\otimes u^\flat),\qquad
 q=X^*G_{\rm target}.
```

Here $\rho$ is the proper rest energy density, $g(u,u)=-1$, and $G_{\rm target}$ is positive definite. This is the trace-reversed Einstein equation for a minimally coupled wave map and dust. Use a short time interval times a three-torus with coordinates $x,y,z$ of period one. All matter densities are bounded on the compact slices.

In both examples the residual $q$ has kernel $\partial_x$, and its coefficients are independent of $x$. We first verify that its block on $(t,y,z)$ is positive definite. That block defines a time-independent **law on field space** by replacing the argument $t$ by the first field coordinate. The map is $X(t,x,y,z)=(t,y,z)$ into a strip of $\mathbb R\times\mathbb T^2$. The target has no external spacetime-dependent coefficients. This is an inverse construction of matter laws.

No unverified wave equation remains. Dust conservation implies by the contracted Bianchi identity

```math
 0=\nabla^i(q_{ij}-\tfrac12\mathrm{tr}_g(q)g_{ij})
   =G_{\rm target}(\tau_g X,\partial_j X).
```

The second equality follows by metric compatibility and symmetry of the covariant Hessian of $X$. The vectors $\partial_jX$ span the target tangent space, so the wave-map tension $\tau_g X$ vanishes. The Einstein equation holds in every component throughout the slab, including the constraints. The proof uses the entire metric history and the separate dust equation.

## 2. A shear that hides everything except the direction

Use the spatially homogeneous metric

```math
 g=-dt^2+a^2(dx+w\,dy)^2+b^2(dy^2+dz^2),\qquad b=1+t-t^2 .
```

Set $h=a'/a$, $\beta=b'/b$, $s=aw'/(2b)$. Primes are time derivatives. Choose the common spacetime and common density by the ODE

```math
 \begin{aligned}
 h'&=\rho/2-h(h+2\beta)+2s^2,\qquad
 s'=-(2h+\beta)s,\\
 \rho'&=-\rho\left(h+2\beta-\frac{\beta}{1+b^2}\right),\qquad
 a'=ha,\qquad w'=2bs/a,\\
 (h,s,\rho,a,w)(0)&=(2,1,1/3,1,0).
 \end{aligned} \tag{1}
```

Nothing here depends on the unknown tilt. The right side is smooth near the initial data.

### A circle of conserved velocities

For constants $\xi^2+\eta^2=1$ take

```math
 u^\flat=-\gamma\,dt+\xi\,dy+\eta\,dz,\qquad
 \gamma=\sqrt{1+b^{-2}} .
```

The inverse spatial metric gives $`|\,\xi dy+\eta dz\,|^2=b^{-2}`$, hence $u$ is future unit timelike. The one-form is closed, so $\nabla_u u^\flat=\tfrac12 d(g(u,u))=0$. The continuity equation reduces to $(ab^2\rho\gamma)'=0$, precisely (1) since $\gamma'/\gamma=-\beta/(1+b^2)$.

Thus the proper density $\rho$, slice density $\rho\gamma$, normal energy $\rho\gamma^2$ and speed $\sqrt{1-\gamma^{-2}}$ agree pointwise for every tilt. The total rest mass on the unit-period torus is $ab^2\rho\gamma=\sqrt2/3$. A fixed common particle mass therefore gives the same particle count. The **spatial current** differs.

### Ricci including the off-diagonal equation

For spatial coframe matrix $E$ with rows $a(dx+wdy),bdy,bdz$, let $D=E'E^{-1}=K+W$ split into symmetric and skew parts. In the coframe,

```math
 K=\begin{pmatrix}h&s&0\\s&\beta&0\\0&0&\beta\end{pmatrix},\qquad
 W=\begin{pmatrix}0&s&0\\-s&0&0\\0&0&0\end{pmatrix}.
```

Spatial slices are flat. In coordinate components with $\Gamma=E^TE$, $K_c=\Gamma'/2$, the nonzero Christoffels have forms $`\Gamma^0_{ij}=(K_c)_{ij}`$ and $`\Gamma^i_{0j}=(\Gamma^{-1}K_c)^i{}_j`$. Consequently the time-space Ricci entries vanish,

```math
 R_{00}=-(\mathrm{tr}\,K)'-\mathrm{tr}(K^2),\qquad
 R_{\rm spatial}=K'+(\mathrm{tr}\,K)K+KW-WK
```

in the coframe. Indeed the spatial coordinate expression is $`K_c'+(\mathrm{tr}\,K)K_c-2K_c\Gamma^{-1}K_c`$ and $K_c=E^TKE$. In particular $R_{12}=s'+(2h+\beta)s=0$ and $R_{11}=h'+h(h+2\beta)-2s^2=\rho/2$ in the coframe. This is why the shear evolution was chosen.

After subtracting $\rho g/2$ the first spatial coframe direction drops out. In the remaining **coordinate** components,

```math
 \mathrm{Ric}(g)-\rho g/2=T\,dt^2+Y\,dy^2+Z\,dz^2 ,
```

$$
 T=2h\beta-4s^2+4/b,\quad
 Z=b^2[-2/b+(h+\beta)\beta-\rho/2],\quad
 Y=Z+2b^2s^2 .
 \tag{2}
$$
At zero the full coordinate Ricci matrix is $\mathrm{diag}(23/6,1/6,3,1)$ and $(T,Y,Z)=(4,17/6,5/6)$. The shear makes the two spatial responses different despite the common dust speed.

### Exact rank three

Write $Q=Tdt^2+Ydy^2+Zdz^2$ and
$$
 q=Q-\rho(-\gamma dt+\xi dy+\eta dz)^2,\qquad
 P=\rho(\gamma^2/T+\xi^2/Y+\eta^2/Z).
 \tag{3}
$$
For $T,Y,Z>0$, weighted Cauchy gives $q\ge(1-P)Q$. The penalty $P$ is affine in $\xi^2$ and attains its maximum at an endpoint. At zero the two values are $29/102$ and $17/30$. The verified interval below has $P<3/5$ throughout. Thus $q\ge(2/5)Q$ on the quotient, the only invisible direction is $\partial_x$, and translation in $x$ preserves $q$. This verifies every requirement in §1.

## 3. Opposite target curvature on the common interval

At the two endpoints let $i=1$ denote the $y$ tilt and $i=0$ the $z$ tilt. Define
$$
 U=Y-i\rho,\qquad V=Z-(1-i)\rho,\qquad
 L=T-\rho\gamma^2-\rho^2\gamma^2(i/U+(1-i)/V).
$$
The mixed terms in (3) are removed by a translation of the tilted coordinate depending only on $t$, adding $(\rho\gamma/U)dt$ to $dy$ in the first case or $(\rho\gamma/V)dt$ to $dz$ in the second. The target metric takes the diagonal form $`Ldt^2+U\,d\tilde y^2+V\,d\tilde z^2`$. All three coefficients are positive. Here $t$ names the first **target** coordinate and the metric is Riemannian.

Put $A=U'/U$, $B=V'/V$, $D=L'/L$. With the convention of positive scalar curvature for a round sphere,
$$
 \mathrm{Scal}(G_{\rm target})=
 -\frac1L\left[
 \frac{U''}U+\frac{V''}V-\frac{A^2+B^2}{2}
 -\frac{D(A+B)}2+\frac{AB}{2}\right]. \tag{4}
$$
For example, in arclength $`d\ell=\sqrt L\,dt`$ the three sectional curvatures are $-\ddot p/p$, $-\ddot r/r$, $-\dot p\dot r/(pr)$ for $p=\sqrt U$, $r=\sqrt V$ and dots denoting $\ell$ derivatives. Twice their sum gives (4).

| Dust tilt | Target scalar at $t=0$ | Enclosure for $\lvert t\rvert\le1/20000$ |
|---|---:|---:|
| $y$ | $-11238231/426320$ | $[-27.14,-25.58]$ |
| $z$ | $13830189/781456$ | $[15.87,19.54]$ |

These ranges are disjoint even if the two strips are compared with a relabeling of events. For other tilts the full quotient matrix varies smoothly with $(\xi,\eta)$ and stays positive. Scalar curvature at zero varies continuously, so the possible values include the entire interval between the two central values. This conclusion concerns three-dimensional **target scalar curvature**, without identifying any preferred control two-surface or claiming all sectional curvatures have the same sign.

## 4. A diagonal alternative

The ambiguity already occurs with diagonal spatial metrics if the dust speed is unobserved. This example uses different functions from (1). Take
$$
 g=-dt^2+a^2dx^2+b^2dy^2+c^2dz^2,\qquad c=1+t,\quad
 b=\frac{c}{\sqrt{c^2+2}},\quad \beta=b'/b=\frac{2}{c(c^2+2)} .
$$
Use $a'=ha$, $a(0)=h(0)=1$, $\rho(0)=1/12$, and
$$
 h'=\rho/2-h(h+\beta+1/c),\qquad
 \rho'=-\rho(h+\beta+c/(1+c^2)).
$$
These equations also give a quadrature. With $K=abc\rho\sqrt{1+c^{-2}}$ constant, $(a'bc)'=K/(2\sqrt{1+c^{-2}})$.

Use the same one-form family as in §2, now with $\gamma^2=(1+\xi^2)(1+c^{-2})$. This normalization follows from $b^{-2}=1+2c^{-2}$. Each flow is geodesic and satisfies $(abc\rho\gamma)'=0$. The total rest mass now depends on tilt while the proper density still agrees. With $p=6/(c^2+2)^2=-b''/b$ the diagonal Ricci formula gives
$$
 T=h(\beta+1/c)+p,\qquad
 Y=b^2[-p+\beta(h+1/c)-\rho/2],\qquad
 Z=c^2[(h+\beta)/c-\rho/2].
$$
Equations (3) and (4) apply unchanged. The penalty is again affine in $\xi^2$ and below $3/5$ throughout the same interval.

| Dust tilt | Target scalar at $t=0$ | Enclosure for $\lvert t\rvert\le1/20000$ |
|---|---:|---:|
| $y$ | $330149/259584$ | $[1.11,1.44]$ |
| $z$ | $-991735243/619490700$ | $[-1.67,-1.53]$ |

## 5. Verification and scope

For $r=1/20000$, use $|t|\le r$ and the centered boxes with radii $(8r,2r,6r)$ for $(h,\rho,s)$ in (1), and $(4r,r/4)$ for $(h,\rho)$ in §4. The [exact calculation](check.py) confirms each derivative is bounded strictly below the corresponding radius divided by $r$ on the entire box. The denominators stay positive. The usual first-exit argument in both time directions then keeps the solution in the box. The remaining $a,w$ follow by regular quadratures, with $a>0$. These same strict bounds permit a short extension past both ends.

The code differentiates the right sides once for second derivatives, propagates rational enclosures through (2)–(4), and prints endpoints rounded outwards in the [transcript](results.txt). At zero the jets and curvature values are exact fractions. A separate coordinate-metric calculation checks the central shear Ricci matrix. Run `python -B check.py` with assertions enabled. [Ten Lean statements](Velocity.lean) check the time-profile identity, conservation algebra, kernel equations, positive residual bound and four scalar evaluations from the supplied jets. The geometry, ODE reasoning and dynamical interpretation are written proofs. [Compiler log](Lean-log.txt).

Three extensions clarify the scope.

* **Rank four with velocity known.** Hold one velocity fixed and replace the proper density by $\alpha\rho$ with constant $0<\alpha<1$. Conservation is linear in the density for fixed flow. The residual becomes $q_\alpha=q+(1-\alpha)\rho(g/2+u^\flat\otimes u^\flat)$, positive definite since the added form in the dust rest frame is a positive multiple of the identity. Use the spacetime patch as the four-dimensional target with this positive metric and the identity map as the fields. The divergence argument of §1 again gives the wave equation. Every such $\alpha$ gives exactly the same spacetime and known velocity with a different density. This uses an unrestricted rank-four target. At rank three and fixed velocity the same subtraction cannot be varied while maintaining positivity and singularity.
* **Duration.** A constant rescaling $g\mapsto L_0^2g$, $u\mapsto u/L_0$, $\rho\mapsto\rho/L_0^2$ preserves the covariant Ricci equation and both matter equations with unchanged target. It multiplies the proper duration by $L_0$. This changes the physical length and density scales. It gives no long-time stability result at fixed scale.
* **One smooth law if desired.** For either pair embed its two target strips into disjoint translated intervals of $\mathbb R\times\mathbb T^2$. Extend each metric slightly past the certified strip, then blend into the same flat product metric using smooth cutoffs supported in the two extended intervals. Positive definite forms are convex. This gives one connected, complete smooth target, flat outside a compact region. Use the corresponding translated first field coordinate for each solution. Both now obey the very same deliberately designed action in different field regions. This does not show that a particular independently prescribed target admits the ambiguity.

In both examples all gravitational histories coincide on the stated slab, including every metric derivative. Even the rest density and the entire kernel line field agree. The first example additionally fixes the dust speed and total count. The wave-map stress and the dust momentum differ, so an experiment measuring the full velocity is outside the counterexample.
