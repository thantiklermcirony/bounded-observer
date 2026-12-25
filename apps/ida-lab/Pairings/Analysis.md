# Can someone put an intention down and still get it back?

**Daniel John Murray · IDA · Exploratory reanalysis of an existing student study**

[Calculation](choice.py) · [Transcript](choice.txt) · [Six group tables](aggregate.json)

Two groups both received reminders. One was told to expect them with 100% certainty and the other with 50%. They got almost exactly the same fraction of later targets right, **75.48% versus 75.45%**. Yet 26 of 52 in the first group and 18 of 56 in the second both made no mention of the intention on four probes and got at least three targets right. How much does the answer depend on choosing that particular definition of success?

**What we found.** With reminders present, all 34 ways we allowed for combining some later success with at most two mentions favoured the group told 100%. But the narrowest lead could reverse if a single participant crossed the scoring boundary. Allow a third mention and the difference can reverse direction with the same recorded outcomes. The thirty-four rules score the same groups. They are not independent replications.

## What was recorded

[Connor Dupre and B. Hunter Ball (2026)](https://doi.org/10.3758/s13423-026-02985-6) studied prospective memory. Students performed an ongoing word task, reported what they were thinking about on four probes, and had four opportunities to notice a target and supply the associated word. The counts here come from session two, after earlier experience with the task. A probe mentioning the intention indicates a reported thought at that instant. No mention could mean attention to the ongoing task, unrelated thoughts or forgetting. These records never ask whether changing focus was chosen or felt easy.

The [earlier IDA replay](https://github.com/thantiklermcirony/bounded-observer/blob/671b44c19c806fe5b37699ba8fda2af55510eed9/apps/ida-lab/Return/README.md) compared reminder presence with absence under the same instruction. Here we change the **instruction comparison** while holding actual delivery fixed within each sample. All denominators count retained people, except the final column, which counts four target opportunities per person.

| Cell | Information given | Session two reminder | People | No mention and 3 or 4 correct | Correct targets |
|---|---|---|---:|---:|---:|
| E3-1 | No reminder instruction | Absent | 55 | 0 | 53/220 |
| E3-2 | 50% | Shown | 56 | 18 | 169/224 |
| E3-3 | 100% | Shown | 52 | 26 | 157/208 |
| E4-1 | No reminder instruction | Absent | 53 | 4 | 62/212 |
| E4-2 | 50% | Absent | 53 | 2 | 44/212 |
| E4-3 | 100% | Absent | 51 | 4 | 31/204 |

We subtract E3-2 from E3-3 and separately E4-2 from E4-3. The two controls are shown to make the exclusions explicit. They did not receive a probability instruction or the same history of reminder support. Pooling them into either contrast would change the question. E3 and E4 were successive, separate experiments. The retained groups sum to 163 and 157 students respectively. In both experiments groups 2 and 3 had already experienced reminders in session one. Each percentage compares different people. The analysis does not establish an individual change, a causal effect of trust, or a clinical benefit. Instructions need not equal beliefs. A reminder unexpectedly absent after an assurance differs from a planned test of independent recall.

## Every way of scoring within a stated family

For 0, 1, 2, 3 and 4 mentions respectively, write down the minimum number of correct targets required. Use 5 to reject that row entirely. For example, **35555** means at least three correct and no mentions. **23455** requires two correct with no mention, three with one, four with two, and rejects three or four mentions.

We require at least one correct target. A better return cannot lose credit and fewer mentions cannot lose credit at the same return score. Those are proposed priorities and a person may reject them. The five thresholds therefore form a nondecreasing list from 1 through 5. There are $\binom{9}{5}-1=125$ nonempty rules after dropping the never-pass rule. A cap of two forces the last two thresholds to 5. This leaves $\binom{7}{3}-1=34$. Each cell's score is the fraction of everyone in the cell meeting the rule. The file's group-level mean ongoing accuracy cannot be paired with individual outcomes and is excluded.

| Largest permitted mention count | Rules | E3 positive | E3 range in points | E4 positive | E4 range in points |
|---:|---:|---:|---:|---:|---:|
| 0 | 4 | 4 | +7.28 to +18.68 | 4 | +1.96 to +6.25 |
| 1 | 14 | 14 | +4.12 to +21.70 | 12 | −3.18 to +8.21 |
| 2 | 34 | 34 | +0.96 to +21.70 | 22 | −6.88 to +8.21 |
| 3 | 69 | 68 | −2.34 to +21.70 | 33 | −8.77 to +8.21 |
| 4 | 125 | 116 | −3.98 to +21.70 | 44 | −12.47 to +8.21 |

All differences use percentage points, 100% instruction minus 50%. The rows are nested. No tested rule tied in either sample. A larger count of positive rules is not a probability that the cue helps. The cap of two was identified while inspecting the table. It is not a validated human threshold.

**A stronger descriptive statement.** Any score on this grid between zero and one, with maximum one, the same monotonicity and zero credit for no correct answer or more than two mentions, yields an E3 difference between +0.96 and +21.70 points up to rounding. For each level above zero through one, mark the cells whose score reaches that level. This is one of the 34 rules. The average over all such levels reproduces the score of each cell and therefore also reproduces the group contrast. This statement is about the fixed counts, conditional on the scoring choices.

## Two ways the conclusion changes

1. **One person's classification.** The smallest E3 lead with cap two occurs at 44455, requiring perfect return. The gap is $20/52-21/56=1/104$. Move one passing person in the 100% group below that boundary and the gap becomes $-1/104$. Move one failing person in the 50% group above it instead and the gap becomes $-3/364$. These are sensitivity checks. We have no evidence that a recorded answer was wrong.
2. **One scoring decision.** Keep perfect return and now allow a third mention. Rule 44445 gives $22/52-25/56=-17/728$, or −2.34 points, without changing any data. If only perfect retrieval matters, 44444 gives −3.98 points. Maximizing retrieval alone and reducing the need to keep a task in mind can lead to different evaluations.

### How uncertain are the comparisons?

The table describes a fixed set of students. As a conservative illustration, suppose people are independently sampled within and across the compared groups, sample sizes fixed, and outcomes measured without selection bias for the population of interest. A difference in binary group proportions with sizes $n_3,n_2$ has a two-sided Hoeffding bound of $2\exp(-2d^2/(1/n_3+1/n_2))$ at deviation $d$. Each person's coefficient is $1/n_3$ or $-1/n_2$, so the sum of squared ranges is $1/n_3+1/n_2$. For all 250 comparisons together a union bound gives the 95% radius

$$
d=\sqrt{(1/n_3+1/n_2)\log(2\times250/0.05)/2}.
$$

This gives **41.33 points for E3 and 42.09 for E4**. Every contrast includes zero under these conservative simultaneous intervals. They cover the specified rule family under the stated assumptions. They cannot correct exclusions, reporting effects or other exploratory searches. A wide interval does not prove the two instructions equivalent.

## A prediction to test

Choose a rule and the smallest worthwhile benefit with participants before collecting new observations. Keep actual delivery identical. Randomize when people learn truthful information about that delivery. Before the later message appears, ask whether they could turn to the activity they chose at acceptable effort. Record later retrieval separately, along with changes of mind, interruptions and unwanted effects. Compare with ordinary quiet or existing plans before claiming net benefit. An improvement in later retrieval alone leaves the hypothesis about relief during the pause unsupported. A sufficiently precise exclusion of a useful improvement in the pause would retire that proposal for the tested setting. This would require independent review and consent. The existing counts supply no such report of ease.

## Reproduction and attribution

Run **python -B choice.py** with Python 3.10 or later. The script reads the local [aggregate](aggregate.json), checks its digest and the six cell sizes, enumerates the thresholds two ways, and computes counts and contrasts with exact fractions. The illustrative uncertainty radii use floating point. Compare with [choice.txt](choice.txt).

* Connor Dupre and B. Hunter Ball, *Let it go: How trusted reminders alter intention maintenance*, Psychonomic Bulletin & Review 33, 211 (2026). [Article](https://doi.org/10.3758/s13423-026-02985-6) · [Open text](https://pmc.ncbi.nlm.nih.gov/articles/PMC13486017/) · [Data project](https://osf.io/xj5mk/). The article is © the authors, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The additional scoring rules, sensitivity checks and interpretation here are our own.
* The input is a byte copy of [Daniel John Murray's six aggregate tables](https://github.com/thantiklermcirony/bounded-observer/blob/671b44c19c806fe5b37699ba8fda2af55510eed9/apps/ida-lab/Return/aggregate.json), derived from the authors' public study files. The [original aggregation script](https://github.com/thantiklermcirony/bounded-observer/blob/671b44c19c806fe5b37699ba8fda2af55510eed9/apps/ida-lab/Return/check.py) documents the cell mapping and source verification. No individual records are included. The [OSF project metadata](https://api.osf.io/v2/nodes/xj5mk/) did not identify a separate data licence when checked. No licence for the underlying data is inferred from the article.
* Original analysis text © 2026 Daniel John Murray, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). New code follows the [repository MIT licence](https://github.com/thantiklermcirony/bounded-observer/blob/671b44c19c806fe5b37699ba8fda2af55510eed9/LICENSE). Underlying third-party materials retain their own terms.
