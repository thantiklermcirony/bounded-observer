# What counts when a loop crosses a cut?

[Correction to the area rule](../inside-2026-12-20/CORRECTION.md) · [Exact calculation](AreaRuns.py) · [Results](AreaRuns.txt)

A single loop of six-valued links can share exactly $\log_2 9$ bits across a cut. Two loops following the same path on one side can share more than four bits even though that path's product takes only six values. Every amplitude in these examples is strictly positive. This refines the example in §4 of the correction by asking which records actually determine a crossing amplitude.

## 1. A bound valid for any starting point

Use a finite pure state on orthonormal link configurations with a cut into $R,C$. Write the full coefficient matrix up to normalization as

$$
 M(r,c)=A(r)B(c)\prod_{\ell} f_\ell(w_\ell(r,c)).
$$

Each $w_\ell$ is an ordered product around a crossing loop, starting at a specified position called its base. Link values compose associatively. Factors may be complex. Put all one-sided factors in $A,B$. The equation must include **all zeros**. For instance, imposing equality of two binary records across the cut changes the all-ones matrix of rank one to the identity of rank two. Such a restriction must be included in the count. The theorem concerns amplitudes, including support and phases.

A run is a maximal stretch of the cyclic loop lying on one side. A loop crossing $2m_\ell$ times has $m_\ell$ runs on each side. Writing the product from its base can split one run into the first and last pieces of the written word.

**[P] For each loop choose a side whose runs remain intact.** If the base splits $R$, choose $C$, and conversely. At a crossing either side works. Collect the ordered run products on the chosen side for every loop. Write $x(r)$ for the resulting tuple of $R$ records and $y(c)$ for the $C$ records. Let $d_R,d_C$ count their respective joint ranges, counting an empty tuple once. Then

```math
 S(R)\le\log_2\mathrm{rank}\, M
 \le\log_2 d_R+\log_2 d_C
 \le\sum_\ell m_\ell\log_2 |G|
```

where the last bound assumes products in a finite group $G$. In general use the actual ranges of the products.

**Proof.** The chosen runs enter their loop products intact. Replace each by its product without moving any factor. Grouping the loops by chosen side gives

```math
 M(r,c)=A(r)B(c)\,U(x(r),c)\,V(r,y(c)).
```

The matrix for $U$ has at most $d_R$ distinct rows and the matrix for $V$ at most $d_C$ distinct columns. The rank of their entrywise product is at most the product of the ranks. Expand both into sums of rank-one matrices and multiply term by term. Row and column scaling cannot increase rank. Normalizing $MM^\dagger$ gives the reduced state, whose entropy is bounded by the logarithm of its rank. Counting each chosen run occurrence gives the last inequality.

**When can a repeated path be counted once?** Identical records on the same chosen side need only appear once in its tuple. To use only $R$ records as in §4 of the correction, one may keep both parts of every split $R$ run. Alternatively, one can specify bases at crossings from the outset, or shift bases when the factors are invariant under cyclic shifts. For a group, invariance under all conjugations suffices. Invariance under just the allowed private turns may leave the base observable. A vertex touching both sides elsewhere need not be a crossing of this loop.

## 2. Three finite tests

Use $G=S_3$, with products acting rightmost first. Brackets denote indicators. A superscript $\times n$ indicates multiplicity $n$. The probabilities below are the nonzero eigenvalues of $MM^\dagger/\mathrm{Tr}(MM^\dagger)$, including multiplicities.

### One loop crosses four times

Take $a,b$ on $R$ and $c,d$ on $C$, alternating around the loop. Set

$$
 M_{ab,cd}=1+6[d b c a=1].
$$

The spectrum is $(16,4,1^{\times16})/36$. Its entropy is $\log_2 36-(16\cdot4+4\cdot2)/36=\log_2 9$. This exceeds the single-loop estimate $\log_2 6$ and lies below the two-run bound $2\log_2 6$.

The violation persists arbitrarily close to closure of this weighted loop. Replace $6$ in the amplitude by $L>0$. Each row and column has six closing entries, so the constant singular vectors have singular value $36+6L$. On their orthogonal complements the matrix scales by $L/6$ from the tested case. The normalized spectrum becomes

$$
 \frac{((L+6)^2,L^2,(L^2/4)^{\times16})}{(L+6)^2+5L^2}.
$$

As $L$ increases without bound the closure probability $(1+L)^2/((1+L)^2+5)$ tends to one and the entropy tends to $\log_2 6+4/3$ bits. If connected sides are required, add one link of uniform independent amplitude on each side to join its pieces. This tensors the matrix with a rank-one factor. Additional cycles created by those links are unconstrained.

### Two loops share one path

Take a common two-link $R$ path of product $qp$, with separate return products $u,v$ in $C$. These four variables range freely over $G$. A return path of two free links instead of one just repeats each column equally often. Let $t=(01)$, take private turns $`K=\{1,t\}`$ and start both loops between $p$ and $q$. Put

$$
 M_{pq,uv}=(1+12[p u q=1])(1+12[p v q=t]).
$$

Each factor is invariant under conjugation by $K$. A row is indexed by the pair

$$
 x=(qp)^{-1},\qquad y=p^{-1}tq^{-1},\qquad yx^{-1}=p^{-1}tp.
$$

For each of the six $x$, the last expression ranges over three transpositions. All 18 pairs occur twice. The rows for distinct pairs are independent since they are rows of the tensor square of the invertible matrix $\mathbf1\mathbf1^\top+12 I_6$. Thus the rank is 18.

This is sharp for this path and turn symmetry. The action $(p,q)\mapsto(kp,qk^{-1})$ preserves every row of the crossing factors and has free orbits of size two. One-sided weights can only scale rows and columns. There are at most $36/2=18$ independent rows.

The spectrum is $(32^{\times8},52^{\times8},72,97)/841$, giving $4.084798$ bits. The single record $qp$ would allow rank six. The theorem uses the intact $C$ records $u,v$ and allows rank 36. Moving the bases to the crossing replaces the words by $u q p,v q p$ and gives rank six. This changes the law. For comparison, dropping turn symmetry and assigning the two factors values $(1,2,3,4,5,6)$ and $(2,3,5,7,11,13)$ in lexicographic permutation order gives rank 28 with the original bases.

### A path has more values than its links

Now $a,b$ form a single run on $R$, and $c,d$ one on $C$. Restrict each link to the same alphabet and set $M_{ab,cd}=1+L[d c b a=1]$.

| Alphabet | $L$ | Products per run | Spectrum | Bits |
|---|---:|---:|---|---:|
| $(01),(12)$ | 3 | 3 | $(81,16,9)/106$ | 1.010400 |
| $G\setminus K$ | 6 | 6 | $(81,16,36,9,9,9)/160$ | 2.014221 |

Each entropy exceeds the log of the link alphabet size. Both satisfy the product bound. These examples assume only the stated alphabets. The two swaps need not be preserved by independent private turns.

## 3. Verification and scope

[AreaRuns.py](AreaRuns.py) uses rational elimination. For each proposed spectrum $w_i/T$ with $T=\sum_i w_i$ it checks the rank and the nullity of $TMM^\dagger-w_i\mathrm{Tr}(MM^\dagger)I$ for every distinct weight. It certifies $S>\log_2 n$ by the integer comparison $T^T>n^T\prod_i w_i^{w_i}$. Only the decimal entropy displays use floating point.

The result bounds information in the specified link model. Converting it to a geometric area law would require a separate bound on the number and sizes of these records per physical area.
