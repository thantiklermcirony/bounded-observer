[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R129/Readout/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Recover a law from four joint indicators

**Daniel John Murray · Bounded Observer R129 · 25 December 2026**

[Stationary meter](../Meter/README.md) · [Analysis tool](../../../../papers/signal-2026-12-25/Inside-R129/Readout/infer.py) · [Reproducible example](../../../../papers/signal-2026-12-25/Inside-R129/Readout/check.py) · [Transcript](../../../../papers/signal-2026-12-25/Inside-R129/Readout/check.txt) · [Lean](../../../../papers/signal-2026-12-25/Inside-R129/Readout/Readout.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R129/Readout/Readout-log.txt)

In the synthetic example one light comes on 10.000% of the time at the empty setting and 10.055% with load A. Taken literally that suggests the larger load occupies **more** of the history. Using all four readings together recovers ratios near 1 and 0.707. The order reverses.

## 1. Separate the response from the fraction of the history

Write $X,Y$ for two disjoint regions, with probabilities $x,y>0$. Bits 1 and 2 are sensitive only to X. Bits 3 and 4 are sensitive only to Y. Conditional on the region, including the remainder, the four bits are independent. Ordinary probabilities are $b_i$ and elevated probabilities $b_i+d_i$, where $d_i>0$. Let $C_{ij}$ be covariance and $T_{ijk}$ the expectation of the product of the three centered readings. Standard mixture identifiability has a long history, including [Allman, Matias and Rhodes](https://arxiv.org/abs/0809.5032). Here the response patterns are constrained and part of the analysis is deriving them in a finite dynamical model.

Since independent reporting noise has conditional mean zero after subtracting its local mean, on distinct bits the centered product has the same expectation as the product of the centered conditional means. In particular
$$
 C_{12}=x(1-x)d_1d_2,\qquad C_{13}=-xy d_1d_3,\qquad
 C_{23}=-xy d_2d_3,\qquad T_{123}=(2x-1)xy d_1d_2d_3.
$$
Write $T=T_{123}$ and $K=C_{12}C_{13}C_{23}$. Then $T^2+4K=(xy d_1d_2d_3)^2$, giving
$$
 \boxed{x=\tfrac12(1+T/\sqrt{T^2+4K})}.
$$
Use bit 4 instead of 3 for a second determination. Swap the two pairs for $y$. These formulas require the signs of the contrasts. A missing or weak channel can make inference impossible.

The remaining readings check internal consistency. For example $(x d_1)^2=C_{12}x C_{13}/[(1-x) C_{23}]$. Subtract the positive square root from the observed mean to get $b_1$. Adding $d_1$ gives its active probability. Repeat and check every predicted joint product. With exact readings the fifteen nonempty product moments determine all sixteen probabilities by inclusion-exclusion. With intervals the script performs conservative necessary checks. Non-rejection does not prove joint feasibility.

A separate **blank setting** with the actuation gates removed and reporting channels unchanged supplies the ordinary means. Then use just two lights per region. With $g_i=E[L_i]-b_i$ for the first pair,
$$
 x=\frac{g_1g_2}{g_1g_2+C_{12}}.
$$
Both procedures allow the brightnesses and error rates to change between source settings. The optional blank has to be matched separately at each setting.

## 2. Turn relative residence into a power test

Set $\rho_S=x_S/y_S$ and $z_S=\rho_\varnothing/\rho_S$. A common unknown window-length ratio would cancel. The [cell](../Meter/README.md) gives $z_S=\sqrt{U_S}$ at leading order. More generally consider residence proportional to $F'(U)$ with positive slope proportional to $U^{-r}$, $r>0$. Then $z_S=U_S^r$ after normalizing the background to one. This broader relation is an assumption on a competing model. A derivative response alone need not equal a stationary density.

For two independent positive additions to a common baseline, write $a=z_A,\ b=z_B,\ c=z_{AB}$. Neither addition needs to be known. The following equation tests $k=1/r$:
$$
 c^k-b^k=a^k-1.
$$
A logarithm requires $k=1$. A square root requires $k=2$. An unknown affine **argument** is allowed because it rescales the starting value and the increments. Adding a term linear in the argument to the **generator** gives a different slope and requires another model.

For $`1<a,b<c`$ at most one positive $k$ fits. Suppose $`0<k<j`$ both fit. The intervals $[1,a^j]$ and $[b^j,c^j]$ have equal lengths. The power $k/j$ is strictly concave, so its increment is strictly smaller on the second interval, contradicting equality at $k$. This includes overlapping intervals. The [Lean result](../../../../papers/signal-2026-12-25/Inside-R129/Readout/Readout.lean) proves uniqueness and the special square-root conclusion. A positive solution need not exist for general data. If it exists the residual $c^k-b^k-a^k+1$ is negative below it for positive $k$ and positive above it, by the same argument using convexity for larger powers.

A third independent switch gives unseen combinations to predict. With an unknown **additive offset** on a slope reading, the normalized reciprocity argument can fail. The separate [six-reading theorem](../Cube/README.md) allows a common reference subtraction and uses three pairs of measurements. It requires a shared gain and a known branch of the response. The two results have different input assumptions.

## 3. A case that fools every lamp check

Let $P_X,P_Y,P_0$ be the three prescribed output laws. Suppose, within X, a shared failure replaces the full output by a blank draw with probability $1-r$. In Y let survival be $s$. Then the observed law is exactly
$$
 rx P_X+ sy P_Y+(1-rx-sy)P_0.
$$
Hence **all sixteen probabilities**, even with independent blank controls, are indistinguishable from a device with occupation weights $rx,sy$. For $x=0.1,\ y=0.2,\ r=1,\ s=1/2$ the apparent ratio is 1 when the physical ratio is 1/2. This example concerns the observation model. A known absolute density profile would constrain the allowed weights further. A constant survival ratio over settings cancels from normalized comparisons. A varying ratio can counterfeit the power. The [clock test](../Clock/README.md) is an independent check when line information is available.

## 4. A held-out prediction

The [script](../../../../papers/signal-2026-12-25/Inside-R129/Readout/check.py) builds ideal rows for the empty setting, A and B, with $U=1,2,3$. The **same** outward generators are used throughout, with magnitudes $2\pi/3$ on X and $\pi/2$ on Y. The four reporting channels also stay fixed, with ordinary probabilities 2%, 3%, 4%, 2% and sensitivities 98%, 97%, 95%, 99%. The effective brightness changes on its own. The inverse uses none of those values. The script evaluates the cosine for the X rotation through degree 48 with argument below 5. The Taylor error is below $5^{49}/49!$ and each resulting active probability is rounded within $10^{-13}$.

Before computing the fourth row the script predicts $z_{AB}$ from $a,b$ as $\sqrt{a^2+b^2-1}$ or $a+b-1$. With a ten-part-per-million envelope per raw event the predictions and subsequent reading are

| Quantity | Lower | Upper |
|---|---:|---:|
| Square-root forecast | 1.938630 | 2.062525 |
| Logarithmic forecast | 2.069763 | 2.224669 |
| Held-out synthetic reading | 1.939865 | 2.061974 |

The calculation uses a designated square-root example and checks the discriminatory power of the design. It is not a measurement of gravity. At half a part per million the exponent residual signs force $`1.9<k<2.1`$ for any positive power fit. At twenty parts per million this interval method no longer rules out the logarithm without blanks. That is a limit of this calculation.

For the synthetic centres, $W=2^{30}$ and $\xi\le10^{-10}$ give stationary error below $4\cdot10^{-8}$. The ramp integral in units of $W$ is bracketed by the midpoint rule with $2^{16}$ panels. The second derivative of $g_0^{-1/2}$ in those units has magnitude at most $3\cdot7^2/4+40/2<57$. Every integrand is rounded down by less than $10^{-13}$ using integer square roots. Both weight intervals have width less than $2\cdot10^{-8}$, so using both midpoints changes any probability by at most $2\cdot10^{-8}$. We allow $10^{-7}$ for each side before sampling.

## 5. Run the estimator on a new table

Run **python -B check.py** for the synthetic replay. For an independent design the command **python -B infer.py counts.json --error 0.00000004 --iid** expects a JSON object keyed by **0**, **A**, **B** and **AB**. Each value is the list of 16 integer counts from no lights through all four, with bit 1 worth one, bit 2 worth two, bit 3 worth four and bit 4 worth eight. Record every observed pattern as seen. Only 0000 goes in count zero, even if a blank region generates false positives. With **--blanks** replace each list by an object containing **on** and **off** count lists. Use a justified systematic allowance in place of the example number.

Each row has a fixed sample size $n$ and independent, identically prepared trials. For all 15 nonempty product moments in four rows, Hoeffding's inequality and a union bound give joint coverage of at least 95% by widening each sample mean by $\sqrt{4/n}$. With four additional blank rows use $\sqrt{4.5/n}$. Add the systematic allowance. The script propagates rational intervals. The expression $T/\sqrt{T^2+4K}$ increases in $T$, and decreases in $K$ for positive $T$, increasing in $K$ for negative $T$. This permits endpoint evaluation. If the denominator or contrast is unresolved the tool abstains. The tool supplies no protection against dependence across repeated reads of one prepared history.

To allow **both** deviations from a shared table of observations, choose the sampling half-width at most half the reported envelope minus $10^{-7}$. The uncalibrated calculation at ten parts per million then costs 666,389,004,584 independent trials over four rows. With matched blanks the logarithm still fails at 100 parts per million and the analogous sufficient count over eight rows is 14,457,773,264. These are conservative sufficient designs, not lower bounds. The integer examples in the replay are rounded synthetic counts. No such experiment was performed. A test that resolves the [clock shifts](../Clock/README.md) pays a different cost.
