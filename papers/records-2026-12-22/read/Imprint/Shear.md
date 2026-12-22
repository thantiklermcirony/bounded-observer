[All studies](../../ORDER.md) · [Original source](../../collection/Imprint/Shear.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can moving markers do enough work at second order?

[Chapter guide](README.md) · [The quadratic source](../Structure/Twice.md) · [Earlier standing waves](../Population/Cost.md) · [Exact phase variables](../Selection/Attractor.md) · [Constant checks](../../collection/Imprint/shear.py) · [Output](../../collection/Imprint/shear.txt)

**The second-order conversion is weak even when the waves move at the start and add coherently.** Give the initial log-volume disturbance and marker speed a combined spatial rms of at most 0.1. Keep the first-order marker speed everywhere below 0.1 in light-speed units throughout the calculation. At redshift 0.61 the induced rms calibrated phase contrast is below **$7.9\times10^{-5}$** over all wavelengths and below **$3.0\times10^{-6}$** on the long waves used in the survey comparison. A geodesic expansion measurement in that band also stays small.

This extends the earlier standing-wave calculation to **any finite superposition of scalar marker waves**, with arbitrary initial displacements, velocities, spatial alignment and relative phases. There is no upper cutoff on the input degrees. No random-phase or Gaussian assumption enters. The bounds are on the quadratic response with a specified preparation, without a finite-amplitude remainder estimate. They do not limit first-order motion of the markers themselves or the direct effect of shear on photon paths.

## 1. What is being measured

Use [Chapter 28's solution](../Return-Field/Repair.md) with $m=10^{11}$, $A=0.00080594$, $C=0.00034124$, $s_0=a_0^{-2}=10^{-7}$, and $c_m=2$. Start at $Y=10600$, use $y=1+z$, $N=\log(Y/y)$ and the expanding root. Primes denote $d/dN$ and dots denote proper-time derivatives. Spatial norms use the round three-sphere with total measure one. Write $b_j=\sqrt{s_0 j(j+2)}$ for today's wavenumber in inverse ruler units and $k=b_j y$ for the physical wavenumber at the epoch in question.

Start an initially uniform geodesic congruence normal to the initial slice and follow its proper time. The first-order field is the pure marker mode of [Split](../Structure/Split.md) in these synchronous coordinates. The phase, normal phase speed and scalar expansion have zero first variation. Set their initial nonconstant second-order coefficients to zero as well. In what follows, second order means the coefficient of the square of the perturbation parameter, with no factorial. Remove spatial constants from the outputs. For the phase and scalar expansion coefficients $q,p,\vartheta$ define

$$
 \Delta_2=(vp-\dot v q)/e,\qquad \Theta_2=\vartheta/H,\qquad
 \mathcal J_2=-v\nabla_{\rm phys}q/e .
$$

Here $v=\dot\alpha$, $e=(v^2+m^2\sin^2\alpha)/2$. These are respectively the calibrated phase contrast of [Forced §2](../Structure/Forced.md), the change in local geodesic volume expansion in Hubble units, and the phase energy flux measured by the geodesics divided by background phase energy. The last follows directly from the scalar stress tensor and is regular even when $v=0$.

Define an equivalent longitudinal speed by reconstructing the gradient vector with divergence $\vartheta$ on the background slice. Its rms per output degree is $`\|\vartheta_j\|_2/k`$. This is a diagnostic of convergence or divergence of the congruence. The full local rate of change of pair separations includes the trace-free shear as well. A galaxy survey does not measure the trace alone.

### Results

Each entry bounds spatial rms for the specified 0.1 budgets. The long band means $`0<b_j\le30`$. The last two rows use only $2.5\le b_j\le30$, covering the [Chapter 33 comparison](../Origin/Stream.md) under its scale mapping. They use the same multiplication by $Y/y$ as that chapter to express motion in equivalent initial-speed units.

| Second-order measurement | $y=1.61$ | Today |
|---|---:|---:|
| Calibrated phase contrast, all degrees | $7.90\times10^{-5}$ | $1.27\times10^{-4}$ |
| Calibrated phase contrast, long band | $2.96\times10^{-6}$ | $4.78\times10^{-6}$ |
| Expansion change in Hubble units, all degrees | $9.93\times10^{-5}$ | $7.46\times10^{-5}$ |
| Expansion change in Hubble units, long band | $4.74\times10^{-6}$ | $3.57\times10^{-6}$ |
| Phase energy flux divided by energy, all degrees | $1.34\times10^{-6}$ | $1.18\times10^{-6}$ |
| Equivalent longitudinal speed, all degrees | $2.54\times10^{-4}$ | $2.20\times10^{-4}$ |
| Equivalent speed in initial units, survey band | $3.65\times10^{-4}$ | $5.09\times10^{-4}$ |
| If the calibrated potential alone drove the tracer law of Chapter 33, impulse in initial units | $2.69\times10^{-4}$ | $3.75\times10^{-4}$ |

The final two rows are different translations. The first uses the actual second-order scalar expansion. The second substitutes the calibrated potential into an assumed linear tracer law. Under either identification the numbers fall far short of the additional 1.28 or 2.34 required in [Stream §3](../Origin/Stream.md). A general second-order observation calculation can also involve motion of emitters, shear, selection, lensing and products of first-order distortions. The table supplies no exclusion of those effects.

## 2. Preparing moving markers without inserting matter fluctuations

For each input degree $n\ge2$ let $r_n$ be the full harmonic potential of the spatial marker displacement, including every orientation. Put $\ell_n=n(n+2)$. The log-volume coefficient and normalized rate are

$$
 M_n=-(\ell_n-3)r_n,\qquad Z_n=\dot M_n/(b_n y).
$$

One may prescribe both on the initial slice. To see the constraint issue, adapt [Forced §1](../Structure/Forced.md). Prescribe the first-order metric and marker displacement from Split. Choose the mixed extrinsic curvature with constant trace near $3H$ and trace-free part equal to the desired first-order shear times the family parameter, symmetrized and made trace-free with respect to the actual spatial metric. Keep phase and normal phase speed spatially uniform. The momentum constraint determines the normal derivative of the marker map by the invertible spatial differential of that map, as in [Initial §1](../Structure/Initial.md). Its first variation is the required moving-wave velocity since the linear constraints hold.

Allow a mean-zero conformal correction and a constant expansion adjustment. The squared trace-free part and squared normal marker speed both start at quadratic order. Thus the remaining scalar constraint has the same derivative $-4\Delta_h\delta\zeta+4H\delta\theta$ as in Forced. This is invertible on the stated mean-zero plus constant decomposition. The same implicit-function and finite-time continuation arguments supply a nearby family for each fixed smooth finite input. They give no common radius in amplitude for arbitrarily large degrees. Adding freely chosen inhomogeneous phase or expansion data at order two would add an independent solution to the bounds.

## 3. Controlling every interference term

Write $\nabla$ for the unit-sphere derivative. From [Twice §2](../Structure/Twice.md), the scaled normal map velocity, scaled shear and nonnegative quadratic source are

```math
 U=-\sum_n \frac{\nabla Z_n}{\sqrt{\ell_n}},\qquad
 T=\sum_n \frac{3(\nabla^2 Z_n)_{\rm TF}}{\sqrt{\ell_n}(\ell_n-3)},\qquad
 F=a^2 Q_2=2|U|^2+|T|^2 .
```

The physical velocity of a line of fixed marker labels has the opposite sign to $U$ to first order. Both have the same speed. Define the initial budget and the speed cap by

```math
 E_i=\sum_n(\|M_{ni}\|_2^2+\|Z_{ni}\|_2^2),\qquad
 v_*=\sup_{N,x}|U(N,x)| .
```

The marker equation gives $M_n'=(k_n/H)Z_n$ and $Z_n'=-2Z_n-(k_n/H)M_n$. By orthogonality the same instantaneous sum $E$ satisfies $`E'=-4\sum_n\|Z_n\|_2^2=-4\|U\|_2^2`$. This is a normalized wave budget.

To bound the square of the shear use the [sphere interpolation inequality, equation (1)](https://arxiv.org/pdf/1210.1853#page=1) at dimension three and exponent four on $|T|$. The gradient of the norm has magnitude at most $|\nabla T|$, by regularizing the norm at zeros. Commuting derivatives on the unit sphere gives $`\Delta(\nabla^2 Z_n)_{\rm TF}=-(\ell_n-6)(\nabla^2 Z_n)_{\rm TF}`$ for the rough Laplacian. Indeed the curvature correction to the Hessian of the Laplacian is $6\nabla^2 Z_n-2\gamma\Delta Z_n$. With the integrated trace-free Hessian norm from Twice,

```math
 \|T\|_4^2 \le \|T\|_2^2+\tfrac23\|\nabla T\|_2^2
 =\sum_n\left(4-\frac6{\ell_n-3}\right)\|Z_n\|_2^2
 \le4\|U\|_2^2 .
```

Let $\bar F$ be the spatial mean at each time. By $`\|U\|_4^2\le v_*\|U\|_2`$, Cauchy–Schwarz in time and the energy identity,

```math
 \boxed{\mathcal B=\int_0^{N_f}\|F-\bar F\|_2\,dN
 \le E_i+v_*\sqrt{N_f E_i}.} \tag{1}
```

This allows complete coherence between different degrees. With $E_i\le0.01$, $`v_*\le0.1`$ and $N_f\le\log10600<9.27$, $\mathcal B<0.0405$. One can instead use the time integral $`2\int\|U\|_4^2dN`$ in place of $`v_*\sqrt{N_f E_i}`$. Initial rms alone cannot justify a pointwise speed cap.

## 4. From a signed source to a response

Fix a nonconstant output harmonic with $\ell=j(j+2)$ and suppress the subscript. This includes the dipole. The synchronous phase and expansion equations in [Forced §2–3](../Structure/Forced.md) apply with $S=-F_j/\ell$ by the same signed projection as [Cost §3](../Population/Cost.md). Define

$$
 P=-(vp-\dot v q)/k^2,\qquad
 T_g=(\vartheta+3vq)/k^2,\qquad W_g=H T_g .
$$

The transformation $\widehat q=q+vT_g$, $\widehat p=p+\dot v T_g$ gives $\dot T_g=P+S$. Thus $W_g'=P+S-BW_g$ with $B=v^2/H^2$. This relation follows from the expansion equation. It does not postulate that $T_g$ is a tracer velocity potential.

For precision, write $s=m\sin\alpha$, $\omega=m\cos\alpha$, $J=v^2+s^2$, $R=J/H^2$, $K=k^2/H^2$, $\eta=H/\omega$, $f=v^2/J$, $g=vs/J$, $B=Rf$, $D=1+3g\eta$. Use the [Attractor transformation](../Selection/Attractor.md) on the hatted pair,

```math
 V=\frac{H(v\widehat q-s\widehat p/\omega)}{JD},\qquad
 d=\frac{K g\eta}{D},\qquad e_*=\frac{K\eta^2(1-f)}{D^2}\left(1+3f-\frac KR\right).
```

The exact forced system and two useful readings are

```math
 P'=-(1+d)P+BV,\qquad V'=(1+e_*)P+(-B+d)V+S,
 \tag{2}
```

$$
 q=\frac vH(V-W_g)-\frac{s K P}{\omega R D},\qquad
 \frac{\Theta_2}{K}=W_g-\frac{3B}{K}(V-W_g)+\frac{3g\eta}{D}P .
 \tag{3}
$$

The first identity in (3) follows by eliminating $\widehat p$ with $v\widehat p-\dot v\widehat q=-k^2P$. No division by $v$ occurs. All three variables $P,V,W_g$ start at zero. Study the response to an impulse of unit area in $`S\,dN`$ at any time. It starts $(P,V,W_g)=(0,1,1)$ and thereafter evolves freely.

The rest of the proof uses uniform operator bounds per such impulse. For a multiplier of magnitude at most $L$ on every degree considered, Parseval and the integral triangle inequality give an output rms at most $L\mathcal B$ after the factor $1/\ell$ in the drive has been included. This works for signed beats, including products of two very short waves that produce a long wave.

## 5. A bound without a wavelength cutoff

Write $H_d=\sqrt{Cy^3}$, $\xi=k^2/(mH_d)$. The variable $\xi$ decreases as $e^{-N/2}$. A wave can cross from $\xi\ge2$ to $\xi\le2$ only once. From [Bound §1](../Structure/Bound.md),

```math
 |J/(3H_d^2)-1|<4\cdot10^{-6},\quad
 0.89<R<3,\quad \eta<4.4\cdot10^{-7},\quad
 \omega/m>0.9999,\quad H/m,\ H_d/m<3\cdot10^{-7}.
```

### Lower frequencies, $\xi\le2$

Here $K\eta^2=k^2/\omega^2\le6.01\cdot10^{-7}$ and $`-2<e_*<2.5\cdot10^{-6}`$. The negative part is bounded by $\xi^2/(3\bigl(J/(3H_d^2)\bigr)(\omega/m)^2 D^2)$. To control the possibly large $d$, use [Attractor §3](../Selection/Attractor.md),

$$
 d=-\lambda f',\qquad \lambda=K\eta^2/(2D^2),\qquad
 |\lambda'|\le8.1\lambda .
$$

The derivative bound is independent of $k$. From any starting time $N_s$ in this range, $\lambda<3.01\cdot10^{-7}\exp[-2(N-N_s)]$. Integrating by parts gives $`|I|=|\int_{N_s}^N d\,dN|<2\cdot10^{-6}`$, including both endpoints. Transform to $(e^I P,e^{-I}V)$. The diagonal of the homogeneous matrix is now $(-1,-B)$, with off-diagonal entries $`B e^{2I},(1+e_*)e^{-2I}`$. The upper growth rate of the sum norm is the largest diagonal plus absolute off-diagonal column sum, bounded by

```math
 \max\{(1+2.5\cdot10^{-6})e^{4\cdot10^{-6}}-1,\ 3(e^{4\cdot10^{-6}}-1)\}.
```

Over fewer than ten e-folds, including the endpoint change of variables, the sum norm grows by a factor below **1.001**.

### Higher frequencies, $\xi\ge2$

The preceding variables can be badly scaled here. Instead put $\Omega=\sqrt{m^2+k^2}$, $X=(\Omega\widehat q,\widehat p)^t$, $u=(\Omega v,\dot v)^t$. The original proper-time equations of Forced give, between impulses,

```math
 \dot X=\begin{pmatrix}
 -Hk^2/\Omega^2 & \Omega\\
 -\Omega+(2s^2+3v^2)/\Omega & -3H
 \end{pmatrix}X+uP,\qquad
 P=\frac{(\dot v,-\Omega v)\cdot X}{\Omega k^2}.
```

The row in the numerator is perpendicular to $u$ and has the same length. Thus $|(u\cdot X)P|\le |u|^2|X|^2/(2\Omega k^2)$. Also $|u|\le(1+3H/\Omega)\Omega\sqrt J$. The symmetric part gives

$$
 \frac{d\log |X|}{dN}
 \le\frac{3J}{2H\Omega}+\frac{|u|^2}{2H\Omega k^2}
 \le 2\cdot10^{-6}+\frac{1.50002}{\xi}
 (1+\sqrt{3\cdot10^{-7}\xi}).
$$

At an impulse time $s$ the jump in $X$ is $u_s/H_s$. Integrate the rate to any later time still in the high range. The integrals of $\xi^{-1}$ and $\xi^{-1/2}$ are at most $2/\xi$ and $4/\sqrt\xi$ evaluated at that later time. The norm grows by less than 4.5, hence $|X|<7.8\Omega_s$. As $\xi_s/\xi\le\sqrt{10600}<103$, $\Omega_s/m\le1+0.0056\sqrt\xi$. Consequently

$$
 |P|\le\frac{1.000001\sqrt J}{k^2}|X|<7,\qquad
 |V|\le \frac{H|X|}{D\omega\sqrt J}<8.5\quad\text{at the crossing}.
$$

The $P$ bound holds throughout the high range, since $(1+0.0056\sqrt\xi)/\xi$ decreases. At a crossing the sum norm is below 15.5 and the subsequent factor is below 1.001. Therefore **$|P|<16$ for every output**, and **$|V|<16$ in its lower-frequency part**, even if the drive was at arbitrarily high frequency.

For $b_j\le30$ the impulse starts in the lower range. In addition to $|P|+|V|<1.001$, the sharper [signed source comparison](../Population/Cost.md) gives $|P|\le0.60009$. It compares a unit impulse with the cold first component, bounded by 0.6, and adds less than 0.00009 for the oscillatory corrections.

## 6. Motion and energy flow

A unit impulse gives

```math
 W_g(N)=H(N)/H_s+\int_{N_s}^N [H(N)/H(t)]P(t)\,dt
```

where $t$ in the integral denotes expansion time. The kernel is at most one and at most $`1.84\, e^{-3(N-t)/2}`$, so its integral is below 1.23. Thus $|W_g|\le20.68$ overall.

In the lower range write $Z=V-W_g$. By (2),

```math
 Z'=-BZ+e_*P+dV,\qquad
 (Z/K)'=(2-3B)(Z/K)+(e_*P+dV)/K .
```

The second propagator is $e^{2(N-t)}[H(N)/H(t)]^3\le6.3e^{-5(N-t)/2}$ with integral at most 2.52. Here $|d|/K<2.21\cdot10^{-7}$ and $`|e_*|/K<6.8\cdot10^{-7}`$. Either $Z$ starts at zero or the mode entered the lower range at $K>3.5\cdot10^6$, with $|Z|<37$. Hence

$$
 |Z/K| < 6.3(37)/(3.5\cdot10^6)+2.52(16)(9.01\cdot10^{-7}) <0.00011 .
$$

In the high range $K>3.5\cdot10^6$ throughout. Use $q=\widehat q-vT_g$, $|\widehat q|\le |X|/\Omega$ and $\Omega_s/\Omega\le Y$. Then

$$
 |\Theta_2/K|\le |W_g|+\frac{3\sqrt3(7.8)Y+9|W_g|}{K}<21 .
$$

Equation (3) gives the same bound in the lower range.

**Sharper motion bound for $b_j\le30$.** Here $`|e_*|/K<1.3\cdot10^{-11}`$, giving $|Z/K|<6\cdot10^{-7}$ by the same argument. We also have $|Z|<10^{-9}$. Indeed integrate $Z'$ against the first kernel above. Use $`|e_*|\le9\cdot10^{-10}e^{-N}`$ from Attractor. Integrate the $dV$ term by parts with $d=-\lambda f'$, $\lambda\le5.2\cdot10^{-12}e^{-2N}$. The kernel derivative in the integration variable is at most 3 and $|V'|\le6.01(1.001)$. Including both endpoints costs at most

$$
 1.001\left[9\cdot10^{-10}+
 5.2\cdot10^{-12}(2+(8.1+6.01+3)/2)\right]<10^{-9}.
$$

Thus $|W_g|<1.001+10^{-9}$ and $|\Theta_2/K|<1.002$ in this band.

### Converting the impulse bounds

Let $L_P,L_\theta$ denote the bounds on $|P|,|\Theta_2/K|$. The contrasts include $1/\ell$ from the drive and $k^2=\ell s_0 y^2$. Thus on any chosen collection of nonconstant outputs,

```math
 \|\Delta_2\|_2\le L_P\frac{2s_0}{3Cy(1-4\cdot10^{-6})}\mathcal B,\qquad
 \|\Theta_2\|_2\le L_\theta\frac{s_0 y^2}{H^2}\mathcal B .
```

To obtain the equivalent speed replace $s_0 y^2/H^2$ by $s_0 y/(b_j H)$ in the expansion bound. For all wavelengths take the larger coefficient from $L_\theta=1.002$ at the smallest nonconstant wavenumber $\sqrt{3s_0}$ and $L_\theta=21$ above 30. On the survey band the corresponding initial-speed coefficient is $1.002 Ys_0/(2.5H)$. Substitution of $P$ alone into the [Stream impulse](../Origin/Stream.md) instead gives $0.60009(1.23)Ys_0/(2.5H)$. These are bounds per unit $\mathcal B$.

For the flux the same speed factor $s_0 y/(b_j H)$ multiplies a different dimensionless coefficient. From (3) this coefficient is bounded by

$$
 \frac{2}{R}\left(B|Z|+|dP|\right).
$$

At the two observation times $|d|\le900 y^2/(2H\omega D)$ for $b_j\le30$, giving a coefficient below $3.5\cdot10^{-7}$. Above 30 but with $\xi\le2$, use $|Z|<37$, $|P|<16$, $|d|\le1.001$ to obtain 287. If $\xi\ge2$, bound $k|vq|/e$ directly using $q=\widehat q-vT_g$. The coefficient is below $2(7.8)Y/\sqrt{0.89}+2(20.68)<176000$, but $b_j>50000$ there at either observation epoch. Maximizing the three ratios gives the flux row in the table.

The geometric and wave evolution estimates above are analytical. Run `python shear.py` with assertions enabled for the rational numerical inequalities, including [bounds per unit source](../../collection/Imprint/shear.txt) for other choices of initial energy and speed cap. Only the Python standard library is needed.
