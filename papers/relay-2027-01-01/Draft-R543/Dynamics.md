# Can the records tell us what the readers are made of?

**Daniel John Murray · Bounded Observer R543 · Spectral inverse problem**

[Integer search and matrix checks](dynamics.py) · [Transcript](dynamics.txt)

Three readers store a message that only the three together can identify. Imagine giving them a second, distinguishable way of doing this, using the same physical levels. What must be true of the levels themselves?

There is a conditional answer that does not require assuming the R542 ring, a Fourier read, a particular energy spectrum or a geometry for the readers. With independent free evolution and distinct local energies, fitting the **largest possible fraction** of these records selects three levels at each reader and a common spectrum up to shifts. The spectrum's numerical gaps remain free. Allowing pair interactions changes the answer dramatically. Even arbitrary mismatched local fields can then hold the very same six messages.

## 1. What is counted

Take three distinguishable quantum systems of equal dimension $d\ge2$ and a free generator

$$
 H_0=H_A\otimes I\otimes I+I\otimes H_B\otimes I+I\otimes I\otimes H_C.
$$

Each local Hamiltonian has $d$ distinct energies. Subtract its own mean energy so that its trace is zero. This is a choice of origins.

One **alphabet** consists of $d$ mutually orthogonal pure states. Each state is stationary, so its projector commutes with $H_0$. Every two-reader reduced density matrix is independent of the message **within** the alphabet. The three readers together can distinguish all messages by a joint measurement. Take $k$ such alphabets with all $kd$ states mutually orthogonal across and within alphabets. Pairs may learn which alphabet is in use. This is a storage condition. Separated readers with restricted measurement access face an extra requirement.

**Theorem.** The fraction of the $d^2$ possible ordered pairs of local energy labels occupied by the stationary alphabets is $k/d$, and

$$
 \boxed{3k\le 2d.}
$$

Equality occurs exactly for $d=3$, $k=2$ and common centered local spectra, in the sense that these are necessary and suffice to construct a saturating family. In dimension three, the existence of two alphabets alone forces the spectral agreement. The two occupied subspaces then consist of the two cyclic orders of the three different energy labels. Each alphabet uses ternary Fourier phases up to row and column names and phases.

The extremum compares a specified fraction across choices of $d$. Nothing here says that nature maximizes it. The equal local dimensions, pure states, complete alphabets, additive generator, nondegenerate local levels, exact hiding and orthogonality are substantive inputs.

## 2. Recovering the basis

Fix an alphabet $\psi_0,\ldots,\psi_{d-1}$. Write $\psi=\psi_0$. Equality of the reductions on the other two readers gives a unitary $U_X^q$ on each single reader $X$ taking $\psi$ to $\psi_q$. This follows directly by expanding both purifications in the same eigenbasis of the common two-reader density matrix and matching the orthonormal partner vectors for its positive eigenvalues. Extend the map by a unitary off their span. The single-reader reductions also agree across messages, so their supports are invariant under the respective unitaries.

These local encoders commute on their own supports. For instance, suppressing identity factors,

$$
 U_A^q U_A^p\psi
 =U_A^q U_B^p\psi
 =U_B^p U_C^q\psi
 =U_C^q U_A^p\psi
 =U_A^p U_A^q\psi .
$$

An operator on $A$ killing $\psi$ must vanish on the support of its reduction, by the same purification expansion. Thus each reader has a simultaneous eigenbasis on that support. In any nonzero coefficient of $\psi$ the three local eigenvectors must have the same list of eigenvalues over $q$, since every reader implements the same change of message.

Group terms of $\psi$ by these lists. Each list contributes one fixed vector multiplied by a phase for each message. To obtain $d$ orthogonal messages we need at least $d$ different lists, and there are at most $d$ on each reader. Every list therefore occupies exactly one dimension per reader. We obtain

$$
 |\psi_q\rangle=\frac1{\sqrt d}\sum_{i=0}^{d-1} h_{qi}|a_i,b_i,c_i\rangle,
 \qquad |h_{qi}|=1,\qquad hh^\dagger=dI .
$$

Indeed the coefficient matrix in this product-word basis is square with orthonormal rows. Its columns are unit vectors and each column has equal moduli over all rows. For $d=3$ removing row and column phases makes the first row and column ones. The other rows each sum to zero, so their last entries are the two distinct nontrivial cube roots of unity in opposite orders. Thus the ternary Fourier structure follows without prescribing the measuring basis.

This argument is a direct special case of the structure of locally undetermined pure states studied by [Feng, Duan and Ying](https://arxiv.org/abs/0808.2938). The extra problem here is what simultaneous stationary families imply for unknown free fields.

## 3. From the basis to the energies

Changing one letter of a word $|a_i,b_i,c_i\rangle$ cannot give the same product word as changing one letter of a different word. The two originals differ at all three positions. By additivity, the coefficient of each such one-letter change in $H_0\psi$ comes from exactly one local matrix element. As $\psi$ is an eigenstate, every off-diagonal entry in each of the three recovered bases must vanish. The $d$ diagonal sums must all agree. Their mean is zero by centering. In particular all words used have total energy zero.

Each alphabet thus occupies $d$ matched product words, using every local energy index exactly once on every reader. Conversely any such zero-sum matching supplies an alphabet by Fourier phases. The local energy bases are common to all alphabets since each spectrum is simple. Orthogonal alphabets must have disjoint matchings, since each spans its entire matching. Even a shared **pair** of indices would force the same third index by total energy and simplicity. This explains the $kd$ distinct pairs being counted.

Let $M>0$ be the maximum absolute centered local energy over all readers and indices. Suppose that value in absolute magnitude occurs at energy $a$ on $A$, permuting the readers if necessary. Each of the $k$ matching words that uses $a$ needs two partners. The $k$ partners on $B$ are distinct, as are those on $C$. The partners' sums across the two readers total $-ka$. Centering gives

$$
 ka=\sum_{\text{omitted on }B} b+\sum_{\text{omitted on }C} c,
 \qquad kM\le2(d-k)M .
$$

At equality all omitted terms are equal to $a$. Simple levels allow just one such omitted term per reader. Thus $d-k=1$ and $3k=2d$, forcing $d=3,\ k=2$.

It remains to show agreement of the **whole** spectra. Name the first matching $(i,i,i)$ for $i=0,1,2$. The second has form $(i,\sigma i,\tau i)$. Neither permutation can have a fixed point by pair exclusion. They cannot coincide either. Up to cyclic naming they are the two opposite three-cycles. We have, with indices modulo three,

$$
 a_i+b_i+c_i=0,\qquad a_i+b_{i+1}+c_{i-1}=0.
$$

Subtracting gives $b_{i+1}-c_i=b_i-c_{i-1}$. The constant is zero by centering. It follows that $c_i=b_{i+1}$ and $a_i=b_{i-1}$. Conversely the six permutations of any three distinct common centered levels split into the two requisite matchings. Each word uses all three levels. No further matching can occur, since another zero-energy triple would have to repeat a level, and the only possible repetition is three copies of zero. Such a word cannot extend to a matching with the remaining levels.

**One alphabet is insufficient.** The three centered local spectra $(-4,1,3)$, $(-6,1,5)$ and $(10,-2,-8)$ admit the matching of equal indices, despite unequal gaps.

## 4. How much does a small error permit?

Keep $d=3$ and the exact pure hiding and orthogonality of the two alphabets. Allow an interaction $W$ and imperfect stationarity. For just one chosen state $\psi$ in each alphabet define

```math
 \eta=\max_{\text{two chosen states}}\mathrm{sd}_{\psi}(H_0+W)+\|W\|_{\rm op},
 \qquad \gamma=\min_{\text{local distinct levels}} |E_i-E_j|.
```

The minimum is over pairs **within** one reader, then over readers. If $`\gamma>8\sqrt3\,\eta`$, the three centered spectra can be aligned so that corresponding entries of any two differ by at most

```math
 \boxed{16\sqrt3\,\eta/3.}
```

This uses an energy spread or a bound on it. Exact stationarity of a mixed state need not bound its spread.

**Proof.** In each alphabet's bases from section 2, let $D_i$ be the sum of the three diagonal entries at index $i$. The one-letter changes are mutually orthogonal. The local reductions are $I/3$, so the mean bare energy is zero and

```math
 3\mathrm{sd}_\psi(H_0)^2
 =\sum_i D_i^2+\sum_{X=A,B,C}\sum_{i\ne j}|(H_X)_{ij}|^2 .
```

Projecting $H_0\psi=(H_0+W)\psi-W\psi$ orthogonally to $\psi$ shows that the bare spread is at most $\eta$. Set $`u=\sqrt3\,\eta`$. Each local basis vector has residual at most $u$ at its diagonal entry, hence some true level within $u$. The squared weight outside that eigenvector is at most $(u/(\gamma-u))^2<1/49$ by spectral expansion. Assignments are bijective by orthogonality of the basis vectors. Two vectors assigned to the same level even from different alphabets have nonzero overlap, since their squared overlaps with it exceed $1/2$.

The two assigned matchings cannot share a whole tuple, since the respective product vectors belong to orthogonal spans. True centered energy sums have magnitude at most $\delta=4u$, counting the diagonal sum and three assignment errors. Sharing two indices would force a third level difference at most $2\delta<\gamma$, hence the same tuple. The two permutations are again opposite cycles. Write $e_i=a_i+b_i+c_i$ and $f_i=a_i+b_{i+1}+c_{i-1}$. Then

$$
 f_i-e_i=(b_{i+1}-c_i)-(b_i-c_{i-1}).
$$

All three values $b_{i+1}-c_i$ differ pairwise by at most $2\delta$ and sum to zero, so each has magnitude at most $4\delta/3$. Subtracting $e_{i+1}$ and $e_{i-1}$ from $f_i$ gives the same bounds respectively for $a_i-c_{i+1}$ and $a_i-b_{i-1}$. This proves the claim. The constants are sufficient. Their optimality is open.

## 5. A countermodel with pair interactions

Choose **any** three traceless Hermitian local fields $H_X$, even in bases unrelated to the names $0,1,2$. We construct genuine pair terms, each with zero partial traces, which make every permutation word stationary at energy zero. The bare fields remain recoverable by partial traces of the full Hamiltonian. This avoids simply relabeling one-body terms as pair interactions.

For field $h=H_X$ define three traceless Hermitian matrices $D_k$ in the named basis by

```math
 (D_k)_{ii}=
 \begin{cases}h_{ii}& k=i,\\-h_{ii}-h_{kk}&k\ne i,\end{cases}
 \qquad
 (D_k)_{ij}=
 \begin{cases}h_{ij}& k\in\{i,j\},\\-2h_{ij}&k\notin\{i,j\}\end{cases}
 \quad(i\ne j).
```

Then $\sum_k D_k=0$ and $D_i|i\rangle=h|i\rangle$. Add $`\sum_k D_k^{(X)}\otimes|k\rangle\langle k|_Y`$ for each ordered pair $X\ne Y$, with identities elsewhere. Both partial traces vanish. When $X$ carries letter $i$ of a permutation, the other two readers supply exactly the complementary indices. Their combined control on $X$ contributes $-D_i|i\rangle$, canceling the bare action. Summing gives a full Hamiltonian $K$ annihilating the entire six-word space.

Even a demand for an isolated ground space leaves the countermodel. Add a penalty $`B>\|K\|_{\rm op}`$ times the sum of the three pairwise equal-label projectors. This operator before scaling vanishes on the six words and is at least identity on their complement. Subtracting $I/3$ from each pair projector makes it traceless on either factor while changing only the global energy origin. The six-dimensional ground space then has a positive gap to all other states.

In particular, stationary records alone cannot rule out hidden couplings. To infer spectral agreement using this route one must constrain interactions independently, for example through interventions outside the record space. Also, no sum of one- and two-reader terms can select just one hidden message as a unique ground state. All messages of that alphabet have equal energy expectation, so if one attains the ground energy all do. Related ground-state constraints are discussed by [Huber and Gühne](https://arxiv.org/abs/1601.01630).

## 6. Can comparison recover the remaining gaps?

Even with independent evolution, the absolute scale and gap ratio remain unidentified by a large family of comparisons. For example $(-3,1,2)$ and $(-5,-1,6)$ have inequivalent gap ratios. Give all readers the first spectrum in one model and the second in another, using identical local eigenvectors. Keep only the cyclic order for all targets and references, and apply the separate local energy rules of R542.

For any common nonconstant centered spectrum $g$, define $d_i=(g_i,g_{i+1},g_{i+2})$. These three vectors are affinely independent. They sum to zero, have the same nonzero norm and have pairwise inner products $`-\|d_0\|^2/2`$. Thus a string of fixed length has the same joint local totals as another precisely when the occupation counts agree. On the cyclic support the projection onto joint local energy sectors is therefore identical for both models, at **every** length.

Consequently their best invariant joint discrimination scores for fixed cyclic ensembles agree. The cyclic protocols of R542 and the error-free comparison use only these counts and known amplitudes. For the corresponding optimized banks and product copies, the first two readers erase histories within the announced joint counts and the third finishes the read. All these operations are allowed for either spectrum, since two histories with identical counts have equal energy in each lab. Phase encoding for the bank can use the sum of first-reader **mode indices** modulo three, independent of any integer energy units. The optimized guessing and error-free rates on this support coincide for the two dynamics, as do the full transcript distributions of these fixed protocols.

This equivalence has a precise boundary. It concerns ideal score and transcript data in the indicated cyclic comparison, with numeric energy labels and elapsed times unavailable. It makes no equivalence claim for every product-basis intervention or for banks using other orders. For example, in one laboratory compare one lowest and four highest symbols against five middle symbols. The totals coincide for $(-3,1,2)$ and differ for $(-5,-1,6)$. A coherent comparison of those two words within fixed energy is permitted only in the first model. Access to that intervention or an independent clock makes a new experiment possible. The physical availability of this test cannot be inferred merely from the existence of the records.

## Checks and open premises

Run **python -B dynamics.py** with NumPy and assertions enabled. The integer search enumerates centered spectra with minimum shifted to zero before centering and other integer entries at most six, then packs compatible matchings exactly. The remaining checks test the interactions, isolated ground space, spread identity and perturbation bound on finite matrices, plus the cyclic count equivalence for several spectra. The general results above are written arguments. No measurements of nature or independent review are claimed.

A stationary projector is stronger than a readable message. A reader might recover a message for every waiting time while an unobserved part continues moving. The proof uses stationarity of the full state. Its use for physical selection would require a reason for full stationarity, a check on residual interactions and a reason to choose this capacity objective.
