# Four published bounds on quadratic photon delay

All limits below are lower limits on $E_{\mathrm{QG},2}$ **in units of $10^{10}$ GeV** for the subluminal sign $s_\pm=+1$. The first two columns of energy limits use the same calibrated likelihood method for every burst. The final column uses the publication's three-method average under its intrinsic-lag model. These are distinct analyses of the same observations.

| GRB | RA (°) | Dec (°) | LAT 95% statistical error (°) | Total 95% | Total 99.5% | With intrinsic lag 95% |
|---|---:|---:|---:|---:|---:|---:|
| 080916C |119.87|−56.58|0.12|0.35|0.33|0.28|
| 090510 |333.50|−26.53|0.07|8.6|6.4|4.0|
| 090902B |264.99|27.32|0.06|0.64|0.49|0.58|
| 090926A |353.57|−66.33|0.08|0.48|0.47|0.78|

## Provenance and interpretation

- Vasileiou et al., [Table IV, p. 15](https://arxiv.org/pdf/1305.3463#page=15), rightmost pair in the $n=2$, positive-sign block. These are one-sided bounds from the total dispersion. Their identification with propagation alone assumes negligible intrinsic delay. The authors highlight possible source spectral evolution in 090926A on [pp. 15–16](https://arxiv.org/pdf/1305.3463#page=16). Do not select the strongest of several methods for each burst.
- Vasileiou et al., [Table V, p. 18](https://arxiv.org/pdf/1305.3463#page=18), $n=2$, positive-sign column and [Fig. 10, p. 17](https://arxiv.org/pdf/1305.3463#page=17). The model assigns a zero-mean intrinsic dispersion with spread tied to the observational uncertainty, with method-specific constructions in [§IV C, pp. 10–11](https://arxiv.org/pdf/1305.3463#page=11). Arbitrary compensating emission lags can hide propagation delays. The method change explains why a lag-adjusted average may exceed the single likelihood bound.
- Ackermann et al., *The First Fermi-LAT Gamma-Ray Burst Catalog*, ApJS 209, 11 (2013), [Table 5, p. 23](https://www.openu.ac.il/personal_sites/yoni-granot/papers/LAT_catalog2013.pdf#page=23), [§4.3.2, p. 22](https://www.openu.ac.il/personal_sites/yoni-granot/papers/LAT_catalog2013.pdf#page=22). J2000 equatorial unit vector toward source $u=(\cos\delta\cos\alpha,\cos\delta\sin\alpha,\sin\delta)$ for right ascension $\alpha$ and declination $\delta$. Propagation points along $-u$. The tabulated angular errors are statistical. A pair's separation changes by at most the sum of its two angular errors when both positions lie within their quoted circles.

## Applying the limits

In [Vasileiou et al., Eqs. (2)–(4), p. 3](https://arxiv.org/pdf/1305.3463#page=3), the leading fractional group speed deficit is $1-v_g/c\simeq b E^2$, with $b=3/(2E_{\mathrm{QG},2}^2)$. A table entry $x$ gives $`b\le 3/[2(x\,10^{10}\,\mathrm{GeV})^2]`$. Application to an anisotropic candidate needs the same deterministic, polarization-independent quadratic delay along each ray, including the paper's cosmological redshift weighting. Direction drift, source evolution or an additional energy dependence can invalidate that conversion. A fitted direction-dependent scale is an interpretation of these data.

For valid marginal bounds at fixed directions, the union bound guarantees simultaneous coverage of at least 90% for two preselected 95% limits or 80% for all four. At 99.5% per burst these figures become 99% and 98%, respectively. Searching all pairs requires covering the four-burst family. Independence is unnecessary. Angular intervals introduce their own error budget. The one-sided timing confidence alone excludes neither localization error nor source systematics. Table V supplies nominal 95% method averages, with no separate calibration of the average's joint coverage here. Use it as a source-model sensitivity check.
