[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Comparison/Retention.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How long can two passive rails keep a comparison readable?

[Arm identity](../../collection/Inside-Comparison/Arms.lean) · [Neutral sources](../Inside-Cycles/Probe.md) · [Swap construction](Carrier.md) · [Control tests](Control.md) · [Reset accounting](../Inside-Cycles/Thermal.md) · [Calculation](../../collection/Inside-Comparison/retention.py) · [Results](../../collection/Inside-Comparison/retention.txt)

The comparison can wait for a reader. In one finite example **any first read between times 50 and 200** has a blank probability below 0.0000051 for all sizes from 2 through 4. After a nonblank read, the chance that **any** of a finite sequence of ideal repeat reads disagrees or goes blank before time 200 is below 0.0031. At time 250.125 the same model with sizes 4 and 4 is already about 80% blank if left alone.

The result concerns an actively prepared blank and a time-independent, passive Hamiltonian. The device does not need to switch the interaction off. A construction below starts it in ordinary matched singlets with **no preparation filter** and can store the answer at the entrance as the wave travels away. Repeat reads use additional ideal measuring operations and confirm the same sample. They cannot supply fresh independent samples.

## 1. The finite instrument

Use the two independently neutral sources of the [exchange identity](../../collection/Inside-Cycles/Cycle.lean) with $n,m\ge2$. In their neutral sectors the source operators act as $1/n$ and $1/m$ times identity. Assume they drive the first links with the same strength $g>0$ and that every subsequent link has strength $g$. Measure time in units of $\hbar/g$. The pointer has a single blank $|b\rangle$ and two length-$`L`$ arms. Put

```math
q=n^{-2}+m^{-2},\qquad
|c\rangle=\frac{n^{-1}|+\rangle+m^{-1}|-\rangle}{\sqrt q},
\qquad 0<q\le 1/2 .
```

With $A$ the open path on sites $1,\ldots,L$ with unit nearest-neighbour hopping and zero diagonal, the reduced dimensionless Hamiltonian is

$$
H=0\oplus(I_2\otimes A)+\sqrt q\left(|c,1\rangle\langle b|+|b\rangle\langle c,1|\right).
$$

The source factors remain untouched, including correlations with any reference. The matched arms leave the direction orthogonal to $c$ empty by [Compare.silent](../../collection/Inside-Comparison/Arms.lean). Starting at $b$, write

```math
|\psi(t)\rangle=a(t)|b\rangle+|c\rangle\otimes\phi(t),
\qquad i a'=\sqrt q\,\phi_1,\qquad i\phi'=A\phi+\sqrt q\,a|1\rangle .
```

Thus $|a|^2$ is the entire failure probability for obtaining a ready pointer. Conditional on ready, its arm state is exactly $|c\rangle$ at every time with nonzero yield. In the original basis $P(+\mid\mathrm{ready})=m^2/(n^2+m^2)$. Any fixed two-arm basis is allowed, including the sum and difference basis. This remains true after averaging unknown first-read times for a fixed pair of sizes. Mixing different pairs before conditioning can bias their weights by their yields.

The measurement distinguishes blank and the two arms **without resolving position**. In a literal spatial chain this calls for access to a distributed observable. An alternative encoding uses one arm register and a position register with a dedicated blank. A detector covering only the first site does not implement this readout. These are assumptions about control and encoding.

### A stationary local copy at the junction

One can leave the moving wave alone and read a three-state register at the junction. Add a register initially in $|0\rangle$, with orthogonal labels $0,+,-$. Let $V_u$ exchange $0$ and $u$ for $u=+,-$. Replace each first forward link by the same link tensored with $V_u$ and use its adjoint on the reverse link. All onward hoppings are unchanged. This is a single time-independent Hamiltonian. Indeed, for $P_u=|u\rangle\langle u|\otimes I_L$ on the ready space,

$$
W=|b\rangle\langle b|\otimes I+\sum_{u=+,-}P_u\otimes V_u,
\qquad H_{\mathrm{copy}}=W(H\otimes I)W^\dagger .
$$

Every occupied arm carries its own orthogonal junction label at all times. A return through that first link reverses the write. The isometry $v\mapsto W(v\otimes|0\rangle)$ intertwines both Hamiltonians and also intertwines the original arm projectors with the junction-label projectors on its range. Therefore **all** the direct-arm probabilities and repeat-read bounds below transfer exactly to reads of this small register. The cost is an extra prepared register and a joint interaction at each entrance. The source identities still hold. No system controls $W$ as a separate pulse.

This copy selects the recorded basis. Ignoring the register destroys the interference between the arms, so one cannot claim both an unread orthogonal sign copy and intact arm interference. For a different fixed basis, one may couple the register to the corresponding superpositions of first sites instead, requiring that extra control.

### A two-pair cell removes the long-chain preparation filter

The [swap-only path](Carrier.md) gives a small interaction support but its stated initial filter becomes expensive with length. Allow a local singlet projector on each cell as well as a swap. Use a known apparatus dimension $d\ge2$ independent of the source sizes. In each cell put two matched singlets $|0\rangle$ on slots $12$ and $34$ (carrier, conjugate, carrier, conjugate). Let $S$ exchange carriers $1,3$ and $P$ project $12$ onto its singlet. Define

$$
w=\sqrt{1-d^{-2}},\qquad |1\rangle=(S|0\rangle-|0\rangle/d)/w,
\qquad C=(I-P)SP/w .
$$

The contraction $PS|0\rangle=|0\rangle/d$ gives orthonormal neutral states. On this span $C=|1\rangle\langle0|$ and $C^\dagger=|0\rangle\langle1|$. Indeed $P|1\rangle=0$ and $S|1\rangle=w|0\rangle-|1\rangle/d$. Each operator touches only slots $1,2,3$.

Use one cell for each of $b$ and the $2L$ arm sites. Count a $1$ as occupied on every arm site, and **a zero as occupied at the blank**. The product of all matched singlets therefore has exactly one logical excitation, at $b$. The entrance links use pair creation and removal, while onward links transfer the excitation. Writing $G_+=G_n,G_-=G_m$ for the two source operators, take

$$
\frac{H_{\rm cells}}g=
\sum_{u=+,-}G_u(C_{u,1}C_b+C_b^\dagger C_{u,1}^\dagger)
+\sum_{u=+,-}\sum_{j=1}^{L-1}
(C_{u,j+1} C_{u,j}^\dagger+C_{u,j} C_{u,j+1}^\dagger).
$$

Both entrance terms preserve the logical excitation count because of the reversed convention at $b$. On the one-excitation subspace the matrix is exactly $H$. These internal transitions create no carriers and conserve each cell's neutrality. There is no filter or discarded branch. The apparatus uses $2(2L+1)$ pairs, hence 962 at $L=240$, plus four pairs across the sources. The trade is joint terms acting on up to six slots along the arms and nine at an entrance. Omitting the two factors $1/w$ per hop merely rescales time by $w^2$ when all cells use the same $d$.

For a local sign record add two more cells initialized to zero and multiply the entrance term for arm $u$ by $C+C^\dagger$ on its own extra cell. The copy labels are now $00,10,01$. The fourth label $11$ is never reached because every return undoes the corresponding flip. This realizes the same intertwining on the initialized subspace. Two singlet tests at the junction suffice for a read without resolving position. The device uses four additional pairs and entrance terms of support at most twelve slots. These support counts assume the specified products can act simultaneously. They do not supply a hardware realization. The full two-cell logical register has dimension four, so its unrestricted logical thermal reference adds $k_B\Theta\ln4$ in the accounting of section 5.

## 2. A continuous-time guarantee, including repeat reads

Suppose $|a(t)|\le B_0(t)$ and $|a'(t)|\le B_1(t)$ on $[t_0,T]$, with $B_0$ decreasing and $B_0(t_0)<1$. Define

```math
\epsilon=B_0(t_0)^2,\qquad
R=\int_{t_0}^T\left(\sqrt q\, B_0(t)+B_1(t)\right)\,dt .
```

At every first-read time in the interval the yield is at least $1-\epsilon$. Conditional on either possible ready outcome, at any finite number of subsequent read times through $T$ the probability of at least one different result, including blank, is at most

$$
\boxed{\displaystyle R^2/(1-\epsilon).}
$$

**Proof.** Take a first outcome $u$ in the chosen orthonormal arm basis at time $t_1$. Use ideal projective measurements preserving the full position subspace of each outcome. Up to phase the post-measurement vector is $`|u\rangle\otimes\phi(t_1)/\|\phi(t_1)\|`$. Compare its evolution to the deliberately unnormalized path

```math
z(t)=|u\rangle\otimes\phi(t)/\|\phi(t_1)\| .
```

Its Schrödinger residual has one term $`\sqrt q\,a|u,1\rangle`$ and another $`-\langle c|u\rangle\sqrt q\,\phi_1 |b\rangle`$, both divided by the same initial norm. Its norm is bounded by $`(\sqrt q\, |a|+|a'|)/\sqrt{1-\epsilon}`$. Represent each repeat by an isometry copying the three orthogonal results to a new register. Leave earlier registers untouched. The comparison path always copies $u$. Each copy preserves the norm of the difference between the two paths. Between copies unitary propagation increases that difference by at most the time integral of the residual, by variation of constants. The final difference is at most $R/\sqrt{1-\epsilon}$. Projection onto histories with any failure annihilates the comparison path. Squaring proves the claim. The argument also covers intervals chosen along the all-agree branch. ∎

Position measurements, losses, nonideal gates and uncontrolled disturbances are outside this bound. The passive Hamiltonian supplies a coherent record before the first read. Classical history registers enter only in the repeat-read test.

## 3. Explicit envelopes for a finite chain

Only the blank and the $L$ positions in direction $c$ take part before reading. The first hopping is $\sqrt q$ and the rest are one. The corresponding semi-infinite decay problem is classical work by [Longhi, equations 1, 7 and 11](https://arxiv.org/pdf/quant-ph/0611164). We use it as an auxiliary calculation and bound the error of removing the far end. No Markov or pure exponential approximation is needed.

Define

$$
\gamma=\frac{q}{\sqrt{1-q}},\qquad Z=\frac{2-q}{2(1-q)},\qquad
K=2(L+1),\qquad
\delta=\frac{4\exp(2T\sinh s-Ks)}{1-e^{-s}}\quad(s>0).
$$

For $k=0,1$ use coefficients $d_0=(2,1/4)$ and $d_1=(4,5/2,1/4)$ indexed from zero. Set

$$
F_k(t)=\frac{q}{\pi(2-q)^2}
\sum_j d_{kj}\frac{\Gamma(j+3/2)}{t^{j+3/2}},
\qquad
B_k(t)=Z\gamma^k e^{-\gamma t}+F_k(t)+(2e^s)^k\delta .
$$

Then $|a^{(k)}(t)-Z(-\gamma)^k e^{-\gamma t}|\le F_k(t)+(2e^s)^k\delta$ for $`0<t\le T`$. In particular these $B_k$ suffice in section 2.

### Semi-infinite term

The tail resolvent at its endpoint solves $h=1/(z-h)$, with $h\sim1/z$ at infinity. The blank resolvent is $1/(z-qh)$. Taking the negative imaginary boundary value divided by $\pi$ gives the spectral density

```math
f(x)=\frac{q\sqrt{4-x^2}}{2\pi((1-q)x^2+q^2)},\quad -2<x<2.
```

There are no outside poles since $|h|\le1$ there. The resolvent is regular up to finite boundary values, with square-root behaviour at the edges. Equivalently, integrating the resolvent around the cut gives $`a_\infty(t)=\int_{-2}^2 f(x)e^{-itx}\,dx`$.

Continue the density from the real interval into the lower vertical strip between the endpoints, choosing the square root positive on the interval. Deform the integral to the two downward edges and a bottom segment at depth tending to infinity. The bottom contribution vanishes for $t>0$. The clockwise residue at $-i\gamma$ gives $Z e^{-\gamma t}$, or $Z(-\gamma)^k e^{-\gamma t}$ after inserting $(-iz)^k$. On each edge $z=\pm2-iy$, $y\ge0$,

```math
|z^2+\gamma^2|^2=(4+\gamma^2)^2+(8-2\gamma^2)y^2+y^4,\qquad
|\sqrt{4-z^2}|\le\sqrt y\,(2+y/4).
```

The full denominator factor $|(1-q)z^2+q^2|$ is therefore at least $(2-q)^2$. Since $|z|\le2+y$, summing the two edge integrals and integrating each power of $y$ against $e^{-ty}$ gives $F_k$. This bounds the entire algebraic tail, even when it dominates the exponential.

### Finite end correction

Both chains have spectra in $[-2,2]$ by the row sum bound. All blank moments of degree below $K$ agree. A walk must take at least $L+1$ steps out and the same number back to detect the missing site. Expand $e^{-it(w+w^{-1})}$ in Laurent powers. Symmetry pairs coefficients of $w^j$ and $w^{-j}$ into twice the degree-$`j`$ Chebyshev polynomial at $x/2$ for $x=w+w^{-1}$ on the unit circle. On $|w|=e^s$ the positive coefficient of index $j$ has modulus at most $\exp(2T\sinh s-js)$. Each Chebyshev expectation differs by at most two. Summing the unmatched terms starting at $K$ gives $\delta$. For a derivative multiply the expansion by $-ix$. The moments now agree only through index $K-2$ and the difference of expectations is bounded by four. This gives $2e^s\delta$. ∎

## 4. Size, duration and an observed failure of the approximation

For any fixed $s>0$ an amplitude tolerance $`\delta_*`$ for the finite end is achieved by

```math
L+1\ \ge\ T\,\frac{\sinh s}{s}
+\frac{1}{2s}\log\frac{4}{(1-e^{-s})\delta_*}.
```

For repeat reads take $`\delta_*`$ of order $1/T$ or smaller so the residual integral stays controlled. Two rails of linear length in the desired horizon suffice. This is an upper cost for a particular architecture. No minimality is claimed. At fixed target first-read error and negligible end correction, weak coupling takes time of order $1/q$. Indeed, setting $t=u/q$ for fixed $u>0$ makes the limiting amplitude $e^{-u}$ by the envelope. If both sizes can grow without bound there is no size-independent first-read deadline, since $`\|\psi(t)-b\|\le t\|Hb\|=t\sqrt q`$.

For $L=240$, $T=200$ and $s=\log 2$ the two guarantees below are uniform. There are 481 pointer basis states in this representation.

| Size promise | First read | Blank probability at most | Any repeat fails, conditional on ready |
|---|---|---:|---:|
| Both sizes 2 through 4 | $[50,200]$ | 0.0000051 | 0.0031 |
| At least one size 2 through 4, other arbitrary $\ge2$ | $[100,200]$ | 0.0000062 | 0.0010 |

For $q\in[q_-,q_+]$, upper-bound $Z$, $\sqrt q$ and the edge prefactor at $q_+$ and lower-bound $\gamma$ at $q_-$. The combined integrated pole contribution to $R$ is bounded by $Z(q_+)(1+\sqrt{(1-q_-)/q_-})e^{-\gamma(q_-)t_0}$. Integrate each remaining power explicitly. The rows use $q_-=1/8,1/16$ respectively and $q_+=1/2$. Bounds are rounded outward.

Run `python3 retention.py` with NumPy and SciPy for the [output](../../collection/Inside-Comparison/retention.txt). The simulation checks the full two-pair cell for $d=2,3,4$ and the junction copy at small length. It diagonalizes all 481 logical pointer states directly, checks the amplitude and derivative against the analytic envelopes on a grid and propagates the projected state through 16 repeat reads. For $(n,m)=(2,3)$ the sampled maximum blank probability on $[50,200]$ was $4.36\times10^{-8}$. Left undisturbed, the blank probability rose to 0.502 near time 247.25. For $(4,4)$ it reached 0.805 near 250.125. These are numerical echoes beyond the guaranteed interval. The interval proof covers unsampled times as well.

## 5. What a closed apparatus must supply

**No permanent autonomous change in finite dimension.** Given any time step longer than the proposed writing delay, partition the torus of relative eigenphases into arbitrarily small boxes. Two integer multiples of the step lie in the same box. At their positive difference the propagator is arbitrarily close to a scalar identity. Thus a fixed readout must return arbitrarily close to its initially blank statistics at arbitrarily late times. This is [quantum recurrence](https://arxiv.org/abs/1306.3925). It holds when all finite controllers and readers are included in the closed unitary dynamics. A conserved record prepared already written can persist indefinitely.

**Required energy spread in the preparation.** Let $p_j$ be the initial blank's weights on distinct energies in the reduced pointer Hamiltonian. Then $a(t)=\sum_j p_j e^{-itE_j}$. The triangular average of $|a|^2$ on $[-T,T]$ has nonnegative cross terms after integration, since the Fourier transform of the normalized triangle is a squared sinc. If the blank probability is bounded by $\epsilon$ on $[t_0,T]$, then

```math
\frac{1}{L+1}\le\sum_j p_j^2
\le\frac{2}{T}\int_0^T(1-t/T)|a(t)|^2\,dt
\le 1-(1-\epsilon)(1-t_0/T)^2=:C .
```

In particular the entropy in bits of the energy-dephased pure blank is at least $-\log_2 C$ by Jensen's inequality. This lower bound counts distinct occupied energies. Degeneracies cannot buy this particular resource.

For a thermal reference $\sigma$ of the same pointer Hamiltonian at temperature $\Theta>0$, the initial excess free energy is $k_B\Theta\ln 2$ times the relative entropy in bits to $\sigma$. Energy dephasing splits that relative entropy into the entropy gain just bounded plus the remaining dephased relative entropy, by expanding the traces. In this encoding the pure blank has zero mean energy and the exact excess is $`k_B\Theta\ln\mathrm{tr}\,\exp[-gH/(k_B\Theta)]`$. Using the full three-state junction register and its joint Gibbs reference adds exactly $k_B\Theta\ln3$ because the conjugation triples the spectrum's multiplicity. Restricting the reference to the initialized invariant subspace instead would omit that preparation cost.

This is a preparation ledger relative to a chosen thermal reference. Unitary propagation preserves the excess. No heat per unit of holding time follows. A repeated-use budget must include the blank supply, the readers, their correlations, any discharged wave and [which copies must survive reset](../Inside-Cycles/Thermal.md).

The comparison is therefore legible for a specified duration without a stop pulse. Deriving the matched interactions, preparing the blank and implementing a position-preserving read inside a given physical system remain separate tasks. Only the arm identity is linked to a Lean proof here. The retention estimates are analytic, with numerical checks.
