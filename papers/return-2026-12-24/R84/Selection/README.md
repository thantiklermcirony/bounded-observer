# Which exchange strengths let an escaping system leave two records?

[R84 overview](../README.md) · [Motion and time](../Escape/README.md) · [What to measure](../Probe/README.md) · [Exact matrices](check.py) · [Output](results.txt) · [Lean](Selection.lean) · [Axioms](Lean-log.txt)

**Two distinct optimizations.** Pick any six nonnegative pair couplings on four spins. In the radial scattering model below the minimum total weight for perfect copying is $15/2$. The minimum to drive the [R83 bound](../../R83/Calibration/README.md) to zero is $30$. Both minima select a unique device up to interchanging the two blank sites. The extra condition constrains a phase to which copying alone is indifferent.

| Goal | 12 | 13 | 14 | 23 | 24 | 34 | Sum |
|---|---:|---:|---:|---:|---:|---:|---:|
| Both original pairs have the input sector | 0 | 3 | 0 | 3 | 0 | 3/2 | 15/2 |
| The three-rate bound also vanishes | 0 | 9 | 3 | 9 | 3 | 6 | 30 |

These are dimensionless coefficients in a specified Hamiltonian with a fixed radial mass and no extra scalar potential. They do not measure joules, circuit complexity or a universal cost of knowledge. A different certificate may require less. The first design can be verified by other means.

## Initial states and dynamics

Write $P_{ij}$ for a swap and $T_{ij}=(I+P_{ij})/2$ for its triplet projector. Use $\hbar=1$ and radial mass one. Set

```math
\mathcal H=\frac12(-\partial_r^2+M/r^2),\qquad
M=\sum_{i<j} w_{ij}T_{ij},\quad w_{ij}\ge0,\qquad M\ge 3I/4 .
```

All terms see **one common** radial separation $r>0$. They are not six independently chosen moving distances. The spectral floor removes a boundary-condition choice at zero. The incoming and outgoing comparison of [R81](../../R81/Flow/README.md) gives the spin operation

$$
U=\exp[-i\pi(I+\sqrt{M+I/4})].
$$

This is an asymptotic scattering operation. [Finite launches](../Escape/README.md) incur a calculable error. We assume a physical singlet on pair 34, arbitrary singlet or triplet input on 12, unchanged pairing labels and no intervention. Success requires both pairs to have the input label. The triplet state itself may change.

Use the [R83 one-down basis](../../R83/Copy/README.md) $A,B,Z$ for the three spin-one multiplicities $ST,TS,TT$. In total spin zero, use $SS$ and $R_0$, the two triplets coupled to zero with the phase in [the check](check.py). Spin two has only one multiplicity. Thus the required actions are $U B\propto Z$ and $U SS\propto SS$ with unit-modulus factors. Commutation with total spin extends the triplet test to every orientation. These spectral constraints are related to [perfect transfer between pair states](https://arxiv.org/abs/1906.01591). Here the target vector differs from a single edge and the spectral function is nonlinear.

## Reduction from all six couplings

Use half the displayed weights as the coefficients of $I+P_{ij}$. Call these $e$ on 12, $f$ on 34 and on the four cross edges, in row and column order,

```math
\begin{pmatrix}d+x+y+z&d-x+y-z\\d-x-y+z&d+x-y-z\end{pmatrix}.
```

This is an invertible coordinate change. In particular $|x|,|y|,|z|\le d$. If $d=0$ no interaction bridges the pairs. For $d>0$ the two relevant blocks are

```math
M_0=\begin{pmatrix}6d&-2\sqrt3 x\\-2\sqrt3 x&2d+2e+2f\end{pmatrix},
\quad
M_1=\begin{pmatrix}
6d+2f&2x&-2\sqrt2 y\\
2x&6d+2e&2\sqrt2 z\\
-2\sqrt2 y&2\sqrt2 z&4d+2e+2f
\end{pmatrix}.
```

Spin two has eigenvalue $8d+2e+2f$. All sixteen basis columns are checked symbolically. Because $U$ commutes with $M$, transfer from $B$ to $Z$ requires equality of their first two spectral moments. The diagonal equality gives $f=d$. Equality of the second moments now gives $4x^2=8y^2$. Denote half the total weight by $s=5d+e$. Spin two has eigenvalue $2s$.

## First minimum

If $x\ne0$, the initial double singlet overlaps both distinct eigenvectors of $M_0$. Returning it exactly requires their indices $\nu=\sqrt{\lambda+1/4}$ to differ by a nonzero even integer. With both indices at least one, $`\mathrm{tr}\, M_0=2s\ge(1^2-1/4)+(3^2-1/4)=19/2`$. This branch cannot minimize at or below $15/2$.

Otherwise $x=y=0$. Write $m=6d+2e$ and $g=2\sqrt2 |z|$. The active block on $B,Z$ has equal diagonal $m$ and off-diagonal magnitude $g$. The singlet product is automatically preserved. For transfer its ordered indices $p,q$ must differ by an odd positive integer, with $p^2=m+1/4-g$ and $q^2=m+1/4+g$. For any $0\le t\le q-p$,

$$
0\le ((q-p)^2-t^2)((q+p)^2-t^2)=4g^2-4t^2(m+1/4)+t^4 .
$$

Putting $t=1$ gives $8d^2\ge g^2\ge m\ge6d$. Thus $d\ge3/4$, $2s\ge15/2$. Equality forces $e=0$, $|z|=d=3/4$. Here $g=\sqrt m$ and the indices are $\sqrt m\pm1/2$, so the first row works. The gap between the spin-two and $R_0$ indices is $(\sqrt{31}-\sqrt{13})/2$, which is positive and below two.

## Second minimum

For the R83 loss $D$ to vanish, all the terms in [its nonnegative decomposition](../../R83/Calibration/README.md) must vanish. In particular $R_0$ must return with **the same phase as spin two**. Let $q=\sqrt{2s+1/4}$ in this paragraph. Every eigenvalue in the $R_0$ support is strictly below $2s$. Indeed the first diagonal of $2sI-M_0$ is $4d+2e>0$ and the determinant is $24d^2+12de-12x^2>0$. Let $p$ be the largest index on that support. The phase condition and the mean on $R_0$ give

$$
1\le p,\qquad p+2\le q,\qquad
4d+2e+1/4\le p^2,\qquad q^2=10d+2e+1/4 .
$$

It follows that $1\le p\le3d/2-1$. Squaring the upper bound gives $(9d-1)(d-3)\ge8e$. The interval for $p$ excludes $d\le1/9$. Hence $d\ge3$, and $2s\ge30$.

At equality $d=3,e=0,p=7/2,q=11/2$. The maximum on the support equals its mean in squared index. Then $R_0$ is an eigenvector, so $x=0$ and the second moment forces $y=0$. Return to the active block with $m=18$. An active index difference at least three would give $g^2\ge9m-18=144$ from the preceding product identity, while $g^2\le72$. The gap is one, forcing $g^2=18$ and $|z|=3/2$. This gives the second row. Its two active indices are $3\sqrt2\pm1/2$. The spectator $A$ is decoupled, the singlet returns and the required spin-zero and spin-two phases agree. All spectral floors hold. Thus the lower bound is attained.

## A control that changes the answer

A spin-independent addition $\beta I/r^2$ inside the radial operator changes the force and the phases. Allowing a negative scalar offset in $M$ invalidates the 30 bound. For instance take $f=d=4/3$, $x=y=e=0$, $z^2=41/96$ and $\beta=-55/12$. The shifted $R_0$ and spin-two eigenvalues are $3/4,35/4$. The active diagonal is $41/12$, equal to $g^2$. The active indices are $\sqrt{41/12}\pm1/2$, and the other two eigenvalues are $41/12$ and $73/12$. All pass the floor. This device reaches zero loss with total exchange weight $40/3$. It uses a different physical potential. Even replacing projectors by bare swaps is consequential here.

[Lean](Selection.lean) verifies the reduced moment, gap, lower-bound and equality algebra. The [combined result](../Escape/Escape.lean) connects the phase constraints to the earlier loss identity. The spectral-support argument and scattering construction are written mathematics. No fitted data or claim that nature minimizes a weight sum is involved.
