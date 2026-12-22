[All studies](../../ORDER.md) · [Original source](../../collection/Chronological/Test.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A test with one calibration and two held-out answers

[Guide](README.md) · [Reader model](Spin.md) · [Predictions](../../collection/Chronological/contrast.txt) · [Calculation](../../collection/Chronological/contrast.py)

**Status.** Proposed discrimination test. No experimental trials have been run. It tests how the same noisy field reaches several internal degrees of freedom. A classical shared Gaussian angle produces the same predictions, so agreement would not establish a quantum vacuum, gravity or the full Bounded Observer programme.

## Prediction without a fit to the larger readers

Use [the spin protocol](Spin.md) with the same known mean angle $\pm\pi/2$, same time window, same input field normalization and same generator per constituent. Randomize the true sign with equal probability. Measure the two-state reader's success $p_2$. From that alone set $v=2p_2-1$. The predicted success at dimensions four and six is
$$
 \boxed{\displaystyle p_4=\frac12+\frac{9v-v^9}{16},\qquad
 p_6=\frac12+\frac{150v-25v^9+3v^{25}}{256}.}
$$
There are no fitted efficiencies for the larger devices in this formula. It assumes ideal preparation, generator calibration and decision gates. Its variables are laboratory probabilities, with no calibration of gravitational units needed.

For a given common angular error $\delta$, write $c=\cos\delta$. The two, four and six dimensional readers have conditional contrast $c$, $(3c-c^3)/2$ and $(15c-10c^3+3c^5)/8$ by the majority polynomials. Gaussian noise has $\mathbb E\cos(j\delta)=v^{j^2}$. Expanding the powers gives the prediction. A comparator with three independently perturbed two-level factors, each with the measured $p_2$, gives $p_{\rm ind}=3p_2^2-2p_2^3$ instead. This comparator uses a different noise channel and may leave the symmetric spin space. It is a test of shared versus independent fluctuations.

| Calibrated $p_2$ | Common $p_4$ | Common $p_6$ | Independent three-vote success |
|---:|---:|---:|---:|
| 0.90 | 0.941611 | 0.955687 | 0.972000 |
| 0.95 | 0.982036 | 0.990351 | 0.992750 |
| 0.99 | 0.999141 | 0.999870 | 0.999702 |

At high accuracy the common four-state **error** is asymptotically three times the independent-vote error. The factor is the fourth Gaussian moment. Replacing the single noisy angle by three fresh independent draws would lose it.

## Proposed procedure

1. Set and independently check the two signed mean rotations. Keep sign labels blinded during scoring. Randomly interleave the three dimensions and signs, and keep all outcomes including failures to register. Predefine a fair random guess on missing binary outcomes. Publish the loss rates separately as diagnostics.
2. Treat the two-state setting as the only calibration sample. Freeze its estimate before unblinding the other two settings. Compare their correct fractions to the displayed equations. Report the two signs separately as a check on bias.
3. For independent and identically distributed trials within each setting, a conservative simultaneous 99% rule uses 127,939 trials per setting. Hoeffding's bound and a union bound give $6e^{-2n(0.005)^2}\le0.01$. For each model propagate the calibration interval of radius 0.005 through its monotone prediction and expand by 0.005 for the observed validation fraction. Clip to the physical range. For the six-state prediction monotonicity follows from $150-225v^8+75v^{24}=75(v^8-1)^2(v^8+2)$. If the calibration interval crosses the prescribed positive-contrast domain, report an inconclusive calibration.
4. At an observed calibration of 0.90 the four-state acceptance interval is about $[0.93188,0.95125]$, while independent voting gives $[0.96424,0.97964]$. These intervals are disjoint. A miss in either held-out setting rejects the corresponding ideal model under the trial assumptions. Shared drift between shots, readout bias, leakage, miscalibration and non-Gaussian fluctuations are alternative explanations. Report them without retuning the predictions on the validation sample.

This is a proposed protocol, not an externally registered study. The [script](../../collection/Chronological/contrast.py) checks both Gaussian formulas by direct angle integration and prints the intervals. Neither competing prediction was estimated from observed trial data.
