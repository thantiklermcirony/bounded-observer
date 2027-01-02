# The first failure of a perfect qubit can occur at exactly step $d-1$

**R562 · Candidate correction · Written proof for independent review**  
[Full paper including joint bounds](paper/SharpLifetimes.pdf) · [Exact checks](chain.txt)

Let $\Phi(X)=\sum_i A_i X A_i^\dagger$ be a primitive unital trace-preserving quantum channel on $M_d$, $d\ge2$. Primitivity means some power maps every nonzero positive matrix to a positive definite matrix. For a Kraus family $B_i$ of $\Phi^n$ write

```math
 S_n=\mathrm{span}\{B_i^\dagger B_j\}_{ij},
 \qquad
 \mathcal D_n=\{X:\|\Phi^n(X)\|_F=\|X\|_F\}.
```

Here $\mathcal D_0=M_d$ with the subscript zero indicating time. Let $q(\Phi)$ count the **first failed power** for transmitting a quantum code of dimension at least two with exact recovery, unassisted and in a single use of that power.

**Theorem.** The algebra $\mathcal D_{d-1}$ is abelian. If $S_{d-1}$ is a unital star algebra, then $q(\Phi)\le d-1$. In particular this holds when all the $S_n$ are algebras. More generally whenever $S_n$ is an algebra the largest perfect quantum code dimension satisfies $`K_n\le\max\{d-n,1\}`$. A single family attains the whole dimension profile for every $d\ge2$.

This differs by one from the bound reported for Proposition C.12 of [Singh, Rahaman and Datta](https://quantum-journal.org/papers/q-2025-11-14-1910/pdf/#page=27) under the first-failure convention. The proof below stands independently of how that paper counts steps. The quantum cutoff and the last surviving classical pair can occur at very different times.

## 1. Two inclusions at each step

Expanding commutator squares and using both normalization identities gives

```math
 \sum_{i,j}\|[B_i^\dagger B_j,X]\|_F^2
   = 2\|X\|_F^2-2\|\Phi^n(X)\|_F^2.
```

Thus $\mathcal D_n=S_n'$ is a unital star algebra even when $S_n$ is not an algebra. The channel is contractive in Frobenius norm. Equality through $n+1$ forces equality through $n$, and also forces equality for the last $n$ steps starting at $\Phi(X)$. Hence there are **two** unital injective star homomorphisms from $\mathcal D_{n+1}$ into $\mathcal D_n$,

$$
 X\longmapsto X,\qquad X\longmapsto\Phi(X).
$$

For the second, injectivity follows from norm preservation at the first step. Multiplicativity on $\mathcal D_1$ follows by commuting $X$ past $A_i^\dagger A_j$ in the expansion of $\Phi(X)\Phi(Y)$, giving $\Phi(XY)$. Adjoint preservation is automatic. No common conjugating unitary needs to be chosen.

## 2. Count the internal dimensions beyond the first in each block

For a finite-dimensional unital star algebra $\mathcal A\simeq\bigoplus_i M_{a_i}$ define

```math
 P(\mathcal A)=\sum_i(a_i-1),\qquad
 z(\mathcal A)=\sum_{i:\,a_i>1}1_i .
```

The second expression is the sum of the units of the nonabelian summands. Block sizes are abstract simple dimensions, with no factor from the number of copies in the ambient representation.

**Inclusion lemma.** For a unital injective star homomorphism $\iota:\mathcal B=\bigoplus_j M_{b_j}\to\mathcal A$, let $r_{ij}$ count copies of block $j$ in the restriction to target block $i$. Then $a_i=\sum_j r_{ij}b_j$ and each row and column sum is at least one. Direct subtraction gives

$$
 P(\mathcal A)-P(\mathcal B)
 =\sum_i\left(\sum_j r_{ij}-1\right)
  +\sum_j(b_j-1)\left(\sum_i r_{ij}-1\right)\ge0.
$$

If equality holds, each row has a single 1 and each column for $b_j>1$ has a single 1. Thus every nonabelian block maps onto precisely one nonabelian block of the same size, with only scalar blocks allowed to repeat. In particular

$$
 \iota(z(\mathcal B))=z(\mathcal A).
$$

If also $z(\mathcal A)=1$, the homomorphism is onto.

## 3. A plateau is impossible while a nonabelian block survives

Suppose $P(\mathcal D_{n+1})=P(\mathcal D_n)>0$. Applying the inclusion lemma to both maps gives

$$
 z(\mathcal D_{n+1})=z(\mathcal D_n)=\Phi(z(\mathcal D_{n+1})).
$$

A nonzero fixed projection is the identity by primitivity. Hence all target blocks are nonabelian and both inclusions are onto. It follows that $\mathcal D_{n+1}=\mathcal D_n$ and $\Phi$ acts on this algebra by an automorphism. A nontrivial projection in it would remain a nontrivial projection for every power, again contradicting primitivity. Such a projection exists because the algebra contains a nonabelian block.

Consequently $P(\mathcal D_n)$ decreases by at least one per step until it reaches zero, after which it stays zero. Since $P(\mathcal D_0)=d-1$,

```math
 P(\mathcal D_n)\le \max\{d-1-n,0\}.
```

This is the step missing from a bare strict-chain argument. Merging scalar blocks alone can give a strict inclusion of abstract algebras with no decrease of $P$. Both embeddings into the same predecessor and primitivity exclude that possibility before abelianness.

## 4. From the algebra to a quantum code

When $S_n$ is an algebra, finite-dimensional double commutation gives $S_n=\mathcal D_n'$. Write $\mathcal D_n\simeq\bigoplus_i M_{a_i}$, with copy counts $h_i$ in the ambient representation. Its commutant then contains the projectors $I_{a_i}\otimes |j\rangle\langle j|$ on individual copies for $1\le j\le h_i$. A code projection $Q$ of rank larger than $\max_i a_i$ would require $QYQ$ to be scalar on the code for every $Y\in S_n$ by the exact recovery condition. Indeed composing the channel with a recovery gives the identity on the code, so each composite Kraus operator restricts there to a scalar times the inclusion by preservation of every pure ray and linearity. Summing over recovery indices gives precisely the scalar compressions of the Kraus products. For each individual copy projector the required scalar would have to vanish by rank. Summing the projectors gives $Q=0$, a contradiction.

This subspace argument also covers arbitrary trace-preserving encoders. For a perfect scheme the recovered channel is the identity on the logical system. Each Kraus composition through a fixed encoder branch is proportional to identity by the same pure-ray argument. Summing the adjoint products over all downstream branches shows that the chosen encoding Kraus operator is a scalar times an isometry. Any nonzero branch gives a perfect subspace code after normalization and, if needed, re-encoding the recovered logical state into that subspace.

Conversely the largest block of $\mathcal D_n$ provides a perfect code of dimension $\max_i a_i$ even without the algebra assumption on $S_n$. The products act as identity on the block's matrix factor tensored with some operators on its multiplicity factor. Fix one multiplicity vector and take the full matrix factor. The scalar compression condition holds. To see sufficiency, unitarily mix the Kraus operators to diagonalize their positive matrix of compression scalars. Each nonzero resulting restriction is a scaled isometry, and their ranges are orthogonal. Reading the range and undoing its isometry recovers the code.

Hence whenever $S_n$ is an algebra,

$
 K_n=\max_i a_i\le 1+P(\mathcal D_n)\le\max\{d-n,1\}.
$

Thus for the all-powers algebra class the first quantum failure is exactly the first time $P(\mathcal D_n)=0$. More generally after any time $k$ the algebra becomes abelian by $k+P(\mathcal D_k)$. Without an assumption that the operator system fills its generated algebra at the relevant time, abelianness alone is not used here to rule out every code.

## 5. Sharpness and the counting convention

Use the rotating one-line dephasing family in the [companion source note](Sources.md), also described in R561. Write $e_0,\ldots,e_{d-1}$ for the coordinate basis, $W e_j=e_{j+1}$ for $`j<d-2`$, and $W e_{d-2},W e_{d-1}=(e_0\pm e_{d-1})/\sqrt2$ respectively. Dephase between $e_0$ and its complement and then conjugate by $W^\dagger$. In the rotating output frame the first $n\le d-1$ dephasings single out $n$ coordinate axes. Hence $\mathcal D_n\simeq\mathbb C^n\oplus M_{d-n}$ and $P(\mathcal D_n)=d-1-n$. The untouched block carries $d-n$ dimensions through power $n$, including a qubit through $d-2$ (step zero at $d=2$). Complete dephasing at $d-1$ destroys it.

For completeness, at $n=d-1+r$ with $1\le r\le d-1$, the next $r$ rays are mutually orthogonal by the shift rule. The last ray has support $`\{0,\ldots,r-1,d-1\}`$, containing all the preceding extra rays' supports, by induction on the shift. Their dephasings together pinch these rays and the common complement. Every coordinate inside that set gives positive weight to the same last ray, while the other coordinates pass unchanged. For a channel first measuring the coordinates then preparing states, $S_n$ contains exactly the matrix units between coordinates whose output supports are not orthogonal, by taking Kraus products of the prepared states' spectral decompositions. Thus $S_n=M_{r+1}\oplus\mathbb C^{d-r-1}$, and at $2d-2$ it is full. It remains full by the nesting obtained from inserting Kraus completeness. Earlier $S_n$ are the algebras of block scalars of the initial pinchings. Primitivity follows since $\mathcal D_{2d-2}=\mathbb C I$ implies a strict Frobenius contraction on the compact traceless unit sphere at that power. Iteration therefore takes all states uniformly toward $I/d$.

In this family the **last successful** quantum power is $d-2$ and the **first failed** power is $d-1$. The first loss of a prescribed dimension $2\le k\le d$ occurs at $d-k+1$, as late as the general bound permits. This sharpness check concerns a concrete finite channel and supplies no inference about a physical law of nature.

