# A finite witness for failure of a copy test

**Scope.** This is a proposed paper proof for the [one-object law](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L100-L110). Use the journey and Gram conventions of the [classification note](classification.md). A label is an element of the original involutive monoid $S$. A journey at order $k$ is a list of $k$ labels and a permutation. The bounds below are sufficient and may be far from optimal.

## Claim

Let $n=W(1)\ge1$ be real, let $k\ge2$, and define

```math
D=\lfloor n^2\rfloor,\qquad
L=2D+3,\qquad
M=\max\{4(D+1)^2+1,\ k!D^k\}.
```

If $P_k$ fails, it fails on a family of at most $M$ journeys using at most $L$ distinct labels altogether, including the identity if used. Equivalently, it suffices to test positive semidefiniteness for every family within **both** limits. Products and adjoints inside the Gram entries can involve further monoid elements. The label bound concerns the chosen journeys only.

For a positive integer $n$, choosing $k=\lceil n/2\rceil+1$ also certifies every higher order by the [copy cutoff](cutoff.md). For $n=2$ this means **two copies, at most 101 journeys and at most 11 distinct input labels per witness**. Once the one-copy quotient has been established and the null ideal checked, its dimension is at most four, leaving a single two-copy basis matrix of at most $`2!\,4^2=32`$ rows. This bounds the size of a witness to a violation. An infinite monoid may still require searching infinitely many choices of labels.

## Proof

Assume all the bounded families pass. Lower-order tests are available by padding with fixed identity positions, which multiplies a $j$-copy Gram matrix by $n^{k-j}>0$. All uses below reserve a label for the identity when needed. Extend $W$ linearly to $\mathbb C[S]$.

**Local rank.** Take any set of at most $D+1$ labels and let $E$ be their complex span together with their adjoints. At most $2(D+1)$ labels span $E$. The local one-copy form $`\langle a,b\rangle=W(a^*b)`$ is positive semidefinite on $E$.

Choose self-adjoint $e_1,\ldots,e_r$ in $E$ orthonormal for the real part of this form. Then $`W(e_i e_j)=\delta_{ij}+\mathrm i\,t_{ij}`$ for a real skew-symmetric matrix $t$. In the two-copy test take

$$
X=(1,1,\mathrm{id}),\qquad
Y=\sum_{i=1}^r(e_i,e_i,\mathrm{swap}).
$$

These are formal linear combinations. Expanding the labels in $E$ and collecting identical journeys uses at most $1+[2(D+1)]^2$ journeys in total and at most $2(D+1)+1$ input labels. Cauchy–Schwarz therefore applies. The crossed term is $\langle X,Y\rangle_2=r$, and $`\|X\|_2^2=n^2`$. The equal-permutation terms give

```math
\|Y\|_2^2=\sum_{i,j}W(e_i e_j)^2
=r-\sum_{i,j}t_{ij}^2\le r .
```

Both slots use the same ordered pair, hence the ordinary square in this formula. It follows that $r^2\le n^2 r$ and $r\le D$. The real rank on the self-adjoint part is thus at most $D$. That part spans $E$ over $\mathbb C$, and every real null vector has zero one-copy norm. Consequently the complex Gram rank on $E$ is also at most $D$. In particular no $D+1$ original labels give a positive definite one-copy matrix.

**Global rank.** Choose a positive definite principal matrix $B$ of largest size $b\le D$ among original one-copy labels. At least one exists because $W(1)>0$. Adjoin any two labels to its index set. Their combined one-copy matrix is positive semidefinite by the bounded tests. The Schur complement of $B$ is positive semidefinite with zero diagonal by maximality, hence zero. Since this holds for every pair, all one-copy entries are the Gram entries obtained by expansion in the same $b$ basis labels. Thus global $P_1$ holds and its rank is $b$.

**Descent.** The one-copy null space $N$ is a left ideal by Cauchy–Schwarz. It is spanned by residuals obtained by subtracting from each label its expansion in the $b$ basis labels. Each residual $a$ uses at most $b+1$ labels. Comparing $(a,1,\mathrm{id})$ with $(1,a,\mathrm{swap})$ uses at most $2(b+1)$ journeys and $b+2$ labels. The mixed term is $`W(aa^*)`$, so Cauchy–Schwarz gives $`\|a^*\|^2\le n\|a\|^2=0`$. Therefore $N$ is closed under the involution and is a two-sided ideal. All cycle products descend to the quotient because $W(N)=0$.

**Final matrix.** Every journey in the quotient expands multilinearly in the $k!b^k$ journeys formed from the $b$ basis labels and all permutations. Their Gram matrix passes by the two size bounds. Hence all finite mixtures pass, which proves $P_k$.

This argument uses exact positivity, including reality of the quadratic form. It supplies neither an experimental error tolerance nor an efficient exhaustive search. It has not been checked in Lean or independently peer reviewed.
