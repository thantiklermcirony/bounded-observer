# Inferring the wave operator from local clocks

**Daniel John Murray · Bounded Observer · R181 · Main reconstruction theorem**

[Guide](README.md) · [Beyond a wave model](Records.md) · [Pair ambiguity](Signs.md) · [Discrete geometry](Network.md) · [Waves on wires](Paths.md) · [Interacting rival](Echo.md)

R180 reconstructed a periodic material by assuming how its layers were joined. Here we drop that architecture. There is no supplied dimension, mesh, shape, position or list of modes. Several contacts can make local interventions and compare the resulting records. We ask what underlying dynamics are fixed by those records.

**Theorem.** Within the real quadratic vacuum class below, the ideal local clock histories determine the complete matrix of rest frequency measures on the observed contacts, up to a sign convention at each contact. They determine all clock couplings and the wave operator on the smallest reducing space containing the contacts, up to an isometry carrying those contacts along. Conversely those data predict every history of the specified clocks. The orthogonal unobserved sector may vary freely.

Two contacts at a time suffice when the wave stiffness generates a positivity-preserving heat flow in the contact convention. In general, signs around loops matter, and higher correlations recover them. The sign step uses the classical cycle argument for principal minors, with a different observable. The clock supplies an integral over determinants rather than the minors themselves.

This is an identification theorem inside a dynamical class. The existence of local observers alone does not select that class. [The three-clock experiment](Echo.md) shows why agreement of all pairs cannot establish that the dynamics are quadratic.

## 1. Assumptions and experimental data

Work in units $\hbar=1$. Use a real Hilbert space of canonical mechanical coordinates and a positive self-adjoint stiffness $K=\omega^2$ with $\omega\ge mI$, $m>0$. The oscillator field is in its free Fock vacuum $\Omega$. The rest generator $H_0=d\Gamma(\omega)$ counts the sum of the frequencies of the excitations. We allow a continuous spectrum. No modes below the gap or time-dependent background are assumed.

There is a finite family of distinct orthonormal real contact vectors $e_a$ with
$`\mu_a=\|\sqrt\omega e_a\|^2<\infty`$. Orthogonality refers to canonical kinetic normalization. It assigns no distance between sites. Each clock has known bare inertia $M_a>0$, a positive unknown coupling $b_a$ and the kinetic interaction $b_a\dot T_a^2\langle e_a,\dot U\rangle^2/2$. At fixed clock momenta the Hamiltonian is

$$
 H_0+\sum_a D_{a,p_a},\quad
 D_{a,p}=\max_v\left[pv-M_a v^2/2-
 \frac{b_a v^2 P_{e_a}^2}{2(1+b_a v^2)}\right].
$$

The modes can be strongly mixed. It is the orthogonal **contacts** that make the kinetic elimination separate. Work at $|p|\sqrt{b_a}<2M_a$. One may also take this bounded-perturbation Hamiltonian directly as a postulate. The weak limit below uses arbitrarily small momenta.

Define $G_a=b_a\mu_a$, $w_a=\sqrt\omega e_a/\sqrt{\mu_a}$ and $X_a=\sqrt{2/\mu_a}P_{e_a}$. In the free vacuum the commuting $X_a$ are standard normal individually, with correlations $\langle w_a,w_b\rangle$. In momentum coordinates put

$$
 A_a=(M_a+G_a X_a^2/2)^{-1}.
$$

Since a maximizer satisfies $|v|\le |p|/M_a$, comparing the two quadratic penalties obtained by setting the denominator to 1 and to $1+b_ap^2/M_a^2$ gives

```math
 0\le D_{a,p}\le p^2/(2M_a),\qquad
 \|2D_{a,p}/p^2-A_a\|\le b_ap^2/(4M_a^3).
```

For the second inequality use $x/(M_a+x)^2\le1/(4M_a)$ with $x=b_aP_{e_a}^2$.

**Access.** We assume coherent local momentum pulses and their reversals, repeatable vacuum preparations, a common calibrated ordering and time scale, and the ability to recover complex register coherences including phase. A separate register at each pulse suffices. Prepare independent equal superpositions of pulse and idle. The off-diagonal element comparing the all-idle history with a specified history gives, after known normalization, its vacuum amplitude. Products of local register quadratures determine that element after the records are brought together. No direct force connecting two contacts and no measurement of a hidden coordinate are used. Precision requirements can grow rapidly with the number of pulses. Packet widths are taken to zero before weak limits. These timing and reference resources are assumptions of the experiment.

## 2. What chronological data determine

Use a pulse of duration $h$ at momentum $p$ or leave it idle. Divide the difference of its two propagators by $-ih p^2/2$. As $h\downarrow0$ this tends strongly to $2D_{a,p}/p^2$ by the integral perturbation identity, with norm at most $1/M_a$. For a word of $r$ pulses take the alternating sum of amplitudes over all pulse subsets, keeping every slot and gap the same. Distributivity puts the propagator difference in each slot. Divide by the product of the factors above, take the short-duration limit at fixed momenta, then the weak limit. This yields
$$
 B_{a_r\ldots a_1}(t_{r-1},\ldots,t_1)=
 \langle\Omega,A_{a_r}e^{-it_{r-1}H_0} A_{a_{r-1}}
 \cdots e^{-it_1H_0}A_{a_1}\Omega\rangle .
 \tag{1}
$$

The single-letter result $F_a=\mathbb E A_a$ strictly decreases from $1/M_a$ to zero as $G_a$ increases, by pointwise comparison off a Gaussian null set and dominated convergence. Thus each $G_a$ is known.

Positive energy makes (1) bounded and analytic in each gap in the lower half-plane, continuous to the real line, with other gaps real or below it. This follows from the spectral integral for each propagator. Equality on any product of open real intervals determines equality throughout. In one variable the difference has zero boundary values on an interval, extends there by reflection and vanishes by the identity theorem. Apply this one variable at a time. In particular we know (1) at $t_j=-iu_j$ with all $u_j>0$. No apparatus is sent through imaginary time. This continuation asserts uniqueness and can be extremely unstable.

## 3. Turning a clock moment into a sign measurement

Write $s_i$ for cumulative positive gaps at successive insertions. Define
$$
 R_{ab}(u)=\langle w_a,e^{-u\omega}w_b\rangle,\qquad
 C_{ij}=R_{a_i a_j}(|s_i-s_j|).
$$
The continued word is exactly
$$
 B(-i\mathbf u)=\mathbb E\prod_{i=1}^r (M_{a_i}+G_{a_i} Z_i^2/2)^{-1},
 \qquad Z\sim N(0,C).                                               \tag{2}
$$
To verify this formula, represent the rest vacuum by the constant 1 on standard Gaussian momentum coordinates. On a normalized Gaussian exponential $`\exp(X(f)-\|f\|^2/2)`$ the oscillator semigroup sends $f$ to $e^{-u\omega} f$, by expanding in symmetric tensor powers. Here $X(f)$ is the centered Gaussian linear variable with covariance the real inner product. The same action is obtained by taking conditional expectation after one Gaussian step with contraction $T=e^{-u\omega}$ and independent innovation with covariance $I-T^2$. Indeed the innovation exponential supplies exactly the missing normalization. The exponentials span a dense subspace by the Hermite expansion on each finite set of coordinates. The step is a contraction in Gaussian $L^2$ by conditional expectation. Concatenating the steps proves (2), also for a continuous one-particle spectrum by finite Gaussian projections. The identity uses a common momentum phase for all real contacts.

Use the reciprocal integral in each factor and perform the Gaussian integral. With $D=\mathrm{diag}(G_{a_i}x_i)$ and $x_i>0$ the measured number is

```math
 \int_{(0,\infty)^r}
 \frac{\exp(-\sum_i M_{a_i} x_i)}{\sqrt{\det(I+\sqrt D\,C\sqrt D)}}
 \,d^r x.                                                          \tag{3}
```

For two insertions the determinant is $(1+D_1)(1+D_2)-D_1D_2 C_{12}^2$, where $D_i=D_{ii}$. Thus one moment determines $|C_{12}|$ by strict monotonicity. This includes a repeated contact at two times. The diagonal function $R_{aa}(u)$ is strictly positive.

For the general sign problem construct a graph on **contacts** with an edge $ab$ if $R_{ab}$ is not identically zero on $u>0$. Each such function is real analytic there. Its square determines it up to **one** global sign on that interval. Indeed if $f^2=g^2$ the analytic product $(f-g)(f+g)$ vanishes identically. A zero of the function does not give a new independent sign choice.

Consider a chordless cycle of length $r\ge3$. Use each of its contacts once in (2). Choose increasing times such that no edge in the cycle vanishes at the relevant lag. For example take equally spaced times with spacing outside the finite union of the rescaled discrete zero sets. Every proper principal minor of $C$ now has a forest as its off-diagonal graph and depends only on the magnitudes. In the determinant of (3), the only sign-dependent terms are the two orientations of the full cycle. Together they contribute
$$
 2(-1)^{r-1}\left(\prod_i D_i\right)\prod_{ab\ {\rm on\ cycle}} C_{ab}.
$$
Here $C_{ab}$ uses the chosen times of the two labeled contacts. The two possible loop signs give strictly ordered determinants throughout the positive integration region if both choices are admissible. The integral cannot erase that ordering. Therefore the measured moment chooses the loop sign. If only one choice is positive semidefinite, that already resolves it.

Cycles with chords split into shorter cycles and the shared edge sign occurs twice. Thus all cycle products of the sign ratios between two candidates agree with $+1$. Choose a root on each component and propagate signs along a spanning tree. Path independence gives signs $\epsilon_a=\pm1$ such that

```math
 R'_{ab}(u)=\epsilon_a\epsilon_b R_{ab}(u)
```

for every lag and pair. Conversely these changes leave all squared-momentum measurements invariant. Contact orientation is a convention. The classic principal-minor argument appears in [Engel and Schneider](https://www.sciencedirect.com/science/article/pii/0024379580902347) and related algorithms in [Brunel and Urschel](https://arxiv.org/abs/2404.06302). Here the extra step is the strict order in (3), which avoids a need to measure each determinant directly.

## 4. When all the signs follow from pairs

Suppose $\langle e_a,e^{-tK}e_b\rangle\ge0$ for all $a,b$ and $t>0$ in a fixed contact convention. Then for distinct contacts

```math
 \sqrt{\mu_a\mu_b}\,R_{ab}(0)
 =-\frac1{2\sqrt\pi}\int_0^\infty t^{-3/2}
                    \langle e_a,e^{-tK}e_b\rangle\,dt \le0 .
```

The left side is a form pairing. Use the scalar representation of $\sqrt\lambda$ by integrating $1-e^{-t\lambda}$ with the displayed weight, then polarize. Absolute convergence follows by Cauchy–Schwarz applied to $I-e^{-tK}$ and the finite diagonal integrals. Orthogonality kills the identity contribution. If the result is zero, continuity and positivity make the heat pairing identically zero. Laplace uniqueness then annihilates the whole cross spectral measure, so the edge is absent. On each present edge $R_{ab}(0)<0$ fixes the analytic sign. Pair histories therefore suffice. The heat semigroup is a calculational test on $K$. It does not assume diffusive real-time dynamics.

## 5. Recovering the actual operator

Let $E_\omega$ be the frequency spectral resolution. We have obtained the Laplace transforms of the finite signed measures
$$
 d\nu_{ab}(k)=\langle w_a,dE_\omega(k)w_b\rangle .
$$
Each transform uniquely determines its measure. To see this put $y=e^{-k}$ and take nonnegative integer lags including the continuous limit at zero. Equality on powers gives equality on continuous functions on $[0,1]$ by polynomial approximation. The finite matrix measure is positive semidefinite on every Borel set. Contact normalization now yields

```math
 \boxed{\mu_a=\left(\int k^{-1}\,d\nu_{aa}\right)^{-1},\quad
 b_a=G_a/\mu_a,\quad
 d\sigma_{ab}(k)=\frac{\sqrt{\mu_a\mu_b}}{k}\,d\nu_{ab}(k).}          \tag{4}
```

In particular $\int d\sigma_{ab}=\delta_{ab}$. The resolvent used by the geometry papers follows without any further measurement,
$$
 g_{ab}(s)=\int\frac{d\sigma_{ab}(k)}{s^2+k^2}
           =\langle e_a,(K+s^2)^{-1}e_b\rangle .
$$

Construct formal vector-valued simple functions with inner product $`\sum_{ab}\int\overline{f_a}h_b\,d\sigma_{ab}`$. Quotient zero vectors and complete. Constant coordinate functions give the contacts. Multiplication by $k$ is the frequency operator with its natural domain. In any realization the map $f\mapsto\sum_a f_a(\omega)e_a$ preserves inner products on simple functions and has dense range in the closed span of all spectral projections of the contacts. It intertwines spectral projections and therefore the possibly unbounded generator. The space is exactly the smallest reducing space containing the contacts. Orthogonal complements stay in their free vacuum in every permitted history. Lifting the isometry to Fock space intertwines the clock perturbations, whose squared momenta ignore the possible contact sign reversals. This proves both directions of the theorem.

For a complete contact basis one recovers $K$ itself in these coordinates, up to the signs. With partial contacts the same operator on the reducing space can have different realizations as a geometric network. In particular the dimension of that space and the number of hidden sites are different questions.

## 6. A test of the whole quadratic hypothesis

The logic can be run backwards. Start with ideal weak histories of all orders, assume they have the positive-energy continuation in §2 and extract candidate $G_a$ and $R_{ab}$ by §§2–3. Require $`0<F_a<1/M_a`$ for all contacts. Reject if the loop choices are inconsistent, or if there is no finite real symmetric positive matrix measure $\nu$ supported above a common positive gap with these transforms and unit diagonal totals. Require (4) to give the identity normalization, including off-diagonal zeros. Finally require every continued word to obey (2) with this **same** kernel.

These tests are necessary and sufficient for a realization of the weak words in this class. Sufficiency follows by the multiplication construction, taking a free Fock vacuum and the couplings in (4). Equality at the interior imaginary times in each variable forces equality back to the real boundary by analyticity and continuity. Finite-strength pulse data can then be tested against the unique accessible predictions of the specified $D_{a,p}$. Agreement of infinitesimal data alone does not force a law at finite momentum without a hypothesis tying them together.

The checks are ideal consistency conditions. No finite sample certifies the infinitely many identities, and analytic continuation does not provide a noise-stable inversion. [Signs](Signs.md) investigates the pair ambiguity. [Network](Network.md) and [Paths](Paths.md) ask when a graph or a travel distance is fixed by the recovered resolvent. [Echo](Echo.md) gives a nonquadratic rival that matches all pairs yet fails a finite joint check. [Records](Records.md) asks what observable dynamics remain identifiable even if the quadratic hypothesis fails.
