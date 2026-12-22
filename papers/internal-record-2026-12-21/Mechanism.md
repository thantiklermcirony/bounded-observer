# When does a network give its observers a shared reference?

**21 December 2026 · Working paper · Mathematical model**

[Two-loop test](Triangle.md) · [An expanding room](Volume.md) · [Reproduce the checks](README.md) · [Previous moving source](../clock-control-2026-12-20/TravellingSource.md)

Start the clocks at rest. Give no reader an absolute origin for the signal field. Leave the input in the same ready state each time. Let the apparatus generate two coherent sets of signs, collect two tallies and write whether their signs match. Can every observer learn that one comparison by reading a register at their own site?

The answer depends on how signals pass around a closed path. A single link that reverses a signal can be a harmless change of convention. A reversal accumulated on going all the way around a loop is different. In the model below it erases **all** the slowly transmitted information at the readers, even on a connected graph. A fast measurement may still succeed.

## 1. Result and scope

**[D] For the Hamiltonian defined below.** On any fixed finite connected weighted graph of at least two sites, let one or an odd number of sites be occupied by sources. A common pair of signal fields transports signs in the same way. A closed path either preserves orientation or reverses it.

* If all loops preserve orientation, a single late read of the source labels and the memory bits yields agreement of **every** memory with the relative majority, with probability tending to one. For a single occupied site this is the agreement of its two signs. The other sites have no direct coupling to that source. For all sites occupied in odd size there is no nominated source. The output bit is unbiased.
* If one loop reverses orientation, each final memory bit is asymptotically fair and independent of the source labels. Joint success on all sites tends to $2^{-L}$, where $L$ counts sites. This conclusion concerns the specified detector, its blank preparation and its slow limit. The full apparatus is unitary and retains other information.
* The time scale $T$ can increase. The error amplitude for the stated ground preparation is $O(T^{-1/6})$ for each fixed graph. At any fixed multiple of $T$ between 12 and an arbitrarily chosen finite upper multiple, the conclusion holds uniformly as a single-time probability. There is no external timed gate. In a fixed finite approximation a permanent record cannot be guaranteed. The estimates concern an observation window.
* In the one-source case only, a design using the site count can keep the expected energy above the specified vacuum below 17. A different design uses the same local launch energy at every site and no site count, at a cost below 17 per site above that vacuum.

Three distinctions are essential. A coherent source and its records need not select a unique experienced outcome. Agreement under a common local sign reversal still uses an interaction that compares the two channels. Shared clocks here require ready states and a store of potential energy. These are inputs. The calculation concerns a possible mechanism for building a record from within the system. It does not make that mechanism inevitable.

## 2. What is being transported?

Give each edge $ab$ a weight $c_{ab}>0$ and a sign $\sigma_{ab}=\sigma_{ba}=\pm1$. Define

```math
 (D_\sigma u)_{ab}=\sqrt{c_{ab}}(u_a-\sigma_{ab}u_b).
```

Write $D$ for all signs positive. Neither operator requires coordinates of sites, a dimension or straight lines. Both assume a real quadratic cost for disagreement.

A zero-energy configuration has $u_b=\sigma_{ab}u_a$ on every edge. Thus any negative loop forces every entry to vanish. Otherwise a spanning tree transports an initial $+1$ consistently to a vector $s$ with $s_a=\pm1$. The kernel is its span and the orthogonal projection onto it is $ss^t/L$. This is the standard [balance criterion for signed graphs](https://arxiv.org/abs/1411.3530). Flipping the convention at one vertex changes adjacent signs but preserves each loop product. If a parallel section exists, changing the arbitrary overall sign of $s$ reverses both tallies together.

Let $M$ be the odd number of occupied sites. At each site put a clock $r_a$ with momentum $\pi_a$, two scalar coordinates $u_{ca}$ with momenta $P_{ca}$ ($c=1,2$), a binary reader for each scalar with Pauli matrices $X_{ca},Z_{ca}$, and a blank binary memory. At occupied sites include two three-state systems with label operators $J_{ca}$ of eigenvalues $0,+1,-1$. At unoccupied sites set $J_{ca}=0$. The model could include inert labels on unoccupied sites. The occupancy pattern is supplied.

In the final label basis write $j_{ca}$ for the values. With a parallel section, define
$$
 m_c=\sum_a s_a j_{ca},\qquad
 B=\mathrm{sign}(m_1m_2).
$$
After preparation, each occupied label takes one of the two nonzero values. Odd occupancy excludes a tied tally. Memory zero represents $B=+1$, one represents $B=-1$.

## 3. A single autonomous Hamiltonian

Set $\hbar=1$. Choose $A=L$ in the uniform design or $A=1$ for one occupied site in the smaller budget design. Use
$$
 \epsilon=1/T,\quad \delta=\epsilon^{5/6},\quad
 v=\sqrt{32A/L},\quad R=vT,\quad x_a=r_a/R .
$$
Define $F(x)$ as the integral of $z^5(1-z)^5$ from zero to $x$, divided by its integral to one, extended by 0 below zero and 1 above one. Write
$$
 U(x)=32[1-F((x+1)/2)],\qquad
 h(x)=F(x-2)F(8-x),\quad
 f(x)=F(x-3)F(6-x),\quad b(x)=F(x-4)F(7-x).
$$
Subscripts on a gate mean evaluation at $x_a$. Work first in a basis where the labels are conserved,

```math
\begin{aligned}
 H_d={}&A/2+\tfrac12\sum_a\pi_a^2+\tfrac12\|Dr\|^2
     +(A/L)\sum_a U(x_a)\\
 &+\sum_{c=1}^2\left\{\tfrac12\|D_\sigma u_c\|^2+
 \tfrac12\sum_a(P_{ca}+h_a J_{ca}-\delta b_a Z_{ca})^2+
 \delta\sum_a f_a(I-X_{ca})\right\}.
\end{aligned}
```

**Labels and memory.** The physical Hamiltonian is $H=W H_d W^\dagger$, with a time-independent product of onsite unitaries $W(r)$. At $x_a\le 1$ it takes the equal superposition of the two nonzero labels to the ready state $|0\rangle$, separately for each occupied channel. Rotate by a right angle in the plane of these two vectors, leaving the antisymmetric combination alone. Interpolate the angle to zero using $1-F(x_a-1)$. By $x_a=2$ the source label is readable.

At $x_a\ge 8$ rotate the memory by $\exp[-i(\pi/2)F(x_a-8)Y_{\rm mem}]$ conditional on $Z_{1a}Z_{2a}=-1$. This copies disagreement. No gate tests a remote label.

Conjugate the clock momentum as well. $W\pi_a W^\dagger=\pi_a+i(\partial_{r_a}W)W^\dagger$. Omitting this term would remove the rotations. These couplings are deliberately chosen. The ready label has a specific superposition in the conserved basis, so the calculation cannot claim to derive randomness itself.

Changing the sign convention at a site flips both scalar coordinates and momenta, swaps both pairs of source labels and conjugates each detector by $X$. It switches the incident edge signs. This leaves the physical predictions and local recorded bit unchanged. In the balanced case both fields also admit constant translations along $s$. No absolute position of either signal enters a gate. The two channels share the same orientation convention. Giving them independent conventions would make the comparison ambiguous.

**Energy.** Take the positive form closure on smooth compactly supported states. The scalar shifts at fixed clocks commute and can be removed by phases in each joint $J,Z$ sector for a lower bound. Since $f(I-X)\ge0$, adding the oscillator bounds for clocks and fields gives
$$
 H\ \ge\ A/2+E_0,\qquad
 E_0=\tfrac12\mathrm{tr}|D|+\mathrm{tr}|D_\sigma|.
$$
Here $|D|=\sqrt{D^tD}$. Keep the $A/2$ overhead in all budgets. It has no effect on nongravitating probabilities. Its gravitational treatment matters in the second paper.

## 4. Initial state

Use the clock centre $x=\sum r_a/(LR)$, deviations $y_a=r_a-Rx$ orthogonal to the constant mode, $k=-i\epsilon\partial_x$ and slow time $\tau=t/T$. Then $x_a=x+\epsilon y_a/v$ and centre kinetic energy is $k^2/(64A)$. Start with $\epsilon^{-1/3}g(x/\epsilon^{2/3})$, where $g$ is an even real unit bump on $(-1,1)$. The mean clock momentum is zero. Its physical centre spread grows like $vT^{1/3}$.

Prepare all nonzero oscillator modes of clocks and fields in the uncoupled vacuum. Cut the relative clock wave smoothly to $`|y|<R/2`$ with no change on $`|y|<R/4`$, then normalize. This costs exponentially little in energy and norm and ensures all sites are in the early region. Start each occupied label in the ready state, each detector in $X=+1$ and each memory in zero. In the diagonal basis the signs form a coherent superposition with equal weights.

In the balanced case choose any common normalized momentum envelope supported on $|q_c|\le1/4$, with $q_c=\sum_a s_a P_{ca}$. These momenta commute with the dynamics. Their conjugate origins are unrestricted. In the unbalanced case no such momenta exist and omit their terms. Conditional on $q$ the energy expectation above $E_0$ is
$$
 A/2+16A+\sum_c q_c^2/(2L)+O(\epsilon^{2/3}).
$$
The potential at zero is $16$ and has bounded derivatives. The initial kinetic term scales as $\epsilon^{2/3}$. This proves the budget. In particular it charges the stored energy that launches the clocks. It does not supply an explanation of the special low-entropy preparation.

## 5. The moving clock and its record

Set all gates at $x$ and $\delta=0$. Work at fixed labels and $q$. The projection of the momentum shift onto the parallel direction cannot be removed within this fibre. It gives the second term of
$$
 V(x)=A U(x)+\sum_{c=1}^2{(q_c+h(x)m_c)^2\over 2L}.
$$
Omit the sum on a frustrated graph. Multiply the oscillator vacuum by $\exp[-i h(x)\sum_c j_c\cdot u_c^\perp]$ where $\perp$ excludes the parallel mode when present. This removes the transverse momentum shift. The resulting frozen ground vector $\phi(x)$ has $\langle\phi,\phi'\rangle=0$ and positive excitation gap at fixed graph. Its eigenvalue is $A/2+E_0+V$.

The classical ray $(X,K)$ starts at $(0,0)$ under $K^2/(64A)+V(X)$. The launch satisfies $U'(0)<0$ and $U(X)\le16(1-X)$ for $0\le X\le1$ by convexity there. Thus $\dot X\ge\sqrt X$ while rising from zero, and the ray reaches one by time two. For $X\ge1$ the shift cost is at most $(M+1/4)^2/L\le25A/16$. Energy conservation gives $\dot X\ge\sqrt{1-25/256}>0.94$. By time 12 every gate is past its final plateau with a strict margin.

At the first order in $\delta$ project the spin terms onto $\phi(x)$. Since $h=1$ throughout the support of $b$ the projected operator is

```math
 D_*(x)=\sum_{c,a}\big[f(x)(I-X_{ca})-b(x)d_{ca} Z_{ca}\big],\qquad
 d_{ca}=s_a(q_c+m_c)/L.
```

On a frustrated graph all $d_{ca}$ vanish. This projection is the entire difference between the two transmission mechanisms. It is the current left after all nonzero modes relax in the slow approximation. No dissipative relaxation is assumed.

Let $z(\tau)$ solve $`i\epsilon\dot z=\delta D_*(X(\tau))z`$. It is a product over spins. On a balanced graph $|d_{ca}|\ge3/(4L)$. For $3\le X\le4$ each $+X$ spin is stationary. Between 4 and 6 the unscaled gap is $2\sqrt{f^2+b^2d^2}$. Either $f$ or $b$ is one, so there is a fixed positive gap. The ground state rotates from $+X$ to $Z=\mathrm{sign}(d)$. From 6 onward the operator commutes with $Z$. On the frustrated graph the $+X$ spins never rotate.

The two-level error in amplitude on the rotating interval is $O(\epsilon/\delta)$. In a parallel instantaneous basis, remove the dynamical phases. The unwanted coefficient is the integral of a smooth bounded mixing coefficient times the desired coefficient times an exponential with phase derivative the gap times $\delta/\epsilon$. Both coefficients have bounded derivatives in this basis. Integration by parts gives the estimate. Compare [Jansen, Ruskai and Seiler](https://arxiv.org/abs/quant-ph/0603175).

## 6. Controlling the approximation

The spin equation is an output of the full dynamics. We adapt [SlowClock §4](../clock-control-2026-12-20/SlowClock.md) and [space-adiabatic perturbation theory](https://arxiv.org/abs/math-ph/0201055). Keep all transverse oscillators. Write $A_0(x)$ for the frozen operator with eigenvalue $\lambda$. Let $S$ denote the reduced inverse of $A_0-\lambda$, tensored with the spin identity and zero on the ground subspace.

On polynomial times Gaussian vectors,
$$
 H_d=k^2/(64A)+A_0+\epsilon B+\delta C+O(\epsilon^2+\epsilon\delta+\delta^2).
$$
Here $B$ differentiates the gate arguments by $y_a/v$ at zero $\delta$. Its compression vanishes by centring the relative clock vacuum. $C$ differentiates with respect to $\delta$ at common gates. Its compression is $`D_*`$. The remainder in vector norm follows from Taylor bounds by a fixed polynomial in $y$ and the momenta on these vectors. No operator norm estimate on the entire space is claimed.

Use the exact scalar packet $u$ propagated from the specified bump with generator $k^2/(64A)+V(x)$ in slow time with factor $i\epsilon$. Throughout a fixed slow interval the norm of $k^2 u$ is bounded by conservation of the generator norm. The sum of squared norms of $(x-X)u$ and $(k-K)u$ starts at $O(\epsilon^{2/3})$. Its derivative is bounded by a constant times itself by Cauchy–Schwarz, since the force is Lipschitz. Thus both norms remain $O(\epsilon^{1/3})$.

Suppress the constant phase $e^{-i\tau(A/2+E_0)/\epsilon}$. Use the trial vector
$$
 \phi u z+\epsilon S[(i/(32A))\phi'(ku)z-B\phi u z]-\delta S C\phi u z.
$$
The first kinetic commutator supplies the displayed term in $\phi'$. Applying $A_0-\lambda$ to the corrections cancels all first-order transverse residuals. The remaining projected first-order term is $`\delta\phi u [D_*(X)-D_*(x)]z`$, bounded by $O(\delta\epsilon^{1/3})$.

Undo the transverse phase. Each correction involves only finitely many oscillator levels, with fixed nonzero denominators. Two $x$ derivatives preserve polynomial times Gaussian bounds. Extra kinetic commutators give another $\epsilon$ and at most $k^2u$. Commuting through $ku$ costs $\epsilon V'$ and differentiating $z$ costs $\delta$ after the time factor. Hence the residual is $O(\delta\epsilon^{1/3}+\delta^2+\epsilon\delta+\epsilon^2)$. These manipulations on smooth vectors extend by growing smooth cutoffs in graph norm. Duhamel integration divides by $\epsilon$ on this interval. The initial corrections vanish or have norm $O(\epsilon+\delta)$, and so do the corrections at the end. The resulting amplitude error is $O(\epsilon^{1/6})$, the same order as the spin estimate.

At $\tau\ge12$ the probability that any clock is below 9 tends uniformly to zero by concentration and $x_a=x+\epsilon y_a/v$. The latch has finished on the complementary event. Each local product of the two predicted signs is $\mathrm{sign}(m_1m_2)$ since $s_a^2=1$. All estimates hold uniformly over the compact momentum box and the finite label set. The probability calculation uses commuting tests on the final labels and memories. Orthogonality of the labels removes interference between sign sectors for those tests. This does not replace the joint state by a classical mixture for other measurements. On a frustrated graph the limiting detectors are independent $+X$ states. Measuring each pair's parity gives independent fair bits even given all labels. This proves the contrast.

## 7. What the readers can get wrong

For a single occupied site, choose $s_o=1$. If the initial totals have support strictly inside $(-1,1)$, the signs are correct. But let $`1<q_1<2`$ with a strict margin from one while $|q_2|\le1/4$. The flow stays forward for this change with $L\ge2$, $A=1$, since the largest shift cost is at most $(9+25/16)/4<16$. The final first tally always reads positive. The second is correct. All readers agree with one another, yet the joint comparison is wrong half the time. For the wider preparation recheck the energy budget, which need not stay below 17.

A small trace-distance preparation error changes any event probability by at most that distance. For bounded perturbations of the physical generator the change in state norm is at most the integrated operator norm of the perturbation. These are finite-duration statements. Constant noise over increasing time can spoil the construction. For example a local memory flips under a stray Hamiltonian proportional to its Pauli $X$. A rotation angle of $\pi/2$ flips it with certainty even at arbitrarily small strength if one waits sufficiently long after the latch.

For any finite requested window one can approximate the laboratory by finite matrices as in [SlowClock §5](../clock-control-2026-12-20/SlowClock.md). Restrict the complete physical form to nested tensor products of local piecewise linear functions on growing boxes. Keep all spins. Smooth coefficients on compact sets give form convergence by interpolation. The resolvent applied to a vector is approximated by its form projection, hence converges strongly. Use a smooth high energy cutoff, continuous functions of the resolvent and a finite time net. Bound omitted probability by expected absolute energy divided by cutoff. This yields convergence on compact time intervals at fixed $T$. The spin tests are bounded. Each lab obeys the trace law by the identity representation. It still needs chosen dynamics and resources.

Related subjects include [autonomous clocks](https://arxiv.org/abs/1607.04591), [relative quantum information](https://arxiv.org/abs/quant-ph/0610030) and [redundant records in quantum environments](https://arxiv.org/abs/quant-ph/0505031). The paired bit in this paper comes from engineering a shared coupling. No claim of unique origin, priority, consciousness, or natural prevalence follows.
