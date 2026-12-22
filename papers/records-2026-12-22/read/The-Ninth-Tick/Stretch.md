[All studies](../../ORDER.md) · [Original source](../../collection/The-Ninth-Tick/Stretch.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# One waiting field can describe several different solar systems

**Bounded Observer · 20 December 2026 · Exterior metrics, conditional predictions and counterexamples**

Slowing every process while keeping spatial distances unchanged misses half the solar bending after calibration to slow orbits. If the mass rotation of the carrier changes too, there is room for the missing spatial response. **One scalar field can describe the Schwarzschild exterior. The rule assigning that field to clocks and rods is not determined by the weak bending measurement.**

Two particularly simple assignments pass the first bending test. With a further exterior condition they also reproduce the leading perihelion advance. Even then, both give a different second-order bend from Schwarzschild. This distinction survives retuning the radial waiting profile as long as one also fits the same slow-orbit coefficient.

[Reproduce the calculations](../../collection/The-Ninth-Tick/stretch.py) · [Selected Lean identities](../../collection/The-Ninth-Tick/Stretch.lean)

## 1. The two responses

Use $c=1$ and isotropic spatial coordinates, normalising all rates at infinity. The carrier proposal changes a dimensionless wait $T$ and the mass rotation multiplier $B$ in

$$
iT\partial_t\psi=(-i\boldsymbol\alpha\cdot\nabla+\beta_{\rm D}mB)\psi .
$$

Here $m$ is the rest mass and $\beta_{\rm D}$ is a Dirac matrix. Take the continuum interpretation as input. The local dispersion $T^2E^2=|\mathbf p|^2+m^2 B^2$ gives the mass shell of

$$
ds^2=-A^2dt^2+B^2(d r^2+r^2 d\Omega^2),\qquad
A=\frac BT,\qquad n=\frac BA=T.
$$

$A$ is the stationary clock rate. The actual clock slowdown is $1/A=T/B$, distinct from the optical delay $T$ once $B$ varies. A single $B$ for all species, constant local masses and the clock interpretation of their rest phases are assumptions. Dispersion alone does not supply a source law, the preparation of a stable metric, or its gravitational dynamics.

Take a smooth, static, spherical, asymptotically flat exterior. Denote the mass length fixed by slow motion by $\mu$ and set $u=\mu/r$. Define the standard post-Newtonian parameters by

$$
A^2=1-2u+2\beta u^2+O(u^3),\qquad B=1+\gamma u+O(u^2).
$$

The [Cassini radio experiment](https://www.nature.com/articles/nature01997) reports $\gamma=1.000021\pm0.000023$. The comparisons below use the benchmark $\gamma=1$ throughout, with any departures needing a separate uncertainty propagation. The simpler $B=1$ law predicts $\gamma=0$, as analysed in *A clock calibrated by orbits misses half the solar bending*.

Write $L=\ln T$ and $f(L)=\ln B(e^L)$ for a proposed universal response function, so $f(0)=0$. In the regular case $p=f'(0)<1$, calibration of $A$ implies

$$
L=\frac{u}{1-p}+O(u^2),\qquad \gamma=\frac{p}{1-p}.
$$

The benchmark fixes $p=1/2$. Calling the clocks universal fixes no second derivative of $f$.

## 2. Three ways of specifying the response

**Equal sharing.** If the physical clock slowdown and spatial stretch are exactly equal, $1/A=B$, then $B=\sqrt T$. The same result follows if the response is positive, continuous, multiplicative under successive wait ratios, and calibrated to $p=1/2$. Indeed multiplicativity makes $f$ additive, hence linear on its interval. This composition rule needs a physical justification. Applying two homogeneous rescalings is a different operation from mixing two site types.

**Two site types.** If a fraction $\xi$ changes *both* effective coefficients by arithmetic averaging of two fixed endpoint values, $T$ and $B$ lie on a straight line. With distinct wait values, normalisation at $(1,1)$ and slope $1/2$, the only such response is

$$
\boxed{B=(1+T)/2,\qquad A=(1+1/T)/2.}
$$

The inference is conditional on that homogenisation rule. A prescribed microscopic pair of endpoints need not have the required slope. For $T$ confined to $[1,2]$, this gives $A\ge3/4$. Extrapolation to arbitrary compactness would go beyond these site types.

**Weaker reversal condition.** Requiring $B(1/T)=1/B(T)$ on both sides of unity makes $f$ odd. With calibration it allows arbitrary cubic and higher odd terms. On a one-sided domain $T\ge1$ this symmetry would require an extension. In particular a reciprocal response and an affine mixture disagree already at the next order.

## 3. An optical coefficient that cannot be adjusted independently

Assume smooth expansions including their derivatives and write

$$
f(L)=L/2+qL^2+O(L^3),\qquad L=2u+\tau u^2+O(u^3).
$$

Since $\ln A=f(L)-L=-u+(\beta-1)u^2+\cdots$,

$$
\beta=1+4q-\tau/2.
$$

Define $d_2$ by the asymptotic vacuum deflection of a light ray with invariant impact parameter $b$ (angular momentum divided by energy at infinity),

$$
\widehat\alpha(b)=4\mu/b+d_2(\mu/b)^2+O((\mu/b)^3).
$$

A direct ray calculation gives $d_2/\pi=4+\tau$. To verify, the optical radius is $v=rT$ and $y=\mu/v=u/T$. On the outer branch where $dv/dr>0$ put $`D=u\,dL/du`$. Conserved angular momentum in an isotropic index gives the half-angle integral of $`b\,dr/(r\sqrt{v^2-b^2})`$ from the turning point $v=b$ to infinity. Substituting $v=b/\sin\theta$ and subtracting the straight angle gives

```math
\widehat\alpha(b)=2\int_0^{\pi/2}
\frac{D}{1-D}\bigg|_{y=(\mu/b)\sin\theta}\,d\theta .
```

Now $u=y+2y^2+\cdots$ and $D/(1-D)=2y+(8+2\tau)y^2+\cdots$. The first two sine integrals give the stated result. See [Keeton and Petters](https://arxiv.org/abs/gr-qc/0511019) for the broader weak-lensing expansion framework.

**Eliminating the unknown second-order wait profile gives**

$$
\boxed{\frac{d_2}{\pi}+2\beta=6+8q.}
$$

Thus even allowing an arbitrary smooth radial profile, a second-order bending measurement combined with orbital dynamics would test the local response rule. The result is specific to $\gamma=1$ in these normalised isotropic coordinates.

| Response | $q$ | $d_2/\pi+2\beta$ | $d_2$ if $\beta=1$ |
|---|---:|---:|---:|
| $B=\sqrt T$ or a smooth reciprocal response | 0 | 6 | $4\pi$ |
| $B=(1+T)/2$ | $1/8$ | 7 | $5\pi$ |
| Schwarzschild exterior | $-1/32$ | $23/4$ | $15\pi/4$ |

For the affine entry $f=L/2+\ln\cosh(L/2)$. The Schwarzschild entry is derived in §5. At nominal solar impact these second-order differences relative to Schwarzschild are approximately $0.730$ and $3.649$ microarcseconds for equal and affine sharing respectively, using [JPL's solar mass parameter and $`c`$&#8203;](https://ssd.jpl.nasa.gov/astro_par.html) and the [IAU nominal radius](https://arxiv.org/abs/1510.07674). These are coefficient benchmarks, not detections. Finite endpoints, solar plasma, multipoles, motion and uncertainty in the leading coefficient must be controlled in a real inference. The published first-order Cassini fit does not supply $d_2$.

## 4. What a separate orbit measurement checks

The wait prescription alone leaves $\tau$ free. For example, choose the simplest additive profile $T=1+2u$. Then $\tau=-2$. Equal sharing predicts $\beta=2$ and affine sharing $\beta=5/2$.

For clarity, the first correction to the perihelion advance follows from the massive Hamiltonian. Let $\mathcal E$ and $\ell$ be conserved energy and angular momentum per unit rest mass. With $x=1/r$ and derivative with respect to azimuth denoted by a prime,

$$
\ell^2[(x')^2+x^2]=\mathcal E^2T^2-B^2 .
$$

For a weak bound orbit $\mathcal E^2-1$ is of the order of the potential. The term $(\mathcal E^2-1)T^2$ changes the constant and linear coefficients at the required order. The quadratic coefficient controlling the frequency shift is from $T^2-B^2=B^2(A^{-2}-1)=2u+(4+4\gamma-2\beta)u^2+\cdots$. Differentiation gives a squared radial frequency in azimuth of $1-2(2+2\gamma-\beta)\mu^2/\ell^2$ through the first correction. Thus the advance as a fraction of the leading Schwarzschild advance is

$$
f_{\rm prec}=\frac{2+2\gamma-\beta}{3}.
$$

At $\gamma=1$ the two additive examples give $2/3$ and $1/2$. These are large effects.

**Published check.** [Genova et al., MESSENGER analysis, “Heliophysics and relativity solutions”](https://www.nature.com/articles/s41467-017-02558-1) report $\beta-1=(-1.43\pm1.47)\times10^{-4}$ in the solution without the Nordtvedt relation. We use this less restrictive solution because the carrier has no derivation of that relation. The study fixed $\gamma=1$ while accounting for the Cassini uncertainty. The fit had a near-unit correlation between $\beta$ and solar oblateness. Mercury tracking is a separate probe of the nonlinear response, conditional on the dynamical and navigation model. It is not a simultaneous independent estimate of all parameters. The additive prescriptions are far outside the reported near-unity range. No far-tail probability or new ephemeris fit is implied.

A separate observational scale is provided by the [GRAVITY Collaboration's 2020 S2 orbit analysis](https://arxiv.org/abs/2004.07187), which reports a Schwarzschild precession scaling $f_{\rm SP}=1.10\pm0.19$ in its fit. A fit rescaling a specified relativistic acceleration is not a free fit of both metric functions. We use it only as a comparison of the size of the leading secular advance and do not turn it into another $\beta$ error bar.

## 5. Two added exterior postulates and the exact solutions

Write $R=rB$ for areal radius and $`H=B/(B+r\,dB/dr)`$ for the radial proper-distance factor. Work on a smooth branch increasing outwards, with $A,B,H\to1$ at infinity. The following two quantities have units of length,

$$
K=R^2\frac{dA/dR}{H}=r^2B\frac{dA}{dr},\qquad
O=R^2A\frac{dA}{dR}=AHK .
$$

They need not coincide.

**Flux postulate.** Set $K=\mu$ everywhere outside the source. This is the conserved flux of the physical lapse gradient through proper spheres, apart from $4\pi$. It is equivalent to the spatial harmonic equation $\Delta_h A=0$ for $h=B^2d\mathbf x^2$. Indeed $\Delta_h A=(r^2B^3)^{-1}\partial_r(r^2B\partial_r A)$. It is a substantive gravitational input. In a static metric the only connection coefficients with time indices needed are $`\Gamma^t{}_{ti}=\partial_i\ln A`$ and $`\Gamma^i{}_{tt}=A h^{ij}\partial_j A`$. Contraction gives $R_{tt}=A\Delta_h A$. Thus this postulate already imports one vacuum Ricci equation.

For any smooth $B(u)$ the flux condition gives $dA/du=-1/B$. Integration implies $A=1-u+\gamma u^2/2+\cdots$ and hence

$$
\boxed{\beta=(1+\gamma)/2.}
$$

At the calibrated slope this predicts $\beta=1$ independently of the higher response coefficients. Alternatively, specifying $f$ fixes the waiting profile locally through $du/dL=(1-f')e^{2f-L}$ with $u(0)=0$.

**Exact circular-orbit postulate.** Set $O=\mu$ throughout the exterior. Where circular timelike geodesics exist, their radial equation gives $O=R^3\Omega^2$ with angular frequency in asymptotic time. Extending the relation throughout an exterior is stronger than measuring some orbits. Integration yields

$$
A^2=1-2\mu/R=1-2u/B,\qquad \beta=\gamma .
$$

This is also equivalent to postulating an exact local escape-speed threshold $v_{\rm esc}^2=2\mu/R$ where a radial marginally escaping particle has conserved specific energy $A/\sqrt{1-v_{\rm esc}^2}=1$ and there is no intervening barrier. Neither identity follows from the Newtonian limit alone.

**Each postulate separately permits other metrics.** Let an equal split mean $B=\sqrt T$.

* Equal split plus flux gives $L=2u$, hence $B=e^u$, $A=e^{-u}$. This is the known [exponential metric analysed by Boonserm et al.](https://arxiv.org/abs/1805.03781). Its optical and clock coefficients agree with the first post-Newtonian tests above.
* Equal split plus the exact orbit law gives $B^2-2uB=1$, so $B=u+\sqrt{1+u^2}$ and $`L=2\mathrm{arsinh}\,u`$. This matches Schwarzschild static clock rates and circular frequencies at equal $R$. It differs in radial lengths.
* Affine split plus flux gives $4u=1-1/T+\ln T$ by integration. Affine split plus the orbit law gives $u=B(1-A^2)/2$ with $A=(1+1/T)/2$. Both give $\tau=1$ and $\beta=1$. Their exact profiles differ.

**Both postulates together force a unique exterior.** For $\mu>0$, $O=K=\mu$ implies $AH=1$. Along with $A^2=1-2\mu/R$, this is the [Schwarzschild exterior](https://arxiv.org/abs/physics/9905030). Matching the isotropic radius to $R$ at infinity and integrating $`d\ln r=H\,d\ln R`$ gives, on $0\le u<2$,

$$
A=\frac{1-u/2}{1+u/2},\qquad
B=(1+u/2)^2,\qquad
T=\frac{(1+u/2)^3}{1-u/2}.
$$

Direct substitution verifies $R=rB$ and $H=1/A$. The differential equation for $r$ determines it up to the fixed normalisation. $T$ increases strictly from one to infinity with $u$, so this is a single-valued universal $B(T)$ on the branch. Expanding gives $L=2u-u^2/4+\cdots$ and $q=-1/32$. It cannot agree with either simple split on any nontrivial positive-mass interval. In fact $AB=1-u^2/4<1$, while equal split has $AB=1$ and affine split has $AB=(1+T)^2/(4T)\ge1$.

The two postulates are independent in this family, as the explicit one-postulate solutions show. The uniqueness result concerns the static spherical exterior. It neither derives these premises from the carrier nor proves the Einstein field equations. Imposing the full vacuum Einstein equation at the start would already fix the target solution.

## 6. Additional tests beyond the weak coefficients

**Clocks and radial lengths.** Set $`w=R\,d\ln A/dR`$. Exact equal sharing is equivalent to $H=1+w$. In one direction $r=RA$ gives $H=d\ln r/d\ln R=1+w$. Conversely integrate this equation from infinity to recover $r=RA$. With the exact orbit law one obtains

$$
H_{\rm equal}-H_{\rm Schwarzschild}
=1+w-\frac1A=\frac{(1-A)^2}{2A^2}>0
$$

at finite $R>2\mu$. This comparison holds at fixed areal radius and lapse. A common clock profile does not remove the observable difference in radial geometry.

**Circular light rays.** If an ideal static exterior continues far enough inward without absorption or another obstruction, define $v=rT$ as in §3. A light circle at a nondegenerate minimum of $v$ satisfies $D=1$, with critical impact parameter $`b_*=v_*`$ and asymptotic angular rate $`\Omega_*=1/b_*`$. The radial instability rate $`\lambda_*`$ is defined by linearised separation growing as $`e^{\lambda_* t}`$. The ray equation at fixed $`b_*`$ is

```math
\left(\frac{d\ln r}{dt}\right)^2=\frac{1}{v^2}\left(1-\frac{b_*^2}{v^2}\right).
```

Expansion near the minimum gives $`(\lambda_*/\Omega_*)^2=d^2\ln v/d(\ln r)^2=u\,dD/du`$ there. See also [Cardoso et al. on geodesic instability](https://arxiv.org/abs/0812.1806). The predicted geodesic quantities are

| Ideal extended law | $`u_*`$ | $`b_*/\mu`$ | $`\lambda_*/\Omega_*`$ | Required $`T_*`$ |
|---|---:|---:|---:|---:|
| Equal and flux | $1/2$ | $2e$ | 1 | $e$ |
| Equal and exact orbit | $1/\sqrt3$ | $3\sqrt3$ | $\sqrt3/2$ | 3 |
| Schwarzschild | $4-2\sqrt3$ | $3\sqrt3$ | 1 | $12\sqrt3-18$ |

A critical impact alone would miss the difference between the last two. These are predictions for extended spherical metrics, not identifications of observed bright rings, wave spectra or horizons.

**Bounded waits matter.** None of the table's circles lies in $1\le T\le2$. For the affine mixture on that interval, the flux law gives $D=(1-1/T+\ln T)/(1+1/T)$, increasing to about $0.7954$. For the orbit law, $R=rB$ and $B=A/(2A-1)$ give $H=1+w/(2A-1)$, with $A\ge3/4$ and $w=(1-A^2)/(2A^2)\le7/18$. Thus $d\ln v/d\ln r=H(1-w)>0$. Neither bounded mixture reaches a circular light ray on its allowed branch. A continuation to smaller radii would require additional input.

## 7. What the calculation settles

The weak optical calibration fixes a slope. The orbit coefficient constrains a combination of the profile and its local response. A second-order bend would constrain the response curvature separately. Even matching both coefficients leaves all suitably smooth higher-order choices free unless further dynamics are supplied. For instance adding a sufficiently small cubic term to $f(L)$ near zero preserves the displayed coefficients and the local flux solution exists since $du/dL$ starts at $1/2$.

[stretch.py](../../collection/The-Ninth-Tick/stretch.py) uses the Python standard library. It checks the algebraic coefficient predictions with rational arithmetic, independently integrates rays for five exact profiles, checks their flux and orbital relations, and locates the three critical orbits numerically. The quadratic bend is extracted by subtracting the leading term and extrapolating at two small nonzero impact ratios. The numerical checks are floating-point comparisons. [Stretch.lean](../../collection/The-Ninth-Tick/Stretch.lean) checks six algebraic implications over the reals. The exterior equations, orbit analysis and optical expansions remain written derivations. No original observational data were fitted.

