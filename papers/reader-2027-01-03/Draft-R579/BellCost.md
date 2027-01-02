# How many paired Bell measurements buy one decision?

**R579 · Design audit at a one-sided 1% false-alarm limit and 99% target power**  
[Probability recursion](bellcost.py) · [Numerical transcript](bellcost.txt)

The reported 929 paired observations were compared with a budget of 16,000. The quotient is arithmetically correct. It cannot establish an equal-task saving unless both costs answer the same question with the same reliability. Here the question is whether the **raw** vacuum mean exceeds the raw precursor mean. All numbers are predictions from an ideal model. The experiment would need time-ordered outcomes, a prespecified pairing rule, and controls for drift and setting-dependent bias.

## 1. A pair and a stopping rule

One pair consists of one vacuum result $V$ and one precursor result $P$, each in $`\{-1,1\}`$. Define $D=(V-P)/2$. Positive discordance gives $D=1$, negative discordance gives $D=-1$ and ties give zero. In the standard two-copy Bell comparison this costs two circuit executions and four input copies per pair. Calibration and failed preparations have separate costs.

For planning only, assume independent outcomes within and between pairs with means 0.858458004 and 0.620892998. These are the model inputs. Let $p=\Pr(V=1)$ and $q=\Pr(P=1)$. Then

$$
 p=0.929229002,\quad q=0.810446499,\quad
 a=p(1-q),\quad b=(1-p)q,\quad
 r=a+b\simeq0.233494718,\quad \theta=a/r\simeq0.754358009.
$$

Only about 23.35% of the paid pairs are discordant. The discordance rate $r$ is distinct from the stake $\gamma$ below.

**Prespecified rule.** Start with one. Multiply by 1.5 on a positive discordance, 0.5 on a negative discordance and 1 on a tie. Stop and declare a difference the first time the product reaches 100. Stop inconclusively at 476 pairs if no crossing has occurred. A missed crossing cannot be reconstructed from aggregate counts alone.

The null for this rule is $\mathbb E[D_j\mid\mathcal F_{j-1}]\le0$. Equivalently, conditional on the past and a discordance, a positive sign has probability at most one half whenever a discordance is possible. Dependence and a changing tie rate are allowed under this null. Equality only after averaging over the whole experiment does not imply the conditional assumption.

For any stake $0\le\gamma<1$ chosen before each pair, the product of $1+\gamma D_j$ has conditional expectation at most its previous value under the null. Stop this nonnegative process at the earlier of a crossing or an arbitrary finite horizon. Its expected stopped value is at most one, so the crossing probability is at most 0.01. Taking increasing horizons preserves that bound. This is the standard nonnegative supermartingale argument. See [Howard and colleagues](https://arxiv.org/abs/1808.03204). The proposed fixed stake is $\gamma=1/2$, corresponding to a forecast positive probability of $3/4$ among discordances.

The test certifies a direction of difference under its null. A target precision on the difference, source attribution, error-mitigated estimators, or a device-wide performance guarantee would be different tasks.

## 2. Comparable decisions

| Design | Paid pairs under the stated alternative | Detection probability | Required null |
|---|---:|---:|---|
| Fixed scheduled count, ordinary conditional sign test | 348 | 0.990138 | Independent identically distributed pairs |
| Fixed scheduled count, conditional sign test | 400 | 0.996451 | Independent identically distributed pairs |
| Fixed scheduled count, Fisher exact upper tail | 400 | 0.996577 | Independent binomial groups |
| First 78 discordances, at least 50 positive | Mean 334.05 without a cap | 0.991077 | Conditional sign cap |
| Same 78-discordance rule, incomplete is inconclusive | At most 446 | At least 0.99 | Conditional sign cap |
| First crossing, $\gamma=0.5$ | Mean 151.95 without a cap | 1 in the infinite-horizon model | Conditional sign cap |
| **First crossing, $\gamma=0.5$, cap 476** | **Mean 151.00, maximum 476** | **0.990033** | **Conditional sign cap** |
| Check the same product only at the end | 561 | 0.990041 | Conditional sign cap |
| First crossing, $\gamma=2\theta-1$, cap 484 | Mean 150.67, maximum 484 | 0.990056 | Conditional sign cap |

The 348-pair design costs 696 circuit executions. The 476-capped rule averages about 302 executions and can cost 952. Under the specified alternative the ratio of the 348-pair fixed design to the capped mean is about **2.30**. The fixed design has the lower maximum. Neither design is asserted to minimize cost among all tests. The first 78-discordance comparator also controls error under the stronger conditional null and has an expected-cost ratio about 2.21 versus the capped rule using its uncapped mean. The model-specific stake slightly improves mean cost while its 99th percentile is larger here.

**Fixed scheduled count.** At $N$ pairs let $M$ count discordances and $X$ count positives. Under independent, identically distributed pairs, $X\mid M=m$ is binomial with parameter $\theta$ and $M$ is binomial with parameter $r$. Reject when $X\ge k_m$, where $k_m$ is the smallest count with upper tail at most 0.01 under $\mathrm{Bin}(m,1/2)$. Allow $k_m=m+1$. Summing over $M$, the first $N$ meeting target power with this conventional deterministic rule is 348. A device that chooses future ties depending on past signs can invalidate conditioning on the final number of discordances. For Fisher's test condition instead on the total number of positive observations in the two equal-size groups and use the hypergeometric upper tail under equality. The script sums its rejection region against the alternative binomial probabilities.

**Fixed informative count.** On the first 78 discordances, a threshold of 50 positive signs gives size at most 0.00842655 under the conditional sign cap. The bound follows by comparison with fair coins at successive discordances, with an incomplete experiment unable to trigger rejection. With identically distributed independent pairs the waiting time has mean $78/r$ and its 99th percentile is 417. The probability of completing by a cap multiplies the conditional power, so the first cap retaining 99% overall power is 446. The first deterministic upper-tail count meeting both targets is 78. Allowing randomization at the boundary reduces the count to 75, rejecting at 49 or more positives and with probability about 0.969288 at 48. The likelihood ratio for fair versus biased signs increases with the positive count, which justifies this boundary comparison at fixed informative count.

## 3. Exact boundary, numerical probabilities

After $m$ discordances and $x$ positives, crossing for the half stake is exactly

$$
 3^x\ge100\cdot2^m.
$$

The code checks each threshold by integer comparison. At a general stake with forecast $z=(1+\gamma)/2$, the log score is $x\ln(2z)+(m-x)\ln(2(1-z))$. Start with probability mass one at count zero. At every discordance advance the surviving mass at $x$ to $x+1$ with probability $\theta$ and keep it at $x$ with probability $1-\theta$. Remove the crossing states. Write $S_m$ for the remaining probability. Then the chance of no crossing by $N$ scheduled pairs is

$$
 \sum_{m=0}^{N}\Pr(\mathrm{Bin}(N,r)=m) S_m .
$$

The model has independent signs and tie locations. Summing the survival probabilities from zero through $N-1$ gives the capped mean. The script checks it again by dividing the expected number of discordances used by $r$.

For $\gamma=1/2$ the first scheduled counts reaching 50%, 90%, 95% and 99% detection are **128, 269, 329 and 476**. The observed null crossing probability calculated at $\theta=1/2$ with the same $r$ is 0.008093 by the cap. Checking only the final product at 476 gives just 0.977855 power. Guarding an earlier crossing requires the actual ordered trial log.

The infinite-horizon mean is evaluated to numerical precision. If $S_m$ survives, the terminal score is below 100. Markov's inequality applied to its inverse square root gives

$$
 S_m\le 10\left[\frac{\theta}{\sqrt{2z}}+
                 \frac{1-\theta}{\sqrt{2(1-z)}}\right]^m.
$$

For both displayed stakes the remaining sum from 2,048 discordances is below $10^{-25}$ before floating-point error. The corresponding null crossing probability through that index is within $0.01 S_{2048}^{(z)}$ of the eventual crossing probability, by changing measure on the first-crossing paths from fair signs to the forecast $z$. Here the superscript means the survival probability evaluated with the forecast as the actual positive rate.

## 4. An information lower bound on the same task

Write $\mathrm{kl}(x,y)$ for binary relative entropy in nats. Consider the particular null that keeps the alternative's tie distribution and total discordance rate but splits discordant outcomes equally. This belongs to the conditional sign null even though the two arms may be dependent. Per-pair relative entropy from the alternative to that null is $r\mathrm{kl}(\theta,1/2)$. With independent identically distributed pairs under these two laws, the expected stopped log likelihood ratio under the alternative is this rate times the expected number of pairs. This follows by summing expected increments, since the choice to acquire the next pair depends only on earlier outcomes and the increments are bounded. Randomized decisions use the same independent randomization under both laws.

Reducing the stopped transcript to the declaration event cannot increase its relative entropy. Hence any such test with power at least 0.99 and size at most 0.01 needs

$$
 \mathbb E_{\rm alt} T\ \ge\
 \frac{\mathrm{kl}(0.99,0.01)}
      {r\mathrm{kl}(\theta,1/2)}\simeq142.18\ \text{pairs}.
$$

For certain eventual detection the numerator becomes $\ln 100$, giving 145.39. One may truncate the decision event at a growing finite horizon and pass to the limit. For the narrower independent-groups null use the common positive rate $(p+q)/2$. The corresponding lower bound at 99% power is 139.91 pairs, with the sum of the two binary divergences as denominator. These are bounds for this raw observation interface at the specified alternative. They impose no constraint on different collective measurements.

## 5. What happened to 929 and 16,000?

The earlier simulation reported 929 mean pairs and median 910. We independently propagated a bounded-score mixture on the raw difference $V-P\in[-2,2]$. With cumulative difference $W_N$ and a fixed grid of positive $\lambda$, the score is the grid average of $\exp(\lambda W_N-2N\lambda^2)$. Its null validity follows from Hoeffding's bound on the conditional moment generating function. The recursion tracks the running sum of $D$ and removes crossing states at every step. At 4,096 pairs the remaining alternative probability is below $10^{-9}$ in the two runs.

| Log-spaced grid | Capped mean | Median | 99th percentile |
|---|---:|---:|---:|
| 40 from 0.01 to 2 | 922.28 | 908 | 1,546 |
| 50 from 0.005 to 2 | 939.95 | 926 | 1,567 |

The old figure is plausible for that kind of simulated procedure. These calculations do not identify the precise historical random seed or data path. The larger fixed processing budget pays for additional inferential goals and does not establish what a fixed test would need for the raw directional question. No measured hardware speedup follows from that budget comparison.

**Batching matters.** If all outcomes remain ordered and the stopping condition is reconstructed within each purchased batch, the 476-capped rule retains its decision power. With batches of 16 paid pairs the expected purchase is 158.42 pairs, with 64 it is 182.15, and with 128 it is 209.01. Purchasing the whole batch of 476 in advance saves no shots. If only pooled outcomes are available the within-batch path is lost. Pairing reconstructed by sorting after collection can change the stopping result.

Use these counts only for the stated raw binary detector. Substituting calibrated weights with a different range, using unpaired histograms as an ordered path, changing the sign rule after viewing the outcomes or choosing the best of several streams without an error budget changes the inference.
