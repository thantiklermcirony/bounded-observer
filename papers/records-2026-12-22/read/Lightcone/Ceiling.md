[All studies](../../ORDER.md) · [Original source](../../collection/Lightcone/Ceiling.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How much can propagation alone change the counts?

[Overview](README.md) · [Light transfer](Ray.md) · [Exact margins and survey calculation](../../collection/Lightcone/ceiling.py) · [Output](../../collection/Lightcone/ceiling.txt)

**Theorem in the specified model.** For any finite spectrum of pure longitudinal marker waves in the [closed example](../Return-Field/Repair.md), with homogeneous and isotropic second moments and arbitrary initial velocities, the linear geodesic count signal of [Ray §3](Ray.md) obeys

```math
 \|\mathcal N\|_{\rm rms}\le0.00046\,\sigma_i,\qquad
 \|\mathcal D\|_{\rm rms}\le0.00013\,\sigma_i,\qquad 0<z\le0.75 .
```

Here $\sigma_i^2$ sums the initial point variances of fractional marker volume and its conformal rate divided by $\sqrt\ell$ at each degree. This assumes initially uniform freely falling sources with no independent density or velocity perturbation and no selection. The metric, propagation, expansion and initial conditions are hypotheses.

## 1. No upper wavenumber

By the covariance decomposition in [Criterion §1](Criterion.md) take a unit point variance harmonic $Y$ and normalize $r=-R/(\ell-3)$ with $R_i^2+R_i'^2/\ell=1$. The initial epoch is $y_i=10600$ with $y=a_0/a$. Set $w=10^{-7}$, $A=0.00080594$, $C=0.00034124$, $C_\pm=C(1\pm0.00003)$. The [energy bound](../Structure/Bound.md) gives $A+C_- y^3\le H^2\le A+C_+ y^3$. For $1\le y\le1.75$,

$$
 92<\mathcal H=H/(\sqrt w y)<108,\qquad
 |\mathcal H'/\mathcal H^2|\le2,\qquad x\le X=0.0071 .
$$

Use a tangent to $A/y^2$ at $5/3$ for the lower bound, convexity for the upper, $\dot H=-\dot\alpha^2$ with $\dot\alpha^2\le3H^2$, and $x=\sqrt w\int_1^y du/H(u)$.

The quantity $R^2+R'^2/\ell$ decreases since its derivative is $-4\mathcal H R'^2/\ell$. Integrating $(a^2R')'=-\ell a^2R$ using $|R|\le1$ gives

$$
 |R'|\le \sqrt\ell(y/y_i)^2+\tfrac25\ell\sqrt{w/(C_- y)} .
$$

The radial frequency law of [Ray §4](Ray.md) gives $`\|Y_x\|^2=\ell/3`$, $`\|Y_{xx}\|^2=\ell(3\ell-4)/15`$, $\mathbb E[Y Y_{xx}]=-\ell/3$. The odd derivative is orthogonal to both even terms. Hence

```math
 \|g\|=\frac{2|R'|}{\sqrt{5\ell(\ell-3)}}<0.0078=G ,
```

```math
 \|Q+\mathcal H g\|^2
 =4\left(\frac{3\ell-5}{15(\ell-3)}R^2+\frac{R'^2}{3\ell}\right)
 \le4/3 .
```

Thus $`\|Q\|<2`$. By the triangle inequality on the ray, $`\|Z\|\le Gx`$ and

```math
 \|B\|\le B_*=\frac{GX/2+2X^2/6}{1-X^2/6}.
```

Here $\sin x\ge x(1-x^2/6)$ and $\sin(x-u)\le x-u$. Using $0\le x\cot x/\mathcal H-x\le1/92$ gives $`\|\mathcal D\|\le B_*+G/92`$ and $`\|\mathcal N\|\le2 B_*+3G/92+2XG`$. The [rational comparisons](../../collection/Lightcone/ceiling.txt) give the stated bounds. Orthogonality of different input components adds variances under linear transfer even though the light-cone output need not be a stationary spatial field.

## 2. A stronger bound for short standing waves

For $`R_i=1,R'_i=0`$ and $b=\sqrt{w\ell}\ge3$, set $U=aR$. Then $U''+\ell U=(a''/a)U$ with $|a''/a|\le2\mathcal H^2$. The logarithmic growth of $\sqrt{U^2+U'^2/\ell}$ is at most $\mathcal H^2/\sqrt\ell$ per unit conformal time by $2|UV|\le U^2+V^2$. Its integral is at most

```math
 \frac{1}{b}\int_1^{y_i}\frac{H(y)}{y^2}\,dy
 \le \frac{\sqrt A+2\sqrt{C_+ y_i}}{b}<1.28.
```

The initial norm is below $1.2a_i$. Returning to $R$ costs a factor at most $(1+108/9486)/a$ at the late endpoint by the triangle inequality. Hence $\sqrt{R^2+R'^2/\ell}<0.00074$ throughout the late interval. Substitution in the two variance expressions gives $`\|g\|<8\times10^{-8},\ \|Q\|<0.001`$ and

```math
 \|\mathcal N\|<4\times10^{-8}
```

per unit initial rms. The exact scalar inequalities are in [fossil.py](../../collection/Lightcone/fossil.py).

## 3. A survey benchmark without assuming spatial stationarity

Use the five-band fourth difference from [Chapter 30](../Population/Survey.md), with weights $(1,-4,6,-4,1)/6$. Suppose each structured mean correlation bin is a positive normalized pair average of the output at two points on the observed cone, plus an arbitrary cubic in the bin centres. The cubic cancels. If the maximum rms at either point is $S$, the absolute pair contribution is at most $S^2$ by Cauchy–Schwarz even for different directions and times. The fourth difference is bounded by $8S^2/3$.

Adopt the same retrospective 360-tail Gaussian check on the [BOSS DR12 reconstructed data](https://arxiv.org/abs/1607.03145). Let $`G_*`$ bound any additional gain in maximum rms relative to the uniform optical bound, including any assumed processing. The lower limits below are conditional on the same measurement and noise assumptions.

| Effective redshift | Lower fourth difference | Minimum rms | Required $`G_*`$ at $\sigma_i=0.1$ |
|---:|---:|---:|---:|
| 0.38 | 0.00131885 | 0.02224 | 483.45 |
| 0.51 | 0.00139869 | 0.02290 | 497.87 |
| 0.61 | 0.00103695 | 0.01972 | 428.68 |

This is a scale comparison for the direct linear channel. A real reconstructed catalogue may shift positions, use signed weights, include intrinsically clustered sources or apply a selection function, violating this interpretation. These factors have not been measured as gains. The [initial loading example](Fossil.md) shows how an additional contribution evades this particular limit.
