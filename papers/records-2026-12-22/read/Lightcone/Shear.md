[All studies](../../ORDER.md) · [Original source](../../collection/Lightcone/Shear.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A consistency test from image shear and redshift

[Chapter guide](README.md) · [Pure marker solution](../Structure/Split.md) · [Background](../Return-Field/Repair.md) · [Exact checks](../../collection/Lightcone/shear.py) · [Results](../../collection/Lightcone/shear.txt)

**Conditional prediction.** For the pure scalar marker waves, an ideal survey of redshifts at known emission times predicts the variance of a local tidal distortion reconstructed from image shear. The relation holds for every finite statistically homogeneous and isotropic mixture. It needs no initial power spectrum, Gaussian assumption or common initial velocity. It uses observables at different source distances and the background expansion. Under the ideal count assumptions in §3 one can replace the emission times with a combination of distances and counts.

The effect in the chosen example has a small upper bound. Up to redshift 0.75 the root mean square shear is at most **0.00001339 times the initial joint amplitude** defined in §5. Both results concern first-order propagation. Neither includes intrinsic alignments, a distribution of source properties, uncorrelated foreground structure, or the noise of differentiating real maps in distance.

## 1. Which shape is measured?

Use unit three-sphere radial distance $x$ along the unperturbed ray, $\eta=\eta_o-x$, and source radius $s<\pi$. Primes on background functions and mode amplitudes denote conformal-time derivatives. Set $\mathcal H=a'/a$. The observer and emitters follow geodesics at fixed synchronous spatial coordinates. Assume freely propagating metric light rays. Angles are measured with an orthonormal observer tetrad. Physical transverse lengths are measured in the emitter rest frame.

Use an orthonormal screen parallel transported along the ray, with the emitter screen identified up to addition of the null tangent. Write the map from observed angular separation to physical source separation as $a_s\sin s$ times a scalar multiple of the identity **minus** a symmetric trace-free tensor $\gamma_{AB}$. This fixes the sign of the image shear. Its squared magnitude is $|\gamma|^2=\gamma_{AB}\gamma^{AB}/2=\gamma_1^2+\gamma_2^2$. This image shear differs from the instantaneous deformation rate of the beam. At first order it agrees with reduced shear since its background value vanishes.

For one degree $n\ge2$ put $\ell=n(n+2)$, $-\Delta Y=\ell Y$, with $\Delta$ the Laplacian of the unit three-sphere. The [pure solution](../Structure/Split.md) at $c_m=2$ has

```math
 r''+2\mathcal H r'+\ell r=0,\qquad
 h_{ij}=-\frac{6r}{\ell}(D_iD_jY)_{\rm TF},\qquad
 W=\Phi+\Psi=-2\left(r+\frac{3\mathcal H r'}{\ell}\right)Y .
```

Here $h$ is the dimensionless synchronous spatial perturbation. The potentials belong to longitudinal coordinates with metric $a^2[-(1+2\Phi)d\eta^2+(1-2\Psi)d\Sigma_1^2]$. The sum $W$ includes both potentials.

To compute the trace-free response, remove the conformal factor $a^2(1-2\Psi)$. The remaining metric is $-(1+2W)d\eta^2+d\Sigma_1^2$ to first order. This transformation only rescales physical screen lengths by a scalar at the endpoint and preserves angles. Its mixed curvature component is $R_{i0j0}=D_iD_jW$ to first order, in the convention where positive screen curvature focuses. The curvature of the round spatial metric contributes only a scalar screen matrix. In an orthonormal transverse frame the three-dimensional Hessian is the sky Hessian divided by $\sin^2 x$, plus a radial derivative times the screen metric. Thus the additional trace-free focusing matrix is

```math
 T_{AB}(x)=\frac{1}{\sin^2 x}\,
 \nabla_{\langle A}\nabla_{B\rangle}W(\eta_o-x,x,\hat n),
```

where brackets remove the two-dimensional trace, and $\nabla$ is the unit sky derivative. Screen or trajectory changes in this first-order source would enter at second order. Parameter changes acting on the background map have only a trace.

The conformal Jacobi equation has background solution $`\sin x\,I`$ with zero initial size and unit initial derivative. The trace-free change solves $`(\partial_x^2+1)\delta J_{\rm TF}=-\sin x\,T`$ with both initial data zero. Thus

```math
 \boxed{\gamma_{AB}(s)=\int_0^s
 \frac{\sin(s-x)\sin x}{\sin s}T_{AB}(x)\,dx,\qquad
 T_{AB}(s)=\frac{1}{\sin^2s}\partial_s[\sin^2s\,\partial_s\gamma_{AB}(s)].} \tag{1}
```

The inversion follows by differentiating the kernel $\cot x-\cot s$ multiplying the angular Hessian. A shift of the source to fixed observed redshift changes only the background trace at first order. For the underlying optical construction see [the Jacobi map approach](https://arxiv.org/abs/1806.00017), [Yoo et al. on local frames](https://arxiv.org/abs/1802.03403) and [Taylor on radial inversion](https://arxiv.org/abs/astro-ph/0111605).

**Endpoints.** Each rest frame selects a representative of the same transverse separation modulo the null ray. Adding a multiple of that ray preserves the screen inner product. Aberration between the geodesic frame and the longitudinal frame is locally conformal on the sky. It changes the angular scale and can rotate axes, without adding a trace-free stretch. One can see the cancellation in synchronous coordinates as well. The spatial coordinate change from longitudinal to synchronous adds $D^i L$, $L=3rY/\ell$, with conformal time displacement $L'$. The endpoint coordinate separation acquires the transverse Hessian of $L$. The orthonormal coframe for physical lengths contains $h/2$, whose screen trace-free part cancels that Hessian. At launch the inverse coframe cancels the inverse coordinate transformation. Keeping just the coordinate deformation at either end would produce a spurious local shear.

**Low modes.** For a sky harmonic of degree $l$ the squared spin-two multiplier of the trace-free Hessian is $(l-1)l(l+1)(l+2)/4$ in this magnitude convention. This follows from integration by parts on the unit two-sphere using its Ricci curvature one. The $l=0,1$ pieces vanish, and the linear scalar shear has electric parity only. Each spatial degree $n$ contributes sky degrees $0$ through $n$ before the spin projection. A radial perturbation centered on the observer gives zero shear even when $n\ge2$. Near the observer regularity gives $\gamma_{AB}(s)=s^2T_{AB}(0)/6+O(s^3)$, with the limiting screen fixed by the look direction.

## 2. A test that eliminates the spectrum

Let $Z(s,\hat n)$ be the first variation of $\log(1+z)$ at fixed synchronous emission time. In conformal synchronous coordinates the covariant time component of the null geodesic equation integrates to $`Z=\tfrac12\int_0^s h'_{rr}dx`$. Here the subscript $rr$ denotes projection along the spatial radial unit vector. There are no peculiar velocities in this frame. Write $g=\partial_s Z$. For a single mode

$$
 g=-\frac{3r'}{\ell}(\partial_s^2+\ell/3)Y ,
$$

where the two derivatives on $Y$ are spatial at fixed time. By contrast $\partial_s$ on the full observed map differentiates along the past cone.

Use an ensemble invariant under the rotations of the three-sphere, including the choice of observer position. At each source radius define

$$
 V=\mathbb E[g^2],\qquad U=\mathbb E[|\nabla g|^2],\qquad
 G=\tfrac12\mathbb E[T_{AB}T^{AB}],\qquad
 F=\frac{21U+(66\sin^2s-126\cos^2s)V}{10\sin^2s}.
$$

The expectation includes all sky degrees of $g$, even its monopole and dipole. Subtracting either requires restoring its contribution to $V,U$. For $`0<s<\pi`$ the prediction is

$$
 \boxed{3G=\partial_s^2 V+(4\mathcal H'+2\mathcal H^2)V+2F .} \tag{2}
$$

All expansion quantities are evaluated at emission. In particular $\mathcal H'$ is the conformal **time** derivative. The two sides compare a local tidal variance recovered from image shapes with a redshift statistic. They do not require a radial wave label to be assigned to any individual image.

**Proof.** First take an isotropic unit-point-variance harmonic $Y$ at degree $n$. Its two-point kernel at two radii and cosine of sky separation $\mu$ is the polynomial $P_n(t)$ defined by

```math
 t=\cos x\cos y+\sin x\sin y\,\mu,\qquad
 P_n(\cos d)=\frac{\sin((n+1)d)}{(n+1)\sin d}.
```

This is the [sphere addition rule](../Population/Spectrum.md). The radial equation gives $P_n'(1)=\ell/3$, $P_n''(1)=\ell(\ell-3)/15$, $P_n'''(1)=\ell(\ell-3)(\ell-8)/105$, with primes here on the polynomial argument. The contributions of this degree are

$$
 V_n=\frac45\frac{\ell-3}{\ell}r'^2,\qquad
 U_n=\left[6\cos^2s+\frac{10\ell-66}{21}\sin^2s\right]V_n,\qquad
 G_n=\frac8{15}\ell(\ell-3)\left(r+\frac{3\mathcal H r'}{\ell}\right)^2 . \tag{3}
$$

For the first two identities apply $(\partial_x^2+\ell/3)(\partial_y^2+\ell/3)$ to the kernel. Its coincident value is $4\ell(\ell-3)/45$. For the squared sky gradient first apply $2\partial_\mu$ at $\mu=1$, obtaining $`2\sin x\sin y\,P_n'(\cos(x-y))`$. Taking the two radial operators and setting $x=y=s$ gives the same coincident value times the factor in brackets. For the squared trace-free Hessian use $2\partial_\mu^2$ at coincidence, from the spin multiplier in §1. Its factor $\sin^4s$ cancels the screen projection denominator.

At fixed degree the variance is independent of location, so the second derivative in radius of $V_n$ equals its second derivative in conformal time. The wave equation gives the identity

$$
 (r'^2)''+(4\mathcal H'+2\mathcal H^2+2\ell)r'^2
 =2(\ell r+3\mathcal H r')^2 .
$$

Inserting (3) proves (2) with $F_n=\ell V_n$. For a general finite ensemble, the spatial addition rule separates different degrees. The covariance of the two initial amplitudes at each degree is a positive semidefinite two-by-two matrix common to its angular components. Decomposing this matrix into sums of rank-one contributions reduces it to the preceding calculation, permitting correlated initial displacement and velocity. Addition proves (2).

## 3. Recover the needed redshift map using counts and distance

Consider conserved, freely falling test sources with spatially uniform initial proper density in the synchronous frame. The trace-free spatial perturbation leaves the volume expansion uniform to first order. Let $\mathcal D$ be the fractional angular diameter distance change and $\mathcal N$ the fractional number-count change per observed redshift and solid angle, both at fixed observed redshift. Adopt a complete sample with no selection effects. On the background $y=1+z$ satisfies $\partial_s\log y=\mathcal H$.

At fixed observed redshift the emission time shifts by $\delta\eta=Z/\mathcal H$. Counts are proportional to proper density times $D_A^2$ times the proper time interval traversed by the ray per unit redshift. The three fractional changes are $-3Z$, $2\mathcal D$ and $Z-\partial_s(Z/\mathcal H)$ respectively. Hence

```math
 2\mathcal D-\mathcal N=\partial_s(Z/\mathcal H)+2Z,\qquad
 \frac{Z(s)}{\mathcal H(s)}=\frac{1}{y(s)^2}
 \int_0^s y(x)^2[2\mathcal D(x)-\mathcal N(x)]\,dx .
```

This is the inverse tested in [the ray calculation](../../collection/Lightcone/ray.py). With the stated background, radial tomography of distance and number counts supplies the right side of (2), while image shear supplies the left. If source abundance fluctuates independently, the right side can be contaminated. Likewise missing angular modes, observer motion relative to the stated frame and other lensing sources require separate modeling.

For a smooth weight $w$ vanishing with its first derivative at both bin edges, the integral of $w\partial_s^2 V$ equals the integral of $w''V$. This can avoid differentiating that variance twice. It does not remove the need for shear tomography, accurate radial calibration, or the correct expansion derivative. Replacing the rapidly oscillating background by a smooth fitted curve requires an additional error analysis for this test.

## 4. What would violate the relation?

Consider a kinematic alternative with the same synchronous spatial strain, unit degree-two point variance and $r=1$ constant throughout. It is a smooth perturbed metric. It violates the marker equation. The conformal metric is static, so $Z=0$. For a general synchronous strain of this form the coordinate transformation in §1 gives $W=L''-\Delta L/3$. In the static example $W=Y$ and $3G=16$ while the predicted right side of (2) vanishes. Thus the relation has dynamical content. This example makes no claim about the stress tensor of the alternative. Agreement with (2) alone would not select a unique theory.

## 5. A bound at every spatial frequency

Take the [closed expansion example](../Return-Field/Repair.md) from $y=Y=10600$ through today. In the standing case let $\sigma_i^2$ be the initial point variance of the first-order log marker volume. For general initial velocities use the joint norm

$$
 \sigma_i^2=\sum_{n\ge2}(\ell-3)^2
 \mathbb E\left[r_{n,i}(x)^2+\frac{r_{n,i}'(x)^2}{\ell}\right],
$$

where $r_{n,i}(x)$ includes the spatial harmonic and is evaluated on the initial synchronous slice. Indeed the log marker volume change in this gauge is $-(\ell-3)r_n$. Work per unit joint norm, with finite spectra as above. No wavenumber ceiling is needed in the linear estimate.

For each deterministic amplitude put $M^2=r_i^2+r_i'^2/\ell$. The wave energy decreases on the expanding solution, so $|r|\le M$. Integrating $(a^2r')'=-\ell a^2 r$ gives

```math
 |r+3\mathcal H r'/\ell|\le M(1+3I)
 +\frac{3\mathcal H}{\ell}(y/Y)^2 |r'_i|,\qquad
 I=\frac{\mathcal H}{a^2}\int_{\eta_i}^\eta a^2d\eta
 =yH(y)\int_y^Y \frac{du}{u^2 H(u)} .
```

Write $A=0.00080594$, $C=0.00034124$, $\epsilon=0.00003$ and $w_0=a_0^{-2}=10^{-7}$. The background satisfies $A+C(1-\epsilon)y^3\le H^2\le A+C(1+\epsilon)y^3$. Set $t=y/u$. The bound from this envelope increases with $A/(Cy^3)$ after extracting the uniform relative error factor, since $(1+b)/(1+bt^3)$ increases with $b$ on $0\le t\le1$. Thus

```math
 I\le\sqrt{\frac{1+\epsilon}{1-\epsilon}}
 \int_0^1 \sqrt{\frac{(A+C)t^3}{C+At^3}}\,dt
 \le0.533564437 .
```

For standing data the velocity term is zero. By (3), $\ell/(\ell-3)\le8/5$ and addition of variances,

```math
 \sqrt G\le (8/\sqrt{75})(1+3I_{\max})\sigma_i
 \le 2.40241758\,\sigma_i .
```

Apply the triangle inequality for the root mean square norm to (1) without assuming independent lenses. The kernel is positive for $`0<x<s<\pi`$. Its integral is $(1-s\cot s)/2$, at most $s^2/(6-s^2)$ on the short intervals here since $\sin x\le x$ and $\sin s\ge s-s^3/6$. For arbitrary initial velocities at $y\le1.75$, $\mathcal H<108$ by convexity of the upper bound on $\mathcal H^2$. The extra term inside the amplitude estimate is below $0.0000032 M$ because $\ell\ge8$.

| Source redshift | Upper bound on rms image shear divided by $\sigma_i$ | Initial velocity |
|---:|---:|---|
| 0.38 | 0.000004186 | Zero |
| 0.61 | 0.000009547 | Zero |
| Up to 0.75 | 0.000013387 | Arbitrary |
| 1 | 0.000020838 | Zero |
| 1059 | 0.000358355 | Zero |
| Through the full interval | 0.000375788 | Zero |

These are bounds on perturbation coefficients with a specified normalization. The result for an actual light source requires it to lie in the interval and follow the assumed propagation law. It does not establish the existence of luminous matter in this model.

## 6. Reproduction

Run `python shear.py` with Python 3.9 or later. The [output](../../collection/Lightcone/shear.txt) checks (2) on exact rational examples by projecting the spherical addition polynomial into sky Legendre modes before applying the spin and radial operators. This checks the two derivatives at independent radii, the factors of two and the mixed spectrum. The examples are algebraic tests of local data. They are separate from the expansion bounds.

For the distance limits the script encloses

$$
 s\le2\sqrt{w_0}\int_{1/\sqrt y}^1
 \frac{dt}{\sqrt{C(1-\epsilon)+A t^6}} .
$$

It extends the lower limit down to a grid point, then sums the decreasing integrand from the left. For $I$ it sums the increasing integrand from the right. Both calculations use 32,768 cells on the unit interval and round square roots and reported upper bounds upward with integer arithmetic.
