# A purity test for hidden disagreement

**Bounded Observer R532 · Exact result for review**  
[Record experiment](Hidden.md) · [Numerical controls](swap.py)

Fix a written word $u$. Suppose every check passes, including all pair checks, and the active index is uniform conditional on $u$ with the correct sign. How much can the readers' common answer word $X$ disagree with the input if the verifier's state is nearly pure?

Let $p=\Pr(X\ne u\mid u)$, let $\rho$ be the retained verifier's density matrix conditional on $u$ before comparison, and let $`I=1-\mathrm{Tr}\,\rho^2`$. There is **no upper bound on the finite verifier dimension** in this result. For $n\ge2$,

```math
\boxed{\quad
\lambda_{\max}(\rho)\le1-\frac pn,\qquad
I\ge\frac{2p}{n}\left(1-\frac pn\right)
\ \ge\ \frac{2(n-1)}{n^2}\,p .
\quad}
```

The eigenvalue bound is sharp at every $p$. The last inequality gives the best possible constant multiplying $p$ alone, already at dimension $n+2$. Both endpoints of the quadratic purity bound are attained. We make no claim of interior sharpness of that purity bound for $n>2$. At $n=1$ a wrong word cannot pass.

The error here is that of the specific common ratio word. A different decoder might recover the input more often.

## 1. What the proof needs

[Hidden.md, section 2](Hidden.md) derives a locally readable $X$ from the three-reader experiment using the anchor, every pair comparison and the active comparisons, without a dimension cap. The only properties needed below are the resulting ensemble decomposition and the exact per-word calibration.

Write $F_i=E_{i,0}+E_{i,1}$ for the active index effects, so $\sum_i F_i=\mathbf 1$ and $`\mathrm{Tr}\, F_i\rho=1/n`$ for every $i$. When $x\ne u$, its conditional verifier state gives zero probability to each index where $x_i\ne u_i$. Assign such a label to one of those indices, for example the first. Group the corresponding subnormalised states into $\rho_i$ and put all correct labels into $\rho_0$. Then

```math
\rho=\sum_{i=0}^{n}\rho_i,\qquad
\rho_i\ge0,\qquad \sum_{i=1}^n\mathrm{Tr}\,\rho_i=p,
\qquad \mathrm{Tr}(F_i\rho_i)=0\quad(i>0).
```

The components may have arbitrary rank and need not be orthogonal. The argument applies to any ensemble and measurement obeying these equations.

## 2. The spectral bound

Let $A$ be the block row $(\sqrt{\rho_0},\ldots,\sqrt{\rho_n})$ from a direct sum of verifier spaces to the verifier. Let $P_i$ project onto block $i$, $P=\sum_{i=1}^n P_i$, and $Q_i=\mathbf 1-P_i$. Then $AA^\dagger=\rho$ and $\mathrm{Tr}(APA^\dagger)=p$. Take a unit top eigenvector $z$ of $A^\dagger A$, with eigenvalue $\lambda=\lambda_{\max}(\rho)$. Write $`q_i=\|P_i z\|^2`$ and $`q=\|Pz\|^2=\sum_{i>0}q_i`$.

For $B_i=\sqrt{F_i}A$ the squared Hilbert–Schmidt norm is $1/n$ and $B_i P_i=0$, since its squared norm on that block is $\mathrm{Tr}(F_i\rho_i)=0$. Put

$$
T=zz^\dagger+\frac1n P .
$$

Using $B_i=B_i Q_i$ and completeness gives

```math
\lambda+\frac pn
=\sum_{i=1}^n\mathrm{Tr}(B_i T B_i^\dagger)
\le\frac1n\sum_{i=1}^n\|Q_i T Q_i\|_{\rm op}.
```

On the good block and the remaining bad blocks, the two components of $Q_i z$ have squared lengths $1-q$ and $q-q_i$. In their normalised directions the compression has matrix

```math
\begin{pmatrix}
1-q & \sqrt{(1-q)(q-q_i)}\\
\sqrt{(1-q)(q-q_i)} & q-q_i+1/n
\end{pmatrix}.
```

If a component vanishes choose any unit direction in its block space. Those spaces are nonempty for $n\ge2$. All other eigenvalues belong to $`\{0,1/n\}`$, so the larger root controls the norm. The determinant $(1-q)/n$ is independent of $i$. The trace is $s_i=1-q_i+1/n$. Therefore the norm equals

$$
f(s_i)=\frac{s_i+\sqrt{s_i^2-4(1-q)/n}}2 .
$$

For $c\ge0$, the function $\sqrt{s^2-c}$ is concave on $s\ge\sqrt c$ by its second derivative $-c/(s^2-c)^{3/2}$ on the interior and continuity at the endpoint. Thus Jensen's inequality gives

$$
\lambda+\frac pn\le f\left(1+\frac{1-q}{n}\right)=1.
$$

The two roots at the average trace are $1$ and $(1-q)/n$. This proves the spectral bound.

## 3. Purity and what a swap measures

Set $a=p/n\le1/2$. If $\lambda\le1/2$ then $`\mathrm{Tr}\,\rho^2\le\lambda\le1/2`$. Otherwise the remaining eigenvalues have sum $1-\lambda$, so

```math
\mathrm{Tr}\,\rho^2
\le\lambda^2+(1-\lambda)^2
\le(1-a)^2+a^2 .
```

The same last bound holds in the first case. Subtract from one and use $p\le1$ for the linear consequence.

For a fixed word and $I\le1/2$ one may invert the quadratic bound to get

```math
p\le\min\left\{1,\frac n2\left(1-\sqrt{1-2I}\right)\right\}.
```

The linear estimate averages directly over words, giving $`\mathbb E p\le n^2\,\mathbb E I/[2(n-1)]`$. The stronger per-word inversion cannot simply be applied to an average impurity.

Two independent verifier preparations at the **same** word give swap expectation $`\mathrm{Tr}[S(\rho\otimes\rho)]=\mathrm{Tr}\,\rho^2`$ by expanding $S|j,k\rangle=|k,j\rangle$ in an orthonormal basis. Thus the probability of the antisymmetric outcome is $I/2$. A reader can guess using $X$ with average error at most $n^2/(n-1)$ times this outcome rate, capped at one. For sixteen bits the sharp linear coefficient in $`I\ge c\,p`$ is $30/256$. A same-word antisymmetric rate of one in a thousand gives average error at most $`256/15\,000`$, about $`1.71\%`$.

This requires independent replicas conditional on the word, the same preparation law as the comparison trials, and a trusted swap of the *entire* retained verifier. Correlated copies can give a misleading score. For example a uniform mixture of $|j,j\rangle$ over an orthonormal basis always gives symmetric outcome even though each marginal is maximally mixed. Swapping independent words instead measures the purity of their pooled state. These are population bounds and assume exact original performance.

## 4. Attainment and a bracket between the endpoints

**Sharp linear coefficient.** For every input $u$, choose one of two disjoint blocks, the first $n-1$ bits with probability $(n-1)/n$ or the last bit with probability $1/n$. Store the selected block in its own orthogonal quantum sector using the star construction of [Hidden.md, section 3](Hidden.md) on that block. The required dimensions are $n$ and $2$. The fixed measurement reads the sector and returns a uniform index of its block with correct sign. Each index has total probability $1/n$.

Give each reader the same classical word $x$ agreeing with $u$ on that block and flipping all bits on the other block. The readers return plus at zero and their stored sign at each active setting. All trials pass and $p=1$. The two conditional sector states are pure and orthogonal, giving $I=2(n-1)/n^2$. No larger universal linear coefficient works. Using only the ordinary full-word star with the true reader word gives $p=I=0$.

**Sharp spectral bound at each $p$.** Use the $2n$ coordinate measurement in basis $|i,b\rangle$. At word $u$ write $|i\rangle$ for $|i,u_i\rangle$ within this paragraph. With probability $1-p$ store the uniform superposition $a=n^{-1/2}\sum_i |i\rangle$ and give readers $u$. With probability $p/n$ for each $k$ store $a_k=(n-1)^{-1/2}\sum_{i\ne k}|i\rangle$ and give readers the word obtained by flipping precisely bit $k$. The measurement remains uniform on indices, since each index occurs in $n-1$ of the latter states. Again all comparisons pass.

The marginal on the occupied $n$ coordinates has diagonal $1/n$ and off-diagonal $(1-p)/n+p(n-2)/[n(n-1)]$. Its eigenvalues there are $1-p/n$ on the uniform vector and $p/[n(n-1)]$ on its orthogonal complement. Together the two bounds give the following bracket for the infimum impurity at fixed $p$ with arbitrary finite dimension.

$$
\frac{2p}{n}-\frac{2p^2}{n^2}
\ \le\ I_{\min}(p)\
\le\ \frac{2p}{n}-\frac{p^2}{n(n-1)} .
$$

For $n=2$ the bounds agree throughout. For larger $n$ the disjoint construction gives the exact endpoint at $p=1$. The conclusions concern agreement with the written word under the stated comparison rules. A small impurity alone cannot attest to an external history.
