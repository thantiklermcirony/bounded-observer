[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R110/Clock/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Two clocks that keep the gravitational answer

[R110](../README.md)

**A record can be copied into matter through gravity alone, even when the recording matter gravitates appreciably.** One phase runs mostly early in the experiment. The other gives more weight to later times. Both stop when a local area mark is reached. Their ratio stays readable for arbitrarily long future proper time in the specified model.

The clock medium starts with about **8.4% of the map energy** in one example. The same architecture works with arbitrarily small positive loading under a different calibration. This is a classical solution with a spatially periodic velocity pattern and a specified material response to transverse area.

## 1. Which geometric variable has to move?

Use $\kappa=8\pi G=3/2$, signature $(-,+,+,+)$ and

$$
ds^2=e^{2B(T)}(-dT^2+dx^2)+A(T)(dy^2+dz^2).
$$

The $x$ circle has period $2\pi$, and $y,z$ have period one. The map varies with $x$ while its stress is spatially homogeneous. Primes denote $T$ derivatives. Comoving proper time satisfies $d\tau=e^B dT$.

Since $`\mathrm{Ric}_{yy}=\mathrm{Ric}_{zz}=e^{-2B}A''/2`$, the trace-reversed Einstein equations for equal transverse pressures give

$$
A''=\kappa A e^{2B}(\rho-p_x).
$$

The original wave map has $p_x=\rho$. Insisting on $A=T$ in these conformal coordinates would exclude adding positive density with longitudinal pressure zero. Let the clock change the area evolution.

## 2. Local action and material stress

Take a timelike current density $J^\mu$ with $|J|=\sqrt{-g_{\mu\nu}J^\mu J^\nu}$. Two advected circle-valued coordinates $Y^1,Y^2$ label the transverse directions. Define

```math
\mathcal A=\left[\det(g^{\mu\nu}\partial_\mu Y^i\partial_\nu Y^j)_{i,j=1,2}\right]^{-1/2}.
```

For $Y^1=y,Y^2=z$ this gives $\mathcal A=A$ from the local material gradients. Their winding and normalization are supplied. Use the action

```math
S_c=\int d^4x\left\{
J^\mu\left(\partial_\mu\psi+\sum_{i=1}^2 I_i\partial_\mu\theta_i+
\sum_{i=1}^2 b_i\partial_\mu Y^i\right)
-|J|\left[m_0+\Omega\sum_{i=1}^2 I_i f_i(\mathcal A)\right]\right\}
```

with $m_0,\Omega>0$ and classical action-angle pairs $I_i>0,\theta_i$. For $`z_*=A-4\in[0,1]`$ put

```math
f=(1-z_*)^2,\qquad f_1=f(1-z_*^2),\qquad f_2=fz_*^2 .
```

Both rates and their first derivatives vanish at 5, and the rates stay zero thereafter. Extend the functions nonnegatively below the prepared area 4, for instance by continuing the polynomials near 4 and tapering before 3.

Variation gives conservation of the current and of both actions along the flow, plus advection of the transverse labels. With $J^\mu=(N_0,0,0,0)$ constant, the material equations hold for $b_i=0$ and

$$
d\theta_i/d\tau=\Omega f_i(A),\qquad d\psi/d\tau=m_0 .
$$

Indeed the area variations of the labels contribute only transverse divergences, zero here. The phase rates cancel the action-dependent mass in the current equation. These material worldlines are geodesic.

Start both angles at zero and choose $\Omega I_1/m_0=\Omega I_2/m_0=\eta$. Write $\mu=1+\eta f$. Varying the metric, $\delta\mathcal A$ is $\mathcal A/2$ times the transverse metric trace of $\delta g_{\mu\nu}$. This gives

```math
\rho_c=\frac{N_0m_0\mu}{Ae^B},\qquad p_x=0,\qquad
p_y=p_z=-\rho_c\,A\mu_A/\mu .
```

For $\eta=1/100$ the transverse pressure ratio lies in $[0,0.1]$. The dominant energy condition holds on the solution. The work identity is $d(\rho_c Ae^B)=-p_y e^B dA$.

## 3. Two preparations with identical initial stress

Use the Einstein wave map with target metric $d\phi^2+e^{-\phi}h$. Choose two poles of one smooth surface of revolution. In the positive cap take $h=dr^2+\sinh^2(r)d\vartheta^2$ through radius 0.6, and in the negative cap take $dr^2+\sin^2(r)d\vartheta^2$ through the same radius. A smooth positive interpolation between the caps gives a compact surface. For instance put the poles three meridian units apart and blend $\sinh r$ with $\sin(3-r)$ in the intervening region. This global extension of the local experiment is a choice.

At $T=4$ set $A=4,\ A'=1,\ B=B_0$ common. Take $\phi=\log4$ and start at the selected pole with

$$
\phi'=0,\qquad r=0,\qquad r'=1/2,\qquad\vartheta=x.
$$

These are smooth initial velocities $(\cos x,\sin x)/2$ in polar normal Cartesian coordinates. The prepared pattern covers the whole circle. The equivariant evolution $r=r(T),\phi=\phi(T),\vartheta=x$ solves the angular equation and has zero longitudinal momentum.

Let $s=S_K(r),c=S_K'(r)$ with $S_{-1}=\sinh$ for the positive pole and $S_{+1}=\sin$ for the negative pole. Write $p=\phi'$, $v=r'$, $U=e^{-\phi}$, $D=B'$, $Q=e^{B-B_0}$, $u=A'$, $\lambda=\kappa N_0m_0 e^{B_0}$. The map energy variable $E=p^2+U(v^2+s^2)$ starts at $1/16$. The initial energy ratio is $\rho_c/\rho_{\rm map}=16\lambda(1+\eta)/3$. Both signs start with the same stress, extrinsic curvature and clocks.

Without the rotating velocity probe, one could set $\phi'=1/4$ and the fibre velocity to zero, keeping the initial stress unchanged. The map would then stay at its pole and neither clock would distinguish the signs. The clock action contains no map variable.

## 4. Coupled equations and a proper-time identity

Put $H=u/A$. In either cap the equations are

```math
\begin{aligned}
u'&=\lambda Q\mu,\\
D'&=-HD+\kappa U s^2+\lambda Q(\mu/(2A)+\mu_A),\\
p'&=-Hp-U(v^2-s^2)/2,\qquad v'=-Hv+pv-sc,\\
s'&=cv,\qquad c'=-Ksv,\qquad U'=-Up,\qquad Q'=QD.
\end{aligned}
```

The first two follow from the transverse equation and $`\mathrm{Ric}_{xx}=D'+HD`$. The remaining equation follows from $`\mathrm{Ric}_{TT}=-D'-u'/A+H^2/2+HD`$,

$$
HD+H^2/4=\kappa E/2+\lambda Q\mu/A .
$$

Its residual differentiates to $-2H$ times itself. Set $D(4)=1/8+\lambda(1+\eta)$. The $\mu_A$ term in $D'$ includes the transverse pressure and is necessary for constraint propagation.

Define $`\chi=\int_4^T Q\,dT`$, $`M=\int_4^T fQ\,dT`$, $`N=\int_4^T f_2 Q\,dT`$. Then

$$
\boxed{u=1+\lambda(\chi+\eta M)},\qquad
(\theta_1,\theta_2)=\Omega e^{B_0}(M-N,N).
$$

In particular a pressureless clock changes the area rate in direct proportion to the proper time it records.

### Why the record lasts

Since $u\ge1$, use $A$ as time. The map satisfies $E'=-2H(p^2+Uv^2)\le0$. Through $A=5$, $|p|\le1/4$, $T-4\le1$ and $|v|\le e^{1/8}/2<0.57$. Both trajectories stay inside their caps during acquisition.

Later use the chosen global radius function and its derivative for $s,c$, continuing through a pole by odd reflection in meridian distance. This is smooth in Cartesian target coordinates, with a half turn of the azimuth on passage. The energy identity persists. The constraint and the area equation imply

$$
\frac{d}{dA}\log(Q/u)=\frac{\kappa A E}{2u^2}-\frac1{4A}.
$$

Hence $Q/u$ stays finite on every finite area interval and is bounded below by $(4/A)^{1/4}$. Since $du/dA=\lambda\mu Q/u$, the area rate stays finite there too. The energy controls $\phi$ and then the fibre speed on each such interval. These estimates continue the solution to every larger area, with $\chi=\int_4^A(Q/u)dA$ diverging to infinity. The phases stay frozen for all future proper time. No dissipation or error correction is included.

## 5. What finite accuracy decides

At any later area read $q=\theta_2/(\theta_1+\theta_2)=N/M$. The common frequency and initial lapse factor cancel as a readout gain. The load $\lambda$ still affects the geometry. The following are outward enclosures in two separately calibrated load bands with $\eta=0.01$.

| Load | Positive pole | Negative pole | Choose positive above |
|---|---:|---:|---:|
| $0\le\lambda\le0.0000005$ | 0.10296358 to 0.10296370 | 0.10296205 to 0.10296217 | 0.10296287 |
| $1/64\pm0.0000005$ | 0.10291032 to 0.10291055 | 0.10290884 to 0.10290907 | 0.10290969 |

Assume $1\le\Omega e^{B_0}\le3$. In both bands $`0.343<M<0.344`$, so both phases lie on one turn. With absolute phase errors at most $\delta=2\cdot10^{-7}$ radians each, the ratio error is at most $\delta/(0.343-2\delta)<6\cdot10^{-7}$. This follows by writing the numerator error after subtraction as $(1-q)\delta_2-q\delta_1$. Both thresholds survive. The change in load between rows moves the readings much more than the signal gap within a row. An unknown load could invalidate the test.

Taking $\lambda\downarrow0$ at fixed mass ratios and frequency gives a non-invasive limit. The equations have continuous parameter dependence through the reading and the first row includes arbitrarily small positive density. The endpoint $\lambda=0$ supplies comparison integrals in the absence of the medium.

### A pressureless benchmark

For $\lambda=1/64$, $\mu=1$, $\eta=0$ one can omit both action-angle pairs. The potential $\psi/m_0$ still advances at proper time. The weighted integral below is a diagnostic on this pressureless solution.

| Pole | $\chi$ at area 5 | $M$ at area 5 |
|---|---:|---:|
| Positive | 1.0604749929 to 1.0604749930 | 0.3434743700 to 0.3434743701 |
| Negative | 1.0604349297 to 1.0604349298 | 0.3434730408 to 0.3434730409 |

The normalized proper-time gap exceeds $0.000040063$. Both $Q$ and $Q/u$ stay below 2 throughout acquisition.

## 6. Reproducing the bounds

Run `python -B check.py` using standard Python. The expected output is in `results.txt`. The program uses integer interval endpoints in units of $2^{-100}$. It adapts the R109 interval Taylor calculation to the loaded area time. With $l=1/u,n=1/A$, take derivatives in $A$ by multiplying the right sides above by $l$, cancelling $l H=n$ first. Add

```math
\partial_A z_*=1,\quad \partial_A n=-n^2,\quad
\partial_A l=-\lambda Q\mu l^3,\qquad
\partial_A(\chi,M,N)=Ql(1,f,f_2).
```

All right sides are polynomial up to area 5. On each step a box enlarged by $1/8$ must contain the initial box plus the full step range times the vector field on the enlarged box. This first-exit test bounds the trajectory between mesh points. The code computes Taylor coefficients by polynomial convolution and division by the new order. It encloses the remainder coefficient on the enlarged box, then evaluates by Horner's rule. Two meshes use 24 steps of order 8 and 32 steps of order 9. At every endpoint the enclosures must meet the constraint, the circle or hyperbola identity and the integrated area equation. The numerical proof relies on the arithmetic implementation. It has no Lean verification.

This is a permanent secondary gravitational record in a classical medium with homogeneous stress. The torus-wide initial velocity pattern, calibration, material axes and switching functions are supplied. Stability to inhomogeneous perturbations, a quantum noise floor and replacement of the extended medium by an isolated point instrument remain open.
