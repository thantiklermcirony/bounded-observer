# The Rare Readout After Reset

Research record for Daniel J. Murray · 19 December 2026

Start with **release/The-Rare-Readout-After-Reset.pdf**. The files in this folder are offline numerical checks on existing public hardware data. They include answer tables. They contain no private email and make no connection to a processor.

## The result in context

On a held-out collection of Kingston control circuits, using both the assigned preparation and first readout lowered squared forecast loss by 32.61 millionths relative to the best individual input selected on training data. The planned one-bit selection lost 8.93 millionths. Its sign changed under one of the calibration checks. A rule grouping all first zeros while keeping the two kinds of first ones separate gained 32.34 millionths. This last rule was chosen after seeing results and needs an independent test.

Training and evaluation each involved 81,920 circuit shots, each read on three qubits. There was no fresh device execution, injection of new feedback or timing verification. The circuit prepares the three qubits together. The signal is predictive and can reflect ordinary calibration, preparation, readout or hardware behaviour. There is no demonstration of awareness, nonlocal memory, a new physical law or a reduction in physical error. The existing randomised controller protocol and the source authors' conclusions are unchanged.

## Replay the score from the supplied counts

Use Python 3.11 or newer in the extracted folder. The first command uses the standard library, recomputes all forecast tables in a temporary directory and checks file hashes. The following optional commands rerun individual parts in a working copy. They write the named CSV outputs. PowerShell 7.4+ is needed only to check signatures.

    python check.py
    python score.py cao ibm
    python kingston.py
    python followup.py

The script score.py fits one probability per group on training data. An unseen group is assigned the training mean. Columns n00 to n11 count each pair of predictors in the order 00, 01, 10, 11. Columns y00 to y11 count the target ones within those groups. Read mask, hm, possible and baseline as text to preserve leading zeros. The bit string labels each group with an output symbol. Complement strings are equivalent. Ties among masks go to the lowest binary value. Ties between the two individual inputs go to M. The columns ending in _vs_ compare Brier errors in millionths, positive favouring the first named forecast. The loss columns give actual Brier errors.

Holding the pairwise margins fixed leaves one free integer z, the triple-one count. The four counts of Y=1 become (a+z, b−z, c−z, z) for fixed a, b, c. We enumerate every z for which they are nonnegative and no greater than the corresponding n. The possible column gives every training-optimal mask, including ties. This varies a mathematical table consistent with the margins. It does not posit a physical way to realise every such table.

## Files and provenance

**1. IBM Kingston direct controls.** Máté Róbert, Quantum Space Memory, v0.2.0, null results and erratum, [archived release](https://doi.org/10.5281/zenodo.24350658), [repository and citation metadata](https://github.com/silentnoisehun/quantum-space-memory/tree/ca693358a39271885de4cdfee40d9cdb6a06795c). Upstream declares MIT. This is an independent reanalysis of the two within-circuit controls in each zero_iq campaign, using locally calibrated IQ data. It does not reinterpret the main cross-job question. The two active campaign paths, checks and readout definition are in direct-plan/design.md. We checked 80 distinct B job IDs and 80 distinct file digests. The extraction checks the published release hash. The independent validator repeats the calculations directly on the complex shot arrays.

    python extract_kingston.py path/to/quantum-space-memory-v0.2.0.zip
    python validate_raw.py path/to/extracted-release/measurement_raw
    python delay.py path/to/quantum-space-memory-v0.2.0.zip

The archive file on Zenodo is silentnoisehun/quantum-space-memory-v0.2.0.zip. Use the released ZIP, not a newly built copy of the repository. The two active IQ campaigns are byte-matched to the release. The all-caps B prefix refers to the second job in each archived pair. The source order of the controls is fixed. Use kingston_sources.csv for member digests and calibration errors, kingston_counts.csv for per-job frequencies, kingston_detail.csv for each qubit, kingston_cells.csv for conditioning, kingston_jobs.csv for individual scores and kingston_summary.csv for averages. Train 0 is the principal transfer. The cut is 0.50, with 0.45 and 0.55 as alternatives. The broken-pair expectation preserves H, qubit and job. It shuffles Y relative to M on the evaluation data while leaving predictions unchanged. The extra files and followup.py concern the later three-category rule and decomposition. checked.txt is the separate raw-data calculation.

The 33 completed pairs in the earlier space_memory campaign (quota stop) have separate histograms. delay_jobs.csv and delay_bounds.csv show the bounds within each job and their sum per stratum. They make no assumption about the original pairing. Each per-qubit interval is sharp considered separately. No simultaneous extremum across qubits is assumed. If all twelve aggregate counts are recovered, copy joint_template.csv under a new name, fill only joint_ones and run the command below. Individual job totals and pairwise metadata are not reconstructed.

    python receive.py completed.csv

The prediction in replication/question.md was frozen after the IQ analysis but before receiving any paired delay data. Missing and impossible values are rejected. Keep the original trial files and baselines unchanged.

**2. Cao et al.** [Adaptive thresholding for scalable measurement-based qubit reset](https://arxiv.org/abs/2609.25208), [data and code](https://doi.org/10.5281/zenodo.22719098), CC BY 4.0. Extract the six listed files from upload.zip into one folder. Use cao_sources.csv for file names and SHA-256. We derived counts from the first three within-shot signals. The fixed method uses the scalar IQge_t_single. The pulse sensitivity analysis uses each stored adaptive threshold for H and M only. The target never uses the adaptive threshold. No valid-mask filter was used. The study apparatus already used feedback, so predictive history can reflect the controller.

    python extract_cao.py path/to/upload/data

**3. Samuel Stein.** [Calibration-Conditioned FiLM Decoders, IBM repetition-code datasets](https://doi.org/10.5281/zenodo.20768087), CC BY 4.0. The file 20768087.json contains the subset of the archive manifest needed for integrity checks. Place the three original tar.gz files and this manifest in one folder. Only the three-round snapshots enter these checks.

    python ibm_extract.py --source path/to/archives --out .

The input convention in the [reference decoder](https://github.com/Samuelstein1224/calibration-conditioned-decoding/blob/bbabf3158735d1a91f51a5573a34889446dcb0f7/src/ibm_qec/data/prepare_oneshot.py#L319-L338) follows stored order. The [consolidation script](https://github.com/Samuelstein1224/calibration-conditioned-decoding/blob/bbabf3158735d1a91f51a5573a34889446dcb0f7/scripts/consolidate_data.py#L118-L119) copies the existing file. The original serialisation could not be verified. [IBM's string convention](https://quantum.cloud.ibm.com/docs/en/guides/bit-ordering#strings) is consistent with reversed order if the arrays were made directly from strings. We report both. The raw final-parity comparison in ibm_audit.csv includes unmatched channels. It favours reversed order in 81 of 82 snapshots. Do not infer chronological direction from the score alone. The two Pittsburgh layout exceptions are documented in the extraction script. Reversing within a register may change the physical mapping in the partially matched case. Dropping it preserves both signs.

For studies 2 and 3, *_detail.csv holds channel-level forecasts, *_snapshots.csv averages each snapshot, and *_overview.csv averages snapshots. Train 0 fits on the first half and train 1 on the second. The history variant uses consecutive readouts, the label variant uses initial logical state with the first reading to predict the second. Source formats and circuits differ, so gains across studies are not pooled.

Source extraction uses NumPy. Calculations were run using Python 3.12. Raw third-party datasets are not bundled. The report and tables contain derived aggregates and analysis. Preserve the listed credits on redistribution. Source files for the report are included. Run fig.py using ReportLab if needed, then run pdflatex twice on paper.tex.

## Time records

The four *-stamp folders hold digest receipts for the two retrospective plans, follow-up prediction and release. Use the verify.ps1 file inside each such folder in PowerShell 7.4 or later. Each checks its sibling folder. check.py separately checks the supporting files against the release manifest. The signing root is supplied for inspection and must be trusted separately. Revocation is not checked. Only digests were submitted. Receipts do not establish who designed the work, public registration or true blinding. The plans were recorded after inspecting the public sources. The three-way rule, rare-cell interpretation and job-deletion diagnostics were developed after results.
