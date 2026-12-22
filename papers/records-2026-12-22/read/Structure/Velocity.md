[All studies](../../ORDER.md) · [Original source](../../collection/Structure/Velocity.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What if the thing we see falls freely?

[Guide](README.md) · [Density theorem](Bound.md) · [Survey](Growth.md)

The density bound is insufficient for a redshift measurement. Rapidly oscillating functions can differ very little in value and a great deal in slope. A freely falling tracer lets us address velocity directly without taking a derivative of an approximation.

**Conditional result.** In the large-scale band of [Bound](Bound.md), add negligible, nonrelativistic, freely falling test bodies with a specified initial velocity and no backreaction. The velocity divergence divided by the phase contrast today tracks the cold growing-mode result to a fractional error below **0.00055**, per spatial mode and at every epoch in the interval. The bodies and their preparation are hypotheses. A galaxy catalog has additional selection, projection and averaging effects.

## 1. A velocity integral

Use $2\le n$, $k_0\le30$, $r=\dot r=0$ and the initial pair in [Bound](Bound.md). Let the covariant spatial component of the tracer four-velocity be $-\partial_i(u_tY_n)$ to first order. With zero shift, its geodesic equation gives $\dot u_t=\Phi=P$ by differentiating the lapse term in the metric. Denote $W_t=H u_t$ and take $W_t(0)=0.4$. Then

```math
 W_t(N)=0.4\,\frac{H(N)}{H(0)}
       +\int_0^N\frac{H(N)}{H(\xi)}P(\xi)\,d\xi .
```

Here 0 denotes the initial expansion time. The same formula with $H_c,p_0$ gives $w_0=1-p_0$ because $(\log H_c)'=-\rho$ and $w_0'=p_0-\rho w_0$. In particular $0.4\le w_0<0.70$. Since $`|j_e-1|\le8E_*<3.53\cdot10^{-6}`$, each positive kernel differs from its cold partner by a relative factor below $3.6\cdot10^{-6}$ in absolute deviation. Its cold integral is bounded by

```math
 \int_y^Y\frac{H_c(y)}{H_c(z)}\,d\log z
 \le\frac23\sqrt{1+A/C}<1.23.
```

Section 3 of Bound gives $|P-p_0|<0.000080001$. Hence

```math
 |W_t-w_0|<3.6\cdot10^{-6}w_0+
 (1+3.6\cdot10^{-6})\,1.23\,(0.000080001)<0.000102 .
```

Deviating from the initial velocity adds precisely $`[H(N)/H(0)]\,\delta W_t(0)`$ in linear theory.

## 2. The link to the measured shape

The peculiar velocity divergence in this gauge is $\theta_t=k^2 u_t$ per harmonic. Define
$$
 g_t=-\frac{\theta_t}{H\Delta_{\rm today}}
 =\frac{\rho}{y}\frac{W_t}{P_{\rm today}}\frac{H_c^2}{H^2},
 \qquad
 g_c=\frac{\rho}{y}\frac{w_0}{p_{0,\rm today}}.
$$
Here $\Delta_{\rm today}=-k_0^2P_{\rm today}/e_{\rm today}$ and $e_{\rm today}=3C/2$. This compares the velocity with the **phase** density today. The cold expression is the derivative of the normalized growth factor $(p_0/y)/p_{0,\rm today}$ with respect to $N$. The three ratios in $g_t/g_c$ deviate from unity by at most $0.000102/0.4$, $0.00027/(1-0.00027)$ and $0.0000036$, respectively. Multiplying the endpoint bounds gives $|g_t/g_c-1|<0.00055$. The correction for using the regular cold solution from arbitrarily early times in the survey integral is below $10^{-9}$ by [Bound §5](Bound.md) and the same positive lower bounds. It fits inside the rounding margin.

Thus at redshifts 1.48 and 0.38 the predicted ratio for each such tracer mode is within 0.001 of 0.8080, using the [survey calculation](../../collection/Structure/growth.txt). Positive averaging over the same band preserves the relative bound for identically weighted growing modes. The survey estimator, galaxy bias, radiation, initial velocities and the origin of the tracers need separate checks. The SDSS test is a comparison to a template.
