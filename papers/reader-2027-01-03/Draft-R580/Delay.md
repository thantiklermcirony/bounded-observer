# Can a message survive an unknown delay?

**R580 · From a finite test of positions to a shared law of motion**  
Daniel John Murray · Bounded Observer · 2 January 2027 · Research draft

[Finite room with two speeds](Web.md) · [The cost of recoil](Recoil.md) · [Error bounds](Pulse.md) · [Orbit proof](Orbit.lean) · [Two-state algebra](Port.lean)

## Result

Two kinds of signal run on a finite periodic network. A box changes one kind into the other. Its operation can lose records, erase quantum information and depend on its location. No measurement of the inside of the box is available. Does it preserve the position of a localized signal if the moment of conversion is uncertain?

Require a receiver with an irreducible two-band polynomial, for example a crossing with two independent directions. The phase rules are unitary and the grid resolves both the walk and conversion ranges as specified below. Under these conditions **a finite set of position tests forces both signals to have the same entire frequency spectrum as a function of the translation labels, up to a fixed shift of momentum and frequency**. There is no assumption that the incoming signal keeps its momentum in the conversion. The box need not respect spatial translations, have any particular number of internal states or return them. With a matched origin, the same test fixes the quadratic first-order rule. A successful conversion from the origin to that same origin also fixes the orientation of the responding directions.

For a conversion confined to one site, the sufficient list has five delays, 0 through 4, for each input site and two basis labels. This count comes from a four-dimensional space of matrix entries. It is independent of the earlier experiment concerning five observations of a return probability. We make no claim that the list is minimal.

## 1. A finite, observable test

Choose a finite product of cyclic site labels $G=\prod_i\mathbb Z/L_i$. There are two internal amplitudes per signal per site. One tick of the two freely propagating species is given by translation-invariant unitaries $S,W$. An entry of either operator moves the site by at most $R$ generator steps in each coordinate. This is a range of allowed translations. No inner product on space, common signal speed, rotations or boosts have been chosen. A common tick, commuting translations, two internal amplitudes, finite range and complex linear dynamics **are** inputs.

Let $\Phi$ be the completely positive, trace-nonincreasing map of **all accepted** conversions, including any noise or averaging over the hidden converter. Record unsuccessful attempts. Each trial setting must implement the same map with the same preparation. The experiment does not allow a different conversion for each delay. A device supplied with the delay as an input need not obey the conclusion.

Let $D$ be a nonempty declared set of allowed output displacements relative to the input, contained in the integer box of coordinate radii $M$. Assume every period satisfies

$$
 L_i>2(R+M).
$$

For each site $x$, internal basis state $a$, and $j=0,\ldots,4|D|$, prepare $S^j|x,a\rangle$, apply the conversion and read the output in the basis $W^j|y,b\rangle$. **Every accepted outcome must have $y-x\in D$**. The accepted map must be nonzero. The final measurement is a matched measurement. It could instead be done by undoing $j$ free receiver steps before reading position. Neither implementation is free. The receiver dynamics must be available independently for calibration.

The position condition uses only transition probabilities in these settings. It asks that a packet referred back to its starting time still be found near its starting site. It is stronger than the ability to deliver a message at some later time. A useful observer in the [two-speed example](Web.md) fails precisely this stronger requirement. A finite number of trials cannot establish an exact zero probability. [Pulse](Pulse.md) treats finite tolerances.

## 2. No hidden unitary premise

Choose Kraus matrices $K_\alpha$ so $\Phi(\rho)=\sum_\alpha K_\alpha\rho K_\alpha^\dagger$. A forbidden result is a sum of squared moduli. Thus the test requires every matrix

$$
 W^{-j}K_\alpha S^j
$$

to have displacement support in $D$ for each tested $j$. This argument uses positivity. Unknown cancellations between different observed outcomes cannot supply the zeros.

Write $z$ for a Fourier label of the finite translation group, and $u$ for a momentum shift. For each matrix $K$ define $K_u(z)=\langle uz|K|z\rangle$, a two-by-two block. For a displacement $r$, a term in this block comes from the Fourier transform over input sites of the coefficient taking $x$ to $x+r$, times a constant phase depending on $u,r$ and a monomial $z^r$ (or its inverse by convention). Thus spatial support in $D$ is equivalent to each $K_u$ lying in the space of Laurent matrices with those displacements. Its dimension at each shift is at most $4|D|$. No translation invariance of $K$ is required. The radius condition ensures that the allowed displacements are distinguishable on the grid.

On these functions consider the unitary operator

$$
 (\mathcal T_u K)(z)=W(uz)^\dagger K(z)S(z).
$$

Write $L$ for the indicated Fourier subspace and let $L_j$ consist of vectors whose first $j+1$ iterates, starting at zero, are in $L$. Then $L_0=L$ and $L_{j+1}=L\cap\mathcal T_u^{-1}L_j$. The spaces decrease and once equality occurs they stay fixed. There can be at most $\dim L$ strict drops. Therefore every matrix passing the finite list stays supported for **all** delays. This finite linear assertion is checked in [Orbit.lean](Orbit.lean) with its [compiler output](Orbit-log.txt).

On the stabilized subspace $\mathcal T_u$ restricts to a unitary, since an isometry into the same finite space is onto. Decompose any surviving nonzero component into eigenvectors there. Each eigenvector $K(z)$ is a Laurent matrix supported on $D$ with

$$
 W(uz)K(z)=aK(z)S(z),\quad |a|=1.
$$

Here $a$ is the reciprocal eigenphase. This is the exchange equation derived from the position tests. No single such phase law was required for the box itself. Different components can use different shifts.

The equation holds on the full finite grid. Each entry of its difference has coordinate radius at most $R+M$. Multiplying by a monomial clears negative exponents. The degree in each variable is now less than the number of distinct samples on its axis. Successively applying the one-variable root bound extends the equality to an identity of Laurent polynomials. The same reasoning extends unitarity of the free walks to the phase torus if the products used to test it have radius less than half every period. In general we assume the **given finite-range rules are unitary on the phase torus**. This can be verified directly from their coefficients or inferred from $L_i>4R$. For the exchange identity alone $L_i>2(R+M)$ suffices.

## 3. Why one nonzero component fixes an entire dispersion

Represent the receiver by its two-by-two Laurent matrix $W(z)$. Assume its characteristic polynomial in the frequency variable is irreducible over the field of rational functions of the translation variables. Below is a sufficient criterion using two independent measured directions. Multiplying by $a^{-1}$ and substituting $uz$ preserve irreducibility. Put $B(z)=a^{-1}W(uz)$.

Over that field $BK=KS$ and $K$ is nonzero. Its range is invariant under $B$. A proper nonzero range would be a one-dimensional eigenspace with a rational eigenvalue. Thus $K$ is invertible over the field even if it vanishes at some physical labels. The two matrices have the same characteristic polynomial,

$$
 \det(tI-S(z))=\det(tI-a^{-1}W(uz)).
$$

[Port.lean](Port.lean) checks this implication using the two characteristic identities, together with the scalar grid lemma. See [the log](Port-log.txt). The Fourier reduction and irreducibility argument are written proofs.

The conclusion holds on **every** phase, including zeros of $K$. Translating the labels and adding a constant phase leave the set of phase gradients of the full band diagram unchanged. Degeneracies need their own local test. A particular prepared packet need not travel at the same velocity if one compares the wrong labels.

**A necessary qualification.** Without irreducibility take $S=\mathrm{diag}(1,z)$ and $W=\mathrm{diag}(1,z^2)$. A projection on the first channel passes every delay and says nothing about the second channel.

**Partial converse.** For a matched pair $B,S$ let $`t=\mathrm{tr}\,B=\mathrm{tr}\,S`$. For a constant two-by-two matrix $A$, put

$$
 K_A=B A+A S-t A.
$$

The characteristic identities give $BK_A=K_A S$. At least one choice is nonzero. If all vanished, $A=I$ would give $S=tI-B$, after which $B$ would commute with every constant matrix and be scalar. Scale a nonzero choice to a contraction. Combining it with the momentum shift $u$ realizes a nonzero trace-nonincreasing event of range at most $R$ that passes every delay. It need not serve every input. In particular the following node obstruction survives. This is sufficiency for some nonzero event with the indicated range, with no assertion of a deterministic converter, a local circuit dilation or a smaller range.

## 4. Why a two-direction crossing suffices

Suppose $W(1)=I$ after choosing the phase origin. Set $`C(h)=-i\partial_t W(e^{ith})|_{t=0}`$. It is Hermitian for a unitary phase family. Write $b(h)=\mathrm{tr}(C(h))/2$ and

$$
 q(h)=\tfrac12\mathrm{tr}\big((C(h)-b(h)I)^2\big).
$$

The centred matrix squares to $q(h)I$ by the two-by-two characteristic identity. The form is positive semidefinite and has rank at most three. Assume rank at least two. The discriminant of $W$ at the node has leading homogeneous term $-4q(h)$ in the local variables. This follows by taking the discriminant of $I+iC(h)+O(h^2)$.

If the characteristic polynomial had a rational root, its discriminant would be a rational square. Clearing denominators and taking the lowest nonzero homogeneous terms at the node would make $-4q$ a square in the field of rational functions of $h$. A quadratic form of rank at least two has no repeated linear factor over the complex numbers. Unique factorization rules out a rational square. This handles possible poles at the node. Thus the receiver condition in section 3 follows from two independent directions, without a prior assumption on the sender's splitting.

With matched origins $u=1$ and $S(1)=W(1)=I$, the phase $a$ equals one. Equality of trace and discriminant through second order gives identical drift and $q$ on both sides. More generally compare the sender at 1 to the receiver at $u$ after removing $a$. A nonzero probability of **equal momentum** for any input with definite momentum identifies a component with $u=1$. The [finite recoil argument](Recoil.md) gives another way of removing the shift.

## 5. Handedness is visible in conversion even when the spectra agree

If a component is nonzero at the node, differentiate $BK=KS$ there. The terms involving the derivative of $K$ cancel because the free matrices there are both identity. Thus the same $K(1)$ intertwines every pair of directional generators. Two independent receiving axes have no common invariant complex line, since a pair of nonparallel traceless Hermitian two-by-two matrices cannot be simultaneously diagonalized. Consequently $K(1)$ is invertible and the positive matrix $K(1)K(1)^\dagger$ commutes with those axes, so it is scalar. One unitary conjugation identifies the generators. In rank three this preserves the sign of the alternating quantity $\mathrm{tr}(C_1[C_2,C_3])/i$ in the same ordered directions. This is a statement about the orientation of a two-band crossing.

For instance take three translation labels and the Pauli matrices. Let

$$
 W(k)=e^{ik_1 X}e^{ik_2 Y}e^{ik_3 Z},\qquad S(k)=W(k)^\dagger .
$$

Both determinants are one and the traces agree. The two walks have the same spectrum everywhere. Their three tangent axes have opposite signs. Comparing the eight nonzero Fourier coefficients of the trace (the cosine product and the sine product) shows that any matching shift has twice each coordinate zero modulo $2\pi$. On odd periods only the zero shift is available, with phase one. Every passing Kraus component therefore vanishes at zero momentum. **An event can pass every position test yet fail on the entire node. A deterministic converter cannot.** [The calculation](pulse.py) constructs a nonzero passing event and checks this example. A reflected choice of spatial labels would change the question. On an even grid [a counterexample](Sense.md) passes with certainty by shifting the node itself while accepting other waves at unchanged momentum. Acceptance at the node and momentum preservation elsewhere do not suffice separately.

## 6. Physical boundary and sources

The experiment assumes a common translation network and tick and the ability to prepare and compare propagated bases at several delays. Ordinary reliable communication does not imply the test. In particular an observer can learn separate travel times and compensate. Exact finite support is also substantive. Matched spectra alone do not give equality of interactions, eigenvectors at all momenta, masses, gravity or a privileged number of spatial directions.

Translation-invariant finite-range quantum walks and their group velocities are studied by [Ahlbrecht et al.](https://arxiv.org/abs/1009.2019). Time-covariant maps and symmetry modes have a prior literature in [Janzing](https://arxiv.org/abs/quant-ph/0407144) and [Marvian and Spekkens](https://arxiv.org/abs/1312.0680). The finite support test here does not start with channel covariance. It uses the orbit of the supported components. We make no claim of priority for the underlying Fourier, spectral or linear algebra methods.
