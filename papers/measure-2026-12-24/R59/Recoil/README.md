# The same momentum change can cost little energy and a long wait

[Sharp bound with only edge rates held fixed](Edge.md) · [Arithmetic](check.py) · [Results](results.txt) · [Lean](Edge.lean) · [Log](Lean-log.txt)

Start with the [writer's two classical backgrounds](../Writer.md). Give a previously blank free scalar an initial momentum profile at the scale used for a [terminal read](../Cost/README.md). What initial geometry is compatible with the added matter?

For a fixed proper longitudinal length and a signal scaling as $1/\log(\tau/T)$, the extra **normal energy tends to zero**. Yet the constraints require a growing change in the longitudinal expansion on that slice. In explicit solutions the central observer needs arbitrarily long proper time to receive a ray from a point initially just one quarter of the aperture length away. The spacetime curvature components measured in the areal normal frame can be uniformly small throughout the future.

This comparison uses different classical Cauchy data at each read time $\tau$. It is not a solution with a jump across a time slice. It neither implements a quantum instrument nor identifies a quantum commutator norm with a classical source of Einstein gravity. In particular it supplies no lower bound on the cost of **all** mechanisms for sensing a field.

## 1. The two costs on one slice

Use $8\pi G=1$, unit coordinate periods and the [exact Einstein reduction](../../R58/Gravity/README.md)

$$
ds^2=e^{2A}(-dt^2+dx^2)+t(dy^2+dz^2),\qquad
A_t=tE-1/(4t),\qquad A_x=tP .
$$

For free scalars $\Phi$ the reduced densities are $E=(|\Phi_t|^2+|\Phi_x|^2)/2$ and $P=\Phi_t\cdot\Phi_x$. The aperture spans the full transverse orbits. On $t=\tau$ put $d\lambda=e^A dx$, $n=e^{-A}\partial_t$, $h=H_\perp=e^{-A}/(2\tau)$ and $\Theta_x=e^{-A}A_t$. The energy density seen by $n$ is $\rho=e^{-2A}E$. The proper volume element after integrating the transverse coordinates is $`\tau\,d\lambda`$. Two integrals of the same matter are

```math
\mathcal E_n=\int_I\tau \rho\,d\lambda,\qquad
\mathcal B=\int_I \tau E\,dx
=\int_I \frac{\rho}{2h}\,d\lambda
=\int_I(\Theta_x+h/2)\,d\lambda .
```

The last identity identifies the area-time energy with integrated expansion in this geometrically selected foliation. Large area-time energy need not mean large energy density measured locally. The expansion depends on the chosen congruence, while the area of the symmetry orbits picks out the normal used here.

For a scalar with $\Pi=\tau\phi_t$ and aperture charge $`Q=\int_I\Pi\,dx`$, Cauchy gives

$$
\mathcal E_n\ge\frac{Q^2}{2\tau\ell},\qquad
\mathcal B\ge\frac{Q^2}{2\tau w},
\qquad
\ell=\int_I d\lambda,\quad w=\int_I dx .
$$

Each holds for the scalar alone or if other contributions are nonnegative. The first equality requires constant normal velocity and no gradient, the second constant coordinate momentum density and no gradient. They coincide as profiles on a homogeneous slice. These bounds are for the post-preparation charge. If a field was already present, its original energy and the cross term both matter when comparing preparations.

**Can the interval reshape itself?** Keeping only $\ell$ and an upper bound $h_0$ on the two endpoint values of $h$, the [sharp local result](Edge.md) for positive stress with causal longitudinal flux gives

```math
\mathcal B\ge 2\left[\mathrm{arsinh}\, d-\frac{d}{1+\sqrt{1+d^2}}\right],
\qquad d=\frac{Q^2}{4\tau^2\ell h_0}.
```

This uses the momentum constraint as well as energy. The right side grows only logarithmically in $d$, but still diverges in the example here. Saturation requires permission to alter the coordinate aperture and develop a scalar gradient. A fixed exterior geometry on the unit circle may preclude this change.

## 2. Exact preparations with the same starting spatial metric

Use the classical clock $C=\ln t$, the real marker pair of [Writer §1](../Writer.md), and its circular or straight torus profile. Only these classical backgrounds are used. Write their homogeneous metric exponent as $A_0(t)$. More explicitly, let $u_s$ solve $u_s''+u_s'/t+k^2u_s=0$ with $k=2\pi$, $u_s(s)=1/k,\ u_s'(s)=0$. Put

```math
J_s(t)=\tfrac12\int_1^t r(u_s'^2+k^2u_s^2)\,dr,\qquad
A_0(t)=\frac14\log t+J_{1.15}(t)+
\begin{cases}
J_1(t)&\text{circle},\\
(t^2-1)/4&\text{line}.
\end{cases}
```

The two oscillators represent pairs of orthogonal sine and cosine profiles, with no net flux. For the line the last field winds once. In both cases $A_0$ increases, $A_0'=O(t)$ and $a=e^{A_0(\tau)}$ grows faster than any power of $\tau$ by the [free-mode bounds](../../R58/Reach/README.md).

Fix $\ell>0$, $T>0$, $\kappa\ne0$. For $\tau>\max(T,1.15)$ sufficiently large take

```math
w=\ell/a<1,\qquad q=\frac{\kappa}{\log(\tau/T)},\qquad
f_w(x)=w^{-1}g((x-x_*)/w).
```

Here $g$ is even, of unit integral, supported on $[-1/2,1/2]$, equal to $`g_*>0`$ on $[-1/4,1/4]$ and $`|g|\le g_*`$. Take the periodic translate and write $C_2=\int g^2$. Add one free canonical scalar, initially

$$
\phi(\tau,x)=0,\qquad \Pi(\tau,x)=q f_w(x).
$$

Keep every original field and velocity and $A(\tau,x)=\log a$. Since $\phi_x=0$ the added flux vanishes. Both the local and integrated momentum constraints are satisfied. The energy constraint determines a new $A_t$. Free wave evolution and the metric quadrature then give a solution on each finite future interval. The comparison solution has the added scalar blank forever.

The exact changes on the initial slice are

```math
\Delta\mathcal E_n=\frac{q^2 C_2}{2\tau\ell},\qquad
\Delta\mathcal B=\frac{a q^2 C_2}{2\tau\ell},\qquad
\Delta\Theta_x(x_*)=K=\frac{a q^2g_*^2}{2\tau\ell^2}.
```

The normal cost tends to zero, while the last two quantities diverge. The normal energy density increment is at most $`q^2 g_*^2/(2\tau^2\ell^2)`$. This is a local disturbance to the initial expansion, with $\Delta\Theta_x$ zero outside the interval. The two normal derivatives of the spatial metric cannot be matched across this preparation without changing the matter or adding an appropriate source.

A nonblank homogeneous scalar $\Pi=P_0$ can be compared in the same way provided it is included in its baseline geometry. The area-time cost then adds $P_0q/\tau$ to the displayed change, the normal cost adds $P_0q/(a\tau)$ and the central expansion change adds $`P_0qg_*/(\tau\ell)`$. The remaining calculations take the initially blank case.

## 3. A proper-time obstruction even at small curvature

In the diamond $`|x-x_*|+|t-\tau|\le w/4`$ the initial velocity is constant on its domain of dependence. By uniqueness,

```math
\phi=\Pi_*\ln(t/\tau),\qquad A=A_0(t)+D\ln(t/\tau),\qquad
\Pi_*=qg_*/w,\qquad D=\Pi_*^2/2=a\tau K .
```

At the center $A_x=0$ and the fixed-coordinate observer is geodesic. Consider a light ray starting at proper distance $d\le\ell/4$ on the initial slice and moving longitudinally toward the center. It is the fastest possible signal from that point, arriving at $t=\tau+d/a$. For $w/4\le\tau$ the elapsed central proper time satisfies

$$
s_+(d)=\int_\tau^{\tau+d/a} e^{A_0(t)}(t/\tau)^D dt
\ \ge\ \frac2K\big(e^{Kd/2}-1\big).
$$

Use $\ln(1+y)\ge y/2$ for $0\le y\le1$ and monotonicity of $A_0$. Integrating only the second half also gives $s_+(\ell/4)\ge(\ell/8)e^{K\ell/16}$. Without the added field the elapsed time tends to $d$, since $A_0$ varies by $O(\tau w)$ over the crossing.

Thus for any fixed proper waiting budget $s$, at sufficiently late preparation the accessible radius **on the initial slice** is at most $2\ln(1+Ks/2)/K\to0$. This is a finite-time obstruction. Each individual future crossing occurs at finite proper time. No event horizon is asserted.

### What a local curvature measurement would see

In the orthonormal normal frame the independent Riemann components, up to index symmetries and exchange of $y,z$, are $e^{-2A}$ times

```math
\begin{array}{c|c}
nxnx & -A_{tt}+A_{xx}\\
nyny & 1/(4t^2)+A_t/(2t)\\
xyxy & A_t/(2t)\\
nyxy & A_x/(2t)\\
yzyz & 1/(4t^2)
\end{array}
```

These follow by differentiating the metric, or using the transverse radius $\sqrt t$ and its covariant Hessian in the $(t,x)$ metric. The Einstein equations give $|A_{tt}-A_{xx}|\le E+1/(4t^2)$ and $|A_x|\le tE$. The wave equations do not change for the unperturbed fields. In particular $A_t=A_0'+t(\phi_t^2+\phi_x^2)/2>0$, so $e^{-2A}\le a^{-2}$ throughout the future.

Both free null derivative norms of $\phi$ are bounded by $`|\Pi_*|/\tau`$ by [characteristic comparison](../../R58/Gate/README.md). Each background pair obeys $(u_s'^2+k^2u_s^2)'=-2u_s'^2/t$, and the line has unit squared spatial gradient. Thus every displayed curvature component for $t\ge\tau$ is bounded in magnitude by

```math
a^{-2}\big[2+(\Pi_*/\tau)^2+2/\tau^2\big]\longrightarrow0.
```

The small curvature and large extrinsic expansion are consistent. In this geometry a large $\Theta_x$ enters the constraint multiplied by the very small transverse rate $h$. The statement concerns the indicated frame and curvature invariants formed from it. It does not bound covariant derivatives of curvature or all boosted frames.

### Why this cannot just be a free continuation from a quiet past

Continue the **same** Cauchy data backward by the free equations to $t_-=\tau-w/4>1.15$. The central proper time back to this point is less than $1/K$, since $A_0(t)\le A_0(\tau)$ and $\ln(1-y)\le-y$. The scalar curvature is $R=e^{-2A}(|\Phi_x|^2-|\Phi_t|^2)$. At $t_-$ the background squared spatial gradients sum to at most two. When $`|\Pi_*|\ge2\tau`$ the center satisfies

```math
R(t_-,x_*)\le-\frac12\left(\frac{\Pi_*}{a\tau}\right)^2\exp(K\ell/2).
```

Its magnitude diverges along the family. This excludes a uniformly curvature-bounded free prehistory even over a fixed short past proper duration. A real interaction preparing the data would change the equations during preparation. The backward argument does not exclude all such interactions.

## 4. What reaches the rest of the torus

Set $B=A-A_0$ with $B(\tau,x)=0$. Then

$$
B_t=t(\phi_t^2+\phi_x^2)/2,\qquad B_x=t\phi_t\phi_x .
$$

The change vanishes outside the causal future of the preparation, and $B$ is nondecreasing along every future causal path. The ordinary wave energy $E_\phi=\int(\phi_t^2+\phi_x^2)dx/2$ obeys $E_\phi'=-\int\phi_t^2 dx/t\ge-2E_\phi/t$. Consequently the coordinate mean of $B$ increases at least as fast as $\tau\Delta\mathcal B/t$. Every point a half-period earlier can send a causal signal to the current station. For all $x$ and $t\ge\tau+1/2$,

$$
B(t,x)\ge\overline B(t-1/2)\ge
\tau\Delta\mathcal B\ln\left(\frac{t-1/2}{\tau}\right).
$$

This becomes large already at $t=\tau+1$ as $\tau$ increases. The statement is in area time. It is compatible with the proper-time delay just proved.

There is also a precise lasting change. For fixed preparation time $\tau$ put $u=\sqrt t(\phi-q\ln(t/\tau))$. It has zero mean. Its transformed energy obeys

$$
\mathcal F=\int (u_t^2+u_x^2+u^2/(4t^2))dx,\quad
\mathcal F(\tau)=q^2(C_2/w-1)/\tau,\quad
\mathcal F'=-\int u^2dx/(2t^3).
$$

By the lowest nonzero Fourier frequency $2\pi$,

$$
e^{-1/(16\pi^2\tau^2)}\mathcal F(\tau)
\le\mathcal F(\infty)\le\mathcal F(\tau).
$$

The same calculation as in [the earlier mean identity](../../R57/Late/README.md) gives

```math
\overline B(t)=\frac{q^2}{2}\ln(t/\tau)
+\frac{t\mathcal F(t)-\tau\mathcal F(\tau)}2
-\frac{\int u^2\,dx}{4t}.
```

The oscillation about the mean is bounded by half the spatial total variation, at most $t E_\phi(t)/2$. This is bounded for fixed $\tau$, since $`2t E_\phi=q^2/t+\mathcal F-\int u_tu\,dx/t`$. Therefore $B/t\to\mathcal F(\infty)/2$ uniformly. This linear slope increment grows without bound as the preparation is moved later. At fixed $\tau$ it changes the leading linear coefficient in the circle geometry and remains subleading to the quadratic growth in the line geometry. Exchanging the two limits would change the question.

## 5. What can be traded away

At fixed $\ell$, bounding the area-time increment for this profile forces $|q|=O(\sqrt{\tau w})$. Then $q\log(\tau/T)\to0$ and the kick is much weaker than the fixed nonzero read scale. Keeping $q=\kappa/\log(\tau/T)$ and allowing the aperture to grow instead requires at least $w\gtrsim1/(\tau\log^2(\tau/T))$ for bounded area-time cost, so the required proper length grows rapidly. The [edge relaxation](Edge.md) gives a third option, with a changed geometry and footprint. It cannot retain a bounded integrated expansion at the original proper length and exterior transverse rate.

These statements concern one scalar and this class of momentum profiles. A bound on a detector's squared commutator, the change of the physical stress in a conditional branch, and the work of building and operating a detector are different inputs. No dynamics for a measuring device or a quantized source of gravity has been inserted.

## Reproduction

The examples use $T=3$, $\kappa=\ell=1$ and $`g_*=4/3`$. On $1/4<|x|<1/2$ take $g(x)=(4/3)[1-B_7(4|x|-1)]$, with $B_7(s)=35s^4-84s^5+70s^6-20s^7$. Outside the support set $g=0$. The plateau and ramp give $C_2=14464/11583$.

| Geometry at $\tau=12$ | Normal increment | Area-time increment | Central expansion change | Lower bound on $\ln s_+(\ell/4)$ |
|---|---:|---:|---:|---:|
| Circle | 0.02707 | 7,609 | 10,832 | 674 |
| Line | 0.02707 | $9.878\times10^{16}$ | $1.406\times10^{17}$ | $8.78\times10^{15}$ |

Entries are rounded, with the final column rounded down. [The script](check.py) uses Python 3 and python-flint 0.9.0 with 512-bit Arb enclosures. Run `python check.py` with assertions enabled. [The transcript](results.txt) includes three preparation times for each profile. To compute $J_s$ use the change from $1$ to $t$ of $(t^2(u_s'^2+k^2u_s^2)+t u_s u_s')/2$, whose derivative follows from the oscillator equation. The Bessel representation of $u_s$ is the [earlier pair formula](../../R58/Gravity/Survival.md) with center $s$. Logarithms of the wait and past-curvature bounds avoid taking exponentials of extremely large arguments.

For the geometric inequality, run `lean -DwarningAsError=true Edge.lean` with Mathlib. [The log](Lean-log.txt) lists dependencies for four statements. The aperture matching and the time evolution in this note are analytic proofs.
