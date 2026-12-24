[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R110/Collision/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Two returning field excursions leave a gravitational difference

[R110](../README.md)

**Result.** Two initially separated packets each take a field away from its stored value and back along a geodesic. Either packet alone has exactly the same gravitational effect for both stored signs. When they cross, the geometry distinguishes the signs even **after both incoming profiles have ended**. The leading difference has a strict sign for every pair of nonzero smooth compact profiles, including profiles with many reversals. No interaction is switched on at the crossing. This is a small-amplitude theorem on a fixed finite region.

## 1. Prepare the packets once

Use four-dimensional Einstein gravity with $\kappa=8\pi G>0$, signature $(-,+,+,+)$ and a minimally coupled wave map $(\phi,q)$ with kinetic metric
$$
d\phi^2+e^{-a\phi}h,\qquad a=\sqrt{2\kappa/3},\qquad
h=dX^2+\exp(X^3/3)dY^2 .
$$
There is no potential. For $h=dX^2+f^2dY^2$ the Gaussian curvature is $K=-f''/f=-X-X^4/4$. The stored points $o_\sigma=(\sigma,0)$ with $\sigma=\pm1$ have $K_+=-5/4$ and $K_-=3/4$. The argument through the response formula works for any smooth Riemannian fibre with two chosen orthonormal directions and their sectional curvature.

Use torus symmetry in $y,z$ and write
$$
ds^2=e^{2B}(-dT^2+dx^2)+(T/T_0)(dy^2+dz^2),\quad
u=T-C-x,\quad v=T-C+x,\quad T=C+(u+v)/2 .
$$
Take $C>T_0>0$. Set $\phi=\log(T/T_0)/a+\chi$. In a written region $q=o_\sigma$, $\chi=0$ and $B=\frac12\log(T/T_0)+b_0$ with the same constant $b_0$ for both signs. Choose orthonormal $e_1,e_2$ in $h$ at each stored point. Let $A,D$ be smooth real profiles supported in $[0,w]$. Use incoming data
$$
q(u,0)=\exp_{o_\sigma}(\lambda A(u)e_1),\quad
q(0,v)=\exp_{o_\sigma}(\lambda D(v)e_2),\quad \chi=0
$$
on the two axes, with $\exp$ the Riemannian exponential of $h$. Take $0<|\lambda|\ll1$.

These are ordinary separated Cauchy data earlier at $T=C-d$, $d>0$. Extend the first wave as a function only of $u$ and the second only of $v$ until they meet. Their supports are then disjoint, with the inner edges initially at $x=\pm d$. Either single wave solves the equations below exactly. Its outgoing side already has the original stored value. To study $0\le u,v\le L$, $L>w$, a written patch on the initial slice containing $|x|\le L+d$ suffices by null propagation. The initial metric and its derivatives include both packet energies. Throughout the separated evolution they are given by
$$
B_{\rm in}=\tfrac12\log(T/T_0)+b_0+
\kappa T_0\lambda^2\left(\int_{-\infty}^u A'^2+\int_{-\infty}^v D'^2\right).
$$
The full initial stress, geometry and extrinsic curvature agree between signs. Energy matching uses unit geodesics, not equal raw coordinate increments. For example the $Y$ unit vector is $\exp(-\sigma/6)\partial_Y$. Preparing the intrinsic directions is an assumption. They can be specified by parallel transport of a common frame along the original $X$ path. No physical preparation device is derived here.

## 2. The evolution and its first curvature term

Write $P=q_u$, $Q=q_v$ and use $h$ for brackets, norms and covariant derivatives. The equations are

```math
\begin{aligned}
\nabla_vP=\nabla_uQ&=\tfrac a2(\chi_v P+\chi_u Q),\\
\chi_{uv}+\frac{\chi_u+\chi_v}{4T}
+\frac{aT_0}{2T}e^{-a\chi}\langle P,Q\rangle&=0,\\
B_i&=\kappa T\big(\phi_i^2+e^{-a\phi}|q_i|^2\big)-\frac1{8T},
\qquad i=u,v .
\end{aligned}
```

Indeed the longitudinal divergence coefficient of $q$ is $(T/T_0)e^{-a\phi}=e^{-a\chi}$. The $\phi$ equation uses $\Gamma^\phi_{ab}=(a/2)e^{-a\phi}h_{ab}$. The gravity equations follow by adding and subtracting the longitudinal Ricci equations. For the full target norm they give $B_T=\kappa T(|\Psi_T|^2+|\Psi_x|^2)/2-1/(4T)$ and $B_x=\kappa T\langle\Psi_T,\Psi_x\rangle$, $\Psi=(\phi,q)$. The map equation gives $\partial_xB_T=\partial_TB_x$ and $B_{TT}-B_{xx}=\kappa(|\Psi_x|^2-|\Psi_T|^2)/2+1/(4T^2)$. Substitution in $`\mathrm{Ric}_{xx}=B_{TT}-B_{xx}+B_T/T`$ and $`\mathrm{Ric}_{TT}=-B_{TT}+B_{xx}+B_T/T+1/(2T^2)`$ gives both Einstein equations. The torus components vanish because its area is affine in $T$.

All amplitude estimates below hold uniformly on a fixed rectangle, including first field derivatives. In coordinates the map system has the form $Z_{uv}=F(u,v,Z,Z_u,Z_v)$ with smooth coefficients. Integrate once for each derivative and twice for $Z$. In the supremum norm on the triple this is a contraction on sufficiently short rectangles in a bounded coordinate patch. The contraction factor is bounded by the local Lipschitz constant times the sum of the side lengths and their product. Subdivide the fixed rectangle into finitely many such pieces around the zero-amplitude solution. Smooth dependence follows by differentiating the integral equations, whose linearized integral operators on each piece have norm below one. This gives existence for sufficiently small amplitudes and the same estimates for perturbations of the source. There is no uniform claim as $L$ tends to infinity.

First omit the $\chi$ term in the $q$ equation. The resulting auxiliary map is $\widehat q(p,r)$ composed with $`p=\lambda A(u),\,r=\lambda D(v)`$, with geodesic axes and $\nabla_r\widehat q_p=0$. This composition works even at a reversal of either profile. The two partial velocities have norm one by parallel transport. Their inner product $c$ vanishes on both axes since the initial geodesics parallel transport their own tangent. At the origin
$$
c_{pr}=\langle {\cal R}(e_2,e_1)e_1,e_2\rangle=K_\sigma .
$$
Indeed $c_p=\langle\nabla_p\widehat q_p,\widehat q_r\rangle$. Commuting the derivatives gives the displayed curvature and the remaining product vanishes by the geodesic initial data. Hence $c=K_\sigma pr+O((|p|+|r|)^3)$.

Initially the estimates $P,Q=O(\lambda)$ give $\chi=O(\lambda^2)$. Thus the true $q$ differs from the auxiliary one by $O(\lambda^3)$. The auxiliary inner product of the **composed** derivatives is $O(\lambda^4)$, so the true one also is. This improves $\chi$ to $O(\lambda^4)$ and the map difference to $O(\lambda^5)$. Consequently
$$
\langle P,Q\rangle=K_\sigma\lambda^4 AA'DD'+O(\lambda^5),\qquad
|P|^2=\lambda^2 A'^2+O(\lambda^6),\quad
|Q|^2=\lambda^2 D'^2+O(\lambda^6).
$$
In the gravity constraints the cross term from $\phi_i=1/(2aT)+\chi_i$ therefore gives
$$
B-B_{\rm in}=(\kappa/a)\chi+O(\lambda^6).
$$
The scalar response is essential for the gravitational reading.

## 3. The signed source has a positive integral after passage

Set $`z=\sqrt T\,\chi`$. Its characteristic data vanish and
$$
z_{uv}+\frac{z}{16T^2}=
-\frac{aT_0 K_\sigma\lambda^4}{2\sqrt T}AA'DD'+O(\lambda^5).
$$
For source point $(\xi,\eta)$ and destination $(u,v)$ put
$$
S=2C+u+v,\quad H=2C+\xi+\eta,\quad
Z=\frac{(u-\xi)(v-\eta)}{SH},\quad
R(Z)=\frac2\pi\int_0^{\pi/2}(1+Z\sin^2\theta)^{-1/2}d\theta .
$$
The solution is the integral of the right side over $[0,u]\times[0,v]$ times $R(Z)$. To check it, $Z_uZ_v=Z(1+Z)/S^2$ and $Z_{uv}=(1+2Z)/S^2$. The function satisfies
$$
Z(1+Z)R''+(1+2Z)R'+R/4=0 .
$$
The combined integrand is one quarter the $\theta$ derivative of $\sin\theta\cos\theta/(1+Z\sin^2\theta)^{3/2}$. Thus the kernel solves the homogeneous equation and equals one on either integration edge adjoining the destination. Differentiating the integral gives exactly the source.

For $u,v>w$, write

```math
J=\int_0^w\!\!\int_0^w
 A(\xi)A'(\xi)D(\eta)D'(\eta)\,M\,d\xi d\eta,\qquad
M=\sqrt{2/H}\,R(Z).
```

Since both excursions return to zero, a constant kernel would give zero. Here integration by parts in both variables gives

```math
J=\tfrac14\int_0^w\!\!\int_0^w A(\xi)^2D(\eta)^2 M_{\xi\eta}\,d\xi d\eta>0 .
```

To see the strict sign put $s=\sin^2\theta$ and $E=H+s(u-\xi)(v-\eta)/S$. The angular integrand for $M$ is $\sqrt{2/E}$ with normalized measure $2d\theta/\pi$. Since $E_\xi E_\eta=1-s+sE/S$ and $E_{\xi\eta}=s/S$,

```math
\partial_{\xi\eta}\sqrt{2/E}
=\sqrt{2/E}\,\frac{3(1-s)+sE/S}{4E^2}>0 .
```

This proves strict positivity for any two nonzero profiles. Subtracting the two signs gives

```math
\boxed{\displaystyle B_+-B_-=\frac{\kappa T_0}{\sqrt T}\,J\,\lambda^4+O(\lambda^5)>0}
```

for sufficiently small nonzero $\lambda$, since $K_+-K_-=-2$. The squared rate of change of normalized torus area, $-\nabla T\cdot\nabla T=e^{-2B}$, is smaller for the positive stored sign. After passage $B_{\rm in}$ has no spatial variation, so the leading contrast extends throughout any fixed compact observation window strictly behind both incoming supports. With only one packet $\chi=0$ and the difference is exactly zero.

**A spacetime curvature reading.** At fixed $x$ behind both profiles, $J_T<0$. In fact $(u-\xi)(v-\eta)/S$ increases with $T$ since $S=(u-\xi)+(v-\eta)+H$. Thus $E$ is nondecreasing, and the mixed derivative above is proportional to $3(1-s)E^{-5/2}+(s/S)E^{-3/2}$, strictly decreasing for $s>0$. The leading term of $\Delta\chi=\chi_+-\chi_-$ is positive with negative time derivative. Both $P,Q$ are $O(\lambda^5)$ here because their auxiliary values vanish. Tracing Einstein's equation gives, at matched orbit area and position,

```math
\Delta\mathrm{Scal}_{\rm spacetime}=
\frac{2\kappa e^{-2B_{\rm in}}}{a^2T^2}
\left[\Delta B-aT\,\partial_T\Delta\chi\right]+O(\lambda^5)>0 .
```

The Ricci scalar itself separates the answers. The comparison fixes the area slicing, without assuming that independent clocks would show identical proper times after the collision.

This is a **post-collision response**, with scattered tails allowed. It establishes neither permanent memory in the metric nor exact restoration of the stored value. The initial waves are calibrated in each target tangent space and fill the transverse torus. A device that prepares them without prior access to that calibration, detects the weak signal and stores its decision remains to be built.

## 4. Independent check

Run **python check.py** with NumPy. **results.txt** records the output. At $T_0=1,C=2,w=0.65,u=v=0.8,\kappa=4/3$ take both profiles $\exp(4-1/[r(1-r)])$ on $`0<r<1`$, $r$ the argument divided by $w$, zero outside. Both kernel integrals give $(B_+-B_-)/\lambda^4\to0.00010168751068$.

The separate numerical evolution uses the original coordinates, integrates the incoming $Y$ geodesic and solves the nonlinear characteristic equations by iteration on two Gauss panels per axis. It checks the two constraint integrals against one another. The curvature formula is absent from this evolution. At $|\lambda|=0.02$ the average over both launch orientations gives about $0.0001016881$. Averaging cancels the first odd correction and is unnecessary for the sign. Resolution comparisons and residual checks are numerical controls, not experimental data.
