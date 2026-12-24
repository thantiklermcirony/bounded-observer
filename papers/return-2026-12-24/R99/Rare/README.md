# The rare result at long delays

[Research map](../README.md) · [Count-by-count calculation](check.py) · [All results](results.txt) · [Conditional theorem in Lean](Rare.lean) · [Source data](../../R98/Hardware/README.md)

**Retrospective finding for independent review.** A relatively uncommon intermediate measurement result exposes an inconsistency with a shared qubit description even in the long-delay portion of this experiment. The effect can be hard to notice in the full outcome probabilities. Once we keep track of which trials gave that result, it persists across changes in the delay.

## The observation

[Rudinger et al., Fig. 3 and page 4](https://arxiv.org/pdf/2103.03008#page=4) separately fitted their quantum instrument model at each delay and found much smaller overall discrepancies at delays of 1,020 ns or more. They already identified the short-delay problem. Our [first reanalysis](../../R98/Residual/README.md) summed over the intermediate outcome and was inconclusive at long delays. Our [new forecast](../Device/README.md) missed four cells. All four involved an empty preparation and a one at the intermediate measurement.

We tested whether even **arbitrary** normalized qubit states for this conditional branch could account for the results if the six later tests were the same as in the idle controls. The controls, the states and the later tests may change separately at every delay. We assume no dependence of the prepared state on which later test is going to be selected.

Consider the 26 delays from 1,020 to 2,020 ns. For each delay and each of the six suffixes, divide the number of final zeroes in the chosen branch by the number in that branch. Then average the 156 rates equally. Give the idle comparison equal weight over its six initial preparations as well.

| What was retained | Number of shots | Mean rate of final zero |
|---|---:|---:|
| Idle control, all preparations | 958,464 | 50.305% |
| Empty preparation, measured zero | 155,565 | 49.963% |
| Empty preparation, measured one | 4,179 | **41.405%** |

The rare branch has 4,179 of 159,744 eligible trials, approximately 2.62%. Equal weighting prevents different appearances of this branch at different delays or suffixes from defining the result. This difference of averages by itself would be inconclusive. The six suffixes can have different imperfections. The next calculation bounds the contribution those imperfections could make.

## A test built from the controls

At a single delay use the same ordered list of six histories and suffixes as in [Minimum](../Minimum/README.md). Let $G$ be the true 6 by 6 idle control probabilities, $y$ the row of six conditional probabilities and $w=y-\mathbf1^T G/6$. Hats denote observations. Put
$$
e=\mathbf1/\sqrt6,\qquad D=(I_3,-I_3)/\sqrt2,\qquad T=DGD^T,\qquad s=DGe.
$$
When $T$ is invertible set $h=T^{-1}s$ and $c=(e-D^Th)/\sqrt6$. Then $DGc=0$ and the six entries of $c$ sum to one. They are positive for the bound on $h$ below.

**Lemma.** If all seven rows arise from a common affine space of dimension at most three, then $wc=0$.

**Proof.** The three rows of $DG$ are differences in the common space of variations. They are linearly independent since $T$ is invertible. Hence they span the variation $w$. Each of them annihilates $c$. Equivalently the following square matrix has determinant zero by rank, so its upper left entry vanishes.

```math
\begin{pmatrix}
wc & wD^T\\
0 & T
\end{pmatrix}
```

[Lean](Rare.lean) proves this determinant implication from the original return law under the two-dimensional record and normalized branch assumptions. The conditional row is treated as an input state. Justifying a common state and readout for the selected trials is a physical claim under test. This argument also applies directly to any four-coordinate normalized linear description, without requiring positivity of a reconstructed instrument.

## How large can the calibration correction be?

At all 39 settings, exact arithmetic gives

```math
\|\widehat T-\mathrm{diag}(.94,-.94,-.94)\|_F<.094,\qquad
\|\widehat s\|<.048.
```

The 12 linear forms in $[\widehat T,\widehat s]$ have mutually orthonormal coefficients on the 36 controls. The joint sub-Gaussian bound in [Minimum](../Minimum/README.md) with dimension 12 and threshold 70 ensures

```math
\|[\widehat T-T,\widehat s-s]\|_F\le\sqrt{70/4096}
```

simultaneously except on an event of probability below $4\times10^{-7}$. Therefore $T$ is invertible. Apply this perturbation bound to $(h,-1)$ to obtain

```math
.846\,\|h\|\le .048+\sqrt{70/4096}\sqrt{1+\|h\|^2}.
```

The inequality forces $`\|h\|<.22=\rho`$, as checked in Lean. The empirical bounds are conditions checked by the test. The true $h$ at each delay is fixed by the underlying means.

## Independent-shot calculation

Assume independent trials across circuits, repetitions **and delay settings**, identically distributed within each fixed circuit and delay. Condition on the six intermediate counts at each delay. The final counts then follow the corresponding conditional binomial models. The disjoint idle controls remain independent. No minimum intermediate rate is assumed. The smallest actual group in the long-delay comparison has 13 trials.

For a window of $M$ settings let bars denote an equal mean over settings. Since $e$ is orthogonal to the rows of $D$, $`\|c_t\|^2\le(1+\rho^2)/6`$. With $n_t$ the smallest of the six branch counts, a Hoeffding variance proxy for $\overline{(\widehat w_t-w_t)c_t}$ is
$$
V=\frac{1+\rho^2}{24 M^2}\sum_t(1/n_t+1/6144).
$$
The second term arises from the six independent controls per suffix with 1,024 trials each. For an observable lower bound on the absolute signed mean use

```math
B=\left|\overline{\widehat w_t e/\sqrt6}\right|
-\frac{\rho}{\sqrt6}\overline{\|D\widehat w_t^T\|}.
```

Take the absolute value **after** averaging the signed quantities in the first term. Under the null, $B\le|\overline{(\widehat w_t-w_t)c_t}|$ whenever the calibration bounds hold. Even away from the null, $|\overline{w_t c_t}|\ge B-|\overline{(\widehat w_t-w_t)c_t}|$.

Use both tails over 12 branches and 780 contiguous windows. Under any true null in this fixed family the union contribution at threshold $B^2/(2V)\ge25.65$, $B>0$, is at most $18720\exp(-25.65)<1.4\times10^{-7}$. The long-window exponent is **25.6571**. Combining the two failure events gives a bound **below $5.4\times10^{-7}$**. This is a bound on false rejection for the specified design. It is conditional on the shot model and does not correct for arbitrary retrospective choices. The calibration and final test use overlapping controls. We add their risks without assuming independence between these two steps. Concentration applies to each fixed population direction with norm bound, never to a direction estimated from that same noise.

| Window in ns | Raw mean gap | Maximum correction used | Lower bound on absolute projected population gap |
|---|---:|---:|---:|
| 1,020–2,020 | −8.900 pp | 2.243 pp | 1.23 pp |
| 1,500–2,020 | −9.905 pp | 2.277 pp | 0.28 pp |

The final column uses $B-\sqrt{34V}$ with simultaneous failure probability below 0.001 by the same calculation at exponent 17. Units are percentage points of a weighted conditional contrast. These are neither leakage probabilities nor a proof at every individual setting. The long-window test does not conflict with small overall errors or with the earlier inconclusive marginal test.

## What could produce the discrepancy?

A measurement-dependent later gate, an extra occupied level, a history-dependent detector or a circuit-dependent selection effect might each produce it. Time correlation between repeated trials could also invalidate the quoted significance. A classical mistake in the intermediate label can change the conditional state, but with a genuinely common qubit readout even an arbitrary such state must obey the lemma. The test cannot isolate a cause. It gives no evidence for a breakdown of quantum theory.

## A direct replication plan

Use fresh runs at the same 26 delays. Randomize and interleave the 36 Gi controls and six empty-prefix Iz circuits at each delay. Preserve both outcomes and trial order, actual pulse times, detector phase, run boundaries and any postselection flags. Freeze the analysis before collecting. For a direct comparison use 1,024 trials per setting and no early stopping. This is 1,118,208 shots. Use only this branch and the entire long window as the primary test. Do not discard a zero-count column or change the window. If a denominator is zero, or the two empirical calibration checks fail, report the planned test as inconclusive. For a nominal one-sided downward test at size below 0.001, require the signed gap to be negative and $B>\sqrt{14V}$, since $e^{-7}+4\times10^{-7}<.001$. If dependence is present, withhold the independent-shot claim and report block sensitivity. The [replay](check.py) is for the archived discovery data. For a new run use [replicate.py](replicate.py) with a CSV file whose header is `ns,route,pre,post,n,selected,zero`. Use integer times and the zero-based preparation and test indices above. Supply each of the 1,092 cells exactly once. Gi uses all 1,024 trials as selected. Iz uses only prefix 0 and selects intermediate ones. Enter the count of final zeroes among the selected trials. Pass the file path as the only argument. The [synthetic checks](trial-tests.txt) cover both directions, a null, a zero group, a missing row and a duplicate. The scorer cannot validate the physical protocol or trial independence.

A second, separately scored run could randomize active resonator reset and include leakage-sensitive readout. The decisive observation would be a reproducible change in the conditional contrast under one intervention while the control calibration stays stable. That run has not been done.
