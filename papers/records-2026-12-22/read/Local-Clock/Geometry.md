[All studies](../../ORDER.md) · [Original source](../../collection/Local-Clock/Geometry.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A local area variable and a travelling gravitational degree of freedom

[Chapter guide](README.md) · [Signal and record](Test.md) · [Energy and support](Cost.md) · [Earlier homogeneous model](../Expanding-Clock/Signal.md)

**Question.** Can the clock respond to a field that takes time to cross the room? An energy label entering the same global square root as every distant object is a poor way to pose this question. Here an area variable orders the events, a gravitational wave carries the signal and the equation for spatial momentum includes the two instruments.

The construction is a **symmetry-reduced model with added matter**. We give a covariant classical action, solve the constraints on the stated branch, and quantize the propagating fields and finite internal degrees of freedom after reduction. We do not construct a quantum operator for the full nonlinear four-metric. All conclusions about local signalling concern the remaining spatial direction. Both instruments extend around the two symmetry orbits.

## 1. Geometry and matter

Use a marked three-torus with periodic longitudinal coordinate and two orthogonal spacelike Killing directions $y,z$. In the symmetry class considered let
$$
 ds^2=\gamma_{ab}(x)dx^a dx^b+R(x)(e^{P(x)}dy^2+e^{-P(x)}dz^2).
$$
$R>0$ measures area per unit marked coordinate cell. $P$ is a polarization, the logarithm of the ratio of the two transverse length scales. The two-dimensional base metric has signature $(-,+)$. Fix units of the transverse coordinate volume and Newton coupling so the Einstein action after integration and one integration by parts reads

```math
 I_g=\int\sqrt{-\gamma}\left[R\,\mathcal R_\gamma+
     \frac{(\nabla R)^2}{2R}-\frac R2(\nabla P)^2\right]d^2x .
```

For example put $U=(\log R+P)/2,\ V=(\log R-P)/2$. Before integrating by parts the scalar curvature is $\mathcal R_\gamma-2\Box(U+V)-2[(\nabla U)^2+(\nabla V)^2+\nabla U\cdot\nabla V]$. The determinant supplies a factor $R$. This gives the stated signs. The polarized Gowdy reduction and rescaled vacuum field are established results. See [Corichi, Cortez and Mena Marugán §§II–IV](https://arxiv.org/pdf/gr-qc/0603006#page=3) and [Ringström's review](https://link.springer.com/article/10.12942/lrr-2010-2). The following apparatus is an additional assumption.

Add a massless scalar $\chi$ for the subsequent classical message and two complex multiplets $\psi_D$ for sender and receiver. Components label the finite internal states, including any initially ready memories. Use

```math
 I_m=\int\sqrt{-\gamma}\left[-\frac R2(\nabla\chi)^2
             -\nabla^a R\, j_a+(\nabla R)^2 V_m\right]d^2x,
```

```math
 j_a=\frac i2\sum_D(\psi_D^\dagger\partial_a\psi_D
             -\partial_a\psi_D^\dagger\,\psi_D),\qquad
 V_m=\sum_D\psi_D^\dagger H_D(R,P,\chi)\psi_D .
```

The $H_D$ are finite Hermitian matrices, local in their three arguments. In the protocol they are linear in at most one of $`\sqrt R\,P,\sqrt R\,\chi`$ at any time, or are internal matrices only. A given instrument has no access to the other one's variables. The first-order current enforces motion along the gradient of area with no independent spatial propagation. This is a designed matter law. It is important to check its stress rather than assume the stress of ordinary dust.

**Local meaning of the marks.** A classical four-dimensional realization within this ansatz can use two angular material labels $Y^1,Y^2$ with unit winding along $y,z$. Put $B^{ij}=g^{\mu\nu}\partial_\mu Y^i\partial_\nu Y^j$. On a patch with positive $B$ the local quantities $(\det B)^{-1/2}$ and $\frac12\log(B^{22}/B^{11})$ agree with $R,P$ for the ansatz. In the matter action replace $\sqrt{-\gamma}$ by $\sqrt{-g}/R$ after normalizing the transverse coordinate volume. Contract derivatives with the projection

```math
 g^{\mu\nu}-\nabla^\mu Y^i (B^{-1})_{ij}\nabla^\nu Y^j .
```

Use the label expressions for $R,P$ in the matter terms only. An auxiliary scalar and a Lagrange multiplier can impose the algebraic value of $R$ before differentiating. The multiplier equation sets $R$ and its partner determines the multiplier. This avoids treating higher derivatives of the angular labels as independent measurements.

All fields except the labels are orbit invariant on this sector. The unused mixed equations vanish by reflections of either orbit coordinate together with the corresponding label, which preserve the action. The matter label equations reduce to transverse divergences of orbit-independent functions, or follow from diffeomorphism invariance and independence of the two label gradients once the other equations hold. Variations of the base metric, area and polarization give the remaining components. This construction supplies a local classical reading of the marks given the material fields. Neither stability off this sector nor a mechanism for generating the winding labels has been proved.

## 2. Local time and constraint propagation

The base kinetic terms including the current and interaction are invariant under rescaling the two-dimensional metric. The trace of its equation therefore gives $\Box_\gamma R=0$. Restrict to a cylinder with timelike future-increasing area. Put $t=R$ and choose the conjugate spatial coordinate $x$ using the closed Hodge dual of $dR$ with the desired orientation, so $\gamma=e^{2\sigma}(-dt^2+dx^2)$. We choose the sector in which the period of $x$ is $2\pi$. This is a global calibration fixed once. The functions $H_D$ act on local values of $R$, with no instantaneous estimate of the complete longitudinal volume. Timelike area and this symmetry class remain essential. Proper time along an instrument is $e^\sigma dt$.

In this gauge the multiplet action is exactly $`\int(j_t-V_m)\,dt\,dx`$. The equations are
$$
 i\partial_t\psi_D=H_D\psi_D,\qquad
 \partial_t(t F_t)-t F_{xx}=-\partial_F V_m,\quad F=P,\chi .
$$
The wave equations have speed one in these coordinates, which is also the null speed of the base metric. Each $\psi_D^\dagger\psi_D$ is constant at fixed $x$. The internal states change. In the absence of signals there is no channel for communication between positions through the instrument fields.

The apparatus contribution to the base stress, using $`T_{ab}=-2\,\delta I_m/(\sqrt{-\gamma}\,\delta\gamma^{ab})`$ at fixed $R,P$, is

```math
 T^{\rm app}_{ab}=2R_{(a}j_{b)}-2R_a R_b V_m+
 \gamma_{ab}(-\nabla R\cdot j+(\nabla R)^2 V_m).
```

On shell $j_t=V_m$, so $`T^{\rm app}_{tt}=T^{\rm app}_{xx}=0`$ and $`T^{\rm app}_{tx}=j_x`$. This unconventional stress is a price of comoving first-order motion. The apparatus cannot be counted as positive-pressure ordinary material by itself. See [the independent energy check](Cost.md).

Define
$$
 E=\frac t2\sum_{F=P,\chi}(F_t^2+F_x^2),\qquad
 J=t\sum_{F=P,\chi}F_t F_x+j_x .
$$
Varying the base metric gives
$$
 \sigma_t=E/2-1/(4t),\qquad \sigma_x=J/2.
$$
In fact the curvature term gives $(\gamma_{ab}\Box_\gamma-\nabla_a\nabla_b)R$, whose $tt,tx$ entries are $\sigma_t,\sigma_x$, and the area kinetic term contributes $1/(4t)$ to the first. The remaining area equation follows from the base diffeomorphism identity since $dR$ is nonzero. For smooth data,
$$
 \partial_t j_x=\sum_D\psi_D^\dagger(\partial_x H_D)\psi_D
             =\sum_{F=P,\chi}(\partial_F V_m) F_x,\qquad
 J_t=E_x .
$$
The spatial derivative on $H_D$ is through its local field arguments. Omitting apparatus momentum from $J$ loses the first identity's contribution and would generally break the metric reconstruction. The initial condition $`\int_0^{2\pi}J\,dx=0`$ is preserved. Integrating the two first-order equations then gives a single-valued classical $\sigma$ up to a constant. The spatial integral is for reconstruction. Neither wave propagation nor the instrument readout consults it.

In the gauge-fixed action the base kinetic terms for $F$ are $t(F_t^2-F_x^2)/2$. The gravitational term involving $\sigma$ reduces to a boundary derivative at $R=t$, and the area kinetic term contributes a field-independent function of $t$. With $`X=\sqrt t\,P`$ and $`Y=\sqrt t\,\chi`$, integrate the cross kinetic terms by parts. Apart from the global pair associated with the period and overall conformal normalization, the reduced generator is

```math
 K(t)=\frac12\int\sum_{Z=X,Y}\left[\Pi_Z^2+Z_x^2+\frac{Z^2}{4t^2}\right]dx
          +\int V_m\,dx,\qquad \Pi_Z=Z_t .
```

For instance $tF_t^2=(Z_t-Z/(2t))^2$ gives the positive mass term in the Hamiltonian after that boundary change. The remaining constraint generates rigid translations, with density $\sum_Z\Pi_Z Z_x+j_x$ up to a spatial derivative. The evolution of the global conformal normalization does not feed into $K$ or the internal measurement. Fixing the period sector is a reduction, with no claim of a normalizable eigenstate for a continuous global momentum and its conjugate simultaneously.

## 3. What is quantized

Set $\hbar=1$. Work on $1000\le t\le1012$. Quantize $X,Y$ as independent real fields on the circle with the initial data in [Test](Test.md). The free evolution exists on the chosen Fock space. For positive frequency $n$, use variation of constants with modes $e^{\mp in(t-1000)}/\sqrt{2n}$. In the free rotating frame both coefficient derivatives are bounded by $\mu^2(t)/(2n)$ times the sum of the coefficient moduli, where $\mu^2(t)=1/(4t^2)$. Thus the coefficients stay uniformly bounded, and the negative-frequency mixing amplitude is $O(n^{-1})$. Its integral contains a nonoscillating term already proportional to that mixing and an $e^{-2in(t-1000)}$ term. One integration by parts in the latter, using smooth $\mu^2$ and the derivative bound, improves the result to $O(n^{-2})$. Both the sum of squared amplitudes and their energy-weighted sum converge. The zero modes are two finite quantum oscillators. Take finite-mode squeezed vacua with positive overlap and pass to their norm limit, as the sum of single-pair overlap deficits converges. Finite excitations then give a dense domain. See also the [unitary Gowdy construction](https://arxiv.org/abs/gr-qc/0603006).

Use the one-particle sector of each distinguishable first-order multiplet. On $L^2(S^1,dx)$ tensored with its finite internal space the interaction is multiplication by the appropriate local matrix. Positions $d_A,d_B$ are conserved labels. A normalized joint wavefunction is

```math
 (2\pi)^{-1/2}\,\varphi(d_B-d_A-\pi),\qquad
 \int_{S^1}|\varphi|^2=1,\quad
 \mathrm{supp}\,\varphi\subset[-0.01,0.01].
```

Use a smooth periodic bump. It fixes relative distance without a preferred origin. Initially the two internal states and the two fields factor independently of position. The position wavefunction need not factor. Every operation and readout is diagonal in these labels, so its expectations are averages with the positive weight $|\varphi|^2$. No position measurement or selection of successful locations is used. This argument does not cover general operations on position or momentum.

The remaining momentum is the normal-ordered field translation generator plus $\sum_D i\partial_{d_D}$ in the sign convention of §2. The former commutes with $Z(x)$ up to $-i\partial_x Z(x)$, the latter differentiates $Z(d_D)$ with the opposite sign. More rigorously, at symmetric Fourier cutoff all propagators commute with simultaneous translations. Hence so do their strong limits. The initial state and final bit are translation invariant. Intermediate states remain in the zero eigenspace of **total** momentum even where individual derivatives have no finite second moment. This uses the group action and avoids subtracting two infinite variances.

## 4. The point interaction is a time integral

For a diagonal control branch use a real compact pulse $h$ with interaction $-h(t)Z(d_D)$. In the interaction picture the propagator at cutoff is a Weyl displacement by the time integral and a scalar phase, because the commutator at two times is a number. At fixed position this phase is independent of the position by translation symmetry. For the convention of [Test](Test.md) the phase angle is

```math
 -\frac12\int_{s>u}h(s)h(u)\,\omega(Z(s,d_D),Z(u,d_D))\,du\,ds .
```

A predetermined diagonal rotation cancels it, separately for each branch. No compensation of the phase **between** the two stations is allowed. Put each compensator inside the pulse as a diagonal matrix times a smooth unit-integral profile. Its value depends on the specified local schedule, common period and field equation. Its calibration is an input.

For a partial or complete pulse the smeared coefficient at frequency $n>0$ is uniformly $O(n^{-3/2})$. Integrate the leading oscillation by parts once, including any upper-end term. The mode remainder is $O(n^{-3/2})$ even before integration by the integral equation in Test. This gives a square-summable displacement. In the phase, integrate the earlier time first. The product of this bound with the instantaneous $O(n^{-1/2})$ is summable. The phase and Weyl transformations therefore converge. For finitely many sequential controls the same holds by products. For overlapping pulses at the two sites the control projectors commute. The identical estimates apply to the mixed time integrals. One may order the sender first whenever all inverted time pairs are spacelike, since the limiting mixed commutator vanishes there. This covers the timing scan. It does not confer exact causal support on a truncated Fourier series.

Internal-only gates are ordinary finite unitaries. The reduced construction makes no operator claim for pointwise curvature or the metric conformal factor. The classical constraint reconstruction in §2 and invariance of the quantum state under residual translations are different statements. [Cost](Cost.md) discusses the distinction.
