# A six-duration test of the preparation bound

**R327 · Prospective design · No experimental data**

[Derivation](Noise.md) · [Decision table](design.txt) · [Code](design.py)

A device can appear to have a perfectly regular tick and later deviate. The question is how much initial order within a fixed, isolated model would be needed to explain such a record. This test does not identify the device. Use it only when the preparation, isolation, independence and repeated tick are justified separately.

## Fix the protocol first

1. Use the same hidden launch and a fixed unitary tick coupled to one half of a Bell pair. Choose the identity as the target. The other half serves as an isolated reference. Arrange that the choice of stopping time is unavailable to the device. Read the pair only at the end of each run.
2. Fix six durations and a common sample size $N$ for each. Randomize run order. Preserve every attempted run, the duration, preparation identifier, calibration and Bell test outcome. Do not discard unsuccessful attempts. An unmodelled loss, an unavailable upper bound on systematic error or a failed isolation check makes this protocol inconclusive.
3. Before examining the results, bound the absolute discrepancy in each Bernoulli failure probability due to preparation and readout by $\eta$. This is assumed to be a valid deterministic allowance. Random calibration uncertainty would require an additional confidence budget. Assume independent runs with the same probability at each fixed duration.
4. Use $\alpha=0.05$. If any failure is observed at durations one through five, this particular simple rule returns zero as the lower bound. Otherwise take $F=-\ln(\alpha/2)/N+5\eta$ and compute a one-sided lower binomial bound $l$ on the sixth probability. Use $f=\max(0,l-\eta)$ in [the entropy test](Noise.md).

## Why the stated coverage holds

For early measured probabilities $p_j$, the probability of zero observed failures is $\prod_{j<6}(1-p_j)^N\le\exp(-N\sum_{j<6}p_j)$. This bounds the probability of an erroneously small early allowance by $\alpha/2$. For $k>0$ observed failures on duration six, choose $l$ by solving $\Pr_{\mathrm{Bin}(N,l)}(X\ge k)=\alpha/2$, taking zero for $k=0$. Monotonicity of that tail gives lower coverage at least $1-\alpha/2$. A union bound gives at least 95% simultaneous coverage. The script numerically inverts the binomial tail and rounds the probability down with a small guard. It illustrates the calculation and checks a finite grid. The coverage argument uses exact probabilities.

## A possible outcome

With 1,000 trials per duration, zero early failures, 750 late failures and $\eta=0.001$, the inferred entropy deficit is at least **1.294 bits** at the stated confidence. These are hypothetical counts. If an independent bound allowed only one bit, the observations would challenge the joint assumptions, including the claimed degree of initial order. The decision rule can be conservative. In particular it loses power rapidly when early errors are observed.

A real comparison would need control over launches, a complete account of every reference or additional clock and an independent budget for the hidden degrees of freedom. Supplying those resources externally in a demonstration would leave the programme's deeper question open.
