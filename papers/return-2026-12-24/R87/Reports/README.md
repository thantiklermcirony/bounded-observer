# Can a person's recent ratings help predict their later ones?

[Essay](../What-remains.md) · [Original plan for this extension](Plan.md) · [Analysis](check.py) · [Full results](results.txt) · [Post-hoc control](shuffle.py) · [Control results](control.txt)

We examined a narrow version of the five-dimensional idea. Can a fifth independent linear summary of recent happiness reports improve prediction of the next six ratings beyond four? This is a question about forecasting from one reporting channel. It is possible to miss many features of human experience with such a channel.

## People and observations

We used the public [registered replication by Vanhasbroeck and colleagues](https://doi.org/10.1080/02699931.2021.1891863) and its [source archive](https://osf.io/download/9g2zw/). The present reanalysis is exploratory. The team had previously analysed these same people. We saved the [local plan](Plan.md) before running this extension. It has no independent timestamp. Reproduction needs the original archive, with the digest specified in the [instructions](../Checks.md).

The study contains 2,976 valid happiness reports from 50 people. Each person repeatedly made choices involving certain outcomes and gambles. On a subset of trials they reported how happy they felt. As a cross-check we repeated a comparison from the earlier Bounded Observer work. Among 40 people with both kinds of zero payout after gambling, 31 gave a higher average happiness rating after escaping a possible loss than after missing a possible gain. The paired average difference was **7.68 points** on a 100-point scale. Choice selection, available options and earlier outcomes can differ. The comparison holds the payout fixed. It does not isolate an emotion or a causal effect. With two equally likely outcomes the deviation from the expected value is half the deviation from the unrealized alternative, making those accounts hard to separate here.

## Forecast experiment

After at least ten older ratings we subtract their mean from the six recent and six subsequent reports. Fit an intercept and a rank-constrained linear map from the recent six to the subsequent six. Fit the weights on 49 people, predict the other person, and repeat for every person. Only earlier ratings of the held-out person enter each forecast. The rank counts directions in a linear relation between two report windows. The baseline adds information at every rank.

Each training person has equal total weight. In centered weighted coordinates write the past and future matrices as $X,Y$. Use least squares $G=X^+Y$, then project $XG$ onto its leading $r$ right singular directions. This minimizes training squared error at the stated rank because the unconstrained residual is orthogonal to the column space of $X$. Restore the intercept for forecasts. The code checks the singular values against a second eigenvalue calculation and verifies both endpoints.

| Number of summaries | Mean squared forecast error on 0–1 scale |
|---:|---:|
| 0 | 0.0236230 |
| 1 | 0.0195004 |
| 2 | 0.0194817 |
| 3 | 0.0195241 |
| 4 | 0.0195442 |
| 5 | 0.0195574 |
| 6 | 0.0195695 |
| Latest rating only, plus older reference | 0.0201920 |

There were **1,926 forecast origins**. One summary improved mean squared error by **17.45%** relative to zero, with 38 of 50 improving. Rank two had the smallest error, very close to rank one. Moving from four to five worsened average error by 0.067%, with 26 improving and 24 worsening. The descriptive 95% resampling interval for the absolute reduction was −0.0000401 to +0.0000030. Its construction holds predictions fixed and resamples people. Training sets overlap. It is unsuitable as an equivalence test or a confidence statement about an underlying dimension.

Spacing the origins six reports apart left 346 origins. Their target windows are disjoint, though previous targets can become subsequent inputs. The improvement from one over zero persisted. Five still gave no gain over four. Removing the level of each window changes the target and greatly reduces the advantage of a recent summary. None of these runs establishes a unique optimal rank.

### A check against a mathematical artefact

Both windows subtract the same estimated older mean. Even independent observations can then seem to carry memory. For independent ratings of variance $v$ and $m$ older reports, each centered value has variance $v(1+1/m)$ and every cross-window covariance is $v/m$. The optimal linear prediction of each future deviation uses the sum of six recent deviations divided by $m+6$. Its population error reduction relative to zero is $6/((m+1)(m+6))$, at most 3.41% for $m\ge10$. This calculation assumes a fixed $m$, independent identically distributed reports and known population moments. It is no bound for our fitted sample.

In a separate **post-hoc** check we shuffled the order within each person 199 times and refit the entire procedure, retaining scale habits, overlapping windows and the common baseline calculation. Rank one's relative gain averaged **0.50%**, reaching at most **2.73%**. None reached the observed 17.45%. The fifth-direction result fell well inside the shuffled range. Order carries predictive information in this task. Possible explanations include a persistent emotional state, task structure, changing expectations, fatigue, anchoring on previous reports and drift in scale use. The shuffle disrupts all of them.

## A stronger test of self-knowledge

Imagine two people deciding whether to keep working together after a setback. Before the outcome, elicit each person's estimate of success, how much they value the outcome, expected feeling after failure, and what they think their partner expects. Use voluntary tasks with the same final outcome. Independently vary chances, alternatives and how much the two people need each other. Keep probability and importance separate.

1. Fit a forecast of later reports and decisions on prior data. Freeze the forecast for each case. Randomly show it privately before the decision or withhold it until afterwards. Include an attention-matched neutral message and ask whether the person believed the forecast.
2. Record a new expectation, private feeling, decision to continue, effort and later recall. Contrast results with the unshown prediction. Use randomized assignment for the primary effect of disclosure, even if someone ignores the message. Compare personal forecasts to those based on the task alone in the unexposed group.
3. Test competing explanations on a new group. A mere persistence model can predict ratings yet fail on decisions. A belief-update account should forecast how disclosure changes a choice before seeing the answer. If the effect disappears with the neutral message control, revisit the explanation. Evidence of changed behaviour alone would not identify its mechanism.
4. For a dimensional claim, specify at least five independently varied inputs and five separately measured response functions. Estimate the matrix of local changes near one common baseline in an independent sample. A full rank of five would rule out smooth models in which **all** those effects pass through fewer than five state coordinates. This follows from the chain rule. Direct effects, pooling different people, correlated errors or fitting a finite difference too far from the baseline can defeat the inference. A credible lower bound needs uncertainty on the smallest singular value, replication and checks at smaller intervention sizes. It would still concern that causal model.

No new experiment was run. Disclosure that alters decisions, and the use of sensitive reports, require voluntary participation, a privacy plan and appropriate review. The underlying question about how forecasts can change the future also arises in [performative prediction](https://proceedings.mlr.press/v119/perdomo20a.html).
