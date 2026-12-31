# A prediction that missed in a single-ion archive

**R533 · Retrospective secondary analysis**  
[Local plan](Ion-plan.md) · [Plan digest and time](pre-data.txt) · [Analysis](ion.py) · [Counts](ion.txt) · [Independent parser](second.py) · [Recount](second.txt)

## Why try this?

In [Switch](Switch.md), ask A, then B, then A again. When the last answer differs from the first, the two possible middle branches are negatives of each other. This follows from $P_{-a}(Q_+ + Q_-)P_a=0$. Every common continuation gives the same probability for both middle answers. No particular angle or initial state is required. Ordinary sharp quantum projections predict this too. A test of this equality can expose a bad idealization.

[Leupold et al.](https://doi.org/10.1103/PhysRevLett.120.180401) performed sequential measurements of a trapped ion for a different purpose. Their [ETH archive](https://tiqi.ethz.ch/publications-and-awards/public-datasets.html) makes a retrospective test possible. They did not run the 54-bit protocol or commission this analysis. [Direct raw ZIP](https://ethz.ch/content/dam/ethz/special-interest/phys/quantum-electronics/tiqi-dam/documents/Datasets/ExpDataYuOh.csv.zip)

## How we counted

We read the study before recording the local plan and wrote that plan before downloading the outcomes. The time records are local checks of provenance, without public registration. Use the archive's row marker and the [paper and supplement](https://arxiv.org/pdf/1706.07370), especially Table I and §VIII. Bright means six or more photons, which differs from the live cutoff of five. The authors describe acquisition exclusions including long dark runs. Some terminal threshold disagreements are marked by an initial o. We cannot restore data removed in acquisition. In the preprint the printed direction for code 2 duplicates code 5 despite different pulses and names. We omit code 2 as A or B, then report a sensitivity analysis.

The file has 54,363 rows. Omit 1,062 flagged rows. The 53,301 remaining rows contain 53,459,987 measurements. Skip the first measurement and group the next 996 within each row into 249 disjoint quartets. No row joins. Of 13,271,949 quartets, 1,019,438 begin with A,B,A. Of these 554,726 have distinct nonorthogonal A and B after the exclusion. Endpoint signs differ in 153,120.

## The two planned tests

| Question | Result | Exact 99% interval | Nominal probability under ideal null |
|---|---:|---:|---:|
| Is the middle bright half of the time? | 75,964/153,120 = 49.6108% | 49.2813–49.9402% | 0.002337 two-sided |
| Can the fixed rule predict the middle above chance? | 38,242/76,508 = 49.9843% | 49.5181–50.4506% | 0.536009 upper tail |

At 0.005 per test the **first prediction misses**. There are 596 fewer bright answers than half the sample. The second rule predicts the more frequent middle outcome for each combination of A, B, first sign, fourth label and fourth sign, using the first 26,650 retained rows. Ties and unseen keys predict dark. Apply once to the other 26,651 rows. This use of a later outcome checks a dependence. It is not a forecast available at the time of the middle answer. One unsuccessful predictor cannot establish independence.

The exact binomial reference needs stable sharp branch maps, exogenous question labels and sign-blind inclusion. Under those assumptions one may flip any subset of retained middle answers without changing any other recorded signs, the selection or the probability of the whole path. The disjoint quartets ensure the flipped answers are absent from each other's contexts. Conditional on those contexts the signs are independent fair coins. For the second test also condition on the training answers. Curation or outcome-dependent stopping can invalidate this reasoning. Intervals describe binomial scale under that model.

## Controls

For a bright first outcome the ideal change probability at squared overlap $x$ is $2x(1-x)$. The two contributions to return are $x^2$ and $(1-x)^2$ because the bright first projector has rank one.

| Squared overlap | Ideal change | Observed change after bright |
|---:|---:|---:|
| 0 | 0 | 782/80,548 = 0.971% |
| 1/9 | 19.753% | 5,086/24,534 = 20.730% |
| 1/4 | 37.500% | 12,039/32,044 = 37.570% |
| 1/3 | 44.444% | 21,460/48,001 = 44.707% |
| 1/2 | 50.000% | 20,216/40,286 = 50.181% |
| 2/3 | 44.444% | 17,664/39,911 = 44.258% |
| 1 | 0 | 118/24,201 = 0.488% |

Counting either first sign gives 251 changes in 72,800 repeated settings and 1,576 in 241,442 orthogonal controls. The ideal model predicts zero for both. Detector errors, imperfect updates, drift and selection are live explanations. A fixed angle error alone in otherwise stable sharp operations cannot alter the middle-sign identity.

| Sensitivity | Middle bright |
|---|---:|
| Early, first bright / dark | 49.684% / 49.851% |
| Late, first bright / dark | 49.436% / 49.471% |
| Include code 2 as (1,0,−1) | 89,633/180,332 = 49.704% |
| Live threshold of five | 76,087/153,463 = 49.580% |
| All starts in the interior, overlapping | 304,790/612,924 = 49.727% |

The overlapping counts are descriptive. These variants do not replace the primary choice. Code 2 inclusion weakens the discrepancy. Neither a failure of quantum theory nor a new physical effect follows. The next analyses ask [what remains distinguishable](Memory.md) and [what selection alone can imitate](Seed.md).
