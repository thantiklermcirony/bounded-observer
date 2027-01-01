# Can two workers choose the better classifier in 320 bytes each per model?

**2 January 2027 · Independent CPU experiment · [Earlier comparison](../Adaptive.md)**

On the closer handwriting comparison, two workers each submitted **560 bytes across both models**, down from 11,776 bytes in the earlier ROC AUC method. The workers agreed under all three ways of dividing the rows. A simple fixed-width packing comparison would need 1,976 bytes. These are local input arrays to sums, not network traffic. The packed method spends more CPU time and takes one extra reduction per model.

The second result concerns average precision. **Even a group with only positive examples can change the answer.** AUC can discard that group after its cross-group comparisons are counted. Applying that shortcut to average precision can miss a change in the winner.

[Implementation](pooled.py) · [Checks](check.py) · [Larger test](stress.py) · [Recorded results](results.txt) · [Arguments and limits](METHOD.md)

## What changed

1. Each worker knows how many examples of each class remain in each shared score interval. That gives a safe upper bound on every finer count. Use that bound to put several counts into a single integer. All workers can add the integers directly without one count spilling into the next.
2. The [earlier AUC test](../adaptive.py) already knew when it had enough evidence to decide. A second rule bounds **noninterpolated average precision**. It keeps refining positive-only groups when ties can still matter. Neither rule needs to gather the scores onto one machine.

## Results

We replayed the earlier 40 rows and two comparisons on 629 held-out digit images with 65 positives. The feature comparison uses all 64 versus the first 32 pixels. The other compares regularization settings 1 and 10 with all features. Scores were supplied as binary32 margins, as in [the original experiment](../XGBOOST.md). Each comparison used two XGBoost 3.2.0 CPU ranks on one Linux host, with contiguous halves, alternating rows and one class per rank. Both workers agreed with direct pooled pair or threshold counting in all 18 metric/layout cases. The same examples appear under multiple layouts. They are not independent datasets.

| Comparison | Metric | Unpacked bytes | Uniform packing | Parent-based packing | Winner |
|---|---|---:|---:|---:|---|
| 40 rows | ROC AUC | 768 | 96 | 96 | B |
| 40 rows | AP | 1,024 | 128 | 104 | B |
| Features | ROC AUC | 5,376 | 912 | 376 | A |
| Features | AP | 5,632 | 952 | 376 | A |
| Regularization | ROC AUC | 11,776 | 1,976 | 560 | A |
| Regularization | AP | 4,096 | 696 | 320 | A |

Bytes are per worker, summed over both models and all rounds. The unpacked ROC AUC numbers match the previous implementation. The unpacked AP comparator uses our new AP rule. Uniform packing is a calculated size baseline using the global row count for free. It uses the same dense child arrays with floor(63 / bit_length(rows)) whole fields per word. It does not exploit known parent totals. On the 40-row example the earlier five-level histogram can use 160 bytes across the two models with fewer rounds.

A **post hoc resource test** imposed a cumulative allowance of 40 signed 64-bit words per worker per model. All six packed decisions survived and the six unpacked comparisons abstained under all three layouts. Returning an undecided result is correct when intervals overlap. The cap is illustrative, not a proposed operating standard. An allowance of zero forces abstention even with packing.

**Negative result.** On 100,000 synthetic rows the reduction inputs fell from 10,752 to 1,640 bytes per worker. Median elapsed time on loopback rose from 20.7 to 34.8 ms. We timed seven alternating repetitions after warm-up and took the slower rank per repetition. This is a storage and communication-input result. No end-to-end speed advantage is established. Gathering scores may be cheaper on small datasets. No privacy guarantee, training-loop change or inference about future model performance is implied.

## Reproduce

Use Python 3.12, NumPy 2.3.5, SciPy 1.17.0, scikit-learn 1.10.0, narwhals and xgboost-cpu 3.2.0. Run from this folder with a fresh scratch path. The earlier files one level up supply the score key, datasets, CPU booster and baseline. The tests use loopback only.

~~~sh
python -B ../digits.py /tmp/pooled-scores-unique.npz
python -B ../adaptive_workers.py /tmp/pooled-scores-unique.npz
python -B check.py /tmp/pooled-scores-unique.npz
python -B stress.py
~~~

Run check.py without arguments for the NumPy-only checks. These include 108 exhaustive small AP block tests, 150 three-way reductions, a signed integer boundary, 400 interval sequences, nonfinite rejection, zero budget, ties and subnormals. Assertions must be enabled. Local CPU timing varies.

XGBoost [documents](https://github.com/dmlc/xgboost/blob/master/doc/parameter.rst) that its distributed ROC AUC can depend on partitioning. We use its integer collective to evaluate an alternative pooled question. AP here is not XGBoost's interpolated AUCPR. This is an independent experiment with AI-generated code, analysis and text, tested by OpenAI Codex. It has no upstream endorsement or independent human review.
