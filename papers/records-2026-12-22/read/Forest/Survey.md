[All studies](../../ORDER.md) · [Original source](../../collection/Forest/Survey.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What DESI's absorption map can distinguish

[Guide](README.md) · [Plan recorded before scoring](Design.md) · [All comparisons](../../collection/Forest/score.txt) · [Cut scan](../../collection/Forest/cancel.txt) · [Sensitivity envelope](../../collection/Forest/hull.txt) · [Reproduce](Checks.md)

**Exploratory comparison with real survey measurements.** In 1,266 chosen bins Early has the smallest profiled residual. The advantage over Cos4 nearly vanishes with a more flexible background and reverses at some distance cuts. The distinction is strongest where gas physics and short-scale evolution are harder to model. This is no decisive selection. The two alternatives remain fixed at the coefficients fitted to the earlier [primary control](../Flow/Preparation.md). Neither has been refitted to the DESI data here.

## Inputs and measurement

Use the region A auto-correlation from [DESI DR1](https://data.desi.lbl.gov/doc/releases/dr1/vac/lya-correlations/), following [DESI 2024 IV, especially §§4 and 6, Table 5](https://arxiv.org/abs/2404.03001). The [full-shape analysis](https://arxiv.org/abs/2509.15308) shows the importance of simultaneous tracer and cosmological modelling. Our calculation has one correlation, simplified prescriptions and a fixed background. Data and code attribution belong to DESI and the [Vega contributors](https://github.com/andreicuceu/vega). See [DESI data use and acknowledgments](https://data.desi.lbl.gov/doc/acknowledgments/). No raw survey files are redistributed.

* The published table has 2,500 mean correlation values and their covariance. The embedded DM column is exactly the identity. Read DA and CO, and apply the separate DM_BLIND with all **15,000** pre-distortion inputs. The file retains a desi_y1 header. See [Vega's data handling](https://github.com/andreicuceu/vega/blob/master/vega/data.py) for the column conventions. The first 2,500 of 3,750 output rows have the same geometric ordering as the measured grid. The remaining model coverage extends to 300 in the radial direction. No extra division by WDM is used. [Reader and hashes](../../collection/Forest/release.py).
* Use comoving Mpc/h for radii and h/Mpc for $k$. The model $h=0.68679535$ follows from the chapter 35 background. True wavenumber $k=b/(h d)$, $d=147.76460497$ Mpc. At redshift 2.34 the conversion from the released fiducial coordinates to model coordinates multiplies line-of-sight separation by 1.027918412 and transverse separation by 1.016594959. These are the ratios of radial and transverse distances in each cosmology's own Mpc/h. The former is $E_{\rm fid}/E$ with $E=H/H_0$, and the latter includes the closed-space sine distance. Integrate in model frequencies directly.
* Calculate at mean pre-distortion positions and redshifts. Select **geometric output bin centres** with $`40<r<180`$, $r_\parallel>4$, $r_\perp>24$. The last two restrictions are ours to limit contamination from the first radial row, metals and leakage from close pairs. The smallest pre-distortion separation with any nonzero weight in these selected rows is 21.039. With $r_\perp>12$ it is 11.081. A distance cut does not hard-cut wavenumbers.
* Reintegrate the three preparations at redshift 2.34. [BDF and DOP853](../../collection/Forest/independent.py) agree with [LSODA and fourth-order Runge–Kutta](../../collection/Forest/transfer.py) to within $1.5\cdot10^{-5}$ in the three tested transfer components at the three target frequencies. This uses the same linear equations with two orders of angular truncation. An initial 50,000-call budget failed at $b=79.6$ in the stiff stage. A 180,000 limit completed the 530-node grid. The original coefficient fits are unchanged.

## Fixed forward model

For $u=|k_\parallel|/k$, take the magnitude of the common effective flux response
$$
 B_F=0.1078(1+1.743u^2)+0.0563(1+0.625u^2)e^{-6.51|k_\parallel|}.
$$
The second term approximates high column density absorbers. The overall negative sign cancels in an autocorrelation. We use the DESI combined values from the same survey reanchored from 2.33 to 2.34. They are external inputs with no independent predictive status. Put
$$
 \Delta_m^2=A_s(b/(0.05d))^{n_s-1}T_m^2,\qquad
 P_F=2\pi^2\Delta_m^2 B_F^2 e^{-(2k)^2/2}G_{\rm bin}G_{\rm top}/k^3 .
$$
$G_{\rm bin}$ is the product of two sinc factors with arguments twice the rescaled parallel and transverse frequencies for the 4-unit bin convention, as in [Vega](https://github.com/andreicuceu/vega/blob/master/vega/power_spectrum.py). $G_{\rm top}$ falls from one to zero over $`70<b<100`$ using $1-10x^3+15x^4-6x^5$ in the fractional coordinate. Gaussian damping of the **whole** spectrum is our sensitivity model. It differs from the survey's acoustic-feature treatment.

For model positions $(p,t)$ the adopted local plane approximation is

```math
 \xi_F(p,t)=\frac1{2\pi^2}\int_0^\infty dk_\parallel \int_0^\infty k_\perp\,dk_\perp\,
 P_F\cos(k_\parallel p)J_0(k_\perp t).
```

Multiply each model cell by $[(1+z)/3.34]^{3.8}$ for bias evolution 2.9 and approximate growth exponent −1, then apply the survey matrix. We treat the small redshift span with this single common law. This local cylindrical transform is an approximation on the round model. The separate [exact covariance construction](Domain.md) uses the spherical kernels throughout. [Independent spherical integration](../../collection/Forest/polar.txt) agrees with the cylindrical transform to $3.2\cdot10^{-9}$ on 18 test values before the matrix. Doubling the cylindrical resolution changes each of the three main projected forecasts by less than 0.0009 in the cleaned covariance norm.

## Comparison and the effect of changing the cuts

With selected data $y$ and covariance $LL^\top$, whiten by $L^{-1}$. Project out the 12 whitened columns $L_\ell(r_\parallel/r)(100/r)^j$ with $\ell=0,2,4,6$ and $j=0,1,2$, using Legendre polynomials in measured coordinates. These are unconstrained additive terms based on DESI's broadband check. We do not import the collaboration's priors. Call the resulting operation $P$. Score a forecast $a$ by $`Q_a=\|P(y-a)\|^2`$. Smaller is closer. This is a diagnostic with a supplied covariance, not an official likelihood. Data inspection preceded the [plan](Design.md), while scoring followed it.

| Choice | Cells | Early | Cos4 | Cos6 |
|---|---:|---:|---:|---:|
| No smooth directions | 1266 | 1274.97 | 1302.20 | 1296.29 |
| Main comparison | 1266 | **1235.61** | 1239.85 | 1250.46 |
| Independent nonnegative power amplitudes | 1266 | 1235.61 | 1239.45 | 1248.79 |
| Smooth terms through cubic order | 1266 | 1231.85 | 1232.32 | 1242.31 |
| Broader damping, length 6 | 1266 | 1233.67 | 1234.90 | 1234.88 |
| Minimum radius 25 and transverse 12 | 1408 | 1406.22 | 1742.67 | 1678.81 |
| Minimum radius 80 and transverse 24 | 1101 | 1052.43 | **1051.08** | 1052.29 |

Compare scores only **within** a row. The smaller-cut signal depends strongly on the transverse cut. For minimum radius 25, changing transverse 12 to 24 reduces the Cos4 excess from 336.45 to 27.48. Requiring transverse 32 reduces it further to 5.84. These are overlapping, post-inspection diagnostics. The direction can reverse. The [complete table](../../collection/Forest/score.txt) includes no absorption wings, alternative wing lengths and velocity coefficients, a baryon and baryon-velocity response, a simplified four-line metal phase correction, a sky template projected before distortion, changes in tilt, a second taper at 55–80 and changed geometry. The metal approximation omits species-specific survey remapping. None of these replaces mock validation, thermal and ionization modelling, nonlinear evolution or a joint fit.

## Where the difference goes

Apply $P$ to each forecast difference and split it into two vectors $u$ and $v$. The first comes from a band with unit weight on $18\le b\le32$, rising over 14–18 and falling over 32–38. The other contains everything left. This divides the **difference in power**, with all common filters kept. The [vector calculation](../../collection/Forest/cancel.txt) verifies the sum directly.

| Alternative | Band norm | Outside norm | Cosine of angle | Full norm | Squared fraction remaining |
|---|---:|---:|---:|---:|---:|
| Cos4 | 5.427 | 7.120 | −0.926 | 2.932 | 10.73% |
| Cos6 | 7.914 | 9.580 | −0.948 | 3.259 | 6.88% |

The final column equals $`\|u+v\|^2/(\|u\|^2+\|v\|^2)`$. It is neither a probability nor the fraction of all cosmological information that survives. Replacing only the chosen band in Early raises the Cos4-like score by 38.70. Using the complete Cos4 spectrum raises it by 4.24. Blending the difference to zero between 32 and 40 raises it by 40.02. These transplanted shapes are diagnostics, not dynamical alternatives. Cos4 reaches $\Delta_m^2\simeq1.0305$ at $b=45.6$. The cancellation relies in part on scales where a linear calculation is particularly insecure.

There is also a real-space account. Each cosine initial recipe gives $T=\sum_{i=0}^m a_i(b)\cos(b i\chi/m)$ by linearity of the three [basis columns](../../collection/Forest/columns.txt). Squaring gives frequencies through $2\chi$ by the cosine product identity. In the isotropic local transform, $r\xi$ uses a sine kernel. Multiplication by $\cos(kd)$ averages that sine transform evaluated at $r+d$ and $r-d$. The largest displacement is $2\chi h d_{\rm ruler}=55.3213$ Mpc/h. [Calculation](../../collection/Forest/shifts.txt). This shifts entire signed response functions. It does **not** impose a hard minimum or maximum separation on the survey. In the exact closed kernel the radial phase uses $\sqrt{b^2+w}$, so the pure shift is approximate. The corresponding single cosine error is bounded by $2\chi w/(\sqrt{b^2+w}+b)$.

## What can a scalar readout establish?

For two fixed forecasts let $D=P(a-b)$. The unit vector along $D$ maximizes their difference among normalized readouts orthogonal to the nuisance directions. A guaranteed distinction under a common total error radius $\epsilon$ is possible exactly when $`\|D\|>2\epsilon`$. Equality permits the midpoint. The score difference obeys $`Q_b-Q_a=\|D\|^2+2D^\top P(y-a)`$. See [the formal statements](../../collection/Forest/Forest.lean). The actual Early residual norm is about 35, far beyond the deterministic guarantee. The smallest aligned perturbation needed to tie the main scores is 0.723 for Cos4 and 2.278 for Cos6. The independently adjusted amplitude fits do not inherit this fixed-pair theorem.

After seeing the scores we also compared **convex mixtures of specified predictions**, using [hull.py](../../collection/Forest/hull.py). The 24 vertices combine amplitude factors 0.8 and 1.2 with the baseline and eleven one-at-a-time changes. The wider set adds damping length 6 and ±25% power modifications around $40\le b\le51$ with smooth shoulders to 33 and 60, at damping lengths 2, 4 and 6, giving 38 vertices. These are stress choices, not a distribution of credible parameters. For a candidate closest pair, its distance is an upper bound. Projecting every vertex on the pair's unit direction and taking the gap of the projected intervals gives a lower bound, also valid for every convex mixture. [Both bounds](../../collection/Forest/hull.txt) agree within 0.0005 numerically. With the wider set the separations fall to 0.753 and 0.667, compared with 2.932 and 3.259 for the fixed models. The scalar readout marginally reverses for Cos4 under the 24-vertex choice.

**Consequence.** Fixed histories do give different predictions for this survey. A reliable preference needs more control over the physical response, especially where absorption wings, contaminants and nonlinearity matter. Recovering a unique underlying spectrum is harder still. [The next argument](Resolution.md) shows exactly why.
