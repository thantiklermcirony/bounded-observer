# Can the schedule predict a held-out witness?

**Yes, particularly for March Brisbane qubit 81.** A model trained on the first 11 jobs predicts the measured witness in each of the other 11 from the schedule alone. Its mean absolute error is 10.73 in units of 10⁻⁵, compared with 30.63 using the training table alone or 23.00 always predicting zero. The probability that the preceding setting ideally gives a one is more useful than a single high/low bit. This retrospective calculation supports a schedule-dependent contribution. It does not establish that history causes a fixed percentage of the original discrepancy.

## March 81 results

All witness values and errors are multiplied by 100,000. The word “forward” refers to file order. No acquisition times are inferred. The actual held-out witness is computed separately in each job.

| Model and split | Mean absolute error | Root mean squared error | Correlation | Signs correct |
|---|---:|---:|---:|---:|
| Training table, forward | 30.63 | 38.12 | constant | 7/11 |
| Previous bit, forward | 24.85 | 28.79 | .881 | 8/11 |
| Previous probability, forward | 10.73 | 13.92 | .887 | 10/11 |
| Next probability, forward | 31.16 | 38.54 | −.116 | 7/11 |
| Previous probability, reverse | 11.51 | 12.78 | .963 | 11/11 |
| Next probability, reverse | 41.75 | 53.18 | −.594 | 8/11 |

The continuous model improves absolute error in 9 of 11 forward and 8 of 11 reverse jobs. Leaving one job out at a time gives 18 wins in 22 and mean absolute error 11.33 versus 32.45. These checks share data. For forward forecasts, omitting each test job in turn leaves correlation .788 to .930. A single common slope gives 10.83 mean absolute error. When the first position is removed and all training tables and target values are recomputed, mean absolute error is 11.07 versus 30.79.

The model also predicts the ordering of 45 of 55 pairs of held-out jobs. Compared with assuming zero change between jobs, the squared error on differences falls 77.6%. These pairs overlap. In the worked example chosen earlier for the sign check, March job index 17, the model forecasts +55.22 and the observed value is +54.78. This is an illustration picked from the table, not a separate test.

## Forecast and adjustment answer different questions

Let p(s) be the ideal probability of one for each present setting s. For a given qubit let h be the scheduled previous p, or the bit 1[p>0.5] for the coarse model. Each training job has repeated examples of every setting. Subtract the mean y and mean h separately within each training job and setting. Fit by ordinary least squares

    y − mean(y | job,s) ≈ [a + b(1−2p(s))] [h − mean(h | job,s)].

For test job j and setting s the predicted response is

    training mean y(s) + [a + b(1−2p(s))] [mean h(j,s) − training mean h(s)].

Take the determinant of the predicted response table augmented by a row of ones. This gives the forecast before looking at this test job’s outcomes. The constant comparator is the same determinant of the training mean responses alone. The ideal score and slope shape come from earlier archive work. These are exploratory held-out calculations on familiar data. This is not independent replication. Only the initial models and comparisons are in PLAN.md. Zero forecasts, exact permutation enumeration, single-slope, no-wrap and full orientation checks were added after the initial results.

Each job in these four collections has exactly balanced frequencies of present settings. It can still have an excess of one kind of predecessor for a particular present setting. The fitted effect must therefore be applied to each setting separately. A constant additive change to an entire row of a response table would leave the augmented determinant unchanged. Variation in predecessor frequencies across cells matters.

For the secondary model-based adjustment, neutral sets mean h(j,s) equal to its overall list average for every s. The difference between the forecast and that neutral prediction is the fitted distortion for that job. Mean observed W minus this fitted distortion is −1.91 forward and −4.64 reverse for the continuous model, +7.34 and −17.19 for the bit model. These are means of per-job adjusted witnesses. Directly balancing pooled outcome cells before taking a determinant is a different estimator. The sensitivities show why 72% is not a stable physical fraction. The binary model can rank jobs well and still predict the wrong average. A neutral schedule is a model reference and need not correspond to a physically realised ordering.

## Timing and statistical checks

The main model is fitted separately per qubit and collection with no held-out outcomes. The next-position and other lag comparisons refit the same model at other offsets. The past_applied_to_next control reuses the fitted previous slopes and centres the following position at the corresponding training mean for that following position. This differs from the strict reversal test below. The baseline and predicted tables are recomputed for each training set. Reversed halves train on later files. Leave-one-out models overlap and have no assignment p values here.

In the forward continuous comparison, 38 of 41 qubit–collection correlations are positive, 30 have reduced mean squared error and 28 have reduced mean absolute error. Mean correlation is .423, compared with −.046 for the separately fitted next position. With the previous slope applied to the next position it is .159 (nominal p=.00446), so the timing controls are not uniformly null. Forward and reverse schedules use the same transitions in opposite order and their derived predictions can correlate. Accuracy and correlation are different criteria. Several Torino qubits retain large discrepancies even where forecasts improve.

- In scores.csv, p_positive uses 99,999 simulated reassignments of held-out outcome vectors to forecasts. These one-sided tests concern positive Pearson correlation. The family columns multiply Monte Carlo values by 41 for forward continuous only or 738 for both split directions, nine models and 41 pairs, capped at 1. They do not cover previous model selection.
- In checks.csv, exact enumeration for March 81 counts 13,900 of 39,916,800 assignments at least as correlated forward and 55 reverse. These give .000348 and .00000138. A factor of 41 gives .0143 forward, a factor of 738 gives .257 forward. These counts have no Monte Carlo uncertainty. They still require exchangeable test assignments under the sharp null. The reverse case trains on the same jobs that were scored in the forward case. Assignment p values are not probabilities that the mechanism is correct.
- In pooled.csv, one permutation per collection moves all qubits together in each held-out job, preserving cross-qubit dependence. For the joint row, the permutations are independent across collections. Mean correlation is weighted equally across qubit–collection pairs. The 99,999 simulated comparisons use the plus-one correction.
- orientation.py reverses just the test schedules, preserving each first row and every training value and coefficient. The observed job W is unchanged by relabelling its measured rows. The question is whether rerunning a reversed schedule would leave that W unchanged. Under a sharp null of unchanged W and independent, equiprobable orientations, randomly flipping test schedules supplies a reference distribution. Whole-job flips apply to all qubits. Forward March 81 squared loss favours the actual orientation in 10 of 11 jobs, with 4 of 2,048 orientations at least as good (p=.00195). Forward March pooled over its ten qubits favours actual orientation in all 11 jobs (p=.00049). Torino, February and Garnet individually do not clear .05 forward. These tests were chosen after inspection and have no multiplicity correction here.
- Single-qubit orientation mean_gain is mean squared error for the flipped prediction minus that for the actual order, in squared table units. For collection and overall summaries, first divide each qubit’s difference by its own baseline mean squared error and average with equal qubit weight. The All tail uses 99,999 random flips and the plus-one rule. Neither the order tests nor the forecast comparisons establish a particular mechanism, actual physical chronology or a violation of the two-state description.

## Reproduction

Run from this folder with Python 3.12, NumPy and pandas. Supply the directory holding runs_in_order.json and blind_runs.json. Default relative path is ../../circuits/inputs. The two source extracts are credited in the parent data notes.

    python -B transfer.py PATH_TO_INPUTS
    python -B check.py PATH_TO_INPUTS
    python -B orientation.py PATH_TO_INPUTS

The first script outputs scores.csv and jobs.csv. The second independently regroups the data, solves the normal equations, evaluates the full augmented determinant and checks both halves of the main model in all collections, plus the March 81 bit and next controls. Its maximum discrepancy with the saved forecasts was below 10⁻⁸ in reported units. It writes checks.csv and pooled.csv. The final script writes orientation.csv and orientation_jobs.csv. Only the two local count summaries are used. Hardware logs and paired shot strings are absent.
