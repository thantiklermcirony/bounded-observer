# Composition test on double perturbations: frozen protocol

Written 14 December 2026, before the expression of any double-perturbation group has been read.
The streaming pass has added up counts for every group into `norman_sums.npz`; the rows for the doubles have not been opened. Only cell labels, untreated cells, single perturbations and simulated doubles were used to write and check the routine.

## Why this test

Single knockdowns in two cell lines ask whether an effect is the same across observers. A composition law is a different claim: how two effects combine.
The bounded-observer framework says a bounded quantity does not add in raw units; it adds in its lawful coordinate, which for a share between 0 and 1 is the log-odds (the rapidity of the hyperbolic law).
Double perturbations test this directly: measure A alone, B alone and A with B, and ask in which chart "A plus B" predicts the pair.

## Data

- Norman et al. 2019, GEO GSE133344 (K562 cells, CRISPR activation): 91,168 usable cells with one guide pair and good coverage. 9,702 untreated, 105 single genes (median 406 cells), 131 pairs of two different genes (median 249 cells), both singles measured for every pair.
- Bounded observable: for each gene, the share of cells in which it is detected, after thinning every cell to 7,000 counts (91% of cells kept). 7,376 genes detected in 5% to 95% of untreated cells; the 105 perturbed genes are left out.
- Unbounded observable: pooled expression per 10,000 counts. 2,255 genes at 0.5 or more in untreated cells; perturbed genes left out.

## Fixed code

| Item | SHA-256 |
|---|---|
| `complib.py` (laws, scoring, selection, verdict) | 3cbdbc71e4d711611850f50f7717255009d4d140aa0e8a10d336f93aa070612f |
| `norman_sums.npz` (per-group sums from the one pass) | 52265903bb46a94d0641a87c13f23612764b5de133587cfe492830a9295ba807 |

## The laws

Each law predicts the pair from the untreated value x0 and the two singles xA, xB by adding the two effects in one chart.

Detection share (bounded):

| Law | Chart in which effects add |
|---|---|
| Raw additive | the share itself |
| Log additive | log of the share (shares multiply) |
| **Log-odds additive (hyperbolic)** | log-odds of the share. This is the framework's law for a bounded quantity. |
| Log-rate additive | log of the underlying rate, with detection as a saturating read-out (complementary log-log). This is what plain multiplicative expression plus counting would give. |
| Arcsine additive | the variance-stabilised share |

Expression counts (unbounded): raw additive, square-root additive, log additive (fold changes multiply).

Also reported, deciding nothing: "the larger single effect alone" (no composition), and the noise floor (each half of a pair's cells predicted from the other half).

## Scoring

- A law is scored on what the pair's cells actually show, by a proper score that favours no chart: binomial deviance for detection counts, Poisson deviance for expression counts, per entry (pair, gene), averaged over the two halves of the pair's cells.
- Entries used: those where both singles act. Detection: both singles differ from untreated by 3 standard errors or more in log-odds. Expression: 3 standard errors, at least 1.5-fold, same sign in both halves of the single. This filter uses singles and untreated cells only. The all-entries figures are reported beside it.
- Intervals: 2,000 resamples of the 131 pairs (seed `[20261215, 5, 0]`), 2.5th to 97.5th percentile of the difference "rival minus reference".

## Rules

Detection share, reference = log-odds additive, rivals = raw additive, log additive, log-rate additive, arcsine additive:

- **NOT SUPPORTED** if any rival is better than the reference (its interval lies wholly below 0).
- **SUPPORTED, distinctively** if the reference is better than every rival (every interval wholly above 0).
- **SUPPORTED, not distinctively** if the reference is better than raw additive and no rival beats it.
- Otherwise undecided.

Expression counts, reference = log additive, rivals = raw additive and square-root additive: the same rule. Pooled counts are over-dispersed and the deviance is dominated by highly expressed genes, so the share of entries each law wins is reported beside it; if the two disagree the row is reported as mixed.

How the outcome is read:

- Raw additive losing to the curved charts means flat arithmetic is not how effects combine.
- Log-odds beating log-rate means boundedness is in the composition itself. Log-rate beating log-odds means the bound is in the read-out, and the underlying rate composes by multiplying; a curved chart is still lawful, but it is the logarithm of an unbounded rate, not the rapidity of the bounded share.
- The gap between the best law and the noise floor measures how much of a pair is not composition at all (interaction).

## Instrument check (done before freezing, doubles not read)

Doubles were simulated from the real untreated cells and singles under each law in turn, with the real cell numbers and fresh sampling noise for every input, and the full routine was run (`composition_instrument_checks.csv`).
Each planted law came out with the lowest deviance, and the verdict for the reference was right every time: "SUPPORTED, distinctively" when log-odds was planted, "NOT SUPPORTED" when any other law was planted. Log-odds and log-rate were separated in both directions (1.74 against 1.92 when log-odds was planted; 1.89 against 1.73 when log-rate was planted).
With nothing planted, 17 of about 966,000 detection entries passed the both-singles filter by chance; the real singles give 20,829.

## Choices made on our side

The thinning depth (10th percentile of the first 1,854 cells, rounded down to 500), the gene sets, the 3-standard-error filter, the pseudo-count of one half, and clipping predictions to the range 0.0001 to 0.9999.

## Not covered

One cell line, one kind of perturbation (activation), one time point. Many of these pairs were chosen by the original authors because they interact, so no additive law is expected to be exact; the test compares laws, and the noise floor shows how far the best one falls short.
