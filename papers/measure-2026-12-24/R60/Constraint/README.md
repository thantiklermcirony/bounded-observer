# What geometry could carry the outgoing pulse?

[Work calculation](../Work.md) · [Isolated solution and its critical strength](Isolated.md) · [Numerical checks](check.py) · [Results](results.txt) · [Lean](Constraint.lean) · [Log](Lean-log.txt)

The two-cube read leaves a concentrated stress near the spatial transitions of the switch. A local gravitational calculation and a global one give different answers to the question of how small a perturbation it makes.

* **Isolated laboratory.** For an explicit smooth switch at unit gain in the late loop limit, there are exact asymptotically Euclidean, maximal Einstein initial data carrying the classical pulse profile, including its momentum. The conformal length factor is below $1.009$. The gravitational energy measured at infinity is within 3% of the flat pulse energy. This branch has a finite critical strength.
* **The actual long torus.** At either late background, no uniformly small conformal adjustment at fixed background expansion can accommodate even a fixed positive amount of localized additional energy under the hypotheses below. Changing just the constant expansion still fails if the total integrated matter and shear budget stays bounded. The long direction matters.
* **Winding at fixed gain.** The strength in [Work](../Work.md) diverges. Already on a fixed proper chart a bounded trace of the expansion and bounded conformal factor cannot accommodate this family in the positive classical model.

These statements concern constraints on **one spacelike slice**. A difference of stress expectations is not an absolute gravitational source. We give an explicit classical completion and a separate necessary condition for other sources, including signed ones. We have not solved semiclassical evolution through the switch.

## 1. The three-dimensional source

Write $u=W(0,X)$, $v=W_s(0,X)$ from the flat response in [Work §2](../Work.md). In particular, with $D=\sqrt{-\Delta}$,

```math
u=\int p(s)\cos(sD)h\,ds,\qquad
v=\int p(s)D\sin(sD)h\,ds .
```

The formulas follow by integrating the retarded solution for $p'(s)h$ by parts. Fix the squared amplitude $\lambda>0$. The comparison suggested by the leading stress is $\lambda=g^2 C_\tau$ with $C_\tau=C_P+\eta A(\tau)/(\pi\tau H^2)$ as in Work. For prescribed **classical** data choose

```math
\gamma_{ij}=\psi^4\delta_{ij},\qquad
\phi=\sqrt\lambda\,u,\qquad
\sqrt{\det\gamma}\,n\phi=\sqrt\lambda\,v .
```

Here $\psi>0$ and $n$ is the future unit normal. These are coordinates in the unperturbed proper chart. The new proper lengths differ by $\psi^2$. Holding canonical momentum density fixed is a choice. In units $8\pi G=1$ the scalar contributes

$$
2\rho_\phi=\lambda(\psi^{-12}v^2+\psi^{-4}G),\qquad
T_{ni}=\lambda\psi^{-6}j_i,\qquad
G=|\nabla u|^2,\quad j=v\nabla u .
$$

At $\psi=1$ this is exactly the classical stress with coefficient $\lambda$. Its total momentum vanishes because both $u,v$ come from the same real $h$ by commuting self-adjoint Fourier multipliers that commute with the skew derivative. The local momentum generally does not vanish. These data include gradients in all three directions.

For the two cubes at separation four the two signed components of $u$ have disjoint supports. Each is constant of magnitude one on the ball of radius $r=0.85$ about its center, since the initial plateau extends $0.6$ beyond a unit cube and the pulse travels at most $0.25$. Each vanishes outside radius $R=2.12>\sqrt3/2+1.25$. These enclosing balls can overlap. The actual supports lie in disjoint $1.25$-neighborhoods of the cubes. Both are within radius five of their midpoint. Along each ray of each component, Cauchy with weight $s^2$ gives $\int_r^R |\partial_s u_{\rm component}|^2s^2ds\ge(1/r-1/R)^{-1}$. Integrating directions and adding the disjoint contributions gives

```math
\int G\,d^3X\ge\frac{8\pi}{1/r-1/R}>35.6,\qquad
E_h=\tfrac12\int(G+v^2)>17.8 .
```

This strengthens the segment estimate for precisely the specified two plateaus. It needs neither a radial switch nor a sign assumption on the time profile.

## 2. A constraint test that allows negative contributions

Use the expansion tensor $\Theta=\frac12\mathcal L_n\gamma$, its trace $\theta$, and its traceless part $\sigma$. In our sign convention the two constraints are

```math
R_\gamma+\tfrac23\theta^2-|\sigma|_\gamma^2=2\rho,\qquad
\nabla_\gamma^j\sigma_{ij}=\tfrac23\partial_i\theta+T_{ni}.
```

Write $`F=|\sigma|_\gamma^2+2\rho`$ for **all** sources. Since $R_\gamma=-8\psi^{-5}\Delta\psi$ the energy equation is $-8\Delta\psi=\psi^5(F-2\theta^2/3)$. Multiply by $f^2/\psi$ and integrate by parts. For a smooth compactly supported test, or any periodic test on the torus,

$$
\boxed{\quad
\int F\psi^4 f^2+8\int|\nabla f-f\nabla\log\psi|^2
=8\int|\nabla f|^2+\tfrac23\int\theta^2\psi^4 f^2 .
\quad} \tag{1}
$$

Integrals here use the reference Cartesian volume. Lipschitz tests follow by approximation. This is an equality with signed matter. For the classical completion with other energy densities nonnegative the first term is at least $\lambda\int G f^2$. No prescription for the momentum can evade this necessary condition.

For example take $f=1$ through radius five, linearly tapering to zero at radius ten. Direct integration gives $\int|\nabla f|^2=4\pi(10^3-5^3)/75$. For bounded $\psi$ and bounded $|\theta|$ on this fixed ball the right side is bounded independently of the size of the rest of the space. Thus the positive pulse with $\lambda\to\infty$ cannot fit there with these bounds. In a different source model it suffices that the actual $\int F\psi^4 f^2$ diverge. It is not sufficient that one signed *difference* term diverge while the rest is left unspecified.

## 3. Why the large torus gives a stronger obstruction

The [writer](../../R59/Writer.md) has Cartesian periods $(a,\sqrt\tau,\sqrt\tau)$ on the end slice, with $a=\exp A(\tau)$, volume $V=a\tau$, and $a/\tau\to\infty$. Its trace of expansion is $\theta_0=(A'(\tau)+1/\tau)/a$. Thus $\theta_0^2 V\to0$. Use this flat rectangular torus as reference and take sufficiently late times so the source ball fits.

Set $m=\lambda\int G>0$, or any fixed positive lower bound on it. The following estimates assume $F\psi^4\ge\lambda G$. They also admit a lower bound after integration against each stated test.

**Fix the trace.** With $f=1$ in (1), if $|\theta|\le|\theta_0|$ everywhere then

```math
\frac{\mathrm{Vol}_\gamma}{V}
=\frac{\int\psi^6}{V}
\ \ge\
\left(\frac{3m}{2\theta_0^2 V}\right)^{3/2}.
```

This follows by Hölder on $\int\psi^4$. It precludes even bounded relative volume at the original expansion. Maximal data $\theta=0$ on this torus are immediately excluded.

**Allow the trace to change.** Let $`f=(1-|X_1|/L)_+`$ in the long direction, centered on the source, constant across each transverse torus. Take $L=64\tau/m$, using a fixed lower bound $m$, so eventually $`40\le L<a/2`$. The square of the test is at least $(7/8)^2$ on the support. Its Dirichlet integral is $2\tau/L$ and its squared norm is $2\tau L/3$. Put $X_{\max}=\sup_{\rm slab}|\theta|\psi^2$. Then

$$
(7/8)^2m\le16\tau/L+(4/9)X_{\max}^2\tau L,
\qquad
X_{\max}>m/(8\tau). \tag{2}
$$

The trace must change somewhere in that slab if $\psi$ is uniformly bounded. This is a necessary local comparison, not an assertion that the distant metric changes instantaneously.

**Constant mean curvature even with a freely chosen value.** Suppose $`0<c\le\psi\le C`$ uniformly and $\theta$ is spatially constant. Integrating the original equation for $\Delta\psi$ and using (2) now gives

```math
\int F\psi^5=\tfrac23\theta^2\int\psi^5
>\frac{c^5}{96 C^4}\,m^2\frac a\tau . \tag{3}
```

The two-sided bounds on $\psi$ imply the same divergence for the integral in physical volume when $F\ge0$. For a fixed-strength source, any bounded total budget for matter and shear is incompatible with (3). On winding, the reference $\lambda$ itself grows only polynomially up to logarithms. A fixed lower bound on $m$ still forces exponential growth on the right.

This is the difference between a local approximation to the metric coefficients and a global solution of the constraints. For scale, substitute the winding geometry at $\tau=100$, $\psi\le2$ and $m=35(0.000854)^2$. Then (2) requires some $|\theta|>7.9\times10^{-9}$ while $|\theta_0|<10^{-700}$. This uses the exact classical surrogate at that coefficient. No finite-time convergence rate for the quantum stress at $\tau=100$ is inferred.

### The momentum equation does not supply the missing budget for free

For clarity, on a constant-mean-curvature slice keep the background homogeneous trace-free tensor $\sigma_0$ in conformal coordinates and take

```math
\sigma_{ij}=\psi^{-2}(\sigma_0+\lambda\mathcal L W)_{ij},
\quad (\mathcal L W)_{ij}=\partial_i W_j+\partial_j W_i-\tfrac23\delta_{ij}\mathrm{div}\, W,
\quad \Delta W+\tfrac13\nabla\mathrm{div}\, W=j .
```

The divergence of this covariant tensor is $\psi^{-6}\lambda j_i$ by tracelessness and the conformal connection. All original fields have zero total flux pointwise when evaluated with the same coordinate fields and momentum densities, since the sum is rescaled by $\psi^{-6}$. The new force has zero integral, so periodic inversion on the nonconstant Fourier modes is possible.

There is a uniform bound on $\int|\mathcal L W|^2$. With Fourier coefficients normalized by $V^{-1}$ and wave vectors $k$, integration by parts or the inverse symbol gives

$$
\int|\mathcal L W|^2\le2V\sum_{k\ne0}|\widehat j(k)|^2/|k|^2.
$$

For $|k|\ge1$ use Parseval. For $0<|k|<1$ subtract the constant Fourier kernel and use the radius-five support to get $`|\widehat j(k)|\le5|k|\|j\|_1/V`$. There are at most $(1+1/\pi)^3V$ such modes because all periods exceed one. Thus the bound is independent of the aspect ratio.

The initial homogeneous shear and matter in Writer have integrated squared shear and energy $O(\theta_0^2V)$ by their flat-slice constraint. Bounded conformal rescalings preserve these orders. Our pulse, its momentum correction and any extra bounded squared-norm transverse traceless data therefore give $\int F\psi^5=O(1+\lambda+\lambda^2)$. This contradicts (3) on both late families. The result rules out this natural constant-mean-curvature completion, **including** its nonzero longitudinal and transverse momentum response.

### Scope and alternatives

A nonconstant trace, an unbounded conformal distortion, changing the conformal class, or a different total matter and shear budget changes the problem. [Explicit nonconstant expansion](Counterbranch.md) gives a solution with an extended dust distribution. [Two preparations](../Reserve/README.md) can even share the entire initial stress. The isolated solution in [Isolated](Isolated.md) uses a boundary condition at spatial infinity. There the boundary term carries the gravitational mass. A periodic slice has no such boundary.

One can apply (1) directly to a proposed total semiclassical source without assigning it free scalar data. For example suppose $c\le\psi\le C$, the normal energy increment on a fixed chart divided by $\lambda$ converges uniformly there to $(G+v^2)/2$, vanishes outside the chart, and all other negative terms have weighted integral $o(\lambda)$ in the tests. Then $\int F\psi^4 f^2$ is at least $c^4\lambda\int (G+v^2)f^2-o(\lambda)$ for the nonnegative tests used here. This suffices after reducing $m$ by a fixed factor. These are **additional hypotheses** about the actual source in the changed metric. [Work](../Work.md) computes a difference on a prescribed background. It does not establish the extra hypotheses, control the stress of the actuator or solve the quantum gravitational problem.

## Reproduction

Run `python check.py` with Python 3, assertions enabled, for [rational checks](results.txt) of the profile, torus example and isolated bounds. Standard $3.14<\pi<22/7$ enclosures are used. Run `lean -DwarningAsError=true Constraint.lean` with Mathlib for [five statements](Constraint.lean) covering the conformal weights, square identity, inequalities (2) and (3), and the spectral bound. [Compiler log](Lean-log.txt). Integration by parts, Fourier bounds and existence theory are written arguments. No numerical constraint solve is required.
