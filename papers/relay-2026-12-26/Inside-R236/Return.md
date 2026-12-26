# A detector that learns parity while the geometry returns to a common record

**Daniel John Murray · The Bounded Observer · R236 · Controlled extension**

[Guide](README.md) · [Independent checks](return_test.py) · [Report](return_test.txt)

A clock with two internal alternatives can force a wave around two different cycles. The wave can return to its input state while the clock records a bit. The source terms need not agree along the way. The key is to match the **integrated gravitational response** as well as refocusing the wave.

Here is an exact pulse construction and a limit that allows a normalizable state of the gravitational zero mode. With nonzero limiting wave energy, the probability of reading the wrong bit tends to zero, the wave returns in norm, and the terminal geometric record becomes sharp and common. The bit distinguishes oscillator parity, which can differ even when the expected material energy is identical. During the encounter the geometry can develop appreciable spread. No claim of a sharp common geometry at all times follows.

This extension uses an area-dependent interaction and the quantization of a symmetry reduction. It addresses one potentially misleading inference from a prescribed-background calculation. Large fluctuations during a measurement do not by themselves imply a residual discrepancy in the **final** geometry.

## 1 · Carrier, coupling and the quantity to match

Set $8\pi G=1$. Use a homogeneous torus with periods $1,1,2\pi$ and $V=2\pi$,

$$
 ds_{\rm geom}^2=L^2d\tau^2-b^2dz^2-A(dx^2+dy^2),\qquad \sigma=\log b .
$$

The matter doublet is $Y(\tau)(\cos Nz,\sin Nz)$ with fixed positive integer $N$. In the notation of [the constraint audit](Reduction.md), $A$ here is its $T$, the scale $b$ here is its $e^\sigma$, and the momentum parameter $\lambda$ below is its $b$. The comoving carrier of charge density $n_c=1/(bA)$ has rest density

$$
 \rho_c=n_c^2 e,\qquad
 e=e_b(A)+\gamma I^2+\kappa(I,A)Y^2/2,\qquad \gamma>0 .
$$

The two alternatives $j=0,1$ have opposite conserved internal momenta $`I=\pm I_*`$, with equal $\gamma I^2$. The interaction can be implemented in this model by an advected rotor with term $J^a I\partial_a\chi$ in the fluid Lagrangian $J^a I\partial_a\chi-n_c^2 e$. Here $J$ is the particle current dual to the volume three-form of the material labels $X^1,X^2,Z$, equal to $x,y,z$ in comoving coordinates. Variation of $\chi$ conserves $I$ along the flow. In the homogeneous truncation the momentum of the common rotor angle is $VI$. Smooth nonnegative couplings for the two branches can be interpolated with a weight $`(1+\sin(\pi I/(2I_*)))/2`$. For a quantum rotor use $`VI_*/\hbar`$ integral.

**Where the time dependence comes from.** Use the local material invariant

```math
 A=\left(\det[-g^{-1}(dX^i,dX^j)]_{i,j=1,2}\right)^{-1/2}
```

on the displayed ansatz. The coupling sees two material axes. Its dependence on area must also be varied in the stress. For homogeneous fields and this labeling, the pressures are

$$
 P_z=\rho_c,\qquad P_x=P_y=n_c^2(e-Ae_A).
$$

Indeed changing a transverse length increases both volume and the area in $e$. Changing the longitudinal length increases only volume. The scalar product within the doublet is homogeneous, so the comoving label equations have zero spatial force gradient. More explicitly all spatial label momenta depend only on time and the coefficients of time derivatives of the labels vanish on the ansatz with spatially uniform $\chi,I$. The aligned metric and the doublet's orthogonal spatial and temporal derivatives give zero momentum flux.

For reference set $q=\sqrt V Y$, with conjugate momentum $P$. Integrating over the three labels gives the gravitational kinetic term $-V(\dot A\dot b+b\dot A^2/(4A))/L$, up to a boundary term. The matter kinetic term is $b A\dot q^2/(2L)$. The constraint after removing the factor $L/b$ is

$$
 -p_A p_\sigma/V+p_\sigma^2/(4VA)
 +\frac{P^2+A^2 N^2 q^2}{2A}+\frac{V e}{A}=0 .
$$

On the expanding branch $p_\sigma=-V\lambda$, $\lambda>0$ is conserved. The area time $s=\log A$ runs from 0 to $S\le\log 2$. Solving for $-A p_A$ gives the reduced generator

```math
 H_j(s;\lambda)=\frac{V\lambda}{4}+
 \frac{V(e_b(e^s)+\gamma I_*^2)}{\lambda}
 +\frac{1}{\lambda}\underbrace{\frac{P^2+\Omega_j(s)^2q^2}{2}}_{h_j(s)},
 \qquad \Omega_j^2=N^2e^{2s}+\kappa_j(e^s).
```

Quantize this reduced system with the usual oscillator on the line and $\lambda$ acting by multiplication on the positive half-line with measure $d\lambda$. The common terms drop out of the relative detector phase. The metric record conjugate to $-V\lambda$ acts on smooth interior packets by $\sigma=-i\hbar\partial_\lambda/V$. As a derivative on a half-line this is a symmetric operator on that domain. Its spread here is the second central moment of a Fourier measurement after extending the packet by zero to the line. This construction needs no self-adjoint momentum on a half-line.

Let $U_j(s;\lambda)$ be the wave propagator of $h_j/\lambda$ alone, and put

```math
 K_j(\lambda)=\int_0^S U_j(s;\lambda)^\dagger h_j(s)U_j(s;\lambda)\,ds .
```

Differentiating the unitary evolution in $\lambda$ gives

$$
 U_j(S;\lambda)^\dagger\partial_\lambda U_j(S;\lambda)
   =\frac{i}{\hbar\lambda^2}K_j(\lambda).
$$

Consequently the complete Heisenberg output is

```math
 \sigma_{\rm out,j}=\sigma-\frac S4
 +\lambda^{-2}\left[\int_0^S(e_b+\gamma I_*^2)\,ds+K_j(\lambda)/V\right].
```

The identity is also the integrated classical equation for the quadratic form transported by Hamilton's equations. In particular $K_0(1)=K_1(1)$ matches the entire wave contribution to this output at the nominal area momentum. Equality of the oscillator's final energy alone would be insufficient.

## 2 · Two positive cycles with equal integrated source

First work at nominal $\lambda=1$. Choose $\omega$ large enough that $S=5\pi/\omega\le\log 2$ and $\omega/2>N e^S$. Each frequency below means $\kappa_j(e^s)=\Omega_j^2-N^2e^{2s}>0$. A constant frequency segment advancing $m$ half periods sends $(q,P)$ to $(-1)^m(q,P)$, and its quantum operation is

$$
 U=e^{-i\pi m/2}\Pi^m,\qquad (\Pi\psi)(q)=\psi(-q) .
$$

This follows from the ordinary oscillator spectrum and the parity of its eigenstates. The parity operator is the same at every oscillator frequency.

| Branch | Frequency | Duration in $s$ | Half periods |
|---|---:|---:|---:|
| 0, first | $\omega/2$ | $4\pi/\omega$ | 2 |
| 0, second | $2\omega$ | $\pi/\omega$ | 2 |
| 1, entire | $\omega$ | $5\pi/\omega$ | 5 |

Hence $U_0(S;1)=1$, $U_1(S;1)=-i\Pi$. Each segment conserves its own $h$. Earlier completed segments act trivially on all quadratic forms. The coefficient of $P^2$ in $2K_j$ is the total duration, while that of $q^2$ is the time integral of $\Omega_j^2$. The two values agree since $4/4+4=5$. Thus

```math
 K_0(1)=K_1(1)=K=\frac{S}{2}(P^2+\omega^2q^2),
 \qquad \partial_\lambda[U_0^\dagger U_1]\,(S;1)=0 .
```

These are operator statements on the oscillator Schwartz space. In the ideal step schedule the difference in the two partial integrated sources just before the switch is $-3\pi\omega q^2/2$. Equality at the end does not undo intermediate dynamics.

A detector starting in $(|0\rangle+|1\rangle)/\sqrt2$ ends for a parity eigenstate $p=\pm1$ in

$$
 (|0\rangle-i p|1\rangle)/\sqrt2 .
$$

The two records are orthogonal. The wave returns exactly in its own parity sector. If the input mixes sectors coherently, measuring the detector projects those sectors and ignoring it removes the coherence. Parity interferometry itself has precedents, for example [Lutterbach and Davidovich (1997)](https://doi.org/10.1103/PhysRevLett.78.2547). Here the extra condition is equality of the integrated source in a model with a dynamical geometric degree of freedom.

### What can an exact return reveal?

A common final canonical map in both branches gives a relative unitary commuting with the irreducible position and momentum operators, hence a scalar. Even a relative sign from different windings then conveys no information about the wave. More generally, an isometry returning both $|\psi\rangle$ and $|\phi\rangle$ with pure detector tags obeys

```math
 \langle\psi|\phi\rangle
 =\langle\psi|\phi\rangle\,\langle d_\psi|d_\phi\rangle
```

after absorbing output phases into the tags. Distinct exact tags require orthogonal inputs. The odd extra half period here is essential. The canonical maps differ by inversion even though they agree on all quadratic observables. Sign must be a physical degree of freedom. The construction assumes a doublet with a material phase reference, for instance projection onto $\cos NZ,\sin NZ$ in the carrier labels, and no quotient identifying a field with its negative. A sign-gauged theory does not supply these two parity sectors.

## 3 · Smooth schedules can enforce both conditions exactly

The step example illustrates the algebra. Using its instantaneous jumps in a fluid would introduce distributional transverse pressure. Instead there exist smooth, strictly positive schedules with the same endpoint maps and integrated forms. The proof uses finite-dimensional corrections to a smoothed potential. It also permits the two schedules to agree on small neighborhoods of the initial and final events, avoiding any initial energy mismatch from a nonzero quantum field variance.

Write $Z=(q,P)^T$, $`J=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)`$, $D=\mathrm{diag}(\Omega^2,1)$, and $F'=JDF$, $F(0)=1$. The two outputs of one potential are the symplectic endpoint $F(S)$ and the symmetric matrix $`M=\int F^TDF\,ds`$ for the quadratic form $K$. There are six independent real coordinates. Perturb $\Omega^2$ at time $r$ by an impulse of unit integrated strength. In input coordinates $F(S)^{-1}\delta F(S)=JG$, the responses are

```math
 G=F(r)^T\mathrm{diag}(1,0)F(r),\qquad
 \delta M=G+(JG)^T R+R JG,\qquad
 R=\int_r^S F^TDF\,ds .
```

This follows by variation of constants. A smooth perturbation integrates these kernels against its profile. On an open constant-frequency segment starting after completed full periods, use local time $u$ and segment length $l$. There $R=(l-u)D+R_{\rm tail}$ and

```math
 G=\begin{pmatrix}
 \cos^2\Omega u &\cos\Omega u\sin\Omega u/\Omega\\
 \cos\Omega u\sin\Omega u/\Omega &\sin^2\Omega u/\Omega^2
 \end{pmatrix},\qquad
 (JG)^TD+DJG=-G' .
```

The first response spans all three symmetric entries through the functions $1,\cos 2\Omega u,\sin 2\Omega u$. Impose zero moments against these three functions in that segment. Then the first response and the tail contribution vanish, leaving the integral of $uG'$ in the second response. The two remaining moments against $u\cos 2\Omega u,u\sin 2\Omega u$ can be assigned freely. The five real functions are independent on any open subinterval, as follows by writing them as exponential polynomials with distinct exponents and multiplicities. Testing against smooth compactly supported perturbations therefore has full moment rank.

These last two responses span the plane $\mathrm{tr}(D^{-1}\delta M)=0$ because $\mathrm{tr}(D^{-1}G)$ is constant. The planes for $\omega/2$ and $2\omega$ differ, so together they supply all three entries of $\delta M$ with zero endpoint response. Thus the branch 0 potential has a surjective six-coordinate differential at the step solution. Select six smooth interior test profiles witnessing this rank. The branch 1 endpoint alone has a surjective three-coordinate differential, by the first three moments.

Smooth both profiles, with common frequency $\omega$ near both ends, making the changes arbitrarily small in $L^1$ and retaining the pointwise positive lower margin of $\kappa$. First ensure the branch 1 endpoint is $-1$ by the three-coordinate correction if needed. In fact it can stay exactly constant. Correct branch 0 on the six interior profiles to restore $F_0(S)=1$ and $M_0=M_1$. The integral equation for $F$ has a locally uniformly convergent iterated-integral expansion in $L^1$ potentials. Its parameter derivatives and those of $M$ are continuous there. The implicit function theorem in a local coordinate chart on the symplectic group consequently gives corrections tending to zero with the smoothing width. The profiles are fixed and bounded, preserving strict positivity.

Finally a purely homogeneous quadratic Hamiltonian lifts the classical path to its metaplectic propagator, see [de Gosson, *Paths of Canonical Transformations and their Quantization*](https://arxiv.org/abs/1501.03137). In the connected small deformation with fixed endpoint the two possible signs cannot change continuously. Equivalently the quantum propagator at a fixed endpoint is locally unique up to the discrete lift. Thus the same $1,-i\Pi$ pair survives. This is an existence proof. The code checks the step schedule and its differential, without claiming a manufactured smooth pulse sequence.

**Energy conditions.** For a smooth schedule and a prescribed finite upper bound $`Y^2\le M_*`$ on the classical histories of interest, one can choose a common $e_b$ so $0\le A e_A\le 2e$. First choose $de_b/ds$ larger than $`M_* \max_j|d\kappa_j/ds|/2`$. Then add a sufficiently large positive constant to $e_b$. This bounds both transverse pressures in magnitude by the carrier density. The longitudinal pressure saturates that bound. The same prescription bounds mean pressures for a specified bounded second moment. It gives neither an operator energy condition on the whole Hilbert space nor a stability analysis of the medium. Narrow transitions can require a large energy budget. Fix one smooth schedule before taking the limit below.

## 4 · A normalizable geometry, finite energy and one reliable bit

The ideal point $\lambda=1$ is a useful calibration, not a normalizable state of the gravitational momentum. There is a precise way to retain the effect with normalizable packets. In the following estimates the smooth schedule, $N$, $\omega$ and $S$ are fixed. Take a smooth normalized real bump supported in $(-1,1)$, dilate it to width $\epsilon$ around 1 and multiply by $\exp(iV\sigma_0\lambda/\hbar)$. Its initial $\sigma$ mean is $\sigma_0$, with standard deviation $O(\hbar/\epsilon)$. The same geometry packet and same internal detector superposition are used for either input. Take a number eigenstate $|k\rangle$ of the oscillator at frequency $\omega$.

### A uniform norm estimate

On a fixed compact interval about $\lambda=1$, the real symmetric matrices of $K_j(\lambda)/\lambda^2$ are smooth with bounded derivatives. Each quadratic monomial in $q,P$ applied to $|k\rangle$ has norm bounded by $C\hbar(k+1)$, from the ladder operators. As $K|k\rangle=E_k|k\rangle$, $E_k=S\hbar\omega(k+1/2)$, we obtain

```math
 \left\|\left[K_j(\lambda)/\lambda^2-E_k\right]|k\rangle\right\|
 \le C\hbar(k+1)|\lambda-1|.
```

Differentiate $e^{-i(\lambda-1)E_k/\hbar}U_j(S;\lambda)|k\rangle$ using section 1. Integrate the bound to get

```math
 \left\|U_j(S;\lambda)|k\rangle
 -e^{i(\lambda-1)E_k/\hbar}U_j(S;1)|k\rangle\right\|
 \le C'(k+1)|\lambda-1|^2 .
```

The estimate also holds in joint norm with $|\lambda-1|$ replaced by the packet half-width. The approximate output factors into the returned oscillator, its ideal detector tag, and the common geometry packet carrying the scalar dynamical phase and the displayed linear wave phase. The probability of a wrong tag in the ideal detector basis is $O((k+1)^2\epsilon^4)$. No classical mixture over the detector alternatives was substituted for the coherent state.

### The geometry must be checked separately

Norm convergence alone would not control an unbounded observable. Apply the exact output identity of section 1 to the incoming packet. Set

```math
 \sigma_{*,k}=\sigma_0-S/4+\int_0^S(e_b+\gamma I_*^2)\,ds+E_k/V .
```

The root mean square departure of the final $\sigma$ from $`\sigma_{*,k}`$ is bounded by

$$
 C_1\hbar/\epsilon+C_2[1+\hbar(k+1)]\epsilon .
$$

The first term is the derivative of the bump. The second comes from the two smooth coefficient variations and the quadratic estimate above. These estimates hold separately in each detector sector and hence in the joint state. The log scale is sharp in this sense, which also implies concentration of $b=e^\sigma$ in probability. It does not bound exponential moments of $b$.

### A simultaneous limit

Use integers $m\to\infty$, $`\hbar=J_*/m`$ in the chosen action units for a fixed $`J_*>0`$, and compare $k=m$ with $k=m+1$. Choose $`VI_*=J_*`$ so the rotor alternatives are allowed at every step. Fix $\epsilon=m^{-2/3}$. Then

* Both initial wave energies tend to the nonzero value $`\omega J_*`$. Their difference vanishes.
* Joint return error in norm is $O(m^{-1/3})$ and wrong-bit probability is $O(m^{-2/3})$.
* Terminal log-geometry error is $O(m^{-1/3})$. The two nominal log scales differ by $S\hbar\omega/V$. Even the two approximate geometry packets approach one another in norm since their relative phase across the packet is $O(\epsilon)$.
* The ideal tags are orthogonal because the parities are opposite.

This is a semiclassical family. Changing $\hbar$ here denotes taking a small ratio of the quantum of action to the characteristic action in model units. It does not assert arbitrarily good precision for a single fixed apparatus. The geometry record refers to the specified input and output cuts. During the cycle a common sharp metric is not guaranteed. The readout distinguishes an orthogonal quantum label, not two macroscopically separated material energies.

### Why the exact bit is lost at nonzero packet width

There is a converse for a binary controlled oscillator with no other readout channel. Take product inputs with a normalizable slope packet, an oscillator state of finite second moments independent of slope, and the detector initially in the same equal superposition. A perfect binary decision using the detector alone would require its two reduced output states to be pure and orthogonal, since its accessible space has dimension two. Its coherence divided by the input coherence, up to complex conjugation, is

```math
 z=\int |f(\lambda)|^2\langle\psi|U_0(S;\lambda)^\dagger U_1(S;\lambda)|\psi\rangle\,d\lambda .
```

Purity requires $|z|=1$. Equality in the unit-disc bound forces the relative unitary to map $|\psi\rangle$ to $z|\psi\rangle$ almost everywhere on the packet. The same argument can purify a mixed finite-moment input. We show that every such pure tag has $z=1$.

Put $\mu=1/\lambda$. The relative classical matrix $R(\mu)=F_0(S;\lambda)^{-1}F_1(S;\lambda)$ is real analytic in $\mu$, since the first-order system has coefficient $\mu JD_j(s)$ and its iterated-integral expansion converges on compact parameter sets. At $\mu=0$ it equals the identity. The oscillator covariance $C$ is positive definite by the uncertainty relation. The eigenstate condition forces $R C R^T=C$ on a set of positive measure. By analyticity this identity holds for every $\mu$. A fixed determinant-one change of basis brings $C$ to $\sqrt{\det C}$ times identity, so the transformed relative matrix is a rotation for every $\mu$. In two dimensions a real determinant-one matrix is symplectic.

Choose the continuous rotation angle lifting from zero at $\mu=0$. It is locally real analytic. In the corresponding quantum oscillator basis the relative propagator has phases $\exp[-i(k+1/2)\theta(\mu)]$ with the orientation chosen accordingly. This uses the metaplectic lift with identity at $\mu=0$ and the cancellation of common scalar terms. At least one basis coefficient of the transformed input is nonzero. Its phase must equal $z$ on that positive-measure set. Analyticity forces the phase to be constant and its value at zero is 1. Two orthogonal pure tags are therefore impossible for such a packet. This proof excludes an exact detector-only decision at finite packet width, while section 4 shows how close the controlled example can come. Access to the gravitational degree of freedom in the final readout changes the question.

### A numerical check without the asymptotic bound

For the step schedule normalize the oscillator coordinates by $(\sqrt\omega q,P/\sqrt\omega)$. Factor the nominal parity and its phase out of $U_0^\dagger U_1$. The remaining classical map $R=-F_0^{-1}F_1$ is near identity. Write $u=(R_{11}+R_{22}+i(R_{21}-R_{12}))/2$ and $x=1/|u|$. The real part of the diagonal number-state amplitude of the remaining operation is

```math
 \sqrt{x}\,P_k(x)\cos\big((k+1/2)\arg u\big)
```

on the continuous branch from identity, where $P_k$ is the Legendre polynomial. To see this, singular-value decomposition into rotation, squeeze and rotation gives $|u|=\cosh r$ for squeeze parameter $r$ and $\arg u$ equal to minus the sum of rotation angles in the oscillator convention. For the squeeze, the diagonal overlap is that of a normalized Hermite function with its unitary rescaling by $a=e^r$. Summing those overlaps with weights $z^k$ and integrating the Hermite Mehler kernel gives

$$
 \frac{\sqrt{2a}}{\sqrt{(1+a^2)(1+z^2)-4az}}
 =\frac{\sqrt x}{\sqrt{1-2xz+z^2}} .
$$

The detector's wrong-bit probability is one half of one minus the mean of the real amplitude in the packet. For the cosine packet in [the reduction](Reduction.md) with half-width $m^{-2/3}$, the larger error for the two inputs is about 0.267 at $m=64$ and 0.026 at $m=32768$. [The calculation](return_test.py) checks the two quadrature grids for this illustration. It uses the ideal step profile. The convergence proof above applies to any one of the matched smooth schedules, with constants that can depend on the profile.

## 5 · How much information can disappear from ordinary moments?

At nominal area momentum the same parity readout distinguishes states with identical **mean energies** and identical stresses computed from first and second oscillator moments. For example compare $|1\rangle$ with $(\sqrt3|0\rangle+|4\rangle)/2$. Both have mean occupation 1 and vanishing expectations of the annihilation operator and its square. Both first moments vanish and their covariance matrices agree. Within either detector branch quadratic dynamics preserves equality of the corresponding moments throughout.

For a stronger example adapt the [binomial bosonic codes of Michael et al. (2016)](https://arxiv.org/abs/1602.00008). Given any finite degree $d$, choose an odd spacing $L>d$ and an integer $r>d/2$. Form two normalized states

```math
 |\psi_p\rangle=
 \sum_{\substack{0\le j\le r\\(-1)^j=p}}
 \sqrt{\binom rj/2^{r-1}}\,|Lj\rangle,\qquad p=\pm1 .
```

They have parity $p$. A polynomial of degree at most $d$ in the canonical pair has no off-diagonal terms between the displayed levels, and its diagonal number-state expectation is a polynomial of degree at most $\lfloor d/2\rfloor$ in occupation. This follows by normal ordering. The alternating binomial sum annihilates every polynomial of degree below $r$. Thus the two states agree on all these moments, including after any common linear canonical evolution. This is a different statement from the sharp semiclassical comparison in section 4. Matching finitely many moments does not imply small fluctuations. The comparison concerns wave observables within a branch, not the detector's final interference.

## 6 · What this does and does not close

The construction permits a nontrivial record with common terminal gravitational response. An endpoint-only measure of backreaction would miss the temporary source discrepancy. The interaction uses engineered material area dependence in the reduced model. A constant detector shift $\kappa$ on a preassigned interval need not realize these cycles. The code assumes fixed internal alternatives and an ideal final projective readout. It does not implement a local preparation and readout network for a global mode.

The two rotor momenta in section 4 are $\pm m\hbar$ for the collective degree of freedom. A mismatch $\delta\chi$ of the angular reference introduces a relative phase $`2m\,\delta\chi`$. Even with ideal wave dynamics the wrong-tag probability is then $`\sin^2(m\,\delta\chi)`$. A vanishing error needs angular mismatch $o(1/m)$ near the calibrated setting. If allowed observables commute with each rotor momentum and no phase reference is available, the interference measurement is unavailable.

This is a quantization of the specified reduced degrees of freedom. Other gravitational modes, stability of the sector under inhomogeneous perturbations, rotor superselection, reference axes, and quantum consistency of the full field theory remain separate questions. No universal prediction about a gravitational detector or the quantum of action follows. The model rules out the simpler inference that acquiring any useful bit inevitably leaves the detector branches with different final geometry.

