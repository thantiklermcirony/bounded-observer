# What can swap measurements reveal about every labelled motion?

**Daniel John Murray · Bounded Observer · R484 · 31 December 2026 · Written proof and finite checks**

[Main paper](Main.md) · [Pair ambiguity](Every-pair.md) · [Commutation up to phase](Scalar.md) · [Calculation](orientation.py) · [Results](orientation.txt)

Suppose a laboratory can repeat any of several unknown moves, compare carriers by swapping them, and keep the results. It cannot start a carrier pointing in any chosen direction. It cannot run a move backwards. **Can it identify all the moves together?**

Yes, up to exactly three freedoms. Each move can carry an arbitrary scalar phase. The whole laboratory can use a different basis. Finally all matrices can be complex conjugated together. A relative choice of conjugation between two moves can leave a measurable record. There is no need to assume that the moves commute, even up to phase.

## 1. Assumptions and bound

Take $s\ge1$ labelled, repeatable unitaries $U_1,\ldots,U_s$ on one carrier of known dimension $D\ge2$. The [exchange reconstruction](../Draft-R481/Six.md) supplies the matrix language for reversible histories. For this result we also assume the reader can use the following operations in a common laboratory.

* Start independent carriers in $I/D$, store them, permute them and discard them.
* Measure the parity of any swap $S$ with the two projections $(I\pm S)/2$ and the Lüders update. Retain the classical outcomes.
* Choose a forward gate on an individual slot. Calls act as the specified product on distinct slots, including when holding entangled inputs. Other slots may wait unchanged. The same labelled device is available across tests.

Allow classical randomness and signed weights on outcomes. Use exact probabilities. The reader receives no coherent control of which gate runs, calibrated complex reference, pure input state or primitive inverse gate. It has as many fresh local mixed carriers as each finite setting requires.

**Theorem.** Two lists give the same probabilities for all allowed experiments if and only if for one unitary $W$ and scalars $|\lambda_a|=1$ either

```math
 U'_a=\lambda_a WU_aW^\dagger\quad\text{for every }a
 \qquad\text{or}\qquad
 U'_a=\lambda_a W\overline{U_a}W^\dagger\quad\text{for every }a .
```

A finite test suffices. Define
$$
 L=2D^2-1,\qquad B=1+s(D-1).
$$
Each physical setting uses at most **$2LB$ forward calls** and at most $4LB$ slots carrying the paired trace factors, plus local mixed auxiliaries. The number of swap measurements and total slots per realization can also be kept linear in $LB$. The weights, numbers of possible settings and repetitions for useful precision may be very large.

**What cannot be seen.** Each gate phase cancels in its action on density matrices. A common basis change commutes with slot permutations and their parity projectors, and preserves the mixed starts and all final traces. Entrywise conjugation preserves those real controls and takes each unnormalized branch state to its conjugate. Its trace is a real probability. The same argument applies to any fixed transcript in an adaptive protocol. This proves one direction. The rest of the paper proves the converse.

## 2. Read a balanced product of traces with forward calls

Write words using letters $U_a$ and $U_a^\dagger$. A product of traces is **balanced** if each label occurs equally often with and without the dagger across the whole product. A conjugated trace is just the trace of the reversed word with all daggers toggled. Empty traces give known factors $D$.

Suppose the product has $2N$ letters. Match each forward occurrence to a daggered occurrence of the same label. Put the letters on separate slots, let $S$ be the product of the $N$ matched swaps and let $A$ apply each forward gate on its own slot, with identity on its partner. Put $G$ equal to the tensor product of the indicated letters, daggers included. Thus
$$
 A S A^\dagger=G S,\qquad S G S=G^\dagger .
$$
Indeed on one matched pair $(U\otimes I)S(U^\dagger\otimes I)=(U\otimes U^\dagger)S$. The adjoint comes from the density matrix evolution of **one forward call**.

Measure the matched swap parities on the initial mixed pairs. Weighting each unnormalized branch by the product of signs inserts $S/D^{2N}$ because the difference of the two swap projectors is the swap. After the calls this becomes $GS/D^{2N}$. Take a permutation $P$ contracting the trace words, so their product is $\mathrm{Tr}(PG)$. For a trace with consecutive slots $1,\ldots,r$, use the map $|j_1,\ldots,j_r\rangle\mapsto|j_2,\ldots,j_r,j_1\rangle$. The diagonal sum then multiplies the matrices in the stated order. Use disjoint cycles for separate traces.

The signed effect
$$
 Y=\frac{SP+P^{-1}S}{2}
$$
is the symmetric part of the real permutation $SP$. It is available by [R483's local synthesis](../Draft-R483/Bundle.md). Weighting by the initial signs and restoring $D^{2N}$ gives

```math
 \mathrm{Tr}(YGS)
 =\tfrac12\left[\mathrm{Tr}(PG)+\mathrm{Tr}(P^{-1}G^\dagger)\right]
 =\mathrm{Re}\,\mathrm{Tr}(PG).
```

This is a real linear combination of ordinary outcome probabilities. In particular it works when $\mathrm{Tr}(PG)$ is nonreal.

For the resource count, break each cycle of $SP$ of length $r\ge3$ into $r-2$ triples with $r-3$ swap joins as in R483. In the symmetric part only terms with an even number of skew triples survive. Pair them on disjoint slots before joining. Each pair has the [fixed seven-carrier implementation](../Draft-R483/Main.md), and symmetric triples and isolated transpositions have constant cost. Reversing the construction for the effect restores known mixed-state factors in the weights. There are at most $2N$ triples in a term. A single term requires only linearly many local controls and slots. One may sample terms with known positive probabilities and divide their weights by the sampling probabilities.

## 3. A determinant removes the continuous phase freedom

Choose phases mathematically so that $V_a=\eta_a U_a$ has determinant one. Thus $\eta_a^D=(\det U_a)^{-1}$. There are $D$ choices per generator. We never have to implement $V_a$ or measure $\det U_a$ by itself.

Let $`z_i=\mathrm{Tr}\,w_i(V)`$ for a finite list of words of length at most $L$. Write $e_i\in\mathbb Z^s$ for the vector of forward counts minus dagger counts in that word, and $v_i=e_i\bmod D$ for its **charge**, an element of $F=(\mathbb Z/D)^s$. Independent changes of the chosen roots act on $z_i$ by a character evaluated at $v_i$.

Consider a monomial $R$ in the $z_i$ and their conjugates of total degree $d$. Subtract the charges of the conjugated factors. Suppose the resulting sum vanishes in $F$, so its signed integer counts are $D t_a$. With $M(U)$ the same product on the original matrices,
$$
 R=M(U)\prod_a(\det U_a)^{-t_a}.
$$
For a negative determinant power use $\det U_a^\dagger$ raised to its positive magnitude. For any $D$ by $D$ matrix $X$ use
$$
 \det X=\frac{1}{D!}\sum_{\pi\in S_D}\mathrm{sgn}(\pi)
              \prod_{C\text{ cycle of }\pi}\mathrm{Tr}(X^{|C|}).
$$
Indeed the alternating projector on $D$ tensor slots has rank one and $X^{\otimes D}$ acts there by $\det X$. Taking its trace after expanding the projector gives the formula.

Every resulting term is balanced. If $M$ contains $h\le Ld$ letters, the correction adds $D\sum_a |t_a|\le h$. Section 2 reads the real part of each term with at most $h$ calls. The coefficients are real, so we obtain $`\mathrm{Re}\,R`$ with the same per-setting bound. Each determinant sum can also be sampled by a uniformly random permutation with its sign recorded.

## 4. Few relations suffice to recover relative phases

First read all $|z_i|^2$ by Section 2. They require at most $L$ calls per setting. Drop zero coordinates, keeping their labels for later. Process the other coordinates in a fixed order. Start with the zero subgroup $H_0$ of $F$. Select a charge when it lies outside the subgroup built so far, and call the selected indices $i_1,\ldots,i_p$. Write
$$
 H_j=H_{j-1}+\langle v_{i_j}\rangle,\qquad
 k_j=\mathrm{ord}(v_{i_j}+H_{j-1})\text{ in } F/H_{j-1}.
$$
Each $k_j$ divides $D$ and is at least two. The product $\prod_j k_j=|H_p|\le D^s$. Each element of $H_j$ is uniquely expressible as a sum of the first $j$ selected charges with coefficients $`0\le b_\ell<k_\ell`$. Reduce the last coefficient in the cyclic quotient and continue in the preceding subgroup.

For a selected coordinate write $`k_jv_{i_j}=\sum_{\ell<j} b_\ell v_{i_\ell}`$ with these coefficients. For an unselected coordinate write $v_i=\sum_\ell b_\ell v_{i_\ell}$. Use respectively

```math
 R_{i_j}=z_{i_j}^{\,k_j}\prod_{\ell<j}\overline{z_{i_\ell}}^{\,b_\ell},
 \qquad
 R_i=z_i\prod_\ell\overline{z_{i_\ell}}^{\,b_\ell}.
```

Each has charge zero. Empty products are allowed. The degrees obey
$$
 \deg R_i\le 1+\sum_j(k_j-1)
 \le 1+\frac{D-1}{\log D}\log |H_p|\le B .
$$
Here $(x-1)/\log x$ increases for $x>1$, since $\log x-1+1/x$ is positive there. This includes an empty selected list by direct evaluation.

Read $`\mathrm{Re}\,R_i`$ and $\mathrm{Re}(R_i\overline{R_j})$ by Section 3. The latter degree is at most $2B$, giving the claimed $2LB$ calls. Subtracting $`\mathrm{Re}\,R_i\mathrm{Re}\,R_j`$ gives the matrix of products of imaginary parts. This fixes those parts up to **one common sign**. In fact, the magnitudes of $R_i$ are already known. If any imaginary part has positive magnitude, one row for such an index suffices. If none does, no paired readings are needed.

To see why no other ambiguity survives, compare two candidates. Conjugate one whole list if necessary to align the $R_i$. The ratios $`\rho_i=z'_i/z_i`$ of nonzero coordinates have modulus one. Equality of the relations gives

```math
 \rho_{i_j}^{\,k_j}=\prod_{\ell<j}\rho_{i_\ell}^{\,b_\ell},
 \qquad \rho_i=\prod_\ell\rho_{i_\ell}^{\,b_\ell}
                 \quad(i\ \text{unselected}).
```

Consequently $v_i\mapsto\rho_i$ defines a character on $H_p$. At each selected step assign the indicated value to the new generator. A multiple belongs to the old subgroup exactly when its coefficient is divisible by $k_j$, and the first relation ensures consistency at that multiple. This proves the assertion inductively, including repeated charges.

Extend this character to $F$ by adjoining any missing standard generators one at a time. If the new generator has relative order $k$, assign it a unit complex $k$-th root of the value already assigned to its $k$-fold multiple. The same argument proves consistency. On $F$ each generator value is a $D$-th root of unity. Rephasing the second determinant-one list by the inverse character values now makes every complex trace agree, including the zeros.

The argument is constructive at the level of the trace list. Pick a common imaginary sign and choose the selected $z_{i_j}$ successively using the indicated roots and known magnitudes. Solve for each remaining $z_i$ from its relation. Different valid choices give the stated freedoms.

## 5. From traces to all the labelled devices

Use all words through length $L$, including formal adjoints. The following short argument recalls [R481, Section 3](../Draft-R481/Capacity.md). The positive word span through length $j$ begins at dimension one and stops increasing by $j=D^2-1$. Once two successive spans coincide, left multiplication by every generator preserves that span. It contains the whole generated algebra. The adjoint of a unitary also belongs to the positive span by its characteristic polynomial.

Choose a basis of words $u$ of length at most $D^2-1$, including identity. Its Gram entries $\mathrm{Tr}(u^\dagger v)$ and the multiplication data $\mathrm{Tr}(u^\dagger V_a v)$ are among the traces just aligned. Equal Gram entries give an isometry between the two word bases. Inverting the Gram matrix gives the same left multiplication matrices for each labelled generator. The isometry takes identity to identity and intertwines all products. It preserves adjoints because it carries each unitary and hence its inverse to the corresponding pair. It preserves trace by pairing with identity.

A trace-preserving star isomorphism of these concrete finite matrix algebras is implemented by a common unitary. Indeed corresponding diagonal matrix units have equal ranks by their traces. Choose unitary identifications on the first diagonal space of each simple block and transport the chosen bases to the other diagonal spaces using the matching matrix units. The combined basis identification intertwines every matrix unit. Undoing the phase and orientation choices gives exactly Section 1. To construct one representative from the recovered algebra, take one copy of each simple matrix block for each unit of rank of a minimal diagonal projection in that block, as in [R481](../Draft-R481/Capacity.md).

**An adaptive shortcut.** One can avoid the full list of words. Begin the basis with identity. For each accepted basis word $v$, queue its $s$ children $V_a v$. Test a candidate by adding its row and column to the current Gram matrix, using Sections 3 and 4 on the accumulated list of trace coordinates. Accept it if the rank rises. That decision is unchanged by rephasing words or common conjugation. Stop at $D^2$ basis elements or when the queue empties. In the latter case each generator preserves the span. At size $r$ the longest basis word has length at most $r-1$, so the length bound still holds. Finally add all multiplication data and align the accumulated traces together.

At most $sD^2$ candidates need a rank test. Each needs at most $D^2$ new trace coordinates since the diagonal is known. At most $sD^4$ final multiplication entries are needed. Thus $O(sD^4)$ distinct trace coordinates suffice adaptively. If coordinates are processed in arrival order, previously formed relations persist because the selected subgroups only grow and earlier expansions have zero new coefficients. The single imaginary reference row can also be retained. This gives a linear number of weighted means in the number of coordinates, allowing randomized settings. These counts offer no uniform shot bound near zero traces or rank changes.

## 6. A relative conjugation leaves a number

Let $D=3$ and $U=\mathrm{diag}(1,1,i)$. Compare the two lists $(U,U)$ and $(U,\overline U)$. For one labelled gate the determinant-corrected relation is

```math
 R(U)=(\mathrm{Tr}\, U)^3/\det U=11-2i .
```

Replacing that gate by its conjugate preserves the real part 11 and the squared magnitude 125. Yet $\mathrm{Re}(R_1\overline{R_2})$ reads **125** in the first list and **117** in the second. Each term of the determinant expansion uses six forward calls. These are rescaled signed means. A simpler pair test also separates these particular lists. The point of the example is to exhibit how one imaginary sign is tied to another.

[The calculation](orientation.py) checks 192 four-slot contractions directly on basis vectors, the six determinant terms for $U$, and the two cross terms by expansion. It also enumerates five finite phase grids, comparing the proposed relation readings against independent root phases and common conjugation. The grid tests concern the algebra of nonzero coordinates and do not assume every phase tuple is realized by physical gates.

For a second three-level device the calculation takes two noncommuting determinant-one gates. The first sends the three basis vectors to $i|1\rangle, |0\rangle, i|2\rangle$ in order, and the second to $-|0\rangle, |2\rangle, |1\rangle$. An adaptive Gram search requests 212 distinct word traces, 146 nonzero, with maximum length nine. The script forms the exact real invariant readings for those requests, recovers both possible orientations using Gaussian integer roots available in this example, and replays the search from each recovered table. Each produces the same nine-word basis. This part checks the algebraic reconstruction from simulated means. It does not build the much larger physical circuits for every mean. See the [recorded output](orientation.txt).

The trace criterion has classical precedents in [simultaneous unitary similarity](https://arxiv.org/abs/1701.08826). The relation argument is related to [separating monomials for finite abelian groups](https://arxiv.org/abs/1602.06597). The result here connects those questions to the specified real swap controls and a forward-call budget. It does not identify a fluctuating ensemble, certify repeatability, select the dynamics of nature or give a noise tolerance. Finite checks accompany the written proof. No priority claim is made.
