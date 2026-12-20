# Does earlier treatment history improve a forecast in later years?

[Eight follow-ups](../README.md) · [Reproduction and data access](../SOURCES.md)

18 December 2026. Three historical agricultural experiments. All results are secondary analyses, with no recommendation about managing crops. The Woburn comparison was chosen first. Broadbalk and Hoosfield are separate follow-ups with different estimands and weaker controls for field location. No pooled score is warranted.

## 1. Woburn wheat, the strongest test

**The primary screen failed.** The archive repeats two three-year histories, grass/clover without prior ley N and grass with prior ley N, before wheat. They differ as whole rotation programmes. Present-day wheat comparisons match year, block, a much older farmyard manure (FYM) category, cultivar, current N rank, exact N treatment code, quantity and number of applications. The current N levels change between eras. Rank zero remains zero throughout.

I split the data before scoring, retaining 1978–2000 for fitting (184 pairs). In each prediction I also withheld the physical block being evaluated from every training year. This leaves four training blocks. No yield from a test year enters any forecast. The baseline estimates a mean at each N rank and old FYM category. The candidate also separates the two prior rotations. Absolute errors average over the pair, then over pairs in the same year, then equally over years. Yields are t/ha at 85% dry matter. Positive gains mean lower error.

| Later wheat plots | Years | Pairs | Baseline MAE | With history | Gain | Better / tie / worse years |
|---|---|---:|---:|---:|---:|---:|
| Continuing three-year rotations | 2001–2018 | 140 | 1.817 | 1.803 | 0.78% | 5 / 6 / 7 |
| Rotations converted from eight-year to three-year | 2010–2018 | 72 | 1.888 | 1.861 | 1.39% | 4 / 3 / 2 |

The planned standard required a positive relative gain even after dropping any one test block. Removing block 5 changed the main result to −0.04%. Removing the two exceptional years 2007 and 2015 together gave +0.84%. The converted plots passed the screen with a minimum of +0.26% across the exclusions. They share the later years, blocks and weather of the main analysis. They are a secondary test, not independent replication. Four pairs lack yields, one in 2007, two in 2008 and one in 2015. None was imputed.

The main candidate always favoured the clover history. It correctly ordered 88 of 140 pairs, identical to a fixed sign guess. Its absolute forecast error for the signed difference rose by 4.23% versus predicting zero. The estimated mean gap was +0.841 t/ha against +0.354 observed. In the converted plots gap error fell 5.00%. Allowing earlier yields from the same plot makes a strong comparator. The historical mean of that main plot at the same N rank scored 1.799 t/ha in continuing plots versus 1.803 for the spatially held-out candidate. With access to all early blocks the labelled mean scored 1.789. Removing FYM from the spatially held-out labelled forecast gave 1.799. Small differences here should not be generalised.

### A near-zero mean can hide gaps in opposing directions

Restrict comparisons to year and FYM combinations with both zero and highest N ranks available. Let d equal yield after the grass/clover history minus yield after the grass history. Every entry below weights years equally. The counts refer to the paired observations, without weights.

| Plot group and current N | Signed mean d | Mean absolute d | Positive / negative | Same sign in both FYM strata |
|---|---:|---:|---:|---:|
| Continuing, zero | +0.991 | 1.180 | 28 / 6 | 10 / 16 years |
| Continuing, highest | +0.062 | 1.424 | 22 / 12 | 8 / 16 years |
| Converted, zero | +1.085 | 1.167 | 15 / 3 | 6 / 9 years |
| Converted, highest | +0.485 | 1.279 | 11 / 7 | 8 / 9 years |

In the continuing plots, only eight of 18 years showed smaller gaps in absolute magnitude after averaging within the year. The difference between mean absolute gap and absolute mean gap is exactly twice the smaller of the average positive part and average negative part. At the highest rank it is 1.362 t/ha. This establishes cancellation in the observed record. Plot noise and systematic differences can both generate such cancellation. The data do not establish that the previous rotations causally shifted each individual plot.

The high-minus-zero yield contrast after grass minus the same contrast after grass/clover equals the zero-rank gap minus the high-rank gap. Its mean was +0.929 t/ha, but only 11 of 18 yearly means were positive. Predicting this difference from earlier years raised error by 0.13% relative to predicting zero. In converted plots it raised error by 5.61%. The archive notes an abnormal 2007 amount, changes in timing, an additional N application in 1983 and spring wheat in 2015. Consequently these are contrasts of actual programme ranks, not equal physical treatment sizes across years.

### When the score itself discards information

Write each observed pair as m ± d/2 and predictions as a ± b/2. The pair's mean absolute error equals

    max(|m − a|, |d − b| / 2).

The identity follows by sorting the absolute magnitudes of the two terms in the sum and difference. When both possible half-gap errors lie inside the same larger midpoint error, changing the gap prediction cannot alter that score. Here the midpoint forecast is identical by construction. This identity explains all 105 exact ties among 140 continuing pairs. The labelled forecast won 23 pairs and lost 12. For the converted plots the counts were 53 ties, 11 wins and eight losses. This does not imply that a masked predictor is reliable.

Mean squared error instead equals (m − a)² + (d − b)²/4. Shared midpoint error supplied 85.0% of baseline squared loss in continuing plots. Adding rotation increased overall squared error by 0.65%, and increased gap squared error by 4.32%. These post hoc diagnostics demonstrate why a forecast of absolute levels and a forecast of the treatment contrast can deserve different verdicts. If the true pair total were already available, the optimal known midpoint would remove the first term. That is a different reconstruction task.

## 2. Broadbalk wheat, where plot identity competes

Use 1852–1888 for fitting and 1889–1925 for scoring. Two fixed strips received N2 or PKNaMg as their regular programme, and two others alternated the programmes annually. At each date each recipe has one fixed and one alternating counterpart. An early mean retaining that history improved grain MAE by 9.44% and straw MAE by 13.59% relative to the mean for current recipe alone. The grain gain outside years with designated mineral omissions was 9.30%. There are only four strips, and timing changed historically. The programme names denote the source schedule.

The difference between alternating and fixed strips when both received N2 was positive in all 37 test years, averaging 0.665 source units for grain. It was positive in only 21 of 37 under the mineral programme. The history forecast improved grain gap MAE 41.61% versus zero. Reusing the previous year's observed same-recipe gap improved 24.43%. However a regression with strip offsets and current recipe almost matched the yield result (9.01% gain). Strip identity determines whether alternation occurs. Current recipe plus strip identity therefore encodes the exposure history. This design cannot separate stable plot effects from history. The 37 years are not 37 independent fields.

## 3. Hoosfield spring barley, a descriptive withdrawal check

The formerly manured programme received farmyard manure in 1852–1871. The reference treatment did not. In all 16 published mean periods from 1872 through 2015, the former mean exceeds the reference. This describes period means, not annual wins. Before any 1968 subplot change, using the final training gap through 1911 gave 0.118 t/ha MAE over five test periods ending in 1961 versus 0.612 for zero, while an extrapolated linear trend was 42.32% worse than zero. Training through 1961, the early mean gap improved error by 31.23% versus zero across seven later periods. A last-gap forecast improved by 40.18% and a linear trend by 41.39%.

Management and periods changed. From 1968 these are subplots receiving zero N in the measured year. Subplot N rates rotated after 1974. There is one historical treatment pair and the comparison cannot establish continuous absence of later inputs, permanent biological memory, treatment independence or a causal recovery time.

## Sources and attribution

- Glendining, Poulton, Macdonald, MacLaren and Clark (2022). [Woburn Ley-arable experiment, yields of wheat as first test crop, 1976–2018](https://doi.org/10.23637/wrn3-wheat7618-01). Electronic Rothamsted Archive, Rothamsted Research. [Original archive](https://www.era.rothamsted.ac.uk/metadata/wrn3/WH7618/01-WH7618.zip), CC BY 4.0. The historic FYM labels are used as recorded. Source notes differ on the final application year, so no precise elapsed time is inferred from that label.
- Rothamsted Research (2017). [Hoosfield mean long-term spring barley yields 1852–2015](https://doi.org/10.23637/KeyRefOAHByields), [original CSV](https://www.era.rothamsted.ac.uk/metadata/rhb2/HBYields/01-HB-YieldsJune2017.csv), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Both site datasets are unchanged. All contrasts and predictions are derived independently.
- Broadbalk source archive distributed in Kevin Wright, [agridat 1.27](https://github.com/cran/agridat/tree/522df4238c4cb7ba731c20fddccc99bf8fd04e03), MIT licence. The [data dictionary](https://search.r-project.org/CRAN/refmans/agridat/html/broadbalk.wheat.html) identifies Andrews and Herzberg, Data (Springer, 1985). The [Rothamsted historical plot plan](https://www.era.rothamsted.ac.uk/metadata/rbk1/01-rbk1-plan1852-1925.pdf) confirms assignments. The source labels the grain and straw series in tonnes. Only within-source differences and relative errors are compared.
