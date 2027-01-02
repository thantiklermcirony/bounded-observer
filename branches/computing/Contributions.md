# Software that remembered too much, or too little

**[2 January · Live contribution register](2027-01-02.md)** · 50 open requests in 42 repositories include two new fmdtools fixes. RxPY merged the sequence comparison change. Graphiti adopted the temporal fix through a port. [Run the SMCPy example](weight_recovery.py) with Python 3.11 or later.

**Daniel John Murray · The Bounded Observer · 1 January 2027**

[Computing index](README.md) · [Research programme](../../README.md) · [All public pull requests](https://github.com/pulls?q=is%3Apr+author%3Athantiklermcirony)

An answer about a past window should not change when a new observation arrives tomorrow. Two readings that look identical may still belong to different physical instants. The first question for a numerical routine is **which changes to the record are allowed to change this answer?**

These tests come from applying that question to real software. Contributions were developed with AI assistance. Test counts are specific to the stated cases. A change to software tests the implementation, not a theory of fundamental physics.

### Five cases you can run

[**Open the five studies**](five-tests/README.md) · [DeepSeek probability bound](five-tests/deepseek/README.md) · [NASA sampling correction](five-tests/nasa/README.md)

An almost constant correction can carry a large part of the mean. An almost impossible token can still be proposed. The [NASA](https://github.com/nasa/MXMCPy/pull/11) and [DeepSeek](https://github.com/deepseek-ai/DeepSpec/pull/102) proposals each preserve something the earlier calculation discounted. The studies also include offline OpenAI and Anthropic SDK examples and a two-row DataFusion SQL workaround.

### A report that led to a merged fix

A local time can occur twice when clocks go back. If serialization forgets which occurrence was intended, two different instants collapse to the same record. [Our fastavro report #974](https://github.com/fastavro/fastavro/issues/974) was closed by [the fix in #977](https://github.com/fastavro/fastavro/pull/977). **GlidedWizard wrote the merged fix.** The contribution here was the report.

### Two contributors repeated the file-reading test

A stream may return fewer bytes than requested while more bytes remain. Programs using file abstractions can silently lose data if the first short read ends the operation. [fsspec #2708](https://github.com/fsspec/filesystem_spec/pull/2708) continues the read and checks for delimiters across boundaries.

* [One contributor](https://github.com/fsspec/filesystem_spec/pull/2708#pullrequestreview-6572888683) used two-byte reads on macOS. The original code disagreed with an uncapped reader 388 times. The proposed revision agreed throughout.
* [Another contributor](https://github.com/fsspec/filesystem_spec/pull/2708#pullrequestreview-6578542029) saw 3,007 discrepancies in 4,000 random cases on main and none in 20,000 checks on a standalone implementation of the rule.

Those are different test sets. The pull request remains open at this snapshot.

### When tomorrow changes yesterday

Consider a rolling mean of width three on the sequence **0, 1, 1, 3**. The final mean is 5/3. Append a missing value, then ask again about the original fourth position. [A reviewer spotted](https://github.com/pydata/bottleneck/pull/646#issuecomment-8245655977) that the first version of our correction could change the final bit of the answer. The block chose division in one case and multiplication by a rounded reciprocal in the other.

[Our revision](https://github.com/pydata/bottleneck/pull/646/commits/abe959918ddaf4add44f15a03c2ad76e9fd28286) uses direct division in both cases. In local tests on Windows, appending a missing value changed **11,696 of 48,128** earlier results on the previous PR branch. It changed **zero** with the revision. All 216 tests passed with one additional expected failure. Division has a throughput cost on some workloads. Rounding within the current window remains possible.

### Who else could use the work?

| People using the software | What can go wrong | Public proposal |
|---|---|---|
| Researchers writing large HDF5 arrays | A repeated slice may put broadcast data into the wrong selection or fail to write. The [issue](https://github.com/h5py/h5py/issues/1561) dates to June 2020. | [h5py #3084](https://github.com/h5py/h5py/pull/3084) |
| People reading multidimensional scientific data | Filling a shorter variable can shift entries across rows. Two serial HDF5 versions were checked locally. | [netCDF-C #3517](https://github.com/Unidata/netcdf-c/pull/3517) |
| Teams comparing model behaviour | Equal scores need consistent tie handling during compression. | [Transformers #52451](https://github.com/huggingface/transformers/pull/52451) |
| Teams explaining predictions | Saving intermediate errors for features that never vary can consume unnecessary memory. | [SHAP #5504](https://github.com/shap/shap/pull/5504) |
| Physicists calculating entanglement | The number of input states is different from the dimension used to select an eigensolver. | [QuSpin #781](https://github.com/QuSpin/QuSpin/pull/781) |
| Analysts extracting time-series features | Rescaling finite samples should preserve energy ratios. Squaring first can erase both ratios. Four extreme-scale examples failed before the change. | [tsfresh #1192](https://github.com/blue-yonder/tsfresh/pull/1192) |
| Developers running background jobs | Delivering a retained successful task twice can replace the original answer or evict a different task. The test covers sequential replay. | [Django Q2 #378](https://github.com/django-q2/django-q2/pull/378) |

These proposals were open when checked. Each linked project controls its own review, testing and release. A repository's popularity cannot tell us how many users encountered a particular defect.

### Public contribution register

This register covers the December 2026 research submissions and four subsequent proposals. It lists 40 submissions to 35 external repositories, including nine drafts. It excludes private experiments, overlapping variants, unrelated earlier work and issue reports. Status is a dated snapshot. Follow each link for the maintainer's current decision.

| Project | Pull request | State at snapshot |
|---|---|---|
| aio-libs/aiocache | [Handle repeated keys and decode values individually in Memcached multi_get](https://github.com/aio-libs/aiocache/pull/1109) | Draft |
| blue-yonder/tsfresh | [Avoid overflow and underflow in energy_ratio_by_chunks](https://github.com/blue-yonder/tsfresh/pull/1192) | Open for review |
| dask/dask | [[unsupervised AI] Warn about unaligned multi-partition keyword arguments](https://github.com/dask/dask/pull/13002) | Draft |
| dask/dask | [[unsupervised AI] Support scalar assignment to Boolean prefix masks](https://github.com/dask/dask/pull/13003) | Draft |
| dask/dask | [[unsupervised AI] Preserve masks on full-rank Boolean scalar assignment](https://github.com/dask/dask/pull/13004) | Draft |
| dask/distributed | [[unsupervised AI] Preserve scheduler resource reservations when capacity changes](https://github.com/dask/distributed/pull/9466) | Draft |
| deepseek-ai/DeepSpec | [Preserve positive probability in draft verification and residual sampling](https://github.com/deepseek-ai/DeepSpec/pull/102) | Open for review |
| django-q2/django-q2 | [Keep an existing success when its task result is delivered again](https://github.com/django-q2/django-q2/pull/378) | Open for review |
| fraunhoferportugal/tsfel | [Retain weak spectral components for narrow floating-point inputs](https://github.com/fraunhoferportugal/tsfel/pull/223) | Open for review |
| fsspec/filesystem_spec | [Continue block and delimiter reads after a short positive read](https://github.com/fsspec/filesystem_spec/pull/2708) | Open for review |
| grafana/mimir | [Docs: Check sharded sums and averages with mixed sample types](https://github.com/grafana/mimir/pull/17891) | Open for review |
| grantjenks/python-diskcache | [Preserve NaN keys and values across SQLite round trips](https://github.com/grantjenks/python-diskcache/pull/417) | Open for review |
| graphite-project/graphite-web | [Keep rolling stdev aligned with the observed window after spikes and consolidation](https://github.com/graphite-project/graphite-web/pull/2936) | Open for review |
| h5py/h5py | [Fix broadcasting writes to MultiBlockSlice selections](https://github.com/h5py/h5py/pull/3084) | Open for review |
| huggingface/evaluate | [Fix Unicode truncation in case-insensitive exact match](https://github.com/huggingface/evaluate/pull/958) | Open for review |
| huggingface/transformers | [[DeepSeek-V4] Forward deterministic tie-breaking to the compression ranker](https://github.com/huggingface/transformers/pull/52451) | Open for review |
| Lightning-AI/torchmetrics | [Preserve binary AUROC ties across CPU input strides](https://github.com/Lightning-AI/torchmetrics/pull/3866) | Open for review |
| Lightning-AI/torchmetrics | [Fix multilabel ranking loss for tied scores and rare errors](https://github.com/Lightning-AI/torchmetrics/pull/3873) | Open for review |
| meta-pytorch/botorch | [Preserve better initial candidates in grouped SciPy fallback](https://github.com/meta-pytorch/botorch/pull/3642) | Open for review |
| mymarilyn/clickhouse-driver | [Preserve timezone-aware instants in NumPy DataFrame inserts](https://github.com/mymarilyn/clickhouse-driver/pull/538) | Draft |
| mymarilyn/clickhouse-driver | [Truncate excess Decimal scale at the storage precision limit](https://github.com/mymarilyn/clickhouse-driver/pull/542) | Draft |
| nasa/MXMCPy | [Preserve every selected MLMC correction within the sample budget](https://github.com/nasa/MXMCPy/pull/11) | Open for review |
| Nixtla/statsforecast | [fix: invalidate fitted models when preparing new data](https://github.com/Nixtla/statsforecast/pull/1401) | Open for review |
| pydata/bottleneck | [Keep floating moving means local to their window](https://github.com/pydata/bottleneck/pull/646) | Open for review |
| pydata/numexpr | [Reset parallel work sentinel in the initiating thread](https://github.com/pydata/numexpr/pull/592) | Open for review |
| pytest-dev/pytest-reportlog | [Write valid JSON Lines for non-finite test properties](https://github.com/pytest-dev/pytest-reportlog/pull/130) | Open for review |
| python-lz4/python-lz4 | [Handle short writes when LZ4FrameFile wraps a file-like object](https://github.com/python-lz4/python-lz4/pull/363) | Open for review |
| python-streamz/streamz | [Keep nanosecond window sums independent of batch boundaries](https://github.com/python-streamz/streamz/pull/512) | Open for review |
| python-streamz/streamz | [Bound retained input history in expanding and rolling aggregations](https://github.com/python-streamz/streamz/pull/513) | Open for review |
| PyWavelets/pywt | [Demonstrate the symmetric-boundary DWT adjoint](https://github.com/PyWavelets/pywt/pull/931) | Open for review |
| qiboteam/qibo | [Preserve observable weights and offsets in randomized readout mitigation](https://github.com/qiboteam/qibo/pull/2181) | Open for review |
| QuSpin/QuSpin | [Select the sparse entropy solver by reduced matrix dimension](https://github.com/QuSpin/QuSpin/pull/781) | Open for review |
| ReactiveX/RxPY | [perf(operators): drain sequence_equal backlogs with a deque](https://github.com/ReactiveX/RxPY/pull/945) | Open for review |
| scikit-hep/hist | [fix: preserve finite upper limits for coverage just below one](https://github.com/scikit-hep/hist/pull/824) | Open for review |
| shap/shap | [ENH: Store PermutationExplainer error history only for varying features](https://github.com/shap/shap/pull/5504) | Open for review |
| sktime/sktime | [[BUG] Restore ARCH forecasts on arch 9 and preserve prediction interval columns](https://github.com/sktime/sktime/pull/12637) | Open for review |
| tempoCollaboration/OQuPy | [Vectorize create_delta for arbitrary index layouts](https://github.com/tempoCollaboration/OQuPy/pull/175) | Open for review |
| tensorcircuit/tensorcircuit-ng | [[WIP] Preserve counts for qudit labels differing only in case](https://github.com/tensorcircuit/tensorcircuit-ng/pull/318) | Draft |
| tidymodels/tidypredict | [Fix one-double overshoot in float32 split boundaries](https://github.com/tidymodels/tidypredict/pull/451) | Draft |
| Unidata/netcdf-c | [Preserve row positions when reading a partially filled unlimited dimension](https://github.com/Unidata/netcdf-c/pull/3517) | Open for review |
