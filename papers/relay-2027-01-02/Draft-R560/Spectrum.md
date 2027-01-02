# When the sign of the matrix is controlled

This appendix is about the **earlier** [far_spin model](reference/far_spin.py), with one species and no distinguished door. Its short tests do not control its most sensitive mode.

## Commuting guarantee

Take $T_i=U_i\otimes\bar U_i$, $P=\sum_i T_i$, $M=\sum_i G_i\otimes T_i$ with the five simplex spin tables. Up to spin identities set

```math
 Q=\begin{pmatrix}2I-3PP^\dagger/25&M\\M^\dagger&-2I+3P^\dagger P/25\end{pmatrix},
 \quad \Gamma=\mathrm{diag}(I,-I),\qquad
 C=(2+\mu)I+\{\Gamma,\mathrm{sign}\,Q\}.
```

The parameter $\mu=1/20$ is added to $C$ after the sign operation. If the relative returns $U_i U_0^\dagger$ commute, a change of basis on each side makes all doors diagonal. Each record pair then gives five scalar phases $z_i$. Rotate out a common phase so their mean $r$ is real and nonnegative. With $E$ the average over five indices put

$$
 W=1-r^2,\quad h=|E z^2-r^2|,\qquad w=3W-1.
$$

In this sector $M=\sum_i z_i G_i$. The determinant of a complex linear combination of $I,iX,iY,iZ$ for Pauli $X,Y,Z$ is the sum of squares of its four coefficients. The trace of its squared norm is twice the sum of absolute squares. By the simplex Gram matrix,

```math
 \det M=\tfrac{25}{4}(Ez^2-r^2),\qquad
 \mathrm{tr}\, M^\dagger M=\tfrac{25}{2} W.
```

Write $u_i=(x_i-r,y_i)$ for the centered real and imaginary coordinates. The covariance $E uu^T$ has eigenvalues $(W\pm h)/2$ by the quadratic formula. For a zero-sum five-vector $p$, $5p_i^2\le4\sum p_j^2$ by Cauchy–Schwarz on the other four entries. Apply this to $p_j=u_i\cdot u_j$ and use the larger covariance eigenvalue to get $L_i=|u_i|^2\le2(W+h)$. Now

$$
 0\le E[(1-x_i)(2(W+h)-L_i)]
 =2r E y^2+(W+2h-2r(1+r))(1-r).
$$

Since $2E y^2\le W+h$, this yields $(2r-1)W\le(2-r)h$.

**Sharp threshold.** If $M$ has a zero singular value and $W>0$, then $h=0$ and $r\le1/2$. Hence $W\ge3/4$. Equality is attained at $z=(1,1,1,(-1+i\sqrt{15})/4,(-1-i\sqrt{15})/4)$.

For general $w=aW-b$ with $a,b>0$, the eigenvalues of the unregulated squared overlap operator are $2+2w/\sqrt{w^2+v}$ for squared singular values $v$ of $M$, wherever the sign is defined. They vanish exactly when $v=0$ and $w<0$. Thus $`0<b/a<3/4`$ excludes extra zeros, equality admits a singular kernel and a larger ratio admits an extra zero at the displayed configuration. The intended zero is at equal phases.

**Quantitative gap.** For the smaller $v$ the product and sum imply $25h^2\le8Wv$. For $W\ge1/2$, $w\ge1/2$. Otherwise $r>7/10$, whence $h\ge3W/10$ and $v\ge9W/32$ (also true at $W=0$). Then

$$
 w^2+v\ge(3W-61/64)^2+375/4096>9/100.
$$

In particular every absolute eigenvalue of $Q$ is at least $0.3$. [Five.lean](Five.lean) checks the scalar argument from the directional covariance bound and determinant inequality onward. The reduction from matrices is on paper.

Since $`\|Q\|\le7`$, a polynomial approximation to the sign is

$$
 (Q/7)\sum_{k=0}^J {2k\choose k}4^{-k}(I-Q^2/49)^k .
$$

The operator error is at most $(1-.09/49)^{J+1}/(.09/49)$ by the binomial series. Each term requires at most $4J+2$ elementary door steps, counting a product $PP^\dagger$ as two. This is a range bound in word length. See the established [overlap construction](https://arxiv.org/abs/hep-lat/9707022) and [locality from spectral control](https://arxiv.org/abs/hep-lat/9808010).

## What the short tests miss

Let $\zeta_j$ run over fifth roots of unity and $r=\sqrt{1-u}, s=\sqrt u$. Use a direct sum of $1$, the block

```math
 X_j=\begin{pmatrix}r&-s\bar\zeta_j\\s\zeta_j&r\end{pmatrix}
```

and scalar spectators $\zeta_j^k$ for $k=0,\ldots,q-4$. On the two coherences from the first scalar to the block, $P=5rI$. The off-diagonal spin action involves $\sum\zeta_jG_j$ with determinant zero since both the first and second phase sums vanish. A lower-hand null vector of $M$ has eigenvalue $1-3u$ in $Q$. At $u=1/3$ the sign loses regularity.

At $q=10$ the old scores are 0.907407, 0.100000 and 0.022840, passing the three cutoffs. At $q=8$ this particular example fails the first cutoff. At $q=3+5k$ complete spectator cycles drive the first score to one and the next two to zero while the crossing remains exact. The [full determinant proof](second/Jump.md) counts 24 crossing eigenvalues at ten records. At $\mu=.05$ the ratio of right and left determinant limits is $81^{24}$. Assigning a value at zero cannot remove the discontinuity. [Tests](spectrum.py) · [Output](spectrum.txt) · [Independent matrix check](second/second.txt).

One sufficient replacement is genuine operator control. If $`\|T_i-T_i^{\rm flat}\|\le\delta`$ for every door relative to a commuting reference in aligned bases, then $`\|\Delta M\|\le5\delta`$ and each diagonal shift is at most $6\delta$ by expanding the products. Thus the gap is at least $0.3-11\delta$. Average scores supply no such bound. The stack uses a different determinant and does not inherit this counterexample automatically.
