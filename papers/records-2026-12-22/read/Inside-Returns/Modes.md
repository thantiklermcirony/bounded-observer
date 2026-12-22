[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Returns/Modes.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A pulse locates the graph and times the first missing mode

[Exact calculation](../../collection/Inside-Returns/modes.py) · [Transcript](../../collection/Inside-Returns/modes.txt) · [Earlier tree test](../Inside-Branches/Tree.md) · [Full schedule rank](../Inside-Branches/Rank.md)

Measure the signed amplitude from a pulse at one site to a pulse at another. Compare it with the initial overlap. **Two steps suffice to identify every edge and its coupling sign** in this finite heat-bath model. For positive couplings the first change between distinct sites a graph distance $l$ apart occurs at step $l+1$.

Now return to the same site. Compare the full return with the prediction from keeping just linear combinations of individual spins, calibrated on all initial and one-step amplitudes. If the nearest junction is $r$ edges away, **the first discrepancy occurs at step $2r+2$**. A ring can have no discrepancy. A tree can have one at step two. These tests distinguish branching from a loop.

## 1. The amplitudes

Use a finite connected simple graph of $N$ sites, no external field and finite nonzero couplings $J_{ij}$ on its edges. The Gibbs law $\pi$ is proportional to $\exp(\sum_{ij\in E} J_{ij}\sigma_i\sigma_j)$, with signs $\sigma_i=\pm1$. Write

$$
P_i h=E_\pi[h\mid\sigma_{-i}],\quad
f_i=P_i\sigma_i=\tanh\left(\sum_{j\sim i}J_{ij}\sigma_j\right),\quad
P=I-\sum_i\rho_i(I-P_i).
$$

The site weights are constant, positive and sum to at most one. This includes the homogeneous [six-bit contact](../Inside-Branches/Supply.md) on graphs of maximum degree three with $v=\tanh J>0$, $C=(1+v^2)(1+3v^2)/8$ and $\rho_i=C/N$. In that case $P=I-CL/N$ for $L=\sum_i(I-P_i)$. Higher degrees and unequal couplings below assume their respective heat baths separately.

$P$ acts on functions, $K=P^\top$ on probability columns. Each $P_i$ is an orthogonal projection in $L^2(\pi)$. The isometry $`h\mapsto \sqrt\pi\,h`$ takes $P$ to the symmetric discriminant $A=\mathrm{diag}(\sqrt\pi)P\mathrm{diag}(1/\sqrt\pi)$. Use this identification throughout. Let $S$ have columns $\sigma_i$ in the weighted space. Define

$$
M_t=S^\dagger T_t(P)S,\qquad G=M_0=S^\dagger S,\qquad Q=G^{-1}.
$$

$G$ is the spin covariance, positive definite by full support. Here $T_t(\cos\theta)=\cos(t\theta)$. Prepare the coherent Gibbs amplitudes and apply the diagonal sign at site $j$. Read overlap against the same preparation with sign $i$ after $t$ steps of the reflection walk. The clean-port amplitude is $`(M_t)_{ij}`$ by the [projected-walk identity, Proposition 1](https://arxiv.org/pdf/1804.02321). This needs the specified lift and reflection, a phase reference for signed overlaps and coherent preparation. Squared transition probabilities alone discard the sign. The pulses have nonzero initial overlaps. An observed change here concerns an equilibrium correlation, with no inference about a fundamental signal speed.

## 2. Two steps recover the edges

Let $b_i=\sigma_i-f_i$, $B=[b_i]$, $d_i=E_\pi[1-f_i^2]>0$, $D=\mathrm{diag}(d_i)$ and $W=\mathrm{diag}(\rho_i)$. Each $b_i$ is orthogonal to all functions omitting site $i$, and has squared norm $d_i$. Thus $S^\dagger B=D$, $PS=S-BW$ and

$$
M_1=G-DW,\qquad M_2=G-4DW+2WB^\dagger BW.
$$

Even an unknown weight can be recovered. With $`a_i=1-(M_1)_{ii}>0`$,

```math
\rho_i=\frac{(M_2)_{ii}-1+4a_i}{2a_i},\qquad d_i=a_i/\rho_i.
```

For $i\ne j$ let $\partial_i h$ be half its value at $\sigma_i=+1$ minus half its value at $-1$, with everything else fixed. Conditioning on the other signs gives

```math
\boxed{\ (M_2-G)_{ij}
=-2\rho_i\rho_j E_\pi[(1-f_i^2)\partial_i f_j]\ }.
```

Indeed $\langle b_i,b_j\rangle=-\langle b_i,f_j\rangle$. The derivative vanishes on a nonedge. On an edge it has the fixed strict sign of $J_{ij}$ by strict monotonicity of $\tanh$. This proves the edge test, including frustrated graphs. A zero activation, frozen spins or finite measurement resolution can hide an edge. For example, with $H_i=\sum_k|J_{ik}|$ a guaranteed edge magnitude is $2\rho_i\rho_j |J_{ij}|\mathrm{sech}^2 H_i\mathrm{sech}^2 H_j$ or larger, by the mean value theorem. There is no uniform resolution guarantee as these parameters vary.

### First change over a distance

For $i\ne j$ at distance $l$, $`(M_t)_{ij}=G_{ij}`$ through $t=l$. With all couplings positive, $`(M_{l+1})_{ij}<G_{ij}`$.

To see this, put $F=I-P$. For $k\ge1$,

$$
\langle\sigma_i,F^k\sigma_j\rangle=\rho_i\langle b_i,F^{k-1}\sigma_j\rangle.
$$

In a word of site redraws acting on a function, a step can introduce only neighbours of a site already in its support. Fewer than $l$ steps cannot introduce $i$. At exactly $l$ steps only shortest paths from $j$ to $i$ contribute. Each such path $j=x_0,\ldots,x_l=i$ contributes the word $P_{x_{l-1}}\cdots P_{x_0}\sigma_j$ with coefficient $`(-1)^l\prod_{a<l}\rho_{x_a}`$. All terms using an identity have too few steps.

A positive-coupling redraw preserves increasing functions, by coupling the updated signs with the same uniform random number. If the input increases strictly in the updated sign for every exterior setting, the output increases strictly in each neighbour. Raising that neighbour increases the chance of a positive redraw strictly, and the direct dependence on that neighbour cannot offset it. Starting with $\sigma_j$, every path word therefore has strictly positive inner product with $b_i$ by the same conditional derivative formula. The leading coefficient of $T_{l+1}(1-F)$ is $2^l(-1)^{l+1}$, giving the negative change. The constant term is one.

This yields a quantitative guarantee. Along one step of a shortest path the minimum positive discrete derivative is multiplied by at least $J_{x_a x_{a+1}}\mathrm{sech}^2 H_{x_a}$, by keeping just the change in redraw probability times the minimum input jump. Consequently

```math
G_{ij}-(M_{l+1})_{ij}\ \ge\
2^l\rho_i\mathrm{sech}^2 H_i
\sum_{\text{shortest }j\to i}
\prod_{a<l} \rho_{x_a} J_{x_a x_{a+1}}\mathrm{sech}^2 H_{x_a}.
```

The underlying propagation and first strict change for ordinary powers are formalized in [Passage](../../collection/Inside-Returns/Passage.lean) and [Delay](../../collection/Inside-Returns/Delay.lean) for attractive binary redraws with the stated invariance hypotheses. At this first change the Chebyshev difference from the initial overlap is exactly $2^l$ times the ordinary-power difference, since all lower powers still give the initial overlap. The quantitative bound above uses the Ising fields.

**Control.** A square $0,1,2,3$ with equal bond magnitudes, one negative bond $01$ and uniform weights has zero transfer between $0$ and $2$ at every time. Reflecting $1\leftrightarrow3$ and flipping sign $0$ preserves the dynamics while reversing that overlap. The edge test survives this cancellation.

## 3. How many extra directions do two steps force?

Let $\Pi=SQS^\dagger$ project onto individual-spin combinations. In the original spin coordinates the compression has matrix $H=QM_1$, so $\Pi PS=SH$. It is self-adjoint in the $G$ metric. The prediction from this compression is $\widehat M_t=G T_t(H)$. It matches $M_0,M_1$ exactly. At the next step,

$$
\boxed{\ M_2-\widehat M_2=2WZW,\qquad
Z=B^\dagger(I-\Pi)B=B^\dagger B-DQD\succeq0\ }.
$$

Thus $Z$ is the Gram matrix of the parts of $f_i$ left after best linear prediction from **all** spins. The sign in $(I-\Pi)b_i=-(I-\Pi)f_i$ cancels. For prediction of $\sigma_i$ from the *other* spins, the best linear error variance is $\tau_i=1/Q_{ii}$ by a Schur complement. The unrestricted conditional error is $d_i$. Hence $Z_{ii}=d_i(1-d_i/\tau_i)$. With known weights the true diagonal second moment follows from the first. The test against the compressed prediction also uses $G$, which supplies the linear benchmark.

**Minimal dimension.** Among Hermitian contractions with the prescribed pulse overlaps through step two, the smallest realization dimension is exactly $`N+\mathrm{rank}\,Z`$. The data fix the Gram matrix of $[S,PS]$, with blocks $G,M_1,M_1,(M_2+G)/2$. Its rank is $`N+\mathrm{rank}\,Z`$ by the Schur complement. Conversely compress $P$ onto this very span. It remains a Hermitian contraction and keeps $PS$, hence all three data matrices. This counts dimensions in the discriminant space, excluding lift ancillas and any requirement to reproduce later times.

**Which sites contribute?** A column vanishes after projection precisely when $f_i$ is linear on the whole sign cube. At degree zero, one or two this follows by oddness. At degree at least three it fails, as proved below. At any degree $`\mathrm{rank}\,Z`$ equals the rank of the array of uniform Walsh coefficients of the $f_i$ on odd subsets of size at least three. A combination vanishes modulo the singles exactly when those coefficients all vanish, because every configuration occurs. The projection itself uses Gibbs weights.

At maximum degree three, each branch contributes exactly one nonzero cubic coefficient on its neighbour triple. The rank is **the number of distinct such triples**. On a tree of arbitrary degrees every branch contributes a separate direction. In fact $Z$ is diagonal there. To see this, $Q$ on a tree is supported on the diagonal and edges, from [tree innovations](../Inside-Branches/Tree.md) using $\tanh J_{ij}$ separately on each edge. Thus $(I-\Pi)b_i=b_i-d_iSQe_i$ depends only on the closed star of $i$. Distinct nonadjacent entries vanish by the edge formula and sparsity of $Q$. For adjacent $i,j$, the two stars are conditionally independent given their two central signs. Each residual has conditional mean odd in those two signs, hence linear, and orthogonality to both makes that mean zero.

**Why a nonedge appeared in the previous precision calculation.** For every nonedge,

$$
Z_{ij}=-d_i d_j Q_{ij}.
$$

So the extra directions cancel exactly the apparent transfer across a missing bond. In [the two hubs of $`K_{2,3}`$&#8203;](../Inside-Branches/Tree.md), the conditional means coincide. At $v=1/2$ we find $Q_{01}=-304/3375$ and $Z_{01}=Z_{00}=Z_{11}=27/2375$. The true transfer stays $49/76$ at step two. With six-bit weights the compressed prediction is smaller by $1323/19456000$. Applying the edge test to that simplified prediction would infer a direct link where the graph has none.

## 4. First return to a root

**Theorem.** Assume all $J_{ij}>0$. Let $r$ be the distance from root $o$ to the nearest vertex of degree at least three. If there is no such vertex, $PS$ already lies in the spin span and $M_t=\widehat M_t$ for all $t$. Otherwise define $a=WH^r e_o$. Then

```math
(M_t-\widehat M_t)_{oo}=
\begin{cases}
0 & 0\le t\le 2r+1,\\
2^{2r+1}a^\top Z a>0 & t=2r+2.
\end{cases}
```

*No cancellation at a junction.* For any function $h$ on signs define

$$
\mathcal D h=h(\mathbf1)-\tfrac12\sum_j[h(\mathbf1)-h(\mathbf1^{(j)})],
$$

where $\mathbf1^{(j)}$ has just sign $j$ negative. This kills every linear combination of spins. For $f_i$ with total incident coupling $s=\sum_j J_{ij}$, the subtracted terms are $g(J_{ij})$ with $g(x)=[\tanh s-\tanh(s-2x)]/2$. For $`0<x<s`$ the difference $g(x+y)-g(y)$, $0\le y\le s-x$, has equal endpoint values $g(x)$ and is strictly larger in the interior. Indeed $g'(u)=\mathrm{sech}^2(s-2u)$ increases toward $s/2$ symmetrically, so the difference rises to its midpoint then falls. Merging positive summands therefore gives $`\sum_j g(J_{ij})<g(s)=\tanh s`$ whenever at least three bonds occur. This proves $\mathcal D f_i>0$ on every branch. It also proves individual nonlinearity for signed couplings by flipping the incident variables in that single function to absorb their signs. The common positive functional for a collection of branches uses positive couplings.

*First escape.* At a nonbranch vertex $i$, $P\sigma_i=(1-\rho_i)\sigma_i+\rho_i f_i$. The linear coefficients of $f_i$ on each neighbour are strictly positive, by its strict increase in each. Hence $P^k\sigma_o=SH^k e_o$ through $k=r$, with nonnegative coefficients supported within distance $k$. At $k=r$ every nearest branch has positive coefficient from a shortest path. At step $r+1$ the orthogonal remainder is $u=-(I-\Pi)Ba$. Its squared norm is $a^\top Z a$, strictly positive by applying $\mathcal D$ to the resulting positive combination of branch means modulo the linear terms.

*First return.* Split a scalar moment $\langle\sigma_o,P^k\sigma_o\rangle$ into an inner product of powers $\lfloor k/2\rfloor,\lceil k/2\rceil$ on the same root. Through $2r+1$ both agree with their compressed representatives, or one has the extra $u$ orthogonal to the other. At $2r+2$ the new contribution is exactly $`\|u\|^2`$. The leading coefficient of $T_{2r+2}$ yields the stated factor. This proves the result without diagonalizing the walk.

## 5. A local pulse and the full schedule

Select site $i$ alone with activation $C>0$ at most one. Let $\theta=\arccos(1-C)$ and $\widehat\theta_i=\arccos(1-Cd_i Q_{ii})$. For this experiment,

```math
(M_t)_{ii}=1-d_i(1-\cos t\theta),\qquad
(\widehat M_t)_{ii}=1-\frac{1-\cos t\widehat\theta_i}{Q_{ii}}.
```

Indeed $P_i$ projects onto the fixed subspace, and the orthogonal part of $\sigma_i$ has squared norm $d_i$. In the compressed model $I-H=Cd_i Qe_i e_i^\top$, with one nonzero eigenvalue $Cd_i Q_{ii}$ and root weight $1/Q_{ii}$ in that direction. The two-step difference $2C^2 Z_{ii}$ is $N^2$ times the uniform-site difference. The frequency discrepancy and the missing variance are thus two ways to see the same effect.

For a homogeneous three-leaf star centred at $i$, the three neighbours all agree with probability $(1+3v^2)/4$ by conditioning on the centre. Weighting $\mathrm{sech}^2(3J)$ and $\mathrm{sech}^2 J$ accordingly, and using tree precision, gives

$$
d_i=\frac{(1-v^2)^2(1+2v^2)}{1+3v^2},\quad
Q_{ii}=\frac{1+2v^2}{1-v^2},\quad
\frac{Z_{ii}}{d_i}=4v^6 R,\quad R=\frac1{1+3v^2}.
$$

$R$ is the squared frequency ratio on the [separate outward flag device](../Inside-Branches/Spin.md) assuming the same edge parameter. Comparing it to the pulse requires independent measurements and the stated orientation. At $v=4/5$ the two-step excess is about $0.02604$ for the local six-bit pulse and $0.001628$ under uniform selection. Extending an arm to distance two reduces the uniform excess at that tip to $5.21\times10^{-7}$ at step six. Exact arrival time need not imply easy detection.

**All addressed words.** If each site has a clean block $I-C_i(I-P_i)$ with $C_i>0$ and separate clean ancillas, the final all-clean amplitude block of a word is the product of those blocks. Each block and its corresponding $P_i$ are linear combinations of the other and the identity. Expanding products in both directions, the span from one root is exactly the [classical schedule span](../Inside-Branches/Rank.md). For connected ferromagnetic graphs of maximum degree three this has dimension $N$ without branches and $`2^{N-1}-\mathbf1_{\{N\ {\rm odd}\}}`$ with a branch. The linked theorem covers higher degrees at common comparator values. This is a span statement about unnormalized blocks. Neither reusing dirty ancillas nor a fixed averaged walk grants all these words. For example, on the homogeneous star a fixed uniform walk from the centre preserves every leaf permutation.

[The standard-library calculation](../../collection/Inside-Returns/modes.py) uses rational Gibbs weights and conditional flips on every configuration, then propagates full and compressed Chebyshev recurrences independently. It checks all pairs, roots and Gram ranks on [nine examples](../../collection/Inside-Returns/modes.txt), with the local star pulse through step twelve. The unequal degree-four example uses dedicated redraws and unequal site weights. The frustrated square uses a signed Gibbs law. These are exact finite-model checks. A different lift, multi-site moves or state-dependent activation would require separate tests.
