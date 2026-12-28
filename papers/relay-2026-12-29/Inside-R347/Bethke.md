# A laboratory comparison with a change between two readings

**R347 · Retrospective numerical reading of a published experiment**

[Plotted values](bethke.csv) · [Calculation](bethke.py) · [Output](bethke.txt) · [Extraction](bethke_extract.py)

An experiment already tested a close relative of the question. Can a choice made between two observations change how their answers are correlated? [Fink and Bluhm](https://arxiv.org/abs/1402.0235) proposed the comparison. [Bethke and colleagues](https://doi.org/10.1103/PhysRevLett.125.047701) used electron spins coupled to a nuclear spin bath in a gallium arsenide double quantum dot. Their [Figure 2(b)](https://arxiv.org/pdf/1906.11264v2#page=4) shows the covariance of the outcomes of two Hahn echoes. Between them the researchers held a singlet in one dot, separated the electrons with opposite spins, or used the separated preparation and an exchange pulse halfway through. The pulse changes the order in which the two spin configurations act on the bath. They attributed the changes to the Knight shift.

## The comparison we can make

Suppose a hidden process has an arbitrary joint history, including long memory. Suppose it is independent of the choice of intermediate preparation and cannot be changed by that operation. If the system is reset before the second read, the two outer instruments and their timing are unchanged, and no other channel carries the middle choice forward, the joint probability of the two outer readings is identical for every choice. To see this, fix the hidden history. The outer response law is common by hypothesis. Averaging against the same distribution of histories preserves that equality. In particular the covariance must be common.

The closer control compares just the two separated preparations. The only extra operation there is a pulse, which also introduces a possible direct source of disturbance. This tests a *consequence* of a model with no feedback. The apparatus does not implement a coherent two-path comparison that places a common middle eigenstate on both arms. Its reported covariance cannot be substituted for a phase overlap or a squared commutator.

We recovered the center lines of all three colored curves at 179 common visible delays. The following estimates use the original covariance units.

| Delay in microseconds | Singlet | Separated | Separated with pulse |
|---:|---:|---:|---:|
| 22.30 | 0.06354 | 0.05937 | 0.05951 |
| 25.68 | 0.08410 | 0.05933 | 0.07369 |
| 25.70 | 0.08719 | 0.05962 | 0.07273 |
| 25.72 | 0.08316 | 0.06001 | 0.07132 |

We selected 25.70 after finding the largest three-arm range among the retained vertices. If one value must describe several numbers, the smallest possible maximum absolute discrepancy is half their range. The midpoint of the extremes attains it and the triangle inequality gives the lower bound. Here the discrepancy is at least **0.01378** for the three preparations, or **0.00655** for the two separated preparations alone. Even if the latter two independently use any of the three displayed delays near 25.70, the smallest plotted gap is about 0.01131. This is a discrete sensitivity check. We make no claim about an unsampled delay.

This comparison changes considerably with time. At 22.30 the pulse difference in panel (b) is only 0.00014. Across the retained rows, the singlet is higher than the separated curve in 135 cases and the pulse falls strictly between those two in that order in only 92. The authors discuss variation across runs and a separate scan of pulse amplitude in panels (c,d). We have not pooled those runs.

## Limits and a stronger test

These are covariance estimates digitized from curves. We did not obtain raw trials, tabulated probabilities, a joint sampling distribution or a calibrated upper bound on drift, correlated readout errors and pulse leakage. The effect sizes above are arithmetic properties of plotted centers. They have no assigned confidence level. The comparison cannot exclude a classical environment that responds to the pulse, a timing change, a residual qubit record or changes to the outer measurements. The original experiment predates this study. It supplies an experimental precedent for sensitivity to the intermediate operation and no independent test of the proposed finite-clock theorem.

A directed replication would lock the outer controls, independently randomize the middle operation in time blocks, include a pulse-matched control on a decoupled spectator, log the actual timing, verify the reset on each arm and retain the complete two-outcome tables in every block. Predeclare the primary delay and retain the neighboring delays as checks. The resulting covariance contrast would still address the no-feedback null. A direct test of coherent path overlaps would need a protected phase reference and a different measurement protocol.

## Replay and provenance

Use Python with assertions enabled. Run **python -B bethke.py** from this directory for a standard-library check of the numbers. Optionally use Python 3.12 with pypdf 6.10.0 and **python -B bethke_extract.py PATH_TO_PDF --check** on the unmodified [preprint version 2](https://arxiv.org/pdf/1906.11264v2). Its SHA-256 is 407960b2affef957705b4d61b5e7c182d446f27dd3e27f392ec1e2e79247b026. The article itself is not bundled.

The extractor reads page 4's figure form, calibrates the vector paths against the labeled 22 to 26 microsecond and 0.05 to 0.09 ticks, and keeps interior stroke vertices on a 0.01 microsecond grid within 0.00002 microseconds. This grid allows for a shift of half a typical sample interval in part of the plot. It discards clipping intersections and matches 179 rows from 185 singlet, 191 separated and 183 pulse vertices. No missing reading is interpolated. Nine peak-region estimates are checked against the centers of the corresponding shaded polygons to within 0.000002. This checks graphical extraction only. The statistical meaning of the shading is not needed. Extra digits in the CSV support replay.
