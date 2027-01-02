# Two workers can choose a different winner on the same 40 rows

**CPU experiment on XGBoost 3.2.0 · 1 January 2027.** [Self-contained test](distributed.py) · [Recorded run](trial.txt)

We changed only the assignment of predictions and labels to workers. One split selected A. Another selected B. A third returned no finite score. Both workers agreed in every case. A separate sum of ten integer counts through XGBoost's own collective recovered the pooled ordering every time.

| Split | XGBoost AUC for A | XGBoost AUC for B | Winner | Counted AUC for A and B |
| --- | ---: | ---: | --- | --- |
| All rows on one process | 0.75 | 0.90 | B | Pairwise oracle 3/4 and 9/10 |
| Two balanced blocks | 1.00 | 0.90 | A | 3/4 and 9/10 |
| Alternating rows | 0.75 | 0.90 | B | 3/4 and 9/10 |
| One class per worker | NaN | NaN | Undefined | 3/4 and 9/10 |

## Why it happens

Each block has ten positives followed by ten negatives. For A the first block scores them 1 and 0 respectively. The second scores them 3 and 2. A wins every within-block comparison. Pool the blocks and all 100 comparisons of first-block positives with second-block negatives become losses, out of 400 pairs. For B each block gives nine positives 1, one positive −1 and all negatives 0. It wins 90% of pooled comparisons.

The [XGBoost 3.2 series documentation](https://xgboost.readthedocs.io/en/release_3.2.0/parameter.html) explicitly describes a partition-dependent weighted average for distributed AUC. This tests the consequences of that approximation. It does not establish an undocumented defect, its prevalence in practice or any change in a trained model. For an intended within-site metric, cross-site comparisons may be irrelevant.

## Method and scope

The script starts a [RabitTracker](https://xgboost.readthedocs.io/en/release_3.2.0/python/python_api.html#xgboost.tracker.RabitTracker) on 127.0.0.1 and spawns two CPU processes, each restricted to one thread. It asserts a world size of two and checks the results of both ranks. Each worker provides its own 20 rows to the native evaluator. A zero-tree Booster uses binary:logitraw and [base margins](https://xgboost.readthedocs.io/en/release_3.2.0/prediction.html#base-margin). Each raw prediction is checked against the supplied score. No fitting or threshold tuning occurs.

For the comparison, each worker bins by negative or positive label and the same five exact scores −1, 0, 1, 2, 3. It rejects any score outside the declared alphabet. A [collective sum](https://github.com/dmlc/xgboost/blob/v3.2.0/python-package/xgboost/collective.py#L259) combines ten int64 counters, an 80-byte vector per model per worker before collective overhead. The final fraction is compared with direct pair counting, allowing half a win for ties. This follows the histogram formula of [Cormode and Markov, equation 3](https://arxiv.org/pdf/2210.12526#page=7) with each bin containing one possible value.

This is a separate evaluator for an agreed finite alphabet. It makes no speed claim and does not change XGBoost, compress arbitrary scores into five bins or evaluate XGBoost's interpolated aucpr. The observed margins are exactly representable even in half precision. The reversal survives exact arithmetic on the within-worker comparisons.

## Replay

Use a clean environment with Python 3.11, NumPy 2.3.3, SciPy 1.16.2 and XGBoost 3.2.0. The recorded run used Python 3.11.9 on Windows x64. With NumPy and SciPy present, run these commands alongside the script.

~~~sh
python -m pip install --only-binary=:all: --no-deps --target deps xgboost==3.2.0
python -B distributed.py
~~~

Tracker times and rank assignment messages may change. The script asserts the pooled reference, both workers' results on all three layouts and the exact merged fractions. The supplied experiment uses synthetic predictions only.
