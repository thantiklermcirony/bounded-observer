# A sharp dimension test when one clock closes exactly

**Daniel John Murray · Bounded Observer R440 · 30 December 2026 · Written theorem for review**

[Guide](README.md) · [The exact laboratory in R439](../Draft-R439/Room.md) · [Calculation](threshold.py) · [Transcript](threshold.txt)

Let $Z,U$ be unitaries on a complex space of dimension $N\ge1$. Fix an integer $d\ge2$, $\omega=e^{2\pi i/d}$ and $g=2\sin(\pi/d)$. Assume $Z^d=I$. The period of $U$ is **unrestricted**. Use the ordinary, unnormalized Frobenius norm, so the squared defect below is the return calculation $D(zu-\omega uz)$ of [Room](../Draft-R439/Room.md).

Write $k=N\bmod d$ and $a=\min(k,d-k)$. Then

```math
 \boxed{\displaystyle
 \min_{Z^d=I,\ Z,U\ \mathrm{unitary}}
 \|ZU-\omega UZ\|_F^2=g^2 a .}
```

In particular a defect strictly below $g$ in norm forces $d\mid N$. For a norm defined with normalized trace, divide the threshold by $\sqrt N$. This test constrains the dimension. Recovering specific laboratory gates requires additional information.

## 1. From a unitary to an integer discrepancy

In a basis diagonalizing $Z$ write its labels as $z_i\in\mathbb Z/d\mathbb Z$ with eigenvalues $\omega^{z_i}$. Then

```math
 \|ZU-\omega UZ\|_F^2=
 \sum_{i,j}|U_{ij}|^2\,|\omega^{z_i-z_j-1}-1|^2.
```

The matrix of squared moduli has every row and column sum one. It is a convex combination of permutation matrices supported on its positive entries. For completeness, any collection of columns meets at least as many rows, by its total weight. A maximum matching therefore covers every column. Otherwise alternating paths from a missed column would reach only matched rows, each paired back to a reached column, leaving fewer neighboring rows than reached columns. Subtract the smallest entry on the matching times its permutation matrix. Rescale the remainder to unit sums if nonzero. At least one positive entry disappears at each step.

Fix a permutation $\pi$ from this decomposition. For each column choose a least-absolute-value integer $e_j$ congruent to $z_{\pi(j)}-z_j-1$ modulo $d$. Their sum is congruent to $-N$, hence
$$
 \sum_j |e_j|\ge\left|\sum_j e_j\right|\ge a .
$$
For $0\le t\le d/2$ integral,

```math
 4\sin^2(\pi t/d)\ge t\,g^2 .
```

The cases zero and one are equalities. At two the ratio to $g^2$ is $4\cos^2(\pi/d)\ge2$, with equality only at $d=4$. For $t\ge3$ the bounds $\sin(\pi t/d)\ge2t/d$ and $\sin(\pi/d)\le\pi/d$ give a ratio at least $4t^2/\pi^2>t$. Thus every assignment costs at least $g^2a$, and so does the original unitary.

## 2. Attainment

Use $\lfloor N/d\rfloor$ exact blocks of dimension $d$ with all labels present and $U$ the cyclic forward shift. On the remaining $k$ dimensions take the following choices.

* For $k\le d/2$, put $Z=U=I$ there. Each of the $k$ fixed positions costs $g^2$.
* For $k>d/2$, follow a cycle of $k$ positions around the $d$ labels, with $2k-d$ increments of one and $d-k$ increments of two. The sum is $d$. Let $U$ shift along that cycle. Each increment of two costs $g^2$, and the others cost zero.

The return threshold is therefore attained, including for incomplete cycles. The second construction has no requirement that $U^d=I$.

## 3. What changes with a second period?

For $k\le d/2$ the first construction already satisfies $U^d=I$. For $k>d/2$ imposing that equation makes the minimum **strictly larger**. To prove this, suppose equality held. Here $d\ge3$. Every permutation in the decomposition must attain the bound. Its signed sum has to be $d-k$, the unique representative of $-N$ of smallest modulus, with no negative terms. Every discrepancy is zero or one. The only possible additional equality case $t=2,d=4$ is excluded because then $d-k=1$.

Thus $U=A+B$ where $A$ raises the label by one and $B$ by two. In $U^\dagger U=I$ the terms $A^\dagger B$ and $B^\dagger A$ shift by $+1$ and $-1$, distinct from each other and zero modulo $d$. Both vanish. The ranges of $A,B$ are orthogonal and together span the room. The label-preserving part of $U^d=I$ is
$$
 A^d+B^d=I ,
$$
since every mixed product contains between one and $d-1$ two-steps. Hence $A^d$ and $B^d$ are the orthogonal projections onto the respective ranges. Each range is invariant under $Z$, and its own shift acts invertibly there. Equal multiplicity around the shift orbits forces the first range dimension to be a multiple of $d$ and the second a multiple of $d/\gcd(2,d)$. Their sum cannot have remainder strictly above $d/2$. Compactness now gives strict inequality.

For $d=3,N=2$ the squared minima are $3$ with one period and $15/4$ with both. For nonscalar $Z$, write $u=|U_{12}|^2=|U_{21}|^2$ in its eigenbasis. Exactly one off-diagonal transition is a perfect step, so the cost is $3(2-u)$. A unitary with cube identity has $u\le3/4$, since the two eigenvalues differ by at most $\sqrt3$ and each off-diagonal entry of a rank-one projection has magnitude at most $1/2$. Equal mixing of two distinct eigenvalues attains the bound. Scalar $Z$ costs six.

## 4. Comparison and checks

With neither period imposed the sharp minimum is known. In this notation the squared Frobenius specialization of [Chubb and Flammia, *Approximate symmetries of Hamiltonians*, Theorem 6](https://christopherchubb.com/Approximate_Symmetries/Paper.pdf#page=4) is

```math
 4N\sin^2\!\left(\frac{\pi a}{dN}\right).
```

A cyclic shift on $N$ positions and a diagonal phase stepping by $2\pi j/N$ for $j$ nearest to $N/d$ attain it. Along a fixed nonzero remainder class this unrestricted cost tends to zero with growing $N$, while the one-period squared cost above stays constant. The calibration assumption changes the conclusion.

[The script](threshold.py) exhausts small phase multisets and permutations. It also checks a separate recurrence over remainders. A list of discrepancies whose sum is $-N$ modulo $d$ can always be placed on one $N$-cycle by successively adding $1+e_j$ to a label. The congruence closes the cycle, allowing repeated labels. This gives an independent finite minimization over all residue lists. Numerical checks illustrate the written proof. No priority claim is made.
