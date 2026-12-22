[All studies](../../ORDER.md) · [Original source](../../collection/Lightcone/Fossil.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The same pattern can survive in a different population

[Overview](README.md) · [Optical bounds](Ceiling.md) · [Fit and certificate](../../collection/Lightcone/fossil.py) · [Output](../../collection/Lightcone/fossil.txt) · [Directional failure](Anisotropy.md)

**An initial loading rule makes a large difference.** A frozen contrast can pass an angle-averaged galaxy test across three epochs with a single tuned spectrum. Even allowing for propagation, the example needs less than 0.7% more initial variance than the lower bound for this class. The directional data then expose a contribution it misses.

## 1. When does the pattern get written?

Start with standing markers at $y_i=10600$ in [Ray](Ray.md). Consider three complete, conserved populations of test sources whose gravity is neglected.

| Population | Initial number assignment | Motion after preparation | First-order proper density contrast |
|---|---|---|---|
| Geodesic, initially uniform | Equal per physical volume | Free fall | Zero |
| Marker-following | Equal per marker volume | Follow fixed labels of $S$ | Current marker volume contrast |
| Inherited, or frozen | Equal per marker volume | Free fall | **Initial** marker volume contrast |

For the last two, the covariant number assigned to a small initial region is proportional to the volume of its image under $S$. Dividing by physical volume gives a fractional perturbation $J_i=\delta\log j_i$. Standing data make the initial velocities equal. The synchronous geodesics remain at fixed coordinates, and their first-order expansion change is zero because the spatial strain is trace free. Conservation then gives $\partial_\eta\delta_{\rm frozen}=0$. The [marker-following current](Carriers.md) accelerates relative to that congruence. This separates remembering the labels at one event from following them continuously.

In fact the marker velocity $w^i=R'D^iY/\ell$ can follow the geodesic law on a whole interval only if $R''=-\mathcal H R'$. Combining with the wave equation gives $\ell R=-\mathcal H R'$ and, differentiating, $(\ell+\mathcal H'-\mathcal H^2)R'=0$. In the late interval $\mathcal H^2-\mathcal H'\le3(108)^2$. Every mode with $b=\sqrt{10^{-7}\ell}\ge3$ is above this value in $\ell$. Its only continuously shared solution is zero. A release into free fall is a physical choice and needs a production or decoupling mechanism.

## 2. A shared spectrum

The frozen count contrast is $J_i$ evaluated at the background position plus $\mathcal N$ from [Ray §3](Ray.md). Shifting an already first-order field contributes only at higher order. Use the [Chapter 30 comparison](../Population/Floor.md) for the reconstructed monopole, with one nonnegative starting spectrum across all redshifts. Use the scalar length conversion $D=s_V$ for each effective redshift, pair weights proportional to squared separation, and an independent cubic trend per sample. Permit an additional pair error from direct linear propagation, with no gain. The radius-six residual tolerance is the same full covariance norm after projecting out each cubic.

Adopt exactly the first sample's earlier solution, degrees $(23843,43480,63086)$ with respective initial point variances $(0.009839,0.008717,0.005528)$. No wave power is refitted for the next samples. The combined initial variance is **0.024084**, or rms **0.15519**. All three satisfy $b\ge3$.

| Effective redshift | Residual norm | Maximum added optical norm | Norm without first, second or third wave respectively |
|---:|---:|---:|---|
| 0.38 | 5.99002 | 0.000154 | 7.840, 7.782, 7.037 |
| 0.51 | 5.10015 | 0.000173 | 7.053, 6.850, 6.517 |
| 0.61 | 4.67419 | 0.000130 | 6.482, 6.736, 5.634 |

For each removal only the trend is refitted. The confidence criterion is a tolerance, not an assertion of a likely model. These populations and their powers were chosen using galaxy data. The samples overlap. Reconstruction, survey response and nonlinear effects are outside this simplified calculation.

For the optical column, let $V$ be the initial variance and let the added rms be at most $\epsilon\sqrt V$ at either point. The change of the pair mean is at most $(2\epsilon+\epsilon^2)V$ by Cauchy–Schwarz, allowing full correlation. Use $\epsilon=4\times10^{-8}$ and multiply by $\sqrt{21}$ times the Frobenius norm of the projected whitening matrix. This covers every normalized positive bin average of such pairs without computing a survey light cone. The fitting calculation uses numerical quadrature and linear algebra.

## 3. Could another spectrum use much less input?

Use the [first sample's certified weight vector](../../collection/Population/floor.py) $\lambda$, cancelling any cubic. It is a fourth difference of positive coefficients with sum 820.8945, and $`\|\lambda\|_1<110`$. For each degree the largest weighted spatial response is at most 1.0036381 by [Floor §2](../Population/Floor.md). At $b\ge3$ add at most $110(2\epsilon+\epsilon^2)$ using the short-wave bound. At $b<3$ the general optical bound would cost more. Those degrees have a smaller spatial response, as follows.

Write $x=s_{\rm fid}/100$, $t=100\sqrt{10^{-7}}(n+1)/D$. Here $D\ge90$, so $t<3.34$. Work first with the flat sinc part of the exact sphere kernel. For uniform bins the fourth difference at spacing $1/20$ is bounded by $(t/20)^4/5$ using $`\mathrm{sinc}(tx)=\int_0^1\cos(txv)\,dv`$ and integrating its fourth derivative over four steps. Reweighting each bin by $x^2$ costs at most

$$
 (t/2)(4d^2/3+4d^3),\qquad d=1/40 .
$$

Indeed for centre $x_0\ge1/2$ and uniform offset $u\in[-d,d]$, the weight change is $(2x_0u+u^2-d^2/3)/(x_0^2+d^2/3)$. It has zero mean, so subtract the central function value, bound the difference by $(t/2)|u|$, and use $\mathbb E u^2=d^2/3$. The sphere correction costs at most $1/(1-0.0006^2/6)-1$ per bin. With the general $\epsilon=0.00046$, the combined low-frequency response is less than 0.394, far below the high-frequency ceiling 1.003647.

The degrees add because the input has diagonal spatial covariance and the response is linear. Dividing the lower weighted data residual of Floor by the larger cap gives

$$
 V>0.0239266 .
$$

The example variance divided by this lower limit is below 1.007. The [script](../../collection/Lightcone/fossil.txt) reuses the earlier integer certificate and checks the new margins with rational arithmetic. This bound is about the assumed class of reconstructed mean correlations. It does not derive the preparation, the ruler, galaxies or luminous matter. Crucially the [pre-reconstruction directional test](Anisotropy.md) fails even if one redistributes this variance across arbitrarily many degrees.
