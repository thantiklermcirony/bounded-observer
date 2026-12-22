[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Tail/Scale.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can the quantum apparatus pay for the expansion?

[Guide](README.md) · [What the clock records](Centre.md) · [Classical local gravity](Curvature.md) · [Earlier field model](../Quantum-Trace/Joint.md)

**Scope.** This is a semiclassical model with a single, spatially homogeneous metric degree of freedom. The scale factor responds to the spatially integrated quantum energy, including the readout. The calculation does not impose the spatially varying Einstein constraints on a quantum state. [Curvature](Curvature.md) addresses spatially varying gravity for classical fields. The two results have different hypotheses.

## 1. The joint law

Use a periodic comoving cube of volume $V=48^3$, initial scale one, harmonic time $\tau$ and line element
$$
 ds^2=-a^6 d\tau^2+a^2dy^2 .
$$
Use the four labels, signal and two probes of [Joint](../Quantum-Trace/Joint.md) plus a passive, minimally coupled, massless scalar $S$. The active clock $T$ and $S$ initially have velocity one. The rods are affine plus periodic displacements. The positive square switch depends on $T$ and the rods only. The passive clock does not operate the two windows. The central memory may compare both clocks.

As before the real integer Fourier indices have $`\|k\|_\infty\le N`$, the fields are normalized by $L$, and the canonical commutators in these variables use $\eta=L^{-2}$. The matter generator in harmonic time is $\mathcal H_a/\eta$ with the normalized operator
$$
 \mathcal H_a=K+a^4 D+a^6 U+\eta a^3 W,\qquad
 K=\tfrac12\int|\Pi|^2,\quad D=\tfrac12\int|\nabla q|^2,\quad
 U=\tfrac12\int u^\top A(T,\mathbf R)u.
$$
Here $u=(\psi,\chi_1,\chi_2)$, $q$ lists all eight fields, and $A$ is the positive matrix in [Joint](../Quantum-Trace/Joint.md). Use the exact spatial integral at the finite cutoff. Spatial derivatives include the affine rod gradients. $W$ is a bounded positive operator on the fields and a central register. Its detailed design is given in [Centre](Centre.md). We assign it a proper energy independent of the scale factor, hence the lapse multiplier $a^3$. The assumption specifies its pressure in the reduced system.

Write $E(\tau)=\langle\mathcal H_a\rangle$, $`E_*=5V/2`$ and

```math
 r=\frac{a_\tau}{a}=H\sqrt{E/E_*},\qquad
 H^2=\frac{20\pi}{3}\frac{L^2\ell_P^2}{R^2},\qquad a(0)=1. \tag{1}
```

Here $R$ is the physical radius unit. The proper total energy is $L^2 E/(R a^3)$ and proper volume is $V R^3 a^3$. Substituting in the expanding flat Friedmann constraint gives (1). $H$ refers to the homogeneous classical centres at preparation, not the exact initial expansion including quantum dispersion. The theory assumes the gravitational coupling and this homogeneous reduction.

The reference centre energy comprises $V$ from the two clocks and $3V/2$ from the three rods. At the classical centres the initial potential is zero. Quantum preparation can give a positive potential expectation. The product packets of [Joint](../Quantum-Trace/Joint.md) in all eight fields have $`E(0)\to E_*`$ at fixed $N,W$ as $L\to\infty$. The statement follows from their variances and boundedness of the switch. We keep the cutoff zero-point energies in $E$.

## 2. Feedback identity

Along the actual unitary evolution, differentiation gives
$$
 E'=r\langle4a^4D+6a^6U+3\eta a^3 W\rangle,\qquad
 0\le E'\le 6r E .
$$
Primes here are harmonic time derivatives. Thus $E(0)\le E\le E(0)a^6$. In conformal time $d\sigma=a^2d\tau$ the factor controlling the interior massless wave tail is

```math
 \boxed{\displaystyle
 \frac{a_{\sigma\sigma}}a=\frac{r'-r^2}{a^4}
 =\frac{H^2}{E_* a^4}
 \left\langle a^4 D+2a^6 U+\tfrac12\eta a^3 W-K\right\rangle .} \tag{2}
```

Energy alone does not give the sign. Kinetic and gradient terms enter oppositely. The clock contribution is precisely the one that can cancel the rod contribution. In the initial classical reference state (2) gives $H^2/5$.

## 3. Existence on a common finite interval

Here are details because a prescribed scale factor would miss the feedback question. Use $0\le\tau\le4$, $`0<H\le0.001`$, $`E(0)\le1.1 E_*`$ and $W$ as above. Fix the spatial cutoff before this argument. The wavefunction still lives in an infinite-dimensional Hilbert space.

First prescribe a nondecreasing $C^1$ path $1\le a\le1.02$. All four terms are positive forms. Their sum plus the identity has a fixed form domain $\mathscr V$ with uniformly equivalent norms. In the finite mode position representation this requires a square-integrable gradient of the wavefunction and the finite weighted position moments specified by $D$ and $U$. A bounded $W$ makes no domain change. The forms are continuously differentiable in time. This is the setting of [constant form domain propagation](https://www.mdpi.com/2227-7390/10/2/218).

For clarity the energy identity can be recovered by a direct approximation. Project the forms onto increasing finite-dimensional subspaces dense in $\mathscr V$, approximating the initial vector in form norm. Such subspaces exist by separability. On each subspace the derivative identity and the bounds on $E$ and $E/a^6$ are ordinary matrix identities. The solutions stay bounded in $\mathscr V$. For every fixed test vector in the nested union the state pairings are equicontinuous by the form equation. Diagonal extraction and density give weak form-space convergence at each time and a weak solution with derivative in $`\mathscr V^*`$. For this regularity the Hilbert norm squared has derivative twice the real dual pairing with the derivative, as follows by time smoothing. The Schrödinger equation makes it zero. This proves uniqueness by taking differences, and gives the same solution on any subinterval, including under backward evolution.

On $[s,t]$ take the forward limit starting from the exact state at $s$ approximated in form norm. The derivative of $a^{-6}E$ is minus
$$
 r a^{-6}\langle6K+2a^4 D+3\eta a^3 W\rangle .
$$
Weak lower semicontinuity and Fatou applied to the final value and this positive integrand give the corresponding integral **upper** bound for $a^{-6}E(t)$. Evolving backwards from $t$ and using the positive derivative of $E$ gives the integral **lower** bound for $E(t)$ with integrand $r\langle4a^4 D+6a^6 U+3\eta a^3 W\rangle$. In particular $E$ is nondecreasing and $a^{-6}E$ nonincreasing. Together they give Lipschitz continuity on the interval. Differentiating the inequalities almost everywhere now gives equality in both. Weak continuity and continuity of the form norm give strong form continuity. The derivative formula holds everywhere.

This also gives continuity of the energy as a function of the trial path in $C^1$. For a converging sequence the same compactness argument gives the unique weak limit, since the forms converge uniformly in form norm. Lower semicontinuity bounds the limiting energy from below in the sense $\liminf E_n\ge E$. Applying Fatou to the decreasing rescaled energy identity gives $\limsup E_n\le E$. The energies converge uniformly by their common Lipschitz bound.

In the closed convex set of $C^1$ paths starting at one with $0\le a'\le2H$, send a trial path to

```math
 \widetilde a(t)=\exp\left(\int_0^t H\sqrt{E(s)/E_*}\,ds\right).
```

The estimate $`E\le1.1(1.02)^6 E_*`$ implies $\widetilde a\le1.01$ and $\widetilde a'\le2H$. The lower bound $D\ge3V/2$ and the common derivative estimate on $E$ give equicontinuity of the image derivatives. The map is continuous and compact in $C^1$. Schauder's fixed point theorem therefore supplies a solution of (1). The argument does not assert uniqueness of the nonlinear feedback equation. The estimates below hold for every such solution.

## 4. Why the leading curvature is not an external input

It remains possible in principle for the observer to convert enough kinetic energy into other forms to change the tail. We bound this without inserting unperturbed pressures into (2).

For a prescribed trial path let $\bar q,\bar p$ be the corresponding classical Galerkin centres **without** the register. They evolve with $K+a^4D+a^6U$. For the actual state with register define

```math
 2\mathcal E=
 \left\langle\|\Pi-\bar p\|_2^2+a^4\|\nabla(q-\bar q)\|_2^2+
 \alpha^2\|q-\bar q\|_2^2+a^6\int\xi^\top A(T,\mathbf R)\xi\right\rangle ,
 \qquad \xi=u-\bar u,\quad \alpha=2.6.
```

For this estimate take smooth bounded ramps and gates with bounded first derivatives as functions of the finitely many field positions. [Centre](Centre.md) specifies a choice. At fixed $H$, amplitude interval, gate and $N$, the bound $C_W$ on the full configuration gradient of $W$ is finite. It can be very large.

The cancellation in [Joint, equation (1)](../Quantum-Trace/Joint.md) still holds. All spring terms acquire a factor $a^6$. Spatial integration by parts cancels the $a^4$ Laplacian. The two explicit time derivatives contribute at most $6r\mathcal E$. The passive field contributes only free terms. The new force has norm at most $\eta a^3 C_W$ and contributes at most $\eta a^3 C_W\sqrt{2\mathcal E}$. The commutator with the spring vanishes because both are multiplication operators in the field coordinates. Subtract the full Hamiltonian including the register when differentiating, as in the form argument in Joint. Equivalently add the bounded register force in the momentum equation. For the finite interval all classical positions and velocities in the retained modes are bounded by their positive energy and the initial data, using finite-dimensional norm equivalence at fixed $N$. Consequently

```math
 \frac{d}{d\tau}\sqrt{2\mathcal E}
 \le C_N\sqrt{2\mathcal E}+\eta a^3 C_W,\qquad
 \sup_{\tau\le4}\sqrt{2\mathcal E}
 \le C'_N (L^{-1}+C_W L^{-2}) . \tag{3}
```

Use a regularized square root at zero. Constants may depend on the apparatus and are uniform in the indicated trial paths. No assumption about small readout disturbance has been used in (3).

For completeness, the differentiations involving linear momenta can also be justified for form solutions. Use the unitary translations in a mode coordinate and take their centred difference quotient in the weak equation. Translations preserve the domain after imposing a finite second position moment. This moment propagates by testing bounded smooth radial cutoffs of position squared against the kinetic term, bounding its square-root growth by the momentum norm. Difference quotients of the potential are bounded by a constant times $1+|q|^2$ in finite coordinates. Weighted translation continuity and time domination then give the force identity. For the remaining position multipliers use radial cutoffs and the kinetic form identity, since their gradients grow at most linearly. These steps justify (3) without a third moment of the force.

The expectations of $K,D,U$ therefore approach their classical values uniformly. For the first two use the difference of squared norms. For $U$ expand around $\bar u$ at the actual labels and use boundedness and Lipschitz continuity of $A$ against the smooth classical $\bar u$. Also $\eta\langle W\rangle\to0$. The same estimates hold without the register along the **same** trial metric.

For fixed small $H$ and small amplitude, the classical Galerkin centres approach the classical continuum fields uniformly on this slab, with their energy components. Here the continuum metric is the prescribed path, not a spatially varying solution. In the perturbations about the affine labels the equations have principal part $\partial_\tau^2-a^4\Delta$ with smooth derivative-free nonlinearities multiplied by $a^6$. At vanishing input $T=S=\tau$, the rods equal $y$ and $u=0$. For the difference in $H^{s+1}\times H^s$, integer $s\ge3$, differentiating in space gives a bound $D_s'\le C_s D_s$ for the square root of the summed energies including a position term, while in a fixed neighbourhood of the solution. This follows by spatial integration by parts, the bound on $a'$ and the product rule in $H^s$ applied to the smooth functions on a bounded field range. The first-exit estimate gives $D_s=O(|x|)$ uniformly on the compact interval for small input. The label perturbations are $O(x^2)$ since their sources contain two signal or probe factors. For projected evolution compare to the projection of the continuum solution. The same estimate includes an additive forcing bounded by the omitted position tail in $H^s$, going to zero uniformly by using one spare derivative. The zero input is retained exactly. This proves convergence, including point values, with no claim of a cutoff-independent quantum continuum limit.

It follows that on the actual metric in the ordered regime below,
$$
 \langle K\rangle=V+O(x^2)+o(1),\quad
 \langle D\rangle=3V/2+O(x^2)+o(1),\quad
 \langle U\rangle=O(x^2)+o(1).
$$
The little terms denote controllable spatial projection and quantum errors. Linear kinetic cross terms with the label background are $O(x^2)$, and the affine rod gradient cross term integrates to zero. With $a=1+O(H)$, (2) gives
$$
 a_{\sigma\sigma}/a=H^2[1/5+O(H+x^2)+o(1)] . \tag{4}
$$
The conformal potential of the massless field is the negative of this expression.

**Order of choices.** Fix the desired accuracy. Choose the small positive nominal expansion and amplitude band, then the finite spatial cutoff, then a sufficiently large finite normalization $L$ and physical radius $R=L\ell_P\sqrt{20\pi/3}/H$. More precisely, the asserted small quantities tend to zero by taking $L$ large first in the inner limit at fixed cutoff and fixed nonzero input band, then taking the cutoff large, then the small-parameter limit. The estimates are uniform over the two designs and each specified band. The radius is a resource that changes along this family. Neither the cutoff nor the size has been optimized. At fixed $H$ the ratio $L^2\ell_P^2/R^2$ stays constant while the physical radius grows. This order does not justify arbitrarily large quantum resources at fixed radius.
