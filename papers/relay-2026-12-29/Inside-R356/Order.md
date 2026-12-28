# Can an observer inside the apparatus tell which network it uses?

**R356 · First working proof · 29 December 2026**

[Previous comparison](../Inside-R355/Pace.md) · [Star model](../Inside-R355/Star.md) · [Exact basis checks](order.py) · [Report](order.txt)

A clock fit used the trace over the full local algebra. The field that produced the response occupied only one sector of that algebra. Does this matter? Even if one knows every possible experiment within the sector, a term that is never active can change the graph the full clock test would infer. Here is a family where that uncertainty is unbounded. Two extra criteria select the same extension within the family. Neither criterion follows from the accessible data alone.

## 1. Put the whole generator into the clock comparison

On tensor factors, let $R_i$ denote normalized partial trace at site $i$ followed by insertion of identity. Use the orthogonal decomposition of a Hermitian generator $H$ into exact supports $H_S$ from [R355](../Inside-R355/Pace.md). Discard scalar multiples of identity throughout. Denote the projection removing that scalar by $P$. Define the site share as a superoperator

$$
W_i H=\sum_{S\ni i} H_S/|S| .
$$

A small scalar change of clock rate at $i$ changes the generator by this operator in the previous least-discrepancy fit. Apply that rule continuously to the **current** generator, including all previous changes. Independent real log rates $q_i$ integrate exactly,

$$
H_S(q)=\exp\left(\frac{\sum_{i\in S}q_i}{|S|}\right)H_S(0).
$$

The scalar flows commute. A two-site term acquires the geometric mean of the two positive rate factors. A uniform change recovers ordinary global scaling. This follows from extending the local fit infinitesimally at every step. R355's first-order calculation alone does not impose the extension.

For an internal clock reading $X_i=X_i^\dagger$ acting at its own site, consider the Hermitian linear rule

$$
J_i C=(X_i C+C X_i)/2,\qquad A_i=P J_i W_i .
$$

This is an additional hypothesis for overlapping matter and clocks. It agrees with the commuting product when they are separate. In general a proposed local time derivative need not act as ordinary multiplication by a matrix. We test the rule as a candidate, without assuming it is forced. Its application includes the field energy because $W_i$ acts on the full generator. Flows $e^{u A_i}$ are finite-dimensional linear maps **on generators**. They are not physical time evolutions of states.

## 2. The exact obstruction to commuting changes

Fix $i\ne j$. For an interaction $H_S$ containing both, put $r=|S|$. A local multiplication can keep support $S$ or erase just the factor $i$. On the full component the two orders agree. On the smaller component the second allocation uses $1/(r-1)$ rather than $1/r$. Hence

$$
[W_j,A_i] H_S=\frac{R_i J_i H_S}{r^2(r-1)} .
$$

If either site is missing the commutator vanishes. For fixed $i$, distinct sets $S$ yield orthogonal reduced supports. There can be no cancellation. A term $Z_i Z_j$ with $X_i=Z_i$ gives $Z_j/4$. On a full two-qubit algebra this is a measurable Hamiltonian difference. For Pauli tests [the exact replay](order.txt) checks 23,968 ordered choices of sites and basis terms.

**Criterion for finite changes.** At each site supply one fixed reading $X_i$ and allow both $A_i$ and the scalar $W_i$. All finite changes may be made in any order on the given generator, with the same result at fixed total parameters, exactly when

```math
R_i(X_i^a H_S)=0\quad
\text{for every }|S|\ge2,\quad i\in S,\quad 0\le a<d_i ,
```

where $d_i$ is the number of distinct eigenvalues of $X_i$. Equivalently, the partial trace against each spectral projector vanishes.

**Proof.** The spectral projector formulation follows from polynomial interpolation, and extends the equalities to all powers. For $a=0$ they already hold by exact support. For all $a$, partial trace over $i$ allows cyclic movement of matrices acting at $i$ alone. Thus $R_i J_i^a H_S=R_i(X_i^a H_S)$. Operators at the other sites commute with these partial traces. If the criterion holds, products of the local Jordan operations on any interaction never lose a site. The weights on its support stay constant and the distinct site operations commute. On an on-site term only one Jordan flow can act and its scalar allocation is identity on centered terms. This proves sufficiency, including the scalar projection.

Conversely, if all orders agree, $W_j$ commutes with $A_i$ on $A_i^b H$ for every $b\ge0$, by differentiating the ordered exponentials at zero. The component at $S$ containing $i,j$ of $A_i^b H$ is obtained from $H_S$ alone, since no application of $A_i$ can drop another site. The commutator formula at $b=0$ forces the first moment to vanish. Inductively, if moments through $b$ vanish, this component is $J_i^b H_S/r^b$. The commutator forces the next moment to vanish. This proves necessity.

For a single nondegenerate two-state clock per site, the only traceless local directions surviving the criterion on an interaction are the two off-diagonal directions in the clock basis. On them the Jordan action is just multiplication by the midpoint of the two eigenvalues. If rate changes must commute for **every** possible choice of Hermitian reading, partial traces against a spanning set force every interaction to vanish. Order independence is a substantial restriction. Physical processes can have order effects.

## 3. A term nobody in the prepared sector can see

Use the two-copy star in [R355](../Inside-R355/Field.md). Write $d=1/(\sqrt n+1)$ for the squared coefficient on the hub. On one spoke in one copy, consider all positive number-conserving bond matrices that vanish on the empty pair and whose one-occupation block is the fixed projector multiple in that construction. They are exactly

$$
B_\lambda=(|01\rangle-\sqrt d|10\rangle)(\langle01|-\sqrt d\langle10|)+\lambda |11\rangle\langle11|,\qquad \lambda\ge0 .
$$

The earlier choice was zero. With exactly one excitation in each copy the new term is always zero. The two free generators agree on the entire prepared sector. The material interaction in R355 uses diagonal occupations, hence preserves both particle numbers. The coupled motion at a fixed common supplied weight is **identical at every coupling and time** for all $\lambda$. This remains true along any adaptive protocol whose operations preserve the sector and agree on it. It does not apply to controls that access two excitations in a copy.

With Pauli notation the exact two-site component is

$$
-\frac{\sqrt d}{2}(XX+YY)+\frac{\lambda-1-d}{4}ZZ .
$$

The coefficient entering the two-copy graph after removing the common scale is therefore

$$
c(\lambda)=d/2+(\lambda-1-d)^2/16 .
$$

It is unbounded even though the observed motion in the specified sector is unchanged. Take identical coefficients on each spoke and copy. In the R355 wave calibration replace $c$ by $c(\lambda)$. The positive root is unique for $c(\lambda)<1$ and impossible for $c(\lambda)\ge1$ with nonzero matter bond. The comparison between physically identical sector dynamics is at fixed supplied weight. Choosing a different self-consistent weight generally changes the actual dynamics.

## 4. Two ways to select the same extension

Minimizing the full tracial edge cost over this family selects the unique value $\lambda=1+d$. So does requiring the finite order criterion of Section 2 for the original diagonal clock readings of R355. Indeed the two copies' $ZZ$ terms contract against the clock at an endpoint into two independent Pauli signs on the other endpoint. Their coefficients in each local reading are nonzero. Neither the hopping terms nor a traceless matter sign at that endpoint can contribute. Thus the first moment already forces the $ZZ$ terms to vanish. Conversely, when they vanish, off-diagonal field hops trace to zero against all powers of a diagonal clock. Matter bonds, including their diagonal clock factors, have a traceless matter sign at each end. The criterion follows on the full grouped sites, even with on-site terms.

At this unique value the bond is exactly

```math
B_{1+d}=(b_{\rm leaf}-\sqrt d\, b_{\rm hub})^\dagger
(b_{\rm leaf}-\sqrt d\, b_{\rm hub})
```

with a two-state lowering operator at each endpoint. At four sites the two-copy coefficient moves from $5/18$ to $1/6$. The prepared field response at the same scale does not move at all. Positive extensions with arbitrary vacuum energies, extra sites, different global sectors or other controls were not covered by the uniqueness claim.

**Implication.** One can give the entire closed generator an order-independent family of clock perturbations under the stated reading rule. An observer with access to only the original sector cannot determine the inferred full graph. Both the minimum-cost convention and the order criterion are extra premises. Tests breaking the sector restriction or a definition of the geometry on the accessible algebra itself could distinguish what is physical. This calculation does not determine that choice.
