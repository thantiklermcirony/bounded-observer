# A preparation room and separate counters for a complete event

**Daniel John Murray · The Bounded Observer · R207 · 26 December 2026**

[Guide](README.md) · [Momentum experiment](Reconstruction.md) · [Packet estimates](Reference.md) · [Stationary controller model](Source.md)

Can missing branches of a collision produce false positives in the proposed measurement? We give a local-algebra construction for finite collections of states. It works without assuming asymptotic completeness. The crucial resource is an isolated vacuum and a narrow **total** energy budget that leaves no energy for an uncounted excitation after an accepted coincidence.

## 1 · Statement and assumptions

Work in the massive local theory of [Reference](Reference.md). Let the free packets have total energy in a small interval about $E_0$, with the same bound on the physical states under consideration. Choose an open interval $D$ slightly larger, of width strictly less than the energy gap $m$, containing those energies in its interior and with positive lower endpoint. Source and detector packets can be confined inside $D$. We may choose narrow total-energy windows since the reconstruction uses localized invariant mass and boost envelopes. Smooth charts and smaller supports suffice to test all interior masses.

Assume access to bounded local operations of the field algebra, including phase calibration on the one-particle shell. Almost-local creation operators have compact transfer, and spacetime translations of the spectral smearing can be cut down with rapid tails. For these properties and the spectral transfer rule see [Dybalski and Gérard, §2](https://arxiv.org/pdf/1308.5187#page=7). We give the construction explicitly to specify how much control it uses.

* A prescribed normalized scattering packet, including a coherent superposition of finitely many allowed particle sectors in the window, can be prepared on the vacuum to any norm tolerance by a unitary in a bounded early region.
* For any finite list of such input states and tolerance, a signed outgoing momentum count in a chosen $r$-particle channel can be approximated in expectation using binary effects in **mutually spacelike** late regions and a classical combination of the outcomes. The ideal count assigns zero on the orthogonal complement of the target outgoing space. No information about that complement has to be postulated.

The statement allows regions and the number of detectors to grow with accuracy. It concerns access to local operations. It does not supply a time-independent local field model of the equipment. Section 5 specifies the calibration dependence.

## 2 · The gap gives a useful exact identity

For a finite collection of disjoint momentum cells with separated velocity closures, choose one normalized one-particle packet per cell. Start with the special smooth Haag–Ruelle creators $B_j(t)$ of Reference §2, smeared with the corresponding positive-frequency solutions. Their vacuum vectors are the chosen modes, independent of $t$. The momentum transfer of each is confined to a small shell neighborhood. On a tuple $s$ of distinct cells let $A_s(t)$ be the ordered product of its creators and $\xi_s(t)=A_s(t)\Omega$. For every tuple used below choose cells and transfers small enough that the sum of transfer energies is contained in $D$. The orthonormal limiting vectors are $\xi_s^\pm=W_{|s|}^\pm$ applied to the free occupations. Distinct cells avoid repeated-mode factors.

More generally take any finite linear combination $A$ of such products, with common transfer window $D$. For every physical vector $\psi$ supported in energies $D$,

```math
 A^\dagger\psi=\langle A\Omega,\psi\rangle\,\Omega,\qquad
 AA^\dagger\psi=\langle A\Omega,\psi\rangle\, A\Omega.
```

Indeed the possible remaining energy lies in $D-D$ and is strictly below $m$. Positivity, the mass gap and vacuum uniqueness leave only the vacuum. Its coefficient follows by the adjoint identity. Also $A^\dagger\Omega=0$. This argument does not need an assumption about the particle content of $\psi$.

## 3 · Preparing the input

Approximate the desired free packet by a finite superposition of occupations as above. Such approximations are dense. Truncate tails, discard arbitrarily small neighborhoods of coincident velocities and of the boundaries of the chosen energy window, partition momentum into small cells with small gaps, and approximate continuous functions by functions constant on products of cells. Smooth the individual modes inside the cells. On a fixed finite set, approximate those modes by local vacuum vectors with the specified transfer patches, using cyclicity and the shell cutoff. Make the mode errors as small as needed before taking the time limit. For a symmetric packet perform the construction with the normalized free occupations. A finite sum over different allowed sectors uses the same reasoning.

Take $A(t)$ to be the incoming linear combination, divided by the norm of its vacuum vector, nonzero for sufficiently early times. Write $\xi=A(t)\Omega$. At this fixed time set

$$
 D_t=A(t)(I-A(t)A(t)^\dagger).
$$

By §2, $D_t\Omega=\xi$, $D_t^\dagger\Omega=0$, $D_t\xi=0$, $D_t^\dagger\xi=\Omega$. Thus $\exp((\pi/2)(D_t-D_t^\dagger))$ takes $\Omega$ exactly to $\xi$. At large negative times $\xi$ approaches the intended code state. No success outcome has been selected.

Truncate each smeared creator to a bounded region following its velocity cell, allowing a small thickening proportional to $|t|$. Outside the enlarged velocity support the free smearing has rapidly decreasing integrated tails by integration by parts. Almost locality supplies rapid errors for the additional translation truncation. The operator norms grow at most polynomially, so the product and polynomial errors still decrease rapidly. Enclose the finitely many early regions in one bounded double cone. The exponent of the cut-down skew-adjoint operator is a local unitary. The difference of the two unitaries is bounded by the norm difference of their exponents, by integration along the unitary groups. The finite preparation can leave the energy window with small norm error. We evaluate the ideal experiment first, then account for this error by boundedness of the measurement.

## 4 · Counting without assuming a complete scattering basis

For each late cell use its cut-down creator $c_j(t)$, $N_j=c_j c_j^\dagger$ and the local binary effect

$$
 F_j=\frac{2N_j}{I+N_j^2},\qquad 0\le F_j\le I,\qquad F_j\le2N_j .
$$

Use cells whose enclosing velocity balls have positive mutual gaps. Finite unions of small separated balls approximate a bounded momentum region in measure, for example by a disjoint ball covering up to a null set followed by a finite truncation and slight shrinking. The corresponding late double cones can be made mutually spacelike for sufficiently large $t$. All effects of different cells commute.

On the finitely many chosen outgoing occupations, $N_j$ approaches the identity if the cell is occupied and zero otherwise, in vector norm on each column. Commute the spectator creators past it using separated supports. On vacuum use $B_j^\dagger\Omega=0$ and $B_j^\dagger B_j\Omega=\Omega$ from the same transfer argument in the one-particle window. Replacement by cut-down creators costs rapid errors. These statements initially hold on $\xi_s(t)$ and suffice there, since the scalar function $2x/(1+x^2)$ has bounded derivative on the nonnegative axis and agrees with the intended values at zero and one. Spectral calculus transfers the estimates to $F_j$. Then use the boundedness of $F_j$ to replace the approximants by the true limiting $\xi_s^+$. A union bound gives correct joint occupancy on this finite code.

**False positives.** Let $\psi_\perp$ have energies in $D$ and be orthogonal to the outgoing $r$-particle space. For an accepted tuple $s$ of $r$ cells the probability that all those cells respond is at most

```math
 \left\langle\psi_\perp,\prod_{j\in s}F_j\,\psi_\perp\right\rangle
 \le 2^r\left\|\left(\prod_{j\in s}c_j\right)^\dagger\psi_\perp\right\|^2
 \longrightarrow 0 .
```

The product inequality holds by commutativity for distinct cells. The uncut adjoint product gives exactly $\langle\xi_s(t),\psi_\perp\rangle\Omega$ by §2. Its limit vanishes by orthogonality. The cut-down error in the product tends to zero. The same argument works for any fixed vector orthogonal to the chosen finite code in this energy window. Only finitely many tuples are accepted at a given accuracy. A finite union of them still gives a vanishing false-positive probability.

Define the classical score to be the assigned sign if exactly an accepted tuple responds and zero otherwise. Give zero an independent fair bit if required. On the finite code the positive and negative effects approximate the respective projections, including off-diagonal entries, by positivity and Cauchy–Schwarz. On $\psi_\perp$ both probabilities vanish, and cross terms with the code vanish by the same inequality.

To approximate the actual sign test, approximate the $r$-particle projections of the finitely many physical test vectors by code packets. The projection onto the scattering channel commutes with physical translations by intertwining. At fixed $L$ only finitely many sign boundaries meet a compact support. These boundaries are null by [Reference §4](Reference.md), so cells can avoid them at arbitrarily small probability cost. For almost every configuration, sufficiently fine cells specify the sign and fit the energy window. The residual error in the $r$ channel is small in norm, the orthogonal remainder is handled above, and the signed effect has norm at most one. This also bounds the contribution of imperfect preparation. For a common refining sequence at fixed $L$, choose the mesh at stage $h$ to resolve the first $h$ vectors of a dense list in the selected channel on the narrower band to norm error less than $1/h$. Use separability of the free sector. Write $C_s(t)=\prod_{j\in s}c_j(t)$ in the same order as $A_s(t)$. Take the late time large enough that the sum of the column error probabilities is below $h^{-2}$ and also

```math
 \sum_{s\ {\rm accepted}}2^r\big(\|\xi_s(t)-\xi_s^+\|+\|A_s(t)-C_s(t)\|\big)^2<h^{-2}.
```

The latter bounds the probability of any acceptance uniformly on unit vectors in the band perpendicular to the finite code. On code vectors use Cauchy–Schwarz on the column errors, using $F^2\le F$ for each joint effect and likewise for $I-F$. This controls vector error on superpositions by the square root of the summed error probabilities for each sign. Density and boundedness give strong convergence on the specified narrower band. Different total-energy windows are handled by separate preparations and detector settings. Pooling acceptances across arbitrarily separated windows would invalidate the bound from $D-D$. A finite performance guarantee requires bounds on the packet tails.

## 5 · Where the apparatus enters

The separated counters require one-particle calibration and access to nonlinear functions of smeared local operators. Their responses are combined later, in a common causal future. The early preparation can act jointly across the whole source region. No instantaneous communication between late detectors is used. The ideal sign is invariant. Finite detector arrays use an inertial chart and their angular and energy errors must be controlled. At finite time the cut-down operations are not required to commute exactly with total energy and momentum.

The construction permits each theory its own physical implementation of a commonly defined free preparation and measurement. The transfer patches can be chosen kinematically. The actual field operators and the approach to the limits can depend on the theory. The vacuum normalization in §3 tends to the known free normalization, so that normalization can also be used from the outset to arbitrary accuracy. There is no common black-box calibration theorem here. [Source](Source.md) gives a different tradeoff in which a common stationary controller can be specified under a shared channel embedding, with no proof of its spatial locality.

If the gap is absent, an adjoint product can leave a soft excitation and the false-positive estimate need not hold. If $D$ is too wide, it can leave an ordinary massive one. If access is restricted by an additional exact charge, the proposed source may be forbidden. These are physical restrictions on the experiment. The construction does not show why such controllable apparatus forms spontaneously.
