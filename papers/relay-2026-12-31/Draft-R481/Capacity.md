# What survives an entire family of unrecorded histories?

**Daniel John Murray · R481 · [Main paper](Main.md) · [Packing proof in Lean](Capacity.lean) · [One clock](Worst.md)**

## 1. From a return table to a memory size

Use the [starting premises](Six.md) and let an unreported history be any word, including the empty word, in a finite alphabet of reversible elementary trips. Each generator acts unitarily in the representation reconstructed from the return law. The set of allowed words may use only forward steps. There is one encoding, one hidden history, and one decoding, with all final carriers accessible. The reader may design the code knowing the representation. No side information, shared entanglement resource, noiseless bypass channel or observation during the history is supplied.

Let $\mathcal A$ be the complex span of all the word matrices. This is a finite-dimensional unital star algebra. Inverses of unitary generators belong to the span of their nonnegative powers by the characteristic polynomial. Use its finite-dimensional decomposition
$$
 \mathcal H=\bigoplus_i\mathbb C^{n_i}\otimes\mathbb C^{m_i},
 \qquad \mathcal A=\bigoplus_i M_{n_i}(\mathbb C)\otimes I_{m_i}.
$$
The first factor carries the action. The second counts its repetitions. Assume unrestricted physical encoders and decoders on this space.

**Theorem.** A classical choice $j$ with an arbitrary quantum state of dimension $d_j$ associated to that choice can be returned exactly if and only if one can assign each $j$ to a sector $i$ such that
$$
                 \sum_{j\text{ assigned to }i} d_j\le m_i .
$$
This criterion is the same for certain success and for a decoder allowed to announce failure, requiring exactness on every success and some positive success for each choice. For equal dimensions $d$ the maximum number of choices is $\sum_i\lfloor m_i/d\rfloor$. One quantum memory has largest dimension $\max_i m_i$. It suffices for the unknown history to range over every word of length at most $D^2-1$, with positive weight on each, where $D=W(1)$. This is a sufficient support and can be very large. Mere uncertainty about a few words has different thresholds, as [the clock example](Clock.md) shows.

## 2. Why allowing failure cannot buy another memory slot

Let $E_{ja}$ be encoding Kraus operators for label $j$, and $L_{jb}$ successful decoding Kraus operators returning that label. The input qudit can be entangled with an outside reference. For each allowed history $U$, exactness forces
$$
   L_{jb}UE_{ja}=\gamma_{jba}(U)I_{d_j},
   \qquad L_{jb}UE_{ka}=0\quad(k\ne j).
$$
Indeed on a maximally entangled input the correct block is a positive multiple of a rank-one projector, and prohibited outputs have zero probability. Both matrix constraints extend linearly to the span. Some correct product for each label has to be nonzero. By expanding it in matrix units in the displayed decomposition, there are a sector $i$, row and column $\mu,\nu$ and a pair of Kraus indices for which the product is nonzero on $|\mu\rangle\langle\nu|\otimes I_{m_i}$ supported in that sector.

Assign $j$ to this sector. Restrict its selected encoder to the $\nu$ output row, giving $B_j:\mathbb C^{d_j}\to\mathbb C^{m_i}$. Restrict its decoder to input row $\mu$ and divide by the nonzero scalar to get $R_j$ with $R_j B_j=I$. For every other label $k$ assigned to this sector, use the matrix unit with row $\mu$ and column $\nu_k$ instead. The wrong-label equation gives $R_j B_k=0$. The images are therefore in direct sum. Applying all $R_j$ to a vanishing sum of encoded vectors proves this explicitly. The [Lean proof](Capacity.lean) establishes the resulting dimension bound even for unequal block sizes.

Conversely allocate mutually orthogonal subspaces of the required sizes in each repetition factor, prepare any normalized vector in the first factor, and encode into those subspaces. Each actual word is unitary on each first factor with identity on the second. Read the sector and assigned subspace, discard the first factor, and invert the encoding. This gives certain success for every history. This direction uses the freedom to select an encoding. A **fixed** launch may offer only rare exact success.

## 3. The finite return data suffice

Let $V_k$ be the span up to word length $k$. It starts at dimension one for $D>0$ and never exceeds $D^2$. Equality of two successive spaces means that multiplying by any generator preserves the space, hence it is already the entire algebra. Consequently $V_{D^2-1}=\mathcal A$. The proof above needs no probability distribution beyond support on a spanning set.

The multiplicities are recoverable from the original return function, assuming its law holds globally. Select a word basis with the positive Gram table $`G_{uv}=W(u^*v)`$. In the matrix model its null vectors are exactly zero linear combinations. Determine generator multiplication on that basis from $`W(u^*gv)`$ by solving with the Gram matrix. All queried histories have length at most $2D^2-1$, counting reverses too. The table $`W(u^*v^*)`$ similarly recovers the adjoint operation. Evaluate longer products by composing the multiplication maps. Center and minimal central projections now belong to a specified finite algebra. For each minimal central projection $p_i$,
$$
      n_i^2=\dim(p_i\mathcal A),\qquad
      m_i=W(p_i)/n_i
$$
using linear extension of $W$. This computes the capacity from the return data alone, invariant under representation coordinates. It assumes exact data and does not certify the premise of exchange positivity from a fixed finite fragment. Numerical ranks near an extra symmetry can be ill conditioned.

**Worked example.** In [the exact reconstruction](capacity.py) two involutions generate a test family with four one-dimensional sign representations and one noncommuting pair of two-by-two matrices. The reconstruction routine sees only a return query. It grows the word Gram basis, solves for multiplication and verifies central projector relations there. In this family $(xz)^2$ is a central involution. On its positive block the generators commute and split into signs. The negative ideal has dimension four when present and is noncommutative, so is a single two-by-two algebra. Absent sectors contribute zero. These structural tests are specific to this family. [Six examples](capacity.txt) reproduce the hidden multiplicities. Two 20-dimensional devices with the same eight-dimensional word span support respectively six and five classical labels each carrying a qubit. Here the implementation checks one extra word layer to detect stabilization, costing at most ten letters for those two cases.

**An important access failure.** If the reader can use only effects in $\mathcal A$, all states differing solely on a repetition factor have identical probabilities. The count above is then an available-space bound. Reading it needs extra apparatus. In [the three-carrier experiment](Six.md) the required slot permutations are specified and have a concrete implementation premise. The positivity of their comparison table and the laboratory capability of applying coherent controls are distinct inputs.

## 4. An exact averaging law even with noncommuting steps

There is an additional way to interpret the result. Take the closure of the positive word matrices inside the compact unitary group. It is a group. For each matrix in the closure, positive powers approach identity along a sequence by compactness and differences of large exponents. The preceding powers approach its inverse. Average conjugation over this group with normalized Haar measure. The resulting channel preserves exactly the commutant of the word action. Equivalently it retains the sector, discards the first factor within each sector, and replaces it with a maximally mixed state. To see this, the average is fixed by all conjugations, preserves every expectation in the commutant and the trace pairing there is nondegenerate.

A finite mixture of **actual forward words** realizes that same channel. In the real affine span of the conjugation maps, the group average is in the relative interior of their compact convex hull. Otherwise a proper supporting functional would be extremal at the average. Its continuous nonnegative deviation would have zero Haar integral, forcing equality everywhere. Choose a small cross-polytope around the interior point in that affine span and express its vertices as finite convex combinations of group maps. Approximate the finitely many maps by word maps. The point remains in the resulting convex hull since the cross-polytope contained a relative ball. In dimension zero any word works. Carathéodory reduction needs at most $D^4+1$ words. This bounds the **number** of histories in the mixture. Their maximum length need not have a bound depending only on $D$, as two nearly equal phases already illustrate. The shorter spanning argument in Section 3 addresses a different question.

The same average can be deliberately applied after any hidden word, giving the identical effective channel. For guarantees tested by linear scores, the adversary can force this experiment and a reader can realize it for every word. This gives a common reduction for classical discrimination and quantum recovery, including external references. An arbitrary partial readout may destroy the reader's ability to implement the averaging. Multiple uses of the same hidden word require averaging the **joint representation**, which can leave additional memory.

## 5. Where this meets the three carriers

With one arbitrary unknown common rotation on $k$ identical carriers the relevant algebra is generated by $U^{\otimes k}$. For all unitaries on $\mathbb C^D$, Schur–Weyl duality identifies its commutant with the permutation algebra. At $k=1,2$ that algebra is commutative, so all $m_i=1$. At $k=3$ the two-dimensional standard permutation representation occurs whenever $D\ge2$, and no larger irreducible permutation representation occurs. Thus three is the first number that guarantees one exact qubit under arbitrary common rotations. The span stabilizes after a finite selection of these rotations. For three **independent** arbitrary rotations the generated algebra is full, giving no qubit. A single known step with unknown age is a smaller set again. For example the two orders of two distinct eigenvectors have the same product phase under $U^t\otimes U^t$. They already protect a qubit if the encoding can use that eigenbasis.

**Prior work.** The algebra decomposition and the use of noiseless subsystems are established, as are [hybrid quantum memory shapes](https://arxiv.org/abs/quant-ph/0203105), [collective rotation codes](https://arxiv.org/abs/1306.0981), [twirling channels](https://arxiv.org/abs/2005.07056) and [their zero-error codes](https://arxiv.org/abs/2311.16349). The point of this calculation is to follow the programme's return data through a bounded word span to a single-use packing statement, with failure flags, unequal labels and explicit access assumptions. No priority claim is made.
