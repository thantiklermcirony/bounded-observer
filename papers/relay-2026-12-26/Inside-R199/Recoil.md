# Does the field carry the charge's own velocity?

**Daniel John Murray · The Bounded Observer · R199 · Main physics · 26 December 2026**

[Guide](README.md) · [Finite model](recoil.py) · [Results](recoil.txt)

**Yes, for the soft part of the field dressing a spinless charge in the model below.** Start with a massive charge interacting with light. Let both carry momentum and let the light change the charge's energy. The angular pattern in a suitable band of very low frequencies then records the slope of that **interacting** energy. We never prescribe a trajectory or a dispersion for the dressed charge.

The approximation controls the joint count distribution, including coincident occupations in many modes. Its error can go to zero while the expected number in the comparison state goes to infinity and the energy in the band goes to zero. The count here concerns the transverse field in the charge's momentum sector. A freely moving ground state does not continuously radiate. Detecting emitted light at large distances is a different experiment.

## 1 · What is supplied

Use spinless, translation invariant, nonrelativistic Pauli–Fierz theory in three space dimensions with bare mass and light speed set to one. Retain the usual metric calibrated by radiation. Use a fixed ultraviolet cutoff $\Lambda$ and a positive photon mass regulator $m$ **in the field energy only**. With $r=|k|$, $u=k/r$ and two orthonormal real transverse polarizations $\epsilon$, put

$$
 H_m(P)=\tfrac12 V^2+H_{f,m},\qquad V=P-P_f+eA,\qquad
 \omega_m(r)=\sqrt{r^2+m^2}.
$$

$P$ is total momentum, $P_f$ sums field momenta and $H_{f,m}$ sums $\omega_m$. In the field $eA$ the coefficient of $a_\epsilon(k)+a_\epsilon^\dagger(k)$ is $g\epsilon/\sqrt r$ for $r<\Lambda$, integrated with $d^3k$, where $g=e/[\sqrt{2}(2\pi)^{3/2}]$. Both the field momentum and the square of the vector potential are retained. A changed sign convention flips coherent amplitudes together.

These inputs and the leading soft dressing have precedents. [Hasler and Siebert, sections 2 and 4](https://arxiv.org/pdf/2207.09559#page=5) give this fiber model, ground states at positive regulator for $|P|<1$ in the spinless case, the energy inequalities used below and the limit of the ground energies. Their [equation 2.14](https://arxiv.org/pdf/2207.09559#page=8) already uses the energy derivative to specify the dressing. [Chen and Fröhlich, proposition 5.1 and lemma 6.1](https://arxiv.org/pdf/math-ph/0601009#page=14) separate a leading coherent term and an integrable remainder using a different infrared regularization. The aim here is to connect this physics to a finite error estimate using nearby energies and to state exactly what the observer could infer under this measurement model. We make no priority claim.

Let $`E_m(P)=\inf\mathrm{spec}\,H_m(P)`$ and $\psi$ be a normalized ground vector at $m>0$. The cited results give $E_m\downarrow E_0$, and $|\nabla E_m(P)|\le |P|$ wherever differentiable, including for $m=0$. Work on a fixed closed ball inside $|P|<1$ and allow a slightly larger ball of radius $`p_*<1`$ for shifts. On the larger ball each energy is $`p_*`$-Lipschitz by the gradient bound and local Lipschitz continuity. Constants below may depend on these balls, charge and cutoff.

## 2 · A bound from neighboring energies

Put $K=H_m(P)-E_m(P)$, $v_m=\langle V\rangle_\psi$, $W=V-v_m$. For every vector $h$ the excess of the old trial state at the shifted momentum is

$$
 t(h)=E_m(P)+h\cdot v_m+|h|^2/2-E_m(P+h)\ge0,\qquad
 K+h\cdot W+t(h)=H_m(P+h)-E_m(P+h)\ge0 .
$$

Thus $v_m=\nabla E_m(P)$ wherever the derivative exists, and $`|v_m|\le p_*`$ even for any chosen ground vector at other points. In fact $F_m(P)=|P|^2/2-E_m(P)$ is convex as a supremum of affine functions, and $P-v_m$ is a supporting slope of $F_m$.

For an arbitrary real vector $b$ define $\Delta_b=[t(rb)+t(-rb)]/2$. Cauchy–Schwarz in the two nonnegative forms above gives for all form vectors $\phi$

```math
 |\langle\phi,r\, b\cdot W\psi\rangle|^2
 \le \Delta_b\langle\phi,(K+\Delta_b)\phi\rangle .
```

Indeed the half difference of the two matrix elements **also includes** $(t(rb)-t(-rb))\langle\phi,\psi\rangle/2$. To remove it apply the half difference to $\phi_\perp=\phi-\langle\psi,\phi\rangle\psi$. The $W$ matrix element stays unchanged. The two Cauchy bounds combine by ordinary two-component Cauchy–Schwarz, and projection can only lower the $K+\Delta_b$ form.

The [pull-through identity, Hasler and Siebert lemma 7.2](https://arxiv.org/pdf/2207.09559#page=23) describes removing a quantum from this state. For almost every $k$ inside the cutoff,

$$
 a_\epsilon(k)\psi=-g r^{-1/2}D^{-1}(\epsilon\cdot V)\psi,\qquad
 D=H_m(P-ru)-E_m(P)+\omega_m(r).
$$

The shift $-ru$ is actual recoil. Write

$$
 \lambda=\omega_m/r-u\cdot v_m+r/2,\qquad
 B=2r\lambda-t(-2ru)=2\omega_m+E_m(P-2ru)-E_m(P)-r^2.
$$

Since $2D-K-B=H_m(P-2ru)-E_m(P-2ru)$, we have $2D\ge K+B$. For small enough $r$, $`B\ge(1-p_*)r`$. Use $\phi=D^{-1}\xi$ with $`\|\xi\|=1`$ in the preceding inequality, and $K+\Delta_b\le 2\max(1,\Delta_b/B)D$. This gives

```math
 \|rD^{-1}(b\cdot W)\psi\|^2
 \le \frac{4\Delta_b}{B}\max(1,\Delta_b/B).
```

Finally $D\psi=r(\lambda-u\cdot W)\psi$. Put $c=(\epsilon\cdot v_m)/\lambda$, $b=\epsilon+cu$ to obtain the exact identity

$$
 rD^{-1}(\epsilon\cdot V)\psi=c\psi+rD^{-1}(b\cdot W)\psi.
$$

This is a finite recoil guarantee in terms of shifted energies. It requires neither a lower bound on the excitation gap uniform in $m$ nor a uniform second derivative of the dispersion.

## 3 · The angular law survives removal of the regulator

Let $v=\nabla E_0(P)$ where defined. Take a shell $S$ with $\rho\le r\le R<\Lambda$. Use the coherent amplitude

$$
 h_v(k,\epsilon)=-g r^{-3/2}\frac{\epsilon\cdot v}{1-u\cdot v}
$$

on that shell. Define the mean number remaining after subtracting this displacement as

```math
 L_m(P)=\sum_\epsilon\int_S
 \|(a_\epsilon(k)-h_v(k,\epsilon))\psi\|^2\,d^3k .
```

**Claim.** For sufficiently small $R$ and $`0<m\le \rho<R`$, the following bounds hold, where the momentum integral is over the chosen inner ball.

```math
 \int L_m(P)\,d^3P
 \le C\left[R + m\log(R/\rho)+(m/\rho)^4\right].
```

For almost every fixed $P$ and without restriction to a subsequence of regulators,

$$
 L_m(P)\le C_P\left[\sqrt R+m/\rho +m^{2/3}\log(R/\rho)+(m/\rho)^4\right].
$$

The constants in the second statement may vary with momentum. In particular both bounds vanish for $\rho=m^{3/4}$ and $R=m^{1/2}$ in these units. The log bandwidth then grows as $\tfrac14\log(1/m)$. Here and below one can use a measurable ground-vector choice. All the bounds are independent of that choice.

### Proof

**Energy error.** For small $r$, $`D\ge \omega_m-p_*r\ge(1-p_*)\omega_m`$. For larger $r$ use $D\ge(1-|P|)r$, the massless lower bound in [Hasler and Siebert, lemma 7.1](https://arxiv.org/pdf/2207.09559#page=22). Alternatively the field energy itself bounds the number above any fixed positive radius. The vacuum trial state and $V^2/2\le H_m(P)$ bound $`\|V\psi\|`$ uniformly. In the ground state at regulator $m/2$ the small-radius radial number density is therefore at most $C r/(r^2+m^2/4)$ by pull-through. Use this state as the trial state at $m$. The Hamiltonian difference sums the frequency increments $\omega_m-\omega_{m/2}\le C m^2/(r+m)$. Hence

$$
 0\le E_m-E_{m/2}
 \le C\int_0^{r_0}\frac{m^2 r}{(r+m)(r^2+m^2/4)}dr+C m^2\le C' m .
$$

The larger-radius number bound suffices for the last term. The dyadic sum yields $0\le E_m-E_0\le C''m$ uniformly on compact subluminal balls.

**Momentum average.** The last estimate gives $`\|F_m-F_0\|_\infty=O(m)`$ locally. Convexity and the uniform local slope bound imply

```math
 \int|v_m-v|^2\,d^3P\le C m .
```

For detail, smooth the two convex functions by the same mollifier on a slightly larger ball. Integrate $|\nabla(F_m-F_0)|^2$ against a nonnegative smooth cutoff equal to one on the inner ball. Integration by parts puts an undifferentiated $F_m-F_0$ in each term. The gradient terms are uniformly bounded. Each nonnegative Laplacian integrated against the cutoff is uniformly bounded too, by one more integration by parts against the gradient of the cutoff. Remove the smoothing by almost everywhere convergence of the slopes.

For any fixed coordinate vector $e_i$, the integrated centered second difference of $F_m$ at shifts $\pm s e_i$ is $O(s^2)$ uniformly in $m$. Multiply the nonnegative difference by the same cutoff and move both translations onto the cutoff. Its centered difference is bounded by $C s^2$. To handle the directions $b$ which depend on $P$, note that $|b|$ is uniformly bounded. Choose $`s=C_*r`$ large enough that every $rb$ lies in the convex hull of the six points $\pm s e_i$. The convex nonnegative function $h\mapsto t(h)$ is bounded there by the sum of its six vertex values. Opposite terms cancel the supporting slope. Thus $`\int\Delta_b\,d^3P=O(r^2)`$ even for these variable directions.

**Almost every fixed momentum.** For $m=0$ let $t_0$ use $v$ in the place of $v_m$. The six vertex sums at $s=2^{-j}$ divided by $s^{3/2}$ have summable integrals by the preceding argument. Almost everywhere each sum is therefore bounded by $C_P s^{3/2}$ at all sufficiently small dyadic scales. The convex hull argument gives $t_0(h)\le C_P|h|^{3/2}$ for all sufficiently small $h$, choosing a dyadic $s$ between $\sqrt 3|h|$ and $2\sqrt3|h|$. The uniform energy error now gives $\Delta_b\le C_P r^{3/2}+C m$. Comparing the supporting slope of $F_m$ at $P$ against its secants at $\pm s e_i$ bounds $|v_m-v|$ by $C_P(\sqrt s+m/s)$. Set $s=m^{2/3}$.

**Combine.** Since $\Delta_b\le C r$ by local Lipschitz continuity, the maximum factor in section 2 is bounded. The difference of $c$ from $(\epsilon\cdot v)/(1-u\cdot v)$ is at most $C(|v_m-v|+r+(m/r)^2)$ by the common margin from speed one. The shell integral is thus bounded by a constant times the sum over polarizations and angular integrals of

$$
 \int_\rho^R\left[\Delta_b/r+|v_m-v|^2+r^2+(m/r)^4\right]\frac{dr}{r}.
$$

Inserting the two estimates proves both claims. All limits are taken on regulated states. A massless ground vector in the original Fock space was never assumed.

## 4 · From field amplitudes to the entire count law

Displace only the modes in $S$ by $-h_v$. The resulting shell number expectation is exactly $L_m$. Since the number operator is at least the projection away from vacuum, the reduced shell state has vacuum probability at least $1-L_m$. Project the full displaced vector onto the shell vacuum and normalize if nonzero. Its pure-state trace distance from the original displaced vector is at most $\sqrt{L_m}$. Restricting to the shell and undoing the displacement proves

```math
 \tfrac12\|\sigma_{m,S}-|h_v\rangle\langle h_v|\|_1
 \le\min(1,\sqrt{L_m}) .
```

Here $|h_v\rangle$ denotes the normalized coherent state. Its $n$-particle component is $`\exp(-\|h_v\|^2/2) h_v^{\otimes n}/\sqrt{n!}`$. Squaring it gives independent Poisson counts on disjoint bins. Summing over polarizations gives the intensity

```math
 |g|^2\frac{|v|^2-(u\cdot v)^2}{(1-u\cdot v)^2}\,d\Omega\frac{dr}{r}.
```

The full distribution of a measurement on the shell is within $\varepsilon=\min(1,\sqrt{L_m})$ in total variation of its coherent prediction. This applies to any event involving the counts, including a bound on their combined energy. For a conditioning event of coherent probability $p>\varepsilon$, the conditional error is at most $2\varepsilon/(p-\varepsilon)$ by comparing both the joint and marginal probabilities. A cut involving other modes requires more information. Unbounded mean counts need their own estimate. For any sub-bin with coherent mean $M$, the triangle inequality in the joint momentum and state norm gives

$$
 |\sqrt{\langle N_{\rm bin}\rangle}-\sqrt M|\le\sqrt{L_m}.
$$

In two opposing narrow bins with equal, known angular and radial acceptance, the square-root difference divided by the sum therefore approaches $u\cdot v$ as the band becomes soft and the angular widths shrink, **provided** the combined coherent square roots dominate $\sqrt{L_m}$ and the rays are visible. The common angular factor is precisely that of R198. At zero velocity or parallel viewing directions the ideal factor vanishes.

### Distinguishability at low energy

For $g\ne0$ and distinct dressed velocities $v,w$, the squared displacement separation is

```math
 \|h_v-h_w\|^2=C(v,w)\log(R/\rho),\qquad
 C(v,w)=|g|^2\int_{S^2}
 \left|\Pi_u\left(\frac{v}{1-u\cdot v}-\frac{w}{1-u\cdot w}\right)\right|^2d\Omega>0,
```

where $\Pi_u=I-uu^T$. Take $u$ perpendicular to both vectors and use continuity to see strict positivity. The coherent vectors have squared overlap $`\exp(-\|h_v-h_w\|^2)`$. The corresponding true reduced field states in the common fiber identification therefore have trace distance at least

$$
 \sqrt{1-(\rho/R)^{C(v,w)}}-\sqrt{L_m(P)}-\sqrt{L_m(P')}.
$$

For the example scales of section 3 this tends to one for almost every pair with different velocities. Meanwhile the mean shell field energy is at most $\sqrt{2}R(\sqrt{M_S}+\sqrt{L_m})^2$, which tends to zero since the coherent mean $M_S$ is proportional to $\log(R/\rho)$. This is a statement about distinguishability of preparations in a selected field algebra. It gives no bound on the energy of a measuring instrument, and the time and length scales needed to resolve these wavelengths diverge. The field includes the charge-relative phases in the chosen fiber representation. Number counts are invariant under the translation into this representation.

## 5 · What happens if the charge receives a kick?

The following finite-time check separates the initial field record from the question of what is emitted. Let an ideal instantaneous matter impulse shift total momentum from $P$ to $P'$ without changing the initial field vector in the common fiber representation. Evolve with $H'=H_m(P')$ for $T\ge0$. Write $U(t)=\exp(-iH't)$ and $U_k(t)=\exp[-i(H_m(P'-k)+\omega_m)t]$. The same commutation relation as in section 2, integrated in time, gives

```math
 a_\epsilon(k)U(T)\psi
 = U_k(T)a_\epsilon(k)\psi
 -ig r^{-1/2}\int_0^T U_k(T-s)\,\epsilon\cdot V(P')\,U(s)\psi\,ds .
```

This identity can be read weakly after smearing $k$ in the shell. Differentiate $U_k(T-s)a_\epsilon(k)U(s)\psi$ on a common core and integrate. At fixed $m>0$ the number form is bounded by the field energy divided by $m$. The ground vector belongs to the common Hamiltonian domain, the evolution preserves that domain, and the source is bounded in the shell norm by the kinetic energy estimate. Equivalently one may first put a bounded spectral cutoff on $H'$ acting on the initial state so its derivative stays in the Hamiltonian domain, then remove it in the energy norm.

Since $H'\ge V(P')^2/2$ and $\langle H'\rangle_\psi$ is uniformly bounded for this fixed impulse, the source norm per mode is at most $C T/\sqrt r$ after integration. The generator difference is $\omega_m-r u\cdot V(P')+r^2/2$, so Duhamel's formula also gives $`\|(U_k(T)-U(T))\psi\|\le C rT`$ on $S$ for $m\le\rho$. Insert $a_\epsilon(k)\psi=h_v\psi+$ the error from section 3. Multiplication of the propagator difference by $|h_v|\le C r^{-3/2}$ costs another $C T/\sqrt r$. The joint shell norm therefore satisfies

```math
 \left(\sum_\epsilon\int_S
 \|(a_\epsilon(k)-h_v(k,\epsilon))U(T)\psi\|^2d^3k\right)^{1/2}
 \le \sqrt{L_m(P)}+C RT .
```

In particular the low-frequency band can still carry the **incoming** velocity long after an impulse if $RT\to0$. Subtracting a specified reference displacement $h_w$ by a unitary on that band would give a coherent difference $h_v-h_w$ to the same accuracy. If $w=0$ this reduces to the one-velocity intensity. This comparison requires the specified displacement. No such operation or asymptotic radiation detector has been derived here. The estimate ceases to control the long observation regime $RT\gg1$.

## 6 · Independent finite calculation

[Run the small matrix model](recoil.py) with Python and NumPy and compare [the transcript](recoil.txt). It uses two opposite soft momenta $\pm r e_x$ polarized along $y$, plus a harder momentum $0.53 e_y$ polarized along $x$. Use $P=(0.47,0.27)$, $m=r^2$, and discrete vector potential amplitudes $0.13r$ for each soft mode and $0.21$ for the hard one. The soft scaling corresponds to a cell volume proportional to $r^3$. These three oscillators test the algebra and show recoil in a small system. They do not approximate all continuum angles.

At each radius diagonalize the interacting $324$-dimensional matrix, check its energy derivative by finite differences and estimate the $x$ velocity directly from the two occupation means. The hard dressing moves the velocity well below the bare $P_x=0.47$.

| Soft radius | Interacting energy slope | Opposing count estimate | Total variation from coherent pair |
|---:|---:|---:|---:|
| 0.05000 | 0.402362 | 0.397941 | 0.000207 |
| 0.00200 | 0.402407 | 0.402251 | 0.00000826 |
| 0.00008 | 0.402409 | 0.402403 | 0.000000330 |

The script tests the resolvent inequality, includes the finite oscillator commutator defect in the upper bound, counts omitted coherent probability in the total variation and repeats the middle run with a larger basis. The two final columns of the transcript are the norm of the displaced annihilation residual and its bound using neighboring energies, denominator corrections and the commutator defect.

## 7 · What this closes

The light and the charge now appear in one interacting Hamiltonian with recoil and arbitrarily many photons. Its dressed energy derivative determines the soft field pattern and the corresponding joint occupation law. This explains why the inverse calculation could measure the interacting velocity even when that velocity differs from bare momentum divided by mass.

The supply of a fixed spatial metric, the radiation dispersion and the minimal coupling remains explicit. A nonrelativistic charge already has this soft record. Therefore this pattern alone cannot select a relativistic mass shell, derive pair creation or establish a common limiting speed for all matter. Nor does the calculation establish the scalar inverse-response resonance of R198. A further step is to relate these shell measurements to a detector of outgoing radiation after a dynamical change in motion.

