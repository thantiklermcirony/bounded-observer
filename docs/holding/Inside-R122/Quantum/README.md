[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R122/Quantum/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# How many separated memories can one quantum signal write?

**Daniel John Murray · Bounded Observer R122 · Research draft · 25 December 2026**

[Calculation](../../../../papers/records-2026-12-25/Inside-R122/Quantum/check.py) · [Numerical transcript](../../../../papers/records-2026-12-25/Inside-R122/Quantum/check.txt) · [Selected algebra in Lean](../../../../papers/records-2026-12-25/Inside-R122/Quantum/Quantum.lean) · [Dependency report](../../../../papers/records-2026-12-25/Inside-R122/Quantum/Quantum-log.txt)

Send a pair of excitations down one of two right-moving channels. Each station has a blank two-state memory. The two alternatives of that memory delay different channels slightly. The passing signal writes a relative phase. A downstream station gets no information about the message before the front arrives. Long after passage the memories still distinguish which channel was used.

There is a price even when the memory states have the same bare energy. A static delay changes the quantum vacuum in the station. Different settings of an unread memory dress that vacuum differently. The accumulated effect limits how many bare memories can agree.

## 1. Results and scope

Work on the infinite line in units $\hbar=c=1$, with the stationary model defined below. Let $N$ be the number of separated stations, $w$ their common width, $\ell$ the source width and $k$ the central wave number of each of two excitations. Set the stall time $\delta=\pi/(4k)$, $\alpha=\delta/w\le1/4$, $m=1-8\alpha/3$, and
$$
 C_m^2=\frac{\sqrt{(35/18)(40/9)}}{24m^3}.
$$
The source occupies $[-\ell,0]$. The last station starts at $a_N$. For either message and **any one** inspection at time $t\ge a_N+w+\ell+N\delta$,
$$
 \boxed{\Pr(\text{at least one wrong memory})
 \ \le N\delta^2(4C_m/w+\pi/\ell)^2 .} \tag{1}
$$
This is a joint bound for a single signal. All the readings are correlated.

In the other direction define $`e_*=81\alpha^2/(12800\pi^2)`$. For the specified preparation and independent bare memory readout,

```math
 \boxed{\limsup_{t\to\infty}\Pr(\text{all correct})
 \ \le \left(\frac{1+e^{-e_*}}{2}\right)^N
 \le \exp(-Ne_*/4).} \tag{2}
```

The second result holds even for an arbitrary single rank-one joint target on the bare memories. Thus for fixed $w,\ell$ and this tuning, a fixed high success guarantee for all sufficiently late times needs $k$ of order **at least** $\sqrt N$. Equation (1) attains this order. At fixed hardware and nonzero delay the late probability of unanimous correctness tends to zero as the register grows.

**The energy law is stronger.** Section 6.3 proves that, even allowing arbitrary unitary input pulses localized to the left, the initial energy times station width must grow at least as $\sqrt{N/\epsilon}$ for small joint error $\epsilon$. The displayed construction attains that order at fixed source-to-station width ratio. The constants are far apart.

**Example.** Take $N=100$, $a_j=3j-1$ for $1\le j\le100$, $w=\ell=1$ and $k=2048$. Before $t=299$ the last station cannot distinguish the messages. At every selected $t\ge301.04$ the probability of even one wrong answer is below 0.000305. The initial expectation of the complete model Hamiltonian is below 4096.005. This excludes site rest mass, external supports, state preparation and subsequent readout electronics. The example is synthetic.

The result includes a positive-energy field, finite station and source widths, an autonomous local interaction in each station, vacuum disturbance, dispersal of information into the outgoing field and exact energy accounting for the Hamiltonian. It presupposes a one-dimensional chiral channel on a specified flat spacetime. The fixed sites break translation symmetry. Internal signal propagation within the width of one station and its mechanical support are idealized. There is no solution here of Einstein's equations for this quantum apparatus.

## 2. A localized encoding with positive energy

Use four independent complex chiral fermions, two species in each rail $b=0,1$. On the one-particle line $p=-i\partial_x$, the reference state $\Omega$ fills the negative momenta, with covariance $P=\mathbf1_{p<0}$ per species. Use the canonical anticommutation relations (CAR). The free generator $H_0$ is the normal-ordered sum of the momenta. Particles above the sea and holes below it both have energy $|p|$. Thus $H_0\ge0$, the vacuum has energy zero, and the free field evolution translates test functions to the right at speed one under conjugation by $e^{-itH_0}$. A negative-momentum hole moves to the right as well.

For normalized $f$, $C(f)=a^\dagger(f)+a(f)$ is a self-adjoint unitary. In rail $b$ apply the even unitary $A_b=C_{b,1}(f)C_{b,2}(f)$ on two distinct species, with
$$
 f(x)=e^{ikx}\sqrt{2/\ell}\sin(\pi(x+\ell)/\ell)\mathbf1_{[-\ell,0]}(x).
$$
Only fermion parity is imposed as a superselection rule. An additional charge selection rule would require a corresponding physical reference or a new encoding. $A_b$ is a compactly supported operation on the field algebra. It commutes with all operations disjoint from its support. The two preparations have the same energy distribution and are orthogonal, each carrying precisely one particle-or-hole excitation in each of the two chosen species. Their individual positive-energy wave functions can have tails. Exact absence of signaling refers to local operations and observables.

For one excitation, the energy distribution is the distribution of $|p|$ in $f$. The estimate $||p|-k|\le|p-k|$ and differentiation of the envelope imply

```math
 \|(H_0-2k) A_b\Omega\|\le 2\pi/\ell,\qquad
 2k\le \langle H_0\rangle_{A_b\Omega}\le2\sqrt{k^2+\pi^2/\ell^2}.
```

The two rails carry an ordinary classical choice of orthogonal inputs. A superposition becomes correlated with the memories.

## 3. A static Hamiltonian for the whole line

Place qubit $j$ in $[a_j,a_j+w]$ with $a_1>0$ and $`a_j+w<a_{j+1}`$. The bare energy is degenerate and the blank is $(|0\rangle+|1\rangle)/\sqrt2$. No operation changes the computational label $z_j$ during transmission. That label selects the rail delayed at station $j$. The readout is in a different basis.

Let $b_0(s)$ rise from zero to one on $[0,1]$ with derivative
$$
 b_0'(s)=\tfrac23(1-\cos 2\pi s)^2\mathbf1_{[0,1]}(s).
$$
The derivative integrates to one, is bounded by $8/3$, and has squared norm $35/18$. The squared norm of $b_0''$ is $40\pi^2/9$. Use the increasing map
$$
 g_j(x)=x-\delta b_0((x-a_j)/w),\qquad
 (U_g f)(g(x))=f(x)/\sqrt{g'(x)} .
$$
For a memory string $z$ compose the maps on each rail at just its selected stations in increasing spatial order, the first acting first. Write $G_z$ collectively for these maps and $W_z$ for their Fock implementation on both species of each rail. Section 4 proves implementability. Define
$$
 H=\sum_z|z\rangle\langle z|\otimes H_z,\qquad H_z=W_z H_0 W_z^\dagger .
$$
It is self-adjoint and positive by construction. The controlled conjugation is a way to solve the dynamics. The experiment needs no such spatially extended preparation gate. Each implementer's scalar phase cancels separately in $W_z e^{-itH_0} W_z^\dagger$. A branch-dependent additive energy in $H_z$ would produce a physical phase. This construction fixes all branch ground energies to zero, and section 4 checks that the normal-ordering scalar is the same for every string.

Indeed, under $H_z$ the field follows the map $x\mapsto G_z(G_z^{-1}(x)+t)$ on the relevant rail. In station $j$ the speed on the selected rail is $v_j(x)=g_j'(g_j^{-1}(x))$ and on the other rail it is one. Contributions from earlier maps are pure input translations there and later maps act trivially. Between stations both speeds equal one. Thus $m\le v_j\le1$. The single-particle generator is $(v_jp+pv_j)/2$. The actual speed change lies in $[a_j,a_j+w-\delta]$. The added transit time to cross the full width is exactly $\delta$ by the inverse map. The zero extension of $b_0'$ is $C^3$ with its derivatives through order three vanishing at both ends, so the maps and their inverses are $C^4$. There is no sharp time switch.

On finite-excitation test vectors the energy form differs from that of $H_0$ by its normal-ordered local speed terms multiplying the corresponding single-site projections, and a constant derived below. To verify this, differentiate the implemented flow on a CAR generator smeared by an $H^1$ test function. Its commutator with the branch Hamiltonian is the bounded CAR field obtained using the one-particle generator. This agrees with the commutator of the normal-ordered kinetic form. The vacuum belongs to the form domain by section 4. Bounded operators with these bounded commutators preserve that domain, by interpolation between the Hilbert space and the operator domain. Matrix elements on finite products therefore reduce to the vacuum expectation and the commutators, by moving particle and hole annihilators through the form to the vacuum. This determines the stated forms on test vectors. The self-adjoint dynamics throughout is defined by the explicit conjugation, without a choice of extension of a formal stress integral.

**Exact front.** For a station $j$ and any $`t<a_j`$ after preparation, conjugate $A_b$ by $e^{-itH}$. On each branch the forward support of $A_b$ is contained in $(-\infty,t]$. All maps affecting it are independent of $z_j,\ldots,z_N$. The resulting unitary acts trivially on those memory factors. Their joint reduced state is therefore exactly that obtained with no message operation, including whatever vacuum evolution the blank undergoes. A nonzero vacuum error before the front cannot by itself convey the chosen input.

This is an input-to-station statement for the specified preparation and evolution. A station shares a single qubit across its own width. The model supplies no spacetime-local dynamics for addressing different parts of that qubit independently.

## 4. How much vacuum does a delay disturb?

On one rail list the selected left endpoints $`A_1<\cdots<A_q`$. Their combined map is
$$
 G(x)=x-\delta B(x),\qquad
 B(x)=\sum_{i=1}^{q} b_0((x-A_i-(i-1)\delta)/w).
$$
Each derivative has disjoint support. This expression follows by applying the preceding $(i-1)$ full delays before the input reaches the next transition. The image transition lies in the physical station. Interpolate by $G_s(x)=x-s\delta B(x)$ for $0\le s\le1$ with these shifted supports fixed.

The projection form of the [Shale–Stinespring criterion](https://www.esi.ac.at/preprints/esi059.pdf#page=5) gives a Fock implementer if $[P,U_G]$ is Hilbert–Schmidt. Here the criterion can be checked quantitatively. The derivative of $U_{G_s}$ times its inverse is $L_s=-u_s\partial_x-u_s'/2$ with $u_s(G_s(x))=-\delta B(x)$. For real $u$ with constant tails, Fourier transformation gives

```math
 \|[P,L]\|_{\rm HS}^2
 =\frac1{24\pi^2}\int_0^\infty r|\widehat{u'}(r)|^2\,dr
 \le\frac1{24\pi}\|u'\|_2\|u''\|_2 .
```

Use $\widehat u(r)=\int u(x)e^{-irx}dx$. Between $p>0$ and $l<0$ the kernel is $-i(p+l)\widehat u(p-l)/(4\pi)$. At fixed $r=p-l$ integrate $(2p-r)^2$ from $0$ to $r$, giving $r^3/3$. Include both off-diagonal blocks, then apply Cauchy–Schwarz and Plancherel. A possible zero-frequency delta from the constant tail drops out. The identity follows first for test momenta away from zero and extends by the finite integral.

Differentiating the displacement gives $u_s'(G_s)=-\delta B'/G_s'$ and $u_s''(G_s)=-\delta B''/(G_s')^3$. Changing variables,

```math
 \|u_s'\|_2\le\delta\|B'\|_2/\sqrt m,\qquad
 \|u_s''\|_2\le\delta\|B''\|_2/m^{5/2}.
```

Integrate $\partial_s(U_{G_s}^\dagger P U_{G_s})=U_{G_s}^\dagger [P,L_s]U_{G_s}$, first between smooth vectors and then in Hilbert–Schmidt norm. The result per species is

```math
 \|[P,U_G]\|_{\rm HS}^2\le q\alpha^2 C_m^2 .
```

Across both species on each rail the sum is at most $2N\alpha^2 C_m^2$. This bounds the total number expectation of particles and holes in $W_z\Omega$ or $W_z^\dagger\Omega$. Indeed the two off-diagonal blocks give the particle and hole counts by the transformed covariance. The probability of any excitation is at most their expected number. Since $H_0$ leaves the vacuum fixed,

```math
 \|(e^{-itH_z}-1)\Omega\|
 \le 2\|(1-|\Omega\rangle\langle\Omega|)W_z^\dagger\Omega\|
 \le 2\sqrt{2N}\,\alpha C_m\le4\sqrt N\,\alpha C_m . \tag{3}
```

This holds for arbitrarily large $t$. The last simplification conservatively rounds the constant up.

**Energy accounting.** Per species the covariance of $W_z^\dagger\Omega$ is the kernel of $P$ evaluated at $G(x),G(y)$ with factor $\sqrt{G'(x)G'(y)}$. Off the diagonal $P(x,y)=-i/(2\pi(x-y))$ in our convention. Subtract the vacuum before differentiating. The kernel difference uses
$$
 \frac{\sqrt{G'(x)G'(y)}}{G(x)-G(y)}-\frac1{x-y}
 =\frac{x-y}{12}\left(\frac{G'''}{G'}-\frac32(G''/G')^2\right)(y)+o(x-y).
$$
The delta terms cancel. Acting with $-i\partial_x$ and integrating by parts gives the vacuum expectation of $H_z$ per species as $(48\pi)^{-1}\int(G''/G')^2dx$. This is the normal-ordering scalar. The integral is additive because the transition supports are disjoint. For a related general stress transformation see [Fewster and Hollands](https://arxiv.org/abs/math-ph/0412028). Here the evaluation uses the explicit free-fermion covariance.

**Trace justification.** Write $Q=U_G^\dagger P U_G$, $J=Q-P$, $R_s=p\exp(-sp^2)$ for $s>0$. The difference $J$ is Hilbert–Schmidt. Its two diagonal momentum-sign blocks are trace class since they are the particle and negative hole densities, with finite counts just proved. For smooth compactly supported $\chi$ equal to one near zero, the trace of $\chi(x/L)R_s J$ exists as a product of Hilbert–Schmidt operators. As $L\to\infty$ it tends to the sum of the two diagonal traces of $R_s J$. Indeed, the diagonal contributions converge by strong convergence of the cutoff. The off-diagonal momentum blocks of $\chi(x/L)R_s$ have squared Hilbert–Schmidt norm bounded by a constant times

```math
 \int_0^\infty r^3 L^2|\widehat\chi(Lr)|^2\,dr=O(L^{-2}),
```

by $|R_s(p)|\le |p|$ and integration over opposite momentum signs. The two diagonal traces are nonnegative and increase to the excitation energy as $s\downarrow0$.

In position space the same trace is the integral of the product of the cutoff, the differentiated Gaussian kernel and $J(y,x)$. At separation $u=x-y$, the latter is supported in the midpoint coordinate on a set of length at most $q(w+|u|)$. It is uniformly differentiable at $u=0$ by the displayed expansion and bounded by a constant times $1/|u|$ away from zero. First remove the spatial cutoff by dominated convergence and then use the differentiated Gaussian approximate identity at $u=0$. This gives exactly the diagonal derivative above and proves finiteness of the energy without assuming the full covariance difference is trace class.

Exactly two species per station see the delay. The scalar is independent of $z$. Since the initial encoding is disjoint from the stations, its even unitary leaves the expectation of their local terms unchanged. The initial mean and hence the conserved mean obey
$$
 2k\le\langle H\rangle\le
 2\sqrt{k^2+\pi^2/\ell^2}+
 \frac{N\delta^2}{24\pi w^3m^2}\frac{40\pi^2}{9} . \tag{4}
$$
In particular, this dynamical energy scales as $\sqrt N$ for $k$ proportional to $\sqrt N$ at fixed widths. Rest energy for the $N$ sites is outside (4). A device that supplies nondegenerate memory levels needs additional accounting.

## 5. A reliable late read

Let $q_z$ count how many of the $z_j$ equal the chosen rail $b$. In branch $z$, the initial compact operation commutes with $W_z$. At every stated late time its freely translated support is beyond the final transition even after all delays. Therefore the exact state of the field is
$$
 A_b(t-q_z\delta)e^{-itH_z}\Omega,
 \qquad A_b(s)=e^{-isH_0}A_b e^{isH_0}.
$$
Replacing the evolved vacuum by the original one costs at most (3) in vector norm, uniformly across the memory branches. This step retains a single delayed free signal in each branch.

Compare these signals to one common output at $t-N\delta/2$ with branch factor $e^{i2k(q_z-N/2)\delta}$. By the spectral inequality $|e^{ix}-1|\le|x|$ the per-branch vector error is at most $2|q_z-N/2|\delta\pi/\ell$. The memory branches are orthogonal and their squared weights are $2^{-N}$. The mean square of $q_z-N/2$ is $N/4$. Thus the total additional norm error is at most $`\sqrt N\,\delta\pi/\ell`$. Centering the common time avoids charging every station the entire delay of the train.

With $2k\delta=\pi/2$, the ideal register is a product of $(i,1)/\sqrt2$ for $b=0$ or $(1,i)/\sqrt2$ for $b=1$, up to one global phase. These are the two orthogonal Pauli $Y$ eigenstates. Any wrong read has zero projection on the ideal state, so its actual probability is bounded by the square of the summed norm errors. This proves (1). There is no need for independent noise, a clocked control sequence, or an observation of the rail en route.

For the comparison that neglects vacuum excitation but keeps the full signal energy distribution $\mu$, the exact all-correct probability is
$$
 \int \left(\frac{1+\sin(E\delta)}{2}\right)^N d\mu(E).
$$
The [two-grid calculation](../../../../papers/records-2026-12-25/Inside-R122/Quantum/check.txt) checks this intermediate expression. It gives a smaller error than the guarantee that includes vacuum fluctuations.

## 6. Why the number of reliable copies has a cost

Here the vacuum places a lower bound on the resources even if one could remove the spread of the packet. Two facts are needed.

### 6.1 A different station setting leaves a different vacuum

Write $P_z$ for the one-particle covariance in $W_z\Omega$. If strings $z,z'$ differ at $r$ positions, then

```math
 \|P_z-P_{z'}\|_{\rm HS}^2\ge4r e_* . \tag{5}
```

To see this, restrict the kernel to the square of one differing station. For each species one branch is distorted there and the other is translated without distortion. Earlier stations amount to additive constants in the local inverse maps and cancel in the kernel differences. In dimensionless coordinates put $g(s)=s-\alpha b_0(s)$. On changing the two output variables to $g(s),g(t)$, the contribution of the image of the unit square to the squared norm per species is

```math
 \frac1{4\pi^2}\int_0^1\int_0^1
 \left|\frac1{s-t}-\frac{\sqrt{g'(s)g'(t)}}{g(s)-g(t)}\right|^2 ds\,dt .
```

This image fits in the physical station. Take $s$ in its first eighth **in the input variable**, $t$ in its last eighth, and also the reversed pair. At either end $b_0'\le1/10$. The secant of $b_0$ across those endpoints is at least one because $b_0(s)\le s$ and $b_0(t)\ge t$. The numerator $\sqrt{g'(s)g'(t)}$ is at least $1-\alpha/10$ while the secant of $g$ is at most $1-\alpha$. The absolute difference in the integral is at least $9\alpha/10$. The rectangles together have area $1/32$. This gives $`e_*`$, with four species and disjoint station squares proving (5).

For two pure filled-sea vectors with projections $P_z,P_{z'}$, their squared overlap is at most $`\exp(-\|P_z-P_{z'}\|_{\rm HS}^2/2)`$. A short proof uses any finite list of occupied orthogonal modes of the second state. Overlap squared cannot exceed the probability they are all occupied in the first. Wick's rule expresses that probability as the determinant of the corresponding compression of $P_z$. For eigenvalues in $[0,1]$ the determinant is at most the exponential of minus the sum of missing occupations. Exhaust the occupied subspace, then interchange the two states. The larger of the two missing-occupation sums is at least half their sum, which is half the squared projection distance. Hence

```math
 |\langle W_z\Omega,W_{z'}\Omega\rangle|\le e^{-r e_*}.
```

### 6.2 Why the stationary dressing bounds an outgoing experiment

Let $F_t=e^{-itH_0}$, $B=W_z^\dagger W_{z'}$ and $D$ be the free implementation of the constant rail translations that $B$ induces far to the right. $D$ fixes the vacuum. Then
$$
 F_t^\dagger B F_t\ \longrightarrow\
 \langle\Omega,B\Omega\rangle D
 \qquad\text{weakly as }t\to\infty. \tag{6}
$$
For a compactly supported CAR polynomial $R$, its translate far to the right sees only the two constant shifts. Thus for sufficiently large $t$,
$$
 F_t^\dagger B F_t R\Omega=(D R D^\dagger)F_t^\dagger B\Omega .
$$
The free evolution on every positive excitation sector tends weakly to zero. For finite-excitation vectors the matrix elements are Fourier integrals of integrable functions in total excitation energy, by using that sum as one of the integration variables. Density and the Riemann–Lebesgue lemma complete the argument. Hence $F_t^\dagger B\Omega$ tends weakly to $\langle\Omega,B\Omega\rangle\Omega$. Boundedness and density of the polynomial vectors prove (6).

The exact field overlap of branches $z,z'$ is the matrix element of the left side of (6) between $W_z^\dagger A_b\Omega$ and $W_{z'}^\dagger A_b\Omega$. It therefore has a limit of modulus at most $`e^{-r e_*}`$. The reduced memory density matrix has entries $2^{-N}$ times these overlaps or their conjugates. Its limiting operator norm is at most the largest absolute row sum, bounded by

```math
 2^{-N}\sum_{r=0}^N\binom Nr e^{-r e_*}
 =\left(\frac{1+e^{-e_*}}2\right)^N .
```

Any rank-one target has probability at most that norm. Since $`0\le e_*\le1`$, $`1-e^{-e_*}\ge e_*/2`$. This proves (2). The time limit at fixed $N$ is taken first. No uniform rate of decorrelation in $N$ was used. A joint test that included a surrounding part of the field, alongside the bare registers, would be a different target.

### 6.3 Removing the tuning assumption from the energy lower bound

Perhaps some other pulse uses the fixed delay much more efficiently. This can be tested without assuming a narrow band or a central wave number. Allow either input to be any unitary encoding supported to the left, of finite mean energy. The same fixed blank, station maps and separate two-outcome rank-one readouts are required. Suppose both messages are correct at every station jointly with probability at least $1-\epsilon$ at all sufficiently late inspections, $0<\epsilon<1/2$. Let $E$ be the mean of the two initial energies under $H$, measured above its zero ground energy.

Take two strings differing only at one station. In (6) the relative translation $D$ shifts the two rails by opposite amounts of magnitude $\delta$. Thus $D=\exp(i\delta K)$ up to orientation, where $K$ is the difference of the commuting free rail energies and $|K|\le H_0$. For any vectors of finite mean energy,

```math
 |\langle x,(D-I)y\rangle|\le\delta
       \|H_0^{1/2}x\|\,\|H_0^{1/2}y\|.
```

This follows by the joint spectral calculus from $|e^{is}-1|\le|s|$. Put $x=W_z^\dagger A_b\Omega$, $y=W_{z'}^\dagger A_b\Omega$. The term with $I$ instead of $D$ is independent of the message because $A_b$ commutes with both implementers. The prefactor in (6) has modulus at most one and is independent of the message too. The two norm squares above are the energies of the two branches. Bound their product of norms by the arithmetic mean of the squares.

For one memory, sum the off-diagonal entries over the $2^{N-1}$ pairs differing in its label, each weighted by $2^{-N}$. Every branch enters once. Each message's limiting off-diagonal entry thus differs from the same baseline by at most $\delta E_b/2$ where $E_b$ is its initial mean energy. Both diagonals stay $1/2$. The trace distance between the two limiting qubit states equals the absolute difference of their off-diagonal entries and is at most $\delta E$. Any read succeeding with probability $1-\epsilon$ or better on both messages requires distance at least $1-2\epsilon$ by comparing the probability of one of the two decisions. Hence

```math
 \delta E\ge1-2\epsilon,\qquad
 \boxed{Ew\ \ge\ \frac{9(1-2\epsilon)}{\sqrt{51200}\,\pi}
          \sqrt{\frac{N}{-\log(1-\epsilon)}} .} \tag{7}
```

The second inequality combines the first with (2). It also holds for arbitrary rank-one local readout axes when the tested global success is the conjunction of their correct outcomes. Since $-\log(1-\epsilon)$ is between $\epsilon$ and $2\epsilon$ here, (7) and (1) match in their $\sqrt{N/\epsilon}$ dependence at fixed width ratio for $\epsilon$ bounded away from $1/2$. Indeed choosing $\delta/w$ a sufficiently small constant times $\sqrt{\epsilon/N}$ and $k=\pi/(4\delta)$ satisfies (1) and gives the same order in (4). For that choice the vacuum part of the mean energy is only $O(\epsilon/w)$.

This argument only needs the relative delay and the station profile for its lower bound. It allows waveforms without a tuned frequency, correlations among the two rails, and local preparation on the left by arbitrary allowed field unitaries. It assumes the given passive apparatus, a fixed station width and the bare-register target. It does not constrain every possible communication protocol.

## 7. A general obstruction to a perfect, permanent switch

The following check is independent of the channel geometry. Let $H\ge0$ be autonomous, $\psi$ initially normalized with mean energy $E>0$, and $P_{\rm wrong}$ a fixed projection with initial probability $1/2$. Suppose its probability is at most $\epsilon$ throughout $t\ge T>0$. Then
$$
 \epsilon\ \ge\ (1/8)^{1/\omega},\qquad
 \omega=\frac1\pi\arctan\frac1{8ET} .
$$
Indeed $f(z)=\langle\sqrt2 P_{\rm wrong}\psi,e^{-izH}\psi\rangle$ is analytic and bounded by one in the lower half-plane. On the specified real half-line $|f|\le\sqrt\epsilon$. At $\tau=1/(8E)$, the spectral inequality $(1-e^{-x})^2\le x$ gives
$$
 |f(-i\tau)|\ge 1/\sqrt2-\sqrt{\tau E}=1/(2\sqrt2).
$$
The boundary harmonic measure of $[T,\infty)$ seen from $-i\tau$ is $\omega$ by integration of $\tau/(\pi(t^2+\tau^2))$. The upper bound $|f(-i\tau)|\le\epsilon^{\omega/2}$ follows by applying the harmonic majorant to the bounded-above subharmonic function $\log|f|$, first truncated below and then taking the truncation away. This gives the stated inequality. The numerical bound can be extremely small. Its role is to rule out perfect permanent conversion from a nonzero initial wrong probability at finite energy and time. The positivity and analyticity issue is related to [Hegerfeldt's localization argument](https://arxiv.org/abs/quant-ph/9806036). Exact equality of **two message-dependent reduced states** before the front is compatible with that obstruction.

## 8. What an experiment would have to isolate

A candidate implementation would compare rail swaps, blank trials, reversed signal phases, different widths and different numbers of stations. The term sensitive to the carrier phase in section 5, the state-independent vacuum contribution and the null front should be tested separately. Changing the speed profile or allowing other memory energies changes the prediction. In particular a noisy constant pre-arrival signal independent of the rail is compatible with the model. An operational dependence on the rail before causal contact would invalidate at least one assumption about the source, interactions or readout.

These are conditional quantum predictions. The model does not choose its matter content from observer axioms, ensure mechanical stability of the fixtures, pay the thermodynamic cost of replacing blank memories, or explain individual outcomes. Although the integrated energy is the same on both rails, a local slowing of a pulse changes its instantaneous stress and the momentum exchange with its surroundings. One cannot insert this apparatus into a homogeneous gravity solution by treating all its stress as unchanged. A coupled field and support calculation is needed. Expansion, finite return paths, dispersion, losses and local generation of the excitation from an earlier angular register also require new analysis.

The [Python checks](../../../../papers/records-2026-12-25/Inside-R122/Quantum/check.py) use rational endpoints, explicit finite registers, real-space kernel integration including the tails, finite Slater determinants and the two-excitation comparison on two frequency grids. They do not discretize the full quantum field. The [eleven Lean statements](../../../../papers/records-2026-12-25/Inside-R122/Quantum/Quantum.lean) cover scalar timing, moment, speed, kernel, probability and energy comparison steps. The field construction, weak limit, operator inequalities and physical inputs remain written mathematics. No experimental detection or priority claim is implied.
