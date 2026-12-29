# Does the cheapest stationary calibration choose the motion?

**Daniel John Murray · Bounded Observer · R392 · Written result and synthetic checks**

[Calculation](selection.py) · [Output](selection.txt) · [Previous calibration problem](../Draft-R391/Rigidity.md) · [Hidden orientations](../Draft-R391/Sectors.md)

An observer asks two questions in both orders, with the same wait between them. How much energy above equilibrium must the observer's stationary calibration store to see a difference?

There is a sharp answer in a finite quantum model. **Minimizing the stored free energy at fixed directional response forces one two-level rotation**, up to a thermally occupied spectator. This starts without an assigned spin, probe angle, Hamiltonian spectrum or upper dimension. A commuting reader requires strictly more stored free energy. At a perfect quarter turn its exact minimum is attained by a four-level device.

The two devices can nevertheless agree on every history sampled at whole ticks, use the same number of fresh recording bits and have the same mean driven energy change per cycle. A half tick distinguishes them. Minimizing the initial investment is a substantive physical premise, different from minimizing the cost per use after many uses.

## 1. What is priced

Use units with $\hbar=k_B=1$. On a finite system let $H$ generate all free waits. Include persistent hardware in this system. Fix an external inverse temperature $\beta>0$, the reference $`\tau=e^{-\beta H}/\mathrm{Tr}\, e^{-\beta H}`$ and a faithful stationary calibration state $\rho$. Price the calibration by

$$
C=D(\rho\Vert\tau)=\beta\big[F_\beta(\rho)-F_\beta(\tau)\big],
\qquad F_\beta(\rho)=\mathrm{Tr}(\rho H)-\beta^{-1}S(\rho).
$$

The identity follows by inserting $\log\tau$. Logs are natural. This is the excess free energy of a state at a fixed Hamiltonian, expressed in thermal units. No assumption that arbitrary state formation is reversibly achievable in one shot is needed.

Let each binary probe be repeatable and preserve $\rho$ when its answer is ignored. As in [R391](../Draft-R391/Rigidity.md), repeatability puts the two conditional states in orthogonal unit-probability subspaces. Their sum is faithful, so those subspaces are complementary, the effects are projections, and the conditional states including their probabilities are $P_s\rho=\rho P_s$. Write the two Hermitian signs as $X,Z$. In particular $[\rho,X]=[\rho,Z]=[\rho,H]=0$. No relation between $X$ and $Z$ is imposed.

For $t>0$ let $Q(t)=e^{itH}Qe^{-itH}$. The mean product of signs in the schedule $P$, wait $t$, $Q$ is $`K_{PQ}(t)=\mathrm{Tr}\,\rho P Q(t)`$. Define

$$
A=\frac{K_{XZ}(t)-K_{ZX}(t)}{2},\qquad b=|A|,\qquad v=\arcsin b,\qquad a=\frac{\beta}{2t}.
$$

Choosing the two schedules uniformly and reversing the product for the second gives one bounded score with mean $A$. The question is about a stationary source, including hidden degrees of freedom. A reset that merely returns the same visible marginals need not meet the assumptions.

## 2. A spectral identity

Choose a common eigenbasis of $\rho,H$, with populations $p_i$, energies $E_i$ and reference populations $u_i$. For either sign $Q$ form two probability tables

$$
w_{ij}=p_i|Q_{ij}|^2,\qquad w^0_{ij}=\frac{u_i+u_j}{2}|Q_{ij}|^2 .
$$

Both are symmetric, since a nonzero $Q_{ij}$ requires $p_i=p_j$. Row and column norm one of $Q$ supplies normalization. Then

```math
\boxed{ C=D_{\rm KL}(w\Vert w^0)+
  \sum_{ij}w_{ij}\log\cosh\!\left(\frac{\beta(E_i-E_j)}2\right). }
```

Indeed $C=\sum w_{ij}\log[p_i/\sqrt{u_i u_j}]$ by symmetry and the row sums. Split the logarithm at $(u_i+u_j)/2$. This also shows that aggregating the two tables into distributions of absolute energy gaps gives a lower bound by the log-sum inequality. The weights for $\rho$ occur in the cosine expansion of $K_{QQ}$. The weights for $\tau$ occur in its thermal counterpart **if** the probe there uses the projective Lüders update. A calibration guarantee at $\rho$ alone does not imply that extra condition.

## 3. The sharp price and equality

**Theorem.** For arbitrary finite dimension,

```math
\boxed{C\ \ge\ \log\cosh\!\left(\frac{\beta}{2t}\arcsin |A|\right).}
```

For $b>0$, equality holds precisely up to unitary identification in the following form. Here $`s=\mathrm{sign}\, A`$, $\omega=v/t$, $Y=iXZ$ on the two-level factor and $B$ is any spectator Hamiltonian.

```math
X=\sigma_x\otimes I,\qquad Z=\sigma_z\otimes I,\qquad
H=-s\frac{\omega}{2}\sigma_y\otimes I+I\otimes B,\qquad
\rho=\frac I2\otimes\frac{e^{-\beta B}}{\mathrm{Tr}\,e^{-\beta B}} .
```

**Proof.** Put $L=(Z+i sX)/\sqrt2$, using $s=1$ at zero. On ordered pairs give the signed variable $r=t(E_j-E_i)$ the probabilities $\nu_{ij}=p_i|L_{ij}|^2$. These sum to one because the symmetrization of $\nu$ is the average of the two $w$ tables for $X,Z$. Expanding the cross terms gives

$$
\mathbb E_\nu\sin r=b,\qquad
C\ge\mathbb E_\nu\log\cosh(a r).
$$

For the first equality use $`|L_{ij}|^2=(|X_{ij}|^2+|Z_{ij}|^2)/2-s\,\mathrm{Im}(X_{ij}\overline{Z_{ij}})`$. The second follows by averaging the two spectral identities and dropping their relative entropies.

Write $f(y)=\log\cosh(a y)$. It is strictly convex, even and strictly increasing for positive $y$. Thus $g(x)=f(\arcsin x)$ is strictly convex on $[-1,1]$, by convexity of the arcsine on the positive half and even reflection with zero central slope. Since $|\arcsin(\sin r)|\le |r|$, Jensen gives $\mathbb E f(r)\ge \mathbb E g(\sin r)\ge g(b)$. Equality forces $r=v$ on every occupied pair of $L$, including at $b=1$. Faithfulness then gives $[H,L]=-\omega L$ as an operator identity.

Taking Hermitian parts yields $i[H,Z]=s\omega X$ and $i[H,X]=-s\omega Z$. Differentiating $Z^2=I$ gives $`\{X,Z\}=0`$ for $\omega>0$. The two eigenspaces of $Z$ are interchanged unitarily by $X$. Identifying them by that map gives the claimed Pauli factor. Subtracting the stated rotation from $H$ leaves an operator commuting with both signs, hence a spectator. Likewise $\rho=I/2\otimes\eta$. Its cost is $`f(v)+D(\eta\Vert e^{-\beta B}/\mathrm{Tr}\,e^{-\beta B})`$. This gives the equality condition and the converse. At zero response the minimum is zero and no such factor is forced.

In particular a faithful Gibbs source at the same positive temperature cannot support nonzero response under the full calibration condition. Directly, every sign commuting with that source also commutes with its logarithm and hence with $H$.

### A complete pair of response curves

The same method solves a more general minimum problem. Suppose the data consist of the two curves

$$
B(t)=\tfrac12(K_{XX}(t)+K_{ZZ}(t)),\qquad
A(t)=\tfrac12(K_{XZ}(t)-K_{ZX}(t)).
$$

Now take $s=1$ throughout. Over **all** finite systems meeting the assumptions, such curves are possible precisely when

$$
B(t)+i A(t)=\sum_\lambda m_\lambda e^{i\lambda t},
\qquad m_\lambda>0,\qquad \sum_\lambda m_\lambda=1
$$

for finitely many distinct signed frequencies. The least possible cost is

$$
C_{\min}=\sum_\lambda m_\lambda\log\cosh(\beta\lambda/2).
$$

Indeed grouping $\nu$ by $E_j-E_i=\lambda$ gives exactly these coefficients and the spectral lower bound. Distinct exponentials are linearly independent on any open interval by successive differentiation and Vandermonde inversion. Thus the exact curves determine the weights. Recovering them stably from finite noisy samples is a separate problem.

For the converse use a direct sum of two-level blocks with common $X=\sigma_x$, $Z=\sigma_z$. In each block set

$$
H_\lambda=e_\lambda I-\lambda\sigma_y/2,\qquad
e_\lambda=-\beta^{-1}\log\left(\frac{m_\lambda}{2\cosh(\beta\lambda/2)}\right),
\qquad \rho_\lambda=m_\lambda I/2 .
$$

These offsets give the Gibbs state and the calibration the same block weights. The relative entropy is exactly the displayed minimum. For finitely many specified delays the same reasoning reduces the best possible cost to minimizing this linear expression over all finite probability distributions fitting those moments. A fit at $k$ delays can always be replaced by one on at most $2k+1$ signed frequencies at no greater cost. If the support is larger, find a nonzero null vector of the normalization row and the $2k$ trigonometric rows, choose its sign to avoid increasing cost, and move until a weight first vanishes. Repeat. This argument does not require a frequency cutoff.

**What every exact minimizer looks like.** Both relative entropies in the spectral identity must vanish. Consequently every nonzero entry of either probe requires

$$
p_i=p_j,\qquad u_j=2p_i-u_i .
$$

Thus at fixed $p$ the unordered pair $`\{u,2p-u\}`$ labels reducing subspaces of both probes and the Hamiltonian. Where $u=p$, the energy is constant and no motion is visible. Everywhere else there are exactly two energies. Both signs interchange those two eigenspaces unitarily. Use $Z$ to identify the two spaces. The remaining off-diagonal block of $X$ is a unitary and can be diagonalized by the same basis change in both spaces. This splits the moving part into two-level blocks with transverse sign axes, possibly at different angles. A minimum for these two curves alone need not fix their relative angles. The single-delay extremum in the theorem forces quadrature.

An immediate further test is that **every** such minimum has $K_{XX}(t)=K_{ZZ}(t)$ at all waits. Both signs in each moving block see the same gap. If the measured autocorrelations differ, no realization of the full data attains the optimum for their average and directional response alone. This deduction concerns the designated probes and preparation. It imposes no universal two-level decomposition on matter in the absence of the minimizing premise.

## 4. A strict gap for commuting probes

If $[X,Z]=0$, $L$ is unitary. The row and column marginals of $\nu$ now both equal $p$, so $\mathbb E_\nu r=0$. For $r\ge0$ we have $\sin r\le r$. For $r<0$ we have $\sin r\le |r|/4$. To check this, use the sign up to $\pi$, then $|r|-\pi\le |r|/4$ up to $4$, then the bound one. Consequently $b\le(5/8)\mathbb E |r|$, and

```math
C\ge f(8b/5)>f(\arcsin b)\quad(0<b\le1).
```

The strict comparison uses $\arcsin b\le\pi b/2<8b/5$. This commuting bound is conservative. It can be used with a lower confidence limit on $b$ and an independently justified upper bound on stored free energy. Observing a signal alone does not establish that its source is economical.

### Exact commuting minimum at $b=1$

Now $\omega=\pi/(2t)$. With $U=e^{-itH}$, every nonzero matrix element of $L$ has $t(E_j-E_i)=\pi/2\bmod 2\pi$, so $U L=i L U$. The unitary $L$ commutes with $\rho$. At fixed population it therefore cycles eigenspaces of $U$ through four distinct phases of equal multiplicity. Partition the energy eigenvectors into quartets, using one from each such phase at the same population. No permutation form for $L$ is needed.

Within each quartet the calibrated distribution is uniform. Sorting the energies gives successive gaps at least $\omega$. For a quartet of energies $e_j$, its relative entropy to the conditional Gibbs distribution is

$$
\log\left(\frac14\sum_j e^{-\beta(e_j-\bar e)}\right).
$$

Increasing any successive gap increases this expression. Indeed shifting all energies above that gap up by a common increment gives derivative $\beta$ times the uniform mass above the gap minus $\beta$ times its smaller Gibbs mass. Thus the minimum uses consecutive levels. The chain rule for relative entropy adds a nonnegative cost for mismatching quartet weights. Substituting levels $(-3,-1,1,3)\omega/2$ gives

$$
\boxed{ C_{\rm commuting}^{\min}= \log\cosh(\beta\omega/2)+\log\cosh(\beta\omega). }
$$

**Attainment.** Use those four levels and $\rho=I/4$. Let $L$ lower the energy index cyclically with a common phase $e^{i\pi/4}$. Set $Z=(L+L^\dagger)/\sqrt2$ and $X=(L-L^\dagger)/(i\sqrt2)$. They commute and square to the identity because $L$ has the four diagonal corner phases. At one tick $Z(t)=X$, $X(t)=-Z$. This gives $A=1$. Reversing a sign realizes the negative response.

## 5. Same histories and cycle supplies, different initial price

Compare the two-level optimum at $s=1$ with that four-level commuting device.

* In the qubit use projective updates. In the quartet read the selected sign projectively, then randomly and uniformly flip or preserve the other label while holding the first fixed. This last operation is a mixture of two permutations of the four joint eigenstates. It preserves the calibrated state on average and permits immediate repetition.
* Starting from either calibration, after a reading the conditional state is maximally mixed on the indicated sign subspace. At integer multiples of the tick the two signs are permuted up to sign by free evolution. A new question is therefore either determined or fair, according to whether the transported and chosen labels agree up to sign or are perpendicular. In the quartet the random flip restores the conditional uniform distribution. The rule iterates, giving identical probabilities for all histories of those two probes on this grid. It does not cover a third probe or arbitrary waits.
* For a fixed schedule write each sign to a fresh degenerate two-state blank by a controlled flip. A fair random phase on the label dephases it. A second thermal fair bit controls the random permutation on the quartet and can be supplied unused to the qubit. All those random controls have zero Hamiltonian. These are externally driven unitary gates with interactions off at the boundaries. Each system is maximally mixed on average before and after each reading. The average bare energy change of system plus degenerate registers is zero. This is an average driven-energy comparison with ideal controls, **not** strict conservation in each branch.
* At the end apply a uniform random shift and phase in the source basis. Averaging over the $d^2$ choices sends every operator to its trace times $I/d$, first cancelling off-diagonal entries and then averaging the diagonal. A fresh degenerate sixteen-level thermal register supplies this randomness in both cases. After the register is discarded the source is restored and independent of the retained record. Fresh registers are needed next time. Discarded registers can carry correlations. Counting the same fresh supply is important.
* Keeping a length-$`m`$ output tape and replacing it with a blank one consumes $m$ fresh pure bits per cycle in either implementation, an initial tape resource of $m\log 2$ thermal units relative to the degenerate Gibbs tape. Identical external settings may be supplied to both. The protocol spends no extra pure bits on a hidden reset. It does not minimize tape erasure work or price the controller that drives the gates.

Hence the exact extra initial investment $\log\cosh(\beta\omega)$ can be amortized over arbitrarily many cycles in this resource model. An argument from equal average readout consumption cannot simply assume an apparatus minimized its initial calibration cost.

For a half tick the two-level response is $\sin(\pi/4)$ and the quartet gives half that value. In the quartet three directed transitions have signed gap $\omega$ and the cyclic return has gap $-3\omega$. The [calculation](selection.txt) also compares 1,024 explicit joint probabilities at whole ticks, including repeated probes and zero delays. At $\beta=0.8$, $t=1$, the two setup costs are about 0.186 and 0.827 thermal units. The [entropy test](Price.md) uses additional waits that the quartet fails. Equal mean energy expenditure on the restricted grid would also leave entropy exports through the discarded controls unresolved.

## 6. A way to calibrate temperature independently

If the same Hamiltonian admits fresh Gibbs preparations and an ideal unread Lüders reading of $Q$, the mean increase in system energy is

```math
J=\mathrm{Tr}\, H\left(\frac{\tau+Q\tau Q}{2}-\tau\right)
=\frac12\sum_{ij} w^0_{ij}|E_i-E_j|\tanh\!\left(\frac{\beta|E_i-E_j|}{2}\right).
```

Pair the two orders of each energy transition to prove the formula. With the **measured** thermal cosine weights held fixed the right hand side increases strictly with the trial $\beta$ whenever a nonzero gap contributes. Thus measured energy injection and the thermal spectrum can identify the temperature in the clock's energy units. This needs an independent energy measurement. Total control or tape dissipation cannot be substituted for $J$.

This closes one conditional ambiguity in [the two-level example](../Draft-R391/Sectors.md). For energies $-1,1$ and a transverse sign that flips them in both hidden orientations, $J=\tanh\beta$. The unmodified population difference then determines $w_+=(1+m/J)/2$, where $m$ is that difference in the chosen convention. At $J=0$ the inference fails. The test script constructs both orientations in one explicit thermal Hamiltonian and recovers the two parameters.

## 7. Interpretation

The stored cost is distinct from the thermodynamics of executing and resetting a measuring instrument, as studied for example by [Abdelkhalek, Nakata and Reeb](https://arxiv.org/abs/1609.06981). All bounds above are derived here under the displayed assumptions. No priority claim is made.

This is a conditional selection result. An exact minimum fixes a qubit, its rotation plane and the slowest allowed angular rate for the measured directional response. Individual instruments can still alter spectator memory. The result leaves spectators, the sign convention for complex conjugation and the physical origin of the target response open. A one-dimensional static device is cheaper if no response is required. Nothing here proves that nature minimizes this investment or that every observer has stationary calibration. The calculations are synthetic and the proofs are written arguments.
