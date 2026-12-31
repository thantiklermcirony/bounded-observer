# Computing · Pooled ranking

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../branches/computing/pooled-ranking-2027-01-01/)

19 Lean results on the exact memory required to update ROC AUC and the tolerance below which histograms remain identifiable. Compiler report checked locally. Average precision and the distributed algorithm are separate written results.

| Module | Purpose | Named results |
| --- | --- | ---: |
| [Rank](#rank) | When the same predictions pick a different winner | 19 |

## Rank

[Open `branches/computing/pooled-ranking-2027-01-01/Rank.lean`](../branches/computing/pooled-ranking-2027-01-01/Rank.lean) · 246 lines · [Study](../branches/computing/pooled-ranking-2027-01-01/README.md) · [Compiler report](../branches/computing/pooled-ranking-2027-01-01/Rank-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideRank.transpose`](../branches/computing/pooled-ranking-2027-01-01/Rank.lean#L24) | — | — |
| [`InsideRank.put_total`](../branches/computing/pooled-ranking-2027-01-01/Rank.lean#L30) | — | — |
| [`InsideRank.put_pos`](../branches/computing/pooled-ranking-2027-01-01/Rank.lean#L33) | — | — |
| [`InsideRank.put_neg`](../branches/computing/pooled-ranking-2027-01-01/Rank.lean#L37) | — | — |
| [`InsideRank.lo_inj`](../branches/computing/pooled-ranking-2027-01-01/Rank.lean#L42) | — | — |
| [`InsideRank.hi_inj`](../branches/computing/pooled-ranking-2027-01-01/Rank.lean#L57) | — | — |
| [`InsideRank.recover`](../branches/computing/pooled-ranking-2027-01-01/Rank.lean#L74) | Compare two histories by appending one row in each class at each level. The two mixed products telescope, recovering the original twice-win sum. | — |
| [`InsideRank.cancel`](../branches/computing/pooled-ranking-2027-01-01/Rank.lean#L96) | — | — |
| [`InsideRank.one_more`](../branches/computing/pooled-ranking-2027-01-01/Rank.lean#L106) | All the one-row answers suffice. No current answer is needed. | — |
| [`InsideRank.hist_total`](../branches/computing/pooled-ranking-2027-01-01/Rank.lean#L124) | — | — |
| [`InsideRank.hist_inj`](../branches/computing/pooled-ranking-2027-01-01/Rank.lean#L129) | — | — |
| [`InsideRank.state_inj`](../branches/computing/pooled-ranking-2027-01-01/Rank.lean#L140) | — | — |
| [`InsideRank.enough`](../branches/computing/pooled-ranking-2027-01-01/Rank.lean#L151) | — | — |
| [`InsideRank.needed`](../branches/computing/pooled-ranking-2027-01-01/Rank.lean#L156) | — | — |
| [`InsideRank.bits`](../branches/computing/pooled-ranking-2027-01-01/Rank.lean#L164) | — | — |
| [`InsideRank.unique`](../branches/computing/pooled-ranking-2027-01-01/Rank.lean#L175) | — | — |
| [`InsideRank.near_inj`](../branches/computing/pooled-ranking-2027-01-01/Rank.lean#L189) | — | — |
| [`InsideRank.near_bits`](../branches/computing/pooled-ranking-2027-01-01/Rank.lean#L197) | — | — |
| [`InsideRank.midpoint`](../branches/computing/pooled-ranking-2027-01-01/Rank.lean#L208) | The strict accuracy requirement cannot generally be made weak. Both histories have one positive and one negative at a common level, either zero or one. Query order is positive then negative. | — |
