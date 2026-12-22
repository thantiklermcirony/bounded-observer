[All studies](../../ORDER.md) · [Original source](../../collection/Common-Cone/Tilt.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The fork between a clock that runs and gravity that propagates

[Guide](README.md) · [Derivation](Separation.md) · [Exact checks](Checks.md)

## 1. How one sign test can cover a connected region

Use the constraint solved for the same clock throughout. All derivatives here are of $f$ at fixed remaining point arguments. There is a stronger version of the [classification](Separation.md) that replaces the assumption $t\ne0$ everywhere.

> Suppose $`\mathrm{rank}\, f_{XX}\ge2`$ throughout a connected open patch. Then either $t$ is identically zero, or it is nowhere zero and has a fixed sign. One reliable nonzero value selects the branch throughout that patch.

The rank counts independent changes in the gravitational velocity $f_X$ when changing gravitational momentum at fixed curvature and material variables. It is a property of the chosen clock representation. Its six slots are not a count of physical polarizations.

**Proof.** On any connected component of $t\ne0$, the derivation supplies
$$
 f_X=\rho a,\quad \rho=\sqrt{|t|},\qquad
 f_{XX}=\rho U+a\otimes d_X\rho ,
$$
where $U$ is a single constant invertible matrix on the six-dimensional space of symmetric matrices. At a boundary point inside the patch, $t$ would tend to zero. The smooth Hessian has a finite limit and $\rho U$ tends to zero. Every two-by-two minor of the difference vanishes along the sequence and therefore in the limit. Hence the limiting Hessian has rank at most one. The stated lower bound excludes this. The component is both open and relatively closed.

The argument only needs the lower bound at possible exits. It handles even infinitely many components because one starts on a **single** component. Nothing requires the constants on different components to be uniformly bounded. There is a quantitative version. If $s_2$ is the second largest singular value, then $`s_2(f_{XX})\le\sqrt{|t|}\,\|U\|`$ by restriction to the kernel of $d_X\rho$. Two independent well-conditioned directions put a lower bound on $|t|$ once $U$ has been calibrated.

### A local way to choose the sign

Prepare shift-symmetric references with all other field gradients zero and gauge fields absent. Since the explicit value derivatives in [Data (3)](Data.md) then drop out, define
$$
 j=-f k_0+\sum_{\alpha\ne0} q_\alpha k_\alpha,\qquad
 H=f_{k_0}+\sum_{\alpha\ne0} f_{q_\alpha} f_{k_\alpha}.
$$
For $j\ne0$ consistency predicts
$$
 H_\perp=0,\qquad -t/2=\frac{j\cdot H}{|j|^2}.
$$
The perpendicular component is relative to $j$. A strictly positive projection selects the Einstein sign. A vanishing projection leaves the zero case. The rate $f_{q_\alpha}$ and the gradient sensitivities require calibrated variations at fixed other arguments, including a spatially varying clock start for $f_{k_0}$. The divergence solver shows local mathematical accessibility. Actual control of these variables and subtraction of apparatus effects have yet to be demonstrated. The projection is a proposed diagnostic within the model class, not an existing astronomical measurement.

Another sufficient condition is a state with $A=f_X=0$, $B=f_Y\ne0$ and invertible $f_{XX}$. There $t I_E=C(B)f_{XX}$ cannot be zero. A signed contraction determines the sign. A further alternative is given in §3.

## 2. Ordinary rod waves can give the wrong answer

For $u=k_0,\ K_a=k_a$ take any invariant smooth $P$ and constant $\sigma$. On $|u|<1$ set
$$
 c=q_0+P(X+\sigma Y)+
 \sum_{a>0}\left[\frac{(q_a-u\cdot K_a)^2}{2(1-|u|^2)}+\tfrac12|K_a|^2\right].
$$
Since $B=\sigma A$, the gravitational current is zero identically. Each summand $p$ has
$$
 r=p_q=\frac{q-u\cdot K}{1-|u|^2},\qquad p_K=K-ru,\qquad p_u=-r p_K .
$$
So the matter current cancels identically too. At $u=0$ the clock is regular and the rods have the ordinary quadratic wave energy. Choose $P(W)=W:W/2$ for a full-rank momentum response everywhere. There is still no independent spatial curvature term in the translated gravitational variables. The bracket vanishes even away from the constraints.

Take three rods with $K_a=e_a$ and momenta $(1,2,0)$ at $u=0$. The rod contribution to $H$ equals $j=(1,2,0)$, but the omitted clock response is $-j$. Looking only at the rods would assign the projection the value **one** when its actual value is **zero**. A reference theory $c=q_0+Q(X)-R+\sum_a(q_a^2+|K_a|^2)/2$ by itself would also be incomplete at nonzero $u$. A consistent comparison with the same level-clock rod energy uses $c=q_0\sqrt{1+|u|^2}+Q(X)-R+\sum_a(q_a^2+|K_a|^2)/2$, solved by division by the square root. At $u=0$ it has $f_{k_0}=0$ and $t=-2$. This particular comparison clock has a singular kinetic Hessian in the unsolved energy. It is used only for the sign test.

## 3. What zero response forces at regular momentum points

Assume $t=0$ on an open region and $f_{XX}$ is invertible. Use $A=f_X,B=f_Y$ **without normalization**. The antisymmetrized $X$ identity of [Separation §2](Separation.md) still applies since $t$ is constant here. Its full-rank argument gives $B=\sigma A+Z$ with $\sigma,Z$ independent of $X$. Then $C(Z)f_{XX}=0$, hence $Z=0$. The remaining identities at fixed field values read

```math
 -C(A)A\,d\sigma=s\,dY .
```

The left side has image of dimension at most one as a map of $Y$ variations, hence $s=0$. Since $A$ ranges over an open set, $C(A)A$ is not identically zero. Thus $\sigma=\sigma(\phi)$ and locally
$$
 f=P(X+\sigma(\phi) Y,\phi,z).
$$
With exclusively shift-symmetric fields $\sigma$ is constant and this curvature dependence can be removed by the canonical translation. With general fields the statement is pointwise dependence on that combination. A coefficient varying over space cannot be removed by the same simple translation. The residual equation [Data (3)](Data.md) must still hold.

Consequently, on a connected patch with the rank bound of §1, a single point with invertible $f_{XX}$ and $B$ outside the span of $A$ also rules out the zero branch. This is a test for a curvature response that a mere momentum translation cannot supply. Rank two through five on an identically zero branch remains outside this classification.

## 4. Why regular clocks alone do not prevent a transition

Let $E=Q(X)-R+\sum_{a>0}(q_a^2+|k_a|^2)/2$. Its current is $`-2\mathrm{div}\,X+\sum_{a>0}q_a k_a`$. Put $v=|k_0|^2$ and $c=q_0+g(E,v)$. On the joint surface the full current reduces to

```math
 (2g_v+g g_E^2)\,k_0
```

since the common derivative factor $g_E$ enters the gravitational current twice and its derivatives cancel. Take $g_0=1+\xi^2,\ r=2\xi$ and define
$$
 E=\xi+g_0 r v,\qquad g=g_0\sqrt{1+r^2 v}.
$$
The first relation is locally invertible since $E_\xi=1+(2+6\xi^2)v>0$ for $v\ge0$. Differentiating at fixed $v$ gives $g_E=r/\sqrt{1+r^2v}$. At fixed $E$ one obtains $2g_v=-g g_E^2$. Thus the current vanishes on the constraints and the clock coefficient stays one. Yet $t=-2g_E^2$ vanishes at $E=0$. There

```math
 f_{XX}=g_{EE}\,E_X\otimes E_X
```

has rank at most one, exactly as §1 predicts. At $v=0$ and any point with $E=0$, $E_X\ne0$, its rank is one. Hence replacing two by one in the rank test would fail even on a neighbourhood where the rank never falls below one.

## 5. Geometric meaning of the sign

In the positive branch, the matter Hamiltonian flux becomes the infinitesimal boost symmetry of the scalar Lagrangian wherever the Legendre transformation is regular. See [Scalars §2](Scalars.md). A common light cone on **all** backgrounds is an additional hypothesis. For negative $\beta$, the analogous gradient transformations mix time and space by ordinary rotations. For example a one-field energy $(q^2+\beta |k|^2)/2$ obeys the flux law for either sign. Its linear wave equation has squared speed $\beta$, so the negative choice has no real travelling waves in that example. This explains which observation selects a sign in the specified setting. It makes no claim that spatial distances cannot be locally Euclidean.
