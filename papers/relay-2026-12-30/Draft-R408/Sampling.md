# A finite-sample decision for the four chosen times

**Daniel John Murray · R408 · Working design · 30 December 2026**

[Model and proof](Reserve.md) · [Interval extension](Interval.md) · [Checks](statistics_check.py) · [Transcript](statistics_check.txt)

This design tests two claims together. The four supplied channels have no common classical tree. Every triple drawn from the same four channels has one. We use the six-state construction of Reserve but avoid estimating 72 separate error bars for the first decision. The expensive part is certifying that a simulator **exists** for every smaller choice.

## 1. Data and physical assumptions

Fix the four times, input states, Pauli readouts and all inclusion rules before running. On each of the 72 settings (4 times, 6 inputs, 3 readouts) obtain $m=182000$ independent signed outcomes, with the same channel per time and trusted settings. The analysis requires a fixed qubit input and output with no side channel identifying the selected setting, no intermediate interventions and independent fresh launches. There is no allowance for selective reporting. The base plan assumes unbiased settings. Known uniform systematic bias up to $0.0001$ in each signed mean can be included below. An unverified calibration, a hidden change in dynamics between arms or uncontrolled selective loss prevents this interpretation.

Write $\hat v_{t,i,b}$ for the three observed means minus their ideal target values on input $\rho_{i,b}$. At each time use the mean $\bar v_t$ over the six inputs. Compute the 24 three-dimensional vectors
$$
 \hat u_{t,i,b}=\bar v_t+\tfrac32(\hat v_{t,i,b}-\hat v_{t,i,-b}).
$$
The expectation under unbiased sampling is the Bloch response to $\Delta_t(F_{i,b})$ in [Reserve](Reserve.md), by linearity and the fact that each opposite pair averages to $I/2$. The six coefficients are $5/3,-4/3$ and four copies of $1/6$. Their squared sum is $14/3$ and their absolute sum is $11/3$.

Compute $\hat V=\hat W+(2/\sqrt3)\hat s_z-\sqrt3$ as in Reserve. Use the mean of all six first-time $Z$ estimates for $\hat s_z$. Use the six appropriate later $Z$ estimates with signs and weights $1/6$ for $\hat W$. Their combined squared coefficients sum to $1/6+(4/3)/6=7/18$.

## 2. Decision with explicit error control

For a known systematic limit $`0\le b_*\le0.0001`$ per setting, define

```math
 R=\sqrt{22(14/3)/m}+\frac{11\sqrt3}3 b_*,
 \qquad r=\sqrt{2(7/18)\log(100)/m}+(1+2/\sqrt3)b_* .
```

Certify both claims only when

```math
 \max_{t,i,b}\|\hat u_{t,i,b}\|+R\le0.049,\qquad \hat V>r.
```

Otherwise the design is inconclusive. No claim about the unobserved interval follows from this test alone. The total is **13,104,000 launches**. This is a conservative sufficient design, with no optimality claim.

**Guarantee.** The chance of issuing a false joint certificate is at most 0.04568 under the stated sampling assumptions. At the exact target, the chance to issue the certificate is at least 0.95432 including the stated systematic bound. These are prospective uniform tail guarantees. They are not probabilities that the underlying theory is true.

## 3. Proof

An independent signed variable centered at its mean has log moment generating function at most $t^2/2$. Its second derivative is a variance under exponential reweighting, bounded by one. Therefore for each centered vector error $X$ above, independence of the separate Pauli readouts and inputs gives

```math
 \mathbb E e^{a\cdot X}\le e^{\sigma^2\|a\|^2/2},
 \qquad \sigma^2=14/(3m).
```

For an independent standard three-dimensional Gaussian $G$ set $`a=\sqrt h\,G/\sigma`$, $`0<h<1`$. Integrate first over $G$ on the left and use the Gaussian integral on the right to obtain

```math
 \mathbb E\exp(h\|X\|^2/(2\sigma^2))\le(1-h)^{-3/2}.
```

Exponential Markov at $h=1-3/22$ bounds the chance that any of the 24 norms exceeds $\sqrt{22}\sigma$ by $24\exp[-(22-3-3\log(22/3))/2]<0.03568$. No independence between these vectors is required. The scalar witness obeys the one-sided exponential bound with variance proxy $7/(18m)$, so its upward error exceeds the statistical part of $r$ with probability at most 0.01. The deterministic terms follow by the absolute coefficient sums. The union bound proves validity.

For power at the target use the same vector bounds and the downward witness tail. The true residuals vanish, the true violation exceeds 0.029, $2R<0.049$, and $2r<0.01$. The [calculation](statistics_check.py) verifies the precise admissible limit. The strength of this guarantee depends on the calibration budget as well as the number of launches. No data have been collected.
