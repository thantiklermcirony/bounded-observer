# The part of motion that a shared observer can recover

**Daniel John Murray · Bounded Observer · R388 · 29 December 2026 · Written theorem with selected formal steps**

[Identifying parts](Parts.md) · [Two-copy interaction test](Contacts.md) · [Three carriers](Three.md) · [Numerical checks](motion.py) · [Log](motion.txt) · [Formal scope](README.md)

If two clocks turn together, one can miss a common motion by comparing the clocks only to each other. Giving both clocks internal interactions changes that statement. Most rotations of an individual part would then change how it couples to the other parts. A second kind of clock can remove an ambiguity left by the first. Which changes of the law of motion could survive **every** comparison of this kind?

We give an exact classification for finite dynamics. It recovers a unique least-norm representative up to independent choices of basis in the parts. It recovers the entire interaction operator up to those choices, and sometimes the entire traceless generator. The conclusion is about equivalence under a given capacity to compare. It does not explain why the particular recovered dynamics occurs in nature.

## 1. Inputs

* Take interchangeable finite carriers with the same internal parts. A part can be identified by its exchange with the corresponding part of another carrier. [Parts](Parts.md) gives necessary and sufficient tests of this statement even if the inside of a carrier is initially an undivided Hilbert space. Here the exchange identifications are held fixed across all kinds of carrier. No positions, distances, field orientations or preferred internal basis are needed.
* Each carrier has a labelled kind $\alpha$. Between experiments on it the law is a finite time-independent Hermitian matrix $H_\alpha$ on $\mathcal H=\bigotimes_i\mathcal H_i$. Independent copies evolve by the same kind's law. Use $\hbar=1$. Subtract each scalar trace, invisible in the experiments below. All kinds use one calibrated time parameter. The family is finite and nonempty.
* The observer can prepare any finite number of independent maximally mixed carriers, and compare two paths using controlled permutations of corresponding parts at chosen times. This includes permutations between unlike kinds. In a pair the operation $F_i$ exchanges the two copies of part $i$. We take the ordinary positive-trace representative, with controlled phases calibrated. Physical implementation of this coherent control is an extra input beyond recognizing an exchange **channel**.
* A comparison returns the complex normalized trace of the relative path operator. Equivalently start a clean comparison qubit in an equal superposition of the paths and read its two quadratures in separate runs, with a fixed convention for the sign. This supplies a phase reference in the comparison device. It supplies no phase axis **within** a part of the system. Both paths use the same carriers and wait for the same total time. The ability to route permutations, a clean memory and arbitrary fresh copies are substantial resources.

These are special cases of the [programme's return comparisons](../Draft-R373/LawPair.md). In a specified matrix realization a normalized trace gives a return overlap with a tracial input. The [founding representation result](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/THE_ONE_LAW.md) alone does not give these carriers, controls, preparations, or a time law. Multiplying every carrier's time by an unknown common factor would also leave an overall rate convention to choose.

## 2. The result and a finite linear calculation

Use traceless Hermitian matrices as a real Lie algebra with bracket $`[A,B]_*=i(AB-BA)`$ and normalized trace inner product. For tuples take the average of those inner products and componentwise brackets. Let $\mathbf H$ denote the tuple of all generators. Write $\mathfrak k$ for tuples with **the same** one-body generator $L=\sum_i L_i$ in every component, each $L_i$ traceless and acting on its own part. Its dimension is $\ell=\sum_i(d_i^2-1)$ where $d_i=\dim\mathcal H_i$. Define

```math
T_{\mathbf H}D=[\mathbf H,D]_*,
\qquad
N(\mathbf H)=\{D\in\mathfrak k:T_{\mathbf H}^jD\in\mathfrak k\text{ for every }j\ge0\}.
```

**Theorem.** All return comparisons above agree for two families if and only if, after one common product change of basis on the parts, the second family is

$$
\mathbf G=\mathbf H+D,\qquad D\in N(\mathbf H).
\tag{1}
$$

Thus every term acting on two or more parts is fixed up to the one common change of basis. Relative one-body fields between kinds are fixed as well. Even a common field can be forced. The surviving ambiguity is a computable Lie algebra of common local motions. No inference of a preferred spatial metric is made.

To compute it, begin with $K_0=\mathfrak k$, and repeatedly form

```math
K_{j+1}=\{D\in K_j:T_{\mathbf H}D\in K_j\}.
```

This is linear elimination. It stabilizes at $N$ by step $\ell$ because each proper inclusion drops a dimension. A faster implementation projects the first commutator onto $\mathfrak k$ and its orthogonal complement. If these maps on $\mathfrak k$ are $M$ and $A$, respectively, the result is the common kernel of $A,AM,\ldots,AM^{\ell-1}$ by Cayley–Hamilton. For $\ell=0$ the subspace is zero.

A useful special case is $\mathbf H=(H)$ with $H=L+V$, one-body part $L$ and interaction part $V$. A local $D$ survives if and only if it and all its repeated brackets with $L$ commute with $V$. Indeed bracketing a one-body operator with a pure many-body term preserves that support or gives zero. This gives a direct physical interpretation. A missing field must keep respecting the couplings as the other fields turn it.

## 3. Which part of the law is determined?

$N$ is the largest $T_{\mathbf H}$-invariant subspace of $\mathfrak k$. It is a Lie algebra since the bracket of two of its elements remains local after every repeated application of the derivation $T_{\mathbf H}$, by the product rule. Adding any element of $N$ to $\mathbf H$ preserves $N$ as an invariant subspace. Applying the reverse argument gives $N(\mathbf H+D)=N(\mathbf H)$.

Write $Q$ for the orthogonal projection of $\mathbf H$ onto $N$ and set $`\mathbf H_*=\mathbf H-Q`$. Then

```math
[\mathbf H_*,N]_*=0 .
```

In fact $`[\mathbf H_*,x]_*\in N`$ for $x\in N$ by stability and closure. Its inner product with any $y\in N$ equals $`\langle\mathbf H_*,[x,y]_*\rangle=0`$. This proves the claim. [Shared.lean](Shared.lean) checks the orthogonality argument, the invariant subspace property and the minimum-norm step under the stated algebraic hypotheses.

Every alternative in (1) has the same $`\mathbf H_*`$ in that basis, and it is the unique minimum of the squared norm on the affine family. Changing the common product basis changes $`\mathbf H_*`$ by the same conjugation. Other positive weightings over kinds give an analogous minimum in their metric. The observable object is the equivalence class. Nature is not required to select our least-norm convention.

This already proves sufficiency. The propagation splits into that of $`\mathbf H_*`$ and that of a commuting tuple drawn from $N$. The latter is the same product unitary on every carrier. It commutes with every exchange in an experiment and can be moved all the way to the end. The two paths have identical total duration, so it cancels. This reasoning does not require two different candidate hidden fields to commute with one another.

## 4. Necessity, beginning with the actual readout

For an ordered pair of kinds define the exchange as seen after waiting,

$$
F_i^{\alpha\beta}(t)=
e^{it(H_\alpha\otimes1+1\otimes H_\beta)}
F_i
e^{-it(H_\alpha\otimes1+1\otimes H_\beta)} .
$$

Select any $r$ such operators with independent nonnegative times, using each on its own disjoint pair. In one branch first apply a product $P$ of arbitrary permutations of the $2r$ copies of each part. Apply the chosen exchanges at their times, waiting for the last one. In the other branch only wait. Moving to the interaction picture shows that the returned number is precisely

```math
\mathrm{tr}_{\rm norm}\left[
\left(\bigotimes_{a=1}^r F_{i_a}^{\alpha_a\beta_a}(t_a)\right)P
\right].
\tag{2}
```

No physical reversal of a Hamiltonian is required. Simultaneous exchanges on disjoint pairs commute. The permutation at the beginning may route the quantum states, but the kinds of the slots and their generators remain fixed. A static branch phase depending on the permutation would need calibration.

**Why these numbers fix a common frame.** Take any finite tuple of the Hermitian matrices inside (2), including repetitions of any type. Its polynomial invariants for the action by $V\otimes V$ with $V=\bigotimes_i V_i$ are spanned degree by degree by the contractions (2), up to known dimensional factors. To see this, replace conjugate entries by transposed entries using Hermiticity. A degree-$`r`$ monomial is a linear functional on a tensor product of $r$ entries of the tuple, each a two-carrier operator. Average its coefficient matrix over the product unitary group. By the Schur–Weyl commutant theorem on each part, an invariant coefficient is a linear combination of the independent permutations of each part's $2r$ slots. This uses the **same** unitary on both legs and across all entries, including all times. Permutations within isolated pairs alone would be insufficient.

For completeness, invariant polynomials separate the orbits here. Two different compact orbits have positive separation. The continuous function giving distance to the first orbit can be approximated uniformly on their union by polynomials in the real matrix entries. Averaging over the compact group preserves the approximation and gives an invariant polynomial that distinguishes the orbits. Thus matching all of (2) for a finite tuple forces a single common product change of basis aligning it. For all times at once use compactness again. Each required equality specifies a closed set of bases, and every finite subcollection has a common point. We can henceforth work in the aligned basis.

The underlying techniques have precedents in [Leifer, Linden and Winter on measurements of polynomial invariants](https://arxiv.org/abs/quant-ph/0308008) and [Turner and Morton on local unitary orbit separation](https://arxiv.org/abs/1507.03350). We use the exchange trajectories on two carriers as the tuple, including unlike carriers and different delays. The group acts identically on the two legs, and (2) explicitly supplies the needed contractions.

## 5. From aligned exchanges to the generator

On a pair of kinds use the map $J_{\alpha\beta}(B)=B_\alpha\otimes1+1\otimes B_\beta$. It preserves the Lie bracket. For traceless tuples the basic identity is

$$
[J_{\alpha\beta}(B),F_i]=0\text{ for all }i,\alpha,\beta
\quad\Longleftrightarrow\quad B\in\mathfrak k .
\tag{3}
$$

Indeed first take the same kind on both slots. A term containing $i$ and at least one other part is moved by $F_i$ to a term involving both carriers. Expand in an orthogonal product basis of identities and traceless matrices. These moved terms occupy distinct basis sectors from the original one-carrier terms, and from one another for fixed $i$. So they must vanish. For the remaining one-body terms, unlike-kind exchange demands identical traceless coefficients on each corresponding part. The converse follows by direct exchange.

For two matrices $a,b$, write $`\mathrm{ad}_a x=[a,x]`$, without the factor $i$. The following equivalence holds through every finite order $k+1$,

```math
\mathrm{ad}_b^j x=\mathrm{ad}_a^j x\ (0\le j\le k+1)
\quad\Longleftrightarrow\quad
[\mathrm{ad}_a^j(b-a),x]=0\ (0\le j\le k).
```

Subtract successive iterates. Agreement through level $k+1$ is equivalent to $`[b-a,\mathrm{ad}_a^j x]=0`$ through $k$. Moving each bracket with $a$ across the commutator changes sign, with earlier terms zero by induction using Jacobi. [Orbit.lean](Orbit.lean) checks both directions in an arbitrary associative ring.

Apply this to the time derivatives of each aligned exchange with $a=J_{\alpha\beta}(\mathbf H)$ and $b=J_{\alpha\beta}(\mathbf G)$. The factors of $i$ are common and do not affect the vanishing statements. Equation (3) now gives exactly $T_{\mathbf H}^j(\mathbf G-\mathbf H)\in\mathfrak k$ for every $j$. In fact aligned derivatives through order $\ell+1$ suffice. This proves necessity and the theorem.

## 6. A finite statement and its limitations

There are two distinct finiteness issues.

1. **Wait times.** For fixed single-carrier dimension $D$ and known bound $`\|H_\alpha\|,\|G_\alpha\|\le B`$ after scalar subtraction, a matrix entry of an exchange trajectory has at most $D^4$ exponential frequencies in $[-4B,4B]$. Sample at $j\tau$ for $0\le j<2D^4$ with $0<\tau<\pi/(4B)$ when $B>0$. The difference in aligned entries has at most $2D^4$ distinct frequencies. The step prevents aliasing, so the Vandermonde equations force equality for all times if the samples agree. The zero-bound case is constant.
2. **Number of copies.** For that finite tuple, equality of all contractions is a family of polynomial equations on two tuples of entries. The polynomial ring has finitely many variables. Its ascending chain condition gives a finite subfamily with the same common zeros. This gives existence, with no useful size or conditioning guarantee here. All exchanges in one comparison have to be available on enough fresh copies.

This is exact identifiability. A near-degenerate frequency, approximate exchange identification, hidden spectators, limited preparation or a memory channel can defeat a practical inference. [Contacts](Contacts.md) and [Three](Three.md) give smaller tests with explicit finite settings for particular questions.

## 7. Examples worth distinguishing

| Carriers or interactions | Dimension of invisible traceless fields |
|---|---:|
| A single isolated qubit kind | 3 |
| Two qubit kinds with distinct collinear fields | 1 |
| Two qubit kinds with nonparallel fields | 0 |
| One two-qubit Ising interaction $Z\otimes Z$ | 2 |
| That interaction plus $X\otimes1$ | 1 |
| Isotropic exchange $XX+YY+ZZ$ with a uniform field | 3 |
| $XX+2YY+3ZZ$ alone | 0 |

In the isotropic example any collective field commutes with the interaction. Different choices of the field need not commute with one another. The isotropic part is the common representative. For two nonparallel qubit kinds an invisible common field has to commute with the difference of the fields. Its commutator with the first field would then have to do the same. In the three-dimensional traceless qubit algebra that forces it to vanish. [The three-carrier measurement](Three.md) needs no coherent phase control for this particular recovery.

[The replay](motion.py) checks the invariant spaces, equality of exchange trajectories after removing the projection and the physical contraction formula on four carriers. It is a numerical check of examples. No claim of priority for the general methods, experiment or universal law of motion is made.
