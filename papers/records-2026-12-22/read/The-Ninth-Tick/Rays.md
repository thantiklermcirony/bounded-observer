[All studies](../../ORDER.md) · [Original source](../../collection/The-Ninth-Tick/Rays.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A clock calibrated by orbits misses half the solar bending

**Bounded Observer · 20 December 2026 · Conditional exclusion using published measurements**

Give every process the same local waiting time. Suppose a spin clock, a slow particle and a light pulse all inherit that delay, while spatial distances on static slices remain unchanged. Can this explain solar gravity?

**The simplest smooth version fails.** With the usual weak, inverse-distance solar field calibrated from slow motion, it predicts about $0.876$ arcseconds of bending at a nominal solar radius. The coefficient measured by radio experiments corresponds to about $1.75$ arcseconds. Doubling the delay would also double the leading effect on orbits and clocks.

This conclusion applies to a specified continuum law and calibration. A carrier with integer waiting times by itself supplies neither. Sections 4–5 give a separate clock and bending test that does not assume the inverse-distance profile, and distinguish its proposed measurements from the published results.

[Reproduce the numbers and synthetic checks](../../collection/The-Ninth-Tick/rays.py)

## 1. Which quantities are doing the work?

Take a time coordinate normalised to an asymptotic clock and a static, isotropic continuum chart. Restore $c$ to display units. Write

$$
ds^2=-A(\mathbf x)^2c^2dt^2+B(\mathbf x)^2d\mathbf x^2,\qquad
E=A\sqrt{m^2c^4+\frac{c^2|\mathbf p|^2}{B^2}} .
$$

The hypothesis being tested sets **$A=1/T$ and $B=1$**, with $T$ positive and normalised to one far away. It identifies $E$ with the Hamiltonian for evolution in $t$, uses the same canonical momentum labels throughout, and assigns a constant local rest mass $m$. It assumes a common metric, no time–space cross term in the static frame, a smooth geometric-optics limit for light and a common clock response for material standards. The spatial quadratic form enters explicitly. These assumptions go beyond a local change in the number of ticks.

Three different readings result.

* A stationary clock measures $`d\tau=A\,dt`$. After correcting for relative motion, the redshift from an emitter to a receiver obeys $1+z=A_{\rm rec}/A_{\rm em}=T_{\rm em}/T_{\rm rec}$.
* At low momentum the Hamiltonian is $mc^2 A + A|\mathbf p|^2/(2mB^2)$ to quadratic order in momentum. Take $A=1-U+O(U^2)$ and $B=1+O(U)$, including the corresponding derivative expansion. The leading slow acceleration is $c^2\nabla U$. In a solar monopole fit put $U=\mu/r$, obtaining $`\ddot{\mathbf x}=-c^2\mu\,\mathbf x/r^3`$. A circular orbit of radius $r$ and angular rate $\Omega$ would fix $\mu=r^3\Omega^2/c^2$ at this order.
* A null ray has coordinate travel time $`\int n\,d\ell/c`$, where $n=B/A$ and $d\ell=|d\mathbf x|$. Thus clocks and slow motion first determine $A$, whereas optical propagation measures a ratio.

The potential shape, its applicability across the relevant radii and suppression of higher orders are additional physical assumptions. In this comparison $\mu$ is the **dynamically inferred length**, often written $GM/c^2$. There is no source equation for $T$ here.

## 2. A prediction with no remaining mass normalisation

Use the first-order isotropic parametrised post-Newtonian (PPN) convention

$$
A=1-\frac{\mu}{r}+O((\mu/r)^2),\qquad
B=1+\gamma\frac{\mu}{r}+O((\mu/r)^2).
$$

Then $g_{ij}=(1+2\gamma\mu/r)\delta_{ij}$ at this order and

$$
n=1+(1+\gamma)\frac{\mu}{r}+\cdots .
$$

Waiting alone predicts $\gamma=0$. To first order one can evaluate the delay on the straight reference path because its unperturbed length is stationary at fixed endpoints. For a path of impact parameter $b$ with endpoints at distances $r_i>b$ from the centre on opposite sides of closest approach,

$$
\Delta t_{\rm one}=(1+\gamma)\frac{\mu}{c}
\left[\mathrm{arcosh}(r_1/b)+\mathrm{arcosh}(r_2/b)\right].
$$

For distant endpoints the bracket approaches $\ln(4r_1r_2/b^2)$. The leading two-way Doppler signature has magnitude $4(1+\gamma)(\mu/c)|\dot b|/b$ when endpoint radii vary negligibly and the legs have nearly identical geometry. Full navigation fits require actual moving endpoints. For a ray from and to asymptotically distant points the bend is the integrated transverse gradient of the index,

```math
\widehat\alpha(b)=(1+\gamma)\mu\int_{-\infty}^{\infty}
\frac{b\,dz}{(b^2+z^2)^{3/2}}
=\frac{2(1+\gamma)\mu}{b}.
```

These are leading expressions. The clock-based contribution to bending has a historical precedent in [Einstein's 1911 calculation, §4](https://eotvos.dm.unipi.it/documents/EinsteinPapers/Einstein1911English.pdf#page=8).

For scales only, use [JPL's DE440 heliocentric mass parameter and $`c`$&#8203;](https://ssd.jpl.nasa.gov/astro_par.html) and the [IAU nominal solar radius](https://arxiv.org/abs/1510.07674) $R_\odot=6.957\times10^8$ m. They give $\mu=1476.625$ m, $\mu/c=4.92549$ microseconds and $\mu/R_\odot=2.12250\times10^{-6}$. DE440 is a fitted ephemeris with a dynamical model. The nominal radius is a conversion constant. The dimensionless comparison below does not require regarding either as a new independent measurement.

| Leading benchmark | Waiting alone | $\gamma=1$ |
|---|---:|---:|
| Bend at nominal $b=R_\odot$ | $0.875595''$ | $1.751190''$ |
| Two-way excess time at $6R_\odot$ minus that at $12R_\odot$ | 13.6622 microseconds | 27.3245 microseconds |

The second row uses synthetic fixed endpoint radii $215R_\odot$ and $1500R_\odot$. Neither row is a Cassini data point. The leading formulas illustrate a factor of two. They are insufficient for a parts-per-million reconstruction.

## 3. What was measured?

### A radio link and a separate bending experiment

[Bertotti, Iess and Tortora, Nature 425 (2003)](https://www.nature.com/articles/nature01997) measured frequency shifts on radio links to and from Cassini near solar conjunction. Their reported fit was $\gamma-1=(2.1\pm2.3)\times10^{-5}$. [Ashby and Bertotti, section 1](https://tf.nist.gov/general/pdf/2453.pdf) describe the one-standard-deviation uncertainty, the radio plasma correction, data selection and higher-order propagation model. [Fomalont et al.](https://arxiv.org/abs/0904.3992) used phase-referenced Very Long Baseline Array observations of four radio sources in a separate solar deflection experiment, reporting $\gamma=0.9998\pm0.0003$ at 68% confidence.

| Measurement | Fitted optical coefficient $1+\gamma$ | Predicted after slow-motion calibration |
|---|---:|---:|
| Cassini frequency shift | $2.000021\pm0.000023$ | 1 |
| VLBA deflection | $1.9998\pm0.0003$ | 1 |

The Cassini central value differs from the prediction by about 43,479 reported uncertainty widths. This is a scale comparison. It would be unjustified to extrapolate a local fit uncertainty that far to compute a tail probability. The two studies are not combined statistically. Both use propagation and dynamical modelling. No raw tracking records, ephemeris parameters, solar plasma or instrumental offsets were refitted here.

Within the common weak-field PPN family the missing coefficient is of order unity. The quoted fit errors are small compared with the discrepancy. This rejects the calibrated $B=1$ implementation in that family. An unmodelled extra field, large variation of the coefficient with radius, unusually large higher-order terms or a different coupling of matter to clocks and rods would require a different fit. None is deduced from the wait law.

### A check on the clock calibration

[González Hernández et al.](https://arxiv.org/abs/2009.10558) infer a solar redshift equivalent to $638\pm6$ m/s from weak iron lines in Moon-reflected sunlight using modelled convective shifts. Their strong-line sample gives $639\pm14$ m/s. The reference prediction at Earth is about $633.1$ m/s. This is a spectroscopic check with solar modelling and velocity corrections. It is not a pair of ideal clocks placed at known static radii.

Using the weak-line result as an illustrative amplitude calibration gives $638/633.1=1.0077\pm0.0095$ times the reference scale if its denominator is treated as fixed. Fitting the Cassini optical coefficient entirely with $T$ in the same inverse-distance profile would instead require about $2.000021$ times that reference amplitude, corresponding to about $1266$ m/s in the same leading comparison. The spectroscopic and navigation analyses are not a joint likelihood. This checks the size of the proposed rescaling against a different observable.

### Why a change of names cannot restore the coefficient

A rescaling of the putative source mass or coupling changes the inferred $\mu$ in slow motion at the same time. A constant time rescaling disappears after normalising the reference clock. A conformal change $(A,B)\mapsto(\Omega A,\Omega B)$ leaves $n$ invariant. In particular dividing both by $B$ gives a spatially flat optical representative with $T=n$. Its static clocks and constant-mass trajectories generally differ from the originals. In Hamiltonian language the same massive predictions would also require changing $m$ to $B m$ under this particular transformation. Maintaining them by introducing variable standards adds physical assumptions. Attributing the effect to a different radial coordinate alone also fails, as the next test uses areal radius and physical clock ratios.

## 4. An exact test without a prescribed radial falloff

A single orbit cannot calibrate an arbitrary function $T(R)$. A smooth change confined to a radial interval between measured clocks and orbits leaves those local lapse values and derivatives unchanged but can change the ray integral. Here is a way to ask the question without fitting one mass coefficient everywhere.

Assume a smooth spherical static exterior with an asymptotically normalised time and light rays from and to infinity. Use the **areal radius** $R$, defined by a symmetry sphere's area $4\pi R^2$, and write

$$
ds^2=-A(R)^2 c^2dt^2+H(R)^2dR^2+R^2d\Omega^2.
$$

$H$ measures radial proper distance per increment of areal radius on the slices orthogonal to the static observers. In the isotropic chart of §1, $R=rB$ and $`H=B/(B+r\,dB/dr)`$ wherever this coordinate change is increasing. The waiting-only hypothesis is exactly $H=1$ on these slices. A more general spacetime can have a different slicing with flat spatial geometry and a nonzero time–space cross term. Such a change also changes the Hamiltonian and is outside the proposed dispersion.

Put

$$
u(R)=\frac{R}{A(R)},\qquad w(R)=\frac{R A'(R)}{A(R)} .
$$

Assume $A,H>0$, $w<1$, and decay to the flat limit with absolutely convergent integrals below. These hypotheses give one turning point per ray on this exterior branch. At a turning point $R_b$, $u(R_b)=b$. When a circular timelike geodesic is available, its radial equation at fixed $R$ gives

$$
\Omega^2=\frac{c^2 A A'}{R},\qquad
\frac{V^2}{c^2}=\frac{R^2\Omega^2}{c^2 A^2}=w ,
$$

where $V$ is speed measured by the local static observer. Neither relation contains $H$. Alternatively $w$ follows by differentiating a static clock profile. Absolute normalisation of $A$ and the mapping to $R$ must be obtained independently.

For a null ray the conserved energy and angular momentum give

$$
\left|\frac{d\phi}{dR}\right|
=\frac{b A H}{R^2\sqrt{1-b^2 A^2/R^2}} .
$$

Indeed with an affine parameter, the constants are $E=A^2c^2\dot t$ and $L=R^2\dot\phi$ in the ray plane, and $b=c|L|/E$. Since $d\ln u=(1-w)d\ln R$, the total angle minus the straight value is

```math
\begin{aligned}
F(u)&=\frac{H(R(u))}{1-w(R(u))}-1,\\
\widehat\alpha(b)
&=2\int_b^\infty F(u)\frac{b\,du}{u\sqrt{u^2-b^2}}
=2\int_0^{\pi/2}F(b/\sin\theta)\,d\theta .
\end{aligned}
```

This already predicts bending from a complete clock or circular-speed profile under $H=1$. For the converse define

```math
\mathcal I(b_0)=\frac1\pi\int_{b_0}^\infty
\frac{\widehat\alpha(b)}{\sqrt{b^2-b_0^2}}\,db .
```

Substitute the ray integral and exchange integrations. The inner integral of $`b\,db/\sqrt{(u^2-b^2)(b^2-b_0^2)}`$ from $b_0$ to $u$ equals $\pi/2$ by setting $b^2=b_0^2+(u^2-b_0^2)\sin^2\theta$. Hence

```math
\boxed{
\mathcal I(b_0)=\int_{b_0}^\infty F(u)\,d\ln u
=\ln T(R_0)+\int_{R_0}^\infty(H-1)\,d\ln R,\quad
T=1/A,\quad u(R_0)=b_0.
}
```

The last equality uses $`F\,d\ln u=H\,d\ln R-d\ln u`$. This is an Abel inversion. Its optical form has long been used in [radio occultation analysis by Fjeldbo, Kliore and Eshleman](https://adsabs.harvard.edu/pdf/1971AJ.....76..123F#page=18). In the isotropic chart the last integral is $\ln B(r_0)$, so the full optical reconstruction alone gives exactly $\ln(B/A)$.

With independent clocks the residual $\mathcal I-\ln T$ measures integrated spatial stretch. If it vanishes at every radius, differentiation forces $H=1$. More generally $H=(1-w)(1-d\mathcal I/d\ln u)$. Differentiation amplifies errors, making an integrated comparison preferable. The map from $R$ to $u$ cannot be calibrated by first imposing $H=1$ on the bending measurements and then used as an independent check.

## 5. A finite interval can suffice

Suppose rays are available only for $b_0\le b\le b_1$, and define $I_{01}$ by truncating $\mathcal I(b_0)$ at $b_1$. In a waiting-only exterior with attractive lapse $0\le w<1$ from $R_0$ outwards, $F\ge0$. Then

```math
\boxed{0\le I_{01}-\ln\frac{T(R_0)}{T(R_1)}
\le \frac{\sqrt{1-(b_0/b_1)^2}}{\pi}\,\widehat\alpha(b_1).}
```

For the proof split the exchanged integral at $u=b_1$. The part below this limit equals the displayed clock term. In the remaining integral the weight multiplying $`F(u)\,d\ln u`$ is

$$
\frac2\pi\arctan\sqrt{\frac{b_1^2-b_0^2}{u^2-b_1^2}}.
$$

It is positive and bounded above by replacing the arctangent with its argument. The upper integral then reduces to the stated multiple of the last bend. This tail bound needs an attractive exterior even past the last measured ray. A sign-changing profile would require another estimate.

**Proposed measurement, not an existing data result.** Suppose an independent analysis established a simultaneous envelope $(1-\epsilon)4\mu/b\le\widehat\alpha(b)\le(1+\epsilon)4\mu/b$ for the whole band. Here $\mu$ merely specifies the target signal size. With $x=b_0/b_1$ the minimum required clock difference in speed units is

$$
c\ln\frac{T(R_0)}{T(R_1)}
\ \ge\
\frac{4c\mu}{\pi b_0}
\left[(1-\epsilon)\arccos x-(1+\epsilon)x\sqrt{1-x^2}\right].
$$

| Assumed band in nominal solar radii | Envelope | Lower bound in m/s |
|---|---:|---:|
| $1.6$ to $20$ | exact target curve | 714.46 |
| $1.6$ to $20$ | $`\pm5\%`$ | 674.70 |
| $6$ to $20$ | exact target curve | 132.32 |

For example, if the turning radii are independently bracketed between photosphere and Earth and the lapse is attractive throughout, the photosphere-to-Earth clock difference bounds the inner interval from above. A certified solar clock upper bound of 660 m/s and the second row's envelope could not both hold for any such pure waiting model. The 660 m/s value is a proposed threshold, not a confidence bound derived from the iron lines. It would require control of photospheric dynamics, terrestrial gravitational and velocity corrections and the conversion to a common static clock ratio.

The [Cassini geometry and data discussion](https://tf.boulder.nist.gov/general/pdf/2453.pdf#page=3) distinguishes a geometric minimum near $1.6R_\odot$ from a minimum near $6R_\odot$ for the useful passes. Neither the fitted Cassini parameter nor the VLBA result is a continuous pointwise envelope. A finite-sample implementation needs interpolation or integral error bounds, plasma and motion corrections, and a conversion from finite endpoints to the asymptotic bending convention that does not assume the proposed spatial response. The third row illustrates how losing small impact parameters weakens the test.

## 6. What an extension must supply

For the calibrated weak monopole, the radial proper-distance factor in §4 becomes $H=1+\gamma\mu/R+\cdots$. The data require **a spatial response of approximately the same leading strength as the clock response** within this static metric family. Its coefficient has to be predicted or independently fixed. Nothing in this calculation forces a second freely propagating field.

For example, take $A^2=1-2\mu/R$ and compare $H=1$ with $H=1/A$. Both laws predict exactly the same static clock ratios and circular angular frequencies. The second supplies the missing first-order bending through an algebraic rule for $H$ and gives the Schwarzschild exterior. Writing down that rule inserts the needed spatial relation. A microscopic derivation would have to reproduce it or supply a different law meeting the same measurements. Even $B=T$ in isotropic labels would give $\gamma=1$ at first order, leaving higher orders undetermined.

The actual waiting model uses positive integer tick counts $N$ per local cycle. If compared against a reference count $N_\infty$, the most direct continuum identification is $T=N/N_\infty$. An integer-valued function continuous on a connected region is constant. Interpreting a varying collection of counts as a smooth lapse requires a limit or a demonstrated averaging mechanism. For illustration, one increment has relative size $1/N_\infty$. Requiring that increment to be no larger than $\mu/R_\odot$ would take at least 471,142 reference ticks in this direct convention. This is a resolution example, not a measured hardware bound. Rounding a smooth target to this grid gives a worst-case forward-difference error at step $h$ of $1/(hN_\infty)$ in its gradient. Converging values alone need not justify a force or bending limit. The spatial scale, dispersion of both carrier types, control of derivatives and source of the profile remain open.

## 7. Checks and limits

[rays.py](../../collection/The-Ninth-Tick/rays.py) needs only the Python standard library. It transcribes the cited inputs, computes the leading benchmark scales, and evaluates the hypothetical finite-band tests. It also checks the Abel integral with nested numerical quadrature at $\mu/b_0=0.03$ for the two exact clock-matched examples in §6. For $H=1/A$ it uses the independent isotropic factor $B=4/(1+A)^2$, obtained by differentiating $r=R(1+A)^2/4$ and matching the asymptotic radius. The full numerical integrals agree with $\ln T$ and $\ln(BT)$ respectively within $10^{-9}$ absolute error in these checks, and both finite-band tail terms respect the analytic bound. These are floating-point tests of a written derivation. The comparison to the Sun uses published inferences. No raw observational data or synthetic ray calculations have been presented as new measurements.

