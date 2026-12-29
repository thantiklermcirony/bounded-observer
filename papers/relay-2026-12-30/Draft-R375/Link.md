# Can an observer check the link used to compare counts?

**R375 · From the stationary table to a force model · Written proof**

[Prior spare-site comparison](../Draft-R374/Port.md) · [Reconstruction](Observer.md) · [Faster direct access under extra control](Contact.md) · [Four-count Lean theorem](Rigid.md) · [Bounds](Bound.md) · [Moving rivals](Rivals.md)

## 1. A comparison that needs no chosen hidden coordinates

Work in a simple measured component reconstructed as in the main proof. Suppose known operations supply the full matrix algebra within each fixed active count and only those direct controls. In symbols the marked algebra is $\bigoplus_k M_{d_k}$, with all the indicated matrix units identified. The component is represented on $\bigoplus_k \mathbb C^{d_k}\otimes K_k$. To see this, use the ranges of the diagonal matrix units. Within one count the off-diagonal units identify their multiplicity spaces. A missing count cannot be reconstructed. We require all counts in the proposed test to be present.

For example let there be $n$ active hard-core sites and $n$ supply sites, with total count $n$. One supply site is the spare. The active counts range from 0 to $n$, and $d_k=\binom nk^2$ counts all placements with this split. The controls may mix placements preserving the split. They need never implement a calibrated exchange of an active and a supply particle. These controls are strong and are supplied, as are their labels. A single spare without a supply at one fixed total count reaches at most two adjacent counts. No four-count conclusion is available from that configuration alone.

The reconstructed generator $H$ is in units of the event rate and is determined up to a scalar and unitary equivalence with the marked controls. The proposed Hamiltonian has the following form.

* Within counts only the active sites interact with the hidden system, according to a fixed count-conserving sum of terms on at most two active sites with arbitrary Hermitian apparatus coefficients. Supply dynamics are zero in this version, or already known and subtracted.
* Between counts there is only the specified hopping of a particle between the spare and a designated active site. Its upward block has known incidence $J_k$ and a common apparatus factor $gV$, with $g>0$ and $V$ unitary. The reverse is the adjoint.

To test a **representation with identity transfer**, first check all forbidden blocks are zero. At each allowed change select any one required nonzero unit entry. The associated apparatus block $F_k:K_k\to K_{k+1}$ must satisfy
$$
F_k^\dagger F_k=g^2 I,\qquad F_k F_k^\dagger=g^2 I,
$$
with the same $g$ at every level. Every other block must have exactly the ratios specified by the known $J_k$. These tests are independent of the choice of bases in the $K_k$. They imply equal multiplicities and give unitary identifications $W_0=I,\ W_{k+1}=(F_k/g)W_k$.

Conjugate the count-$`k`$ diagonal block by $W_k$ from the right and $W_k^\dagger$ from the left. Suppress the spectator indices after checking the supply identities. In the resulting common space the link acts as $gI$. The question is now a linear membership test. Are the remaining matrices exactly the count restrictions of a single pair generator? Include the identity drift and offsets in $Q,Q^2$. Solve entry by entry in any real Hermitian apparatus basis. The list of allowed matter terms is given on page 2 of [R374](../Draft-R374/Rates.pdf). Adding a scalar to $H$ only changes the fitted identity.

**This is necessary and sufficient for a representation with an identity link on that component.** Any choice of bases within the marked blocks changes the final comparison by just one common unitary. A fit exhibits the representation and a failure excludes it under the assumptions. A physically larger device can contain a proper reachable sector. Its compression need not retain microscopic locality. The conclusion about a representation uses the measured component, without assigning locations outside it.

## 2. What if the actual physical link is unknown?

Assume additionally that the original generator on a **common physical apparatus space** already belongs to the pair class and its unknown transfer is one fixed $gV$ on every count. Either the relevant whole system has been identified or the tests apply with full support on this common space, for example by the direct experiment in [Contact.md](Contact.md). Under just a support restriction that varies with count this stronger physical conclusion would be unjustified.

Write $T X=V^\dagger XV$. In normalized Hilbert–Schmidt geometry this is a real linear isometry on Hermitian coefficients. The coordinates established by the link transform every list $X_k$ to $T^k X_k$. In the pair model, separate the count-dependent parts before applying this transformation.

| Physical coefficients | Dependence on $k$ | Counts needed to certify absence of rotation |
|---|---|---|
| Hopping quadratures | constant | 1, 2 |
| Balanced pair terms with zero row sums | constant | 2, 3 |
| Centered site list | $u_i+(k-1)v_i$ | 1, 2, 3, 4 |
| Sector-average diagonal including the common drift | $A+kB+\binom k2 C$ | 0 through 5 |

Here $n\ge5$. The coefficient lists are extracted by linear operations within each count as in R374. The site part remains available when $k=n-1$. A common additive scalar does not affect any finite-difference test. For the last row the coherent link permits access to differences of count offsets, even though no experiment confined to one count can see them as contrasts.

**If each transported row has the displayed polynomial degree on its test counts, $V$ commutes with every physical coefficient.** This includes the hidden drift if the last row was tested. The link can still act on a multiplicity that is irrelevant for these coefficients. Conversely commutation makes all the tests pass. A pass on just the visible rows need not protect later motion caused by an untested hidden drift. The [affine theorem](Rigid.lean) and the [displacement theorem](Bound.lean) handle the linear case.

For the general claim let $P$ be a vector polynomial of degree at most $d$ and $T$ a finite orthogonal transformation. Suppose $T^kP(k)$ coincides with a degree-$`d`$ polynomial on $2d+2$ consecutive integers. In the complexification project onto an eigenvalue $\lambda\ne1$. Taking $d+1$ forward differences gives
$$
\lambda^k(\lambda E-I)^{d+1}P_\lambda(k)=0
$$
at $d+1$ arguments, with $E$ the forward shift. The polynomial has degree at most $d$, so vanishes identically. On this polynomial space $\lambda E-I$ is invertible because it is triangular with diagonal $\lambda-1$. No such component survives. This applies to the aggregate polynomial for each harmonic column of R374. At body order $p$ all required intervals have enough samples when $n\ge2p+1$, since level $\ell$ has $n-2\ell+1$ usable counts and degree at most $p-\ell$, including the mean at level zero. This extension assumes the link itself still has the one common hidden action.

The test can use squared norms of finite differences from transported Gram matrices. Zero in any common faithful state forces operator equality, even if $V$ does not preserve that state. Quantitative bounds stated for an isometry require the trace metric or an explicit norm conversion. For example a known minimum eigenvalue $a>0$ of $\sigma$ gives $`\|X\|_{\rm HS}\le\|X\sqrt{\sigma}\|_{\rm HS}/\sqrt a`$.

## 3. Why fewer counts can give the wrong rank

First consider three active counts indexed by $t=k-1=0,1,2$. Identify a plane with a complex coordinate. On two planes let $T$ rotate the first by $i$ and leave the second unchanged. Use two site columns indexed by $z=1,i$. With $c=(-1-i)/2$, the bare lists are
$$
P_z(t)=\big((1+ct)z,(1+ct)z\big).
$$
They have real coefficient rank two. Their transported lists at the three counts equal
$$
Q_z(t)=\big((1+\overline c t)z,(1+ct)z\big),
$$
which have real coefficient rank four. Indeed $i^t(1+ct)=1+\overline c t$ on these three counts. At $t=3$ it fails. The two lists also have identical same-count Grams for every $t$. A common rotation of the first plane reconciles $T^t$ with the convention $T^k$.

Use apparatus axes $XI,YI,ZX,ZY$ in Pauli notation. The plane turn is implemented by conjugation using the product of the first two axes as generator, which commutes with the last two. Attach the columns to $n_1-n_2,n_3-n_4$. This is a pair Hamiltonian since $t=Q-1$. The three-count ambiguity is therefore physical within the model, even with a tracial full-support state. Every operation along a chain restricted to these counts agrees after transport, including coherent backtracking. Direct independent access to a hidden axis would change the problem.

For degree $d$ the number $2d+2$ is sharp for rejecting a rotation from a polynomial fit. Fix any phase $\lambda\ne1$ and solve $\lambda^k p(k)=q(k)$ at $2d+1$ consecutive points for two complex polynomials of degree at most $d$. There are more coefficients than equations. A nonzero solution has $p\ne0$ and cannot satisfy the next equation by section 2. The two real components of a complex polynomial form a Hermitian Pauli pair of coefficients. In particular $p(Q)$, in this real-plane sense, realizes the quadratic mean obstruction at five count values with no site dependence. This example addresses the background row separately.

## 4. A different ambiguity persists

The last result excludes a concealed turn **when the measured lists fit a model with a transparent transfer**. It does not say that two secretly rotating links can always be disentangled. [Rivals.md](Rivals.md) constructs a contrary pair for every finite count range and identifies a sharp cost in the number of phases against one particular rank-two family. The physical distinction is consequential. The accessible dynamics can be fully identified even when an extension attributing the dynamics to a hidden interaction and a moving reference is not unique.

[Direct checks](link.py) · [Report](link.txt). These verify the short counterexample, the quadratic obstruction, a noisy-bound calculation and basis-independent normalization of a six-count example. They check synthetic matrices, without using the forward learner to reconstruct a macroscopic register.
