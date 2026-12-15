# Sealed-half confirmation: frozen protocol

Written 14 December 2026, before any cell of the 555 sealed knockdowns has been read.
Everything below was fixed using untreated cells and the 521 open knockdowns only.

## What this is for

The open half was mapped from many angles at once (chart, frame, axes, carry-over rule, ruler, dose, resting fluctuation, shift-or-switch).
Those maps were exploratory. This file fixes a small panel of questions, one per idea, and the rule that decides each.
The 555 sealed knockdowns are then read once, and the same routine that produced the open-half reference values is run on them unchanged.

## Data

- Replogle et al. genome-scale CRISPRi screens, GEO GSE264667: Jurkat and HepG2 raw single-cell files.
- Sealed knockdowns: the 555 names in `crossline_sealed_targets.csv` (rule: SHA-256 of the gene name, first 8 hex digits, odd).
- Untreated cells: the non-targeting controls of each line (12,013 Jurkat, 4,976 HepG2).
- Genes: the 6,686 analysed genes (no knockdown target is among them), with the 4,365-gene and 707-gene subsets stored in `frozen_maps.npz`.

## Fixed code and fixed items

| Item | SHA-256 |
|---|---|
| `confirmlib.py` (the routine, `run_panel`) | 65af70da41a1d2f60a0bc00574b4752a2c92791014ad14bf4d77333a989ce9e9 |
| `frozen_maps.npz` (gene sets, 707-gene programs, both fitted maps) | 0597dc3ddd551aa29a1468f446602dc0d5f9e6c5e2203ba516318580e444721a |
| `basis32.npz` (programs and untreated-cell positions) | 073db1ee1e186597a9c28abe17dafdfdc699def67826f6e302c5ce19ab0fb59e |
| `mvlib.py` (data pass) | d90a71bbcaf629e5740bafd5b4c41d2446751b042a3110802f4855a1b098225f |
| `tplib.py` (target-gene pass) | 9e3d3c6b2df85194df1210b60487a8cbf4201120a509b8efa4a5da5d66bd1e9a |
| `englib.py` | 37acb177171889744307ed7bd89da69985ebdf7b36a3806e87ccade5852af20b |
| `genelib.py` | 98768a3ab8d0f37cecbcf42a17f6555edd8ff7bcc3ff2d4f5900a97e29332457 |
| `proglib.py` | f3cd301e6eb4a9de12c27fbf09432b1a20ad5db27acf98e4da54689c8a04cc9c |
| `blib.py` | 9b2d1dbdc6bb2b2c17a1a8d56135cf42ea94a1c6b0615b541610f1756b1b2bd9 |

Reading the sealed cells: `data_pass(file, sealed names, analysed columns, programs, seed_half=[20261214, 91 + line], seed_thin=[20261214, 95 + line])` and
`target_pass(file, sealed names, all names, seed_half=[20261214, 91 + line])`, with line 0 = HepG2 and 1 = Jurkat. Rows of other knockdowns are dropped as each block is read.
Then `run_panel("sealed", cv_maps=False)`. Bootstrap: 2,000 resamples of knockdowns, seeds `[20261214, 311]` (folds) and `[20261214, 312]` (resamples); intervals are the 2.5th to 97.5th percentiles.

All response measures are corrected for sampling noise by split halves: each knockdown's cells are split at random into two halves, and every squared size or product is formed across halves, never within one.

## The panel

"Open" gives the open-half reference from the same routine (`confirmation_open_reference.csv`). For E4 the open value comes from 5-fold cross-validation inside the open half; on the sealed half the maps trained on all 521 open knockdowns are applied as stored.

| | Idea being tested | Quantity | Open | Rule on the sealed half |
|---|---|---|---|---|
| E1 | One operator, read in each line's own frame | Share of the HepG2 response not carried when the Jurkat response is moved into HepG2's own frame (8 programs, log chart) | 0.711 (0.653 to 0.779) | REFUTED if the interval lies wholly above 0.25. SUPPORTED if wholly below 0.25. Otherwise undecided. |
| E2 | What sets the size of a response | Size exponent along the joint programs (8 programs, log chart). 0 = flat copy, 1/2 = each line's own units, 1 = fluctuation-response | 0.486 (0.443 to 0.534) | The reading whose range holds the whole interval: below 0.25 flat, 0.25 to 0.75 own units, above 0.75 fluctuation-response. Otherwise undecided. |
| E3 | Own frame is the better way to carry a response | Shared part by own frame minus shared part by flat copy (8 programs, flat ruler) | +0.122 (0.108 to 0.136) | SUPPORTED if the interval lies wholly above 0. REFUTED if wholly below 0. |
| E4a | A fitted change of frame carries more than the fixed rules | Shared part by the linear map fitted on the open half, minus own frame (16 programs) | +0.209 (0.178 to 0.240) | SUPPORTED if the interval lies wholly above 0. |
| E4b | Even a fitted change of frame falls short | Share not carried by that fitted map (16 programs) | 0.335 (0.292 to 0.382) | FALLS SHORT if the interval lies wholly above 0.20. SUFFICES if wholly below 0.20. |
| E5 | Carry-over depends on what was knocked down | Shared part for translation and splicing machinery minus unclassified knockdowns (gene level) | +0.197 (0.144 to 0.251) | SUPPORTED if the interval lies wholly above 0. |
| E6 | The raw, additive chart is not the lawful one | Chart exponent for detection share and for expression counts. 0 = raw chart lawful, 1/2 = arcsine or square root, 1 = log-odds or fold change | 0.583 (0.552 to 0.612) and 0.849 (0.808 to 0.887) | RAW CHART REJECTED for an observable if its interval lies wholly above 0.25. |
| E7 | The same knockdown is recognisably the same in both lines | Chance that the matched knockdown is more alike than a mismatched one (gene level, all candidates) | 0.856 (0.839 to 0.873) | SUPPORTED if the interval lies wholly above 0.5. |
| E8 | Cells do not all shift together | In strongly shifted groups, share of cells left near the untreated state, observed minus expected if all cells shift | Jurkat +0.214 (0.195 to 0.235), HepG2 +0.105 (0.092 to 0.116) | SUPPORTED in a line if its interval lies wholly above 0. |
| E9 | A line's resting fluctuation predicts its own response | Shared part between the response and the direction untreated cells take when the target gene runs low (32 programs, own units) | Jurkat 0.070 (0.036 to 0.100), HepG2 0.070 (0.032 to 0.105) | NOT A PREDICTOR if the interval lies wholly below 0.25 in both lines. PREDICTOR if wholly above 0.25 in both. |

Secondary and descriptive rows in the reference file (other program counts, centred responses, the square-root chart, the 707 genes expressed alike, per-class values, strong responders only) are reported alongside and decide nothing.

Knockdown classes are assigned from gene names alone by the rules written in `confirmlib.py`. They reproduce the open-half labels exactly. On the sealed half they give 30 machinery knockdowns and 474 unclassified.

## How the panel is read

- "One operator, two frames" stands only if E1 is SUPPORTED.
- "Each line's own units set the size" stands if E2 reads own units.
- "The lines share a repertoire but not an operator" is the reading if E1 is REFUTED while E4a, E4b (FALLS SHORT) and E7 are all met.
- Every row is reported whatever it shows. No row is added, dropped or redefined after the sealed cells are read. Any departure from this file is reported as a departure.

## Choices made on our side

Log chart, 8 programs and the flat ruler for the primary rows; the transport written as in the pasted note; thresholds 0.25, 0.20 and the three ranges for the exponent; strong responders defined as above-median, positive noise-corrected size in both lines; a shift of at least 2 own standard deviations for E8.
These were fixed before the sealed half was read and are not tuned to it.

## Not covered

Nothing here tests how two perturbations combine. Single knockdowns in two cell lines cannot test a composition law; that needs double perturbations, dose series or time courses.
