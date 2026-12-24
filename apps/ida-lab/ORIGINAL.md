# What the original IDA engine measures

**IDA asks whether the way a person returns after a disturbance predicts what they can do next.** The June design then asks whether acting on that information improves a later outcome. These questions require separate tests. The original simulator supplies neither human observations nor a feedback effect.

This note corrects Daniel J. Murray, *IDA and the Boundedness Engine*, v1.0, June 2026, 34 pages. Page numbers refer to that edition, including its printed Python appendix. [Independent checks](original_check.py) · [Expected output](original_check.txt) · [Evidence plan](EVIDENCE.md)

## The original design

Sections 2 and 6–10, pp. 3–14, distinguish five different objects. An equivalence class, a model error, a memory of recent displacement, a cue-conditioned state distribution and a speculative microscopic record have different definitions. Success with one supplies no empirical evidence for the others. *I Develop Awareness* names the project. The cognitive proposal on p. 10 concerns the conditions for updating a retrieved state. Neither the reference estimator nor the simulator measures subjective awareness.

The read side estimates a signal from a recent window. It compares the result with a reference fixed in advance, then tracks distance, excess beyond a tolerance, memory of that excess and the speed of return. Appendix A, pp. 16–29, records what a proposed controller would have done. Its actuator is a logging stub. The synthetic signal evolves independently of every logged decision. The proposed physical apparatus, the offline reference example, later research software and a virtual demonstration must be evaluated separately.

## Corrections to the mathematics

**1. Composition and averaging, pp. 5–6.** For a fixed operation with an increasing additive generator $\psi$, the equation is $\psi(x\oplus y)=\psi(x)+\psi(y)$. Replacing $\psi$ by $a\psi+b$ puts $b$ on the left and $2b$ on the right, so $b=0$. With orientation fixed the freedom is positive **scale**. An additive offset does cancel in the associated quasi-arithmetic mean. A nonlinear chart can give the same mean for a particular sample. For example, $(-1/2,1/2)$ has mean zero in both native and artanh coordinates. Agreement for every pair on an interval, with continuity, forces affinity by the midpoint equation. Boundedness alone picks neither a composition rule nor a distance, and a chart suitable for composition need not minimize prediction error.

**2. The Hill-1 example, p. 6.** If equal-target doses add and $e=D/(D+K)$, the additive coordinate is the odds $e/(1-e)=D/K$. Log odds instead turn multiplication of odds into addition. Two effects of $1/2$ give $2/3$ by dose addition and $1/2$ by adding log odds. The printed equal-effect discrimination point survives the correction. Subtract $2e/(1+e)$ from the independent-effect prediction $2e-e^2$. The difference $e^2(1-e)/(1+e)$ has derivative $2e(1-e-e^2)/(1+e)^2$, so its unique interior maximum is $(\sqrt5-1)/2$. This conclusion concerns those two models along that diagonal.

**3. Baseline drift, p. 8.** In a common fixed chart let $x$ be the measurement, $b$ the moving reference and $`z_*`$ the frozen reference. Define displacement $`D=\|b-z_*\|`$ and the signed amount hidden by changing references $`H=\|x-z_*\|-\|x-b\|`$. The reverse triangle inequality gives $|H|\le D$. For $`z_*=0`$, $b=1$, measurements $0,1/2,1$ give $H=-1,0,1$ at identical $D=1$. The quantity called ANDY on p. 8 is a bound on this difference. At $x=b$ equality holds. Neither measurement identifies a healthy baseline without independent justification.

**4. Two versions of the residue, pp. 7, 9 and 21.** For $`e(t)=(d(t)-\delta)_+`$ and $\beta>0$, the text defines

```math
R(t)=\int_0^t e^{-\beta(t-s)}e(s)\,ds,\qquad \dot R=e-\beta R.
```

The appendix computes $r=\beta R$ at zero initial state. Over a frame of length $h$ with fixed excess, put $a=\exp(-\beta h)$. Then
$$
 r_{\rm new}=a r_{\rm old}+(1-a)e,\qquad
 r_{\rm new}-r_{\rm old}=(1-a)(e-r_{\rm old}).
$$
The normalized variable has the units of excess. Thresholds for $r$ and $R$ must be converted. A falling distance can still leave $e>r_{\rm old}$, so the memory continues to rise.

**5. Energy interpretation, pp. 9–10 and 15.** Calling the same integral an accumulated negentropy deficit yields an identity by definition. A quadratic integral is generally **not even a monotone function** of a linear one. With zero tolerance, divide a history into two parts carrying equal exponential weight. Normalize the weights to sum to one. The constant pair $(2,2)$ gives linear and quadratic means $(2,4)$. The pair $(0,3)$ gives $(1.5,4.5)$, reversing the ranking. The pair $(0,4)$ gives $(2,8)$, tying only the first measure. A positive energy coefficient preserves the counterexample. The valid statement is weaker. Pointwise ordered nonnegative trajectories preserve order under both integrals. Under a normalized weight, $0\le d\le M$ also gives $(E d)^2\le E d^2\le M E d$. A physical entropy flux needs independent measurements, units and a balance law. Observing a memory decrease measures a net change.

**6. Updating and direction, pp. 10 and 13.** If $Z_A$ is a probability distribution, an additive update must preserve total mass and nonnegativity. The printed scalar learning expression requires a specified coordinate or a valid distribution update. Predictive direction alone also cannot establish causation. For independent fair bits $C_t$ set $X_t=C_t$ and $Y_{t+1}=C_t$. Knowing $X_t$ removes one bit of uncertainty beyond the past of $Y$, despite the absence of a direct effect of $X$ on $Y$. A randomized comparison still matters.

## What the appendix actually does

* **Signal scale, pp. 19–21 and 27.** For the band-power fraction $p$, the estimator constructs $x=\tanh(4(p-1/2))$. The default artanh immediately recovers $4(p-1/2)$ because its clip is inactive throughout $0\le p\le1$. Standardization against the same reference then cancels the affine scale apart from the small numerical floor. This example cannot establish a nonlinear advantage over the original band fraction.
* **Confidence, pp. 19, 24 and 27.** The default estimator subtracts the fraction of samples with within-window $|z|>6$ from 1. For finite, well-scaled arithmetic the mean square of these standardized samples is at most 1, so fewer than $1/36$ can exceed 6. The score therefore exceeds $35/36$ for every such window of at least eight samples. It cannot trigger the default 0.4 threshold. Even a flat window scores 1. Missing, flat, clipped or contaminated measurements need independent checks before they enter either the baseline or the history.
* **Decision rule, pp. 11–12 and 23–25.** On valid rows the advance predicate uses a one-second distance decrease, a low normalized residue and no detected 120-second distance increase, debounced for three frames. It ignores the five- and thirty-second scores, treats unavailable history as zero and never directly requires the residue to fall. At 250 ms steps and $\beta=0.05$, take $d_i=1.2-0.05i$ for $i=0,\dots,6$. The predicate advances as $r$ rises from 0.034190 to 0.037492. A second example in the checks has a full 120-second history and the same failure.
* **Timing, pp. 27–29.** Each one-second window is time-stamped at its start. Use its end plus processing latency for an actual decision. Exclude the calibration interval from evaluation, require complete valid histories, and define the handling of gaps before testing a revised rule. An invalid window must not enter the history as a successful return.

## Independent synthetic replay

From this directory run `python -B original_check.py` for the dependency-free checks or `python -B original_check.py --demo` for the additional NumPy replay. The replay independently reconstructs the clean-input advance predicate. It never drives an actuator. It reproduces the printed seed-zero example with $\beta=0.3$ on p. 29, distinct from the default 0.05 on p. 27. Both injected disturbances are truncated at 12 seconds. Times below use the original start convention.

| Seconds | Mean normalized residue | Advance frames | Advances with rising residue | Advances with adverse 5 s or 30 s return |
|---|---:|---:|---:|---:|
| 20–55 | 0.337875 | 28 | 3 | 15 |
| 60–110 | 1.211784 | 22 | 2 | 9 |
| 180–230 | 2.710213 | 4 | 0 | 1 |
| 20–239 | 1.102533 | 68 | 7 | 33 |

No advances occur during either injection itself. The longer windows include the subsequent recovery. Counts overlap and are descriptive. The simulator distinguishes these two constructed histories on average, while contradicting the stronger claim that advances only occur during falling residue.

## What survives

The empirical question survives every correction. Under a frozen, independently checked measurement pipeline, does recent recovery improve prediction of a **later, independent outcome** beyond a snapshot, ordinary history, a simple recovery curve and relevant behavior? Compare models on identical held-out cases and retain failed comparisons. To test whether time order matters, preserve the sample values and latest reading while scrambling earlier recovery order. To test the proposed controller, require an explicit residue trend and valid history at every declared scale, then compare against matched alternatives under a separately reviewed study. Software verification alone settles neither empirical question.
