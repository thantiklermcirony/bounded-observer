# Deciding which score is higher before every pair is resolved

**A pooled ROC AUC test for finite binary32 scores · 1 January 2027**

[Evaluator](adaptive.py) · [Exact comparisons](adaptive.txt) · [Two-worker run](adaptive_workers.py) · [Data preparation](digits.py) · [Results](adaptive_workers.txt) · [Guide](README.md)

Suppose two models make predictions on the same labelled examples held on different workers. A third party wants to know which has higher ROC AUC on the pooled rows. The usual within-worker average can miss cross-worker pairs. [This 40-row test](XGBOOST.md) shows a reversal. Sending exact counts for every finite binary32 value would be expensive. Rounding the predictions to binary16 changes some comparisons.

The decision needs only enough information to rule out the opposite ordering. Here is a way to stop early while giving a deterministic interval for the original scores. It concerns a fixed evaluation sample. Sampling uncertainty and future performance are separate questions.

## What to keep

A positive above a negative earns two units, a tie earns one and a loss earns zero. The final denominator is $2PN$ for the two global class totals. Start with all rows together. Use a common order-preserving unsigned integer key for each finite native binary32 score. If $m$ denotes its magnitude bits and $c$ is hexadecimal 7f7fffff, the key is $c-m$ for negative values and $c+m$ otherwise. Both zeros share a key. Reject infinities and NaNs.

1. Within each unresolved block, split keys by the next four high-to-low bits. Each worker counts each label in those children. Sum integer arrays across workers before discarding information.
2. In child order from low to high, finalize $`2p_i\sum_{j<i} n_j`$ for child $i$ of a common parent. Every cross-child pair has known order. Keep the running total of finalized units $W$. At 32 bits finalize the $p_i n_i$ tie units too.
3. Pure children contain no pairs. Retain only mixed children whose keys have bits left. Denote the remaining number of positive-negative pairs by $U=\sum_i p_i n_i$. Every such pair is worth between zero and two units. This gives the rigorous interval
$$
\frac{W}{2PN}\ \le\ \mathrm{AUC}\ \le\ \frac{W+2U}{2PN}.
$$
4. For the two models, stop when the lower endpoint for one is strictly above the other's upper endpoint. A tie requires two equal point intervals. If the next array would exceed the allowed size, the last valid interval stands. Overlapping intervals may force an undecided answer.

**Why this works.** Each pair either first separates at a unique split, or remains together through a complete key and ties. There is no double counting. At every stage the unprocessed pairs are exactly those in unresolved children. The intervals nest. Integer addition gives the same global table regardless of how the rows were divided. Therefore a positive decision is invariant to the division of rows. At full resolution with adequate resources the result is exact. The implementation uses Python integers for products and rational interval endpoints.

The argument extends familiar [histogram calculations for AUC](https://arxiv.org/pdf/2210.12526#page=7). The distinguishing feature of this test is a comparison with an explicit stopping certificate and refusal mode. Priority has not been established.

## What we ran

Two CPU workers used XGBoost 3.2.0 to evaluate supplied raw margins without fitting any trees. They verified the margins exactly, then used the XGBoost collective to reduce the adaptive counts. Three layouts were used for each comparison, contiguous halves, alternating rows and a class per worker. The reference is the direct pooled pair count on the same binary32 values. The digit scores came from logistic regression trained separately with scikit-learn. The observations are examples, with no estimate of production frequency.

| Comparison | Pooled AUC A | Pooled AUC B | Key bits examined, A / B | Total count-array bytes per rank, A + B | Higher |
|---|---:|---:|---:|---:|---|
| 40 constructed rows | 3/4 | 9/10 | 8 / 4 | 768 | B |
| Digits, 64 vs first 32 pixel features | 17843/18330 | 211/235 | 12 / 12 | 5,376 | A |
| Digits, 64 features with regularization 1 vs 10 | 17843/18330 | 11811/12220 | 16 / 16 | 11,776 | A |

The two digit rows use the **same** 629 held-out examples, 65 positives for digit eight, with 629 distinct margins for each of the three classifiers. Each worker saw its own subset. Both workers obtained exactly the same intervals for all three layouts. The split and model choices are illustrative. The score orderings alone cannot establish which classifier will perform better on future inputs.

For the known five-score case a direct histogram needs only 80 bytes per worker per model. The adaptive test there is more expensive. Reported bytes sum the local counter arrays submitted to reduction. They exclude protocol overhead, results travelling back, base evaluation and local state. This is no speed or bandwidth advantage claim. An exact gather or sort can cost less, especially on small data or near a tie.

## Use and failure conditions

Pass local integer or boolean labels, local unweighted finite native binary32 vectors and an elementwise integer sum reducer to compare in [adaptive.py](adaptive.py). The default reducer handles a single process. For multiple workers, prevalidate all inputs, agree on parameters and consume collectives in the same order on every rank. Global sample size must fit signed 64 bits and both classes must exist globally. The code assumes a reliable collective. It retains local rows for refinement. It has no privacy guarantee and it does not bound total memory by the per-array limit. No training loop or production integration is included.

[The test](adaptive.txt) checks 400 comparisons and 800 interval sequences against exact pair counting. It includes ties, signed zeros, extreme finite values, subnormals, four different split widths, a forced budget refusal and two distinct binary32 values that would tie in binary16. The algorithmic proof is on paper. [The Lean memory result](AUC.md) covers a different task, keeping a reusable state sufficient for every next example with no access to earlier rows.
