# Which fact survives a repair?

**Daniel John Murray · Bounded Observer R542 · A finite test of agreement**

[Resource test](Bank.md) · [Two and three reader repairs](Transfer.md) · [Calculation](relation.py) · [Checks](relation.txt)

Take three counters with three possible positions each. Suppose the whole carries a message while every pair looks exactly the same for each message. Require the record to survive an unknown common waiting time. Which function of the three positions should we use to look for the message?

For the balanced counters of R541 the answer is forced, up to naming the outcomes. **Add the three positions and take the remainder after division by three.** Even before asking for perfect recovery, every difference in the position probabilities between messages depends only on this sum. If recovery is perfect, the possible stationary quantum preparations have a particularly simple form. They live entirely among six arrangements of the three energies. This same relationship can survive a physical correction which changes all three counters.

These are conditional selection statements. A real observer need not hide all information from every pair. The mathematical point is to separate what is carried by a relationship alone from what one part could already have reported.

## 1. Explicit inputs

Fix the evidence in R541 and reversibly express the display as the offset from the correct count at the present list. Keep each offset fixed during free evolution. The three list positions are $j=0,1,2$. For equal coupling $w>0$ and closing phase $\theta$ the energy modes have site amplitudes and energies

$$
 v_m(j)=3^{-1/2}\exp[-ij(2\pi m+\theta)/3],\qquad
 E_m=2w\cos((2\pi m+\theta)/3).
$$

Put $\alpha=3\arctan(1/(3\sqrt3))$ and $\lambda=w\sqrt{3/7}$. In units of $\lambda$ the spectra in **mode order** are

| Ring | Phase | Energies |
|---|---|---|
| Wrong offset, either value | $\alpha$ | $(3,-2,-1)$ |
| Correct, matched | $\pi-\alpha$ | $(2,-3,1)$ |
| Correct, reversed | $\alpha-\pi$ | $(2,1,-3)$ |

We assume complex quantum states, distinguishable registers with a tensor product, additive free energies, this special family of couplings and a specified common site convention. We use no distances between laboratories. Three registered positions and the allowed comparisons are supplied. Stationary means that each conditional density matrix commutes with the **sum** of the free Hamiltonians. This allows coherence inside degenerate energies. It does not grant each laboratory a synchronized clock.

A sharp single site has identical energy probabilities for every $j$. Any measurement commuting with its nondegenerate energy has identical statistics for every such input. The conclusion persists after a conserving unitary with a stationary auxiliary state and an invariant joint read, by moving the measurement back through that unitary. Asking for the probability of retaining a named site in [Modes](Modes.md) allows an actual site read, which uses a different measurement standard.

## 2. The only message-dependent part of the position law

Use three identical rings of any one row above. Give the messages $q=0,1,2$ equal priors. Let $p_q(x,y,z)$ be the joint distribution from the three prescribed site measurements. First require only that each pair's **site distribution** is independent of $q$. The pair need not be uniform. A single joint site read is a mathematical measurement benchmark. The cost of separated access is addressed in [Bank](Bank.md).

For some common array $b$ and three real functions $f_q$,

$$
 p_q(x,y,z)=b(x,y,z)+f_q(x+y+z\bmod3).
$$

**Proof.** In the matched good spectrum, two energy triples with the same sum have occupation difference $t(4,1,-5)$ for an integer $t$, by the two equations for energy and number. With just three slots only $t=0$ fits. Reversing or negating and permuting the spectrum preserves the conclusion. Stationarity therefore allows only matrix elements between permutations of the same multiset of modes. Their site Fourier frequencies sum to zero modulo three. The closing phases cancel in each probability. Take $b$ to be the average of the three site laws. Subtracting it removes every Fourier coefficient having a zero coordinate by pair hiding. The only remaining frequencies are $(1,1,1)$ and $(2,2,2)$. This proves the formula.

The best equal-prior guess may thus be made from the sum alone, at **any** error level. If the success is greater than $2/3$, its three guesses must name all three messages, since omitting one caps success at $2/3$. Relabel so the guess is the sum itself. Unequal priors would require reconsidering the common term.

## 3. All stationary perfect codes with hidden quantum pairs

Let $\omega=e^{2\pi i/3}$. In the mode basis define

$$
 |A_q\rangle=\frac1{\sqrt3}\sum_m\omega^{qm}|m,m+1,m+2\rangle,\qquad
 |B_q\rangle=\frac1{\sqrt3}\sum_m\omega^{qm}|m,m+2,m+1\rangle .
$$

Indices wrap modulo three. Each ket has energy zero. Its site distribution is $1/9$ on the nine triples of sum $q$ and zero elsewhere by the three-term geometric sum. Any proper reduction loses the phases. Now require that each pair's entire density matrix be independent of $q$.

**Classification.** Perfect recovery holds exactly for

$$
 \rho_q=p|A_q\rangle\langle A_q|+(1-p)|B_q\rangle\langle B_q|,
 \qquad 0\le p\le1
$$

with the same $p$ for all three messages, up to message renaming.

**Proof.** Let $P_q$ project on all site triples of sum $q$, $P_0^{E}$ on the zero-energy space, and $F_q$ on the span of $A_q,B_q$. In the mode basis the simultaneous cyclic shift of all three indices multiplies site amplitudes by $\omega^{-(x+y+z)}$. Each shift orbit has length three and $P_q$ restricts to the rank-one phase projector on that orbit. The zero-energy triples are precisely the six permutations, forming two complete orbits. Outside these, all three energies on a shift orbit differ, since equality requires identical occupations, invariant under cycling only when all three symbols occur. Removing unequal-energy matrix elements gives the exact identity

$$
 \Pr(\text{sum}=q\mid\rho)=\mathrm{Tr}(\rho F_q)
       +\tfrac13\mathrm{Tr}(\rho(I-P_0^{E}))
$$

for any stationary $\rho$. Thus perfect recovery puts each state entirely in $F_q$. In its two-dimensional basis the diagonal weight is fixed across $q$ by tracing out the first ring. The cross coefficient $\beta_q$ is also fixed by this trace, because surviving terms of $|A_q\rangle\langle B_q|$ have identical first indices. Tracing out the second instead fixes $\omega^{\pm q}\beta_q$ since surviving terms differ by one cyclic step. Hence $\beta_q=0$. Conversely the displayed mixtures work. If only site pairs must hide $q$, their data alone cannot force common mixture weights.

The identity also gives $\Pr(\text{sum}=q)\le 1/3+2\Pr(E=0)/3$. It is sharp. Place the zero-energy weight in $F_q$ and the rest on any nonzero energy eigenstate. Merely checking the pair reductions cannot certify a record. For example the incoherent uniform mixture over the three terms of $A_q$ has the same pair states and a completely random sum.

## 4. If recovery is nearly perfect

For success $1-\epsilon>2/3$ with exact quantum pair hiding, the mean weight in the correct $F_q$ is at least $1-3\epsilon/2$. There exists one common $p$ such that the mean trace distance to the displayed ideal family is at most

$$
 (1+\sqrt2)\sqrt{3\epsilon/2}.
$$

Here trace distance is half the trace norm. Project each state onto $F_q$ and normalize, choosing an arbitrary state there if the projection vanishes. The distance $\delta_q$ to the projection is at most $\sqrt{1-\mathrm{Tr}(\rho_q F_q)}$ by projecting a purification and tracing out its auxiliary space. Write the projected matrix with weight $p_q'$ and off-diagonal $\beta_q$. Each partial trace gives three identical two-dimensional blocks up to basis ordering, each of weight $1/3$, with the off-diagonal rotated by $\omega^{rq}$ for $r=0,1,-1$ respectively. Contractivity and exact equality of the original pair reductions imply, for $q\ne t$,

$$
 (p_q'-p_t')^2+|\omega^{rq}\beta_q-\omega^{rt}\beta_t|^2
 \le(\delta_q+\delta_t)^2.
$$

Average over $r$ then over distinct ordered pairs. This gives $`3\mathrm{Var}(p')+2\mathrm{mean}|\beta|^2\le4\mathrm{mean}\,\delta^2`$. Choose $`p=\mathrm{mean}\,p'`$ and apply the triangle and mean-square inequalities. The square-root order is needed. The pure states $\sqrt{1-\epsilon}A_q+\sqrt\epsilon A_{q+1}$ still hide every quantum pair, as their mode probabilities are independent of $q$. Their sum read succeeds with probability $1-\epsilon$ and their distance from any state supported in $F_q$ is at least $\sqrt\epsilon$ (project onto the two displayed vectors and send the remaining weight to $A_q$).

## 5. Change one reader

Hold two matched good rings fixed. Change the third closing phase, keeping $w$ fixed. Use its own Fourier modes. Optimize the equiprobable message preparation under stationarity and exact quantum pair hiding, followed by the fixed site read and any classical decoder. In units $\lambda$ the optimum is

| Third spectrum | Success |
|---|---:|
| Same multiset as the first two | $1$ |
| Different multiset, at least one integer gap between distinct indices, including zero | $2/3$ |
| No integer gap | $1/3$ |

If there is no integer gap, stationarity forces the third mode to be diagonal in every joint block. Its site read is uniform and independent of the first two. Their pair distribution cannot carry the message. With exactly one integer gap the third mode splits into blocks of sizes two and one. Conditional on any first two sites, a third-site probability is at most $2/3$ by the squared projection of a flat site vector onto such a block. Since the first pair law is common, the equal-prior success is at most $2/3$.

If every gap is integral, adjacent sorted gaps $u,v$ obey $u^2+uv+v^2=21$ by the zero trace and fixed sum of squared energies $14$. The only nonnegative integer solutions are $(1,4),(4,1)$. Thus the spectrum is the same or negated up to permutation. Every mode permutation on three labels is affine, so it only reflects or relabels the site read up to phases. For a negated third spectrum, equal energies require equal signed occupations (first two counts minus the third). Indeed a difference $t(4,1,-5)$ with $t\ne0$ cannot fit. As in section 2, only the signed sum $x+y-z$ carries message differences. No orbit shifted by $(1,1,-1)$ has all three energies equal. Its mean energy is zero and zero requires an entry of $(2,-3,1)$ to equal the sum of two entries. Only $1+1=2$ works, giving one tuple, insufficient for a full orbit. Hence each energy sees at most two of the three orbit entries and the sum projector compressed to that energy has norm at most $2/3$. A decoder omitting a message also scores at most $2/3$.

All intermediate bounds are attained. The largest possible gap is $2\sqrt7<6$ by the second moment. Each integer $0,\ldots,5$ is a sum of two nonzero signed gaps from $`\{\pm1,\pm4,\pm5\}`$. Balance the third gap with two such differences, giving two equal-energy product kets differing in all coordinates. Use equal amplitudes and relative phase $\omega^q$. Each pair hides the phase. A linear site combination given by the three mode differences has distribution $(2/3,1/6,1/6)$ up to cyclic naming. The matching case uses section 3.

For the no-integer-gap case let $\delta$ bound the mean trace distance of the first pair from its message-average density matrix. The sharp score becomes $\min(2/3,1/3+2\delta/3)$. That stationary pair has singleton or swapped-pair energy blocks. Only the site difference contributes. Any difference outcome effect compressed to these blocks has spectral range within $[0,2/3]$ and the complement has the same width bound. Thus each decoder's improvement over the mean input is at most $2/3$ times trace distance, with randomization by the third site adding nothing. Interpolate $(|01\rangle+\omega^q|10\rangle)/\sqrt2$ with its phase average, tensored with a fixed third mode. Full visibility gives $\delta=1/2$, attaining the cap. For classical pair total variation the corresponding sharp bound is $\min(2/3,1/3+\delta)$ by the same example.

**Finite-time caution.** These jumps refer to exact stationarity. They do not predict an instantaneous loss when a device is nudged. Prepare $A_q$ in the new eigenbases with a third-ring energy change $\Delta_m$. Its correct-sum probability at time $t$ is $|\sum_m e^{-it\Delta_m/\hbar}/3|^2$. It starts at one. Its infinite-time average is $1/3$, $5/9$ or $1$ according as three, two or one distinct changes occur. This fixed preparation need not be the optimized code above. An experimental test should measure the waiting-time dependence.

## 6. Where the premise enters

For any two or three ternary registers, perfect decoding plus identical proper site marginals already forces a Latin table. At every positive deletion of one coordinate each message needs a different completion. Thus the union of supports is closed under changing any coordinate, so it is the entire grid. The three weights on each line agree because each is its message's common deletion probability. Connectivity makes all supported tuple weights equal. Every line is a permutation, hence affine in its varying coordinate over the three-element field. Two parallel lines in a two-dimensional slice cannot have different slopes, as then they would intersect in value and violate a transverse permutation. Therefore the decoder is affine with slopes $c_i=\pm1$. The [enumeration](relation.py) independently recovers 12 squares and 24 cubes.

For general ring angles and couplings, certainty for the signed sum forces the state into complete Fourier orbits $m_i\mapsto m_i+c_i$. Each orbit's sum projector has rank one and needs all three entries. Stationarity requires at least one such orbit with constant energy. Conversely the three phased sums on such an orbit work. Writing $\phi_i=(2\pi m_i+\theta_i)/3$, the exact condition is

$$
 \sum_i w_i e^{i c_i\phi_i}=0.
$$

Indeed the three energies are twice the real parts after the three common rotations. For three equal magnitudes the complex phases must be spaced by thirds, so all $c_i\theta_i$ agree modulo $2\pi$. This is sufficient by selecting the mode indices. For two equal magnitudes the signed phases must be opposite, requiring $c_1\theta_1-c_2\theta_2=\pi$ modulo $2\pi$. These are amplitude relations, with no inferred spatial angles.

Locally indistinguishable states have established theory, including [Feng, Duan and Ying](https://arxiv.org/abs/0808.2938). Energy-coherence restrictions are developed in [Lostaglio and colleagues](https://arxiv.org/abs/1410.4572). The question studied here adds a particular stationary spectrum, prescribed positions, a classical ternary read and correction. This does not derive the one-law premises, a common coupling, a physical clock or subjective experience from boundedness. It tests how incomplete records could jointly carry a stable distinction once those physical resources have been specified.
