[Reading edition](../README.md) · [R305 overview](../R305.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R305/Memory.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R305/index.html)

# A coherent memory between two readings

Daniel John Murray · R305 · 27 December 2026 UTC · [Guide](README.md) · [Posterior theorem](Shape.md) · [One packet at a time](Stream.md)

The reader processes an early system of dimension $a$, sends a quantum memory of dimension $r\le a$ and an unrestricted classical record forward, then measures both with a late system of dimension $d$. What is the best information about a uniform label drawn from a publicly known random orthonormal basis?

## 1 · Result

Let $K=ad$, $L=\log K$, and $\alpha=r/a$. Choose the complex encoding basis once from Haar measure on $U(K)$. No prior side information about the label, shared entanglement between the readers or feedback from the late system is supplied. Finite instruments can have arbitrarily many outcomes and depend on the entire basis. The two readings can be internally unrestricted.

If $d/(L^{3/2}\sqrt{\log L})\to\infty$, then with probability tending to one the **optimal** total information in nats and the **optimal** probability of a correct guess are respectively

$$
 I_{\rm best}=C_K(\alpha)+o(1),\qquad P_{\rm best}=\alpha+o(1)
$$

where $C_K(\alpha)=\alpha\log K-h(\alpha)+(1-\alpha)(1-\gamma)$ and $h$ is binary entropy with natural logs. The approximations are additive. The argument is uniform over the memory dimension and polynomially many predefined choices of the split. It includes a balanced split with memory proportional to the entire early system. [Stream](Stream.md) improves the required late size for small memory fractions.

## 2 · What all outcomes must share

Let $U$ encode the labels. Record the individual Kraus index of the early operation, preserving downstream choices. For a branch with map $A:\mathbb C^a\to\mathbb C^r$ refine the late measurement to rank one. The fine effects on the original system are $b_i|v_i\rangle\langle v_i|$ with unit $v_i$, and sum on this branch to $A^\dagger A\otimes I_d$. For uniform labels the prior state is $I_K/K$. The conditional leaf probabilities within the branch are $`p_i=b_i/(d\mathrm{Tr}\,A^\dagger A)`$, omitting zero branches. Therefore

```math
 \sum_i p_i v_i v_i^\dagger=\sigma\otimes I_d/d,\qquad
 \sigma=A^\dagger A/\mathrm{Tr}\,A^\dagger A.
```

The posterior at a fine leaf has entries $`|(U^\dagger v_i)_x|^2`$. Its information relative to the original uniform prior is $F(U^\dagger v_i)$ from [Shape](Shape.md). Total mutual information is their weighted mean, **including** the early notes. The correct-guess score uses $M$ from the same paper. Coarsening cannot improve either optimum.

A single ray chosen after seeing $U$ can give a loose bound. The covariance identity limits how often such rays can occur.

## 3 · A fixed spectrum, then a revealed frame

Let $g$ be a score on unit vectors, with absolute value and Lipschitz constant at most $D_0$. For $F$ take $D_0=O(L)$ and for $M$ a constant. Write $\lambda_1\ge\cdots\ge\lambda_a\ge0$ for the eigenvalues of $\sigma$, and $V$ for an ordered orthonormal eigenbasis. Set $W=U^\dagger(V\otimes I_d)$. Define

$$
 f_\lambda(W)=\sup\sum_i p_i g(Wv_i)
$$

over ensembles with second moment $\Lambda=\mathrm{diag}(\lambda)\otimes I_d/d$. This gives an upper bound for any branch with this spectrum and orientation. The compact convex hull of $(vv^\dagger,g(Wv))$ suffices, with at most $K^2+2$ terms by finite convex reduction. The Lipschitz estimate below ensures continuity.

For a **fixed** frame and spectrum of rank at most $r$, its expectation over $U$ is at most the expected maximum score on a uniform $rd$-dimensional subspace, extending the support if necessary. For $F$ and $M$ apply [Shape](Shape.md). The reader, however, can choose the frame and spectrum after seeing $U$.

Let $G_j$ be the conditional mean of $f_\lambda$ over Haar completions of the first $jd$ columns of $W$. Thus $G_0$ is the fixed-spectrum mean and $G_a=f_\lambda(W)$. Only the first $j$ vectors of $V$ and $U$ are needed to determine $G_j$ for a given spectrum. Expose one early eigenvector, then double the number up to the largest power of two at most $a/2$, and finally expose all $a$. For $a=1$ take one step. Consecutive counts $`k<j`$ have $k\le a/2$ and $j\le4(k+1)$.

For fixed first $kd$ columns, write the remaining choice as a unitary in dimension $(a-k)d\ge K/2$. If $W,W'$ agree on those first columns, Cauchy–Schwarz and the covariance constraint give

```math
 \begin{aligned}
 |f_\lambda(W)-f_\lambda(W')|
 &\le D_0\sqrt{\mathrm{Tr}[(W-W')\Lambda(W-W')^\dagger]}\\
 &\le D_0\sqrt{\lambda_{k+1}/d}\,\|W-W'\|_{\rm HS}.
 \end{aligned}
```

This holds for the supremum because each feasible ensemble obeys the same bound. Averaging over a **common** right rotation on the still hidden columns after $j$ preserves this Lipschitz constant for $G_j$. Its conditional mean is $G_k$ by Haar invariance. [Meckes and Meckes, Corollary 17](https://arxiv.org/pdf/1210.2681#page=13) now bounds the chance of a deviation larger than

$$
 t_{kj}=C D_0\sqrt{\lambda_{k+1}\frac{aj\log L+L}{K d}}
$$

by $2\exp[-c C^2(aj\log L+L)]$, for an absolute $c>0$. A zero eigenvalue makes this increment identically zero. These exposures are an analysis of the Haar draw. No physical measurement of the unknown label is involved.

## 4 · Simultaneous adaptive choices

Use internal nets of radius $\eta=L^{-4}$ for the ordered first $j$ eigenvectors in operator norm and the sorted square-root spectrum in Euclidean norm. Their combined log size is $O(aj\log L)$ by volume in the real normed spaces of dimensions $2aj$ and $a$. The sphere of square-root spectra includes zeros. Fix a sufficiently large constant $C$ and take a union bound over these nets and the stages. The extra $L$ in the tolerance pays for any fixed polynomial number of splits when $C$ is chosen accordingly.

Two continuity facts extend the net estimate.

* If frames $A,B$ are within $\eta$ in operator norm, the map $BA^\dagger+(I-BB^\dagger)(I-AA^\dagger)$ is within $3\eta$ of identity, maps $A$ to $B$, and maps the orthogonal complement into the corresponding complement. Its unitary polar factor still maps $A$ to $B$ and is within $6\eta$ of identity, since each singular value differs from one by at most $3\eta$. This couples full completions and also the earlier conditional means, with score change $O(D_0\eta)$ by the unit-vector Lipschitz bound.
* To compare spectra, use unnormalized vectors $u_i=\sqrt{p_i}v_i$. Rescale each occupied coordinate block $h$ by $`\sqrt{\lambda'_h/\lambda_h}`$, and fill any newly occupied blocks with extra eigenvectors at their required scales. Pair new vectors with zeros. The sum of squared vector changes is exactly $`\|\sqrt\lambda-\sqrt{\lambda'}\|_2^2`$. For the homogeneous extension $`\|u\|^2g(u/\|u\|)`$, defined as zero at the origin, the change is at most $`3D_0(\|u\|+\|u'\|)\|u-u'\|`$, by separating the norm change and normalizing with the larger length. Sum by Cauchy–Schwarz and reverse the comparison to get $O(D_0\eta)$ for the supremum and hence each conditional mean.

For every orientation use one common approximating spectrum in all increments. The frame nets may vary between increments. There are $O(L)$ increments. Their tolerances sum to

```math
 O\!\left(D_0\frac{\sqrt{L\log L}}{d}
   +D_0\frac{L}{\sqrt{Kd}}\right).
```

Indeed $\sum_{k\to j}j\lambda_{k+1}=O(1)$, by charging the first step to $\lambda_1$ and subsequent steps to the preceding disjoint dyadic blocks, where all eigenvalues are at least $\lambda_{k+1}$ and the block sizes are at least $j/8$. The sum of the $\lambda_{k+1}$ themselves is at most one. Apply Cauchy–Schwarz to the two square-root sums and use $K=ad$. Adding $O(D_0 L\eta)$ from the nets, we have proved the following simultaneous inequality for every early branch,

```math
 f_\lambda(W)\le G_0+
 O\!\left(D_0\left[\frac{\sqrt{L\log L}}{d}
 +\frac L{\sqrt{Kd}}+L^{-3}\right]\right).
```

Under the stated size condition this is $G_0+o(1)$ even for the full entropy score. Average over the branches. There is no need to count the number of possible transcripts.

## 5 · A matching strategy

Use the $a$ cyclic intervals of $r$ coordinate positions on the early side, with projections $P_j$. The effects $P_j/r$ sum to identity since each position belongs to exactly $r$ intervals. On outcome $j$ send the compressed $r$-dimensional component coherently and send $j$ classically. On that subspace times the late system, measure the projections of the original encoding basis vectors as rank-one effects. They sum to identity there. This is the [pretty good measurement](Read.md).

For each $j$ the corresponding rank-$`rd`$ projection in message coordinates is $U^\dagger(P_j\otimes I_d)U$. The posterior at outcome $i$ of the final measurement is the squared normalized $`i`$th column of this projection. Simultaneously for all cyclic choices and labels the column conclusions of [Shape](Shape.md) give the claimed information and indexed success. Average them with their actual outcome probabilities. This requires only polynomially many fixed projections, even if all memory dimensions are compared. It proves attainability for both objectives at once to additive vanishing error.

The argument does not assert exact finite optimality. Nor does it apply with an arbitrary small late system. If $d=1$ the early reader can see the entire message directly and send the answer in its classical notes.
