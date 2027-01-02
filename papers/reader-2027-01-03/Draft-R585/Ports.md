# How much of a connected system can one switch test?

**Bounded Observer R585 · Written theorem, counterexample and time bound**  
[Port controls](../Draft-R583/Pool.md) · [Global comparison](../Draft-R584/Common.md) · [Checks](ports.py) · [Transcript](ports.txt)

A qubit at one end of a chain can reveal an obstruction involving **the sum of all exchange strengths**, however far away the other end is. This remains true for a symmetric tree observed at its root, even when whole branches cannot be controlled separately. A connected array of coupled pairs can evade the obstruction. An arbitrarily small change of the links in the array restores it if unlimited time is available. For observers with finite time the two cases can be almost indistinguishable.

## 1. Model and conclusions

Take $n\ge2$ qubits, $`R_u=|1\rangle\langle0|_u`$, $L_u=R_u^\dagger$, $n_u=R_u L_u$, $N=\sum n_u$. Use units $T=\hbar=1$ for a transfer test. The state is the independent product with occupation $`0<q<1/2`$, so $\rho\propto[q/(1-q)]^N$. The Hamiltonian commutes with $N$. Up to an additive constant, consider

```math
 H=\sum_u h_u n_u+\sum_{u<v} U_{uv} n_u n_v
 +\sum_{\{u,v\}\in E} J_{uv}(R_v L_u+R_u L_v),\qquad J_{uv}>0 .
```

The exchange graph $E$ is connected. The diagonal interactions can have either sign and can join nonneighbors. We require a choice of one-site phases making the exchange coefficients positive. Every tree admits this choice by fixing phases successively from a root. In a graph with cycles it is an extra restriction. We remove it for one result in section 5. Distance below means edge count in the exchange graph.

At site $i$ the cost is the difference in mean energy when setting that qubit to one versus zero with the others at rest. Thus $C_i=h_i+q\sum_{u\ne i} U_{iu}$, with symmetric $U$. The probability that a loaded qubit is empty after one wait is $p_i$. Tests are on separate fresh samples. There is no restriction on consecutive transfers. In the **work test** on $m\ge2$ independent copies one can interleave arbitrary joint gates on the $m$ copies of site $i$ with common forward waits. Passivity at $i$ means no such cycle lowers the expected total energy at rest. We do not allow gates joining different sites inside a specimen in this test.

Let $S=\sum_E J_{uv}$, let $S_i$ count just the edges between **different** distance layers from $i$, and set

$$
 \gamma_n=\frac{4\lfloor n/2\rfloor\lceil n/2\rceil}{n(n-1)}>1 .
$$

When only **one site** $i$ passes this work requirement,

$$
 \boxed{ C_i\ge (m-1)\gamma_n S_i .}
$$

In a bipartite exchange graph $S_i=S$. For any graph in this model with $U=0$ there is also $\overline C\ge S$, where a bar denotes the mean over sites. In either of these two settings, bounded mean cost and passivity at every site imply

$$
 \overline p=O(1/n),\qquad \min_i p_i=O(1/n^2).
$$

Both exponents are attainable on paths, by different choices of weights. At fixed reward $\lambda>0$, mean score $\lambda\overline p-\overline C$ is nonpositive once $n\ge 2\lambda\sqrt{1-q}$. The result is stronger for a bipartite graph by a factor $(m-1)\gamma_n$ in the cost.

When both triangles and diagonal pair terms are allowed, a bounded-degree connected example in section 6 has **strictly positive score at every site**, uniformly in system size. Its links between pairs grow weak. Section 7 gives the physical cost in time of distinguishing it from systems that fail the work condition by an extensive amount.

## 2. A small part of the history algebra is enough

Let $\mathcal A_i$ be the unital star algebra of all time translates of the matrices on site $i$. It is closed under $[H,\cdot]$. The [pooled control result](../Draft-R583/Pool.md) implies that for $m\ge2$ passivity at $i$ allows the energy comparison for **every** unitary in $\mathcal A_i^{\otimes m}$. Block phases do not affect the work comparison. This uses recurrence in finite dimension and may require very long times. Related sufficient criteria for full network control appear in [Burgarth, Bose, Bruder and Giovannetti](https://arxiv.org/abs/0805.3975) and [Burgarth and collaborators](https://arxiv.org/abs/1111.1475). Here only a particular subspace has to be visible.

Write $D_a$ for the vertices at distance $a$ from $i$, $N_a=\sum_{u\in D_a}n_u$, $Y_a=\sum_{u\in D_a}R_u$. Put $P_a$ equal to the projector that all layers **strictly before** $a$ are empty. Thus $P_0=I$. The key induction is

$$
 P_a,\quad P_aY_a,\quad P_aN_a\ \in\mathcal A_i .
$$

It holds at $a=0$. The joint zero condition on the next layer is available because $P_{a+1}$ is $P_a$ times the spectral projection onto zero of $P_a N_a$. Put $P=P_a$ and

$$
 V=\sum_{u\in D_a,\ v\in D_{a+1}} J_{uv} R_v L_u ,
$$

setting missing coefficients to zero. Compression gives

$$
 P[H,PN_a]P=P(V-V^\dagger).
$$

Indeed diagonal and within-layer terms commute with $N_a$ and moves to an earlier layer vanish between the two $P$'s. Commuting this expression on the right with $P N_a$ gives $P(V+V^\dagger)$, so $PV$ is available. Next

$$
 P_{a+1}[PV,PY_a]P_{a+1}=P_{a+1}\sum_{v\in D_{a+1}} w_v R_v,
 \quad w_v=\sum_{u\in D_a} J_{uv}>0.
$$

The commutator at $u$ is $I-2n_u$, equal to one on the indicated subspace. This is where positivity prevents cancellation. For $X$ the obtained weighted sum including its projector, $[X,X^\dagger]=P_{a+1}\sum_v w_v^2(2n_v-I)$. Its iterated commutators with $X$ multiply each $w_v$ by powers of $2w_v^2$. Polynomial interpolation on the distinct positive values recovers $P_{a+1}Y_{a+1}$ even with repeated weights. The commutator with its adjoint supplies $P_{a+1}N_{a+1}$. This proves the induction.

After the last layer the vacuum projector is available. Starting from that vacuum, use the projected collective rotations in order from the farthest layer to the nearest. At each step all earlier layers are empty. Thus every product with the same arbitrary spinor within each layer lies in $\mathcal A_i|0^n\rangle$. This is a statement about matrices in the algebra. It requires neither physical preparation of the vacuum nor a claim of one-copy control. If $u,v$ belong to this span, then $|u\rangle\langle v|$ belongs to the algebra, by sandwiching the vacuum projector.

In particular take equal superpositions of the bit values, with the amplitude on one assigned either the same sign everywhere or the alternating sign $(-1)^a$ at layer $a$. Projection onto **each total count** stays in the span by varying the common phase of the one component and taking a finite Fourier sum. The resulting normalized vectors at count $j$ are the equal-weight Dicke vector $d_j$ and its alternating version $e_j$.

## 3. The work witness

For a fixed count $j$, each oriented exchange has expectation $j(n-j)/(n(n-1))$ in $d_j$. It changes sign in $e_j$ exactly for interlayer edges. Both vectors have identical diagonal statistics. Their energy difference is

$$
 \langle H\rangle_{d_j}-\langle H\rangle_{e_j}
 =\frac{4j(n-j)}{n(n-1)}S_i .
$$

Even if these vectors overlap, the compression to their span has orthogonal eigenvectors $v,w$ of energy expectations separated by at least this much. Write $\Delta=\langle H\rangle_v-\langle H\rangle_w$ with $v$ the higher one. Use $j=\lfloor n/2\rfloor$.

In $m-1$ copies use $v$ versus $w$. In the last use the empty port versus the loaded port, leaving all other bits alone. Swap the two subspaces by the partial isometry $(|w\rangle\langle v|)^{\otimes(m-1)}\otimes R_i$ and its adjoint, fixing their complement. The resulting unitary belongs to the pooled algebra. The energy decrease is exactly

$$
 (1-2q)[q^j(1-q)^{n-j}]^{m-1}\big[(m-1)\Delta-C_i\big].
$$

The two count-$`j`$ vectors have that same individual population in each earlier copy. In the last copy the remaining bits average to their resting state. The prefactor is positive. Passivity proves the claimed bound. It can be exponentially small, so a mathematical violation need not yield a practical assay.

A second comparison uses just two copies. Let

```math
 U_\Sigma=\sum_{u<v} U_{uv},\quad
 A=\frac{\sum h_u+U_\Sigma}{n},\qquad B=2S-U_\Sigma .
```

In $d_j$ the energy is $Aj+Bj(n-j)/(n(n-1))$. Compare vacuum plus full occupation with two Dicke vectors of counts $j=\lfloor(n-1)/2\rfloor$ and $k=\lceil(n-1)/2\rceil$. Then compare the same extremes with counts $n-j,n-k$. These comparisons have total counts $n-1,n,n+1$ in increasing order, so the lower count cannot have higher energy. They give

$$
 A\ge b_n|B|,\qquad b_n=\frac{j(n-j)+k(n-k)}{n(n-1)}\ge\frac12 .
$$

With $U=0$ this yields $\overline C=A\ge S$. More generally $A=\overline C+(1-2q)U_\Sigma/n$. If $n\to\infty$, $\overline C$ stays bounded and $S\to\infty$, substitution of $U_\Sigma=2S-B$ shows $B/S\to0$. Thus **aggregate cancellation** $U_\Sigma/S\to2$ is necessary for sustained dense motion in this model. It does not prove local equality on every edge.

## 4. From exchange to throughput

For $`\|A\|_\rho^2=\mathrm{tr}\,\rho A^\dagger A`$, stationarity and integration of the commutator as in [Common](../Draft-R584/Common.md) give

```math
 2q p_i=\|[n_i,e^{-iH}]\|_\rho^2
 \le\|[n_i,H]\|_\rho^2
 =2q(1-q)\sum_{v\sim i}J_{iv}^2.
```

The last equality counts the two ways to exchange opposite bits. Different edges leave distinct output strings. Taking square roots and summing yields

```math
 \sum_i p_i\le\sum_i\sqrt{p_i}\le2\sqrt{1-q}\,S .
```

This proves the rates and the score bound of section 1. The mean rate actually follows from a single passing port of bounded cost in the bipartite case and from a single passing port and bounded mean cost in the case $U=0$. A further consequence applies on any graph of section 1. Every breadth-first spanning tree from the tested root uses only interlayer edges. If all exchange strengths are at least $g>0$ then $C_i\ge(m-1)\gamma_n(n-1)g$. The model cannot have both bounded loading costs and a uniform positive lower bound on all its links.

**Sharp exponents.** On a path choose positive hopping strengths summing to a fixed $`0<g<\pi`$, no diagonal pair terms, and uniform field $h=2mg$. The hopping norm is at most $g$. On $m$ copies, energies at pooled count $c$ lie in $[hc-mg,hc+mg]$. These intervals are ordered, proving even global passivity. In the commutator comparison above the reverse bound holds with an extra factor $(\sin g/g)^2$ on the right. In a simultaneous eigenbasis of $H,N$, the matrix elements of $n_i$ connect energies differing by at most $2g$ as they preserve count. Squared phase differences therefore dominate squared energy differences times that factor. Equal weights $g/(n-1)$ give every site probability at least $(1-q)\sin^2(g)/(n-1)^2$. Giving a single edge at least $g/2$ keeps two sites active at order one, hence mean throughput at order $1/n$.

## 5. When the whole algebra is visible

For comparison, allow complex hopping amplitudes, with conjugates in the reverse direction. Suppose the full matrices at a vertex $u$ lie in $\mathcal A_i$. The commutator with $n_u$ and its second commutator isolate $L_u\sum_{v\sim u} c_{uv}R_v$. Multiplying on both sides by $R_u$ in the anticommutator removes $L_u$. Subtract the terms of all known neighbors. As in section 2, interpolation separates terms of different $|c_{uv}|$ by commutation with the adjoint. A neighbor whose magnitude is unique among the unknowns therefore becomes fully known. Iterate. A single unknown neighbor always works. In particular an endpoint of a path suffices. On a connected graph with distinct incident magnitudes at every vertex, every root works. This **sufficient** rule does not require a phase choice around cycles.

If it reaches every vertex then $\mathcal A_i$ is the full matrix algebra and the pooled test really is a global test. The [global bound](../Draft-R584/Common.md) then applies independently of flux. In contrast the symmetric star centered at its root has leaf permutations commuting with the history algebra when the fields and couplings are symmetric. Section 3 still applies there. The sum bound does not require that the observer can distinguish the leaves.

## 6. A connected world with work hidden from every single port

Let $n=2d$ with $d\ge2$. Partition the sites into $d$ pairs along a chain. Let $T_a$ exchange the **two qubits** of pair $a$ as a unitary swap, which also is Hermitian. Let $X_{uv}=R_vL_u+R_uL_v$. Take

$$
 H_0=hN+J\sum_{a=1}^d T_a+K,\qquad
 K=\frac{\kappa}{4(d-1)}
 \sum_{a=1}^{d-1}\sum_{u\in a,\ v\in a+1} X_{uv},
 \quad h=2m(J+\kappa),\quad J,\kappa>0 .
$$

Since $T_a=I-n_u-n_v+2n_un_v+X_{uv}$ within a pair, this is a two-body example of section 1. The graph has maximum degree at most five, contains triangles, and has positive real exchange. Every $T_a$ commutes with $K$ by symmetry of the four links, and $`\|K\|\le\kappa`$. In particular $2S-U_\Sigma=2\kappa$, consistent with section 3.

Test a site in pair $b$. The spectator energy $J\sum_{a\ne b} T_a$ commutes with every allowed port gate and with the free Hamiltonian. Its expectation cannot change. What remains is

$$
 H_{\rm active}=hN+JT_b+K .
$$

This Hamiltonian is globally passive on $m$ copies. At pooled count $c$ the energies are in $[hc-m(J+\kappa),hc+m(J+\kappa)]$, ordered with the populations. Hence every single port passes its pooled test, even though $H_0$ itself will fail the global test under the additional conditions $d\ge m+1$ and $2m\kappa<(1-2q)J$ below. This proves a distinction between **every port separately** and joint access to different ports.

At every site,

$$
 C_i=h-(1-2q)J,\qquad
 p_i\ge(1-q)\sin^2 J-\kappa .
$$

Omitting $K$ gives the displayed transfer probability before the subtraction. Its restoration changes the unitary in norm by at most $\kappa$ by integration, and every event probability changes by at most this amount by pure-state trace distance and convexity. With $q=1/3$, $m=2$, $J=\pi/3$, $\kappa=0.001$ and $\lambda=8$ the lower bound on site score exceeds $0.14$ at every size.

**Extractable global work.** Divide the pairs into disjoint groups of $m+1$. In each group use the states $|+\rangle=(|10\rangle+|01\rangle)/\sqrt2$ and $|-\rangle=(|10\rangle-|01\rangle)/\sqrt2$ of each of the first $m$ pairs. Exchange the subspace with all plus states and one chosen site of the last pair empty with that having all minus states and that site occupied. Keep the remaining site unchanged. The more probable combination loses $2mJ$ of exchange energy and pays the loading cost $C_i$. No interpair term has nonzero expectation before or after since the state stays block diagonal in the count of every pair. The gain per group in one specimen is

$$
 \eta=(1-2q)[q(1-q)]^m\big[(1-2q)J-2m\kappa\big] .
$$

Choose $2m\kappa<(1-2q)J$. A global operation on a single specimen gains at least $\eta\lfloor d/(m+1)\rfloor$ even though pooling $m$ copies of any one port gives zero. No assumption of a spatial propagation speed was needed.

## 7. A discontinuity at infinite time, a continuous bound at finite time

Add $V=\sum_e z_e X_e$ on the interpair links, with **distinct** positive increments summing to $\epsilon$, small enough that every interpair magnitude remains less than $J$. The graph and every loading cost are unchanged, and each $p_i$ changes by at most $\epsilon$. Section 5 now gives the full algebra at every root. The preceding global extraction retains exactly its gain, since the added hopping also has zero expectation on the two states of the work protocol. Thus the supremum of work accessible at a single port on $m$ copies is at least $m\eta\lfloor d/(m+1)\rfloor$ for every such perturbation.

For **any** port protocol of total duration $t$ the actual gain satisfies

$$
 \boxed{W_{\rm gain}(t)\le m\epsilon(2+4Jt).}
$$

Indeed $H_{\rm active}$ remains globally passive as an energy comparison on $m$ copies even when another Hamiltonian produces the unitary. The perturbation's own energy can fall by at most $2m\epsilon$. The spectator sum $\sum_{a\ne b}T_a$ is unchanged by the controls and by $H_0$. Each perturbing edge fails to commute with at most two of its summands. Its contribution to the derivative of the expectation of that sum is bounded in magnitude by $4z_e$ per copy. Integration proves the result. No factor growing with the number of pulses enters the bound.

The same finite-time bound covers a quantum clock or controller coupled only to the ports if its initial state is independent and it returns **exactly in that state and uncorrelated**. Joint evolution must be unitary and the only extra terms must act on controller and ports. They commute with the spectator sum. The initial and final machine states have the same eigenvalue lists, since the traces of every positive integral power of the joint state agree and the common controller factor cancels. In finite dimension these power sums determine the spectrum. Thus the active energy still cannot fall. Section 8 treats consumable supplies separately.

To gain even half the displayed extensive amount, the duration must satisfy

$$
 t\ \ge\ \frac{\eta\lfloor d/(m+1)\rfloor/(2\epsilon)-2}{4J}.
$$

For fixed parameters this grows at least as $d/\epsilon$ at large $d$. The controllability argument provides no matching upper estimate. Exact port passivity with unlimited waits is consequently a strong extra input to any reconstruction from bounded observational records.

## 8. What if the controller consumes memory?

Keep unitary evolution and the same coupling restriction, but allow a finite controller to change state and retain arbitrary correlations. Count every consumed or discarded register in that controller. Assume it starts independent of the $m$ resting specimens. Let $\Delta S_C$ be its increase of von Neumann entropy in natural units, and $I_f$ its final mutual information with all specimens. Put $\beta=\log((1-q)/q)/h$. Then

$$
 W_{\rm gain}(t)\le m\epsilon(2+4Jt)
 +\frac{m\beta(J+\kappa)^2}{2}+\frac{\Delta S_C-I_f}{\beta}.
$$

The active part now needs an entropy comparison because its final spectrum can change. Write $A=H_{\rm active}=hN+B_0$ with $B_0=JT_b+K$, so $[N,B_0]=0$ and $`\|B_0\|\le J+\kappa`$. The resting state is the Gibbs state of $hN$ at inverse temperature $\beta$. For $F_A(\sigma)=\mathrm{tr}(\sigma A)-S(\sigma)/\beta$, the minimum is $-\log\mathrm{tr}(e^{-\beta A})/\beta$. Indeed dephasing in an energy basis increases entropy weakly by concavity applied to the matrix of squared overlaps. For diagonal states the difference from this minimum is the classical relative entropy to the Gibbs probabilities, divided by $\beta$, nonnegative by the logarithm inequality.

The initial excess above minimum is

```math
 F_A(\rho)-\min F_A
 =\frac{1}{\beta}\log\mathrm{tr}\,\rho e^{-\beta(B_0-\langle B_0\rangle_\rho)}
 \le\frac{\beta(J+\kappa)^2}{2}.
```

The logarithm as a function of the tilting parameter has zero value and derivative at zero. Its second derivative is the variance of $B_0$ under the exponentially tilted distribution, at most $(J+\kappa)^2$. Integrate twice. This excess multiplies by $m$ on independent copies. The drop of machine entropy equals $\Delta S_C-I_f$ by initial independence and conservation of joint entropy. Substituting that drop in the free energy comparison and adding the same spectator and perturbation bounds proves the claim.

In particular the extra entropy term is at most $(\log\dim C-S_C^{\rm initial})/\beta$. A gain proportional to $d$ at fixed $m,q,J,\kappa$ requires either an entropy capacity growing at least linearly in $d$, a contribution of that order from $\epsilon t$, or a combination supplying the same scale. This is a necessary trade, with no sufficiency claim for a particular controller. The work measured here is the loss of energy by the specimens. Accounting for the energy of controller preparation and readout can change the net balance.

## Verification limits

[The numerical controls](ports.txt) check projected layer induction, energy comparisons, transfer bounds and the hidden work protocol and the consumable-controller bound on small systems. The growth claims are written proofs. The array has vanishing interpair strength at large size. These results leave open optimal controls for a given supply of memory and do not show that the universe enforces the particular passivity assumption. No experimental observations enter the examples.
