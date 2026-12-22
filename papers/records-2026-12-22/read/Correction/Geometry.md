[All studies](../../ORDER.md) · [Original source](../../collection/Correction/Geometry.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When a spatial record changes the geometry

[Guide](README.md) · [Matrix action](../Winding/Kinetic.md) · [Earlier area reduction](../Local-Record/Lift.md)

**The same field carries the clock and the spatial pattern.** The pattern propagates linearly in area coordinates. Its stress determines how those coordinates translate into proper time and length. At the central worldline the squared pattern gradient alone, with the clock calibration, fixes the change in the transverse area rate.

## 1. An exact sector of the matrix law

Use the [four-channel action](../Winding/Kinetic.md) with signature $(-+++)$, $\kappa/(2K)=2$, $\Lambda=0$ and no bath. Retain $`V/\kappa=m^2(1-\mathrm{Re}\,\det U)/16`$ and $\tau=\mathrm{Tr}/4$. Choose three commuting traceless Hermitian matrices $H_j$ with $\tau(H_jH_k)=\delta_{jk}$. Examples have diagonal entries $(1,1,-1,-1)$, $(1,-1,1,-1)$ and $(1,-1,-1,1)$. Take

```math
 U=\exp\!\left(i\sum_{j=1}^3 H_j\phi_j\right),\qquad
 A_\mu=-iU^\dagger\partial_\mu U=\sum_j H_j\partial_\mu\phi_j .
```

The central phase is zero. At $\det U=1$ both $V$ and its first variation in **every** matrix direction vanish. The current divergence is zero as a matrix when $\Box_g\phi_j=0$. This checks the full field equation, including directions outside the ansatz. The scalar products below come from the trace kinetic term. A real lift of the angles is convenient for solving the equations. The currents themselves are insensitive to constant shifts.

Write $\phi=(\phi_1,\phi_2,\phi_3)$. Metric variation and trace reversal give

```math
 T_{\mu\nu}=\kappa\left(\partial_\mu\phi\cdot\partial_\nu\phi-
 \tfrac12 g_{\mu\nu}\partial_\lambda\phi\cdot\partial^\lambda\phi\right),
 \qquad \mathrm{Ric}_{\mu\nu}=2\,\partial_\mu\phi\cdot\partial_\nu\phi .
```

Here $T_{\mu\nu}$ denotes stress and the unindexed $T>0$ below denotes initial area time.

## 2. Data, propagation and constraints

On the line $x\in\mathbb R$ take
$$
 g=e^{2\sigma(t,x)}(-dt^2+dx^2)+t(dy^2+dz^2),\qquad t\ge T .
$$
There is no $y,z$ dependence. For $\psi=(\phi_1,\phi_2)$ use $B=\psi_x$ and $D=\psi_t$, both unscaled. Start with a smooth bounded even two-vector $h(x)$ and

```math
 \psi(T,x)=\int_0^x h(\xi)\,d\xi,\quad D(T,x)=0,\quad
 \phi_3(T,x)=0,\quad T\phi_{3,t}(T,x)=c,\quad \sigma(T,x)=0 .
```

Thus $B(T,x)=h(x)$. An unbounded lift on the line is compatible with a compact matrix field. These are plane-symmetric data, with no assumption of finite total energy on the infinite planes.

Since $\sqrt{-g}=te^{2\sigma}$, the scalar equations are $\partial_t(t\phi_t)=t\phi_{xx}$. In particular
$$
 \phi_3=c\log(t/T),\qquad
 \boxed{B_t=D_x,\qquad D_t=B_x-D/t.}
$$
The base Ricci entries are
$$
 R_{tt}=-\sigma_{tt}+\sigma_{xx}+\frac{\sigma_t}{t}+\frac{1}{2t^2},
 \quad R_{tx}=\frac{\sigma_x}{t},\quad
 R_{xx}=\sigma_{tt}-\sigma_{xx}+\frac{\sigma_t}{t}.
$$
For example the warp radius is $\sqrt t$ and its contribution to the base Ricci tensor is $-2(\sqrt t)^{-1}\nabla^{\rm base}\nabla^{\rm base}\sqrt t$. The transverse Ricci entries vanish since the orbit planes are flat and $t$ is harmonic on the base. The sum of the diagonal base equations and the mixed equation give

```math
 \boxed{\sigma_t=\frac{c^2-1/4}{t}+t(|B|^2+|D|^2),\qquad
 \sigma_x=2t\,D\cdot B .}
```

Initially the momentum constraint holds since $D=0$. The initial $\sigma_t$ is fixed by the first equation. In particular changing the direction of $h$ at fixed pointwise magnitude preserves the initial gravitational data. The propagation equations give
$$
 \partial_t(2tD\cdot B)=\partial_x[t(|D|^2+|B|^2)],\qquad
 \sigma_{tt}-\sigma_{xx}=(1/4-c^2)/t^2+|B|^2-|D|^2 .
$$
The first identity propagates the momentum constraint when integrating $\sigma_t$ at fixed $x$. The second verifies the remaining Ricci equation. The components of the canonical momentum density per unit coordinate transverse area are $\kappa(tD_1,tD_2,c)$. Their local conservation follows from $\partial_t(t\phi_t)=\partial_x(t\phi_x)$. A global conservation statement would need control of the end fluxes.

## 3. Causal patches and continuation

Put $\partial_\pm=\partial_t\pm\partial_x$ and $Y_\pm=D\pm B$. Then
$$
 \partial_\mp Y_\pm=-\frac{Y_++Y_-}{2t},\qquad
 t\partial_\pm\sigma=c^2-\tfrac14+t^2|Y_\pm|^2 .
$$
These characteristics are metric null lines with $y,z$ fixed. General causal curves obey $|dx/dt|\le1$. In the backward cone of $(t,x)$, let $M$ be the supremum of $|h|$ on $[x-(t-T),x+(t-T)]$. Along each characteristic, integrating the equation for $`\sqrt t\,Y_\pm`$ bounds the maximum at time $s$ by

```math
 \sqrt{s}\,\max|Y_\pm(s)|\le \sqrt T\,M+
 \int_T^s \frac{\max|Y_\pm(r)|}{2\sqrt r}\,dr ,
```

where maxima range over both signs and the corresponding section of the cone. Comparison with $M\sqrt s$ gives $|Y_\pm|\le M$. The same bound holds for differences with the initial difference in place of $h$. Spatial derivatives obey the same system. The characteristic integral equations give local existence by contraction on short intervals since $1/t\le1/T$. These bounds continue smooth solutions on every finite future patch. The reconstructed $\sigma$ is finite there and the metric remains Lorentzian. No stability assertion for nonsymmetric perturbations follows.

Data need only agree on the indicated initial interval for the currents and metric to agree at the event, with the same initial $\sigma$ and clock. The lift itself also requires the same additive reference. Oddness of $\psi$ follows from uniqueness. At $x=0$, $D=0$ and $\sigma_x=0$, so the stationary central worldline is geodesic. Away from the centre the constant-$`x`$ frame need not be freely falling.

## 4. What can be compared locally?

The transverse area density is $t$ up to a constant normalization of the two translational symmetry directions. Let
$$
 \zeta=\sqrt{-\nabla\log t\cdot\nabla\log t}=e^{-\sigma}/t,\quad
 n=-\nabla\log t/\zeta=e^{-\sigma}\partial_t,\quad
 s=e^{-\sigma}\partial_x .
$$
Here $n$ is future unit timelike and $s$ the oriented unit normal to the orbit planes within a time slice. One can also obtain $\zeta$ and $n$ from the clock alone when $c\ne0$. Its calibrated current $`j_3=\tau(H_3 A)=d\phi_3=c\,d\log t`$ has $\sqrt{-j_3^2}=|c|\zeta$. Thus $n=-j_3^\sharp/(c\zeta)$. The clock contributes to the stress, including where both signal channels vanish.

For $j_i=\tau(H_i A)$ with $i=1,2$, the ratios $j_i(n)/\zeta=tD_i$ and $j_i(s)/\zeta=tB_i$ are scalars in this frame. They yield each component product and cross product by multiplication. Without a distinguished internal signal basis the trace gives
$$
 \frac{\tau(A(n)^2)}{\zeta^2}=c^2+t^2|D|^2,\qquad
 \frac{\tau(A(s)^2)}{\zeta^2}=t^2|B|^2,\qquad
 \frac{\tau(A(n)A(s))}{\zeta^2}=t^2D\cdot B .
$$
The mixed sign requires the orientation of $s$. The squared spatial norm also follows by contracting the current with the spatial projector $g^{\mu\nu}+n^\mu n^\nu$ because the transverse derivatives vanish. Recovering $B$ in the original units requires $t$ as well. The area ratio is $t/T$, or equivalently $\exp[(\phi_3(t)-\phi_3(T))/c]$ with a continuous lift. A lone compact angle loses the count of turns. A calibrated initial area, orientation and any required phase tracking are physical inputs. These identities specify local observables without adding a field that performs the readout.

Let $X=c^2+t^2|D|^2$, $Y=t^2|B|^2$, $Z=t^2D\cdot B$ and let $e_\perp$ be either unit transverse direction. Then

```math
 \frac{T(n,n)}{\kappa\zeta^2}=\frac{T(s,s)}{\kappa\zeta^2}=\frac{X+Y}{2},
 \qquad \frac{T(n,s)}{\kappa\zeta^2}=Z,\qquad
 \frac{T(e_\perp,e_\perp)}{\kappa\zeta^2}=\frac{X-Y}{2},
 \qquad
 \frac{\mathrm{tr}_g T}{\kappa\zeta^2}=X-Y=-\frac{\mathcal R}{2\zeta^2}.
```

The energy flux towards $s$ seen by $n$ is $-T(n,s)$. In particular at the centre $X=c^2$, $Z=0$, and the geometric reading $c^2+\mathcal R/(2\zeta^2)$ equals $t^2|B(t,0)|^2$. This inference uses the stated Einstein equation.

## 5. A forecast for the geometry

The local longitudinal length rate of the constant-$`x`$ congruence is $H_\parallel=n(\sigma)$, while each transverse length rate is $\zeta/2$. At the centre,
$$
 \frac{H_\parallel}{\zeta}=t\sigma_t=c^2-\tfrac14+t^2|B(t,0)|^2 .
$$
Hence a predicted gradient over $t_1\le t\le t_2$ fixes a change in the physical rate itself,

```math
 \boxed{\frac{\zeta(t_2,0)}{\zeta(t_1,0)}
 =\left(\frac{t_1}{t_2}\right)^{3/4+c^2}
 \exp\!\left[-\int_{t_1}^{t_2} t|B(t,0)|^2\,dt\right].}
```

The integral equals $`\int |tB|^2\,d\log(t/T)`$ and the ratio on the left equals the ratio of the clock's local proper rates for $c\ne0$. Thus one can compare predicted and realized changes using dimensionless readings. Any upper and lower bounds on the integral give reversed bounds on the final rate ratio. Different internal directions with identical gradient magnitudes give the same geometric forecast. A claim to read more from the geometry would require an additional argument.
