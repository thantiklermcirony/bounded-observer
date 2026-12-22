[All studies](../../ORDER.md) · [Original source](../../collection/Scattering/Bridge.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can the same geometry support the scattering experiment?

[Guide](README.md) · [Scattering conventions](Source.md) · [Collision equations](../Adaptation/Geometry.md) · [Plane reduction](../Correction/Levels.md)

**Freezing the transverse area exactly removes the classical collision.** Allowing slow expansion restores classical waves. A further difficulty arises for a quantum packet. Under the direct weak-coupling identification below, the packet can change its own mass scale appreciably even when the area changes by a tiny fraction.

## 1. Two exact Einstein constraints

Keep $\kappa=4K$, $\Lambda=0$ and the flat transverse orbits. Before choosing area coordinates write
$$
 g=h_{ab}dX^a dX^b+r^2(dy^2+dz^2),\qquad \mathcal A=r^2 .
$$
Use a unit coordinate cell and signature $(-+++)$. Let $\mathsf T$ be the total four-dimensional source and $\Theta=h^{ab}\mathsf T_{ab}$ its **longitudinal** trace. For isotropic transverse pressure the warped metric and trace-reversed Einstein equation give

```math
 R_{ij}=-\tfrac12\Box_h\mathcal A\,\delta_{ij}
       =-\frac{\mathcal A}{4K}\Theta\,\delta_{ij},\qquad
 R_{ab}=R_{ab}[h]-2r^{-1}\nabla_a\nabla_b r .
```

The first formula follows from $`r\Box_h r+|\nabla r|_h^2=\Box_h(r^2)/2`$. Transverse pressure cancels from that equation.

* **Constant area.** The base Einstein tensor $G_{ab}[g]$ vanishes because $R_{ab}[h]=h_{ab}R[h]/2$ in two dimensions. Thus every base stress component must vanish. For the classical determinant-one field, the energy density is a positive sum of current squares. Both currents vanish, and the area clock stops.
* **Harmonic area.** The earlier choice $h=e^{2\sigma}(-dt^2+dx^2)$ and $\mathcal A\propto t$ requires $\Theta=0$. The classical kinetic currents satisfy this condition. A nonzero total longitudinal trace forces $\Box_h\mathcal A=\mathcal A\Theta/(2K)$. It also spoils the free clock ansatz $\phi_3=c\log(\mathcal A/\mathcal A_0)$ since $\nabla_a(\mathcal A\nabla^a\phi_3)=c\Box_h\mathcal A$.

The flat massive theory cannot supply a traceless stress operator. In units $\hbar=1$ and normalization $\langle p'|p\rangle=2E(2\pi)\delta(p'-p)$, its vacuum-subtracted forward stress matrix element is $2p_a p_b$, with trace $-2m^2$. Integrating the time row to obtain translation generators fixes that row, and boosting fixes the rest. See [Babujian, Foerster and Karowski, Eq. 5.18 and following](https://arxiv.org/pdf/1308.1459#page=25). Thus directly substituting that stress divided by $\mathcal A$ cannot preserve the old equations for arbitrary states. A compensating source or modified effective equation would need derivation.

## 2. Slowly changing area and a rapidly changing gap

There are genuine slow classical patches. In the [clock sector](../Adaptation/Geometry.md) with $c=1/2$, take $T\le t\le T+d$, $|P|,|Q|\le M$. The fractional area change is $d/T$. Along any future base causal curve the constraints give
$$
 0\le\Delta\sigma\le4(T+d)M^2d.
$$
Both bounds can be small for weak pulses. The exact matter equation still contains $-A/t$ in the notation of that chapter. A classical Lax representation exists for linearly time-dependent coupling [Hoare, Levine and Tseytlin, Eq. 2.8 and Table 1](https://arxiv.org/pdf/2008.01112#page=6). It does not establish a stationary quantum scattering operator.

Write $W=n_0I+i\boldsymbol n\cdot\boldsymbol\sigma$ with $n\in S^3$. The duplicated block action reduces to

```math
 -\tfrac12\int\sqrt{-h}\,F\,\partial_a n\cdot\partial^a n\,d^2X,\qquad F=\kappa\mathcal A .
```

With the ordinary two-dimensional matrix trace in [the flat action](Source.md), the coefficient comparison is $F=2/g_0^2$. For quantization the cell must represent a specified physical transverse area, for example a torus with only its uniform mode retained. An arbitrary bookkeeping cell on an infinite plane cannot set a particle mass. A localized transverse packet excites omitted modes. Even on a square torus, using only the uniform mode calls for checking collision energies against the transverse momentum scale $2\pi/\sqrt{\mathcal A}$ and matching the omitted fluctuations.

**Conditional test.** Identify $F$ directly with the bare inverse coupling of a frozen flat $O(4)$ model at fixed proper cutoff $\mu$. Its standard weak-coupling gap scales as

```math
 m(F)=C\mu\, F^{1/2}e^{-\pi F}[1+O(F^{-1})] .
```

This follows by setting $n=4$ in [Allés, Buonanno and Cella, Eqs. 1–2](https://arxiv.org/pdf/hep-lat/9608002#page=1). See also [Volin on the mass gap](https://arxiv.org/abs/0904.2744). The matching to gravity is an assumption. For increasing $F$,
$$
 \log(m_2/m_1)=-\pi\Delta F+\tfrac12\log(F_2/F_1)+O(F_1^{-1}).
$$
As $F_1\to\infty$, a gap ratio tending to one requires $\Delta F\to0$. A vanishing fractional change alone is insufficient.

## 3. A focusing test for that limit

On an affinely parametrized future base null ray $0\le\lambda\le L$, let $k=d/d\lambda$, $r_0=r(0)$ and $`\mathcal T_{kk}=\mathcal A\,\mathsf T(k,k)`$. Assume ordinary Einstein sourcing, including any renormalized contributions, and growing timelike area gradient so $r'>0$. Contraction of the base equation gives $r''=-\mathcal T_{kk}/(4Kr)$. Integrating once with weight $\lambda$ gives the exact identity

```math
 \boxed{\Delta F=8Kr_0 Lr'(L)+4K(r(L)-r_0)^2+
 2\int_0^L\lambda\,\frac{r_0}{r}\mathcal T_{kk}\,d\lambda .}
```

The weighted moment is invariant under constant rescaling of the affine parameter with its origin fixed. **If this moment stays bounded below by a positive constant, the frozen-gap limit above is impossible.** The implication needs no pointwise energy condition.

For scale, normalize $k=(1,1)$ in an incoming flat frame. A freely crossing point packet with momentum $p$ and energy $E$ has $\mathcal T_{kk}=(E-p)^2\delta(x-x_0-pt/E)/E$, hence integrated flux $E-p$. For a nonnegative total flux at least $\alpha m$ with centroid at least $\beta/m$ from the start, the moment is at least $(r_0/r(L))\alpha\beta$. Fixed positive $\alpha,\beta$ suffice. Such separations matter when preparing narrow momentum packets, since $`\Delta x\,\Delta p\ge1/2`$. Localization alone does not prove this stress bound for a quantum state.

This obstruction tests a specific proposed limit. A different coupling match, a changed gravity equation or compensating quantum stress could alter it. A valid transfer still needs a renormalized source consistent with the clock, localized incoming and outgoing states, and control of the scattering error over their full overlap and separation. The fixed-background calculation supplies none of these by itself.

## 4. Let the phase clock and area disagree

Keep $U=e^{i\chi H_3}\mathrm{diag}(W,W)$ from the [clock sector](../Adaptation/Geometry.md), now with independent relative phase $\chi$. Its generator commutes with the blocks and is trace-orthogonal to their currents. The determinant stays one. Its kinetic equation is $\nabla_a(\mathcal A\nabla^a\chi)=0$. For a massive effective signal sector assume this clock equation and ordinary Einstein sourcing survive, including the clock's own stress. This requires checking the effective action. The classical clock contributes zero longitudinal trace.

Choose an initial area reference $T>0$, a nonzero calibration $c$ and a continuously tracked phase. The discrepancy obeys
$$
 d=\log(\mathcal A/T)-\chi/c,\qquad
 \boxed{\nabla_a(\mathcal A\nabla^a d)=\mathcal A\Theta/(2K)} .
$$
This follows by subtracting clock conservation from the transverse Einstein equation in §1. Thus a longitudinal trace can drive a difference between two readings already present in the field and metric.

Where $\chi/c$ increases with timelike gradient, take $t=T e^{\chi/c}$ and $dx=\pm(\mathcal A/c)\star_h d\chi$. The latter one-form is closed by the clock equation. These are local orthogonal coordinates with

```math
 \mathcal A=t e^d,\qquad h=e^{2\sigma}(-e^{2d}dt^2+dx^2),\qquad
 \partial_t(t d_t)-\partial_x(t e^{2d}d_x)
 =-\frac{\sqrt{-h}\,\mathcal A\Theta}{2K}.
```

Here $t$ labels clock readings. For example the original block kinetic equation becomes $\partial_t(tJ_t)=\partial_x(t e^{2d}J_x)$ with $J_a=-iW^\dagger\partial_a W$. The canonical time weight survives. Setting $d=0$ recovers the earlier area gauge only for vanishing trace and compatible data.

Let $n$ be the future clock normal and $d\ell$ proper length on a clock slice. With periodic boundaries or vanishing edge flux and convergent integrals,

```math
 \mathcal Q(t)=\int\mathcal A\,n(d)\,d\ell=t\int d_t\,dx,\qquad
 \boxed{\Delta\mathcal Q=-\frac1{2K}\int\sqrt{-h}\,\mathcal A\Theta\,dt\,dx}.
```

For a reduced point-particle action $`-\sum_i\int m_i(\mathcal A)\,d\tau_i`$ the contribution to $2K\Delta\mathcal Q$ is $`\sum_i\int m_i(\mathcal A)\,d\tau_i`$. Varying $h$ at fixed area gives the longitudinal trace through $u^a u_a=-1$. Area-dependent masses also contribute transverse pressure on varying $\mathcal A$. For an interacting field the source needed here is its total longitudinal trace integrated with the actual lapse. A flat-space stress contrast alone gives no elapsed clock discrepancy without that matching and the initial data.
