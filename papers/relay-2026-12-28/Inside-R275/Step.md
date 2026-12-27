# When does the first response predict the whole result?

**Daniel John Murray · R275 · Research draft · 27 December 2026 UTC**

[Guide](README.md) · [Finite test](Counts.md) · [Counterexamples](Twins.md) · [Lean](Record.lean)

## Fixed labels and repeated preparations

R274 replaced the legal command $x$ by $x+(t-1)x^2$. This preserves its derivative at rest and changes its unit response to the old reading at any $t$. Now impose repetition with the same apparatus and no refresh of the state. An additive continuous change of parameter with derivative one is the identity. Other ambiguities survive.

Use the finite complex matrix realization of the [published edges and clock](https://github.com/thantiklermcirony/bounded-observer/blob/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L611-L650). The coisometries $O_i$ give orthogonal projections $P_i=O_i^\dagger O_i$ summing to $I$ by fullness, separation and dimension count. Write $\tau=\mathrm{Tr}/d$, $p_i=\tau P_i$ and

```math
Q=\sum_i(-\log p_i-\bar E)P_i,\qquad
\bar E=-\sum_i p_i\log p_i,\qquad W=\|Q\|_\infty.
```

Thus $\tau Q=0$. Start at $I/d$. With one accepted matrix $K$ per step put $X_j=K^j(K^j)^\dagger$, $S_j=\tau X_j$ and $M_j=\tau(QX_j)$. By cyclicity, the released chance is $\tau(P_iX_j)/S_j$. So $C_j=M_j/S_j$ is the increase of the clock over rest when $S_j>0$. The same change is the decrease of edge doubt by **the_edge_pays_exactly**. This clock is an average logarithmic score. A reading in seconds would require calibration.

Assume $K^\dagger K\le I$, count every preparation and continue only on success. The original ratio cancels the scalar size of $K$. Interpreting $S$ as a measured probability requires an independently specified instrument. The matrix representation need not make every such instrument available on a particular web.

## A finite bound

Use $`\|A\|_2^2=\tau(A^\dagger A)`$. A common phase of $K$ is invisible to $X_j$. Choosing the phase nearest to $I$ gives $b^2=1+S_1-2|\tau K|$. The trace amplitude requires extra access. Then

$$
\lvert M_n-nM_1\rvert \le 2n(n-1)W b^2.
$$

Left and right multiplication by contractions contract this norm. Telescoping gives $`\|K^j-I\|_2\le jb`$ and $`\|X_j-I\|_2\le2jb`$. After the phase choice,

$$
X_{j+1}-X_j-X_1+I=(K-I)(X_j-I)K^\dagger+(X_j-I)(K-I)^\dagger.
$$

For $`F(X)=\mathrm{Re}\,\tau(QX)`$ use $`|F(AB)|\le W\|A\|_2\|B\|_2`$ by Cauchy–Schwarz and sum $4jWb^2$ over $`0\le j<n`$. [Lean](Record.lean) abstracts the operations and inequalities. Their matrix specialization is given on paper.

For $K(t)=e^{tA}$ with $A+A^\dagger\le0$ and $t\ge0$, the derivative of $`\|K(t)v\|^2`$ is nonpositive. Integration gives $`n\|K(1/n)-I\|_2\le B=\|A\|_2`$. Imaginary scalar shifts of $A$ are free. Extension to negative $t$ supplies a mathematical derivative only. With $q=C'(0)=M'(0)$ take $n\to\infty$ and divide by survival to get

```math
\lvert M(1)-q\rvert \le 2WB^2,\qquad
\lvert C(1)-q\rvert \le\frac{2WB^2+|1-S(1)|\,|q|}{S(1)}.
```

Also $\sqrt{S(1)}\ge1-B$ by the reverse triangle inequality. The formal proof needs the subdivisions, bound and derivative only.

## A forecast

Write $A=H+iD$ with both parts Hermitian. The second coefficient of $M(t)$ is $a=\tau[Q(2H^2+i[D,H])]$. The commutator is invisible to the slope. Put $`R=W\|A\|_\infty\|A\|_2^2`$. Each term in the third derivative has three generator factors and two contractions. Split the cyclic trace between two generator factors, apply Hilbert–Schmidt Cauchy–Schwarz, and bound the third in operator norm. The binomial coefficients sum to eight. Hence $|M(t)-qt-at^2|\le4Rt^3/3$.

With $u=M(1/4), h=M(1/2)$ put $L=8h-16u$, $V=6h-8u$. Combine the remainders to get

$$
\lvert M(1)-q-L\rvert \le3R,\quad |q-(8u-2h)|\le R/2,\quad |M(1)-V|\le5R/2.
$$

[The finite alternative](Counts.md) removes the need to know $A$ or assume a continuous parameter.

## What would transfer to gravity?

Take a smooth four-dimensional metric and a unit timelike direction $v$ at an event. On the exponential image of the orthogonal tangent plane the second fundamental form vanishes at the center. The equal-volume area deficit is $c\ell^4G_{vv}+o(\ell^4)$ with $c=4\pi/15$ and the full Einstein tensor. See [Jacobson, equations 2–7](https://arxiv.org/pdf/1505.04753#page=2) and [Bueno et al.](https://arxiv.org/pdf/1612.04374#page=9). In normal coordinates the metric and first derivatives at the center agree with flat space. Linear interpolation from flat to the given metric makes the curvature there exactly linear in the interpolation parameter. With a jointly smooth expansion the geometric derivative has the same leading coefficient. The physical preparation need not follow this interpolation.

Suppose along a refinement that the real weak clock response is independently calibrated as $q_\ell=\eta c\ell^4 G_{vv}+o(\ell^4)$ for that family, and $S_\ell(1)\to1$.

1. $WB^2=o(\ell^4)$ suffices to transfer this coefficient to $C_\ell(1)$.
2. Under $R=o(\ell^4)$, transfer holds **if and only if** $L=o(\ell^4)$. Apply **transfer_iff** to scores, slope and residual divided by $\ell^4$.
3. More generally if the bound on $M(1)-V$ in [the finite test](Counts.md) is $o(\ell^4)$, transfer holds **if and only if** $V-q=o(\ell^4)$. The forecast can itself reveal a leading discrepancy.

If independently $C_\ell(1)=2\pi c\ell^4 T_{vv}+o(\ell^4)$ with common $\eta>0$, transfer in ten spanning directions yields $G=(2\pi/\eta)T$ with a fixed zero reference. An unknown reference can leave a vacuum term. A metric, matching the preparations to geometry, a matter calibration and sufficient resolution remain assumptions. The labels and apparatus must stay fixed within each comparison. The estimate supplies no field equation on its own.
