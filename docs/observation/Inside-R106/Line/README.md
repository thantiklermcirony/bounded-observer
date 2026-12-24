[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R106/Line/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Can one central reader replace a whole array?

[R106](../README.md) · [Local information](../Diamond/README.md) · [Radiation](../Patch/README.md) · [Calculations](../../../../papers/observation-2026-12-24/Inside-R106/Line/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R106/Line/results.txt)

**Yes for a radial free-wave statistic.** Every simultaneous radial average used by Diamond can be recovered by a single time-smearing of the field at the centre. We then construct a different, signed time-smearing. It separates two prescribed geometries in expectation with one common proper-time protocol. Vacuum noise makes that second comparison expensive.

## 1. An exact identity along a worldline

Work in conformal coordinates with three independent free Maxwell fields. Each electric component obeys the free wave equation. Write $Y=\sum_i F^i_{0i}$. Given a radial weight $b(r)$ supported in $`r<a`$, form

```math
w(t)=2\pi\int_{|t|}^a r b(r)\,dr \quad (|t|<a),\qquad w(t)=0 \quad (|t|\ge a).
```

Then on free solutions, also as a smeared operator in the conformal vacuum representation,

```math
\boxed{\int b(|\mathbf x|)Y(0,\mathbf x)\,d^3x
=\int w(t)Y(t,\mathbf 0)\,dt.}
```

For a plane wave the spatial integral equals the Fourier transform of its one-axis projection at $|\mathbf k|$. Rotational symmetry makes the choice of axis immaterial. The projection is exactly $w$, and both frequency signs give the same transform by evenness. The constant mode also agrees. Superposition proves the claim. This direction of the identity holds on the torus before spatial wrap as well. A regular smearing can be approached by temporal smoothing and spatial mollifiers shrinking to the origin. The field variance converges when $Q_3(w)$ is finite by the [Fourier formula](../Patch/README.md). For weights reaching the boundary first shrink their support.

| Desired simultaneous spatial weight | Central time weight inside the interval |
|---|---|
| $\sqrt{a^2-r^2}$ | $(2\pi/3)(a^2-t^2)^{3/2}$ |
| $a^2-r^2$ | $(\pi/2)(a^2-t^2)^2$ |

The **same operator** can therefore realize the continuum sensitivity of [Diamond](../Diamond/README.md) with one worldline as a limit. This identity assumes free propagation, the stated mode velocities, and access to one coherent time integral. A chain of invasive readings would change the field. The proper-time switching that implements a prescribed conformal weight also depends on the geometry. It would be circular to assume the correct history for that switch while testing which history is present.

## 2. Use the same physical switch in both candidate geometries

Use a separate comparison in the spatially flat continuum, with prescribed scale factor and initial conformal vacuum covariance. Keep $6\pi G_{\rm N}=\hbar=c=1$. On the unloaded background in the earlier notation, scalar momentum $q>0$, spatial volume $V=qL(x)$, $s=x+\mathrm{constant}$ and $`q=V\,ds/(2d\tau)`$ give $`d\tau=L\,dx/2`$. Put $\tau=0$ at the mark $x=0$. With spatial scale normalized to one at that mark the two profiles are

| Hypothesis | $L(x)$ | Proper time $\tau(x)$ | Relative scale $R(\tau)$ |
|---|---|---|---|
| E, expanding Einstein member | $e^x/2$ | $(e^x-1)/4$ | $(1+4\tau)^{1/3}$ |
| B, turning volume treated as physical | $\cosh x$ | $\sinh(x)/2$ | $(1+4\tau^2)^{1/6}$ |

The two hypotheses here are distinct physical metrics minimally coupled to the fields. A change of variables transforming the matter law along with the metric gives no such distinction. No equation for inhomogeneous gravity on B is established. We assume a common local proper clock with predetermined windows centred on the scalar mark. The ability to predict or retrospectively identify that mark needs its own apparatus.

Take the same preparation rule in both cases. Impose an aligned uniform electric field in each of the three directions with positive amplitude. A comoving observer measures the proper mean $3d_0/R(\tau)^2$ where $d_0>0$ is the per-field proper amplitude at the central mark. Indeed the conformal electric field stays constant, and both tetrad factors contribute $1/R$. One can instead specify the field at the start. The resulting $d_0$ can differ between histories. The contrast below cancels this unknown amplitude in each history.

Let $p(v)=30v^2(1-v)^2$ on $[0,1]$, zero outside. It has integral one and mean $1/2$. With $`0<T\le 1/10`$ define the **one signed observable** by applying the proper time weight
$$
f(\tau)=T^{-1}[p(-\tau/T)-p(\tau/T)]
$$
at the central worldline to the sum of the proper electric components. Denote the means of the positive early and late averages by $\mu_-,\mu_+$, so the signed mean is $\mu_--\mu_+$. This calculation does not require simultaneous projective readings of two noncommuting quantities.

B has exactly zero signed mean by evenness. For E,
$$
\mu_- -\mu_+
=3d_0\int_0^1 p(v)\left[(1-4Tv)^{-2/3}-(1+4Tv)^{-2/3}\right]dv\ \ge\ 8T d_0 .
$$
The odd terms of the binomial expansion are positive in the difference. The first term gives the bound. Thus the contrast of the means $(\mu_- -\mu_+)/(\mu_-+\mu_+)$ cancels the amplitude. At $T=0.1$ numerical quadrature gives **0.135720 on E and zero on B**. The contrast is a ratio of ensemble means. The decision procedure below needs only the signed observable and a positive floor for $d_0$ on E.

## 3. What does the vacuum do to this result?

In normalized conformal coordinates $du=d\tau/R$ the smearing is $h(u)=f(\tau(u))/R(\tau(u))$ on the conformal electric field. The variance is

```math
\mathrm{Var}=\frac1{2\pi^2}\int_0^\infty k^3|\widehat h(k)|^2dk
=\frac{Q_3(h)}{2\pi}
\le\frac{\|h'\|_2\|h''\|_2}{2\pi}
```

by the mode covariance in Diamond, spherical integration and Cauchy–Schwarz. Here primes are $u$ derivatives. Write dots for proper derivatives and $H=\dot R/R$. Then $h'=\dot f-H f$ and $h''=R(\ddot f-H\dot f-\dot H f)$. The weight and its first derivative vanish at all joins, so the second derivative is square integrable. Both histories obey $|H|\le3$, $|\dot H|\le15$ and $R_{\max}/R_{\min}\le 3/2$ over these windows. The squared proper-time norms of $f,\dot f,\ddot f$ are $20/(7T),240/(7T^3),1440/T^5$. Thus

```math
\mathrm{Var}\ \le\
\frac{\sqrt{3/2}}{2\pi}
(\|\dot f\|+3\|f\|)(\|\ddot f\|+3\|\dot f\|+15\|f\|)<550000
```

at $T=1/10$. All norms on the right use proper time. The same Gaussian laws can be approached with smooth small spatial supports and time weights in the second derivative norm. A point detector with arbitrary measurement strength and negligible self-energy is not assumed to exist.

If $`d_0\ge d_*>0`$ on E, classify the sample mean above $`4T d_*`$ as E. For independent equally prepared realizations of either history a sufficient number for less than 0.005 error on each is any integer greater than

```math
550000\left(\frac{2.58}{0.4d_*}\right)^2
```

for the ideal signed statistic at $T=1/10$, by the one-sided normal tail. With $`d_*=1`$ the [check](../../../../papers/observation-2026-12-24/Inside-R106/Line/results.txt) gives 22,881,377 trials as sufficient. This is a conservative upper bound on the requirement. It is neither a measured sample size nor a necessary cost. Independent copies of a cosmological history cannot simply be assumed available to an observer living through it. No single-pass reliability follows. The second example in the output uses the smaller reference field $\sqrt{2/3}/64$ for scale.

## 4. The remaining apparatus problem

A single free-field observable now replaces an entire synchronized array in the information calculation. A common proper-time weight also produces a definite difference between the two prescribed metrics. The sign of that difference in E follows already from monotonic redshift. The specific size depends on the chosen profiles. Other metrics can give the same statistic.

To turn this into a finite record one needs a localized coupling that accumulates the signed field coherently, one clock that schedules the two windows, a power supply, and a stored result. Their additional noise, emission, and stress must be included. An ideal integral and many independent copies bypass these costs. A viable one-pass test has to improve the resource bounds or change the preparation. The scale factors and matter laws remain hypotheses.
