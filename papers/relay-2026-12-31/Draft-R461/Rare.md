# A sharp bound for what a small observer misses

**Daniel John Murray · The Bounded Observer · R461 · Written theorem for review**

[Measurement algebra](Main.md) · [Matching counterexample](Marked.md) · [Calculation](cost.py) · [Transcript](cost.txt)

## 1. Two different guarantees

Use the [finite track premises](Main.md). Here assume only a **signed cutoff** $`1\le d<N`$. The alternating projection on $d+1$ tracks has zero weight after every product history on those tracks. This includes all relabellings. It suffices to check the squared weights separately on a spanning family of products. Section 4 of the main argument then shows this projection vanishes in the cyclic representation, even in larger comparisons. We do not impose a lower bound on randomized comparisons here.

For a fixed $k\le N$ measure discrepancy by the supremum of absolute probability differences of unconditional effects on those tracks. This is half the state-functional norm and equals the largest total variation distance over permitted measurements. Postselection on a rare outcome can amplify error and is not covered. Put
$$
 L_{N,d}(k)=1-\frac{\binom{N-d+1}{k}}{\binom Nk}
$$
with a zero numerator for $k>N-d+1$.

**Theorem A.** There is one mixture of permutation-invariant **correlated** $N$-carrier models of size at most $d$ that simultaneously approximates the original table on every $k$ with error at most $L_{N,d}(k)$. For every $N>d\ge2$ a box on just two labelled contractions attains this error at every $k$, even if the smaller models may choose different matrices. For $d=1$ the error is zero.

**Theorem B.** For mixtures of **identical independent** copies within each component, the exact worst-case error is still $L_{N,d}(k)$ for $k=1,2$. For $2\le k\le N$ we obtain an upper bound
$$
 \min\left(1,\frac{4k\sqrt{d^2-1}}{N}\right).
$$
The approximating mixture for this second theorem may depend on $k$. Its numerical upper estimates use [Jeronimo, Wu and Xu, Theorems 1.2 and 1.3](https://arxiv.org/pdf/2608.02590#page=5), a 2026 preprint on finite quantum de Finetti bounds. The exact statement in A does not require that preprint. No assertion of optimality of the general bound in B is made for $k>2$.

The worst case ranges over all permitted local vocabularies and tables. A fixed simpler vocabulary may have a smaller worst case. The [marked example](Marked.md) proves the lower bounds with $r=d-1$. Its universal polynomial effect also vanishes for all small correlated models, since its one-slot matrix is zero in each.

## 2. Why the two dimension counts differ

First suppose $A$ is finite dimensional. In the string components of [the finite algebra decomposition](Main.md), labels $a$ carry matrices of size $r_a$ and residual partitions $\lambda_a$. The representation on carriers needs

```math
 C=\sum_a r_a\,\ell(\lambda_a)
```

levels per component. The signed capacity instead charges at least
$$
 c=\sum_{a,i}\min(\lambda_{a,i},r_a).
$$
To see this, mark the first $r_a$ columns of each tableau, or all columns if fewer. On the explicit matrix factors put a different basis vector in every marked column, the same vector throughout a column. Use a nonzero column-alternating polytabloid for the residual part. Alternating all marked positions has nonzero weight. A permutation mixing labels gives zero overlap by orthogonality of strings. One staying within each label but mixing selected columns gives zero by the explicit basis vectors. The remaining permutations have precisely their signs as normalized overlaps. Their signed contributions are all positive. Therefore $c\le d$, since any larger alternation factors through the forbidden one.

In fact this capacity is exact for each component. Restrict the residual representation to the permutations of chosen positions of one label. By the branching rule its constituents have subdiagrams of $\lambda_a$. A sign in the tensor product with the explicit positions requires the transposed diagram in the explicit tensor power. This occurs precisely for subdiagrams of width at most $r_a$ by Schur–Weyl duality. A larger total than $c$ would violate one label's bound, since a global alternating vector must alternate separately on each selected label group in every nonzero string component. Only the lower estimate is needed below.

## 3. Discarding a counted set of exceptions

Use the tabloid embedding, with exactly $\lambda_{a,i}$ occurrences of colour $i$ in label $a$. Call a row short when $`\lambda_{a,i}<r_a`$. Its colour uses $r_a$ levels but occurs on only $\lambda_{a,i}$ tracks. Declare these occurrences exceptional. Let $e$ be their total number and let $g$ be the dimension of the direct sum of retained colour spaces. Then
$$
 e+g=c\le d,\qquad 1\le g,\qquad e\le d-1 .
$$
If there were no retained row, $c=N>d$. The colour decomposition is a mathematical construction to bound the observable error. Access to the colour of an individual carrier is not required.

In this embedding take the state invariant by relabelling. The number of exceptional positions is fixed. The chance that $k$ specified positions are all retained is
$$
 p_e(k)=\binom{N-e}{k}/\binom Nk.
$$
The projector onto this event commutes with all $k$-track histories and routes. Thus every observed probability splits into a convex combination of a retained and an exceptional contribution even when the state is coherent across placements. On the retained event the result is the $k$-marginal of one permutation-invariant state on $N-e$ carriers of dimension $g$. To see this, resolve the remaining positions by their exceptional indicators, trace over the exceptional factors and relabel the retained ones. The projected positions outside the test commute with it, and every pattern gives the same retained state after relabelling.

For Theorem A extend this retained state to $N$ positions by padding with $e$ arbitrary carriers in the retained space and symmetrizing their locations. The original and the padded model have an identical positive contribution of mass $p_e(k)$ for every $k$. Hence the error is at most $1-p_e(k)\le L_{N,d}(k)$. Average over the components. This argument remains valid when $p_e(k)=0$, using the trivial bound one.


## 4. The case of arbitrary bounded histories

The local von Neumann closure $M$ in the comparison representation can be larger than its small parts. Split off its homogeneous type I parts of degrees $1,\ldots,d$. On the remaining central part $p_\infty$ there are $d+1$ pairwise orthogonal projections, each with central support $p_\infty$. This follows by splitting a continuous finite part by its centre-valued dimension, splitting a properly infinite part, and taking one coordinate per projection in homogeneous degrees larger than $d$. The argument needs only full central support, so for finite degrees the leftover coordinates can be ignored. As in [Main](Main.md), bounded strong-star approximation and relabelling allow these observables. The forbidden alternating projector remains zero.

Take a common finite partition of the small centres as in the main result, retaining their matrix coordinates. Include just the scalar projection $p_\infty$ as a placeholder for the large part. For a component with $b$ large positions we claim
$$
 b+\sum_{\text{small } a,i}\min(\lambda_{a,i},r_a)\le d .
$$
On its central string take the alternation on the indicated small positions, compressed to that string on both sides. This positive operator is nonzero by the column calculation. Its support projection is still nonzero and commutes with the full local algebras on the large positions. In taking it, **drop any selector of the large residual representation**. Such a selector need not commute. One may equivalently keep only the small permutations preserving the small labels, since the other terms vanish on compression.

At each of up to $d+1$ large positions impose a different full-support projection from the preceding list. A nonzero projection in the commutant supported on $p_\infty$ cannot annihilate such a projection. Otherwise it annihilates every unitary conjugate, hence their join $p_\infty$. Apply this successively since different slots commute. Now alternating the selected large positions along with the small ones still has nonzero weight. Every term moving a large position has orthogonal target by the distinct projections or the distinct central types. The remaining terms give a positive multiple of the preceding small compression. This proves the claim, including the case with no small positions.

Discard the large positions as well as all short small rows. Again $e+g\le d$ and $g\ge1$. One must be careful about tests on the discarded positions. There need not be a character of $A$ representing the placeholder. For each $k$ first compress to the event that all $k$ positions are small. This event commutes with the tests. On that corner the small cell evaluations are genuine representations of $A$, and the compressed permutations implement the action. Approximate a finite list of effects in norm on this corner using these same cells across all widths. Indeed approximate each effect first by finite sums of words with permutations, then approximate the finitely many local entries. The evaluations are contractive. The discarded part of the original expectation has mass equal to the complement of the all-small probability.

In the finite cell representation, the all-retained contribution is dominated by this approximated all-small functional. The remaining mass, including any large position, is at most the exceptional probability after averaging. The same retained contribution occurs in the padded models constructed in section 3 with the genuine small cell representations. For effects between zero and identity the discrepancy outside that common contribution is bounded by its missing mass. Let the norm error tend to zero and use compactness as in Main to obtain a single mixture for the bounds in A. For B apply the next step before taking compact limits, for each requested $k$.

## 5. Passage to independent preparations

In a retained component let $m=N-e$, $D=d-e$, so $m>D\ge g$. Embed into $D$ levels if necessary, or use the bounds directly at $g$ and increase the numerical estimate to $D$. We use the latter so the representation is unchanged. The independent-copy approximation of the retained state is exact at one position. For $2\le k\le m$, the [finite quantum bounds](https://arxiv.org/pdf/2608.02590#page=5) give trace distance at most $4k\sqrt{D^2-1}/m$, and for two positions at most $\sqrt{D^2-1}/(2(m-1))$. Trace distance bounds all the effects here. In dimension one use zero. The exceptional mass and retained error combine as follows.

```math
 \epsilon_k\le (1-p_e(k))+p_e(k)\,\delta_k .
```

For $k=2$ multiply the resulting lower bound on $1-\epsilon_2$ by $N(N-1)$. It is at least
$$
 m(m-1)-m\sqrt{D^2-1}/2\ \ge\ (m-D+1)(m-D)=(N-d+1)(N-d).
$$
For $D=1$ this is equality. Otherwise use $\sqrt{D^2-1}\le2(D-1)$ and $m\ge D$. The matching example proves sharpness. For general $k$ use $1-p_e\le ke/N$, $p_e\le m/N$ and
$$
 e+4\sqrt{D^2-1}\le4\sqrt{d^2-1}.
$$
If $k>m$ the union bound alone suffices. This proves B. The scalar estimates are [checked in Lean](Shared.lean).

For example at $N=100,d=4$ the sharp one- and two-carrier errors are $`3\%`$ and about $`5.94\%`$. Under the stronger randomized floor of [Main](Main.md), when its width requirement holds, the exceptional term disappears. Then two copies have independent-mixture error at most $\sqrt{15}/198$, about $`1.96\%`$, using that same preprint. None of these statements bounds how many trials a particular observer can afford.
