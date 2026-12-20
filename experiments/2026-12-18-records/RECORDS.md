# The value of keeping a distinction

[Study index](README.md) · [Tests](TESTS.md)

Consider a record $R$, an extra reading $Z$ and a target $Y$. In one case $Z$ describes an earlier event. In another it is a second view of the same event. The comparison is always between what can be done with $R$ and with $(R,Z)$ at the decision deadline. Neither record includes information that would be unavailable at that time.

## 1. What is exactly recoverable?

Fix a set of admissible histories and an operation, including the permitted precision. A target $Q$ factors through a record $R$ if and only if it takes the same value on all histories that have the same record. Necessity follows by applying the proposed function to identical inputs. For sufficiency, assign each attainable record the common value of $Q$ on that set of histories.

This criterion can be applied to a vector of future outcomes or distributions indexed by permitted interventions. Two histories equivalent for passive observation can be distinguishable under a new intervention. For a bounded scalar target and worst-case absolute error, the best attainable error within a record class is half the difference between its supremum and infimum. The midpoint attains that bound. The triangle inequality prevents any smaller bound. An added observation can split this class without shrinking the worst remaining range.

See the [plant decision problem](biofinal/plants/README.md) for a related construction with a curvature assumption. The earlier [echo example](../../observatory/echo/README.md) changes what the observer is allowed to do.

## 2. How much forecast error can it remove?

Assume a fixed joint distribution and a square-integrable scalar outcome. Write $m=E[Y\mid R]$ and $n=E[Y\mid R,Z]$. The minimum squared error improvement is

$$
E[(Y-m)^2]-E[(Y-n)^2]=E[(n-m)^2].
$$

Expand the first square about $n$. The cross term vanishes after conditioning on $(R,Z)$. For a bit outcome the loss is the Brier score. For any fitted predictors $f(R)$ and $g(R,Z)$, the actual gain is

$$
E[(n-m)^2]+E[(m-f)^2]-E[(n-g)^2].
$$

The last term can dominate. A fitted model that loses on new data need not have been given a useless reading. The channel study uses **absolute error**. Its optimal target would be a conditional median. The squared-error identity cannot be applied to those percentages.

## 3. A bit with a computable price

Consider a fixed probe after one of the twenty equally likely circuit labels $U$. In this design alone, suppose $`E[Y\mid U]=a+d\,p_U`$ where $p_U$ is the ideal probability of reading one in that preceding circuit and $d\ne0$. Let $B=1[p_U>1/2]$. Both groups have ten members. The [ideal table](wcheck/main/README.md) gives

$$
E[p_U]=0.6,\quad \mathrm{Var}(p_U)=0.09,\quad
E[p_U\mid B]=0.6\pm(0.2+\sqrt{2}/20).
$$

By section 2 the fraction of the maximum possible Brier gain over a constant predictor retained by the bit is

$$
\frac{\mathrm{Var}(E[p_U\mid B])}{\mathrm{Var}(p_U)}
=\frac{(0.2+\sqrt{2}/20)^2}{0.09}
=0.8142696805\ldots
$$

This is a conditional calculation. If $d=0$ there is no gain to divide by. With different label frequencies, nonlinear response, additional history or a varying target the fraction can change. A response varying only **within** each group with the same group mean yields zero retained fraction. A response constant within each group with different group means yields one.

| Number | Denominator | How it was obtained |
|---|---|---|
| 81.43% | Possible full-label Brier gain in the fixed-probe affine model | The distribution of twenty ideal settings alone |
| 0.0076% | Baseline readout Brier score | Relative gain in the [47 held-out jobs](circuits/README.md) |
| 72.13% | Absolute raw pooled determinant on March 81 | [Equalising high and low predecessor groups](wcheck/main/README.md) |
| 85.64% | The earlier absolute witness under that analysis convention | [Earlier three-lag extrapolation](wcheck/sources/README.md) with large uncertainty |

These percentages cannot be combined. Even a perfect estimate of the Brier gain need not fix the direction of a determinant shift. For a common readout shift the signed cofactor sum cancels. For a shift that varies by target the same terms can reinforce one another.

### Which history matters after measurement?

Let $M$ be the first observed bit and $B$ the preceding setting class. For an ideal predictor, the incremental gain after observing $M$ is the mean squared difference between the conditional means given $(M,B)$ and given $M$ alone. This is zero exactly when the two conditional means agree almost surely. With binary $Y$ this suffices for conditional independence of $Y$ and $B$ given $M$ on the observed support. If a common context varies, include it in both records.

A useful check follows by expanding within each stratum of $M$. Let $w$ be the fraction with $B=1$ in that stratum and let $q_1,q_0$ be its two conditional response probabilities. The stratum contributes $w(1-w)(q_1-q_0)^2$ times its frequency. A missing group supplies no comparison. The marginal archive cannot determine this quantity. The [fixed-probe lab checks](one-bit/README.md) construct two models that agree on all the marginal probabilities and disagree after conditioning. A positive gain can justify keeping the bit even when it does not identify the causal path.

## 4. When would an extra reading change a decision?

Let an action $a$ be chosen from a finite set with integrable loss $L(Y,a)$. Define $l_a=E[L(Y,a)\mid R,Z]$. The expected value of free access to $Z$ is

$$
E\left[\min_a E[l_a\mid R]-E[\min_a l_a\mid R]\right]\ge0.
$$

Choose an optimal action using only $R$. Its conditional excess loss given $(R,Z)$ is nonnegative. Averaging gives the expression above. The value is zero exactly when that coarse optimum remains optimal almost surely after seeing $Z$, allowing ties. For an observation that costs a fixed amount, compare this value with the cost in the same units. If taking the measurement changes the system, specify the two intervention distributions instead.

For example, a hidden bit shifts a success probability from its mean 0.7 to either 0.6 or 0.8 with equal chance. Knowing the bit saves 0.01 in Brier loss. A decision that only asks whether the chance exceeds one half never changes. The best 0–1 loss is 0.3 with either record. A decision threshold of 0.75 separates the cases.

## 5. Boundaries of the comparison

| Item | Circuit order | Channel return | Timing and agency |
|---|---|---|---|
| Record and clock | Listed position, setting, total out of 10,000, job | Current in pA, 5 ms bins, known voltage protocol | Within-person ratings, synchrony condition and order of questions |
| Retained distinction | A bit or the ideal probability of the preceding label | Two earlier averages versus one or ten | Separate answers versus a single putative judgement |
| Composition | Pool equal-frequency target cells before taking the determinant, or score jobs separately | Average errors over times, sweeps, protocols and cells in the stated order | Stratify before pooling, then inspect disagreement by person |
| Bridge still needed | Physical adjacency and a verified reset | A new independent recording protocol and fixed calibration | Ruling out repeated wording and response carryover |
| Loss or rival | [List intervention](TESTS.md) and next-position control | [Frozen transfer](TESTS.md) and sparse-model failure | [Counterexamples](studies/observer-claim/README.md) |

These are ordinary statistical arguments under named assumptions. They use no identification of biology with a qubit, no equation of motion derived from boundedness and no assumption that a witness determinant is the loop weight in the [One Law](../../papers/one-law-2026-12-17/README.md).
