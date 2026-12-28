# Two experiments with finite counts

**R359 · Prospective protocols · No laboratory data**

[The supply intervention](Contact.md) · [The pooled score](Pool.md) · [Scorer and certificates](trial.py) · [Reproduced bounds](trial.txt)

In the first experiment the prediction is a correlation *after* replacing a resource. In the second the question is whether a very restricted resource can reproduce independent answers *before* replacement. They use different resource bounds and different null hypotheses. Preselect the study. These error budgets apply separately. If both are run, report both.

The theoretical claims are statements about probabilities. These designs give concrete decisions with specified operating characteristics. They do not certify the dimensions, the laboratory interventions or the absence of hidden channels by themselves.

## Study A. Remove the common preparation

Use the uniform supply replacement in [Contact](Contact.md). Keep the signal preparations and reader settings fixed as devices. For each possible pair of routes, make 1,200 blocks of two launches each. On each launch choose one of the twelve local label and question combinations uniformly and independently at each side. Keep the questions causally separate from delivery. Score each answer as a match or a miss against its prescribed sign. The total is **38,400 launches of a pair of readers**.

Within a block write the two match bits as $A,B$ on the first launch and $A',B'$ on the second. Compute

```math
Z=(A-A')(B-B')\in\{-1,0,1\}.
```

Use all sixteen route pairs. For each multiply one factor per block, $600/801$ for $-1$, $800/801$ for zero and $1000/801$ for $+1$. Reject the null if any final product is at least 4,000. Complete the fixed schedule. No choice of the most favourable settings or signs after seeing the data is permitted.

**Null.** For every block, given the entire past before that block, require $\mathbb E Z\le0.005$. In particular independent repetitions of a product law on that block give zero even if the local match rates differ or change between blocks. For independent repetitions of a fixed within-block joint law, $\mathbb E Z$ is twice the matching covariance. Changes within a block, reader memory and common timing noise can break the null. Independent uniform replacement readings under stable separate devices are one motivation for it.

**False rejection.** The factor is $(1+Z/4)/(1+0.005/4)$. Its conditional expectation is at most one under the null. Iterating, each product has expectation at most one. Markov's inequality and a union bound give at most $16/4000=0.004$. Independent route pairs are unnecessary.

**Power.** Under the exact predicted intervention at least one route pair has pooled probabilities

$$
(11,10,01,00)\ \longmapsto\
(5/16-1/(8\sqrt3),3/16,3/16,5/16+1/(8\sqrt3)).
$$

Take independent repetitions within blocks. Thus $\Pr(Z=1)=71/384$ and $\Pr(Z=-1)=9/128$. The reciprocal of the factor has mean

$$
b=\tfrac{71}{384}\tfrac{801}{1000}
 +\tfrac9{128}\tfrac{801}{600}
 +(1-\tfrac{71}{384}-\tfrac9{128})\tfrac{801}{800}.
$$

If this holds conditionally on prior blocks, failure to reject has probability at most $4000 b^{1200}<0.001405$, by Markov on the inverse product of this one pair. If instead the conditional block law of $Z$ is within total variation 0.001 of that law, use $b+0.001(801/600-801/1000)$. The resulting bound is below 0.00269. This last allowance is a condition on the actual distribution of the measured block statistic. It is not a claim that imperfect preparation preserves the exact theoretical prediction.

**Interpretation.** Rejection is evidence against the stated low-correlation null. It does not prove agreement with the exact predicted rates, establish the peak bound, or identify the cause. Report the full counts, marginal rates and the observed effect as well. An experiment claiming the endpoint would also have to justify the original supply and its rank, the original tables and their independence, control stability, and isolation of every discarded register. Those are extra checks beyond the launch count here.

## Study B. Test a supply with population ratio at most 33

The data here are from the original apparatus under a different preparation constraint. Test the model of [Pool](Pool.md) with population ratio at most 33 against the exact original target, independent answers and visibility $5/6$. No simultaneous peak cap is used. Assume fresh independent repetitions and fixed population tables, product input preparations, fixed marginal channels, and the other physical requirements of Pool. For each of sixteen route pairs run $N=330{,}000$ launches, choosing settings independently as above. **This costs 5,280,000 paired launches.** It is a demanding design. It uses no joint estimates for individual setting cells.

**Local check.** At each of the two positions collect the counts for each of its four routes and twelve settings, pooling over the other position. Require all 96 counts to be at least 105,000 launches each and every local match frequency in $[0.7330,0.7481]$.

**Joint check.** Let $V$ denote the single-trial score of Pool with $\lambda=3/4$. According to the number of matches $0,1,2$ use the following upward-rounded values

$$
V^+=(22.94135,\ -2.25,\ -0.44134).
$$

For each route pair form the product of $1+0.0011(0.522-V^+)$ over its launches. Require **all sixteen** final products to reach 400. The scorer uses a conservative lower enclosure for log products. Reject the model only if both local and joint checks pass.

### Why the error control holds

Set $`p_*=1/2+5/(12\sqrt3)`$. If any one local probability is outside $`p_*\pm0.08/6`$, that particular cell is more than 0.0057 from the acceptance interval. Conditional on its count $m\ge105000$ its false pass probability is at most $`\exp(-2m\,0.0057^2)<0.0025`$. Smaller counts cannot pass. A single fixed offending cell suffices, without searching for one in the observed data.

For completeness, a Bernoulli variable centered on its mean has log moment generating function with value and derivative zero at zero. The second derivative is the variance under an exponential tilt, hence at most $1/4$. Integrating twice gives an upper bound $t^2/8$. For $m$ independent trials apply Markov to an exponential of the sum and minimize at tilt $4\epsilon$ to obtain the one-sided bound $\exp(-2m\epsilon^2)$. The same argument applies to counts of uniformly chosen settings.

Otherwise every local probability is close enough. The contrast perturbation has Frobenius norm at most $6(0.08/6)=0.08$ by the local sign table identity in [Joint](Joint.md). Use Pool with $\alpha=3/8,\beta=1/2$ and calibration radius 0.08. At least one route pair has $\mathbb E V>0.522$. The actual scores for zero and two matches are $(45\pm27\sqrt3)/4$, and for one match $-9/4$. The positive factor on that particular pair has mean at most one. By Markov, the chance all products reach 400 is at most $1/400$. This proves a **false rejection probability at most 0.25 percent** across both cases. No independence between the local and joint checks was used.

Under the independent target the local match probability is $`p_*`$, over 0.0075 from either endpoint. Each local setting count is binomial with $4N$ draws and probability $1/12$. Union bounds give miss terms $96\exp[-8N(1/12-105000/(4N))^2]$ for short counts and $192\exp[-210000(0.0075)^2]$ for the local frequencies.

For the third term let $b$ be the reciprocal-factor mean under probabilities $`((1-p_*)^2,2p_*(1-p_*),p_*^2)`$. Any product at least 401 passes the scorer's log enclosure. Applying Markov to each inverse product gives at most $`16\cdot401\,b^N`$ for missing the joint cut. The [rational checks](trial.py) bound $b^N$ by $\exp[-N(1-b)]$ and upper-bound negative exponentials by reciprocals of positive partial sums. Adding all three miss terms gives **less than 0.27 percent** for this specific alternative. The design says nothing about power against arbitrary violations.

## Recording and invalidation

Record the study, block identifier if used, route pair, local settings, preassigned answer signs, both binary answers and completion status for every launch. Validate the schedule and input and question independence separately. Summarize only after this audit. The Python functions take aggregate counts and cannot check the raw acquisition process. Lost launches, postselection, an unrecorded question change or an incomplete schedule invalidate the proposed inference. Keep the failed run. Replacing missing outcomes with guesses or repeating until a threshold is crossed would change the study.
