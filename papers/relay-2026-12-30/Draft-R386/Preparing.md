# How long does it take to make the field a reader sees?

**Daniel John Murray · Bounded Observer · R386 · 29 December 2026 · Local research draft**

[Fields and access](../Draft-R384/Scale.md) · [Local readout](../Draft-R385/Local.md) · [Spin waves](../Draft-R383/Waves.md) · [Exchange preparation](../Draft-R382/Spin.md) · [Numerical checks](preparing.py) · [Output](preparing.txt)

Suppose two laboratories can make the same readings. Must they have spent the same time preparing the object under study? In two finite models the answer depends on the object and what the reader can measure. Both target states take time of order the side length to make from separate parts. One can be imitated much faster when the requirement is restricted to the readings of a weak instrument. For the other, even two signs in a single experiment retain evidence of the long preparation.

## 1. Which resource is measured?

Take the [R384](../Draft-R384/Scale.md) fields on an even periodic cubic graph of side $L$, $N=L^3$. Distances count edges. Let $\eta_i$ denote the alternating sign. The fast target is the normalized ground projector of

$$
 H_h=\sum_{\langle i,j\rangle}\mathbf S_i\cdot\mathbf S_j-h\sum_i\eta_i Z_i,
 \qquad S=512,\quad a=S(S+1),\quad 0\le h\le S/(64L^2).
$$

Its channel is $C_i=\eta_i X_i$. Write $u=(hN^2/S)^{1/4}$ and $\rho=\max(1,u)$, so $\rho/L\le64^{-1/4}$. The slow target is the equal-amplitude Dicke state of $N$ qubits at $Q=\sum_i Z_i=0$, under the sum of $I-\mathrm{SWAP}$ on bonds, with Pauli signs $Z_i$. Its channel is $C_i=\gamma Z_i/\sqrt{2c_N}$ for $c_N=N/(N-1)$ and $0<\gamma\le1$.

**Preparation.** The joint initial state including local work registers is a product over sites. Preparation can use time-dependent on-site and nearest-neighbour Hamiltonians, of aggregate bond norm at most a fixed $J_p>0$ per edge. Signals, randomness and feedback have to be local. Shared random instructions sampled differently on each trial, prior correlations, global postselection and instantaneous classical relays are excluded. Common deterministic schedules are allowed. Work registers may be discarded at the end. We count elapsed time $T_p$. The lower bounds allow arbitrarily large finite local registers. The upper bounds for fabrication use that freedom.

**Observation.** Return the medium alone. In the imitation problem we keep its Hamiltonian and channel fixed and change only its state at handoff. The tester starts independently. In one trial the tester has the [R384 budget](../Draft-R384/Scale.md), with no direct medium measurement. Its coupling is $\sum_i C_i\otimes B_i(t)$, $`\|B_i(t)\|\le\kappa/N`$ and duration at most $\tau L$, where $93<\kappa<94$ and $0.0004<\tau<0.000405$. Use total variation distance, the supremum of the absolute difference in event probabilities, for the final record. A simulator has to work for all permitted tests with a single state. The time for a later measuring apparatus is accounted for separately.

| Requirement | Fast target | Slow target |
|---|---|---|
| Trace distance at most $0.01$ from the target | $\Theta(L)$ | $\Theta(L)$ |
| Reproduce the weak tests to any fixed tolerance in $(0,10^{-7}]$ per trial | $\Theta(L)$ | A substitute exists in $O(L^{3/4})$ time for every fixed **positive** tolerance and sufficiently large $L$ |

The powers here refer to preparation. The fast lower bound in the second row needs just one scheduled local two-bit test, starting with independent sensors. It includes sensor coordination and readout within the observing budget. The slow upper bound holds even for arbitrary controllers of [R383 Volume](../Draft-R383/Volume.md). It preserves exact $Q=0$ at handoff and gives up the ground-state promise. It need not reproduce precision improving with size or an unlimited number of trials.

## 2. A consequence of locality

For a graph of maximum degree $d$ and bond bound $J$, the edge-path estimate of [R385, section 2](../Draft-R385/Local.md) gives a useful truncation. On-site terms can be removed by a product interaction picture. For a norm-one observable supported on $X$ and an operator $B$ at distance $\ell$ from $X$, the norm of their commutator after evolving the observable for time $t$ is bounded by

```math
 2|X|\|B\|\sum_{n\ge\ell}(4dJt)^n/n!
 \le 2|X|\|B\|\exp(vt-\ell),\qquad v=4edJ .
```

Indeed at most $d|X|$ edges can start a path and at most $2d$ meet each subsequent edge. Each commutator costs $2J$. The ordered time integrals give $t^n/n!$. This estimate also holds in reverse time. Delete the bonds crossing the boundary of a region containing the radius-$`r`$ neighbourhood of $X$. Duhamel comparison, with each deleted bond as $B$, bounds the change in the evolved observable by $`2|X|\,n_{\partial}Jt\exp(vt-r)`$ for $n_{\partial}$ deleted edges. The resulting observable is supported inside the region and still has norm at most one. We can use physical-site distance also on a refined graph whose links each move by at most one physical edge.

All graphs used below have at most a fixed multiple of $N$ vertices and edges, so the prefactor grows at most polynomially at linear times. If two bounded observables can be propagated backwards into disjoint regions with errors tending to zero, their connected correlation on the output of a product preparation tends to zero. This follows by approximating each Heisenberg observable separately and factoring their product in the input. The same reasoning applies with discarded registers, using identity there.

In particular, for observables a distance at least $0.24L$ apart, a nonvanishing connected correlation cannot be made in time $24eJ_p T_p\le0.005L$. Taking buffers of $\lfloor0.010L\rfloor$ suffices. The constants here are deliberately loose. Their role is to leave room for the test in section 5.

Conversely, in the unrestricted register model, **any** prescribed state can be supplied in $O(L)$ time. A central site prepares an arbitrary purification in local registers. Along a bounded-degree spanning tree of depth $O(L)$, it passes each subtree's bundle to the appropriate child by local swaps. At most a constant number of layers per depth is needed. An arbitrarily large bundle swap $U$ takes time $\pi/(2J_p)$ using generator $J_p U$ up to a global phase. This assumes large registers and unrestricted local programming. It does not provide an efficient cooling method.

## 3. Separated witnesses in the actual states

For the slow target, two separated Pauli $X$ readings have zero means and product expectation $N/[2(N-1)]$. Only strings with opposite signs at the two sites contribute to the overlap after the two flips. Trace distance $`\epsilon=\|\omega-\omega_{\rm target}\|_1/2`$ changes any norm-one expectation by at most $2\epsilon$. Hence at $\epsilon=0.01$ the correlation remains bounded away from zero.

For the fast state the mean square transverse spin per pair can decrease with $L$. We need observables whose norms remain at most one. Take two opposite slabs $A,B$ spanning the second and third axes, each of width $\lceil L/4\rceil$ along the first, one translated by $L/2$ from the other. For even $L\ge100$ their common size $M$ is at least $N/4$ and their distance at least $0.24L$.

Let $\Omega$ purify the target and use its expectations throughout this section. Put

```math
 P=\frac{s\rho}{N}\sum_i C_i,\qquad
 P_A=\frac{s\rho}{M}\sum_{i\in A}C_i,\quad
 F_A=\sin P_A,\qquad r=\|\sin P\,\Omega\|,
```

and similarly for $B$. Both means vanish by rotation of the field by $\pi$ about $Z$. The following two estimates from [R384, sections 2 and 4](../Draft-R384/Scale.md) are the key inputs.

* For real zero-sum coefficients $c$, $`\|(\sum_i c_i C_i)\Omega\|^2\le231L\sum_i c_i^2`$.
* With $Y_u=N^{-1/2}\sum_i Y_i$ and $m=N^{-1}\langle\sum_i\eta_i Z_i\rangle$, $`\sigma=\|Y_u\Omega\|\le8.61u/\sqrt N`$. Indeed the uniform $Y$ is the staggered mode with Laplacian eigenvalue 12. Its susceptibility is at most $1/12$, and its double commutator has expectation $hm$ since the exchange term commutes with total $Y$. The ground limit of [Waves, equation (2)](../Draft-R383/Waves.md) gives $\sigma\le(hS/12)^{1/4}/\sqrt2$. At zero field take the finite-temperature bound continuously to zero field before taking the ground limit.

Here $u$ in $Y_u$ labels the uniform component as in R384. For clarity we give the two ranges of the rotation estimate.

**Small selection, $u\le1/4$.** Set $s=0.003$. Write $`x=\|(\sum C_i)\Omega\|/(SN)`$ and $`z=\|(\sum\eta_i Z_i)\Omega\|^2/(SN)^2`$. The Casimir and commutator inequalities of R384 give $2x^2+z>0.98$ and $`z-x^2\le2\sqrt N\,\sigma x+0.001`$. Thus $3x^2+4.305x>0.979$, so $x>0.19$. Since $\rho=1$ and $`\|P\|\le1.536`$, concavity of sine on this interval yields $r\ge x\sin(1.536)>0.188$.

**Larger selection, $u>1/4$.** Set $s=0.014$. The magnetization estimate of [Waves, section 3](../Draft-R383/Waves.md) before its substitution of a particular field gives

```math
 m^2/a\ge1-\tfrac32\sqrt{13/a}\,(1+\sqrt2/u^2)>0.86^2 .
```

The two rotations $e^{\pm iP}\Omega$ have opposite $Y_u$ means of magnitude $m\sqrt N\sin(s\rho/N)$. The sum of their $Y_u$ norms is at most $2\sqrt{\sigma^2+S^2s^2\rho^2/N}$ by cancellation of the cross terms in the sum of squares. Their separation is $2r$. Subtract their means and use Cauchy–Schwarz as in [Turn, section 3](../Draft-R383/Turn.md). Since $\sin(s\rho/N)\ge0.99s\rho/N$,

$$
 r\ge\frac{0.86 S(0.99)s}{2\sqrt{8.61^2+S^2s^2}}>0.27 .
$$

Now the phases commute. Taylor's inequality gives $\sin^2P_A\ge\sin^2P+\sin(2P)(P_A-P)-(P_A-P)^2$. Average over all translates of $A$. The first-order term cancels exactly because the average of $P_A$ is $P$. The joint law of the staggered readings is translation invariant, using a spin half turn about $Y$ for a sublattice interchange. The first input above bounds $\langle(P_A-P)^2\rangle$ by $231L(s\rho)^2(1/M-1/N)$. Also $\langle(F_A-F_B)^2\rangle\le\langle(P_A-P_B)^2\rangle\le231L(s\rho)^2(2/M)$. Polarizing gives

$$
 \langle F_A F_B\rangle\ge r^2-7\cdot231(s\rho/L)^2>0.03
$$

in both ranges, since $(\rho/L)^2\le1/8$. At trace distance $0.01$, the connected correlation remains above $0.03-0.02-0.02^2=0.0096$. This proves the first row of the table. Direct observation of these bounded functions of the spins would already suffice for this obstruction. The weak port is a more restrictive experiment.

## 4. A two-sign test through the weak port

Keep the two slabs, now with $s=0.00005$ throughout. The bounds in section 3 give $r\ge24s$. In the small-selection case use $\sin(Ss)\ge0.99Ss$ and $x>0.19$. In the larger-selection case use the displayed lower bound on $r$ at this new value of $s$.

Prepare one control word in **each** slab, independently, in the equal superposition of all zeros and all ones. The next section includes the cost and the free evolution during this preparation. Simultaneously couple each control in the two slabs to its site by $-bZ_i^{\rm ctl} C_i$ for duration $t$, with

$$
 b=93/N,\qquad t=\frac{s\rho N}{2\cdot93M}.
$$

Let $K=H_h-E_0$ with ground energy $E_0$. Put

```math
 V_\pm=b\left(\sum_{i\in A}C_i\ \pm\sum_{i\in B}C_i\right),\qquad
 r_\pm=\tfrac12\|(e^{-it(K-V_\pm)}-e^{-it(K+V_\pm)})\Omega\| .
```

Read logical Pauli $Y$ on each word. These are the two reported signs $D_A,D_B$. The target has zero means because a spin half turn about $Z$ accompanied by both logical flips leaves the contact and state invariant and reverses each sign. For their product, $Y\otimes Y$ exchanges $00$ and $11$ with minus signs, and $01$ and $10$ with plus signs. Each word pair has amplitude $1/2$ before contact. Thus the mean product is half the difference of the real branch overlaps, in the order opposite minus same. Each overlap is $1-2r_\pm^2$. Hence

$$
 \mathbb E(D_A D_B)=r_+^2-r_-^2.
$$

For $V_-$ the contact pattern sums to zero. Duhamel comparison with free evolution gives

```math
 r_-\le t b\sqrt{231L\,2M}
 =s\sqrt{231}\,\frac{\rho}{L}\sqrt{\frac{N}{2M}}<7.60s.
```

For $V_+$ the integrated uniform part is exactly $P$. Apply the branch comparison from [R384, section 5](../Draft-R384/Scale.md) on $2M$ sites. The half-distance error is at most the individual branch bound. The first term is the preceding $`t b\sqrt{231L\,2M}`$. The second is

```math
 \sqrt{13a/3}\ b(2M)^{3/4}N^{-1/4}t^{3/2}
 =s\sqrt{13a/3}\sqrt{s/93}\,
  (\rho/L)^{3/2}(N/(2M))^{3/4}<0.277s.
```

Consequently $r_+>(24-7.60-0.277)s>16s$ and the connected correlation is greater than $190s^2=4.75\cdot10^{-7}$. The signal is small. It is independent of system size in this bound. If a preparation matches the joint output law to total variation $10^{-7}$, it must still give a connected correlation greater than $2.7\cdot10^{-7}$, by the same expectation comparison as in section 3. Matching only the product expectation would allow a spurious contribution from biased individual signs.

## 5. Accounting for the test's own propagation

This step is essential. If we let the field evolve for too long while assembling the sensors, it could build the very correlations we are using to test its past.

Start from a product of controls with a single $|+\rangle$ at each slab centre, all others zero. Use nearest-neighbour controlled NOT gates to grow the two words in parallel. Along each coordinate start one outward front and then the opposite front one layer later so that the two gates at the centre never coincide. A line of length $l$ takes at most $l/2+1$ layers. Grow one axis at a time, with parallel lines along the next axis. At most $L+\lceil L/4\rceil/2+3\le1.16L$ layers suffice for $L\ge100$. Each layer takes $\delta=\pi/(2\cdot700000)$. Generator $`700000\,U`$ gives $-iU$ for a controlled NOT or swap $U$, with irrelevant common phase. The overall bond norm including the field is below $10^6$. Free evolution leaves the specified target invariant.

After contact, turn off the coupling. Reverse the two encodings, and move one decoded control to the other by a spare rail of local registers in at most $L$ additional swap layers. The two signs can now be read at the same site. No free spatial aggregation is needed. Even allowing $4L$ gate layers in all, $4L\delta+t<0.0004L$. Because all postcontact gates are on the apparatus, the two logical signs **at the end of contact** have exactly the final output law. We can bound their earlier causal regions without charging the later transport against the separation of the slabs.

### A sharper propagation bound for the spin field

The coarse bond norm for spin $512$ would make the estimate uninformative. Embed each spin into the symmetric subspace of $2S$ virtual spins of magnitude $1/2$. The physical components are the sums of the constituent Pauli matrices divided by two. On the symmetric space, the normalized equal words with $j$ up spins have $Z$ eigenvalue $j-S$ and raising coefficient $\sqrt{(2S-j)(j+1)}$, giving exactly the spin matrices. A physical exchange bond thus lifts to a sum over all pairs across the edge of

```math
 \tfrac14\boldsymbol{\sigma}_a\cdot\boldsymbol{\sigma}_b
 =\tfrac12\mathrm{SWAP}_{ab}-\tfrac14 I .
```

Drop the scalar. During contact add one edge per constituent to the site's sensor, of norm $b/2\le1/2$. The selecting field acts on single constituents. The maximum degree is at most $12S+1$ and every edge has norm at most $1/2$. Section 2 gives a propagation exponent per unit time of

$$
 v_s=2e(12S+1)<33408.
$$

The full lift preserves each symmetric subspace, as does a cut through whole physical sites. Compression by the product of the site isometries keeps support and cannot increase operator norm. This computational representation requires no actual splitting of a physical spin.

### Separating the two past regions

Propagate each logical sign backwards through successive intervals.

1. Through the contact, $v_s t<0.01271L$. Truncate to an added physical radius $\lfloor0.016L\rfloor$.
2. Through the setup, the apparatus gates and the free field commute. The gates stay within their slabs and cannot enlarge the truncated support into the opposite slab. For the free field $v_s(1.16L\delta)<0.087L$. Truncate to a further $\lfloor0.091L\rfloor$.
3. Through the preparation, if $24eJ_p T_p\le0.005L$, truncate to a further $\lfloor0.010L\rfloor$ on the physical graph.

The sum of radii is at most $0.117L$ on each side. The separation is at least $0.24L$. Each truncation error is polynomial in $L$ times an exponentially decreasing factor. The inputs to the two regions are independent. Section 2 forces connected correlation tending to zero, in conflict with section 4. Hence any preparation that matches even this two-sign weak experiment to the stated tolerance takes $\Omega(L)$ time. All constants are uniform in the allowed $h$. The test uses the full budget of available sites in the sense that it allows $N$ simultaneous contacts, though only $2M$ are actually used.

The proof uses the scheduled controller class. It does not require a synchronized signal travelling between slabs during the test. The schedule itself is a supplied resource. If clocks with unbounded on-site resources are allowed, the finite Fourier construction of [R385, section 5](../Draft-R385/Local.md) also implements this comparison. Give each gate pulse integral one on its layer with linear ramps of width $0.02\delta$ at each end, multiplying $(\pi/2)U$. Its peak generator norm is $700000/0.98$, within the bond cap including the field. Ramp the sensing pulses as in R385 over width $10^{-16}$, changing either input vector by at most $93S\cdot10^{-16}$. For each finite size choose a clock period longer than the schedule and enough Fourier modes for additional vector error below $10^{-9}$, using the finite sum of pulse Lipschitz constants times their generator norms. The free-clock comparison holds uniformly over medium inputs, so the same lower bound follows by the triangle inequality with this extra error on both laws. This version spends aligned clock phases and large local bandwidth. It does not solve a single-trigger timing problem.

## 6. A quicker substitute for the slow field

Take $q=\lfloor L^{1/4}\rfloor$ intervals per axis of even lengths, partitioning $L/2$ as equally as possible and doubling. There are $k=q^3$ blocks. Make in each block the maximally mixed state on strings with exactly half of its signs positive and half negative. The product $\omega$ has exact total sign zero. A centre can sample each block's string locally, then distribute its disjoint parts in parallel down trees as in section 2. The largest side is $O(L^{3/4})$. This uses no shared randomness between blocks.

If total sign must be conserved during setup, begin with balanced deterministic strings. Each centre selects a uniform permutation of positions and distributes its swap schedule to local work registers. Any permutation in a three-dimensional rectangular block of largest side $l$ can be routed in $O(l)$ parallel nearest-neighbour swap layers. Here is one construction.

* In a line use alternating even and odd adjacent comparison passes on destination labels. To see the linear bound, threshold the labels at any cut. Zeros move left through ones when possible. Number the zeros from the left. Once zero $j-1$ is moving every layer or has stopped in its final position, zero $j$ needs at most two further layers to move every layer or settle. An adjacent predecessor moving left frees the needed bond for the next layer. The first zero starts within two layers unless settled. Thus $3l$ layers suffice for every threshold, hence for the labels. The swaps can be planned before touching the signs.
* In higher dimension make a bipartite multigraph between source and destination slices perpendicular to the first axis, one edge per item. Its degree on both sides equals the size of a slice. Such a regular graph decomposes into perfect matchings, since the edges from any source subset require at least as many neighbours, and removing one perfect matching leaves a regular graph. Assign one within-slice position per matching. Permute within source slices to those positions, along the first-axis lines to the destination slices, then within the destination slices to the required positions. This uses two recursions in parallel slices and one line routing, still linear in $l$ in fixed dimension.

The swaps on the medium preserve $Q$ even during their continuous implementation. The large local schedules and registers are again supplied. This procedure does not prepare the Dicke superposition.

To prove the observational claim, let $b_j$ be the number of sites of block $j$. Since $\binom{b_j}{b_j/2}\ge2^{b_j}/(b_j+1)$,

$$
 \omega\le e^D I/2^N,\qquad D=\sum_j\log(b_j+1)\le k\log(N+1)=o(L).
$$

This operator bound survives every free unitary evolution. Under the normalized trace, any $Z(c)=\sum_i c_i Z_i$ with $\sum c_i^2=1$ and real coefficients has tails $\Pr(|Z(c)|\ge x)\le2e^{-x^2/2}$. Indeed its exponential moment is $\prod_i\cosh(\lambda c_i)\le e^{\lambda^2/2}$ and one optimizes the two signs of $\lambda$. Under the freely evolved substitute, integrate the tail bound $\min(1,2e^{D-y/2})$ for the squared observable to get

$$
 \langle Z(c)^2\rangle\le 2(1+\log 2+D).
$$

The channel Gram matrix of free second moments therefore has norm at most $1+\log 2+D$ at every time. For the Dicke state it is at most $1/2$, from the distinct-site $Z$ correlation $-1/(N-1)$. The free comparison of [Volume, section 1](../Draft-R383/Volume.md) uses only these bounds on the free trajectory, so stationarity of the substitute is unnecessary. On each input, use Duhamel with its own free medium and the common free controller. The square root of each output probability changes from the common free-controller value by at most the square root of the Gram bound times

```math
 \int_0^T \left(\sum_i\|B_i(t)\|^2\right)^{1/2}dt
 \le\kappa\tau/\sqrt L .
```

By two triangle inequalities the total variation distance between the substitute and Dicke output laws is at most

$$
 \frac{2\kappa\tau}{\sqrt L}
 \left(\sqrt{1+\log 2+D}+\frac1{\sqrt2}\right)=o(1).
$$

This holds uniformly over testers in the specified class for one trial. The convergence bound can be extremely slow. An instrument measuring the energy, using a stronger interaction or pooling enough trials need not be fooled. The substitute is not in general stationary. Its local sign balance and the weak channel hide how much of the target state has not been prepared.

## 7. Scope

The difference between the two media is operational. The fast preparation leaves a spatial correlation that even a restricted experiment can expose. The slow preparation has long-range order in observables outside the allowed sign channel, yet within that channel a much cheaper state suffices asymptotically. Both results depend on the prepared models, the observation budget, the supplied graph and the definition of preparation. Neither gives the origin of that graph or establishes a common physical law for nature.

The [accompanying program](preparing.py) checks constants, gate schedules, the logical sign identity and sample block budgets. The many-body estimates and the asymptotic arguments are written proofs for review. No large spin field is diagonalized and no laboratory result is reported.

