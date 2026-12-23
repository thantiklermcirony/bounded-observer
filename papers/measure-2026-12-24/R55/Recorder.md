# A packet, a field and the memory that reads it

**R55 · A conditional bound on joint quantum dynamics**  
[Guide](README.md) · [Interactive design](index.html) · [Exact arithmetic](budget.py) · [Numbers](budget.txt) · [Formal implications](Load.lean)

## Result and status

Consider the effective Hamiltonian below on an expanding three-torus. It includes flying quantum packets, stationary registers, smooth spatial contact masks, a scalar field, all register controls, an input pulse and a receiver pulse. Motion couples to the same field the receiver samples. The flying packets can change their motion and become entangled with that field. We do not use a different externally supplied trajectory on each signal branch.

**For either input sign the final stored answer is correct with probability above 0.999524** at the stated design values. The proof compares two joint states and includes all 29,472 handovers. It makes no assumption of independent errors. The construction uses finite patches, private ports, exact clocks and a chosen operator law. It answers an existence question in this model. No observed success rate or derivation of this law from boundedness is claimed.

There are two mathematical steps of different status.

1. The [classical reduction](Stress/README.md) derives the coupling of an extra conserved weak stress to the scalar sector of this background. Its local trace equation also gives an [observer bound](Clock.md) without computing the full scalar metric.
2. We **choose** a finite-band quantization of massive slots and a Hermitian promotion of that reduced interaction. We check the free stress conservation identities and prove a joint error bound for this choice. Deriving the same regulated Hamiltonian from a fully constrained quantum theory with dynamical matter, including boundary terms, transverse gravity and the control infrastructure, is open. In particular the classical integration by parts used for a prescribed stress is not a derivation for arbitrary noncommuting operators.

## 1. Geometry, hardware and branch labels

Use $\hbar=c=1$, time $\tau$ and distance in $H_0^{-1}$ and energies in $H_0$. Coordinates are periodic with side $1/5$ and normalized spatial mean $\langle\cdot\rangle$. The scale factor $b$ starts at 1 and
$$
 v=b^3,\quad h=\dot b/b=1+2/v,\quad K=6/v,\quad a^2=K/(3hb^2),
 \qquad z=(v-1+2\log v)/3,\quad \dot z=vh^2.
$$
At the end $z=11/2$, $v<13$, $\tau<1$ since $v=3\exp(3\tau)-2$. The action coefficient is $\mathcal A=10^{60}$. The [wave note](Wave/README.md) fixes the scalar field normalization and reference Gaussian state. Its free evolution from launch would reach the instantaneous vacuum at $z=1$. The coupled field is never reset.

The sender B is centered at zero. The receiver A is centered at $(1/20,0,0)$. Each uses $N=17^3$ shares in a radial ball of radius $r=1/50$ with a grid of spacing $\ell=1/400$ extending to its bounding cube. Each share has its own stationary qubit at the hub. A noncentral share also has a stationary qubit at its local site. These stationary registers belong to the comoving host and have fixed resting profiles. Each outward or return leg uses a separate moving blank with an internal qubit. A central share stays home. A final stationary blank is the memory. There are $3(N-1)=14736$ traveling blanks. Counting two resting slots per leg plus the seeds and memory bounds the whole population by 44,211. Every slot has positive dimensionless rest mass $M=10^{13}$. Spare resting slots may be left inert.

The prescribed operations are as follows.

| Material time $z$ | Ideal reference operation |
|---|---|
| 0 to 1/8 | B distributes its seed, a definite sign $t=\pm1$ |
| 1/8 to 1/4 | A distributes a positive $X$ seed in a superposition of the two unanimous sign strings |
| Starting at 3/8 | Each noncentral wire moves to its local site by two SWAPs |
| 1 to 2 | B emits its signed pulse |
| 2 to 3 | A senses the wave |
| Starting at 31/10 | The A wires return to their hub slots through two SWAPs apiece |
| 5 to 21/4 | A undoes the encoding |
| 21/4 to 11/2 | A writes its seed's $Y$ answer to the memory |

All blanks start at positive $Z$. Encoding uses one commuting projector $(I-Z_{\rm seed})(I-X_j)/4$ for each other qubit. The inverse is the same circuit. The writing projector is $(I+Y_{\rm seed})(I-X_{\rm memory})/4$. A gate with projector $P$ and area $\pi$ performs $I-2P$. Positive $Y$ means a positive sender sign. The encoding makes an entangled state and does not copy an unknown qubit to independent outputs.

For every traveling blank, start with the [explicit packet and launch center](Arrival/README.md) at comoving momentum ratio $5/4$ in the assigned direction. The blank passes the origin of its leg at the listed start time and reaches the other end before its deadline. On the reference evolution the state travels by the exact permutation of wire labels. This is the comparison state used below. The actual passage through each aperture is part of the Hamiltonian.

## 2. The actual interaction

Write $S$ for the original mean-one radial polynomial in the [wave calculation](Wave/README.md), and $C$ for the same normalized shape at radius $1/1600$. For the signal use the [partition](Local/README.md) $W_j$. B has profiles $S W_j$, A has $T_j=-r^2\Delta(S W_j)$, each translated to the proper laboratory. Write $U_B=\sum_j SW_j Z_j$ and $U_A=\sum_j T_j Z_j$ using **stationary** site labels including the central one. Set $f(x)=(2x-1)(1-(2x-1)^2)^3$ within the unit interval, zero outside. Use
$$
 R_{\rm signal}=\frac{h^2}{2\sqrt{\mathcal A}}
 \left[23.5 f(z-1)U_B+\frac{f(z-2)}{200000}U_A\right].
$$
In a unanimous string these reduce exactly to the signed profiles in the reference wave calculation. Each $T_j$ has zero spatial mean, protecting A from a common direct phase. All overlaps within a lab, including gradients and contacts, are retained. No linearization of the register unitaries in the signal strengths is made.

For a control of width $w$ in $z$ use $q_w=140s^3(1-s)^3/w$, with $s$ the fractional position in the window, zero outside. It has unit integral. Add
$$
 R_{\rm gate}=\frac{\pi h^2}{\mathcal A}\sum_i q_{w_i} C_i P_i,
$$
with $C_i$ centered on the interaction site. For a handover, the window is centered on the nominal crossing and has width $10^{-5}$. The operator is the compression of
$$
 P_i=\xi_i(X_{\rm move})(I-\mathrm{SWAP})/2 .
$$
The stationary partner is at the port center. The mask $\xi_i$ is smooth, in $[0,1]$, one up to radius $0.00005$ and zero beyond $1/1600$. For example use the partition taper of the [local profiles](Local/README.md) on the intervening radial interval. The position multiplier commutes with the label projector. Compression onto the orbital band preserves positivity and the upper bound one. Different simultaneous contacts have distinct moving slots and wires. Each leg's two contacts are temporally disjoint. The other control projectors and their widths are specified in §1.

### The moving stress

Use one-particle Fourier space on the torus projected on $|p|\le1.3M$. The free Hamiltonian is $H(p)=\sqrt{M^2+|p|^2/b^2}$ in $\tau$, equivalent to the conformal propagation in the [packet proof](Arrival/README.md). The prescribed starting packets lie strictly within this band. All position multipliers and stress matrices are compressed onto it. This is a regulator with a cost. Its exact position kernel is spatially nonlocal. The result is for this regulated effective interaction.

For mode vector $\mathbf k=p-p'$ write $k=|\mathbf k|$, $H=H(p)$, $H'=H(p')$, $`e_*=(H+H')/2`$, $`j_*=(p+p')/2`$. For each moving slot use matrix elements of $e,j,\Pi$ from $p$ to $p'$ equal to

```math
 \frac{C_{\mathbf k}}{\mathcal A v}
 \left(e_*,\ j_*,\
 \frac{j_*j_*^\mathsf T}{b^2e_*}+
 \frac{d_*}{2}(I-\hat k\hat k^\mathsf T)\right),
```

where

```math
 d_*=\frac{|p|^2/H+|p'|^2/H'}{2b^2}-
           \frac{|j_*|^2}{b^2e_*}\ge0.
```

For $k=0$ the correction is zero and the transverse term is omitted. Sum the slots on their tensor product. Stationary slots contribute $M C(x-X_i)/(\mathcal A v)$ to $e$ only. The correction makes the trace consistent with the time derivative of $`e_*`$. It is one choice of transverse stress. Only its longitudinal projection enters the scalar force.

Indeed $`b^{-2}\mathbf k\cdot j_*=(H-H')e_*`$, and the divergence of the stress matrix has coefficient $`(H-H')j_*`$. The free Heisenberg frequency is $H'-H$. Also $`\dot e_*=-h\,\mathrm{tr}\,\Pi_*`$ with the common scale removed. Thus the free operator components obey both conservation identities of the [classical calculation](Stress/README.md), including the factors of $v$. Band projection commutes with free propagation. The checks concern the free current, the order at which the classical reduction is performed. The exact interacting current need not be separately conserved. The [algebra](Load.lean) and [replay](budget.py) check the key relations.

For each Fourier coefficient a fixed shift is a weighted partial permutation. The operator norms of $e_{\mathbf k}$, the longitudinal pressure $`(p_L)_{\mathbf k}`$ and the component of $j_{\mathbf k}$ along $\mathbf k$ are bounded by $E |C_{\mathbf k}|/(\mathcal A v)$ where $E=10^5 M$. This uses $H<2M$, $`|j_*|\le e_* b`$, $`|j_*|\le1.3M`$ and fewer than 50,000 slots. Define $G=e/(2h)$, $`\mu=3\Delta^{-1}\mathrm{div}\,j/2`$ and $p_L=\Delta^{-1}\partial_i\partial_j\Pi_{ij}$, last two with zero mean. Then $`\|\mu_{\mathbf k}\|\le3E|C_{\mathbf k}|/(2k\mathcal A v)`$ for $k>0$.

### Hamiltonian and initial conditions

Put $R=R_{\rm signal}+R_{\rm gate}$ and $F=R/(2hK)$. Use the free Hamiltonians of the slots and of the mean-free field $\chi$ in the [wave note](Wave/README.md). With $`\{U,V\}=UV+VU`$, the interaction is

```math
\begin{aligned}
 H_{\rm int}/(\mathcal A v)=
 \Big\langle & R+a^2|\nabla F|^2-K^2 F^2
 -(2a^2\Delta F+2KG-3p_L)\chi\\
 &-K\{G,F\}-\{G,\mu\}\Big\rangle-\bar G^2 .
\end{aligned}
```

Here spatial averages of products are taken after forming the products. There is no averaging of distinct sources before multiplication. The anticommutators implement a symmetric ordering. The $R$ term integrates to the prescribed order-one gate angles. Using the controls in this same interaction adds a scalar field drive and quadratic contacts.

Take the initial product of the free packets, the specified label state and the free reference Gaussian in these canonical variables. In particular the canonical field has zero initial mean momentum. This differs from setting the initial physical $q$ and $\zeta$ both to zero for a classical load carrying longitudinal flux. In the classical analogue, $\dot\chi_i=0$ means $Q_{\perp,i}=-\mu_i/K_i$ rather than zero. We do not use a classical blank-geometry bound as a quantum bound. The Hamiltonian describes only the reduced scalar sector. A general completion on a closed space would have to satisfy the total momentum constraint, including compensation for packet momentum fluctuations, and specify the transverse and homogeneous gravitational degrees of freedom.

The interactions define a unitary in the free interaction picture. Here is a construction for the stated model. The number of slots and their band dimensions are finite. At any time the extra terms are bounded matter operators plus linear oscillator forces whose operator coefficients have square-summable norms. For the load see §3. For signal and gate forces square summability follows from two spatial derivatives in $L^2$ and the positive lowest wave number. The bounds are uniform on the finite interval and the coefficients continuous in that norm. A term linear in creation or annihilation operators on occupation numbers up to $m$ has norm bounded by a constant times $\sqrt{m+1}$ there. This follows from the annihilation estimate by Cauchy–Schwarz and its adjoint on neighboring sectors. On a finite-particle vector up to $m$, the $`j`$th ordered Dyson term is therefore bounded by

```math
 (C_*|\tau-\tau_i|)^j \sqrt{(m+j)!/m!}/j!
```

times the input norm. This and the differentiated series converge even with any fixed polynomial weight in particle number. Equivalently apply finite mode and occupation cutoffs and take the strong limit on this dense domain. Each term converges by the square-sum bound and each series has the same summable majorant. The reverse-time evolutions converge as well, giving inverse isometries. Coherent reference vectors have all the number moments needed for the integral estimate below, by finite-particle approximation. This argument does not extend to the singular load discussed in [the obstruction](Stress/README.md).

## 3. Joint error proof

Define the reference evolution by leaving the orbitals free, setting load couplings to zero, applying the exact spin-only gates **throughout** their finite windows, and keeping the full field coupling and contacts of the two signal pulses. During a gate the reference omits the gate's field coupling and quadratic contacts. Register projectors during an outward or return leg act on the assigned moving and stationary labels. The ideal masks are one. The final reference probability follows from the [interval calculation](Wave/results.txt), since the inverse encoding restores the logical qubit at the hub. It exceeds 0.999525 for each input.

Let $\Psi_0$ denote this trajectory. The actual comparison uses

```math
 \|\Psi_{\rm actual}(\tau_f)-\Psi_0(\tau_f)\|
 \le\int_{\tau_i}^{\tau_f}
 \|(H_{\rm actual}-H_{\rm ref})(\tau)\Psi_0(\tau)\|d\tau .
```

Differentiate $U_{\rm actual}(\tau_f,\tau)\Psi_0(\tau)$ and integrate. This evaluates each error on the **reference** state. It includes entanglement of the actual motion, packets that miss and subsequent failures. There is no projection back onto successful arrivals. The comparison need not divide by a final probability or average over unmeasured paths.

**Field along the reference.** The [time modes](Wave/README.md) have $C_0>1$ and $|g_k|\le1$ forward from $z=1$. Back to launch, the energy inequality reversed gives $|g_k|\le C_0/(va)<2$ since $va$ increases. On either of the signal windows the displacement path for coefficient $`q_*`$ and profile $P$ is bounded by

```math
 |q_*|\,D(P)(59/4000)/8,\qquad
 D(P)=(\langle|\nabla P|^2\rangle\langle|\Delta P|^2\rangle)^{1/4}.
```

Use $\sum k^3|P_k|^2\le D(P)^2$, the integral $\int |f|=1/8$ and $v^{4/3}/(12(v+2)^2)<59/4000$. The path bounds for $S$ and $T$ use $D(S)<160000$, $D(T)<7100000$. Thus even **inside** a pulse, reference field amplitudes have norm below 7000. At most two coherent branches occur for a definite sender sign. Their register labels are orthogonal, including during spin-only gates. During the signal pulses the diagonal labels are conserved.

**Load driving the field.** Work in complex plane waves, counting each signed wave vector once with its own annihilator and adding the Hermitian conjugate. The free field amplitude multiplying the annihilator has modulus $|g_k|/\sqrt{4\mathcal A C_0 k}$. For $s_L=KG-3p_L/2$ the bound is $`\|(s_L)_{\mathbf k}\|\le(5/2)E |C_{\mathbf k}|/(\mathcal A v)`$, since $K/(2h)\le1$. Thus the coefficient of each annihilator in the load drive is bounded by $5E |C_{\mathbf k}|/\sqrt{\mathcal A k}$. In the [arithmetic](budget.py),
$$
 \sum_{k>0}|C_{\mathbf k}|^2/k
 \le\sum_{j=1}^{150}\frac{24j^2+2}{31j}
       +\frac{\langle C^2\rangle}{31\cdot151}<142^2 .
$$
Here $j$ is the maximum integer coordinate magnitude, $|C_{\mathbf k}|\le1$ from positivity and mean one, and $\langle C^2\rangle<49\times10^6$.

On a coherent branch of amplitude $\gamma$ a linear force costs at most its coefficient square-sum norm times $`1+2\|\gamma\|`$. Conjugation by the displacement leaves a vacuum creation term and a shift bounded by Cauchy–Schwarz. Since the load does not act on the internal labels, the squared errors of the orthogonal branches average, with no extra factor. Time duration is less than one. The resulting vector error is at most
$$
 5\cdot142\cdot14001 E/\sqrt{\mathcal A}
 =9.94071\times10^{-6}.
$$
We have bounded the **joint** wave and motional error relative to free flight. The load operators at two times may fail to commute.

**Load contacts.** Put $J=\langle C^2\rangle$. Summing both orderings via the $\mu$ bound and Parseval gives at most $2(J+1) E^2/\mathcal A$ for the integrated load self terms including the spatial mean. We used $v\ge1$, $h\ge1$ and $k>31$ on nonzero modes. For a signal the mixed term in the Hamiltonian is $-\mathcal A v\langle eR_{\rm signal}\rangle/(2h^2)$ since stationary sign operators commute with the orbital load. Integrating $e(x)$ against a scalar bounded profile $P$ is a sum of compressed symmetrized products of $H$ with $`(C*P)(X)`$, plus stationary terms. The convolution uses normalized spatial mean, so its maximum is bounded by $\sup |P|$. This gives $E\sup|P|/(\mathcal A v)$, also valid in each sign eigenspace. Use $`\|U_B\|_\infty<3503`$, $`\|U_A\|_\infty<14000000`$ by the [local bound](Local/README.md). Changing variables to $z$ gives integrated cost at most
$$
 \frac{E}{32\sqrt{\mathcal A}}
 (3503\cdot23.5+14000000/200000).
$$
For controls use $`\|e(x)\|\le E\sup C/(\mathcal A v)`$, $\sup C<121\times10^6$, $\langle C_i\rangle=1$ and both orderings. With $N_g=29472+3(N-1)+1<45000$ the integrated mixed gate cost is at most $E(\sup C)\pi N_g/(2\mathcal A)$.

**Control field and direct interaction.** The aggregate control force costs at most

```math
 2(1+2\cdot7000)\,4\pi(59/4000)D(C)N_g/\sqrt{\mathcal A}.
```

Indeed a single control has $F_i=\pi(v+2)q_{w_i} C_iP_i/(12\mathcal A)$. Use the same mode estimate as for the signal with normalized pulse area one and $|g|\le2$. Sum over elementary projectors. Use a factor of two for the two branches since the controls may mix them. Here $D(C)<6\times10^9$.

For the gate quadratic contacts, $\int q_w^2 dz\le3/w$, $a^2/K^2\le5$, and $w_{\min}=10^{-5}$. Using Cauchy–Schwarz for every pair of translated profiles, including coincident gates, gives the bound
$$
 \frac{\pi^2 N_g^2}{4\mathcal A}
 \frac{3}{w_{\min}}\left(\langle C^2\rangle+
 5\langle|\nabla C|^2\rangle\right).
$$
No gate overlaps a signal. The direct pulse terms of the two evolutions coincide except for the transfer masks. During every transfer window the [packet estimate](Arrival/README.md) bounds the norm error in applying each mask in place of the identity by $2\cdot8\times10^{-17}$ on the reference packets. The nominal travel during half a window adds at most $5\times10^{-6}$ to the packet radius $0.0000434$. Orthogonal compression cannot increase the error on these in-band packets. Integrating the direct Hamiltonian difference gives a further $\pi\cdot29472\cdot2\cdot8\times10^{-17}<2\times10^{-11}$.

**Stored bit.** The [sum of seven bounds](budget.txt) is below $1.01\times10^{-5}$. Project both final states on the wrong answer. The reference norm there is below $\sqrt{0.000475}<0.0218$, so failure for the actual state is at most
$$
 (0.0218+0.0000101)^2<0.000476.
$$
This proves the claim. The [last Lean theorem](Load.lean) combines the norm integral, coefficient budgets and final projection. The estimates leading to its premises are separate analytic and arithmetic work. The probability is for one stored classical bit. A successful reconstruction does not imply that the entire hardware has returned to a reusable state.

## 4. What changes with the scale

The [mobile variant](Mobile.md) also gives every resting register a quantum packet. Its sharper estimate includes a signal that activates only in the assigned region. The [locality test](Causal/README.md) explains the problem with interpreting the regional exchange as a point interaction. The [one-dimensional contact model](Contact/README.md) replaces scheduled transfer by a different physical law. It uses different paths, contacts and boundary conditions. The [separate derivation](Guide/README.md) combines that transport with its own stress and the scalar field.

The mass parameter is dimensionless. For physical mass $m$ and fixed $G_{\rm N}$, let $K_g=1/(16\pi G_{\rm N})$ and $\ell_{\rm box}=1/5$. Then
$$
 M=m/H_0,\quad\sqrt{\mathcal A}=\sqrt{6K_g\ell_{\rm box}^3}/H_0,\quad
 \frac{M}{\sqrt{\mathcal A}}=\frac{m}{\sqrt{6K_g\ell_{\rm box}^3}} .
$$
Thus the choice $M=10^{13},\sqrt{\mathcal A}=10^{30}$ increases **both** dimensionless scales over the lighter $10^6,10^{22}$ example in R54. It uses one tenth of that example's physical mass per slot and a physical box $10^8$ times larger at the same Newton constant. It is not a repair in one fixed laboratory. For the R54 physical mass, increasing both dimensionless parameters by $10^7$ gives $\sqrt{\mathcal A}=10^{29}$ at $M=10^{13}$. The first calculation still succeeds with the corresponding looser error allowance. The [display](index.html) gives the pointwise budget.

The leading upper bound on the load's disturbance is proportional to $M/\sqrt{\mathcal A}$. Increasing only the physical size at fixed $m$ therefore helps localization but leaves this bound unchanged. This is an upper bound on error. It gives no converse lower bound on an actual failure rate.

The proof stops at a specific scalar Hamiltonian. It assumes a reference state, designated partners, a finite support for the gate profiles, an exact schedule and labels that are degenerate when inactive. The finite-width exchange is one postulated operator over a spatial region. The contact profile does not show that a point-to-point controller can coordinate that region within its activation time. A closed gravitational treatment would have to include the actuators, their momentum and stresses, account for vector and tensor modes, control higher orders and establish a physical initial preparation. The example does not require or prove the uniqueness of these dynamics.
