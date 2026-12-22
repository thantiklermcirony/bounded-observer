[All studies](../../ORDER.md) · [Original source](../../collection/Flow/Lensing.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A gravitational check outside the primary fit

[Guide](README.md) · [Release and windows](LensData.md) · [Propagation](../../collection/Flow/weyl.py) · [Projection](../../collection/Flow/lensing.py) · [Results](../../collection/Flow/lensing.txt) · [Direct matter test](../../collection/Flow/contrast.txt)

Temperature and polarization constrain the radiation. Bending of light also depends on the gravitational potentials along its path. **Two preparations that look similar in the primary microwave bands can predict very different amounts of bending.** A third can agree on both and still forecast quite different matter power at a particular wavelength.

This is an exploratory comparison to the [Planck PR4 lensing reconstruction](https://arxiv.org/abs/2206.07773) using [the authors' data](https://github.com/carronj/planck_PR4_lensing). The same microwave sky contributes to both the primary and lensing analyses. The lensing measurements were excluded from the preparation fits. That does not make the datasets statistically independent.

## 1. Recover the potential that light actually sees

Use the [adjusted scalar variables](../Imprint/Angular.md). The potential for lensing is the half-sum of the original metric potentials,
$$
 W_\gamma=\tfrac12(\Psi+\Phi)
 =P-r-3H_c r'/b^2-\pi/2 .
$$
Indeed $P=\Psi-r+H\tau$, with $H\tau=3H_c r'/b^2$ in [our units](../Departure/Evolution.md), and $\Psi-\Phi=4r+\pi$. Using only the adjusted spatial potential would omit both the marker and the directional stress.

For all seven initial columns, the conventional early start in the closed model, and a compressed version retaining neutrino moments through order ten, integrate to today. Integrate to $y=1100$ with LSODA, then use fourth-order Runge–Kutta on the same hierarchy at order 24 with the absorbing upper half. In $x=-\log y$ the step is at most 0.025 and at most $0.55 H_c/[b+q(1+4Gy/(3B))]$. Save 151 times on the 310-point frequency mesh. The largest normalized terminal energy-constraint error in any column is about 0.00030 in an isolated stress column at $b=0.05$, dropping below $1.1\cdot 10^{-6}$ across $b\ge0.4$. These are diagnostic residuals. The stress column is zero in all six low-order fits and the five later alternatives.

## 2. Project the potentials

Take one effective last-scattering plane at $`y_*=1090.7243307`$ from the external calibration. Write $`S(d)=\sin(\sqrt w\,d)/\sqrt w`$ and $`d_*`$ for its radial distance. For a unit input response $W_\gamma(b,d)$ and common supplied primordial spectrum $\mathcal P$, put $P_W=2\pi^2\mathcal P W_\gamma^2/b^3$. Use the ordinary linear Born and Limber approximations, including $L+1/2$ in the projection frequency. See [Lewis and Challinor](https://arxiv.org/abs/astro-ph/0601594) and [LoVerde and Afshordi](https://arxiv.org/abs/0809.5112). We estimate

```math
 C_L^{\kappa\kappa}\simeq [L(L+1)]^2
 \int_0^{d_*}
 \frac{S(d_*-d)^2}{S(d_*)^2 S(d)^4}
 P_W\left(\frac{L+1/2}{S(d)},d\right)\,dd .
```

This follows from the factor $-2$ in the potential projection and $L(L+1)/2$ converting lensing potential to convergence. In logarithmic frequency the absolute Jacobian is $`S(d)/\cos(\sqrt w\,d)`$. Apply 192-point Gaussian quadrature, using cubic splines in frequency and time. The numerical prescription is a continuous high-degree approximation on a closed space. It is least secure at low angular order. In contrast the [primary sky calculation](../Departure/Projection.md) uses discrete spatial degrees.

Use $0.05\le b\le80$ with the lower end also restricted by the source distance. The same formulas extend below the primary cutoff of 0.4 and above 40 for this check. The six-sample interpolation is used only through 40. The absence of its shorter-scale tail affects comparisons to the full early solution. With the early solution imposing that same upper cutoff changes the largest fractional band by about 0.85%. Doubling the integration range from 40 to 80 matters much more for some fitted alternatives. [The table](../../collection/Flow/lensing.txt) also measures the effect of thinning the input grid and increasing the quadrature order to 288.

An external [CAMB run](../../collection/Flow/lenscontrol.py) uses the same calibrated background and ordinary growing initial state. The maximum fractional difference between its linear lensing bands and our early solution is 0.00061. This is a check of units, signs in the transfer, approximations and projection on this background. Power alone cannot check an overall sign.

## 3. Compare through the published windows

Let $d$ denote the nine published estimates, $B$ the released bin matrix and $V$ the CMB-marginalized covariance. Without readjusting the input spectrum or overall amplitude compute $Q=(B C-d)^T V^{-1}(B C-d)$. The second column of scores adds the **same** CAMB nonlinear-minus-linear band correction to every result. That is a sensitivity test. Actual nonlinear corrections are model dependent.

| Preparation | Linear $Q$ | With conventional shift |
|---|---:|---:|
| Late, common material at rest | 164.89 | 152.60 |
| Split species at rest, trained on 90 bands | 12.77 | 10.83 |
| Rest4, refitted through frequency 40 | 915.76 | 948.42 |
| Joint3, density and compensated velocity | 8.83 | 10.15 |
| Cos4, at rest with different species loadings | 9.43 | 8.60 |
| Cos6, at rest with different species loadings | 10.36 | 9.12 |
| Earlier evolution | 8.91 | 8.35 |
| Earlier history retained through order ten | 9.09 | 8.42 |

Rest4 and Cos4 use the same four cosine distances and differ in the fitted coefficients. The first fit ignores primary contributions above frequency 40. The second extends to 80 and penalizes the size of the coefficients more strongly. Neither uses lensing in its objective. A narrow primary fit can hide a large change in late clustering. At the highest lensing band the predicted linear convergence power in $10^{-7}$ units is about 1.54 for Rest4 and 0.41 for Cos4, with a measurement near 0.39.

These scores use the released windows as given. We omit the model-dependent reconstruction response correction, nonlinear matter modeling, changes in the shape of the source surface, corrections to Limber and post-Born effects. Some example solutions generate large fluctuations where linearization can break down. The formal linear predictions flag a problem without computing its nonlinear resolution. This analysis assigns no significance to differences of order one in $Q$ and combines no likelihoods. A direct comparison is particularly unreliable for spectra far from the fiducial reconstruction.

## 4. Where to look next

The [three-scale test](Shape.md) asks for matter power itself. Its scales were chosen after examining the predictions. Publication of the choices before a direct test makes the next step checkable. A comparison of the hypotheses using calibrated high-redshift data would still be needed. A broad lensing integral and a narrow matter-power measurement ask different questions about the same fields.
