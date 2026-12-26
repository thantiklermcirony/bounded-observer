# Exchanging a wave packet with a register

**Daniel John Murray · The Bounded Observer · R208 · 26 December 2026**

[Guide](README.md) · [Finite checks](exchange.py) · [Output](exchange.txt)

R207 used nonlinear functions of already assembled field operators to prepare packets and count them. Here the only field primitive is a bounded self-adjoint local operator $C$ and its translates. A time-ordered sequence of **linear couplings** approaches a transfer of a single excitation to or from a register. The same prescription works in two different local theories with the stated common calibration. It uses no scattering amplitudes as control parameters.

There are two versions. The direct calculation uses one extended qubit per packet. That is an idealization because different parts of the packet can be spacelike separated. Sections 6–8 give a more expensive implementation using distributed, commuting controls within a pulse and causal communication between pulses.

## 1 · Statement and price of the controls

Use units $c=\hbar=1$ and a local massive vacuum theory in three space dimensions. Assume positive energy, an isolated nondegenerate neutral spin-zero shell $\omega(p)=\sqrt{m^2+|p|^2}$, vacuum uniqueness and cyclicity, a gap $m>0$, the rest of the spectrum at and above invariant mass $2m$, ordinary spacelike commutation and the bosonic Haag–Ruelle scattering isometries $W_\pm$. Use spacetime translations $\alpha_{t,x}$ implemented by $\exp(iHt-iP\cdot x)$. See [Dybalski and Gérard, §2 and Eq. 2.4](https://arxiv.org/pdf/1308.5187#page=7) for spectral transfer and [§6](https://arxiv.org/pdf/1308.5187#page=18) for creation operators and wave isometries.

The following are additional apparatus assumptions.

* A calibrated bounded local $`C=C^*`$ is directly addressable in a fixed-size laboratory region, with smooth spacetime translates in operator norm. Its vacuum-to-particle function $c(p)=(P_1 C\Omega)(p)$ is smooth and nonzero almost everywhere on the band used. Here $P_1$ projects onto the isolated shell. Use Lebesgue-normalized one-particle wave functions throughout. Choose the same $c(p)$, including the phase convention, in both candidate descriptions. The rest of the matrix elements may differ. A common calibration is a restriction on the models and their interfaces. A mismatch is not corrected by the proof.
* One can implement time-ordered interactions with real programmable coefficients multiplying $C(t,x)=\alpha_{t,x}(C)$ and finite ancillary controls. Fields at different times are used in their actual chronological order. The apparatus can address arbitrarily many sites at finite precision, with no stipulated uniform bound on their number, density, memory or communication bandwidth. In the distributed version signals between sites can be scheduled inside the light cone. All operations are understood at the resolution of the fixed primitive. The assumption that this primitive admits these drives is stronger than membership of $C$ in a local algebra.
* Initial coherent register states and final ordinary register measurements are available. The registers may be driven in a common interaction picture with programmed phases. We account for neither controller energy nor clock recoil here. These are externally timed operations. The construction alone does not turn a driven experiment into an autonomous field theory.

**Result.** For any finite collection of eligible incoming packets and any positive norm tolerance, these operations prepare the specified packets on vacuum to that accuracy. For a finite collection of physical states on a common energy band of width less than $m$, the same type of pulse on the outgoing side measures bounded momentum scores in an $r$-particle channel to arbitrary accuracy in expectation, assigning zero score on the orthogonal complement. The detector proof uses a strict margin inside a slightly larger open interval $D=(E_-,E_+)$ with $`0<E_-<E_+`$ and $`E_+-E_-<m`$. The band can be chosen separately in different experiments. No proof is given for pooling broad unknown energy windows.

All limits below are for a finite list of theories with the common calibration. For any specified tolerance one sufficiently advanced setting works simultaneously. The controls do not use the unknown off-shell matrix elements. Bounds on those elements would be needed for a numerical stopping time known in advance.

## 2 · A packet drive and an energy estimate

Use a smooth normalized packet $u$ with compact support where $c$ does not vanish. For the estimates keep away from $p=0$. A finite partition into patches allows each support to satisfy $p\cdot d>\kappa>0$ for some unit vector $d$. These exclusions cost arbitrarily little norm on a finite list of square-integrable packets. Put $a=u/c$ and use

```math
 f_t(x)=(2\pi)^{-3}\int a(p)e^{i(p\cdot x-\omega(p)t)}\,d^3p,\qquad
 A(t)=\int f_t(x) C(t,x)\,d^3x .
```

Then $P_1 A(t)\Omega=u$. The instantaneous operator can also excite the rest of the spectrum. Couple a register operator $R$ of norm at most one through

$$
 V_A(t)=R\otimes A(t)+R^\dagger\otimes A(t)^\dagger .
$$

This is self-adjoint and linear in translates of $C$. Finite spatial sums approximate it on any finite time interval. In the simplest version $R=|0\rangle\langle1|$.

### A bound independent of the spreading of the packet

Let $P_E$ denote the spectral projection of $H$ up to energy $E$. The estimate needed is

```math
 \|A(t)P_E\|+\|A(t)^\dagger P_E\|\le K\|a\|_2\sqrt{1+E}.
```

Here and below dimensionful energies in inequalities use fixed reference units. The constant can be chosen uniformly on a fixed compact collection of patches away from zero. The bound is in the spirit of [Buchholz's energy-decreasing operator estimate, stated in Dybalski and Gérard, Lemma 3.4](https://arxiv.org/pdf/1308.5187#page=11). Details matter because $C$ itself has no compact energy transfer.

Choose a smooth partition of unity in transfer energy, with translates centered at $n\rho$, $n\in\mathbb Z$, supported in $|E_{\rm transfer}-n\rho|<3\rho/4$, where $0<\rho<\kappa/4$. Let $C_n$ be the corresponding time convolution of $C$. For every $N$, $`\|C_n\|=O_N((1+|n|)^{-N})`$. Indeed the convolution kernel is a fixed Schwartz function times an exponential with frequency $n\rho$. Integrate by parts using the bounded translation derivatives of $C$. The resulting norms are summable and the sum equals $C$ by the partition of unity, first as an operator-valued distribution. Truncating the time integral at large radius gives almost locality uniformly in $n$. Combining the rapid spatial commutator bound and the rapid norm bound, for instance by their geometric mean, gives

```math
 \int\|[C_n(0,x),C_n^*]\|\,d^3x=O_N((1+|n|)^{-N}).
```

For $A_n$ formed with $C_n$, equal-time translation invariance of the norm, Cauchy–Schwarz on the two translates of $f_t$ and Plancherel give $`\|[A_n,A_n^\dagger]\|\le K_N(1+|n|)^{-N}\|a\|_2^2`$. The spatial transfer is confined to the support of $a$. For $n\le0$, $A_n$ decreases the nonnegative generator $H-d\cdot P/2$ by at least $\kappa/2-3\rho/4$. For $n\ge1$, $A_n^\dagger$ decreases $H$ by at least $\rho/4$.

For clarity, if $B$ decreases a nonnegative generator by $\delta>0$ and $Q_s$ is its spectral projection up to $s$, then

```math
 \|B Q_s\|^2\le \|B^\dagger Q_{s-\delta}\|^2
 \le \|B Q_{s-\delta}\|^2+\|[B,B^\dagger]\|.
```

Take $Q_s=0$ for $s<0$. Iterate, then bound $B^\dagger Q_s$ by the same commutator inequality. The tilted generator is at most $3H/2$ by the positive cone condition. Summing the rapidly decreasing bounds proves the estimate, also for $A^\dagger$. Further, either order of any two such factors applied to $P_E$, including adjoints and different times, has norm at most $K'(1+E)$ for bounded $`\|a\|_2`$. Resolve the rightmost factor into its energy slices. Slice $n$ increases the upper energy by at most $(|n|+1)\rho$, absorbed by its rapid decrease. This argument avoids using a uniform operator norm bound on the whole Hilbert space.

## 3 · Why time ordering still selects the particle shell

Choose a real even Schwartz function $w_\delta$ with Fourier transform equal to one close to zero and supported in $(-\delta,\delta)$. Scale a fixed function by $w_\delta(s)=\delta w_1(\delta s)$. Define the auxiliary operators

```math
 B(t)=\int w_\delta(s) A(t+s)\,ds,\qquad
 Q(t)=-\int w_\delta(s)\int_0^s A(t+v)\,dv\,ds .
```

Then $\dot Q=A-B$. These are proof devices. The laboratory implements $V_A$ alone. The transfer of $B$ obeys $`p\in\mathrm{supp}\,a`$ and $|E_{\rm transfer}-\omega(p)|<\delta$. Indeed on a transfer $(e,p)$ the time convolution multiplies the integrand by $\widehat w_\delta(e-\omega(p))$. Equivalently, first smear the primitive with a compact smooth transfer cutoff $\chi(p)\widehat w_\delta(e-\omega(p))$ where $\chi$ equals one on the packet, and then apply the ordinary packet smearing. This is a Haag–Ruelle creator. For sufficiently small $\delta$ on the fixed compact patches,

$$
 B(t)\Omega=u,\qquad B(t)^\dagger\Omega=0,\qquad
 B_i(t)^\dagger B_j(t)\Omega=\langle u_i,u_j\rangle\Omega .
$$

For the last identity choose the common thickening of the compact shell patches so the difference set meets the spectrum only at zero. Distinct equal-mass shell points have spacelike differences and the compact difference set misses the closed nonvacuum spectrum. This also handles $i=j$.

Use a smooth real pulse $`g(t)=\theta\,\tau^{-1}h((t-t_0)/\tau)`$ with $h$ nonnegative of integral one supported in $(0,1)$. Write $U_A,U_B$ for the chronological propagators of $gV_A,gV_B$, where $V_B$ and $V_Q$ use the same register formula as $V_A$. The following also holds for a fixed finite sum of drives. At the endpoints $t_i,t_f$ of the pulse,

```math
 \|(U_A(t_f,t_i)-U_B(t_f,t_i))P_E\|
 \le K_{E,\theta,\delta}/\tau .
```

The estimate is uniform in $t_0$. Tensor identities on registers are implicit. For $B$ the bound of §2 carries over with a factor $`\|w_\delta\|_1`$ independent of $\delta$, and the energy increase in any multiplication is at most some fixed $\Lambda$. The order $n$ Dyson term of $U_B$ on $P_E$ has norm bounded by

$$
 t_n(E)=\frac{(K|\theta|)^n}{n!}\prod_{j=0}^{n-1}\sqrt{1+E+j\Lambda}
$$

and energy at most $E+n\Lambda$. For a finite train replace $K|\theta|$ by the sum over pulses of their integrated bounds. The series remains summable after multiplication by any fixed power of $1+n$, by the ratio test. In particular each tail decreases faster than every inverse power of its starting index for fixed integrated bounds.

Duhamel's difference formula gives an integral of $-ig U_A(t_f,t)\dot V_Q(t)U_B(t,t_i)$. Integrate by parts, with boundary term zero. The three terms are bounded by the integrals of $|g'|$ or $g^2$ times the respective norms of

$$
 V_Q U_B P_E,\qquad V_A V_Q U_B P_E,\qquad V_Q V_B U_B P_E.
$$

These norms are uniformly bounded by §2 and the Dyson series just estimated. The extra constant for the primitive $Q$ uses $\int |s w_\delta(s)|ds$, finite at each chosen $\delta$. Both scalar integrals are $O(1/\tau)$. This is a bound on the true time-ordered unitary, including transitions through unwanted energies. Simply integrating the first-order term would not prove it.

For a fixed finite train of such pulses, compare the true and filtered trains by telescoping, with earlier factors filtered and later factors true. Each earlier product has the same energy-tail estimate. Equivalently perform the integration by parts on each pulse interval with the preceding filtered propagator included. The same conclusions hold for adjoints, reversing the order and the orientation of integration.

## 4 · Single-excitation exchange

Take center times going to $-\infty$ for preparation or $+\infty$ for counting and let $\tau\to\infty$ with $\tau=o(|t_0|)$. By nonstationary phase the spatial smearing outside a slightly enlarged velocity cell of $a$, transported by $x=t p/\omega(p)$, has rapidly decreasing $L^1$ norm in $|t|$. Truncating the actual drive there changes the pulse unitary in operator norm by a rapidly decreasing amount since $C$ is bounded. On a finite interval, norm continuity and finite sums approximate the remaining chronological interaction. Thus unbounded spatial tails are unnecessary.

Use one normalized mode per cell, with finitely many separated velocity closures. On any product with no particle in the chosen cell, $B(t)$ tends in action to insertion of the mode, and $B(t)^\dagger$ tends to zero. On a product with one such mode, $B(t)^\dagger$ tends to removal. These are statements about actions on the incoming or outgoing scattering vectors at the corresponding time end. To check them replace the vectors by their simultaneous Haag–Ruelle products at $t$. The error tends to zero in a common compact energy band, where §2 bounds the next operation. Commute the chosen operator through the other cells with rapid errors from locality, then use the vacuum identities of §3. Finally take the scattering limits again.

Write $|a,b\rangle$ for register bit and field occupation. With $R=|0\rangle\langle1|$, the filtered pulse restricted to $|0,0\rangle,|1,0\rangle,|0,1\rangle$ therefore approaches

```math
 |0,0\rangle\mapsto |0,0\rangle,\qquad
 \begin{pmatrix}|1,0\rangle\\ |0,1\rangle\end{pmatrix}
 \mapsto
 \begin{pmatrix}\cos\theta&-i\sin\theta\\-i\sin\theta&\cos\theta\end{pmatrix}
 \begin{pmatrix}|1,0\rangle\\ |0,1\rangle\end{pmatrix}.
```

For example, Duhamel comparison with the finite logical rotation costs at most the integrated absolute pulse strength times the supremum of the generator errors on its fixed finite code. Those errors tend to zero uniformly on the pulse interval. Different modes act on separate logical factors. At $\theta=\pi/2$ an initial register superposition is transferred to the incoming field, with known phase $(-i)^n$ on a branch with $n$ particles. Compensate it at the source. The reverse assignment transfers outgoing occupations into blank registers. There is no conditioning on a successful pulse.

This proves a deterministic transfer on the code. A single qubit interacting across its whole expanding packet is still a serious physical assumption. Pauli components at spacelike points need not commute. The distributed version below addresses this problem.

## 5 · Why a count cannot hide an extra excitation

A detector must have a bound on false positives for states beyond the chosen scattering code. This is where the width of $D$ matters. Fix a narrower band strictly inside $D$. Approximate the desired $r$-particle packets by products of modes in distinct, disjoint velocity cells of diameter $O(s)$, with small positive gaps, where $s$ is a mesh size. Each cell has representative energy $e_j$. Choose the auxiliary filter width at most $s$ in fixed units. On a fixed bounded momentum region the creator's transfer energy is within $\Delta\le C_0s$ of $e_j$, and the adjoint has opposite transfer.

The choices in this argument have uniform bounds. First truncate to compact momentum patches away from zeros of the form factor and zero momentum. Then $`\|u_j/c\|_2`$ is uniformly bounded for all normalized modes. The evolving derivative constants in the spatial tail estimates can depend on the mesh. The bound of §2 and the integrated bound for the filtered Dyson series of §3 need no growing derivatives of $u_j$. They are uniform as $s$ decreases. At each mesh the time and duration are chosen last.

Accept only tuples $S$ of $r$ distinct cells whose summed representative energies are inside $D$, with all their product occupations supported in $D$. For the direct qubit detector the late pulse regions can be taken pairwise spacelike. To bound the probability that all bits in $S$ respond, it suffices to analyze their joint interaction alone since the others commute and their unobserved outcomes sum to identity. Define the corresponding field operator

$$
 K_S=\langle 1,\ldots,1|U_{\rm filtered}|0,\ldots,0\rangle
$$

on those registers. In any nonzero term of its Dyson expansion each register has one more raising than lowering. The associated field product removes energy $\sum_{j\in S}e_j$ up to an error at most $n\Delta$ in order $n$. Put $g_0=m-(E_+-E_-)>0$. Through orders $`n\le n_*=\lfloor g_0/(2\Delta)\rfloor`$ the remaining energy on the incident band is less than $m$. The product is therefore either zero or vacuum valued. In particular

```math
 \|(I-|\Omega\rangle\langle\Omega|)K_S P_D\|
 \le \sum_{n> n_*}t_n(E_+).
```

Here $P_D$ is the band projection. In calculating $t_n$ only $r$ pulses contribute. There are $O(s^{-3r})$ possible tuples on the fixed compact region, and the square of this tail times their number tends to zero.

The vacuum part is just the functional of $K_S^\dagger\Omega$. By the inverse of the transfer proved in §4, this vector approaches the outgoing occupation on $S$ up to a phase. The other channels and the orthogonal complement of the finite outgoing code therefore have vanishing acceptance probability. More precisely restrict the input to $D$ orthogonal to the finite code. Sum over tuples the squares of the displayed tail bounds plus the squares of the vacuum-overlap errors, with a factor two for the squared sum. At each fixed mesh choose times and pulse durations large enough to make the finite sum of the latter errors arbitrarily small. The true cut-down pulses give the same conclusion by the operator bounds on $P_D$ in §3 and §4, also chosen accurately enough for the finite sum. No statement about asymptotic completeness is involved.

Keep the prescribed score when exactly an accepted tuple responds, zero otherwise. If a signed score is desired, zero may be represented by a fair bit. On the finite code the limiting exchange gives the correct count and preserves all superpositions in the required sense. On its band complement the probability of any acceptance tends uniformly to zero. Cross terms are bounded by Cauchy–Schwarz for the positive event effects. Together these yield the required expectation accuracy once the mesh resolves the desired momentum score.

For clarity on this last approximation, project the finite input list onto the outgoing $r$-particle space, a projection commuting with energy by translation intertwining. In free momentum coordinates approximate these components by normalized-cell step functions and their linear combinations, using bosonic normalization. Smooth the single-cell modes slightly inside their supports. Product configurations with coincident velocities form a null set. Small neighborhoods, cell gaps and excluded boundaries lose arbitrarily little norm. For R207's fixed sign settings discard narrow neighborhoods of the null sign boundaries. More generally approximate bounded measurable scores in the sum of the finitely many momentum probability measures by bounded continuous functions, then use fine cells. These approximations require only ordinary finite-measure density. The residual in the selected scattering channel is small in norm and can be charged by boundedness of the score. The rest was estimated above. The same step-function density on the incoming side supplies the packets in §4.

## 6 · Replacing an extended qubit by commuting controls

Here is a distributed implementation with no single noncommuting register acting at spacelike separated points of a pulse. A pulse uses a cyclic register of dimension $d\ge3$ with basis $0,\ldots,d-1$. Define two unitary shifts, with arithmetic modulo $d$,

```math
 R_+|b\rangle=|b-1\rangle,\qquad
 R_-|b\rangle=\begin{cases}|b-1\rangle&b=1,\\ -|b-1\rangle&b\ne1.\end{cases}
```

Their average is exactly $|0\rangle\langle1|$ including zero on all unused levels. Each individual shift is normal. In an eigenbasis of either one, the interaction for a pulse is a controlled real field drive. If the eigenvalue is $z$, the coefficient of $C(t,x)$ is $2\mathrm{Re}(z f_t(x))g(t)$.

For a finite spatial quadrature, encode each eigenlabel $b$ coherently by $|b\rangle\mapsto|b\rangle^{\otimes M}$ on the $M$ sites of the pulse. This is an isometry on basis vectors extended linearly. Each site uses only its own copy of the commuting label observable. The full driven propagator on that encoded space is exactly the controlled chronological field drive, even for an initial superposition of eigenlabels. Reverse the encoding after the pulse and return the ancillary copies to a blank state. Preparation of that encoding and its reversal require communication, placed before and after the pulse inside the relevant causal cones. A classical mixture of labels would fail. An instantaneous change of this basis across an extended packet would also fail. The timing is specified in §8.

### The multiple-occupation issue

An individual cyclic shift can create unwanted bosons. We must justify its limiting motion even on modes occupied several times. Denote by $a_j^\dagger,a_j$ the **free** normalized creators and annihilators on the selected modes. For a fixed finite mode list the filtered dynamics at the appropriate time end has as its scattering-space limit the oscillator dynamics generated per mode by

$$
 L_R=R\otimes a_j^\dagger+R^\dagger\otimes a_j .
$$

Here is a proof on the needed vectors.

Write $`B_i^\#`$ for a filtered creator or its adjoint. At equal times any triple commutator $`[[B_i^\#(t),B_j^\#(t)],B_k^\#(t)]`$ tends to zero in operator norm. In the integral the unsmeared almost-local operators have a triple commutator decreasing faster than any inverse power of the spatial diameter. Truncate each operator at one eighth of that diameter. The three resulting regions cannot form a connected overlap graph, so the nested commutator vanishes. The truncation errors give the bound. Integrate two smearing functions using their fixed $L^2$ norms and Cauchy–Schwarz at fixed relative positions. The third uses $`\|f_t\|_\infty=O(|t|^{-3/2})`$ by stationary phase on a compact massive patch. The remaining relative-position integrals are finite.

Consequently vacuum moments of fixed strings of these operators at the same time tend to the oscillator moments. Commute an annihilator through the creators. Move its pair commutators all the way to the right, where they give exactly the vacuum contraction of §3. Each error has a triple commutator. Compact transfer bounds the energies after any fixed number of factors and §2 bounds all other factors on those bands. Thus the errors vanish. Any annihilator reaching vacuum gives zero. Iteration gives the ordinary sum over pairings.

In particular the norm of a product of creators on vacuum tends to the free occupation norm. Its limiting inner products with the dense Haag–Ruelle products of disjoint velocity packets equal the free inner products by the same calculation. For those test packets use the same filtered family of primitive operators in patches where $c$ is nonzero. This suffices by density. Approximating the desired free product by such packets now proves strong convergence of the original product to its scattering vector, including repeated modes. The norm identity prevents loss into a complementary sector. One more creation or annihilation has the stated limit on fixed finite occupation vectors by the same commutations and compact-energy bounds.

This gives the pulse limit by a Dyson expansion on those vectors. At each fixed order replace the factors from the right one at a time by their ideal actions. The errors stay on bounded energy bands and tend to zero uniformly on intervals going to the same time end. The left factors at fixed order are uniformly bounded on those bands. Section 3 controls the tails. The ideal exponentials also have convergent power series on finite occupations by the $\sqrt{n+1}$ growth of a single-mode creation operator. For normal $R$ their unitary interpretation is equivalently a finite direct sum of ordinary oscillator displacements. Products of finitely many such pulses converge by unitarity and density, even if intermediate ideal states have infinitely many nonzero occupation amplitudes. The argument also applies in reverse order.

## 7 · Synthesizing the exchange and bounding dark counts

For a single oscillator put $L=(L_{R_+}+L_{R_-})/2$. On a register restricted to its lowest two levels this is the exchange generator of §4. With $P$ a positive integer and $\alpha=\pi/(2P)$ use $P$ repetitions of

```math
 Y_\alpha=e^{-i\alpha L_{R_+}/4}\,e^{-i\alpha L_{R_-}/2}\,
 e^{-i\alpha L_{R_+}/4}.
```

On $|0,0\rangle,|1,0\rangle,|0,1\rangle$ the total norm error against the desired swap is at most $C/P^2$, uniformly in the register size. Indeed the Taylor expansions through second order agree with $\exp(-i\alpha L)$. For each product of $n$ generators the norm on a vector initially containing at most one boson is bounded by $2^n\sqrt{(n+1)!}$ times the vector norm. Thus the absolute tail of total order at least three is bounded by $\sum_{n\ge3}(2|\alpha|)^n\sqrt{(n+1)!}/n!$. This is $O(\alpha^3)$ with a universal constant. Telescope the $P$ steps using the ideal evolution on the right, which stays in the indicated subspace, and unitaries on the left. The squared error probability on any one basis input is $O(P^{-4})$.

For preparation take a fixed finite incoming mesh first. Choose $P$ large enough to make the sum of the per-mode norm errors small. In the ideal oscillator limit different modes evolve independently, including on superpositions by linearity. The scattering-space limit, then the true-drive approximation, gives preparation with that accuracy. The early timing can be arbitrarily spread out for a fixed finite mesh. For counting there may be very many empty modes, requiring the more careful design below.

Each ideal cyclic shift pulse preserves oscillator occupation plus register label **modulo $d$**. A detector register starts at zero. If it ends at one on vacuum input, there must be at least $d-1$ oscillator quanta. A uniform bound on the norm of this event is the ideal Dyson tail starting at $d-1$, for total absolute pulse area $\pi/2$. It decreases faster than any power of $d$. The limit dynamics on each mode also preserves the mutually orthogonal residue sectors of the different inputs. A measurement diagonal in register labels respects those sectors. Thus ideal count probabilities on superpositions of distinct incoming occupancy patterns, each containing zero or one particle per mode, are the corresponding mixtures for this final measurement. This statement concerns the detector after the collision. It does not erase the incident coherences that determined the outgoing wave function.

## 8 · Causal scheduling and the order of limits

The following detail prevents a circular tradeoff. Making the packets smaller increases the number of required empty registers. Allowing many pulse repetitions also increases how much time is needed to communicate across a packet. We specify the scales together.

### 8.1 · Geometry

Work on a fixed compact velocity set $`|v|\le v_*<1`$ enlarged slightly if necessary and away from the excluded patches. First partition velocity space into coarse cubes of side $s$ with a small fixed gap fraction $\zeta>0$ between active cubes. Subdivide each active cube into at most $K^3$ fine cells of side at most $s/K$, also with small gaps. Use one packet and one cyclic register per fine cell. Use only detector tuples with their $r$ cells in **distinct coarse cubes**. This is dense as $s\to0$ because configurations with two velocities in the same cube approach the coincidence set. The gap fractions can be chosen sufficiently small at the outset for the finite list of states. For example on a compact velocity box cover all but arbitrary small volume by these regular grids. Approximation in probability follows by absolute continuity. The smooth modes can be supported slightly inside each fine cell.

Run the $3P$ pulses for all fine cells in parallel in successive layers. Write $T$ for the initial late time and take each pulse of duration $\sqrt T$ in fixed time units. Take neighboring layer centers separated by $A sT/K$, with a fixed geometric constant $A$ chosen large compared to $`1/(1-v_*)`$. For a fine cell centered at $v$, stations lie within a radius $C sT/K+o(T)$ of the line $x=vt$ during the experiment. The constants cover the small enlargements needed when cutting spatial tails. A signal can travel between that moving center and any one station in time at most the radial offset divided by $`1-v_*`$. Thus a gather, basis change and redistribution fit between successive pulses. For a fixed grid, large $T$ makes each pulse duration negligible in this comparison. The initial and final label distribution or collection fit in extra intervals of the same order. This is a scheduling argument with freely available local control capacity and blank registers. It imposes no bound on the complexity of those local gates.

Choose $K=\lceil B P/\zeta\rceil$ for a sufficiently large fixed $B$ depending on $A$ and the enlargements. The entire sequence then fits in a time of at most $\zeta sT/10$ plus negligible end corrections. At the same time two coarse cubes are separated by at least $\zeta sT$ in physical space before the small enlargements. Over the whole sequence displacement by motion costs at most the elapsed time. With sufficient margin the distinct coarse laboratory regions are mutually spacelike, including between layers. The transfer of label copies may follow paths joining the sites to the moving center within the same enlarged regions. Fine cells inside one coarse laboratory **need not** be spacelike across layers. The proof treats all its interactions together. At a single layer their pulse supports can be kept disjoint by the small gaps and large $T$.

The same scheduling works on the incoming side with negative times. For a given preparation accuracy there is no requirement of separate coarse laboratories there. One may also use a finite sequence of times with geometrically decreasing absolute values, allowing signals to traverse the whole preceding packet diameter before the next layer. The times can all be sent to the distant past after fixing the list of controls. Initial registers may be entangled before moving outward to their separate sites.

### 8.2 · Decision rule and code error

A coarse laboratory announces a hit at a given fine cell if its register reads one and **all other registers in that laboratory read zero**. Otherwise the laboratory reports no hit. The final classical rule scores exactly the accepted $r$-tuples of such hits, using zero otherwise. In particular no events are discarded.

On a code occupation with one particle in each of $r$ distinct coarse laboratories the chance of an incorrect register anywhere in those laboratories is bounded by $C' rK^3/P^4$ in the ideal oscillator dynamics, by §7 and a union bound. With the fixed gap fraction this bound tends to zero as $P$ increases because $K=O(P)$. A hit in any vacant laboratory requires a register to read one on vacuum. The squared tail bound of §7 times the total number of fine cells controls this error. Choose $d$ large after fixing the grid. These bounds hold also on code superpositions by the orthogonal residue argument. The finite number of modes at this stage allows the physical approximations to hold on the entire finite code to any prescribed operator error.

### 8.3 · Rejecting the rest without assuming elastic scattering

Consider a specified tuple of hits and keep all the drives and registers of its $r$ coarse laboratories, ignoring the other laboratories by commutativity. In the filtered train, fixing each final register as required for that tuple defines a field matrix element $K_S$ as in §5. The total integrated bound in the Dyson series now includes at most $rK^3$ registers. The sum of absolute pulse areas per register is $\pi/2$. For fixed $P,K$ the resulting bound is independent of $s,d,T$. The cell form factors stay uniformly controlled as in §5.

Up to order $`n_*`$ of §5 choose $`d>n_*+1`$. Each register must have net raising **exactly** equal to its final label, zero or one, since a different integer with that residue would require at least $d-1$ factors. Consequently the net energy removal for an accepted tuple differs from the sum of the $r$ selected representative energies by at most $n\Delta$. This includes all intermediate interactions in the same coarse laboratory. The small-order terms are again vacuum valued on $D$, and the remaining tail still decreases faster than every power of $`1/n_*`$. Only $O_{P,K}(s^{-3r})$ tuples can be accepted. Taking $s$ small controls their sum.

For the vacuum part consider the inverse filtered train on the final register string and field vacuum, projected onto blank initial registers. This gives $K_S^\dagger\Omega$. In the large-time ideal oscillator limit its only component in energy band $D$ is proportional to the designated outgoing occupation. Indeed the oscillator number in each mode must equal the designated label modulo $d$. Extra multiples of $d$ cost at least $dm$, so also require $dm>E_+$. Modes outside those laboratories remain empty. Thus for any vector in $D$ perpendicular to the finite code the limiting vacuum contribution vanishes. No estimate on scattering to unobserved channels was used. At fixed finite grid, register size and train length the strong convergence on the inverse vacuum inputs suffices for the finite sum. The true drives have the band estimate of §3. This proves the complement bound and hence the claim of §1 in the distributed version.

### 8.4 · Limits and outstanding costs

In order, select the energy band and compact momentum restrictions, small gap fractions, then $P$ and $K$, then coarse size $s$ and the filter width, then $d$, then sufficiently large time and duration, and finally finite spacetime quadrature precision. The incoming mesh can be chosen separately. In particular no error estimate has to hold uniformly as the number of laboratories grows before the time limit.

What is common to the two theories is the calibrated primitive, the programmed coefficients, the register circuit and the readout. All dependence on the unknown interaction beyond calibration occurs in convergence estimates and in the observed probabilities. A source occupying a continuum of momenta, perfect angular masks and the limiting scattering isometries themselves are not required as hardware. Every finite setting uses a finite approximation, subject to the stated controls.

The operations still call for a time reference, work to prepare registers and active controls, and an increasingly large spacetime array. Arbitrary coherent distribution of register labels with finite propagation speed is an explicit resource. A compact object of fixed energy, a fixed density of control electronics or the autonomous production of the primitive $C$ has not been derived. This argument addresses how time-ordered linear couplings can replace access to assembled nonlinear field operators. It leaves the substrate of the controlling apparatus as a separate physical question.

## 9 · Finite checks

The [calculation](exchange.py) tests an isolated transfer with a detuned extra level, demonstrates failure when the extra level becomes resonant, compares cyclic-register pulses at two oscillator cutoffs, and verifies the distributed encoding against time-ordered direct controls on a finite target. These checks test the algebra and illustrate limiting scales. They do not simulate a continuum field, the uniform energy estimate or the construction of a laboratory.

## 10 · How much calibration is necessary?

Even the size of the one-particle coupling can be left unknown. On the retained compact patches assume a common smooth phase $c_i(p)/|c_i(p)|=e^{i\phi(p)}$ and known bounds $`0<l\le |c_i|\le b`$ for each candidate $i$. Drive with $a=u e^{-i\phi}$, using the inverse of the phase directly wherever an angle chart is inconvenient. In model $i$ the normalized mode and its coupling strength become

```math
 v_i=|c_i|u/\lambda_i,\qquad \lambda_i=\||c_i|u\|_2\in[l,b].
```

The estimates of §§2–3 continue to apply. Divide the filtered creator by $\lambda_i$ in the proof to recover the normalized identities, retaining the factor $\lambda_i$ in the generator. On cells shrinking to points the error $`\|v_i-u\|`$ is bounded by the oscillation of $|c_i|$ on the cell divided by $l$, hence tends uniformly to zero. For a superposition over cells the same maximum bound applies by disjoint supports. On at most $n$ particles the error is at most $n$ times that bound by telescoping the tensor factors. For counting, use the actual modes $v_i$ in the theoretical code and the same designated cells in the readout.

Here is a common sequence for the unknown strength. On the two-state plane of §4 the two quadratures and either sign of the drive supply the skew generators $\lambda X,\lambda Y$ where $X,Y,Z$ are $-i$ times the Pauli matrices. The state $|0,0\rangle$ stays fixed. Sums and commutators can be implemented in the uniform closure on $[l,b]$. For sums use the Lie product formula. For commutators repeat $e^{hA}e^{hB}e^{-hA}e^{-hB}=I+h^2[A,B]+O(h^3)$ at $h=\sqrt{t/N}$ for $N$ repetitions, reversing the order for negative time. All remainders are uniform on that interval since the matrices are bounded there. Finite inner approximations can be made as accurate as required by telescoping. This produces $\lambda^2 Z$ up to scale, and successively all odd powers times $X,Y$ by commutation with $\lambda^2 Z$. Approximate $\pi/(2\sqrt{z})$ uniformly by a real polynomial $p(z)$ on $[l^2,b^2]$. Exponentiating $\lambda p(\lambda^2)X$ approximates the fixed transfer $\exp(\pi X/2)$ including its phase, uniformly in $\lambda$. This yields a finite common pulse list for every positive error tolerance $\epsilon$.

Only occupied modes incur this logical error. Different input occupancy patterns have orthogonal conserved total occupations per mode in the ideal exchanges. Hence a state with at most $n$ excitations incurs at most $n\epsilon$ in norm independently of the number of empty modes. For the distributed implementation first fix the pulse list, then replace each of its rotations by the symmetric repetitions in §7 with the corresponding phase, sign and area. The per-mode synthesis error is still $O(P^{-2})$ with a constant depending on the fixed list and $b$. In the occupied laboratories of §8.2 the wrong-label probability is now bounded by $2r\epsilon^2+O(r K^3/P^4)$, since only $r$ registers start opposite occupied modes. All residue arguments are unchanged. Increase the geometric constant in $K$ for the number of rotations, and the total-area bound in the Dyson estimates for their absolute areas. These are finite constants before the mesh and time limits. The inverse vacuum functional on the incident band is still proportional to the prescribed occupation, which suffices for complement rejection.

Thus a common phase convention and coarse positive coupling bounds suffice in this version. The sequence does not settle a relative phase calibration. For example changing $C$ to $-C$ changes the sign of the transferred one-particle mode, which matters for interferences between even and odd particle numbers. An inaccessible shell with zero coupling on a region of positive measure is also outside this argument.
