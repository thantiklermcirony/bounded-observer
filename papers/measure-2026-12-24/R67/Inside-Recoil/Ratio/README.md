# Recovering the geometry from phases

**R67 · From local comparisons back to the one-axis law**  
[Guide](../README.md) · [Signed interaction](../Mix/README.md) · [Continuum proof](Interval.md) · [Lean](Ratio.lean) · [Checks](check.py) · [Results](results.txt)

The instrument in [Mix](../Mix/README.md) naturally accumulates an integral of $1/f^2$. Taking three adjacent intervals gives a comparison different from the point samples of [R66](../../../R66/Return/Nine.md). A direct ratio of angular speeds and an assumed nonlinear detector are unnecessary here. The trade is a specified signed kinetic coupling with an angular charge.

## 1. A ratio of three exposures

Let $s$ denote calibrated field distance for the uncoupled metric. For positive continuous $f$, write

```math
 P(s)=\int^s f(t)^{-2}\,dt,\qquad I_i=P(s_{i+1})-P(s_i),\qquad s_i=s_0+ih .
```

We need an unwrapped phase or bounds ruling out a phase ambiguity. For adjacent integrals $x,y,z$ form
$$
 R=\frac{(x+y)(y+z)}{xz},\qquad C=\frac{\sqrt R}{2}.
$$
A common multiplicative gain cancels. In fact $R$ is a cross ratio of four successive $P$ values. A fractional linear transformation $P\mapsto(aP+b)/(cP+d)$ preserves it when defined, by direct subtraction. Thus more than an arbitrary zero and scale are lost.

If $f''=-K f$ for constant $K$, let $S_K$ solve the same equation with $`S_K(0)=0,S'_K(0)=1`$. For any fitting endpoints
$$
 P(b)-P(a)=\frac{S_K(b-a)}{f(a)f(b)} .
$$
Differentiate in $b$. The numerator of the derivative is the constant Wronskian $`S'_K(b-a)f(b)-S_K(b-a)f'(b)=f(a)`$. The values at $a$ agree. Paired products cancel the four factors of $f$ in $R$, leaving

```math
 R=\frac{S_K(2h)^2}{S_K(h)^2}
  =\begin{cases}
     4\cosh^2(\sqrt{-K}\,h)&K<0,\\
     4&K=0,\\
     4\cos^2(\sqrt K\,h)&K>0 .
    \end{cases} \tag{1}
```

For the last case the positive patch fitting the full four points implies $3h<\pi/\sqrt K$. The comparison works for any positive linear combination profile on the patch, including asymmetric solutions with coefficients of either sign.

The differential relation is $P'''/P'-\tfrac32(P''/P')^2=-2f''/f=2K$ when $f$ is twice differentiable. The left side is the Schwarzian derivative. For broader context on the relation of cross ratios and that derivative see [Teplinsky](https://arxiv.org/abs/0710.2629). The question here is what a physical phase record can fix at nonzero spacing.

## 2. What a stationary finite grid forces

Once $R,x,y$ are known the next positive interval has only one possible value,
$$
                   z=\frac{y(x+y)}{(R-1)x-y}.
$$
A nonpositive denominator rules out continuation. Freeze $R$ before testing another exposure. The identity applied only to the same inputs is no validation.

**Finite converse.** If the same $R$ holds throughout a chain of positive increments, the chain admits positive values $f_i$ and $k>0$ with
$$
      I_i=k/(f_i f_{i+1}),\qquad f_{i-1}+f_{i+1}=2C f_i .
$$
For the first two increments $x,y$, take $f_0=y,f_2=x,f_1=(x+y)/(2C)$ and $k=xy f_1$. Generate new $f_{i+1}$ from the first relation. At any three consecutive increments the cross ratio is the product of the two adjacent sums divided by their corresponding middle values. If one factor is $2C$, the other must be $R/(2C)=2C$. This propagates the rule. [Lean](Ratio.lean) checks the seed, step, product rule, gain invariance and unique forecast.

When $R>4$, put $C=\cosh z$ with $z>0$. The sampled $P$ values must be a fractional linear image of the real exponential $n\mapsto e^{2nz}$ at integer sample indices. Indeed this sequence has the same cross ratio, and the unique fractional linear map matching the first three sample points then matches each later one. Thus the step parameter
$$
               u=\sqrt{1-4/R}=\tanh z
$$
composes by $(u+v)/(1+uv)$ over integer steps. For doubling the spacing one gets $R_{2h}=(R_h-2)^2$. These are the [one-axis UHL conventions](../../../R61/UHL.md). This is a translation law on the reconstructed data. We have not identified $u$ with a spatial speed. For $R=4$ an arithmetic progression of $P$ values up to a fractional linear map suffices. For $R<4$ the recurrence has trigonometric solutions. No sign is imposed by finite records alone.

## 3. Exactly what nine phase records would require

There is an implementation in the **clock-conditioned** model of Mix. Use nine consecutive nonoverlapping bins of width $h$ inside a positive patch. The window now spans $9h$, unlike the $4h$ sign experiment. Use a separate two-state register with sign $z_i$ for each bin, and $b_{\mathbf z}(s)=a z_i$ only on bin $i$. Every history has the same magnitude. For fixed charge and a complete crossing the nine final registers factor into pure states with phases $\pm Qa I_i$. This readout requires nine addresses and a common clock interval. It does not inherit the finite-volume estimate for the shorter pulse. [Angles](../Angles/README.md) presents a different nine-reading experiment.

For an explicit precision budget assume $h\le1/8$ and $1/2\le f^{-2}\le2$ on this patch. Take $Q=\lceil1/h\rceil$, $a=1/(8Qh)$. With zero auxiliary charge in Mix and $p\in[-5Q,-4Q]$, the clock radicand $W$ is at least $2Q^2/3$ and $D\ge31/32$ throughout. The relative phase $\theta_i=I_i/(4h)$ lies in $[1/8,1/2]$. Measuring the negative Pauli $Y$ gives mean $\sin\theta_i$ for the ordered phase signs $(+,-)$. Repeat on $N$ independent preparations. Clip the empirical means to $[0,1/\sqrt2]$ and invert with arcsine. By the $\sqrt2$ Lipschitz constant, variance and a union bound, all nine integrals have relative errors at most $\eta$ except with probability at most $9\cdot128/(N\eta^2)$. This simple estimate can be expensive.

For each triple, $\widehat C/C$ is between $(1-\eta)/(1+\eta)$ and its reciprocal. On the normalized three rows of (1), $\eta=h^2/32$ guarantees $`|\widehat C-C|<h^2/10`$. Thresholds $1\pm h^2/4$ then suffice since $\cosh h-1\ge h^2/2$ and $1-\cos h\ge11h^2/24$. Reusing the same observations in several comparisons does not yield independent trials. A drift of comparable scale is a material systematic error. Actual phase measurements beyond the assumed range can also wrap by a full cycle.

## 4. A rival that fools every position at one spacing

On $[-1,1]$ compare $G_0=\mathrm{sech}^2s$ with
$$
                 G_1=G_0-\rho\cos(2\pi s/h),\qquad f_j=G_j^{-1/2},
$$
where $0<\rho<\mathrm{sech}^2(1)$. Every interval of length $h$, **at every position**, gives exactly the same integrated phase. So do all integer multiples. The curvature of the rival at zero is
$$
                   K_1(0)=\frac{-2+\rho(2\pi/h)^2}{2(1-\rho)}.
$$
It can be positive while $K_0=-1$. There is no inconsistency with (1). The rival is not required to have constant curvature. If only a finite list of endpoints is tested, a perturbation to the primitive $P$ supported between neighboring endpoints can also escape detection while preserving $P'>0$.

The [continuum proof](Interval.md) excludes such rivals under exact conditions at two incommensurate spacings. For a fixed second spacing and increasingly fine ripples the absolute integral of the perturbation is bounded by $\rho h/(\pi n)$ after replacing the frequency by $2\pi n/h$. Thus finite error bars do not inherit the exact theorem. The analytic functional question and the physical question of achieving sufficient accuracy have different answers.
