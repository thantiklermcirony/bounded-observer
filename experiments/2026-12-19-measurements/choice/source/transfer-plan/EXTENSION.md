# A separate geographic transfer challenge

Written after the 2.20 percentage point Landsat result, before reading the Covertype observation rows. Archive size, digest, UCI description and data dictionary were available. 19 December 2026 in Melbourne.

The exercise tests transfer of the measurement selection procedure to a different task across geographic regions. It cannot test transport of a fitted satellite model. Source J. Blackard, Covertype, UCI, https://doi.org/10.24432/C50K5N. Original archive SHA256 89a975c2457cd48e824238ae43c5a3cb762e42c4b4078d9b44a4514055105f6d.

Use all 581,012 records. Predict the seven-way cover label. Each of the four wilderness areas serves as a separate outer holdout. Use columns 1 to 4. Start with elevation. Choose exactly one of aspect, slope or horizontal distance to hydrology. The four area indicators determine splits only. Do not use any other features. Use raw numeric order for aspect, acknowledging the circular discontinuity. One column has unit cost by design.

Repeat the eight-bin policy and classifiers in the original plan and frozen copy of landsat.py. Use edges fit on the other three areas and the same five training folds by position after excluding the test area, keeping file order. No model changes in response to held-out outcomes. Report all regions, selected features, fixed and adaptive accuracies and paired differences. A demanding portability target is a strict improvement in at least three of four areas AND a mean improvement of at least 1.0 percentage point weighting each area equally. The pooled pixel-weighted difference is secondary. Preserve a miss. No significance claims.

Secondary diagnostic for this task. Can a single threshold bit from the first measurement guide the choice while the classifier still uses the initial bin? Among the seven splits after bins 0 through 6 maximise the out-of-fold training count correct for two actions (one on each side). Allow the same action, favour earlier splits and then lower column numbers. Report differences versus the same fixed baseline. The corresponding retrospective Landsat result, if calculated, is exploratory.

Exact same-scene Landsat success does not imply transfer. Area and class imbalances, latitude-dependent ecology, limited classifier capacity and the chosen cost convention are live alternatives. This plan fixes a test of these policies, not a new physical law.
