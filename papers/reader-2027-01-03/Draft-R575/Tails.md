# A six-bin test with 6,700 independent shots

[Sharp gap](ThreeGap.md) · [Integer and rational calculation](tails.py) · [Output](tails.txt)

The earlier 14,400-shot rule used a union bound over 62 subsets under both hypotheses. Only the ideal side needs all those subsets. Under any particular competing law one subset already witnesses the discrepancy. We can also bound binomial tails directly. This improves a sufficient count, without claiming it is minimal.

## Prespecified decision

Run 6,700 independent trials at perfect coherence with the same initial preparation. Record the first click at ticks one through five, or no return. Keep all trials. The ideal vector in this order is

$$
 p=(256,64,400,196,9,99)/1024.
$$

Let h be the empirical six-bin relative frequencies. Reject the fixed time-homogeneous classical model class of at most three states if total variation between h and p is **at most 0.02074**. Outside the region there is no such rejection. The test cannot identify the actual source. This rule is derived from ideal laws before collecting data.

## Why both errors are below one percent

Write $n=6700$, $r=0.02074$, $d=0.03533$. The [sharp distance](ThreeGap.md) is strictly greater than d. For a nonempty proper subset B write $u=p(B)$ and $k=\lfloor n(u+r)\rfloor$. Total variation is the maximum one-sided excess over the 62 choices of B.

**If the ideal monitor is true**, being outside the region requires some binomial count for a subset to exceed its k. Sum the 62 upper-tail bounds at $k+1$ with success probabilities u. The resulting probability is below 0.0096.

**Under each fixed competing machine** with law q, there exists a subset with $q(B)>u+d$. Entering the region forces its count to be at most k. Increasing its success probability only decreases that chance, by coupling Bernoulli indicators with common independent uniform variables. Thus a binomial lower tail at $u+d$ bounds the error. Ignore subsets with $u+d>1$, which cannot witness the required discrepancy. Take the maximum over possible witnesses. The resulting probability is below 0.0097. Taking a maximum is valid here because the witness for q is chosen from the population law, independently of the data.

## Exact certificate

For $X$ binomial with n trials and probability a, the ratio of probabilities at $j+1$ and j is $(n-j)a/((j+1)(1-a))$. It decreases with j. From any upper-tail starting point where this ratio is less than one, divide the initial mass by one minus that ratio to bound the entire tail. A lower tail becomes an upper tail by counting failures. The script checks every required ratio and both bounds using exact fractions and integer binomial coefficients. No normal approximation is used.

Run `python -B tails.py` to reproduce the bounds. To score a completed trial set, append the six integer counts in chronological order with the no-click count last. Readout errors, cross-shot dependence, mixtures of mechanisms, a schedule that varies by tick and optional stopping require separate analysis. No trial data have been collected.
