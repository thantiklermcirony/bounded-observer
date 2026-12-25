# May the clock look at more derivatives?

**R175 · Extension of [One](One.md)** · [Lean](LocalRate.lean) · [Checks](local.py) · [Output](local.txt)

Suppose the apparatus chooses its time rate using local field derivatives, including gradients of momentum or even derivatives of the curvature. There is a useful reduction if the device must keep running across **all** compatible derivative settings for each allowed base state.

**Claim.** Keep the smooth scalar-curvature chart of [One](One.md). Allow $N$ to be a smooth nonzero spatially covariant scalar function of any fixed finite number of spatial derivatives of the same instantaneous data. No external fields or explicit coordinates enter. Require $\mathrm{div}(N^2 J)=0$ on every smooth local solution of the initial constraints over an open set of base values $(h,u,\phi,q,k)$ and throughout their compatible derivative fibers. Then there is a smooth nonzero base rate $N_0(h,u,\phi,q,k)$ with
$$
 N^2J=N_0^2J
$$
on those solutions. Thus the gravitational split and the circulation alternatives of the main argument still follow. This does not turn an arbitrary controller into a unit-rate matter reading. It cannot eliminate the known base-rate exceptions.

## 1. Highest variations

Use coordinates at the marked point and order the data by levels. Level $r\ge1$ contains derivatives of order $r$ of $u,q$ and order $r+1$ of $\phi,h$. Include first derivatives of $h$ temporarily at level zero. They vanish in a normal frame. The constraints fix the order-$`r-1`$ derivatives of the divergence and of the curvature equation. At fixed lower levels, these are affine equations on the level-$`r`$ data. The first contains only the leading divergence of $u$ at this level, the second only the scalar curvature symbol on the leading metric derivatives. All right sides involve lower levels. The [smooth construction](Data.md) realizes each such compatible list. To apply it through order $r+1$ in $h$, complete $u$ one order higher by the differentiated momentum equation. The new derivatives of $u$ do not enter the corresponding curvature equation.

For any spatial covector $n\ne0$, sufficient variations in the four slots are
$$
 n^{\otimes r}\otimes U,\quad n^{\otimes r}\otimes v,\quad
 n^{\otimes(r+1)}\otimes w,\quad n^{\otimes(r+1)}\otimes H,
$$
respectively, with $Un=0$ and $n^T H n-|n|^2\mathrm{tr}H=0$ in the normal frame. The scalar label vectors $v,w$ are arbitrary. These variations span the allowed differences at fixed lower levels. The scalar slots follow by polarization and the momentum slot by [Data §5](Data.md).

For the metric slot pair an annihilating functional against $n^{\otimes m}\otimes H$, $m=r+1$. The result has the form $\mathrm{tr}(P(n)H)$ with $P$ homogeneous of degree $m$. It vanishes on the kernel of the one nonzero symbol, so $P(n)$ is proportional to $nn^T-|n|^2 I$ for each $n\ne0$. The factor is a polynomial of degree $m-2$. Indeed write it as a reduced rational function using one nonzero component on a dense open set. Its denominator divides all symbol entries by polynomial identity, and the entries have no common nonconstant divisor, as seen from $n_1n_2,n_2n_3,n_3n_1$. Thus the functional is a linear combination of differentiated scalar curvature equations. This proves the span. The same families still span if directions in any one plane are omitted, by continuity of the symbol kernels away from zero.

## 2. Removing higher levels

Write $\lambda=N^2$. The original $J$ is affine in level one and has no higher derivatives. Suppose $\lambda$ has highest level $r\ge2$ on constraint data. Vary level $r+1$ in any of the displayed directions, with one extra $n$ derivative. In $\mathrm{div}(\lambda J)$ the coefficient is

```math
 n(J)\, d_r\lambda[V]
```

for the corresponding level-$`r`$ direction $V$. This is just the chain rule. Derivatives of $J$ use at most level two. Equivalently one can choose independent coordinates on each affine fiber by solving the leading constraints. Prolonging an allowed pure-power variation multiplies that variation in the differential by $n_i$ in direction $i$. All corrections to the defining affine equations use fixed lower data.

Where $J\ne0$, the span result with $n(J)\ne0$ shows the derivative of $\lambda$ vanishes along the entire level-$`r`$ fiber. Where $J=0$, the product already vanishes. Substitute a smooth section of that fiber into $\lambda$. The product is unchanged on every solution, hence so is its divergence along the patch. Repeat down to level one.

## 3. The last level

Now vary level two. The equation along a level-one line in an allowed direction $V$ is

```math
 \frac{d}{dt}\left[\lambda(Y+tV)\, n(J(Y+tV))\right]=0
```

at every point of the line. Here $Y$ is a compatible level-one setting. The bracketed product is constant. Its second factor is affine $a+bt$. If $b\ne0$ it has a zero at $-a/b$ and a nonzero value elsewhere. A finite strictly positive multiplier cannot give a constant product. Hence $b=0$. This one-dimensional step is [LocalRate.detect](LocalRate.lean).

At a setting with $J\ne0$ take directions with $n(J)\ne0$. The rate itself must be constant along these lines. Their span shows the differential of $\lambda$ vanishes at that setting along the fiber. If $J$ is not identically zero on the fiber, its nonzero set is dense by affinity. Smoothness then gives the same differential conclusion everywhere. If $J$ vanishes identically the rate can again be chosen arbitrarily for the product.

A covariant smooth choice of base rate is available locally. In a chart with $h=I,dh=0$ at the point choose zero higher scalar derivatives, and use the minimum norm compatible momentum and metric derivatives at each successive level, with tensor norms induced by the metric at the point. Choose higher metric derivatives freely subject to the scalar equation. No exponential-map condition on the new metric is needed. The successive linear systems have constant rank, and orthonormal frame changes preserve the minimum norm choice. Equivalently construct the section once on an abstract Euclidean tangent frame with $h=I,dh=0$ and then use frame invariance. Covariance of the original rule and the product equality allow return to arbitrary coordinates. The new $N_0$ is the original positive rate magnitude on that section.

## 4. Limits

The argument requires no uniform bound on derivatives of the rate. Its nonzero finite value at each allowed setting matters. If a line is truncated, the elementary product $(1+t)^{-1}(1+t)$ can be constant on $t>-1$ with nonzero slope in the second factor. This is a failure of the proof step on restricted data, without asserting a new full gravitational model there. Time history, averages over a finite region, feedback solving a spatial differential equation, separate fields for the apparatus and extra restrictions on admissible data all lie outside the reduction.
