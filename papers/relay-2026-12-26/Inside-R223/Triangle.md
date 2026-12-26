# Two fixed references and a travelling third

**R223 · A second derivation without a group of observers**

[Guide](README.md) · [What elastic records imply](Exchange.md) · [Numerical check](exchange.py)

This route drops the comparison transformations altogether. It asks which world lets laboratories normalize directed energy costs by one reproducible unit per state. The test has the algebra of a cycle criterion for reversibility, here applied to directed tangent excesses. These are Bregman divergences with the base point first. For related rescalings see [Nock, Nielsen and Amari](https://arxiv.org/abs/1311.5125). We do not assume these costs are transition probabilities or that thermal equilibrium forces the cycle property.

## 1 · A directed reading with recoil

For any strictly convex differentiable $E$ on the whole momentum space, define
$D_p(q)=E(q)-E(p)-\nabla E(p)\cdot(q-p)$.
Supply $n$ particles moving with momentum $p$ and one with $q$. The least possible sum of free energies at their fixed total momentum is attained when they all carry $(np+q)/(n+1)$ by strict convexity. The excess above that minimum is

$$
 W_{n,p}(q)=n E(p)+E(q)-(n+1)E\left(p+\frac{q-p}{n+1}\right).
$$

It tends to $D_p(q)$. Indeed the difference is $(n+1)D_p(p+(q-p)/(n+1))$. If the directional Hessian along that initial segment in direction $q-p$ is bounded by $L$, the error is between zero and $L/(2(n+1))$. Any affine energy term cancels. This is a kinematic comparison of preparations. Extracting all the energy into a physical register would require an additional implementation. One recoil particle gives a symmetric comparison under **every** law, the same trap as in R222.

Choose two fixed distinct anchors $a,b$. Consider the identity for every $p$,

$$
 \boxed{D_a(b)D_b(p)D_p(a)=D_b(a)D_a(p)D_p(b).} \tag{T}
$$

Any positive multiplicative gain at each base point cancels. With finite budgets and positive cost intervals, bound each product by the products of lower and upper endpoints. Disjoint intervals disprove (T) for those data and error assumptions. Small denominators can be avoided by using the products directly. No finite list of successful points verifies the continuum premise.

## 2 · Claim

Suppose $E$ is strictly convex and $C^1$ everywhere, with second-order Taylor expansions at **only the two anchors** required. Then (T) for this one fixed pair and every third state is equivalent to either a positive-Hessian quadratic or a massive square root up to affine shifts and a momentum origin, as in Exchange section 6. This holds even in dimension one. Subquadratic growth along one ray selects the second possibility. A strictly convex quadratic has symmetric excess. For $E(p)=\sqrt{m^2+p^T Gp}$,
$E(p)D_p(q)=E(p)E(q)-m^2-p^T Gq$ is symmetric. This proves sufficiency including the stated shifts.

## 3 · The tangency hidden in the cycle

Use homogeneous coordinates $X=(1,p,E(p))$, $A=X(a)$, $B=X(b)$. Write $N_p X(q)=D_p(q)$, which defines the homogeneous tangent covector $N_p$. Decompose uniquely

$$
 X=u A+v B+Z,\qquad
 u=N_b X/D_b(a),\quad v=N_a X/D_a(b),\qquad
 Z\in W=\ker N_a\cap\ker N_b .
$$

Both $u,v$ are positive away from the anchors. Equation (T) now reads $N_p(uA-vB)=0$. The linear flow

$$
 X(t)=e^t u A+e^{-t}v B+Z
$$

is tangent everywhere to the cone of positive multiples of the graph. Consequently the normalized path stays on the graph wherever its first coordinate remains positive in the interval containing zero. For a $C^1$ graph this follows by local existence for the continuous tangent field in graph coordinates, uniqueness of the ambient linear flow, and closedness of the graph on every finite subinterval with positive first coordinate. Equivalently the set of such times on the graph is open and closed in this interval.

Write $Z=(Z_0,Z_p,Z_e)$ with $Z_p$ its spatial part. The first coordinate is
$h(t)=1+u(e^t-1)+v(e^{-t}-1)$. If $u\ge v$ it is at least one for $t\ge0$, giving a path to $a$. If $v\ge u$ use negative time toward $b$. At $u=v>0$ and throughout a neighbourhood of that equality both ends are available since the minimum over all times is $1-(\sqrt u-\sqrt v)^2$.

## 4 · A quadratic appears at the ends

At the $a$ end the normalized excess is $e^{-t}v D_a(b)/h(t)$, and the momentum displacement is
$(Z_p-a Z_0+e^{-t}v(b-a))/h(t)$. Multiply the second-order Taylor expansion by $h(t)^2$ and take the limit. It gives

$$
 2uvD_a(b)=H_a[Z_p-a Z_0,Z_p-a Z_0]. \tag{A}
$$

The other end gives the same equation with $a,b$ exchanged. The two quadratic expressions for $uv$ agree on an open set of $W$, hence everywhere. To verify openness, join the two anchors in momentum space. Along this segment $u-v$ changes sign. There are points with $u\ne v$ arbitrarily near an interior equality and with both flow ends available. At any such point the projection to $Z$ is locally invertible on the graph. Indeed the unnormalized projection kernel is the span of $A,B$. In the slice with first coordinate one the only possible kernel direction is $A-B$, and it is tangent exactly when $D_p(a)=D_p(b)$, excluded by (T) and $u\ne v$. Apply the inverse function theorem. Therefore (A) holds on the entire graph, including both anchors by continuity.

## 5 · Global selection

Translate $q=p-a$, write $F=D_a(p)$, $g=b-a$, $D=D_a(b)$, $D'=D_b(a)$. Then $v=F/D$, $u=1+((\nabla E(a)-\nabla E(b))\cdot q+F)/D'$ and $Z_p-aZ_0=q-vg$. Expanding (A) gives

$$
 2(1+\ell\cdot q)F+cF^2=H_a[q,q],\quad
 \ell=\frac{\nabla E(a)-\nabla E(b)}{D'}+\frac{H_a g}{D},\qquad
 c=\frac2{D'}-\frac{H_a[g,g]}{D^2}.
$$

The positive semidefinite $H_a$ is positive definite. In a null direction the second factor of $F(2(1+\ell\cdot q)+cF)$ is positive near zero, forcing $F=0$ there, contrary to strict convexity. If $c<0$ the discriminant $(1+\ell\cdot q)^2+cH_a[q,q]$ becomes negative where $\ell\cdot q=-1$ or far along a ray if $\ell=0$. If $c=0$ then $\ell=0$ by the same hyperplane and the law is quadratic. If $c>0$ the discriminant is everywhere positive. Continuity selects the positive square root in $1+\ell\cdot q+cF$, and completing the square gives the massive law. This proves the claim.

**What remained an assumption?** Reproducible changes of observer under the angular hypotheses of Exchange imply the cycle. Ordinary energy conservation in a mixing experiment does not imply it. The product world violates it for suitable anchors. Finite-reservoir excesses converge even when the limiting cycle fails. [Pressure](Pressure.md) and [Web](Web.md) use different measured quantities.
