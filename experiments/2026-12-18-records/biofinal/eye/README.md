# Does a pupil take the same time between two diameters after different changes in light?

[Eight follow-ups](../README.md) · [Reproduction and data access](../SOURCES.md)

Three starting light levels lead to a common final light level. A scalar autonomous model with the observed diameter as its state predicts the same travel time between common, ordered marks on a single monotone branch. A delay specific to each start cancels. Compare first crossings on each person's three summary curves. This test addresses the measured response at fixed external screen brightness. The light actually reaching the retina can itself change with pupil diameter.

## Answer in this archive

| Final input, cd/m² | Starts, largest change first | Usable transitions | Median minimum adjustment (range), ms | Tables needing >50 ms | Median relative adjustment |
|---|---|---:|---:|---:|---:|
| 43, constriction | 1, 8, 15 | 387 | 20 (10–70) | 2/10 | 7.42% |
| 1, dilation | 43, 36, 29 | 413 | 117.5 (65–500) | 10/10 | 6.55% |

All 20 measured tables deviate from exact shared passage times. The contrast in milliseconds nearly disappears after dividing each adjustment by that table's median first-to-last passage time. The relative calculation is exploratory. An unknown noise budget limits interpretation. Neither a 2 ms sample spacing nor a 20 ms bin certifies the timing error in a summary curve.

* For the largest compared with the smallest jump, travel between the outer marks took longer for 8 people in constriction, equal time for 1 and less for 1. Median excess was 50 ms. Dilation split 6 longer and 4 shorter, median excess 60 ms. When taking medians of individual crossing times instead, those excesses were 50 and 5 ms.
* Same-condition repeats also vary. Splitting each condition into alternating halves gave measurable comparisons in 26/30 constriction cells and 29/30 dilation cells. Median absolute differences in outer-mark intervals were 40 and 360 ms respectively. Their median two-row timing adjustments were 10 and 105 ms. Smaller halves and different numbers of rows make these descriptive controls, without a calibrated null distribution.
* With each day defining its own marks, 6/9 jointly measured constriction contrasts agree in sign, 2 oppose and 1 ties. Dilation gives 1 agreement, 6 opposites and 2 ties. A tie means a zero on either day.
* As a further exploratory test, freeze marks from day one and require all three day-two baselines to precede the first mark and all three day-two profiles to reach the last. Just 4/10 constriction cases qualify, with 3 agreements and 1 tie. In dilation, 8/10 qualify, with 7 reversals and 1 tie. Swapping days gives 5 agreements and 1 reversal in constriction, 4 reversals and 2 ties in dilation. These reuse the same people and records. The selected six-cycle example below lacks a complete day-specific comparison.
* All ten participants receive **the same sequence within each day**. Direct checks at 770 distinct event positions confirm two schedules across the study. For 43→1 versus 29→1 the mean trial numbers are 30.78 versus 26.54 on day one and 26.88 versus 36.10 on day two, before exclusions. This imbalance reverses sign. Day, trial order, earlier exposure and adaptation are plausible confounders. Reversals do not identify their cause.
* Changing measured diameter within each bin gives another sensitivity measure. At a hypothetical ±0.05 mm allowance with the original marks fixed, 6/10 tables in each direction admit exactly shared intervals on the recorded grid. Median infimum allowances are 0.02450 mm for constriction and 0.04084 mm for dilation. See AMPLITUDE.md for the construction and limits.

These diagnostics provide counterexamples to exact additivity of these processed measurements. They cannot by themselves determine whether true trajectories violate an autonomous model. Curve aggregation, first-hit selection, overshoot, uncertain marks, prior history, gaze and blink selection all matter. No general biological theory or specific additional biological state follows from the result.

## A case ordinary pairwise checks miss

Only 1/20 primary tables required a strictly stronger six-edge than four-edge test. Selected after scoring, one table for the final level of 1 cd/m² had 4, 6 and 10 qualifying repetitions. In milliseconds the first hits were

| Prior cd/m² | 3.38175 mm | 3.73772 mm | 4.09369 mm |
|---:|---:|---:|---:|
| 43 | 929 | 1729 | 2249 |
| 36 | 669 | 1089 | 1749 |
| 29 | 1049 | 1589 | 2509 |

For observed timing T, minimize the largest absolute difference from A(start) + B(mark). A signed sum around any alternating cycle must vanish after correction. With per-entry timing adjustment at most e, an n-edge cycle can absorb at most ne. Every four-edge discrepancy is at most 400 ms, but 1729 + 669 + 2509 − 929 − 1749 − 1589 = 640 ms. Hence e ≥ 320/3 ms, exceeding 100 ms. A rational witness attains this lower bound. The diameter sensitivity threshold for this example is 0.05980 mm. Its six-cycle status is a mathematical illustration selected from the archive.

## Source and measurement

Jonathan D. Coutinho, Jeff Huang, Philippe Lefèvre, Gunnar Blohm and Douglas P. Munoz (2025), [Main Sequence of Human Luminance-evoked Pupil Dynamics](https://doi.org/10.1162/jocn_a_02296), Journal of Cognitive Neuroscience. [Study archive](https://osf.io/vrch6/) and [DataTable.mat](https://osf.io/download/gxfmt/). This is a secondary analysis. The original article addresses a different question. The derived tables and code here omit raw eye recordings.

The source has ten adults, two sessions on separate days, 55 trials per session, eight 5.2 s luminance periods per trial and 500 Hz pupillometry. In our reconstruction 5,669/7,700 transitions have at least one usable eye and 4,403 have both. The selected six transition types yield 800 observations, 3–21 per person and condition. PLAN.md gives the local pre-score choices, which differ from the source paper's processing. The chosen events, marks and analytic outcomes were not externally preregistered.
