[All studies](../../../ORDER.md) · [Original source](../../../collection/Rescue-Window/Commands/Ion.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What the ion experiments actually test

[Guide](README.md) · [Initial plan](Ion-plan.md) · [Results](../../../collection/Rescue-Window/Commands/ion-results.txt) · [Intermediate check](../../../collection/Rescue-Window/Commands/ion-middle.txt) · [Equations](Filters.md)

**Secondary analysis of six published experimental records.** The [experimental paper by Blume-Kohout and colleagues](https://www.nature.com/articles/ncomms14485) reports operations on a trapped ytterbium ion. The [data repository](https://github.com/pyGSTio/supplemental-info-arXiv-1605.07674/tree/fc939f90f7a2b32a20aec34f36465259f38837a3/ExperimentalData) contains the shot counts. This is a reuse of those data for a different question. The original paper's noise-aware gate estimates and fault-tolerance conclusions are not being re-estimated.

## First comparison

I wrote the plan locally after seeing the file list and before opening the counts. It was neither independently registered nor blind to the published outcome. The test uses no fitted gate parameter. The signs follow the convention assigning the prepared state under the empty circuit positive contrast. In the files the column called plus is nearly zero for that preparation. The contrast used here is $1-2p_{\rm plus}$. A sign convention never changes which physical sequence was run.

Choose either laboratory quarter turn $A$ and call the other one $B$. Encode $P=A$ and $R=BBA$ in chronological order. The signed pair consists of the Z reading and the Z reading with an additional $A$ before measurement. Under the standard ideal rotations, $B^2$ reverses the Z component and preserves the transverse component entering the next Z reading. Thus the two-command rule of [Delayed.lean](../../../collection/Rescue-Window/Commands/Delayed.lean) applies. Conventional ideal matrices make identical predictions.

Use preparation powers 0 to 3 of $A$ and either a bare or an extra-$`A`$ readout, across every command word up to length four. Collapse different descriptions of an identical physical string, verifying all predictions agree. A string appearing in both groups belongs only to the shorter one. Repeated acquisition rows are pooled with their original denominators. This treats rows as distinct recorded samples. The first run includes repetitions and dominates the shot-weighted result. Later runs have fewer shots and different hardware errors.

| Group | Possible distinct strings per run | Run and string matches | Wrong on deterministic trials | Plus fraction on predicted fair trials |
|---|---:|---:|---:|---:|
| Zero to two commands | 57 | 192 of 342 | 1,417 / 69,795 = 2.030% | 26,662 / 53,810 = 49.55% |
| Three to four, excluding shorter duplicates | 180 | 37 of 1,080 | 406 / 19,470 = 2.085% | 6,511 / 13,770 = 47.28% |

Only six or seven of the 180 longer strings are present in each run. A match counts a measured string, not a verification of every way of preparing that string. The full transfer table is untested. The exact ideal model fails on the deterministic rows. Perfect shots would never be wrong. In the longer fair group the measured mean is far from half compared with the approximately 0.43 percentage point ideal independent-shot standard error. Sampling uncertainty alone is an inadequate explanation under that model.

The additional pure-axis sequences outside the short table test persistence. In March 2015 the last run had 10 errors in 1,200 deterministic shots at lengths up to 64, 19 in 1,200 at lengths 65–512 and 331 in 1,900 at lengths 513–10,000. The sequence mix changes with length. These are descriptive stress results. They do not identify a unique noise mechanism.

## Second comparison, chosen after inspection

A nonselective ideal question along axis $A$ acts as $\rho\mapsto(\rho+A\rho A)/2$. One can synthesize the corresponding output statistic by randomly choosing identity or an ideal half turn about $A$. Combine the empty and double-quarter-turn circuits with equal branch weights. On a prepared positive Z state this gives

$$\hat m_{\rm pulse}=1-\hat p_{\rm plus}(\emptyset)-\hat p_{\rm plus}(AA).$$

The first run gives $0.02912$ for X and $0.02947$ for Y. The simultaneous intervals are $[0.01048,0.04523]$ and $[0.00732,0.05121]$. The other ten estimates are compatible with zero under these intervals, some weakly constrained. This second comparison is exploratory. The intervals use exact binomial tails, protecting the 18 underlying count probabilities by Bonferroni, with independent identically distributed trials assumed within each count. Shared baselines are allowed. Drift or a repeated record of the same shots could undermine the sampling assumptions.

The measured statistic includes preparation, gate and readout errors. A negative estimate is possible and is left visible. Interpreting it as the nonnegative intrinsic $m$ of the trace calculation additionally requires a faithful half-turn implementation and a calibrated sharp preparation and measurement, or a model justifying a correction. These runs do not show that two conditional partial filters obey the hyperbolic law. A conditional filter, a randomized unitary and a sequence of resonant pulses are operationally different.

## Reproduction

Run from this folder using Python 3.10 or later with network access for the first command only.

    python -B ion_fetch.py ion-data
    python -B ion_test.py ion-data
    python -B ion_middle.py ion-data

The downloader verifies the archived Git blob identifiers. The analyses also verify [local file checksums](../../../collection/Rescue-Window/Commands/ion-files.txt). This machine used verified HTTPS via PowerShell to download the six files and their GitHub tree because the bundled Python did not trust the local certificate chain. No certificate checking was disabled. The Python verification and both analyses ran on those files. The raw data remain available at the source. They are excluded from this distribution. If downloading independently, preserve the source bytes exactly. No external quantum job was submitted.
