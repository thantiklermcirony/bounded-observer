[All studies](../../ORDER.md) · [Original source](../../collection/Flow/Shape.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A three-scale test for an initial record

[Guide](README.md) · [Preparation rules](Preparation.md) · [Lensing](Lensing.md) · [Matter calculation](../../collection/Flow/contrast.py) · [Ratios](../../collection/Flow/ratio.txt) · [Proofs](../../collection/Flow/Flow.lean)

**A prediction to test, with no direct observational result claimed here.** Two preparations that pass similar microwave, survey and lensing checks differ by about 40% in a dimensionless shape statistic. One evolves the pattern from a much earlier time. The other starts with every component at rest and spatially varying proportions of material. Both rely on supplied physics.

## Specify the statistic before comparing it with a new measurement

At redshift $z=3$ use the linear, three-dimensional, comoving total matter power $P(k)$ and wavenumbers
$$
 (k_1,k_2,k_3)=(18,24,32)/147.76460497\ {\rm Mpc}^{-1}
 \simeq (0.12181537,0.16242049,0.21656066)\ {\rm Mpc}^{-1}.
$$
Define
$$
 {\cal R}=\frac{P(k_2)}{\sqrt{P(k_1)P(k_3)}} .
$$
The central frequency is the geometric mean of the others. Multiplying the spectrum by **any** $a k^p$ with $a>0$ leaves the answer unchanged. The factor $k^3/(2\pi^2)$ for dimensionless power cancels too. [Lean](../../collection/Flow/Flow.lean) checks the squared form of this cancellation for multiplicative factors obeying $f_2^2=f_1 f_3$.

This cancels a normalization and a constant slope. It does not cancel changes to the transfer function, spectral running, oscillatory features, an error in distance calibration or arbitrary tracer bias. We chose these three scales after inspecting the [computed contrasts](../../collection/Flow/contrast.txt) and before attempting to use a new dataset to assess the statistic. They test the specified alternatives. They are not universal numbers implied by bounded observation.

## Numerical predictions

| Preparation | Ratio at the three centres | With log half-width 0.05 | With log half-width 0.10 |
|---|---:|---:|---:|
| Early evolution | 1.00546 | 1.00884 | 1.01579 |
| Earlier history through order ten | 1.00550 | 1.00889 | 1.01585 |
| Cos4, motionless with species differences | 0.60831 | 0.61136 | 0.61798 |
| Cos6, motionless with species differences | 0.51857 | 0.52581 | 0.54519 |
| Joint3, relative motions and density differences | 0.18493 | 0.17501 | 0.13174 |
| Rest4, motionless fit that misses the lensing bands | 0.43442 | 0.43920 | 0.45383 |

For the last two columns the [calculation](../../collection/Flow/ratio.py) averages $\log\mathcal R(k_1 e^t,k_2 e^t,k_3 e^t)$ uniformly in $t$ between the stated limits and exponentiates. It uses eight Gauss nodes. This is a geometric average, preserving the cancellation pointwise. It is not the arithmetic band average in any survey. The repeated order-ten calculation extends its interpolation only as far as $32 e^{0.10}<40$ here.

## How large an error could hide the difference?

Suppose the reported power at each scale differs from the ideal prediction by a multiplicative factor between $1-e$ and $1+e$. Let $R_A>R_B>0$ be two predicted ratios. Their ranges cannot overlap if
$$
 e < \frac{\sqrt{R_A}-\sqrt{R_B}}{\sqrt{R_A}+\sqrt{R_B}}.
$$
Indeed the measured ratio divided by the ideal one lies in $[(1-e)/(1+e),(1+e)/(1-e)]$. The squared inequalities and separation argument are in [Flow.lean](../../collection/Flow/Flow.lean). For the early model versus Cos4 the boundary is **12.497%** at the three centres and **12.361%** for the widest geometric average. A common 10% bound on each of the three powers would therefore suffice to separate these two particular forecasts under these assumptions. The bound concerns total error, including theoretical and calibration contributions. It is not a one-sigma forecast. The order-ten reconstruction and the early solution would be much harder to distinguish.

## A physical test still has to measure the right thing

The [solver](../../collection/Flow/contrast.py) computes the comoving matter contrast of [Evolution §4](../Departure/Evolution.md). At the middle scale the early dimensionless power is about 0.0943, versus 0.0474 for Cos4. The integration repeats on a finer angular and time grid. The largest change among the signed responses across the 16 listed frequencies is below $3\cdot10^{-5}$ in units of the early contrast. An exploratory tighter integration used excessive memory and was stopped. The archived calculation uses a bounded step count in the stiff stage and a fixed output grid. These checks do not control nonlinear corrections. Several other extrapolations have power above unity on short scales and are outside the credible linear regime.

One possible source is [the three-dimensional Lyman-alpha forest measurement in eBOSS](https://arxiv.org/abs/2403.08241). That measures transmitted flux. It would require a forward model of the forest, redshift-space effects, temperature and ionization history, instrument and survey windows, covariance and nonlinear evolution. [ForestFlow](https://arxiv.org/abs/2409.05682) illustrates why even the conversion of the three-dimensional flux statistic requires care. An emulator trained only on conventional spectra would need validation on the altered shapes. No ratio from forest data has been inferred here.

A fair test freezes the response laws, scales and observable definition, applies the same measurement pipeline to each model, and makes no further adjustments using the result. A new fit after that would be a different hypothesis.
