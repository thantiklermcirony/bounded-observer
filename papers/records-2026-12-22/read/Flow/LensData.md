[All studies](../../ORDER.md) · [Original source](../../collection/Flow/LensData.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Planck PR4 lensing data for a direct band comparison

[Guide](README.md) · [Bandpowers](../../collection/Flow/lens_data.txt) · [Covariance](../../collection/Flow/lens_cov.txt) · [Windows](../../collection/Flow/lens_window.txt) · [Source checks and conversion](../../collection/Flow/get_lens.py)

These are nine lensing convergence measurements covering $8\le L\le400$ from the Planck NPIPE generalized minimum-variance reconstruction of [Carron, Mirmelstein and Lewis, JCAP 09 (2022) 039](https://doi.org/10.1088/1475-7516/2022/09/039). The inputs come from the [authors' public PR4 lensing repository](https://github.com/carronj/planck_PR4_lensing/tree/e08f1dc256f0c442662a708eb22e2cb488408fee/planckpr4lensing). The covariance is the [CMB-marginalized version](https://raw.githubusercontent.com/carronj/planck_PR4_lensing/e08f1dc256f0c442662a708eb22e2cb488408fee/planckpr4lensing/data_pr4/pp_consext8_npipe_smicaed_TiPi_jTP_pre30T_kfilt_rdn0cov_PS1_CMBmarged_cov.dat). Use these files for an exploratory band comparison at the released reconstruction response.

## What each array means

| File | Dimensions | Contents |
|---|---|---|
| [Data](../../collection/Flow/lens_data.txt) | 9 by 2 | Published mean multipole, then measured convergence power |
| [Covariance](../../collection/Flow/lens_cov.txt) | 9 by 9 | Covariance of those nine powers in the same order |
| [Windows](../../collection/Flow/lens_window.txt) | 9 by 401 | Each row multiplies $C_L^{\kappa\kappa}$ from $L=0$ through 400, with zeros outside its band |

Apply the windows directly. Their sums range from about 0.996 to 1.028. Renormalizing them or sampling a theory just at the nine mean multipoles changes the comparison. For a dimensionless convergence spectrum in the stated order, use

```python
import numpy as np

ell, measured = np.loadtxt("lens_data.txt").T
cov = np.loadtxt("lens_cov.txt")
window = np.loadtxt("lens_window.txt")
prediction = window @ Ckk[:401]
delta = prediction - measured
Q = delta @ np.linalg.solve(cov, delta)
```

## Normalization and source files

The [release's unit test](https://raw.githubusercontent.com/carronj/planck_PR4_lensing/e08f1dc256f0c442662a708eb22e2cb488408fee/planckpr4lensing/tests/tests_pr4lensing.py) uses the standard [CAMB lens potential spectrum](https://camb.readthedocs.io/en/latest/results.html#camb.results.CAMBdata.get_lens_potential_cls). On the unit sphere, convergence is half the negative angular Laplacian of the lens potential. Consequently

$$
 PP_L=\frac{[L(L+1)]^2}{2\pi}C_L^{\phi\phi},
 \qquad C_L^{\kappa\kappa}=\frac{[L(L+1)]^2}{4}C_L^{\phi\phi}
 =\frac{\pi}{2}PP_L .
$$

The conversion keeps the mean multipoles and the [published windows](https://raw.githubusercontent.com/carronj/planck_PR4_lensing/e08f1dc256f0c442662a708eb22e2cb488408fee/planckpr4lensing/data_pr4/pp_consext8_npipe_smicaed_TiPi_jTP_pre30T_kfilt_rdn0cov_PS1_window/window1.dat) unchanged, multiplies the PP column of the [bandpower table](https://raw.githubusercontent.com/carronj/planck_PR4_lensing/e08f1dc256f0c442662a708eb22e2cb488408fee/planckpr4lensing/data_pr4/pp_consext8_npipe_smicaed_TiPi_jTP_pre30T_kfilt_rdn0cov_PS1_bandpowers.dat) by $\pi/2$, and multiplies its CMB-marginalized covariance by $(\pi/2)^2$. The input covariance is symmetrized at rounding precision. The standalone errors printed in the bandpower file are omitted because the selected covariance supplies the uncertainties.

**Scope.** The [CMB-marginalized dataset](https://raw.githubusercontent.com/carronj/planck_PR4_lensing/e08f1dc256f0c442662a708eb22e2cb488408fee/planckpr4lensing/data_pr4/pp_consext8_npipe_smicaed_TiPi_jTP_pre30T_kfilt_rdn0cov_PS1_CMBmarged.dataset) inherits the [base binning](https://raw.githubusercontent.com/carronj/planck_PR4_lensing/e08f1dc256f0c442662a708eb22e2cb488408fee/planckpr4lensing/data_pr4/pp_consext8_npipe_smicaed_TiPi_jTP_pre30T_kfilt_rdn0cov_PS1.dataset). It also specifies a separate linear correction to the reconstruction response with a [fiducial subtraction](https://raw.githubusercontent.com/carronj/planck_PR4_lensing/e08f1dc256f0c442662a708eb22e2cb488408fee/planckpr4lensing/data_pr4/pp_consext8_npipe_smicaed_TiPi_jTP_pre30T_kfilt_rdn0cov_PS1_CMBmarged_lensing_fiducial_correction.dat) and [additional windows](https://raw.githubusercontent.com/carronj/planck_PR4_lensing/e08f1dc256f0c442662a708eb22e2cb488408fee/planckpr4lensing/data_pr4/pp_consext8_npipe_smicaed_TiPi_jTP_pre30T_kfilt_rdn0cov_PS1_CMBmarged_lens_delta_window/window1.dat) reaching $L=2500$. That model-dependent correction is omitted here. Neither the additive fiducial term nor the extra windows should be applied on their own. A distance computed here does not reproduce the full PR4 likelihood or incorporate correlations with separately fitted primary microwave spectra.

## Verification

Run `python get_lens.py` with NumPy for offline checks on shape, support, mean multipoles, covariance symmetry and positive definiteness. The optional `--check` fetches only the 15 pinned input files and verifies their SHA-256 digests against the ordered list in [the converter](../../collection/Flow/get_lens.py). It also checks the ratio of each measured bandpower to the windowed [release fiducial](https://raw.githubusercontent.com/carronj/planck_PR4_lensing/e08f1dc256f0c442662a708eb22e2cb488408fee/planckpr4lensing/data_pr4/FFP10_wdipole_lenspotentialCls.dat) against the printed amplitude to within 0.0005. `--write` downloads, verifies and regenerates the three extracts.

The SHA-256 values for the local files as generated with LF line endings are

```text
83e512bb3dbd657d462ddd8d0c2fd06a5a4b291df30a7981c51ce9a339e1ef6d  lens_data.txt
cae4e2dfc16972680c8cc84d07eaa19aa87a90271f4196d0243698289fce4f14  lens_cov.txt
e373ea8371bd0c8c9c400f7fc2062cbffd98730f9d3eb5cf1e30e6ea18ebebbe  lens_window.txt
```
