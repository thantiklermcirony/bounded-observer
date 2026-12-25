# Can a finite instrument prepare what it predicts?

**Daniel John Murray · The Bounded Observer · R153 · 25 December 2026 · Research draft**

[Try the three shots](index.html) · [Derivation](Service.md) · [Preparing the collision](Source.md) · [Record size at finite precision](Precision.md) · [Lean](Pulse.lean) · [Reproduce](Checks.md)

A small record can predict a large set of measurements. Can it also aim the pulses that are supposed to produce them? For the recoil model, separating those questions changes the experiment.

R152 found that a particular finite communication limit on **mean scores** in two directions would force the relativistic square-root law. Here the same limit on **aiming** would exclude perfect preparation even for that law. Conversely, a different energy curve can pass a very accurate finite score test using only five classical labels. We give an alternative using a fixed reduction of the momentum of each pulse.

## 1. What a reader can actually try

Assume a strictly convex body energy $E(t)$ on a line. Two counterpropagating channels have energies $Rp$ and $-Lq$ at momenta $p,-q$ for positive $p,q$, with $`L<0<R`$. Every body secant slope lies strictly between these endpoints. The body stays on a single branch and no other system takes momentum or energy. A collision changes its momentum from $i$ to $j$. With $X(t)=E(t)-Lt$, $Y(t)=E(t)-Rt$ and $g=R-L$, conservation gives

$$
gp=X(j)-X(i),\qquad gq=Y(i)-Y(j).
$$

Use a reference collision, then two fresh preparations. Choose a fraction $\theta$ such as $3/4$ before measuring.

| Start | Incoming | Outgoing |
|---|---:|---:|
| Original state | $p$ | $-q$ |
| Original state | $\theta p$ | $-yq$ |
| Recoiled state | $-\theta q$ | $zp$ |

**Will the two output fractions agree?** If they agree at one fixed fraction on every sufficiently local span throughout the interval, then the energy curve must have the form

$$
E(t)=\frac{A+B+(L+R)t}{2}
 +\sqrt{K+\left(\frac{(R-L)t+B-A}{2}\right)^2},\qquad K>0.
$$

The converse holds. The [written argument](Service.md) derives smoothness from the operational assumption and strict convexity, and shows why three quarters is more sensitive than one half for small spans. For fractions at or above one half, the fourth transfer in an R151 rectangular comparison can be inferred algebraically. It need never be launched. [Pulse.fourChords](Pulse.lean) checks the algebra with the two incident fractions allowed to differ.

In the synthetic quadratic example the two fractions are $207/256$ and $4/5$. The discrepancy is **0.859375 percentage points**. A second example passes at exactly three quarters on one span and fails at half strength. The equality across every local span is a strong physical premise. A finite experiment can reject an instance. Transferring a calibration, reproducing the initial states, measuring individual momenta and accounting for missing returns remain experimental obligations.

## 2. Why a finite source cannot simply aim anywhere

Hold the desired final $X$ fixed. Every initial $X$ requires a different pulse. Take the starting coordinate uniformly spread over width $U$. If the source learns the start through just one record with $d$ values, the best probability of ending within $\delta$ on either side of the target is at most $\min(1,2d\delta/U)$. With perfect reflection, enough branch and ideal settings, equal bins attain it. For all trials reflected the least mean squared coordinate error is $U^2/(12d^2)$. Even adjusting the mean final momentum to the requested value leaves a strictly positive energy excess. The [proof and finite examples](Source.md) give the quantum version and the minimum excess.

There is a second failure. Even on the desired massive branch the gain has the form $K/(ab)$ for sharp starting and final coordinates shifted by a common origin. A spread in the starting momentum at fixed incident pulse gives a common offset $z$ in both coordinates. The measured mean $K\mathbb E[1/((a+z)(b+z))]$ can have full rank at every size. In one four by four illustration its determinant is approximately $3.93\times10^{-29}$. A formal rank and a resolvable discrepancy are different things.

**What survives.** Two local probe strengths at each station can calibrate a one-bit prediction of the sharp gain on the square-root law in an ideal setting. Independent held-out collisions are needed to check the prediction. A pulse carrying extra information cannot silently be counted as a single bit.

## 3. Why a finite score can still mimic the law

The [precision study](Precision.md) starts from a strictly convex body with a cubic relation in $X,Y$. Its reverse gain needs arbitrarily many independent rows at exact precision. Yet over two fixed ranges, with no lost trials, the following resources suffice and are minimal at a uniform **one part per million relative tolerance**.

| Resource for the reverse mean score | Minimum in the stated model |
|---|---:|
| Ordinary real rank | 4 |
| Classical message values | 5 |
| Quantum dimension | 3 |

The last two lower bounds use **twenty calibrated gain values** and the fact that the probabilities or the quantum trace must sum to one. The matching upper bounds use bounded nonnegative scores. The accuracy is on a mathematical expectation. Sampling the means to that accuracy and preparing the settings can cost much more. The minimax Cauchy approximation principle has [prior work](https://arxiv.org/abs/1909.06911). No claim of priority or observation in nature is being made.

## Next experimental decision

Use the three-shot comparison only after calibrating the two input fractions independently. For nonidentical settings use the [interval test](Service.md). If finite bandwidth is important, predict the distribution over each actual packet before comparing the observed ratios. Record every attempt. Mere reproducibility of a finite display cannot establish the physical assumptions of R152.
