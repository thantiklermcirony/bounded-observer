# Can a single direction carry the whole discrepancy?

**Daniel John Murray · The Bounded Observer · R319 · Additional paper proof**

[Guide](README.md) · [Definitions](Parity.md) · [Checks](rank.py) · [Output](rank.txt)

Write $V=\sum_{c\in\mathcal T}V_c$ for the sum of the four leading error matrices and $`s=\mathrm{rank}\,V`$. In the model of [Parity](Parity.md), for **any finite sampling radius**,

```math
 \mathrm{tr}\,\sqrt V\ge d/2,\qquad
 \mathrm{tr}\,V\ge\max\{d/2,d^2/(4s)\}.
```

Moreover, $`\mathrm{tr}\,V=d/2`$ forces $V=I_d/2$. For $d>1$ the smallest possible total error cannot be concentrated in just one direction. This concerns the coefficient of $k^2$ after taking the quadratic source response.

## 1. A path between orthogonal subspaces

Stack the four isometries $U_c$ vertically, dividing by two to obtain an isometry $W$. On that stack let $X$ act by twice each sampling offset. Thus $W^\dagger X W=2D$. For $P_0=WW^\dagger$ and $B=(I-P_0)XW$, expanding the square gives $B^\dagger B=V$. Complexify the spaces for the next step.

Set $Y(t)=e^{itX}W$ for $0\le t\le\pi$. At the endpoint $e^{i\pi X}$ is positive identity on two blocks and negative identity on two. Hence $W^\dagger Y(\pi)=0$. The positive contraction $A(t)=Y^\dagger P_0 Y$ runs from $I_d$ to zero. Its trace after applying a suitable scalar function measures how far the columns have moved away from their original span.

For $\epsilon>0$ take $f_\epsilon(0)=0$ with derivative

$$
 f_\epsilon'(x)=\frac{1}{2\sqrt{(x+\epsilon)(1-x+\epsilon)}} .
$$

The derivative of $`\mathrm{tr}\, f_\epsilon(A)`$ is $\mathrm{tr}(f_\epsilon'(A) A')$. This follows by cyclicity for polynomials, then by uniformly approximating the derivative on the unit interval by polynomials and integrating. The part $Y Y^\dagger Y'$ of the velocity contributes a commutator to $A'$ and zero trace here. Put $Z=(I-YY^\dagger)Y'=i e^{itX}B$ and $C=(I-YY^\dagger)P_0Y$. Then $C^\dagger C=A-A^2$ and

```math
 \left|\frac{d}{dt}\mathrm{tr}\, f_\epsilon(A)\right|
 =2|\mathrm{Re}\,\mathrm{tr}\big((C f_\epsilon'(A))^\dagger Z\big)|
 \le \|Z\|_1=\mathrm{tr}\,\sqrt V.
```

Indeed $`\|C f_\epsilon'(A)\|_{\rm op}\le 1/2`$ by the scalar formula on the spectrum of $A$. Apply this to the singular vectors of $Z$, where $`\|\cdot\|_1`$ is the sum of singular values. Integration gives $`d f_\epsilon(1)\le\pi\mathrm{tr}\,\sqrt V`$. At zero regularization the scalar integral is $\pi/2$, by $x=\sin^2\theta$. This proves the first claim. Cauchy–Schwarz on the $s$ positive eigenvalues and the [original trace bound](Parity.md) give the second.

## 2. Rigidity at the minimum

For equality at $d/2$ every paired comparison on every member of an eigenbasis of $D$ must be an equality. Two independent draws of common mean from the opposite grids then differ by exactly half a step with probability one. If one law has two support points they must be a step apart, and the other law must be at their midpoint. Both laws cannot be point masses because their means agree. Thus the midpoint law is certain, and its partner assigns half the weight to each neighbour.

For each type, a matrix entry between two basis vectors can be supported only on the intersection of their two scalar supports, by positivity. An off-diagonal entry therefore lives on at most two nodes. Its zeroth and first moments vanish since the identity and $D$ are diagonal in this basis. Interpolation makes every such entry zero. The two paired variances add to $1/2$ along every basis vector, as claimed.

## 3. What is still missing

For any $s$ from 1 to $d$, take a direct sum of $s$ parity constructions with sizes $n_i$ differing by at most one. This has leading rank $s$ and trace $\sum_i n_i(n_i+1)/4$, within $d/4+s/16$ of $d^2/(4s)$ by the variance bound for nearest-integer rounding. The [minimal radius example](Vacuum.md) fixes the rank-one cost at radius $d/2$ when a detector reaches order $2d$. For rank one such a detector exists by the dimension count in [section 3](Parity.md#3-no-escape-for-all-the-channels). The argument here leaves open the best general trace at intermediate ranks or with enlarged supports. The [script](rank.py) checks the matrix identities and inequalities on explicit families.

**Context.** The moment defect belongs to the established theory of intrinsic noise in positive operator measures, discussed by [Pietrzycki and Stochel](https://arxiv.org/abs/2103.09964). The parity example uses the same binomial polynomials encountered in [perfect transfer chains](https://arxiv.org/abs/1110.6474). The [transfer speed problem](https://arxiv.org/abs/1609.01854) constrains couplings in a spin chain. Here the endpoint is imposed by two offset grids and the quantity bounded is the sum of four response matrices. No priority claim is made.
