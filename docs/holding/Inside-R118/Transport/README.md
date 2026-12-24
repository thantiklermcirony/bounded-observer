[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R118/Transport/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Can two waves stay within one observer’s reach?

**R118 · Transport on an infinite lattice · 25 December 2026**

[Calculation](../../../../papers/records-2026-12-25/Inside-R118/Transport/check.py) · [Results](../../../../papers/records-2026-12-25/Inside-R118/Transport/check.txt)

Apply a small momentum kick before the flight in one arm of an interferometer and after the flight in the other. Superpose these two orders coherently and record the output port. Both alternatives use the same positive flight time. The result measures relative motion and can bound how well one local laboratory could repair a damaged record.

Three conclusions depend on how the launch is specified.

- **One fixed packet.** For two independently propagating finite-range Hamiltonians on an infinite lattice, even entangled packets with identical dispersions lose joint access in every region growing more slowly than flight time. The exact exception is the weight where both packets occupy flat energy bands. That part stays near the launch.
- **Launch adjusted for the flight.** Narrow the momenta as the flight grows longer. Sustained access in a sublinear moving region then tests equality of group velocities at the chosen momenta. A sharp power law sets the launch and readout widths required when a band bends.
- **A bound pair.** A local interaction can keep the excitations together and give them a collective speed different from either free speed. Access then tests the pair.

The distinction matters for the clock comparison. For a nondispersive homogeneous wave the velocity test reproduces the two-speed phase error in R117. For dispersive waves a laboratory can see perfect velocity agreement and an energy mismatch at the same time.

## 1. A finite-time test before assuming a dispersion law

Use two distinguishable rails on $\mathbb Z^d$, one excitation on each, with position operators $X_1,X_2$ in lattice units. Let $R=X_1-X_2$. Internal degrees of freedom and entangled position states are allowed. Write $\psi_T=U_T\psi$ with one common unitary flight. The apparatus can apply a spatial phase ramp $K_\zeta=\exp(i\zeta\cdot R)$, giving opposite momentum shifts to the rails. A balanced path comparison of $U_T K_\zeta$ and $K_\zeta U_T$ has dark-port probability

```math
 p_T(\zeta)=\tfrac14\|U_T K_\zeta\psi-K_\zeta U_T\psi\|^2 .
```

This is a superposition of operation orders on the **same** input. No copy of an unknown state is needed. Phase alignment, coherent controls and access to both alternatives before recombination are premises. The test is a separate calibration experiment. A small laboratory cannot assume free access to a kick acting over a widely spread wave.

Define $s_t(\zeta)=\langle\sin^2(\zeta\cdot R/2)\rangle_{\psi_t}$. Subtract $U_T\psi$ from both arms and apply the triangle inequality in both directions,

$$
 \boxed{|\sqrt{p_T(\zeta)}-\sqrt{s_T(\zeta)}|\le\sqrt{s_0(\zeta)}.}
 \tag{1}
$$

The bound holds for mixed states by purification. If the particles start together, $K_\zeta\psi=\psi$ and the dark fraction is exactly $s_T$. A second recombiner setting shifted by a quarter turn then gives the other quadrature of $\langle e^{i\zeta\cdot R}\rangle_{\psi_T}$. Varying $\zeta$ recovers the separation distribution by Fourier inversion.

Let $I$ be any region at readout, $q_T=\Pr(X_1,X_2\in I)$ and $D_a=\sup_{x,y\in I}|a\cdot(x-y)|$ its width along a fixed covector $a$. Set $\zeta=a/T$. On joint access, $\sin^2(\zeta\cdot R/2)\le (D_a/2T)^2$. Elsewhere it is at most one. Hence

```math
 \boxed{q_T\le
 1+(D_a/2T)^2-
 [\sqrt{p_T(a/T)}-\sqrt{s_0(a/T)}]_+^2 .}
 \tag{2}
```

Here $`[x]_+=\max(x,0)`$. The center of the apparatus need never be estimated. Neither a limiting velocity nor absence of interactions entered the argument. The width and kick are paired directly, without identifying a physical spatial metric.

**Connection to repair.** Suppose the rails carry two assignments $L,R'$ of labels such that either exterior particle distinguishes them. The port leaves a known label state $\alpha$ instead of the desired balanced state $\beta$, with nonnegative amplitudes and overlap $\lambda=\langle\beta|\alpha\rangle<1$. The same position and internal wavefunction multiplies both assignments. In the region $I$ allow arbitrary operations and no exterior action. The largest global squared fidelity is

$$
 F_I=[\lambda+(1-\lambda)q_T]^2 .
$$

Indeed, the exterior vacuum has weight $q_T$, while on its complement the two labels give separate exterior sectors. Their overlap contributions are bounded by the geometric means of the corresponding weights, even after purifying the operation and optimizing over waste. Rotating $\alpha$ to $\beta$ coherently only when both particles are inside attains the sum. This spatial operation need not be available under additional energy or control constraints. A measured $F>\lambda^2$ requires

$$
 q_T\ge q_{\rm req}=\frac{\sqrt F-\lambda}{1-\lambda}.
 \tag{3}
$$

Equations (2) and (3) can contradict each other at a finite time. They require the same launch and free flight in the calibration and the repair trials. If the port reshapes the momentum distribution differently for each assignment, the factorization must be checked separately.

## 2. What the late port measures

Consider continuous time with $\hbar=1$. Each free rail has a translation-invariant, finite-range, self-adjoint Hamiltonian on $\ell^2(\mathbb Z^d)\otimes\mathbb C^{n_i}$, with finite $n_i$. Use the tensor sum of the two Hamiltonians and **one fixed** normalized input $\psi$. No independence of the two momenta or internal states is assumed.

In Fourier coordinates the two matrices $H_i(k)$ are Hermitian trigonometric polynomials. Normalize torus measure to one. At regular momenta let $E_{ij}(k)$ denote the distinct eigenvalues and $P_{ij}(k)$ the corresponding full projections. Put a joint law on $(k,l,j,r)$ with density

```math
 \|(P_{1j}(k)\otimes P_{2r}(l))\widehat\psi(k,l)\|^2
```

relative to torus measure and counting measure. Under this law put $V_1=\nabla E_{1j}(k)$ and $V_2=\nabla E_{2r}(l)$. Degenerate bands are counted once with their full weight.

**Velocity law.** The joint position distribution of $(X_1/T,X_2/T)$ converges weakly to that of $(V_1,V_2)$. Consequently,

```math
 \lim_{T\to\infty} p_T(a/T)
 =\mathbb E\sin^2\!\left(\frac{a\cdot(V_1-V_2)}2\right).
 \tag{4}
```

Ballistic position limits expressed by band velocities are established in the quantum-walk literature. See [Ahlbrecht and collaborators](https://arxiv.org/abs/1009.2019) for discrete time and [Abdul-Rahman and collaborators](https://arxiv.org/abs/2509.04381) for periodic Schrödinger velocities. Here are the details for the continuous-time joint experiment.

**Regularity.** For one rail of internal dimension $n$, the matrix with entries $`\mathrm{tr}\,H(k)^{i+j}`$, $`0\le i,j<n`$, has rank equal to the number of distinct eigenvalues by Vandermonde factorization with positive multiplicities. Choose a minor of maximum attainable rank nonzero somewhere. Its zeros have measure zero. A nonzero real analytic function on a connected open set has this property by the isolated-zero result in one variable and induction on coordinate boxes, expanding in one coordinate and applying Fubini to a nonzero coefficient. Where the rank is maximal each distinct eigenvalue remains separated from the others locally and cannot split. Contour integration of the resolvent gives analytic projections, and normalized traces on them give analytic energies. This also accounts for persistent degeneracy. The singular set can carry no norm of an ordinary square-summable packet.

**Limit.** Use the Fourier transform with kernel $e^{-ik\cdot x}$. Multiplication by $e^{ia\cdot X/T}$ shifts the Fourier argument by $-a/T$. For a single rail the characteristic function therefore involves the unitary product

$$
 e^{iT H(k)}e^{-iT H(k-a/T)}
 \ \longrightarrow\ \sum_j e^{ia\cdot\nabla E_j(k)} P_j(k).
$$

At every regular $k$ the cross terms vanish because their projections become orthogonal. The matching phase differences have the indicated limit by differentiability. The shifted initial function can be replaced by the unshifted one in $L^2$ with vanishing error by continuity of translation. For two rails take both factors with independent test covectors and use dominated convergence against the squared initial norm. The characteristic functions give the stated weak convergence. Equation (1) then gives (4) since $s_0(a/T)\to0$ for any fixed input.

The velocities are bounded by directional derivatives of the finite matrices, by differentiating on the spectral subspaces. Thus a sufficiently small nonzero multiple of each member of a covector basis avoids phase aliases. Zero limiting dark fraction on those $d$ tests is equivalent to $V_1=V_2$ almost surely. More quantitatively, if $|a\cdot(V_1-V_2)|\le\pi$ then

```math
 \frac{\mathbb E\!\left[(a\cdot(V_1-V_2))^2\right]}{\pi^2}
 \le\lim p_T(a/T)
 \le\frac{\mathbb E\!\left[(a\cdot(V_1-V_2))^2\right]}4 ,
```

where the numerator denotes the mean of the square. This follows from the chord and tangent bounds for sine.

## 3. The fixed-launch obstruction

Let $P_i^{\rm flat}$ be the projection onto all momentum-independent energies of rail $i$, summing the corresponding spectral projections at each momentum. Let

```math
 w=\|(P_1^{\rm flat}\otimes P_2^{\rm flat})\psi\|^2 .
```

For any coordinate norm and any radius $r(T)\to\infty$ with $r(T)/T\to0$,

$$
 \boxed{\lim_{T\to\infty}\Pr(|X_1-X_2|\le r(T))=w,\qquad
 \lim_{T\to\infty}\sup_c
 \Pr(X_1,X_2\in B(c,r(T)))=w .}
 \tag{5}
$$

For a bounded radius the upper bounds remain valid. For any center with $c(T)/T\to v\ne0$ and sublinear radius the joint probability tends to zero, even when $w>0$.

**Proof.** On an analytic band patch a prescribed velocity $v$ has a positive-measure set of preimages only if the band is affine there, $E(k)=E_0+v\cdot k$, by the analytic zero-set argument. Then $\det(H(k)-(E_0+v\cdot k)I)$ vanishes on an open patch and hence on all of $\mathbb R^d$. The matrix is periodic and bounded, so $v=0$. Conversely a constant energy with this determinant identity gives a flat band. There are only finitely many possible flat energies, by evaluating at a single momentum.

Use a countable patch cover and Fubini. For each fixed first momentum, the second can match its velocity on a set of positive measure only at velocity zero on a flat component. Applying the same argument to the first gives $\Pr(V_1=V_2)=w$. The joint spectral density is absolutely continuous in both momenta together. Entanglement cannot put a finite norm on a lower-dimensional equality surface. An ideal delta constraint between the momenta would be a different preparation.

For each fixed $\varepsilon>0$ the event of sublinear separation is eventually contained in $|X_1/T-X_2/T|\le\varepsilon$. The closed-set bound for weak convergence, followed by $\varepsilon\downarrow0$, gives an upper bound $w$. This bounds every moving aperture by using twice its radius. On the complement of the double-flat subspace the same argument gives zero. The double-flat part evolves as a finite sum of fixed square-summable vectors times phases. Its norm outside a growing ball at the origin tends uniformly to zero. The triangle inequality removes cross terms with the complement in that ball and proves both lower bounds. A nonzero moving center would require an atom at $(v,v)$, which was excluded.

Thus even two **identical** dispersions do not maintain a fixed localized pair in a moving sublinear laboratory. With $w=0$ the unrestricted repair fidelity tends to $\lambda^2$. The conclusion concerns a freely evolving, normalizable launch on the infinite lattice. Finite rings, discrete-time rigid shifts, active redirection and confinement are distinct assumptions.

## 4. The moving experiment that really tests equal speed

Now allow a **new packet for each flight horizon** $T$, supported in one smooth isolated band of each rail. Within a degenerate band any polarization is allowed. Denote the two energies by $E_i$ and the velocities at the chosen central momenta by $u_i$. Fix coordinate lengths for error estimates. Let $`L_i=\|(X_i-x_0)\psi\|`$ be the launch root mean square radius and $`\eta_i=\|(\nabla E_i-u_i)\widehat\psi\|`$ the velocity deviation, with the vector norm summing all coordinates. Assume these norms are finite. For $0\le t\le T$,

```math
 \|(X_i-x_0-t u_i)\psi_t\|\le L_i+t\eta_i .
 \tag{6}
```

In momentum coordinates $X_i=i\nabla_{k_i}$, so differentiating the scalar flight phase on this input proves (6). All polarization variation is already included in the initial derivative. The bound holds for entangled packets. The same argument with $X_1-X_2$ permits the actual initial relative radius and velocity deviation in place of sums.

For an aperture of diameter $D$ at time $T$, every configuration inside has displacement error at least $`[T|u_1-u_2|-D]_+`$ in the relative coordinate. Thus

```math
 \sqrt{q_T}\,[T|u_1-u_2|-D]_+
 \le L_1+L_2+T(\eta_1+\eta_2).
 \tag{7}
```

For a successful repair insert $q_{\rm req}$ from (3). In particular, if $L_i=o(T)$, $\eta_i=o(1)$ and $D=o(T)$, **any access probability bounded away from zero forces equal central group velocities** for fixed centers in momentum space. Conversely, when $u_1=u_2=u$, a ball centered on $x_0+tu$ of radius $r$ has

$$
 1-q_t\le\sum_i (L_i+T\eta_i)^2/r^2 .
$$

Choose a sublinear radius growing faster than both numerators before squaring. Access tends to one uniformly for any requested time in $[0,T]$. The statement concerns separate trials at selectable instants. It does not assert an undisturbed trajectory under repeated position measurements.

There is also a quantitative port prediction. From (1), (6) and $|\sin x-\sin y|\le |x-y|$,

$$
 \left|\sqrt{p_T(a/T)}-
 \left|\sin\frac{a\cdot(u_1-u_2)}2\right|\right|
 \le \frac{|a|}2\left(\frac{2(L_1+L_2)}T+\eta_1+\eta_2\right).
 \tag{8}
$$

Use dual coordinate norms in the pairing with $a$. In particular no finite-order expansion of the flight phase in $T$ was needed.

### A sharp aperture exponent for a bent band

Suppose one occupied band on a compact regular momentum patch has a derivative of order $m\ge2$ in a lattice coordinate $k$ bounded away from zero, $|\partial_k^m E|\ge c>0$. Take a rectangular patch with one connected $k$ interval and smooth spectral projection $P(k,k_\perp)$. Write $`B=1+\sup_{k_\perp}\int\|\partial_k P\|\,dk`$. A different primitive integer momentum direction can be used by changing the lattice basis. Let the launch and readout regions project to at most $N_0,N_T$ sites in the conjugate spatial coordinate. Their centers are arbitrary. For the joint probabilities $q_0,q_T$ of both particles being in the chosen regions,

```math
 \boxed{
 [\sqrt{q_0 q_T}-\sqrt{(1-q_0)(1-q_T)}]_+
 \le \frac{(2^{m+1}-2)B}{2\pi(cT)^{1/m}}\sqrt{N_0N_T}.
 }
 \tag{9}
```

This bound requires only that one rail be confined in momentum to the given band patch. The other free rail is unrestricted.

**Proof.** Let $W$ be the momentum and band projection on that rail, extended by identity on the other. At each transverse momentum the spatial kernel of $U_T W$ in the indicated coordinate has entries with operator norm bounded by the norm estimate for

```math
 \frac1{2\pi}\int e^{i[(x-y)k-T E(k,k_\perp)]}P(k,k_\perp)\,dk .
```

The other rail's unitary leaves the norm unchanged. To verify the estimate, let $\varphi$ be the phase and $M=cT$. For $m=2$, $\varphi'$ is monotone. The part with $|\varphi'|\le\sqrt M$ has length at most $2/\sqrt M$. On either remaining interval integrate by parts using $1/(i\varphi')$. Boundary terms and variation of $1/\varphi'$ together cost at most $2/\sqrt M$ per interval by monotonicity, and the amplitude derivative adds at most $(B-1)/\sqrt M$ in total. The unnormalized bound is $6B M^{-1/2}$.

For $m>2$ the portion where $|\varphi^{(m-1)}|\le M^{(m-1)/m}$ has length at most $2M^{-1/m}$ by monotonicity. Apply the preceding order to each of the at most two remaining intervals. The constants obey $C_m=2+2C_{m-1}$ with $C_2=6$, giving $C_m=2^{m+1}-2$. Compression to $N_0$ input and $N_T$ output coordinates costs at most $\sqrt{N_0N_T}$ by Cauchy–Schwarz on the block entries. The bound is uniform over transverse momenta. Projecting further onto both full access regions cannot increase it.

Let $P_0,P_T$ be these spatial projections. If either probability is zero there is nothing to show. Set $x=P_0\psi/\sqrt{q_0}$ and $y=W U_T^\dagger P_T\psi_T/\sqrt{q_T}$. Each has norm at most one, and their overlaps with $\psi$ are $\sqrt{q_0},\sqrt{q_T}$ because $W\psi=\psi$. Splitting along $\psi$ bounds $|\langle y,x\rangle|$ from below by the left side of (9). From above it is bounded by $`\|P_T U_T W P_0\|`$. This proves the claim.

**Sharpness of the power.** If $q_0+q_T$ stays above $1$ by a fixed margin then $N_0 N_T$ must grow at least as a positive constant times $T^{2/m}$. Comparable windows must each be of order at least $T^{1/m}$. This applies to probability concentration even when rare tails dominate a moment estimate.

Suppose both bands have the same central velocity and their departures from their tangent planes start at order $m$ or higher, with a nonzero order-$`m`$ term in at least one. A nonzero homogeneous polynomial has a nonzero value along some integer direction, so a patch of the stated type exists. Use smooth compactly supported momentum profiles of width $T^{-1/m}$ in smooth local polarizations. Scaling the normalized profiles gives $L_i=O(T^{1/m})$ and Taylor's theorem gives $\eta_i=O(T^{-(m-1)/m})$. By (6) a sufficiently large constant times $T^{1/m}$ then attains any fixed access target below one throughout the flight. Faster growth gives access tending to one. This proves the exponent at ordinary quadratic bending and at higher-order contacts, without a Gaussian or independence assumption for the lower bound.

## 5. When does the clock read the same geometry?

At the same momentum $k=p e$ for both species, $p>0$ and $e$ a specified spatial covector, choose $a=\kappa e$ in (8). The kick experiment approaches

```math
 \sin^2\!\left(\frac{\kappa}{2}\,
 \frac{d}{dp}[E_1(pe)-E_2(pe)]\right).
```

A direct energy comparison using the delay $\kappa/p$ instead gives the R117 uncorrected balanced-path error

```math
 \sin^2\!\left(\frac{\kappa}{2p}[E_1(pe)-E_2(pe)]\right).
```

For example the latter follows by summing the products of the sine and cosine port amplitudes at the two energies. A common phase offset cancels. Equalities here are for central plane-wave values or the narrow-packet limit with calibrated controls. **For positive homogeneous branches $E_i(pe)=p v_i(e)$ the two expressions are identical.** In that case the exchange-sign error with rail weights $f,1-f$ in R116 is $2f(1-f)$ times the same number. The two experiments are operationally different even when the numerical answers agree.

For arbitrary smooth bands, writing $d(p)=E_1(pe)-E_2(pe)$, the discrepancy before the sine involves

```math
 d'(p)-d(p)/p=p\,\frac{d}{dp}[d(p)/p].
```

Agreement of the **signed** comparisons on an interval is equivalent to homogeneity of the gap there. A single dark fraction loses sign and can have phase aliases. A calibrated quadrature and an unambiguous phase range are required for that inference. Velocity agreement on an interval permits any constant energy gap. One independent energy reading fixes the constant. More generally, on a connected momentum patch, a bound $`\|\nabla(E_1-E_2)\|\le\varepsilon`$ along a path of length $s$ bounds change in the gap by $\varepsilon s$. A common drift cancels in the comparison. R116's reconstruction of a tilted cone additionally needs signed traveling classes, all polarizations and the stated first-gradient form of the principal symbol. Generic lattice bands need not have that form.

### An explicit mismatch

In one dimension take the positive finite-range bands

$$
 E_1(k)=3-2\cos k,\qquad
 E_2(k)=4-2\cos k+\tfrac14\cos^3 k .
$$

Both have slope $2$ at $k_0=\pi/2$. Their first departures from the tangent are cubic, with coefficients $-1/3$ and $-7/12$. Their energy gap there has magnitude one. Flight-adjusted packets can maintain arbitrarily high access in windows of order $T^{1/3}$ and the kick port tends to zero. The direct phase comparison at $\kappa=1/4$ gives $\sin^2(1/(4\pi))\simeq0.006319$. Replace the second band by $4-1.5\cos k$ and the kick port tends to $\sin^2(1/16)\simeq0.003901$, while the direct phase comparison at $k_0$ stays unchanged. The central phase speeds are below $3$ in both examples, so $\kappa=1/4$ respects the R117 limit $\pi/(4V)$ at $V=3$.

For illustration, [the calculation](../../../../papers/records-2026-12-25/Inside-R118/Transport/check.py) uses momentum amplitude proportional to $\exp[-(1-\cos(k-k_0))T^{2/3}/2]$ and readout radius $2\sqrt T$ centered at $2T$. The columns are probabilities, rounded. These are large finite-ring approximations checked at two cutoffs.

| Flight time | Matched access | Matched dark port | Split access | Split dark port |
|---:|---:|---:|---:|---:|
| 64 | 0.848288 | 0.000458 | 0.000002 | 0.003853 |
| 256 | 0.890231 | 0.000079 | 0.000000 | 0.003835 |
| 1024 | 0.939036 | 0.000013 | 0.000000 | 0.003868 |
| 4096 | 0.965215 | 0.000002 | 0.000000 | 0.003887 |

## 6. A local interaction that defeats inference to free speeds

Let $S$ shift one lattice site and $J|x\rangle=|x,x\rangle$. Write $Q=I-JJ^\dagger$. Start from two free Hamiltonians $H_i=C_i I-g_i(S+S^\dagger)$ with different positive $g_i$ and $C_i>2g_i$. Set

$$
 H=Q(H_1\otimes I+I\otimes H_2)Q+
 J[C I-g(S+S^\dagger)]J^\dagger,\qquad C>2g>0 .
$$

This bounded Hamiltonian commutes with simultaneous translations. It changes the free matrix elements only at or next to a coincidence. It blocks transitions into and out of the pair subspace and permits a neighboring pair hop. Equivalently the latter moves a doubly occupied site to a neighboring empty site in the one-of-each sector. The interaction is deliberately engineered. Local binding in quantum walks has broader precedents, including [Ahlbrecht and collaborators](https://arxiv.org/abs/1105.1051).

The identity $HJ=J[C I-g(S+S^\dagger)]$ gives exact zero separation for a pair launched on the diagonal. Every opposite-kick test is dark. The pair speed $2g\sin k$ can be chosen independently of either isolated particle's dispersion. A narrowing pair packet near $\pi/2$ meets the same moving-window guarantee with cubic bending. A fixed finite aperture need not contain its spreading center of mass. A detector carried with the pair that measures relative separation and an external detector tracking a prescribed center are different devices.

**Conclusion.** Sustained access selects a common group velocity for appropriately localized free probes. It can fail for perfectly matched fixed packets, and it can succeed with unequal free laws for a composite. Identifying the result with the clock comparison needs independent control of dispersion or its tangent limit. No requirement that every observer repair these assignments, and no autonomous local implementation of the coherent controls, has been derived.

## Reproduction

Run **python -B check.py** with Python 3.12 and NumPy 2.3.5. The [transcript](../../../../papers/records-2026-12-25/Inside-R118/Transport/check.txt) includes 80 joint-state comparisons, a cutoff check, a fixed point launch with and without a double-flat component, and exact matrix equalities for a small periodic pair. Numerical checks illustrate the proofs and are not experimental evidence.
