[All studies](../../ORDER.md) · [Original source](../../collection/Physical-Reader/Switch.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can a measuring device stop its own clock?

**Bounded Observer · A classical detector coupled to gravity · 21 December 2026**  
[Guide](README.md) · [Common clock and rods](../Quantum-Slice/Common.md) · [Relative fields](../Quantum-Slice/Relative.md) · [Reproduction](../../collection/Physical-Reader/switch.py) · [Output](../../collection/Physical-Reader/switch.txt)

Suppose a device opens when a scalar clock passes zero and closes when the clock reaches $L$. What ensures that it ever closes? **The switch itself pushes on the clock.** Here a second field acquires a signed record of a target amplitude, with an explicit bound on the error of linear calibration. In the very same model a larger input **reverses the clock before the pulse reaches its peak**. Both statements follow from the nonlinear Einstein and scalar equations in a homogeneous region. The numerical examples illustrate the inequalities.

## 1. Let the material labels operate the switch

Use signature $(-+++)$ and unit light speed. Couple Einstein gravity to canonical scalars $\Phi=(T,R_1,R_2,R_3,\psi,\chi)$ with matter Lagrangian per proper volume

```math
-\frac12\sum_\Phi \nabla_\mu\Phi\,\nabla^\mu\Phi - V,\qquad
V=\frac12 k(T)w(R)(\psi-\chi)^2 .
```

Here $T,R_i$ are the common material labels, $\psi$ is a target such as a normalized difference of two clock fields and $\chi$ is a separate probe. Both $k$ and $w$ are nonnegative, with compact support in their respective labels. This changes the free model during the experiment. The choice of a positive square includes a restoring force on each field. Its cross term transfers the signal.

Write $v=\sqrt{\det h}$, $N$ for lapse, $N^i$ for shift and $P_\Phi=v(\partial_t\Phi-N^i\partial_i\Phi)/N$. The exact balance equation is
$$
\partial_t P_\Phi
=\partial_i(Nv h^{ij}\partial_j\Phi+N^i P_\Phi)-Nv V_{,\Phi}.
$$
Thus the probe gains $Nvkw(\psi-\chi)$ per coordinate volume and time, the target loses the same amount, and their total shift charge changes only by boundary flux. The clock and each rod have additional sources
$$
-\frac{Nv}2(\psi-\chi)^2
\left(k'(T)w,\ k(T)\partial_{R_i}w\right).
$$
These terms change the momentum densities conjugate to the fields. For the energy and spatial momentum balance, the divergence of each kinetic stress tensor is $V_{,\Phi}\partial_\nu\Phi$ by $\Box\Phi=V_{,\Phi}$. Their sum cancels the divergence of $`-V\delta^\mu{}_\nu`$. Dropping the clock and rod forces would leave $-(\psi-\chi)^2\partial_\nu(kw)/2$ uncancelled. There is no assumed conserved global energy in the expanding solution.

### How the load enters the solved constraint

The potential adds $vV$ to the scalar constraint, with the spatial constraint unchanged. In the [common reduction](../Quantum-Slice/Common.md), the future root at fixed remaining data therefore has $\partial H/\partial V=v/r$, where $r$ is the rate of $T$ with the rods held fixed at unit lapse. The response diverges where the two roots meet.

For an explicit local test use a constant $T$ slice, $R_i=y^i$, vanishing other spatial momentum density and unperturbed $P_T=p>0$. Hold all the other gravitational and matter data fixed while adding the pair. Put

```math
E=\sum_{\phi=\psi,\chi}\left[\frac{P_\phi^2}{2v}
+\frac v2h^{ij}\partial_i\phi\,\partial_j\phi\right]+vV,
\qquad j_i=\sum_{\phi=\psi,\chi}P_\phi\partial_i\phi .
```

The rods take $P_i=-j_i$. In the rod species norm the exact result is
$$
x=\frac{2vE+|j|^2}{p^2},\qquad
H=-p\sqrt{1-x},\qquad r=\frac p v\sqrt{1-x}.
$$
The regular future branch requires $x<1$. The shift charge consumed at this fixed geometry obeys
$$
H+p=p\left(\frac x2+\frac{x^2}8+\mathcal R\right),
\qquad
\frac{x^3}{16}\le\mathcal R\le\frac{x^3}{16(1-x)^{5/2}}.
$$
This follows from the third derivative of $1-\sqrt{1-x}$. Scaling the pair by a small amplitude, the quadratic term is $vE/p$ and the fourth-order terms are $|j|^2/(2p)+(vE)^2/(2p^3)$. This test concerns one slice. The gravitational data also evolve, so it cannot certify that a pulse completes.

## 2. Follow a finite signal with the geometry evolving

Take a flat expanding region with proper time $t$, scale factor $A$, expansion rate $h_c=\dot A/A$, rods $R_i=b x^i$ in comoving coordinates, $b>0$, and zero cosmological constant. Put $w=1$ on a ball with a smooth transition to zero outside a larger ball. The following solution holds exactly in the homogeneous interior. For a central experiment through time $t_f$ choose the inner radius in rod labels greater than $bt_f$, since the comoving light travel distance is $\int_0^{t_f}dt/A\le t_f$. Allow extra radius for a receiver of finite size. The use of the interior assumes the usual local Cauchy evolution of the Einstein and scalar equations. In wave coordinates the potential changes only lower derivative terms, so the [domain of dependence argument](https://link.springer.com/article/10.12942/lrr-2012-9) applies while the solution is regular. The computation gives no control of the transition region, where the rods feel a force.

At $t=0$ take
$$
A=1,\quad T=0,\quad \dot T=q>0,\quad
\psi=s,\quad \chi=0,\quad \dot\psi=\dot\chi=0 .
$$
The pulse vanishes initially, so these constant offsets cost no initial gradient, kinetic or potential energy. The homogeneous initial geometry satisfies the constraints also outside the ball if extended with the same initial data. Use a pulse supported on $[0,L]$, increasing from zero to $K$ and decreasing back to zero. Let $c_g=8\pi G/3$ and set
$$
Q=A^3\dot T,\qquad sJ=A^3\dot\chi,\qquad sz=\psi-\chi,\qquad
J(0)=0,\qquad z(0)=1.
$$
Here charges are per comoving volume. In the rod chart $sJ=b^3P_\chi$. The sum $\psi+\chi=s$ stays constant. The normalized variables at $s=0$ denote the linear response. The exact field and Einstein equations reduce to

```math
\begin{aligned}
\dot T &= Q/A^3,& \dot Q &= -A^3 k'(T)s^2z^2/2,\\
\dot z &= -2J/A^3,& \dot J &= A^3 k(T)z,\\
h_c^2 &= \frac{c_g}2\left[\frac{Q^2+2s^2J^2}{A^6}
+k(T)s^2z^2+\frac{3b^2}{A^2}\right],\\
\dot h_c &=-\frac{3c_g}2\left[\frac{Q^2+2s^2J^2}{A^6}
+\frac{b^2}{A^2}\right].
\end{aligned}
```

The rod gradients supply the last terms. In this chart $r=\dot T$ and the Jacobian of $(T,R)$ with respect to $(t,x)$ is $b^3\dot T$. The probe charge $sJ$ is constant after the pulse for as long as homogeneity and switch closure persist. It provides a local classical reading with a specified calibration. A free probe's proper velocity redshifts, so the volume factor in the reading matters.

Differentiating the following combination cancels both $k'$ and the exchange between the two fields,

```math
\boxed{\quad Q^2+2s^2J^2+A^6 k s^2z^2=q^2+W,\qquad
W(t)=\int_0^t 6h_c A^6 k s^2 z^2\,dt' .\quad}
```

$W$ measures the change due to expansion in this rescaled energy balance. After closure the loss in **squared** clock charge is $2s^2J^2-W$. A rule equating the probe energy directly to the clock loss would miss both the target's kinetic energy and the effect of expansion.

## 3. A sufficient operating range

Choose a deadline $t_f$ and $B\ge\exp(3h_c(0)t_f)$. The rods keep $h_c$ positive and the last equation makes it nonincreasing, so $1\le A^3\le B$. Define

```math
z_* = 1-Kt_f^2,\qquad
m=\sqrt{q^2-B^2Ks^2},\quad M=\sqrt{q^2+B^2Ks^2},\quad
I=\int_0^L k(T)\,dT .
```

Suppose $`z_*>0`$, $m>0$ and $t_fm/B>L$. Then **the clock traverses the full pulse by the deadline**, with

```math
\dot T\ge m/B,\qquad
\frac{z_* I}{M}\le J_{\rm out}\le\frac{B^2 I}{m},
\qquad
q^2-Q_{\rm out}^2\ge
s^2\left[2(z_* I/M)^2-(B^2-1)K\right].
```

For the proof, until a first zero of $z$ its evolution gives $`0<z\le1`$ and $0\le J/A^3\le Kt$ since $A$ increases. Integration gives $z\ge 1-Kt^2$, excluding that zero. Thus $0\le W\le (B^2-1)Ks^2$. While $Q>0$,
$$
\frac{dQ^2}{dT}=-A^6 k'(T)s^2 z^2 .
$$
The total rise and total fall of $k$ each have magnitude $K$. Bounding them separately gives $m^2\le Q^2\le M^2$, excluding a first zero of $Q$. Consequently $T(t_f)\ge t_fm/B$. Integrating $dJ/dT=A^6 k z/Q$ gives the two gain bounds, and the boxed identity gives the final inequality. A prescribed train of pulses would require accounting for each rise and fall.

### A bound on the error of a linear calibration

Compare solutions at equal **material clock values** throughout $[0,L]$. Write $J_0$ for the linear response at $s=0$. Put
$$
C=B^2 I/q,\qquad \alpha=2LC/q,\qquad
d_q=\frac{B^2Ks^2}{m(q+m)},\qquad
F(X)=\frac{\sqrt{c_g/2}}q\sqrt{q^2+3b^2e^{4X}},
$$

```math
d_X=L F((\log B)/3)
\left[d_q+\frac q m\,\frac{(B^2-1)Ks^2}{2q^2}\right].
```

For $\alpha<1$ a uniform estimate is
$$
\boxed{\quad
\sup_{[0,L]} |J-J_0|
\le \frac{C}{1-\alpha}
\left[6d_X+(1+\alpha q/m)d_q\right].
\quad}
$$
The right side is of order $s^2$. The error in the signed record $sJ$ is therefore at most cubic near zero.

To verify this, $|q/Q-1|\le d_q$. Set $X=\log A$. The rescaled energy identity gives

```math
\frac{dX}{dT}=F(X)\,\frac qQ
\sqrt{1+\frac{W}{q^2+3b^2e^{4X}}}.
```

Integrate $dX/F(X)$ and compare with the unperturbed equation, for which the two factors after $F$ become one. Using $\sqrt{1+y}-1\le y/2$ for $y\ge0$ and the maximum of $F$ gives $|X-X_0|\le d_X$. Hence $|A^6-A_0^6|\le6B^2d_X$. For the supremum differences $e_J,e_z$, integrate $dJ/dT=A^6kz/Q$ and $dz/dT=-2J/Q$ to obtain
$$
e_J\le C(d_q+6d_X+e_z),\qquad
e_z\le(2L/q)(e_J+Cq d_q/m).
$$
The second line uses $J\le Cq/m$. Substitution proves the estimate, keeping both clock recoil and gravitational response.

## 4. A working pulse and a turning clock

In dimensionless example units set $q=1$, $b=0.4$, $c_g=10^{-6}$, $K=1$ and $L=1/2$. On $0\le u=T/L\le1$ take $k=K[4u(1-u)]^6$, extended by zero. Its integral is $I=1024KL/3003$. With $t_f=0.7$, $B=1.002$ suffices. For every $|s|\le0.5$ the bounds above give $\dot T>0.8637$, $`0.0777<J_{\rm out}<0.1978`$, $q^2-Q_{\rm out}^2\ge0.00808s^2$ and $|J_{\rm out}-J_{0,\rm out}|\le0.1542s^2$. The estimated amplitude $sJ_{\rm out}/J_{0,\rm out}$ differs from $s$ by at most $0.1542|s|^3/J_{0,\rm out}$.

| Input $s$ | Calculated gain | Lowest clock rate through 0.7 | Final $Q$ |
|---:|---:|---:|---:|
| Linear limit | 0.168586 | — | 1 |
| 0.125 | 0.169537 | 0.991532 | 0.999558 |
| 0.25 | 0.172504 | 0.967697 | 0.998166 |
| 0.5 | 0.186463 | 0.865856 | 0.991389 |

At $s=0.5$ linear calibration would overestimate the input by about **10.6%**, even though the clock recovers most of its initial charge by the end.

**A genuine failure case.** Keep every parameter fixed except $s=2$ and use the shorter proof interval $t\le0.5$, so $z\ge3/4$. The clock reaches $T_1=L/4$ by
$$
t_1\le BT_1/\sqrt{q^2-B^2k(T_1)s^2}<0.235 .
$$
It cannot reach $T_2=L/3$ while still increasing in that interval. The rising-pulse integral would give $Q^2\le q^2-k(T_2)s^2(3/4)^2<0$. On $[T_1,T_2]$,
$$
k'(T)\ge d=\frac{24K}{3L}(3/4)^5,\qquad
\dot Q\le -d s^2(3/4)^2/2 .
$$
Hence $Q$ must vanish by $t_1+2q/[d s^2(3/4)^2]<0.469$. Its derivative is strictly negative there. The fields and geometry stay regular at the turn while $T$ fails as a time coordinate. The [numerical integration](../../collection/Physical-Reader/switch.txt) locates the turn at $t\simeq0.17942$, $T\simeq0.13644$, well before the peak at $T=0.25$.

Run `python -B switch.py` with the standard library. The replay evolves the expansion rate independently of the Friedmann constraint, checks that constraint and the rescaled balance along the trajectory, and compares two step sizes. The displayed integrations are numerical checks. The replay also verifies the operating and failure inequalities using rational bounds in the analytic estimates.

## 5. What changes for the two probes?

The [receiver calculation](../../collection/Physical-Reader/receiver.py) uses two probes $\boldsymbol\chi$ of mass $\mu$ with a different potential,

```math
V_{\rm mix}=\tfrac12\mu^2|\boldsymbol\chi|^2
-\psi\,\mathbf g(T,R)\cdot\boldsymbol\chi .
```

The first balance equation in section 1 still applies. Each material label $a=T,R_i$ now has source $`Nv\psi\,(\partial_a\mathbf g)\cdot\boldsymbol\chi`$. The constraint test $x<1$ also applies with the new $V$ and all probes included. This potential can be negative locally, so the positive-square estimates in sections 2–4 do not transfer.

There is a useful separate classical energy check for that receiver. On a flat slice with a prescribed switch supported in $|\mathbf x|\le R_b$, assume smooth, decaying data. Let $E_0$ be the sum of the free target and probe energies and $E_{\rm mix}$ include the interaction. Along each ray, Cauchy–Schwarz gives
$$
|\psi(r,\omega)|^2\le r^{-1}
\int_r^\infty u^2|\partial_u\psi(u,\omega)|^2du .
$$
Integrating up to $R_b$ gives $`\|\psi\|_{L^2(B)}\le R_b\|\nabla\psi\|_2/\sqrt2`$. Pair with $`\|\boldsymbol\chi\|_2`$ and use twice the product bounded by the sum of squares. With the supremum over space of the Euclidean coupling norm,

```math
|E_{\rm mix}-E_0|\le\gamma E_0,\qquad
\gamma=\frac{R_b\|\mathbf g\|_\infty}{\sqrt2\,\mu}.
```

For $R_b=1$, $\mu=2/3$ and a uniform coupling bound $0.133$, this gives $\gamma<0.142$. The [grid test](../../collection/Physical-Reader/receiver.txt) samples smaller values. A sampled maximum alone cannot establish the continuum premise.

For $\gamma(t)<1$, replacing $\mathbf g$ by $\partial_t\mathbf g$ in the product estimate bounds the work of the prescribed switch,

```math
|\dot E_{\rm mix}|=\left|\int\psi\,\partial_t\mathbf g\cdot\boldsymbol\chi\,d^3x\right|
\le \frac{R_b\|\partial_t\mathbf g\|_\infty}{\sqrt2\,\mu(1-\gamma(t))}E_{\rm mix}.
```

Integration bounds the energy growth factor by the exponential of the integrated coefficient. Replacing the time derivative by a material derivative bounds the corresponding integrated label source on that flat background. These spatial integrals allow local concentrations that could still break the pointwise clock condition. They also require decaying classical data, excluding the constant offset in section 2 and the quantum vacuum.

## What this establishes

A local scalar interaction can put a relative field amplitude into another field while satisfying the nonlinear gravitational equations in the region studied. It disturbs the target and reduces the clock's charge in the working example. Only the coupling is localized. The initial offsets are homogeneous, the fields extend beyond the device and the pulse shape is built into the Lagrangian. Collecting a general [spacetime average](../Quantum-Slice/Compact.md), preparing a quantum probe with controlled stress and preserving its outputs require further steps. No cosmic resolution bound is inferred from these dimensionless runs.
