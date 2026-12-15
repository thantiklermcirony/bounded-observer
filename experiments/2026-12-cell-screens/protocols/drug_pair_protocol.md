# Frozen protocol: the second-push test on dose-controlled drug pairs

Frozen 14 December 2026, before the pair data were opened. Written after the bound-law tests (protocol SHA-256 7dfefc98...30cb) had been run and read.

## Why this test

The frozen bound-law test on knockdown pairs came out REFUTED: "the larger single effect alone" beat independent action. Afterwards I found that in that screen each gene is knocked down less in a pair than alone (remaining expression 1.26 and 1.10 times the single's, by guide position), so the singles overstate what the pair cells received. That test cannot separate real saturation from lost dose. Drug pairs do not have this problem: each drug is added at the same concentration alone and in the pair.

## Data

GEO series GSE206741 (drug-combination sci-Plex, A549 cells, 63,430 cells, three wells per condition). Six single drugs have their own condition: Alvespimycin, Dacinostat, Givinostat, SRT2104, dasatinib, panobinostat. Seven pairs have both singles: Dacinostat+dasatinib, Givinostat+SRT2104, Givinostat+dasatinib, SRT2104+Alvespimycin, panobinostat+Alvespimycin, panobinostat+SRT2104, panobinostat+dasatinib. Untreated cells: 1,451 (DMSO only).

One pass over the count matrix has been made. Every labelled cell was thinned to 1,000 counts (the depth rule used before: 10th percentile of labelled cells' totals, rounded down to 500) and split at random into two halves. Cell totals from the matrix match the label file in 100% of labelled cells.

- Inputs file (untreated cells and the six singles): SHA-256 954dbc3eedfdf97ec9cce5a6d0476915a8a25fa4b166d776dd23a57b6d6086ef
- Sealed pair file (the seven pairs): SHA-256 a101142367ea3a7617b2d9cc40c5ec8bbdbd5313dc88a18322fb3b4dfc0bcfbd. Not opened. Only the cell numbers per pair are known.

Read-out: for each gene, the share of cells in which it is seen at that depth. Genes analysed: the 4,525 seen in 5% to 95% of untreated cells.

## Code (frozen)

- frozen5.py SHA-256 f02863d1b27beb7aa9bac21750c326c5146c2c45a22bd1a573dbbcc6303908f4
- kappalib2.py SHA-256 a03df5accdd9f9feef4b706c2801e52a77162e0433e864fb1ce80e2181964ef4
- combolib.py SHA-256 abf8078bedc6433269e5bad2edfef0311ff5eab67cf6c7dca1a84508045bf655

## The quantity

The second-push share: when two drugs move a gene the same way, how much of the weaker drug's own effect is added on top of the stronger drug's. 0 means none of it (the pair equals the stronger drug alone, "winner takes all"). 1 means all of it (independent action: each drug closes its own fraction of whatever gap is left to the bound the gene is heading for).

Computed as: sum of w x (pair's change minus the larger single's change), divided by sum of w x (the smaller single's change). Changes are measured as the log of the distance to the bound ahead (for a gene going up, minus log of the share of cells without it; for a gene going down, minus log of the share with it), so independent action is exact addition.

- Entries: gene-by-pair combinations where both singles differ from untreated by at least 3 standard errors, in the same direction.
- Which entries, the direction, which single is larger, and the weights w come from one half of each input's cells. Every value in the ratio comes from the other half. Both ways round, summed.
- Measurable-range filter, set from the selection half alone: the pair's share predicted by independent action must leave at least 20 expected cells with and at least 20 without the gene, and each input at least 10 of each.
- Interval: 2,000 resamples of the seven pairs.

## Prediction and pass/fail rule

From the two earlier screens with intact dose, read after the fact (activation pairs 0.48, interval 0.34 to 0.61; three-gene screen 0.65, interval 0.54 to 0.80), the prediction is that the second-push share lies strictly between winner-takes-all and independent action.

- CONFIRMED: the pooled interval lies wholly between 0.2 and 1, and every pair with 100 or more entries has its own value between 0.2 and 1.
- REFUTED toward independent action or beyond: the pooled interval lies wholly at or above 1, and most pairs with 100 or more entries are at or above 1. Effects then combine at least as fully as independent action.
- REFUTED toward winner-takes-all: the pooled interval lies wholly at or below 0.2, and most pairs with 100 or more entries are at or below 0.2.
- Otherwise: undecided, and I say which boundary it touches.

The lower boundary is 0.2, not 0, because the estimator reads slightly above 0 when winner-takes-all is planted.

## Instrument check (simulated pairs built from the real untreated cells and singles; the pair file sealed)

First attempt, without the measurable-range filter: FAILED. Planted independent action read 0.74 and was wrongly called CONFIRMED in 6 of 6 runs; planted log-odds addition was wrongly called CONFIRMED in 5 of 6. Cause: very strong decreases push a gene below what the pair's cell number can measure.

With the filter at 20 expected cells (six runs per planted law):

| Planted | Read | Verdicts |
|---|---|---|
| second-push share 0 (winner takes all) | 0.03 | REFUTED toward winner-takes-all, 6 of 6 |
| 0.25 | 0.28 | CONFIRMED, 6 of 6 |
| 0.5 | 0.52 | CONFIRMED, 6 of 6 |
| 0.75 | 0.76 | CONFIRMED, 6 of 6 |
| 1 (independent action) | 1.01 | undecided, 6 of 6 |
| flat addition | 5.08 | REFUTED toward independent action or beyond, 6 of 6 |
| log-odds addition | 1.15 | REFUTED toward independent action or beyond, 6 of 6 |

The filter value of 20 was chosen on simulated data. Readings at 10 and 40 are the same to within 0.02 (table: drug_pair_instrument_checks.csv). About 1,650 entries are expected, from four pairs: Dacinostat+dasatinib, Givinostat+dasatinib, panobinostat+Alvespimycin, panobinostat+dasatinib. The three pairs with SRT2104 are expected to contribute almost none.

## Reported without a verdict

The share by direction (genes going up, genes going down); the pair's change as a share of the summed single changes in three charts (raw share, distance to the bound ahead, log-odds); the misfit table for the seven laws of the bound-law protocol, scored as there; each pair's own value; the pooled value with the filter at 10 and at 40.

## Limits known before the test

- Seven pairs, four expected to carry the result; three of those share dasatinib, and three of the six drugs are HDAC inhibitors. The interval from resampling seven pairs is rough. This is why the rule also asks every informative pair to agree.
- One cell line, one time point, nuclei at 1,000 counts per cell.
- Drug pairs can kill cells; cells that die are not measured.
- The instrument's simulated pairs have no pair-to-pair differences, so real intervals will be wider than the simulated ones.

## Departures

Anything done differently after the pair file is opened will be listed as a departure, with the reason.
