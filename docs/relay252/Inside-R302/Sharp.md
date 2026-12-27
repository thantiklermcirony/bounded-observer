[Reading edition](../README.md) · [R302 overview](../R302.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R302/Sharp.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R302/index.html)

# Building the whole lower boundary

Daniel John Murray · Bounded Observer · R302 · 27 December 2026 UTC

[Guide](README.md) · [The tradeoff](Echo.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R302/echo.py) · [Results](../../../papers/relay-2026-12-28/Inside-R302/echo.txt) · [Lean](../../../papers/relay-2026-12-28/Inside-R302/Record.lean)

The bound in [Echo](Echo.md) can be saturated with any allocation of its four costs. We give an existence proof and test the parameters separately in the [calculation](../../../papers/relay-2026-12-28/Inside-R302/echo.py). The variables $S,D,r_j,m_j,f_j,b,\alpha,d,G,K_g$ are as defined there. Recall that $m_j$ counts selected eigenvalues, not a change to the physical sector size.

## 1. Required eigenvalues

Take any four nonnegative amounts $z_M,z_0,z_1,z_2$ summing to $d=64/253$. Put

$$
 \mu_j=\alpha+(f_j-b)z_M/G,\quad
 t_j=z_g/K_g\quad(j\in g,\ g=0,1,2),\qquad t_j=0\quad(j\in3).
$$

For sector $j$ use $m_j$ copies of $u_j$ and $r_j-m_j$ copies of $w_j$, where

$$
 u_j=\mu_j+(1-f_j)t_j,\qquad w_j=\mu_j-f_j t_j .
$$

The mean is $\mu_j$, and all assigned eigenvalues are in $(0,1)$. The between-sector cost is $z_M^2/G$ and each within-group cost is $z_g^2/K_g$ for $g\le2$. The selected slots have total $M\alpha+z_M+z_0+z_1+z_2=64$ by construction. The rest sum to 188.

Use two input subspaces of dimensions 64 and 188. On the first take full projections for silence and both singles. Use complementary rank-32 projections for the two medium outcomes and zero for the remaining three. Multiply each by $u_j$. Because the medium weights are equal and the total is 64 the result sums to identity.

For the 188-dimensional subspace use $w_0 I$ for silence and seven weighted projections $w_jP_j$ for the light. The ranks are $146,146,88,88,45,45,10$. Here the subscript 0 on $w_0$ denotes the silence sector. We need their weighted sum to be $(1-w_0)I$. If this is achieved, the direct sums of the effects on the two subspaces add to $I_D$. Map each effect's orthogonal eigenvectors to independent output rows scaled by the square roots of the assigned eigenvalues. Stacking the rows gives an isometry. The other input columns can be any orthonormal completion when only the vacuum input is tested.

## 2. Why the weighted sum exists

The variational argument below extends the R301 projection calculation. The general problem belongs to fusion frame theory. See [Massey, Ruiz and Stojanoff](https://arxiv.org/abs/0811.3159).

Minimize $`\mathrm{Tr}\, T^2`$ where $T=\sum_{j>0}w_j P_j$ over projections of these ranks. Compactness gives a minimum. The first variation under separate rotations shows each $P_j$ commutes with $T$, as all weights are positive. Indeed the derivative for skew-Hermitian generator $H$ is $2w_j\mathrm{Tr}([P_j,T]H)$. Take $H$ equal to the commutator to force it to vanish.

Suppose $T$ is nonscalar. Its highest or lowest eigenspace has size $1\le t\le94$. Let $a,b',c',d',e,f,g$ be the seven ranks on that space, denoted by $a_j$ in sums, and $s_j$ the seven total ranks on the 188-dimensional block. Write $\delta=\sum a_j-3t$, $x=t-a$, $y=t-b'$. All these counts are integers.

At the top, the space of separate rotations taking each included projection direction to an excluded direction in the complement has complex dimension $\sum a_j(188-t-s_j+a_j)$. At the bottom reverse the roles, giving $\sum(s_j-a_j)(t-a_j)$. A dimension exceeding $t(188-t)$ allows a nonzero family of rotations with total $\dot T=0$, as the off-diagonal rectangular block of $\dot T$ then has fewer entries than the domain. Equivalently count twice the dimensions over the reals.

Each such tangent rotates from a higher eigenvalue $\lambda$ to a lower one $\nu$. In a basis simultaneously diagonalizing $T$ and the individual $P_j$, its rotation entry $z$ contributes $4w_j(\nu-\lambda)|z|^2$ to $2\mathrm{Tr}(T\ddot T)$. The remaining term $2\mathrm{Tr}(\dot T^2)$ vanishes. Thus this direction contradicts minimality. No common eigenbasis of all seven projections is assumed.

### Dimension check

Subtract $t(188-t)$ from the two rotation counts. The excess dimensions are

```math
 \begin{aligned}
 U&=t^2/2-4t+100\delta+(c'-t/2)^2+(d'-t/2)^2+J,\\
 L&=t^2/2-88\delta+(c'-t/2)^2+(d'-t/2)^2+J,\\
 J&=x^2+y^2+(58-t)(x+y)+e^2+f^2+(43-t)(e+f)+g^2+(78-t)g.
 \end{aligned}
```

For $t\le94$ the three linear coefficients are at least $-2t/5,-11t/20,-t/5$ respectively. Completing squares gives $J\ge-t^2/4$.

A strict upper or lower eigenvalue gives respectively $\sum w_j a_j>(1-w_0)t$ or the reverse strict inequality. The weights are affine in the four shares, so the same strict inequality must hold at some vertex of the allocation simplex.

**At a vertex with fixed means**, one of the three groups absorbs the whole deficit. The light weights are between $\alpha-d/176$ and $\alpha$, and $w_0$ lies between $\alpha-d/188$ and $\alpha$. These follow by dividing the deficit by the number of unselected slots in the chosen group, at least 176. Thus

$$
 3\max_{j>0} w_j\le1-w_0,\qquad
 1-w_0< (61/20)\min_{j>0} w_j .
$$

At the top $\delta\ge1$ and $U\ge t^2/4-4t+100>0$. At the bottom $`\delta<t/20`$. For $\delta\le0$ the bound on $J$ gives $L>0$. For $\delta\ge1$ one needs $t>20$, so $L>t^2/4-88t/20>0$.

**At the vertex changing the means alone**, the weights in order, including silence, are $(587,591,591,588,588,567,567,567)/2357$. Upon dividing by $3/2357$ the light weights are $197,197,196,196,189,189,189$ and the target is 590. The top inequality again implies $\delta\ge1$, since $197+197+196=590$ and each rank on the eigenspace is at most $t$. At the bottom,

$$
 196\delta < x+y+7(e+f+g).
$$

Insert that upper bound into $L$. The three linear coefficients in $J$ can decrease respectively by $88/196$, $616/196$ and $616/196$. The resulting coefficients are at least $-2t/5,-3t/5,-t/4$ respectively. Completing squares loses at most $`(2/25+18/100+1/64)t^2<t^2/2`$. Again $L>0$.

This rules out a nonscalar minimum for every allocation. The trace fixes the scalar, which proves the assertion. The [Lean file](../../../papers/relay-2026-12-28/Inside-R302/Record.lean) checks the two expansions and the dimension inequalities under the displayed scalar conditions. The variational, geometric and matrix realization arguments are on paper.

## 3. Keeping the other input means too

When $z_M=0$, the vacuum columns have block traces $Dr_j/S$. The remaining 760-dimensional complement inherits compressed output effects with normalized traces $r_j/S$. The following argument from R301 allows us to split the complement into the other input sizes while preserving those means. If $z_M>0$ the other means cannot all be prescribed at those values because each row sum is fixed.

Center the compressed effects by subtracting their normalized traces times identity. Only seven traceless Hermitian constraints $A_i$ remain since they sum to zero before eliminating one. In a space of size $k+h$ with $\min(k,h)\ge10$, minimize $\sum e_i^2$ for $e_i=\mathrm{Tr}(PA_i)$ over rank-$`k`$ projections. At a positive minimum $H=\sum e_i A_i$ commutes with $P$. Its inside mean is strictly larger than the outside mean since $\mathrm{Tr}(PH)=\sum e_i^2$ and $`\mathrm{Tr}\,H=0`$.

At some threshold the fraction of eigenvalues above the threshold is greater inside than outside. Otherwise the means would be ordered the other way. If the respective counts are $u,v$, then $u(h-v)\ge\min(k,h)$. For $k\ge h$ use $u\ge v+1$. For $`k<h`$ use $h-v\ge k-u+1$. Therefore at least ten rotation entries go strictly downhill. Kill the seven first derivatives with a nonzero such rotation. The second derivative of the objective is then $4\sum(\nu-\lambda)|z|^2<0$ by the same two-plane calculation, contradicting minimality. A projection with all seven traces zero exists. Remove its range and repeat. Every required sector has at least ten dimensions and the last one is automatic.

This completion fixes means on uniform inputs. It does not control the phases of the remaining columns, the time taken by the interaction, or the geometry in which it could be implemented.
