[All studies](../../ORDER.md) · [Original source](../../collection/Lightcone/Ray.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# From a disturbance to a measured redshift and area

[Overview](README.md) · [Synchronous solution](../Structure/Split.md) · [Limits at every wavelength](Ceiling.md) · [Numerical comparison](../../collection/Lightcone/ray.py) · [Output](../../collection/Lightcone/ray.txt)

## 1. Two clocks and a ray

Use [the closed model](../Return-Field/Repair.md) with coupling $c_m=2$. The line element is $a^2[-d\eta^2+(\gamma_{ij}+h_{ij})dx^idx^j]$ with $\gamma$ the unit round three-sphere metric. Take the pure scalar marker wave in [Split §3](../Structure/Split.md),

```math
 h_{ij}=-6r(D_iD_jY)_{\rm TF}/\ell,\qquad
 \delta S=\beta r DY,\quad \beta=(\ell-3)/\ell,\quad
 r''+2\mathcal H r'+\ell r=0 .
```

Here $\ell=n(n+2)$, $n\ge2$, $\Delta Y=-\ell Y$, primes denote conformal time, $\mathcal H=a'/a$, and $x=\eta_o-\eta$ increases into the past. Consider freely falling observers and sources fixed in these coordinates. They use synchronous proper time, equivalent for this mode to the corrected phase clock to first order. Assume geometric optics and a locally orthonormal observer frame.

With the factor $a^2$ removed, use affine parameter $\lambda$ along the past ray, $E=dx/d\lambda$ and $E_o=1$. Write $k=E(-1,e)$ where $e$ has unit length in the perturbed spatial metric. The temporal geodesic equation gives for the redshift at **fixed emission clock**

```math
 Z(x)=\delta\log(1+z)=\int_0^x g(u)\,du,\qquad
 g=\partial_x\log E=\tfrac12 h'_{\parallel\parallel}
 =-3r'(Y_{xx}+\ell Y/3)/\ell .
```

On $Y$ the derivatives are spatial along the background geodesic. To see what the two moving endpoints contribute in longitudinal coordinates, put $T=3r'/\ell$, $\Psi=r-\mathcal H T$, $\Phi=-3r-\mathcal H T$ for the potential amplitudes. Then $T'=\Phi-\mathcal H T$ and $T''+r'=(\Phi+\Psi)'$. Integrating twice gives

```math
 Z=[-T Y_x-T'Y]_o^s -\int_0^x(\Phi+\Psi)'Y\,du.
```

The first term combines relative motion, the clock displacement and the lapse. A shared contribution at the two ends cancels.

## 2. Focusing in the same metric

Use the Sachs focusing equation with conformal area distance $d=D_A/a_s$. The background is isotropic, so the squared optical shear starts at second order. Changing parameter from $\lambda$ to $x$ gives

$$
 d_{xx}+g d_x+(1+Q)d=0,\qquad d(0)=0,\quad d_x(0)=1 .
$$

Let $V=(-1,e)$ and use a tilde for the conformal metric. The Ricci transformation gives
$\widetilde R_{VV}/2=R_{VV}/2+\widetilde\nabla^2\log a(V,V)-(V\log a)^2$.
The second term equals $\mathcal H'-\mathcal H g$. The field equation on a null pair gives $R_{VV}/2=(\alpha')^2+|dS(V)|^2$ because the phase is homogeneous on synchronous slices even at first order. Since $(\alpha')^2=\mathcal H^2-\mathcal H'$, the unperturbed focusing is one. The first variation of the map norm is
$-h_{\parallel\parallel}+2\beta(rY_{xx}-r'Y_x)$, including normalization of $e$. Thus

$$
 Q=2r(Y_{xx}+Y)-2\beta r'Y_x-\mathcal H g,
$$

```math
 d=\sin x+d_1,\qquad
 d_1=-\int_0^x\sin(x-u)\,[g(u)\cos u+Q(u)\sin u]\,du .
```

This particular $Q$ uses the field equations. The redshift calculation, count inversion and [kinematic converse](Criterion.md) do not require replacing the Ricci curvature this way. For standard methods see [the Sachs calculation](https://arxiv.org/pdf/1205.3366#page=2), [Challinor and Lewis](https://arxiv.org/abs/1105.5292) and [Di Dio et al. on curved backgrounds](https://arxiv.org/abs/1603.09073).

## 3. Fix what is actually measured

Use $y=a_o/a=1+z$ on the background. At fixed **observed** redshift the source radius changes by $-Z/\mathcal H$. Put $B=d_1/\sin x$. The fractional distance signal is

$$
 \mathcal D=B+(1-\cot x/\mathcal H) Z.
$$

At fixed observed redshift the fractional luminosity-distance change is the same assuming reciprocity and photon conservation. For a complete, conserved, initially uniform population with negligible stress, the proper density is proportional to $a^{-3}$ to first order because the spatial strain has zero trace. The invariant count in a beam is density times physical area times the proper time interval crossed in the local fluid frame. Thus counts per $`dx\,d\Omega`$ are proportional to $d^2$. Shifting to observed redshift gives the fractional perturbation

```math
 \mathcal N=2B-\frac{\partial_x(\sin^2 x\,Z/\mathcal H)}{\sin^2 x}
 =2B-\frac{g}{\mathcal H}
 -\left(\frac{2\cot x}{\mathcal H}+\frac{\mathcal H'}{\mathcal H^2}\right) Z.
```

The total derivative contributes only at the edges of a finite bin when integrating against $`\sin^2x\,dx`$. As $x\to0$ one gets $\mathcal D\to-g(0)/\mathcal H_o$ and $\mathcal N\to-3g(0)/\mathcal H_o$. The leading angular dependence is a quadrupole since $h'$ is trace free.

Focusing cancels in $2\mathcal D-\mathcal N=\partial_x(Z/\mathcal H)+2Z$. The initial value $Z(0)=0$ fixes a unique solution,

```math
 \boxed{\frac{Z(x)}{\mathcal H(x)}
 =\frac{1}{y(x)^2}\int_0^x y(u)^2(2\mathcal D-\mathcal N)\,du .}
```

Errors in $Z/\mathcal H$ are bounded by $x$ times the uniform error in the combination. Differentiating that answer need not be stable. More generally, an intrinsic fractional source perturbation $f$ adds to $\mathcal N$. Change $Z/\mathcal H$ by any function $b$ vanishing at zero, change $f$ by $\partial_x b+2\mathcal H b$, and adjust $B$ to keep $\mathcal D$ fixed. These two observations stay unchanged. This freedom in the observation formulas need not preserve the field equations. [The inherited population](Fossil.md) illustrates why loading matters.

## 4. Independent checks

Along one great circle the unit-variance addition kernel is the average of $e^{iq(x-u)}$ for $q=-n,-n+2,\ldots,n$. The [calculation](../../collection/Lightcone/ray.py) evaluates every frequency in each selected degree. It checks the rotationally symmetric case $Y=\sin((n+1)x)/[(n+1)\sin x]$ using the areal radius directly. The radial null coordinate shifts by $`-\tfrac12\int h_{\parallel\parallel}\,du`$ and the tangential strain is $-h_{\parallel\parallel}/2$. Thus

```math
 d_1=-\tfrac12\cos x\int_0^x h_{\parallel\parallel}\,du
 -\tfrac14\sin x\,h_{\parallel\parallel}(x).
```

Using the smooth pressureless expansion proxy, the [tests](../../collection/Lightcone/ray.txt) check both coordinate evaluations of redshift, both distances, tighter integration tolerances and the inverse. They include nonzero initial velocity. Agreement to better than $5\times10^{-12}$ in those checks is a numerical consistency result. The [bounds](Ceiling.md) use the oscillating background envelope.
