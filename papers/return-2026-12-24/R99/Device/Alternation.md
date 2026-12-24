# A clock signal that survives a change of preparation

[Forecast and experiment](README.md) · [Exact count calculation](check.py) · [Results](results.txt) · [Original data](https://doi.org/10.5281/zenodo.5146074)

The useful clue here appears **without any gate after the intermediate measurement**. For instance, among trials reporting intermediate one, the fraction ending at zero is 5.26%, 8.29%, 6.52%, 8.77% at 660, 700, 740, 780 ns respectively, pooled over prefixes. Pooling could introduce bias, so the test below keeps every prefix and reported bit separate.

## Claim 1 · Direct test of monotonicity

Write $p_{s,j}$ for the conditional probability of final zero in stratum $s$ at wait $t_j=500+40j$. There are six preparations and two intermediate outcomes, hence twelve strata. We use $4\le j\le38$. Assume independent shots with the indicated probabilities within each cell, also independent across circuits and waits, conditional on the numbers of each intermediate bit. This is a sampling assumption. Measurement drift and correlated errors could invalidate it.

The null lets **each stratum have a different monotone curve, in either direction**. The null includes constants, simple thermal relaxation with fixed readout, and two-state time-homogeneous continuous Markov evolution with a fixed linear readout. In the last case the occupation is $w_\infty+(w_0-w_\infty)\exp[-(u+v)t]$ when the two rates sum to a positive number. Taking the output probability to be affine in that occupation preserves monotonicity. Zero rates leave it constant.

The exact calculation gives a nonnegative statistic greater than $10^{18}$ whose expectation under the specified null is at most one. A fixed-test upper tail bound is therefore $10^{-18}$. The test was developed retrospectively. A finite search adjustment appears below. The result does not require assuming any particular oscillator.

### Test construction

For each adjacent pair of waits label the odd index H and the even index L. Let $j$ be the earlier index. Use the rational stake
$$
u_j=\mathrm{round}(25(23/25)^j)/100.
$$
For a nonincreasing baseline, take disjoint pairs starting at $j=4,6,\ldots,36$. For a nondecreasing baseline take pairs starting at $j=5,7,\ldots,37$. In either case the baseline at H cannot exceed the baseline at L. For now set tolerance $\delta_j=0$. The second claim permits $p_H-p_L\le\delta_j$.

Match each shot of the smaller group to a different shot in the larger group uniformly at random, independently of outcomes. For each matched pair of indicators of final zero use
$$
W=\frac{1+u_j(X_H-X_L)}{1+u_j\delta_j}.
$$
This is nonnegative with mean at most one under the stated inequality. A product over disjoint matched shots and disjoint time pairs also has mean at most one. Average over matchings to eliminate the need for individual shot order. Take the smaller of the two products for the two possible orientations in each stratum. Multiply the twelve resulting values.

For any null, at least one orientation in each stratum is correct. The computed statistic is pointwise at most the product using those correct orientations, which has expectation at most one. No independence between the two candidate orientations is needed. This proves the tail bound by Markov's inequality.

### Exact evaluation from counts

For counts $(a,c)$ of successes and failures at H and $(d,e)$ at L, put $n=a+c$, $m=d+e$. If $n>m$, exchange H and L and negate the stake in the numerator only. Write $q=100u_j$ with this numerator sign. To average over matchings, allocate the $d$ successes of the larger group uniformly to the $m$ slots. The mean product of numerators is

```math
\frac{[x^d]\,(100+q+100x)^a(100+(100-q)x)^c(1+x)^{m-n}}{\binom{m}{d}100^n}.
```

The denominator correction is $(1+|q|\delta_j/100)^n$. The script computes the coefficient by differentiating the product and clearing the three linear factors of the logarithmic derivative. It checks exact division at every step and verifies the recurrence by direct sums on small counts. The tolerance rounds up and each group factor rounds down to 24 decimal places before multiplication using integers. The displayed log statistics are approximations. The two thresholds are checked by integer comparison.

## Claim 2 · A conditional cost for a particular classical clock

Suppose each stratum has a probability of the form
$$
p(t)=m(t)+ A e^{-\gamma t}\cos(\omega t+\phi)
$$
throughout the continuous waiting interval starting at zero. Both $p$ and its monotone baseline $m$ take values in $[0,1]$. Parameters and baseline may vary across strata. Suppose the mode comes from one eigenpair $-\gamma\pm i\omega$ of a time-homogeneous continuous-time classical Markov generator with at most 30 states, and $|\omega|\ge\pi/40$ per ns. This last condition corresponds to 12.5 MHz or faster. It includes both exact aliases in the forecast.

The finite Markov generator sector bound gives $|\omega|/\gamma\le\cot(\pi/n)$ on $n$ states. See [Gorban, Extremal property of a simple cycle](https://arxiv.org/abs/1301.2379). Thus
$$
40\gamma \ge \pi\tan(\pi/30) \ge \pi^2/30,\qquad
e^{-40\gamma} < 18/25 .
$$
The last numerical step uses the lower bound $3.14159<\pi$ and the first six Taylor terms for the exponential. A mode with $|\omega|\ge\pi/40$ reaches an absolute cosine maximum at some time in $[0,40]$. Since $|p-m|\le1$ there, its envelope at $t\ge40$ is bounded by $(18/25)^{\lfloor(t-40)/40\rfloor}$. This avoids an assumption about the initial phase or the size of $A$ at time zero.

For each pair the two envelopes add. Use
$$
\delta_j=(43/25)(18/25)^{\lfloor(t_j-40)/40\rfloor}.
$$
The same integer calculation now gives a statistic greater than **17 billion**. This excludes the stated class under the sampling assumptions at a fixed-test tail probability below $1/(17\times10^9)$.

The implication is conditional. **If the oscillation is attributed to that single fast classical mode**, with a monotone background and the model valid all the way back to zero wait, a generator on 30 or fewer states is inadequate under this test. The argument makes no such inference for multiple oscillatory modes, time-dependent generators, discrete clock ticks, arbitrary slow oscillations, nonmonotone backgrounds or externally timed readout. In particular, a two-state *discrete* transition that swaps two states with probability greater than one half can alternate. No lower bound on the physical dimension of the machine follows. The device's 500 ns minimum measured delay makes the extrapolation back to zero an important additional premise.

## What retrospective selection costs

An explicit family contains the six suffixes, 780 contiguous windows, two parity choices, initial integer stakes from 1 through 50, decay ratios from 0.01 through 1.00 in steps of 0.01, and two tolerance choices. Its size is at most 93,600,000. Each member uses both orientations for each of the twelve strata and the same construction on disjoint pairs. For any selected **true** null in this family, a union bound gives a family-wide false-rejection probability below $9.36\times10^{-11}$ at the first evidence threshold and below 0.00551 at the second. These are separate threshold statements. The large numerical threshold in the first claim is certified for zero tolerance only.

The stated family cannot account for all the analytic choices made while examining the data. It also cannot resolve the physical origin of the timing effect. The 670 ns comparison in the [forecast](README.md) would test two concrete candidate extensions of the same old grid.

