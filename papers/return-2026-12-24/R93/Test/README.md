# Does the clock's pressureless density grow with the galaxies?

[Overview](../README.md) · [Growth law](../Growth/README.md) · [Earlier expansion history](../../R92/Medium/README.md) · [Calculation](check.py) · [Replay](results.txt)

**The full distance and growth comparison is acceptable, but the redshift dependence of growth is a weak spot.** Keep the closed expansion curve used previously and fit just one fluctuation amplitude. The squared residual is 12.40 on 12 SDSS entries with 11 residual degrees of freedom. The three lower-redshift galaxy samples predict a quasar growth observable around 0.38, below the reported 0.462. The difference is 1.55 standard errors using growth alone and about 2.3 when the associated distance measurements constrain the comparison.

The result is conditional on which density and velocity the tracers follow. A gravity experiment sensitive only to the linear stress of [the aligned solution](../Growth/README.md) cannot distinguish it from ordinary irrotational dust in general relativity. A fluctuation of the material label count alone need not carry that gravitational signal. No equation here derives galaxy formation, the fluctuation amplitude, the acoustic ruler or the coupling of a luminous tracer to the clock.

## 1. What was held fixed

Normalize the scale factor to $a=1$ today. Take the [R92 example](../../R92/Medium/README.md) exactly as recorded,

$$
F(a)=(Hr_d/c)^2=A-Wa^{-2}+Ca^{-3},\quad
(A,W,C)=(0.00080692,0.000001,0.00034151).
$$

That choice used DESI distance summaries. The new data below are from a different survey analysis. We never multiply SDSS and DESI likelihoods or assume their sky volumes are independent. This is a retrospective check, with the uncertainty in the original background shape held aside. A separate sensitivity test varies that shape.

Set $(\Omega_\Lambda,\Omega_K,\Omega_m)=(A,-W,C)/F(1)=(0.7032412,-0.0008715,0.2976304)$ and $E(a)=H/H_0$. For redshift $z$ assume that the frequency gap used for comparison is fixed per proper time, so standard metric propagation gives $a=(1+z)^{-1}$. For the common comoving ruler,

$$
J(z)=\int_0^z\frac{du}{\sqrt{F(1/(1+u))}},\quad
D_M/r_d=\frac{\sin(\sqrt W J)}{\sqrt W},\qquad
D_H/r_d=F(a)^{-1/2}.
$$

The frozen test keeps both shape and distance scale. The profiled test fits a common positive multiplier $l$ on all eight distance predictions, keeping the three dimensionless density parameters fixed. This varies $c/(H_0r_d)$ relative to the earlier 29.5214. It does not measure $H_0$ and $r_d$ separately.

## 2. From the gravitating mode to the observable

Use the pre-crossing dust branch with a cosmological constant, minimally coupled Einstein gravity, a regular growing mode, negligible radiation over the fitted epoch and no extra scale-dependent clustering species. For $N=\log a$ and primes denoting $d/dN$, the linear gravitating density mode obeys

$$
D''+(2+E'/E)D'-\tfrac32\Omega_m(a)D=0,\qquad
\Omega_m(a)=\Omega_m a^{-3}/E(a)^2 .
$$

One solution is $E(a)$ by substitution. Reduction of order gives the growing solution normalized at present,

$$
D(a)=\frac{E(a)I(a)}{E(1)I(1)},\qquad I(a)=\int_0^a\frac{dx}{x^3 E(x)^3}.
$$

This is the standard [matter and vacuum growth calculation](https://academic.oup.com/mnras/article/322/2/419/963632). Extending the dust equation to $a\to0$ selects the regular solution of this late-time model. It does not compute the transfer through a physical radiation era. The numerical integration substitutes $x=a u^2$ and checks both quadrature order and the independent differential equation.

Assume the tracer velocities follow the gravitating dust flow on the scales used for redshift-space distortions, with the usual linear bias and velocity interpretation. The use of peculiar velocities to measure growth is explained in [Kaiser 1987](https://academic.oup.com/mnras/article/227/1/1/1065830). With one free present linear amplitude $S=\sigma_{8,0}$ and scale-independent growth,

$$
f=\frac{D'}D,\qquad \sigma_8(z)=S D(a),\qquad f\sigma_8(z)=S D'(a).
$$

A compensated clock mode or velocity bias that changes what the tracer follows would require a new forward model. An extra clock wave carrying no linear density perturbation is not, by itself, grounds for changing $D$.

| $z$ | $D_M/r_d$ predicted | $D_H/r_d$ predicted | $D$ | $f$ | $D'$ | Observed $f\sigma_8$ and marginal error |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.380 | 10.22161 | 24.23555 | 0.82209 | 0.70310 | 0.57801 | 0.49740 ± 0.04509 |
| 0.510 | 13.25642 | 22.47082 | 0.76998 | 0.75098 | 0.57824 | 0.45900 ± 0.03772 |
| 0.698 | 17.25359 | 20.09686 | 0.70269 | 0.80632 | 0.56659 | 0.47300 ± 0.04429 |
| 1.480 | 29.88238 | 12.89939 | 0.50483 | 0.92485 | 0.46690 | 0.46200 ± 0.04494 |

## 3. Data and fiducial geometry

We use the Gaussian distance and growth blocks for BOSS galaxies, eBOSS luminous red galaxies and quasars in the [completed SDSS-IV eBOSS analysis](https://arxiv.org/html/2007.08991). The spectroscopic samples, covariance treatment and likelihood distinctions are described in the [survey paper, pp. 13–15](https://arxiv.org/pdf/2007.08991#page=14). The two lower BOSS bins share a covariance. We follow the release treatment of the quasar block as separate. We omit non-Gaussian MGS and ELG likelihoods, the forest, and other observations. This is a selected subset, not the complete SDSS result.

The four unmodified files are from [Cobaya's BAO data distribution at revision bb0c1c9](https://github.com/CobayaSampler/bao_data/tree/bb0c1c9009dc76d1391300e169e8df38fd1096db). The script checks SHA-256 before reading. Preserve file endings.

| Local file | SHA-256 |
| --- | --- |
| [Galaxy vector](sdss_DR16_BAOplus_LRG_FSBAO_DMDHfs8.dat) | `a098ea4df320ac1c18a9404237a75ae26953e16403a20294beb1d9573be33c56` |
| [Galaxy covariance](sdss_DR16_BAOplus_LRG_FSBAO_DMDHfs8_covtot.txt) | `409cabbf4ccf6993053427f5a34d52e6557f2429c17777267459471180e72f96` |
| [Quasar vector](sdss_DR16_BAOplus_QSO_FSBAO_DMDHfs8.dat) | `cddd6cbbca7dadc910a5e8742f1f2144c066cb347b8ba03ae0bd4876fa06d8ed` |
| [Quasar covariance](sdss_DR16_BAOplus_QSO_FSBAO_DMDHfs8_covtot.txt) | `88f844447fb546792769cdf09b4df7b7a7f77a948f02ef371f54a6f7dddb3d41` |

**Fiducial corrections.** The survey fit already varies transverse and radial dilation and reports $D_M/r_d,D_H/r_d,f\sigma_8$ jointly. We compare these directly following the [likelihood implementation](https://github.com/CobayaSampler/cobaya/blob/master/cobaya/likelihoods/base_classes/bao.py). We do not apply a second universal Alcock–Paczyński multiplier to $f\sigma_8$. The [survey paper's discussion surrounding Figure 15](https://arxiv.org/html/2007.08991) describes the rescaled templates used for the galaxies, the different quasar convention and the remaining shape and fiducial dependence included in their systematic assessment. The quasar radial entry 13.23 is confirmed by [Neveux et al., Eq. 42 and Table 11](https://arxiv.org/pdf/2007.08999#page=17). The compressed likelihood is appropriate here only insofar as the tracer model and scale dependence are close to those used in extraction. We have not remeasured multipoles.

## 4. Fits, a withheld block and a failed shape check

For data $y$, covariance $V$, offset $o$ and design matrix $X$, use generalized least squares with $P=(X^\top V^{-1}X)^{-1}$, $\hat b=P X^\top V^{-1}(y-o)$ and $Q=(y-o-X\hat b)^\top V^{-1}(y-o-X\hat b)$. Columns are the distance vector and $D'$ on their respective rows. When distance is frozen its contribution moves to $o$. All fitted amplitudes are positive. Growth-only and distance-only calculations use their marginal covariance submatrices. The joint calculations retain every supplied correlation. For example the growth correlation between redshifts 0.38 and 0.51 is 0.4773. Quasar growth correlates 0.6364 with transverse and −0.3474 with radial distance.

| Fit | $l$ | $S$ | $Q$ | Residual degrees of freedom | Nominal upper tail |
| --- | ---: | ---: | ---: | ---: | ---: |
| Growth entries only | — | 0.8560 ± 0.0428 | 3.248 | 3 | 0.355 |
| Joint, frozen scale | 1 fixed | 0.8679 ± 0.0366 | 12.405 | 11 | 0.334 |
| Joint, profiled scale | 1.00782 ± 0.00689 | 0.8749 ± 0.0371 | 11.117 | 10 | 0.348 |

**What the overall scores hide.** Give each redshift its own growth observable but leave the distance model unchanged. Minimizing over those four free entries leaves precisely the distance-only score by the covariance Schur complement. Replacing the four values with the one dust amplitude adds three restrictions. This gives a separate test of the predicted shape, accounting for geometry.

| Scale | Distance-only $Q$ | Additional $Q$ for the dust shape | Nominal three-degree tail |
| --- | ---: | ---: | ---: |
| Frozen | 4.91945 | 7.48547 | 0.05793 |
| Profiled | 3.25044 | 7.86644 | 0.04885 |

The profiled comparison narrowly fails a nominal 5% check. It would be misleading to label that robust evidence against dust. Holding $\Omega_K$ fixed and using $\Omega_m=0.28$ gives 0.0656, while 0.32 gives 0.0335. Multiplying the quasar growth **prediction** by 1.01 as a diagnostic gives 0.0612, and by 0.99 gives 0.0385. These shifts are stress tests, not adjustments to the data or estimates of systematic uncertainty. A constant $f\sigma_8$ with the same number of parameters gives a lower joint $Q=5.757$ and growth-only $Q=0.843$. This descriptive control is no complete alternative dynamics. The quoted tails are fixed-shape Gaussian diagnostics, with no adjustment for the several retrospective choices, overlaps with earlier sky coverage or the original fit of the background.

**Withhold the quasar block.** Fit the three galaxy redshifts first. The predictive residual covariance for the withheld block is $R=V_Q+X_QP_{\rm gal}X_Q^\top$, including the uncertainty in its predicted mean. For residual $r$ and the two distance coordinates $d$, the conditioned growth residual is $r_g-R_{gd}R_{dd}^{-1}r_d$ with variance $R_{gg}-R_{gd}R_{dd}^{-1}R_{dg}$. This residual uses the measured quasar distances and is distinct from a prediction made without seeing any part of that block.

| Training and prediction | Predicted quasar growth | Observed minus predicted, in residual standard errors |
| --- | ---: | ---: |
| Only galaxy growth | 0.38428 | +1.55 |
| Galaxy distances and growth, frozen scale | 0.37915 | +1.68 |
| Same, conditioned on quasar distances | 0.37948 | +2.25 |
| Galaxy distances and growth, profiled scale | 0.38164 | +1.62 |
| Same, conditioned on quasar distances | 0.37650 | +2.32 |

With both amplitudes fitted, the **whole** withheld block has $Q=5.632$ on three coordinates, nominal upper tail 0.131. The conditioned growth comparison highlights where the discrepancy sits. It cannot be counted again as a separate experiment.

## 5. What the fast-wave alternative would need to explain

At the same expansion history, the [earlier R92 medium](../../R92/Medium/README.md) has longitudinal principal speeds $c$ and $2c/3$. For orientation compare the slower restoring frequency squared to the dust gravitational source $4\pi G\rho_m$,

$$
\frac{(2ck/3a)^2}{(3/2)H_0^2\Omega_m a^{-3}}=
\frac{(2ck/3H_0)^2}{(3/2)\Omega_m(1+z)} .
$$

At $`k=0.02\,h\,{\rm Mpc}^{-1}`$ with $`h=H_0/(100\,{\rm km\,s^{-1}Mpc^{-1}})`$ this ratio ranges from 1,443 to 2,593 across the four redshifts. It increases as $k^2$. This is a comparison of terms, not a transfer function. The illustrative wavenumber lies within the Fourier analysis scales tested in [Neveux et al., Table 9](https://arxiv.org/pdf/2007.08999#page=15). A high-frequency velocity field need not have zero variance. The zero vector in the compressed growth likelihood has formal $Q=403.13$, but identifying that vector with the R92 medium would be unjustified. That number is not a rejection statistic for the fast-wave model.

A useful failure of identifiability appears even in a simpler sensitivity exercise. Multiply only the gravitational source in the linear growth equation by $0<\eta\le1$ while keeping expansion fixed. This is a phenomenological change of response, not the R92 field equation. The matter-era growing exponent is $p=(\sqrt{1+24\eta}-1)/4$. The replay integrates $D$ with $D'/\eta$ to keep the small-$`\eta`$ limit regular and profiles both amplitudes.

| Response $\eta$ | Fitted $S$ | Joint $Q$ |
| ---: | ---: | ---: |
| 1 | 0.875 | 11.117 |
| 0.5 | 1.166 | 7.408 |
| 0.1 | 2.954 | 10.969 |
| 0.01 | 20.101 | 15.227 |

The formal $\eta\to0^+$ fit sends $S$ to infinity with $\eta S\to0.188$. It cannot be identified with the strictly zero response and finite amplitude. Large fitted fluctuations undermine the linear tracer approximation. An independent measurement of the matter amplitude, such as a matched lensing analysis, would constrain this trade.

**A discriminating next measurement.** Retain the scale and angle dependence. For the linear distant-observer limit, write $\vartheta=-\nabla\cdot\mathbf v/(aH)$ for the velocity divergence with comoving derivatives. For deterministic tracer bias $b$, no velocity bias and noise-subtracted spectra, the coefficients of $1,\mu^2,\mu^4$ in the redshift-space power are $c_0=b^2P_{\delta\delta}, c_2=2bP_{\delta\vartheta}, c_4=P_{\vartheta\vartheta}$. A single growing dust mode gives $\vartheta=f\delta$, so $c_2^2=4c_0c_4$ and $c_2/(2c_0)=f/b$ in each linear bin. Mixed oscillatory phases can break coherence, and even a coherent wave can make the ratio scale dependent. Galaxy bias, nonlinear motion, survey windows and projection effects can do so as well. The test would require forward predictions of both models with those effects included. The four compressed values cannot perform it.

## Replay

Run `python -B check.py` with Python and NumPy. The script checks all four data files, positive definiteness, quadrature refinement, an independent growth integration, unrestricted-growth fits and the exact residual decompositions for each withheld block. Values above are numerical results with convergence checks. No raw survey reduction, formal proof of a measurement or new detection is claimed.
