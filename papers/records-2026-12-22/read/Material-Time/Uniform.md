[All studies](../../ORDER.md) · [Original source](../../collection/Material-Time/Uniform.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A uniform bound for the linearized material evolution

[Guide](README.md) · [Response](Response.md) · [Joint limit](JointLimit.md) · [Reduced Hamiltonian](Reduction.md)

Let $P_N$ retain the real orthonormal Fourier modes with $`|n|_\infty\le N`$ on the period-48 torus. Use the Euclidean norm of **unscaled canonical coefficients**, with the Frobenius norm for symmetric tensors. Let $S_{N,H}(s,t)$ be the two-time linearized propagator of the unperturbed reduced Hamiltonian along the homogeneous orbit. On $0\le s,t\le8$ and for all sufficiently large $N$, taking $H=1/N$ gives

```math
 \boxed{\ \|S_{N,H}(s,t)\|\le C N^7,\qquad
          d_{N,H}/d_*=1+O(N^{-1}).\ } \tag{1}
```

Here $`d_*=H^3 d_m(7)/(8\pi)`$ is signed. The bounds hold for both mass designs. The same gain estimate works for observation at the central point with the specified time pulse. Constants are independent of $N,H$ in the indicated ranges. No small exponent is claimed to be optimal.

## 1. Transport the perturbation through harmonic coordinates

First allow $`0<H\le H_0`$ independently of $N$, with $H_0$ small. The scale factor $A$, its inverse and each fixed number of derivatives are uniformly bounded on the slab by its equation in [Reduction](Reduction.md). The background has $q=A^2I$, $\pi^{ij}=O(H^{-1})$, $K_{ij}=O(H)$, $P_T=1$, $P_S=\sqrt2$, $P_a=0$ and $\Delta=2$. The metric and active clock block is spatially translation invariant. Its evolution at a retained mode is the same before and after projection.

Launch a unit perturbation of this block at any time $t$ and wave vector $\xi=2\pi n/48$. Write $r=1+|\xi|$. Reconstruct the reference momenta by the solved constraints. The needed estimates are
$$
 |\delta P_a|\le C H^{-1}r,\qquad
 |\delta P_S|\le C H^{-2}r^2,\qquad
 |\delta K_{ij}|\le C(H^2|\delta\pi|+H|\delta q|).
$$
Indeed the momentum constraint differentiates the metric and its momentum once. The connection variation multiplies the background momentum. In $\Delta$ the curvature term is $v^2\mathcal R/H^2$, the gravitational kinetic term is quadratic in $\pi q$ with factor $-4H^2$ and the squared rod momentum has zero first variation. Finally invert $\pi^{ij}=v(K^{ij}-q^{ij}K)/(2H^2)$.

Use a harmonic spacetime chart with the original spatial coordinates on this launch slice and with unperturbed lapse and shift there. Prescribe the reconstructed geometric data, including scalar normal derivatives. The initial time derivatives of the spatial metric follow from $K$ and those of lapse and shift follow from harmonic gauge. The latter solve algebraic equations with uniformly invertible coefficients involving at most first metric derivatives. For the vector $u$ of harmonic metric and controller perturbations set
$$
 E=|u'|^2+(1+A^4|\xi|^2)|u|^2 .
$$
The preceding bounds give $E(t)^{1/2}\le C H^{-2}r^2$. In geometric variables the harmonic Einstein equations have the matter multiplier $8\pi G=H^2$ and no inverse powers of $H$. The linearized equations have principal part $u''+A^4|\xi|^2u$ and lower terms bounded by $C(|u'|+r|u|)$. Thus $|E'|\le C E$ by cancellation of the principal terms, uniformly also at zero frequency. The harmonic constraint propagation argument of [Response](Response.md) applies at each $H>0$.

To return to material coordinates subtract the Lie derivative of the background along $(\delta S/\sqrt2,\delta\mathbf R)$ in harmonic coordinates. This displacement vanishes on the launch slice, so the induced data, including momenta formed with the transformed normal, agree there. We need at most two derivatives of the displacement for the transformed metric and its first derivatives. Mixed derivatives cost at most $r E^{1/2}$ and the wave equations give the same bound for second time derivatives. Hence the recovered spatial metric, extrinsic curvature and active clock data in geometric variables have perturbations bounded by $C H^{-2}r^3$. Conversion back to canonical momenta costs at most $C H^{-2}$. By equivalence of the smooth gauge equations and uniqueness of the mode ODE, the canonical block therefore has propagator bound

```math
 \|S^{\rm geom}_H(s,t;\xi)\|\le C H^{-4}r^3 . \tag{2}
```

This estimate includes backward propagation.

For the independent signal and probe block, write $U$ for the field perturbation. Its projected equation is
$$
 U''-A^4\nabla^2 U+A^6 P_N(A_{\rm mat}U)=0,\qquad \Pi=U'.
$$
The wave energy with an added $L^2$ position norm grows by at most a fixed factor on the slab since $P_N$ is orthogonal and the matrix is bounded. Converting unit canonical data to this energy norm costs $C(1+N)$, and conversion back costs a constant. The blocks decouple because the potential is quadratic in $U$ and the background multiplet vanishes. Taking the maximum of this bound and (2) over retained frequencies gives the first assertion of (1). No mode count multiplies the norm of a direct sum.

## 2. Uniform control of the quadratic source

Write $`\|\cdot\|_j`$ for the spatial $H^j$ norm, applied to all components. Let $u_N,u_\infty$ now denote the signal and probe **phase vectors** from unit constant signal position and zero other data. For every pair of nonnegative integers $j,M$,

```math
 \sup_s\big(\|u_N\|_j+\|u_\infty\|_j\big)\le C_j,\qquad
 \sup_s\|u_N-u_\infty\|_j\le C_{j,M}N^{-M}. \tag{3}
```

Indeed the wave energy estimate commutes with spatial derivatives up to products with smooth matrix coefficients uniformly bounded at each order. Projection commutes with these derivatives. The equation for the projected difference has forcing from the omitted Fourier tail of $U_\infty$ times the matrix. Applying the bounds at sufficiently many higher orders gives (3).

Put $`\mathcal B_H=\tfrac12 D^2 X_{\mathcal H}(z_*)`$ for the second derivative of the continuum Hamiltonian vector field at the homogeneous orbit. For $j\ge2$ a sufficient estimate is

```math
 \|\mathcal B_H[f,g]\|_j
 \le C_j H^{-6}\|f\|_{j+4}\|g\|_{j+4}. \tag{4}
```

For verification, view the reduced density as a function of the canonical variables and their spatial derivatives through order two. Each of the first three derivatives of $\Delta$ in these arguments is $O(H^{-2})$ on the orbit, also after any fixed spatial differentiation of its coefficient functions. In particular each factor in the squared momentum constraint contains at most one background $\pi$, and the curvature term already exhibits its only inverse power $H^{-2}$. Since $\Delta=2$, three derivatives of its square root cost at most $C H^{-6}$. Forming the functional derivative integrates by parts at most twice. Thus at most four derivatives fall on either input and $H^j$ is a product algebra for $j\ge2$. This proof only uses the density near the orbit, where any chart cutoff equals one.

## 3. Divide by the small calibrated gain

Let $w_N,w_\infty$ denote the coefficient of the squared initial signal amplitude in the reduced trajectories. Both have zero initial data and only the geometric block is driven at this order. The forcing difference
$$
 P_N\mathcal B_H[u_N,u_N]-\mathcal B_H[u_\infty,u_\infty]
$$
has norm at order $j$ bounded by $C_{j,M}H^{-6}N^{-M}$ by (3)–(4), splitting off the omitted tail of the smooth continuum forcing. Since the geometric block commutes with projection, both coefficients can be evolved with the same full Fourier propagator after extending the finite vector by zero. Equation (2) spends three derivatives. Duhamel's formula therefore gives

```math
 \sup_s\|w_N-w_\infty\|_j\le C_{j,M}H^{-10}N^{-M}\qquad (j\ge2).
```

Point evaluation is continuous at $j=2$ in three spatial dimensions. This bounds the gain error uniformly also for nonnegative spatial weights of unit mass. The comparison uses the actual projected Hamiltonian. It does not assume an exact local conservation law for projected products.

By [Response, section 3](Response.md), $`d_H/d_*=1+O(H)`$ on the continuum slab and $`|d_*|`$ is a nonzero constant times $H^3$. Thus

```math
 \left|\frac{d_{N,H}}{d_*}-1\right|
 \le C H+C_M H^{-13}N^{-M}.
```

At $H=1/N$ even $M=15$ puts the second term at order $N^{-2}$. This proves (1). Only the linearized propagator and the specified second variation have been estimated here. The quantum and nonlinear remainder estimates are separate steps in the [joint limit](JointLimit.md).
