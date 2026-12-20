# Which records agree?

## What the paper already establishes

[Rybotycki, Białecki, Batle, Tworzydło and Bednorz, Scientific Reports 15, 43201 (2025)](https://doi.org/10.1038/s41598-025-27248-7) describe the target of the original test. The [authors' PDF](https://arxiv.org/pdf/2404.06792) identifies independence and identical repetition among the assumptions on p. 2. Equation 5 on p. 3 propagates count variance through the determinant using its cofactors. Page 6 distinguishes averaging job determinants (i) from taking the determinant after pooling probabilities (ii). On p. 9 the authors explain why they shuffled the circuits. The March 2024 Brisbane run used 22 jobs, 10 occurrences per target per job and 10,000 shots per occurrence. Table 3 on p. 10 gives −18 ± 2.6 in units of 10⁻⁵ for qubit 81 by both methods.

The paper's nominal error and the empirical spread over jobs answer different questions. The former uses its finite-count model. The latter reflects variation across observed schedules and device conditions as well. Once history matters, the two measures can differ greatly. Similar values for (i) and (ii) alone do not establish that the device has no memory.

## Which version?

The paper cites the [earlier archive](https://doi.org/10.5281/zenodo.17223687). The [v7 index](https://zenodo.org/records/21775462) lists a missing IQM Garnet job and Pittsburgh indexing and job-list changes. Its changelog names no Brisbane correction. It lists MD5 5bab85944a55bc7e40d2adac8ca9895a for results_brisbane_Mar24.zip. This checksum comes from the index. The original ZIP was not independently downloaded for this check.

The offline inputs trace to the [pinned repository](https://github.com/thantiklermcirony/bounded-observer/tree/4753353cbbaead0b7f61842c146f1b14f03e9bf1/papers/one-law-2026-12-17/patterns). The archived counts are by the paper authors, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the repository's [notice](https://github.com/thantiklermcirony/bounded-observer/blob/4753353cbbaead0b7f61842c146f1b14f03e9bf1/papers/one-law-2026-12-17/NOTICE.md) for its aggregation procedure.

- published_tables.json keeps only the March Brisbane probability tables from machines.json (Git blob 24d6d9e6dc2b4937e9b8b13e1cf03b6c8992b053), their source and layout, plus a separate field prior81 containing the qubit 81 row from the repository's blind_results.json. The prior81 field records analysis by the repository, not conclusions from the paper or its data archive.
- Run `python -B trace.py` here. It uses NumPy and the supplied v7-derived blind_runs.json. All 200 March qubit–setting pooled zero counts exactly match the integer totals implied by the earlier table rounded to eight decimals, with 2,200,000 shots per cell. Maximum absolute difference in probability is 4.55 × 10⁻⁹. The two extracts come through the same repository. This comparison can check data totals. It cannot check chronology, shot pairings or independently validate acquisition.

## Prior exploration of the same anomaly

[PREDICTIONS.md](https://github.com/thantiklermcirony/bounded-observer/blob/4753353cbbaead0b7f61842c146f1b14f03e9bf1/papers/one-law-2026-12-17/patterns/PREDICTIONS.md) singled out March qubit 81 for strong history dependence in its post-test discussion. That test had three failed predictions, two passes and two unresolved predictions. Its prediction about reducing the witness concerned Pittsburgh. It was not a preregistration of the present Brisbane reweighting.

The [prior numerical output](https://github.com/thantiklermcirony/bounded-observer/blob/4753353cbbaead0b7f61842c146f1b14f03e9bf1/papers/one-law-2026-12-17/patterns/blind_results.json) already reports a model-based estimate on the same March qubit. The function wiped in past.py estimates a slope for each of three previous settings within each current setting, after centring by job. Predecessor predictors are calibrated from the setting means. Evaluating the fitted model at three zero predictors is an extrapolation. No individual shots were selected and no physical reset occurred. The script here independently reconstructs the point estimate using least squares and the equivalent four-by-four determinant of preparation differences.

| Prior estimate | Value | Reported bootstrap SD |
|---|---:|---:|
| Raw W in units of 10⁻⁵ | −18.189 | 8.578 |
| Three-lag extrapolated W in units of 10⁻⁵ | −2.613 | 6.736 |
| Fractional reduction in percent | 85.64 | 138.45 percentage points |

The prior bootstrap used 300 whole-job draws in blind_test.py. The quoted SDs are read from its archived results. They were not re-estimated in trace.py. A percentage reduction is particularly unstable if a resampled raw witness can approach zero. Equalising a single scheduled high/low predecessor mix asks a different question from the prior extrapolation. Neither constitutes independent confirmation of the other.

## What is still open?

The [IBM execution guide](https://quantum.cloud.ibm.com/docs/en/ibm-quantum-compute/repetition-rate-execution) describes cycling through circuits within batches of primitive jobs and limits on ordering guarantees. It cannot identify the historical submission interface or actual hardware order for these March jobs. The relationship is to the published list until a time-ordered record verifies it.

Current work such as [Brillant et al., preprint 2612.25327 (15 December 2026)](https://arxiv.org/abs/2612.25327) considers slowly changing device conditions as a source of correlated quantum noise. It supplies an alternative class of mechanisms. It does not independently establish which effect occurred here. No independent reproduction of this specific March 81 reweighting was identified in the sources checked.
