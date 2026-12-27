# Can one common evolution explain nearly matching records?

[Guide](README.md) · [Proof and calculation](alignment.py) · [Output](alignment.txt) · [Lean scope](Checks.md)

## The question

Suppose two descriptions agree on all output lengths. The earlier exact argument identifies their ranges by an isometry and extends it to a unitary on the body. How much of this conclusion survives imperfect readings?

Let $A,B:E\to F$ be bounded linear maps on complex Hilbert spaces with common finite output dimension $m$. Write $`\delta=\|A^\dagger A-B^\dagger B\|_\infty`$, the largest absolute squared-length discrepancy over unit inputs. Then **a single unitary** $U$ on $F$ achieves

```math
\|UA-B\|_\infty^2\le2\delta .
```

If the joint active input dimension is at most $m$, the coefficient 2 can be replaced by 1. Both are sharp. The choice of a common alignment is a form of the [orthogonal Procrustes problem](https://arxiv.org/abs/2510.05182). No novelty claim is made.

## Proof including singular maps

Restrict to the span of the two adjoint ranges, since both maps vanish on its orthogonal complement. By polar decomposition and unitary extension choose $U$ with $(UA)B^\dagger$ positive. Put $C=UA+B$, $D=UA-B$. Expanding gives

$$
CD^\dagger=DC^\dagger,\qquad CC^\dagger\ge DD^\dagger,\qquad
C^\dagger D+D^\dagger C=2(A^\dagger A-B^\dagger B).
$$

Take a top singular pair $Dx=s y,D^\dagger y=s x$ with $s>0$. The zero case is immediate. Then

```math
4\delta^2\ge\|(C^\dagger D+D^\dagger C)x\|^2
=s^2\|C^\dagger y\|^2+\|D^\dagger Cx\|^2+2s^2\|Cx\|^2\ge s^4.
```

For the cross term use $DC^\dagger y=CD^\dagger y=sCx$. For sharpness take two maps with orthonormal rows matching except for orthogonal last rows, each orthogonal to all the shared rows. The gap is one. For every $U$ the last diagonal entry of $DD^\dagger$ is two. Identity achieves the bound.

**Enough output room.** If the active input dimension fits, extend the polar factors of $A,B$ on that input to isometries $V,W$ into $F$. Align them by $UV=W$. Put $P=|A|$, $Q=|B|$. For a unit eigenvector $x$ of $P-Q$ with eigenvalue $b$ of largest modulus,

$$
\left|\langle x,(P^2-Q^2)x\rangle\right|
=|b|\langle x,(P+Q)x\rangle\ge b^2.
$$

Use $P^2-Q^2=P(P-Q)+(P-Q)Q$. This proves the improved bound. A zero map against a norm-one map attains it.

**Resolved singular directions.** Suppose all nonzero singular values are at least $\sigma>0$ and $\delta<\sigma^2$. The ranks agree, since otherwise a unit vector in the larger adjoint range and the other kernel violates the discrepancy bound. In the original polar alignment choose $U$ also to carry the range of $A$ to the range of $B$, extending first between those ranges. Then $CC^\dagger+DD^\dagger\ge4\sigma^2 I$ on the common range. Hence $s^2(4\sigma^2-s^2)\le4\delta^2$. The lower branch forced by $s^2\le2\delta$ yields

$$
s^2\le2(\sigma^2-\sqrt{\sigma^4-\delta^2}).
$$

For the same orthonormal row example with last-row angle $\theta$ and both maps multiplied by $\sigma$, the gap is $\sigma^2\sin\theta$. The final diagonal of $DD^\dagger$ is at least $2\sigma^2(1-\cos\theta)$ for every unitary, attained by identity.

**Relative control.** If the squared-length difference at every input $x$ has absolute value at most $`\epsilon\|Ax\|^2`$ with $0\le\epsilon\le1$, the map $Ax\mapsto Bx$ is well defined. Its singular values on the range lie between $\sqrt{1-\epsilon}$ and $\sqrt{1+\epsilon}$. Extend its polar isometry to a unitary. This gives $`\|UAx-Bx\|\le(1-\sqrt{1-\epsilon})\|Ax\|`$, sharp by rescaling.

For a bare complex vector input with squared discrepancy bounded by a positive semidefinite quadratic form $w(x)$, the additive result gives $`\|UAx-Bx\|^2\le2w(x)`$. On any finite span regularize $w$ by an arbitrarily small positive definite form as input norm. Compactness of $U(m)$ gives the result there by a limit. The closed sets of solutions to each single-input constraint have the finite intersection property, giving a common solution.

## Where the conclusion stops

The hypothesis concerns every permitted superposition. Two orthogonal maximally entangled bras on $d$ by $d$ inputs have squared-length discrepancy at most $1/d$ on every product unit vector. Their all-input discrepancy is one and their operator distance after any output phase is $\sqrt2$. Thus [small partner errors](Emission.md) alone cannot certify one common unitary. Even an accurate common unitary for a single comparison need not be local or repeatable across times.
