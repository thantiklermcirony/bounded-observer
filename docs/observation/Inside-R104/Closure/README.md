[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R104/Closure/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# A drifting stiff clock costs a faster mode

[R104](../README.md) · [Calculations](../../../../papers/observation-2026-12-24/Inside-R104/Closure/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R104/Closure/results.txt) · [R101 expansion law](https://github.com/thantiklermcirony/bounded-observer/blob/971555ab80befa53dc4dec4a5db85d62d68847a5/papers/return-2026-12-24/R101/Port/README.md)

The R103 timing test has a loophole. A clock that changes rate with density can make two expansion histories look identical. What if the same matter has to source gravity, tell the time and carry signals?

**Conditional result.** For two conserved shift fields supplying an exact stiff density on even **one** charge ray, a changing ratio of their homogeneous field velocities forces at least one matter mode outside the metric light cone. Require positive kinetic and gradient matrices and every matter speed at most light speed, and all the field rates on that ray scale as inverse volume, with constant ratios. One mode then travels exactly at light speed. Even without the speed ceiling, a charge-weighted combination of the two fields tracks the R103 clock under the assumed R101 expansion law. A common gravitational constraint by itself leaves other drifting clocks possible.

Here the clock is a linear reading of shift fields. This is a candidate criterion for a physical clock in R103. The autonomous packet reader there has yet to be realized by these fields. The analysis below assumes a classical spatial metric, a specific local constraint algebra and a regular continuum matter model. None follows here from the existence of bounded observers.

## 1. Which local matter laws can share one normal deformation?

Use two scalar canonical pairs $(\phi^A,p_A)$ with $`\{\phi^A(x),p_B(y)\}=\delta^A_B\delta(x-y)`$. Write $s=\sqrt{\det g_{ij}}$ for the volume density of a positive three-metric. Let

$$
v_A=p_A/s,\quad X^{AB}=\tfrac12 g^{ij}\partial_i\phi^A\partial_j\phi^B,\quad
C=C_g+s h(\phi,v,X),\quad D_i=D_{gi}+p_A\partial_i\phi^A.
$$

Subscript $g$ denotes the pure gravity generators. Smear $C$ with scalar lapse $N$ and $D$ with a vector. Assume no boundary terms, standard spatial diffeomorphisms, and $C_g$ independent of matter and free of spatial derivatives of gravitational momenta. Suppose

```math
\{C_g[N],C_g[M]\}=D_g[\beta g^{ij}\xi_j],\qquad
\xi_j=N\partial_j M-M\partial_j N .
```

Ordinary Lorentzian Einstein gravity has $\beta=1$ in these conventions. Spatial covariance yields $`\{D[L],C[N]\}=C[L^i\partial_i N]`$ and $`\{D[L],D[T]\}=D[[L,T]]`$. In the normal bracket the mixed terms vanish after antisymmetrizing because both relevant metric-sector variations are algebraic in the lapses.

Define symmetric $K=h_X$ by $`dh=\mathrm{tr}(K\,dX)+\cdots`$ and put $u=h_v$. The matter functional derivatives are $N u$ with respect to $p$ and

$$
Ns h_{\phi^A}-\partial_i(Ns K_{AB}g^{ij}\partial_j\phi^B)
$$

with respect to $\phi^A$. Only derivatives of lapses survive, giving

```math
\{C[N],C[M]\}-D[\beta g^{ij}\xi_j]
=\int d^3x\,s (K u-\beta v)_B \partial_i\phi^B g^{ij}\xi_j .
```

Requiring this identity to vanish for arbitrary lapses makes the vector multiplying $\xi$ vanish pointwise. Integrate the $M$ derivative by parts and vary the value and first derivative of $N$ independently. For two independent field gradients this is equivalent to

$$
\boxed{K u=\beta v.}
$$

Continuity extends the identity to zero gradients. A homogeneous calculation alone misses it. The same argument works for three independent gradients. For weak closure one needs enough freedom on the constraint surface to test those local data. We use the strong common bracket above unless stated otherwise.

For example, with $\beta=1$ and $h=f(E_1,E_2)$, $E_A=v_A^2/2+X^{AA}+U_A(\phi^A)$, both partial derivatives of $f$ must square to one wherever both momenta are nonzero. A connected branch with positive partial derivatives gives $h=E_1+E_2+\mathrm{constant}$. Multiplying just one canonical matter energy by a positive clock factor other than one fails this test.

**Common lapse freedom.** Even a phase-dependent nonzero multiplier $A$ of the *entire* constraint is invisible to classical relational evolution on the constraint surface. There the variation of $AC$ is $`A\,\delta C`$, so one simply replaces $N$ by $AN$. The leading tangential bracket coefficient scales by $A^2$ modulo terms proportional to the normal constraint. Its sign is preserved. More generally a local density $sF(C_g/s,\phi,v,X)$ with nonzero derivative in the first argument on its zero set factors locally as $A(C_g+s h)$ by the implicit function theorem. This reduction to an additive representative concerns regular branches and weak equivalence. It does not justify a quantum change of ordering. R103's apparatus speed **relative** to the geometry is a separate physical question.

## 2. The full nonlinear freedom for the ordinary bracket

Set $\beta=1$ and assume a smooth invertible local Legendre map $u=h_v$ with nonsingular Jacobian. Write $L=u^\top v-h$ so $L_u=v$ and $L_X=-K$. Then $L_u+L_X u=0$. At fixed $Z=uu^\top/2-X$, differentiation in $u$ gives exactly this left side. Thus on each local chart

```math
L=P(\phi,Z),\qquad Z^{AB}=-\tfrac12 g^{\mu\nu}_{(4)}\partial_\mu\phi^A\partial_\nu\phi^B
```

with spacetime convention $(-,+,+,+)$ and $u$ the normal derivative from Hamilton's equations. Conversely every regular such $P$ gives $v=P_Z u$ and $K=P_Z$, hence closes. This is a local classification within the assumed derivative content. The proof uses the interior of the gradient Gram cone and smooth limits to the homogeneous chart.

On a homogeneous background let $J=L_{uu}=h_{vv}^{-1}$. The principal quadratic terms for perturbations in a local rest frame have kinetic matrix $J$ and spatial gradient matrix $K$. First-order variations of $X$ vanish there. Thus for $J,K>0$ the largest squared characteristic speed is

$$
c_{\max}^2=\max_{w\ne 0}\frac{w^\top K w}{w^\top J w}.
$$

For $P=Z^{11}+Z^{22}+(Z^{11})^2$ in chosen units, $u_1=1$ gives $K=\mathrm{diag}(2,1)$, $J=\mathrm{diag}(4,1)$. One mode has squared speed $1/2$, the other $1$. The deformation law is common even though the sound cones differ. Arbitrary potentials also remain free, including different masses for oscillating clocks.

## 3. A sharp rate bound on one stiff trajectory

Assume independent constant shifts of the two fields, so $h$ is field independent. On a homogeneous cell the two integrated momenta $n$ are conserved. With physical volume $V$ put $t=1/V>0$ (a density variable), $v=tn$, $e(t)=h(tn,0)$ and $u(t)=h_v(tn,0)$. Take derivatives denoted by primes with respect to $t$. Then $w=u'$ satisfies

$$
Ku=tn,\qquad Jw=n,\qquad e'=n^\top u,\qquad e''=n^\top w.
$$

Take $n\ne0$ and $K,J>0$. These imply $te'=u^\top Ku>0$ and $e''=w^\top Jw>0$. Projecting $w$ onto $u$ in the $K$ inner product gives an exact remainder

```math
c_{\max}^2\ \ge\
\frac{w^\top K w}{e''}
=\frac{t e''}{e'}+
\frac{\|w-(e''/e')u\|_K^2}{e''},\qquad
\|r\|_K^2=r^\top K r .
```

Indeed $w^\top K u=t e''$. In the R101 stiff case $e=Dt^2$, $D>0$ on a connected interval, so

```math
\boxed{c_{\max}^2\ \ge\ 1+\frac{t^2}{2D}\left\|\frac{d}{dt}(u/t)\right\|_K^2.}
```

A metric speed ceiling therefore forces $u=t b$ with fixed vector $b$, $n^\top b=2D$. Moreover $K b=J b=n$, giving an exactly luminal mode. This restricts all linear field clocks, even the combination perpendicular to the charge in a chosen field basis. It leaves the constants, the choice of readout and the physical density marker open. Field-dependent calibration, nonconserved species and an extra non-stiff apparatus need separate tests.

With a finite tolerance $c_{\max}^2\le 1+\Delta$ and $K\succeq\kappa I$ throughout an interval in a fixed field normalization, integration gives

```math
\left\|\frac{u(t_2)}{t_2}-\frac{u(t_1)}{t_1}\right\|_2
\le\sqrt{2D\Delta/\kappa}\,\left|\log(t_2/t_1)\right|.
```

Converting this vector bound to a ratio also requires that the reference clock stays away from zero after division by $t$.

### A charge projection that works even without the speed ceiling

Take the R101 proper-time law as an additional homogeneous hypothesis, $\rho=Dt^2$, $y=\rho/\rho_c=\mathrm{sech}^2 z$ and $H^2=(8\pi G_{\rm N}/3)\rho(1-y)(1-cy)^2$. On the expanding side $z>0$, the logarithmic volume derivative is $d\log V/dz=\tanh z$. Since $\dot V/V=3H$ and $\dot\phi=u$, where dots use proper time, the R103 coordinate $dx_c/dz=1/(1-cy)$ obeys

$$
\frac{d\phi}{dx_c}=\frac{u/t}{\sqrt{24\pi G_{\rm N}D}},\qquad
\boxed{\frac{d(n^\top\phi)}{dx_c}=\sqrt{\frac{D}{6\pi G_{\rm N}}}.}
$$

The second equality follows from $n^\top u=e'=2Dt$ alone. It even survives the drifting example below. The factor matches the R103 reduced generator $\sqrt{D/\gamma}$ for $\gamma=6\pi G_{\rm N}$ at fixed classical charge. A rescaling of the fiducial cell rescales the charge projection and $\sqrt D$ together. A measured ratio of successive intervals cancels the normalization. This suggests measuring the projection along the known charges if accessible. The metric speed ceiling would protect *all* other linear readings with nonzero rate. Neither statement supplies an apparatus that measures the projection or a local completion of the assumed expansion law.

## 4. A clock that exactly conceals the expansion difference

The speed assumption carries real weight. Use the following regular local counterexample, with $a$ a smooth function of $r=2 Z^{11}$,

$$
P=(1+a(r)^2)Z^{11}+Z^{22}-2a(r)Z^{12}.
$$

At zero spatial gradients this is $(u_1^2+[u_2-u_1 a(u_1^2)]^2)/2$. With $n=(1,0)$ it has $u=(t,t a(t^2))$, $v=(t,0)$ and $e=t^2/2$. The Legendre and gradient matrices at the trajectory are

```math
K=B(a),\quad J=B(b),\quad B(x)=
\begin{pmatrix}1+x^2&-x\\-x&1\end{pmatrix},
\qquad b=a+2r\,da/dr .
```

Both are positive with determinant one. The squared speeds have product one and sum $2+(b-a)^2$. The faster one equals $(\sqrt{1+(b-a)^2/4}+|b-a|/2)^2$. Any nonzero local drift $b-a$ therefore exceeds the metric ceiling.

R103 used $dx_c/dz=1/(1-cy)$ with $y=\mathrm{sech}^2 z=\rho/\rho_c$. Set $2\rho_c=1$ so $y=t^2$ on this ray. Under the preceding homogeneous law $`\sqrt{12\pi G_{\rm N}}\,\phi^1=x_{c_2}`$ up to an offset. To make the second field track $x_{c_1}$ with the same normalization take

$$
\frac{d\phi^2}{d\phi^1}=a(y)=\frac{1-c_2 y}{1-c_1 y}.
$$

For $c_1=0$, $c_2=3/4$ the fastest squared speed reaches **4** at $y=1$. This realizes the exact rate function in a local covariant matter law. Supplying the modified R101 geometry would still require a joint gravitational completion. Ordinary Einstein gravity with this stiff source does not itself bounce.

**Why an approximate ceiling needs calibration.** Replace the Lagrangian above by $Z^{11}+\epsilon[Z^{22}-2aZ^{12}+a^2 Z^{11}]$ with $\epsilon>0$. The same stiff solution and drift persist. Now the quadratic form of $B(x)$ is $(l,m)\mapsto l^2+\epsilon(m-xl)^2$, with determinant $\epsilon$. The sum of squared speeds becomes $2+\epsilon(b-a)^2$ and the product remains one. Thus for bounded drift the speed excess can be made arbitrarily small by weakening the second field's normalization in these units. This also drives the smallest gradient eigenvalue toward zero. The clock ratio alone gives no strictly positive uniform lower bound on the speed excess across this family.

**Why the reading convention matters.** Two free shift fields $\chi^1,\chi^2$ can have $\dot\chi^2=0$ along a ray and both modes exactly luminal. Report $\phi^1=\chi^1$, $\phi^2=\chi^2+f(\chi^1)$ instead. Their apparent rate ratio is $f'(\chi^1)$, arbitrary on a monotone patch. This nonlinear readout violates the linear shift-clock premise. A physical application must specify which field increments the apparatus actually counts.

## 5. Two attempted escapes for the R101 bounce

**Change the gravitational bracket.** If $\beta$ varies with independent gravitational momenta, an additive $h(\phi,v,X)$ cannot track it off the constraint surface. Hold $v\ne0,\phi,X$ fixed while varying those momenta in $Ku=\beta v$. Even where a matched bracket is imposed only along a sequence of homogeneous states by continuity from the inhomogeneous problem, one still has

```math
u^\top K u=\beta\,v^\top u=\beta\,t e'(t).
```

On a positive stiff branch the last factor $t e'$ is strictly positive. With $K>0$, the left side is positive as well. At $\beta=0$ a finite nonzero $u$ would require a singular gradient matrix. At $\beta<0$ there must be a negative gradient direction. If $J>0$ this gives a negative squared characteristic speed in the matter principal part. Nonlinear covariant scalar matter of the stated form cannot repair this sign problem. Derivative couplings to gravity, extra fields with other constraints and gradient-dependent gravitational momenta can change the bracket calculation. This argument does not infer signature change from a homogeneous Friedmann curve.

**Leave gravity unchanged and simulate the whole curve with matter.** In a flat Einstein model with no other sources, normalize the conserved charge coordinate so the *reference* stiff density is $`\rho_*=t^2/2`$ and $`y=\rho_*/\rho_c`$. To reproduce the R101 expansion versus volume requires the *actual* matter density

```math
e(t)=\rho_c F(y),\qquad F(y)=y(1-y)(1-cy)^2,\qquad c=\frac{4q}{(1+q)^2}<1,\quad -1<q<1 .
```

Here $q$ is the R101 hopping parameter. This is a separate proposal that abandons the exact stiff source. It still uses a conserved charge ray. By direct differentiation

$$
e'=t F'(y),\qquad e''=F'(y)+2yF''(y),\qquad
F'(y)=(1-cy)[1-(2+3c)y+4cy^2].
$$

Between $0$ and $1$, $F$ is positive and vanishes at both endpoints. Its first maximum $y_m$ is interior. The bracket and positive gradients demand $e'>0$ there, impossible. Earlier still, $e'$ starts at zero, becomes positive and returns to zero at $y_m$. Therefore $e''=n^\top h_{vv} n$ must vanish somewhere before $y_m$. The positive kinetic condition has already failed by the first such point $y_K$. Either condition could fail sooner in another direction. This argument requires no speed ceiling.

| $q$ | $c$ | $y_K$ | $y_m$ |
|---:|---:|---:|---:|
| $0$ | $0$ | $1/6$ | $1/2$ |
| $1/3$ | $3/4$ | $0.0790303263$ | $0.2979642583$ |
| $-1/3$ | $-3$ | $0.4576476803$ | $0.7020357417$ |

There is an earlier obstruction for $c<-1/2$ if the speed ceiling is also imposed. Near zero, $F''(0)=-2(1+2c)>0$, so $t e''/e'=1+2yF''/F'>1$ for arbitrarily small positive density. These thresholds apply to the attempted Einstein-matter imitation only. They are neither observed densities nor a universal breakdown limit on modified gravity.

## Checks and scientific context

Run **python check.py** with Python 3 and NumPy. The local bracket check finite-differences the value of the Hamiltonian after re-solving a mixed nonlinear two-field Legendre map, then compares the antisymmetrized variations with the spatial generator on 128 samples. It checks the drifting-clock derivatives and speeds on 100 states, the saturation identity on 140 rational examples, the charge projection under varying common lapse in 162 cases and the table by exact rational sign brackets with Descartes' rule of signs. The continuum proofs above carry the general statements. The checks cover selected calculations and use no observational data.

[Lin and Lalak, section 3.1](https://arxiv.org/pdf/1911.12026#page=8) discuss lapse redefinitions and the common constraint condition for functions of canonical energies. [Langlois et al., equations 48–50](https://arxiv.org/pdf/0806.0336#page=6) derive the multifield propagation matrix. [Dubovsky et al.](https://arxiv.org/abs/hep-th/0512260) examine instability and superluminality in relation to the null energy condition. [Mielczarek](https://arxiv.org/abs/1207.4657) studies signature change in a particular deformed constraint setting. The application here is the rate bound on a single stiff charge ray, the explicit clock that conceals a change in $c$, and the separate test of moving the R101 correction into matter. No priority claim is made.
