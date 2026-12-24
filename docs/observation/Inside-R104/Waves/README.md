[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R104/Waves/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# What does a shared signal front buy?

[R104](../README.md) · [Gravity and the current identity](../Gravity/README.md) · [Weaker speed test](../Closure/README.md) · [Algebra checks](../../../../papers/observation-2026-12-24/Inside-R104/Waves/check.py) · [Results](../../../../papers/observation-2026-12-24/Inside-R104/Waves/results.txt)

The bracket leaves room for many forms of matter. Require that **every scalar wave on every admitted background** shares one metric cone, including both signs of propagation, and require a complete set of characteristic modes. In the regular setting below this fixes the entire dependence on first derivatives up to one orientation-sensitive term. Arbitrary potential energies and a field-dependent metric on the space of scalars remain.

This is a conditional classical claim. A maximum speed for messages allows slower media. An ellipsoidal set of attainable velocities in R103 therefore does not give the hypothesis used here. Nor is every collective mode in nature known to travel at the speed of light. We test a possible law for fundamental scalar fields.

## 1. From the wave symbol to a Hessian

Use the positive branch $b>0$ of the normalized [gravity theorem](../Gravity/README.md), with $r$ real scalar fields in a local chart and positive definite $K=M_{pp}$. Work at a fixed point in an orthonormal frame, normalized lapse one and zero shift. For each unit spatial covector $n$ define $L=M_{p u_n}$, $G=M_{u_n u_n}$ by varying the gradient in direction $n$. All three are $r$ by $r$ matrices. Hold geometry fixed for this principal test. High-frequency variations with spatial derivative only along $n$ obey, at leading order,

```math
\partial_t\binom{\delta p}{\partial_n\delta\phi}
=\mathcal B_n\partial_n\binom{\delta p}{\partial_n\delta\phi},
\qquad
\mathcal B_n=\begin{pmatrix} L^\top&G\\ K&L\end{pmatrix}.
```

The first row follows from $\dot p=\partial_i M_{u_i}+\cdots$, the second by differentiating $\dot\phi=M_p$. The directional test concerns the physical longitudinal scalar variables. It is not a proof of well-posedness of a fully gauge-fixed gravity system.

With a diagonalizable matrix and all characteristic eigenvalues in $`\{-\sqrt b,\sqrt b\}`$, $\mathcal B_n^2=bI$. Conversely this identity implies diagonalizability with this spectrum and both signs because $K$ is invertible. The bottom row gives

$$
K L^\top+L K=0,\qquad K G+L^2=bI.
$$

Legendre transform locally, $v=M_p,\ \mathcal L=p\cdot v-M$. Direct implicit differentiation gives

$$
\mathcal L_{vv}=K^{-1},\qquad
\mathcal L_{v u_n}=-K^{-1}L\ \text{antisymmetric},\qquad
\mathcal L_{u_n u_n}=-G+L^\top K^{-1}L=-b\mathcal L_{vv}.
$$

Conversely these Hessian identities imply both rows of the squared matrix identity. The antisymmetry is in **field indices**. For a generic background it is not justified to discard the mixed block.

## 2. Integrating the identities

Write $S_{AB}=\mathcal L_{v_A v_B}$. For every spatial column $u_i$, the tensor $\partial_{u_i^C}S_{AB}$ is symmetric in $A,B$ and antisymmetric in $A,C$ by the mixed block condition and commuting third derivatives. It vanishes by the same permutation argument as in [Gravity](../Gravity/README.md). Next differentiate $\mathcal L_{u_i^A u_i^B}=-b S_{AB}$ in $v_C$. On the left, symmetry in $A,B$ and antisymmetry in $A,C$ again force zero. Thus $S$ is a function of the fields alone. These conclusions are local on each open chart of independent first derivatives.

Subtract
$$
\mathcal L_2=\tfrac12 S_{AB}(\phi)
\left(v^A v^B-b\sum_i u_i^A u_i^B\right).
$$

With other columns held fixed the remainder is affine separately in each of the four columns $(v,u_1,u_2,u_3)$. Iterating the affine expansion on a small product neighbourhood yields a polynomial using each column at most once. Polarizing the spatial identity in $n$ makes mixed derivatives of distinct spatial columns antisymmetric in the field indices too. Therefore the coefficient of every column subset is alternating in its field arguments. These statements glue on connected overlaps by equality of polynomials.

## 3. Which polynomials survive?

Spatial rotations preserve no fixed vector or two-form in three dimensions. They allow the constant, a linear form in $v$, an alternating spatial volume in $(u_1,u_2,u_3)$, and the four-column determinant with alternating field coefficients. In Lagrangian variables the remaining constraint identity is

```math
v\cdot\mathcal L_{u_i}+b\,u_i\cdot\mathcal L_v=0 .
```

The quadratic term already satisfies it. The linear and spatial cubic terms cannot cancel one another because they have different degrees. Each must vanish by varying the columns. The four-column term survives since every replacement duplicates a column. This proves the local classification

$$
\boxed{\mathcal L=\mathcal L_2 - V(\phi)
+\mathcal A_{ABCD}(\phi)v^A u_1^B u_2^C u_3^D .}
$$

Here $S$ is positive definite and $\mathcal A$ is totally alternating. Every such model passes both identities. Use oriented orthonormal components, or include the inverse volume density with coordinate spatial derivatives. If reflections are a symmetry with every field a true scalar, the last term vanishes. It also vanishes with fewer than four fields.

This exceptional term is physically informative. In the spacetime action it integrates a pulled-back four-form. Varying the fields and integrating by parts leaves contraction with its exterior derivative plus a boundary term. With four fields this derivative is zero. With five take $\mathcal A=\lambda\phi^5 d\phi^1\wedge\cdots\wedge d\phi^4$. Varying the fifth field produces $\lambda$ times the four-column determinant of the first four. It can be nonzero, yet the term makes **no change to the wave cones**. The checks exhibit this with a nonzero mixed block and the full squared symbol. This is an interaction a measurement of every principal speed could still miss.

In a homogeneous patch $\mathcal A$ drops out. Then $p=S v$ and $`\dot H=-b\,v^\top S v/4`$ in the [flat test](../Turn/README.md). A particle mass matrix around a stationary constant field configuration depends on the Hessian of the arbitrary $V$ as well as $S$. Even a complete measurement of principal cones does not fix either the vacuum energy or particle masses. Spinors, gauge constraints, radiative corrections, and the derivation of a continuum action from quantum records are outside this classification.

## Context

Related approaches to propagation include [Langlois, Renaux-Petel, Steer and Tanaka](https://arxiv.org/abs/0806.0336) on multifield perturbations and [Dubovsky, Grégoire, Nicolis and Rattazzi](https://arxiv.org/abs/hep-th/0512260) on stability and causal cones. The elementary alternating-minor argument here concerns the principal part. A coefficient depending on fields can contribute to the lower-order equations. No uniqueness of general matter, physical universality or priority is inferred.
