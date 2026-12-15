# The bound law on three independent screens: frozen protocol

Written 14 December 2026. The counts of all three screens have been added up into per-group sums, but no pair of the CRISPRi screen, no full-strength guide of the dose series and no combination of the three-gene screen has been read. Only cell labels, untreated cells, single perturbations, weaker guides and simulated data were used to write and check the routine.

## The law under test

**Independent action within a gene's own range.** Each gene has its own reachable range, a floor and a ceiling. A perturbation moves the gene a fraction of the way from where it is to the bound it heads for. A second perturbation moves it the same fraction of what is left. Nothing adds; fractions of the remaining gap multiply.

For a gene with untreated share p0, floor L and ceiling U, a perturbation that takes it up to x has closed the fraction (x - p0) / (U - p0) of the gap. Two perturbations with fractions a and b leave (1 - a)(1 - b) of the gap. Pushes in opposite directions are applied one after the other, in both orders, and averaged.

The range is not fitted. It is the lowest and highest share the gene shows across the screen's other single perturbations (those with 50 or more cells), the untreated cells and the two inputs.

This law was found on the activation pairs of GSE133344 after they had been read, so there it is exploratory. This protocol tests it on data it has never seen.

## Rivals

| Law | What it says |
|---|---|
| Raw additive | effects add in raw share (flat arithmetic) |
| Log-odds additive on 0 to 1 | effects add in log-odds, the hyperbolic chart on the full range |
| Larger single effect alone | no composition; the stronger perturbation wins |
| Arcsine additive | effects add in the variance-stabilised share |
| Independent action on 0 to 1 | the same law with 0 and 1 as the bounds |
| Log-odds additive within own range | hyperbolic addition inside the gene's own range |

## Scoring

Two earlier scoring designs failed their instrument checks and were replaced before any new pair or full-strength guide was read. With noisy inputs, laws that shrink won even when another law was planted. The scoring below was then checked the same way and passed.

- **Entries are chosen on separate cells.** Each input's cells are split in two at random. An entry (unit, gene) is used if the inputs differ from untreated by 3 standard errors or more on one half; the inputs are then estimated on the other half. This is done both ways round. At 2 standard errors the pair instrument still failed, so the threshold is 3 and there is no fallback.
- **Input noise is carried through.** A law is scored by the probability it gives to what the target's cells show, averaged over 24 draws of every input from its sampling distribution. The misfit is minus twice the log of that probability, per entry, averaged over the two halves of the target's cells. Lower is better. The noise floor is the same score when one half of the target predicts the other.
- **Intervals** come from 2,000 resamples of the units (pairs or targets), 2.5th to 97.5th percentile of "rival minus the law under test".

## Fixed code and data

| Item | SHA-256 |
|---|---|
| `frozen5.py` (laws, scoring, set-ups, verdict) | f02863d1b27beb7aa9bac21750c326c5146c2c45a22bd1a573dbbcc6303908f4 |
| `exp6_sums.npz` (CRISPRi pairs) | 0f11053c7b52aa6374d6becb761210a209c07753f77c56a9ad27afb36bf45e2a |
| `jost_sums.npz` (dose series) | c46f78879c507ecb8b196abeac0d9ebb9a67e4bc14e93782d2b8dd9c5cd5312b |
| `adamson_sums.npz` (three genes) | 477bf4a6b994fe8c50eb90977b599163ee797050aef18afef51b03d3bc8da4d2 |

Calls: `run_pairs(setup_crispri_pairs, zmin=3.0, seed=0)`, `run_dose(setup_dose, zmin=3.0, with_strong=True, seed=0)`, `run_pairs` on each lane of `setup_three_genes` with its ranges, then `table(..., seed=0)` and `verdict`.

## Test A: gene pairs under CRISPR interference

- Replogle et al. 2020, GEO GSE146194, experiment 6: K562 cells, knockdown instead of activation, different genes (cholesterol synthesis and DNA repair). 37,238 labelled cells: 4,563 untreated, 46 single guides, 40 guide pairs, each compared with singles in the matching guide position. Detection share at 6,500 counts per cell, 7,762 genes.
- From the inputs alone: 377 usable entries. This is few; the test may come out undecided.
- **CONFIRMED** if the law has lower misfit than raw additive, log-odds additive on 0 to 1 and the larger single effect alone, each with its interval wholly on that side. **REFUTED** if any of the three beats it. Otherwise undecided.
- The instrument cannot separate the two independent-action laws here (own range against 0 to 1), so that comparison is reported and decides nothing.

## Test B: the same push at two strengths

- Jost et al. 2020, GEO GSE132080: K562 cells, 25 genes, each knocked down by a full-strength guide and by four or five weakened versions of it. 19,587 usable cells, 2,110 untreated. Detection share at 13,500 counts per cell, 8,376 genes.
- If a law is right, a stronger dose of the same push is the weaker push applied k times over, with one number k for all genes. For each weaker guide, k is fitted on half the entries and the full-strength guide's response is predicted on the other half. Every law gets the same single fitted number.
- For this test a gene's range comes from all guides of the other 24 targets and the untreated cells. The target's own guides are left out. (The instrument check used the other targets' weaker guides only, so that no full-strength guide was read before freezing.)
- From the inputs alone: 20,068 usable entries.
- **CONFIRMED** if the law has lower misfit than raw share and log-odds on 0 to 1, intervals from resampling the 25 targets. **REFUTED** if either beats it. Otherwise undecided.
- If raw share wins, a stronger guide works by moving more cells, not by moving each cell further.

## Test C: three genes at once (descriptive)

- Adamson et al. 2016, GEO GSE90546, epistasis experiment: K562 cells, the three stress sensors ATF6, IRE1 and PERK knocked down alone, in pairs and all three together, in three lanes. 13,494 usable cells. Detection share at 14,500 counts per cell.
- Per lane: three pairs predicted from singles, and the triple predicted three ways from a pair plus the third single. A gene's range is taken over every other group in the screen.
- Eighteen units from three genes is too few for a verdict. The misfit of each law is reported and decides nothing.

## How the outcome is read

- The bound law counts as confirmed on independent data only if Tests A and B are both CONFIRMED.
- If either is REFUTED, it is not confirmed, and the winning rival is reported.
- Every row is reported whatever it shows. Nothing is added, dropped or redefined after the data are read. Departures are reported as departures.

## Instrument check (before freezing)

Pairs and full-strength guides were simulated from the real inputs under each law in turn, with the real cell numbers and fresh sampling noise in every input (`bound_law_instrument_checks.csv`).

- Pairs: the law was CONFIRMED when it was planted (2 of 2) and REFUTED when log-odds addition or the larger single alone was planted (2 of 2 each). With raw addition planted it came out undecided (2 of 2). It was never confirmed against a planted must-beat rival.
- Dose: CONFIRMED when planted (at strengths 2 and 1.4); REFUTED when log-odds, raw share or independent action on 0 to 1 was planted.

## Choices made on our side

The 3-standard-error threshold, 24 draws, a Jeffreys prior for each share, the 50-cell floor for groups that set a range, the thinning depth (10th percentile of labelled cells in the first rows, rounded down to 500), genes detected in 5% to 95% of untreated cells with perturbed genes left out, and the full-strength guide taken to be the perfectly matched one.

## Not covered

All three screens are K562 cells from one group of laboratories. Detection share is a read-out of expression. Nothing here tests the order in which two pushes arrive.
