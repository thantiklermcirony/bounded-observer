# A test that uses only paired outcomes

[Main theorem](Shares.md) · [Calculation](trial.py) · [Numbers](trial.txt) · [Checks of the response law](shares.txt)

**Prospective design. No subjects or apparatus have been tested.** Interpreting shares as outcome probabilities is an additional hypothesis. The mathematics also covers deterministic shares, which could be measured directly.

## First test the premise

A pair calibration that is transferable between reports is a strong condition. Let $J_{ab}^{abc}$ denote the response of the share at $a$ to the log reading at $b$ with $c$ present. At the same site $a$ compare the responses to two others. On three reports with neighbors $(b,c),(c,d),(d,b)$ the model requires

$$
\frac{J_{ab}^{abc}}{J_{ac}^{abc}}
\frac{J_{ac}^{acd}}{J_{ad}^{acd}}
\frac{J_{ad}^{adb}}{J_{ab}^{adb}}=1.
$$

A persistent failure after accounting for derivative estimation, drift and uncertainty would reject the common calibration. Before testing, specify the perturbation size, error budget, acceptable departure from one and which readings will be held out. Passing one loop cannot establish global compatibility.

For an explicit rival mix the triangle shares equally with the normalized inverse readings $p_i=(1/a_i)/\sum_j(1/a_j)$. Conservation, scale invariance and symmetric positive log responses survive. The loop at $(1,0.02,2,80)$ gives **1.3070561**. The two unmixed laws each give one. This demonstrates that positivity and reciprocity alone cannot do the job.

## Then distinguish the two families

At equal readings both normalized solutions in [Two](Two.md) give one third. Even the cross derivatives of the two families can be made equal there by changing the free power calibration. With raw exponent $\sigma$ the additive family gives $\sigma/(2\pi\sqrt3)$ and the geometric one gives $\sigma/18$. An independent calibration or a test insensitive to this nuisance is needed.

Choose two reports that share the **same two physical inputs** 1 and 2. Change only the third. Let $p$ be the original distribution and $q$ the changed one. For any law that assigns a fixed positive score to each input and divides by the sum of the three scores, regardless of the calibration,

$$
p_2 q_1=p_1 q_2.
$$

This includes the geometric link. The condition is closely related to the choice axiom studied by [Luce](https://scholarpedia.org/article/Luce%27s_choice_axiom). The new question here is whether the old shares can also survive an entire subdivision.

For a worked alternative take calibrated inputs $(1,9,81)$ and replace the third by the neutral reading from [Insertion](Insert.md), approximately $0.546424672$. The values are selected to illustrate separation. They are not a prediction that any existing system uses that calibration.

| Input | Original share | Changed share |
|---|---:|---:|
| 1 | 0.783790 | 0.381419 |
| 2 | 0.193973 | 0.048210 |
| Third | 0.022236 | 0.570370 |

The triangle law gives $p_2q_1-p_1q_2=0.0361984$. Even if a fixed-score model fits the original shares perfectly and chooses any score for the added site, it cannot preserve all three old shares in the full subdivision. Normalize its new score to $t$ times the old total. Its residuals are

$$
e_i(t)=p_i\left[\sum_{j\ne i}\frac1{1-p_j+t}-1\right].
$$

Every residual decreases strictly. The smallest possible largest absolute residual occurs where the largest and the negative of the smallest coincide. Bisection yields $t\simeq1.197786$ and a discrepancy of **0.032368** in at least one old share.

## A finite test without derivative estimates

1. Fix the two settings, the common labels and the following decision before collecting data. Randomize which setting is sampled first and reset between draws. Require independent, stationary draws at each setting with no outcome-dependent exclusions.
2. Form an independent pair of outcomes, one at each setting. Count A for (2,1) and B for (1,2), ordered by setting. Record all other outcomes, including any missing trials. The model assumes complete categorical outcomes. Stop at 240 A or B pairs or 3,000 total pairs, whichever occurs first.
3. With fewer than 240 informative pairs, report inconclusive. Otherwise reject the equal-odds null in this specified direction if A occurs at least 141 times among the first 240 informative pairs.

Under the null the signs of informative pairs are independent fair coins and independent of their locations. The one-sided false-rejection probability is at most **0.0039995**, computed from an exact binomial tail. Under the specified triangle alternative, about 11.18% of pairs are informative and the A fraction among those is about 66.19%. The calculated power including the cap is about **99.33%**. These values apply to the stated design. They do not account for searching over settings in an observed dataset, hidden correlations, uncertain implementation or drifting labels.

A positive result here rejects a fixed-score explanation in that setting. Many other context-dependent rules could produce the same contrast. The full triangle claim requires independent tests of its response law, the calibrated values and the unchanged shares at all three old sites. Running the formula on a machine programmed to produce it would verify implementation alone.
