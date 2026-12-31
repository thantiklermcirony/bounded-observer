# How much disagreement must a surviving record leave?

**Daniel John Murray · Bounded Observer R526 · 31 December 2026 · Research draft**  
[Overview](README.md) · [Application](Menu.md) · [Calculations](tag.py) · [Lean scope](Kernels.md)

Two readers compare settings in pairs on fresh preparations. At one end they read a label as written. At the other they read it with selected names exchanged. How closely can neighbouring readings agree?

## 1. Before choosing a physical model

Use finitely many labels. Select disjoint pairs to exchange, leaving other labels unchanged. Call this permutation $\pi$. Alice uses the even settings, Bob the odd ones. Setting $L$ for even $L\ge4$ is Alice's setting zero with the recorded output renamed by $\pi$. Sample one adjacent pair per trial, orient its answers in increasing index order and put

$$
e_j=\Pr(Y_j\ne Y_{j+1}\mid \text{edge }j),\qquad C_L=\sum_{j=0}^{L-1}e_j.
$$

This sum can exceed one. Assume the same marginal distribution on both appearances of each setting, as follows for a common preparation, independent choice of edge and no influence of the remote input on the local marginal. For the setting-zero distribution $p_0$,

```math
\sum_{\{a,b\}\ \mathrm{swapped}}|p_0(a)-p_0(b)|=\tfrac12\|p_0-\pi p_0\|_1\le C_L.
```

Each joint table couples its two marginals. Each mismatch moves at most one unit of probability. Apply the triangle inequality along the chain. If appearances differ, add their total variation distances at the joins, including any endpoint discrepancy after renaming. A device that sees the edge identity can forge agreement. Rename outside the devices. Use a fixed rule for missing replies, never favourable deletion.

This uses probability tables and how they overlap. It assumes no spatial metric, inner products or Born rule. Identification of the **best possible** cost below uses quantum assumptions.

## 2. Exact quantum result

Use the normalized pure state

```math
|\Psi\rangle=\sum_i |i\rangle_A |i\rangle_B |v_i\rangle_E,\qquad
\sum_i\|v_i\|^2=1 .
```

Each reader controls only its label register. Allow local positive operator valued measurements with the common label alphabet and independent apparatus ancillas. Exclude any other shared resource or side channel available to the readers. $E$ includes everything else and a purification if needed. There is no promise that anyone can actually measure all of $E$. Write $\rho_i=|v_i\rangle\langle v_i|$, $`p_i=\|v_i\|^2`$. Setting zero reads the computational basis. Use standard quantum probabilities.

**Theorem.** For this source and access model,

```math
\inf_{L,\ \mathrm{settings}} C_L
=\sum_{\{a,b\}}\|\rho_a-\rho_b\|_1
=\sum_{\{a,b\}}\sqrt{(p_a+p_b)^2-4|\langle v_a,v_b\rangle|^2}.
```

Count each exchanged pair once. A finite sequence attains the infimum if and only if $\langle v_a,v_b\rangle=0$ in every exchanged pair, including empty pairs.

**Meaning.** Given the identity of a pair of mass $s=p_a+p_b>0$, the best possible probability of guessing its member from $E$ is $(1+D)/2$, where $`D=\|\rho_a-\rho_b\|_1/s`$. A binary effect $F$ gives conditional success $(p_b+\mathrm{Tr}[F(\rho_a-\rho_b)])/s$. Maximize by projecting onto the positive spectrum. The optimum may use a different measurement for each announced pair. Unequal prior weights already carry information. For equal priors $D=0$ when the outside states coincide and $D=1$ when perfectly distinguishable. The infimum sums the advantages above chance, doubled and weighted by pair mass.

### Lower bound, allowing the measurements to mix pairs

Let $X^j_{ik}$ be the positive unnormalized state on $E$ for outcomes $i,k$ on edge $j$. Its trace is the joint probability. Its row and column sums are the corresponding conditional states $`R^j_i,R^{j+1}_k`$ at the vertices, since the other measurement sums to identity. Thus

```math
\sum_i\|R_i^j-R_i^{j+1}\|_1
\le \sum_{i\ne k}(\|X^j_{ik}\|_1+\|X^j_{ki}\|_1)=2e_j.
```

The diagonal cancels. Sum and telescope, with $R_i^0=\rho_i$ and $R_i^L=\rho_{\pi(i)}$. The trace norm of the difference on each pair follows by diagonalizing in the span of its two vectors. Its trace is $p_a-p_b$, its two-dimensional determinant $|\langle v_a,v_b\rangle|^2-p_ap_b\le0$, padding a zero eigenvalue if necessary. This proves both the bound and the radical.

### Attaining the limit by finite designs

Measure in a direct sum of the swapped two-dimensional blocks and untouched singletons. This removes cross terms between blocks in the observed joint probabilities. No sorting or rejection of trials is required. For each nonempty pair let $V=2|\langle v_a,v_b\rangle|/s$, so $V^2+D^2=1$. Choose a constant phase convention to make the overlap real and nonnegative. It leaves the endpoint projectors unchanged. In the block use the two eigenvalues of

```math
M(z)=z Z+\sqrt{1-z^2}\,X
```

as the two labels, where $Z$ is diagonal with entries $1,-1$ and $X$ exchanges the basis vectors. Endpoints are $z_0=1,z_L=-1$. Direct multiplication gives the block's unconditional contribution at neighbouring $x,y$,

$$
e(x,y)=\frac{s}{2}(1-xy-V\sqrt{1-x^2}\sqrt{1-y^2}).
$$

* When $D=1$, stay at the first basis and change labels once. The cost is exactly $s$.
* When $D=0$, set $z_j=\cos(\pi j/L)$. The cost is $sL\sin^2(\pi/(2L))$, which falls to zero.
* When $`0<D<1`$, put $m=L/2$, $`h=\mathrm{atanh}\,D`$ and use $z_j=\tanh((m-j)h)$ for **interior** settings only. For successive interior values, $y=(x-D)/(1-Dx)$, hence $x-y=D(1-xy)$ and $\sqrt{1-x^2}\sqrt{1-y^2}=V(1-xy)$. The cost is $sD(x-y)/2$.

The interior terms telescope and the two end edges each cost $s(1-z_1)/2$. For $r=(1+D)/(1-D)$ the total for the third case is

$$
sD+s(1-D)(1-z_1)=sD+\frac{2s(1-D)}{1+r^{m-1}} .
$$

Every block can use the same length. There are finitely many. This proves the matching infimum. The spacing is uniform in the coordinate $`\mathrm{atanh}\,z`$ on the interior. It comes from the addition formula for a bounded contrast. This observation says nothing by itself about the curvature of physical space.

## 3. Why finite equality fails

Here is a quantitative bound for arbitrary intermediate measurements. Write $B$ for the infimum above, $T_i=\mathrm{sign}(\rho_i-\rho_{\pi(i)})$, with sign zero on the kernel. Thus $T_{\pi(i)}=-T_i$. Put $W_i=I-T_i$, $`w_i=\|\sqrt{W_i}v_i\|`$, $`K_i=\max_t\|\sqrt{W_i}v_t\|`$. Then

```math
C_L-B\ \ge\ \frac12\sum_{\substack{i\ \mathrm{exchanged}\\ w_i>0}}
\frac{w_i^2}{\sum_{k=0}^{m-1}(K_i/w_i)^{2k}} .
```

The sum now runs over individual labels. For each pair $w_a^2+w_b^2=s(1-D)$ by the definition of the sign operator. The bound is strictly positive whenever an exchanged pair has nonzero overlap.

**Proof.** Telescope the expectations of $T_i$ along the chain. The resulting difference at the endpoints, summed over labels, is $2B$. Consequently

$$
2(C_L-B)=
\sum_{j,i\ne k}\mathrm{Tr}\big[(I-T_i)X^j_{ik}+(I+T_k)X^j_{ik}\big].
$$

All terms are nonnegative. On the first half keep the outgoing terms for label $i$. On the second half run backwards and keep the incoming terms for $\pi(i)$. The weight in both cases is $W_i$. No term is counted twice.

Follow one of these two paths from its endpoint for a fixed $i$ with $w_i>0$. Let $M,N$ be consecutive effects for the followed label, $u=1-M_{ii}$, $u'=1-N_{ii}$. With tensor factors ordered in the direction of travel and $\chi=\sum_t|tt\rangle\sqrt{W_i}v_t$, the retained term summed over other answers is

```math
b=\|(\sqrt M\otimes\sqrt{I-N}\otimes I)\chi\|^2.
```

Project the first output onto $\langle i|$. Replacing $\sqrt M$ there by identity gives a vector of norm $w_i\sqrt{u'}$. The change in norm is bounded by $K_i\sqrt u$. Indeed the second operator is a contraction, the second basis vectors before it are orthogonal, and $(I-\sqrt M)^2\le I-M$. Thus $w_i\sqrt{u'}\le\sqrt b+K_i\sqrt u$. At either endpoint $u=0$ for this follow rule. Iterate and apply Cauchy–Schwarz to get

$$
w_i^2 u_{\rm midpoint}\ \le\
\left(\sum_{k=0}^{m-1}(K_i/w_i)^{2k}\right)\sum_{\rm path} b.
$$

The two midpoint deficits sum to at least one since two distinct effects of the same measurement sum to at most identity. Add both inequalities and sum over $i$. This proves the claim. Orthogonal pairs attain equality by the single jump already given.

**One exchanged pair as the entire alphabet.** For $`0<D<1`$ the excess is between

$$
\frac{s(1-D)}{2\sum_{k=0}^{m-1}r^k}
\quad\text{and}\quad
\frac{2s(1-D)}{1+r^{m-1}} .
$$

Indeed for linearly independent vectors the sign operator on their span equals $[2(\rho_a-\rho_b)-(p_a-p_b)I]/(sD)$. Substitution gives $\langle v_b,W_a v_b\rangle=r w_a^2$ and the reversed identity. For parallel vectors of unequal weight, only the lighter label has positive $w_i$ and the ratio is the same. Thus $K_i^2=r w_i^2$ wherever needed. The upper and lower bounds have the same exponential rate for each fixed interior $D$. At $D=0$ the bounds become $s/L$ and $sL\sin^2(\pi/(2L))$. These are bounds on the optimum, with no claim that the upper construction minimizes cost at every finite length.

## 4. Credit and scope

The binary conditional triangle argument appears in [Colbeck and Renner, supplement S.15–17](https://arxiv.org/pdf/1005.5173). The interior construction is a Hardy ladder. See [Portmann, Branciard and Gisin, appendices A and B, especially B10](https://arxiv.org/pdf/1204.2982). The block correlator here has the same form even when the two readers alone are in a mixed state. For a many-outcome precedent see [Barrett, Kent and Pironio](https://arxiv.org/abs/quant-ph/0605182). We use these ideas for the fixed-endpoint exchange of many pairs with side information, including a finite lower bound and the R525 application. No priority claim.

The trace-norm calculation is a conditional quantum theorem. The independent operational inequality in section 1 can be checked even if this physical model fails. The two must be kept separate when asking whether the programme derives quantum probabilities. [Formal boundaries](Kernels.md) · [Synthetic checks](tag.txt)
