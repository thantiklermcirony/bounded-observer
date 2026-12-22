[All studies](../../ORDER.md) · [Original source](../../collection/Lightcone/Anisotropy.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The frozen pattern fails a directional test

[Chapter guide](README.md) · [Frozen population](../../collection/Lightcone/fossil.py) · [Survey extract](../../collection/Lightcone/anisotropy_sdss.txt) · [Calculation](../../collection/Lightcone/anisotropy.py) · [Output](../../collection/Lightcone/anisotropy.txt)

**The simplest frozen tracer model misses a large orientation dependence in the galaxy data.** A model can reproduce a rise and fall in the angle-averaged correlation yet fail to predict how pairs align with the observer. For the middle BOSS sample a summary of that directional signal is 65.13. The three frozen waves plus an isotropic trend predict 0.35. The residual is 4.67 times its estimated error.

This is a conditional comparison using measurements **before** the survey's displacement reconstruction. It approximates the survey binning and geometry and uses a mock-based covariance. It omits the detailed angular selection, survey window, redshift errors, scale-dependent galaxy physics and nonlinear velocities. The three redshift samples overlap. The error ratios below are retrospective diagnostics and must not be combined into a detection significance.

## 1. What would make this pattern directional?

Let a conserved test population inherit the initial marker log-volume contrast, then follow the synchronous geodesics. The pure marker solution has zero first-order perturbation of their expansion, since the spatial metric variation has zero trace in [Split §3](../Structure/Split.md). The continuity equation then preserves this initial contrast to first order. This population is distinct from objects that continue to [move with the markers](Carriers.md).

The example uses the [three degrees selected from the first reconstructed sample](../Population/Floor.md), $n=(23843,43480,63086)$, with respective point variances $(0.009839,0.008717,0.005528)$ and total $V=0.024084$. In true ruler units of separation $x$ the undistorted correlation is

$$
 f(x)=\sum_n p_n Z_n(\sqrt W x),\qquad
 Z_n(\chi)=\frac{\sin((n+1)\chi)}{(n+1)\sin\chi},\qquad W=10^{-7}.
$$

This is the covariance of an isotropic field on the spatial three-sphere. Neither the powers nor the degrees are adjusted to the new measurements. At this order there is no independent growing peculiar-velocity field. The two available sources of an apparent orientation signal in the test are the survey's conversion to fiducial positions and the propagation of light. The latter is bounded in §5.

## 2. Data and radial bins

Use the public [Satpathy et al. pre-reconstruction release](https://data.sdss.org/sas/dr12/boss/papers/clustering/Satpathy_etal_2016_COMBINEDDR12_full_shape_corrfunc_multipoles.zip), also available from the [SDSS mirror](https://dev-mirror.sdss.org/sas/dr12/boss/papers/clustering/Satpathy_etal_2016_COMBINEDDR12_full_shape_corrfunc_multipoles.zip). The archive matches the [published SHA-1](https://dev-mirror.sdss.org/sas/dr12/boss/papers/clustering/boss_papers_clustering.sha1sum). The [offline tables](../../collection/Lightcone/anisotropy_sdss.txt) contain all three monopoles, quadrupoles and corresponding joint covariance matrices, with the source filenames and numerical tokens. See [Satpathy et al., §§4–5](https://arxiv.org/pdf/1607.03148#page=5) for the original measurement, fiducial cosmology and mock catalogues.

There is a practical ambiguity. Each multipole table gives 202 unit-spaced rows. Each covariance has 48 rows in total. The paper describes a five-unit width and a fitting range of 25 to 150. The archive's multipole comparison plots show 24 points per multipole, from about 27.5 to 142.5. We infer 24 consecutive bins covering $25\le s<145$, monopole first and quadrupole second. Here $s$ is in fiducial $h^{-1}$ Mpc. For example, rows 26–30 are treated as unit intervals centred at 25.5–29.5 and averaged with squared-centre weights. This reproduces the broad profiles and scale of the plotted errors. The archive does not specify the exact compression in those terms. We vary the alignment and weighting in §6.

The primary comparison uses 19 bins covering $50\le s<145$, avoiding the smallest scales. These data overlap the [Ross post-reconstruction samples](../Population/Survey.md) used to illustrate the angle-averaged fit. They supply an additional directional test of the same sky.

## 3. Include the distance conversion

The Alcock–Paczyński effect arises because radial separations use the expansion rate while transverse separations use an integrated distance. Use the earlier cold background approximation with $A=0.00080594$, $C=0.00034124$. At effective redshift $z$ let

```math
 \begin{aligned}
 d_H&=[A+C(1+z)^3]^{-1/2},&
 d_M&=\frac{\sin(\sqrt W\int_0^z d_H(t)\,dt)}{\sqrt W},\\
 d_H^F&=2997.92458[0.69+0.31(1+z)^3]^{-1/2},&
 d_M^F&=\int_0^z d_H^F(t)\,dt .
 \end{aligned}
```

The true distances are in ruler units and the fiducial ones are in $h^{-1}$ Mpc. Set $s_\perp=d_M^F/d_M$ and $s_\parallel=d_H^F/d_H$. In the local plane-parallel approximation a pair at separation $s$ and line-of-sight cosine $\mu$ is evaluated at

$$
 x=s\sqrt{\frac{1-\mu^2}{s_\perp^2}+\frac{\mu^2}{s_\parallel^2}} .
$$

For any spatial function $g(x)$ project the monopole and quadrupole as

```math
 g_0(s)=\int_0^1 g(x)\,d\mu,\qquad
 g_2(s)=5\int_0^1 \frac{3\mu^2-1}{2}\,g(x)\,d\mu.
```

Average within each separation bin using $`s^2\,ds`$. These are correlation functions, so the volume Jacobian of a power-spectrum conversion is unnecessary. The angular and radial quadratures agree to better than $10^{-11}$ in the tested columns when increasing each from 12 to 24 Gauss points.

Allow an arbitrary cubic in **true** separation as a phenomenological nuisance. This lets a smooth isotropic background contribute to the directional prediction through the same geometric conversion as the three waves. It gives more freedom than merely adding a cubic to the final monopole. The cubic is refitted separately in each pre-reconstruction sample and need not itself be a physical covariance.

## 4. Estimate the trend without fitting the quadrupole

Write the data as monopole $m$ and quadrupole $q$ with joint covariance $\Sigma$. The projected frozen terms are $f_0,f_2$ and the corresponding design matrices for $1,x-1,(x-1)^2,(x-1)^3$ are $D_0,D_2$. Define

$$
 L=(D_0^t\Sigma_{mm}^{-1}D_0)^{-1}D_0^t\Sigma_{mm}^{-1},\qquad
 \widehat q=f_2+D_2 L(m-f_0).
$$

Only the monopole enters the fit. Since $LD_0=I$, the angular residual $r=q-\widehat q$ cancels any such cubic. Its covariance includes the shared monopole noise,

$$
 B=[-D_2 L\ \ I],\qquad \Sigma_r=B\Sigma B^t.
$$

Use $T=t^t q$ with $t_i=-s_i^2/19$ at the bin centres. Positive $T$ denotes a negative average quadrupole weighted by squared separation. The residual error is $\sqrt{t^t\Sigma_r t}$. The convention for $s$ fixes the numerical units of $T$.

| $z$ | $s_\perp$ | $s_\parallel$ | $T$ observed | Three waves | With fitted cubic | Residual ± estimated error | Error ratio |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.38 | 101.196 | 100.849 | 71.57 | 0.039 | 0.337 | 71.24 ± 14.69 | 4.85 |
| 0.51 | 101.094 | 100.651 | 65.13 | 0.050 | 0.346 | 64.78 ± 13.88 | 4.67 |
| 0.61 | 101.022 | 100.516 | 67.06 | 0.057 | 0.444 | 66.61 ± 12.31 | 5.41 |

The monopole squared covariance distances are 24.20, 30.37 and 18.53 on 15 residual dimensions. The middle sample already has some tension in that channel. The much larger angular distances below show the additional cost of requiring a common spatial origin.

## 5. Can a different mix of frozen waves close the gap?

There is a uniform bound for **any nonnegative spatial spectrum** of total variance $V$ in this distance approximation. To see it, let $\mathrm{sinc}(t)=\sin t/t$. The absolute derivative with respect to $\log t$ is at most $t/2$ for $t\le2$, by differentiating $`\int_0^1\cos(tu)\,du`$. For $t\ge2$ it is $|\cos t-\sin(t)/t|\le\sqrt{1+1/t^2}$. In the bins used here $\chi=\sqrt W x<0.0005$. Since $Z_n=\mathrm{sinc}((n+1)\chi)/\mathrm{sinc}(\chi)$, $|Z_n|\le1$ and $|\chi\mathrm{sinc}'(\chi)|\le\chi^2/3$, we have

$$
 \left|\frac{dZ_n}{d\log\chi}\right|
 \le\frac{\sqrt{1.25}+\chi^2/3}{1-\chi^2/6}<1.12.
$$

Thus the entire frozen correlation changes by at most $1.12V$ times a log-separation change regardless of the largest degree. Write $a=(s_\perp/s_\parallel)^2-1>0$. Since $\partial_{\mu^2}\log x\le a/2$, subtracting the value at $\mu^2=1/3$ inside the quadrupole integral yields

$$
 |f_2(s)|\le\frac{1.12V a}{3}
$$

using $`5\int_0^1 |(3\mu^2-1)/2|\,|\mu^2-1/3|\,d\mu=2/3`$. Positive bin averaging preserves the bound.

To include the nuisance fit set $w^t=t^tD_2L$ and use the statistic $`T_*=t^t q-w^t m`$. The cubic cancels exactly and $\sum_i w_i=0$ because its constant column has zero quadrupole. Put $\lambda_i$ equal to the bin mean of $\log s$ with $s^2$ weights. At fixed $\mu$ the angular mapping is proportional to $s$, so adjacent binned monopoles differ by at most $1.12V(\lambda_{i+1}-\lambda_i)$. Summing by parts gives the full spatial bound

```math
 |\mathbb E T_*|\le 1.12 V\left[
 \frac{a}{3}\sum_i|t_i|+
 \sum_{i=1}^{18}\left|\sum_{j=1}^i w_j\right|(\lambda_{i+1}-\lambda_i)
 \right].
```

**Optical allowance.** For the geodesic sample adopt the [general linear propagation bound](../../collection/Lightcone/ceiling.py) $\epsilon=0.00046$ in rms per unit initial rms for standing markers. For the [specific three degrees](../../collection/Lightcone/fossil.py) use $\epsilon=4\times10^{-8}$. If the additional count field has rms at most $\epsilon\sqrt V$ at both endpoints, Cauchy–Schwarz bounds the change of each pair correlation by $(2\epsilon+\epsilon^2)V$, including all cross terms. Its effect on $`T_*`$ is bounded by

$$
 (2\epsilon+\epsilon^2)V\left[1.925\sum_i |t_i|+\sum_i |w_i|\right],
$$

since $`5\int_0^1|(3\mu^2-1)/2|\,d\mu=10/(3\sqrt3)<1.925`$. This is below 0.00004 for the three specified degrees. The larger general allowance is included below. The nuisance cubic is a separate additive survey trend, with no extra physical tracer field correlated with the optical correction.

| $z$ | $`T_*`$ data ± estimated error | Maximum absolute mean at $V=0.024084$, spatial only | Including propagation | Minimum variance needed for central value, rounded down |
|---:|---:|---:|---:|---:|
| 0.38 | 71.23 ± 14.69 | 1.273 | 1.715 | 1.000 |
| 0.51 | 64.78 ± 13.88 | 1.626 | 2.070 | 0.753 |
| 0.61 | 66.59 ± 12.31 | 1.859 | 2.302 | 0.696 |

The final column is a necessary amplitude under the model, with no assurance that any spectrum reaches the bound. Variance near unity would also strain a first-order interpretation. The result closes one possible escape in this comparison. Rearranging power among finer frozen waves at the original variance cannot supply the directional signal.

## 6. What changes the answer?

The [full output](../../collection/Lightcone/anisotropy.txt) gives all 19 bin predictions and several sensitivity checks.

* **Finite geometry.** Place the fiducial pair midpoint at the effective redshift and each member at half the separation on opposite sides. Convert each fiducial radius back to redshift, propagate both positions through the closed distance law and use the spherical cosine rule. The mean $T$ prediction changes by less than 0.002 for the three-wave example. This checks a geometric part of wide-angle effects. It omits the survey's actual distribution of pair centres and lines of sight. The all-spectrum bound uses the plane-parallel formula.
* **Compression.** Moving the input rows by one in either direction while keeping the supplied covariance, or taking equal row weights, gives main error ratios between 4.55 and 5.56. Restricting to $75\le s<145$ gives 3.67, 3.28 and 4.11. These are overlapping sensitivity tests. No correction for estimated inverse covariance or realistic survey window is claimed.
* **Independent directional freedom.** The statistic $r^t\Sigma_r^{-1}r$ is 133.99, 139.27 and 126.84 on 19 angular dimensions. Adding one empirical term $-A_2/s_i^2$ gives 23.56, 23.42 and 18.55 on 18 dimensions with fitted $A_2=81.26,78.40,73.63$. An independent angular cubic instead gives 19.75, 19.54 and 17.27 on 15 dimensions. Both controls use the quadrupole data to fit the new terms. They demonstrate how much of the missing signal is smooth.

The last check is crucial. This test isolates missing directional physics or missing survey response. It cannot uniquely attribute it to peculiar velocities. A proposed completion needs to predict the angular contribution and pass the same measurement procedure, with a physically modelled population and survey selection. Comparing the reconstructed monopole alone would have concealed this requirement.

Run `python anisotropy.py` with NumPy in this directory. The calculation reads only the local SDSS extract. The all-frequency inequality is analytic. Its distance factors and covariance weights are evaluated numerically.
