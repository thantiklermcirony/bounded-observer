[All studies](../../ORDER.md) · [Original source](../../collection/Adaptation/Cost.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How much can a travelling record change?

[Guide](README.md) · [Matrix equations](../Correction/Levels.md) · [Clock and geometry](../Correction/Geometry.md)

**Turning a current through a resolved angle requires a minimum gravitational redshift over a given interval if the current stays strong enough to read.** The bound applies to any sequence of incident signals, including one chosen from earlier results. A record that fades to zero can evade this cost by losing its direction.

## 1. A measurable cost along one ray

Use the [plane sector](../Correction/Levels.md) with $U=\exp(icH_3\log(t/T))\mathrm{diag}(W,W)$, $W\in SU(2)$, $H_3=\mathrm{diag}(I_2,-I_2)$ and $c=1/2$. Identify $A=-iW^\dagger W_t$ and $B=-iW^\dagger W_x$ with their Pauli coefficient vectors. The action's trace pairing gives their norm, $\lvert A\rvert^2=\mathrm{Tr}(A^2)/2$ in one block. Compare directions in one fixed internal frame.

Set $P=(B-A)/2$, $Q=(B+A)/2$, $u=x-(t-T)$ and $v=x+(t-T)$. On a right-moving ray $u$ is fixed and $t=T+(v-u)/2$. The current equation $A_t-B_x=-A/t$, the identity $B_t-A_x=2A\times B$ and the metric constraints give
$$
 P_v=Q\times P+\frac{Q-P}{4t},\qquad
 \sigma_v=\tfrac t2|A+B|^2=2t|Q|^2 .
$$
The choice of clock cancels the background term in $\sigma_v$.

Between two events on this ray put $H=\log(t_2/t_1)>0$ and $\Sigma=\sigma_2-\sigma_1$. For area-normal observers $n=e^{-\sigma}\partial_t$ the clock rate is $\zeta=n(\log t)=e^{-\sigma}/t$. Thus
$$
 \Sigma=\log(\zeta_1/\zeta_2)-H=\log(\omega_1/\omega_2).
$$
Here $\omega$ is the frequency of a negligible null probe on the ray. Its affine tangent has $k^t=k^x=C e^{-2\sigma}$ by the geodesic equation, so $\omega=-g(n,k)=C e^{-\sigma}$. This requires a common frequency standard. The probe frequency divided by the local clock rate grows by $e^H$, independently of $\Sigma$. Recovering $\Sigma$ from the clock requires comparing rates and tracking area growth.

## 2. Exact division between strength and direction

Suppose $P$ never vanishes on the interval. Define $N=P/|P|$, $r=4t|P|$, $z=\log(t/t_1)$ and $b=2tQ$. The strength $r$ equals twice the norm of the difference of the signal currents on $e^{-\sigma}\partial_x$ and $n$, divided by $\zeta$. Subscripts $\parallel,\perp$ denote the scalar component along $N$ and the vector orthogonal to it. Projection gives
$$
 N_v=Q\times N+Q_\perp/r,\qquad
 |N_v|=|Q_\perp|\sqrt{1+r^{-2}} .
$$
The terms are perpendicular. Since $`dv=2t\,dz`$,
$$
 r_z=r/2+b_\parallel,\quad N_z=b\times N+b_\perp/r,\quad
 \boxed{\Sigma=\int_0^H\left[(r_z-r/2)^2+
 \frac{|N_z|^2}{1+r^{-2}}\right]dz .}
$$
When $Q=0$ the strength grows as $e^{z/2}$ while $|P|$ decays as $e^{-z/2}$. The first square measures departure from this free propagation.

Let $`\mathcal L=\int_0^H |N_z|\,dz`$ be the path length on the unit sphere and $`r_*=\min r`$. Applying Cauchy–Schwarz separately to $`(e^{-z/2}r)_z`$ and the angular length gives

```math
 \Sigma\ge
 \frac{(e^{-H/2}r_2-r_1)^2}{1-e^{-H}}
 +\frac{\mathcal L^2}{\int_0^H(1+r^{-2})\,dz},
 \qquad
 \boxed{\mathcal L^2\le\Sigma H(1+r_*^{-2}).}
```

For a prescribed strength history, the minimum angular cost between two directions is attained on a shortest great-circle arc with speed proportional to $1+r^{-2}$. For $r=r_1 e^{z/2}$ the exact cost for angle $\theta$ is $\theta^2/[H+(1-e^{-H})/r_1^2]$. Thus the simpler bound approaches equality for short intervals or strong references. These examples are realizable as characteristic data. The map $b_\perp\mapsto b_\perp\times N+b_\perp/r$ is invertible on the tangent plane. Prescribe the resulting $Q$ along the ray by integrating $W_v=iWQ$ and prescribe $P$ at its start by data on the crossing ray. The characteristic equations then give the stated trace locally. This construction does not impose remote boundary conditions.

## 3. Resolved updates and distinguishable outputs

If $m$ successive updates each change direction by at least $\delta>0$ radians, then $m\delta\le\mathcal L$ even when later updates reverse earlier ones. Consequently

```math
 \frac{\omega_2}{\omega_1}\le
 \exp\!\left[-\frac{m^2\delta^2}{H(1+r_*^{-2})}\right].
```

The result also covers adaptive choices on each realized history. Only changes of this current count.

For final directions alone, take a common starting direction, a strength floor $r_0>0$, and a redshift budget $\Sigma\le S$. All outputs lie in a spherical cap of radius $D=\sqrt{SH(1+r_0^{-2})}$. If distinguishable outputs require pairwise angular distance at least $0<\delta\le\pi$, their open caps of radius $\delta/2$ are disjoint. Comparing their areas to the enlarged cap yields

```math
 M\le\frac{1-\cos(\min\{\pi,D+\delta/2\})}{1-\cos(\delta/2)} .
```

This bounds the number $M$ of angular symbols under a specified resolution. The law supplies no universal resolution. The exact example above allows arbitrarily cheap turns as $r_1\to0$ or $H\to\infty$. Other channels, timing, and observations stored elsewhere require separate accounting. The [earlier quantum aperture test](../Correction/Quantum.md) concerns commuting signals and supplies no detector threshold for this noncommuting record.
