[All studies](../../ORDER.md) · [Original source](../../collection/The-Ninth-Tick/Wave.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Which signal speed does the walk predict?

**Bounded Observer · Four-component walk in three spatial dimensions · 20 December 2026 · Conditional derivation [D]**

In units of one lattice spacing per tick this model has three different speed scales. Long massless waves near the central cone approach speed **1**. Some massless packets at shorter wavelengths reach **$\sqrt{3/2}$**. The furthest nonzero arrival travels at **$\sqrt3$**, with exponentially small detection probability at a specified corner. A finite observer needs to specify the preparation and the detector to say which speed was measured.

There is a second limitation. Adding a small mass opens the expected gap at zero momentum. Other high-momentum waves still have arbitrarily low frequency. These are predictions of the actual finite rule and pose a problem for its interpretation as a single isolated relativistic particle.

[Reproduce the checks](../../collection/The-Ninth-Tick/wave.py) · [Selected algebraic steps](../../collection/The-Ninth-Tick/Wave.lean)

## 1. A specified microscopic rule

Use four complex amplitudes per site of the cubic lattice, or a periodic box before wraparound. Let $\tau$ and $\sigma$ denote Pauli matrices on two two-state factors. Write

$$
\alpha_j=\tau_z\otimes\sigma_j,\qquad \beta=\tau_x\otimes I,\qquad
U_0(k)=e^{-ik_z\alpha_z}e^{-ik_y\alpha_y}e^{-ik_x\alpha_x}e^{-i\mu\beta}.
\tag{1}
$$

Each generator is Hermitian, squares to identity and anticommutes with the other three. In the Fourier convention where a positive shift has multiplier $e^{-ik_j}$, a spatial factor sends the two projectors $(I\pm\alpha_j)/2$ one unit in opposite directions. The mass operation is local and acts first. This gives exact finite range and unitarity. Momenta and phases are modulo $2\pi$. An eigenvalue $e^{-i\omega}$ defines a quasienergy phase per tick. A physically independent conserved spectator governed by $U_0\otimes I$ repeats the same spectrum. A second copy or a complex conjugate copy with reversed momentum likewise supplies extra channels. A redundancy of notation by itself would carry no additional physical states.

The starting rule supplies a lattice, generators, ordering, inner product, tick and length calibration. The analysis tests their consequences. In particular, using an ordinary length for the three calibrated spatial axes does not derive those axes from an observer's records.

**Predecessors.** [Arrighi, Nesme and Forets](https://arxiv.org/abs/1307.3524) construct higher-dimensional Dirac walks by operator splitting and prove convergence. [Gupta and Short](https://arxiv.org/abs/2601.15885) analyze extra low-energy and zone-edge solutions of conventional Dirac walks and propose modified steps. [Cedzich, Joye, A. H. Werner and R. F. Werner, §5.4](https://arxiv.org/pdf/2408.02108#page=16) study faster finite-momentum propagation of the related two-component Weyl walk. These precedents matter. We keep (1) fixed and derive its precise four-component spectrum, operational tests and restrictions below, without a priority claim.

## 2. Exact dispersion

Let $c_j=\cos k_j$, $s_j=\sin k_j$, $c=\cos\mu$, $s=\sin\mu$. Define

```math
\begin{aligned}
A&=c_xc_yc_z,\quad B=s_xs_ys_z,\\
p&=(s_xc_yc_z,c_xs_yc_z,c_xc_ys_z),\\
q&=(-c_xs_ys_z,s_xc_ys_z,-s_xs_yc_z).
\end{aligned}
```

On $\tau_z=h=\pm1$ the three spatial factors multiply to
$W_h=(A+hB)I-i(hp+q)\cdot\sigma$ by the Pauli product rule. In particular $p\cdot q=-AB$ and $A^2+B^2+|p|^2+|q|^2=1$. Using tensor identities implicitly, the Hermitian part of the full tick is

$$
\frac{U_0+U_0^\dagger}{2}
=c A I+c B\tau_z+s B\tau_y-s\tau_x(q\cdot\sigma).
$$

The terms after the scalar anticommute and are traceless. Their sum squares to $(B^2+s^2|q|^2)I$. Complex conjugation followed by $\tau_z\otimes i\sigma_y$ commutes with the tick at fixed $k$ since it reverses both $i$ and each generator. Hence phases occur in opposite pairs. The four eigenvalues, with multiplicities, are $e^{\pm i\omega_+}$ and $e^{\pm i\omega_-}$ where

$$
\boxed{\cos\omega_\pm=c A\ \pm\sqrt{B^2+s^2|q|^2},\quad 0\le\omega_\pm\le\pi.}
\tag{2}
$$

Repeated-root cases follow by continuity. The unordered spectrum is unchanged by spatial permutations and reflections. Within a fixed chirality at $\mu=0$, the signed formula is $\cos\omega_h=A+hB$. Reflecting a single axis interchanges the two chiral formulas. On an axis the branches coincide even for nonzero mass. In a coordinate plane with $k_z=0$ the half splitting in cosine is exactly $`|s\,s_xs_y|`$.

## 3. The joint limit, retaining the first errors

Put $\epsilon^2=|k|^2+\mu^2$, $`Q=\sum_{i<j}k_i^2 k_j^2`$ and $L=\sqrt{k_x^2k_y^2k_z^2+\mu^2 Q}$. Jointly as $\epsilon\to0$,

$$
\boxed{\omega_\pm^2=\epsilon^2\mp2L-\tfrac13(Q+\mu^2|k|^2)+O(\epsilon^5).}
\tag{3}
$$

For the square root in (2) use the norm of the four-vector $(B,sq)$. Each component has its cubic term plus a uniform $O(\epsilon^5)$ error. The reverse triangle inequality controls the norm even where the cubic term vanishes. Meanwhile $cA=1-\epsilon^2/2+\epsilon^4/24+(Q+\mu^2|k|^2)/6+O(\epsilon^6)$. Substitution into $\arccos(1-u)^2=2u+u^2/3+O(u^3)$ gives (3). In particular the two positive phases are $\epsilon\mp L/\epsilon+O(\epsilon^3)$ away from the origin. At fixed small length the split depends on direction.

**Control of the entire spinor.** Let $k=aK$, $\mu=am$ with $a>0$ small, and $H=\sum K_j\alpha_j+m\beta$. Then $H^2=(|K|^2+m^2)I$. For $\xi=(K_x,K_y,K_z,m)$ and integer $n\ge1$,

```math
\|U_0(aK)^n-e^{-inaH}\|\le n a^2\sum_{i<j}|\xi_i\xi_j|.
\tag{4}
```

For skew-Hermitian $X,Y$ differentiate $e^{(a-u)(X+Y)} e^{uX}e^{uY}$. The derivative has norm at most $`u\|[X,Y]\|`$ by integrating the commutator of $e^{uX}$ with $Y$. Integrating again bounds the two-factor error by $`a^2\|[X,Y]\|/2`$. Iteration uses the triangle inequality on commutators, each pair costing at most $2|\xi_i\xi_j|$ before the factor of one half. Telescoping unitary powers gives (4). This proves a fixed-time low-momentum limit uniformly on bounded $K,m$, including wave packets supported there by Fourier norm preservation. It gives no uniform control of the entire Brillouin zone.

## 4. Extra species survive a mass gap at the origin

First, $U_0(k+\pi b)=(-1)^{b_x+b_y+b_z}U_0(k)$ for integer $b$. The eight translates of the origin in a full momentum cube therefore carry copies, four near phase zero and four near phase $\pi$ at small mass. The latter change sign each tick relative to the former. A two-tick measurement alone loses that distinction.

Second, at each $`k_*=(\pm\pi/2,\pm\pi/2,\pm\pi/2)`$, $W_h=hB I$ with $B=\pm1$. The full unitary is $B(c\tau_z+s\tau_y)\otimes I$. For **every mass angle** it has both $+1$ and $-1$, each twice. At fixed $c\ne0$ expansion about any such point gives

```math
\omega_+(k_*+d)=|c||d|+O(|d|^2),\qquad
\pi-\omega_-(k_*+d)=|c||d|+O(|d|^2).
```

Indeed $A=O(|d|^3)$, $B^2=1-|d|^2+O(|d|^4)$ and $|q|^2=|d|^2+O(|d|^4)$. These cones remain gapless while the central sector is massive. Even selecting small quasienergies alone retains unwanted modes.

**Completeness of this node test.** A phase exactly zero or $\pi$ requires $(1-\zeta cA)^2=B^2+s^2|q|^2$ for $\zeta=1$ or $-1$ respectively. Write $C=A^2+|q|^2$. The identities in §2 give

$$
C\big[(1-\zeta cA)^2-B^2-s^2|q|^2\big]
=(A-\zeta cC)^2+|p\times q|^2.
\tag{5}
$$

If $C=0$, the original equation requires $B^2=1$, precisely the half-$`\pi`$ triples. If $C>0$ and $c\ne0$, a node requires $A\ne0$. Divide $p,q$ by $A$ and write $t_j=\tan k_j$. Parallelism requires $(t_x,t_y,t_z)$ parallel to $(-t_yt_z,t_xt_z,-t_xt_y)$. With three nonzero tangents the first two ratios have opposite signs. With exactly two nonzero tangents the second vector points out of their plane. Thus at most one tangent is nonzero, $q=0$ and $A=\zeta c A^2$ forces $|A|=|c|=1$. For $0<|\mu|<\pi/2$ only the half-$`\pi`$ nodes remain. At $c=0$ the original condition reduces to $A=0$ and $p=0$, giving lines where at least two cosines vanish.

**Counting conventions.** Every tick changes all three coordinate parities. The two differences of parities are conserved. The full cubic walk splits into four translated connected position classes. Within one class, shifts in momentum by $\pi b$ with even sum act by a constant phase on all sites, so four representatives are aliases. In particular the eight half-$`\pi`$ triples give two inequivalent momentum points in a single class. A fixed class and a fixed time parity restrict the sampling further. Counts of coordinates in a momentum cube therefore need not equal counts of independent observed particles. The half-$`\pi`$ modes remain distinct from the origin under all these identifications. On a finite torus the momenta must be allowed by the chosen period. The conclusions above are for the infinite lattice or compatible modes.

## 5. Long waves, packets and the first possible arrival

For a differentiable band let $v=\nabla_k\omega$. This derivative measures the motion of a narrow packet. The connection to long-time position divided by time for translation-invariant walks is developed by [Ahlbrecht and colleagues](https://arxiv.org/abs/1009.2019). Directional limits at a crossing should be taken on its separate branches.

**Packet bound.** Put $b=|\cos\mu|$. Then

$$
|v|^2\le\frac{3(1+b)}{3+b}\le\frac32.
\tag{6}
$$

To prove it use the output generators $G_j=i(\partial_{k_j}U_0)U_0^\dagger$. The phase derivative equals their expectation in a normalized eigenstate by differentiation. Remove the common outer $z$ rotation by conjugation. The three generators then are $G_z=\alpha_z$, $G_y=\alpha_y$ and $G_x=\cos(2k_y)\alpha_x-\sin(2k_y)I\otimes\sigma_z$. Each squares to one. The middle generator anticommutes with both others. Half the anticommutator of the end generators is $-\sin(2k_y)\tau_z\otimes I$.

For an eigenstate the expectation $z_0$ of $\tau_z$ is unchanged by the tick. All spatial factors commute with it, so $z_0=\cos(2\mu)z_0+\sin(2\mu)y_0$, where $y_0$ is the expectation of $\tau_y$. Since $z_0^2+y_0^2\le1$, $|z_0|\le b$, including the limiting cases. Consequently for real $u$,

$$
(u\cdot v)^2\le\langle(u\cdot G)^2\rangle
\le (1+b)(u_x^2+u_z^2)+u_y^2.
$$

Taking $u=(v_x/(1+b),v_y,v_z/(1+b))$ yields $(v_x^2+v_z^2)/(1+b)+v_y^2\le1$. By the permutation symmetry of the phase formula the same inequality holds for each choice of middle coordinate. Summing gives (6). Use regular branches first and then limits of their gradients. This bound is sharp for the massless walk. At $k=(\pi/4,\pi/4,\pi/4)$ the branch with cosine $A-B$ has velocity $(1,1,1)/\sqrt2$. Near zero, massless waves instead have limiting radial speed one. We do not assert saturation of (6) at every nonzero mass.

**Exact support.** From a single site every coordinate at tick $n$ lies between $-n$ and $n$ with parity $n$. To reach a specified extreme corner $n(\delta_x,\delta_y,\delta_z)$ with $\delta_j=\pm1$, every step is forced. Its amplitude matrix is $L^n$, where

$$
L=P_zP_yP_x e^{-i\mu\beta},\qquad P_j=(I+\delta_j\alpha_j)/2 .
$$

Adjacent projectors satisfy $P_iP_jP_i=P_i/2$ for distinct axes by anticommutation. Thus $LL^\dagger=P_z/4$. The action $F$ of $L$ on the two-dimensional range of $P_z$ determines the remaining steps. For the all-positive corner use the output basis with $\tau_z=\sigma_z=\pm1$. Direct multiplication gives

```math
F=\frac1{\sqrt8}
\begin{pmatrix}
e^{-i\pi/4}c&-i e^{-i\pi/4}s\\
i e^{i\pi/4}s&e^{i\pi/4}c
\end{pmatrix}.
```

Conjugating by a spin Pauli flips two spatial signs, and conjugating by $\beta$ flips all three, preserving the mass factor. All corners are equivalent. The eigenvalues of $F$ are $(c\pm\sqrt{2-3c^2})/4$, never both zero. Its singular values are $|c\pm s|/\sqrt8$. Thus the maximal probability at that corner over normalized input spinors is

```math
0<p_n=\tfrac14\|F^{n-1}\|^2
\le\tfrac14\left(\frac{(|c|+|s|)^2}{8}\right)^{n-1}\le4^{-n}.
```

The exact support speed is therefore $\sqrt3$ for all mass angles. At zero mass $p_n=2^{1-3n}$. With $N$ independent repetitions the chance of seeing that corner even once is at most $N p_n$. At ten ticks the optimum single-shot probability is $2^{-29}$. A fixed nonzero detection target there costs exponentially many trials. Other detectors can integrate regions or compare coherent amplitudes and require their own budgets. No single numerical front follows without the readout rule.

## 6. A finite-scale test using a setting left out of calibration

Fix a periodic box of side 32. Set $u=2\pi/32$ and $\mu=\pi/12$. The calibration data are the rest phase and an axial mode $(3,0,0)u$. Hold back the equal-length directions $(1,2,2)u$ and $(-1,2,2)u$. This is a proposed test protocol and a synthetic check. It has no independently measured outcomes.

Let $`C_n=\mathrm{Re}\,\mathrm{Tr}(U_0^n)/4`$ on a momentum mode. Two real traces give the variance of the two band cosines, and one additional signed trace reveals orientation,

```math
V=(1+C_2)/2-C_1^2=B^2+s^2|q|^2,\qquad
J=\mathrm{Re}\,\mathrm{Tr}[(\tau_z\otimes I)U_0]/4=cB .
\tag{7}
```

Here $C_1=cA$, and the rest reading fixes $c$. The first equality for $V$ uses $\cos 2\omega=2\cos^2\omega-1$. The signed trace follows from the two diagonal chirality blocks. A coherent reference path can read a real trace by preparing a uniformly mixed internal input, applying the indicated operation on one branch and identity on the other, and reading the control along $X$. This requires coherent controlled access and calibrated phase conventions. Ordinary observations of position probability alone do not provide these traces.

| Momentum in units of $u$ | $C_1$ | $V$ | $J$ | Positive phases in radians |
|---|---:|---:|---:|---:|
| $(3,0,0)$ | 0.803138 | 0 | 0 | 0.638253, 0.638253 |
| $(1,2,2)$ | 0.808627 | 0.002836 | 0.027597 | 0.531835, 0.714567 |
| $(-1,2,2)$ | 0.808627 | 0.002836 | −0.027597 | 0.531835, 0.714567 |

An isotropic, spin-degenerate extrapolation from the axis predicts no splitting at the other two settings. Even reversing the spatial gate order in (1) preserves the unordered bands and the axial calibration while reversing $J$. This follows because reversing the three Pauli factors changes the scalar triple-product sign and reverses $q$ while keeping its norm. Thus the signed trace tests an assumption the dispersion alone cannot decide. The ordering test requires a fixed orientation and calibrated chirality labels. Relabeling them flips the sign convention.

If each measured $C_n$ has simultaneous absolute error at most $\delta$ and is clipped to $[-1,1]$, the propagated error on $V$ is at most $5\delta/2$ by subtraction of squares. The zero and predicted off-axis bands of allowed $V$ are disjoint for $\delta<0.00283562/5$, with exact settings. Include additional drift and momentum uncertainty before using this threshold. A reproducible departure outside the combined error budget rejects the specified step or its measurement assumptions. Agreement would first validate a walk, with no identification of the physical lattice scale.

## 7. Limits on clocks, boosts and shared matter

An axial mode with momentum $a$ has $\cos\omega=\cos\mu\cos a$. Where $\sin\omega\ne0$, the speed along this axis and the phase response to a change of the mass parameter obey

$$
v_a=\frac{\cos\mu\sin a}{\sin\omega},\quad
d_\mu=\frac{\sin\mu\cos a}{\sin\omega},\quad
1-v_a^2-d_\mu^2
=\frac{\sin^2\mu\sin^2 a}{1-\cos^2\mu\cos^2 a}.
\tag{8}
$$

A pair of otherwise identical modes with slightly different mass settings could use their relative phase per unit mass difference as a clock at fixed momentum. For the positive continuum dispersion $\sqrt{a^2+\mu^2}$ the analogous squared derivatives sum to one. At the axial calibration above the deficit in (8) is 0.058248. This is a statement about that particular clock construction. The model supplies no microscopic binding or readout mechanism forcing material clocks to use it.

The leading continuum Hamiltonian obeys a relativistic dispersion in the chosen units. The finite spectrum's directional splitting, zone periodicity and (8) exclude ordinary linear Lorentz invariance of this dispersion with these clocks at arbitrary momenta. We have no observer-independent boost rule at the lattice scale. Equal low-energy speeds across matter labels hold if those labels share the same spatial generators and delays, as for a spectator. Conservation alone permits a block diagonal walk with different tick durations or different spatial operations in the blocks. It enforces no common speed or common response to an external field.

If a completed tick of (1) takes exactly $T$ elementary ticks uniformly, at completion times the branches measured per elementary tick are $\omega/T$ modulo $2\pi/T$, with speeds divided by $T$. A chosen extended unitary may resolve additional phase branches between completions. Nonuniform or dynamically recorded delays require their own analysis. Restriction to the central cone also needs a preparation and a mechanism suppressing scattering into the other cones. A free one-particle walk does not establish stable matter, a vacuum, or gravitation.

## 8. Reproduction

Run [wave.py](../../collection/The-Ninth-Tick/wave.py) with Python and NumPy and assertions enabled. The script builds the four-by-four product directly. Across 2,000 seeded points it checked the spectrum, node identity and finite-difference velocity bounds. The largest eigenvalue matching error in the recorded run was below $3\times10^{-15}$. It checked the special high-frequency points and all eight extreme corners, then propagated a localized state in position space through six ticks, checking probability conservation and agreement with the Fourier product.

For $K=(0.34,-0.51,0.72)$, $m=0.41$, $a=1/n$, the fixed-time operator errors at $n=4,8,16,32,64$ were 0.150787, 0.075134, 0.037533, 0.018762 and 0.009380. The fourth-order residual in (3) multiplied by $n^5$ was 0.023375 at four ticks and 0.019154 at 64. These are numerical examples under the assumed dynamics. [Wave.lean](../../collection/The-Ninth-Tick/Wave.lean) checks selected algebraic identities and bounds. The matrix, asymptotic and propagation proofs are written arguments.
