# How close to perpendicular is near-optimal?

[Selection theorem](Selection.md) · [Numbers](selection.txt) · [Formal scope](README.md)

Keep the one-layer assumptions and the relative $+1$ branch. Use a **lower bound** $\delta>0$ on the least return amplitude. Set $\varepsilon=1-5\delta$, $\eta=3\varepsilon/(2\delta)$. Write $d_0=\sum w_j-m$ for the scalar at zero. The letter $d_0$ here denotes an amplitude.

## A stability bound

The corner proof implies
$$
 \delta\le w_j\le\delta+\varepsilon/2,\qquad
 \delta\le d_0\le\delta+\varepsilon/2 .
$$
Indeed the sum of the larger two weights is at most $2\delta+\varepsilon/2$ and the smallest at most $\delta+\varepsilon/4$. Use $d_0=2\sum w_j-1$.

On any two-coordinate plane compare the actual quaternion with the ideal equal-weight expression using the **same** possibly short, nonorthogonal vectors,

```math
 B=\delta\left[(1-\sum_{l=i,j}(1-\cos k_l))I+
 i\sum_{l=i,j} \sin k_l\, b_l\cdot\sigma\right].
```

The norm of their difference is at most $\varepsilon/2+2(\varepsilon/2)=3\varepsilon/2$. The two weight excesses sum to at most $\varepsilon/2$ and each corresponding factor has norm at most two. Thus $|B|\ge\delta(1-\eta)$. At a single right angle this gives $|b_i|\ge1-\eta$.

For $\eta<1$, let $D=|b_i\cdot b_j|$. Take both cosines equal to $1-u$ and choose the sine signs to make the cross term negative. Since the vector lengths are at most one,
$$
 (1-\eta)^2\le |B/\delta|^2\le
 1+2u^2-2D(2u-u^2).
$$
At $u=D/(1+D)$ this yields
$$
 \frac{D^2}{1+D}\le z=\eta-\eta^2/2,\qquad
 D\le\frac{z+\sqrt{z^2+4z}}{2}.
$$
This bounds the Gram entries in the Pauli basis, without assuming an external angle measurement. The normalized directional cosines are bounded by the last expression divided by $(1-\eta)^2$.

**Why the square root is real structure.** Keep the first row's weights and unit lengths, tilt two axes to inner product $D\in[0,1)$ and leave the third perpendicular. Choose the orientation to keep the relative branch. The true minimum squared amplitude is exactly $(1-2D^2/(1+D))/25$. Indeed the third cosine may be set to one since its other contributions are nonnegative. For the first two coordinates put $u=1-\cos x$, $v=1-\cos y$. Then $\sqrt{(2-u)(2-v)}\le2-\sqrt{uv}$ by the arithmetic-geometric mean inequality. The remaining expression is bounded below by the preceding quadratic at $\sqrt{uv}$, attained when $u=v=D/(1+D)$ with the appropriate signs. So the tilt can really have square-root size in the shortfall of worst probability.

## What the observer can compare

At single quarter turns write $p_i=p(\pi e_i/2)$ and let $p_{ij}^{\pm}=p(\pi(e_i\pm e_j)/2)$. Then
$$
 p_i=(d_0-w_i)^2+w_i^2 |b_i|^2,\qquad
 p_{ij}^+-p_{ij}^-=4w_iw_j b_i\cdot b_j .
$$
The optimal first branch predicts $p_i=1/25$, $p_{ij}^\pm=3/25$ and $p(0)=1/25$ simultaneously. A skew produces a signed pair contrast at first order while the optimum degrades only quadratically. At $\delta=0.1998$ the bound gives $D<0.091$ and $|p_{ij}^+-p_{ij}^-|<0.015$. These are population statements, conditional on the stated lower bound over the whole family. A few high readings alone cannot justify that premise.

To bound the whole family under these assumptions, observe that $p$ has Fourier order at most two in each coordinate. A five-point grid in each angle recovers all coefficients exactly at ideal precision. With simultaneous absolute probability error $e$ on the grid, Parseval and Cauchy–Schwarz give a uniform error at most $\sqrt{125}e$ on the reconstructed polynomial. A finite grid refinement with a Lipschitz bound from the sum of coefficient norms times frequency lengths then gives a rigorous lower bound by subtraction. In this family the three mixed cosine coefficients $2w_iw_j$ determine the positive weights by taking products and ratios, and hence the relative branch by the corner count when gapped. Absolute orientation is different. A reflection of the internal vectors preserves the entire scalar law and reverses the winding. Measuring that sign needs further information.

## From the paired record to the first-order metric

Near zero, the derivative of $A/\sqrt p$ in direction $q$ is $i\sum_j q_j w_j b_j\cdot\sigma/d_0$. Its squared speed matrix has entries $w_iw_j b_i\cdot b_j/d_0^2$. Thus the measured contrasts give the off-diagonal entries when $p(0)$ is known. Without even knowing each $w_i$, the diagonal entries are between $(\delta^2-\varepsilon^2/4)/(\delta+\varepsilon/2)^2$ and $(1+\varepsilon/(2\delta))^2$ in the small-error regime by the single-angle identity. This gives a quantitative connection to the [R464 paired readings](../Draft-R464/Paired.md). Exact optimization fixes the linear response in this family. The [eight-state construction](Cones.md) shows how a related spin response can become part of a closed step without discarding outputs near its two distinguished points.
