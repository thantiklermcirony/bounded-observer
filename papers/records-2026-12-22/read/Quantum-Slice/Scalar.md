[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Slice/Scalar.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When does a clock material remember the grid?

**Bounded Observer · Conditional calculation for review · 21 December 2026**  
[Guide](README.md) · [Formal algebra](../../collection/Quantum-Slice/Current.lean) · [Independent derivatives](../../collection/Quantum-Slice/stencil.py) · [Grid counterexamples](Stencil.md) · [Waves and expansion](../Joint-Geometry/Expansion.md)

Several scalar materials give the same classical constraint algebra. Consider a stricter test. Evaluate the quantum commutator at fixed order in $\hbar$ on smooth data. Can one keep the answer finite as the spacing of a particular grid goes to zero, even with a local adjustment to the material energy?

**Result.** For the centred grid below, under strict positive response, this test selects the quadratic scalar. The proof permits the adjustment to depend on direction. Three measurements of a particular derivative on a single characteristic suffice to exclude a regular nonlinear branch there. A different grid can evade the test. The [companion calculation](Stencil.md) constructs one and identifies its cost. This separates an implication of the chosen implementation from a claim about the physical universe.

## 1. Which premise does work?

Take one shift-symmetric material with energy per volume $h(q,W)$ on an open load range, with $q$ momentum per volume, $k$ the three components of its spatial gradient, $W=|k|^2/2$, and
$$a=h_q,\qquad b=h_W>0,\qquad ab=q,\qquad h_{qq}>0.$$
Assume smoothness. The third equality is [the previous classical result](../Record-Law/Selection.md). We test the matter bracket in a locally constant identity metric with independent nearby loads, independent smooth smears and arbitrary orientations. In the additive unreduced metric model the gravitational kinetic term couples to the material metric dependence at the same site only. Its contribution cancels under exchange of the smears. We require the test separately for this material, with no compensating terms from other fields.

On a cubic grid of spacing $\epsilon$, use the cell momentum $p_x=\epsilon^3 q_x$ conjugate to $\phi_x$ and
$$
k_{x,i}=\epsilon^{-1}\sum_{j>0}c_j(\phi_{x+j e_i}-\phi_{x-j e_i}),\qquad
2\sum_{j>0}j c_j=1,\qquad m_3=\sum_{j>0}j c_j^3\ne0 .
$$
The weights are fixed and finitely supported. Nearest neighbours give $m_3=1/8$. Set $H_N=\sum_x\epsilon^3 N_x h_x$. Use Weyl quantization in these specified coordinates. Write $\Lambda$ for the Poisson bidifferential with coordinate on the left and momentum on the right positive. In the normalized commutator $[\widehat H_N,\widehat H_M]/(i\hbar)$ the order-$`\hbar^2`$ symbol is $-\Lambda^3(H_N,H_M)/24$ before corrections. This is a **formal coefficient**. Finiteness at fixed nonzero $\hbar$ after summation could be a different demand.

Allow an order-$`\hbar^2`$ shift of the energy with leading size $\epsilon^{-8}m_3 u(q,k)/12$ for any smooth $u$, including anisotropy. Smaller smooth terms, uniformly subleading with their derivatives, do not affect the leading test. Exclude other changes of variables, higher spatial derivatives, additional degrees of freedom and larger counterterms with a vanishing principal contribution. Require boundedness of this coefficient of the smeared symbol for fixed smooth data as the mesh shrinks. No inference from bounded memory alone supplies these hypotheses.

## 2. The first surviving quantum term

Across a positive link $y=x+j e_i$, the two nonzero contractions are

```math
\{k_{x,i},q_y\}=\{q_x,k_{y,i}\}=c_j/\epsilon^4 .
```

Write $k_i$ as $k_i$ on both ends in the smooth diagonal limit. After removing the link factor, the cubic contraction on equal loads is
$$
2(h_{qqq}h_{k_i k_i k_i}+3h_{qq k_i}h_{q k_i k_i})
=2(3k_i U+k_i^3 V),
$$
$$
U=a_{qq}b_W+b_{qq}b_q,\qquad V=a_{qq}b_{WW}+3b_{qq}b_{qW}.
$$
The link's smear factor is $N_xM_y-M_xN_y$. The two cell volumes, three contractions, sum over space and first difference of smears contribute powers $6,-12,-3,1$ of $\epsilon$. Consequently the leading quantum coefficient before the added term is

```math
-\frac{m_3}{12\epsilon^8}\int \sum_i(N\partial_i M-M\partial_i N)(3k_i U+k_i^3 V)\,d^3x .
```

The ordinary bracket gives the flux $a h_{k_i}=qk_i$. Its variation supplies the correction $a u_{k_i}+b k_i u_q$. If the residual integral is zero for every pair of compact smears, the residual vector vanishes pointwise. Integrate by parts and prescribe one smear to be zero with arbitrary gradient at the test point.

## 3. Why arbitrary directional readjustment can fail

Where $q\ne0$ write
$$
L_i=\partial_{k_i}+k_i(b^2/q)\partial_q,\qquad
L_i u=3k_i U/a+k_i^3 V/a.
$$
These operators commute since the shared coefficient depends only on $q,W$. They keep $b$ fixed because $b_q=-q b_W/b^2$. Apply $L_i$ to the equation for $j$ and subtract the reverse. For distinct indices the isotropic terms cancel and the necessary condition is

```math
k_i k_j(k_j^2-k_i^2)\,\Gamma=0,\qquad
\Gamma=(\partial_W+(b^2/q)\partial_q)(V/a).
```

Generic orientations give $\Gamma=0$. This is the equality of mixed derivatives of one energy adjustment. Allowing three unrelated changes to the flux would evade it. A purely radial addition to the right hand side cannot change this test.

At a point with $b_W\ne0$ change coordinates to $(q,b)$. Integrating the characteristic equation gives
$$W=q^2/(2b^2)+f(b),\qquad
F=f'(b),\quad G=b f''(b),\quad t=q^2/b^3,\quad d=F-t,\quad s=q/b^2.$$
Here $d=1/b_W\ne0$ and $h_{qq}=F/(bd)$. Implicit differentiation gives
$$
b_W=1/d,\quad b_q=-s/d,\quad b_{WW}=-(G+3t)/(bd^3),\quad
b_{qW}=s(2F+G+t)/(bd^3),
$$
$$
b_{qq}=-[F^2+(2F+G)t]/(b^2d^3),\qquad
a_{qq}=s(3F^2+Gt)/(b^2d^3).
$$
Thus, with $A=6(F+G)$ and $B=4(6F^2+3FG+G^2)$,

```math
\frac Va=-\frac{P(t)}{b^4 (F-t)^6},\qquad
P(t)=(3F^2+Gt)(G+3t)+3[F^2+(2F+G)t]\,(2F+G+t)
=A(t^2+F^2)+Bt.
```

The derivative in $\Gamma$ is $(2/b)d/dt$ at constant $b$. Its vanishing therefore requires
$$
R(t)=(F-t)P'(t)+6P(t)=4At^2+(2FA+5B)t+FB+6F^2 A=0 .
$$
At any three distinct values of $t$ on this characteristic with the required nearby data, the three zeros imply $A=B=0$. Then $G=-F$ and $16F^2=0$. This would give $h_{qq}=0$, contrary to strict response. Hence $b_W=0$ on the open test region. Continuity includes $q=0$ and accessible boundary points, and $b_q=0$ follows. On a connected region we obtain
$$
\boxed{h=q^2/(2b)+bW+\text{constant},\qquad b>0\ \text{constant}.}
$$
This law has zero cubic correction and passes without any adjustment. [Lean](../../collection/Quantum-Slice/Current.lean) checks the algebra from the indicated derivative combinations through the three-root result. The change of variables, bracket limit and classification use written proofs.

**A necessary exception.** Drop strict response and $h=q\sqrt{C+2W}$ on a positive branch passes. It is linear in momentum. The cubic contraction vanishes because the two factors together can supply at most two momentum derivatives. This includes the clock in the [reduced example](Reduction.md). It cannot stand in for the regular positive kinetic response used here.

## 4. A link with an earlier observational question

For $h=\sqrt{(1+q^2)(1+2W)}-1$ the classical equation holds. On $b=1$ the characteristic gives $2W=q^2$, $F=-1$, $G=3$ and
$$
V/a=-12/(1+q^2)^4,\qquad \Gamma=96/(1+q^2)^5.
$$
At $q=1$ this gives **3**. The [numerical check](../../collection/Quantum-Slice/stencil.txt) obtains the same number by differentiating the separate square roots and comparing two orientations, without using the polynomial reduction for the calculation.

At this same load the [earlier four-field wave comparison](../Joint-Geometry/Direction.md) gives a vanishing first directional difference and a second difference $-1/27$. In [the expanding model](../Joint-Geometry/Expansion.md) the normalized curvature of the rescaled reference energy at its minimum is 2 for this square root and 4 for the selected quadratic scalar. These refer to the same proposed material under different assumptions. $\Gamma$ is an obstruction in a quantization prescription. A physical claim that the value 4 must occur would require evidence linking the prescription to nature, the field to a cosmological source and its energy to independently accessible observations. The [earlier distance test](../Joint-Geometry/Distances.md) already limits a simple identification.
