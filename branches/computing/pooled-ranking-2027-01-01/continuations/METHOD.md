# Two checks on what a ranking summary may discard

These are scoped algorithm derivations [D] and executable tests. They extend the [earlier pooled experiment](../Adaptive.md) without changing its files. They are not Lean proofs or a claim of priority.

## Positive-only intervals are not always finished

A negative scores 4. Two positives each score 1. Replacing one positive's score by 1.125 leaves both positives below the negative. ROC AUC is zero in both cases. Average precision with tied thresholds is 2/3 in the first case and (1/2 + 2/3)/2 = 7/12 in the second. At the coarse split the two positives occupy one positive-only interval. Swapping the two candidate models swaps the winner without changing the coarse counts.

Take a descending interval with p positives and n negatives. There are t positives and f negatives strictly above it. Noninterpolated AP is the sum of precisions at positive observations, divided by total positives P. Observations sharing a score use the precision after the entire tie. Before division by P the contribution lies between

    sum over j=1..p of (t+j)/(t+j+f+n)
    and p(t+p)/(t+p+f).

Each j-th positive has at least t+j positives and at most f+n negatives at its threshold. The highest possible precision includes all p positives and no new negatives. The upper endpoint is attainable when two values are available. The lower is attainable when at least p distinct scores are available, by putting all negatives at the top and separating positives, with the first positive allowed to tie the negatives. At full score resolution the contribution is exactly p(t+p)/(t+p+f+n) when p is nonzero. Empty positive counts contribute zero.

For p greater than 32 the implementation uses p times the average of the first and last terms as a cheaper lower bound. The summand is concave in j, so the chord is a minorant. This shortcut can loosen a bound. Intersecting with the preceding interval preserves validity and nesting. A positive-only block with f>0 and p>1 may need refinement. Once the two score intervals are disjoint, every compatible completion has the same winner. A tie requires identical point intervals.

## Why the sums cannot carry

Assume fixed finite native binary32 rows, binary unweighted labels, both classes present globally, fewer than 2^63 rows, a common refinement schedule and exact elementwise signed integer sums. Prevalidate all workers and settings before starting. All ranks must consume the same rounds.

The initial reduction obtains the two global class counts. For a parent with C observations of one class, every child count summed over workers is in [0,C]. Skip absent classes. Infer the last child by subtraction. Give each remaining count radix C+1. In a word with bases b_i pack digits by repeated multiply and add. All ranks share the bases because they depend only on the preceding global totals. The packed value is a linear combination of counts with fixed integer coefficients. Its sum across ranks is the encoding of the global digits, and each digit remains strictly below its base. No carry occurs. Greedy packing starts a fresh word before the product of bases would exceed 2^63. Thus the largest possible word is 2^63−1. Every partial sum is bounded by the final sum because all inputs are nonnegative.

Induction gives identical global tables and stopping intervals to unpacked reduction at each completed split. We measure cumulative input words, not the size of protocol headers, outputs, local score storage or temporary arrays. Original rows remain available. The method does not evade the [one-step memory lower bound](../AUC.md).

## Relationship to existing work

- The [earlier review](../Partition.md) credits count-based distributed AUC and histogram methods. [XGBoost's implementation](https://github.com/dmlc/xgboost/blob/master/src/metric/auc.cc#L385-L396) aggregates local comparisons. The present implementation answers a different question when cross-worker pairs matter.
- [scikit-learn's AP definition](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.average_precision_score.html) uses recall increments at thresholds. [McSherry and Najork](https://marc.najork.org/papers/ecir2008.pdf) study tied rankings. Our target is a deterministic enclosure before all thresholds are known, not an expectation over random tie breaks.
- Packing bounded fields is established. See the different gradient and Hessian setting of [SecureBoost+](https://arxiv.org/abs/2110.10927). The test here concerns changing per-parent bases, dropping a redundant child, and verifying the same decision under a payload cap. No encryption is involved.
- [TorchMetrics](https://github.com/Lightning-AI/torchmetrics/blob/master/src/torchmetrics/functional/classification/average_precision.py) distinguishes full and fixed-threshold AP. The adaptive comparison requires repeated access to local scores and can take more rounds or refuse to decide.
