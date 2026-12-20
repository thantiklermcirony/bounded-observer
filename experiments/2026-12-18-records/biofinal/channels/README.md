# Can a second early reading improve a forecast?

[Eight follow-ups](../README.md) · [Reproduction and data access](../SOURCES.md)

**Two well-timed averages reduced mean forecast error by 38.5% in nine channel recordings and 59.3% in five cells from another study**, compared with the best single-bin linear model selected on training data. In a separate voltage archive, all ten averages beat the transferred pair on 77 of 91 files. The evidence supports testing the value of recent change alongside the current level. It does not establish two as a universal minimum or reveal how many physical states produced a signal.

There are two distinct questions here. The first has an exact answer on the supplied measurements. The second compares predictive errors on held-out data. `PLAN.md` records the initial local analysis design. `SECOND.md`, `TRANSFER.md`, `NESTED.md`, `OUTSIDE.md` and `SCALE_FREE.md` document successive follow-ups as results became known. This is exploratory work on public archives. None of these notes is a public preregistration.

## 1. Could every return follow one curve shifted in time?

We analysed 327 returns to nominal −120 mV across nine Clerx cells and four protocols. Each qualifying return lasted at least 500 ms. The primary comparison uses 38 disjoint 5 ms averages from 10 to 200 ms after the return. We reversed the sign of the reported current, keeping all amplitudes and offsets. For each cell we found the smallest uniform error allowance per reading under three hypotheses.

| Required fit | Median allowance across the nine cells |
|---|---:|
| A separate nonincreasing curve per trace | 8.2835 pA |
| Every pair can share a curve, with its own shifts | 107.7620 pA |
| One nonincreasing curve with one shift per trace | 110.0125 pA |

The extra allowance for sharing a curve over fitting each trace separately ranged from 35.5395 to 177.6980 pA. In five cells simultaneous fitting cost more than fitting all pairs separately. Starting at 5 or 30 ms gave median joint errors of 110.0975 and 70.2960 pA. `scores.csv` also reports each protocol separately. Protocol 0 denotes pooling.

**Why the certificate works.** Measure time in 5 ms bins. If readings xᵢ(t) and xⱼ(u) differ by more than twice the allowance e, with the first larger, a shared nonincreasing profile requires

    sᵢ − sⱼ < u − t

for shifts s. Equality is forbidden because equal shifted times need a common value. Conversely, if all these inequalities hold, order the shifted times and use the running minimum of the upper error limits, grouping ties. The result is nonincreasing and within every interval. This argument allows arbitrary real shifts and makes no smoothness assumption.

The right sides are integers. Each directed cycle must have positive total lag. For n traces this condition suffices. Multiply each lag by n+1 and subtract one tick. Each simple positive cycle had total at least one and at most n edges, so its transformed total is still positive. Every nonpositive cycle becomes negative. Ordinary shortest-path feasibility now produces shifts in ticks of 1/(n+1) bins. The tick construction is exact on this grid.

For example, in cell 3 at 10 ms, the three current gaps 208.955, 233.576 and 331.729 pA force shift differences below −15, 11 and 4 bins respectively whenever e < 104.4775 pA. The three differences telescope to zero. Their strict upper bounds also sum to zero, a contradiction. At 104.4775 pA a joint fit exists. Every pair alone fits within 90.462 pA. In `certificates.json` the zero-based trace positions for the cycle are 17 → 9 → 10 → 17 in the filtered input order. Each edge stores its two positions, two bin indices and the raw positive gap.

`check_alignment.py` verifies all 135 comparisons independently using integer gaps, cycle sums, sorted shifted readings including ties, and separate pair and single-trace checks. The exact result concerns binned data. It neither supplies a physical noise bound nor identifies the cause of a discrepancy. A fit of the binned means does not by itself construct an underlying raw monotone signal with the specified moving averages.

## 2. What can we predict from the first 50 ms of retained data?

Models use the 10–60 ms window and forecast 28 five-millisecond averages from 60 to 200 ms. All boundaries are half-open. Mean absolute error is averaged over bins and sweeps within a test group, then equally over protocols and cells where applicable. Repeated sweeps do not count as independent cells.

The strongest internal comparison in `nested.csv` excludes the entire target cell **and** the entire target protocol from training. Inner validation repeats both exclusions on the remaining data to choose the bins, intercept option and ridge penalty independently for each model size. All ten single bins, 45 pairs and the full ten-bin set compete in their respective classes. The penalty is 0, 0.00001, 0.001 or 0.01 times the trace of the predictor Gram matrix. The five Kemp cells use settings and coefficients selected on all Clerx data.

| Nested comparison | One bin | Two bins | Ten bins | Pair wins vs one | Pair wins vs ten |
|---|---:|---:|---:|---:|---:|
| Clerx, pA | 15.913 | 9.784 | 9.831 | 9/9 | 5/9 |
| Kemp, pA | 14.105 | 5.746 | 8.862 | 4/5 | 4/5 |
| Kemp authors’ selected cells 1, 2 and 4, pA | 16.852 | 4.723 | 8.801 | 3/3 | 3/3 |

The second reading always started at 55 ms. In the 36 outer Clerx splits, the earlier reading started at 35, 40 or 45 ms in 3, 17 and 16 splits. The difference between two and ten inputs is small and mixed. Kemp cell 3 favoured one bin, 3.105 versus 6.975 pA.

**A failure worth retaining.** The earlier fixed pair of 10–15 and 55–60 ms at penalty 0.001 did worse than the final bin alone when trained on just the other protocols from the same cell, 16.058 versus 12.143 pA. This ordering reversed when training on the other cells and protocols together, 13.381 versus 15.857 pA. The data support a particular timing and training comparison. More measurements do not automatically help. See `transfer.csv`, `control_summary.csv` and `forecasts.csv`. In the last file, “last” is persistence. In the transfer tables “last” is fitted regression, while “keep” is persistence in the rival comparison.

## 3. Does the same predictor travel?

Full Clerx selection yielded a through-origin model with a 40–45 ms and a 55–60 ms reading, penalty 0.00001. The last-bin model uses penalty 0.01 and the ten-bin fit uses ordinary least squares. The following table fixes that specification. Clerx rows still refit coefficients excluding each test cell and protocol, but these settings were chosen after seeing the archive. Prefer the nested comparison above for internal performance. External forecasts use coefficients fitted once on Clerx. No UHN responses tune those coefficients.

| Fixed settings, mean absolute error | Last fitted | Pair | Ten | Persistence | Pair wins vs last fitted |
|---|---:|---:|---:|---:|---:|
| Clerx, pA | 15.776 | 9.513 | 9.543 | 152.552 | 9/9 |
| Kemp, pA | 14.105 | 5.746 | 8.862 | 74.089 | 4/5 |
| UHN, mV | 3.150 | 2.475 | 2.389 | 2.944 | 88/91 |
| UHN flat logged drive, mV | 2.308 | 2.010 | 2.560 | 1.933 | 36/39 |
| UHN discordant headers, dimensionless | 0.06330 | 0.03317 | 0.02459 | 0.05046 | 27/30 |

For UHN, the signal is each sweep's pre-input 20 ms median voltage minus the recorded voltage after release. Files receive equal weight across three selected steps each. The 39 flat-drive files are a subset of the 91. Here persistence wins on average. Across 91 files the pair beats a clipped exponential on only 53. Refitting coefficients on the remaining UHN files yielded 3.089 mV for the pair against 3.036 for one, reversing the mean advantage. These comparisons do not imply a mechanism shared by channel currents and neuronal voltages. The 30 files with discordant units contribute only a separate numerical sensitivity analysis. They cannot establish a physical replication. See `SCALE_FREE.md`.

**What carries the information?** In `coefficients.csv` all earlier weights are negative and all later weights positive. The pair combines level with recent change. Averaging the readings before fitting or using nonnegative weights did worse in each archive overall. In `matched.csv` two interleaved subsamples of 25 raw readings per bin matched the single bin's 50 readings in total. Both choices of sampling phase improved on the final bin in all nine cells, with errors of 9.683 and 9.588 pA. These are correlated samples. Equal counts do not guarantee equal effective precision.

A separate post hoc check projects the trained map onto its leading output direction. This stores one linear combination after reading both bins. Its full-training combination is proportional to late minus 0.40844 times early. This compression raised mean error from 9.513 to 11.595 pA on Clerx and from 2.475 to 2.726 mV on UHN. This tests a specific rank-one projection, leaving other summaries open. The `compression.py` script produces `compression.csv` and `rank_one.csv` during the voltage replay.

## Sources and attribution

- [Beattie et al. (2018)](https://doi.org/10.1113/JP275733) and [Clerx et al. (2019)](https://doi.org/10.1016/j.bpj.2019.08.001), room-temperature hERG recordings in CHO cells, [pinned repository](https://github.com/CardiacModelling/FourWaysOfFitting/tree/bb4cc2cde86eabeaeaf3ffea1b61a1b75cb3fc2c). Protocols 1–4 only. `sources.csv` lists 36 source hashes. `currents.csv` contains negative signed current averages in millionths of nA, equivalent to 0.001 pA per stored unit. `half.csv` contains interleaved phase averages in pA. See `LICENSE_Clerx.txt`.
- [Kemp et al. (2021)](https://doi.org/10.1085/jgp.202112923), five untreated wild-type HEK cell records at 37 °C and −110 mV. The study, cell system, temperature and voltage differ. See [the pinned archive](https://github.com/CardiacModelling/R56Q-modelling/tree/473bf7ab19f68b35e3adc353ff6ef5856b941dc1/data/Inactivation) and `external/LICENSE_Kemp.md`. These records had been used in earlier analyses.
- [Howard et al., DANDI 000293, release 0.220708.1652](https://doi.org/10.48324/dandi.000293/0.220708.1652), CC0 1.0. See `../voltage/README.md` and `../voltage/manifest.csv` for provenance, file codes and screening. Files need not be distinct donors.
