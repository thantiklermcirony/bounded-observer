[All studies](../../ORDER.md) · [Original source](../../collection/Population/Cost.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How much clock disagreement buys a density fluctuation?

[Chapter guide](README.md) · [Standing-wave preparation](../Structure/Forced.md) · [Growth benchmark](../Structure/Growth.md) · [Calculation](../../collection/Population/cost.py) · [Output](../../collection/Population/cost.txt)

A field of standing marker waves makes a definite second-order density signal. How large can it be? For an isotropic Gaussian population in the specified closed model, an initial **0.1 rms difference in log volume between the two clocks** can generate at most **$4.52\times10^{-10}$ rms phase contrast at the ruler epoch** and **$4.80\times10^{-7}$ today**, to quadratic order. The bounds allow every spectrum in the chosen band. They include the beats between different degrees.

There is also a statistical price. A sufficiently efficient conversion predicts positive skewness of the density signal even after removal of the spatial mean. This can distinguish a quadratic source from a linear Gaussian one.

## 1. Population and observable

Adopt [the same parameters](../Return-Field/Repair.md), $y=a_0/a$, $s=a_0^{-2}=10^{-7}$, $A=0.00080594$, $C=0.00034124$, $m=10^{11}$, $c_m=2$. The initial slice is $Y=10600$. Prepare the pure scalar marker perturbation of [Forced §1](../Structure/Forced.md), with zero initial marker rate, unperturbed phase and phase velocity, uniform expansion and no other first-order modes. Allow any mixture of degrees $n\ge2$ with $\ell_n=n(n+2)$ and $b_n=\sqrt{s\ell_n}\le15$. These $b_n$ are present wavenumbers in inverse ruler units.

Use the linear marker volume reading on that slice,

$$
 M=\delta\log j=\sum_n M_n,\qquad
 p_n=\mathbb E[M_n(x)^2],\qquad P=\sum_n p_n.
$$

Here $j$ is the marker volume density of [Clock](../Structure/Clock.md). The phase energy clock has zero first variation in the synchronous preparation. In the homogeneous solution each log reading changes at nearly $-3H$ per unit proper time. Thus $M$ is also the initial disagreement in their changes from a common homogeneous calibration. We never set a volume disturbance equal to a density disturbance.

Use independent zero-mean isotropic Gaussian harmonics. Equivalently in each degree take an orthonormal real basis for the **unit-mass** round spatial measure with independent coefficients of variance $p_n/d_n$, $d_n=(n+1)^2$. The dimension follows by subtracting the dimensions of homogeneous polynomials of degrees $n$ and $n-2$ in four variables. The sum of the squared basis functions is constant by rotations and integrates to $d_n$. This fixes the normalization even at large degree.

Write $D_f$ for the nonconstant part of the coefficient of order two in the calibrated phase contrast $C_2/e$ of Forced at endpoint $y_f$. Spatial mean removal is done separately for each realization. Write $\sigma_f=(\mathbb E D_f(x)^2)^{1/2}$, independent of position. All statements concern perturbation orders. Multiplying initial displacements by $\lambda$ multiplies $P$ and the predicted rms contrast by $\lambda^2$. Gaussian tails are not assumed to admit a common small-amplitude nonlinear development. Section 6 gives a bounded alternative.

## 2. Exact one-point law of the source

Set $N=\log(Y/y)$, $k_n=b_n y$ and write $R_n$ for the standing-wave transfer, $z_n=\dot R_n/k_n$. A dot denotes background proper time and a prime denotes $d/dN$. Then

$$
 R_n'=u_n z_n,\quad z_n'=-2z_n-u_n R_n,\quad
 u_n=k_n/H,\quad (R_n,z_n)(0)=(1,0).
$$

In [Split §3](../Structure/Split.md) the potential times its spatial profile is $-R_n M_n/(\ell_n-3)$. Let $\nabla$ denote the unit-sphere derivative. The first-order normal map velocity and shear in [Twice §2](../Structure/Twice.md), multiplied by $a$, become

```math
 V=-\sum_n\frac{z_n}{\sqrt{\ell_n}}\nabla M_n,\qquad
 T=\sum_n\frac{3z_n}{\sqrt{\ell_n}(\ell_n-3)}(\nabla^2 M_n)_{\rm TF}.
```

The scaled source $F=a^2 Q_2=2|V|^2+|T|^2$ contains all cross terms. Integration by parts and the round-sphere Bochner identity give mean squared gradient $\ell_n p_n$ and mean squared trace-free Hessian $2\ell_n(\ell_n-3)p_n/3$. By isotropy these are also point expectations. The vector and trace-free tensor have zero cross covariance by rotations. Each covariance is a scalar multiple of identity on its three- or five-dimensional space. Equivalently, the only isotropic bilinear on vectors is their metric contraction and the trace part disappears for trace-free symmetric matrices. Gaussianity makes these uncorrelated components independent.

Define $U=\sum_n p_n z_n^2$ and $W=\sum_n 3p_n z_n^2/(\ell_n-3)$. At a point and time,

```math
 F \ \overset{\rm law}{=}\ \frac{2U}{3}\chi_3^2+\frac{2W}{5}\chi_5^2 ,
 \qquad
 \mathbb E F=2(U+W),\qquad
 \mathrm{Var}\,F=8(U^2/3+W^2/5).                               \tag{1}
```

The two chi-squares are independent at that time. No independence across time is used. For the joint rms norm over realizations and the unit-mass sphere, spatial mean removal minimizes squared error over spatial constants. Hence

```math
             \|F-\bar F\|_2\le\sqrt{8/3}\,(U+W).                   \tag{2}
```

## 3. Propagating the full source

Each nonconstant output degree $l$ has $k_l^2=\ell_l/a^2$ and $k_{l,0}\le30$. Products of two degrees project only through their summed degree by the polarized identities of Twice. The synchronous equations of [Forced §2](../Structure/Forced.md) apply coefficient by coefficient with $S_l=-Q_{2,l}/k_l^2=-F_l/\ell_l$. This follows directly by inserting the full signed source $-Q_2$ into the expansion equation. The first-order phase and expansion still vanish and all nonconstant second-order initial phase, phase-speed and expansion coefficients vanish. This argument uses only $k_l^2>0$ for the change of variables, including the dipole. It does not use a scalar metric inversion at $l=1$.

In the cold reference let $G_f(N)$ be the first component at $N_f$ from a unit impulse in the second component at $N$. Their sum thereafter is one, so the first component evolves from zero as $p'=\rho-(1+\rho)p$ with $0<\rho=3Cy^3/[2(A+Cy^3)]\le3/2$. Thus $0\le G_f\le0.6$. The contrast includes a second minus sign and the multiplier $k_l^2/e_f$ at the endpoint. The factors of $\ell_l$ cancel. Write $g_f=1/(a_f^2 e_f)$. Then

```math
 D_f=Z-\bar Z+\mathcal E,\quad
 Z(x)=g_f\int_0^{N_f}G_f(N) F(N,x)\,dN,\quad
 \|\mathcal E\|_2\le0.00009\,g_f\int_0^{N_f}\|F-\bar F\|_2\,dN .   \tag{3}
```

**Why this estimate includes signed beats and the later endpoint.** The forcing error argument of [Forced §3](../Structure/Forced.md) uses the integral of the absolute drive when its sign varies. Its homogeneous bounds in [Bound §§1–3](../Structure/Bound.md) hold all the way to $y=1$. With $`E_*=4.4\times10^{-7}`$ and $`c=(4.6+500/3)E_*+5\times10^{-10}`$, the error per unit integrated absolute input is at most $`(c+7E_*)/(1-c)<0.00009`$. In particular this holds for impulses by approximating them with integrable pulses. The error propagator at each input time is diagonal in harmonics with this uniform bound. Parseval followed by the integral triangle inequality gives (3). No positivity of an individual harmonic coefficient is required.

For $`J_n=\int_0^{N_f}z_n^2\,dN`$ the energy identity $(R_n^2+z_n^2)'=-4z_n^2$ yields $J_n\le1/4$. Also

$$
 J_n\le L_f b_n^2,\qquad L_{1060}=0.374,\qquad L_1=469 .
$$

For the first value use [Forced §5](../Structure/Forced.md). For the second, $u_n\le b_n/\sqrt{C(1-0.00003)y}$ from the energy envelope. The integrating factor of $z_n$ and $|R_n|\le1$ give $|z_n|\le b_n/[2.5\sqrt{C(1-0.00003)y}]$. Integrate its square. From (2) and (3) we obtain a spectrum-dependent bound and a uniform consequence,

```math
 \begin{aligned}
 \sigma_f&\le 0.60009\sqrt{8/3}\,g_f
          \sum_n p_n\frac{\ell_n}{\ell_n-3}
                   \min(1/4,L_f b_n^2),\\
 &\le 0.60009\sqrt{8/3}\,g_f
       \left(\tfrac14+3L_f s\,\tfrac85\right)P .
 \end{aligned}                                                     \tag{4}
```

For the last inequality split the weight into $1$ and $3/(\ell_n-3)$ and use $\ell_n/(\ell_n-3)\le8/5$ on the second part. At $1060$, $g_f\le 2s/[3Cy_f(1-0.00003)]$. Today $g_f=2s/(3C)$ exactly. Thus

$$
 \boxed{\sigma_{1060}\le 4.52\times10^{-8} P,\qquad
        \sigma_1\le 4.80\times10^{-5} P .}                         \tag{5}
$$

The small factor is the chosen spatial curvature scale divided by the phase energy scale, followed by a bounded transfer. The sign theorem for one doubled harmonic and this upper bound on the entire sky-independent spatial field are compatible.

## 4. A first-order price in clock gradients

The volume clock passes its timelike test when $|D\log j|<\theta$ in the rod frame. On the prepared initial slice the rods are at rest, the expansion is $3H_i$ to first order, and $D$ is the physical spatial derivative there. Define

$$
 B_i^2=\frac{\mathbb E|D M|^2}{(3H_i)^2}
      =\frac{Y^2}{9H_i^2}\sum_n b_n^2 p_n .
$$

Using only $J_n\le0.374 b_n^2$ in (4) and $H_i^2\le A+C Y^3(1+0.00003)$ gives

$$
                       \sigma_{1060}\le3.52\times10^{-6} B_i^2 .     \tag{6}
$$

For an isotropic Gaussian input the linear squared slope ratio has distribution $B_i^2\chi_3^2/3$. This tests the first-order extrapolation of the clock. The following are illustrative requirements, with no identification of the target with a measured microwave temperature fluctuation.

| Target spatial rms at $1060$ | Required initial rms $\sqrt P$ at least | Required initial slope rms $B_i$ at least |
|---:|---:|---:|
| $10^{-9}$ | 0.148 | 0.0168 |
| $10^{-8}$ | 0.470 | 0.0533 |
| $10^{-7}$ | 1.48 | 0.168 |
| $10^{-6}$ | 4.70 | 0.533 |
| $10^{-5}$ | 14.87 | 1.68 |

At the last illustrative target, the linear slope would exceed the light-cone threshold at a random point with probability above 78%. Already the enormous required volume amplitude invalidates a small-perturbation interpretation. These numbers diagnose that extrapolation. They do not predict the fraction of failing clocks in a large nonlinear solution.

## 5. A lower bound on skewness

At the ruler epoch write $\sigma=\sigma_{1060}$ and $\mu=\mathbb E Z$. The nonnegative local quadratic $Z$ in (3) has

```math
          \mu\le 5.53\times10^{-8}P,\qquad
          \|D_f-(Z-\mu)\|_2\le 3.71\times10^{-11}P=:\delta .       \tag{7}
```

The first bound follows from (1) and $G_f\le0.6$. For the second we must control the difference between the random spatial mean and the ensemble mean. Different harmonics are orthogonal under integrated gradient and trace-free Hessian contractions by the same integration by parts as in §2. Hence $\bar Z$ is a sum over degrees of independent multiples of $\chi^2_{d_n}/d_n$. The respective coefficients are at most $1.2g_f p_n J_n\ell_n/(\ell_n-3)$. Using

$$
 \frac{J_n}{n+1}\le\frac{\sqrt{L_f s}}2,\qquad
 \frac{3J_n}{(\ell_n-3)(n+1)}\le \tfrac85 L_f s
$$

gives $`\|\bar Z-\mu\|_2\le 1.2\sqrt2\,g_f(\sqrt{L_f s}/2+8 L_f s/5)P`$. The first inequality uses the geometric mean of the two bounds for $J_n$. Adding the transfer error in (3) gives (7). All these rms bounds also hold at any fixed point by isotropy.

Write the two centered random variables $D_f$ and $Z-\mu$ as centered quadratic forms in independent standard Gaussian coordinates, with matrices $B$ and $K$. Then $K$ is positive semidefinite and $`\mathrm{tr}\,K=\mu`$. For a symmetric matrix $B$ the variance is $`2\mathrm{tr}\, B^2`$ and the third central moment is $`8\mathrm{tr}\, B^3`$, by diagonalization and the moments of a squared standard Gaussian. Thus

```math
 8\mathrm{tr}\,K^3\ge
 8(\mathrm{tr}\,K^2)^2/\mu
 \ge 2(\sigma-\delta)^4/\mu \qquad(\sigma>\delta).
```

The first step is Cauchy–Schwarz on the nonnegative eigenvalues. The Frobenius norm of $B-K$ is at most $\delta/\sqrt2$. Expand the difference of the cubic traces using cyclicity and bound each product by Frobenius norms. With $x=\sigma/P$ and $h=3.71\times10^{-11}/x<1$ this yields

```math
 \frac{\mathbb E[D_f^3]}{\sigma^3}
 \ge
 \frac{2x(1-h)^4}{5.53\times10^{-8}}
 -2\sqrt2 h\,[1+(1+h)+(1+h)^2].                                  \tag{8}
```

This increases with $x$. At $x\ge10^{-8}$ the skewness exceeds **0.32**. At $x\ge 2\times10^{-8}$ it exceeds **0.70**. These conditional predictions concern the unsmoothed, spatial-mean-subtracted phase field at $1060$. They do not apply unchanged to a bandpass filter, projected radiation, biased galaxies or a mixture with independent density seeds.

## 6. Scope and a survey comparison

**Bounded amplitudes.** For the rms bounds only moments through fourth order are needed. For (8) moments through sixth suffice. Replace each independent standardized Gaussian coordinate by independent random signs times $\sqrt{3-\sqrt6}$ or $\sqrt{3+\sqrt6}$, choosing the smaller magnitude with probability $(1+2/\sqrt6)/2$. Its squared value $q$ has mean one and $q^2=6q-3$, giving fourth and sixth moments 3 and 15. This bounded ensemble therefore obeys the same rms and skewness estimates. The Gaussian tail probability in §4 requires the original law. A random common rotation can restore exact rotational invariance of the full distribution. At fixed finite band the unrotated surrogate has finite support, so sufficiently small common amplitudes work for the nearby solutions by taking the minimum over that support. There is no quantitative lower bound on the allowed amplitude.

**Observed scale of the problem.** Unit-mass positive spatial averaging cannot raise the ensemble rms by Jensen's inequality. This includes a fixed-radius spherical top-hat. For comparison, the [previous fit](../Structure/Growth.md) to four [SDSS growth summaries](https://arxiv.org/abs/2007.08991) gives $\sigma_{8,0}=0.842544\pm0.043494$ under a pressureless, scale-independent growing mode and the assumed survey response. Matching that reference rms with the quadratic phase signal alone would require $\sqrt P>132$ by (5), or above 125 even two quoted errors below the fit. Even a target of 0.01 would require $\sqrt P>14$.

This rules out using the **small standing-wave quadratic term alone** to supply that conditional density normalization in this band. SDSS measures anisotropic tracer clustering. The fit assumes a conversion from velocities to density, and the marker wave itself changes velocities and lensing at first order. A direct observational exclusion would require modelling those effects and the tracer and selection functions. Other starting times, input velocities, independent phase perturbations, different curvature scales, shorter modes and nonlinear dynamics lie outside the result.

## 7. A separate test using the actual nine survey bins

The [survey calculation](Survey.md) on [BOSS DR12](https://arxiv.org/abs/1607.03145) gives a middle-minus-flanks excess $B=0.0021108$ at effective redshift 0.61. A proposed translation to galaxy positions can be tested without assuming a particular spatial spectrum.

For this test only, model the reconstructed monopole as the correlation of a finite-variance isotropic tracer field on the spatial sphere, evaluated at the nine bin centres $82.5,87.5,\ldots,122.5$. Assume one common conversion $`\chi=c\,r`$ from fiducial separation to angular distance on that sphere, with $`0<c\,122.5\le 0.001`$. Define $R$ as the tracer rms divided by the quadratic phase rms at $y=1.61$. This is an effective rms amplification, equal to absolute bias for a simple proportional map. The tracer fluctuations responsible for the entire feature are assumed to come from this channel.

**Window bound.** For any such isotropic field with rms $\sigma_g$, the correlation is a sum of
$\sin((l+1)\chi)/[(l+1)\sin\chi]$ with nonnegative weights summing to $\sigma_g^2$. Indeed each degree's point covariance is a radial harmonic, normalized to one at zero separation after division by its variance. The displayed function solves that radial equation. For the stated angles the factor $\chi/\sin\chi$ differs from one by less than $2\times10^{-7}$.

Consider the remaining sinc function, $`\mathrm{sinc}\, t=\sin(t)/t`$. Group the nine centres into three triples with middle positions $r=97.5,102.5,107.5$ and offsets $\pm15$. For $d=15/r\le2/13$ and $`t=(l+1)c\,r`$, the window response is the mean over those triples of

```math
 f(t)=\mathrm{sinc}\, t-\tfrac12\left[\mathrm{sinc}((1-d)t)
                                      +\mathrm{sinc}((1+d)t)\right].
```

For $t\le1$, $|f(t)|\le d^2/6$ by integrating the second derivative of $`\int_0^1\cos(ut)\,du`$. For $t\ge1$ expand the offset sines. The sum of squares of the coefficients of $\sin t,\cos t$ bounds the squared response,

$$
 |f(t)|^2\le
 \frac{d^4+(1-d^2)(1-\cos(dt))^2}{t^2(1-d^2)^2}
 \le \frac{d^4}{(1-d^2)^2}+\frac{0.8^2d^2}{1-d^2}<0.127^2 .
$$

Here $1-\cos u\le0.8u$ for $u\ge0$. Beyond 2.5 use $1-\cos u\le2$. Below 2.5 the alternating series gives $(1-\cos u)/u\le u/2-19u^3/576$ with maximum $\sqrt{96/19}/3$. Restoring the sphere factor costs less than $4\times10^{-7}$ per unit variance since the window's absolute weights sum to two. Thus $|B|\le0.128\sigma_g^2$.

At $y=1.61$, (4) gives $\sigma_f\le (4.80\times10^{-5}/1.61)P$ using $J_n\le469 b_n^2$. Matching the central excess in the idealized translation therefore requires

$$
       R P\ge\frac{1.61}{4.80\times10^{-5}}\sqrt{\frac{0.0021108}{0.128}}
               >4300 .
$$

Even the [survey calculation's simultaneous lower diagnostic](../../collection/Population/survey.txt) of $0.00089138$ gives $RP>2790$. At $\sqrt P=0.1$ the central value would require an rms gain exceeding 430,000. This is a conditional cost of the translation. Bin averaging, redshift distortions, reconstruction, stochastic or discrete tracers and the direct velocity channel can invalidate its premises. These galaxy data overlap the growth data in §6, so the comparisons give no combined significance.

Run `python cost.py` for the constant bounds and diagnostic numbers. The script uses only the standard library. The evolution and probability arguments above are analytic.
