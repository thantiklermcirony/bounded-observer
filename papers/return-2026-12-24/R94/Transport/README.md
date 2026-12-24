# What expansion does to a population of emitting clocks

[R94 overview](../README.md) · [Pinned R93](../../R93/README.md) · [Two-photon channel](../../R93/Escape/README.md) · [Independent solvers](check.py) · [Checked values](results.txt)

**If all initially resting clocks decay and the universe expands without bound, the cumulative pressure work per clock is exactly its rest-mass gap.** The lifetime and recoil distributions affect the pressure and expansion history along the way. At fixed recoil, splitting the photon energy differently leaves the homogeneous stress unchanged.

This result assumes an isotropic, homogeneous population in an FLRW metric, isolated decays to two free photons and one stable massive daughter, and no absorption or subsequent interactions. The calculation describes mean stress in a large comoving volume. An observed catalogue along a past light cone has a different selection measure.

## 1 · Follow one decay

Use cosmic time $t$, $H=\dot a/a$ and $c=1$. In the parent rest frame $M=m+d$, photon energies sum to $S=d-K$ and daughter momentum has magnitude $`p_*=\sqrt{K(2m+K)}`$, where $0\le K\le d^2/(2M)$. At the emission time $s$, write $D_s$ for daughter energy and $B_s$ for total photon energy, both in the local cosmological frame. For a resting clock $D_s=m+K$, $B_s=S$.

For a moving parent with comoving momentum magnitude $Q$, its physical momentum is $Q/a$, energy $E_M=\sqrt{M^2+Q^2/a^2}$, $\gamma=E_M/M$ and $\beta=Q/(a E_M)$. Let $u$ be the rest-frame cosine of the daughter direction with the boost. Then

```math
D_s=\gamma_s(m+K+\beta_s p_*u),\qquad B_s=E_M(s)-D_s .
```

Along a free geodesic, the physical momentum magnitude redshifts as $1/a$. This follows from $dE/dt=-H(E^2-m^2)/E$ for a particle of mass $m$, obtained by contracting the geodesic equation with the comoving observer field. For $r=a(s)/a(t)$,

$$
B=rB_s,\quad p=r\sqrt{D_s^2-m^2},\quad D=\sqrt{m^2+p^2},
\qquad \mathcal E=B+D,\quad 3\mathcal P=B+p^2/D .
$$

Here $\mathcal P$ is one third of the spatial stress trace integrated per event. Each photon energy individually scales by $r$. At rest and at emission $3\mathcal P=d+mK/(m+K)$. At fixed emission data $\dot{\mathcal E}=-3H\mathcal P$. For an old cohort in an expanding universe the photon pressure density scales as $a^{-4}$ and the nonrelativistic daughter pressure as $a^{-5}$.

## 2 · Add the emission history

Let $dN_0$ be the initial number per comoving volume over masses, momenta and clock types, including a continuum of rates. Assume no initial products. Let $\Gamma$ be the nonnegative hazard per parent proper time, allowed to vary with type and epoch. Survival and the event measure are

```math
L(t)=\exp\left[-\int_{t_0}^t \Gamma(s)/\gamma_s\,ds\right],
\qquad d\mathcal N_s=dN_0\,L(s)\frac{\Gamma(s)}{\gamma_s}\,ds\,d\nu_s ,
```

where $d\nu_s$ is the normalized conditional decay law, including recoil and orientation. Sum over events from $t_0$ to $t$. The full physical densities and pressures obey

```math
\begin{aligned}
a^3(\rho_C,3P_C)&=\int L(t)\left(E_M,\frac{Q^2}{a^2E_M}\right)dN_0,\\
a^3(\rho_\gamma,3P_\gamma)&=\int (B,B)\,d\mathcal N_s,\\
a^3(\rho_D,3P_D)&=\int (D,p^2/D)\,d\mathcal N_s .
\end{aligned}
```

The vector flux averages to zero by isotropy. Number dilution and momentum redshift enter separately. In particular $3P_D/\rho_D$ is the **energy-weighted** mean squared speed. The number-weighted mean can differ even for one daughter mass.

Define $`\mathcal I_t[X]=a^{-3}\int dN_0\,L(t)(\Gamma/\gamma_t)\int X\,d\nu_t`$. Differentiating the upper limit and redshifting the earlier events gives

```math
\begin{aligned}
\dot\rho_C+3H(\rho_C+P_C)&=-\mathcal I_t[E_M],\\
\dot\rho_\gamma+4H\rho_\gamma&=\mathcal I_t[B_t],\\
\dot\rho_D+3H(\rho_D+P_D)&=\mathcal I_t[D_t].
\end{aligned}
```

For isotropic rest-frame emission the mean boost of either product energy cancels the time dilation in its injection rate. Survival still depends on the parent momentum. Since $B_t+D_t=E_M(t)$, the three transfer terms sum to zero exactly.

## 3 · Gravity and the cumulative work

For this sector write $\rho=\rho_C+\rho_\gamma+\rho_D$ and similarly $P$. Then

```math
\int_{t_0}^{t} 3H a^3P\,dt'=a(t_0)^3\rho(t_0)-a(t)^3\rho(t).
```

For initially resting parents, monotone unbounded expansion, finite initial energy and eventual decay with probability one, each original particle contributes $M$ initially and tends to $m$ in comoving energy. Its energy never exceeds $M$. Dominated convergence gives the limiting integral $`\int d\,dN_0`$. With incomplete decay replace $d$ by $d[1-L(\infty)]$. With initial motion, add the initial kinetic energy. This is the integral of $`P\,d(a^3)`$ per comoving volume. It does not imply an observable reservoir of the redshifted energy or a positive late-time pressure floor.

The kernels accept a prescribed $a(t)>0$, including a turnaround. To evolve the geometry, include other separately conserved sectors in $\rho_{\rm all},P_{\rm all}$ and solve

$$
H^2=\frac{8\pi G}{3}\rho_{\rm all}+\frac{\Lambda}{3}-\frac{\kappa}{a^2},
\qquad
\frac{\ddot a}{a}=-\frac{4\pi G}{3}(\rho_{\rm all}+3P_{\rm all})+\frac{\Lambda}{3}.
$$

Conservation propagates the Friedmann constraint from consistent initial data. Each earlier value $a(s)$ affects the massive daughter momenta, so the constraint contains a history integral.

## 4 · Comparison and numerical test

For resting parents, constant $\Gamma$ and the maximum recoil $K=d^2/(2M)$, the photon pair has zero invariant mass. Its total energy and the initial daughter momentum are both $\epsilon M$ with $\epsilon=(1-m^2/M^2)/2$. Then $D/M=\sqrt{1-2\epsilon+\epsilon^2 r^2}$. This recovers the massive density integral of [Blackadder and Koushiappas, equations 13–18](https://arxiv.org/pdf/1410.0683#page=3) and the radiation and daughter equations of [Abellán, Murgia and Poulin, equations 10–16](https://arxiv.org/pdf/2102.12498#page=4) after converting conformal to cosmic time. The momentum distribution here integrates over the physical recoil of the two-photon channel. We use the phase-space stress weighting in the latter paper, which differs from the number average in equations 19–21 of the former. The two-body comparison concerns background stress. The photon multiplicity and spectrum differ.

The [replay](results.txt) tests a deliberately large effect. Set $8\pi G/3=1$, $\kappa=\Lambda=0$, $a(0)=H(0)=1$, with 10% stable dust and 90% initially resting clocks of mass $M=1$, $m=1/4$. Rates are uniform on $[0.5,2.5]$. The [contact interaction](../../R93/Escape/README.md) gives $`d\nu/dK\propto p_*(d^2-2MK)^2`$ since at fixed photon sum the allowed interval for one photon has width $`p_*`$. No parameters were fitted.

| At $t=4$ | Value |
|---|---:|
| Scale factor with decay | 3.395250 |
| Scale factor if all matter stayed cold and stable | 3.659306 |
| $a^3\rho_C,\ a^3\rho_\gamma,\ a^3\rho_D$ | 0.015220, 0.267060, 0.244112 |
| $a^3P$ | 0.103107 |
| Cumulative work, eventual work | 0.373607, 0.675000 |
| $P_D/\rho_D$, number-weighted $\langle v^2\rangle/3$ | 0.057705, 0.054055 |

Run **python -B check.py** with NumPy. One solver iterates the Friedmann integral for $a^{3/2}$ using Chebyshev interpolation. The other evolves acceleration with a time-stepped pressure calculation, placing the exact parent losses at interval midpoints. After step doubling and extrapolation, their final scale factors, Hubble rates and three comoving energy densities agree to within $2\times10^{-8}$ in the chosen units. Independent checks use boosted momenta, the two-body limit and the integrated work. This is a homogeneous kinetic example. No emitting species, decay law or fit to our universe is established.
