# A 300-run check with a required record

R292 · Proposed model check [H] · [The identity](Reading.md) · [Exact arithmetic](audit.py) · [Replay](audit.txt)

Every experimental run must leave a genuine intermediate record. Can we test anything about the omitted experiment when we never get to omit the reader? Yes. The [signed identity](Reading.md) bounds a directly countable frequency, even when the device changes between trials.

## Design

Use a three-level register and three calibrated binary measurements. On each run independently draw one label uniformly in private. Ask whether the signal is in that label, with the complementary two-dimensional subspace left coherent. Set $S=-1$ for yes and $+1$ for no. Return the same register. The device supplies a terminal sign $Y$. Count one success when $SY=+1$. There is no filtering on an answer. Predefine the terminal coding, timing, apparatus, allowance and trial count before data collection. An incomplete or unauditable trial record makes this design inconclusive.

The device may carry memory from earlier trials. It must not receive the private choice or answer by a separate route. Apart from the declared measurement action, the preparation and dynamics conditional on the past must be common across the fresh random choice. The ideal signed mean, conditional on the past, equals one third of a hypothetical terminal sign mean in $[-1,1]$. Thus

$$
 1/3\le\Pr(SY=+1\mid\text{past})\le2/3 .
$$

For fixed $n=300$ use **one** of these two rules, specified before observing the results.

| Independently justified per-trial probability error | Challenge at or below | Challenge at or above | Two-tail probability bound |
|---|---:|---:|---:|
| Ideal | 73 | 227 | 0.000885153 |
| At most 0.01 | 70 | 230 | 0.000788485 |

The allowance must bound the conditional deviation on every history, including errors correlated with the incoming state. It can follow from a worst-case bound on the full recorded instrument with arbitrary reference, randomization and readout included. An average single-state fidelity is insufficient. A direct side channel carrying the question or its sign can defeat the test. For example the device could return $Y=S$ every time.

**Proof of size.** Generate each conditional success indicator by thresholding a fresh uniform random variable at its history-dependent probability. Compare with threshold $2/3$ plus the allowance on that same draw. The latter independent Bernoulli sum dominates the upper tail pathwise. By sign reversal the same bound controls the lower tail. The union bound gives twice the upper binomial tail. The [rational calculation](audit.py) also checks the single-tail optimum by backward recursion for small trial counts. The thresholds concern one predeclared batch, with no early stopping or repeated selection of settings. A pass cannot certify the measurement rule or the absence of leakage.

## Calibration control and retained failure [F]

As a positive control prepare an equal superposition over the three labels, and use return to that state as the lamp event. Without an intervention its probability is one. For a genuine binary question the singleton occurs with probability one third and has conditional return probability one third. The complement occurs with probability two thirds and has conditional return probability two thirds. The signed mean is one third and the inferred probability is one.

If the reader actually learns the full label, then merely reports whether it matches the random label, the conditional return probability is one third for either displayed answer. Now the signed mean is minus one ninth and the inferred probability is **one third**. The visible binary answer frequencies are unchanged. Both instruments can pass the general frequency bounds. Checking that poses a separate calibration problem. A useful control is to test coherence on preparations within every complementary pair.

## Precision across several contacts

For a fixed process with positive visibility $\eta$, an absolute bias $\delta$ in the recorded product-sign success probability can change the recovered $p$ by at most $\delta/\eta$. Thus the same measurement tolerance can become unusable at depth. An error bound on every history is needed for the test above, while independent repeats of a fixed process were used for the exact decision costs in [Reading](Reading.md).

This is a proposed intervention and instrument check. No human subjects, hardware outcomes or independent calibration enter the calculation. A violation first challenges the joint assumptions about the apparatus and the dynamics. The signed identity is also a prediction of ordinary quantum theory.
