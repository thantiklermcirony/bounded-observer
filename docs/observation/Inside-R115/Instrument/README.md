[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R115/Instrument/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# A local record of one direction as well as volume

[R115](../README.md) · [History transform](../../Inside-R114/History/README.md) · [Material action](../../Inside-R113/Material/README.md) · [Register readout](../../Inside-R113/Read/README.md) · [Exact checks](../../../../papers/observation-2026-12-24/Inside-R115/Instrument/check.py) · [Results](../../../../papers/observation-2026-12-24/Inside-R115/Instrument/results.txt)

**Result.** A material can record a directional stretch while keeping exactly the same mean stress as its volume clocks. This requires a calibrated material direction. A split based solely on that direction has a negative shear stiffness for some individual occupations. A second construction uses two existing scalar fields to avoid that defect in the local principal equations. It has a shorter guaranteed observation window.

Both constructions use classical fields and a gravitational source given by the expectation of the material stress. They apply when an isotropic energy law is unknown provided it contains the stated active clock contribution, or permits the displayed rates to be carved out with an admissible isotropic remainder. An arbitrary unknown medium need not implement these clocks.

## 1. What the material can sense

Use proper time $t$, regular comoving labels $A^I$, their conserved number current density $`\mathcal J^\mu=\sqrt{-g}\,n v^\mu`$ and the local density argument $`s=-\log(n/n_*)`$. The reference label $A^1$ is calibrated to the initial $x$ direction. Define

```math
\mathcal B^{11}=g^{\mu\nu}\partial_\mu A^1\partial_\nu A^1,\qquad
h=-\tfrac12\log(\mathcal B^{11}/\mathcal B^{11}_*),\qquad
e^\mu=\nabla^\mu A^1/\sqrt{\mathcal B^{11}}.
```

The label is advected, so $e$ is a unit spatial vector in the material frame. With $A^1=x$ on the diagonal homogeneous metric, $\mathcal B^{11}=a^{-2}$, $s=\log(V/6)$ and $h=\log(a/a_0)$ with $a_0=2$. In a tilted spatial metric this measures the spacing of the label planes. That can differ from the length of the coordinate tangent.

Use the normalized internal state action of R113,

```math
\int d^4x\,\left[\frac i2\mathcal J^\mu
(\psi^\dagger\partial_\mu\psi-\partial_\mu\psi^\dagger\psi)
-\sqrt{-g}\,n\langle\mathcal H\rangle\right].
```

The number three-form on label space and the chosen covector there are supplied material data. At fixed labels the metric variations of $s,h$ are respectively $\tfrac12(g^{\mu\nu}+v^\mu v^\nu)\delta g_{\mu\nu}$ and $\tfrac12 e^\mu e^\nu\delta g_{\mu\nu}$. Thus for a Hamiltonian depending on these two scalars,
$$
T^{\mu\nu}=n\langle\mathcal H\rangle v^\mu v^\nu
-n\langle\mathcal H_s\rangle(g^{\mu\nu}+v^\mu v^\nu)
-n\langle\mathcal H_h\rangle e^\mu e^\nu .
$$
The derivatives hold the state fixed. The term containing $\mathcal J^\mu$ is metric independent at fixed labels. The Schrödinger equation evolves along $v^\mu$. On it, diffeomorphism invariance identifies the divergence of the stress with the label equations times their gradients. The three independent gradients allow those equations to be checked by conservation. For the balanced homogeneous states below, the original comoving solution satisfies $\dot\rho+(\rho+p)\dot V/V=0$ and zero spatial pressure gradient. If additional fields enter the Hamiltonian, their variations must be included in the total conservation equation as well.

## 2. Direct split and exact observations

Keep the first rate $`f_1=(1-s/0.05)_+^2`$. Put $W=0.115$ and $`0=u_0<u_1<\cdots<u_m=W`$. Use $`b_i(s)=(u_i-s)_+^2`$ for $i\ge1$, $b_0\equiv0$ and $g_i=(b_i-b_{i-1})/W^2$. Choose a smooth odd function $f$ equal to the identity for $|h|\le1/5$ with $|f|\le1/2$. Integrating a smooth even cutoff equal to one through $1/5$ and zero beyond $1/2$ gives an example. Equip the two ladders for each cell with rates
$$
g_{i,\pm}(s,h)=\tfrac12g_i(s)[1\pm f(h)] .
$$
Give each number operator $N$ spectrum $0,\ldots,D-1$, with generator $2\pi N$ times its rate. Keep the original **total** positive rest offset per active element and share it across registers. Prepare symmetric level probabilities so every mean is $(D-1)/2$. The number operators commute at all times. In the R113 normalization the active coordinate number density is $\mu B/[\pi(D-1)]$ and the shared rest offset is $\pi(D-1)(1-2B)/B$, with $\mu=10^{-3}$, $B=1/4096$. The sum of the rates is identically $`f_1+(1-s/W)_+^2`$, and the means are constant. Therefore the directional stress vanishes and the mean energy, pressure and variations with respect to the metric and labels coincide with those of the original clocks. The identity holds off the chosen axis too. It uses no knowledge of the unknown isotropic remainder.

After crossing the last threshold and staying beyond it, every register retains its phase. Their finite Fourier labels estimate $`Q_{i,\pm}=\int g_{i,\pm}\,dt`$ modulo one. Assume monotone expansion and the unambiguous phase range of the calibrated clocks. Write $r(s)=dt/ds=1/\theta$ and $m_h(s)=r(s)f(h(s))$. The two measured cumulative functions are

```math
\begin{aligned}
H(u_j)&=W^2\sum_{i\le j}(Q_{i,+}+Q_{i,-})
       =\int_0^{u_j}(u_j-s)^2r(s)\,ds,\\
J(u_j)&=W^2\sum_{i\le j}(Q_{i,+}-Q_{i,-})
       =\int_0^{u_j}(u_j-s)^2m_h(s)\,ds.
\end{aligned}
```

On continuous traces, ideal dense data give $t=H''/2$, $r=H'''/2$ and $f(h)=J'''/H'''$. For expanding axes $0\le h\le s\le W$, so the last ratio is $h$. Composing with the inverse of $t(s)$ gives **both $s(t)$ and $h(t)$**. The derivatives use $d/dt=r^{-1}d/ds$. For instance $\dot h(0)=m_h'(0)/r(0)^2$. A finite design observes only the stated marks. Loss of monotonicity, a saturated response or an unresolved phase wrap can invalidate the inversion.

### Finite resolution on the whole interval

Assume the expansion bounds of [History](../../Inside-R114/History/README.md), $1/0.484\le r\le2.33$, $0\le r'\le r$, and $0\le h'\le1$. These are extra conditions if the isotropic law is arbitrary. With 92 equal cells of width $d=1/800$ and per-label error $\delta=10^{-10}$, the third forward differences of $H,J$ divided by $2d^3$ each have noise at most $e=4W^2\delta/d^3$. This follows by collecting the three successive cell sums or differences with weights $1,-2,1$. Without noise these are averages of $r,m_h$ over three cells, with the distribution of the sum of three independent uniform locations of width $d$.

At each requested point use the nearest three-cell centre. The ideal ratio is the $r$-weighted average of $h$. The mean absolute distance from the requested point is at most $3d/2$ before weighting, by convexity in the requested point and evaluation at the two ends. Weighting increases the bound by at most $e^{3d}$ since $|(\log r)'|\le1$. Taking the ratio after adding the two errors gives

```math
|\widehat h-h|\le e^{3d}\,3d/2+(1+W)e/(1/0.484-e)<0.00336 .
```

Clip the inverse expansion estimate to its allowed range. The relative error in $\theta$ is at most $0.484(2.33\cdot3d/2+e)<0.00343$. With 185 shaped 36-bit registers, including the first clock, the joint failure probability is below $2.78\cdot10^{-9}$ by the R113 packet bound.

### Launch derivatives under a stronger hypothesis

Each channel inherits the one-sided estimates of History with **twice** the single-register phase error. Here is a sufficient higher-resolution example. Require analytic continuations with $|r|,|m_h|\le2.23$ on $`|s|<R=1/1712`$. Only the germ of $f(h)=h$ is needed. The calibrated [R114 analytic box](../../Inside-R114/History/README.md) with wave numbers bounded by 107 is an example since $h(0)=0$, $|h'|=|H_a/\theta|<0.327/0.45$ there. A different material requires its own justification.

Place $n=36$ marks at $Ri/(100n)$ followed by $W$. Use 75 registers of 384 bits each. The R113 packet scaled by $2^{348}$ gives $\delta=10^{-10}/2^{348}$, including a systematic phase allowance of $2.5\cdot10^{-11}/2^{348}$. Repeat the polynomial interpolation of History on $3H(s)/s^3$ and $3J(s)/s^3$. On $|s|=\rho=R/200$ the common error bound is

```math
E=\frac{2.23}{1-1/200}\,66^{-n}
 +6 W^2\delta(100n/R)^3\frac{(3n)^{n-1}}{(n-1)!}.
```

In series in $z=s/\rho$, multiply the $`j`$th interpolated coefficient by $\binom{j+3}3$ to recover the coefficient of $r$ or $m_h$. By Cauchy's bound, the norm of either error through degree seven, summing absolute coefficients, is at most $`e_*=\binom{11}{4}E`$. This norm is submultiplicative with truncation. The nonconstant parts are bounded by $`2.23/(199)+e_*<0.012`$. The constant of $r$ stays above two, and $m_h(0)=0$ is known. Thus $1/r$ has norm below $0.51$ and error at most $`0.51^2 e_*`$ by the reciprocal difference identity.

For derivative order $k\le7$ start with $s=\rho z$ or $h=m_h/r$, truncated to degree $k$. Their common norm and error bounds are $M=0.012$ and $`E_0=0.51e_*+0.51^2e_*\cdot0.012`$. Apply $r^{-1}d/dz$ repeatedly. At degree $j$ update the two bounds simultaneously to $j(0.51M)$ and $`j(0.51E_0+0.51^2e_*M)`$ and reduce the degree by one. Divide the final bound by $\rho^k$. The [script](../../../../papers/observation-2026-12-24/Inside-R115/Instrument/check.py) gives absolute error below $3\cdot10^{-22}$ for all first through seventh proper-time derivatives of both traces, with joint failure below $1.13\cdot10^{-9}$. This is a conditional precision calculation with exceptionally large energy, density and calibration costs.

## 3. A shear instability hidden by mean cancellation

Freeze the occupations of a particular direct split. Its directional contribution per element is $\pi g_i(n_+-n_-)f(h)$. Work in an orthonormal rest frame with the label normal along $x$. Apply the rank-one shear $I+\alpha e_x\otimes e_y$. Its determinant is one, while the covector normal transforms to $e_x-\alpha e_y$. Consequently $s$ stays fixed and
$$
h(\alpha)=h(0)-\tfrac12\log(1+\alpha^2).
$$
On the active linear part, the second derivative of the energy in this shear is $-\pi g_i(n_+-n_-)$. One sign of occupation imbalance therefore has negative stiffness. A pure volume energy has no stiffness in this direction to compensate. This issue survives arbitrarily weak nonzero coupling. More generally if a positive weighted average of branch energies is constant along that shear, nonnegative curvature in every occupied branch would force every branch curvature to vanish there.

Thus the balanced solution is compatible with a fluid in expectation. It provides no general microscopic stability theorem. Loading the same level on both ladders in every component would also eliminate the relative phase signal.

## 4. Using an independently stiff direction instead

There is a way to remove this particular negative modulus. It uses extra physical structure already present in the [kinetic field model](../../Inside-R112/Equations/README.md). Take the winding scalar $Z=x$ with positive kinetic coefficient $C=1/5$ and the monotone scalar $Y$ with $\dot Y=q/(Ve^{-\phi})$, $q=1/\sqrt{96}$. Calibrate
$$
y=Y-Y(0),\qquad \chi=4g^{\mu\nu}\partial_\mu Z\partial_\nu Z .
$$
In the stated background $\chi=e^{-2h}$. The field $Z$ is independent of the material labels in the action. The added terms must be varied with respect to both $Z$ and $Y$.

Keep the volume-only split of $f_2$ from History. Spend the first rate $f_1$ on $2m$ paired measurements indexed by $\ell=0,1$ and $1\le i\le m$. Set $U=0.0024$, $y_i=iU/m$, $\omega=1/(2m)$, $\gamma=1/32$ and

```math
\begin{aligned}
\psi_i(y)&=(y_i-y)_+^2/U^2,\qquad D_0=1,\quad D_1=\chi,\\
a_{\ell i,\pm}&=\frac{\omega}{2}
 \big[f_1(s)\pm\gamma e^s c(s)\psi_i(y)D_\ell\big].
\end{aligned}
```

Extend $\psi_i,D_1$ away from the operating range by smooth saturation of their values, agreeing on $[0,1]$ and bounded in magnitude by two. At a gate end $\psi_i$ is continuously differentiable. Use a smooth cutoff $0\le c\le1$, equal to one through $s=0.025$ and zero from $s=0.03$. These choices keep the rates nonnegative since $`4\gamma e^{0.03}<f_1(0.03)`$. Their sum is $f_1$. Balanced means cancel the extra variations in the metric, labels and both scalar fields.

To separate the cutoff from the actual measurement, require the calibrated launch values and $|\dot\phi|\le2\theta/3$ as in the reference model. While $0\le s\le0.025$,
$$
(q/2)e^{-5s/3}\le\dot y\le(q/2)e^{-s/3},\quad
0.048<\dot y<0.052,\quad dy/ds>0.1 .
$$
The last bound follows from the first lower bound and $\theta<0.484$. Therefore $y>U$ before the cutoff starts changing. No gate reopens along this monotone solution.

### Why the negative stiffness disappears in the operating region

The directional factor $e^s$ is essential. The action density contains $`n e^s=n_*`$. In the region where a contrast is active the cutoff is constant and the $Z$ response is affine in $\chi$. At fixed uniform occupations define $\Delta_{\ell i}=(\langle N_{\ell i,+}\rangle-\langle N_{\ell i,-}\rangle)/(D-1)$. These differences have magnitude at most one. For the R113 active density $`n_*=\mu B/[6\pi(D-1)]`$, the extra Lagrangian per proper volume is exactly
$$
-\frac{\mu B\gamma}{6}\sum_{\ell,i}\omega\Delta_{\ell i}\psi_i(y)D_\ell .
$$
Here $B=1/4096$ is the active load. The variation of this contribution belongs in the field and metric equations. A Hamiltonian conditional on field derivatives is being used in a material action, so its eigenvalue alone is not the total field energy. The term for $\ell=0$ is a potential. The other changes the kinetic coefficient of $Z$ by
$$
\Delta C=\frac{8\mu B\gamma}{6}\sum_i\omega\Delta_{1i}\psi_i(y).
$$
There is **no mixed density and scalar derivative term**. The directional interaction has no dependence on the material strain in this region, even for an imbalanced occupation. Its energy is carried by the scalar sector. Where the cutoff changes the contrasts are already zero in a neighbourhood of the stated trajectory. Outside this neighbourhood the argument need not apply.

For $\mu=10^{-3}$, $B=1/4096$, the relative shift $|\Delta C|/C<10^{-7}$. The scalar principal calculation in the linked field model remains positive at these background states for every frozen imbalance. In its notation only $\beta= \eta P^2W_{\rm wave}/C$ changes in the normalized two-by-two tests. Given $\rho_0\le0.04$, $\theta_0<0.484$ and the reference expansion bounds, the earlier $M\le60\rho_0\theta_0^2/\kappa<0.375$. Thus $\alpha+\gamma_{\rm wave}<0.375$ and $\alpha+\beta+3\alpha\beta$ remains below $0.98$ even after dividing its earlier bound by $1-10^{-7}$. The positive velocity block also persists. At fixed homogeneous occupations the phase term in the action reduces locally to conserved currents times phase gradients, hence to a boundary term under label variation. The remaining fluid sees only ordinary volume gates and no negative shear term. This last speed argument assumes that the volume sector itself is admissible. This is a local principal check. It excludes neither lower-order instabilities nor degeneracy in advected modes, and it does not follow different polarized solutions through the cutoff or prove a microscopic material exists.

### What the second instrument measures

Take the measured plus-minus difference divided by $\omega\gamma/U^2$. It gives

```math
K_\ell(y_i)=\int_0^{y_i}(y_i-y)^2 e^{s(y)}\frac{dt}{dy} D_\ell(y)\,dy .
```

Consequently $h=-\tfrac12\log(K_1'''/K_0''')$. The time alignment has its own observation,

```math
K_0''(y)/2=\int_0^{s(y)}e^v r(v)\,dv .
```

The right side increases strictly and is known from the volume-only readings. No external map of $Y$ versus time is required.

For example use 92 volume cells, $m=32$ and 220 shaped 52-bit registers. Let $d_y=U/m$, $\delta=10^{-10}/2^{16}$, $N=2U^2\delta/(\omega\gamma)$. Errors in each $K$ value are bounded by $N$. The third differences divided by $2d_y^3$ have noise $e=4N/d_y^3$. The ideal denominator exceeds 19, the ideal ratio is a positive weighted average of $\chi\in[0.95,1]$, and $|dh/dy|\le10$. Use the nearest three-cell window and clip the ratio to that interval. The error in $h$ at the specified $y$ is at most
$$
30d_y+\frac{e}{0.95(19-e)}<0.00228 .
$$
For alignment use the nearest two-cell window for $K_0''/2$. Its averaging error is at most $21.5d_y$ since $e^s/\dot y<21.5$. Noise contributes $2N/d_y^2$. The clipped volume estimate has error $e_r=2.33(3d/2)+2W^2\delta/d^3$ with $d=1/800$. Invert its integrated curve on $[0,0.025]$, clipping to the endpoint values. The slope exceeds two, so the error in the corresponding $s$ is at most
$$
\big[21.5d_y+2N/d_y^2+(e^{0.025}-1)e_r\big]/2<0.00087 .
$$
The two errors refer to the same marker value $y$ and hold simultaneously with failure below $3.3\cdot10^{-9}$. This design covers the early interval $0\le y\le U$. It trades direct access to all density marks for separate scalar references.

## Replay and limits

Run **python -B check.py** with the standard library. It checks the polynomial transform, the register and derivative bounds, the scalar stiffness margin and both finite observation examples. The action, principal reduction and calibration assumptions are written mathematics. None of these examples provides an experimental measurement, a synchronization device, a proof of sufficient local register density or protection against unknown changes in the material laws.
