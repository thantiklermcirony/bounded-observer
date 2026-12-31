# Average precision alone determines the required memory

**Daniel John Murray · Computing branch · 1 January 2027 · Paper proof and exact tests**

[Inverse calculation](ap_inverse.py) · [Results](ap_inverse.txt) · [AUC theorem in Lean](AUC.md) · [Guide](README.md)

A low-cost evaluator might retain today's average precision and each class total. That cannot suffice to evaluate every possible next row. For example, give one positive and one negative the same low score or the same high score. Both histories have average precision $1/2$. Append a high-scoring positive. The first answer becomes $5/6$, the second $2/3$.

**Stronger result.** For fixed $P>0,N\ge0$ and $K\ge1$ ordered levels, the vector of exact average precisions after each possible single positive or negative append uniquely determines both old histograms, even when the old score is unavailable. These are alternative futures from one state. One actual new row need not determine the past.

We use [noninterpolated average precision](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.average_precision_score.html), with each tied level handled as a group. Rows have unit weight, positive class is fixed, and larger scores favour it. This result makes no claim for a trapezoidal precision-recall area.

## Inverting the future answers

Index levels from low to high. Write $p_j,n_j$ for counts at $j$, $T_j$ for positive count at or above $j$ and $D_j$ for total count there. The original AP is

$$
\frac{1}{P}\sum_i p_i T_i/D_i .
$$

Skip empty denominators. Write $a_j,b_j$ for the AP after one positive, respectively negative, at level $j$. For a positive append the AP denominator becomes $P+1$. For a negative it stays $P$. Subtracting the scaled scores cancels every contribution strictly above $j$. A lower level $`i<j`$ contributes $p_i/(D_i+1)$ to the difference. Thus at step $j$ the known quantity

```math
z_j=(P+1)a_j-Pb_j-\sum_{i<j}\frac{p_i}{D_i+1}
=\frac{T_j+1+p_j}{D_j+1}.
```

At the lowest level $T_1=P$, $D_1=P+N$, so $p_1$ follows immediately.

At every subsequent level $T=T_j$ is known by subtracting lower positive counts. Moving a negative append from level $j-1$ to $j$ changes just one threshold contribution. Consequently

$$
w=P(b_{j-1}-b_j)=\frac{p_j T}{D_j(D_j+1)}
$$

with value zero for an empty tail. If $T=0$ then $p_j=0$ and $D_j=1/z_j-1$. Otherwise write $D=D_j$. Eliminate $p_j$ to obtain

$$
z_j=\frac{T+1}{D+1}+\frac{wD}{T},
\qquad D\ge T,\quad wD(D+1)\le T^2 .
$$

On this admissible interval the derivative of the right side is bounded above by

$$
-\frac{T+1}{(D+1)^2}+\frac{T}{D(D+1)}
=\frac{T-D}{D(D+1)^2}.
$$

It is strictly negative past the left endpoint. There is at most one solution. A genuine signature supplies existence. Solve by integer binary search, recover $p_j=z_j(D_j+1)-T-1$ and continue. Finally $n_j=D_j-D_{j+1}-p_j$ with $D_{K+1}=0$.

## Consequence and limit

Every deterministic retained state that can answer all such queries exactly, without access to discarded rows, must distinguish at least

$$
\binom{P+K-1}{P}\binom{N+K-1}{N}
$$

histogram pairs. Storing the counts suffices for all continuations. At 500,000 examples per class and 63,487 finite binary16 numerical levels the implied minimum fixed-length state uses 572,379 bits. This agrees with the independent [AUC calculation](AUC.md), although its proof uses different algebra.

[The test](ap_inverse.txt) reconstructed all 22,000 pairs for $1\le K\le5$, $1\le P\le4$, $0\le N\le4$, and 200 randomized cases with sparse large counts. It also exhibits a boundary. Put $2^{56}$ rows of each class entirely at the lower level or entirely at the higher level. The two exact signatures differ. Every entry of both signatures rounds to $1/2$ in binary64. Thus one cannot simply invoke exact identifiability for rounded answers. This example concerns one-step observations only.

The theorem concerns information retained **for updates**. [Our interval algorithm](Adaptive.md) can decide many comparisons with less communication because it asks a different question and keeps local access to the rows. The AP inverse is proved on paper. It has no Lean certificate in this edition. No priority claim is made.
