# One change of the split tests the full family of three-step paths

[Guide](What-the-Split-Reveals.pdf) · [Prior criterion](MoversAgree.md) · [Four directions](FourWays.md) · [Algebra](RouteLaw.lean) · [Checks](Shear.py) · [Output](Shear.txt)

How many extra comparisons buy a common curvature? The [prior criterion](MoversAgree.md) asked whether moving and separating directions exchange roles, and whether opening the paths wider keeps the same normalized response. Here one change of the forward shares suffices. It is one **type** of test, repeated across a continuum of accessible choices. A single pair of measured numbers cannot establish this claim.

**[P] Selection and invisibility theorem.** Assume the carrier model of MoversAgree, a convex open position region and a convex open forward cone with a linear clock coordinate $\tau$ positive on it. The link response $L(X,u)$ is homogeneous of degree two in the forward variable, twice continuously differentiable in position and five times continuously differentiable in that variable, including mixed derivatives. Set $H(u)=D_X^2 L(X,u)$ at any fixed event. Its two slots are **position** directions. No inner product is supplied.

The following conditions are equivalent.

1. At every event and every $u$ in the cone, for all sufficiently small $z$ with $\tau(z)=0$, the short-leg coefficients satisfy $K(u,z)=K(u,z+u/2)$.
2. There exist a symmetric field $h_X$ and functions $b(u),c(u)$ such that
   $L(X,u)=h_X(u,u)/2+b(u)+c(u)(X-X_0)$, where $c(u)$ is a covector. Both residuals are homogeneous of degree two.
3. All three-step circuits, at every allowed opening and duration, give the readings of one symmetric field $h_X$ through the linearized curvature integral of [Diamond](Diamond.md), with the sign for that circuit.

The controls in condition 1 change the flight labels $u\pm z$ into $3u/2+z$ and $u/2-z$. Each flight has the original factor of one half. Total label, separation transverse to $\tau$ and total duration of the comparison in the $\tau$ coordinate stay fixed. The split of that time between the two flights changes from equal shares to three quarters and one quarter. Their **slopes** change. Launch at the same position in the short-leg limit. The two finite-size footprints differ.

## 1. A calculation on one plane

Fix a forward $u$, a vector $v$ with $\tau(v)=0$ and a small real $s$. From MoversAgree (1), write $w=p u+s v$ with $p=0$ or $1/2$. Then

```math
 K(u,w)= -H(u)(u+w,u-w)
     +\tfrac12[H(u+w)(u,u-w)+H(u-w)(u,u+w)] . \tag{1}
```

Here $H$ already includes all position derivatives in the coefficient. Put $H_n=\partial_v^n H(u)$, differentiating the argument with the slots fixed. Differentiate (1) $n$ times in $s$ at zero. For $n=3,4,5$ the first term drops out. Since $H(\lambda u+s v)=\lambda^2H(u+s v/\lambda)$ the result is

```math
 a_n(p) H_n(u,u)-n b_n(p) H_{n-1}(u,v),
```

where

```math
 \begin{aligned}
 2a_n(p)&=(1-p)(1+p)^{2-n}+(-1)^n(1+p)(1-p)^{2-n},\\
 2b_n(p)&=(1+p)^{3-n}+(-1)^n(1-p)^{3-n}.
 \end{aligned}
```

For the two splits these coefficients are

| Order | $a_n(0)$ | $b_n(0)$ | $a_n(1/2)$ | $b_n(1/2)$ |
|---|---:|---:|---:|---:|
| 3 | 0 | 0 | $-4/3$ | 0 |
| 4 | 1 | 1 | $28/9$ | $4/3$ |
| 5 | 0 | 0 | $-160/27$ | $-16/9$ |

Agreement gives three successive conclusions.

* Third order gives $H_3(u,u)=0$. Differentiate this identity at $u$ in direction $v$, **including both slots**, to get $H_4(u,u)+2H_3(u,v)=0$.
* The fourth-order difference is $(19/9)H_4(u,u)-(4/3)H_3(u,v)=0$. Thus $H_3(u,v)=H_4(u,u)=0$. Differentiate each to get $H_4(u,v)+H_3(v,v)=0$ and $H_5(u,u)+2H_4(u,v)=0$.
* The fifth-order difference is $-(160/27)H_5(u,u)+(80/9)H_4(u,v)=0$. Thus $H_3(v,v)=0$.

In particular the last equality extends from transverse directions to every direction $d$. Decompose $d=v+\lambda u$. Euler homogeneity makes every third argument derivative contracted once with $u$ vanish. The three slot equalities give $\partial_d^3 H(u)(d,d)=0$. The transverse vector can be held fixed throughout the differentiations since $\tau$ is fixed.

## 2. From the planes to the whole carrier space

There might still be components in slots outside the tested plane. Let $T=\partial^5 H(u)$, symmetric in its first five and last two slots separately. Write repeated letters for repeated slots. Differentiate the last identity twice in arbitrary fixed directions. This gives $T(dddab;dd)=0$ for every $d,a,b$. The following are polynomial polarizations in the **slot variables**, with the point $u$ fixed.

1. $T(ddddc;dd)=0$. Vary $d$ towards $c$ to get $4T(dddcc;dd)+2T(ddddc;dc)=0$. Hence $T(ddddc;dc)=0$.
2. $T(ddddd;dd)=0$. Vary $d$ towards $c$ and use the first identity to get $T(ddddd;dc)=0$.
3. Differentiating the latter in $d$ towards $c$ gives $5T(ddddc;dc)+T(ddddd;cc)=0$. Hence $T(ddddd;cc)=0$.

Polarize separately in both groups of slots. All of $T$ vanishes. Taylor's formula along segments in the convex cone makes $H$ the restriction of one polynomial of degree at most four. Homogeneity leaves only degree two.

Choose ten forward evaluation vectors as in MoversAgree in dimension four, or $n(n+1)/2$ in dimension $n$. Interpolate the values of $L(X,\cdot)$ there with a homogeneous quadratic $h_X(u,u)/2$. This is a fixed linear operation on the evaluations, so its position Hessian interpolates $H$ exactly. The difference has zero position Hessian for each $u$ and therefore is affine in position. This proves 1 implies 2.

An affine-in-position term has zero $H$. A quadratic-in-carrier term gives minus the sectional curvature as in Diamond, which is unchanged under $w\mapsto w+p u$ by alternating symmetry. Integrating (1) with the three exact leg integrals proves 2 implies 3. Taking the short-leg limit proves 3 implies 1.

**Kernel.** Zero signal for the whole three-step family is equivalent to an affine-in-position residual as above plus a symmetric derivative field. Indeed the latter is the kernel of linearized curvature on a convex region by [FourWays, section 4](FourWays.md). This explains why the two tests differ. With only the three-step paths one cannot see any spatially constant nonlinear dependence on the motion. The four-direction comparison can.

## 3. A failure and the bounded-observer qualification

For the second failure of MoversAgree, choose $u=(1,0)$ and $v=(0,1)$. Direct substitution gives

$$
 K(u,p u+s v)=-s^4\left[\frac{1+3p^2}{2(1-p^2)^2}+\frac1{1-p^2}\right].
$$

The equal split gives $-3s^4/2$ and the changed split gives $-26s^4/9$. Every narrow response still vanishes. [Shear.py](Shear.py) checks the three derivative factors, the example and exact ranks of the fifth-derivative constraints in dimensions two through four. [Lean](RouteLaw.lean) checks the elimination arithmetic. The derivatives and polarizations are written proofs.

No fifth derivative can be certified by simply fitting five observations. The exact theorem also gives no uniform recovery tolerance for a noisy comparison on an arbitrary smooth response. The two different finite windows must be matched or their variation bounded. [OpenTest](OpenTest.md) gives the matched-average technique for two other pairs of settings. For the present pair, translate each launch by independent uniform offsets along the other three legs before comparing means. The common six-leg average then cancels exactly for a quadratic field. Thin deterministic paths alone need further error assumptions.
