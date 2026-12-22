[All studies](../../ORDER.md) · [Original source](../../collection/Joint-Geometry/Distances.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# An upper limit on the load carried by a cosmic reference frame

**[E] Retrospective calculation on public distance summaries · 21 December 2026**  
[Assumptions and derivation](Expansion.md) · [Check](../../collection/Joint-Geometry/expansion.py) · [Output](../../collection/Joint-Geometry/expansion.txt) · [Source files](../Clock-Sky/Sources.md)

## 1. A bound for every regular law in the specified family

Take the spatially flat, expanding, four-field background in [Expansion](Expansion.md). Normalize $A=1$ today and use units where light speed is one. Assume the measured redshift is $x-1=z$ with $x=1/A$ and that all six radial baryon acoustic oscillation measurements give $d=D_H/r_d=1/(H r_d)$ using a common comoving sound horizon $r_d$. This relates cosmological instruments to the metric. The internal average clock need not measure redshift directly. The analysis uses the [DESI DR2 paper](https://arxiv.org/abs/2503.14738) and [combined BAO release](https://github.com/CobayaSampler/bao_data/tree/master/desi_bao_dr2). The exact inputs and their provenance are included.

Write

```math
\Xi=\frac{r_d^2 |P|\kappa}{\sqrt3\,\gamma}.
```

The expansion inequality gives $d(Hr_d)^2/dx=-2r_d^2\dot H/x\ge4\Xi x^3$. Thus at every pair of redshifts
$$\boxed{\Xi\le\frac{d_j^{-2}-d_i^{-2}}{x_j^4-x_i^4},\qquad z_j>z_i.}$$
Additional independently conserved matter is allowed if its density plus pressure is nonnegative. Arbitrary curvature, interactions that transfer the charges, changed redshift calibration or a material frame covering only a small region can invalidate the comparison.

**Data result.** With the central numbers the smallest of 15 bounds is 0.0000864024 from $1.484$ to $2.330$. This point estimate is susceptible to selection and measurement noise. For simultaneous coverage take the six two-sided marginal Gaussian intervals with half-width $k\sigma_i$, where $k=\Phi^{-1}(1-0.05/12)=2.6382573$. The union bound gives at least 95% simultaneous coverage under those marginal assumptions, even with correlations. Use $d_j-k\sigma_j$ and $d_i+k\sigma_i$ in the numerator to get the largest possible value on the box. All intervals stay positive. Only then minimize over pairs.

| Pair | Upper endpoint for $\Xi$ |
|---|---:|
| 1.321 to 2.330 | 0.0001033234 |
| 0.934 to 2.330 | 0.0001033569 |
| 0.706 to 2.330 | 0.0001037044 |

Rounded outwards, **$\Xi\le1.034\times10^{-4}$** is a conservative 95% upper limit within this statistical and physical model. There is no positive lower limit from this calculation. A vanishingly weak sector is allowed. It would be a contradiction if independent measurements required a larger product under the same assumptions. DESI did not observe these reference fields. The calculation uses effective bin redshifts, template-dependent released distance summaries and a Gaussian approximation. The confidence statement concerns the specified intervals and omits uncertainty in the model and choice of summary likelihood.

## 2. Does the simplest member describe the distances by itself?

Use all thirteen summaries and their covariance, including the volume distance at 0.295. In a flat background put
$$(H r_d)^2=C+G x^2+M x^3+S x^6,\qquad C,G,M,S\ge0.$$
The free references give $G=r_d^2\kappa^2/(3\gamma a)$ and $S=r_d^2 aP^2/(3\gamma)$, so $\Xi=\sqrt{3GS}$. The gradient term has the same redshift power as a curvature contribution to the expansion rate. The transverse distance here is still the flat integral. $M$ adds a separate pressureless component and $C$ a constant. These choices describe late distances only.

Use $`D_M/r_d=\int_0^z d(z')\,dz'`$ and $D_V/r_d=[z(D_M/r_d)^2d]^{1/3}$. Minimize the squared residuals whitened with the full Cholesky factor. Three starts agree to $10^{-6}$ in the objective. Adaptive integration checks the fixed 64-node quadrature at the fitted transverse distances. Reported coefficients below are multiplied by 1,000.

| Terms | $1000 C$ | $1000 G$ | $1000 M$ | $1000 S$ | $\chi^2$ | Free coefficients |
|---|---:|---:|---:|---:|---:|---:|
| Free references only | — | .909372 | — | .002226 | 34.373 | 2 |
| Constant and free references | .271297 | .763278 | — | .003461 | 6.288 | 3 |
| Constant and dust | .805937 | — | .341242 | — | 10.271 | 2 |
| Constant, dust, gradient | .730392 | .076284 | .316387 | — | 9.503 | 3 |
| All four | .315132 | .698742 | .029366 | .003150 | 6.255 | 4 |

The two-component reference-only example fits poorly. Adding the constant markedly changes the result. That three-coefficient example has $\Xi\simeq8.90\times10^{-5}$ and extrapolates its rescaled minimum to $`z_*\simeq2.85`$, **beyond** the last distance in the fit. A best fit can slightly exceed the central pair limit because its predicted distances differ from the measured central values. It lies below the simultaneous upper limit.

The smaller residual than constant plus dust does not establish a physical preference. The fits are retrospective, one has an extra parameter, the family choices overlap and the coefficient boundaries matter. No independent validation, evidence ratio or complete early-universe likelihood is claimed. For example, the fitted ratio of the $x^6$ to the $x^2$ terms would exceed 470,000 already at $z=100$ if extrapolated. A theory with this history must explain the acoustic ruler, ordinary matter, radiation, perturbations and galaxy formation. This calculation treats the ruler as supplied. The reference-only histories lack a model of the very sources used to observe them.

## 3. What can be tested next

Given an independent upper allowance $f$ for the fraction of squared expansion supplied by the stiff term at some $x_e$ **within the demonstrated validity of the free model**, the fitted $S$ must satisfy $S\le f (H_e r_d)^2/x_e^6$. This is independent of the low-redshift fit. A future check of the common minimum needs independent separation of the other density components. Looking up the minimum in a function fitted under the free assumption would be circular. The location and shape test as derived applies to the material contribution alone.
