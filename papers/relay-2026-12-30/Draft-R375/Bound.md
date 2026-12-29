# R375 · Sharp displacement bounds from four samples

[Lean proof](Bound.lean) · [Axiom report](Bound-log.txt) · [Exact case](Rigid.md)

Let $T$ be a real linear isometry into the same inner product space. Put $D=T-I$, $y_j=T^j(u+jv)$ and $E_j=y_{j+2}+y_j-2y_{j+1}$. Assume $`\|E_0\|,\|E_1\|\le\varepsilon`$.

**The displacements of both coefficients obey sharp bounds.**

```math
\|Du\|^3\le 6\varepsilon\|u\|^2,\qquad
\|Dv\|^2\le 2\varepsilon\|v\|.
```

Both constants are attained simultaneously. Take $T=-I$ on the real line, $u=3/4$ and $v=-1/2$. The four samples are $3/4,-1/4,-1/4,3/4$, with both second differences equal to 1. The Lean theorem `sharp` checks the two equalities and verifies that neither coefficient vanishes.

## Why this works

Direct expansion gives

$$
E_0=D^2u+2TDv,\qquad TD^2v=E_1-TE_0,\qquad
D^3u=3TE_0-E_0-2E_1.
$$

These equations work even if $T$ has no inverse. By the triangle inequality,

```math
\|D^2v\|\le\|E_0\|+\|E_1\|,\qquad
\|D^3u\|\le4\|E_0\|+2\|E_1\|.
```

The inner product identity $`\langle Tx,D^2x\rangle=-\|Dx\|^2`$ follows from preservation of inner products. Cauchy–Schwarz gives $`\|Dx\|^2\le\|x\|\|D^2x\|`$. Squaring that inequality and applying it again to $Dx$ yields

```math
\|Dx\|^4\le\|x\|^2\|D^2x\|^2\le\|x\|^2\|Dx\|\|D^3x\|.
```

The proof handles $`\|Dx\|=0`$ separately before cancelling. Applying the resulting cubic bound to $u$ and the quadratic bound to $v$ proves the claim.

## What the error measures

If each of four vectors is within $\delta$ of a common affine fit, each second difference has norm at most $4\delta$. The proof therefore also gives $`\|Du\|^3\le24\delta\|u\|^2`$ and $`\|Dv\|^2\le8\delta\|v\|`$. No optimality claim is made for these fit-based constants. The statements concern vector errors in one space under a common isometry. A bound on separate Gram measurements alone would need an additional argument.

All 12 theorems in `Bound375` were checked from the pinned formal project with `lake env lean -j3 -DwarningAsError=true` followed by the absolute path to `Bound.lean`. The log lists only `propext`, `Classical.choice` and `Quot.sound`.
