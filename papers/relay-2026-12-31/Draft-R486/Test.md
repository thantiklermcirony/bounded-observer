# A test that a single pair will always miss

**R486 · Rival model, inequality and proposed experiment**

[Clock theorem](Main.md) · [Experiment](Clock.html) · [Arithmetic](witness.py) · [Results](witness.txt) · [Formal components](Witness.lean)

## One-pair ambiguity

A classical counter advances by one at every tick. On a visit at position $j$ it applies $U_j=\mathrm{diag}(e^{ij\alpha},e^{-ij\alpha})$ to the carrier. After $2L$ ticks the transformation repeats up to phase. Visits never influence the position. This finite controller and the rotating qubit in [the main example](Main.md) give the **same singlet escape probability $\sin^2(n\alpha)$ at every gap**. The two devices even agree for arbitrary changes of the starting tick.

Send a second pair through the very same gap. For one tick the classical counter gives a disagreement probability $2\sin^2\alpha\cos^2\alpha$, equal to $1/4$ at $L=4$. The rotating qubit gives zero. Could a more elaborate passive controller also give zero?

## A precise competing class

Before a trial the controller may have any distribution over paths of qubit unitaries $U_0,\ldots,U_L$, with arbitrary correlations and unlimited classical memory. The path law may depend on previous trials. Within a trial it is independent of the observer's fresh choice of test. Visiting a position applies its selected unitary to each visiting carrier. It leaves the path unchanged. The two pairs use independent singlet preparations and separate ideal readouts. The controller cannot act jointly on stored carriers, signal its choice by another route or change the operation between the two visits to one endpoint.

This is an experimentally meaningful passive-control model. It includes a classical stochastic sequence driving quantum carriers. It excludes invasive measurement, response to the schedule, correlated preparation errors and memory passed through an extra system. Rejecting it does not exclude all classical narratives.

Choose a long gap from 0 to $L$, or choose one of the $L$ adjacent gaps uniformly and test two pairs across it. Use the same ticks in both branches, keeping unused slots idle. Write $Y$ for the long escape probability, $B$ for the short probability of both escaping and $D$ for the short probability that exactly one escapes. The predicate is
$$
                       Y\le L B+\frac{L^2}{2}D.
$$
It requires no stationary path assumption. Under ideal repeated ticks with a tracial initial state the clock theorem predicts $Y=1$, $B=\sin^2\alpha$, $D=0$. At $L=4$ the right side is $2-\sqrt2$, about 0.586.

## Why the inequality holds

Condition on the path. Associate each unitary with its normalized vector of entries. Distances between the rays are $\theta=\arccos|\langle u,v\rangle|$, between 0 and $\pi/2$. The triangle inequality follows by aligning phases to the middle ray and using the real unit sphere. An adjacent pair escapes with probability $x_i=\sin^2\theta_i$. The long escape probability is bounded by $\sin^2(\min(\sum_i\theta_i,\pi/2))$. We show this is at most
$$
                  \sum_i x_i+(L-1)\sum_i x_i(1-x_i).
$$

If the sum of adjacent probabilities is at least one we are done. Otherwise at most one angle exceeds $\pi/4$. If necessary reduce the angles no larger than $\pi/4$, leaving any larger one fixed, until their total is $\pi/2$. This can only decrease the proposed upper bound.

For a total at most $\pi/2$, set $u_i=\sin\theta_i\cos\theta_i$. For a partial sum $t$ of the angles, $\sin t\cos t\le\sum_{\rm partial} u_i$ by the addition formula for the doubled angles. Adding a new angle increases the squared sine by at most $x_i+2u_i\sum_{\rm previous}u_j$, since the omitted term is $-2x_i\sin^2 t$. Sum these inequalities. Bound $`2\sum_{j<i}u_i u_j`$ by $(L-1)\sum_i u_i^2$ using squared differences. This proves the display. Both coefficients in the stated form are necessary in the sense that the coefficient of the first sum is attained by one right-angle jump and, fixing that coefficient at one, equal small angles force the second coefficient to be at least $L-1$.

Conditional independence gives both-escape probability $x_i^2$ and disagreement $2x_i(1-x_i)$. Averaging over gaps and paths proves the test. The special case $D=0$ has a simpler interpretation. Each step either certainly preserves the pair or certainly changes it. A changed endpoint needs at least one changed step.

## A fixed plan for four ticks

This is a proposed statistical protocol. No data have been collected. Before each trial independently choose long with probability $1/3$, otherwise use a uniformly selected short gap. Use the following factors, starting the running product at one.

| Observation | Factor |
|---|---:|
| Long, leaves singlet | 13/12 |
| Long, stays | 1 |
| Short, both leave | 5/6 |
| Short, unequal | 2/3 |
| Short, both stay | 1 |

Under the passive model the conditional expected factor is $1+(Y-4B-8D)/36\le1$. Thus the product is a nonnegative supermartingale. Report rejection if it reaches 100 by trial 1,600. The probability of a false rejection is at most 1% by stopping at the first crossing and taking the expectation. The same bound tolerates drift satisfying the conditional premises. If calibration uncertainties only establish $Y-4B-8D\le\eta$, for a prespecified nonnegative $\eta$, divide each factor by $1+\eta/36$. A valid calibration bound and any error probability for that bound must be accounted for separately.

For the ideal rotating qubit the conditional expected reciprocal factor is $g=1-1/39+(2/15)\sin^2(\pi/8)$. With fresh preparations the probability of missing the threshold is at most $100g^{1600}<0.006$. This follows by applying Markov's inequality to the reciprocal at the final trial. This ideal power need not persist with device errors. Store all controls and raw outcomes, include trials with unequal answers and check the schedule for timing leaks. The exact nulls in [the theorem](Main.md) cannot be established by any finite number of equal answers.

A successful rejection would say something about how the tested instrument works. Standard quantum mechanics predicts the same success for this circuit. The experiment cannot decide the origin of the quantum laws.
