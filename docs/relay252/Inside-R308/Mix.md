[Reading edition](../README.md) · [R308 overview](../R308.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R308/Mix.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R308/index.html)

# Does the next packet have access to the new room?

Daniel John Murray · Bounded Observer · R308 · 27 December 2026 UTC · [Guide](README.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R308/mix.py) · [Results](../../../papers/relay-2026-12-28/Inside-R308/mix.txt)

A known input can add many pure degrees of freedom while the emitter can reach only a few of them. The first question in section 10 of the local note *Halfway out* asks whether that could reduce the benefit attributed to an incoming flash. **Yes, even in an exactly reversible model.** Which new cells the coupling can distinguish matters. So does the number of interactions before the packets leave.

This calculation concerns a finite window. During it the new register stays behind and couples to the old emitter. If fresh cells are themselves released one by one, or an additional system joins the dynamics, the partition and the bounds need to be recomputed.

## 1 · Two sharp limits in the same experiment

Take $m$ old qubits $A$ maximally entangled with older light $L$, so $d=2^m$ and $\rho_A=I/d$. A fresh register $B$ of $N$ qubits starts pure and independent. All evolution is unitary on $B$ and the still present part of $A$. Emit the $m$ qubits $O_i$ of $A$ one by one with no return. No other memory or environment participates. Partition $B$ into groups of sizes $N_1,\ldots,N_g$.

* The initial vector and every operation are invariant under permutations within each group. Thus the operation commutes with the permutations and the vector lies in the fixed subspace.
* At most $k$ couplings across the split between $A$ and $B$ occur. Each is a sum of at most two product operators, for example a binary controlled unitary. Operations within either side are unrestricted subject to the symmetry. Omit the $2^k$ term below if there is no such gate budget.

Write $C_i$ for the whole remaining body just after packet $i$. Set

$$
D=\prod_j(N_j+1),\qquad s=\min(d^2,D,2^k).
$$

The following two maxima are attained by the **same** preparation and evolution.

$$
\boxed{\max \sum_{i=1}^m I(O_i:C_i)=\log_2 s,\qquad
\max F_{\rm joint}=\frac{s}{d^2}.}
$$

The [ledger](Behind.md) in partner units is half the first expression. The second is a different task. After the window, a channel on $B$ alone tries to produce a register passing a joint maximally entangled test with the entire emitted string. It cannot consult $L$. Both maxima allow arbitrary control precision under the stated constraints.

**Upper bounds.** Each group has just one invariant direction at each occupation number. This follows because its permutations act transitively on strings of fixed weight. The joint invariant space has dimension $D$. The Schmidt rank across $B$ versus the rest starts at one and at most doubles at each allowed coupling, since every product term maps a product vector to a product vector. Counting the emitted systems permanently with the outside gives the further final bound $d^2$ from the outgoing string and $L$. Hence $`\mathrm{rank}\,\rho_B\le s`$.

The entropy identity gives

$$
\sum_i I(O_i:C_i)=\sum_i S(O_i)+S(B)-m\le S(B)\le\log_2 s.
$$

For the Bell test let $P$ project onto the final support of $B$. The state of $OB$ has all nonzero eigenvalues $1/d$ because $L$ never changed. Thus $\rho_{OB}\preceq I_O\otimes P/d$. The Bell projector pulled back through any channel on $B$ is positive and has partial trace over $O$ equal to $I_B/d$, by unitality of the adjoint. Its probability is at most $`\mathrm{Tr}\,P/d^2`$.

**Attainment.** Label the invariant basis by the group counts in mixed radix. Each basis vector is uniform on the strings with those counts. Prepare $B$ uniformly over the first $s$ such labels. This known state can be prepared from all zeros by a unitary within the invariant subspace, extended by identity outside. The cost of this preparation is unrestricted here.

For label $j$ apply $U_j$ to the old string before emission. Choose the first $s$ distinct products of qubit Pauli shifts and signs, indexed by the binary digits of $j$. Each used digit controls one Pauli, costing one binary coupling. There are at most $k$ such digits. A count-dependent binary control can itself be a many-body gate. The family satisfies $`\mathrm{Tr}(U_j^\dagger U_l)=d\,\delta_{jl}`$. Therefore $B$ ends maximally mixed on $s$ labels and the whole outgoing marginal remains $I/d$, attaining the entropy bound.

For the Bell test map each occupied label coherently to

```math
|j\rangle_B\longmapsto
\frac1{\sqrt d}\sum_{a,b}\overline{(U_j)_{ab}}\,
|a\rangle_{O'}|b\rangle_E.
```

Trace orthogonality makes this an isometry on the support. Extend the channel arbitrarily elsewhere. Projecting $OO'$ onto the maximally entangled vector leaves amplitude $\sqrt{s}/d$ times a normalized maximally entangled vector on $LE$, by $U_j^\dagger U_j=I$. This gives the claimed score.

## 2 · A realization with pair interactions

With no binary gate budget the same extrema can be reached by two layers of commuting phases separated by a tensor of Hadamards $H$. Let $a,b$ run from $0$ to $d-1$ and write

```math
(U_j)_{ab}=H_{ab}\exp(2\pi i j(a/d+b/d^2)).
```

The normalized trace overlap for distinct $j,l$ is the sum of the phases of $(l-j)(da+b)/d^2$ divided by $d^2$. It vanishes because $da+b$ visits every residue once. The label $j$ is a weighted sum of occupations within $B$, with equal weights inside each group. The old string value is also a weighted sum of occupations. The product of these two sums expands into pair interactions. The implementation assumes addressable old sites, precise phases, the prepared state of $B$ and the indicated sequence. A layer can contain many simultaneous interactions. These assumptions do not supply finite-range transport, autonomous timing or an energy budget.

For three old and six new qubits both constructions give the following results.

| Group sizes of the new qubits | Ledger in mutual-information bits | Joint Bell success | Exterior purity |
|---|---:|---:|---:|
| 6 | 2.807355 | 7/64 | 1/7 |
| 3 + 3 | 4 | 16/64 | 1/16 |
| 2 + 2 + 2 | 4.754888 | 27/64 | 1/27 |
| Six singles | 6 | 1 | 1/64 |

The entire outgoing string has the same state in all four examples. If the new register instead has one symmetric group and starts in the uniform one-excitation vector, then imposing **separate conservation of its occupation** confines it to one invariant direction. The ledger is exactly zero. Conservation of total occupation alone would allow exchange and does not give this last conclusion.

## 3 · Costs of breaking symmetry or waiting

If $r$ fresh cells can be individually resolved and the others form one group, then $D=2^r(N-r+1)$. More generally $\log_2 D\le g\log_2(1+N/g)$ by concavity. For approximate symmetry let $\epsilon$ be the final probability outside the invariant space. Dephasing across that split can only increase entropy, giving

$$
S(B)\le h_2(\epsilon)+(1-\epsilon)\log_2 D+\epsilon N.
$$

For the joint Bell test split the pure global state into those two components. Apply the square root of the pulled-back Bell effect and use the triangle inequality. The first projected state is still bounded by $I_O\otimes P_{\rm sym}/d$ on $OB$, so $F_{\rm joint}\le(\sqrt D/d+\sqrt\epsilon)^2$. This does not require exact symmetry of the entire history.

**Finite propagation gives a separate obstruction.** In a local unitary circuit trace the wires of all packets released by a deadline back through every gate touching them. Include both inputs of each encountered two-site gate. With old inputs independently maximally mixed and fresh inputs independently pure, if only $q$ fresh inputs lie in this backward cone then the ledger through the deadline is at most $q$ mutual-information bits. Indeed gates outside the cone can be placed after the cone circuit on the remaining wires, since none of their outputs feeds it. They cannot affect the final entropy of the remaining body. The omitted inputs contribute their original entropy at both ends of the telescoping identity and cancel. Inside the cone the initial entropy deficit is just $q$ bits.

The replay places one pure qubit at site zero of a six-site chain and releases site five. With fewer than five nearest-neighbor layers its mutual information with the rest is zero. At layer five one bit is attainable. Four swaps bring the pure qubit to site four, then site five controls a copy of its occupation onto site four. This is a classical correlation and does not constitute a Bell pair.

## 4 · A test using only outside systems

In this model $OLB$ is pure. Hence the purity $\mu$ of the outgoing string **together with its older purifier** equals that of $B$, so $\mu\ge1/s$. A swap measurement between two independent copies of the exterior $OL$ has mean sign $\mu$. This follows by expanding the swap in a product basis. No access to $B$ is needed. If all the individual outgoing qubits are maximally mixed, the ledger also obeys $\sum I\ge-\log_2\mu$ by Jensen's inequality on the eigenvalues of $\rho_B$.

For the first and last rows of the table, use 4,096 independent two-copy tests and decide at the midpoint $(1/7+1/64)/2$. The smaller sample mean favors unrestricted mixing in the specified final-row circuit. The one-sided Hoeffding error in either direction is at most $0.000252$ for those two hypotheses. A low purity can falsify the first bound. A high purity alone cannot identify its cause. Preparing identical copies and collecting the older purifier are substantial requirements. This is a prospective finite-system test.

## 5 · What this says about a flash

As an illustration, insert the local note's nominal $N=4\times10^{11}$ free bits as fresh qubits. One unresolved group then permits at most **38.542 mutual-information bits** before those cells themselves leave. At most 19 individual packets could have perfect Bell partners in their respective remaining bodies, since each would require two bits by data processing. No conclusion in years follows without an emission law and a required level of correlation per packet.

The full-lifetime ledger still holds. Restricting access during an early window can delay the use of fresh capacity, or leave it unused if subsequent packets leave in low-entropy states. Neither the number of distinguishable groups nor the interaction budget of a physical horizon is established by this model. A flash increasing a nominal state count does not by itself specify either one.
