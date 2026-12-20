# How many copies suffice for the One Law?

**Research note.** A proposed strengthening of Daniel John Murray’s [Finite-dimensional traces from positivity on permuted copies](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/for-experts-2026-12-17/traces.tex#L46-L104). The proof below is on paper. It has not been formalised in Lean, externally reviewed or established as new in the literature.

## Statement

Let $S$ be any monoid with an involution satisfying $`(ab)^*=b^*a^*`$ and let $W:S\to\mathbb C$. Use Murray’s condition $P_k$ on $k$ permuted copies, with the largest index as the starting point in each cycle. Fix $W(1)=n$ with $n$ a positive integer. Put

$$m=\lceil n/2\rceil,\qquad K=m+1.$$

**Claim.** $P_K$ is equivalent to $P_j$ for all $j\ge1$, and to $W$ being the ordinary trace of a unital $n$-dimensional $`*`$-representation. No smaller cutoff works uniformly, even for commutative monoids with just two elements.

Murray’s [remark after the proof](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/for-experts-2026-12-17/traces.tex#L102-L104) gives $n+1$ copies in the integer case. His sharpness argument is for noninteger $W(1)$ and is unchanged. Here the improvement uses a projection and its complement. For example, at $n=8$ the sufficient number decreases from nine to five, and four can miss a violation.

The cutoff concerns copies only. $P_K$ still quantifies over all finite complex mixtures of all labelled journeys of that size. A separate [finite witness bound](finite.md) limits the size of a failing family. On an infinite monoid there can still be infinitely many families to test. This is a statement about exact algebraic data, with no noise tolerance implied.

## Test convention

A journey is a tuple $x=(a,\sigma)$, where $a=(a_1,\ldots,a_k)\in S^k$ and $\sigma$ is a permutation of $k$ positions. For $y=(b,\tau)$, set $`u_i=a_{\sigma^{-1}(i)}^*b_{\sigma^{-1}(i)}`$ and $\pi=\tau\sigma^{-1}$. Each cycle of $\pi$ is read starting at its largest element $t$ and following $\pi$ until it returns. Define

$$G_k(x,y)=\prod_{\text{cycles of }\pi} W(u_t u_{\pi(t)}\cdots).$$

$P_k$ says that every finite matrix of these values is positive semidefinite. This matches [the formal law](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L100-L110). Each input label occurs once, so multilinear extension gives the same positivity with labels in the complex monoid algebra $\mathbb C[S]$ and with $W$ extended linearly. Padding with $K-j$ fixed identity positions multiplies $G_j$ by $n^{K-j}$. Consequently $P_K$ implies all $P_j$ for $1\le j\le K$.

## Lemma 1. Two copies already force a finite algebra

Only $P_1,P_2$ and $`0<W(1)=n<\infty`$ are needed here. This lemma allows noninteger $n$ and does not assume cyclicity.

By $P_1$, $`\langle a,b\rangle=W(a^*b)`$ is a positive semidefinite form. Write $`\|a\|^2=W(a^*a)`$. Cauchy–Schwarz implies that the null space $N$ consists exactly of $a$ with $W(ba)=0$ for all $b$. It is a left ideal.

Let $\iota$ denote the identity permutation and $s$ the swap. For the two-copy form,

```math
G_2((x_1,x_2,\iota),(y_1,y_2,s))=W(x_2^*y_2 x_1^*y_1).
```

When the permutations agree, the form is $\langle x_1,y_1\rangle\langle x_2,y_2\rangle$. Apply Cauchy–Schwarz to $(a,1,\iota)$ and $(1,a,s)$. This gives

```math
\|a^*\|^2=W(aa^*)\le n\|a\|^2.
```

Thus $N$ is closed under $`*`$ and is a two-sided ideal. Since $W(N)=0$, every tested form descends to $A=\mathbb C[S]/N$: changing one label by an element of $N$ changes only a cycle factor containing an element of $N$. On $A$ the inner product is positive definite.

Take any finite orthonormal family $e_1,\ldots,e_r$ in $A$. In the two-copy space put

```math
X=(1,1,\iota),\qquad Y=\sum_{i=1}^{r}(e_i,e_i^*,s).
```

The order in the mixed term matters. The cycle starts at label 2, so

```math
\langle X,Y\rangle_2=\sum_i W(e_i^*e_i)=r,\qquad
\|X\|_2^2=n^2,\qquad
\|Y\|_2^2=\sum_i\|e_i^*\|^2\le nr .
```

The last equality uses $\langle e_i,e_j\rangle=\delta_{ij}$ in the first position. Hence $r^2\le n^3r$ and $A$ is finite dimensional. No completion or trace identity is needed.

Left multiplication sends $A$ injectively into the operators on this finite-dimensional inner product space, since $L_a1=a$ and $`L_a^\dagger=L_{a^*}`$. By the finite-dimensional structure theorem for complex $`C^*`$-algebras,

$$
A\simeq\bigoplus_b M_{d_b}(\mathbb C),\qquad
W(a)=\sum_b\mathrm{Tr}(\rho_b a_b),\quad \rho_b>0.
$$

Faithfulness gives positive definite $\rho_b$. They need not be scalar yet. For every nonzero projection $p$ the difference $(p,p,\iota)-(p,p,s)$ has squared norm $2W(p)(W(p)-1)\ge0$. Thus $W(p)\ge1$. Summing over a decomposition of the identity into minimal projections gives $\sum_b d_b\le n$ and the sharper $\dim_{\mathbb C}A\le n^2$.

## Lemma 2. Complementary projections lower the cutoff

For a projection $p\in A$ and $1\le j\le K$, take the signed sum of all journeys with every label $p$ and coefficients $`\mathrm{sgn}\,\sigma`$. With $t=W(p)$ its square under $P_j$ is

```math
j!\,t^{\underline j}=j!\prod_{\ell=0}^{j-1}(t-\ell)\ge0.
```

This is the usual permutation identity obtained by inserting the last symbol, either as a singleton or in one of $j-1$ other positions. The same inequalities hold for the complementary projection $1-p$, whose weight is $n-t$. Both weights are nonnegative.

Set $u=\min(t,n-t)\le n/2\le m$. If $u$ is noninteger, then $`u<m`$ and $j=\lfloor u\rfloor+2\le m+1=K$. Exactly the last factor of $u^{\underline j}$ is negative. This contradicts the test on the smaller projection. So $u$ and therefore both weights are integers.

In each block, $`v^*\rho_b v`$ is integer valued on the connected unit sphere, since it equals the weight of the rank-one projection $`vv^*`$. It is continuous and hence constant, so $\rho_b=m_b I$ for a positive integer $m_b$. The direct sum with $m_b$ copies of block $b$ has dimension $\sum_b m_bd_b=n$ and trace $W$ on the image of $S$. This proves sufficiency. Conversely such a trace gives all $P_j$ by the tensor-permutation representation in [Murray’s proof](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/for-experts-2026-12-17/traces.tex#L73-L77).

## Sharpness for both parities

Take the two-element monoid $`S=\{1,p\}`$ with $`p^*=p^2=p`$. Its monoid algebra has orthogonal idempotents $p,q=1-p$. Define

$$
W(1)=n,\qquad W(p)=\alpha=m-\tfrac12,\qquad W(q)=\beta=n-m+\tfrac12.
$$

For $n=2r$, the two weights are $r-\tfrac12,r+\tfrac12$. For $n=2r+1$, they are both $r+\tfrac12$. In every case $\alpha,\beta\ge m-1$. At $j=m+1$ the signed vector with all labels $p$ has strictly negative square.

To prove that **all** mixtures pass for each $j\le m$, expand labels in the basis $p,q$. A row is determined by its input colour word and its permutation. If two input words differ at any position, their Gram entry vanishes by $pq=0$. If the input words agree, a cycle contributes zero unless the colour transported by both permutations agrees at each output position. Thus the matrix splits by common input and output colour words. Fix such words with $r$ letters of colour $p$. Choose a reference permutation carrying the input to the output. Every allowable permutation differs from it on the output side by a permutation preserving the two colour sets. The resulting block is

```math
K_r(\alpha)\otimes K_{j-r}(\beta),\qquad
K_d(t)_{\sigma,\tau}=t^{\#\mathrm{cycles}(\tau\sigma^{-1})}.
```

Here $K_0=[1]$. To see positivity for $t\ge d-1$, expand

```math
K_d(t)_{\sigma,\tau}=
\sum_{\mathcal P} t^{\underline{|\mathcal P|}}
\,{\bf1}\{\sigma(B)=\tau(B)\text{ for every }B\in\mathcal P\},
```

where $\mathcal P$ ranges over partitions of the $d$ positions. A contributing partition groups entire cycles of $\sigma^{-1}\tau$, which has the same cycle count as $\tau\sigma^{-1}$. For integer $t$ this counts colourings constant on cycles by their partition into nonempty colour classes. Polynomial identity extends it to real $t$. Each indicator matrix compares lists of block images for equality, hence is a Gram matrix. Its coefficient is nonnegative for $t\ge d-1$. Both factors in every block are positive semidefinite, proving the lower bound.

## What can be tested with two copies alone

The bound $W(p)\ge1$ in Lemma 1 is also sufficient for $P_2$ on the finite quotient when it holds for every nonzero projection. Diagonalise each $\rho_b$ with eigenvalues $\lambda_i$. The matrix units divided by $\sqrt{\lambda_i}$ for column $i$ are orthonormal under $P_1$. Their tensor pairs give an orthonormal basis on each permutation side of $G_2$. Distinct algebra blocks give zero in the mixed term unless all four matrix units come from a single block. Within one block, the mixed term matches the pair $(E_{ab},E_{cd})$ only to $(E_{ad},E_{cb})$ and has normalized coefficient $1/\lambda_b$. This is a weighted permutation, with operator norm at most one exactly when all eigenvalues are at least one. The full Gram matrix with identity diagonal blocks is then positive semidefinite. In particular $W(X)=\mathrm{Tr}(\mathrm{diag}(1,2)X)$ passes $P_2$ despite being nontracial. The rank-one projection onto $(1,1)/\sqrt 2$ has weight $3/2$ and fails $P_3$.

## Checks and context

The accompanying independent Python script constructs all Gram entries directly from labelled products and cycle order. It evaluates every lower-copy Gram matrix for the two-element examples with $1\le n\le8$, and the first failing sign vector by exact rational arithmetic. For $n=8$ the smallest eigenvalue at four copies in the original monoid basis is approximately $1.8434059$, and the five-copy signed square is $-1575/4$. It also tests the matrix-unit basis of $M_2(\mathbb C)$ through three copies. For the nontracial weights $(1,2)$ the three minimum eigenvalues are $1,0,-2$. Floating point checks guard against mistakes and do not replace the proof.

The cycle kernel alone and its positivity range are known. See [Gnedin, Gorin and Kerov](https://arxiv.org/abs/1108.5044) and [Corfield, Sati and Schreiber](https://arxiv.org/abs/2105.02871). The suggested additional step is a finite-dimensional quotient from two copies without assuming trace symmetry, followed by the complementary-projection cutoff on arbitrary involutive monoids with known integer identity value. The result does not decide whether physical records obey this positivity condition.
