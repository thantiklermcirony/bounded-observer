# A finite reader can return the signal and still have carried nearly all its energy

**R593 · One moving contact, one time-independent local Hamiltonian, one record**

[Relative sign](../Draft-R591/Signs.md) · [Prefix bound](../Draft-R592/Collector.md) · [Earlier transfer](../Draft-R591/Quantum.md) · [Verification](reader.py) · [Transcript](reader.txt)

An observer can finish a measurement with the source undamaged. Does that mean the observer could have neglected its own disturbance throughout? **No.** In the model here the full sign is read exactly and the field is returned in its freely evolved state. Halfway through the operation a reader on a 100-site ring holds on average **94.84%** of the incident excitation energy. That fraction tends to one. We can locate the energy, keep it in the accounting, and show exactly what returns.

## 1. What is being built

Use the three-boson code and four rails of [R592](../Draft-R592/Collector.md). In a ring of $N$ stationary cells, each contains modes $p,q,r,s$. The occupied plane mode of rail $x$ has normalized amplitude $\rho_x^j/\sqrt N$ at site $j$, with $\rho_x^N=1$ and $\rho_p/\rho_q=\rho_r/\rho_s$. In the four occupied Fock columns of these plane modes the state is

$$
 |\Psi_\sigma(\theta)\rangle=
 \tfrac12\sum_{h=1}^2(-i)^{h-1}e^{ih\theta}
 (|0,h\rangle+i\sigma|1,h-1\rangle),\qquad
 |i,j\rangle=|i,1-i,j,2-j\rangle_{p,q,r,s}.
$$

Signs $\sigma=\pm1$ have equal prior and the common origin $\theta$ is unknown. Choose a prefix length $1\le k\le N$ at construction. A single moving device visits those $k$ cells and returns. The relative motion replaces the earlier moving rails. The cells need no externally timed switching. It is a different physical model with the same accessible input subspace. The device does **not** complete its work in $k$ externally timed ticks.

Each boson in rail $x$ carries four additive labels $q_x^\mu$, including a positive bare energy $q_x^0$. Choose $q_p-q_q=q_r-q_s$. For example the [test](reader.py) uses integer labels $(17,15,8,0),(8,0,8,0),(17,15,-8,0),(8,0,-8,0)$, each null in signature $+---$. Give each of four onboard oscillator modes the same charges as its rail. Sum over onboard and cell excitations to form $Q^\mu$. We conserve all four exactly. **Spatial translations of the lattice are also conserved**, as a separate symmetry. The three additive spatial labels are internal charges in this construction. There is no derivation of a continuum mechanical momentum or a relativistic dispersion relation for these stationary cells.

## 2. The gates carried by the moving device

The head starts at some site $y$, with empty memory, a blank meter bit and stage zero. Its first $k$ forward steps collect at $y+t$ and hop one site clockwise. At step $t=0,\ldots,k-1$ mix each incoming cell mode with its matching onboard mode by the passive bosonic lift of

```math
 C_{x,t}=(t+1)^{-1/2}
 \begin{pmatrix}\rho_x\sqrt t&1\\-\rho_x&\sqrt t\end{pmatrix}
```

in memory, cell order. These splitters conserve each rail plus memory population. Their product $C$ stores the normalized prefix of each plane mode and leaves the visited cells empty on the input support. The onboard amplitude at this stage is $\sqrt{k/N}\rho_x^{y+k-1}$. In either fixed $h$ pair these extra phases agree on the two alternatives. Thus the unknown starting site needs no correction.

The next step acts only aboard the head. With one signal and $b=1,2$ reference quanta on board, use the two-dimensional pairs $|0,h\rangle_b, |1,h-1\rangle_b$ for $1\le h\le b$ in the same notation with reference total $b$. Define $P_\pm$ as the projectors on the relative Y eigenvectors in these pairs, summed over them. Set $P_0=I-P_+-P_-$. The meter gate is
$$
 M=P_+\otimes I+P_-\otimes X+P_0\otimes H_2,
$$
where $X$ flips the bit and $H_2$ is the Hadamard matrix. The last term gives a fair outcome on the undecidable columns without an external random source. The exchanged configurations $q+r$ and $p+s$ have equal four charges. With a degenerate meter every matrix element of $M$ preserves the total charges. No elementary pulse sequence is assumed.

Finally, step backward through the same cells in reverse order, applying each inverse splitter at the cell being re-entered. The net map at completion is $C^\dagger M C$. After the readout, all excitations in the prefix are still aboard. Each memory direction maps back to its corresponding normalized prefix mode under $C^\dagger$, since the first splitter swapped away the original memory input. Thus every memory oscillator is reset exactly, including for a partial readout. The field can change in this last case.

## 3. A static local Hamiltonian

Put $\hbar=1$, $L=2k+1$ and attach stages $0,\ldots,L$ to the head. Write $d_j=\min(j,L-j)$ and $`|y,j\rangle_* = |y+d_j\bmod N\rangle_{\rm position}|j\rangle_{\rm stage}`$. The label $y$ indexes disjoint paths, without a separate register. From stage $j$ to $j+1$ use the above unitary $V_{y,j}$ and its adjoint on the reverse edge. For $g>0$ put
$$
 a_j=\frac{g}{L+1}\sqrt{(j+1)(L-j)},\qquad
 \Delta=\frac{gL}{L+1},
$$

```math
 H=Q^0+\Delta I+
 \sum_{y\in\mathbb Z_N}\sum_{j=0}^{L-1} a_j
 \left(|y,j+1\rangle_*\,{}_*\langle y,j|\otimes V_{y,j}
        +\mathrm{h.c.}\right).
```

Each summand is an onsite transition or a nearest-neighbour hop involving the head and a single cell. A local register at each site can carry a vacuum flag or a head with its internal state. Restrict to a single head. Every cell and the mobile memory need only the finite sector with at most one signal and two reference quanta in total. Extend the local gates by identity on unused local number sectors if needed. The hopping terms may be many-body operators within one bond. Translating the cells **and the head** by one site just permutes the terms, so crystal momentum modulo the reciprocal lattice is conserved. A localized initial head is a state preparation. Its position is a quantum degree of freedom. The Hamiltonian also commutes with each $Q^\mu$.

Let $W_{y,j}$ be the ordered product up to stage $j$, starting with identity. Conjugation by the block diagonal $W$ dresses the ordinary scalar path of edge weights $a_j$ with exactly the displayed gates. This follows from $W_{y,j+1}W_{y,j}^\dagger=V_{y,j}$ and commutation with $Q^0$. The bare path is the sum of $L$ single-bit X matrices times $g/(L+1)$ on the symmetric subspace, seen by counting flips at each Hamming weight. Its norm is $\Delta$. Thus the remaining energy $H-Q^0$ is positive, bounded by $2\Delta$ and has mean $\Delta$ for this initialization.

Starting at zero, the exact stage amplitudes multiplying $W_{y,j}e^{-it(Q^0+\Delta I)}$ are
$$
 \sqrt{\binom Lj}(-i\sin u)^j\cos^{L-j}u,\qquad u=gt/(L+1).
$$
At $\tau=\pi(L+1)/(2g)$ only the last stage is occupied. The decision has used exactly the chosen prefix. Continuous evolution has amplitudes at late stages even at short times. The construction implies no strict relativistic signal front.

**Time cost.** For any irreducible tridiagonal scalar path with $L$ hops and spectral width $B$, perfect endpoint transfer requires $\tau B\ge\pi L$. Rephase the vertices to make the couplings positive. The eigenvalues are simple by endpoint recursion. The endpoint entry of the resolvent is the product of the couplings divided by the characteristic polynomial, by cofactors. The residues alternate sign from one eigenvalue to the next. Their absolute values sum to at most one by Cauchy–Schwarz on the endpoint eigenvector components. Perfect transfer therefore requires all terms to align, forcing a phase difference of at least $\pi$ between successive eigenvalues. Sum these gaps. Our clock attains equality at $B=2\Delta$. This comparison is for a path clock and its bandwidth, not a universal time lower bound on sign readers. See [Christandl and collaborators](https://arxiv.org/abs/quant-ph/0309131) and [Song](https://arxiv.org/abs/2609.23633) on engineered transfer and spectral width.

## 4. Information gained and field disturbance

For $f=k/N$, [the prefix calculation](../Draft-R592/Collector.md) gives the optimum success under a uniform common origin and also in the worst case over that origin,
$$
 p=\tfrac12+\tfrac12 f^2[f+\sqrt2(1-f)] .
$$
The same result holds for each fixed starting site. For a coherent superposition of starting sites the meter probabilities average over the sites because the final head positions are orthogonal. The inverse sweep does not change the meter statistics. The first sweep has accessed the whole populated part of the prefix. No measurement of those cells alone can improve the optimum.

At $k=N$ the whole sign eigenstate is restored up to free evolution and the bit is exact. The head position also returns coherently for arbitrary initial position state independent of the input. Reading a superposition of signs correlates it with the meter. At $`k<N`$ the readout generally perturbs the field. One can quantify this without discarding the failures. Let
$$
 w=1-f^3-\tfrac32 f^2(1-f)
$$
be the probability of $P_0$. The subtracted terms count full capture and the three-quarter interior fraction of a one-signal, one-reference capture. For either sign the probabilities of the right and wrong interior subspaces are $p-w/2$ and $1-p-w/2$. Take the field overlap with its original freely evolved state before throwing away the bit. The two meter components acquire those respective amplitudes plus $w/\sqrt2$ each from the Hadamard. Hence after tracing the meter the fidelity with that pure field is
$$
 F_{\rm return}=(p-w/2+w/\sqrt2)^2+(1-p-w/2+w/\sqrt2)^2 .
$$
It is one on full return. This expression is instrument-specific. A partial readout can also leave a superposition of starting positions entangled with the field.

## 5. Where the energy goes

Let $E$ be the incident mean bare energy in the cells. In the example $E=37.5$. Let $E_{\rm head}$ count just the bare energies of the four mobile memory modes. Conditional on stage $j$,

```math
 \mathbb E(E_{\rm head}\mid j)=E\,d_j/N .
```

On the outward path this follows from the illuminated fraction in each rail. The joint measurement preserves the sum of onboard bare energies. On return, if $r$ cells of the prefix still remain to be restored, each rail has fraction $r/k$ of its post-contact memory intensity still aboard. This follows by multiplying the squared inverse-splitter coefficients $t/(t+1)$ against empty cells. It applies to coherent or mixed memory states. The same argument works componentwise for the additive momenta and for particle number. The clock and hopping energy is separately covered by $H-Q^0$.

**Site-resolved accounting.** For a definite start $y$, let $D_j$ be the $d_j$ consecutive cells starting there, and let $r_j=y+d_j$ modulo $N$. The conditional mean bare charge energy at site $z$ including the mobile excitation energy there is exactly
$
 \mathbb E(Q_z^0\mid j)=
 \frac{E}{N}\left(1-\mathbf 1_{z\in D_j}
       +d_j\mathbf 1_{z=r_j}\right).
$
Collected cells are empty, untouched cells retain their original mean, and restored cells each receive $1/k$ of the post-contact memory energy. This also covers $d_j=N$ when the head wraps onto the first empty cell. It is a spatial redistribution even though no charge was lost.

To obtain an unconditional mean density of the full Hamiltonian, assign $\Delta$ to the head's site and split each bond term equally between its endpoints. For this initialization the expectation of every hopping term separately is zero at every time. Indeed adjacent stage amplitudes in the displayed solution have purely imaginary product after conjugating one of them, and the data overlap with the intervening gate inserted is one. Thus the site expectation is the binomial average of the displayed value plus $\Delta\mathbf 1_{z=r_j}$ inside that average. This is one lattice energy convention. Fluctuations still involve the hopping terms. For each additive charge the exact current into any region $R$ is
$
 \frac{dQ_R^\mu}{dt}=i\sum_{b\text{ crossing }\partial R}
 [H_b,Q_R^\mu]
$
in the Heisenberg picture, with $H_b$ the corresponding Hermitian bond terms. All other terms vanish by local charge balance. This is an operator identity without a continuum metric.

At half the nominal duration, $J$ is binomial with $2k+1$ trials of probability $1/2$. The expectation of $d_J$ is the mean of $J$ minus the mean absolute deviation about $L/2$. The latter sum telescopes by
$$
 (L-2j)\binom Lj=L\left[\binom{L-1}j-\binom{L-1}{j-1}\right]
$$
on the lower half and symmetry. This yields
$$
 \boxed{\frac{\langle E_{\rm head}(\tau/2)\rangle}{E}
 =\frac{2k+1}{2N}\left(1-\frac{\binom{2k}k}{4^k}\right).}
$$
With $k=N$ the fraction approaches $1-1/\sqrt{\pi N}+O(N^{-1})$. The head itself may have uncertain location. The formula concerns energy relative to the head, without identifying that value with the density at any one absolute site. This large excursion is a cost of this design. It is not a lower bound on other observers. A control experiment could instrument the oscillator populations in separate runs at the midpoint. A real implementation would need to include the apparatus performing that additional test.

## 6. Two kinds of calibration

The common origin may be completely unknown. The four progression factors must still be programmed into the splitters, and the two pairs must share a relative phase convention. Suppose the signal quanta in $p$ pick up an additional unknown phase $\phi$, common to the trial. The interference then rotates. With known distribution and first moment $c=\mathbb E(e^{i\phi})$, independent of the common origin, the maximum average success after optimizing a constant phase offset is $1/2+(p-1/2)|c|$. The fixed Y measurement uses $\mathrm{Re}(c)$. This follows because all surviving sign differences connect a signal zero to a signal one. A uniform independent offset without a pilot destroys the entire advantage even at perfect collection.

**Sharp cost of a finite pilot.** Suppose the offset is uniform but the reader carries a pure pilot
$$
 |b_\phi\rangle=\sum_{j=0}^m b_j e^{ij\phi}|j\rangle,\qquad
 \sum_j |b_j|^2=1 ,
$$
independent of the sign. The pilot levels have the same four charges. Their integer labels describe the phase calibration, not a ladder of energies. One realization uses $m$ logical phase bits, each encoded in the two alternatives of a fixed four-charge sector of a spare reference. The state with $j$ logical ones picks up $e^{ij\phi}$ if their signal rails experience the same offset. The pilot must share that offset, so it cannot be manufactured from a blank head ignorant of the convention.

Within each surviving pair the average over $\phi$ keeps only the difference terms connecting $|0,j\rangle$ to $|1,j-1\rangle$, with magnitudes multiplied by $|b_j b_{j-1}|$. All those two-dimensional blocks are disjoint. Diagonalize the difference on each before copying the bit and use the same fair rule elsewhere. The mean success and its optimal value over such pilots are
$$
 p_b=\tfrac12+(p-\tfrac12)\sum_{j=1}^m|b_j b_{j-1}|,
 \qquad
 \boxed{p_b^{\max}=\tfrac12+(p-\tfrac12)\cos\frac{\pi}{m+2}.}
$$
Indeed the sum is the Rayleigh quotient of a path with off-diagonals $1/2$. The normalized maximizing amplitudes are $\sqrt{2/(m+2)}\sin((j+1)\pi/(m+2))$ by the sine addition formula. Mixed pilot states cannot improve this by convexity. The resulting effects commute with the combined phase action and attain the same probability for every fixed offset. Thus the worst-case bound agrees with the uniform-average one. The gate can replace $M$ locally and conserves four charges if the pilot is aboard. At full collection $m=0,1,2$ give $1/2,3/4,(2+\sqrt2)/4$. No finite $m$ gives unity with that residual uncertainty. The pilot can be consumed or entangled. No reusable calibration resource is assumed. For background see [Bartlett, Rudolph and Spekkens](https://arxiv.org/abs/quant-ph/0610030).

## 7. What does and does not reset

The device needs $N$ positions, $2k+2$ stage states, four onboard modes and one output bit. An 18-state memory for all allowed particle totals suffices even before imposing the 16-state support reduction in R592. The local hopping operators must be built with the prescribed weights and phases. The clock and gate coefficients contain precision costs. A reading is available at the transfer time, with no time-dependent drive. The unpadded probability of occupying the final stage at time $t$ is $\sin^{2L}(gt/(L+1))$. At twice the transfer time the autonomous motion has undone the whole computation. One may append idle stages and retune the path for a wider completion window as in [R591](../Draft-R591/Quantum.md). Access to the record in that window and its subsequent storage require a mechanism.

A nondegenerate meter with gap $e$ can use a resonant battery with two states at energies $0,e$. Encode logical zero as meter low, battery high and one as meter high, battery low. All preceding gates can operate within that common energy block. A high outcome transfers exactly $e$ from the battery. Conversely a nondegenerate flip with a restored field and unchanged residual apparatus energy would violate energy conservation. A perfectly reset head, source and environment retaining a new independent record somewhere must account for the degrees of freedom holding it. Reversible export to a fresh blank bit can clear a degenerate meter. Storing all $2^r$ possible words of $r$ independent signs perfectly requires a record space of at least that dimension. A finite path clock by itself cannot make a permanent accumulating archive. See also [work on finite quantum clocks](https://arxiv.org/abs/1607.04591).

## Verification and limits

Run **python -B reader.py** with NumPy and assertions enabled. The script uses all cell and memory occupations in the specified three-particle sector. It builds the bosonic splitter columns, including double occupations, directly from creation amplitudes. It checks every nonzero transition for charge balance, the position-translation covariance of the gates and the sign, fidelity, return, site profile and onboard-energy formulas for 324 cases. On the smallest ring it independently evolves the static hopping matrix by its power series at three times including transfer, comparing all components to the path formula. It also checks the measured pilot advantage by discrete phase averaging and diagonalization, and one hundred midpoint sums by exact integer arithmetic. [Transcript](reader.txt)

This is a finite local lattice dynamics in continuous time. It has no moving relativistic wave equation for the cells, no derivation of the labels from their dispersion, no gravitational field or computed stress of the hopping interaction, and no noise or cost estimate for building the controls. Restoring an input at the end cannot by itself justify fixing the metric and energy flow during preparation in [the pressure test](../Draft-R592/Pressure.md).
