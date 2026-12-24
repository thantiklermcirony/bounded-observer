[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R120/Record/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# A record changes while the geometry expands

**R120 · An internal scattering experiment in a homogeneous universe**

[One volume scan](Sweep.md) · [Reconstructing the incident state](Inverse.md) · [Calculations](../../../../papers/records-2026-12-25/Inside-R120/Record/check.py) · [Output](../../../../papers/records-2026-12-25/Inside-R120/Record/check.txt) · [Lean algebra](../../../../papers/records-2026-12-25/Inside-R120/Record/Clock.lean) · [Dependencies](../../../../papers/records-2026-12-25/Inside-R120/Record/Clock-log.txt)

Two pairs of compact fields begin in a common blank state. The interaction changes both parity records. Here we follow the entire packet as the geometry expands, including the time needed to write the records. A shift of the coupling relative to the packet gives a second use of the same apparatus. **One binary probability measured across a range of settings is enough to recover how fast the scalar moves relative to the geometry.** In an ideal complete scan it reveals the coherences of the incident state as well.

## 1. A clock that survives a reflection

Take $\hbar=1$ and a homogeneous flat three-torus of coordinate volume one. The topology and truncation are assumptions. Let $a$ be the scale factor, $V=a^3$ the volume, $N$ the lapse and $\kappa>0$ the Einstein coupling. Use

```math
 x=\sqrt{\frac{2}{3\kappa}}\log(V/V_*),\qquad p_x=\sqrt{\frac{3\kappa}{2}}V p_V.
```

The kinetic Lagrangian $-3a\dot a^2/(\kappa N)$ gives the gravitational constraint term $-\kappa p_a^2/(12a)=-p_x^2/(2V)$. Homogeneous kinetic matter carries the same factor $1/(2V)$. Quantize the constraint multiplied by $2V$, with flat ordering in $x$. In the selected angular sector the equation is $p_x^2=H$ with
$$
 H=-\partial_r^2+b^2+W(r-R)\Pi,\qquad
 \Pi=|-\rangle\langle-|,\quad |\pm\rangle=(|00\rangle\pm |11\rangle)/\sqrt2.
$$
Here $r$ is the homogeneous scalar, $b^2$ includes the angular kinetic energy and the two labels refer to calibrated angular parities. A basis phase can interchange the sign convention.

Assume $H>0$ with $W$ bounded and real. Bounded perturbation gives self-adjointness on the second-derivative domain. At positive lapse $dx/dt=-Np_x/V$ classically. Choose $p_x=-\sqrt H$ on the expanding branch and use the $L^2(dr)$ channel norm at fixed $x$. This gives $`i\partial_x\Psi=\sqrt H\,\Psi`$. The reduced quantization and observables are choices. For prior work with a volume clock see [Husain and Qureshi](https://arxiv.org/abs/1508.07664).

The scalar can reverse on reflection. The expanding volume is still a useful relational time. For incidence in $00$, let $t(p)$ and $s(p)$ be the affected channel's transmission and reflection amplitudes relative to freely propagated waves of scalar momentum $p>0$. Both asymptotic channels have frequency $\omega(p)=\sqrt{p^2+b^2}$. For a normalized incident amplitude $f(p)$ supported away from zero, integrate the following entries against $|f|^2dp$.

| Outgoing record | Transmission | Reflection |
|---|---:|---:|
| $00$ | $\lvert1+t\rvert^2/4$ | $\lvert s\rvert^2/4$ |
| $11$ | $\lvert1-t\rvert^2/4$ | $\lvert s\rvert^2/4$ |

The unaffected channel transmits freely. Both reflected records count. Conservation of the scalar Wronskian gives $|t|^2+|s|^2=1$. The channels have equal speed at the same momentum. The outgoing right and left packets separate at late $x$ by the opposite signs of their group velocities. These statements assume scattering preparation with no bound component.

## 2. Exact evolution of the packet

Take
$$
 W(u)=-2\lambda^2\mathrm{sech}^2(\lambda u),\qquad
 b^2>2\lambda^2,\quad\lambda>0,\qquad h(u)=\tfrac12(1+\tanh(\lambda u)).
$$
The affected mode with unit incident amplitude is
$$
 e^{ipr}\frac{p+i\lambda\tanh(\lambda(r-R))}{p-i\lambda}.
$$
Thus $s=0$ and $t=(p+i\lambda)/(p-i\lambda)$. Put $D=-i\partial_r+i\lambda\tanh(\lambda(r-R))$. Direct multiplication gives $D^\dagger D=-\partial_r^2+\lambda^2$ and $DD^\dagger=-\partial_r^2+\lambda^2+W$. Consequently $D(-i\partial_r-i\lambda)^{-1}$ is an isometry intertwining the free and affected operators. It excludes the localized mode in $\ker D^\dagger$. The scattering packet has norm one on every volume slice.

Write

```math
 F_x[u]\,(r)=\frac1{\sqrt{2\pi}}\int_0^\infty u(p)e^{ipr-i\omega(p)x}\,dp,
 \qquad m(p)=\frac{-i\lambda}{p-i\lambda},\quad g=mf,\quad z=\|g\|^2 .
```

Combining the two channels gives

```math
 \Psi_{11}=h(r-R)F_x[g]\,(r),\qquad \Psi_{00}=F_x[f]\,(r)-\Psi_{11}.
```

The labels agree at every $x$ in this ideal two-channel sector. They supply just one binary trial. Their flag probability is

```math
 \boxed{P(x,R)=\int h(r-R)^2 |F_x[g]\,(r)|^2\,dr.} \tag{1}
```

For fixed finite $R$ the early limit is zero and the late limit is

```math
 z=\int\frac{\lambda^2}{p^2+\lambda^2}|f(p)|^2\,dp .
```

For smooth compact packets above zero, integrate the Fourier integral by parts in $p$ on the left of any fixed $r_0$ at late $x$. The phase derivative has magnitude at least $xv_- -r$ with $v_-=\min p/\omega>0$. One integration bounds the amplitude up to fixed constants by $(xv_- -r)^{-1}+x(xv_- -r)^{-2}$. Its squared integral on that half-line tends to zero. The opposite half-line works at early $x$. Apply the limits of $h$, then density in $L^2$ for general packets. This proof permits nonmonotone approach to the limit. The records settle while the full state continues evolving.

## 3. Reading a motion from binary probabilities

Move $R$ relative to the incoming packet while keeping the same profile. Equivalently translate the prepared scalar packet relative to a fixed coupling. Moving the coordinate origin and the packet together changes nothing.

Put $w(u)=(h^2)'(u)=4\lambda h^2(1-h)$, a density of mass one. Equation (1) gives

```math
 M(x,R)=-\partial_R P(x,R)=\int w(r-R)|F_x[g]\,(r)|^2\,dr .
```

Thus $M(x,\cdot)/z$ is a probability density. Its random coordinate is distributed as $r-U$ with $r$ drawn from $|F_x[g]|^2/z$ and $U$ independently from $w$. This statement concerns scan statistics and assumes no underlying particle path. A substitution $y=h(U)$ gives $\mathbb E U=1/(2\lambda)$ and $\mathbb E U^2=\pi^2/(12\lambda^2)$. The [Fourier multiplier](Inverse.md) gives the same moments.

Assume the zero extension of $g$ has square-integrable first derivative. Position acts by $i\partial_p$ in momentum space. With $v=p/\omega$,

```math
 \frac1z\int R M(x,R)dR
   =\frac1z\int \bar g\,i g'\,dp-\frac1{2\lambda}+x\,\bar v,\qquad
 \bar v=\frac1z\int v|g|^2\,dp .
```

The difference of means gives, for $X>0$,

```math
 \boxed{\bar v=\frac{\int_{\mathbb R}\{P(X,R)-P(-X,R)\}\,dR}{2Xz}.} \tag{2}
```

Indeed $P/z$ is the survival function of the scan coordinate and the difference of two such functions integrates to the difference of their means. This avoids numerical differentiation. The velocity is the scalar displacement per unit log-volume coordinate in the **filtered** distribution $|g|^2/z$. An absolute expansion rate in proper time would require further information.

Alternatively hold two centers $R,R+D$ fixed with $D>0$. Plancherel in $x$ gives $`\int |F_x[g]\,(r)|^2dx=\int |g|^2/v\,dp`$ because $\omega$ is increasing in positive $p$. The weight difference $h^2(r-R)-h^2(r-R-D)$ is nonnegative and integrates to $D$. Hence

```math
 \int_{\mathbb R}\{P(x,R)-P(x,R+D)\}\,dx
    = D \int |g|^2/v\,dp . \tag{3}
```

Dividing (3) by $Dz$ gives the mean inverse velocity. The product with (2) is at least one by Cauchy–Schwarz, strictly above one for nonzero velocity spread. Both identities are independent of incident spectral phase.

These comparisons require repeated preparations, calibrated axes and access to the parities at specified volumes. No simultaneous measurements on one packet are assumed. The model realizes the writing process. It does not give an observer an independent tape of global volumes or an ability to repeat universes.

## 4. Finite error guarantees

For packet calibration set $\lambda=1,b=2$. Take the real incident amplitude
$$
 f(p)=\delta^{-1/2}\cos\big(\pi(p-p_0)/(2\delta)\big)
 \quad\text{on }[p_0-\delta,p_0+\delta],\qquad f=0\text{ elsewhere}.
$$
The two preparations $p_0=1/2,\delta=1/10$ and $p_0=2,\delta=2/5$ are related by scaling scalar momentum fourfold with a fixed instrument. Their entire gravitational frequencies $\sqrt{p^2+b^2}$ do **not** scale fourfold. The fixed compact sector is part of the physical resource. Every preparation has finite momentum and finite spread in the scalar. The packet lacks a strict spatial cutoff.

Here are the bounds used in the [calculation](../../../../papers/records-2026-12-25/Inside-R120/Record/check.py). Define
$$
 z_-=\frac1{1+(p_0+\delta)^2},\quad z_+=\frac1{1+(p_0-\delta)^2},
 \quad Q=\frac{\pi/(2\delta)+1}{\sqrt{z_-}}+1 .
$$
Then $z_-\le z\le z_+$. Since $|m|\le1,\ |m'|\le1$ and $`\|f'\|_2=\pi/(2\delta)`$, the root mean square of the scan coordinate at $x=0$ is at most $Q$ by the triangle inequality and $\sqrt{\mathbb E U^2}<1$. Let $v_-,v_+$ be the endpoint speeds, $v_c=(v_++v_-)/2$, and $\Delta v=(v_+-v_-)/2$. At any $x$,
$$
 \sqrt{\mathbb E_x[(R-xv_c)^2]}\ \le Q+|x|\Delta v .
$$
Apply $i\partial_p-xv_c$ to $e^{-i\omega x}g$ and use the triangle inequality as before. For $X>0$ and $e=[(Q+X\Delta v)/(Xv_c)]^2$ the wrong side of zero has mass at most $e$, so
$$
 P(-X,0)\le z_+e,\qquad
 z(1-e)\le P(X,0)\le z_+ .
$$

| $p_0$ | Rigorous early upper at $x=-400$ | Rigorous late interval at $x=400$ | Numerical late | Numerical plateau | Numerical $\bar v$ |
|---:|---:|---:|---:|---:|---:|
| 0.5 | 0.140 | 0.610 to 0.863 | 0.79954327 | 0.79983112 | 0.24195459 |
| 2.0 | 0.007 | 0.144 to 0.281 | 0.20185385 | 0.20185390 | 0.70272118 |

The exact bound uses rational enclosures of square roots and $\pi<22/7$. The displayed intervals are rounded outward. For the two specified hypotheses, choose the lower-momentum preparation at **45 or more flags out of 100** independent readings at $x=400,R=0$. Monotonicity of binomial tails and the bounds 0.610 and 0.281 give error below 0.00043 for the lower preparation and below 0.00024 for the higher. These are conditional operating characteristics of an ideal test. Independent preparations and all resources to realize them remain assumptions. No counts from nature were used.

### An angle reading without a parity projector

In the first harmonic realization let $\chi$ denote one of the relative angles. Its two normalized angular densities are $(1+\cos(2\chi))/(2\pi)$ and $(1-\cos(2\chi))/(2\pi)$. The other pair of angles is orthogonal between branches and removes the cross term in this marginal. Thus one can instead ask only whether $\cos(2\chi)<0$. Integrating the two arcs gives
$$
 \Pr[\cos(2\chi)<0]=\tfrac12+\frac{2P(x,R)-1}{\pi}.
$$
This loses discrimination. The two late probabilities are bounded below by 0.570 for the lower momentum and above by 0.361 for the higher momentum respectively. With **200** independent calibrated angle readings, choose the lower momentum at **93 or more** events. The respective errors are below 0.00114 and 0.00161. This version needs a relative angle readout with a fixed bin boundary. The two angle samples on one trial cannot be counted as independent repetitions.

### A finite measurement of the drift

A finite scan also bounds (2). Use $X=100$ and approximate the numerator on $[-B,B]$, $B=512$, by midpoint bins of width $d=1/2$. Replace $z$ by $P(0,-B)$. Each monotone probability has variation at most $z$, so the unnormalized integration error on that interval is at most $2dz$. Omitted tails for either survival function, measured against the unit step and normalized, contribute at most

```math
 \mathbb E_x[(|R|-B)_+]\le \frac{\mathbb E_x R^2}{4B}
     \le\frac{(Q+Xv_+)^2}{4B}.
```

Here $4B(t-B)\le t^2$. The relative error in the denominator is at most $\rho=Q^2/B^2$ by the same second moment at zero. Combining the two tails and using $\bar v\le1$ gives an error at most
$$
 \frac{(Q+Xv_+)^2/(4BX)+d/X+\rho}{1-\rho} .
$$
This is below 0.019 and 0.046 in the two rows. Even the full support bounds on velocity then put the two estimated values below 0.31 and above 0.57 respectively. This particular estimate assumes exact probabilities at finitely many settings. For simultaneous absolute probability errors $\le\epsilon$ add $2B\epsilon/(Xz_-)+\epsilon/z_-$ to the numerator and subtract $\epsilon/z_-$ from the denominator when the latter stays positive.

## 5. The costs remaining

* A finite interval in $x$ can correspond to an enormous growth factor $`V_2/V_1=\exp[\sqrt{3\kappa/2}\,(x_2-x_1)]`$. No practical laboratory duration follows from these dimensionless values.
* The replacements $f(p)\mapsto e^{i\omega(p)s}f(p)$ preserve all momentum populations and shift the encounter by $s$ in $x$. Thus a promised spectral range alone cannot guarantee writing by any fixed finite deadline. The finite bounds use the specified launch phase and localization.
* Equal parity labels give redundant outcomes. A coherent superposition of the two possibilities is still allowed. Neither irreversible decoherence nor a unique subjective outcome follows. The calculation assumes the indicated angular parity is accessible.
* The compact period, kinetic scale, chosen profile and factor ordering are physical inputs. The calculations probe that setup within a homogeneous model. The [reconstruction result](Inverse.md) describes exactly what additional information a family of such settings could recover.
