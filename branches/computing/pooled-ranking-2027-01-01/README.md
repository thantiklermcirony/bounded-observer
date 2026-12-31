# When the same predictions pick a different winner

**Daniel John Murray · Bounded Observer computing branch · 1 January 2027 · Research edition for review**

Two workers evaluate the same 40 predictions. Change only which worker sees which rows. **Model A wins one split. Model B wins the other.** With a third split the native evaluator returns no finite score at all. Summing ten integer counts per model recovers the pooled winner in every case.

| Assignment | XGBoost AUC for A | XGBoost AUC for B | Winner |
|---|---:|---:|---|
| Balanced blocks | 1.00 | 0.90 | A |
| Alternating rows | 0.75 | 0.90 | B |
| One class per worker | Undefined | Undefined | Neither |
| Pooled counts in every layout | 0.75 | 0.90 | B |

AUC measures how often a positive outranks a negative, with half credit for ties. An average of within-worker scores can discard the very comparisons that decide the result. XGBoost [documents this approximation](https://xgboost.readthedocs.io/en/latest/parameter.html). We reproduced its consequences in two CPU processes on XGBoost 3.2.0. The input margins were fixed, with no model training in the 40-row demonstration.

## What to check first

1. [Run the distributed example](XGBOOST.md) and inspect [both workers' results](trial.txt). The [pairwise calculation](Partition.md) also covers average precision and credits earlier work.
2. [Try the adaptive evaluator](Adaptive.md) when the five-value assumption is unrealistic. It either certifies a pooled ordering, proves a tie, or reports that the current budget cannot decide. We tested it on two comparisons using held-out handwritten digits and on the 40-row example. [All three layouts agreed.](adaptive_workers.txt)
3. [See a separate reversal caused by count rounding](Review.md). In scikit-learn 1.10.0, 2,051 rows suffice to award the weaker classifier a perfect AUC with no warning. The upstream [precision issue](https://github.com/scikit-learn/scikit-learn/issues/35754) predates this test and asks contributors to wait. An immediate workaround for this example is to promote the same binary16 predictions to binary64 **before** evaluation.
4. [Read the AUC memory theorem](AUC.md) with [19 Lean statements](Rank.lean) and the [compiler report](Rank-log.txt). Then [reconstruct both histograms from possible next average precisions](AP.md). The latter is a separate paper proof with [22,000 exhaustive and 200 larger checks](ap_inverse.txt).

## What the framework contributed

Two histories may agree on the answer now and disagree after the same next observation. Which differences must a machine retain? For these two ranking metrics, the ability to answer **every possible next example** exactly forces the entire score histogram of each class at fixed totals. Even the present score is unnecessary for that conclusion. A terminal comparison has a cheaper option. Stop when every ranking compatible with the unresolved comparisons gives the same winner.

**[P]** The AUC lower bound assumes a fixed ordered alphabet, fixed positive class totals, deterministic state and no reinspection of old rows. Its near-exact version requires a specified strict error tolerance. **[D]** The average-precision inverse, count-rounding threshold and adaptive stopping argument are written mathematics. **Software observations** are versioned and reproducible. The claim that a within-worker aggregate always preserves the pooled winner fails in the example. A within-site metric may be an appropriate objective in its own right.

Nothing here establishes how often real deployments choose differently, proves which model generalizes, or demonstrates a law of physics. The [earlier ten checks](../range-2027-01-01/README.md) and published histogram algorithms are credited separately. These are research examples, with AI-assisted analysis and testing. They have no upstream endorsement or independent human review.

## Replay

Run with assertions enabled in this directory. Use a fresh scratch file name for digits.py, which refuses to overwrite an existing file.

~~~text
python -B radius.py
python -B ap_inverse.py
python -B shards.py ../range-2027-01-01
python -B adaptive.py
python -B reversal.py
python -B stress.py
python -B digits.py scratch.npz
python -B distributed.py
python -B adaptive_workers.py scratch.npz
~~~

The first two require only the standard library. The next two use NumPy. For the three scikit-learn scripts we used Python 3.13.7, NumPy 2.3.5, SciPy 1.17.0 and scikit-learn 1.10.0. For the final two we used Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2 and XGBoost 3.2.0 on Windows. The workers communicate over loopback. The dataset comes with scikit-learn. Keep BLAS and OpenMP thread counts at one. Timing, floating-point outputs and allocation measurements can vary. [Lean replay instructions](AUC.md) and [file hashes](SHA256SUMS.txt) are included.
