# Would a different split of the same evaluation rows select another model?

**1 January 2027 · Mathematical check.** The recommendation is to publish a reproducible test of model selection under repartitioning. The result depends on which comparisons a worker can see. Binary16 rounding plays no role in the counterexample.

## A 40-row test

Each worker gets ten positives and ten negatives. Model A assigns every positive 1 and every negative 0 on worker one. Its corresponding scores on worker two are 3 and 2. Model B gives nine positives 1, one positive −1 and every negative 0 on each worker. Each worker ranks A first. Pooling reveals that every worker-one positive scored below every worker-two negative under A.

| Statistic | A | B | Preferred |
| --- | ---: | ---: | --- |
| Mean worker ROC AUC | 1 | 9/10 | A |
| Pooled ROC AUC | 3/4 | 9/10 | B |
| Mean worker noninterpolated average precision | 1 | 19/20 | A |
| Pooled average precision | 5/6 | 19/20 | B |

Redistributing alternating rows makes both worker averages agree with the pooled values in this example. The merged histograms agree under both layouts. [Run the check](shards.py) with Python for the rational oracle. Pass the directory containing the study's ranking.py as the first argument to exercise its NumPy merge. The [local transcript](shards.txt) includes this comparison. Exact AUC agreed as a rational. Both floating scores agreed to absolute tolerance 1e−14. This is a constructed possibility, with no measurement of prevalence.

This matters when the objective is a single pooled ranking across workers. A within-site ranking can be a deliberate alternative objective. [XGBoost documents a worker-weighted AUC approximation](https://xgboost.readthedocs.io/en/latest/parameter.html) with partition sensitivity. The [follow-up](XGBOOST.md) ran the ROC AUC experiment on two XGBoost workers. This section uses a rational reference for noninterpolated AP. It makes no claim about XGBoost’s interpolated area under the precision-recall curve. Preserve native score precision. Quantizing float32 scores to half can change the target ordering.

## Prior art and overlap

- [Cormode and Markov, section 4, equation 3](https://arxiv.org/pdf/2210.12526#page=7) give the same class-count AUC formula in a distributed setting. Their general bins can obscure ordering within a bin. Using one bin per numerical score leaves only genuine ties. [Tatti](https://arxiv.org/abs/1902.00632) discusses ordered exact evaluation and sliding-window approximation. The histogram calculation has strong precedent.
- [Scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.average_precision_score.html) gives the noninterpolated AP formula. With ties grouped by score, a recall increment equals the positive count at that level divided by all positives. [TorchMetrics](https://lightning.ai/docs/torchmetrics/stable/classification/average_precision) supports a fixed threshold list for AP. [Revaud et al.](https://openaccess.thecvf.com/content_ICCV_2019/papers/Revaud_Learning_With_Average_Precision_Training_Image_Retrieval_With_a_Listwise_ICCV_2019_paper.pdf#page=4) use soft bins in a differentiable training objective. These are precedents for threshold aggregation with differing targets.
- [Brzezinski and Stefanowski](https://link.springer.com/article/10.1007/s10115-017-1022-8) discuss the growing memory burden of exact stream AUC. [Rank estimation in turnstile streams](https://arxiv.org/abs/2611.28583) treats approximate rank queries with updates. A targeted search found no identical finite-alphabet theorem recovering both histograms from exact one-row future AUC or AP alone. This does not establish priority.
- [Scikit-learn issue 35754](https://github.com/scikit-learn/scikit-learn/issues/35754) already describes the float16 AUC and AP failures and explicitly asks prospective contributors to wait. [PR 35751](https://github.com/scikit-learn/scikit-learn/pull/35751) addresses regression metrics. Searches for PRs mentioning the issue, float16 ranking and float16 roc_auc_score identified no matching ranking repair. Keyword searches can miss related contributions. Leave the issue with its maintainers.

## Why even future AUC alone suffices

Fix positive class totals P and N. Use increasing scores and matrix M with entries 2 for a positive win, 1 for a tie and 0 for a loss. Let W = pᵀMn. Write Δ for second history minus first and use primes for the second. If every one-row future label and score yields identical exact AUC in the two histories, denominators match, so MΔn = −ΔW·1 and MᵀΔp = −ΔW·1. Thus

    ΔW = ΔpᵀMn + p′ᵀMΔn = −(P+N)ΔW.

Hence ΔW = 0, and both count differences vanish by triangularity with unit diagonal. This drops the need to read the present AUC. The same fixed-length information bound follows. The check enumerates all 400 pairs of four-level histograms with three examples per class using future answers only. The reasoning assumes deterministic state and exact answers over every possible one-row continuation. It does not imply a specific dense layout is optimal.
