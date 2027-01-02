# A record made of reaction products

**R595 · Reading a frequency interval without identifying a photon or scheduling a measurement**

[Interval solver](capture.py) · [Enclosures](capture.txt) · [Finite count certificate](count.txt) · [Coordinate evolution and a strength-independent comparison](Coordinate.md)

In [R594](../Draft-R594/Signal.md) a clock picked out a stripe on a light beam. This design uses the same initial matter and radiation energy, **without any stripes**. As the universe expands, its two unmarked beams pass through a frequency band in which some of their energy is deposited as massive matter. The record is the resulting population. Expansion competing with a reaction rate is familiar in kinetic cosmology, for example in [work on pair annihilation](https://arxiv.org/abs/hep-ph/9910425). The inverse question here is which directional gas preparations can be distinguished by the deposit.

## 1. Local kinematics and feedback

Use the same unit resting material, collisionless gas and beam density $b=45/64$ as in [Signal](../Draft-R594/Signal.md). Let $D$ be the inverse spatial volume factor, $B_3$ the axial expansion, and $w$ the parent frequency in the rest frame. It starts at one and obeys $\dot w=-B_3 w$. The two counterpropagating parents have zero total spatial momentum and total local energy $2w$. Their invariant centre-of-mass energy thus defines the line on this preparation. Define $y=\log((4/5)/w)$ and allow an interaction only for $0\le y\le10^{-5}$. Its opening and closing are physical energy conditions.

One parent pair produces a stable particle at rest of mass one and opposite null daughters each of energy $w-1/2$. These energies are positive throughout the line. The daughters are distinguishable from the parents and free stream after creation. The total four-momentum of the products equals that of the parents in the local frame. The zero final momentum of the massive product follows from the assumed equal and opposite daughters. Such a collimated, one-way reaction kernel is a physical assumption. Four-momentum conservation alone would allow many other kernels.

Write $N=b/2$ for the initial number of pairs per unit coordinate volume, $q$ for the surviving fraction and $C$ for the total comoving radiation coefficient, including daughters. The new rest mass per coordinate volume is $M=N(1-q)$. Then
$$
 C(0)=b,\qquad \dot C=N\dot q/w,\qquad
 \rho_{\rm channel}=D(M+Cw),\qquad
 P_{3,\rm channel}=DCw,\quad P_{1,2,\rm channel}=0.
$$
In this section $C(0)$ denotes the line entrance. The work identity is
$$
 \frac{d}{dt}(M+Cw)=C\dot w
$$
because $\dot M+w\dot C=0$. Thus density is continuous through conversion, while axial pressure is reduced. In the spatial equations of R594 replace the axial coefficient $b$ by $C$ and add $\kappa DM/2$ to each $\dot B_i$. Include the same changes in the scalar constraint. A receiver can count stable products relative to conserved clock matter. The density ratio is $M$, independent of the later dilution. Spatial averaging and discrete-particle noise are separate issues.

## 2. Two rate laws with error bounds

Consider $\dot q=-\lambda(y)D^r q^2$ with $q=1$ at entrance.

| Model | $r$ | Area $`\int\lambda\,dy`$ | Minimum certified gap between final surviving fractions |
|---|---:|---:|---:|
| Density-normalized medium | 0 | 10 | $>0.00005444$ |
| Binary law | 1 | 1.5 | $>0.00016264$ |

The binary law has the usual extra density factor per incident particle. The first law needs a rate coefficient inversely dependent on density, or a different effective mechanism. Both are phenomenological. The reaction profile can vary arbitrarily within the nonnegative bounded profiles of the stated area. Since $dy/dt=B_3$,

```math
 \frac{1}{q_{\rm end}}-1=\int_0^{10^{-5}}\lambda(y)\frac{D^r}{B_3}\,dy.
```

This equation alone would be insufficient if the changes in stress could move the signal by an unknown amount.

The [interval calculation](capture.py) uses the order-eight Taylor enclosures of the unreacted dynamics up to the line. The code sets the extra material coupling of [fluid.py](fluid.py) to zero, so the original dust remains. An auxiliary integral for the other experiment has no coupling here. From entrance place a box of radius $0.0002$ around each unreacted state component. Throughout the line
$$
 0\le M\le N,\qquad b-N/w_{\min}\le C\le b,\qquad
 w_{\min}=(4/5)(1-10^{-5}).
$$
Check $B_3>1/2$ in the box. This gives at most $2\times10^{-5}$ in proper time until closing, provided the solution stays in the box. Enclose the derivatives with the full ranges of $M,C$ and verify that the predicted motion stays strictly inside it. This first-exit argument closes the time bound. Subsequent interval refinements bound $D,B_3$ throughout the reaction. No expansion in the reaction rate is used. The envelope also bounds surviving parent energy and leaves positive daughter energy for the specified conversions.

[Lean](Intervals.lean) checks the final interval consequences with additional absolute errors up to $27\times10^{-6}$ and $81\times10^{-6}$ respectively. The continuum reaction is active at the same time as the measured change of gravity. An [independent numerical solution](Coordinate.md) for a flat density-normalized profile finds a 13.97–20.14% reduction in total axial pressure at time $1/2$ relative to unreacted controls. That work also gives a different matched two-channel design which cancels the common strength. Continuum bounds on ratios there need extra assumptions to describe finite noisy counts.

## 3. How many particles would carry a reliable answer?

For a separate finite, well-mixed count model take $L$ initial pairs and set $q=j/L$ when $j$ remain. Each event removes one pair. At state $j$ use proper-time hazard $\lambda(y)D^r j^2/L$ and the same mass and pressure accounting per fraction removed. Individual events are spatially averaged over the homogeneous cell in the gravitational source. This does not solve for the local geometry of individual impacts. Take the population and cell volume in units that preserve the same intensive density $N$. A physical scale with enough particles would be needed. Counting is assumed exact.

In accumulated exposure $u=\int\lambda(y)D^r dt$ the waiting times down to threshold $k$ are independent exponentials with means $L/j^2$ for $j=L,\ldots,k+1$. This construction uses fresh independent unit exponential thresholds. The final exposure can **depend on the events** through gravity. The comparison below is pathwise and never conditions those waiting times on the final exposure.

Let $T_k$ be their sum, $\mu$ its mean and $V$ its variance. Decreasing-function integral comparisons give
$$
 \frac{L}{k+1}-\frac{L}{L+1}\le\mu\le\frac{L}{k}-1,\qquad
 V\le\frac{L^2}{3k^3}-\frac1{3L},\qquad B=\frac{L}{(k+1)^2}.
$$
For $`0<s<1/B`$, the centered log moment generating function is bounded by $Vs^2/[2(1-Bs)]$ using the series for $-\log(1-z)-z$. For the lower tail it is at most $Vs^2/2$ by $z-\log(1+z)\le z^2/2$ for positive $z$. Exponential Markov bounds give, for $t>0$,
$$
 \Pr(T_k-\mu\ge\sqrt{2Vt}+Bt)\le e^{-t},\qquad
 \Pr(\mu-T_k\ge\sqrt{2Vt})\le e^{-t}.
$$
For the first inequality take $s=\sqrt{2t/V}/(1+B\sqrt{2t/V})$. The second uses $s=\sqrt{2t/V}$ for the negative exponent.

The earlier first-exit argument applies to the jump paths too. It used only the range of $C,M$, positivity, monotone conversion, and the continuous geometry variables' integral equations. At a jump $\Delta M+w\Delta C=0$, so the scalar constraint still matches. Thus if one exposure implies $1/(1+u)\le q_-$ and its neighbor gives $1/(1+u)\ge q_+$, use $k=\lfloor L(q_-+q_+)/2\rfloor$. For the first case a mistaken high count implies $T_k>1/q_--1$. For the second a mistaken low count implies $T_k\le1/q_+-1$.

The [rational checks](count.py) use all five boundaries and $t=15$. Even counting both tails of an interior case, the error is below $2e^{-15}<10^{-6}$. **670 million pairs suffice for the binary law and 970 million for the density-normalized law.** These conservative counts establish feasibility within the stipulated population model. They are neither necessary counts nor a claim about the particle supply or precision of any real instrument.

An absorption spectrum, angular channels, reverse processes, and the physical reliability of the stored product are additional inputs to any experimental proposal. A closed local theory would need to explain them.
