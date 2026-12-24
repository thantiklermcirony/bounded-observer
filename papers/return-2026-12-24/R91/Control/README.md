# When the direction of a clock becomes observable

Daniel John Murray · Bounded Observer programme · R91

[Overview](../README.md) · [Clock](../../R89/Clock/README.md) · [Energy law](../Composition/README.md) · [Lean](Control.lean) · [Code](check.py) · [Output](results.txt)

## A test of an assumption in the field model

The earlier Return-Field manuscript assumed continuously variable $U(d)$ comparisons at each point. Finite return matrices alone can give only a small subgroup. We can now give a conditional operational criterion for the entire **projective** part on one clock. The ability to tell two directions apart is decisive. The [four-setting test](../Delays/README.md) needs less control than this.

Work on the $d\ge2$ cyclic path of the R89 clock, or any real unreduced tridiagonal Hermitian path with constant diagonal. Supply the following.

* Every free delay and its inverse. The ideal clock is periodic up to phase, so positive delays suffice there.
* A reversible sign on the launch site $F=I-2|0\rangle\langle0|$. A coherent yes-or-no test, a sign on its yes flag and uncomputation would suffice. An irreversible detector alone gives no such gate.
* Any additional available reversibles operate on the same space and can be repeated and inverted. No larger unaccounted ancillary space or leakage is allowed.

Rephase site $j$ by $i^j$ and remove the common energy offset. In this gauge $-iH/\hbar=A=\sum_{j=0}^{d-2}a_j L_{j,j+1}$ with real nonzero weights, $L_{jk}=E_{jk}-E_{kj}$. Complex conjugation exchanges energy rays $+\lambda$ and $-\lambda$ relative to the midpoint. The physical question is whether some allowed circuit followed by the launch projector gives different probabilities on such a pair. Preparing the energy pair is a separate experimental requirement. The symmetry concerns signs of **relative energy** and should not be interpreted as the sign of time itself.

**Dichotomy.**

1. Delays and the launch sign generate the real orthogonal group in this gauge up to global phase. Every conjugate pair is indistinguishable by all these return probabilities.
2. With additional reversible gates, a split of even one such pair is equivalent to control over every projective unitary on this space. If no split is possible, all gates are real orthogonal up to scalar phases.

This is an exact statement with continuous delays. It supplies no uniform gate count, precision guarantee, or physical evidence of a split. The control setting has extensive precedent, including [Godsil and Severini](https://arxiv.org/abs/0910.5397) and [Wang, Pemberton-Ross and Schirmer](https://arxiv.org/abs/1012.3695). The argument below uses a fixed sign and a probability contrast to state the alternatives.

## 1 · Isolate all real rotations

$A-FAF=2a_0L_{01}$. Once the first link is available subtract it from $A$. Bracketing the link with the remaining path isolates $a_1 L_{02}$, since disjoint entries commute. Bracketing again gives $-a_1 L_{12}$. Continue down the path. The identity $[L_{ij},L_{jk}]=L_{ik}$ generates every other link. These span $\mathfrak{so}(d)$. The reflection supplies both components of $O(d)$. Real gates between a conjugate input pair and a real readout give conjugate amplitudes and hence identical probabilities.

Here Lie generation gives exact finite products, even if the full group has extra discrete gates. Take the real span of all conjugates of $A$ by actual circuits. It is invariant under those circuits. Differentiating conjugation by each available conjugated one-parameter flow proves bracket closure because the span is finite-dimensional. Choose a basis from the actual conjugates. The product of their flows has invertible differential at zero in the connected target group when the span is its Lie algebra. The inverse function theorem then gives an open neighborhood. A subgroup containing that neighborhood equals the connected target. The argument applies in the projective quotient as well.

## 2 · One measured contrast decides the branch

If $W$ maps every real unit vector to a real vector up to phase, its orthonormal columns are phased real vectors. Applying the same property to their pairwise sums forces the phases equal modulo sign. Thus $W$ is real up to global phase. Apply this reasoning to $W^\dagger$. If it fails, one real output direction $r$ has $v=W^\dagger r=a+ib$ with linearly independent real parts $a,b$. An available real rotation maps the launch readout to $r$.

A conjugate pair of distinct energy eigenvectors is orthogonal. It has the form $(u\pm i w)/\sqrt2$ with $u,w$ orthonormal real vectors. Real input rotations allow every such frame. The largest absolute launch probability split is

```math
C=2\sqrt{\|a\|^2\|b\|^2-(a^\top b)^2}=\sqrt{1-|v^\top v|^2}.
```

Indeed the difference is twice a two-by-two determinant of projections of $a,b$ onto the input frame, maximized on their span. A second measurable quantity uses only real input rays. The best probability $p$ of reaching $r$ through $W$ is the largest eigenvalue of $aa^\top+bb^\top$, whose trace is one. Consequently

$$
\boxed{(2p-1)^2+C^2=1.}
$$

A strict loss of best possible real return can therefore witness complex control **if** $W$ is independently established to be reversible on this space, the readout is calibrated and the optimization over real inputs is certified. Loss or uncontrolled noise alone would invalidate that inference.

## 3 · Why any split gives every projective unitary

If $W$ conjugates every real skew matrix to another real skew matrix, transposition gives $W^\top W L=L W^\top W$ for all real skew $L$. For $d\ge3$, commuting with every $L_{ij}^2$ forces a diagonal matrix, and commuting with $L_{ij}$ forces equal diagonal entries. For $d=2$ a symmetric matrix commuting with $L_{01}$ is scalar by direct multiplication. Thus $W^\top W$ is scalar and removing one phase makes $W$ both orthogonal and unitary, hence real.

Otherwise subtract the real skew part of some $W L W^\dagger$ from that generator. What remains is a nonzero imaginary symmetric traceless direction. Diagonalize by real rotations. Bracketing with a rotation between unequal diagonal entries gives a nonzero multiple of $i(E_{jk}+E_{kj})$. Permutations and rotations give all such pairs. Their brackets with real rotations give $2i(E_{jj}-E_{kk})$. This supplies $\mathfrak{su}(d)$. The open-neighborhood argument proves the claim. In 17 dimensions the number of continuous directions jumps from **136 to 288**.

For a constructive sufficient example use a fixed launch phase $F_\phi=\mathrm{diag}(e^{i\phi},1,\ldots,1)$ with $\sin\phi\ne0$. Even without a separate sign, subtracting $A$ from the first and second conjugates gives coefficients

$$
(\cos\phi-1,\sin\phi),\qquad
(2\cos^2\phi-2,2\sin\phi\cos\phi)
$$

on the two quadratures of the first link. Subtract $2\cos\phi$ times the first row from the second to isolate the real link. The remaining imaginary direction follows. The sign alone fails this calculation exactly. Near a real phase the algebra remains full while control can be expensive. A product of $m$ uses of a gate within operator distance $\epsilon$ of a phased real gate, separated by real controls, stays within $m\epsilon$ of a phased real gate by telescoping. Its contrast is at most $2m\epsilon$ by the pure-state trace distance bound. A tiny symmetry breaking need not give a fast experiment.

## 4 · The missing central phase

Traceless motions and a finite-order phase grant no arbitrary determinant. Adding a nonzero scalar offset to the Hamiltonian leaves all isolated-clock probabilities unchanged. If that offset is physical relative to a coherent idle arm, with reversible conditional delays, the Lie algebra on the complex branch gains the central direction. Indeed its commutators already span $\mathfrak{su}(d)$ because the projection is onto that perfect Lie algebra. Subtracting the traceless part of the original generator leaves a nonzero scalar. This gives $U(d)$ under those stronger controls. It would be circular to obtain the idle arm merely by changing the energy convention.

[Composition](../Composition/README.md) instead works directly with projective controls, proving a centered quadratic cost under extra composition and erasure hypotheses. Achieving all rotations on one clock neither creates a field of clocks nor establishes which energy law nature uses. Real controls already suffice to verify quantum storage with the delayed bases. Successful storage verification therefore cannot by itself force the complex branch.

The [Lean checks](Control.lean) cover two generator extraction identities, three matrix bracket relations and equal squared amplitudes for conjugates. The Lie group argument, spectral theorem and operational premises remain in this manuscript.
