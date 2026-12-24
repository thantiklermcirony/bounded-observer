# Testing every pairing without choosing a lucky one

[Research map](../README.md) · [Original analysis](../Evidence/README.md) · [Counts](../Evidence/counts.json) · [Computation](check.py) · [Results](results.txt) · [Lean](Matching.lean)

## Why revisit the evidence?

A check using matched triples of shots at coordinate (9,3) changed noticeably when we rematched the same shots. One matching arbitrarily discards some trials and pairs others. Here we **average over all legal pairings**, separately in each fixed preparation and layout. The residual survives this change and five different block sizes. A control with drifting hidden labels shows why independence still matters.

This is a secondary analysis of the same 600,000 shots. It was designed after inspection. It uses the first four readings only. The [source, processing and license](../Evidence/README.md) cover the additional arrays of 16 word counts per 50 consecutive shots. These arrays sum back to the original tables exactly.

## A different null from the pooled analysis

At a given partition, assume independent shots within and between blocks, with a common distribution **inside** each block, allowed to differ between blocks. The null is that in every block two classical labels suffice between past and future. Transition rules, frequencies and label meanings may vary between blocks. These assumptions are stronger than for the [pooled rank bound](../Evidence/README.md). Rejection applies to the intersection of the nulls and does not identify an individual failing block.

In each block retain histories 00, 10 and 11 as separate rows. Merge future words 10 and 11 so three columns remain. Conditional on the histories, all members of each row are independent draws from its own future law. The three-by-three conditional probability matrix has rank at most two under the null, hence determinant zero. If any row is absent the block contributes the neutral value one.

## A nonnegative score with null mean one

Choose a uniformly random permutation of each row's shots and take the first $m$ triples, where $m$ is the smallest row size. Let $X_i$ be minus the sign of the permutation of three distinct futures in triple $i$, and zero on collisions. Its conditional mean is minus the determinant. For a fixed matching independent of the future labels the triples are independent. Put $S=\sum X_i$, $V=\sum X_i^2$, $t=1/\lceil\sqrt m\rceil$. For either sign define

$$
B_\pm=1\pm t S+t^2(S^2-V)/2
=\big[(1\pm tS)^2+1-t^2 V\big]/2.
$$

Since $V\le m$ the expression is nonnegative. Its null mean is one because $S^2-V$ sums cross terms between distinct triples. Average each factor over all possible matches inside the block. Multiply across independent blocks, keeping the same sign, then take the average of the two products. Call this value $E$. It is a nonnegative statistic with null expectation one, called an e-value. The probability of reaching $E\ge c$ under the fixed null is at most $1/c$ by Markov's inequality. This does not require independence across different pairings. See [Vovk and Wang](https://arxiv.org/abs/1912.06116) for the statistical framework.

[Lean](Lean-log.txt) verifies the two-label polynomial identity, nonnegativity and the mean calculation given zero first and cross moments. The probabilistic reasoning and data analysis are separate.

## Exact evaluation in 42 terms per block

Write $N_{ij}$ for counts and $n_i$ for row totals. Let $\chi(\pi)$ be minus permutation sign. Define

$$
A=\sum_\pi\chi(\pi)\prod_i\frac{N_{i,\pi(i)}}{n_i},
\qquad
B=\sum_{\pi,\tau}\chi(\pi)\chi(\tau)
\prod_i\frac{N_{i,\pi(i)}(N_{i,\tau(i)}-\mathbf1_{\pi(i)=\tau(i)})}{n_i(n_i-1)}.
$$

These are the first moment of one matched triple and the product moment for two triples drawn without replacement within each row. Thus the averaged factor is $1\pm tmA+t^2\binom m2 B$. Omit the pair term at $m=1$. The [code](check.py) computes the six and 36 terms with bounded integers and multiplies the resulting rational factors using arbitrary-precision integers. Explicit permutation checks on three small examples verify the averaging step.

## Results and sensitivity

| Consecutive shots per block | Matched triples per pairing | $\log_{10} E$ | Multiplicity-adjusted upper bound |
|---:|---:|---:|---:|
| 1,000 | 9,368 | 18.10 | $7.18\times10^{-11}$ |
| 500 | 9,120 | 23.53 | $2.65\times10^{-16}$ |
| 250 | 8,758 | 29.44 | $3.26\times10^{-22}$ |
| 100 | 8,047 | 26.02 | $8.64\times10^{-19}$ |
| 50 | 7,383 | 19.23 | $5.29\times10^{-12}$ |

The 1,000-shot preparation blocks give 216.64 more negative than positive permutation signs on average. For each partition the table reports $1/E$ times 89,760,000. This covers the 1,795,200 layout, site, time, row and column choices in [Evidence](../Evidence/README.md), five widths and a factor of ten for candidate score choices. The last factor is a sensitivity allowance. The reported rule uses the reciprocal rounded-up square root with no tuning. The bound covers a finite family of valid tests only. It cannot account for open-ended development after seeing the archive, and does not give the probability that a scientific model is true. Partitions reuse shots, so the five rows cannot be multiplied together. No ranking of the widths is claimed.

**Counterexample.** Draw a random cyclic offset from three possibilities once per block. Let each future category be its history category plus that offset modulo three. Take 16 shots per history in each of 30 blocks. Marginally the future is uniform for every history, so the single-shot table has rank one. Every within-block permutation is even. The same statistic has $\log_{10}E=32.61$ because the shots share the offset. This is a deliberately invalid use of the independent-shot test. A slow measurement change or another shared condition deserves investigation before attributing a mechanism. It also explains why the pooled martingale bound and the within-block analysis answer different questions.

**Replication target.** Fix the coordinate, layout, history subset, future merge, 1,000-shot width and rule before acquiring new data. Randomize preparations in short interleaved runs, retain timestamps, and repeat after remapping neighbours. Include independent resets and a matched reference site. Examine the serial dependence of the raw readings and use genuinely independent acquisitions for confirmation. The archive alone cannot certify these conditions.
