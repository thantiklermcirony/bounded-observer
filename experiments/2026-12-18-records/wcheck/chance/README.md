# Was the 72% change a statistical accident?

These are three different questions. The first asks whether a shift this large is typical if the measured fractions are unrelated to order. The second asks how well the order itself predicts a new job's witness. The third asks how much a random set of lists could move the pooled witness once the history response is accepted. All concern the March Brisbane qubit 81 extract, already selected for investigation. These are exploratory diagnostics on the same archive.

All witness values below are in units of 10⁻⁵. First and last refer to file order. Each 200-row list is treated as a loop. The analysis uses one-fractions. Complementing all probabilities gives the same determinant because four rows change sign after row subtraction. For speed, subtract the fifth column from columns 1–4 and then evaluate the resulting 4 × 4 determinant. Each setting has ten occurrences per list. Each occurrence is one aggregate of 10,000 shots.

## 1. Hold all actual lists fixed

The raw pooled witness was −18.189. Within each target setting, giving equal weight to positions after high and low predecessors changed the result to −5.069. High means ideal one probability strictly above 0.5. Applying the same calculation to the following slot instead gave −17.943. These correspond to signed changes of +13.120 and +0.245.

Shuffle the *measured fractions* across positions with the identical target and job. This preserves the raw pooled witness exactly and all predecessor exposures. Recompute the entire balancing statistic on each draw. Also restrict swaps to shorter consecutive segments, starting at slot 0, to localise possible time trends.

| Segment length | Central 95% of shuffled previous changes | Actual previous change | Two-sided p for next |
|---:|---:|---:|---:|
| 200 | −0.32 to 2.03 | 13.12 | .508 |
| 100 | 1.30 to 3.55 | 13.12 | .424 |
| 50 | 4.14 to 6.24 | 13.12 | .175 |
| 20 | 7.71 to 9.44 | 13.12 | .167 |

None of the 49,999 draws in any of the four previous-position checks reached the observed absolute change or the observed distance from the conditional reference. The one-added Monte Carlo value is .00002, the resolution floor. The two-sided statistic is distance from the change at the expected permuted table. With smaller segments more of the original exposure imbalance remains locked in place, including 1,821 singleton positions at width 20. The reference therefore changes with the segment definition. The permutation test requires exchangeability of measured fractions within each stratum. A slot-dependent drift or other shared process can violate this assumption. It is a test of association with listed order.

## 2. Predict a held-out job's W from its list

For each current setting s, estimate slope b_s by least squares of observed one-fraction on scheduled predecessor score h. First subtract means separately within each training job and setting, from both response and predictor. This allows arbitrary training job × target intercepts. The forecast table for a test job is

    P_s = c_s + b_s (f_s − m)
    c_s = mean training response at s − b_s (mean training f_s − m).

Here f_s is the mean of h over predecessor slots attached to target s in that job, and m is the average of h across the 20 labels. A frozen model uses only the test schedule to predict the determinant. The next control substitutes following scores with the same coefficients. All 11 test jobs enter the Pearson correlation and root mean squared error. The centre baseline is W(c) for every test job.

| Training → test | Score | Previous r | Next r | Centre RMSE | Forecast RMSE | Jobs improved |
|---|---|---:|---:|---:|---:|---:|
| First → last | High bit | .885 | −.173 | 30.97 | 27.88 | 5/11 |
| Last → first | High bit | .926 | −.036 | 61.09 | 33.28 | 7/11 |
| First → last | Continuous ideal | .895 | −.247 | 28.58 | 13.40 | 7/11 |
| Last → first | Continuous ideal | .960 | .224 | 55.10 | 13.26 | 9/11 |

The high bit predicts variation better than it predicts the overall level. For instance the first-half high-bit fit predicts a pooled −29.68 on the last 11 schedules, while the actual pooled value is −5.88. The continuous version predicts −8.30. This sensitivity cautions against treating a single percentage as an underlying law.

For the first-to-last high-bit test, randomly reassigning the eleven list forecasts to the eleven observed job values gives a two-sided p of .00016 under exchangeable assignments. Independently redrawing eleven uniform balanced schedules and comparing absolute correlation with the same observed values gives .00042, under an order-invariant job witness and independent uniform allocation. The latter requires that reallocating schedules would leave the observed job witnesses fixed, a strong sharp null. These figures are conditional on the training fit. The reverse split repeats the same data and is a sensitivity check. The two halves are no substitute for unexamined data. Single-test p values do not adjust for qubit selection or the wider model search.

## 3. Draw new lists with an existing history effect

Simulate independent uniform permutations of ten copies of each setting, preserving the 200-position loop. For each collection of 22 simulated jobs average the predicted tables, then subtract W(c) from the determinant of that average. Hold response coefficients fixed at the pooled estimates. Only the schedules vary. There is no fit uncertainty, drift, measurement noise or other memory in these simulations.

With the high bit, this model assigns a change of −13.18 to the actual lists. Hypothetical random lists give a mean of +0.06 and a central 95% range from −13.77 to +13.84. A change of magnitude at least 13.12 occurs in about **6.22%** of draws. Using continuous ideal probabilities gives a mean of +0.06, a range of −15.31 to +15.47, and a frequency of 9.60%. These are model-based sensitivity calculations, not p values against a history-free device. Their sign convention is raw minus centre, the reverse of section 1.

Uniform shuffling does not produce exactly m in expectation at each target. Conditional on the current label s, the expected score of the preceding slot is (200m − h_s)/199, from sampling without replacement. In random_lists.csv, expected_table_shift uses that expected table. sim_mu averages the nonlinear determinant instead. Entries for 11-job splits use only the opposite half to fit the coefficients. freq_abs_empirical_or_larger always uses the full pooled change of 13.1198 as a common benchmark. freq_abs_actual_or_larger uses the fitted model's own predicted shift for those particular test lists.

## Reproduction

Run from this folder, substituting the correct path to the supplied extract if necessary.

    python -B study.py ../../circuits/inputs/blind_runs.json
    python -B fixed.py ../../circuits/inputs/blind_runs.json
    python -B check.py ../../circuits/inputs/blind_runs.json

The programs require Python and NumPy. Tested with Python 3.12 and NumPy 2.3.5. All calculations are offline. study.py generates test.csv, per_job.csv and random_lists.csv. fixed.py generates fixed.csv. check.py verifies all 352 entries for observed, predicted, future and reference values via direct least squares with separate job intercepts and a full 5 × 5 determinant. Maximum discrepancy was below 3 × 10⁻¹¹ in the reported units. Simulation seeds and draw counts are in the scripts. The labels bit, shared, linear and ties_high respectively denote the strict high bit with separate slopes, strict bit with one common slope, continuous ideal probability with separate slopes, and a non-strict high bit with separate slopes. The code reads only the March entry of the existing [v7](https://doi.org/10.5281/zenodo.21775462) count extract credited to Rybotycki, Białecki, Batle, Tworzydło and Bednorz under CC BY 4.0. It does not verify the original acquisition or executed order.
