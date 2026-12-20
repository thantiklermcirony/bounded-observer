# Exactly which records pass a fixed number of copies?

**Status.** Proposed mathematical extension of Murray’s [finite-dimensional trace theorem](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/for-experts-2026-12-17/traces.tex#L46-L104). The argument is on paper with independent finite checks. It has not undergone peer review or Lean verification. No priority claim is made.

## 1. Classification

Use the one-object law in [the source](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L100-L110). Let $S$ be an arbitrary monoid with an involution satisfying $`(ab)^*=b^*a^*`$. Let $W:S\to\mathbb C$ satisfy $W(1)=n>0$, where $n$ is real and need not be integer. Extend $W$ linearly to $\mathbb C[S]$.

For a journey $x=(a,\sigma)$ with $k$ labels and a permutation, and a second journey $y=(b,\tau)$, put $\pi=\tau\sigma^{-1}$ and $`u_t=a_{\sigma^{-1}(t)}^* b_{\sigma^{-1}(t)}`$. Define

```math
G_k(x,y)=\prod_{C\text{ cycle of }\pi} W\!\left(u_h u_{\pi(h)}\cdots u_{\pi^{|C|-1}(h)}\right),
\qquad h=\max C \ \text{in each factor}.
```

$P_k$ means that every finite Gram matrix $[G_k(x_i,x_j)]$ is positive semidefinite. Mixed journeys can use arbitrary complex coefficients. The choice of the largest index matters before traciality is known.

**Theorem.** Fix an integer $k\ge2$. Then $P_k$ holds if and only if $P_1$ holds, the null space $`N=\{a:W(a^*a)=0\}`$ is a two-sided $`*`$-ideal, and the quotient $A=\mathbb C[S]/N$ is a finite direct sum of full complex matrix algebras with

$$
A\simeq\bigoplus_b M_{d_b}(\mathbb C),\qquad W(X)=\sum_b\mathrm{Tr}(\rho_b X_b),
$$

where each positive definite block weight $\rho_b$ satisfies at least one of the following conditions.

1. $\rho_b=m_b I$ for a positive integer $m_b$.
2. $\rho_b\succeq(k-1)I$, meaning that every eigenvalue is at least $k-1$.

Different blocks can use different conditions. In particular, two copies permit nontracial weights such as $\mathrm{diag}(1,2)$. At every fixed copy number, arbitrarily large nontracial blocks can pass if the total weight is free to grow.

## 2. Necessity

Padding by identity labels fixed by the permutations multiplies $G_j$ by $n^{k-j}$, so all lower $P_j$ hold. Multilinearity extends the tests to labels in $\mathbb C[S]$.

**Two copies force a finite-dimensional quotient.** Put $`\|a\|^2=W(a^*a)`$. Positivity at one copy and Cauchy–Schwarz imply $a\in N$ exactly when $W(ba)=0$ for all $b$. Thus $N$ is a left ideal. Writing $\iota$ for the identity and $s$ for the transposition, the mixed term is

```math
G_2((x_1,x_2,\iota),(y_1,y_2,s))=W(x_2^* y_2 x_1^* y_1).
```

Cauchy–Schwarz applied to $(a,1,\iota)$ and $(1,a,s)$ gives $`\|a^*\|^2\le n\|a\|^2`$. Hence $N$ is $`*`$-closed and two-sided. Every cycle factor descends because $W(N)=0$. On the quotient take any orthonormal $e_1,\ldots,e_r$. For $X=(1,1,\iota)$ and $`Y=\sum_i(e_i,e_i^*,s)`$, the mixed form gives $\langle X,Y\rangle_2=r$. The equal-permutation form is the ordinary product inner product, so $`\|X\|_2^2=n^2`$ and $`\|Y\|_2^2=\sum_i\|e_i^*\|^2\le nr`$. Thus $r^2\le n^3r$. The quotient is finite dimensional. Its faithful left action on itself satisfies $`L_a^\dagger=L_{a^*}`$, giving the matrix decomposition by the finite-dimensional $`C^*`$-algebra structure theorem. Faithfulness of $W$ gives $\rho_b>0$.

**Projection restriction.** For any projection $p$ of weight $t=W(p)$ in $A$, the sign-weighted sum over permutations with all $j$ labels equal to $p$ has square

$$
j!\prod_{\ell=0}^{j-1}(t-\ell)\ge0\qquad (1\le j\le k).
$$

Indeed, a permutation contributes $t$ per cycle. Inserting a new symbol as a singleton contributes $t$, while the other $j-1$ insertions have opposite sign. If $t$ is noninteger and $`t<k-1`$, taking $j=\lfloor t\rfloor+2$ makes the square negative. Hence

```math
t\in\{0,1,\ldots,k-2\}\ \cup\ [k-1,\infty).
```

On one matrix block, the weights of rank-one projections range over the whole closed interval between the smallest and largest eigenvalues of $\rho_b$. The interval can lie in the displayed set only if it is a single integer or its lower endpoint is at least $k-1$. Faithfulness excludes zero.

## 3. Sufficiency

The nontrivial part is to prove positivity of **all** complex mixtures, including those involving noncommuting labels. Diagonalise the $\rho_b$ independently. It suffices to use the individual matrix units as labels, since the kernel extends sesquilinearly to linear combinations of labelled journeys. Use unnormalised matrix units.

**Separate the matrix indices.** Let label $i$ of a journey be $`E^{\ell_i}_{r_i c_i}`$ in block $\ell_i$. Associate to it two lists

$$
U_i=(\ell_i,r_i),\qquad V_t=(\ell_{\sigma^{-1}(t)},c_{\sigma^{-1}(t)}).
$$

The first lists input rows. The second lists columns after transport by $\sigma$. The Gram entry is zero unless $U$ and $V$ coincide for both journeys. Indeed, $`(E_{rc})^*E_{r'c'}=\delta_{rr'}E_{cc'}`$ within one block and products in different blocks vanish. After matching the input rows, each column of the second journey must equal the row of the next factor along its cycle, including closure because the weight matrices are diagonal. This is precisely equality of the two transported lists $V$.

Fix common lists $U,V$. Let $\lambda_t$ be the eigenvalue at the block and column specified by $V_t$. The surviving cycle product is a diagonal matrix unit at the column of its largest position $h$. Consequently the Gram entry is

$$
\prod_{C\text{ cycle of }\tau\sigma^{-1}}\lambda_{\max C}.
$$

Choose one permutation $\sigma_0$ consistent with $U,V$. All permitted permutations are $\sigma=g\sigma_0$, with $g$ independently permuting positions in each output block. Conversely, each such $g$ determines all labels from $U,V$. Thus the Gram matrix at fixed $U,V$ is a tensor product, over algebra blocks, of permutation kernels of the following form, with inherited ordering of positions.

**Weighted permutation lemma.** For a block occupying $d\le k$ positions, let

$$
F_{\sigma,\tau}=\prod_{C\text{ cycle of }\tau\sigma^{-1}}\lambda_{\max C}.
$$

If the $\lambda_i$ are all equal to one positive integer, or all are at least $d-1$, then $F$ is positive semidefinite. The empty kernel factor is $[1]$.

To prove it, let $\mathcal P$ range over all set partitions of the $d$ positions. Write $h_1>\cdots>h_r$ for its block maxima in decreasing order and define

$$
c(\mathcal P)=\prod_{a=1}^{r}(\lambda_{h_a}-a+1).
$$

Then

```math
F_{\sigma,\tau}
=\sum_{\mathcal P} c(\mathcal P)
\,{\bf1}\{\sigma^{-1}(B)=\tau^{-1}(B)\ \text{for every }B\in\mathcal P\}.
```

The indicator selects precisely partitions whose blocks are unions of cycles of $\tau\sigma^{-1}$. Process those cycles in descending order of their maxima. A cycle of maximum $h$ encountered when there are $b$ blocks can join any one of those $b$ blocks with weight one, or open a new block with weight $\lambda_h-b$. The sum of extension weights is $\lambda_h$ regardless of the partial partition. Every permitted partition has one such construction, and its weight is $c(\mathcal P)$. This proves the expansion.

Each indicator is a positive semidefinite matrix because it compares the lists of preimages of all blocks for equality. If all weights are at least $d-1$, every factor of $c(\mathcal P)$ is nonnegative. If the weights are a common integer $m>0$, the coefficient is a falling factorial, vanishing whenever $r>m$. Thus $F$ is positive semidefinite. Both conditions in the theorem suffice, since $d\le k$. Tensor products and direct sums preserve positivity, completing the proof.

**Alternative algebraic verification of the weighted step.** Let $J_i=\sum_{j>i}(ij)$ in the group algebra of the symmetric group, using reverse indexing. Each $J_i$ commutes with the full subgroup acting on later positions by invariance under conjugation. Hence the $J_i$ commute. Expanding $\prod_i(\lambda_i I+J_i)$ assigns each permutation exactly the product of the weights at its cycle maxima. This follows by inserting the smallest remaining position at each stage, either as a singleton or attached to one later position. In the regular representation $J_i$ is self-adjoint of norm at most $d-i$. If $\lambda_i\ge d-1$, every factor is positive semidefinite and the product is as well. Its matrix is $F$, since replacing a permutation by its inverse preserves each cycle’s maximum. For background on the unweighted version see [Lassalle, §8](https://arxiv.org/pdf/0707.2732#page=18).

## 4. Consequences

**First failing copy number.** Suppose $P_2$ holds. Discard the blocks whose weights are positive integer scalars. If there are no others, every test passes. Otherwise let $\alpha$ be the smallest eigenvalue among the remaining blocks. Then the first failing order is

$$
k_{\rm fail}=\lfloor\alpha\rfloor+2.
$$

If $\alpha$ is noninteger, its eigenprojection of rank one supplies the failing signed sum. If $\alpha$ is integer, the chosen block must be nonscalar. Mix its minimum eigenvector with a larger one so that the rank-one projection has weight strictly between $\alpha$ and $\alpha+1$. This also violates the signed test at that order.

**A known full block.** If $A=M_d(\mathbb C)$, $d\ge2$ and $W(1)=n$ is a positive integer, testing $K=\lceil n/d\rceil+1$ copies already forces $\rho=(n/d)I$ and $n/d$ must be an integer. Indeed the alternative $\rho\succeq(K-1)I$ pushes every eigenvalue to or above the average. Equality requires all eigenvalues to coincide at an integer. If $d$ does not divide $n$, no such functional passes $P_K$ on the full block. The bound is sharp because at one fewer copy one may perturb two eigenvalues of $(n/d)I$ by opposite sufficiently small amounts and keep the minimum above $\lceil n/d\rceil-1$. When $K=2$ the lower test is simply positivity at one copy.

**Unknown blocks.** If only $W(1)=n\in\mathbb N_{>0}$ is known, the sharp uniform cutoff is $\lceil n/2\rceil+1$ as proved in the [companion note](cutoff.md). For $n=2$ and $P_2$ the only possible quotient algebras are $\mathbb C$, $\mathbb C\oplus\mathbb C$ and $M_2(\mathbb C)$ with respective block weights $2$, $(1,1)$ and $I_2$. Indeed the weights of nonzero minimal projections are at least one. If there are two, both weights equal one in every choice of basis. A noncommuting pair in the quotient would select the last case. Identifying the order on this algebra with physical signal arrival still needs a separate hypothesis.

## 5. Verification and limits

[check_classification.py](check_classification.py) recomputes the ordered cycle products using matrix units and compares them with the formula above. For two direct sums $\mathbb C\oplus M_2$ it checks all entries in the three-copy matrices, including the zero entries between distinct lists. For the larger four-copy examples it checks all entries within common lists. The indicated floating point minima are over the resulting diagonal blocks.

| Block weights | Copies | Full matrix rows | Entries compared | Minimum eigenvalue |
|---|---:|---:|---:|---:|
| $1$ and $\mathrm{diag}(1,2)$ | 3 | 750 | 562,500 | $-2$ |
| $1$ and $\mathrm{diag}(2,3)$ | 3 | 750 | 562,500 | $\approx0$ |
| $\mathrm{diag}(1,2)$ | 4 | 6,144 | 147,456 | $-6$ |
| $\mathrm{diag}(2,3)$ | 4 | 6,144 | 147,456 | $-6$ |
| $\mathrm{diag}(3,4)$ | 4 | 6,144 | 147,456 | $\approx0$ |
| $2I_2$ | 4 | 6,144 | 147,456 | $\approx0$ |
| $2.5I_2$ | 4 | 6,144 | 147,456 | $-0.9375$ |
| $1$ and $\mathrm{diag}(2.5,3.5)$ | 4 | 15,000 | 196,416 | $-6.5625$ |

A separate check with exact rational arithmetic verifies 2,619 instances of the weighted partition identity for all permutations up to six positions at three choices of weights per size. The largest magnitude of a negative eigenvalue marked approximately zero was below $1.5\times10^{-13}$. These checks exercise the formulas and ordering conventions. The proof applies to arbitrary finite mixture lengths at each fixed copy number.

The scalar cycle-count kernel is studied by [Gnedin, Gorin and Kerov](https://arxiv.org/abs/1108.5044) and [Corfield, Sati and Schreiber](https://arxiv.org/abs/2105.02871). The result here concerns the fixed-order, potentially nontracial case for a specific cycle-start convention. It is conditional mathematics. It gives no empirical confirmation that the physical world has this law, no finite bound on the catalogue of journeys on an arbitrary monoid, and no robustness guarantee for noisy inputs.
