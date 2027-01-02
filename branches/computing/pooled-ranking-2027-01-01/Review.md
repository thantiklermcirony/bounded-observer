# A silent reversal in 2,051 predictions

**Computing review · 1 January 2027 · Windows x64 · Review edition**

In a controlled example, scikit-learn 1.10.0 awards perfect ROC AUC to the worse of two classifiers. Every score is one of 0, 1, 2 and 3. No warning appears. The fault becomes visible when a count reaches 2,049, long before overflow.

[Standalone reproducer](reversal.py) · [Observed result](reversal.txt) · [Stress tests](stress.py) · [Stress results](stress.txt) · [Windows benchmark](bench.txt) · [Original study](https://github.com/thantiklermcirony/bounded-observer/tree/35b98fb545806a6e49170ee5facd69454a10de0a/branches/computing/range-2027-01-01)

## A prediction we could test

Use the same 2,049 positives and two negatives for both classifiers.

| Classifier | Positive scores | Negative scores | Exact ROC AUC | Native binary16 input |
|---|---|---|---:|---:|
| A | 2,048 threes, one 1 | 2, 2 | 2048/2049 ≈ 0.999512 | 1 |
| B | 2,047 threes, one 2, one 1 | 2, 0 | 2731/2732 ≈ 0.999634 | 0.9998779296875 |

A loses two positive-negative pairs. B loses one pair and ties another. B wins by half a pair. In the unweighted calculation, cumulative counts are cast into the score type. Binary16 rounds 2,049 down to 2,048. For A, the missing last positive hides both losses. For B, the tie still costs half a pair. The wrong classifier wins. Promoting the unchanged scores before evaluation and using the study's exact histogram both restore the right order. See the [count cast in the release](https://github.com/scikit-learn/scikit-learn/blob/1.10.0/sklearn/metrics/_ranking.py#L1063-L1071).

The [second case](stress.txt) uses three negatives and no cross-class ties. A loses three pairs, B loses two, with the same silent reversal. These are synthetic high-imbalance cases. They do not measure how often deployment decisions change.

## Sharp threshold for a count-rounding model

Take unweighted two-class ROC AUC, half credit for ties, both classes present. Round cumulative integer counts at each score to nearest-even binary floating point with precision p, then evaluate the trapezoid sum exactly using rounded totals. Assume p at least 2 and enough exponent range. Put h = 2^p. **The least total permitting strict reversal between two score lists on the same labels is h+3.**

For at most h+2 rows, a nonrepresentable count requires one class of size q = h+1 and the other of size one. Assume the singleton is negative. Let a count positives strictly above it and c count positives above or tied. Twice the win count is a+c. After rounding the corresponding numerator is f(a)+f(c) where f(j) = j except f(q) = h. The two denominators are common across candidates within their respective calculations. A nonperfect numerator loses at most one unit, too little to reverse a strict integer difference. The perfect numerator loses two but still attains the rounded maximum. With a singleton positive, count negatives above it and above or tied instead. The same monotonicity applies to the loss count. All remaining cases have exact counts.

At h+3, replace 2,048 by h in the table and 2,047 by h−1. A loses two pairs and B loses one and a half. After rounding, A loses none and B loses half. This proves sharpness in the stated model. It isolates one stage of the calculation. Other floating-point operations, weighting, and other evaluation algorithms are outside the proof. The executable example checks the actual library at p=11.

## Other checks

* For balanced identical scores, exact AP and AUC are both 0.5. AP collapsed to zero at 32,760 examples per class and AUC became NaN at 65,520 per class. The [boundary checks](stress.txt) include the immediately preceding counts. Rounding 32,760 to 32,768 in both classes makes the AP denominator overflow. The class count itself overflows at 65,520.
* All nine supplied file hashes match. All [five tests](tests.txt) passed. The [digits control](bench.txt) repeated the earlier AP drop from 0.871821 to 0.843498 and undefined AUC after 512 copies, with the promoted and counted values agreeing to within the stated tolerance.
* The 1M-row median ratio against the single promoted sort was 8.37× here, below the earlier Linux 14.83×. At 2,000 rows counting was 1.22× here and 0.44× on Linux. These timings depend on host load and implementation. The fast path times binary64 outputs. It excludes the exact rational calculation.
* On 1M rows, persistent counters use 1,015,792 bytes. Peak Python-traced allocation after input construction was 14,034,016 bytes with one large batch and 2,480,333 with batches of 16,384. Both gave identical outputs. This is a local allocation measurement, excluding untraced memory and process overhead.
* The [lower bound](../range-2027-01-01/RECORD.md) is sound under its exact continuation assumptions. Positive appends recover negative counts from low to high and negative appends recover positive counts from high to low. Computing the product of binomials as integers gives 572,379 bits at the stated totals. The dense counters use 8,126,336 bits. The necessity result leaves room for a more compact representation.

## Replay and disposition

Use Python 3.13.7, NumPy 2.3.5, scikit-learn 1.10.0, SciPy 1.17.0. Set OMP_NUM_THREADS, MKL_NUM_THREADS and OPENBLAS_NUM_THREADS to 1. Run python reversal.py and python stress.py here. From the sibling folder range-2027-01-01 run python -m unittest test_ranking and python bench.py. The original study files are unchanged. Runtime, allocation and rounding details may vary.

[Issue #35754](https://github.com/scikit-learn/scikit-learn/issues/35754) already describes the precision problem and the 2,048 boundary. Its opening asks contributors to wait on a PR. This review adds the explicit reversal, its sharp count-model threshold and independent replay. No novelty claim or submission. I did not rerun the other nine libraries.
