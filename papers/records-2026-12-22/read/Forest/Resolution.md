[All studies](../../ORDER.md) · [Original source](../../collection/Forest/Resolution.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Which measurements are stable?

[Guide](README.md) · [Closed-space construction](Domain.md) · [Continuous waves](../../collection/Forest/waves.py) · [Finite blocks](../../collection/Forest/Wave.lean) · [Point evaluations](../../collection/Forest/Trace.lean) · [Bounds](../../collection/Forest/smooth.txt)

The [previous forecast](../Flow/Shape.md) cancels normalization and constant tilt exactly. Its proposed finite-width statistic averages logarithms. A telescope generally integrates power with a response function. This distinction is sufficient to defeat a model-independent reading of the forecast.

## 1. Exact centre values with finitely many integrals

Consider a finite vector $T$ of linear measurements on continuous spectra. Suppose each component is integration against a locally integrable kernel near the central frequency. This includes signed windows followed by any fixed finite matrix. A bounded unit-height bump $s_n$ narrowing to that point has $T s_n\to0$. It has value one there and zero at the two other centres.

Let $W$ consist of perturbations vanishing at all three points. Since $s_n-s_m\in W$ and $TW$ is a closed subspace of the finite-dimensional target, $T s_n\in TW$. Moreover there is a linear right inverse on $TW$ with image in $W$, continuous in the uniform norm because its domain is finite dimensional. Thus we can choose $g_n\in W$ with $T g_n=T s_n$ and $`\|g_n\|_\infty\to0`$. [Trace](../../collection/Forest/Trace.lean) formalizes the linear steps, including the continuous lifting.

Choose the perturbations smooth and supported on one compact interval strictly inside the two outer points. For a continuous baseline strictly positive there, and any fixed target centre value above zero, add the needed multiple of $s_n-g_n$. A sufficiently narrow bump with $0\le s_n\le1$ preserves a positive floor before compensation by continuity at the centre. The compensator then costs less than the floor. This fixes the finite measurement vector and both outer points exactly while moving the central point to the desired value. No fixed bound on derivatives was imposed. The argument excludes instruments with a point mass at the centre and does not apply directly to discrete global modes.

## 2. A positive counterexample across all three widths

First consider equal subcells with powers $P(1+u)$ and $P(1-u)$ for $`0<u<1`$. Their average is $P$. Their mean log power shifts by $\log(1-u^2)/2$, which can be any negative number. A linear instrument with unequal coefficients $a,b$ sees a change $(a-b)Pu/2$ in the equally averaged reading. The [formal finite bounds](../../collection/Forest/Wave.lean) quantify this for many cells and the effect of limiting $u$.

For a smooth interior example set $x=10\log(b/b_i)$ in each of the three nonoverlapping patches centred on $b_i=18,24,32$. Write $H_i=c_{0i}+c_{2i}x^2+c_{4i}x^4$. Choose its value at zero and its means over $[-0.5,0.5]$ and $[-1,1]$ to equal the corresponding log changes in the three **individual** matter powers from Early to Cos4 at redshift 2.34. The coefficients in [the table](../../collection/Forest/waves.txt) give $H_i<0$ over $|x|\le1.4$. Define $a_i(x)>0$ by $I_0(a_i)=\exp(-H_i)$, where $I_0(a)$ is the period average of $\exp(a\sin u)$. That average increases from one to infinity, for example by its positive even power series. Use

```math
 M_m(b)=1+\eta(x)\left[\exp\{H_i(x)+a_i(x)\sin(m\pi x)\}-1\right].
```

The taper $\eta$ equals one through $|x|=1$, falls by a quintic smoothstep to zero at 1.4 and is zero outside. The multiplier is positive and twice continuously differentiable. For every $m$, odd symmetry of the sine term in the **logarithm** gives the intended nine summaries exactly for the specified polynomial targets. The period average of the multiplier at each fixed envelope value is one. Consequently every fixed integrable linear window tends to the Early result as $m$ grows. For a direct proof, partition into periods, freeze the continuous envelope and window on each, and use uniform continuity. Approximate integrable windows in the integral norm using the uniform bound on the multiplier. This is convergence, not exact equality at finite $m$. [Bands](Bands.md) gives a separate exact statement about causal laws in discrete space.

### Does the effect survive actual projection?

[Resolution tests](../../collection/Forest/resolve.txt) integrate the oscillations separately from the smooth cylindrical response. The latter uses 80 then 112 Chebyshev nodes over $15\le b\le37$, 100 then 160 angular nodes and position steps 1 then 0.5. The spectral moments use 40,000 then 80,000 midpoint nodes. The two cleaned projections differ by less than $10^{-6}$ in norm. The primary and lensing columns below use the same change in supplied primordial power with Early transfer functions. The microwave numbers are shifts between calculations, not comparisons of fits to the sky.

| Cycles over each central window | DESI gap after 12 directions | All 2,500 DESI cells before cuts | Maximum primary change in quoted errors | Lensing change in covariance norm |
|---:|---:|---:|---:|---:|
| 1 | 58.072 | 69.427 | 15.617 | 0.0850 |
| 4 | 2.818 | 4.886 | 10.650 | 0.01195 |
| 8 | 0.257 | 0.379 | 3.428 | 0.000631 |
| 16 | 0.0102 | 0.0133 | 1.273 | 0.0000531 |
| 32 | 0.000366 | 0.000466 | 0.355 | 0.00000148 |

For the survey see [Forest measurement](Survey.md). [Primary](../../collection/Forest/sky.txt) recomputes the 189 TT, TE and EE bands with [chapter 36's conventions](../Flow/Preparation.md) and its two angular and time resolutions. The [denser sweep](../../collection/Forest/dense.txt) uses degree strides four and two, the higher-resolution sources and up to 256 cycles. The largest shift at 256 cycles is about $3.0\cdot10^{-7}$ quoted errors. The trend is not monotone. The phase derivative $10\pi m/b$ first exceeds the last-scattering diameter everywhere in these patches around 222 cycles. This length comparison motivates the range of the sweep. It is **not** an exact detection boundary. Source integration, discrete sampling, sign cancellation and angular binning matter. [Lensing](../../collection/Forest/bending.txt) uses the earlier [Born and Limber approximations](../Flow/Lensing.md) with dedicated frequency integration of the change. The 8 galaxy sample nodes of [Survey](../Flow/Survey.md) are below the modified range, which says nothing about a wider galaxy survey. The common primordial modulation changes the supplied input. We have no causal preparation of it.

## 3. What independent smoothness would be enough?

Let $q(x)=\log P(e^x)$ be $L$-Lipschitz over a single log band of half-width $a$. For uniform log weighting, denote the ordinary and geometric means of power by $A$ and $G$. Then the **sharp** bound is
$$
 0\le\log(A/G)\le K(La),\qquad K(t)=\log(\sinh(t)/t),\quad K(0)=0 .
$$

Proof. The lower bound is Jensen's inequality. Sort $q$ by value to an increasing quantile on the same interval. The sorted function is still $L$-Lipschitz. Indeed, for two distinct interior quantile values the measure with values strictly between them is at most the distance between their quantile positions. Continuity of the original function provides a traversal of that value interval, which takes length at least the value difference divided by $L$. The constant case is immediate. Subtract the common mean. The sorted function $f$ and $Lx$ now both have mean zero on $[-a,a]$, and $f-Lx$ is nonincreasing. Interpolate linearly from $Lx$ to $f$. At each step the derivative of the mean exponential is the mean product of the decreasing difference and an increasing exponential. This is nonpositive by the opposite-order covariance inequality, obtained by averaging pairwise differences. The exponential mean is therefore at most its initial value $\sinh(La)/(La)$. Equality is attained for $q=c+Lx$.

For three bands the log difference between arithmetic and geometric shape is $J_2-(J_1+J_3)/2$ with each $J_i\in[0,K]$. Two spectra with the **same arithmetic shape** and common slope bound therefore differ by at most $2K$ in geometric log shape. Applied to the numerical targets, the common bound must be at least **12.51** to hide the width 0.10 difference this way, and **25.13** at width 0.05. A smaller independent upper bound would exclude this mechanism for those ideal arithmetic readings. If the arithmetic shapes may differ by $\epsilon$ in log units, replace $2K$ with $2K+\epsilon$.

The [diagnostics](../../collection/Forest/smooth.txt) give sampled maximum slopes 2.38 for Early and 4.84 for Cos4. The one-cycle example already reaches 57.47. Sampled maxima cannot certify an upper bound. DESI does not directly measure these three arithmetic averages. This test applies to uniform log weights on continuous intervals, not automatically to a discrete lattice or a survey convolution.

A route to a physical bound is a local signed wave response $`T(b)=\int\cos(bu)\,d\mu(u)`$ of support $|u|\le R$ and total variation $G_0$. Then $|T'|\le R G_0$. If $|T|\ge m_0>0$ on the band, multiplying power by $T^2$ adds at most $2bR G_0/m_0$ to the absolute logarithmic slope. Locality alone does not supply a gain or a floor. This is the point at which the [short-filter ambiguity](../Flow/Interpolate.md) meets a measurable condition.
