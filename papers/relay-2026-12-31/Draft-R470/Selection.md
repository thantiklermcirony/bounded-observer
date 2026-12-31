# When does a return rule force three perpendicular directions?

**Daniel John Murray · The Bounded Observer · R470 · 31 December 2026 · Mathematical study for review**

[Read the short account](../Where-we-stand-R470.md) · [Near equality](Stability.md) · [From return to motion](Cones.md) · [Scope and sources](Context.md)

## A question that starts earlier than the lattice model

In [R468](../Draft-R468/Selection.md) equal weights on the three moving branches and the Pauli axes were chosen to reproduce a known model. Here we release that choice. We allow arbitrary multiplicities, unequal allocation to the two directions on a branch and arbitrary internal overlaps. We ask which devices make the worst chance of a usable return as large as possible while retaining a nontrivial winding.

**Assumptions.** Launch a two-dimensional complex input by a fixed isometry $V$ into a finite set of rails. Each rail is either parked with sign $-1$ or carries one of six characters $e^{\pm i k_j}$ for three independently variable periodic labels. Use one diagonal layer and read out through $V^\dagger$. The returned amplitude is
$$
 A(k)=-M+\sum_{j=1}^3(P_j e^{ik_j}+Q_j e^{-ik_j}),\quad
 M,P_j,Q_j\succeq0,\qquad M+\sum_j(P_j+Q_j)=I .
$$
Indeed each coefficient before its sign or character is the compression of the corresponding rail projector. Conversely stack their positive square roots, omitting zero rows in an eigenbasis, to implement any such allocation. Assume return probability is independent of the incoming spin at every fixed setting, $A^\dagger A=p(k)I$, and $p(k)>0$. The normalized return $A/\sqrt p$ is unitary. Take its three-winding $\nu$ as defined in [Balance](Balance.md). Require $\nu\ne0$. Denote $\delta=\min_k\sqrt{p(k)}$.

We have assumed three independent labels, the idle sign, reciprocal launch and readout, linear quantum composition, and a performance objective. We have not assumed a physical spatial metric, orthogonal moving directions, equal weights or a prescribed target function.

## The answer

The premises force

```math
 A=(-m+\sum_j w_j\cos k_j)I+i\sum_j w_j\sin k_j\, b_j\cdot\sigma,\qquad
 m+\sum_jw_j=1,\quad w_j>0,\quad m\ge0,\quad |b_j|\le1 .
```

Here $\sigma=(X,Y,Z)$ are simply the Pauli basis for traceless Hermitian matrices. The three real vectors $b_j$ are independent. Orient the winding relative to the internal frame by $`d=\nu\,\mathrm{sgn}\,\det[b_1,b_2,b_3]`$. Exchanging two label names changes both signs. Write weights in ascending order, permuting their labels consistently.

| Relative winding $d$ | Greatest worst probability | All maximizing ratios $(m,w_1,w_2,w_3)$ | Internal directions at equality | $p(0)$ |
|---|---:|---|---|---:|
| $+1$ | $1/25$ | $(2,1,1,1)/5$ | Orthogonal, all unit | $1/25$ |
| $-1$ | $1/25$ | $(1,1,1,2)/5$ | Orthogonal, lengths $1,1,\lambda$, $1/\sqrt2\le\lambda\le1$ | $9/25$ |
| $-2$ | $1/9$ | $(0,1,1,1)/3$ | Orthogonal, all unit | $1$ |

No other nonzero cases occur. If every moving sign has only one rail, all lengths must be one. At unit absolute winding, **maximizing the worst return and requiring zero phase to attain that minimum** uniquely selects the first row up to spin frame and label conventions. Alternatively, among those same maximizers, just checking whether the zero-phase probability is below $1/5$ separates the two rows. The choice has physical content. Maximizing over all nonzero windings with no unit constraint would select the last row.

The first row gives the unnormalized [R468 transfer matrix](../Draft-R468/Pair.md) divided by five in an aligned frame. In this one-layer family an optimum with $|d|=1$ needs at least eight rail dimensions. Indeed $M$ has rank two, and all six moving coefficients are nonzero. Eight suffice in the first row. [Four dimensions](Four.md) suffice for a different architecture with three mixing stages. The change of architecture matters.

## Proof, part 1 · Spin-independent success constrains the rails

The Fourier coefficient of $A^\dagger A$ at $2e_j$ is $Q_jP_j$, so it is scalar. Write positive two-by-two matrices as $l(I+B)$ with $l\ge0$, $B=b\cdot\sigma$ traceless and $|b|\le1$. If both coefficients are present on an axis, the traceless Hermitian part of their product forces opposite vectors. If just one is present, define the unused vector by the same convention. Thus
$$
 P_j=l_j(I+B_j),\qquad Q_j=r_j(I-B_j).
$$
A missing axis would make winding zero. If all the $b_j$ are collinear, the matrices including $M$ are simultaneously diagonal, again giving zero.

For any two nonparallel vectors the coefficients at $e_j-e_i$ and $e_i+e_j$ are scalar too. Their traceless parts are proportional respectively to
$$
 (l_i l_j-r_i r_j)\big(B_i+B_j+[B_i,B_j]/2\big),
 \qquad
 (r_i l_j-r_j l_i)\big(B_j-B_i-[B_i,B_j]/2\big).
$$
Here the additive commutator is $[B_i,B_j]=B_i B_j-B_j B_i$. The first two Hermitian sums or differences are nonzero, so both scalar prefactors vanish. Adding and subtracting the equalities gives $(l_i-r_i)(l_j+r_j)=0$ and the exchanged equation. The same reasoning applies to a zero vector paired with a nonzero one. Since at least two nonparallel directions exist, every axis has such a comparison. Thus $l_j=r_j=w_j/2$ and completeness gives $M=mI$. This proves the stated form. If the directions fail to span three dimensions, the normalized quaternion image lies in a proper subsphere, so degree is zero. This argument uses the Hilbert space operations already in the device. It does not derive the Hilbert inner product itself.

## Proof, part 2 · Eight corner readings

Write $a\le b\le c$ for the three weights in this part only, $S=a+b+c$. The imaginary part vanishes exactly at the corners because the directions are independent. At a corner with signs $\epsilon_j=\cos k_j$ the scalar is $s_\epsilon=-m+\sum w_j\epsilon_j$, so $|s_\epsilon|\ge\delta$. Counting regular preimages of the north pole gives
$$
 d=\sum_{s_\epsilon>0}\epsilon_1\epsilon_2\epsilon_3 .
$$
If no corner is positive then $d=0$. If a corner with two negative signs is positive then $c>a+b+m$. The sign depends only on the largest weight's label, giving zero alternating sum. Thus in every nonzero case the all-positive corner and exactly $K$ one-flip corners are positive. Hence $d=1-K$ with $K=0,2,3$. Moreover the sign must change along at least one edge parallel to each axis, since otherwise the alternating sum vanishes in pairs. That edge has scalar jump $2w_j$, so $w_j\ge\delta$.

* $K=0$. Flipping $a$ gives $S-2a-m\le-\delta$. Consequently $1=S+m\ge2b+2c+\delta\ge5\delta$. Equality forces $a=b=c=\delta$ and $m=2\delta$.
* $K=2$. Flipping $c$ gives $a+b-c-m\le-\delta$, so $1\ge2a+2b+\delta\ge5\delta$. Equality forces $a=b=\delta$ and $m=3\delta-c$. Positivity after flipping $b$ then forces $c\ge2\delta$. Negativity after flipping both $a,b$ gives $c\le2\delta$. Thus $c=2\delta$ and $m=\delta$.
* $K=3$. From $1\ge S\ge3\delta$, equality requires all weights $\delta$ and $m=0$.

## Proof, part 3 · The geometry comes from the minimum

At any tight corner write $s_\epsilon=\pm\delta$. The quadratic term of $p$ there is
$$
 \left|\sum_j\epsilon_j w_j b_j q_j\right|^2
 -s_\epsilon\sum_j\epsilon_j w_j q_j^2 .
$$
It is positive semidefinite. A zero diagonal entry forces its entire row to vanish by the two-variable discriminant. This is the step that turns the return requirement into orthogonality.

For $K=0$ take the all-positive corner. Every diagonal is $\delta^2(|b_j|^2-1)\le0$. Hence all are zero, every vector is unit and all inner products off the diagonal vanish. Conversely with this frame,

```math
 25p=1+2\sum_{i<j}(1-\cos k_i)(1-\cos k_j)\ge1 .
```

For $K=3$ take each one-flip corner. Its two positive coordinates force the corresponding unit lengths and zero rows. These cover every coordinate. With orthogonal unit directions the full probability is affine in each cosine separately, hence minimized at a corner. The least squared corner scalar is $1/9$.

For $K=2$ the tight corners $(-,+,+)$ and $(+,-,+)$ force the first two directions unit and orthogonal to each other and to the third. The remaining diagonal inequality is $4|b_3|^2-2\ge0$ in units $\delta^2$. For sufficiency minimize first over the first two cosines, which enter separately affinely. With $u=\cos k_3$ the remaining squared norm divided by $\delta^2$ is one of
$$
 (\pm1+2u)^2+4\lambda^2(1-u^2),\qquad
 (-3+2u)^2+4\lambda^2(1-u^2).
$$
The latter is at least one. The smaller of the first two exceeds or equals one since its excess is $4(1-|u|)[\lambda^2-(1-\lambda^2)|u|]$. This completes the classification.

## What would disprove an application

The [stability inequalities](Stability.md) give a check even with imperfect measurements. A violation means some premise of the proposed realization is wrong. A device with the wrong branch, greater depth, spin-dependent success or unsupported winding is a concrete alternative. A general requirement that nature optimize this return has not been established.

[Exhaustive finite checks](selection.txt) · [Exact scalar algebra](Selection.lean) · [Isotropic cone construction](Cones.md)
