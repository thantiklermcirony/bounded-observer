[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Network/Patches.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How local is a clock driving one piece of a wave?

[Guide](README.md) · [Wave construction](../Local-Clock/Curvature.md) · [Four positions](../Local-Clock/Angular.md) · [Arithmetic](../../collection/Clock-Network/patches.py) · [Bounds](../../collection/Clock-Network/patches.txt)

A detector extending across a room needs a way to coordinate its parts. Independent clocks make this cost visible. There is a further obstruction. **Even one finite clock shared across a small patch can relay an influence across the patch too early.** We bound the controls, prove a narrower causal guarantee between separated groups, then exhibit the failure in a receiver arm.

## 1. Uniform bounds for the full scan

Use dimensionless position $\mathbf X$, time $s$ and wave number $k$ in units $\ell,\ell,1/\ell$ respectively. Follow [Curvature §§1–3](../Local-Clock/Curvature.md) with the precursor transition centred at $-36$ as in [Angular §4](../Local-Clock/Angular.md). There are three shapes. One precursor carries a sender sign with half strength. Two receiver shapes have unit strength with mutually exclusive control labels. Offsets run through $0,3,6,9$ and the delays through $1/2,1,\ldots,26$. All estimates also allow intermediate offsets and delays. The precursor spans times $[-40,-32]$, radii $[25,50]$. The receiver fits inside radius 17, starting no earlier than $-25$.

Each shape is a unit Frobenius polarization times a scalar profile $f(s,\mathbf X)$. Write $\widehat f$ for the spatial Fourier transform with no prefactor and $D$ for the multiplier $k$. Let $`c[f]\,(s)`$ denote the **instantaneous** one-particle displacement rate with the free time rotation removed. For the tensor and the matched scalar coupling respectively,

```math
 \|k^r c[f]\|\le C\|D^{3/2+r} f\|_2,\qquad
 C=20\sqrt\pi\quad\text{or}\quad20\sqrt{3\pi}.
```

Indeed, converting the displacement formula to dimensionless modes and time leaves $`20\sqrt\pi\,k^{3/2}\widehat f/(2\pi)^{3/2}`$ times the transverse traceless projection and a phase. The scalar replaces that projection by $`\sqrt3\,\hat k^T e\,\hat k`$ for polarization $e$. Use Plancherel and $C<62$. There is no spatial wave-number cutoff.

Let $E(k)=\min(1,k^{-8})$. Each receiver has $|\widehat f|\le 4 E$ and $|\partial_s\widehat f|\le32 E$. Four convolved boxes give the time bound by keeping one density bounded and the derivative of another of total variation 8. For the sender, on the precursor transition the advanced solution in spatial Fourier variables is $`\mathrm{sinc}^8 k\,\mathrm{sinc}^4(k/8)\sin[k(3/2-s)]/k`$, apart from polarization. This follows by integrating the future receiver pulse against the advanced sine kernel. Thus $|\widehat U|,|\partial_s\widehat U|,|\partial_s^2\widehat U|$ are bounded by $E/k,E,kE$. Applying $f=-\zeta''U/2-\zeta'\partial_s U$ with $|\zeta'|,|\zeta''|,|\zeta'''|\le1,2,4$ gives
$$
 |\widehat f|\le(1/k+1)E,\qquad
 |\partial_s\widehat f|\le(2/k+3+k)E .
$$
The apparent zero-frequency singularity in this upper bound is integrable.

Define

```math
 J_a(f)=(2\pi)^{-3}\int k^a|\widehat f|\,d^3k,\qquad
 I_a=\frac{1}{2\pi^2}\left(\frac1{3+a}+\frac1{5-a}\right).
```

For integers $-1\le a\le3$, $J_a$ with $|\widehat f|$ replaced by $E$ equals $I_a<1/20$. Consequently $J_0,\ldots,J_3$ for $f$ are bounded by $M$, and $J_0,\ldots,J_2$ for $\partial_s f$ by $L$, with the following choices. These also bound spatial derivatives of corresponding orders, including the unsplit Laplacian at order two.

| Profile | $M$ | $L$ |
|---|---:|---:|
| Sender including factor $1/2$ | $1/10$ | $3/10$ |
| Each receiver | $1/5$ | $8/5$ |

For the full unpartitioned profiles the angular means of squared projections are both $2/5$ after including the scalar factor of three. Thus the squared norm with weight $k^r$ is bounded by $80/\pi$ times the integral of $k^{5+2r}$ times the squared radial majorant above. Integrate against $E^2$ using $\int_0^\infty k^n E^2 dk=1/(n+1)+1/(15-n)$ for $`-1<n<15`$. Upper bounds on the instantaneous norms follow.

| Power $r$ | Sender | Each receiver | Sum |
|---:|---:|---:|---:|
| $-1/2$ | 7 | 12 | 31 |
| 0 | 6 | 11 | 28 |
| $1/2$ | 6 | 11 | 28 |

These bounds apply to the programmed unsplit drive or exactly synchronized partition. Independently drifting clocks require a separate estimate.

## 2. Paying for independent patches

Choose $h=1/m$ for integer $m\ge1$. Let $B$ be the density of the sum of four uniform variables on $[-1/2,1/2]$. Set
$$
 W_j(\mathbf X)=\prod_{i=1}^3 B(X_i/h-j_i),\qquad j\in\mathbb Z^3.
$$
Their sum is one. The translates of the first box sum to one almost everywhere and convolution with the other boxes preserves the sum. Each window lies in a cube of side $4h$ and diameter below $7h$. Only $N=(100m+5)^3$ grid points at most per profile can intersect the support. Couplings are supported on the intersection of each cube with the actual profile. Mere overlap of a cube with empty space does not extend the source into it.

For any spatial multi-index of order $a\le3$ the window derivative has $L^2$ norm at most $2^a h^{3/2-a}$. In each coordinate differentiate distinct box factors, each costing variation 2, and keep at least one undifferentiated density of norm one. Use the product rule to obtain

```math
 \|W_j f\|_2\le h^{3/2} M,\qquad
 \|\Delta(W_j f)\|_2\le25h^{-1/2} M,\qquad
 \|\nabla\Delta(W_j f)\|_2\le141h^{-3/2} M .
```

The Laplacian costs at most $12+12+1$ by the Fourier estimate on $\Delta f$. The last coefficient bounds $3\sqrt3(1+2)^3$ from the third derivatives. The first two inequalities also hold for $\partial_s f$ replacing $M$ by $L$.

Interpolating the weighted Fourier norms by Hölder and using $C<62$ now gives the table. The middle estimate for $`\|c_j\|`$ uses $62\cdot25^{3/4}<700$, a cancellation of the powers of $h$ in three dimensions. Sum over all patches of all three profiles with a separate clock on each. Control signs or projectors have operator norm at most one.

| Quantity | Per patch | Sum of suprema |
|---|---:|---:|
| $`\|k^{-1/2}c_j\|`$ | $310\sqrt h M$ | $155\sqrt h N$ |
| $`\|c_j\|`$ | $700 M$ | $350 N$ |
| $`\|\partial_s c_j\|`$ | $700 L$ | $2450 N$ |
| $`\|k^{1/2}c_j\|`$ | $1550 M/\sqrt h$ | $775 N/\sqrt h$ |
| $`\|k c_j\|`$ | $3720 M/h$ | $1860 N/h$ |

Here $c_j=c[W_j f]$. If differentiating the free rotation $e^{iks}$ as well, the summed slope is bounded by $(2450+1860/h)N$. These are deliberately conservative sufficient bounds. They neither estimate the smallest apparatus nor give a limit at fixed resource cost as $h$ tends to zero.

## 3. Where causality is exact

Consider two sets of apparatus factors that share no operators, with no auxiliary wire or intervening apparatus. Only the free radiation field can connect them. Suppose all spatial supports of the two sets of couplings have minimum distance $d>0$. Use the entire support of each clock's **possible** coupling, even when its intended schedule is off. In the interaction picture, currents in opposite groups commute at every pair of times in a common interval of duration $`T<d`$. The clock operators belong to distinct factors. For gravity the commutator of free tidal tensors is a derivative of the wave commutator since $k^4\Lambda$ is polynomial in momentum. For the scalar use the corresponding spatial derivatives. Both vanish at spacelike separations. Spatial smearing in §2 has sufficient regularity by approximation with smooth profiles using the strict gap.

It follows that the propagator in this interval factors into the two commuting interaction propagators. For finite clocks there are finitely many matrix entries times linear field operators. On vectors of at most $b$ field particles, the order-$`n`$ time-ordered terms have norms bounded by

```math
 \frac{(C_* T)^n}{n!}\sqrt{\frac{(b+n)!}{b!}},
```

where $`C_*`$ may be taken as a sum over the bounded matrix times field coefficients, counting creation and annihilation separately and adding bounded internal terms. This follows from the single-mode norm bounds at each particle number. The series and the products of the two series converge absolutely on this dense subspace, justifying the commuting rearrangement. Unitarity extends the factorization. Thus changing operations in one group in that interval cannot change a final internal observable of the other group. Initial correlations do not alter the conclusion for an unconditional measurement.

In the angular geometry this applies to the two **whole laboratories** over any duration below 8, for the stated field-only connection. Pre-shared labels may be correlated but the individual controls have to act on distinct factors. A common clock operator spanning both laboratories would invalidate the proof. This conclusion is compatible with the transmitted pulse since the travel time in that protocol is much larger.

With additional patches a sharper formulation uses paths. During the wave interaction let each patch have a fixed spatial support $D_j$, independent internal dynamics and no direct couplings between patch factors. In the nested commutator expansion of a final apparatus observable, each earlier interaction must fail to commute with at least one later factor. Otherwise its nested commutator vanishes by the product rule. Distinct patches can fail to commute only if their time difference is at least $\mathrm{dist}(D_i,D_j)$. Following a nonzero chain back to an initial apparatus intervention gives
$$
 \sum_{\rm hops}\mathrm{dist}(D_i,D_j)\le T.
$$
The rearrangement follows from the same absolutely convergent matrix-element expansion, with a factor $2^n$ for the commutator choices. Purely internal gates linking sites would add edges and must be counted separately. This path test permits zero-cost traversal **within** a patch, and between touching patches. It is weaker than a pointwise light cone.

## 4. A failure within a finite patch

Spatially extended quantum detector models have a known difficulty with relativistic causality. See [de Ramón, Papageorgiou and Martín-Martínez](https://arxiv.org/abs/2102.03408). Here is a direct short-time test for the specific clock type. No remote control is switched by hand to activate the detector. The two interventions are a local perturbation of the **field** and a subsequent local field measurement.

Isolate one receiver arm with separable pulse $`w(\mathbf X)\chi(s-s_*)`$ and polarization $e_0$. Fix its active control label and omit all memory, routing and other gates. Its autonomous Hamiltonian has the form
$$
 H=H_f+H_c+\sum_j G_j\Phi_j,\qquad H_c=\sum_j H_j.
$$
Here $\Phi_j$ is the linear electric tidal field smeared with $e_0W_j w$ (or the matched scalar derivative), including any common coupling sign and scale. Each $G_j$ is a bounded Hermitian clock matrix multiplying that spatial profile, e.g. the finite compression of multiplication by the periodic pulse. The $G_j$ commute since they act on separate clock factors. The proof works for one isolated patch with nonzero response on both test regions as well.

Choose smooth real test functions supported in disjoint small balls A and B, separated by $d>0$. Let $Z_A,Z_B$ be the corresponding free time derivatives at time zero of the tidal observable, with the same polarization. The clocks start independently of the vacuum. Apply a field Weyl kick $\exp(-i\lambda Z_A)$, or leave the field alone. Read the field $Z_B$ after a duration $`0<t<d`$ of the above **unchanged** interacting Hamiltonian. Write
$$
 K_{Rj}(u)=-i[\Phi_j^0(u),Z_R],\qquad
 Q_R=\sum_j K_{Rj}(0)G_j,\qquad R=A,B.
$$
Superscript 0 means free evolution. The $K$ are real scalar functions continuous at zero. The change in the mean of the reading is
$$
 \boxed{\Delta\langle Z_B(t)\rangle
 =\frac{\lambda t^3}{6}\langle [Q_A,[H_c,Q_B]]\rangle+o(t^3)}.
$$
The expansion holds as $t\downarrow0$ at fixed mesh, profile, clock matrix and kick. It does not assume bounded point fields.

**Derivation.** Let $U(s)$ be the interaction-picture propagator, $W=\exp(-i\lambda Z_A)$, $U_\lambda=W^\dagger U W=U R_\lambda$ and $G_j^H(s)=e^{iHs}G_je^{-iHs}$. Since $W^\dagger \Phi_j^0(s) W=\Phi_j^0(s)+\lambda K_{Aj}(s)$, the relative propagator obeys
$$
 i\dot R_\lambda(s)=\lambda\sum_j K_{Aj}(s)G_j^H(s)R_\lambda(s).
$$
The generator here is bounded. Also $G_j^H$ has bounded strong derivative $e^{iHs}i[H_c,G_j]e^{-iHs}$ since the field coupling commutes with $G_j$. The commutation can be taken on the free Hamiltonian domain, which is preserved by each finite clock matrix. Equivalently these identities follow by first taking matrix elements on finite-particle vectors in the convergent expansion of §3. For $0\le r\le s$,
$$
 [G_j^H(r),G_l^H(s)]
   =i(s-r)[G_j,[H_c,G_l]]+o(s)
$$
strongly, uniformly in $r$, by the product rule, the initial commutativity and its time derivative. The difference of the two clock responses at $s$ is

```math
 R_\lambda^\dagger(s)G_l^H(s)R_\lambda(s)-G_l^H(s)
 =i\lambda\int_0^s\sum_j K_{Aj}(r)
 R_\lambda^\dagger(r)[G_j^H(r),G_l^H(s)]R_\lambda(r)\,dr.
```

Its leading term is $-\lambda s^2[Q_A,[H_c,G_l]]/2$. Finally the free observable $Z_B^0(t)$ commutes with $W$ for $`t<d`$. The interacting observable is the free one minus

```math
 \int_0^t\sum_l K_{Bl}(s-t)\,G_l^H(s)\,ds
```

by differentiating $U^\dagger(s)Z_B^0(t)U(s)$ in $s$. This is a bounded correction, also obtainable by differentiating the corresponding Weyl relation. Substituting the difference of clock responses proves the boxed formula. A nonzero difference of finite first moments implies a difference of bounded observables too, for example the expectation of $\sin(u Z_B)$ at a sufficiently small nonzero $u$.

### Why neither spatial overlap nor clock symmetry cancels the coefficient

For a spatial function $g$, let $\mathcal Lg$ have Fourier multiplier $k^4 e_0:\Lambda(\hat k):e_0$ in the tensor case or $3k^4(\hat k^T e_0\hat k)^2$ in the scalar case. These are real nonnegative fourth-degree polynomials, nonzero on an open cone. At equal times $K_{Rj}(0)$ is a common nonzero constant times the pairing of the test function in R with $\mathcal L(W_j w)$. Indeed, $-i[\Phi,\dot\Phi]$ pairs the two creation amplitudes with twice the real part of their inner product weighted by $k$. This supplies the fourth power of $k$ and the indicated polarization contraction. The sign of the common constant cancels when forming products.

The unsplit $w$ is $C^4$ by absolute Fourier convergence through order four, with $\widehat w=\mathrm{sinc}^8 k$. Thus $\mathcal L w$ is continuous and nonzero somewhere, since $\int w\mathcal L w>0$ by the multiplier formula. Choose a point $`x_*`$ where it is nonzero, away from the grid knots of every window. On this open cell all $\mathcal L(W_j w)$ are continuous and sum to $\mathcal L w$. Put two disjoint small normalized test bumps approaching $`x_*`$ from opposite sides inside this cell. The sum
$$
 \sum_j K_{Aj}(0)K_{Bj}(0)
$$
tends to a positive multiple of $`\sum_j[\mathcal L(W_j w)(x_*)]^2>0`$. Fix one such pair with positive sum and positive separation. This argument includes **all** overlapping windows. The distributions on knot planes need never be evaluated at a point. A single contributing patch can instead be tested alone.

Give each clock the same Hamiltonian and pulse and initialize it in the nondegenerate lowest clock energy state $|0\rangle$. This diagnostic uses a different allowed preparation from the localized clock packet used to run the experiment. Distinct patch double commutators vanish, and the coefficient factors into the positive spatial sum and
$$
 \langle0|[G,[H_j,G]]|0\rangle
 =2\sum_{n>0}(E_n-E_0)|G_{n0}|^2 .
$$
For a clock with at least two successive Fourier levels, energies spaced by $2\pi/P$ and the pulse compressed on a period $P>1$, the absolute value of $G_{10}$ is $\mathrm{sinc}^4(\pi/(4P))/P>0$. The translation $`s_*`$ changes only a phase. Thus the signal is nonzero for all sufficiently small positive times while $`t<d`$. There is no positive latency in this extended single-operator detector. A clock with unit spacing and off-diagonal element of modulus one gives normalized cubic coefficient $1/3$ in the two-level example in [the check](../../collection/Clock-Network/patches.txt).

The same conclusion does not require a special energy origin. In a finite clock, vanishing of the operator $[G,[H_j,G]]$ forces $[H_j,G]=0$. In an eigenbasis of $G$ its $a,b$ entry is $`-(g_a-g_b)^2(H_j)_{ab}`$. A commuting trigger is static under the free clock dynamics. For one finite clock shared across the arm, exact absence of this cubic response on every preparation competes directly with a time-varying trigger.

**A cancellation on the actual free clock packet.** Take the symmetric sine packet of [Clock §1](Clock.md). On each $d$-level clock define the antiunitary $`(Jv)_n=\overline{v_{d-1-n}}`$. Then $JH_jJ^{-1}=E_{\max}I-H_j$ and $JGJ^{-1}=G$ for a real multiplier compressed to the Fourier band, by its Hermitian Toeplitz entries. The packet is invariant under $J$, and its free translates are invariant up to phase. The double commutator is Hermitian and odd under $J$, so its expectation is **zero** in each of these states. Hence the isolated-arm cubic coefficient vanishes for this particular packet. This does not make the commutator vanish as an operator or constrain all higher orders of the coupled evolution.

## 5. Can cancellations repair a finite collection of shapes?

There is a more general obstruction in the **single polarization, one field** problem. Let a finite-dimensional apparatus have arbitrary internal Hamiltonian $H_c$, and let its only field interaction be $\sum_{j=1}^p G_j\Phi(f_j)$ with Hermitian $G_j$, real compact linearly independent spatial profiles and the fixed quadrupole $e_0$. Assume the finite-norm conditions of §2 and that $\mathcal L f_j$ are finite signed measures without point masses. Smooth profiles satisfy this. So do the receiver windows times $w$. A fourth derivative of the piecewise cubic window creates at worst a plane measure, since all derivatives through order two are continuous and the total differentiation order is four. Linear dependencies among profiles can first be removed by merging matrix coefficients.

**Claim.** If every pair of strictly separated field regions has zero early response to all the local kicks of §4 on every apparatus preparation, then all effective $G_j$ commute with one another and with $H_c$.

1. Drop the initial commutation assumption. The exact relative-propagator and field-response identities of §4 still hold. The bounded operators $G_j^H(s)$ are strongly continuous without assuming a bounded derivative. Retaining only their constant terms in the two integrals now gives
$$
 \Delta\langle Z_B(t)\rangle=-i\lambda t^2\langle[Q_A,Q_B]\rangle/2+o(t^2).
$$
   Consequently $[Q_A,Q_B]=0$ for all disjoint test regions, since every initial apparatus state is allowed.
2. Up to a common constant let $Q(dx)=\sum_j G_j(\mathcal L f_j)(dx)$. The entries of $[Q(dx),Q(dy)]$ are finite sums of product measures. They vanish off the diagonal since smooth test products supported on disjoint balls detect all restrictions to such rectangles. A countable cover suffices. The diagonal has zero total variation for each product of the non-atomic measures by integration over singletons. The commutator measure therefore vanishes everywhere.
3. The $\mathcal L f_j$ are linearly independent. A vanishing linear combination would give a spatial profile whose continuous Fourier transform vanishes wherever the nonzero polynomial multiplier is nonzero, hence on a dense set and then everywhere. Thus the vectors of pairings with smooth test functions span $\mathbb R^p$. It follows that every $[G_j,G_l]$ vanishes.
4. Apply the cubic calculation of §4, which now needs only that commutation and finite $H_c$. The same diagonal argument for $[Q(dx),[H_c,Q(dy)]]$ implies $[G_j,[H_c,G_j]]=0$ for every $j$. The finite-matrix identity in §4 gives the claim.

In this class exact local causality would leave the coupling matrices constant under the full dynamics. A nontrivial time trigger needs a change of model, for example genuinely propagating local material degrees of freedom. The proof uses neither positivity of the angular response mixture nor a particular Fourier clock dimension. It excludes neither infinite-dimensional local matter fields nor other types of field interaction. It supplies no estimate of the magnitude of an early response on a specified operational packet.

## 6. What a prepared clock does guarantee

For the isolated arm with its label fixed, compare the actual Hamiltonian and a prescribed classical drive at the same time origin. Start with the product sine packets or their common free translate. Let the field start in vacuum or in the coherent state produced by the local kick at time zero, with one-particle displacement norm $\alpha$. The prescribed drive acts by a common additive classical solution, so for $`t<d`$ these two preparations give identical probabilities for every bounded local effect of the field in B. In particular the free kick commutes with the free observable there and a common displacement changes the observable only by a translation of its field arguments.

Put $U_p=2450N$ and $\sigma=P/(d_c+1)$ for a clock band of $d_c$ levels. Along either comparison history the coherent displacement has norm at most $\alpha+t U_p$. By the freely translated packet bound in [Clock §3](Clock.md), phase substitution in a force term has root mean square one-particle error at most the slope times $\sigma$. Applying a linear field operator to a coherent vector of amplitude $a$ costs at most $`1+2\|a\|`$ times that one-particle error. Duhamel comparison and the contraction of the clock band projection therefore give, for any such field effect,

```math
 |\Pr_{\rm kick}^{\rm actual}-\Pr_{\rm vac}^{\rm actual}|
 \le 2t U_p\,\sigma(1+2\alpha+2t U_p),\qquad 0<t<d .
```

This upper bound permits finite resolution control on a **specified** preparation with bounded kicks. It even tends to zero on a family of fixed-duration tests with bounded $\alpha$ if $\sigma=o(N^{-2})$. It does not imply exact causality at any finite apparatus size. The ground state in §4 lacks the packet localization used here.

### What this rules out

The calculation excludes using the independent finite-patch approximation **alone** as proof of relativistic microcausality. It uses one arm, no other gates, and a diagnostic preparation. It does not calculate a superluminal signal for the complete instrument or for the intended trial state. It also does not diagnose a defect of the free curvature commutator, which enforced the exact group separation in §3. A material theory with propagating local clock variables would have to establish its own commutation relations, energy costs and approximation errors. Taking smaller windows raises the bounds in §2 and reduces the spatial reach of this particular direct test. It gives no uniform causal convergence theorem.
