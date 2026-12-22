[All studies](../../ORDER.md) · [Original source](../../collection/Selection-Clock/Delft.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can actual paired readouts feed the comparison gate?

[Chapter guide](README.md) · [Local design](Design.md) · [All strata](../../collection/Selection-Clock/delft.txt) · [Analysis](../../collection/Selection-Clock/delft.py) · [Author credits, terms and preprocessing](../Adaptation/Replay.md)

The [first experiment](https://arxiv.org/abs/1508.05949) and [second experiment](https://arxiv.org/abs/1603.05705) by Hensen and colleagues recorded binary outcomes at two sites. The project previously used both archives. Their association was known. This is an exploratory test of an offline statistic on actual laboratory records. The [local specification](Design.md) fixed the scoring rule before these new scores were calculated.

## What the device reads

Work within a single pair of settings and, in the second experiment, a single herald class. Select four distinct rows uniformly in order. Calculate the [comparison](Compare.md) $D_{12}$ and $D_{34}$. Multiply their signs so the rule needs no advance knowledge of whether an association is positive or negative. On a tie leave the incoming fair bit alone. Otherwise exchange the product sign with that bit. If they differ, flip the bit and interchange the first two $Y$ outcomes. Performing this operation twice restores the input.

For a binary table with counts $(a,b,c,d)$ in row order and total $n$, write $`(k)_j`$ for a falling factorial. Counting ordered disjoint concordant and discordant pairs gives the exact bias

```math
\delta=E(D_{12}D_{34})=\frac{4[(a)_2(d)_2+(b)_2(c)_2-2abcd]}{(n)_4}.
```

Two concordant pairs use opposite diagonal cells twice each, with two choices of orientation per pair. Two discordant pairs use the other diagonal. Opposite signs use all four cells, with two possible orders of the two comparisons. Average $\delta$ with weights proportional to stratum size. The probability of one is $(1+\delta)/2$.

| Hensen et al., 4TU.ResearchData | Accepted rows | Actual pairs | Shift one side | Local next | Ideal break-even gap in units of $k_BT$ |
|---|---:|---:|---:|---:|---:|
| [2015 data](https://doi.org/10.4121/uuid:6e19e9b2-4a2d-40b5-8dd3-a660bf3c0a31) | 245 | 54.656% | 49.875% | 49.871% | 0.186778 |
| [2016 data](https://doi.org/10.4121/uuid:53644d31-d862-4f9f-9ad2-0b571874b829) | 300 | 54.409% | 50.070% | 50.170% | 0.176816 |

The first control shifts $Y$ by one cyclically within a stratum. The second pairs each $X$ with the next local $X$. Individual small groups fluctuate, including the positive-herald 10 group with 19 trials. The last column is $\ln[(1+\delta)/(1-\delta)]$ for the actual weighted score in [the single-gap rule](Engine.md). There was no thermal apparatus in this analysis.

## What does the comparison test?

Under independent uniform reshuffling of $Y$ within strata conditional on the margins, the upper-left count $k$ has weight $\binom{a+b}k\binom{c+d}{a+c-k}$. The script enumerates and combines the rational scores with integer weights. The conditional one-sided tails for at least the actual score are $6.52\times10^{-21}$ and $2.85\times10^{-22}$. This null assumes exchangeability within each group. It is much narrower than a test of local realism and can be rejected by classical correlation too. It is not a comparison between the Bounded Observer programme and quantum theory.

The entries describe a hypothetical random draw from each fixed archive. Overlapping draws give no extra independent trials. A physical exchange spends its inputs, so the archive cannot repeatedly supply free work. The outcomes meet offline. No remote outcome was predicted using only local information. None of the columns measures a coupling of 1.05, a memory lifetime, the thermal law, or a cause of the correlations. An actual device test would need fresh disjoint blocks, fixed schedules, independent thermal measurements and accounting for operation and reset.

[Reproduction steps](Checks.md) use the hash-checked source archives. This edition distributes only derived results. See [the complete bibliographic credits and terms](../Adaptation/Replay.md#3-provenance-and-reuse).
