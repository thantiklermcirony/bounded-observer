# The cost of a phase reference at one receiver

**Daniel John Murray · The Bounded Observer · R238 · Analytical draft**

[Guide](README.md) · [Finite checks](network.py) · [Transcript](network.txt)

A source sends one preparation in one of two species. A receiver can compare energy deposits without knowing where the wave is in its cycle. To do better it needs a way to compare *different* excitation counts coherently. How much energy does that reference need?

The first result applies to the whole coherent input of the free-field experiment in R237, including a finite torus at a fixed size. A second result constructs a readout from local interactions in a resonant array. A third calculation explains a difficulty in transferring the construction to a field with a correlated vacuum.

## 1 · The readout rule changes the answer

Take an equally likely excitation of species A or B in one normalized mode of angular frequency $\omega$. A collection of degenerate excited modes of a single species counts as one mode by a change of basis. The signal is coherent with mean count $\mu>0$. The other species and all unused modes are in vacuum. The initial apparatus is independent of the input. Put the ground energy of the free apparatus at zero.

* In the **known** experiment the sign is fixed. In the **hidden** experiment the sign of the coherent amplitude is independently and uniformly reversed. Neither input label is supplied.
* Call an effect stationary if it commutes with every joint time translation of signal and apparatus. Include all external phase standards in the apparatus. Its initial state need not be stationary. This describes energy-preserving operations followed by a pointer commuting with its bare energy. Restricting only the energy used while leaving arbitrary measurements free would not imply stationarity.

The equal-prior optimal probabilities with unrestricted measurements are

$$
 P_+=\tfrac12(1+\sqrt{1-e^{-2\mu}}),\qquad
 P_{?}=1-\tfrac12 e^{-2\mu}.
$$

For the first formula the two pure vectors have overlap $e^{-\mu}$ through the common vacuum. For the second, resolving parity gives orthogonal odd vectors and two even vectors of weight $w=(1+e^{-2\mu})/2$ with unnormalized overlap $e^{-\mu}$. Their contribution to the trace distance is $\sqrt{w^2-e^{-2\mu}}=1-w$, equal to the odd contribution. Throughout, trace distance means half the trace norm of the difference.

With a stationary apparatus state and stationary effects, both answers become

$$
 P_{\rm count}=1-\tfrac12 e^{-\mu}.
$$

Indeed tracing out a stationary reference gives a stationary signal effect, which cannot compare different counts. At zero counts the inputs coincide. At every positive count the species are perfectly distinguishable. Testing for any A occupation and answering B on no click is optimal. This is a global measurement statement. It makes no guarantee of local implementation.

The same upper bound holds for an apparatus state supported in any energy interval of width less than $\hbar\omega$, even with internal coherences. In the hidden case width less than $2\hbar\omega$ suffices since only like parities interfere. Different relevant counts occupy disjoint total-energy bands. More generally let $R=\langle H_{\rm app}\rangle/(\hbar\omega)$ and take $k=1$ for known sign or $k=2$ for hidden sign. Project an apparatus purification onto energy below $k\hbar\omega$. The discarded probability is at most $R/k$. The normalized projected vector differs in trace distance by at most $\sqrt{R/k}$, with the bound trivial if the projection vanishes. Half-open bands cannot overlap. Consequently

$$
 P_{\rm stat}\le P_{\rm count}+\sqrt{R/k}.
$$

Here $P_{\rm stat}$ denotes the best stationary score using this apparatus state. At fixed $\mu$ and $R\to0$ even an unspecified low-energy reference cannot retain an order-one advantage over counting. Pure counting reaches 75% at $\mu=\log 2$. With hidden sign and an unlimited phase standard the threshold is $(\log 2)/2$. With the sign known it is $\log(4/3)/2$.

## 2 · A sharp reference-energy exponent

At fixed $\mu$ the least possible shortfall of a stationary receiver from the unrestricted score is of order $(1+R)^{-2}$ at large $R$, allowing arbitrary positive-energy apparatuses of mean energy at most $R\hbar\omega$. This concerns the reference alone, with arbitrary stationary measurements available.

### Necessity from a two-outcome energy test

For known sign use $w=1$, $c=e^{-\mu}$ and $h(s)=\exp(\mu(e^{-s}-1))$. For hidden sign restrict to the normalized even vectors, with $w$ as above, $c=e^{-\mu}/w$ and $h(s)=\cosh(\mu e^{-s})/\cosh\mu$. Grant perfect identification on the odd sector. In either case $c$ is the overlap of the normalized pure pair and $h(s)$ their common transform of the count distribution. Purify the apparatus with a zero-energy spectator. Define

$$
 F=e^{-s(H_{\rm sig}+H_{\rm app})/(\hbar\omega)},\qquad
 q=\langle e^{-sH_{\rm app}/(\hbar\omega)}\rangle,\qquad s>0.
$$

Every allowed effect commutes with $F$. The filters $\sqrt F,\sqrt{1-F}$ can precede the measurement with no change to its marginal. On the pure pair, the branch weights are $p=qh(s)$ and $1-p$. The unnormalized inner products are $cq$ and $c(1-q)$ since only vacuum is common. The best trace distance after revealing the filter result is

$$
 p f(cq/p)+(1-p)f\big(c(1-q)/(1-p)\big),\qquad f(x)=\sqrt{1-x^2}.
$$

Indeed each normalized pure pair has trace distance $f$ of its overlap. The average argument is $c$. Since $f''\le-1$ on the interior, its Jensen deficit is at least half the variance of the arguments, extending by continuity to endpoints. Multiplying by $w/2$ to convert distance to success,

$$
 P_{\rm unrestricted}-P_{\rm stat}
 \ge \frac{w c^2 q^2(1-h(s))^2}{4p(1-p)}
 \ge w c^2 e^{-2sR}(1-h(s))^2 .
$$

The second inequality uses Jensen on the apparatus energy. Set $s=1/(1+R)$. Concavity of $1-h(s)$ gives $1-h(s)\ge s(1-h(1))$ for this range. A finite positive constant therefore multiplies $(1+R)^{-2}$. Even a very small probability of enormously energetic reference components cannot avoid the bound.

### Sufficiency with a finite clock

Use $L$ apparatus energy levels $j\hbar\omega$ for $`0\le j<L`$ and real amplitudes

$$
 u_j=\sqrt{2/(L+1)}\sin(\pi(j+1)/(L+1)).
$$

Their mean count is $(L-1)/2$. Given the ideal binary effect $M$ on the occupied signal modes, average $M\otimes |b\rangle\langle b|$ over joint phase translations, with $|b\rangle=\sum_j|j\rangle$. Extend by identity on unused modes. Averaging the complement gives the complementary effect since the phase average of $|b\rangle\langle b|$ is identity. These positive effects are stationary. Their signal statistics are those of the ideal measurement with a symmetric phase error $\theta$ of density $|\sum u_j e^{ij\theta}|^2/(2\pi)$ on $[-\pi,\pi]$.

The sine recurrence at both vanishing endpoints gives $\mathbb E\cos\theta=\sum_j u_j u_{j+1}=\cos(\pi/(L+1))$, taking $u_L=0$. Thus $\mathbb E\theta^2\le(\pi^2/2)\mathbb E(1-\cos\theta)\le\pi^4/(4(L+1)^2)$. On a coherent input the absolute second derivative of an event probability under phase rotation is bounded by $2\sqrt{\mathbb E n^4}+2\mathbb E n^2$ by differentiating the ket and bra twice and using the unit norm bound on the effect. Here $n$ is the Poisson count. The same bound holds after mixing signs. The linear term vanishes by symmetry. Taylor's inequality gives the matching upper order by taking $L=\lfloor 2R\rfloor+1$.

This is an existence argument for a reference and a joint effect. The cost of building that effect locally is additional. For context on symmetry restrictions see [Bartlett, Rudolph and Spekkens](https://arxiv.org/abs/quant-ph/0610030). The sine-shaped phase resource has a precedent in [Berry and Wiseman](https://arxiv.org/abs/quant-ph/0009117). The bounds above concern this species decision and do not assert priority.

### A direct check of the finite reference

Write $a_j=|u_j|^2$ and $t_n=e^{-\mu}\mu^n/n!$. At total count $\ell$ form $b_\ell=\sum_n t_n a_{\ell-n}$, with $a_j=0$ outside the ladder. The optimal stationary trace distance for known sign is

$$
 \sum_{\ell\ge0}\sqrt{b_\ell^2-(t_0 a_\ell)^2}.
$$

Within each total-count eigenspace the two vectors have squared norm $b_\ell$ and overlap $t_0 a_\ell$. The positive spectral projection in each space is stationary. For hidden sign restrict the sum defining $b_\ell$ to even $n$, then add the odd probability $1-w$ to the resulting distance. The parity decomposition is orthogonal and stationary. Only the first $L$ total counts can contribute to the shortfall from perfect discrimination. [The numerical calculation](network.py) uses this finite expression without truncating Poisson tails.

## 3 · What a local bounded interaction can do

Here is a smaller operation class where the counting strategy can be realized. Take a square array of $M=m^2$ stations with fixed pitch. Each is a resonator bank with a vacuum and two species of modes at positive frequencies, including $\omega_N=\sqrt{N^2+m_0^2}$ for fixed mass parameter $m_0>0$. The sites are independent during capture. These are local internal oscillators. The model does not identify the bank vacuum with the spatial restriction of the Klein–Gordon vacuum.

Put a coherent state at frequency $\omega_N$ in the selected species at each site with mean occupation $`\lambda=E_*/(\hbar\omega_N)`$ for constant mean energy $`E_*>0`$. Relative phases are arbitrary. Let $P_i$ be the local projection onto nonvacuum of species A, summed over its whole bank in the sense $`P_i=I-|{\rm vac}_A\rangle\langle{\rm vac}_A|`$ tensored with identity on B. Couple a zero-energy degenerate flag initially zero through

$$
 H_i^{\rm gate}=\frac{\pi\hbar}{2t_0}P_i\otimes(1-X_i),
$$

where $X_i$ flips the flag. The pulse is positive, has norm at most $\pi\hbar/t_0$ and commutes with the free resonator Hamiltonian. After $t_0$ the flag has flipped exactly on the occupied sector. The free oscillation never needs to be tracked. A local hard-core version uses a vacuum plus one-excitation states per site. In that version $P_i$ is simply the A occupation. It is a linear dispersive coupling to an internal number, with bounded norm independent of frequency.

An inward reversible OR circuit sends the answer to the corner. In each row compute successive prefix disjunctions in parallel across rows, then repeat along the end column. One fresh degenerate target stores $a\lor b=a\oplus b\oplus ab$ from its two controls using two controlled flips and a doubly controlled flip. Each such involution $U$ can be applied by $\pi\hbar(I-U)/(2t_0)$ and has support within one station or one neighbouring pair. At most $1+6(m-1)$ layers and $M-1$ fresh OR targets suffice. Choose $t_0$ large enough to charge at least one pitch travel time per crossing. All gate terms commute with the free energies. Only the final flag is needed for the answer. Waste registers remain and would need resetting for a second run.

With arbitrary fixed sign, or the unknown common sign, the probability is exactly

$$
 P_{\rm array}=1-\tfrac12 e^{-M\lambda}.
$$

In the hard-core model use local amplitudes $\sqrt{1-\lambda}$ and $e^{i\theta_i}\sqrt\lambda$ for sufficiently large $N$. The vacuum probability becomes $(1-\lambda)^M$. At $M\lambda=O(1)$ the total variation in the vacuum probability is $O(M\lambda^2)$. The actual product vectors also converge to the coherent ones in trace distance. The one-site inner product in the natural Fock embedding is $e^{-\lambda/2}(\sqrt{1-\lambda}+\lambda)=1-O(\lambda^2)$. No oscillator cutoff is needed in the coherent model. There the cost is granting a saturating vacuum discriminator as the local coupling law.

For any fixed accuracy between guessing and certainty, order $N$ stations and order $\sqrt N$ time suffice. Conversely a bounded-range circuit of depth $d$ has at most $O((1+d)^2)$ reachable input sites. For either pure sign the signal overlap on those sites is $\exp(-O((1+d)^2)\lambda)$ in the coherent case and $(1-\lambda)^{O((1+d)^2)}$ in the hard-core case. It tends to one for $d=o(\sqrt N)$, which forces guessing even for unrestricted local processing and input-independent extra registers. The hidden mixture obeys the same conclusion by convexity. Thus the order is sharp for this array with the chosen propagation rule.

The physical budget includes $O(M)$ prepared flag and work registers, $O(M)$ gates, worst-case simultaneous control norm $O(M\hbar/t_0)$ and a signal energy $`ME_*`$. Allowing the same operating range at increasing $\omega_N$ is a hypothesis about hardware. The construction supplies a circuit schedule and a prepared input. It does not produce a cost-free autonomous clock or a microscopic broadband detector.

## 4 · A bounded probe for a correlated waveguide vacuum

A local vacuum switch can click even in the global vacuum of coupled oscillators. There is a way around this in a particular waveguide model. It uses copies of the *vacuum*, a common rotation of internal species and a distributed control register. The coupling that is easiest to analyse has unbounded norm. A bounded replacement suffices with a sensing time smaller in order than the delivery time.

### Field and preparation

Take the same transverse square torus of $M=m^2$ stations. At each station use a periodic axial ring of length $2\pi$, with a finite cutoff $L_z\ge N$ on its real Fourier series. Include both real field components, the two possible species, and $K-1$ additional copies of species A in their free ground state. Here $K\ge2$ is fixed as $N$ grows. The field Hamiltonian is a sum over all copies, components and real axial harmonics of

$$
 H_\ell=\tfrac12[p^T p+q^T(h_\ell^2 I+D)q],
 \qquad h_\ell=\sqrt{m_0^2+\ell^2}.
$$

Here $q,p$ are canonical columns over transverse stations and $D$ is the unit-pitch periodic positive graph Laplacian with spectrum in $[0,8]$. Subtract the common free vacuum constant. This is a transverse discretization with independent axial harmonics, not a transverse continuum limit. Excite the uniform transverse mode in the two axial components forming $(\cos Nz,\sin Nz)$ as in R237. With initial momentum amplitude $A$, the coherent occupation is $\mu=M\pi A^2/(\hbar h_N)$ and the deposited energy is $M\pi A^2$. We take $M$ proportional to $N$ and grant the prepared signal, ground states of all copies and degenerate controls. The free interaction across the grid stays on.

### The exact collective operation

For branch $a=1,\ldots,K-1$ let

$$
 G_{ia}=\frac1{\hbar}\sum_{\ell,\ {\rm components}}
 (q_{0,i}p_{a,i}-q_{a,i}p_{0,i}),
$$

where the indices $0,a$ denote A and its $`a`$th copy. Sum over every real harmonic with its multiplicity. This is the integral along the ring of an internal rotation density with **no frequency selector**. Put $G_{i0}=0$. The uniform sum $G_a=\sum_i G_{ia}$ commutes with the full free Hamiltonian by species symmetry, leaves the correlated vacuum invariant and rotates the entire signal between copies. One station controls a whole fixed-size ring as an internal port. This is a finite-range station model. A point detector coupling to the relativistic continuum would require another construction.

Prepare a uniform superposition of the $K$ control words $|a\rangle^{\otimes M}$. One corner qudit in a uniform superposition and nearest-neighbour controlled modular additions along one column and then all rows in parallel take $2(m-1)$ layers. At every station condition the local rotation on its own control. In each code branch the total angle $\pi/2$ routes A to the corresponding copy, or leaves it in place for branch zero. Evolution under the free Hamiltonian is common. Undo the modular additions and project the corner onto its starting superposition.

If B was excited, that projection succeeds with probability one. If A was excited, any two different output branches have inner product $e^{-\mu}$, since the coherent excitation is in orthogonal copies. This remains true for each sign. The probability of the starting superposition is $1/K+(1-1/K)e^{-\mu}$. Answer B on this outcome and A otherwise. The success is

$$
 P_K=1-\tfrac12\left[K^{-1}+(1-K^{-1})e^{-\mu}\right].
$$

Thus a fixed $K$ and a sufficiently large fixed choice of $M/N$ suffice for any target strictly below one. The ideal protocol has stationary statistics. At large $K$ it approaches the counting optimum without selecting a particular Fourier mode. Exact equality at fixed $K$ is not claimed.

### A bounded interaction that approximates it

The following truncation applies to the *generator*, without projecting the actual field onto low occupation. Let $b=M^{2/5}$ and clip each eigenvalue of $G_{ia}$ to $[-b,b]$, obtaining $\widetilde G_{ia}$. In branch $a$ use the local coupling $\hbar J\widetilde G_{ia}/b$ for time $\pi b/(2J)$, at all stations at once. This is a controlled direct sum at each site. Its norm is at most $\hbar J$ with fixed $J>0$. The generator threshold grows but the maximum physical interaction strength stays fixed. The pulse is calibrated in fractional rotation angle and needs no timing lock to $h_N$. In contrast to the exact sum, the clipped interaction need not commute with free energy.

**Uniform moment bound.** In the ideal evolving state, use the local bare oscillator of frequency $h_\ell$ at a station for each harmonic. For the undisplaced vacuum its mean occupation is

```math
 \bar n_\ell=\tfrac14\,{\rm avg}_{\lambda\in{\rm spec}(D)}
 \left(r+r^{-1}-2\right),\qquad
 r=\sqrt{1+\lambda/h_\ell^2},
 \qquad
 \bar n_\ell\le 4/h_\ell^4 .
```

The formula follows from the two local variances of the coupled ground state by translation invariance. The bound uses $r+r^{-1}-2=(r-1)^2/r$ and $r-1\le\lambda/(2h_\ell^2)$. The ideal uniform rotation preserves the ground state throughout. A bounded number of harmonics acquire displacements, each of local squared amplitude at most $\mu/M$ because the excited transverse mode is uniform.

For clarity, every fixed positive integer moment of an undisplaced local occupation is bounded by a constant times $\bar n_\ell$. To see this, normal order that power as a finite sum of $(a^\dagger)^j a^j$ with $j\ge1$. The centred Gaussian expectation is a sum over pairings, obtained by differentiating its Gaussian generating function. A pairing with $s$ annihilator pairs has equally many creator pairs. Its modulus is at most $\bar n_\ell^{j-2s}[\bar n_\ell(1+\bar n_\ell)]^s$ by Cauchy–Schwarz. This is bounded by a constant times $\bar n_\ell$ since $\bar n_\ell$ is uniformly bounded for positive $m_0$. The finitely many displaced oscillators have bounded moments by binomial expansion. Distinct axial harmonics, copies and real components are independent for each coherent branch. Expanding the eighth power of the total bare station count and grouping equal indices gives a uniform bound, since $\sum_\ell h_\ell^{-4}$ converges. No independence across stations is used.

The magnitude of $G_{ia}$ is bounded by that station count as a commuting operator inequality. In circular combinations of each two-copy pair the generator is a difference of occupation numbers. Consequently $\langle |G_{ia}|^8\rangle\le C$ with $C$ independent of $M,N,L_z$ throughout ideal evolution. This bound would fail for arbitrary input states with only a first-moment cap.

**Error and energy.** On that ideal vector $\psi$,

```math
 \|(G_{ia}-\widetilde G_{ia})\psi\|
 \le \sqrt C/b^3 .
```

The squared spectral difference is at most $|G_{ia}|^8/b^6$. Integrating the difference of the two Schrödinger equations and summing over stations bounds the vector error by $(\pi/2)M\sqrt C/b^3=O(M^{-1/5})$. Orthogonal control words give the same bound for the superposition. This is a success-probability error bound after decoding as well. The argument is at finite cutoff with smooth Gaussian inputs in the generator domains. Its constants do not depend on the axial cutoff. No infinite-cutoff Hamiltonian convergence theorem is required.

During the constant pulse the free Hamiltonian plus the bounded interaction is conserved. Its lower bound relative to free vacuum is at least $-M\hbar J$. The free field energy can rise by at most $2M\hbar J$. The initial and final control circuits use $O(M)$ degenerate-register gates with bounded strength, and $O(\sqrt M)$ time including delivery. The sensing time $O(M^{2/5})$ is smaller in order. The full operation therefore achieves fixed accuracy in $O(\sqrt N)$ time in this waveguide model.

### Faster sensing and the charge decision

The sensing time can even grow logarithmically. Here is a tail check for the hard clip. Write $\beta=1+\sup_\ell\bar n_\ell$ over the family. In a centred local oscillator every pairing in the normally ordered moment of order $j\ge1$ is bounded by $\bar n_\ell\beta^{j-1}$, as above. There are $(2j-1)!!\le2^j j!$ pairings. The positive series

$$
 \langle(1+u)^{a^\dagger a}\rangle
 =\sum_{j\ge0} \frac{u^j}{j!}\langle(a^\dagger)^j a^j\rangle
$$

therefore gives a bound $1+O(\bar n_\ell)$ for any fixed sufficiently small $u>0$. For the finitely many displaced components with local displacement of modulus at most $d_0$, the coefficient of $u^j$ is at most

$$
 \sum_{r=0}^j {2j\choose 2r}2^r\frac{r!}{j!}\beta^r d_0^{2j-2r}
 \le (d_0+\sqrt{2\beta})^{2j},
$$

by choosing the paired positions. Multiplication over independent real oscillators at the station yields a uniform exponential moment for the local count. Hence $\langle e^{\alpha|G_{ia}|}\rangle$ is uniformly bounded for some $\alpha>0$. Using $`x^2{\bf 1}_{x>b}\le C_\alpha e^{\alpha x-\alpha b/2}`$ at $x\ge0$ gives total vector error $O(M e^{-\alpha b/4})$. Taking $b=(8/\alpha)\log M$ suffices for error tending to zero. This sharpening uses a uniform exponential moment of the coherent family. The power-law calculation only uses the eighth moment.

The same control addresses the [internal rotation question](Crossing.md) in a separate, fixed-background setting. Use the two real components of a single species as the rotation pair and the two control branches for angles zero and $\pi/2$. Prepare a single quantum of the uniform transverse mode with circular polarization of charge $+1$ or $-1$. Its branch phases are $1$ and $e^{\mp i\pi/2}$. The two ideal decoded control states are orthogonal. The power-law clipping estimate still works. Only the occupied harmonic changes its moment estimate. Insert a normalized one-particle annihilator and creator on either side of the degree-sixteen station polynomial in the vacuum expectation. Gaussian pairings have bounded factors because the excited frequency equals the bare uniform-mode frequency and every local bare oscillator has uniformly bounded second moments. The other harmonics remain independent. Thus the error vanishes with $M$ proportional to $N$, at deposited energy $\hbar h_N$. This uses a prepared charge eigenstate and does not require an external phase reference between vacuum and one particle. It does require the distributed control, identical local axes and a calibrated interaction angle.

### What was paid for

This construction assumes a controllable nonlinear function of the full integrated rotation charge of each fixed-size station. Its operator norm is bounded. Its microscopic implementation, the preparation of the spare ground states and the cost of controlling all available harmonics have not been derived. A hard spectral clipping is an idealized response. The same proof works for a smooth bounded function coinciding with the identity on the central half of the interval and saturating outside. At $L_z$ of order $N$ the field has order $KN^2$ oscillators, even though the number of stations is of order $N$. The ground subtraction is harmless for comparing these free evolutions and cannot be assumed in a gravitational source equation.

The sites are local in the transverse graph. Harmonic lattice dynamics have propagation tails. The delivery gates use nearest neighbours and the sensing stage leaves those free couplings in place. This establishes a constructive upper bound and does not import the exact relativistic causal cone or the sharp constant of R237. The clipped gate supplies only an asymptotic implementation of the stationary score on the specified inputs. Its finite-size statistics need not obey the strict stationary restriction of section 1.

## 5 · Checks

[Run the calculation](network.py) with standard Python. The [transcript](network.txt) checks the stationary ladder formula, the energy witness, reversible delivery, finite-copy rotation, local occupation estimates and the scaling powers. It does not simulate the full growing coupled field. The analytical claims here have no Lean certification.

