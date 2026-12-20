# Why binary balancing reversed the second half

A previous circuit with ideal one probability 0.75 or 1 receives the same high label. Equalising the number of high and low neighbours does not equalise the mix *inside* either group. That mix can have a signed effect on the determinant even when each current setting has the exact same fraction of high predecessors.

This diagnostic uses the same March Brisbane 81 count extract as the main analysis. The suggested explanation arose after observing the reversal. Fitting on the opposite half prevents direct use of test responses to calibrate the shift, but the two halves are not independent confirmation of a prespecified theory.

## Procedure

Use the first 11 jobs to estimate a single slope d between the present fraction of ones and the previous ideal one probability. Centre both within each training job and exact current setting. Fit the baseline contrast b and intercept a to the training setting means after correcting for the average predecessor in that setting. Repeat the calculation in reverse using the last 11 jobs for training.

On each test half, for every current setting, balance the two predecessor bins using their known overall prevalence, just as in the main archive calculation. Apply that weighting to both the outcomes Y and the predecessor's ideal probability h. Call the response table after bin balancing B. Let e be the weighted mean h in each setting minus 0.6, which is the mean ideal probability across the twenty possible predecessor settings. Under the simple linear response model

    E[Y | current s, previous ideal h] = a + b × p(s) + d × (h − 0.6)

the expected table after binary balancing is a + b × p + d × e. Its determinant is the predicted artefact, computed using only test schedules and coefficients from the other half. The baseline table has zero determinant. This is a model for the table of mean responses. Correlations among sampling errors could change the expected value of a sample determinant.

Subtract d × e from B before computing its determinant. A sensitivity estimate uses a slope fitted only from variation inside each training job, setting and high/low group. Independently, directly match the mix of all six ideal predecessor probabilities using their actual frequencies in the design.

| Test jobs | Raw W | Binary W | Predicted binary artefact | W after residual correction | W after six-level matching |
|---|---:|---:|---:|---:|---:|
| First eleven | −30.79 | −18.11 | −13.19 | −5.16 | −3.36 |
| Last eleven | −5.88 | +8.30 | +9.54 | −1.26 | −3.47 |

All values are scaled by 100,000. The predicted artefact is the model's determinant. The corrected W uses measured responses after subtracting the modelled residual from each cell. The determinant is nonlinear, so these two results need not add exactly to the observed binary W.

The opposite-half slopes for the two rows are 0.04727 and 0.04656. Slopes fitted within bins yield corrected values −4.73 and −1.28. Grouping the ties with high instead of low changes the late-half predicted artefact from +9.54 to −5.63 and its measured bin-balanced determinant from +8.30 to −8.52. The corresponding late-half residual-corrected W is −2.59. This supports a binning explanation for the reversal. It leaves other effects unresolved.

## Reproduction

Run `python -B inspect81.py PATH` with PATH pointing to the supplied blind_runs.json. Only Python and NumPy are required. This script computes the six ideal levels using four noiseless Bloch rotations, then the augmented 5×5 determinant and twenty cofactors as signed minors. If ../main/geometry_jobs.csv is present it verifies the per-job witnesses, three schedule scores and both halves of the cross-fitted forecasts against that calculation. It writes imbalance.csv. In the CSV, strict means ties are low and inclusive means ties are high. Both use ideal probabilities as predictors, with no access to the individual measured predecessor bit.

Count extract credited to T. Rybotycki, T. Białecki, J. Batle, J. Tworzydło and A. Bednorz, [Zenodo v7](https://doi.org/10.5281/zenodo.21775462), CC BY 4.0. The code reads only the supplied extract.
