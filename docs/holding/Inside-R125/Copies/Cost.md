[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R125/Copies/Cost.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# How much order must the recording devices start with?

**Daniel John Murray · Bounded Observer R125 · 25 December 2026 · Research draft**

[The record experiment](README.md) · [Sharp threshold](Threshold.md) · [Finite optima](../../../../papers/records-2026-12-25/Inside-R125/Copies/exact.py) · [Large construction](../../../../papers/records-2026-12-25/Inside-R125/Copies/hidden.py) · [Sharper expansion](Expansion.md)

## 1. A precise meaning for a resource

A matched sign can flip any number of degenerate pointers without changing their bare energy. A uniformly random independent bank records nothing under such a flip. We therefore account for the **preparation** of the bank. Two budgets lead to different questions.

* **Mean resource.** For a diagonal word law $P$ on $n$ degenerate bits, the entropy deficit from the uniform state is $W_1=n-H(P)$ bits. Its free-energy excess in a bath at temperature $T$ is $`k_B T\ln(2)\,W_1`$.
* **Exact resource.** Start with $k$ clean bits and $n-k$ uniformly random bits. Allow mixtures of permutations, including arbitrary auxiliary uniform randomness, before contact with the source. The smallest integer $k$ that can prepare $P$ exactly is $\lceil W_\infty\rceil$ where
$$
 W_\infty=n+\log_2\max_x P(x).
$$
Necessity follows because no mixture can raise the largest initial mass $2^{k-n}$. For sufficiency, the probability vectors with that cap form a polytope. Two fractional coordinates could be perturbed in opposite directions, so a vertex has at most one. Normalization and the reciprocal integer cap force all nonzero entries at a vertex to equal the cap. Each vertex is thus a permutation of the available input. A rational target permits rational mixing with a finite uniform auxiliary of appropriate size. It need not have power-of-two size. Discarding that auxiliary and its correlations is allowed.

This counts initial purity under an explicit operations model. The use of ideal degeneracy, a random controller, exact permutations and discarded correlations must be priced separately for a specific machine. No heat emission of this size on each read follows. If a bank and source are fully returned by an inverse evolution, the same resource can be available again. The counting also differs from the [integrated generator spread](../Root/Price.md) and the [momentum and travel constraints](../Transit/Bonds.md). The relation of work of formation to the largest relative probability is standard in the thermal operations setting. See [the single-shot work discussion](https://arxiv.org/abs/1807.11549) and [Sapienza, Cerisola and Roncaglia](https://arxiv.org/abs/1810.01215) on correlated formation with fixed individual marginals.

For any initial quantum bank on these bits, dephasing in the tested word basis cannot increase the maximum eigenvalue or lower the entropy. A diagonal bank realizes every admissible classical word law. Hence allowing coherence cannot improve the minimum of either preparation resource for the specified word statistics. The conclusion presumes that a completed controlled flip is the writer. A source reset channel with extra clean workspace would need different accounting.

## 2. Where the information goes

Let a fair logical sign $J$ control a unitary on the bank, initially independent. Write $\rho^{j}$ for the conditional output and $\bar\rho_i$ for the average at pointer $i$. With all outputs counted, entropy conservation conditional on $J$ gives
$$
 n-S(\rho_{\rm in})=
 \sum_i \left[\chi(J:i)+1-S(\bar\rho_i)\right]
 +\sum_j p_j\left[\sum_i S(\rho_i^j)-S(\rho^j)\right].
$$
The bracket in the second sum is the total correlation at fixed sign, nonnegative by entropy subadditivity. The $\chi$ terms are the recoverable ensemble scores from R124. Under the symmetric classical flip with individual accuracy $p$ the average local state is uniform and each $\chi=1-h_2(p)$, so
$$
 W_1=n[1-h_2(p)]+\left[nh_2(p)-H(P)\right].
$$
The product preparation alone attains the mean lower bound at fixed marginals. The sum of local information scores can exceed a bit because the same sign is counted at every location. The joint information about the sign is at most one bit.

For exact preparation the product law instead costs $n\log_2(2p)$ when $p>1/2$. Correlations can lower the largest word mass. Their cost in mean resource and their saving in exact resource can coexist. The difference comes from rare words.

## 3. Every small group has to look independent

Write $W(n,t)$ for the minimum fractional $W_\infty$ when all groups of up to $t$ pointers must have exactly the product law with individual reliability $p$. The permutation reduction of [the main paper](README.md) cannot increase the largest word mass. Put $C_h=\binom nh$, $P_h=\Pr(H=h)$ and let $X$ have the binomial law. Then

```math
 2^{W(n,t)-n}=\min\{z:0\le P_h\le C_h z,\
 \mathbb E_P H^j=\mathbb E X^j,\ 0\le j\le t\}.
```

For any degree at most $t$ polynomial $f$ of positive binomial expectation, a lower bound on $z$ is
$$
 z\ge \frac{\mathbb E f(X)}{\sum_{h=0}^n C_h\max(0,f(h))}.
$$
Fill to the cap where $f$ is positive, leave the negative sites empty, then solve for the masses at the zeros. If the result passes all the tests, both bounds agree. [Exact arithmetic](../../../../papers/records-2026-12-25/Inside-R125/Copies/exact.txt) gives such matching witnesses, so no reliance on floating-point optimization is needed.

| Readers | Largest group checked | Smallest maximum word mass | Resource, bits |
|---:|---:|---:|---:|
| 8 | 1 | 1/47 | 2.4454 |
| 8 | 2 | 13/524 | 2.6670 |
| 8 | 3 | 5/96 | 3.7370 |
| 8 | 4 | 159/2816 | 3.8535 |
| 8 | 8 | 6561/65536 | 4.6797 |
| 16 | 4 | 27/16640 | 6.7325 |
| 32 | 4 | 187/342485824 | 11.1954 |

Here $p=3/4$. The cheapest preparation need not maximize majority performance. For the eight-reader test the strict-majority construction in the main paper deliberately has a large all-correct mass.

**Asymptotic distinction.** At fixed $`1/2<p<1`$ the best cost per reader tends to $1-h_2(p)$ **if and only if** $t/n\to0$. To see the necessity, condition on $t-1$ specified correct records. This event has probability $p^{t-1}$ and every remaining individual still has reliability $p$. Conditional entropy is at most $(n-t+1)h_2(p)$. The largest conditional atom is at least two to the negative of that entropy. Consequently
$$
 W(n,t)\ge n[1-h_2(p)]+(t-1)[h_2(p)+\log_2 p].
$$
The last bracket is $(1-p)\log_2[p/(1-p)]>0$. Sufficiency follows below. The [sharper rate](Expansion.md) identifies the additional cost for growing sublinear test sizes.

## 4. A bank that survives all local checks and almost every global check

Fix $t=o(n)$, $1\le t$. Begin with the product law. Remove both tails outside a band of width $o(n)$ around $np$. Restore its first $t$ moments **exactly** without putting those tails back.

Choose $t+1$ consecutive integer sites $x_0,\ldots,x_t$ around $np$. Each deleted mass $v$ at $h$ is replaced by the signed contributions $v L_i(h)$ at those sites, where
$$
 L_i(h)=\prod_{j\ne i}\frac{h-x_j}{x_i-x_j}.
$$
By polynomial interpolation these contributions agree with the deleted mass when integrated against every polynomial of degree at most $t$. What guarantees that a negative contribution does not make a final mass negative?

The sum of absolute coefficients is at most $(2n)^t/t!\le(2en/t)^t$ with natural base $e$. Its natural logarithm $B=t\ln(2en/t)$ is $o(n)$. Each central node originally has mass at least $\exp[-O_p(t^2/n+\ln n)]$ by Stirling's formula, since the binomial relative entropy has zero first derivative at its mean. Write $D=B+\ln(n+1)+t^2/n$. Choose retained half-width $r=n(D/n)^{1/4}$, rounded up. It is $o(n)$, contains the nodes for large $n$, and the removed mass is at most $2\exp(-2r^2/n)$ by the Bernoulli tail bound. Since $r^2/n=\sqrt{nD}\gg D$, every correction is smaller than the original node mass for sufficiently large $n$. The new law is positive on the retained band and has total variation from product at most the removed mass times $(1+e^B)/2$, tending to zero.

All supported counts are above $n/2$ for large $n$. On each such shell the individual word mass is at most $1/\binom nh=2^{-nh_2(p)+o(n)}$ uniformly, proving sufficiency in section 3. The majority is guaranteed. The global distribution can approach independence in total variation while passing every prescribed sublinear test exactly.

### A finite example with no asymptotic rounding

Take $n=4096$, $p=3/4$. Start with unnormalized integer shell masses $\binom{4096}h 3^h$ of total $4^{4096}$. Keep counts from 2049 through the specified upper endpoint $U$. The nodes are $3072+s(i-t/2)$ for even $t$, with stride $s$. The common multiplier $s^t t!$ clears all interpolation denominators. [The integer replay](../../../../papers/records-2026-12-25/Inside-R125/Copies/hidden.py) checks every final mass for nonnegativity, total mass, all factorial moments up to $t$, failure of the next moment, and the largest probability of a single word. It bounds the total variation distance by integer comparisons.

| Test size | Stride | $U$ | Global variation less than | Exact whole clean bits | Saved vs product |
|---:|---:|---:|---:|---:|---:|
| 16 | 16 | 3444 | $2^{-105}$ | 1363 | 1034 |
| 64 | 7 | 3565 | $2^{-111}$ | 1555 | 842 |
| 128 | 5 | 3600 | $2^{-52}$ | 1610 | 787 |

The product bank needs 2397 whole clean bits in this operations model. The constructed capacities are exact **for the displayed banks**. We do not assert that these are the least expensive banks meeting the local tests. Only the smaller table in section 3 makes that optimization claim.

For the middle example, even a reader seeing **every bit** in one preparation cannot find an event whose probability differs by as much as $2^{-111}$ between the two laws. This remains true for any subsequent common quantum experiment on the diagonal bank by trace-distance contraction. With $m$ independent preparations the distinguishing distance is at most $`m\,2^{-111}`$ by a telescoping argument. Reading the state preparation controller itself is different access.

## 5. The fragility is part of the result

Exact formation is discontinuous in an operationally important sense across increasing bank sizes. The cost per bit of producing an ideal specified distribution can change by a fixed amount when the total variation distance is extremely small. An experiment with finite accuracy cannot infer the exact budget from those observations alone. Smoothing the target changes the question. See also [work on smooth relative entropies](https://arxiv.org/abs/2501.12447).

Add any positive fraction of the independent product to a guaranteed-majority construction. Every prescribed small test still passes exactly. Every word now occurs, including a complete reversal. No finite test establishing small error certifies impossibility of a wrong majority. Conversely a calibrated failure rate, including state preparation and the writer's delivery error, can exclude a particular idealized mechanism.

[Finite examples](../../../../papers/records-2026-12-25/Inside-R125/Copies/exact.txt) · [Large certificates](../../../../papers/records-2026-12-25/Inside-R125/Copies/hidden.txt) · [Second-order calculation](Expansion.md)
