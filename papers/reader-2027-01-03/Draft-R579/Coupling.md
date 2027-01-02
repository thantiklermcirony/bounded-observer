# The paired test when observations share a history

**R579 · Robust power for the half-stake rule**  
[Fixed and sequential comparisons](BellCost.md) · [Dynamic calculation](coupling.py) · [Transcript](coupling.txt)

For independent ideal pairs, the half-stake rule reaches 99% power by 476 pairs. What if the two readings in a pair are correlated, and the correlation can change in response to the previous results?

Keep the test unchanged. A positive discordance multiplies the score by $1.5$, a negative one by $0.5$, and a tie leaves it alone. Declare a difference at its first crossing of 100. The one-sided 1% false-alarm guarantee still uses the conditional null in [the design audit](BellCost.md). This note changes **only the planning assumptions for power**.

## 1. Model and result

Immediately before each complete pair, condition on the entire past. Assume

$$
 \Pr(V=1\mid\mathrm{past})\ge p=0.929229002,\qquad
 \Pr(P=1\mid\mathrm{past})\le q=0.810446499.
$$

The current joint law may depend arbitrarily on the history subject to those two bounds. These are much stronger requirements than pooled marginal means over the complete run. They are model inputs and have not been verified on hardware.

| Purchased pair limit | Minimum probability of detection by the limit |
|---|---:|
| 476 | 0.970012483 |
| 617 | 0.989973971 |
| **618** | **0.990049208** |

Thus **618** is the first cap attaining 99% for this prespecified rule under these assumptions. If observations are available one pair at a time, the mean used by this cap is at most 178.225 pairs. Ordering 618 in advance costs the entire 618. Each pair consists of two separate circuit executions. The result does not assert that no other test can meet the target sooner.

## 2. Why two endpoint laws suffice

At any continuation horizon, the worst probability of missing is nonincreasing in the current log score. This follows by induction from monotonicity of the stopping event and the availability of the same set of future laws at every history. Thus, in maximizing the miss chance one may reduce the probability of a positive vacuum readout to $p$ by randomly changing excess positives to negatives, and increase the precursor positive probability to $q$ by the reverse operation. Both changes only lower the current increment. The set of resulting joint laws is allowed by the model.

At equality, put $\delta=p-q$ and let $b$ be the probability of a negative discordance. The three transition probabilities for positive, negative and tied results are

```math
 \delta+b,\quad b,\quad 1-\delta-2b,\qquad
 0\le b\le b_*=\min(q,1-p).
```

Every such choice corresponds to a valid joint law. The other two outcomes, both positive and both negative, have probabilities $q-b$ and $1-p-b$. At each step the miss chance is affine in $b$, so its maximum is attained at zero or $`b_*`$. Choosing the endpoint adaptively is more general than picking a single fixed correlation before the test.

## 3. Finite recursion

Let $S_n(k,\ell)$ be the greatest miss probability over $n$ more pairs given $k$ positive and $\ell$ negative discordances and no previous crossing. Set it to zero on $3^k\ge100\cdot2^{k+\ell}$ for every $n$, and otherwise set $S_0=1$. Away from the boundary define $x=S_{n-1}(k,\ell)$, $y=S_{n-1}(k+1,\ell)$ and $z=S_{n-1}(k,\ell+1)$. Then

```math
 S_n(k,\ell)=(1-\delta)x+\delta y+b_*\max(0,y+z-2x).
```

The endpoint maximizing this expression is an admissible joint distribution. Following those choices recursively attains the bound. The desired minimum detection probability is $1-S_n(0,0)$. The script uses exact integer crossing comparisons and double precision probability arithmetic. Replacing the endpoint choice with the fixed independent value $b=(1-p)q$ reproduces both the cap-476 detection probability and the capped mean from the separate discordance-count recursion.

## 4. Mean cost

For any allowed sequence of couplings the conditional log increment has expectation at least

```math
 g=(\delta+b_*)\log(1.5)+b_*\log(0.5)
   \simeq 0.027802613.
```

Indeed $b$ enters with coefficient $\log(0.75)<0$. At any finite horizon stopped on the first crossing, the log score is bounded above by $\log100+\log1.5$. Summing expected increments up to that truncated time gives an upper bound of $(\log100+\log1.5)/g$ on the mean number of pairs. Passing to increasing horizons gives **180.222** as a rounded-up bound without a cap. With cap 618 an additional bound is $\sum_{j=0}^{617} S_j(0,0)=178.224397$ to displayed precision. The worst policies for different horizons need not coincide, so this sum is an upper bound on the mean rather than an asserted optimum.

Neither the 476-pair independent calculation nor this one infers a past stopping time from aggregate histograms. A valid replay needs the original ordering, pairing and all attempted observations.
