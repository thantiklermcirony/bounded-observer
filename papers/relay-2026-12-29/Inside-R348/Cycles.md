# What one clock can never reveal by comparing equal durations

[Study guide](README.md) · [Equal-duration theorem](Returns.md) · [Calculation](phase.py) · [Results](phase.txt)

The complete tables of [Returns.md](Returns.md) determine the accessible star algebra $\mathcal D$, its ordinary trace, its labelled operations and its shift $\alpha(X)=U^\dagger XU$. Assume the stated adjoint condition. How much of the actual tick $U$ do they determine?

## The exact freedom

Use the matrix-unit decomposition

$$
\mathcal D=\bigoplus_i M_{a_i}\otimes I_{c_i}
$$

in a space of dimension $N=F(1)$. The trace of a minimal projection in sector $i$ is $c_i$. This count requires the absolute unnormalized trace. With normalized data alone a common replication of all multiplicities disappears.

If two realizations have the same complete equal-duration data, the reconstructed star isomorphism preserves the unnormalized trace. Match matrix units and equal multiplicities as in [the subsystem argument](Returns.md). A common unitary change of coordinates then identifies the represented algebras and every labelled operation. Let $U$ and $V$ be the two remaining ticks in these coordinates. They agree on $\alpha$ precisely when $VU^\dagger$ belongs to the commutant $\mathcal D'$. Conversely any such substitution preserves all the comparisons, since the rotating histories depend only on $\alpha$ and the controls.

This is an entire family of indistinguishable physical steps. Some choices just change the hidden coordinates. The invariant remaining after that freedom is the spectrum of one hidden unitary per cycle, relative to a chosen phase convention.

## How to recover the missing information

The action of $U$ permutes the central projections in cycles, obtainable from $\alpha^{-1}$. In one cycle of length $L$ the active size $a$ and multiplicity $c$ are constant. A link from one sector to the next factors as $V_j\otimes W_j$. Indeed, choose an active unitary implementing the known change of matrix units. Removing that unitary leaves a map commuting with all active matrices, so only the multiplicity space remains. The active lift is unique up to a scalar phase, compensated on the hidden side.

Choose a starting sector $i$. In transport order take products $V$ of active lifts and $W$ of hidden links around the cycle. Thus $U^L$ restricts to $V\otimes W$ there. Changes of basis on the multiplicity spaces can set every hidden link except the closing one to identity. A remaining common change of basis conjugates the closing product. A unitary is determined up to conjugation by its eigenvalues with multiplicity. This proves the claimed classification.

**An added observation.** Suppose coherent unequal-duration comparisons are available. Specifically let $b(X,k)=\tau(XU^k)$ with $\tau=\mathrm{tr}/N$ for $X\in\mathcal D$. For $X$ represented by linear combinations of length-$`m`$ rotating words, this does not demand a new operation on the hidden factors. Expand $X$ in adjoints of those words, which also span. Compare their actual length-$`m`$ paths with an idle path of length $m+k$. The common $U^m$ cancels. This requires a stable relative phase between paths that spend different times in the device.

Take $X_j$ supported on sector $i$ with active matrix $V^{-j}$ and multiplicity identity. Then

$$
\mathrm{tr}(W^j)=\frac{N}{a} b(X_j,jL),\qquad 1\le j\le c .
$$

Newton's identities convert these $c$ power sums into the characteristic polynomial. Explicitly, for a monic polynomial with coefficients $b_0=1,b_1,\ldots,b_c$ in descending order and sums $p_j=\mathrm{tr}(W^j)$, use $b_k=-\sum_{j=1}^k b_{k-j}p_j/k$. A different phase convention for the active links changes the hidden spectrum inversely and preserves the combined prediction.

One insertion per power per cycle is sufficient. The total count is at most $N$ and the largest additional duration is $\max cL\le N$. This is an existence and depth bound. Each insertion may require a linear combination of many raw comparisons.

**Why all other mixed durations now follow.** Any word of length $n$ is $U^n X_w$. An arbitrary pair at a length difference $k\ge0$ therefore gives a trace of $X_v^\dagger U^k X_w$. By cyclicity this reduces to $\mathrm{tr}(X_w X_v^\dagger U^k)$. Negative differences follow by conjugation. Every sector is accounted for by the recovered active and hidden cycle products. Conversely diagonalizing each hidden cycle product and placing it on the last link explicitly constructs an equivalent finite implementation. This classifies the tick and the specified controls up to simultaneous unitary equivalence. The conclusion does not identify couplings outside that labelled family.

## The longest necessary duration difference

Take two alternatives for a hidden cycle product of dimension $c$. Give one the $`c`$th roots of unity and rotate all roots of the other by $\pi/c$. Every positive power sum before $c$ vanishes in both. At $c$ they are $c$ and $-c$. Before gap $cL$, durations not divisible by $L$ give zero trace on this cycle because they move the sector. At smaller positive multiples of $L$ the hidden power sums vanish. Consequently **every** insertion from the accessible algebra agrees up to the last gap. The one above separates them at $cL$. This assumes blocks in $\mathcal D$ are distinguishable, obtainable for example with labelled sector and active controls.

A separate obstruction is that bare traces of the tick can agree forever when its relation to the labelled observations differs. The [isospectral example](phase.py) gives identical bare traces and a normalized difference of about 0.73363 with a sector insertion at two ticks. The [numerical report](phase.txt) checks 12,792 comparisons over the examples, using normalized complex overlaps and known block representations. Errors in recovering nearly coincident roots can be large. No finite-precision certification follows.

An observer missing a phase reference can determine all accessible equal-duration dynamics and still lack this information. Producing that reference using the same resources, without shifting an unexplained clock outside the model, is the next physical problem.
