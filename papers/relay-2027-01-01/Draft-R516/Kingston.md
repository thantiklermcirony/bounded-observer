# What the Kingston readout retained

**The planned binary test was inconclusive.** A later analysis could identify 110 of 120 assigned preparation bits in one campaign and 109 of 120 in the other using only the relative ordering of analog readings within each job. That result depends on knowing which measurements share a row. It survived removal of absolute signal levels and the ordering of those rows.

This is a retrospective Bounded Observer reanalysis of Máté Róbert’s [*Quantum Space Memory* archive](https://doi.org/10.5281/zenodo.24350658). Róbert collected the measurements for a different question about persistence across jobs. Here the predictions use circuit A, which directly measures the prepared bits. The analysis leaves the source study's conclusions unchanged.

Both campaigns ran on IBM Kingston on the same day, with channels 48, 49 and 50. Each has 40 pairs of jobs. A assigned each channel one in 20 jobs and zero in 20. The later B job included calibration readings and controls with all three channels set alike. Each circuit supplied 1,024 stored rows. The B analysis uses only the first control measurement, before reset.

## How the question changed

1. **Did binary errors coincide?** The [local plan](Plan.md) compared calibrated error coincidences in the same B row with coincidences after swapping partners in disjoint pairs. Across six comparisons only two to six pairs per comparison contributed a nonzero difference. Even six unanimous signs would give a two-sided fair-sign probability of 0.03125 before sixfold correction. None passed. These records cannot settle independence of rare errors by this test.
2. **Did the continuous readings move together?** The [exploratory follow-up](Followup.md) kept the signs of differences along the calibration axis (R) and perpendicular to it (I). Of 24 comparisons, three channel-component combinations were positive and passed Bonferroni correction in both campaigns. They were R–R on 48–49 and 48–50, and I–I on 48–50. The fair-sign test requires independent, exchangeable relative swaps. [Full results](kingston.txt) include job and shift checks.
3. **Which preparation tracked the cross-axis pattern?** All six ordered R–I totals changed from negative under all-zero controls to positive under all-one controls in each campaign. The [transfer plan](TransferPlan.md) then specified two competing predictions before calculating the new A scores. For each target, sum its I difference signs multiplied by the other channels’ R difference signs over disjoint row pairs. Predict one for a positive sum. The rival exchanges R and I. Ties earn half. Both use axes estimated from the later B calibrations.

| Correct assignments out of 120 | Standard | Energy matched |
|---|---:|---:|
| Transfer, target I | 92.5 | 94.5 |
| Rival, target R | 64.5 | 61.5 |
| Target I shifted one pair | 66 | 64.5 |
| Same channel R and I | 78.5 | 82 |
| Raw axes, all pairs, target I | **110** | **109** |
| Raw axes, all pairs, target R | 62 | 61 |

For the two specified transfer rules, the [four-test adjusted probabilities](transfer.txt) for target I were $7.09\times10^{-9}$ and $4.81\times10^{-10}$. These condition on fixed scores and treat each channel's assignment as an independent uniform balanced subset. Replaying the recorded shuffles verifies the tables. It cannot establish exchangeability if schedule or calibration depends on assignment. The transfer plan was local, after B exploration in an already familiar archive.

## What the controls distinguish

[Independent circular shifts](stress.txt) preserved each channel's paired sequence and local R–I relationship. None of 19,999 surrogates per campaign matched the transfer score under this cyclic symmetry model. A separate feature invariant to arbitrary complex gains scored just 57 and 58 using same-campaign prototypes. [Carrying an orientation reference](mobile.txt) from the paired B controls gave 80 and 72. Pooling B references gave 93 and 84. The raw axes themselves supply orientation. Removing signal levels does not remove every reference.

[All-pairs concordance](Concordance.md) was chosen after viewing outcomes. Averaging over every possible row matching removes the particular pairing choice. It gives Kendall's tau-a and needs no B data for the raw rule. On jobs with mixed preparations the column rule scored 76/84 and 72/78. The association persisted when each job's count of ones and every channel total were held fixed. The row rival then showed a negative association. The direct comparison against the one-pair shift for the earlier disjoint rule did not recur in both campaigns. [Numerical details](concordance.txt) include this limitation.

These are exploratory comparisons on dependent data. Pair counts do not multiply the sample size. Stored rows carry no verified timing here. Shared electronics or drift with preparation-dependent quadrature response can generate the sign pattern. A useful next test would freeze the raw rule, randomize interleaved mixed preparations on new days and devices, record timing and compare simultaneous with separated readout across different electronics groups.

## Why the six-setting theorem remains untested

The [six-setting construction](Six.md) specifies six preparation directions whose quadratic constraints determine the products in a [comparison algebra](Inside.lean). Kingston supplied computational-basis preparations and conventional meter outputs. It did not implement that six-direction design or a comparison that returns a reusable record. The six ordered channel pairs here are six statistics of three channels. Their success illustrates the importance of checking shared readout effects before interpreting comparisons as independent.

## Replay

Use the original ZIP with SHA-256 `fde82ffdcb35c9461aafb53cbf54f65bda9e27662bd6b933fb5753951b9e8cd9`. With Python, NumPy and SciPy, run the following from this folder, replacing `ARCHIVE.zip` with its path. Keep assertions enabled.

    python -B extract.py ARCHIVE.zip
    python -B analog.py ARCHIVE.zip
    python -B kingston.py
    python -B transfer.py --archive ARCHIVE.zip
    python -B stress.py ARCHIVE.zip
    python -B mobile.py ARCHIVE.zip
    python -B concordance.py ARCHIVE.zip

[Binary extraction](extract.py) · [Analog extraction](analog.py) · [B tests](kingston.py) · [Transfer](transfer.py) · [Stress plan](StressPlan.md) and [code](stress.py) · [Reference plan](ReferencePlan.md) and [code](mobile.py) · [Concordance](concordance.py)

