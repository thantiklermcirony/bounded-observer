# Did the previous row actually run immediately before this one?

**Cycling through a batch fits IBM’s documentation from both periods. The exact neighbours in these jobs remain unverified.** Call the predictor “previous row in the published list”. A better score in one direction establishes predictive asymmetry in that order. It cannot identify the hardware schedule or the cause on its own.

## What the records establish

- [Rybotycki et al., Scientific Reports, IBM section](https://pmc.ncbi.nlm.nih.gov/articles/PMC12680753/) describe repeating the full sequence once per shot, shuffling within jobs and returning counts per circuit. They specify independent shuffles for Brisbane’s simultaneous qubits in February and March 2024. Torino ran in September 2025. This describes the experiment as the authors understood it.
- [IBM’s 24 January 2024 guide](https://github.com/Qiskit/documentation/blob/faa0ca5c286a14cd55c093accd6b90e27783d636/docs/run/circuit-execution.mdx) illustrates circuits 0–3 in order for each shot in a fixed-rate batch. Its dynamic-rate section discusses adjustable delays. The example supplies no job-specific execution record.
- [IBM’s 7 August 2025 guide](https://github.com/Qiskit/documentation/blob/df8b48dbddafa2654c3032cc0cba9eeabec7b125/docs/guides/repetition-rate-execution.ipynb) and [current guide](https://quantum.cloud.ibm.com/docs/en/ibm-quantum-compute/repetition-rate-execution) describe cycling within batches. Before Torino, IBM already disclaimed guarantees of both execution in submitted block (PUB) order and a single batch per job. Reordering was possible. Whether it happened is unknown. This warning concerns primitive jobs. [Legacy backend.run support ended on 15 October 2024](https://eu-de.quantum.cloud.ibm.com/docs/en/guides/changelog-quantum-compute-service), between collections.
- [Zenodo v7](https://zenodo.org/records/21775462) lists `Job.py`, `Jobmulti.py`, `viv-multi.py`, settings files and results. The original submission scripts were unavailable for this analysis. The submission method, PUB layout, initialisation flag, repetition delay and randomisation options remain unverified. Even recovered code would only establish intended settings.

## How much could a boundary change?

The [published count extracts](https://github.com/thantiklermcirony/bounded-observer/tree/4753353cbbaead0b7f61842c146f1b14f03e9bf1/papers/one-law-2026-12-17/patterns) give 200 circuit rows and 10,000 shots per row for Brisbane and Torino.

* In a repeating A, B, C, D loop, B₂ follows A₂ and A₂ follows D₁. In one uninterrupted 200-row loop only the first execution among 2,000,000 lacks the expected predecessor.
* If **B contiguous chunks** each cycle separately in their original order, at least (200 − B)/200 of the assumed predecessor links survive. Only each chunk’s first row can lose its neighbour. Arbitrary permutations have no such lower bound.
* If all shots of a row run consecutively, only the first can directly follow another row. Under strictly one-execution memory, changing the previous row can shift the expected zero fraction by at most **1/10,000**. This causal bound does not constrain Brier gains, persistence, drift or setting correlations.

## What would settle it?

Even ordered shot strings per circuit permit both interleavings. [IBM’s 2025 Sampler guide](https://github.com/Qiskit/documentation/blob/df8b48dbddafa2654c3032cc0cba9eeabec7b125/docs/guides/monitor-job.ipynb) describes `result.metadata["execution"]["execution_spans"]`. If saved, each span’s `mask(pub_index)` links shots to a time window. Disjoint windows can exclude proposed schedules. Shared or overlapping windows generally leave adjacency unresolved. Exact verification requires a row-to-circuit map and a trusted trace of executed loops, boundaries and permutations.

Without that trace, freeze candidate boundaries before testing new jobs. Compare previous and next predictors on the **same interior rows**. Test boundary rows and the last-to-first link separately. This can discriminate among specified models under their assumptions. Choosing the best ordering on the scored outcomes would invalidate the comparison.
