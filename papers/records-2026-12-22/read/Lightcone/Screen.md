[All studies](../../ORDER.md) · [Original source](../../collection/Lightcone/Screen.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can gravitational redshifts alone paint the microwave sky?

[Chapter guide](README.md) · [The marker wave](../Structure/Split.md) · [Initial population](../Population/Cost.md) · [Calculation](../../collection/Lightcone/screen.py) · [Planck rows](../../collection/Lightcone/screen_planck.txt) · [Output](../../collection/Lightcone/screen.txt)

**The standing waves have a serious shortfall in this test.** Imagine a perfectly uniform hot screen. Let photons pass through the same changing geometry that makes the two clocks disagree. A pattern appears even though every point on the screen emitted the same temperature. The broadest patterns are much easier to make than the finer ones.

For an initial rms log-volume disagreement of 0.1, the largest **mean** temperature power we find at sky multipole 10 is below **2.75** square microkelvin. The corresponding Planck estimate is **803.66**. The calculation allows arbitrary mixtures of spatial degrees, checks 2 through 4000 numerically and bounds the remaining tail analytically. The quoted envelope includes the uncertainty from replacing the oscillatory background with the smooth expansion of Chapter 28. It is a numerical estimate with analytical error controls, without interval certification of the integrations.

The test concerns one first-order mechanism and an idealized emission surface. The sky estimate is one realization. A real plasma can have intrinsic temperature fluctuations, motions, changes in the emission time, finite thickness and scattering. Other gravitational perturbations can add or interfere. A full model must calculate these effects to confront the actual sky.

## 1. What is held fixed

Use [the closed solution](../Return-Field/Repair.md) with $A=0.00080594$, $C=0.00034124$, $w=a_0^{-2}=10^{-7}$ and $m=10^{11}$ in the ruler units of Chapter 28. Let $y=a_0/a$. Use the [standing marker preparation](../Structure/Forced.md) at $y_i=10600$, with zero initial marker rate, coupling $\chi=1$ and no other first-order disturbance. For the light propagation choose an instantaneous screen at **$y_s=1060$**, on a slice of fixed synchronous proper time. This is a chosen comparison epoch. No recombination calculation has selected it.

Both emitters and receiver follow geodesics normal to the synchronous slices. The radiation is a test field emitted isotropically with one common blackbody temperature. It propagates freely thereafter. Let conformal time increase toward the receiver, $d\eta=dt/a$, and use $x=\eta_o-\eta$ for unit-sphere radial distance. The smooth model gives $x_s=0.02991295$ radians. The monopole and dipole are removed.

## 2. From the metric to a temperature map

For a unit three-sphere harmonic $Y$ of degree $n\ge2$, write $\ell=n(n+2)$. The spatial metric in conformal units is $\gamma_{ij}+h_{ij}$. From [Split §3](../Structure/Split.md),

```math
 h_{ij}=-\frac{6r}{\ell}(D_iD_j Y)_{\rm TF},\qquad
 r''+2\mathcal H r'+\ell r=0,\qquad \mathcal H=a'/a .
```

Primes here denote conformal time. For the photon energy $E$ measured by a comoving geodesic, the temporal geodesic equation in the conformal metric gives $d\log(aE)/d\eta=-h_{ij}'e^ie^j/2$ to first order, where $e$ is the background unit ray tangent. This follows from the temporal Christoffel symbol $h_{ij}'/2$. Along the unperturbed great circle $e^i e^j D_iD_jY=\partial_x^2Y$. Since the source temperature is uniform, the fractional observed temperature perturbation is the fractional energy perturbation, or minus the perturbation to log redshift,

```math
 \Theta(\hat u)=\frac{3}{\ell}\int_0^{x_s}
 r'(\eta_o-x)\left(\partial_x^2+\frac{\ell}{3}\right)Y(x,\hat u)\,dx .
```

Endpoint observer motion relative to these geodesics would add a dipole at first order. Light deflection cannot remap a constant emission temperature into a first-order fluctuation.

Use real sky harmonics $S_{jm}$ normalized to unit **mean square** on the two-sphere. The corresponding three-sphere harmonics of unit mean square about the observer are $F_{nj}(x) S_{jm}(\hat u)$ with

```math
 F_{nj}(x)=2^j j!\sqrt{\frac{(n-j)!(n+1)}{(n+j+1)!}}\,
 \sin^j x\, C_{n-j}^{j+1}(\cos x).
```

Here $C_k^\lambda$ denotes a Gegenbauer polynomial. Substitution in the radial Laplacian gives eigenvalue $-\ell$ and Gegenbauer orthogonality gives $`(2/\pi)\int_0^\pi F_{nj}^2\sin^2 x\,dx=1`$. Only $2\le j\le n$ enter the retained sky. A spatial degree $n$ and an observed sky multipole $j$ are different indices.

Let $R_n$ solve the wave equation with $R_n(\eta_i)=1$, $R_n'(\eta_i)=0$. Define

```math
 K_{nj}=(\partial_x^2+\ell/3)F_{nj},\qquad
 T_{jn}=\frac3\ell\int_{\eta_s}^{\eta_o} K_{nj}(\eta_o-\eta)\,dR_n(\eta).
```

A static metric perturbation contributes zero. At $n=j=2$ the kernel is $\sqrt{8/5}(2-4\sin^2 x/3)$, an explicit normalization check.

## 3. Populations and a test that eliminates the unknown spectrum

As in [Cost](../Population/Cost.md), take the initial marker log-volume perturbation $M_n=-(\ell-3)r_iY$ for one mode and extend by linearity. Let $p_n$ be the point variance of the entire degree and $P=\sum p_n$. Statistical homogeneity and isotropy on the three-sphere give equal uncorrelated coefficient variances $p_n/(n+1)^2$ over its $(n+1)^2$ harmonics. Different degrees are uncorrelated. Gaussianity is unnecessary for the mean powers.

Use $T_0=2.72548\times10^6$ microkelvin from [Fixsen (2009)](https://arxiv.org/abs/0911.1955) solely to set temperature units. In the usual sky convention $\mathcal D_j=j(j+1)C_j/(2\pi)$, with $C_j$ the temperature spectrum, the mean signal is

$$
 \boxed{\mathcal D_j=\sum_{n\ge j}p_n q_{jn}^2,\qquad
 q_{jn}=-\frac{T_0\sqrt{2j(j+1)}}{(n+1)(\ell-3)}T_{jn}.}
$$

The factor $2j(j+1)$ accounts for the $4\pi$ change from mean-square to integral normalization of sky harmonics. Nonnegative variances imply $\mathcal D_j\le P\sup_n q_{jn}^2$. The same population cannot generally attain every row's optimum.

| Sky $j$ | [Planck PR3](https://irsa.ipac.caltech.edu/data/Planck/release_3/ancillary-data/cosmoparams/COM_PowerSpect_CMB-TT-full_R3.01.txt) central value | Most efficient spatial $n$ in smooth model | Estimated upper response per unit $P$ including background allowance | Required $\sqrt P$ to reach central value as a mean, approximately |
|---:|---:|---:|---:|---:|
| 2 | 225.90 | 2 | 189818 | 0.0345 |
| 3 | 936.92 | 88 | 15058 | 0.249 |
| 4 | 692.24 | 135 | 5355 | 0.360 |
| 5 | 1501.71 | 177 | 2526 | 0.771 |
| 6 | 557.61 | 217 | 1391 | 0.633 |
| 7 | 1152.64 | 256 | 847 | 1.167 |
| 8 | 615.85 | 294 | 554 | 1.055 |
| 9 | 697.82 | 331 | 382 | 1.352 |
| 10 | 803.66 | 368 | 275 | 1.711 |

Powers are in square microkelvin. The response column rounds up. The last column uses unrounded numbers. At $j=10$ replacing the central value with the central value minus the tabulated lower error still gives about 1.44. A formal requirement that the initial log-volume perturbation have order-one rms pushes the explanation outside a controlled small-disturbance interpretation. Extrapolating the linear result to that size does not establish an actual nonlinear prediction.

There is a separate shape test. On $2\le n\le30$ the ratio $\mathcal D_3/\mathcal D_2$ in the smooth approximation is at most 0.04122, since it is a weighted mean of the individual ratios. The central estimates have ratio 4.15. Higher spatial degrees can change this substantially.

For example, **if** the first two central estimates are imposed as ensemble means, the smallest initial rms in the smooth model is numerically 0.39847, attained by degrees 147 and 148 with $p_n=0.10776,0.05101$. For a check, choose $\lambda_2,\lambda_3$ making $\lambda_2 q_{2n}^2+\lambda_3 q_{3n}^2=1$ on these degrees. The code checks that this expression is at most one on every other computed degree within rounding and on the analytical tail. Hence $P\ge\lambda_2\mathcal D_2+\lambda_3\mathcal D_3$, with equality for the pair. That particular optimum gives only about 0.006 at $j=10$. Allowing for the expansion error below reduces the two-row lower estimate to 0.397. Using the upper tabulated input at $j=2$ and lower at $j=3$ instead gives about 0.182. These changes demonstrate sensitivity to target choice.

The [first nine entries of the released spectrum](../../collection/Lightcone/screen_planck.txt) are reference values. They are neither nine exact ensemble means nor independent Gaussian measurements. Even a noiseless full sky has only $2j+1$ modes per multipole. Foregrounds, masking and inference matter as well. See the [Planck low-multipole likelihood analysis](https://arxiv.org/abs/1907.12875). We have not computed a Planck likelihood, assigned a rejection significance or set a data-derived limit on an additional marker component.

## 4. Why untested shorter wavelengths cannot supply unlimited power

For a unit-variance isotropic degree, the expected squared norm of the trace-free spatial Hessian is $2\ell(\ell-3)/3$ by the integrated Bochner identity. Its squared contraction with a unit ray averages $2/15$ times that norm by isotropy in three dimensions. In the harmonic basis the separate sky multipoles contribute nonnegative terms. Consequently

$$
 \sum_{j=0}^n \frac{2j+1}{(n+1)^2}K_{nj}(x)^2
 =\frac{4\ell(\ell-3)}{45}.
$$

Put $U=R_n'/\sqrt{\ell}$. The wave equation gives $(R_n^2+U^2)'=-4\mathcal H U^2$. Cauchy–Schwarz gives $\int |dR_n|\le\sqrt{\ell\int d\eta/\mathcal H}/2$ on the screen interval. By [the Chapter 28 expansion bounds](../Return-Field/Repair.md),

```math
 \int\frac{d\eta}{\mathcal H}
 =w\int_1^{y_s}\frac{y\,dy}{H(y)^2}
 \le \frac{w}{C(1-3\cdot10^{-5})}
 \int_0^1\frac{du}{1+(A/C)u^3}
 < \frac{0.8w}{C(1-3\cdot10^{-5})}.
```

The last inequality uses eight left rectangles. Define $B_j=6T_0\sqrt{2j(j+1)/(45(2j+1))}$. Combining the two estimates gives

$$
 q_{jn}^2\le\frac{B_j^2}{4(\ell-3)}
 \frac{0.8w}{C(1-3\cdot10^{-5})}.
$$

This decreases with $n$. At $n\ge4001$ the bound for $j=10$ is below 228, already smaller than the computed maximum. [The output](../../collection/Lightcone/screen.txt) lists the corresponding comparison for every row.

## 5. Numerical calculation and control of the background change

In the variable $t=y^{-1/2}$ let $f=d\eta/dt$. For the smooth approximation $H_c^2=A+Cy^3$ one has $f_c=2\sqrt{w}/\sqrt{C+A t^6}$. The two evolution equations become

$$
 R_{n,t}=\sqrt\ell fU,\qquad U_t=-4U/t-\sqrt\ell f R_n .
$$

The exact background satisfies $|f/f_c-1|\le\beta=1.6\cdot10^{-5}$. Both evolutions contract the two-component norm. Subtracting them and integrating the forcing bounds the norm difference at $t$ by $`\beta\sqrt\ell\int_{t_i}^t f_c\,dt`$. The ray distance error at the same time is bounded by $`\beta\int_t^1 f_c\,dt`$.

To control kernel changes use the [Bernstein inequality](https://arxiv.org/abs/1903.10801) for trigonometric polynomials. $K_{nj}$ has degree at most $n$, so its derivative is bounded by $n$ times the uniform kernel bound from §4. In the transfer integral, first change $f$, then $U$, then the kernel position. Since $n\le\sqrt\ell$, the two time intervals just given add to at most $2\sqrt{w/C}<0.035$. The resulting allowance is

```math
 |q_{jn}-q_{jn,c}|\le
 \frac{B_j}{\sqrt{\ell-3}}\,0.035\beta(1+0.035\sqrt\ell).
```

For each finite degree the upper response uses the absolute smooth coefficient plus this allowance before squaring. For the two-row comparison a negative weight instead uses the smallest permitted squared coefficient. Divide the dual weights by the maximum resulting weighted sum if it exceeds one.

Run `python screen.py` here with NumPy and SciPy. The calculation uses only [the local Planck extract](../../collection/Lightcone/screen_planck.txt), tests a Gegenbauer recurrence against independent polynomial evaluations, checks the degree-two kernel and the Hessian bound, and repeats the integration with a different derivative formula, tighter time evolution tolerance and 230 instead of 168 quadrature nodes. The two dimensionless transfer calculations agree to within $2\cdot10^{-8}$. These are numerical cross-checks. The tail and expansion inequalities are analytical.
