# R375 · What a zero forward score forces even with loss

[Lean proof](Loss.lean) · [Axiom report](Loss-log.txt)

Let $U$ be linear on a real or complex inner product space and let $E$ be a linear map into a possibly different inner product space. Assume the exact splitting identity

$$
\langle Ux,Uy\rangle+\langle Ex,Ey\rangle=\langle x,y\rangle.
$$

This permits $`\|Ux\|<\|x\|`$. For a list $x_0,\ldots,x_L$, define the forward Toeplitz score

```math
F=\sum_{i=0}^{L}\|x_i\|^2+
2\mathrm{Re}\,\sum_{0\le i<j\le L}\langle x_i,U^{j-i}x_j\rangle .
```

The Lean definition processes one row at a time. `score_row` verifies explicitly that each row uses only forward moments.

## The loss identity

For each suffix, write $z_a=\sum_{j=a}^{L}U^{j-a}x_j$ and set $z_{L+1}=0$. Then $z_a=x_a+Uz_{a+1}$. Expanding its squared norm and applying the splitting identity repeatedly gives

```math
F=\|z_0\|^2+\sum_{a=1}^{L}\|Ez_a\|^2.
```

**Whenever $L\ge1$, the score is at least $`\|Ex_L\|^2`$.** For a singleton the same bound follows immediately from $`F=\|x_0\|^2`$ and the splitting identity. The formal terminal theorem treats lists of length at least two.

* A zero score is equivalent to $z_0=0$ together with $Ez_a=0$ for every nonempty proper suffix. In particular $Ex_L=0$ when $L\ge1$.
* If the score equals the terminal bound, each proper suffix with at least two entries has zero loss. The terminal term itself may be positive. Taking $x_0=-Ux_1$ for two entries attains equality.
* A small positive score bounds the squared norm of the final residual and every individual suffix loss.

## Scope

These conclusions require the stated splitting identity. Its realization by an experimental dynamics is a separate question. Vanishing of the losses on these accumulated vectors alone does not establish isometry on an unprobed subspace.

All 14 theorems in `Loss375` were checked from the pinned formal project using `lake env lean -j3 -DwarningAsError=true` followed by the absolute path to `Loss.lean`. The log lists only `propext`, `Classical.choice` and `Quot.sound`.
