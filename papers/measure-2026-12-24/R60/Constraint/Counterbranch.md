# A torus solution with ordinary compensating matter

[Constraint bounds](README.md) · [Smooth pulse](Isolated.md)

**The constant-mean-curvature hypothesis matters.** Keep the long writer torus and add the full three-dimensional classical pulse, including its flux. For the smooth shape in [Isolated §3](Isolated.md) and any fixed $0<\lambda\le1/4000$, all sufficiently late slices admit smooth Einstein initial data with

```math
1\le\psi<1.02,\qquad
\sup|\theta-\theta_0|=O(1/\tau),\qquad
\int(\rho+|\sigma|_\gamma^2)\,dV_\gamma=O(1).
```

Here $\gamma=\psi^4\delta$. All matter has positive energy and causal flux. The trace varies in space. Its maximum change tends to zero, but is very large compared with the original $O(\mathrm{poly}(\tau)/a)$. The order $1/\tau$ matches the lower bound in [equation (2)](README.md) at fixed nonzero strength.

The price is a specifically prepared distribution of moving dust and a change of expansion extending across the transverse torus and far along it. These are alternative Cauchy data, without a protocol for a local switch to create this surrounding matter.

## 1. Balance the scalar curvature on the torus

Use the Cartesian periods $(a,\sqrt\tau,\sqrt\tau)$ and the notation of the constraint bounds. Write $x=X_1$. Put

$$
f=3\lambda(v^2+G),\qquad M=\int f\le0.30,\qquad R=\tau/10 .
$$

Center the long coordinate at the first moment of $f$. The pulse stays in a fixed bounded region. Choose a smooth even function $d$ of integral one, $0\le d\le1$, supported on $1/4<|z|<1$. For example smooth a normalized uniform density on $0.30\le |z|\le0.95$ by a nonnegative even mollifier of radius $0.01$. Define a compensating curvature term

$$
q(x)=\frac{M}{\tau R}d(x/R),\qquad -8\Delta\psi=f-q .
$$

Both terms have the same integral. The negative term is **spatial curvature**, not a negative matter density. We next choose the additive constant so that the elliptic solution has the promised bounds.

Let $\bar f$ be the transverse average. The long component $b$ solves $-8b''=\bar f-q$ and can vanish identically outside $[-R,R]$ because the zeroth and first moments of the right side vanish. For sufficiently large $\tau$ the source $f$ lies in $`|x|<R/4`$. On each interval $R/4\le|x|\le R$ the function $b$ is convex with zero exterior value and slope. On $|x|\le R/4$ it is concave because $q=0$ there. Hence $0\le b\le M/40$, using $|b'|\le M/(8\tau)$ across length $2R$.

Let $z$ be the solution of $-8\Delta z=f-\bar f$ with zero transverse mean. Uniformly on a centered fundamental tile,

```math
z=P f+o(1),\qquad P f(X)=\int_{\mathbb R^3}\frac{f(Y)}{32\pi |X-Y|}\,dY ,
```

using one copy of $f$ on the right. To verify this, write $`z=\tfrac18\int_0^\infty e^{s\Delta}(f-\bar f)\,ds`$. For fixed $s$ the Gaussian image sum converges uniformly on the tile after convolution with the bounded-support source, since all noncentral images recede. The subtracted average vanishes uniformly. For $s\le1$ the sup norm is bounded by $`2\|f\|_\infty`$. For $1\le s\le\tau$ the three circle heat kernels give a bound $C M s^{-3/2}$, using $`\|K_L(s)\|_\infty\le 1/L+1/\sqrt{4\pi s}`$ from their Fourier sums. For $s\ge\tau$ the transverse nonconstant Fourier sum gives a bound $C M\tau^{-3/2} e^{-4\pi^2s/\tau}\le C' M s^{-3/2}$. These integrable bounds justify the uniform limit. Integrating the free heat kernel gives $P$.

The [potential estimate](Isolated.md) gives $`\|P f\|_\infty\le3\lambda(450)/36\le3/320`$. Set $\delta_\tau=\sup|z-P f|$ on the tile and $\psi=1+\delta_\tau+b+z$. Then
$$
1\le\psi\le1+3/400+3/320+2\delta_\tau<1.02
$$
eventually. The argument also works for the varying late loop strength converging to a positive value below $1/4000$, since $f$ simply scales with $\lambda$.

## 2. Satisfy both Einstein constraints exactly

Retain the original background fields and coordinate momentum densities on this slice. Their total flux still vanishes pointwise and their density $\rho_b$ can only decrease for $\psi\ge1$. Keep the homogeneous trace-free tensor in conformal form $\sigma=\psi^{-2}\sigma_0$. Its physical divergence is zero and its squared norm decreases. Thus $`2\rho_b+|\sigma|_\gamma^2\le(2/3)\theta_0^2`$ by the original flat constraint. The original trace $\theta_0$ is positive.

Now prescribe a smooth periodic additional expansion,
$$
L=\tau/\sqrt{10M},\quad d_a(x)=\frac a\pi\sin(\pi x/a),\quad
k(x)=\frac2{\sqrt{L^2+d_a(x)^2}},\qquad \theta=\theta_0+3k .
$$

Only $d_a^2$ enters the metric data. We have $|k'|\le k^2/2$. On the support of $q$, $q\le1/L^2$ and $R^2/L^2=M/10\le0.03$, hence $q\le k^2/2$ everywhere.

Add the prescribed wave $\phi=\sqrt\lambda u$, $`\sqrt{\det\gamma}\,n\phi=\sqrt\lambda v`$. Its normal flux covector is $j_\phi$. Since $1\le\psi\le2$,

```math
2\psi^5(\rho_\phi+|j_\phi|_\gamma)
=\lambda(\psi^{-7}v^2+\psi G+2\psi^{-3}|v|\sqrt G)\le f .
```

Define the remaining energy and flux by the constraints,

```math
2\rho_d=\psi^{-5}(f-q)+\tfrac23\theta^2-|\sigma|_\gamma^2-2\rho_b-2\rho_\phi,
\qquad j_d=-2\,dk-j_\phi .
```

The crucial check is that these are admissible matter. The preceding estimates give

```math
2(\rho_d-|j_d|_\gamma)
\ge6k^2-4\psi^{-2}|k'|-\psi^{-5}q
\ge\tfrac72 k^2>0 .
```

They are realized by smooth pressureless dust with spatial velocity $-j_d^\sharp/\rho_d$ relative to the normal and positive rest density $`\rho_d(1-|j_d|_\gamma^2/\rho_d^2)`$. The sign convention is $j_i=T_{ni}$. This completes both constraints with no omitted momentum source.

## 3. The budget and the boundary of the result

Since $|d_a(x)|\ge2|x|/\pi$ on the centered period,

```math
\int k^2\,d^3X\le 2\pi^2\tau/L=2\pi^2\sqrt{10M}.
```

Together with $\theta_0^2 a\tau\to0$, $\int f=M$ and bounded $\psi$, the constraints give the stated uniform physical budget. The scale of the peak change is exactly $6/L$. No cancellation by negative-energy matter, singular shell or boundary at infinity is used.

A strictly local change with the exterior held fixed would be a different problem. This solution uses a large surrounding region, adjusts the expansion rather than maintaining a constant trace, and gives the dust momentum opposing the pulse where required. It cannot cover the divergent winding strength by these estimates. It proves no common-past preparation, persistence against dust caustics, or semiclassical gravitational response.
