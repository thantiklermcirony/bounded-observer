# Can an exchange reveal what a system is made of?

**Daniel John Murray · Bounded Observer · R388 · 29 December 2026 · Written mathematical argument**

[The previous line and triangle](../Draft-R387/Boundary.md) · [Exact examples](parts.py) · [Output](parts.txt)

Suppose we can exchange two whole systems in several stages. What would justify saying that each stage exchanges one independent part? Getting the right final result is insufficient. Even a family with the right spectra, commuting stages and perfect reversibility can fail.

There is a precise test. Use a third copy and check whether **different** stages can use the same copy without interfering with each other. Together with complete exchange, the conditions below force a tensor decomposition of each system. The stages become exactly the individual exchanges in that decomposition. This works at the level of quantum channels, without comparing otherwise unobservable overall phases.

## 1. What the experiment assumes

Take a finite complex Hilbert space $H$ of dimension $D\ge 1$. We have already identified separate, interchangeable copies of $H$ and can compose their operations. We have no proposed factorization *within* $H$. The full swap $F$ sends $x\otimes y$ to $y\otimes x$.

There are $n\ge 1$ repeatable devices. Device $i$ implements a fixed completely positive trace-preserving map $\mathcal S_i$ on two copies, with the same input and output spaces. On any ordered pair of copies it acts by that map, leaving the other copies untouched. This includes a common identification of the copies, no hidden memory between uses, and no postselection. Channel equalities refer to the full space. Experiments on a restricted record space alone cannot certify them.

**Exchange test.** In one specified order the composite channel is conjugation by $F$.

**Shared-copy tests.** For every ordered pair of different labels $i,j$, require

$$
\mathcal S_i^{12}\mathcal S_j^{13}=\mathcal S_j^{13}\mathcal S_i^{12},
\qquad
\mathcal S_i^{12}\mathcal S_j^{23}=\mathcal S_j^{23}\mathcal S_i^{12}.
\tag{1}
$$

The superscripts give ordered input slots. Both placements matter when the devices are not known to be symmetric. If swapping the two inputs and outputs leaves each channel unchanged, the second condition follows from the first by relabelling copies. No commutation between uses of the *same* label is required.

**Theorem.** These tests are necessary and sufficient for a unitary identification $H\simeq\bigotimes_{i=1}^n H_i$ such that $\mathcal S_i$ exchanges precisely the two $H_i$ factors. A dimension-one part represents an idle device. The labelled factor algebras are unique. The remaining choices are separate changes of basis in those factors and an overall phase of the identification.

In particular mutual commutation on the *same* pair, symmetry, reversibility and the involution law follow. None needs to be supplied in the tests. No direction in space or local phase axis appears. The assumption of separate **whole** copies is essential to the formulation.

## 2. Proof

### The complete exchange forces unitary stages

The first stage in time has a completely positive trace-preserving left inverse, obtained by continuing the experiment and undoing the complete exchange. For Kraus matrices $A_k$ of the stage and $B_l$ of its left inverse, the products $B_lA_k$ are Kraus matrices for the identity. Each maps every vector to a multiple of itself, since a pure input must return a pure output on the same ray. Thus each is scalar. Some product is nonzero. The corresponding $B_l$ is invertible because input and output dimensions are equal. Therefore all $A_k$ are proportional to the same matrix, and trace preservation gives a unitary channel. Remove this stage and repeat, since the remaining product is again unitary.

Choose arbitrary unitary representatives $S_i$. Write $U\sim V$ for equality up to a scalar of modulus one. Unitaries giving the same channel satisfy this relation since all matrices commute with $V^\dagger U$. Thus (1) initially guarantees only *projective* commutation.

### Moving the common leg

Fix $i$. On copies 1 and 2 write the given product as $F_{12}\sim U S_i^{12} V$, where $U,V$ contain only the other labels. Conjugating $S_i^{13}$ by the full swap produces $S_i^{23}$. Move $V$ past $S_i^{13}$ using the first condition in (1), and $U$ past $S_i^{23}$ using the second. This yields a phase $\xi_i$ with

$$
S_i^{12}S_i^{13}(S_i^{12})^\dagger=\xi_i S_i^{23}.
\tag{2}
$$

Let $A_i$ be the linear space of all first-leg matrix coefficients of $S_i$. Concretely,

```math
A_i=\{(\mathrm{id}\otimes f)(S_i): f\ \text{a complex linear functional on }B(H)\}.
```

These coefficients, also called slices, pick out the matrices multiplying the elements of any matrix basis on the second leg. Taking the coefficients on leg 3 in (2) gives

$$
S_i(X\otimes 1)=\xi_i(1\otimes X)S_i,\qquad X\in A_i .
\tag{3}
$$

### Why the phases disappear

The slice space itself is an algebra. Indeed the left slices of the left side of (3) are $Y X$ as $Y$ varies over $A_i$. The right side has all its left slices in $A_i$, so $Y X\in A_i$. Since $S_i\in A_i\otimes B(H)$, this space contains all positive powers of $S_i$. Invertibility and Cayley–Hamilton express the identity as a linear combination of those powers. Thus $1\in A_i$. The inverse $S_i^\dagger$ is a polynomial in $S_i$ as well, so $A_i$ is closed under adjoints. Substituting the identity in (3) gives $\xi_i=1$.

Write the first projective commutation in (1) at the unitary level and slice both unshared legs independently. For some phase $\eta$, one gets $XY=\eta YX$ for all $X\in A_i$, $Y\in A_j$. Taking $X=Y=1$ gives $\eta=1$. The second commutation gives $ZY=\eta' YZ$ for all **right** slices $Z$ of $S_i$ and all $Y\in A_j$. Take $Y=1$ and any nonzero right slice to get $\eta'=1$. Consequently the $A_i$ commute pairwise and the right slices of each device commute with all the other $A_j$.

This step matters. Commuting channels can have anticommuting unitary representatives in general. Equation (2) and the identity in the slice space preclude that ambiguity here.

### The single-copy algebras give the parts

The algebra generated by all $A_i$ contains every first-leg coefficient of the product of the devices. The coefficients of $F=\sum_{a,b}E_{ab}\otimes E_{ba}$ span $B(H)$, so the generated algebra is full. Here $E_{ab}$ are matrix units in any basis. The centre of each $A_i$ commutes with the entire generated algebra and is scalar. A finite complex matrix star-algebra with scalar centre is a full matrix algebra, possibly represented with multiplicity. This follows by decomposing it into simple matrix blocks, whose identities are central projections.

Write $A_i\simeq M_{d_i}(\mathbb C)$. The multiplication map $\bigotimes_i A_i\to B(H)$ is a surjective unital star-homomorphism because those algebras commute and generate. Its domain is itself a full matrix algebra, so the kernel is zero by simplicity. Choosing matrix units implements that isomorphism by a unitary. Thus $D=\prod_i d_i$ and the $A_i$ become the separate factor algebras. In particular, the commutant of all the other $A_j$ is $A_i$.

The right slices of $S_i$ must now lie in $A_i$, giving $S_i\in A_i\otimes A_i$. Let $F_i$ be the genuine exchange of the two inferred $i$ factors. Equation (3) implies $F_i^\dagger S_i$ commutes with $A_i\otimes 1$, so $S_i=F_i(1\otimes V_i)$ with $V_i$ a unitary in $A_i$. In the complete product all the factors with different labels commute. Cancelling the full swap leaves the product of the $V_i$ scalar. Each $V_i$ is then scalar since it belongs both to $A_i$ and to the join of the other factors. This proves sufficiency. Necessity follows by exchanging distinct factors in either order.

The first-leg slices of $F_i$ span exactly its factor algebra. This proves uniqueness of each labelled algebra. Any two identifications differ by automorphisms acting separately on these matrices. Each such automorphism is implemented by a unitary on its factor, as one sees by following a system of matrix units. A residual unitary commuting with every matrix is scalar.

## 3. What an observer can recover

Two useful formulas after the tests pass are

```math
\frac{|\mathrm{Tr}\, S_i|}{D^2}=\frac1{d_i},
\qquad
E_i(X)=\frac1D\,\mathrm{Tr}_1\!\left[S_i(X\otimes 1)S_i^\dagger\right].
```

The first follows from $`\mathrm{Tr}\,F_i=d_i(D/d_i)^2`$. The second is the trace-preserving projection onto $A_i$ under the common copy identification. Indeed, on input $X_i\otimes X_{\rm rest}$ it retains $X_i$ and replaces $X_{\rm rest}$ by its normalized trace times the identity. It can be implemented on states by putting a maximally mixed system in the second slot, running the device and keeping the second output. Thus the fixed observables of this transfer give the same algebra without choosing representative phases.

A single-copy unitary $W$ leaves every exchange channel invariant under joint change of basis by $W\otimes W$ if and only if $W$ is a product of individual factor unitaries up to phase. Necessity follows from uniqueness, and sufficiency from the form of each exchange. In [R387's example](../Draft-R387/Boundary.md) the sign $(-1)^{(1-x_1)x_2}$ is not a product of single-bit phases. On varying the first two bits it gives a product of diagonal signs on one opposite pair different from the other. It cannot preserve **all** the calibrated individual qubit exchanges. Simultaneous conjugation of the world **and** the exchange devices would preserve all joint predictions. The physical comparison needs independently fixed devices.

## 4. Reading the tests without choosing local axes

For unitaries on a space of dimension $N$ put

$$
G(U,V)=\frac{|\mathrm{Tr}(U^\dagger V)|^2}{N^2}.
$$

This equals one precisely for equality of the two channels. One implementation uses an additional reference of dimension $N$ maximally entangled with the input. Apply $V$, undo $U$, then test return to that joint pure state. Its amplitude is $\mathrm{Tr}(U^\dagger V)/N$, by the maximally mixed marginal. Alternatively compare the two normalized channel states directly. For the first test one can use the known inverse whole swap even before unitarity is proved. Perfect return of that entangled state implies the composite channel is the target, since its matrix blocks contain the image of every matrix unit. The dimension formula uses $G(1,S_i)=1/d_i^2$.

The shared-copy identities concern three copies in the operation being compared. A reference-based implementation uses additional systems. It also spends preparation, readout and, for a return experiment, an inverse operation. Full process tomography is another possible input. The theorem assumes exact channel relations and gives no guarantee from ordinary word probabilities alone. Restricted states, superselection sectors or a device with memory can change the problem.

## 5. Why weaker tests fail

**Using only one orientation.** On a qubit take $S_1=1\otimes Z$, $S_2=F(1\otimes Z)$, where $Z$ gives signs $+1,-1$. The product $S_2S_1=F$. The first identity of (1) holds in both orders as $S_1$ acts only on its second input. The second fails with score zero. The first device moves no information between the copies and is not the identity channel.

**Even strong two-copy checks can miss the fault.** On an eight-dimensional system label a basis by triples of bits. Write $F_i$ for the genuine bit exchanges, and multiply each pair of words by the sign

$$
W(x,y)=(-1)^{x_1 y_2 y_3+y_1 x_2 x_3}.
$$

Use $S_i=W F_i W^\dagger$. The symmetric sign commutes with the whole swap. The devices are symmetric commuting involutions and have the right product. Every word in these devices is conjugate to the corresponding genuine word, so the full joint spectra and all word traces agree. Even adaptive two-copy protocols starting and ending diagonally and using only intermediate word-diagonal operations between exchanges cannot see this dressing. This does not make the channels equal under unrestricted two-copy tomography.

Overlap the first and second labels on three inputs $x,y,z$ using $S_1^{12}$ and $S_2^{13}$. The two orders reach the same output word. Substituting the signs gives their relative phase

$$
(-1)^{(x_1\oplus y_1)(x_2\oplus z_2)(x_3\oplus z_3)}.
$$

Exactly one eighth of input triples have the negative sign. The return score is $(1-2/8)^2=9/16$ against one for genuine exchanges. This is a calculated separation with explicit reference requirements.

## 6. A small average error need not give exact parts

Take prime dimension $D=2n+1$. Split off one basis vector, called a flag. Label the remaining $2n$ ordinary vectors by a bit and an index in $1,\ldots,n$. On two ordinary inputs let $S_1$ exchange just the bit, and let it act as identity whenever the flag appears. Set $S_2=F S_1$. The pair are symmetric commuting involutions with the correct complete exchange.

On three copies the two different operations commute on ordinary triples. In the comparison $S_1^{12}$ with $S_2^{13}$, the only mismatches occur when the flag is in slot 1 or 3, the other slots are ordinary, and their bits differ. Each of these two flag positions accounts for $2n^2$ words. The same count holds for the other placements by symmetry. Thus every shared-copy score tends to one,

$$
G=\left(1-\frac{4n^2}{D^3}\right)^2 .
$$

Yet in prime dimension a genuine exchange in a two-part decomposition is either the identity or the whole swap. The two possible scores for $S_1$ are

$$
G(S_1,1)=\left(\frac{2n^2+4n+1}{D^2}\right)^2,
\qquad G(S_1,F)=\left(\frac{4n+1}{D^2}\right)^2.
$$

The first counts ordinary pairs with equal bits and all pairs containing the flag. The second counts ordinary pairs with equal indices and the double flag. The better score tends to $1/4$. There is therefore no dimension-independent inference from near-perfect *average* overlap scores to nearby exact factors on the whole original space. This counterexample does not exclude recovery on a subspace, or estimates in a stronger worst-case norm. At fixed dimension and label count, compactness and continuity do give qualitative convergence to the exact solution set as all errors go to zero.

## 7. Scope and references

The algebraic foundations include [Zanardi, Lidar and Lloyd, Proposition 1](https://arxiv.org/pdf/quant-ph/0308043) on observable-induced tensor products and [Gross, Nesme, Vogts and Werner, Lemmas 7–8](https://arxiv.org/pdf/0910.3675) on support algebras and their commutation on an overlap. Our question here is which exchange-channel equalities give those algebras when the individual stages are initially unspecified. The proof above includes the step eliminating projective phases. No claim of priority is made.

[The script](parts.py) uses exact signed permutations and rational arithmetic to compare three-bit exchanges with their dressed rivals, check the transfer map on 192 matrix units, test the one-sided false positive and count the prime-dimension defects for six sizes. These are finite checks of examples. The general argument is written mathematics. It does not determine what physically supplies the copies, the comparison devices or the reference, or imply a spatial metric or a unique generator of motion.
