# A four-setting test for a clock carried by correlations

**Daniel John Murray · Bounded Observer · R183 · Proposed experiment**

[Guide](README.md) · [Assumptions](Relative.md) · [Inequality (3)](Product.md) · [Code](relative.py) · [Transcript](relative.txt)

Close agreement at early delays and a late reversal can be imitated by independent quantum systems with enough energy. One extra measurement limits that escape. Measure **how tightly concentrated the initial total energy is**, even when the center of the interval is high. The following is an input entanglement witness within the specified quantum model.

## 1. The half-tick identity

Assume the setup of [Relative §1](Relative.md) with a fixed initial state, fixed pulse, fixed time step, calibrated comparison phase and exact conservation of additive energy. Write $m=d-1$ and $\beta=\sqrt{P_1}+\sqrt{P_m}+\sqrt{1-P_d}$ for $d\ge2$. Every separable input obeys
$$
 \boxed{\left|\mathrm{tr}(\rho e^{i\tau H/(2\hbar)})\right|\le\beta.}       \tag{1}
$$

Indeed [Product §2](Product.md) proves for **all** inputs that $|\mathrm{tr}(\rho e^{itH/\hbar}W)|\le\beta$. Set $t=\tau/2$. For a product, the left side factors into the modulus of the local characteristic functions at opposite half ticks. Conjugating one factor leaves the modulus unchanged. Now the signs agree, giving (1). The left side is convex in $\rho$ and the right side is concave. Both are trace-norm continuous, extending the bound to all separable inputs. The argument needs no approximation or finite spectrum.

For an entangled state the conjugation of just one factor need not be possible. In [the minimizing construction](Relative.md), the left side is one and the right side is zero. The derivation of (1) used bounded unitaries only and requires no lower spectral bound, unlike the energy price.

## 2. A finite energy window

Choose a center $`E_*`$ **in advance**. Let $\eta$ be the probability that the initial total energy falls outside $`[E_*-w,E_*+w]`$. Rotate the phase at $`E_*`$ to one. Inside the window the real part is at least $c=\cos(\tau w/(2\hbar))$ provided $0\le\tau w/(2\hbar)\le\pi$. Outside it is at least $-1$. Consequently every separable input satisfies
$$
 \boxed{(1-\eta)c-\eta \le \sqrt{P_1}+\sqrt{P_m}+\sqrt{1-P_d}.}             \tag{2}
$$
The inequality also holds for any certified upper bound on $\eta$. Neither an exact energy eigenvalue nor postselection on a projected state is required. A broad window can give a vacuous bound.

As a numerical example, take $w=\hbar/(2\tau)$ so $c=\cos(1/4)\ge31/32$ by $\cos x\ge1-x^2/2$. If the three error probabilities are each at most $0.001$, (2) requires
$$
 \eta\ge\frac{31-96\sqrt{0.001}}{63}>0.443 .
$$
These are probability statements. Raw frequencies require a statistical test.

## 3. A single loss rate

Use $d=8$, the nine-level pair of [Relative §4](Relative.md), $`E_*=16\pi\hbar/(9\tau)`$ and the same $w=\hbar/(2\tau)$. Other $d\ge2$ work with the corresponding center. For each fresh preparation choose one setting uniformly at random, independently of the preparation and of past settings. The measurement choices on the two branches of the order comparison must preserve interference.

| Setting | Mark a loss if |
|---|---|
| Compare orders after 1 relative step | Minus output |
| Compare orders after 7 relative steps | Minus output |
| Compare orders after 8 relative steps | Plus output |
| Measure initial total energy on a fresh copy | Outside the fixed window |

There is no filter on successful detections. Count missing outcomes as losses. The energy measurement uses a separate preparation from the order measurements. A measurement of each local energy followed by addition suffices on that setting.

Write $a=\sqrt{P_1}, b=\sqrt{P_m}, f=\sqrt{1-P_d}$. By (2), $a+b+f\ge(31-63\eta)/32$. Apply $x^2\ge2tx-t^2$ to each square with $t=16/63$. The coefficient of $\eta$ cancels in the sum, giving
$$
 a^2+b^2+f^2+\eta \ge 395/1323,\qquad
 \boxed{p_{\rm loss}\ge395/5292\approx 0.07464.}                    \tag{3}
$$
This is a conservative bound. No claim of best possible constants is needed.

## 4. Precommit to one experiment

Assume independent repetitions of the same preparation and calibrated operations. Choose the center, settings, trial count, maximum tolerated systematic error and decision rule in advance. Use the same comparison phase throughout. Independent uniform setting choices make the loss count binomial. Under separability its lower tail at $k$ is bounded by
$$
 \sum_{j=0}^k {N\choose j}p_0^j(1-p_0)^{N-j},
 \qquad p_0=395/5292-b_{\rm sys}.
$$
Here $b_{\rm sys}$ is a certified upper bound on how far the actual **mean** loss probability could be reduced below its ideal model value by systematic effects. Require $0\le b_{\rm sys}<395/5292$. Monotonicity follows by using common uniform random numbers for the Bernoulli trials. The table gives alternatives for planning, each a separate one-sided 5% test.

| Trials | Assumed possible downward bias | Reject separability at this many losses or fewer | Upper bound on false rejection |
|---:|---:|---:|---:|
| 40 | 0 | 0 | 0.044917 |
| 100 | 0 | 2 | 0.017648 |
| 200 | 0 | 8 | 0.033716 |
| 100 | 0.01 | 2 | 0.039524 |
| 200 | 0.01 | 6 | 0.023527 |

For example, the **100-trial plan with one percentage point of bias allowance** has a rejection threshold of two losses. The [exact rational calculation](relative.py) checks all the cutoffs. Forty flawless trials are insufficient under the 0.01 bias allowance. Do not try several plans and report whichever passes. A 5% test does not assign a 95% probability to the theory.

## 5. What could break this inference?

The bias allowance is a design requirement. This work does not supply a calibrated apparatus. Independent controls must bound state drift, timing and pulse errors, coupling to uncounted energy reservoirs, phase misalignment, readout bias and energy misclassification. For example, a bound of 0.01 on the downward probability error in **each** of the four settings suffices for the 0.01 row. If calibration itself can fail with a known probability, include that risk in the error budget. A finite energy resolution can be handled by widening a preregistered acceptance band for the theoretical bound and recomputing $c$, or by bounding misclassification. Failure of the conservation or independence model can invalidate the test.

The witness concerns entanglement **before** the joint pulse. A violation rules out separability only within those assumptions. The three order settings alone do not certify every earlier tick, the sharp minimum, a particular dimension or an autonomous clock. The test is a prediction of ordinary quantum mechanics applied to this proposal. It does not distinguish Bounded Observer from standard quantum theory. No experimental counts are reported here.
