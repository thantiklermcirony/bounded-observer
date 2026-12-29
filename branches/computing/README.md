# Computing · Which parts of the past still matter?

A moving average should forget a number once it leaves the window. A scheduler should remember a running job when a worker changes capacity. **The next question decides which history has to survive.**

[Run the two examples](memory.py) · [R42 · What a fresh experiment cannot tell you](../../papers/measure-2026-12-24/R42/README.md) · [R326 · Can two readings share a history?](../../papers/relay-2026-12-28b/R326.md) · [Branch contract](../../docs/branch-contract.md)

## Try the failure first

From the repository root, run this standard-library demonstration with Python 3.11 or later.

```sh
python branches/computing/memory.py
```

| Question | What changes | Failure reproduced in the model | Reference check |
|---|---|---|---|
| What is the mean of the last three values, 3, 4 and 5? | Replace two earlier zeros with two copies of 10¹⁹. | A running sum rounded to 53 significant binary digits gives 4 in one history and 0 in the other. | Keeping the active window and an exact integer sum gives 4 both times. All 432 prefix comparisons pass. |
| How many units of resource A are still booked? | Update capacity and add a resource while the same tasks remain active. | Clearing the usage counters loses reservations in 16 of 19 cases. | Preserve existing counters and initialize new ones. All 19 cases match a separate list of tasks through the final release. |

The script models the failure mechanisms behind [Bottleneck #646](https://github.com/pydata/bottleneck/pull/646) and [Dask Distributed #9466](https://github.com/dask/distributed/pull/9466). It simulates rounding with integer and rational arithmetic. Its exact window and reservation ledger are small reference implementations. The upstream projects use their own algorithms and test suites.

## What can be proved from the question alone?

Let `R(h)` be the record kept after history `h`. Fix a set of future commands, including an immediate query. For each command sequence `u`, specify the correct answer `D(h,u)`. Include a rejection outcome if a command is invalid.

**[P] A deterministic reader can answer from the record exactly when every pair of histories with the same record gives the same answer to every permitted sequence.** Necessity follows because the reader gets the same input. For sufficiency, assign each reachable record the common answer for each sequence. This familiar factorization criterion establishes existence. Runtime and storage costs need separate arguments.

A sharp memory count follows for exact means over a full window of width `w` with `q` possible values including zero. Allow a reading now and after every append. Multiply each mean by `w` to get the active sum. Append zero repeatedly. Subtracting successive sums recovers each departed value in order, with final sum zero. All `q^w` ordered windows therefore require distinct states. Keeping the ordered window attains the bound. With values 0, 1 and 2 at width three, there are **seven current means and 27 distinguishable histories**. The script enumerates them.

The reservation example allows only count queries and valid updates to a pool of interchangeable units. At a fixed capacity `c`, the `c+1` possible counts already give different answers and suffice for that task. Checking which named task may release a reservation would require further information. Both models count update steps. The window width normalizes the mean, while the ledger reports counts directly.

[R42](../../papers/measure-2026-12-24/R42/README.md) shows how an intervening operation with retained memory can distinguish two quantum devices that agree on every fresh, uninterrupted experiment in its model. Here the practical transfer is a test design. Hold the requested answer fixed and vary irrelevant history. Then hold the summary fixed and vary the next operation. A single disagreement with the specified reference defeats the proposed summary. These software examples give no physical confirmation of the quantum model or the wider theory.

## Computational Sufficiency · what can software safely forget?

Run `python branches/computing/distinguish.py` from the repository root. The [checker](distinguish.py) takes two states, a reading and named operations. It tries the shortest command sequences first. Give it counts 1 and 2 and the question “is this key present?”. With insertions alone they agree. Permit deletion and the checker returns a single instruction, `delete`. Starting at 2 and 3 takes two deletions. The current answer alone cannot distinguish these cases.

Try a different memory policy. If a threshold is 1 and two deletions remain, store 0, 1, 2 or “3 and above”. Reduce the cap when spending a deletion. The script compares this policy with a small reference machine, across thresholds 1 through 5 and deletion budgets 0 through 5. It checks **7,590 state pairs and 16,445 updates or merges**. The remaining budget is supplied separately. The reference graph counts up to 22. Agreement here is a finite software check. Changing the question to “how many?” immediately breaks the four-state example.

The search implements classical [state distinguishability](https://www.cs.ucdavis.edu/~rogaway/classes/220/winter06/minimize.pdf). It requires a finite reachable graph, deterministic operations and a complete definition of visible outputs, including any observable error. An empty sequence means the current answers already differ. No separating sequence means the reachable pair graph was exhausted.

| Use in a real program | Regression or saving to check |
|---|---|
| Keep a distinction | [aiocache #1109](https://github.com/aio-libs/aiocache/pull/1109) fetches distinct keys once and restores the requested order, repetitions and misses. |
| Discard a distinction | [SHAP #5504](https://github.com/shap/shap/pull/5504) omits inactive features from error history and restores zeros at their original positions. In a two-output test with 6,000 features, two varying and 500 permutations, this array fell from 96 MB to 32 KB. |
| Test the boundary | [Hist #824](https://github.com/scikit-hep/hist/pull/824) carries the small probability in the tail directly. Rounding its complement to one had turned a finite upper limit into infinity. |

These are local checks on proposed changes. The dated submission ledger below remains a snapshot of its stated time.

## Public proposals · 30 December 2026

At 07:16 AEDT, [the public GitHub search](https://github.com/search?type=pullrequests&q=is%3Apr+author%3Athantiklermcirony+is%3Apublic+-user%3Athantiklermcirony+created%3A2026-12-22T13%3A00%3A00Z..2026-12-29T20%3A16%3A49Z) returned **25 open pull requests across 21 outside repositories** for 23–30 December in Melbourne. Thirteen were standard submissions and twelve were drafts. None had merged. The search is live. The table records the dated check and excludes issue comments, earlier submissions and the author's own repositories.

All 25 descriptions disclose AI involvement. **Draft** marks submissions awaiting human review, including four explicitly labelled unsupervised by Dask projects. **Open** marks the other proposals. Neither status establishes endorsement. Test results below come from the linked submissions. They cover different environments, including partial builds and simulations. Review discussions, contribution agreements, CI and any eventual adoption belong to the individual projects.

### When should past work affect the next answer?

| Proposal | Test and reported result | Scope and credit |
|---|---|---|
| [Bottleneck #646](https://github.com/pydata/bottleneck/pull/646) · Open | Remove large values from a rolling window. Four regressions pass after adapting block sums to floating means. | The [moving-sum approach](https://github.com/pydata/bottleneck/pull/629) predates this work. Local timings show a slowdown. Overflow inside the current window remains possible. |
| [Dask Distributed #9466](https://github.com/dask/distributed/pull/9466) · Draft | Hold a reservation while varying capacity. Three scheduler cases preserve it through the update and clear it on release. | A narrow accounting step toward [#9108](https://github.com/dask/distributed/issues/9108). Admission policy remains separate. |
| [StatsForecast #1401](https://github.com/Nixtla/statsforecast/pull/1401) · Open | Replace the series after fitting. Twelve cases catch stale forecasts or indexing errors. Invalidating the old fit makes prediction require a refit. | Extends [earlier cache invalidation](https://github.com/Nixtla/statsforecast/pull/1319). Tested with current core code and released dependencies. |
| [NumExpr #592](https://github.com/pydata/numexpr/pull/592) · Open | Prefill the output with a marker and check every value after successive parallel jobs. Let the initiating thread reset the work marker once. | The [reporter's compiler diagnosis](https://github.com/pydata/numexpr/issues/591) concerns Windows. Both versions passed the Linux stress check, leaving the affected compiler unverified. |
| [Transformers #52451](https://github.com/huggingface/transformers/pull/52451) · Open | Feed a DeepSeek-V4 fixture the same prefix together and in cached chunks. Forwarding the deterministic flag to the stable sorter removed two differing token choices. | Follows the [prior tie analysis](https://github.com/huggingface/transformers/pull/51202#issuecomment-7259054092). Direct model calls on CPU only. Production incidence is unknown. |
| [Grafana Mimir #17891](https://github.com/grafana/mimir/pull/17891) · Open, documentation | Compare mixed sample groups with sharding and result caching bypassed. A query fixture matched unsharded values and warnings across six layouts. | Diagnostic guidance for [#11056](https://github.com/grafana/mimir/issues/11056). The engine issue remains. No live-cluster run. |

### Which distinctions must survive numerical conversion?

| Proposal | Test and reported result | Scope and credit |
|---|---|---|
| [Qibo #2181](https://github.com/qiboteam/qibo/pull/2181) · Open | On state 1, measuring Z, −Z and 2Z should give −1, +1 and −2. Correcting each parity before applying its coefficient recovers all three. | Uses [van den Berg et al.](https://arxiv.org/abs/2012.09738) and addresses [#2179](https://github.com/qiboteam/qibo/issues/2179). Simulator tests with a single terminal measurement. |
| [TorchMetrics #3866](https://github.com/Lightning-AI/torchmetrics/pull/3866) · Open | Swap memory layouts between classes of identical logits. On an affected CPU, AUROC changed between 0 and 1. Making the sigmoid input contiguous restored 0.5. | [Reproducer](https://github.com/Lightning-AI/torchmetrics/issues/3865). Hardware sensitive, potentially one extra copy. No GPU or distributed test. |
| [TorchMetrics #3873](https://github.com/Lightning-AI/torchmetrics/pull/3873) · Open | Permute tied labels and count one inversion among 268,435,456 pairs. Integer pair counting retains the rare error and matches all 216 enumerated three-label cases. | Follows [#3519](https://github.com/Lightning-AI/torchmetrics/issues/3519). A tie counts as an error for this loss. CPU checks only. |
| [Evaluate #958](https://github.com/huggingface/evaluate/pull/958) · Open | Lowercase a dotted capital İ before fixing the string width. An expanding character can otherwise erase the next letter or let another answer affect the score. Four regressions pass. | Credits the [related evaluation fix](https://github.com/EleutherAI/lm-evaluation-harness/pull/4624). A separate NumPy output-format test still fails on one version. |
| [tidypredict #451](https://github.com/tidymodels/tidypredict/pull/451) · Draft | Compare translated split decisions with an actual float32 cast just beside a tie. Correct double spacing removed 50,202 disagreements in 1,005,560 targeted probes. | Refines the existing midpoint method. WebR helper tests retained overflow warnings. Extreme overflow handling remains outside scope. |
| [BoTorch #3642](https://github.com/meta-pytorch/botorch/pull/3642) · Open | Improve the sum across restarts while damaging the best candidate. Keeping each better starting point safeguards the maximum in the specified fallback. | Implements the [reporter's suggestion](https://github.com/meta-pytorch/botorch/issues/3570) for independent deterministic, unconstrained batches without fixed features. Costs another evaluation. |

### Where does each value belong?

| Proposal | Test and reported result | Scope and credit |
|---|---|---|
| [OQuPy #175](https://github.com/tempoCollaboration/OQuPy/pull/175) · Open | Repeat, omit and permute tensor axes. Sparse index assignment matched the earlier loop on 3,584 additional inputs and layouts. | Addresses the [general helper request](https://github.com/tempoCollaboration/OQuPy/issues/128). Timing applies to the helper alone. |
| [PyWavelets #931](https://github.com/PyWavelets/pywt/pull/931) · Open, demo | Add all contributions reflected onto a boundary sample. The adjoint passes 320 inner-product checks and 32 dense transpose comparisons. | [Requested example](https://github.com/PyWavelets/pywt/issues/472) using the established [Folberth–Becker principle](https://doi.org/10.1109/MSP.2016.2594277). Standalone demo with no API change. |
| [h5py #3084](https://github.com/h5py/h5py/pull/3084) · Open | A repeated two-value block with stride three visits 1, 2, 4, 5, 7, 8. Preserving the block geometry matched NumPy in 1,435 broadcast assignments. | Builds on the [earlier geometry discussion](https://github.com/h5py/h5py/issues/1561). Tested Python selection files with an existing compiled extension. |
| [Dask #13002](https://github.com/dask/dask/pull/13002) · Draft, warning | Pass a partitioned table by keyword. Four cases check the warning that each callback gets the full collection. | Follows [#8308](https://github.com/dask/dask/issues/8308). Preserves current values. Alignment and serialization remain separate issues. |
| [Dask #13003](https://github.com/dask/dask/pull/13003) · Draft | Apply a 2 × 3 Boolean selector to a 2 × 3 × 4 array. Compare all trailing entries with NumPy across layouts. All 32 new checks pass. | Scalar assignment with ordinary arrays and intermediate mask rank. Masked arrays are excluded. |
| [Dask #13004](https://github.com/dask/dask/pull/13004) · Draft | Select no entries and check whether missing values stay hidden. All 51 new cases pass using a mask-preserving assignment path. | Full-rank Boolean scalar assignment with NumPy-backed masks. Related reports cover [mask preservation](https://github.com/dask/dask/issues/9759) and [hardened masks](https://github.com/dask/dask/issues/9026). |

### What should survive a change of batch, storage or precision?

| Proposal | Test and reported result | Scope and credit |
|---|---|---|
| [DiskCache #417](https://github.com/grantjenks/python-diskcache/pull/417) · Draft | Cache a NaN and check it survives a second read. Four reported failures before the change, 183 tests passed after. | Built-in float NaNs. Older NULLs cannot be interpreted retrospectively. |
| [Streamz #512](https://github.com/python-streamz/streamz/pull/512) · Draft | The same ordered stream ends at 100 or 110 when batched differently. The proposed endpoint rule matched 12,096 prefix checks against pandas. | Nanosecond timestamp windows. See [earlier discussion](https://github.com/python-streamz/streamz/issues/360). |
| [Streamz #513](https://github.com/python-streamz/streamz/pull/513) · Draft | Compare retained history after many batches. One expanding-sum checkpoint fell from just over 4 MB to 701 bytes. | The accumulator suffices for that operation. Categories and explicit history requests need separate treatment. |
| [SHAP #5504](https://github.com/shap/shap/pull/5504) · Draft | Keep permutation errors for varying features and restore zeros elsewhere. The reported example reduced history from 96 MB to 32 KB. | [Example #5503](https://github.com/shap/shap/issues/5503). Constant rows are outside this change. |
| [Hist #824](https://github.com/scikit-hep/hist/pull/824) · Draft | At the largest double below one, a rounded probability can erase a positive tail. Direct tail evaluation passed all 23 reported interval tests. | Analytic zero-event and zero-success comparisons. The weighted empty-bin convention is unchanged. |
| [Graphite #2936](https://github.com/graphite-project/graphite-web/pull/2936) · Draft | Check the spread of two nearby large numbers and a flat window after a spike. The proposed changes passed 389 function tests. | Recovery from cancellation uses a heuristic threshold. |
| [aiocache #1109](https://github.com/aio-libs/aiocache/pull/1109) · Draft | Request the same key twice with a missing key between. Check order and decoding. The draft reports 315 isolated unit tests passed. | The in-memory checks still need confirmation against a live service. |

## Eleven further contributions in existing discussions

These are public comments on work already in progress. They include counterexamples, calculations and alternative implementations. They are counted separately from the 25 pull requests above. The links lead to the original discussions, where the version, test and earlier contributors can be checked.

| Public discussion | Question the contribution addresses |
|---|---|
| [joblib/joblib #1868](https://github.com/joblib/joblib/pull/1868#issuecomment-8165343738) | Do zero-dimensional arrays with different values remain distinct in the cache? |
| [shap/shap #5203](https://github.com/shap/shap/pull/5203#issuecomment-8165372629) | Do grouped explanations conserve the contributions of repeated feature names? |
| [duckdb/duckdb #30706](https://github.com/duckdb/duckdb/issues/30706#issuecomment-8165911392) | Do permutations of three join roles keep the same projected answers? |
| [microsoft/onnxruntime #34926](https://github.com/microsoft/onnxruntime/issues/34926#issuecomment-8192729784) | How far can the probabilities move if a scale is applied on the other side of a bias term? The example uses a sharp bound from [Cohen and Fausti](https://arxiv.org/abs/2309.02413). |
| [openxla/xla #56267](https://github.com/openxla/xla/issues/56267#issuecomment-8192955690) | Does rounding a constant agree with rounding a runtime input across all finite binary16 patterns? |
| [duckdb/duckdb #30738](https://github.com/duckdb/duckdb/issues/30738#issuecomment-8194509080) | Can a filter include a row which its predicate excludes? |
| [cvxpy/cvxpy #3837](https://github.com/cvxpy/cvxpy/pull/3837#issuecomment-8182083785) | Can one batched reduction preserve the contraction axis and all output positions? |
| [facebookresearch/faiss #6005](https://github.com/facebookresearch/faiss/pull/6005#issuecomment-8182548018) | Can the best individual ratios determine the best aggregate ratio after the denominators are discarded? |
| [scikit-hep/boost-histogram #1225](https://github.com/scikit-hep/boost-histogram/issues/1225#issuecomment-8183129299) | Can two identical stored bin summaries require different merged means? |
| [h5py/h5py #2536](https://github.com/h5py/h5py/issues/2536#issuecomment-8183242132) | When can a regularly spaced index list be represented by a single selection? |
| [grafana/mimir #11056](https://github.com/grafana/mimir/issues/11056#issuecomment-8139730041) | Can the same values and warning require opposite alert decisions after aggregation? |

The histogram and alert examples make a particularly strong test. Exhibit two histories with the same retained record and different required answers. Any procedure receiving only that record gives the same answer on both, so it must fail on at least one. To repair it, identify what was lost at the point of aggregation and check the proposed extra information against a fresh example.

## How to challenge a result

Choose a linked proposal, pin its base and proposed revisions, and run the same regression on both in the reported environment. Change one factor such as stride, window length or partition count and compare with a separate reference. Record any disagreement, including a failure to reproduce the original defect. For a speed claim, measure the same workload and account for extra copying and storage.

[Project map](../../docs/project-structure.md) · [Scientific AI and retained evidence](../scientific-ai/README.md) · [Programme overview](../../docs/programme-overview.md)
