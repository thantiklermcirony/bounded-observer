# March Brisbane qubit 81 • what uncertainty belongs to the 72%?

**The calculation reproduces exactly on the archived counts. How much improvement to expect across other jobs is uncertain.** This is a retrospective investigation of a selected qubit. All witnesses and changes below are W × 100,000. For example, −18.19 means a determinant of approximately −0.0001819.

## What was estimated

Use the 22 March jobs from the supplied blind_runs.json, array order, 200 listed positions each. For each current setting s, the raw response is the mean zero fraction. For the adjusted response, average the zero fraction separately among high and low neighbours and give their two means weight ½ each. High means ideal probability of one strictly above ½, settings 2, 3, 7, 8, 10, 11, 14, 15, 16, 19. Tie settings are low. The primary prior uses the row immediately before, wrapping the end of each list around to its start. The next control is its mirror. Listed adjacency is a hypothesis about hardware order. A balanced reweighting describes this archive under common mixture weights. No hardware intervention has been observed.

The test table has four rows of five settings in the archive's order, augmented by a fifth row of ones. Replacing probabilities of zero by probabilities of one subtracts each response row from the constant row, so the determinant is unchanged. For speed we subtract the final column from the first four and evaluate the resulting 4×4 determinant. An independent exact check uses all 120 terms of the original 5×5 determinant with rational arithmetic, recorded in rational.csv.

## Full pooled calculation

| Statistic | Estimate | Fixed-shot SE | Job bootstrap SE | Middle 95% of job resamples |
|---|---:|---:|---:|---:|
| Raw | −18.19 | 2.55 | 8.68 | −35.61 to −1.63 |
| Prior balanced | −5.07 | 2.55 | 4.94 | −15.06 to +4.27 |
| Next balanced | −17.94 | 2.56 | 9.03 | −35.95 to −0.67 |
| Prior minus raw, signed | +13.12 | 0.19 | 6.84 | −0.88 to +25.84 |
| Prior minus next, signed | +12.87 | 0.24 | 7.02 | −1.51 to +25.88 |
| Reduction in magnitude versus raw | +13.12 | — | 7.02 | −1.46 to +25.70 |
| Reduction in magnitude versus next | +12.87 | — | 7.18 | −1.83 to +25.77 |

The magnitude drops by 72.1% with the prior and by 1.35% with the next row in the full archive. Some resamples have a raw value close to zero, so relative reductions can be extremely unstable. Report absolute changes alongside the percentage. The signed shift and magnitude reduction agree here because all three estimates are negative. They differ in other samples.

**Fixed-shot SE** conditions on the exact allocation of positions and underlying probabilities. It assumes independent Bernoulli shots at each position, an assumption that could easily fail in these experiments. At each position the zero fraction p has estimated variance p(1−p)/(10,000−1). The derivative of the determinant with respect to that fraction is its setting cofactor multiplied by its weight in that setting. For two estimators multiply their derivatives at each position, multiply by that position's estimated variance and sum. This gives their first-order covariance. The estimated raw–prior correlation is 0.997 under this model. Treating them as independent would misstate the uncertainty. This model describes counting precision at the given positions only.

**Job bootstrap SE** uses 100,000 draws of 22 jobs with replacement. Each draw keeps the raw, prior and next data paired and recomputes the pools, denominators and determinants. The estimated raw–prior correlation is 0.617. Each entire schedule and its measured outcomes travel together, so this includes changes in schedule mix, hardware and other job effects along with counting noise. Interpreting the percentile ranges as uncertainty for new jobs requires similarly distributed independent jobs. There are only 22 here. Selection of the qubit and analytical choices are outside the intervals. Bootstrap signs are descriptive frequencies, not calibrated null probabilities. Delete-one jackknife and circular blocks of length 2, 4 and 6 are in errors.csv and resampling.csv. Blocks use adjacent stored jobs and wrap around, then truncate to 22. Chronological order is unverified. The reduction in magnitude spans zero for every block length at the central 95% level.

## Stability and failures

- Stored first half goes from −30.79 to −18.11. The second goes from −5.88 to +8.30, farther from zero. In both halves the signed shift is positive.
- Enumerating all 352,716 unordered partitions into two groups of eleven, both halves shrink in magnitude in 90.83% of splits. These overlapping subsets reuse the same evidence. They are neither prospective forecasts nor independent replications.
- Deleting any one, two, three or four jobs, then recomputing pooled weights, always shrinks the magnitude. The first reversals occur in 2 of 26,334 possible five-job deletions. The smallest improvement among the 7,315 four-job deletions is 2.70. The observed reduction is distributed across several jobs.
- Within-job balancing encounters one absent cell. In stored job 13, setting 7 has ten high predecessors and no low predecessor. All other jobs permit direct comparisons in both directions. On the 21 complete jobs, W of the averaged job tables shifts from −20.43 to −6.80, or −20.46 with the next control. Pooling these same jobs before balancing gives −6.15 with the prior. The primary pooled calculation on all 22 jobs has all required cells.
- An exact sensitivity calculation retains job 13. Give its unobserved low-predecessor cell an arbitrary zero fraction u in [0,1]. Holding everything else fixed, W of the 22 averaged within-job tables equals −23.0800 + 45.2897u by determinant linearity in that cell. It shrinks relative to raw for 0.1080 < u < 0.9112, using rounded thresholds. Other jobs' observed zero fractions in that cell range from 0.357175 to 0.388333, which would imply −6.90 to −5.49 if that range transferred. The missing cell is not identified without such an assumption.

## Exploratory follow-up on variability

Within each complete job separately, use the same zero-fraction reweighting, then evaluate that job's determinant. These per-job summaries answer a different question from evaluating the determinant of pooled probabilities. They were selected after examining the pooled result.

| Across 21 complete jobs | Raw | Prior | Next | Paired reduction, raw vs prior, middle 95% of job draws |
|---|---:|---:|---:|---:|
| Mean absolute W | 33.83 | 22.42 | 36.29 | +0.74 to +22.48 |
| Root mean squared W | 45.25 | 26.27 | 47.81 | +6.46 to +29.39 |
| Sample standard deviation of W | 41.32 | 26.01 | 44.34 | +1.74 to +26.61 |

Only 11 of 21 individual jobs improved in absolute value. Large improvements have a disproportionate influence on the means. The estimated independent-shot contribution to job scatter, expressed as the square root of the average first-order variance, rises slightly from 12.02 to 12.60 under prior balancing. Considerable variability remains. Variation in calibration, imperfections in the binary history model or temporally correlated measurement noise could all contribute. The job-level numbers cannot establish a cause.

## Replay

Run both scripts in this folder with Python 3 and NumPy. Give the supplied blind_runs.json path as the only argument to each. The code checks the original Git blob digest before use. Neither script downloads files or calls the main forecast code. Results are written beside the scripts.

    python -B precision.py ../../circuits/inputs/blind_runs.json
    python -B extensions.py ../../circuits/inputs/blind_runs.json

The scripts use the count extract credited to T. Rybotycki, T. Białecki, J. Batle, J. Tworzydło and A. Bednorz, [Zenodo v7](https://doi.org/10.5281/zenodo.21775462), CC BY 4.0, via the [pinned public derivative](https://github.com/thantiklermcirony/bounded-observer/tree/4753353cbbaead0b7f61842c146f1b14f03e9bf1/papers/one-law-2026-12-17/patterns). These are new summaries. Raw acquisition files, hardware timelines and shot pairing were unavailable.

Output files include rational.csv for exact arithmetic, resampling.csv for bootstrap and subset distributions, covariance.csv and errors.csv for paired uncertainties, splits.csv and split_pairs.csv for split results, complete_jobs.csv and jobs_summary.csv for within-job standardisation. extensions.py adds delete_many.csv, missing.csv and variability.csv. Variances and covariances are in squared reporting units. Scripts use NumPy seeded generators. Small numerical or Monte Carlo differences are possible with other versions.
