# A finite product that copies the data at arbitrarily small weighted cost

**R468 · [Statement and conventions](Main.md) · [Finite products and jets](Jets.md)**

We prove the divergent side even when the observer specifies derivatives up to any finite order at its chosen points. A jet of order $q$ means the list of Taylor coefficients through total degree $q$. Every specified jet must come from a smooth local $SU(2)$ map. All gates may use freely calibrated constants. No bound is assumed on the longest shift or the number of layers.

Write $w_i=w(2^i)$ and $b_i=2^{3i}/w_i$. Suppose $\sum_i b_i=\infty$. For a general matrix function $F$ use the Fourier seminorm

```math
 [F]_w^2=\sum_{n\ne0}w(|n|_\infty)\|F_n\|_0^2 .
```

For a step this is the [one-tick cost](Threshold.md). We first build a smooth map deformable to identity, then copy the required jets exactly by a finite shift product.

## 1. Local rotations at nested scales

Fix a node $p$. Choose a traceless skew-Hermitian logarithm $X$ of its target value, available also for $-I$ by choosing an axis. Take a smooth scalar cutoff $\eta$ equal to one on the ball of radius $1/2$, zero outside radius one. Choose $i_0\ge1$ large enough for the supports to lie in one chart and avoid every other node and its chosen neighborhood. For $i_0\le i\le m$ put
$$
 S=\sum_{j=i_0}^m b_j,\quad a_i=b_i/S,\quad
 F(k)=\prod_{i=i_0}^m\exp\left(a_i X\eta(2^i(k-p))\right).
$$
The map is constant at the correct value near $p$ and identity outside the largest support. Expand $F-I$ by adding one rotation at a time. On the support of a new factor all earlier cutoffs equal one. Thus the increment $D_i$ is a fixed unitary times $\exp(a_i X\eta(2^i(k-p)))-I$. At its own scale every fixed smooth norm is bounded by a constant times $a_i$ uniformly in $m$, by integrating the derivative in $a_i$ between zero and $a_i$.

For any fixed positive integer $K$ the normalized Fourier norms obey

```math
 \|(D_i)_n\|_0 \le C_K a_i 2^{-3i}(1+2^{-i}|n|_\infty)^{-K}.
```

This follows by rescaling the compact support and integrating along a maximizing coordinate. For $i\le j$ use this decay only on the larger spatial support $i$. Monotonicity and doubling give

```math
 \sum_{n\ne0} w(|n|_\infty)(1+2^{-i}|n|_\infty)^{-K}
 \le C w_i 2^{3i}
```

by splitting at $2^i$ and summing successive shells with ratio at most $`8D\,2^{-K}<1`$ in the upper envelope. Consequently the weighted inner product of the two increments satisfies

```math
 |\langle D_i,D_j\rangle_w|
 \le C a_i a_j w_i 2^{-3j}
 =\frac{C}{S}a_j\,8^{-(j-i)}.
```

The triangular sum is bounded by $8C/(7S)$, since $\sum a_j=1$. Doubling this bound controls $`[F]_w^2`$. It tends to zero. The [Lean lemma nested_layers](Twist.lean) checks the normalized summation starting at index zero after relabeling. [Scale calculations](levels.txt) omit the common cutoff constants.

## 2. Restore the derivatives

The rotation product is constant in a neighborhood of the node. Divide the desired local map on the left by that constant. The quotient equals identity at $p$ and has a smooth Lie-algebra logarithm there. Let $P$ be its Taylor polynomial through the required order, with zero constant term. Multiply $F$ on the right by
$$
 \exp\left(\eta(2^\ell(k-p))P(k-p)\right)
$$
on a smaller support inside that constant neighborhood. It corrects the whole jet. Upon rescaling, every fixed smooth norm of the departure from identity is $O(2^{-\ell})$ because $P(0)=0$. The same Fourier estimate with $i=j=\ell$ bounds the squared seminorm cost of the increment by $C2^{-2\ell}/b_\ell$. There are arbitrarily large $\ell$ with $b_\ell\ge1/\ell^2$, since otherwise the tail of $\sum b_\ell$ would converge. Use this subsequence after choosing $m$. Thus the derivative correction can also be made arbitrarily cheap.

Do this at all nodes on disjoint supports. The departures from identity add, and the triangle inequality for the seminorm suffices for any finite list. The resulting smooth map contracts to identity by scaling all exponents to zero.

## 3. Retain the jets exactly

Doubling gives $w(r)\le C r^{\log_2 D}$ for $r\ge1$. Convergence in $C^s$ for sufficiently large finite integer $s$ implies convergence in the weighted seminorm by integration by parts, for example if $2s>3+\log_2D$. Apply the [interpolation theorem](Jets.md) to this contractible map at this accuracy and with the prescribed jets. The resulting finite product acts on the same two states, has the exact data, has degree zero and has arbitrarily small $B_w$. Its total shift allowance may be immense.

## 4. What a finite observer can infer

Suppose a rule is required to declare nonzero degree with probability at most $\alpha$ on **every** admissible finite product. Take any target of nonzero degree satisfying the same weighted cap. If the probability of ever declaring nonzero on this target exceeded $\alpha$, it would already exceed $\alpha$ on histories stopping by some finite horizon and confined to some finite collection of settings and derivative orders. This follows by increasing finite cutoffs in a countable digital menu. Include all momentum modes of each finite twisted room used on those histories.

Construct a single product matching this finite list. Its probability of the very same event is identical. This applies also to coherent control over a finite list, arbitrary fixed interleaved gates, inverses and measured choices between such settings. Equality is of the matrices acting on the queried sectors. There is no access to the implementation between calls. The resulting contradiction bounds the target's probability of ever giving that certificate by $\alpha$. If a procedure uses full matrix readings without noise, the same proof works whenever its chosen settings come from the digital menu.

This is a statement about finite phase controls, not a general assertion about any observation that happens to end in finite time. An exact continuous random angle, a directly accessible infinite cover, or an independent bound on the resources for each microscopic tick changes the interface. An infinite-cover measurement of an ideal position distribution would not reduce to the finite list used above. A known lower bound on the true travel cost, or its exact value, may also exclude the low-cost alternatives.
