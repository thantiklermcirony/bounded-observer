[All studies](../../ORDER.md) · [Original source](../../collection/Population/Floor.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How much variation does the galaxy pattern require?

[Guide](README.md) · [Data and covariance](Survey.md) · [Certificate](../../collection/Population/floor.py) · [Output](../../collection/Population/floor.txt) · [Comparison to the field](Uniform.md)

**A conditional lower bound within 1% of constructive examples.** Give the model a free smooth trend and any nonnegative isotropic spectrum, even one chosen after seeing the data. Under the binned comparison below, the structured part alone still requires appreciable variance. The bound uses all 21 radial measurements and permits infinitely many wavelengths. It is conditional on a simple translation of reconstructed galaxy correlations into a field on a spatial sphere.

| Effective redshift | Required variance above | Example variance | Residual norm of example |
|---:|---:|---:|---:|
| 0.38 | 0.0239269 | 0.024084 | 5.991 or less |
| 0.51 | 0.0179674 | 0.018057 | 5.991 or less |
| 0.61 | 0.0126461 | 0.012722 | 5.991 or less |

All examples use only three specially selected spatial degrees plus a cubic trend. They are separate fits to overlapping samples, with no shared physical law. They illustrate how little a match establishes about the mechanism. The lower bounds use integer and rational inequalities. The upper examples are numerical.

## 1. Assumptions and a data-dependent test

Use the [Ross et al. BOSS DR12 galaxy measurements](https://arxiv.org/abs/1607.03145) and [extracted tables](../../collection/Population/survey_sdss.txt) described in [Survey](Survey.md). Denote the vector of 21 monopole values by $d$, their published covariance by $C_d$, and the fiducial bin centres by $s_i=52.5+5i$ in $h_{\rm fid}^{-1}$ Mpc. Assume the bin mean of a correlation uses weights proportional to $s^2$ within each width-five bin. Put $\chi=\sqrt{10^{-7}}s/D$, where $D\ge90$ is the fiducial length of a ruler in those units. The same bound applies to a positive mixture of such dilations independent of bin. Define $Z_l(\chi)=\sin((l+1)\chi)/[(l+1)\sin\chi]$.

A candidate mean is
$$
 \mu_i=p_3(s_i)+\sum_{l\ge0} a_l\langle Z_l\rangle_i,\quad
 a_l\ge0,\qquad V=\sum_l a_l<\infty .
$$
Here $p_3$ is any polynomial through degree three in the bin centre. The second term is the spatial correlation of an isotropic field with point variance $V$ by the [addition rule](Spectrum.md). The polynomial need not be a physical correlation. It allows the candidate to absorb smooth background changes.

Require $(d-\mu)^t C_d^{-1}(d-\mu)\le36$ after fitting the polynomial. The radius 6 is a tolerance in the full covariance metric, **not** six standard errors on a single prespecified measurement. Under Gaussian summary noise with known covariance and a true mean in this class, projecting out four polynomial directions leaves 17 dimensions. The probability that any of the three true signals fails the radius criterion is at most $3\Pr(\chi^2_{17}>36)\simeq0.01376$. This illustration does not require independence of the three samples. Estimated covariances, choices made after inspecting these data and deviations from the measurement model make it inappropriate to advertise this as a discovery probability.

Choose a vector $\lambda$ annihilating polynomials through degree three. Cauchy–Schwarz implies
$$
 L_\lambda=\lambda^t d-6\sqrt{\lambda^t C_d\lambda}
 \ \le\sum_l a_l\lambda^t\langle Z_l\rangle
 \ \le V\sup_l\lambda^t\langle Z_l\rangle . \tag{1}
$$
This is simultaneous over every such vector on the same error event. The weights can be selected with the observed data. The [search](../../collection/Population/dualwork.py) maximized the left side numerically subject to a discretized upper bound of one on the response, after whitening and projection. We then rounded coordinates in a basis of fourth differences. The proof uses the 17 integers per sample stored in [floor.py](../../collection/Population/floor.py). Optimality of the search is unnecessary.

## 2. A bound covering every spatial frequency

Write $x=s/100$ and $t=100\sqrt{10^{-7}}(l+1)/D$. Apart from $\chi/\sin\chi$, the kernel is $\mathrm{sinc}(tx)=\sin(tx)/(tx)$. Since $\chi<0.0006$ and $\sum|\lambda_i|<110$, the neglected factor costs at most
$$
 110[(1-0.0006^2/6)^{-1}-1] .
$$
Denote the weighted sum of bin-averaged sinc functions by $f(t)$. For $t\ge125$, $|f|\le\sum_i 20|\lambda_i|/[(i+10)t]$. For $0\le t\le125$, use a grid of spacing 0.02 including zero, where $f(0)=0$. The interpolation error on each interval is at most
$$
 \frac{0.02^2}{8}\sum_i|\lambda_i|\frac{(i+11)^2}{1200}.
$$
This follows by integrating the second derivative of $`\mathrm{sinc}(tx)=\int_0^1\cos(txu)\,du`$ and bounding $x$ by the right bin edge.

For a bin $[j/20,(j+1)/20]$ the average equals

```math
 \frac{24000}{((j+1)^3-j^3)t^3}
 [\sin(tx)-tx\cos(tx)]_{j/20}^{(j+1)/20}.
```

For nonzero grid points $t=i/50$ all angles are integer multiples of 0.001. Evaluate the elementary rotation by its Taylor expansion through degree 15. Both dropped tails cost less than $10^{-42}$ per coordinate. Rounding each component to integer multiples of $10^{-42}$ leaves the initial complex error below $3\cdot10^{-42}$. A rounded complex multiplication costs below $2\cdot10^{-42}$. Repeatedly advancing by the elementary step increases the accumulated error by less than $7\cdot10^{-42}$ per step while the accumulated modulus stays below 1.01. For the inner powers through 31, use the exact unit rotation for the accumulating term and the outer-step error times a modulus below 1.01 for the new term. The total complex error stays below $10^{-34}$, including the inner rounding. Both modulus bounds follow by these same estimates.

The absolute sum of endpoint coefficients is below 20,000 and each bracket factor has magnitude below 200. Rounding those coefficients to the same grid and dividing by $t^3$ leaves less than $10^{-20}$ error in each nonzero sample. The code checks the bounds with upward rounding for noise, the radial tail, interpolation and the spherical correction. The three frequency suprema are below 1.004. The lower bounds in the table use the individual limits in [the output](../../collection/Population/floor.txt). This calculation includes continuous $t$, so discreteness of the three-sphere cannot open an untested gap.

## 3. Could even the best spectrum require much more?

For each sample take the three degrees and three weights in [floor.py](../../collection/Population/floor.py), calculated from the largest peaks of the dual response and a constrained fit. Use the same distance approximation as [Survey](Survey.md). Integrate in each bin with 16 and 32 Gauss nodes and fit only the four polynomial coefficients by covariance-weighted least squares. The two residual norms agree within $10^{-10}$. All three spectra are feasible at radius 6 and require less than 1.01 times the certified minimum bound. Their components are carefully chosen to match the measurement, with different weights at each epoch.

This test gives an input to the [amplitude comparison](Uniform.md). It is sensitive to the assumed survey operation. Redshift-space distortions, reconstruction, a changed window, shot noise and bias need not be expressible as a stationary positive correlation plus a polynomial. In particular it gives no absolute lower bound on the variance of the physical matter without an additional link between that matter and the observed galaxies.
