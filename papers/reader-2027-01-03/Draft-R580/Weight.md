# A closed formula for the qubit transfer weights

**R580 · Independent check of the finite optimization**  
[Channel problem](Channel.md) · [Finite optimum](Finite.md) · [Integer calculation](weight.py) · [Output](weight.txt)

The finite calculation couples a qubit into the first spin and removes a qubit from the second. The Bell projection contracts their logical indices. Four simple operations then replace the sum of Clebsch–Gordan products in [the enumeration](finite.py). This gives a separate exact check of all squared edge weights through memory dimension 29.

## 1. Formula

Write the incoming memory label as $x=(m,n)$, the outgoing label as $y=(m+i,n+j)$, where $i,j$ are each $+1$ or $-1$ and the labels are nonnegative. The two memory spins are $m/2,n/2$. Fix a diagonal spin $k/2$ occurring on input, and put $\ell=(m+n-k)/2$. The squared absolute Bell weight is

$$
 |w_{yx}|^2=\frac{N_{ij}}{4(m+1)(n+1+j)} .
$$

| $i,j$ | $N_{ij}$ |
|---|---|
| $+,+$ | $(\ell+1)(m+n-\ell+2)$ |
| $-,-$ | $\ell(m+n-\ell+1)$ |
| $+,-$ | $(m+1-\ell)(n-\ell)$ |
| $-,+$ | $(m-\ell)(n+1-\ell)$ |

An unavailable output spin gives zero. Changing the phases of the coupling maps can alter the signed amplitudes. The squared magnitudes suffice for the upper bounds and the particular attainments through dimension 29. The full optimization for larger budgets may need the relative phases within a common block.

## 2. Derivation

Use two pairs of bosonic modes $a_0,a_1$ and $b_0,b_1$ as a representation of symmetric tensor powers. The creation operators act by multiplying formal variables and the annihilators by differentiation. A monomial of powers $r_1,\ldots,r_4$ has squared norm $\prod r_i!$, and different monomials are orthogonal. Fixed occupations $N_a=m$ and $N_b=n$ realize the label $x$. These symbols are an algebraic device. No physical bosonic apparatus is required.

With the two logical indices ordered $0,1$, the input projection into spin $(m+1)/2$ acts by the two entries of $(a_0^\dagger,a_1^\dagger)/\sqrt{m+1}$. Into spin $(m-1)/2$ the entries are $(-a_1,a_0)/\sqrt{m+1}$. For example multiplication by $a_0^\dagger$ at powers $(m-r,r)$ gives the normalized coefficient $\sqrt{m-r+1}$ before division. These two rows are precisely the two spin couplings. On output take the adjoint rows for the $b$ modes starting at occupation $n+j$ and projecting to $n$. This introduces the denominator $\sqrt{n+1+j}$. Summing products with the same data index and dividing by two gives the Bell operator. With

$$
 P^\dagger=a_1^\dagger b_0^\dagger-a_0^\dagger b_1^\dagger,\qquad
 F=a_0^\dagger b_0+a_1^\dagger b_1 ,
$$

the four operators before the common division by $2\sqrt{(m+1)(n+1+j)}$ are respectively $P^\dagger,-P,F,F^\dagger$. Pair creation is a determinant invariant under simultaneous special unitary rotations of the two spinors. The transfer $F$ contracts equal spinor indices. Thus all four preserve diagonal spin.

A highest vector of spin $k/2$ is

$$
 v=(P^\dagger)^\ell(a_0^\dagger)^{m-\ell}
                       (b_0^\dagger)^{n-\ell}|0\rangle .
$$

Each singlet pair has zero total spin and the remaining $k$ indices are all up. Before the pairs are added the vector is killed by $P$. The identity $[P,P^\dagger]=N_a+N_b+2$ gives

$$
 P^\dagger P v=\ell(k+\ell+1)v=\ell(m+n-\ell+1)v .
$$

Indeed moving $P$ past the $\ell$ factors adds the arithmetic progression $k+2,k+4,\ldots,k+2\ell$. This gives the $-,-$ numerator. Adding $m+n+2$ gives the $+,+$ numerator. Expanding the two products of the transfer operators gives

$$
 F^\dagger F=(N_a+1)N_b-P^\dagger P,\qquad
 FF^\dagger=N_a(N_b+1)-P^\dagger P .
$$

Their eigenvalues give the other two rows. Each diagonal spin occurs once per label, so these squared norm ratios are precisely the squared scalar intertwiners after the common division.

## 3. Independent checks

[The script](weight.py) uses only standard Python. It enumerates **every** label subset within budget, including disconnected subsets, then tests connectivity. The 135,415 subsets give 195 connected nonsingleton supports, matching the graph-growth calculation in [finite.py](finite.py). Each of 183 directed edge and input-spin cases is evaluated by exact integer multiplication and differentiation on the unnormalized monomials. The script checks the norm ratio and, for a nonzero image, proportionality to the destination highest vector. All squared magnitudes match the closed formula and the reference table. The 47 zero weights are included.

For reproducibility the independent script embeds two SHA-256 fingerprints captured from the reference computation. It does not import the other program. For the supports fingerprint, sort the tuples from the reference function supports(29), flatten each tuple of labels to space-separated integers and end each line with LF. For the weight fingerprint, use the same loops over $m,n,i,j,k$ as in weight.py and replace the call to evaluate by the reference square((m,n),(m+i,n+j),k). Each line contains $m,n,i,j,k$ and the reduced numerator and denominator, separated by single spaces, followed by LF. Both strings use ASCII. This comparison verifies the finite input tables. The optimization over common contractions and the exact bounds on its exceptional matrices are separate arguments in [the finite proof](Finite.md).
