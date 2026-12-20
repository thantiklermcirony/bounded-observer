# Does the winning prediction rule change with the size of the target?

[Eight follow-ups](../README.md) · [Reproduction and data access](../SOURCES.md)

**Neither new dataset repeated the Swedish result at study level.** In Puerto Rico separate rates for small and large trees helped on both targets. In Arizona separate rates by prior encounter hurt on both under the planned weighting. The individual–group reversal occurred locally in both studies and the reverse pattern occurred too. These are descriptions of specific fixed predictors and losses. An optimal observer can always ignore a cost-free measurement.

## Test set before scoring

PLAN.md and ACQUISITION.md record the local design and data rules. They were fixed before evaluating either new study. Prior Swedish and Michigan analyses were known. This was an internal holdout, without public preregistration. Harvard Forest HF253 was considered but the public CSV endpoints tried were inaccessible. The Swedish result of interest was improved individual squared error paired with worse squared error of a group's observed fraction.

Hold one location out of fitting, including every year of that location. Fit a common probability from everyone else. Compare with probabilities fitted separately to the two baseline categories elsewhere. Each rule predicts the group's fraction by averaging its individual predictions. On the individual target take the average squared error of the individual binary outcomes. For the group target take the squared error of the average outcome. Average errors over cohorts in a location and then equally over locations. Percent reduction is 100 × (1 − mean two-rate loss / mean common loss). Negative means the two-rate rule lost.

| Primary study | Starts | Locations | Groups | Individual loss, common to two rates | Group loss, common to two rates | Relative reductions |
|---|---:|---:|---:|---:|---:|---:|
| Luquillo tree survival | 903 | 20 | 20 | 0.13986 to 0.13799 | 0.00865 to 0.00831 | +1.34%, +3.93% |
| Portal rodent detection | 8,075 | 24 | 472 | 0.23674 to 0.24343 | 0.06023 to 0.07093 | −2.83%, −17.76% |

Only one region per archive was studied. Neighbouring locations can share weather, intervention history, species and measurement conditions. The tests provide no country-level independence or claim about medical outcomes. These are spatial holdouts. Weather and time can be shared across training and scoring locations. The Portal response is a **subsequent detection**, not an inference about death.

## Looking at every eligible cohort

| Groups with at least two members | Both gains positive | Individual positive only | Group positive only | Both negative |
|---|---:|---:|---:|---:|
| Luquillo, 20 cells | 8 | 4 | 5 | 3 |
| Portal, 432 plot-years | 164 | 101 | 59 | 108 |

Forty other Portal plot-years were singletons. Including all 472, the counts in column order are 173, 101, 59 and 139. No primary ties occurred. A sign count includes negligible changes and does not imply the difference is statistically meaningful. Removing any one of the 20 or 24 locations from both training and scoring, with complete refitting, preserved the respective pair of aggregate signs in all 44 checks. The secondary 50 m forest grid gave +1.88% and +5.30%. Defining animal cohorts by session instead of year gave −1.70% and −6.97%. Restricting training to 2001–13 at other plots and testing 2014–24 gave −3.56% and −21.56% over 3,751 animals, 209 groups and 24 plots.

For a group of n, denote the common-minus-two-rate individual gain by I and the gain on the full fraction by C. For a uniform sample of m members without replacement, the mean squared gain over all such subsets is C + (n − m)(I − C) / [m(n − 1)]. This follows by expanding the square of the sample mean of each rule's errors. A singleton uses I = C. At cap k take m = min(n,k), keeping the original weights. The two main mean curves never changed sign for any integer cap. This does not contradict the identity, which describes how the error changes, without predicting universal signs.

## Would a more cautious version help?

Shrink the difference between each stage prediction and the common probability by λ between zero and one. In every outer fit hold out each remaining training location in turn. Estimate λ separately for individual and group loss on these inner predictions. With e equal to observed minus common and d equal to two-rate minus common, the optimum is the weighted mean of ed divided by the weighted mean of d², clipped to [0,1]. Use zero for a zero denominator and the respective loss weights for each target. Score both versions under both losses in the outer locations.

- In Luquillo, tuning to group loss kept the full two-rate rule in every fold. Tuning to individual loss averaged λ = 0.854 and improved the two targets by 1.18% and 3.50% over the common rule.
- In Portal, tuning to group loss selected λ = 0 in every fold. This exactly matched the common rule. Tuning to individual loss averaged λ = 0.017 and lost by 0.50% and 2.00%. A second calculation recovered all 136 parameters across the primary and time-holdout folds within 5 × 10⁻¹⁴.

## Why the weighting mattered

These checks were added after seeing the primary results. They do not replace the primary comparison. See [secondary tests](SECONDARY.md).

Three Portal plots, 10, 16 and 23, were designated removal throughout 2001–24. Their 47 eligible tags were only 0.58% of the sample, yet their combined weight was 12.5% under equal plots. Baseline detection on such a plot can have a qualitatively different meaning from baseline detection on a control plot. Leaving the forecasts unchanged but weighting each starting animal equally gave +2.05% individual and +1.48% group gains. In the second calculation each group loss is weighted by the number of starting animals. These are two different questions about whose errors count.

Define the score as (1 − w) × equal-plot loss + w × equal-animal loss. Since gains are linear before taking percentages, individual gain crosses zero at w ≈ 0.572 and group gain at w ≈ 0.975. The Swedish sign combination appears between those weights by construction. These are empirical scoring thresholds only.

Refitting after excluding those three plots left +0.89% and −4.65% gains. Further restricting to baselines on plots designated control in both sessions, without reenrolling later records, gave +1.84% and +4.29% over 4,642 starts. Using only plots classified control throughout 2001–24 gave +2.02% and +0.52% over 1,962 starts on just four plots. These sensitivities illustrate heterogeneity. None estimates a causal treatment effect.

## Sources and attribution

- [Luquillo, Puerto Rico](https://rdrr.io/github/forestgeo/fgeo.opendata/man/census_luquillo.html). CTFS–ForestGEO, Mauro Lepore and Jess Zimmerman, [fgeo.opendata](https://github.com/forestgeo/fgeo.opendata/tree/8379514a95c229b767470718d24607ff72c6d31f), GPL-3. Link the two 1,000-tree random examples by ID. There were 957 with tree status alive in census 5, of which 903 had measured diameter and 461 were under 100 mm. Use 100 m cells, and tree rather than stem status A vs D at census 6. Recorded dates span 2011–12 and 2016. Diameter is not age. Missing diameters are excluded. The sample includes multiple species.
- [Portal Project](https://portal.weecology.org/publication/ernest2018portal/), [pinned data and definitions](https://github.com/weecology/PortalData/tree/18698ae96b0b2d47a88fdb3e0116af0aac75f834), [archive](https://doi.org/10.5281/zenodo.1215988), CC0. Of 89 usable pairs of consecutive periods, each ID enters at its first qualifying baseline. The first category consists of 4,949 newly recorded PIT IDs. Previously seen individuals have an earlier eligible historical record, without requiring that earlier record to fall on a scoring occasion. The outcome is next-session detection anywhere in the 24-plot study. Failure to detect can reflect movement, removal, observation effort or true loss. Grouping by baseline year summarises several one-step forecasts retrospectively. The year's complete membership would not be known on 1 January.

The analysis scripts and derived summaries in this directory are distributed under [GPL v3](COPYING). The [Portal data dedication](metadata/PortalData_LICENSE) applies to that source. Counts in alternative views overlap. Do not add their denominators.
