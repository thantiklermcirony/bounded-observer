# A jump in the complete determinant

This hand proof concerns the unmarked five-door action at reach 3, depth 1 and regularizer $\mu>0$. Use $z_j=e^{2\pi i j/5}$, $r=\sqrt{1-u}$, $s=\sqrt u$. Direct-sum the matrices

```math
 X_j=\begin{pmatrix}r&-s\bar z_j\\s z_j&r\end{pmatrix}
```

with any list of scalar characters $z_j^k$. Let $h$ count the characters with $k=0\bmod 5$. Exactly $8h$ eigenvalues of $Q$ pass through zero at $u=1/3$. The ratio of one-sided limits is

$$
 \frac{\det C(1/3+)}{\det C(1/3-)}
 =\left(\frac{4+\mu}{\mu}\right)^{8h}.
$$

**Proof.** Decompose $T_j=U_j\otimes\bar U_j$ into ordered pairs of summands. Each sector reduces all $T_j$ and their adjoints. Write $P=\sum T_j$ and $M=\sum G_j\otimes T_j$. The diagonal blocks of $Q$ are $w_L$ and $-w_R$, where $w_L=2I-3PP^\dagger/25$ and $w_R=2I-3P^\dagger P/25$ with identity spin factors understood. When both $w$ matrices are positive definite, $Q$ is invertible by the Schur complement $-w_R-M^\dagger w_L^{-1}M$.

1. For two scalar characters, the relative power is constant or nonconstant. In the first case both $w$ matrices equal $-I$ and $M=0$ since $\sum G_j=0$. In the second case $P=0$.
2. For $X$ paired with a nonconstant character in either order, orthogonality gives $`\|P\|\le 5s`$. Both $w$ matrices are positive near the crossing.
3. On $X\otimes\bar X$, identify the action with conjugation on two-by-two matrices. The average $P/5$ acts diagonally on the identity, the traceless diagonal, and the two off-diagonal matrix units, with eigenvalues $1,1-2u,1-u,1-u$. Each $T_j$ preserves identity and traceless subspaces separately. The identity sector is constant. On the traceless sector both $w$ matrices are positive near $1/3$.
4. For $X$ paired with a constant character, $P=5rI$ and both $w$ matrices equal $(3u-1)I$. In the record basis, $M$ has zero diagonal blocks and off-diagonal spin blocks $-s\sum\bar z_jG_j$ and $s\sum z_jG_j$. Each has rank one by the simplex identities

```math
 \det\sum a_jG_j=\frac{5\sum a_j^2-(\sum a_j)^2}{4},
 \qquad
 \left\|\sum a_jG_j\right\|_F^2
 =\frac{5\sum |a_j|^2-|\sum a_j|^2}{2}.
```

For either power the determinant vanishes and the norm is positive. Thus $M$ has rank two out of four. On $\ker M^\dagger$ in the upper block and $\ker M$ in the lower block, $Q=(3u-1)\Gamma$ where $\Gamma$ takes signs $+1,-1$ respectively. These four directions are fixed as $u$ varies near $1/3$. On the orthogonal complement $Q^2$ remains positive by the nonzero singular values of $M$. Reversing the pair order interchanges the conjugate powers and gives four more directions per constant character.

Consequently $`C=(2+\mu)I+\{\Gamma,\mathrm{sign}\,Q\}`$ acts as $\mu I$ on these $8h$ directions just below the crossing and as $(4+\mu)I$ just above. Its other eigenvalues remain continuous and bounded below by $\mu$. This proves the ratio regardless of the convention at zero.

For $q=10$ the spectator list has $h=3$. With $\mu=0.05$ the ratio is $81^{24}$. The ring term is continuous, so at one matter species the action changes by $-12\log 81$ in the limit. This is a constructed singular family. Its frequency in a simulation has not been determined.

## Numerical checks

[second.py](second.py) evaluates the dense price on three small systems with independent basis changes and a repeated record. It diagonalizes all 50,625 four-state difference sectors individually, bypassing the scalar cost formula and permutation grouping. It also compares the two sides of the $q=10$ jump at three shrinking offsets. The [output](second.txt) gives floating-point checks. The interval bounds in the main comparison come from a separate computation.

