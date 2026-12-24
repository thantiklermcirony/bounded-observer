# How many decays could the infrared sky accommodate?

[Overview](../README.md) · [R93](../../R93/README.md) · [Two-photon kinematics](../../R93/Escape/README.md) · [Band bound in Lean](../Band/Band.lean) · [Log](../Band/Lean-log.txt) · [Calculation](check.py) · [Replay](results.txt)

**For one explicit choice of gaps, the sky leaves very little room for recent transparent decays.** Give the hypothetical emitters the entire measured far-infrared background, including light normally attributed to galaxies. Even doubling that budget, a population with arbitrary photon sharing could process at most **45 parts per million** of a reference cold matter mass through the specified transitions at redshifts from 0 to 0.5. The minimal interaction gives a much tighter comparison with two measured bands. It limits the real branch to **0.671 parts per million** and the complex branch to **11.1 parts per million** under the allowances below.

No emitters have been identified. These are conditional energy and spectral budgets. The example fixes an absolute gap and mass that R93 leaves free. Only parents that underwent a visible transition during this interval enter the bounds. They do not establish a detection, a confidence interval on a decay rate or a viable model of dark matter.

## 1. What fraction is being tested?

Use a homogeneous ensemble of parents at rest in the expanding frame, each falling to the same daughter mass and emitting exactly two freely propagating photons. Ignore Doppler shifts, scattering and other energy exchange in the transparent calculation. Write all masses as rest energies. Quote these energies as wavenumbers by dividing by Planck's constant times the speed of light. Thus 1 inverse centimetre means a frequency of 29.9792458 GHz. Take

$$
b=24\ {\rm cm}^{-1}\quad(2.97562\ {\rm meV}),\qquad
a/b=3/2\ \text{or}\ 9/2,\qquad m=a/3,\qquad 0\le z\le 1/2 .
$$

These choices put at least one photon of every pair inside a measured band. They are a test case chosen with that band in mind. The two branches are alternatives. Within a branch the two preparations A and B can be mixed in any mass proportion and can have different histories.

For each preparation $j$, let $F_j$ be the sum of parent rest masses at decay per unit comoving volume, divided by a present reference mass density. Normalize the present scale factor to one. For a single pass without replenishment this is a processed mass fraction. Repeated excitations count repeatedly and require a separate energy source. Use the central physical cold density $\omega_c=\Omega_c h^2=0.120$ in the [Planck 2018 baseline cosmology](https://arxiv.org/abs/1807.06209) as a **unit**. Then

```math
\rho_*=\frac{3(100\ {\rm km\,s^{-1}Mpc^{-1}})^2\omega_c}{8\pi G}
=2.25401\times10^{-27}\ {\rm kg\,m^{-3}},\qquad
I_*=\frac{c^3\rho_*}{4\pi}
=4.83290\times10^6\ {\rm nW\,m^{-2}\,sr^{-1}} .
```

This density does not come from fitting these emitters. The calculation uses $G=6.67430\times10^{-11}$ in SI and rounds the intensity divisor down to 4,832,000. Fraction ceilings scale as $0.120/\omega_c$ if the reference changes. The calculation uses no likelihood fit to the expansion history.

To see the normalization, a photon emitted at energy $E$ contributes $E/(1+z)$ today. Counts per comoving volume are conserved for transparent transport. For an isotropic sky the intensity is the present energy density times $c/(4\pi)$. A distribution over **completed events** already includes the history of the rate. A second time-dilation factor here would count it twice. If starting instead with a rate per unit comoving volume and proper time, integrate it against $|dt/dz|=1/[(1+z)H(z)]$ first.

## 2. A bound without knowing how the two photons share their energy

Let $d$ be the gap, $M=m+d$ the parent energy and $u=d(2m+d)/(2M)$ the single-photon endpoint at emission. For the two observed wavenumbers $x,y$, R93 gives

$$
0\le x,y\le u,\qquad x+y\ge s=\frac{u}{1+z_{\max}}.
$$

For an observed band $[L,H]$, suppose $u\le H$ and $s>2L$. Neither photon can exceed the upper edge. At most one can fall below the lower edge. The amount **inside** the band per decay is therefore at least $s-L$. This is sharp using only kinematics. At maximum redshift let the photons be parallel, with one just below $L$ and the other carrying the balance. The R93 contact spectrum suppresses that configuration, but the present argument uses no spectrum.

The [COBE/FIRAS measurement by Fixsen et al.](https://arxiv.org/pdf/astro-ph/9803021#page=2) reports **14 nW m⁻² sr⁻¹** integrated over 5–80 cm⁻¹, or 2000–125 μm. These limits work for all four preparations. Let $J$ be an assumed upper allowance for the entire extragalactic contribution in that band. Positivity requires

```math
\sum_j F_j\frac{s_j-L}{M_j} \ \le\ J/I_* .
```

| Branch and preparation | $M$ | $u$ | Minimum band energy / parent energy | Ceiling in ppm at $J=14$ | Ceiling in ppm at $J=28$ |
|---|---:|---:|---:|---:|---:|
| Real A | 48 | 22.5 | 5/24 | 13.91 | 27.82 |
| Real B | 36 | 16 | 17/108 | 18.41 | 36.82 |
| Complex A | 144 | 67.5 | 5/18 | 10.44 | 20.87 |
| Complex B | 60 | 19.2 | 13/100 | 22.29 | 44.58 |

Each row spends the same budget. For an unknown mixture use the smallest energy fraction, 0.13, rather than adding the rows. The factor of two is a stress test, with no assigned probability. A 1% processed fraction with full escape would give at least 6,280 nW m⁻² sr⁻¹ in this band. Keeping that fraction while allowing 28 would require less than 0.446% of the guaranteed band signal to reach and remain in the background estimate.

**Foreground check.** [NASA's three released FIRAS reconstructions](https://lambda.gsfc.nasa.gov/product/cobe/firas_cibmonopole_get.html) use the same sky and different foreground assumptions. Integrating piecewise linearly through the signed data, including interpolated edges, gives 15.615, 9.361 and 14.738 nW m⁻² sr⁻¹. Integrating the paper's rounded modified blackbody with amplitude $1.3\times10^{-5}$ gives 13.564. The spread is not a sampling distribution. We keep all three methods. Galactic emission, zodiacal emission and especially the microwave background below 20 cm⁻¹ are major subtractions. [Odegard et al., §3.4](https://arxiv.org/pdf/1904.11556#page=23) specifically caution that earlier low-frequency errors can omit microwave monopole uncertainty. This motivates the separate comparison below.

## 3. Folding the contact spectrum through real filters

For the R93 minimal scalar coupling to $F_{\mu\nu}F^{\mu\nu}$ use a rest-frame count density for **one** uniformly chosen photon,

```math
f_j(E)=\frac{K(E/u)}{uN},\quad
K(t)=\left[\frac{t(1-t)}{1-2ut/M}\right]^3,\quad
N=\int_0^1 K(t)\,dt .
```

Set $K=0$ outside $[0,1]$. With $r=1+z$ the observed count density is $r f_j(rq)$ at wavenumber $q$. The **energy** intensity contributed per unit $q$ per unit $F_j$ is $`I_*\,2qr f_j(rq)/M`$. The factor two counts both photons without requiring them to be detected together.

Use the recalibrated backgrounds in [Odegard et al., Table 9, column 1](https://arxiv.org/pdf/1904.11556#page=24) and their [band-average convention, Eq. 1](https://arxiv.org/pdf/1904.11556#page=2). In these units a band measurement is the response-weighted intensity divided by the response integrated against $d\log q$. We compare $`\nu_0 I^{\rm HFI}_{\nu_0}`$. No color correction from a galaxy spectrum is appropriate for this decay test.

| Band | Background and reported uncertainty in MJy sr⁻¹ | Allowance at central value plus three reported errors, converted to nW m⁻² sr⁻¹ |
|---|---:|---:|
| 217 GHz | 0.060 ± 0.023 | 0.27993 |
| 353 GHz | 0.149 ± 0.017 | 0.70600 |
| 857 GHz | 0.576 ± 0.034 | 5.81046 |

Multiply GHz by MJy sr⁻¹ and divide by 100 for the conversion. These are three assumed upper budgets $J_i$. We do not multiply likelihoods or attach a joint confidence level. FIRAS is used in the HFI calibration. The two comparisons share data. The estimates include modelled microwave, zodiacal, zero-level and Galactic uncertainties. Foreground mismodelling and spectral calibration matter. The approach allows the hypothetical contribution to spend the entire budget, with no subtraction for known galaxies.

For a filter $R_i(q)$ define $`D_i=\int R_i(q)\,dq/q`$. For a single redshift the dimensionless multiplier of $`I_* F_j`$ is

```math
B_{ij}(r)=\frac{2}{M N D_i}\int R_i(q)\,tK(t)\,dq,\qquad t=\frac{rq}{u}.
```

**The lower bound covers every redshift in the interval.** On $`0<t<1`$ write $k=2u/M<1$. The second derivative of $\log[tK(t)]$ is

$$
-\frac4{t^2}-\frac3{(1-t)^2}+\frac{3k^2}{(1-kt)^2}<0 .
$$

Thus on each measured segment $[a_i,b_i]$ the minimum over all $1\le r\le1.5$ is bounded below by the lesser value at $a_i/u$ and $1.5b_i/u$, including a possible zero outside the support. Multiply by the exact area of the nonnegative piecewise-linear response on that segment. Bound $D_i$ above by summing each segment area divided by its lower wavenumber. Bound $N$ above with 2,000 intervals using the known mode $d/(2u)$ clamped to each interval. The script uses the original binary values as exact rationals and rounds sums outward. This certifies the arithmetic for the interpolated response. Telescope calibration remains an empirical uncertainty. A separate numerical integration checks 51 redshifts.

| Band | Real A lower | Real B lower | Complex A lower | Complex B lower |
|---|---:|---:|---:|---:|
| 217 GHz | 0.0325368 | 0.1952635 | 0.0001438 | 0.1113703 |
| 353 GHz | 0.3213615 | 0.0087447 | — | — |
| 857 GHz | — | — | 0.1137696 | 0.0000190 |

A dash means unused. For each branch let $L$ be the two selected rows and two columns. Any history with complete escape must satisfy $`L F\le J/I_*`$. Choose positive weights $w$ with $L^\top w=(1,1)^\top$. Then $`F_A+F_B\le w^\top J/I_*`$. The replay checks the weights and the matching optimum of these **relaxed** inequalities by exact arithmetic. Real decays need not saturate the separate response minima together.

| Branch | A alone, ppm | B alone, ppm | Any mixture, ppm | Band weights in table order, omitting unused rows |
|---|---:|---:|---:|---|
| Real | 0.455 | 0.297 | 0.671 | 5.00462 and 2.60506 |
| Complex | 10.570 | 0.521 | 11.077 | 8.97756 and 8.77835 |

No individual event tags, redshift matches or equal branching probabilities enter this upper bound. Those are different requirements from the R93 mean-ratio experiment.

## 4. How much material can stay cold?

Let the initial parent mass be $X$ times the reference mass, let $p$ be the mass share that undergoes the specified decay in the interval, and let $e$ be a lower bound on the fraction of the transparent prediction retained in **each used observable**. Then $eXp$ is bounded by the corresponding mixture ceiling. A common grey escape probability is sufficient. A bolometric escape fraction alone does not imply retention in a specific band. For the real contact example with $X=e=1$ fewer than 0.671 parents per million by mass may undergo the decay. The remainder can stay unprocessed by this channel. Whether it is cold depends independently on how it was made and its velocity distribution.

Only with a single constant lifetime, a fully excited population at $z=0.5$, one decay channel and no replenishment can one insert $p=1-\exp(-\Delta t/\tau)$. At $X=e=1$ the illustrative contact budgets then require $\tau/\Delta t$ above about 1.49 million in the real branch or 90,000 in the complex branch. These should not be read as measured lifetimes. For general histories there is no such conversion. Converting mass to daughter rest mass releases the gap energy. Recoil can heat those daughters even if the untouched component stays cold. A separate calculation is needed for their clustering, free streaming and contribution to gravitational stress.

**Where the argument stops.**

* The absolute scale is indispensable. For the real B example shifted to $z=1$, collinear photons sharing the minimum sum equally can both arrive at 4 cm⁻¹, below the band. Doubling all complex A masses and gaps at $z=0$ allows two opposite 108 cm⁻¹ photons above the band. A much larger daughter mass also reduces the radiated fraction. These are explicit failures of an unrestricted band argument.
* Absorption, reprocessing, motion, stimulated emission, nonstandard propagation, a local population absent from the extragalactic monopole, or projection onto a removed foreground require new transfer and observation models. If $e$ can vanish, this test gives no upper bound on the total decay fraction.
* We do not measure the entire bolometric sky. Light outside the selected frequencies, energy deposited in matter, neutrinos and any other invisible products do not enter the adopted allowances. A model predicting those signals needs the corresponding backgrounds. Dominant material at these small masses would separately need a mechanism for sufficiently cold initial conditions. Nothing here derives that mechanism.

## 5. Reproduce the data comparison

Run `python -B check.py` with standard Python. No network access is needed. The [saved replay](results.txt) reports every lower coefficient, both mixture checks and the original foreground estimates.

* [FIRAS_CIB_spectrum.dat](FIRAS_CIB_spectrum.dat) is the [unchanged NASA LAMBDA file](https://lambda.gsfc.nasa.gov/data/cobe/firas/firas_cib/FIRAS_CIB_spectrum.dat). Its first column is inverse centimetres, the other three are MJy sr⁻¹. Use the fit coefficient in the [original paper](https://arxiv.org/abs/astro-ph/9803021).
* The [217](BANDPASS_F217.dat.gz), [353](BANDPASS_F353.dat.gz) and [857](BANDPASS_F857.dat.gz) files are losslessly compressed binary table payloads extracted from the [Planck PR2 instrument model](https://irsa.ipac.caltech.edu/data/Planck/release_2/ancillary-data/HFI_RIMO_R2.00.fits) in the [IRSA release archive](https://irsa.ipac.caltech.edu/data/Planck/release_2/ancillary-data/HFI_Products.html). Each contains exactly the rows of the corresponding BANDPASS_F extension, without FITS headers or padding. The fields are three big-endian single-precision floats for wavenumber, transmission and its uncertainty, then a logical flag. The response convention here uses unflagged positive-wavenumber nodes and linear interpolation with zero response beyond them. We omit the node at zero because the denominator uses inverse frequency. Transmission uncertainties are not propagated into the arithmetic certificate.
* The [script](check.py) pins the SHA-256 digests of all four inputs and the original FITS file. With the original local file, add `--rimo /path/to/HFI_RIMO_R2.00.fits` to check the exact extracted bytes. The published Odegard band values above are transcribed directly into the script as integer kJy sr⁻¹.
