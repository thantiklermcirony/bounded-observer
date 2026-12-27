# Which field carries the turn?

**Daniel John Murray · The Bounded Observer · R239 · A competing explanation and a discriminating calculation**

[Overview](README.md) · [Scalar derivation](Rigidity.md) · [Local apparatus](Receiver.md) · [Independent calculations](forms.py)

## 1 · A degeneracy in the first success

The observer needs to get two signals through an expanding universe. In [the scalar construction](Rigidity.md), expansion contributes a factor $t$ to the reduced kinetic action. The signal metric contributes $e^{-y}$. On the solution $y=\log t$, they cancel. What else could supply that inverse area?

A single transverse index on a gauge field already does it. In four spacetime dimensions, **two independent Maxwell fields with the specified polarizations produce the same waveforms, source exactly the same geometry, and can operate the same internal memory** on the matched preparation. Changing the initial speed of the scalar clock separates the two explanations. There is an immediate difference even in the derivative of spacetime scalar curvature.

These are consequences of particular actions. No experiment has identified these channels in nature.

## 2 · The second model

Keep the geometry, signature and first-order material of the other two papers. Replace the scalar turns by two Abelian gauge potentials with curvatures $\mathcal F_s$, and keep a free scalar clock with kinetic metric $`B\,dy^2`$. Use the sum of Maxwell Lagrangians $`-f_s^2\mathcal F_{s\,ab}\mathcal F_s^{ab}/4`$ per proper volume, one for each $s=\pm1$. Write locally

```math
 \mathcal B_s=\theta_s(t-sz)\,dx,\qquad
 \mathcal F_s=d\theta_s\wedge dx,\qquad y=\lambda\log t .
```

The transverse cycle has period one. If the fields are compact connections, $\theta_s$ is the angle of the loop around that cycle in this gauge. A $2\pi$ shift is a large gauge transformation. On a periodic longitudinal direction nonzero winding can be accommodated with gauge patches or balanced by a late return pulse. A second return pulse outside the observation region permits a globally periodic potential. A receiver on the path only uses the local field strength.

The density factor in the $x$ Maxwell equation cancels,

```math
 \sqrt{-g}\,g^{tt}g^{xx}=-1,\quad
 \sqrt{-g}\,g^{zz}g^{xx}=1 .
```

The other components vanish by transverse independence. Every profile solves the Maxwell equations. Its invariant $\mathcal F_s^2$ vanishes. Its stress is trace free with precisely the term $f_s^2(\theta_s')^2d(t-sz)^2/t$ of the scalar solution. The clock contributes $`B\lambda^2\,dt^2/t^2`$. Thus the solution for $\sigma$ in Rigidity holds with $A=e+B\lambda^2/2-1/4$. At $\lambda=1$ the entire metric agrees with the original one.

### A physical axis at the receiver

The connection in the apparatus must now use a gauge-invariant signal. Supply a periodic transverse material label $X$ and add $`j^a\eta\,\partial_a X`$ to the density, with an independent multiplier $\eta$. On a patch with spacelike label gradient define

```math
 V^b=\frac{\nabla^b X}{\nabla^c X\nabla_c X},\qquad
 \mathcal A_a=a_{\rm g}G\sum_s\mathcal F_{s\,ab}V^b
             + Q\,\partial_a b(y).
```

Here $a_{\rm g}=1/8$ is the gain. Use $X=x,\eta=0$. Then $V=\partial_x$ and the old signal is recovered exactly. The label is advected by the current. Its remaining variations, the extra metric variation through $V$ and the new Maxwell current from the detector all vanish on the real invariant sector since $Z^\dagger GZ=0$ identically. The medium still gravitates. This version requires a material direction and calibration. Even locally there is no claim that an arbitrary charged detector has this response.

For a constant gain and late copy the old agreement test therefore works in both models. Matching geometry or matching the output bit alone cannot identify which cancellation took place.

## 3 · A test that splits the models at the first instant

Change both preparations at $t=1$. Use $y=0$, $y_t=\lambda$, $y_z=0$ with constant $\lambda>0$, $\lambda\ne1$. Keep the same initially null angular data $\theta_{s,t}=p_s$, $\theta_{s,z}=-s p_s$ in each theory, the same fluid and common metric data satisfying the constraints. Define $W=\sum_s f_s^2p_s^2$. The comparison uses a station inside a pulse with $W>0$. It need not be the station at which the pulses later meet.

The electromagnetic waves still pass unchanged. For the scalar the exact signal equation is

$$
 \partial_t(t e^{-y}\theta_{s,t})-\partial_z(t e^{-y}\theta_{s,z})=0.
$$

At the initial event this gives

```math
 \left.(\theta_{s,tt}-\theta_{s,zz})\right|_{\rm scalar}
   =(\lambda-1)p_s,\qquad
 \left.(\theta_{s,tt}-\theta_{s,zz})\right|_{\rm Maxwell}=0 .
```

The difference can be expressed without reading a potential. The initially zero quantity $\theta_{s,t}+s\theta_{s,z}$ develops time derivative $(\lambda-1)p_s$ in the scalar model. Its Maxwell analogue $\mathcal F_{s,tx}+s\mathcal F_{s,zx}$ stays zero.

### A purely gravitational distinction

Let $R$ be the spacetime scalar curvature and $U$ the comoving unit tangent. With the Ricci convention of Rigidity the scalar model has

$$
 R=e^{-2\sigma}\left[B(y_t^2-y_z^2)+2e/t^2+
 e^{-y}\sum_s f_s^2(\theta_{s,t}^2-\theta_{s,z}^2)\right].
$$

The Maxwell model omits the last term because its radiation is trace free. At launch the last term vanishes. Both clock accelerations agree because the scalar source in the clock equation is proportional to the same zero null contractions. The constraint gives equal $\sigma_t$. Differentiating the null contractions once at launch and using $\theta_{s,tz}=-s\theta_{s,zz}$ there gives the exact difference

```math
 \boxed{ U(R)_{\rm scalar}-U(R)_{\rm Maxwell}
       = 2 e^{-3\sigma(1,z)}(\lambda-1)W .}
```

This predicts a slope with sign reversing at the matched rate, before the damaged pulse can be corrected by a decoder. It compares matched initial data for the two laws at each rate. Varying the clock also changes its gravitational energy, which is included on **both** sides. No assumption that the same metric remains fixed after launch is used. This is an initial derivative, not an estimate over a finite intervention. A test would require the specified controllable fields and access to the curvature derivative or the local reflected component. An ordinary change of coordinates cannot implement the rate change.

### The clock can lose monotonicity even as its reading converges

There is an exactly reducible continuation for permanent balanced angular gradients. It tests whether the initial difference necessarily fades harmlessly. Put $\theta_s=k_s(\Phi(t)-sz)$ with $\sum_s s f_s^2k_s^2=0$, $S=\sum_s f_s^2 k_s^2>0$, and $r=y-\log t$. Use $r(1)=0,r'(1)=\lambda-1$. For a periodic space choose compatible windings. The scalar equations and Einstein constraints reduce to

$$
 \Phi'=e^r,\qquad r''+r'/t+S\sinh(r)/(Bt)=0,\qquad
 \sigma'=(e-1/4)/t+Bt(y')^2/2+S\cosh r .
$$

The free Maxwell version keeps $t y_t=\lambda$. For the scalar case put $\xi=2\sqrt{St/B}$, $`u=\sqrt{\xi}\,r`$. With primes now in $\xi$, the transformed equation is $u''+[\sinh(r)/r+1/(4\xi^2)]u=0$ with the quotient extended at zero. The energy

$$
 E=u'^2/2+\xi(\cosh r-1)+u^2/(8\xi^2)
$$

satisfies $E\ge (u'^2+u^2)/2$ and $E'=\cosh r-1-r\sinh(r)/2-u^2/(4\xi^3)\le0$. Thus $u,u'$ are bounded and $r=O(t^{-1/4})$. For a nonzero mismatch uniqueness keeps $E>0$. The first two terms of $E'$ together start at order $r^4$, so $-E'\le C E/\xi^2$ on the bounded trajectory. Integration keeps the energy bounded away from zero.

The unwrapped angle of $(u',u)$ advances at speed at least one by the oscillator equation. At consecutive zeros of $u$, the derivative $u'$ therefore alternates sign with magnitude bounded below. There $`t y_t=1+\sqrt{\xi}\,u'/2`$. The clock variable eventually reverses repeatedly for every nonzero mismatch, although its **value** approaches $\log t$. This is a statement about an internal scalar used as a clock. Proper time remains monotone. The [numerical scan](forms.txt) illustrates the effect. The argument uses persistent gradients and unbounded area time. It does not predict reversal for the compact pulses in Receiver.

## 4 · Which conditions select one transverse index?

Let the number of transverse directions be $d>0$ and take their metric to be $-t^{2/d}I_d$, so the transverse volume is $t$. Consider a free Abelian $p$-form potential in a fixed purely transverse polarization, $0\le p\le d$, with positive kinetic coefficient $H(y)$ depending only on the material clock. For $p=0$ this is a scalar. Assume a quadratic exterior derivative action with the sign for positive kinetic energy. Exactly $p$ inverse transverse metrics enter the contraction. The reduced weight multiplying the longitudinal kinetic term is therefore

$$
 W_p=t^{1-2p/d}H(y).
$$

A pure arbitrary travelling profile at a spatially uniform clock solves the wave equation precisely when $\partial_t W_p=0$. For $y=y_0+\lambda\log t$ the local condition becomes

$$
 (d-2p)H+d\lambda H'=0 .
$$

One rate can be accommodated by adjusting $H$. Demand transmission at **two different rates through the same clock value**, for the same action. Subtracting forces $H'=0$, then $d=2p$. Throughout a common interval the coupling must be constant. Conversely these conditions cancel the weight and suffice for these reduced field equations. The higher dimensional statement concerns transmission on that metric, without an existence claim about all higher dimensional matter systems.

* If there are two transverse directions then only a one-form passes this test in the class.
* If only one-form carriers are admitted it selects four spacetime dimensions.
* Without that input there are infinitely many possibilities, including a two-form in six dimensions. Allowing other couplings, anisotropy, tailored sources or other encodings changes the test.

This argument uses more than a finite observer. It requires passive transport of arbitrary profiles despite changes in an independent physical clock, within a restricted class of local kinetic actions. Ordinary reliable communication may tolerate distortion. The [finite-memory example](Memory.md) quantifies how little memory can sometimes correct it.

### Allow a different smooth encoding at each rate

The result survives a wider objection. Suppose the transmitted angle is any smooth relabelling $\Theta_j(y,\xi)$ of an incoming circle mark $\xi(t-z)$, even a different one at each rate $j$. Require degree $n_j\ne0$ around the same compact channel. Thus a lift changes by $2\pi n_j$ over one period. Work at a point with spatially uniform clock and prescribed clock jet $y=y_0+\lambda_j\log t$, testing the reduced carrier equation. Fix that clock jet independently of the instantaneous message slope. This condition is automatic on the exact travelling backgrounds of the untransformed channels. In a general coupled system it is a restriction.

Put $\kappa=1-2p/d$ and $b=H'/H$ at the tested clock value. Divide the divergence equation by $W_p$ and multiply by $t^2$. The coefficient of $t\xi'$ is

$$
 C_j=(\kappa+\lambda_j b)\partial_\xi\Theta_j+
                 2\lambda_j\partial_y\partial_\xi\Theta_j .
$$

The square of the incoming gradient vanishes by nullness. Taking the difference between slopes $+1$ and $-1$ and dividing by two isolates this coefficient. Its angular average is exactly $n_j(\kappa+\lambda_j b)$ because the degree is a locally constant integer. Therefore two rates still force the same selection, irrespective of the two local relabellings. The same coefficient calculation on the unwrapped line works for a single shared encoding with a nonzero signal derivative at a common point to force $\kappa=0$ by eliminating the rate term. Constancy of $H$ in this latter argument needs further input.

There is a quantitative alternative. If both normalized residuals at both signs have absolute value at most $\epsilon$ for every mark, their odd parts do too. Hence $|\kappa+\lambda_j b|\le\epsilon/|n_j|\le\epsilon$. Eliminating $b$ gives

```math
 \boxed{\displaystyle \epsilon\ \ge\
 |1-2p/d|\,\frac{|\lambda_1-\lambda_2|}{|\lambda_1|+|\lambda_2|}.}
```

For rates one and two with two transverse dimensions, the scalar and the transverse two-form each incur at least $1/3$ somewhere in this dimensionless residual convention. This is a uniform equation error, not a bit error rate. The gap is sharp for unit degree and positive rates. Choose $\Theta_j=\xi$ and $b=-2\kappa/(\lambda_1+\lambda_2)$ constant. The two coefficients have opposite signs and equal magnitudes. No such test distinguishes a carrier that is free to change its law with the rate.

## 5 · Why two independent Maxwell channels?

Could the two beams use one real Maxwell field with orthogonal polarizations? In an orthonormal frame let $u,v$ be the real two-component transverse electric vectors of opposite null waves. The two individual transverse stresses vanish. The overlap contributes a transverse traceless matrix proportional to

```math
 M=u v^{\mathsf T}+v u^{\mathsf T}-(u\cdot v)I_2,\qquad
 \|M\|_F^2=2\|u\|^2\|v\|^2.
```

The magnetic contributions supply the rotated vectors with opposite signs, giving the same traceless cross term up to an overall factor. This term cannot vanish at an event with both waves present, even with perpendicular linear polarizations. The stated isotropic metric has zero transverse Ricci entries. Neither the homogeneous clock nor the trace-reversed stress of the material supplies compensating transverse entries. A single such field is excluded during overlap. Two independent fields suffice by direct construction. There is no inference of two electromagnetic species in nature. One field with a responding transverse geometry or an added stress is a different problem.

There is also a stronger pointwise check that drops the plane polarization ansatz. Direct multiplication in an orthonormal frame gives the real single-field Maxwell identity $`T^2=I\,\mathrm{tr}(T^2)/4`$ for the mixed stress tensor. Subtract the common clock and medium from the required source. The two remaining null streams of strengths $U,V$ have mixed square $\mathrm{diag}(4UV,4UV,0,0)$ in their longitudinal frame. The identity fails whenever $UV>0$. [The script](forms.py) expands all six independent field components.

This is one reason for keeping failures in the main argument. The new branch first recovered a curved scalar metric, then found an index contraction in another theory that made the same local readout possible. The two-rate test and the transverse stress test identify which additional measurements or constraints would matter.

[Einstein–Maxwell systems with Gowdy symmetry](https://arxiv.org/abs/0901.4000) provide related context for changes of variables between gravitational and matter equations. The derivations above use the particular two-field ansatz given here. [Replay](forms.txt) · [Formal scope](Checks.md)
