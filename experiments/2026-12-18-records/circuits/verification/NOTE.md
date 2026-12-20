# Independent checks

Run `python verify.py PATH` and `python prior_pairs.py PATH` with PATH pointing to the folder containing inputs and results. Both use the local count summaries and result tables, with NumPy, pandas and SciPy. The exact-pair scan regenerates results/exact_hits.csv. No forecasting code is imported. The verification recomputes job scores from binary loss, fits the shape regressions directly with twenty separate intercepts, constructs 40-dimensional contrast vectors for the envelope and reproduces Monte Carlo counts for the boundary and depth tests. See results/verification_verify.txt. It cannot verify that archived list order equals execution order.

## Population model

Assume a shared readout centre r, |z|≤1 and 0≤r±d≤1 per setting. Every fitted probability lies between 2r−1 and 2r. If a low-setting probability L and high-setting probability R in the reference history satisfy R>2L and 2R>1+L, then L<r<R. With common nonzero reference z the setting responses d therefore have opposite signs. Their shifts under any common change in z have opposite weak signs. The same proof applies to exact matched setting groups averaged equally under both histories.

For the broader envelope, check both inequalities for every matched low/high setting pair. Each reference z must be nonzero. Common weak signs across settings for the reference z and separately its change suffice. Magnitudes can vary. Perturbing all probabilities by at most ε reduces each separation margin by at most 3ε and each equally weighted shift by at most 2ε. The smallest normalized positive margin is a lower bound in maximum absolute error. For sampling uncertainty the conditional range of a weighted, centred binary outcome is |w|. With fixed slot allocation and retained shots the weighted Hoeffding bound applies to the realised average of one-shot predictable means. This allows temporal dependencies but does not equate the target with an unconditional average over runs.

## Additional exact-label test

The bin split could mix different previous settings in different proportions. Instead, compare every unordered pair of exact neighbour setting labels, ordered by ideal probability then label. Keep only current settings having data under both. The same neighbour pair is used for both current groups. The calculation covers 952 job-qubit cases × 2 directions × 192 comparisons (190 neighbour pairs and two bin rules) × (760 pair inequalities + 12 signed ideal-group shifts) = 282,218,496 simultaneous one-sided bounds. The correction pertains to this exploratory family.

Of 74,324 eligible combinations, ten clear the simultaneous 95% threshold in nine jobs, all for March Brisbane qubit 81 with previous neighbours. None clear for following neighbours. For zero-based job 17 and previous labels 9 and 10, these are the individual readout-one counts per 10,000 shots.

| Current setting | After 9 | After 10 |
|---|---|---|
| 6 | 2733, 2710 | 3091, 3178 |
| 12 | 2643 | 3075 |
| 2 | 7993 | 8355, 8328 |
| 16 | 7959 | 8346, 8330 |

The first two settings shift by 0.04225 on average and the last two by 0.036375. The lower bound on discrepancy is 0.003679. This controls exact same-qubit predecessor identity. Other qubits, earlier history, drift, apparatus effects and violations of the common-sign assumptions remain possible. This uses the same data as the original analysis.
