# What a finite survey can and cannot certify

**R254 · Quantitative supplement · Proof on paper**

[Guide](README.md) · [Main theorem](Triangle.md) · [Finite calculation](mesh.txt) · [Synthetic counterexample](routes.txt)

## 1 · No finite list of arrivals certifies an exact ellipsoid

Generate any finite list of trips using the Euclidean unit velocity ball, including legs aimed at moving targets. For each leg of displacement label $x$, velocity $v$ and duration $t>0$, record its actual velocity $w=v+x/t$ on the sphere. Take the symmetric intersection of the supporting slabs $|w\cdot y|\le1$ for all these velocities, adding coordinate slabs to ensure boundedness.

The resulting polytope contains the ball and keeps every recorded velocity on its boundary. Every tested moving velocity stays interior. Each original $t$ is still the unique earliest time by the moving-target equation. This matches even the individual leg times, hence every return. In spatial dimension at least two a finite polytope is not an ellipsoid. The [simulation](routes.py) preserves 144 legs and gives a different answer on an unused one. The Euclidean dot product here constructs a rival to a Euclidean data set. The following bound does not assume one.

## 2 · A finite test without a supplied spatial metric

Assume the stationary convex propagation model of [the theorem](Triangle.md). Use a basis $u_1,\ldots,u_n$ of the given translation space, each scaled so its rest half-return time is one. Fix the time convention making travel equal in both senses along those basis axes. This is always possible by subtracting the linear interpolation of the original odd part on the basis. Let $F$ be the resulting gauge. It is subadditive and homogeneous, with $F(\pm u_j)=1$. Positivity after the relabelling will be checked below.

For $x=\sum a_j u_j$ put $\rho(x)=\sum |a_j|$. This is a coordinate bound. We have $F(x)\le\rho(x)$ and $F$ is 1-Lipschitz in $\rho$ by subadditivity in both orders. Set $N(x)=(F(x)+F(-x))/2$, the measured half-return norm. Write $A_0=F-N$. Both are 1-Lipschitz in the same units.

Take a finite $\delta$-net on $\rho(x)=1$, with distances measured by $\rho$. For example take all signed grid points with absolute coefficients summing to one and denominator $k$. Rounding down and distributing the remaining units to the largest fractional parts gives $\delta\le n/k$. For each net point, make triangles formed by adding each next coordinate summand to the preceding partial sum. Each has edges $r,s,-r-s$ with $\rho(r)+\rho(s)\le1$. Use zero defect for a collapsed triangle on a line.

Let $\Delta_0$ bound the absolute forward-minus-reverse time on these rest triangles. Telescoping their odd parts, which vanish on each axis, gives

$$
 |F(x)-N(x)|\le e_0\rho(x),\qquad
 e_0=(n-1)\Delta_0/2+\delta.
$$

The net controls all points by Lipschitz continuity and homogeneity. An independently given even rest gauge allows $e_0=0$. With $m=\min_{\rm net}N-\delta$, require $m>e_0$. Then $N\ge m\rho$ and $F$ is positive away from the origin.

## 3 · Compare the moving records

For $i=1,\dots,n-1$, use a velocity $\beta_i u_i$ with $0<\beta_i<1$. The speed fraction is fixed by the rest echo ratio along its axis, even before symmetry off the axes is known. Assume the triangle displacements are labelled in the stated reference translation coordinates. This is an extra calibration for the finite estimate. No transformation law for the movable rods follows from the exact theorem.

For one such motion write $u=u_i$, $b=\beta_i$. Use $T_F(x)$ and $T(x)$ for the moving leg with gauges $F$ and $N$ respectively. The two fixed-point equations and $F(\pm u)=N(\pm u)=1$ give

$$
 T_F(x),T(x)\le\frac{\rho(x)}{1-b},\qquad
 |T_F(x)-T(x)|\le\frac{e_0\rho(x)}{(1-b)^2}.
$$

For the second inequality subtract the fixed-point equations, bound the gauge difference at $x+bT_F(x)u$ and absorb the contraction term $b|T_F-T|$. Thus if the measured reversal gap in reference units is bounded by $\Delta_i$, the ideal symmetric-rest model has gap bounded by

$$
 D_i=\Delta_i+\frac{4e_0}{(1-b)^2}.
$$

The factor four uses both orientations and the sum of the three coordinate lengths at most two. A comoving clock with unknown but constant rate can instead bound $|\text{forward}-\text{reverse}|$ divided by the mean loop duration by $\tau_i$. Take $\Delta_i=2\tau_i/(1-b)$, since that mean is at most $2/(1-b)$ in reference units. Use the same rule at rest with $b=0$. Only nonzero loops need a ratio. Include timing and relay errors in the input upper bounds.

Define

$$
 A(x)=\frac{T(x)-T(-x)}2,\qquad B(x)=\frac{1-b^2}{b}A(x),\qquad
 \ell(x)=\sum_j a_j B(u_j).
$$

The arrival time lies between $N(x)/(1+b)$ and $N(x)/(1-b)$. Hence $|B(x)|\le N(x)$, $B(u)=1$ and $\ell(u)=1$. The fixed-point equation gives $T$ Lipschitz constant $1/(1-b)$. Thus $B-\ell$ has Lipschitz constant at most $b^{-1}+2$. Telescoping the measured triangles and extending off the net gives

$$
 |B(x)-\ell(x)|\le E_i\rho(x),\qquad
 E_i=(n-1)\frac{1-b^2}{2b}D_i+(b^{-1}+2)\delta .
$$

No equality of the one-way odd terms across different laboratories is used.

## 4 · An exact secant identity

Let $J=N^2/2$. Move on a line parallel to $u$ starting at $z$. Put

$$
 y=z+bN(z)u,\qquad z'=y+bT(y)u=z+s u .
$$

Here $T(-y)=N(z)$ and $N(z')=T(y)$ by the two fixed-point equations. Thus $s=b(T(y)+T(-y))$. Away from the zero step,

$$
 \frac{J(z')-J(z)}s=\frac{A(y)}b,\qquad
 \ell((z+z')/2)=\ell(y)+b A(y).
$$

Subtracting the two quantities gives exactly $B(y)-\ell(y)$. Along this line subtract from $J$ a primitive of $\ell$ in the direction $u$, calling the difference $H$. The primitive has second derivative one. On a complete step we have $|H(z')-H(z)|\le sE_i\rho(y)$.

Consider any line segment of length $a$ in the $u$ coordinate, contained in $\rho\le R$. Take complete steps from its start until a step covers the remaining part. If the line passes through the origin, $H$ is constant there. Otherwise the step lengths have a positive lower bound over the compact segment since $s\ge b N(z)$. Each step starts inside the bound, hence $\rho(y)\le(1+b)R$ and $s\le 2bR/(1-b)$. For the last, possibly partial step, convexity of $J$ bounds $H$ above by the chord of $H$ plus at most $s^2/8$, the error for the quadratic primitive. The chord uses only the traversed fraction of that step. Reverse the segment with $-u,-\ell$ for the other inequality. This changes the sign of $B$ and preserves the error bound. Consequently

$$
 |H(\text{end})-H(\text{start})|\le
 a E_i(1+b)R+\frac{b^2 R^2}{2(1-b)^2}.
$$

This uses convexity alone, including at corners.

## 5 · A bound for the whole shape

Start with the last coordinate $x_0=a_n u_n$ and put $x_i=x_{i-1}+a_i u_i$ for $`i<n`$. Define a quadratic form by

```math
 Q(x)=a_n^2+\sum_{i<n}(a_i^2+2a_i\ell_i(x_{i-1})).
```

Summing the segment bound with $R=\rho(x)$, $E=\max E_i$ and $\beta=\max\beta_i$ yields

$$
 |N(x)^2-Q(x)|\le C\rho(x)^2,\qquad
 C=2(1+\beta)E+(n-1)\frac{\beta^2}{(1-\beta)^2}.
$$

If $\eta=C/m^2<1$, **some positive definite form** obeys $(1-\eta)N^2\le Q\le(1+\eta)N^2$. Add $e_0\rho$ on either side of the corresponding travel times to cover the original resynchronised $F$. The bound compares the entire body with a quadratic one. It makes no claim of exact roundness at finite resolution.

For a form computable using rest echoes alone, use diagonal entries one and off-diagonal entries $(N(u_i+u_j)^2-N(u_i-u_j)^2)/4$. Each off-diagonal differs from the corresponding entry of $Q$ by at most $2C$. Thus $3C$ in place of $C$ suffices for this fitted form. Echo errors in its coefficients need their own allowance.

The cost can be severe. See [the arithmetic and sampled checks](mesh.txt). The numerical design evaluates the bound for hypothetical tolerances. It does not run the full angular survey. As $b$ decreases the last term shrinks but the error factors grow. With comparable speed fractions and a common error scale $h$ for the mesh and reversal gaps, choosing $b$ of order $h^{1/3}$ yields a bound of order $h^{2/3}$ for fixed dimension and bounded coordinate conditioning. No optimality is claimed.
