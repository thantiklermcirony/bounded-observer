# Can four actions reveal which parts can interact?

**Daniel John Murray · Bounded Observer R427 · 30 December 2026 · Written proof for review**

[Guide](README.md) · [Reconstruction given the promise](Jacobi.md) · [One Law](https://github.com/thantiklermcirony/bounded-observer/blob/92beb6727c08c0a0955a8c8864e81549dad15b58/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257)

Imagine a box with a bank of unlabelled switches. Several switches can act jointly on overlapping parts. Joining every pair of conflicting switches into one group may give a single group containing the entire box. Is there still evidence for separate parts?

**For a precise class of control spaces the answer is yes.** Complex trace returns on all words of length at most four decide membership in the class. A pass determines the distinguishable parts, the largest allowed groups of parts and every longer return on that alphabet. Three letters can miss a failure. [Jacobi](Jacobi.md) treats the different question of reconstruction when membership is already guaranteed.

## 1. What is being tested?

Assume the programme's One Law with $D=W(1)>0$. It supplies a representation on $\mathbb C^D$ with ordinary trace. Take a finite designated alphabet, include adjoints, and count each such symbol as one letter. Use

```math
\tau(A)=\mathrm{Tr}(A)/D,\qquad
\langle A,B\rangle=\tau(A^\dagger B),\qquad
V=\mathrm{span}_{\mathbb C}\{I,\text{matrices of the letters}\}.
```

Keep this **linear span before closing under products or commutators**. For example, the full menu on pairs 12 and 23 of three qubits has dimension $16+16-4=28$. Closing under products gives all 64 matrix directions and loses which pair was missing. The test concerns linear combinations in the calculation. Implementing a linear combination as one physical intervention would need its own justification.

Call the span complete on a family of supports if there is a tensor presentation

$$
\mathcal H=\left(\bigotimes_{i=1}^n\mathbb C^{d_i}\right)\otimes\mathbb C^r,
\qquad
V=\sum_{E\in\mathcal F}\mathcal M_E .
$$

Here $d_i\ge2$, $r\ge1$, and $\mathcal M_E$ consists of **all** matrices on the sites in $E$ tensored with identities elsewhere, including the spectator of dimension $r$. Take $\mathcal F$ to consist only of the inclusion-maximal allowed sets, covering all active sites. These sets are the hyperedges. For the scalar span allow no active site and the single empty set. Require $r=1$ if the claim is that the alphabet covers the entire space.

Write $\mathcal T_S$ for the tensor product of traceless matrix spaces on $S$ and identities elsewhere, with $\mathcal T_\varnothing=\mathbb CI$. The spaces are mutually orthogonal. In a complete span exactly those with $S\subseteq E$ for some $E\in\mathcal F$ occur, each in full.

**Limit of resolution.** Merge sites that belong to exactly the same maximal sets. Each set either contains the entire merged block or misses it. The span is unchanged if the block is treated as a single site. An internal tensor split of such a block, when possible, can be changed by an arbitrary unitary within it. The theorem recovers the merged blocks. It does not choose their internal coordinates.

## 2. Recover the blocks by linear equations

Define the restricted Lie normalizer

```math
N=\{X\in V:[X,Y]\in V\text{ for every }Y\in V\}.
```

This is a complex Lie algebra closed under adjoints, by the Jacobi identity and closure of $V$ under adjoints. In any complete presentation,

$$
\boxed{\quad N=\sum_{C}\mathcal M_C\quad}
$$

where $C$ runs over the merged blocks, with scalars included also in the empty case.

**Proof.** A matrix on $C$ commutes with every algebra missing $C$ and preserves by commutation every algebra containing $C$. This gives one inclusion.

Conversely, local unitary conjugations preserve $V$ and therefore preserve $N$. On one site their average replaces the matrix on that site by its normalized trace times identity. One can average over just the powers of the cyclic shift and diagonal phase matrices. Applying these averaging projections or their complements independently isolates each exact support component $X_S$ of $X\in N$. Thus $X_S\in N$.

Suppose $X_S\ne0$ and $i\in S$. Choose a one-site matrix $A_i$ with $[X_S,A_i]\ne0$. Otherwise $X_S$ would act as identity on that site while being traceless there. For any maximal set $E$ containing $i$, multiply $A_i$ by a tensor $B$ of nonzero traceless matrices on $E\setminus S$, using identity for an empty product. The resulting $Y$ belongs to $\mathcal M_E$, and

$$
[X_S,Y]=[X_S,A_i]B
$$

is nonzero with exact support $S\cup E$. It must belong to $V$. By maximality of $E$ this forces $S\subseteq E$. Applying this for every $i\in S$ proves all sites of $S$ have the same incidence. This proves the formula.

The derived algebra $[N,N]$ is consequently a direct sum of the traceless full matrix algebras on the blocks. These are its minimal nonzero complex Lie ideals. Each $`\mathfrak{sl}_d`$ is simple for $d\ge2$. To see this, in a nonzero ideal isolate an off-diagonal matrix unit by a polynomial in commutation with a diagonal matrix having distinct nonzero ordered gaps. If the starting element is diagonal, first commute it with an off-diagonal unit joining unequal entries. Brackets with the opposite unit and the remaining matrix units generate all traceless matrices. In a direct sum any ideal with nonzero projection onto one summand contains that summand by commutation with it.

Thus the block algebras are intrinsic subspaces $A_i=\mathbb CI+J_i$ obtained by adjoining the identity to the minimal ideals $J_i$. In particular, two different complete presentations have the same merged algebras, up to the common change of representation and relabelling. In the three-qubit example $N$ has dimension $1+3+3+3=10$.

## 3. A necessary and sufficient test from the return table

All steps use exact arithmetic in the mathematical model. A failed test rejects the proposed completeness property of the supplied span.

**Step 1. Construct the inner products.** Take the Gram matrix of words of length at most two, including the empty word. Each entry is $`W(u^*v)/D`$ and uses at most four letters. Quotient the zero-norm directions. This gives $V$, the products of pairs from $V$, their projections onto $V$ and the norms of their residuals. In particular for $Z$ a linear combination of these products,

```math
\|(1-P_V)Z\|_2^2=\|Z\|_2^2-\sum_a|\langle Y_a,Z\rangle|^2
```

for an orthonormal basis $(Y_a)$ of $V$. Here $P_V$ denotes orthogonal projection and $`\|Z\|_2^2=\tau(Z^\dagger Z)`$. Faithfulness of the finite trace turns a zero residual into an operator identity. Use the kernel of $`X\mapsto((1-P_V)[X,Y_a])_a`$ to compute $N$.

**Step 2. Test the factors.** Require $N=\mathbb CI\oplus\bigoplus_i J_i$ with the $J_i$ the simple nonabelian ideals of $[N,N]$. Require the $A_i=\mathbb CI+J_i$ to be pairwise commuting unital full matrix $`*`$-algebras of sizes $d_i\ge2$. Concretely, test closure under adjoint and multiplication with zero residual, scalar center, and dimension $d_i^2$. A finite-dimensional unital matrix $`*`$-algebra with scalar center is a full matrix algebra, possibly with multiplicity. Alternatively find matrix units and verify all their product and adjoint identities.

One method to separate the ideals is to solve on $[N,N]$ for the linear maps commuting with every adjoint action $Z\mapsto[X,Z]$ of that algebra. For a direct sum of simple ideals these maps are precisely independent scalars on each ideal. The off-diagonal blocks vanish since commutators span each ideal, and the diagonal blocks are scalar by irreducibility. Their simultaneous eigenspaces give the candidate ideals. Check the resulting decomposition and factor identities. The scalar case has no ideals to find.

The commuting product representation of $\bigotimes_i A_i$ is faithful since its domain is a simple full matrix algebra and the identity survives. Its representation on $\mathcal H$ is a multiple of the defining representation, seen by applying its matrix units to a basis of the range of one diagonal unit. Thus $r=D/\prod_i d_i$ must be a positive integer. This accounts for the spectator independently of the remaining checks.

**Step 3. Find the supports.** For each factor take a trace-orthonormal basis $\mathcal B_i$ of $A_i$. On $V$ compute

```math
C_i=\frac1{2d_i^2}\sum_{a\in\mathcal B_i}
       \mathrm{ad}_a^\dagger\mathrm{ad}_a,
\qquad \mathrm{ad}_a(X)=[a,X].
```

Every bracket acts within $V$ by Step 2 and the definition of $N$. The adjoint action here has Hilbert-space adjoint $`\mathrm{ad}_{a^\dagger}`$. The formula is independent of the orthonormal basis. Using the $d_i^2$ shift and phase unitaries, expansion gives $C_i=1-E_i$, where $E_i$ averages over conjugations on that site. Indeed the two unmixed terms give $2d_i^2 X$ and each mixed sum gives $d_i^2 E_i X$. These commuting projections detect the sites on which a component is traceless.

Let $V_S$ be the joint eigenspace with eigenvalue one precisely at the sites of $S$. Require $V_\varnothing=\mathbb CI$ and that the nonzero spaces form a downward closed family, meaning that every subset of a present support also occurs. Its maximal members are the proposed allowed groups.

**Step 4. Check that the support spaces are filled.** For every nonempty present support $S$, select one $i\in S$ and require

```math
V_S=\mathrm{span}\{ab:a\in J_i,\ b\in V_{S\setminus\{i\}}\}.
```

Test actual products, including their residuals in Step 1. Equality of projected products alone could miss a hidden component. This step also ensures that no extra action on the spectator has been mistaken for a joint action of the recovered factors.

**Why this suffices.** In the tensor presentation from Step 2, $J_i$ is precisely the space of traceless matrices on site $i$. Starting with identity and using Step 4 in increasing support size gives $V_S=\mathcal T_S$ on every present support, with spectator identity throughout. Downward closure now gives the required sum of full algebras. Necessity follows from Section 2 and the orthogonal support decomposition of a complete span. Taking maximal supports after merging returns exactly the original maximal groups of blocks, since distinct maximal sets were unions of whole blocks.

**Longer predictions.** The test expresses every letter as a linear combination of products of recovered one-site matrix units. In any One Law realization agreeing through four letters the same identities hold. To evaluate an arbitrarily long word, commute different factors, multiply units on the same factor and take the ordinary trace including multiplicity $r$. Thus agreement extends to all words of this alphabet. No claim is made about an additional symbol.

For a proposed exact table with no promised realization one can instead require a positive integer $D$, consistent adjoints, a positive semidefinite Gram matrix and well-defined pair products on the quotient, then perform the tests and **recompute the entire input table** from the resulting tensor matrices. For a free alphabet with adjoints this last comparison certifies existence when it passes. Any extra defining relations of the intended monoid also need to hold. These checks do not verify the One Law on an unknown continuation outside the data.

## 4. Four letters really can be needed for recognition

Take two qubits and the six self-adjoint unitary letters

$$
XI,\ YI,\ ZI,\ IX,\ IY,\ IZ
$$

with juxtaposition denoting tensor product of Pauli matrices. This is a complete span for two disjoint single sites. Keep the first three letters and conjugate just the last three by $\exp(i\pi ZZ/4)$, giving $-ZY,ZX,IZ$.

Every trace through length three agrees. Words confined to one triple agree by conjugation. In a mixed word of length three, cyclically bring two letters of one triple together. Their product is a scalar or a multiple of a letter in that triple. The two triples remain mutually trace-orthogonal and traceless. This also settles the shorter words. Yet the normalized trace of the word alternating the first and fourth letters twice changes from $+1$ to $-1$.

Both spans have dimension seven in $M_4$. The second cannot be complete. The only complete presentation of that size has two qubits with singleton maximal sets, whose span is closed under brackets. In the rival, $`[XI,-ZY]=2i\,YY`$ lies outside the span. A spectator cannot produce dimension seven with fewer active levels. This is the obstruction to **testing** membership from three letters. Under a separate promise that both models are complete, [Jacobi](Jacobi.md) uses the projected brackets already available at length three.

## 5. A quantitative rejection test

For $X\in V$ define

```math
F(X)=\sum_a\|(1-P_V)[X,Y_a]\|_2^2 .
```

For every complete span with the normalized trace and the **sum** over an orthonormal basis,

```math
\boxed{F(X)\ \ge\ 24\,\mathrm{dist}_2(X,N)^2.}
```

To prove it, take tensor products of the one-site shift and phase basis, retaining the allowed supports. These form an orthonormal unitary basis, including identity. For fixed basis element $Y$, commutation with a basis element $X$ gives a scalar times $XY$. Distinct $X$ give mutually orthogonal products, each either in $V$ or orthogonal to it. Hence $F$ is diagonal in this basis.

For a basis element of support $S$ outside $N$, choose $i\in S$ and a maximal $E$ containing $i$ that misses part of $S$. The set $T=E\setminus S$ is nonempty because $S$ is allowed and $E$ is maximal. Use every basis choice on $i$ and all nonidentity choices on each site of $T$, with identities elsewhere. All these $Y$ are allowed. Whenever the commutator is nonzero its support is $S\cup E$, since noncommuting unitaries at $i$ cannot multiply to a scalar. The entire commutator therefore survives the projection to $V^\perp$. Summing over the basis at $i$ gives $2d_i^2$ by the calculation of $C_i$. The other choices multiply it by $\prod_{j\in T}(d_j^2-1)$. This gives at least $8\cdot3=24$.

The constant is attained on the three-qubit path by $X=ZZI$. Only the six basis elements on 23 with $X$ or $Y$ at site 2 and a nonidentity Pauli at site 3 contribute, each by four. Thus any strictly positive eigenvalue of the quadratic form below 24 rejects completeness for exact input. A zero eigenvalue represents a normalizing direction. The gap by itself gives no error budget for a noisy estimate of the span or its rank.

## 6. Incomplete controls and physical meaning

* **A failed test can coexist with a local machine.** On three qubits offer all nine one-site Pauli directions and only $ZZI,IZZ$ as joint directions. With identity this gives dimension 12. Three active qubits would give dimension 10 before any pair is filled and at least 19 afterwards. A $2$ by $4$ split gives at least 19, and fewer active levels with a spectator cannot give 12. The span fails. Adding the eight missing two-site Pauli directions on each of the two links gives the 28-dimensional example in Section 1. Withholding one direction and checking its residual distinguishes a missing axis from a redundant label.
* **A pass can cover only the offered switches.** Purely one-site menus pass even when an unoffered entangling switch exists. For a new candidate $B$, test $`\|(1-P_V)B\|_2^2`$ against the old table. A positive value falsifies inclusion in that span. If $B\in V$, the projections of Step 3 give its exact support components. If every primitive is also claimed to act within one allowed set, require the union of its present supports to fit inside one maximal set. Rerun recognition after enlarging the alphabet. A restricted interface need not have a unique physical completion.
* **Control and propagation are separate questions.** The recovered sets describe joint directions in the specified interface. A calibrated generator in the span has a unique orthogonal support decomposition. Its actual nonzero terms can occupy fewer sets. A locality estimate such as [R423](../Draft-R423/Paths.md) still needs the physical dynamics, strengths and support of the reading. No metric, dimension of spacetime, universal signal speed or gravitational field equation follows here.

## 7. Relation to prior work

[Zanardi](https://arxiv.org/abs/quant-ph/0103030) and [Zanardi, Lidar and Lloyd](https://arxiv.org/abs/quant-ph/0308043) give the observable-induced subsystem framework. The closest direct overlap is [Cotler, Penington and Ranard, *Locality from the Spectrum*, pp. 12–13](https://arxiv.org/pdf/1702.06142#page=13). They give the infinitesimal commutator argument recovering single-site directions for the space of all terms of order at most $k$ on $n$ sites, $`1\le k<n`$. Section 2 adapts that support argument to arbitrary overlapping maximal sets and indistinguishable sites. The present input is an entire span specified through labelled returns. The finite recognition question differs from identifying a tensor presentation of a single Hamiltonian from its spectrum.

Within this programme the nearby results address different input assumptions.

| Earlier result | Boundary of the comparison |
|---|---|
| [Inside Atlas, §2](https://github.com/thantiklermcirony/bounded-observer/blob/92beb6727c08c0a0955a8c8864e81549dad15b58/papers/records-2026-12-22/collection/Inside-Atlas/Reconstruction.md) | Groups conflicting primitives together. An entangling primitive can merge its sites. |
| [R166, Calibration](https://github.com/thantiklermcirony/bounded-observer/blob/92beb6727c08c0a0955a8c8864e81549dad15b58/papers/relay-2026-12-25/Inside-R166/Calibration.md) and [R367, Commuting](https://github.com/thantiklermcirony/bounded-observer/blob/92beb6727c08c0a0955a8c8864e81549dad15b58/papers/relay-2026-12-30/Draft-R367/Commuting.md) | Extract spin factors from the Lie algebra generated by switches, or from a one-site contact under a pairwise Hamiltonian promise. Here taking the Lie closure of all switches first could erase the sought structure. |
| [R348, Returns](https://github.com/thantiklermcirony/bounded-observer/blob/92beb6727c08c0a0955a8c8864e81549dad15b58/papers/relay-2026-12-29/Inside-R348/Returns.md) and [R363, Boundaries](https://github.com/thantiklermcirony/bounded-observer/blob/92beb6727c08c0a0955a8c8864e81549dad15b58/papers/relay-2026-12-30/Draft-R363/Boundaries.md) | Recover a labelled algebra with its trace and study possible completions of two named commuting families. The present test begins with a single span with no supplied grouping. |
| [R366, Access](https://github.com/thantiklermcirony/bounded-observer/blob/92beb6727c08c0a0955a8c8864e81549dad15b58/papers/relay-2026-12-30/Draft-R366/Access.md) and [R396, Agreement](https://github.com/thantiklermcirony/bounded-observer/blob/92beb6727c08c0a0955a8c8864e81549dad15b58/papers/relay-2026-12-30/Draft-R396/Agreement.md) | Ask about distance or free motion relative to supplied sites and comparison operations. Limited access can conceal routes. |
| [R412, Depth](../Draft-R412/Depth.md) | Tests much broader families of continuations with longer words under memory or positivity assumptions. Here the special factor identities and a faithful trace make length four sufficient after a pass. |

This is a comparison of mathematical claims and assumptions. It establishes no priority, laboratory feasibility or external verification of the complete result.
