[All studies](../../ORDER.md) · [Original source](../../collection/Common-Cone/Data.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can the measuring fields be part of the unknown law?

**Bounded Observer • Research draft • 21 December 2026**  
[Guide](README.md) · [Solving the identities](Separation.md) · [Checks](Checks.md)

## 1. The question

A clock is matter. If we insist at the outset that its energy simply adds to a separate gravitational energy, we have already chosen part of the coupling we hope to explain. Here we let the clock, rods, other fields, gravitational momentum and directional curvature enter **one arbitrary function**. We ask which couplings survive a local consistency test. The result concerns equivalent descriptions of the same regular constraint surface.

Use a smooth positive spatial metric $h$ in three spatial dimensions, its canonical momentum density $\pi$, and any finite number of real scalar canonical pairs $(\phi^\alpha,P_\alpha)$, including a clock $T=\phi^0$. At one point use an orthonormal frame, with indices moved by the metric. Write $w=\sqrt{\det h}$ and
$$
 X=\pi/w,\quad Y=\mathrm{Ric}-\tfrac12 R I,\quad
 q_\alpha=P_\alpha/w,\qquad k_\alpha=d\phi^\alpha .
$$
The frame is for computation. Spatial curvature is arbitrary. Supply the usual generator of spatial coordinate changes and one smooth scalar constraint density

```math
 D/w=-2\mathrm{div}\,X+j,\quad j=\sum_\alpha q_\alpha k_\alpha,
 \qquad C=wF(X,Y,\phi,q,k).
```

Require spatial covariance, allowing orientation, with no external spatial tensors. There are no derivatives of momenta, higher curvature derivatives, scalar Hessians, extra constraints or hidden fields in this ansatz. A [gauge extension in §6](Separation.md) is treated separately. All statements are local, with compactly supported smearing functions.

Work on an open regular branch $F_{q_0}\ne0$. Write

```math
 z=((q_\alpha)_{\alpha\ne0},(k_\alpha)_{\rm all}),\qquad
 C_*=w c,\quad c=q_0+f(X,Y,\phi,z).
```

This just solves $F=0$ for $q_0=-f$. The two constraints differ by a smooth nowhere-zero factor locally, by integrating $F_{q_0}$ between the root and $q_0$.

**Consistency premise.** On every smooth local preparation solving both constraints in the patch, the bracket $`\{C[M],C[N]\}`$ vanishes for every pair of compact tests. Only its value *on* that surface is specified. The coefficients of any off-surface algebra are unknown. For a rescaling $C\mapsto gC$ the bracket there is the old bracket smeared with $gM,gN$ frozen at that state, since all other terms multiply the vanishing constraint or its spatial derivatives. Thus the premise applies to $`C_*`$ as well. We explain a sufficient physical comparison rule below.

**Nonzero response.** Section 5 defines a coefficient $t$ of the momentum divergence in the gravitational current. The classification applies on a connected open patch where $t\ne0$. Its sign is kept through the calculation. A clock variable alone does not guarantee this property.

## 2. The current and what its vanishing means

Let $E$ be the six-dimensional real space of symmetric three-by-three matrices with pairing $U:V=\mathrm{tr}(UV)$. Use the cofactor polarization

```math
 C(U)V=U\times V=\tfrac12\left[UV+VU-(\mathrm{tr}\,U)V-(\mathrm{tr}\,V)U+
 (\mathrm{tr}\,U\mathrm{tr}\,V-\mathrm{tr}(UV))I\right].
```

The argument of $C(U)$ distinguishes this matrix map from the constraint. The product is commutative and $C(U)$ self-adjoint. Set

```math
 A=f_X,\quad B=f_Y,\quad
 G=C(B)\,dA-C(A)\,dB .
```

Here $G$ is a matrix-valued one-form on the point arguments at fixed metric. With $p=(X,Y,\phi,z)$ the bracket is

```math
 \{C_*[M],C_*[N]\}=\int (M\partial_jN-N\partial_jM)\,\mathcal B^j\,d^3x,\qquad
 \frac{\mathcal B^j}{w}=\sum_i [G(\nabla_i p)]^{ij}
          +\sum_\alpha c_{q_\alpha} c_{k_{\alpha j}} . \tag{1}
```

For the metric variation $K$ the two-derivative symbol of $B:\delta Y$ at covector $n$ is $n^T C(B)K n$. The [curvature calculation, §1](../Joint-Geometry/Curvature.md) gives the first term by integration by parts. All dependence on the other variables in $A,B$ is differentiated in (1). For the scalar pairs the differentiated term is $-\partial_i(wM c_{k_{\alpha i}})$ paired with $N c_{q_\alpha}$ and antisymmetrized. Algebraic terms cancel. In particular there is no derivative of $q_0$ in (1).

Vanishing of the integral for all $M,N$ is equivalent to $\mathcal B=0$. Integrate the $M$ derivative once and vary the value and gradient of $N$ independently at the test point. This conclusion is on the joint surface. The next two sections specify a route to this premise and show which data actually occur there.

## 3. A sufficient comparison using the apparatus itself

This section can replace the bracket premise. Include three independent scalar rods $R^a$ and require the four references to have constant shift symmetries. Additional scalars may have potentials. Use rod coordinates $R^a=x^a$ for this section alone. At each reference profile require $`r=C_{*,P_0}-T_a C_{*,P_a}\ne0`$, where $T_a=\partial_a T$. Solve $D=0$ for the rod momenta and then $`C_*=0`$ for $`P_0^*`$. Prescribe an infinitesimal clock advance $u$ at fixed rod readings, evolve the nonreference pairs by $`-\int uP_0^*`$ and recompute the momenta from the constraints.

Require conservation of the four integrated reference momenta for all compact advances on all these initial profiles, including nonuniform ones. Integrate over a cell containing the support with a margin. This assumes access, isolation and calibration of the charges. It is a stronger preparation requirement than a test on a spatially constant clock. These are infinitesimal comparisons. Existence of full solutions for arbitrary lapse has not been presumed.

For completeness the full vector field with frozen lapse $u/r$ and shift $`-u C_{*,P_a}/r`$ has the same configuration rates and other-pair rates by implicit differentiation. It preserves $D$ by covariance, while its rate of $`C_*`$ is $2\mathcal B\cdot d(u/r)+(u/r)\partial_i\mathcal B^i$ by (1). Its integrated reference rates vanish by the shift symmetries. The differences of reference rates, solved minus full, are therefore

```math
 J=\mathcal B/r^2,\qquad
 \Delta_0=-2J\cdot du-u\,\partial_i J^i,\qquad
 \Delta_a=-T_a\Delta_0 .
```

See the [earlier comparison](../Record-Law/Charge.md) for the variation. Integrating first the clock and then the rods against all advances gives
$$
 \partial_i J^i=0,\qquad 2J^i\partial_i T_a+T_a\partial_iJ^i=0\quad(a=1,2,3).
$$
At any point where the coordinate Hessian of $T$ in the rod chart is nonsingular these four balances force $J=0$. Arbitrarily small smooth perturbations of the initial clock with zero value and gradient change that Hessian freely. The reference momenta can be solved again by regularity, leaving the nonreference data fixed. Invertible Hessians are dense, so the conclusion holds by continuity at singular Hessians too. No particular metric in rod coordinates has been used.

If reference shifts are broken by interactions, the same argument needs balances including those source terms, or the direct bracket premise. Unmeasured injection of charge invalidates the inference. In particular observed agreement on a handful of actual histories does not imply this universal identity.

## 4. Which derivatives can actually be varied?

After solving for $q_0$ prescribe smooth $h,\phi$ and the other momenta per volume arbitrarily near the origin in normal coordinates. The remaining equation for the contravariant components of $X$ is
$$
 \partial_i X^{ij}=H^j(x,X),
$$
where $H$ includes $j/2$ with $q_0=-f$ and the connection terms moved to the right. It contains no derivative of $X$. Any specified value and first derivative of $X$ satisfying this equation at the origin extend to a smooth local solution.

Let $X_0$ be the chosen affine jet. Set $y=x/\delta$ and try $X=X_0+\delta V(y)$. Seek symmetric $V$ with zero value and first derivatives at zero. On the unit ball solve

```math
 \mathrm{div}_y V=g_V,\qquad g_V=H(\delta y,X_0(\delta y)+\delta V(y))-\mathrm{div}_x X_0 .
```

For a vector source $g$ with $g(0)=0$ solve $\Delta u=g$ componentwise with homogeneous Dirichlet data. The symmetric tensor
$K_{ij}=\partial_i u_j+\partial_j u_i-\delta_{ij}\partial_l u_l$
has divergence $g$. Subtract its affine Taylor polynomial at zero. This preserves divergence because the removed polynomial has zero divergence. The resulting right inverse $P$ is bounded from $C^{0,\alpha}$ to $C^{1,\alpha}$ for $0<\alpha<1$ by the Dirichlet Schauder estimate on a ball.

On a fixed unit ball in the zero-jet $C^{1,\alpha}$ subspace, $g_V(0)=0$, its Hölder norm is $O(\delta)$ and its Lipschitz bound in $V$ is $O(\delta)$ by smoothness of $H$. Hence $V=P g_V$ has a fixed point for small enough $\delta$. The same Poisson equation improves regularity one derivative per step. Shrink the ball to stay on the chosen regular branch. This constructs actual local initial data. It makes no global extension or laboratory preparation claim.

Independently, the origin value of $Y$ is arbitrary. For $h=e^{2u}\delta$ with $u=du=0$ there, $`Y=-\mathrm{Hess}\,u+(\Delta u)I`$. Cubic perturbations $K(n\cdot x)^3/6$ of the metric preserve lower jets and change $\nabla Y$ by $n\otimes W$ for any symmetric $Wn=0$. In the plane perpendicular to the unit $n$ the symbol is $`(\mathrm{tr}\,K_\perp I_\perp-K_\perp)/2`$, invertible on the symmetric plane block. The solver accommodates these changes without changing the selected first jet of $X$.

## 5. The identities forced by the available data

Keep the point arguments fixed. The last term of (1) is then fixed too.

* Vary $\nabla X$ at fixed divergence. Its contribution to (1) must factor through the divergence map, which is onto. Thus $G_X(U)n=L(Un)$ for one matrix $L$ and every $U\in E,n\in\mathbb R^3$. The matrix $LU$ is symmetric for every symmetric $U$. Taking $U=I$ and then arbitrary $U$ shows that $L$ is symmetric and commutes with every symmetric matrix. Consequently $G_X(U)=tU$.
* Vary the cubic metric term. Then $G_Y(W)n=0$ whenever $Wn=0$. In particular $G_Y(vv^T)$ is proportional to $vv^T$. Apply linearity to the sum of the two outer products of $v+u$ and $v-u$ with themselves, for independent $u,v$. Comparing cross and diagonal coefficients gives equal proportionality factors. The outer products span $E$, so $G_Y(W)=sW$.
* Each remaining momentum gradient is free, so $G_{q_\alpha}=0$ for $\alpha\ne0$. For each scalar gradient, including the clock, vary the symmetric Hessian of that field. The tensor $`T_{ij\ell}=(G_{k_{\alpha\ell}})_{ij}`$ is symmetric in $i,j$ and antisymmetric in $i,\ell$. Cycling those exchanges gives $T=-T$, so $G_k=0$.

Thus at fixed $\phi$ the identity on the full space of point values is

```math
 \boxed{C(B)\,dA-C(A)\,dB=t\,dX+s\,dY.} \tag{2}
```

Both scalar coefficients may initially depend on every argument. The residual part of (1) is
$$
 \frac{t}{2}j+\sum_\alpha G_{\phi^\alpha} k_\alpha+
 \sum_\alpha c_{q_\alpha}c_{k_\alpha}=0, \qquad q_0=-f .\tag{3}
$$
Here $`\mathrm{div}\,Y=0`$ was used. Equation (3) is initially restricted to the solved energy surface. The [next calculation](Separation.md) respects that restriction.
