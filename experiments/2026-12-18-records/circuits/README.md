# What the previous circuit predicts

18 December 2026 · Bounded Observer · Exploratory analysis of public counts

[Six-page report](The_Previous_Circuit.pdf) · [Worked example on Brisbane qubit 81](Brisbane_81_One_Page.pdf) · [Methods](METHOD.md) · [Execution assumptions](SCHEDULE.md)

In four collections with distinct schedules, knowledge of the preceding listed setting improved the mean binary Brier score in 47 of 47 test jobs. The relative reduction was just 0.0076%. All jobs come from previously studied data. Five of the 41 collection–qubit pairs lost accuracy.

Brisbane qubit 81 showed the same direction of change in two separated groups of target settings. The sign test challenges a restricted model of imperfect initialisation under a fixed readout, unital operations and shared sign assumptions. Fixed allocation and complete binary counts are needed for the reported sampling allowance. The archived totals neither verify physical execution order nor identify the previous outcome of any particular shot.

## Reproduce offline

Run `python -B run_all.py` from this directory in a clean copy. It rewrites the CSVs, text logs, design and synthetic test. Use Python 3.12, NumPy 2.3.5, SciPy 1.17.0 and pandas 2.2.3, or compatible versions. The scripts run offline. The forecast script verifies the exact Git blob identifiers of both inputs before use. Floating results and random-number streams can vary by library version.

| Question | Program or note | Main output |
|---|---|---|
| What is known of IBM execution? | SCHEDULE.md | Historical guides, limitations and chronology |
| Can a scheduled bit predict? | forecast.py | results/job_scores.csv, summary.csv, offsets.csv, qubits.csv, joint_bounds.csv, additional_job.csv |
| Does the last position predict the first? | boundary.py | results/wrap.csv, chunks.csv, drop.csv, first_slot.csv |
| Which history representation works? | shape.py | results/shape.csv, shape_summary.csv |
| How far back is a signal visible? | depth.py | results/depth.csv |
| Does a population-only model fit? | reset.py and envelope.py | results/reset_jobs.csv, envelope.csv |
| Do exact predecessor labels agree? | verification/prior_pairs.py | results/exact_hits.csv and verification_prior_pairs.txt |
| Did a separate implementation agree? | verification/verify.py | results/verification_verify.txt |
| What changes under conditional shuffles? | flanks/NOTE.md | results/flanks_check_local.txt and flanks_flanks.txt |
| Could one measured bit mediate everything? | carrier/README.md | carrier/*.csv and results/carrier_*.txt |
| What should be acquired? | proposal/README.md | proposal/design.csv and pilot.py, no new measured data |

## Input provenance

Public count tables by T. Rybotycki, T. Białecki, J. Batle, J. Tworzydło and A. Bednorz, licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), associated with [Cross-platform certification of the qubit space with a minimal number of parameters](https://doi.org/10.1038/s41598-025-27248-7). Sources credited by the derivatives are [earlier record](https://doi.org/10.5281/zenodo.17223687) and [v7](https://doi.org/10.5281/zenodo.21775462). These two existing reductions keep the per-qubit settings and counts of zeros in list order. They discard the cross-qubit tables. They carry no cross-shot pairing. New analyses decode them, form one fractions and compute contrasts. The original acquisition files and version history were not independently re-extracted here.

Both JSON inputs match the Git blob IDs in the [pinned public repository](https://github.com/thantiklermcirony/bounded-observer/tree/4753353cbbaead0b7f61842c146f1b14f03e9bf1/papers/one-law-2026-12-17/patterns). Preserve line endings for the byte check.

- runs_in_order.json, c71aabaaac11696f34246f1ebc45b131ee0e52fc. Torino 40 and Garnet 12 from the earlier material.
- blind_runs.json, a31125149e91f8f02ed2933783c1b64cfef18434. Brisbane February 20, March 22, Pittsburgh 30 and the additional Garnet job from v7.

The split uses the first half of files in stored order for fitting and the second half for testing. These are retrospective experiments. The same archives were used in the earlier [history and switch analyses](https://github.com/thantiklermcirony/bounded-observer/blob/4753353cbbaead0b7f61842c146f1b14f03e9bf1/papers/one-law-2026-12-17/ONE_LOOP.md). The forecast and sign tests in this directory address a different question from recomputing the dimension witness. They do not determine the physical state space.
