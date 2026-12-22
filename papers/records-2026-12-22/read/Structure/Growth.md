[All studies](../../ORDER.md) · [Original source](../../collection/Structure/Growth.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When galaxies set the amplitude, what should quasars show?

[Chapter guide](README.md) · [Background solution](../Return-Field/Repair.md) · [Calculation](../../collection/Structure/growth.py) · [SDSS data](../../collection/Structure/sdss.txt) · [Numerical results](../../collection/Structure/growth.txt)

**Conditional test of a pressureless limit.** If the oscillating phase clusters like cold matter in general relativity, the distance fit fixes how the growth signal should change between epochs. Using three galaxy measurements to set the overall amplitude gives **0.3757 ± 0.0228** for the quasar signal at redshift 1.48. SDSS reports **0.4620 ± 0.0449**. The difference is 1.72 combined standard errors. Using the survey's distance information as well increases the difference to 2.25. These two checks reuse the same objects.

The prediction that needs no amplitude is the ratio of the signals at redshifts 1.48 and 0.38, **0.8080**. A constant signal fits these four growth summaries better. The data leave the pressureless reference viable and give no reason to prefer the proposed phase over ordinary cold matter.

## 1. What has to be assumed

Keep the parameters of [the closed solution](../Return-Field/Repair.md#2-a-self-consistent-closed-solution). Write $a$ for scale factor **relative to today**, $E=Hr_d/c$, and $w$ for squared inverse curvature radius today in ruler units. Here $w$ is a curvature scale. The spatial stress cancels curvature in the background expansion. In the dust reference,

$$
E(a)^2=A+C a^{-3},\quad \Omega(a)=\frac{C}{A a^3+C},\quad
(A,C,w)=(0.00080594,0.00034124,10^{-7}).
$$

$C$ represents the averaged energy of the phase. There is **no additional dust density**. Its effective fraction today is 0.297460. Chapter 28 fitted $A,C$ to distance summaries and chose $w$ for the example. They stay fixed here.

Consider linear modes with wavelengths short compared with both the Hubble length and curvature radius, long enough for pressure and nonlinear effects to be negligible. Assume a single growing perturbation, standard general-relativistic attraction sourced by the full $C$ term, negligible contributions from the spatial field perturbations, and ordinary continuity and free fall of the tracers. [The density proof](Bound.md) and [the free-fall calculation](Velocity.md) justify the large-scale limit for specified modes and preparations. The tracer population and observation model still require separate checks. A small error in the homogeneous density alone supplies no bound on its spatial perturbations.

With primes denoting $d/d\ln a$, let $D$ multiply the linear density contrast and normalize $D(1)=1$. Combining continuity, Euler and Poisson equations under those assumptions gives

$$
D''+(2-3\Omega/2)D'-3\Omega D/2=0.
$$

For this $E(a)$ the ordinary [matter plus vacuum growing solution](https://academic.oup.com/mnras/article/322/2/419/963632) is

$$
F(a)=\frac{5C}{2}E(a)\int_0^a\frac{dt}{t^3 E(t)^3},\qquad
D(a)=\frac{F(a)}{F(1)},\qquad
F'=-\frac32\Omega F+\frac{5C}{2a^2 E(a)^2}.
$$

The lower limit selects the growing mode of the ideal dust equation. It makes no claim about times before the interval controlled in Chapter 28. An independent integration from $a=10^{-3}$ with $(D,D')=(a,a)$ before normalization agrees in both normalized quantities to within $10^{-10}$ at the four bins. This checks numerical evaluation of the assumed equation.

In the standard survey convention $\sigma_8$ measures the rms linear density contrast smoothed in spheres of comoving radius $`8\,h^{-1}`$ Mpc, with $`h=H_0/(100\,\mathrm{km\,s^{-1}\,Mpc^{-1}})`$. For a common, scale-independent growth factor and fixed transfer shape, the redshift-space distortion (RSD) observable becomes

```math
f\sigma_8(z)=\frac{D'}{D}\,\sigma_{8,0}D=\sigma_{8,0}\,g(z),\quad
g(z)=D'(1/(1+z)).
```

The amplitude $\sigma_{8,0}$ is unknown. The two inputs $A,C$ enter $g$ only through their ratio. Standard flat matter plus vacuum cosmology at the same ratio has exactly the same $g$. That degeneracy is intrinsic to the assumed growth law.

## 2. Survey and fit

Use the four Gaussian growth summaries for BOSS DR12 galaxies, eBOSS DR16 luminous red galaxies and quasars from [Alam et al., SDSS final cosmology analysis, §III and Table III](https://arxiv.org/pdf/2007.08991#page=13). The [authors' pinned archive](https://github.com/evamariam/CosmoMC_SDSS2020/tree/a02bc900fb0c5ddd516e9aa6fe6554cd6675f6f5/data/DR16) supplies both the growth-only files and a second compression with distances. [The local extract](../../collection/Structure/sdss.txt) identifies every source filename. The archive values take precedence over the rounded table entries. The two DR12 bins have correlation 0.4721 in the growth-only release. The survey treats the remaining blocks as independent. We omit the non-Gaussian main galaxy and emission-line galaxy likelihoods. This is a subset of SDSS.

For data $u$ and covariance $V$, minimize $(u-sg)^T V^{-1}(u-sg)$ over one common amplitude $s$. Then

$$
\hat s=\frac{g^TV^{-1}u}{g^TV^{-1}g},\qquad
\mathrm{Var}(\hat s)=(g^TV^{-1}g)^{-1}.
$$

| Redshift | $g$ per unit amplitude | SDSS growth only | Fit to all four |
|---:|---:|---:|---:|
| 0.380 | 0.57774 | 0.5000 ± 0.0472 | 0.4868 |
| 0.510 | 0.57798 | 0.4550 ± 0.0394 | 0.4870 |
| 0.698 | 0.56635 | 0.4486 ± 0.0436 | 0.4772 |
| 1.480 | 0.46682 | 0.4620 ± 0.0449 | 0.3933 |

The fit yields $\hat s=0.84254\pm0.04349$ and $\chi^2=3.9969$ for three degrees of freedom (nominal upper tail 0.262). For two one-amplitude comparisons, a constant $f\sigma_8$ gives 1.1433 and $f\sigma_8\propto a$ gives 13.7649. These are shape checks with the same compression. A constant product still allows nonzero growth.

Removing the last point gives $\hat s_{\rm gal}=0.80472\pm0.04876$. The quasar prediction in the opening paragraph uses this value. Its quoted error propagates the galaxy amplitude only. Combining that in quadrature with the survey error gives 0.05034. This is a retrospective split of public data.

## 3. Why fixing distances tightens the test

The same survey also reports joint estimates of $D_M/r_d$, $D_H/r_d$ and $f\sigma_8$ per bin. For the chosen closed geometry,

```math
\frac{D_M}{r_d}=\frac{\sin(\sqrt w\,\chi)}{\sqrt w},\quad
\chi=\int_0^z\frac{dt}{E(1/(1+t))},\qquad
\frac{D_H}{r_d}=\frac1{E(1/(1+z))}.
```

Write $d$ for the eight measured distances, $b$ for the eight model distances, $u$ for the four joint growth estimates and $W$ for their full covariance. To condition growth on the fixed geometry, fit the corrected vector and covariance

$$
u_{\star} = u-W_{ud}W_{dd}^{-1}(d-b),\qquad
V_{\star} = W_{uu}-W_{ud}W_{dd}^{-1}W_{du}.
$$

| Diagnostic from the joint release | $\chi^2$ | Degrees of freedom | Nominal upper tail |
|---|---:|---:|---:|
| Growth with distances marginalized | 3.2416 | 3 | 0.356 |
| Distances alone | 4.9140 | 8 | 0.767 |
| Growth given fixed distances | 7.4816 | 3 | 0.058 |
| Direct joint fit | 12.3957 | 11 | 0.335 |

Only the two middle rows add to the last row, up to rounding. The code checks this identity directly. The joint fit gives $\hat s=0.86838\pm0.03657$. With only galaxy growth used to set the amplitude, the conditional quasar prediction is $0.37929\pm0.02064$ against $u_{\star}=0.46179\pm0.03036$. The survey's growth and distance errors are correlated. Conditioning reduces the quasar uncertainty enough to expose a **2.25 standard error** discrepancy. The corrected value uses quasar distances and is model dependent.

## 4. What this test can decide

The signal comes from velocities inferred through anisotropic clustering. Survey extraction assumes a fiducial transfer shape, a mapping from redshift and angle to distance, and models of bias and nonlinear velocities. The joint treatment propagates reported distance correlations. A changed tracer response, scale-dependent growth, different early transfer spectrum or failure to form the ruler would require forward modelling the original clustering data. The example supplies neither a primordial spectrum nor a mechanism for making the observed galaxies and quasars. No absolute ruler length or independent value of $h$ is inferred here.

All errors and tail areas condition on the fixed background, the growing mode and the survey likelihood approximations. We have not propagated the earlier distance fit or its possible correlations with SDSS. The growth-only and joint analyses overlap and must never be added together. A precise departure from the ratio 0.8080 under the stated assumptions would challenge this pressureless reference. Agreement alone cannot identify the underlying field. A stronger discriminator would be a scale dependence calculated from that field and tested against separately measured modes.

Run `python growth.py` in this directory with NumPy and SciPy. The calculation reads only [sdss.txt](../../collection/Structure/sdss.txt) and prints [growth.txt](../../collection/Structure/growth.txt).
