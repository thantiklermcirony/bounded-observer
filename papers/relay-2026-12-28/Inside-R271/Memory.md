# The exact value of a finite memory

**R271 · Conditional theorem for a fully counted apparatus**

[Guide](README.md) · [Original experiment](Access.md) · [Mixed memory](Entropy.md) · [Exact optimization](slots.py) · [Log](slots.txt)

Use the unit-total comparison in [Access](Access.md). An apparatus of dimension $m$ starts pure. The agent can implement any isometry from the $d$-dimensional system into system times apparatus, with no extra discarded register. Afterward the map acts only on the system. The available record is the apparatus. The original and final reduced apparatus states have unit trace. Distinguish them optimally. We count **all memory levels**, even when the final readout has just two answers.

## 1 · Optimal score

Let $h_1\ge\cdots\ge h_d$ denote the eigenvalues of $H=G-I$, summing to zero. Put $F(j)=\sum_{i=1}^j h_i$, with $F(0)=0$ and linear interpolation. This concave function is nonnegative on $[0,d]$ with maximum $dD$. With one level the score is zero. With $m\ge2$ the exact optimum is

```math
d\,T_m=\max_{1\le k<m}\ \max_{0\le x\le d}
\min\left\{kF(x/k),\ (m-k)F\left(d-\frac{d-x}{m-k}\right)\right\}.
```

**Upper bound.** The initial joint state after the control is $P/d$ for a rank-$`d`$ projection $P$. A projector onto the positive eigenvalues of the difference of the two apparatus states gives an optimal binary event. Indeed, diagonalize that difference and use the diagonal bound from [Access §2](Access.md). A trivial event has zero score. Write $k$ for the rank of a nontrivial event and $l=m-k$ for the complementary rank.

In the system eigenbasis and the apparatus event basis, the diagonal entries of $P$ are between zero and one. Let $x$ be their sum inside the event. To maximize the positive change, fill the largest coefficients first, with $k$ available copies of each. This gives $kF(x/k)$. To maximize the opposite change outside the event, fill the lowest coefficients among $l$ copies, with mass $d-x$. This gives $lF(d-(d-x)/l)$. The two changes must cancel by the normalization condition.

**Attainability.** Within either group the uniform allocation of the same mass gives change zero. Interpolate from the maximizing or minimizing allocation toward this one until the two magnitudes equal the smaller bound. The resulting combined diagonal has entries in $[0,1]$ with sum $d$. It is the diagonal of a rank-$`d`$ projection. Here is an elementary version of the projection case of Schur–Horn. Combine two fractional entries $u,v$ into $(u+v,0)$ or $(1,u+v-1)$ according to their sum and proceed recursively. Integral diagonals are immediate. To undo a combination, the coordinate whose diagonal is zero or one is a projection eigenvector, so the off-diagonal entry of the two-coordinate block is zero. A rotation in the two coordinates recovers the desired diagonal. Other diagonal entries stay fixed. An orthonormal basis of the resulting range defines the required isometry. This proves equality.

The optimization reduces to breakpoints and crossings of two piecewise linear functions. [The code](slots.py) also checks exact vertices of a separate linear program on small spectra and realizes their diagonals as explicit isometries. With two linear equality constraints at most two entries at a vertex can be fractional. If there are two, their sum is one and one isometry column suffices for them.

## 2 · When do extra levels help?

The bound $T_m\le \lfloor m/2\rfloor D$ follows immediately. Two and three levels therefore give exactly $D$, attained by marking the positive eigenspaces. A fourth level strictly improves on that score **if and only if there are at least three distinct eigenvalues**.

To see this choose $k=l=2$ and a maximizer $x$ of $F$. In the nonconstant case it is interior. By concavity,

$$
2F(x/2)\ge F(x),\qquad 2F((d+x)/2)\ge F(x).
$$

Equality on either side requires linearity from $x$ to the corresponding endpoint. If both are equalities there are only two slopes and thus only two eigenvalues. If just one is tight, move $x$ slightly to increase that expression, keeping the strict inequality on the other side. This works because the tight segment has nonzero slope. If the spectrum has just two values, write them as $B,-A$ for $H$. Their multiplicities and the zero sum give $D=AB/(A+B)$, already the unconstrained unit-total maximum. The flat case is immediate.

## 3 · Minimum memory at the unrestricted optimum

For nonconstant $G$ let $r$ be the multiplicity of its maximum and $s$ that of its minimum. Write $`x_*=d A/(A+B)`$. Then

```math
m_{\min}=\lceil x_*/r\rceil+\lceil(d-x_*)/s\rceil\le d+1.
```

Indeed both inequalities in the [reset bound](Access.md) must be equalities. The two groups then occupy only the corresponding extreme eigenspaces and have masses $`x_*,d-x_*`$. Counting available cells is necessary. The diagonal construction above proves sufficiency. For flat $G$, one level suffices.

For the example with $H$ having eigenvalues $h,-h$ and $d-2$ zeros, $`0<h\le1`$, this reduces to

$$
T_m=h\min(\lfloor m/2\rfloor/d,1/2).
$$

The upper bounds are the level bound and the unrestricted ceiling. Take groups of sizes $\lfloor m/2\rfloor,\lceil m/2\rceil$ and $x=d/2$ in §1 to attain them. Thus for even $d$ the two-level score $h/d$ can become $h/2$ at $m=d$. This calculation charges pure memory dimension. A record with only two reported answers could still have needed many internal levels.
