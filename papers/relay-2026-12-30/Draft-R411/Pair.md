# Two travellers already put a ceiling on the room

**Daniel John Murray · Bounded Observer R411 · 30 December 2026 · Written proof for review**

[All fixed orders](Weights.md) · [Sharp stopping rule](Cutoff.md) · [Another proof and prior work](Context.md) · [Checks](swap.py)

The original law tests every finite number of travellers. How much does its two-traveller clause alone say? We start with no space of states, topology on journeys or bounded operator assumption.

## Statement

Let $M$ be an involutive monoid, $W:M\to\mathbb C$, and $d=W(1)\ge0$. Denote the published two-traveller positive kernel by $L_2$. Then $L_2$ holds precisely for
$$
 W(a)=\sum_\alpha \mathrm{Tr}(\rho_\alpha\pi_\alpha(a)),\qquad \rho_\alpha\ge I
$$
with finitely many inequivalent irreducible finite-dimensional unital star representations $\pi_\alpha$. The empty sum gives zero. The rank of the single-traveller kernel is $\sum_\alpha n_\alpha^2\le d^2$, where $n_\alpha$ are block sizes. Positive real weights are possible. The conclusion that every weight is an integer multiplicity needs more.

## From a comparison to a finite algebra

Extend $W$ linearly to $B=\mathbb C[M]$. With either fixed permutation the diagonal block is the product pairing $`W(a^*c)W(b^*e)`$. Between the identity row $(a,b)$ and the swapped column $(c,e)$ it is

```math
 C((a,b),(c,e))=W(b^*e\,a^*c).
```

The order follows from the highest-labelled start in the release. These tests extend to arbitrary lists of simple tensors over $B$ by expanding each slot, using the conjugated coefficients on the left. If $d=0$ the swapped idle vector has zero diagonal and hence zero cross terms. Taking $b=1$ forces $W=0$. Otherwise freeze the second traveller to obtain a positive form $`\langle a,c\rangle=W(a^*c)`$.

The null space $N$ is a left ideal since $`\langle za,y\rangle=\langle a,z^*y\rangle`$ and a null row pairs to zero with everything. Comparing $(a,b)$ to the swapped idle vector gives $\overline{W(ab)}$ and its squared modulus is at most $`d^2\|a\|^2\|b\|^2`$. Thus for $a\in N$, take $`b=a^*`$ to get $`W(aa^*)=0`$. The null ideal is star-closed and hence two-sided. All products and pairings descend to $A=B/N$, equipped with its positive definite inner product.

Let $U$ be any finite-dimensional star-stable subspace with orthonormal basis $u_i$. The vectors $(u_i,u_j)$ in the identity part of the comparison are orthonormal. Bessel's inequality in the finite comparison Gram matrix against the swapped idle vector gives
$$
 \sum_{ij}|W(u_i u_j)|^2\le d^2.
$$
In the basis of $U$ star is the antilinear map $z\mapsto H\bar z$ with $H_{ij}=\overline{W(u_j u_i)}$. Thus $H\bar H=I$, even though star need not preserve norm. Taking real traces and using $2\mathrm{Re}(H_{ij}\overline{H_{ji}})\le|H_{ij}|^2+|H_{ji}|^2$ gives
$$
 \dim U\le\sum_{ij}|H_{ij}|^2\le d^2.
$$
Every finite list lies in such a subspace by adjoining its reversals. This proves $\dim A\le d^2$.

Left multiplication on $A$ is a faithful unital star representation since we have an identity and the adjoint pairing above. The finite-dimensional star algebra structure theorem gives a direct sum of full matrix algebras. Each positive functional there has a density matrix, which is strictly positive since the original null space has been removed. The single-traveller rank equals the dimension of this quotient.

## The exact floor on every eigenvalue

Diagonalize the densities with eigenvalues $\lambda_j$. Within a block $F_{ij}=E_{ij}/\sqrt{\lambda_j}$ are orthonormal. In this basis the two diagonal parts of the test are identities. In the cross term a row $(F_{ij},F_{lq})$ from different blocks is zero. In one block there is exactly one nonzero column $(F_{iq},F_{lj})$, with value $1/\lambda_j$ by multiplying the units in the stated order. Different rows use different columns. A matrix with identity diagonal blocks is positive exactly when its cross operator is a contraction. This proves $\lambda_j\ge1$ and the converse. For externally supplied inequivalent irreducibles the simultaneous span is the full direct sum by the finite-dimensional double commutant argument in [Weights](Weights.md).

If $d>0$, equality in $\sum n_\alpha^2\le(\sum n_\alpha)^2\le d^2$ occurs precisely for one block with identity density. In particular the fourth-trace inequality of [R410](../Draft-R410/Routes.md) follows already at order two by using the rank bound in its written argument. The R410 Lean statement uses the full law.

## Another way of recognizing the full law

Write $V\preceq W$ when the ordinary one-traveller kernel of $W-V$ is positive. Among nonzero accounts with nonnegative total satisfying $L_2$, the minimal elements are precisely the individual irreducible ordinary traces. Indeed one may subtract down to a single block with identity density and obtain a dominated two-traveller account. Conversely any dominated positive functional vanishes on the original null ideal by Cauchy–Schwarz, and so factors through that same quotient. On a single full matrix algebra any nonzero such two-traveller functional is faithful because its null ideal is two-sided. Its density is both at least and at most identity.

Consequently the full law is equivalent to being a finite sum of those minimal accounts, allowing repetitions and the empty sum. This uses the original equivalence with ordinary finite matrix traces and decomposition into irreducibles. Positivity at order two alone allows, for instance, a scalar weight $3/2$. It cannot be made into a whole number of copies. [The next paper](Weights.md) gives the exact order that detects each remaining obstruction.
