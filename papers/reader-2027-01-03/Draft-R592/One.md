# How far does one freely preparable wave take us?

**R592 · A conditional result about local gravitational response**

[Preparation and dimension argument](../Draft-R591/Response.md) · [Characteristics](Front.md) · [Isotropic exception](Sky.md) · [Implicit relations](Relation.md) · [Polarization in Lean](Front.lean)

Consider a laboratory in which one kind of weak wave can be prepared many ways. Suppose the same law relates total stress, including the laboratory, to the local curvature in every trial. Gravity cannot impose too many independent constraints while making room for all those preparations.

**Result.** For the explicit class below, a single available probe throughout an open region forces a symmetric response tensor with totally symmetric covariant derivative. At a generic algebraic curvature, the response already has Einstein's form. Density of these regular points in the tested region suffices. There is also a route using signal fronts that works on exceptional backgrounds. These statements concern the values and first derivatives of the law there. They do not fix its values on other backgrounds.

## The stage and the test

Use the first three hypotheses of [R591](../Draft-R591/Response.md), applied at every event of the region. In particular assume a smooth four-dimensional Lorentzian geometry with signature $+---$, Levi-Civita connection, conserved total stress and an orthonormal-frame equivariant law $S=T^\circ=\Phi(R)$ depending only on the algebraic curvature. The circle removes one quarter of the metric trace times the inverse metric. Work with upper stress indices. Take a minimally coupled real scalar initially absent, freely preparable to first order, with the metric and companions responding at second order in its amplitude. We use precisely the linear extraction, regularity and independent-data budget specified there. A [massive vector](Vector.md) offers another source under its own conditions. The existence of coupled trials is a substantial hypothesis. See [constraint tests](Constraints.md).

Set
$$
 U^{acbd}=\tfrac14\epsilon^{acij}\epsilon^{bdkl}R_{ijkl},
 \qquad P_W(\delta R)^{ab}=(\delta U^{acbd}W_{cd})^\circ.
$$
Use $R_{bd}=g^{ac}R_{abcd}$, so $U^{acbd}g_{cd}=G^{ab}$ and $\nabla_a U^{acbd}=0$ by Bianchi. Here $\delta U$ in the definition varies only curvature in a fixed frame.

We use the following count. A nonzero linear differential equation on the metric variation $h$, of order $m\le4$ with principal symbol annihilating symmetric coordinate gradients, costs at least $\binom{n+6-m}4$ freedoms through order $n+2$ at a point where its symbol is nonzero. Take the derivatives of the equation through order $n+2-m$. Independence follows from multiplication by the nonzero polynomial row at each homogeneous order and the radial complement in [R591, Local](../Draft-R591/Local.md). With the R591 budget even the order-four cost is impossible. This compares the span over many trials with a fixed background.

## One order below the first obstruction

Conservation gives $`d(\mathrm{div}\, S)^\flat=0`$, where the divergence is lowered before applying $d$. Apply the preceding test at order four. As shown in [R591](../Draft-R591/Response.md) using the [R590 tensor calculation](../Draft-R590/Source.md), the derivative at every tested point is
$$
 d\Phi_R=P_W
$$
for a unique symmetric covariant tensor $W$. In a parallel frame the inverse on this ten-dimensional image is a fixed linear map. Thus $W$ varies smoothly along the background. **Only the background** needs this property.

Linearize the same curl on that background. In spacetime components the variation of $S$ is the trace-free part of $\delta U^{acbd}W_{cd}$ plus terms algebraic in $h$. Here $\delta U$ varies the full geometric tensor. The extra frame and index changes are algebraic. There is no $\delta W$ term because $P_W$ is already the derivative of the law. The trace subtraction contributes a gradient to the divergence, annihilated by the curl. In the divergence of the remaining product, $\nabla_a\delta U^{acbd}$ contains at most first derivatives of $h$ by variation of the Bianchi identity. Variations of the connection and the lowering operation have the same or lower order before the curl.

The only possible third-order symbol is therefore

```math
 \xi\wedge V^\flat,\qquad
 V^b= U(B(\xi,H))^{acbd}\, C_{acd},\qquad C_{acd}=\nabla_a W_{cd},
```

where $B$ is the curvature symbol on metric amplitude $H$. This kills coordinate gradients. The count applies again, since the fourth-order coefficients vanish identically throughout the background region. So the wedge vanishes for all amplitudes. Also $\xi_b V^b=0$ by the alternating tensors. For non-null $\xi$ both statements force $V=0$, hence for all $\xi$ by polynomial continuation.

Choose any independent $u,v$ and put $X=u\wedge v$. Two independent covectors annihilating their plane give a dual bivector proportional to $X$. Taking one as $\xi$ and the square of the other as $H$ gives $U(B)$ proportional to $X^{ac}X^{bd}$ with nonzero factor. Thus $X^{bd} X^{ac} C_{acd}=0$. The two coefficients along $u,v$ vanish separately. In particular $C(u,v,u)=C(v,u,u)$, also automatic for dependent arguments. Polarize in $u$ and use symmetry in the last two places. This gives
$$
 \boxed{\nabla_a W_{cd}=\nabla_c W_{ad}.}
$$
This is the Codazzi condition. [Lean](Front.lean) checks the polarization step. An independent [integer calculation](front.py) finds rank 20 on the 40 coefficients, with exactly the 20 fully symmetric triples in the kernel. This condition alone permits many tensors.

## A pointwise test using the curvature already there

For each of six infinitesimal Lorentz generators $Z$, covariance requires
$$
 Z\cdot S=\big((Z\cdot U)^{acbd}W_{cd}\big)^\circ.
$$
These are 54 scalar linear equations on 19 unknowns, the ten entries of $W$ and the nine of $S$. The pair $(g,\mathrm{Ric}^\circ)$ always solves them. In [orbit.py](orbit.py) the last nine coordinates are $4S$ to clear denominators. The program takes the tensor action on all four upper indices, then eliminates over rational numbers. For a diagonal bivector matrix of $U$ with entries $(2,3,5,7,11,13)$ in lexicographic order the rank is 18. The [transcript](orbit.txt) gives a second example with explicit minor indices. Both satisfy the algebraic Bianchi identity. The double dual is invertible on algebraic curvatures. Since the entries are polynomial, failure of maximal rank lies in a proper algebraic subset of the twenty-dimensional space.

At a rank-18 event $W=\beta g$ and $S=\beta\mathrm{Ric}^\circ$. If these events are dense in the tested region, continuity extends the identities throughout, using $`\beta=\mathrm{tr}_g W/4`$. Alternatively [front matching](Front.md) forces $W=\beta g$ directly. The same six equations then make $S-\beta\mathrm{Ric}^\circ$ invariant and trace-free, hence zero. Contract Codazzi with $g^{cd}$ to obtain $`3\,d\beta=0`$. Conservation and contracted Bianchi give, on each connected component,
$$
 T^{ab}=\beta G^{ab}+\lambda g^{ab},\qquad d\lambda=0.
$$
A measured nonzero trace-free stress rules out $\beta=0$. See also the positivity test in [R591](../Draft-R591/Response.md). No value for either constant follows.

**Generic in the algebra is different from frequent in nature.** Homogeneous isotropic and product examples have rank 17. Constant curvature has rank 9 in this test, though its whole stabilizer separately fixes $W$ to a multiple of the metric. A small perturbation may make rank 18 numerically ill-conditioned. With chosen component norms and residual $e$, distance to the one-dimensional solution space is at most $`\|e\|/\sigma_{18}`$ for the eighteenth singular value. No positive uniform lower bound survives approach to rank loss. The free-probe experiment itself is exact and has no universal finite-error guarantee.

## Appendix · An analytic check of the ten-dimensional kernel

Here is a short proof independent of the large R590 rank computation. Let $L$ be a linear map to trace-free symmetric matrices obeying the fourth-order curl test. For independent covectors $u,v$, write $D=(u\wedge v)^{\otimes2}$. Since $D$ is a curvature symbol for every nonzero covector in their plane, every such covector is an eigenvector of $gL(D)$, necessarily with the same eigenvalue $\ell$. Then $L(D)-\ell g^{-1}$ annihilates both covectors. In the version with zero divergence in [Relation](Relation.md), take $\ell=0$ and omit the trace-free requirement.

For independent vectors $x,y$ let $Z=x\wedge y$ be the volume dual of $u\wedge v$. In these new variables $\ell$ is polynomial of bidegree $(2,2)$. Any nonzero row of the inverse dual of $Z$ lies in the span of $u,v$. Divide one selected component of its eigenvector equation by the corresponding nonzero entry. Varying the row and component allows every nonzero entry of the inverse dual as denominator. These are signed two-by-two minors of $[x\ y]$ with no common factor. Their common rational quotient is polynomial, with degree fixed by scaling.

The resulting symmetric matrix $Q=L(D)-\ell g^{-1}$ is supported on the span of $x,y$. Write
$$
 Q=a xx^T+b(xy^T+yx^T)+c yy^T .
$$
All three coefficients are polynomials. Solving a two-coordinate restriction gives denominators dividing the corresponding squared minor, and again the minors have no common factor. By bidegree and exchange $a=W(y,y)$, $c=W(x,x)$ for a fixed symmetric form $W$, and $b$ is symmetric bilinear. The coefficient of $`t\,xx^T`$ under $y\mapsto y+tx$ forces $b=-W(x,y)$. Thus $Q=ZWZ^T$. Restore the trace-free projection if needed. The normalization of the double dual gives exactly $P_W(D)$. Such squares span all curvature tensors by polarization of sectional values. Uniqueness follows since a matrix supported on a plane cannot be a nonzero full metric multiple, and $W(y,y)$ is then read off on every plane. The converse follows by transverse support.

This argument uses polynomial identities over the reals. It makes no assumption that the algebraic test planes occur as actual geometric disturbances. The count, which forced the symbol condition on all amplitudes, is essential.
