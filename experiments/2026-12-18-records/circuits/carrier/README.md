# Can the preceding recorded bit carry all the history?

**The two claims differ.** The twenty immediate predecessor settings show no clear reproducible departure from a linear relation through the preceding fraction of ones. A stronger model says that the previous measured bit alone carries *all* earlier history. In Torino and March Brisbane the setting two positions back leaves a repeatable discrepancy under that model. This is a conditional diagnostic on published lists. It cannot identify what carried the signal.

## Why counts suffice for one test

Let X be programmed setting, R a binary readout, and Y the reported fraction of ones. Fix one qubit and current setting c. If the probability of a one depends on history only through the last measured bit, the two conditional probabilities can be written a and a+b. With correctly aligned passes and common transition probabilities the mean obeys

    E[Y_t | list] = a + b E[Y_(t−1) | list].

The intercept may vary by job, or by block in the block analysis. The slope may differ for every qubit and current setting. The main test holds it fixed across jobs. Additivity follows by averaging the two cases. The converse fails. For example, two separate half-one marginals can come from all equal pairs or all opposite pairs. The files do not tell us the joint shot sequence.

Rather than regressing one noisy count on another, use two contrasts of programmed settings. Within each job, qubit, current setting and optional time block, subtract means from Y and from its lagged value. Compute the following sums of each centred response times a setting function, scaled by 20 divided by the number of interior positions.

| Setting function | Current response | Previous response |
|---|---|---|
| Standardised ideal probability one slot back | U | V |
| Probe of interest | A | B |

The ideal score uses the programmed angles in carrier.py. It supplies a weighting function. It need not equal the actual readout probability. Cell by cell the model implies E[U] = b E[V] and E[A] = b E[B]. Thus

    D = average over ordered distinct jobs i,j of (Aᵢ Vⱼ − Bᵢ Uⱼ)

has zero expectation if different jobs have independent count noise conditional on their lists. This construction avoids within-job products of two noisy measurements. Weak instrument cells can have little power. Shared device fluctuations across jobs can bias it. Calendar order, actual execution order, calibration and shot pairing cannot be verified from these files.

## First check

Compute D for each setting indicator at a chosen lag, separately by qubit and present setting. Normalise the first-half vector to unit length and project the second-half vector onto it. Jobs are split in file order. There is no wraparound, and all probes use the same focal slots from third to penultimate. Ratios below divide the projection by its leave-one-test-job-out jackknife scale. They describe stability, without calibrated tail probabilities. Blocks divide each job into four consecutive pieces for local centring. Positive pair counts use consecutive disjoint pairs of second-half jobs, leaving one out if odd.

| Distinct lists | Previous | Two back | Two back with blocks | Next | Positive pairs two back |
|---|---:|---:|---:|---:|---:|
| Torino 40 | −0.34 | 9.85 | 7.92 | 1.27 | 10/10 |
| Garnet 12 | −0.71 | −1.25 | −1.05 | 0.90 | 2/3 |
| Brisbane February 20 | −0.72 | 3.17 | 0.75 | 2.03 | 5/5 |
| Brisbane March 22 | −0.35 | 6.13 | 3.50 | −1.69 | 5/5 |

No stable failure appears in the narrower immediate-setting check. This check only probes contrasts across predecessor settings with the stated centring and schedule assumptions. The lag-two test adds the assumption that earlier history has no separate route. The February result weakens under local centring and alternating-job splits. Pittsburgh repeats one list across 30 jobs and cannot check transfer to other lists. Its diagnostic rows are retained in the CSVs. We omitted the separate one-job Garnet file.

## Follow-up after seeing the first results

Use the standardised ideal score as the probe two places back. Weight cells using first-half mean U, normalised to unit length. For scale divide the weighted D by the same weighted average of Uᵢ Vⱼ on the held-out jobs. This is a ratio of contrasts. A 16.7% ratio does not mean that 16.7% of outcomes or variance are explained.

| Collection | Two back | With blocks | Next control | Within-job two back | Positive jobs |
|---|---:|---:|---:|---:|---:|
| Torino | 16.7% | 17.7% | 0.6% | 17.7% | 20/20 |
| Garnet | 8.0% | 1.0% | 1.9% | 4.9% | 4/6 |
| Brisbane February | 4.4% | 3.8% | −0.4% | 4.4% | 7/10 |
| Brisbane March | 13.7% | 13.5% | −0.1% | 13.6% | 11/11 |

The last two columns form each determinant across the two time sections of one held-out job, omitting the central ten slots, and averaging the two orientations. This allows a different slope in each job if section noises are independent. A gap cannot guarantee independence. Centring within four parts of *each section* retains 20/20 and 11/11 positive signs in Torino and March. Neither signs nor split analyses count as independent confirmations.

## How little could upset the interpretation?

For fixed observed preceding fractions, the weighted determinant is linear in the current responses. Its coefficients cancel any allowed intercept and slope. Its absolute value divided by their sum of absolute values therefore lower-bounds the largest residual required to fit the observed fractions. This particular bound is only 0.000981 in Torino and 0.001253 in March. A single independent binomial fraction from 10,000 trials can have a standard deviation of 0.005. The evidence is the repeated direction across lists, not an impossible individual count.

The synthetic check gives zero up to roundoff for exact one-bit transition means. One linked-binomial simulation gives ratios 0.2% and 1.0% for Torino and March schedules. Adding an artificial baseline varying with the schedule two places back gives 14.6% and 13.8%. This deliberately aligned baseline illustrates nonidentifiability with unrestricted slot effects. It is no evidence of such drift in the actual devices. Long-lived calibration changes, schedule-dependent operation, measurement errors or another state could all matter. The tests are exploratory and conditional on the declared observation model.

## Reproduction

Python 3 and NumPy suffice. Run from this directory with the two supplied count tables. The first command writes scores.csv, the second writes contrast.csv and the third writes check.csv.

```sh
python carrier.py ../inputs
python contrast.py ../inputs
python check.py ../inputs
```

The compressed derivatives credit Rybotycki, Białecki, Batle, Tworzydło and Bednorz, [earlier material](https://doi.org/10.5281/zenodo.17223687) and [later material](https://doi.org/10.5281/zenodo.21775462), CC BY 4.0. This analysis decodes supplied counts and calculates new contrasts. It does not verify original acquisition files.
