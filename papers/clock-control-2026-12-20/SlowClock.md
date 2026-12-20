# Can a distant pointer read a local sign on a fixed energy budget?

[Illustrated guide](When-the-Clocks-Cross.pdf) · [Earlier copy calculation](ChargeMemory.md) · [Computations](SlowClock.py) · [Results](SlowClock.txt) · [Lean algebra](SlowClock.lean) · [Larger questions](../../docs/reading-order.md#what-would-still-have-to-follow)

**21 December 2026 · Quantum model on a finite graph.** The previous readout gave a total momentum **if** all the clocks finished. Here a source at one site changes the direction of a pointer at a different site. The clocks react, the switch has a cost and the observer at the far end can read one field value. The interaction graph can be irregular. It needs no embedding, right angles, uniform edge lengths or background spatial dimension.

**Result under the assumptions below.** For each finite connected graph and each positive error tolerance, one can choose an autonomous apparatus which delivers the correct sign to both readers at every site, jointly with high probability at a chosen late read time. The expected energy above a specified field vacuum is less than 17 in the chosen units. The required time and clock travel can grow with the graph and the accuracy. The masses, initial state and interactions are chosen. This is an existence statement, with a separate lower bound on time. It would be incorrect to substitute a single apparatus or a single deadline for all graphs.

[A travelling source](TravellingSource.md) then replaces the site label by a fourth wave field and keeps the free clock and signal frequencies equal. Its energy reference also includes the clock vacuum.

The construction uses ordinary quantum mechanics with continuous variables, a prepared vacuum, common initial timing and a source already carrying a sign. It gives no derivation of quantum mechanics, of the gravitational field equations or of the origin of the source. The extra physical result relative to [ChargeMemory, sections 7–8](ChargeMemory.md) is the autonomous loading, completion and local read in one spatial Hamiltonian. The spatial field calculation on a curved classical geometry still needs its own estimates.

## 1. Specify what moves

Set $\hbar=1$. There are $L\ge2$ sites. Give each undirected edge a positive weight $c_e$ and an arbitrary orientation. Write $D$ for the incidence matrix with entries $-\sqrt{c_e},+\sqrt{c_e}$ in the edge row. The positive singular values of $D$ are $\omega_j$, $`1\le j<L`$. Connectivity makes the constant vector the only site zero mode. A reversal of any row convention changes no energy.

Each site $a$ has a clock $r_a$ of mass $m_a$, a store $U_a$ and two readers $w_{ia}$ of unit inertia. They are real coordinates with conjugate momenta $\pi_a,Q_a,P_{ia}$. The field variables here are the cyclic coordinates of the earlier graph calculation. In particular the physical reader coordinate is still $w_{ia}$. All different coordinate and momentum pairs commute. Let $J$ be an observable of a two-state source attached to one nominated site $o$, with eigenvalues $j=\pm1$. Initially the two preparations differ only in the source. Its sign commutes with the dynamics.

For clock travel scale $R>0$ put $h=H(r_o/R)$ and $g_{ia}=G_i(r_a/R)$. The functions are fixed smooth rises from zero to one. $H$ changes on $(0,1/2)$ and $G_i$ on $(1/2,1)$. Derivatives through order three are sufficient for the estimates here. Define
$$
 B_a=Q_a+\delta_{ao}hJ,\qquad C_{ia}=P_{ia}+g_{ia} B_a,
 \qquad \bar g_{ie}=(g_{ia}+g_{ib})/2\quad(e=ab).
$$

Use the time-independent Hamiltonian

```math
 \begin{aligned}
 \mathcal H={}&\frac{J^2}{2}
 +\sum_a\left(\frac{\pi_a^2}{2m_a}+\frac12 B_a^2+\frac12\sum_i C_{ia}^2\right)
 +\frac12\|Dr\|^2\\
 &+\frac12\left\|DU-\sum_i \bar g_i Dw_i\right\|^2
 +\frac12\sum_i\|Dw_i\|^2 .
 \end{aligned}
```

Multiplication by an edge vector is componentwise. This is a choice of springs and positive kinetic forms. The squares follow the field model. They supply inner products on instruments. They impose no spatial metric on the sites. Use the nonnegative form on smooth compactly supported wavefunctions and its Friedrichs extension. All field momenta in each displayed square commute with the clock coefficients. There is no external schedule. Dependence on the clocks changes their momenta. The half unit of source energy is included, even though $J^2=1$ in this example.

The sums $q=\sum_a Q_a$ and $p_i=\sum_a P_{ia}$ are conserved by translation symmetry in the cyclic coordinates. The instantaneous reader velocities are exactly $C_{ia}$. When **all** functions have reached one, their sums are $p_i+q+J$. This is an operator identity on the late region, since the clock-position projections commute with the field momenta. A partial read instead contains the local terms $\sum_a g_{ia}B_a$. What follows will not require an observer to collect that sum.

## 2. The energy of clocks that disagree

**[P] Exact frozen cost.** Fix the clock positions temporarily. The source term is a constant shift of the field momenta at this step. In the full field space it can be removed by a phase. On fixing total momenta replace $q$ by $q'=q+hj$. Write $g_a=(g_{1a},g_{2a})^t$, $\mu=L^{-1}\sum_a g_a$ and $S=L^{-1}\sum_a(g_a-\mu)(g_a-\mu)^t$. The least kinetic energy of the constrained momenta is
$$
 V_{\rm mean}=\frac{(q')^2+(p+\mu q')^t(I+S)^{-1}(p+\mu q')}{2L}.
$$

Indeed change momentum variables to $B_a,C_a$. Their constraints are $\sum B_a=q'$ and $\sum C_a-\sum g_a B_a=p$. In the squared norm of these variables the constraint rows have Gram matrix $L$ times the block matrix with entries $1,-\mu^t,-\mu,I+\overline{gg^t}$. The Schur complement gives the formula. Subtracting the minimizing momentum is a constant momentum translation in the relative coordinates. Thus this is also the constant term in the fixed-momentum oscillator problem.

For the frequencies change coordinates at each site to $U_a-\sum_i g_{ia}w_{ia}$ and $w_{ia}$. This makes the field kinetic term isotropic at fixed clocks. The matrix whose singular values give the nonzero frequencies becomes

```math
 \mathcal B=\begin{pmatrix}
 D&X_1&X_2\\
 0&D&0\\
 0&0&D
 \end{pmatrix},\qquad
 X_i=D\,\mathrm{diag}(g_i)-\mathrm{diag}(\bar g_i)D .
```

Indeed the $e=ab$ row of $X_i$ acting on $w_i$ is $\sqrt{c_e}(g_{ib}-g_{ia})(w_{ia}+w_{ib})/2$. The original three translation directions span the full null space after the coordinate change. Taking out their momenta leaves the same positive singular values. Diagonalize the quadratic oscillator to obtain its lowest energy as half the sum of those values. Denote the sum of singular values by $`\|\cdot\|_*`$. Define once for this graph the field vacuum reference and the available energy
$$
 E_0=\tfrac32\sum_j\omega_j,\qquad E=\langle\mathcal H\rangle-E_0 .
$$
All statements below charge the clock springs and their quantum fluctuations to $E$. The absolute energy includes $E_0$ and generally grows with $L$. This convention would require a new assessment for a gravitating vacuum.

**[P] Nonuniform settings incur a vacuum cost.** For $0\le g_{ia}\le1$,

```math
 \tfrac12\|\mathcal B\|_*-E_0
 \ \ge\ \frac{\sum_i\|Dg_i\|^2}{32\|D\|_{\rm op}} .
```

To check the constant pad each species block with zeros to make it square. Choose an orthogonal block diagonal $O$ from polar factors of the three diagonal blocks so $O^t\mathcal B$ has symmetric positive semidefinite diagonal blocks. Their traces total $2E_0$. Put $A=O^t\mathcal B$, $A=V|A|$ with orthogonal $V$ and $\Delta=\mathrm{tr}(|A|-A)$. Using a singular basis of $|A|$,

```math
 \|A-|A|\|_F^2\le2\|A\|_{\rm op}\Delta,\qquad
 2\sum_i\|X_i\|_F^2=\|A-A^t\|_F^2\le4\|A-|A|\|_F^2.
```

The first inequality follows by bounding each squared singular value by the operator norm times that singular value in $`\|(V-I)|A|\|_F^2`$. The squared Frobenius sum of the $X_i$ is $`\sum_i\|Dg_i\|^2/2`$. The horizontal block $[X_1,X_2]$ has operator norm at most $`\|D\|_{\rm op}`$. By Cauchy–Schwarz its squared output at an edge is bounded by $c_e(|w_a|^2+|w_b|^2)$, and the largest weighted degree is at most $`\|D\|_{\rm op}^2`$. Thus $`\|\mathcal B\|_{\rm op}\le2\|D\|_{\rm op}`$. Combining gives the claim. The bound holds fibre by fibre and therefore in expectation for superposed clock positions.

**An equilibrium counterexample.** The full frozen energy can nevertheless decrease. Take two sites and one unit edge with the source shift held fixed. Compare two equal reader profiles $g_1=g_2$, both uniform at $1/2$ in the first setting and both $(1/4,3/4)$ in the second. Take the two clocks a distance $1/4$ apart in the second setting and coincident in the first. A smooth rise taking those three values inside the read interval can be chosen with $R=1$. Fix $p=0$ and $`q'=\sqrt2\,u`$. The mean term changes by $-u^2/36$. The vacuum change is $3/4-1/\sqrt2$, since the relative store frequency changes from $\sqrt2$ to $\sqrt{2+1/4}$ and the two remaining frequencies stay fixed. Add $1/32$ for the clock spring. The change of frozen energy is
$$
 25/32-1/\sqrt2-u^2/36.
$$
At $u=1$ the offset costs approximately 0.04637. At $u=2$ it saves approximately 0.03697. This compares two fixed configurations. It neither finds the global minimizer nor predicts a dynamical instability. Equal clocks can follow a solution even when their synchronization does not minimize the energy.

## 3. A deadline for any prepared device of this form

**[P]** Suppose all clocks start in $r_a\le0$ with probability one. At a single time $t>0$ let $P$ be the probability they all lie in $r_a\ge R$. No independence assumption is made. The following lower bounds hold for arbitrary initial field states of finite energy, unequal positive masses and arbitrary graph weights.

**First bound.** Write $K_a(s)=\langle\pi_a^2/(2m_a)\rangle_s$. Section 2 gives $\sum_a K_a(s)\le E$. For the initial one-clock marginal, write the state as a Hilbert-valued function of $r_a$. Its density has supremum at most $\sqrt{2m_a K_a(0)}$. Integrate the derivative of its squared norm from both infinities and apply Cauchy–Schwarz. Purification covers mixed states. Use a ramp which is zero before $-b_a$, rises linearly to one at zero and is constant thereafter. Its initial expectation is at most $b_a\sqrt{2m_a K_a(0)}$. Its final expectation is at least $P$. Only the clock kinetic term contributes to the time derivative, with magnitude at most $\sqrt{2K_a(s)/m_a}/b_a$. Set $b_a=\sqrt{t/m_a}$ and average over clocks. Jensen's inequality at each time gives
$$
 P\le2\sqrt{2Et/L},\qquad Et\ge LP^2/8.
$$
This bound uses no lower bound on the clock path length, no common clock mass and no separately assumed initial width. With $\hbar$ restored the last right side is multiplied by $\hbar$.

**A stronger length-dependent bound.** Let $M=\sum m_a$, $\Lambda=D^tD$, $`d_a=(\sqrt\Lambda)_{aa}`$ and

```math
 Z=\tfrac12\|D\,\mathrm{diag}(m_a^{-1/2})\|_*,
 \qquad A_*=\tfrac12\left(\sum_a d_a^{2/3}\right)^{3/2}.
```

Here $Z$ is the lowest relative oscillator energy of the clock springs including their kinetic term. The free centre contributes zero to this infimum. Use the polar factor of $D$ as a contraction in the trace norm duality bound and then Hölder's inequality to obtain

```math
 2 Z\ge\sum_a d_a/\sqrt{m_a}\ \ge\ 2A_*/\sqrt M .
```

Split the clock kinetic energy of the total wavefunction into the gradient energy of its modulus and the energy of its probability flow. For a scalar component $\psi$, the identity is $`|\partial\psi|^2=|\partial|\psi||^2+(\mathrm{Im}\,\bar\psi\,\partial\psi)^2/|\psi|^2`$ almost everywhere, with zero current term on zeros. Sum over internal components in a fixed basis, or apply the gradient inequality to the combined density. The modulus term plus the spring potential costs at least $Z$, by the clock oscillator bound with all other coordinates fixed. The original field energy still costs at least $E_0$ by the frozen bound. Thus flow energy is at most $E-Z$.

Take the mass-weighted mean of the functions $\min(R,\max(0,r_a))$. Its mean increases by at least $PR$. Its derivative is at most $\sqrt{2(E-Z)/M}$ by Cauchy–Schwarz on the currents. The ramps here and above can be approximated by smooth bounded functions with the same derivative bounds. One may first prove the estimates on regular states and pass by energy-form approximation. Consequently

```math
 E\ge \frac{A_*}{\sqrt M}+\frac{M P^2 R^2}{2t^2},\qquad
 \boxed{8 E^3 t^2\ge 27 A_*^2 P^2 R^2}.
```

The second inequality optimizes the first over total mass. For example $4(z+k)^3-27z^2k=(4z+k)(z-2k)^2\ge0$. On unit paths $`d_a\ge\Lambda_{aa}/\|D\|_{\rm op}\ge1/2`$, so $`A_*\ge L^{3/2}/4`$. At fixed $E,R$ and success probability bounded away from zero, the required time grows at least as $L^{3/2}$ on those paths. This concerns completion by **all these clocks**. Another architecture might not require that event. Subtracting the relative clock vacuum as well would change this resource accounting.

## 4. A finite apparatus that does finish

**[P] Conditional theorem in the Hamiltonian of section 1.** Fix any one finite connected graph. There is a mass choice depending on the graph and a family of initial packets and gate lengths indexed by $T$. For all sufficiently large $T$, $E<17$ for either sign. Uniformly for $4\le s\le5$, at the single read time $t=sT$,
$$
 \Pr_j\left(r_a\ge R\ \text{and}\ j w_{ia}>\frac{T}{4L}
             \text{ for every site and both readers}\right)\longrightarrow1
 \quad (T\to\infty).
$$
All the observables inside the event commute. This asserts a bound on each single-time distribution throughout a window. It does not prescribe sequential destructive measurements or a joint trajectory at different times. In particular one local field value at any predetermined site suffices with high probability. The apparatus need not compute a total charge.

**Preparation.** Use equal clock masses $m=(1+2\sum_j\omega_j)^2$, so their relative vacuum energy $Z=(\sum_j\omega_j)/(2\sqrt m)<1/4$. Put
$$
 v=\sqrt{32/(Lm)},\qquad R=vT,\qquad \epsilon=1/T,\qquad
 x=\frac{\sum_a r_a}{LR},\qquad y_a=r_a-Rx .
$$
The relative clock coordinates are understood in the orthogonal complement of the constant vector. The centre kinetic energy becomes $k^2/64$ with $k=-i\epsilon\partial_x$. Slow time $s=t/T$ gives $i\epsilon\partial_s\Psi=\mathcal H\Psi$. The initial centre packet is

```math
 f_0(x)=\epsilon^{-1/4} F((x+1)/\sqrt\epsilon)\, e^{32 i x/\epsilon}
```

for a fixed real, normalized smooth bump $F$ supported in $(-1,1)$. Its kinetic expectation is $16+O(\epsilon)$. Its initial speed in $x,s$ units tends to one. The position spread in those units is of order $\sqrt\epsilon$. Its physical centre spread grows like $v\sqrt T$. A statement about bounded energy alone should include this cost.

Start relative clocks and nonconstant field modes in their respective uncoupled oscillator vacua. Use a common smooth normalized momentum wavefunction supported in $|q|,|p_i|\le1/8$ for the three total field momenta. Their conjugate coordinates are the site averages of the corresponding fields. Fix this wavefunction identically for both signs, including its phase. These are normalizable states. The initial calibrated position of a reader is allowed finite uncertainty. The initial state supplies shared preparation and timing.

For exact early support one can cut off the relative clock Gaussian smoothly at $|y|\le R/2$ with a plateau at $|y|\le R/4$, and renormalize. At fixed graph this costs exponentially little in norm and energy. Since the centre starts near $x=-1$, every gate is then off. The energy above $E_0$ is at most
$$
 16+\frac12+\frac14+\frac{3}{128L}+O_L(\epsilon)<17
$$
eventually. The first two terms are motion and the source, the third bounds clock fluctuations, and the fourth bounds the field translation energy. We use the uncut Gaussian in the estimates. The norm error caused by the cutoff stays small under unitary evolution and bounds its effect on every event probability.

### 4.1 Keep the other modes

Work in one sign sector and Fourier transform the mean field coordinates, writing $\xi=(q,p_1,p_2)$. In each such fibre the fast Hamiltonian acts on relative clocks and relative fields. The baseline obtained by substituting $r_a/R=x$ **in the gates only** is denoted by $A(x,\xi)$. It retains the spring energies and relative clock kinetic energy. Its ground energy is
$$
 \lambda(x,\xi)=E_0+Z+\tfrac12+V(x,\xi),\qquad
 V=\frac{(q+jH(x))^2+\sum_i[p_i+G_i(x)(q+jH(x))]^2}{2L}.
$$
At the common setting, the shift of the source at one site has a relative part. Remove it in the ground vector with the phase $\exp(-ijH(x)U_o^\perp)$ where $U_o^\perp=U_o-\sum U_a/L$. For the other field factors evaluate the unsheared real ground Gaussian in $U^\perp-\sum_iG_i(x)w_i^\perp,w_i^\perp$. Multiply by the relative clock Gaussian. This is the normalized eigenvector $\phi(x)$, independent of $\xi$. The coordinate shear has determinant one. The phase derivative has zero mean because the relative coordinates are centred. The real Gaussian is normalized. Hence $\langle\phi,\phi'\rangle=0$.

The other fast energies differ by sums of the frequencies $\omega_j$ of the three field species and $\omega_j/\sqrt m$ of the relative clocks. For this fixed graph the fast ground state is simple with positive gap. This assertion is in each mean-momentum fibre. The full Hamiltonian has continuous translation modes.

Use the actual gate arguments $x+\epsilon y_a/v$. The full operator in the fibre has form
$$
 k^2/64+A(x,\xi)+\epsilon B(x,\xi)+\mathcal R_\epsilon .
$$
Here $B$ denotes the derivative of the fast operator with respect to $\epsilon$ at zero, holding $x,y,\xi$ fixed. It is different from the site momenta $B_a$. Every term contains exactly one factor $y_a/v$ and no relative clock momentum. Thus $\langle\phi,B\phi\rangle=0$ by centring of the relative clock ground state. This is where allowing the clocks to move separately enters the proof. Simply holding the clocks equal throughout would miss the force on the clock at the source.

A precise remainder estimate suffices on a small class of vectors. The fast field operators are quadratic polynomials in relative momenta and coordinates plus bounded mean momenta. Their coefficients are products of bounded gate functions. Two derivatives in the expansion give at most $C_L(1+|y|^2)$ times field polynomials of degree at most two. Relative clock springs and their derivatives in the Hamiltonian are unaffected. Consequently $`\|\mathcal R_\epsilon u\|\le C_{L,u}\epsilon^2`$ uniformly for $x$ real and $\xi$ in the preparation box on any of the Gaussian times bounded-degree polynomial families below, with uniformly bounded coefficients. This is a vector estimate, not an operator norm estimate on all states.

### 4.2 Account for the reaction

Let $f(s,x;\xi)$ solve the scalar equation
$$
 i\epsilon\partial_s f=(k^2/64+V)f,\qquad f(0)=f_0 .
$$
Let $S$ invert $A-\lambda$ on the orthogonal complement of $\phi$, and be zero on the ground state. Define $b=S\phi'$ and $d=-SB\phi$. Use the trial state, suppressing the common momentum envelope,

```math
 \Phi=e^{-is(E_0+Z+1/2)/\epsilon}
       \big[\phi f+\epsilon d f + (i\epsilon/32)b\, kf\big].
```

All these fast vector families and the first two derivatives of $b,d$ have uniform polynomial-Gaussian bounds for a fixed graph. To see this explicitly, undo the phase and shear. The vectors $\phi'$ and $B\phi$ become finite sums of oscillator excitations, with orders bounded by the polynomial degree. The reduced inverse divides each nonzero term by its positive excitation energy. Transform back and differentiate. Three bounded derivatives of the gates suffice. These bounds depend on the graph, notably on the lowest frequencies, and on $1/v$.

**Residual calculation.** Commuting $k^2/64$ through $\phi$ contributes $(i\epsilon/32)\phi' k f+\epsilon^2\phi'' f/64$ to $(i\epsilon\partial_s-\mathcal H)\Phi$ after removing the constant phase. The other first-order term on the leading vector is $-\epsilon B\phi f$. The identities $(A-\lambda)b=\phi'$ and $(A-\lambda)d=-B\phi$ cancel both terms exactly. The remaining commutators on the two correction terms bring at least one additional $\epsilon$, using $[k,V]=-i\epsilon V'$. For instance the term from the scalar potential on $b k f$ is $+\epsilon^2 b V'f/32$. The norms of $f,k f,k^2 f$ stay bounded uniformly for the stated times by conservation of the scalar Hamiltonian norm and boundedness of $V$. Multiplication of the corrections by $\epsilon B$ and the remainder estimates therefore give

```math
 \|(i\epsilon\partial_s-\mathcal H)\Phi\|\le C_L\epsilon^2
 \quad(0\le s\le5).
```

One may compute on smooth vectors and use the strong variation-of-constants identity. The scalar solution has the necessary momentum derivatives in $x$ by the smooth bounded potential and smooth compact initial packet. The polynomial Gaussians have finite moments and derivatives in the relative coordinates. Truncation by expanding smooth cutoffs puts their products in the operator domain by graph-norm approximation. Bounds are uniform on the compact $\xi$ support. Initially $\phi$ is the unswitched vacuum and the corrections vanish on the support of $f_0$. Thus integration, including the factor $1/\epsilon$, shows that the exact wavefunction differs in norm by $O_L(\epsilon)$ from the leading term alone on the whole interval. This method follows the separation of fast and slow motion in [Spohn and Teufel](https://arxiv.org/abs/math-ph/0104024). The cancellation, clock preparation and read estimate here are for the displayed Hamiltonian.

With **one common clock** set all relative clock variables to zero, take one mass $Lm$ and remove $Z$. Then $B=d=0$ in the expansion and the $b$ correction is still needed. The same bound works. The lower bounds of section 3 count actual clock coordinates and must not be used as though this version had $L$ of them.

### 4.3 The packet crosses

For each $\xi$ let $X(s),K(s)$ be the classical trajectory of $k^2/64+V$ from $(-1,32)$. Energy conservation gives
$$
 16\dot X^2+V(X,\xi)=16+V(-1,\xi).
$$
Throughout the gate $0\le V\le113/16$ since $|q+jH|\le2$ and $|p_i|\le1/4$. This loose bound gives $\dot X>7/10$ by continuity from positive speed. The trajectory reaches one by $s=20/7$ and lies a fixed distance past one for $s\ge4$.

For the scalar quantum packet the sum of squared norms

```math
 \|(x-X)f\|^2+\|(k-K)f\|^2
```

starts at $O(\epsilon)$. Differentiate it. The velocity difference is $(k-K)/32$ and the force difference is $-V'(x)+V'(X)$. Two applications of Cauchy–Schwarz and the uniform bound on $|V''|$ bound its derivative by a constant times itself. Integration gives $O(\epsilon)$ throughout. On the leading full state the remaining clock displacements $\epsilon y_a/v$ have second moments $O_L(\epsilon^2)$. A union bound over this finite set proves that all the clocks cross with probability tending to one. The norm estimate transfers the conclusion to the exact state.

### 4.4 Read one site

A conserved total alone is insufficient. We need an observable available at that site. On the mean momenta the reader average $\bar w_i$ acts as $i\partial_{p_i}$. Let $U_\xi(s)$ propagate the scalar packet. Differentiation with respect to $p_i$ gives

```math
 i\epsilon\partial_{p_i} f(s)=
 \int_0^s U_\xi(s-u)\,(\partial_{p_i}V)(x,\xi)f(u)\,du .
```

The initial scalar packet has no momentum-parameter dependence. Replace the multiplication function inside the integral by its value along $X(u)$ using the last concentration bound. The resulting norm error is $O(\sqrt\epsilon)$, uniformly on the preparation box. The remaining integral equals $F_i(s,\xi)f(s)$, where

```math
 F_i(s,\xi)=\frac1L\int_0^s
   [p_i+G_i(X(u))(q+jH(X(u)))]\,du .
```

No derivative of the classical trajectory is required. The fixed smooth momentum envelope contributes only $O(\epsilon)$ to the scaled position. The relative field at any one site in $\phi$ has bounded second moment at this fixed graph, so its scaled contribution is $O_L(\epsilon)$. Thus on the **leading state**, $\epsilon w_{ia}-F_i$ has norm $O_L(\sqrt\epsilon)$ when applied to that state.

For clarity, $F_i$ depends on momentum, so this last estimate alone is not a simultaneous distribution of position and momentum. To infer a local sign use the following separation argument. For $s\ge4$,
$$
 LjF_i\ge -s/8+(7/8)(s-20/7)\ge1/2.
$$
Here $H$ has completed whenever $G_i$ is positive. The position operator $Y=\epsilon j w_{ia}$ and the multiplication operator $D_i=jF_i$ have commutator $i\epsilon\partial_{p_i}F_i$ on the momentum support. This derivative is uniformly bounded by differentiating the finite-time classical equations with bounded second derivatives. Extend $D_i$ smoothly and boundedly outside a neighbourhood of that compact support. For every fixed real $z$, integration of the difference between $e^{izY}$ and $e^{izD_i}$ on the leading state gives a norm bound

```math
 |z|\,O_L(\sqrt\epsilon)+\tfrac12 z^2\epsilon\|\partial_{p_i}F_i\|_\infty .
```

Indeed, move $Y-D_i$ through the multiplication $e^{iuD_i}$ in the integral. The derivative of that phase is the second term. Take a smooth compactly supported function valued in $[0,1]$, equal to one on the possible values of $D_i$ and zero at and below $1/(4L)$. Its Fourier transform has finite first and second absolute moments. Fourier inversion gives expectation tending to one for this function of $Y$. The spectral probability of $Y>1/(4L)$ is at least that expectation. This avoids differentiating a small norm error of the exact state with an unbounded observable.

Apply the bound to each site and both readers and use the union bound, then the wavefunction norm estimate for bounded probability projections. This proves section 4. Any fixed absolute resolution on the field can be accommodated for fixed graph by increasing $T$. The initial wave packet supplies the origin of the reader coordinate. A theory in which only shift-invariant differences are measurable would have to supply a comparator. The result does not say that a permanent mark survives a reset or that the clocks can be restored for free.

## 5. Return to finite observers

A continuous coordinate at each of finitely many sites is still an infinite-dimensional quantum system. The [original law](../../docs/assumptions.md) has a finite matrix representation. Can the experiment actually be put in one?

**[P] For any fixed finite graph, positive error target and this bounded read window, a finite matrix laboratory with only site and edge terms suffices.** Choose $T$ first to give less than half the target error in section 4 and strict energy margin below 17. Then choose the matrix dimension. The dimensions, coefficients and available timing are allowed to depend on the task. This order of choices is important.

Take nested finite spaces on each coordinate consisting of continuous piecewise linear functions on dyadic meshes in growing intervals with zero endpoints, extended by zero. Use the same mesh family on a given coordinate throughout a run. Use the tensor product over all coordinates and the full two-state source space. Restrict the **quadratic form** of $\mathcal H$ to the resulting space $\mathcal V_N$ and use the corresponding finite Hermitian matrix $H_N$ in an orthonormal product basis. Restrict complete terms. Squaring a truncated momentum instead changes the kinetic term. The Hamiltonian remains positive, and each term acts only on its original site or pair of sites. The projection does not turn the site graph into a complete graph.

The union is a form core. Smooth compactly supported functions are a core by the definition of this extension. On a fixed compact box, the coefficients are bounded and the form norm is controlled by the ordinary first-order Sobolev norm. Tensor hat interpolation of a smooth function converges in that norm, as follows cellwise from bounded second derivatives and a mesh tending to zero. For the prepared packet cut off the far field tails and interpolate while keeping the initial clock support inside the early region. This is possible by the strict support margin of the cut packet. The same initial field and clock state works in both source sectors. Normalization and the expected energy converge. This step would be invalid for a domain choice imposing extra internal walls. See [Fischer, Burgarth and Lonigro](https://arxiv.org/abs/2412.15889) on truncation and the choice of extension.

Here is the convergence of the dynamics needed in this experiment. Write $\Pi_N$ for projection onto $\mathcal V_N$. For a fixed vector $f$, $(I+H_N)^{-1}\Pi_N f$ is the orthogonal projection of $(I+\mathcal H)^{-1}f$ onto $\mathcal V_N$ in the form inner product. By the core property the resolvents, extended by zero, converge strongly. Their norms are at most one. Polynomial approximation on $[0,1]$ therefore gives strong convergence for continuous functions of the resolvent vanishing at zero. For $e^{-itE'}$ as a function of spectral energy $E'$, first multiply by a continuous low-energy cutoff. This product is such a function of $(1+E')^{-1}$. Convergence is uniform on a compact time interval by a finite time net and the cutoff energy bound. The omitted tail in state norm is bounded by the square root of the absolute expected energy divided by the cutoff onset. That energy is bounded along the sequence at this fixed graph and $T$. Taking the cutoff to infinity proves uniform convergence of the evolved prepared vectors for $0\le t\le5T$.

For the late position test on each clock project onto the span of hats whose whole supports lie above $R$. On each reader use the two orthogonal spans supported above $T/(4L)$ and below $-T/(4L)$. Assign everything else to an inconclusive result. This is a single three-outcome instrument independent of the source sign. These projections converge strongly to the corresponding position tests by density of compactly supported functions strictly inside each interval. Products across separate coordinates converge too. Strong convergence on a compact orbit of states is uniform, by another finite net. Thus the finite experiment meets the chosen tolerance simultaneously for both signs and all **single** read times in the window. Inconclusive outcomes count as failures. No joint measurement of clock values is needed to use a particular local reader.

Use as trips all matrices of this one finite size, with adjoint reversal and the unnormalized trace $W$. The identity representation satisfies [QuantumWeb.law](../one-law-2026-12-17/formal/InsideKernel/Law.lean) at every traveller count. The [Lean check](SlowClock.lean) applies this theorem for arbitrary finite size. The probability assigned to an output projection $F$ with prepared rank-one mark $e$ and evolution $U_t$ is $W(eU_t^\dagger F U_t)$ with the [record assumptions](../../docs/assumptions.md) of the project. This gives one experiment **permitted** by the law. The law does not force the chosen Hamiltonian, starting state, graph or accuracy.

**Why a finite window matters.** No finite matrices obey $[X,P]=iI$ in positive dimension, by taking the trace. Also every isolated finite unitary evolution returns arbitrarily close to identity at arbitrarily late times. For example, sample the eigenvalue phases at integer multiples of any given positive time. By compactness some subsequence converges, and differences of widely separated terms approach the identity. At such returns the initially identical reader states have almost the same outcome probabilities for either sign. No one fixed finite closed device of this kind can keep a readable sign at every later time starting from a common blank. A history with extra registers which never return is a different resource assumption.

## 6. What the calculations actually test

[SlowClock.py](SlowClock.py) gives the [spatial and propagation checks](SlowClock.txt). [FiniteClock.py](FiniteClock.py) gives a [separate small matrix experiment](FiniteClock.txt). All are model calculations. Use Python with NumPy and SciPy, with assertions enabled. The [Lean module](SlowClock.lean) checks selected scalar estimates, the application of the original law and a finite commutator obstruction. It does not formalize the oscillator domains, packet approximation, phase-space estimates or the convergence proof.

### Energy and equilibrium

For paths, rings, stars and irregular weighted graphs of sizes 4, 8, 16 and 32 the replay forms the sheared incidence matrix. It independently removes the translation modes in the original coordinates and diagonalizes the remaining kinetic and spring forms. The minimum translation energy is checked by a constrained linear solve. The replay tests 192 randomly varied positive mass and gate tables with a fixed seed. It checks the vacuum and timing inequalities and the signed two-site comparison of section 2.

For illustration the following are necessary time bounds at $P=0.99$, $R=1$ and $E=17$. They are not sufficient times for the apparatus of section 4, whose length also changes. The entries are in the chosen clock units.

| Sites | Unit path | Unit ring | Star | Uneven graph |
| ---: | ---: | ---: | ---: | ---: |
| 4 | 0.10387 | 0.12529 | 0.10251 | 0.13107 |
| 8 | 0.33444 | 0.36896 | 0.31539 | 0.38313 |
| 16 | 1.00199 | 1.05381 | 0.90212 | 1.07782 |
| 32 | 2.91243 | 2.98782 | 2.52199 | 3.02883 |

### Does the sign arrive at the other end?

In the continuous classical version use five sites, the same two equal reader profiles, zero initial fields and field momenta, clocks starting at $-R$ with speed $v$, and the source at site 1. Use the rise $35z^4-84z^5+70z^6-20z^7$ on $0\le z\le1$ with constant extension. Use it at $z=2x$ for loading and $2x-1$ for reading. This is $C^3$. Both source and reader reactions on the clocks are included. The solver uses the symmetry of the two readers. It monitors the Hamiltonian, the translation charges and whether the clocks have all crossed. At $4T$ record the signed displacement $5jw/T$. The far endpoint is site 5 on the path. The local target margin is $1/4$.

| $T$ | Path, site 5 | Smallest on star | Smallest on uneven graph |
| ---: | ---: | ---: | ---: |
| 1 | 0.036791 | 1.574409 | 0.540816 |
| 4 | 2.600079 | 2.122898 | 2.127518 |
| 16 | 2.209304 | 2.248212 | 2.239216 |
| 64 | 2.248495 | 2.248424 | 2.248362 |

Even at $T=1$ on the path every clock finished and the total velocity sum is correct. The far pointer fails the stated local margin. At $T=64$ every site passes on the three graphs. Reversing the sign with tighter solver tolerances gives the reversed displacement and disabling the source leaves both readers at zero. The energy drift at sampled times was below $10^{-5}$. The nonmonotone path values caution against fitting a universal rate to this example.

### Quantum checks at different levels

* The two-site test rotates the identical reader profiles into their sum and difference. The difference mode decouples. At $x=1/4,3/4$ evaluate the change of the fast operator in a basis retaining four levels on the relative clock, the relative store and the coupled relative reader. Insert the first-order correction at unit slow speed. This tests the frozen term $(A_\epsilon-\lambda)(\phi+\epsilon d+i\epsilon b)-i\epsilon\phi'$ in that small representation. From $T=64$ to 512 each doubling reduces its norm by a factor close to four. It does not integrate all the clocks in the full quantum model.
* Independently evolve the **effective** scalar packet for $L=5,q=p_i=0,j=1$. Use a finite polynomial bump proportional to $(1-z^2)^5$ for $|z|<1$, with half width $0.9\sqrt\epsilon$ and the mean carrier factored out. Use a periodic box $[-4,6)$ and symmetric split steps. Doubling 1,024 spatial points and 512 time steps changes the two reported values by less than $10^{-6}$. The scaled mean calculated by integrating the reader velocity approaches the classical ray value 2.248429, reaching 2.248333 at $T=128$. These effective packet probabilities do not certify any particular finite $T$ for the full quantum device.
* Finally evolve an entire small **finite matrix model**, without using the scalar packet approximation. This is a different test of the same local Hamiltonian. Use two sites, both reader species, unit clock masses, unit edge weight and $R=1$. Restrict each clock to the six interior linear hats on the integer mesh from $-3$ to 4. Restrict each field coordinate to the lowest two unit oscillator wavefunctions. This is one small hybrid basis, separate from the convergent mesh sequence of section 5. There are $6^2 2^6=2304$ states per source sector. The clock amplitudes in the original hat basis are proportional to $(1,i,0,0,0,0)$ at both sites, supported on the early side. All six field coordinates start in their lowest basis state. The detector is the positive spectral projection of the compressed $w$ at site 2. This two-outcome test differs from the conservative threshold projections of section 5.

| Time | Positive reading with source + | With source − | Source disabled | Link removed |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 0.500000 | 0.500000 | 0.500000 | 0.500000 |
| 2.5 | 0.559910 | 0.440090 | 0.500000 | 0.500000 |
| 4 | 0.543939 | 0.456061 | 0.500000 | 0.500000 |
| 6 | 0.451631 | 0.548369 | 0.500000 | 0.500000 |

The read times above are illustrative selections from a grid of 13. The positive and negative preparations have the same absolute expected energy, 6.85. Reversal exchanges the two probabilities. The link control removes the clock and field spring terms between the two sites. The initial state and time samples are unchanged. The script checks Hermiticity, probability, energy, both readers and agreement of 20- and 24-point quadrature per smooth piece. The time reversal of the preference on the last row is a warning against interpreting this small basis as a durable memory. No finite-size extrapolation is made from it.

**A practical loss test.** Fix the two finite matrices, the prepared state, the clock basis, the detector projection and the time before acquiring data. At time 2.5 the predicted probability difference between signs at the remote site is about 0.119819. It is zero in the disconnected arm. At time 6 the connected difference has the opposite sign. Run the two input signs and disconnected controls interleaved with separate timing and preparation checks. Compare both contrasts with simultaneous uncertainty allowances fixed before testing. A reproducible mismatch outside those allowances rejects this implementation model. The finite matrices describe an engineered experiment. Agreement by a simulator using those matrices would check its implementation. It would not independently show that this Hamiltonian describes fundamental matter.

## 7. Limits of the two-state source

For a chosen family of local interactions the source, clock, reciprocal forcing, propagation, readout and finite representation are compatible in a single experiment. The storage and communication cost depends on time, blank uncertainty and the available modes. Physical locality here means terms on sites and edges. No exact relativistic causal cone, preferred number of dimensions or universal low-energy speed was derived.

Fixing all resources at once was never achieved. The energy convention retains the clock cost but removes a graph-dependent field constant. Gate lengths, initial spreads, individual masses, dimension and runtime can be large. The proof does not solve preparation of synchronized clocks from an unprepared world. It does not provide the rate at which a **fixed** device in the world spontaneously acquires records. A source sector carrying a sign is supplied. Explaining such a sector, its stress and its origin in the gravitating wave model would require a physical derivation. The local clock transfer is a test case for that work.

The next useful comparison is between this observer's timing and the dynamics by which a separate body actually moves on the same graph. Test whether the same kinetic and spring terms allow a common low-energy metric, including their reaction to a signal and the cost of a moving detector. If the answer requires a new local term, give that term an independent test and include its energy. The [six larger questions](../../docs/reading-order.md#what-would-still-have-to-follow) remain open.
