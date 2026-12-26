# Can a collision tell a place from an internal label?

**R222 · Analytical draft for review**

[Guide](README.md) · [Single-particle test](Port.md) · [Numerical checks](pair.py)

A single-particle experiment can represent a hidden system in several bases. Calling some coordinates places and the rest internal labels does not make that assignment measurable. Here a second particle tests the assignment. The useful observation is how the two particles affect one another while both are beyond the access port.

The result has three levels. With fixed dynamics, an early return can identify successive groups of sites under a separation condition. With several calibrated kinetic scales, the boundary determines the entire exchange-symmetric collision operator, even if the proposed contact law is wrong. If a contact law survives, a finite algebra calculation counts the internal degrees that can genuinely propagate alike everywhere.

## 1 · Experimental contract

Take a finite one-particle space $X$ of dimension $N$ with Hermitian generator $H$ and known port isometry $J:E\to X$. Energies use $\hbar=1$. Assume the port is cyclic, meaning that $H^j J E$ spans $X$ when all powers are included. Use the one-particle reconstruction in its port-fixed coordinates. For clarity, the Gram matrices of vectors $H^j Je$ have entries formed from $J^\dagger H^{j+k}J$. Inserting $H$ uses one higher power. In dimension at most $N$, powers through $2N-1$ thus suffice by choosing an independent spanning list from degrees zero through $N-1$. A unitary matching the calibrated input lists is the remaining coordinate freedom.

Use two distinguishable probes sharing this space and calibration, one of each type. During their overlap let

$$
 G(s,\xi)=s F_\xi+V,\qquad
 F_\xi=H\otimes I+\xi I\otimes H,
 \qquad V^\dagger=V,\qquad S V S=V
$$

where $S$ exchanges tensor slots. The particles only see their own free term when alone. The interaction is fixed during each trial. The simple experiment uses $s=\xi=1$. The stronger experiment below requires several known positive pairs $(s,\xi)$ with exactly the same $V$. Such control over the kinetic terms is a significant extra input. All coefficients can be reported in common clock units.

**Port records.** Launch the first particle through $J$, let it propagate alone for $u$, add the second through $J$, propagate jointly for $t$, extract the second at $J$, propagate the first alone for $v$ and extract it at $J$. Record complex transition amplitudes by comparison with a calibrated bypass. For example, interfere the amplitude $A$ and a known unit bypass with phase $0$ and $\pi/2$, including separate arm intensities. The two cross terms give the real and imaginary parts. Failed extraction is a separate outcome, so the amplitude includes its actual weight. The required creation and extraction operations are coherent, localized in the port coordinates and idealized. This protocol supplies stage timing and a phase convention.

The amplitudes are matrix entries of

$$
 (J^\dagger e^{-isHv}\otimes J^\dagger)
 e^{-itG(s,\xi)}
 (e^{-isHu} J\otimes J).
$$

By varying the end delays these determine the compression by $B=I_X\otimes J$. Indeed let $h$ be the number of distinct eigenvalues of $H$. Choose $h$ equally spaced end delays beginning with zero with step small enough that the $h$ spectral phases are distinct. Vandermonde inversion recovers the components on each eigenspace. Cyclicity gives full span there. The same argument works at extraction. Thus no prepared arbitrary vector in a hidden site has been assumed.

The compressed moments $B^\dagger G^k B$ used below can also be obtained from finitely many exact population amplitudes. Assume a spectral band of known width for $G$ and choose a time step small enough to avoid phase aliasing in that band. Take the samples at integer multiples $0,\ldots,2N^2-1$. Each matrix entry is a finite sum of at most $N^2$ distinct phases to the sampled power. If two models agree, the union of their phases has at most $2N^2$ elements and the Vandermonde system forces each matrix weight to agree. The band fixes each energy. Equivalently one can solve for a finite spectral representation satisfying those equations. This is exact identifiability. Estimation with noise requires separation and conditioning controls.

## 2 · Fixed dynamics, first visible collision

Test the contact hypothesis

```math
 V=\sum_x g_x P_x\otimes P_x,\qquad
 P_xP_y=\delta_{xy}P_x,\quad P_x^\dagger=P_x,\quad
 \sum_x P_x=I,\quad g_x\in\mathbb R\setminus\{0\}.
```

Each nonzero $P_x$ is a proposed site with unspecified internal dimension. A site has the same collision strength for every pair of its internal states. The fixed-strength construction in this section assumes a common $g_x=g$, and the whole port lies inside one site. Then $B^\dagger V B=gP_{\rm port}\otimes I_E$ determines that projector and $g$.

Define the order of a site by the first $r$ with $P_xH^r J\ne0$. Every order is below $h$ by cyclicity. Suppose all sites of order below $r$ have been recovered, and put $`G_{<r}=F_1+\sum_{\text{order}<r}gP_x\otimes P_x`$. For $G=G(1,1)$,

```math
 B^\dagger(G^{2r+1}-G_{<r}^{2r+1})B
 =g\sum_{\text{order}=r} P_x\otimes (J^\dagger H^r P_x H^rJ). \tag{1}
```

**Qualification on lower sites.** For (1) we need propagation to the new subspace to take $r$ steps even when lower site projections are interspersed, with only the free powers contributing at that order. A sufficient condition is that $H$ connects only equal or adjacent orders, and order zero is the port site. This condition holds on a chain with full-rank successive hops. It can fail under destructive interference on a general graph. In the proof the second particle must cross at least $r$ edges before an as yet omitted collision, then return across $r$ edges. Lower collision terms preserve its order. All powers through $2r$ therefore agree, and at $2r+1$ the only available terms contain the one new collision with $r$ free second-particle steps on either side. This proves (1) under the qualification.

Divide by $g$ and compress the last factor onto any unit port vector $f$. The result is a positive sum of orthogonal projections with coefficients $`\|P_x H^rJf\|^2`$. Choose $f$ for which all these coefficients are positive and distinct. Such a choice exists exactly when the nonzero port Gram matrices at this order are pairwise different, since a finite union of proper quadratic zero sets cannot fill the port. The positive spectral projections recover the sites. A finite alternative is to reconstruct the joint projections from the full matrix of port entries, using polarization. The stage can even check for an unnoticed merger. For a measured eigenspace $P$ with positive eigenvalue $w$, the number of merged sites is $`\|P H^rJf\|^2/w`$, provided no site has been missed. To avoid accidental zeros use a positive definite port density in place of $|f\rangle\langle f|$. Distinctness is generic over such densities under the same condition. If there is a tie, report a group and stop the induction unless separately resolved.

### A separation that free probes miss

Use a three-site chain with two colours, unit links, zero on-site terms and a two-colour port at site zero. First take each colour pair at fixed chain index as one collision site. Alternatively keep site zero and interchange the two **blue** orbitals at indices 1 and 2 in the contact assignment alone. Every free observation still agrees, since $H,J$ are identical. In the second assignment the first shell contains two different contact sites, one reached in red and the other in blue. All second-particle return moments up to degree two agree. The third differs by operator norm one at $g=1$. This follows from (1) because a red launch activates only the contact projector containing the first red neighbour. Its blue partner is different in the two models. The earliest differing amplitude coefficient has norm $1/6$ in the fully reconstructed compression. This example distinguishes partitions of modes even though the free Hamiltonian has an exact repeated spectrum.

## 3 · Recovering an arbitrary symmetric collision before testing locality

The stronger experiment does not assume the contact form, graph distances, nondegenerate energies or a separated set of sites. Choose $h$ distinct positive ratios $\xi$ and, at each ratio, $2h-1$ distinct positive values of $s$. The same $H,J,V$ must describe all runs.

**Theorem.** These port data determine every entry of $V$ in the one-particle coordinates on both factors. Thus two such models with identical data and cyclic port are related by a common one-body unitary acting on both factors. No arbitrary rotation of hidden pair states remains.

### Isolate the single collision exactly

For $1\le k\le2h-1$, subtract $s^k B^\dagger F_\xi^k B$ from $B^\dagger G(s,\xi)^k B$. The remainder is a polynomial of degree at most $k-1$ in $s$. Its leading coefficient in that degree is

$$
 M_k(\xi)=\sum_{j=0}^{k-1} B^\dagger F_\xi^j V F_\xi^{k-1-j}B .
$$

Ordinary interpolation determines it. All terms with two or more collisions drop out by degree, even at large interaction strength. This operation requires fixed collision coefficients across the speed settings.

### Separate distinct first-particle energies

Choose any orthonormal eigenbasis of $H$. For two basis vectors $a,b$ write $A,B_0$ for their energies, and $X_{ab}=(\langle a|\otimes I)V(|b\rangle\otimes I)$. For distinct eigenvalues $e_i$ write $\Pi_i$ for their full projections and $J_i=\Pi_i J$. Then the $a,b$ block of $M_k$ is the coefficient of $z^{-(k+1)}$ in

$$
 R_{ab}(z,\xi)=
 \sum_{i,j=1}^h
 \frac{J_i^\dagger X_{ab}J_j}
 {(z-A-\xi e_i)(z-B_0-\xi e_j)}. \tag{2}
$$

The expansion at infinity is the product of two geometric series with one insertion of $X_{ab}$. Multiply by the product of all $2h$ listed linear denominator factors, counting repeats. The numerator has degree at most $2h-2$. The terms $z^{-2}$ through $z^{-2h}$ therefore give the entire rational function. Even coincidences of poles between the two lists cause no difficulty.

For $A\ne B_0$ put $u=(z-A)/\xi$, $v=(z-B_0)/\xi$ and $p(u)=\prod_i(u-e_i)$. The polynomial

```math
 D(u,v)=\sum_{i,j} J_i^\dagger X_{ab}J_j\,
 \frac{p(u)}{u-e_i}\frac{p(v)}{v-e_j}
```

has degree at most $h-1$ in each variable. Equation (2) gives its values via $\xi^2 p(u)p(v)R_{ab}$ on the $h$ parallel lines $v=u+(A-B_0)/\xi$. At fixed $u$ these give $h$ different arguments for interpolation in $v$. Apparent poles are removed by polynomial cancellation before evaluation. Consequently all matrix coefficients follow by evaluating $D(e_i,e_j)/(p'(e_i)p'(e_j))$.

Each $J_i$ maps onto the whole eigenspace $\Pi_i X$ by cyclicity. Choosing a right inverse into the port gives the desired uncompressed blocks from $J_i^\dagger X_{ab}J_j$. This determines every entry where the two first-slot energies differ.

### The equal-energy obstruction and the role of exchange

If $A=B_0$, the parallel lines collapse. Exchange symmetry gives all entries where the two second-slot energies differ, by interchanging both incoming and outgoing slots in the entries already found. For the remaining entries take the coefficient of the double pole at $z=A+\xi e_i$ in (2). It is exactly $J_i^\dagger X_{ab}J_i$. The other terms have at most simple poles there. Cyclicity lifts this matrix even within a degenerate second-slot energy. This proves the claim, including $h=1$.

If exchange symmetry is unjustified, add the reversed experiment with the other probe loaded first and extracted last. The distinct-energy argument then covers the missing entries directly. Swapping only a name on paper is insufficient.

### How much can one fixed apparatus hide?

At a single setting $s=\xi=1$, take a nontrivial unitary $U$ that acts only on $(JE)^\perp\otimes(JE)^\perp$, commutes with exchange, and is identity on its orthogonal complement. Then

$$
 V'=U(F_1+V)U^\dagger-F_1
$$

gives identical endpoint data at **all** times, even reversing probe order. Each injection and extraction lies where $U$ acts as identity. The alternative interaction may move particles rather than simply shift contact energy. For the chain example, negating the double-hidden sector changes a hopping entry and cannot be a contact potential with the same port site. Any such contact potential commutes with the first probe's port-site projector. A modified hop between sectors of different first-probe port occupancy does not. Thus the restricted fixed-setting reconstruction and the general fixed-setting ambiguity are consistent.

## 4 · Inferring sites and testing whether labels travel together

With $V$ known, form its first-slot slice space

```math
 \mathcal S=\mathrm{span}\{(I\otimes\langle u|)V(I\otimes|v\rangle):u,v\in X\}.
```

There is an exact contact test. Require $\mathcal S$ to be a unital, commutative algebra closed under adjoints. Simultaneous diagonalization of the Hermitian elements then yields minimal nonzero projections $P_x$, with equal joint eigenvalues grouped together. These projections belong to the algebra by polynomial interpolation on a separating linear combination of the diagonal generators. Require in addition

$$
 V=\sum_x g_x P_x\otimes P_x,\qquad
 g_x=\frac{\mathrm{tr}[(P_x\otimes P_x)V]}{\mathrm{rank}(P_x)^2}\ne0 .
$$

These conditions suffice by inspection. They are necessary since slicing a true contact by a vector at an individual site gives $g_x P_x$ and every slice is in their span. They also prove uniqueness of the projectors up to permutation, including for repeated strengths. Arbitrary unitary coordinates inside each site remain unlabelled. This is an operational partition according to the interaction. A location in a pre-existing continuum, spatial distance and a dimensionality of space do not follow from the algebra.

### Largest common spectator

The question now is which internal labels can pass through all these operations without changing the physics of their partners. A spectator of dimension $q$ means a single unitary identification

$$
 X=Y\otimes\mathbb C^q,\quad H=H_Y\otimes I_q,\quad P_x=P_{x,Y}\otimes I_q
$$

for every site. Under this identification the contact also leaves both internal labels alone.

Take the finite Hermitian list $H,P_1,\ldots,P_l$. Split it into common irreducible reducing subspaces by recursively diagonalizing a nonscalar Hermitian matrix commuting with every restricted member, until none remains. Group irreducible lists equivalent by simultaneous unitary conjugacy and let $m_j$ count the copies of each distinct list. Then

$$
 q_{\max}=\gcd_j m_j .
$$

To see this, any intertwiner between irreducible lists is zero or proportional to a unitary. Its adjoint times itself and its reverse product commute with the respective Hermitian lists and hence are scalars. Intertwiners within one list are scalar by splitting into Hermitian and skew parts. Thus the multiplicity of any type equals the dimension of its intertwiner space into the full list, independent of the chosen splitting. A spectator $q$ repeats every irreducible type a multiple of $q$ times. Conversely any common divisor permits grouping identical blocks into packets of $q$ and using their copy index as the spectator. For equal site rank $c$, the whole internal space propagates identically precisely when $q_{\max}=c$. A conserved classical label alone need not have this property.

The chain example has $q_{\max}=2$ for the original partition. It falls to one for the interchanged blue partition. A commuting matrix must preserve the port and then act by the same two-colour matrix on every chain index by the free hops. Preserving the reassigned contact forces this matrix to be diagonal. There are then two inequivalent irreducible lists of multiplicity one. The one-particle Hamiltonian alone gave no warning.

### Quantitative comparison

Given a proposed $q$-factorization compatible with the site projections, put $E_{ij}=I_Y\otimes|i\rangle\langle j|$. The closest label-independent Hamiltonian in Hilbert–Schmidt norm is $`\Pi H=(\mathrm{tr}_{\mathbb C^q}H/q)\otimes I_q`$ by orthogonal projection. Then

```math
 \sum_{i,j}\|[H,E_{ij}]\|_{\rm HS}^2=2q\|H-\Pi H\|_{\rm HS}^2 .
```

Expand the squares using $\sum_{ij} E_{ij}^\dagger E_{ij}=qI$ and $\sum_{ij}E_{ij}^\dagger H E_{ij}=q\Pi H$. With compatible ranks the minimum over factorizations exists by compactness of site-unitary choices. This is a distance to a common spectator law, even when exact multiplicity jumps. A particular internal label prepared at the port imposes additional matching constraints. Include them in the minimization if they are part of the claim.

### Does the actual port label survive collisions?

Suppose the [single-particle test](Port.md) has supplied a port factorization $E=E_0\otimes C$ and a unique lift $R(U)$ of every unitary $U$ on $C$ to the cyclic one-particle system. In our notation $R(U)H=HR(U)$ and $R(U)J=Jr(U)$ with $r(U)=I_{E_0}\otimes U$. Testing these particular labels is stronger than merely finding some spectator dimension.

For contact $V$, the following are equivalent.

1. Every site projection commutes with every $R(U)$.
2. The interaction preserves the labels of the two probes under **independent** lifted basis changes on either slot.
3. For every setting of section 3 the measured coefficient stack $M_k(\xi)$ is invariant under conjugation by the **joint** change $R(U)\otimes r(U)$ for every $U$.

The first implication follows from the tensor form. The second gives the third because the free evolution also commutes with the rotations. Conversely conjugating $V$ by $R(U)\otimes R(U)$ produces exactly the simultaneous conjugation in 3 by the port intertwining identity. Section 3 is injective on exchange-symmetric interactions, so the simultaneous rotations leave $V$ fixed. Each rotation therefore preserves the first-slot slice algebra and permutes its minimal projections. This permutation must be the identity. Every unitary is joined to the identity by continuously varying its eigenphases, the lift is continuous in the single-particle product representation, and a continuous path among finitely many distinct projections is constant. This proves 1.

It suffices to test infinitesimal commutators for a Hermitian matrix basis on $C$, using the sum of generators on the two slots, since exponentiation then gives all joint changes. Equivalently, use a finite spanning set of the linear maps of joint conjugation. Thus a collision can test the specific label identified by free propagation. In the chain example simply exchanging red and blue passes even in the reassigned model, since it permutes its last two contact projections. Rotating to equal red–blue superpositions detects the mismatch at the third compressed moment. A discrete label permutation alone would have missed it. With unrestricted interactions the implication from simultaneous to independent rotations fails. The swap operator on a nontrivial identical pair is invariant under simultaneous rotations and generally changes under independent ones. It fails the commutative slice test.

## 5 · Finite errors, including nearly coincident energies

For fixed calibrated $H,J$ and the scale family of section 3, the recovered $V$ is Lipschitz in **raw complex amplitudes** on any bounded pair-generator band. The constants below can be large. They give a checkable sufficient test.

### From finite samples to moments without a pole-spacing assumption

Let the overlap samples have times $0,\tau,\ldots,(2N^2-1)\tau$. Suppose both trial generators have norm at most $L$ and $r=\tau L<1$. All spectral phases are in $|z-1|\le r$. Fix $`r<R<1`$. For the union of the two phase sets, interpolate $f_k(z)=(i\log z/\tau)^k$ by a polynomial of degree at most $2N^2-1$ using the logarithm analytic in $|z-1|<1$ with $\log1=0$. The same polynomial sends both time-step unitaries to their respective $`k`$th generator powers by spectral decomposition.

In Newton form, coefficient $j$ is the contour integral of $f_k(z)$ divided by $\prod_{l=0}^j(z-z_l)$ around $|z-1|=R$, with factor $1/(2\pi i)$. Indeed summing the residues at the distinct nodes gives the leading Lagrange coefficient on the first $j+1$ nodes, just the Newton coefficient. The sum of absolute monomial coefficients of $`\prod_{l<j}(z-z_l)`$ is at most $2^j$. Hence the total absolute coefficient sum is at most

$$
 A_k=\frac{R}{R-r}\left(\frac{-\log(1-R)}{\tau}\right)^k
 \sum_{j=0}^{2N^2-1}\left(\frac{2}{R-r}\right)^j .
$$

No small spectral gap enters this bound. Interpolation is being used to **compare** consistent models. The observer need not know their union of nodes beforehand.

Stack the delay data into a matrix of all outgoing versus incoming settings for each overlap time. Let $b$ bound the product of operator norms of the left and right inverses undoing the end-delay maps of section 1, uniformly over settings. If every pair of corresponding stacked matrices differs by at most $\epsilon$ in Hilbert–Schmidt norm, the compressed moment difference is at most $b\epsilon A_k$.

### From moments to interactions

Let $w_k$ be the absolute row sum for extracting coefficient $k-1$ from the chosen $k$-point scale interpolation, using any fixed subset of the available settings. Let $\mathcal L$ map exchange-symmetric Hermitian matrices $V$ to the stack of all $M_k(\xi)$ at all $h$ ratios. Use the real Hilbert–Schmidt geometry and a sum of squares over the stack. Its smallest singular value $\sigma$ is positive by the injectivity proof. Consequently

```math
 \|V-\widetilde V\|_{\rm HS}\le
 \frac{b\epsilon}{\sigma}
 \left(h\sum_{k=1}^{2h-1} w_k^2 A_k^2\right)^{1/2}. \tag{3}
```

If both models fit measured matrices to tolerance $\eta$, take $\epsilon=2\eta$. With uncertain one-particle calibration an alignment estimate is also necessary. For example if $`\|\widetilde H-H\|_{\rm op}\le\gamma`$ in aligned coordinates with $J$ unchanged, replacing $\widetilde H$ by $H$ in the second model costs at most $s\gamma [u+v+(1+\xi)t]$ per normalized amplitude by the propagator integral and telescoping. Include those errors in the stacked tolerance and enlarge $L$ accordingly. The singular value in (3) applies to the common aligned $H$. A loss of cyclic coverage can make this procedure fail.

### From interactions to a stable count of places

Take two exact contact fits with all strengths of absolute value at least $`g_*>0`$. Set $`\delta=\|V-\widetilde V\|_{\rm HS}`$. If $`\delta<g_*/2`$, the fits have the same number of sites, and after a permutation

```math
 \|P_x-\widetilde P_x\|_{\rm op}\le2\delta/g_* .
```

To prove it, contract the second slot against $`P_x/(g_x \mathrm{rank}\,P_x)`$ using the trace. The exact result for $V$ is $P_x$. For $\widetilde V$ we get a Hermitian matrix $Y$ in the span of $\widetilde P_y$ with

```math
 \|Y-P_x\|_{\rm op}\le
 \|Y-P_x\|_{\rm HS}\le\delta/(|g_x|\sqrt{\mathrm{rank}\, P_x})
 \le\delta/g_*,
```

by entrywise Cauchy–Schwarz. Every eigenvalue of $Y$ is within that error of 0 or 1, by applying $Y-P_x$ to a unit eigenvector. Rounding at $1/2$ yields a sum of primed projections within $`2\delta/g_*<1`$ of $P_x$ and of the same rank. To show disjointness, if $Y$ has eigenvalue $y>1/2$ there, then for any unit vector $v$ on that site,

```math
 \|(Y-P_x)v\|^2=(1-y)^2\|P_xv\|^2+y^2(1-\|P_xv\|^2)<1/4.
```

If $`\|P_xv\|^2\le1/2`$, the right side would be at least $[(1-y)^2+y^2]/2\ge1/4$. Thus more than half lies in $P_x$. No primed site can be selected for two distinct $x$. Each $x$ selects at least one. Reversing the argument gives the opposite count inequality, hence a bijection and the stated bound. No separation of two *different* nonzero strengths is needed.

The comparison is conditional on both fits having contact form. Excluding all contact fits is also a meaningful outcome. A lower bound on the strength is essential for a uniform count. Splitting a site into two and taking all affected couplings arbitrarily close to zero costs arbitrarily little in measured operator norm.

## 6 · Checks and interpretation

The [script](pair.py) checks the reassigned-blue example, the undetectable modification at one setting, the error estimate for perturbed contact fits and an arbitrary exchange-symmetric $16\times16$ interaction. In the last test, each distinct one-body energy has multiplicity two. Six settings recover all 256 complex entries from exact synthetic compressed moments to a numerical tolerance of $10^{-10}$ in Hilbert–Schmidt norm. A separate end-delay simulation supplies the spectral nodes to check the port sandwich and moment inversion. The finite-data theorem and conditioning estimates are analytical. The numerical example does not certify that fitting unknown noisy nodes is easy.

The point of the contact assumption is to give an independently testable meaning to a place. A theory that inserts the word “site” before specifying any interaction can change its basis and keep exactly the same experiments. Once two-body records determine an operator, we can test whether any contact partition is consistent with it and whether it supports the proposed identical labels. Other interaction laws may pick different structures. Even an exact contact partition does not force a particular geometry of empty space or derive the assumed quantum dynamics.
