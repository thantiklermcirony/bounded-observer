[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R116/Material/Polynomial.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# A finite decision for polynomial gradient laws

[General classification](README.md) · [Removing the symmetry premise](Shear.md) · [Six rays](../Six/README.md) · [Line identities in Lean](../../../../papers/observation-2026-12-24/Inside-R116/Bridge.lean) · [Counts](../../../../papers/observation-2026-12-24/Inside-R116/Material/polynomial.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R116/Material/polynomial.txt)

**Fixed field values, $n\ge2$ scalar fields, four spacetime dimensions.** A bound on polynomial degree can replace a continuum of tests at different loads. Moreover a polynomial gradient law passing the tests must have a constant principal symbol throughout gradient space. No vacuum Lorentz symmetry, fixed cone or gradient reversal is supplied.

## 1. Why no other polynomial survives

Suppose the regular common-cone conclusion holds on a neighborhood of the zero gradient, with positive field factor and a Lorentzian spacetime factor. The [local result](Shear.md) gives, after separate measured linear changes of field and spacetime basis,
$$
 L(X)=\det(I+BX)L_c(X(I+BX)^{-1})+N(X)
$$
with $N$ a sum of minors including a constant. Assume $L$ is polynomial in gradients. Restrict to a rank-one line $X=tuk^\top$ with $u\ne0$ and $s=(u^\top u)(k^\top m k)\ne0$. Write $b=k^\top Bu$. On this line $\det(I+BX)=1+bt$ and $X(I+BX)^{-1}=X/(1+bt)$.

If $c\ne0$, the polynomial $p(t)=1+bt-c(L-N)$ must obey
$$
 p(0)=1,\qquad p(t)^2=(1+bt)^2-cs t^2.
$$
The equality near zero is an identity of polynomials. Then $p$ has degree at most one, with constant 1 and linear coefficient $b$. Comparing the quadratic coefficients forces $cs=0$, a contradiction. This is **polynomial_branch** in Lean.

For $c=0$ the polynomial $p(t)=2(L-N)$ satisfies $(1+bt)p(t)=s t^2$. If $b\ne0$ evaluate the polynomial identity at $t=-1/b$. This is impossible by **polynomial_shear**. Hence $k^\top Bu=0$ for every $u$ and non-null $k$, forcing $B=0$. There is no assumption that the original action was physically regular at the pole used in the algebra.

It follows locally, then by polynomial identity everywhere, that
$$
 \boxed{L(X)=\tfrac12\mathrm{tr}(XmX^\top)+N(X).}
$$
The displayed normalization uses the factorization at the origin. Since any minor is affine on rank-one lines, the converse for the principal symbol is immediate. Coefficients depending on field values can still cause forces. This statement leaves interactions involving those coefficients, the field metric and the potential unresolved.

## 2. How many ideal measurements suffice?

Allow total degree at most $D\ge2$. Flatten the symmetrized Hessian as in the [stability proof](../Six/Stability.md). Each entry has degree at most $D-2$ and each two-by-two minor degree at most $m_0=2D-4$. An explicit sufficient design uses
$$
 \binom{4n+m_0}{m_0}
$$
backgrounds, each probed in six directions with all polarizations, both traveling sectors and the stated regularity and energy conditions. One direction test means an exact spectrum comparison or its exact equivalent in distribution. It does not mean a single random outcome.

Take $X_\alpha=X_0+h\alpha$ in the $4n$ independent entries for nonnegative integer multi-indices with $|\alpha|\le m_0$, $h\ne0$. Use $X_0=0$ and small $h$ if accessible. Evaluation on these nodes is invertible for degree at most $m_0$. The products of binomial polynomials $\prod_i\binom{(X_i-X_{0i})/h}{\beta_i}$ have unit triangular evaluation in increasing total degree. The six-ray factorization forces all the minors to vanish at every node, so they vanish identically.

At the origin verify positive time Hessian, complete modes and a nondegenerate Lorentzian factor. If only the six directions are checked, use the quadratic positivity check of [Six](../Six/README.md) too. The regular rank-one form then persists near zero by continuity using a nonzero pivot. Section 1 applies. For three fields of degree at most six this gives **125,970** loads, far more than a practical observer may be able to prepare. This is a sufficient count for arbitrary coefficients. It is no lower bound.

## 3. The earlier interaction has a much shorter test

If all that is added to the common quadratic law is a homogeneous sextic, the flattened Hessian on each line is $Z_0+t^4 Z_1$. Each minor is $a t^4+b t^8$. Two nonzero distinct magnitudes with both tests passing imply $a=b=0$. The first coefficient is homogeneous of degree four in the chosen gradient direction. If it vanishes on a determining set, the sextic Hessian lies in the tangent space of rank one at the vacuum for every gradient. Differentiate the sextic once in any constant direction. Its resulting quintic satisfies the same linear tangent equations, hence is zero by the [kernel proof](Kernel.md). Thus the entire sextic vanishes. In three fields, degree-four homogeneous polynomials in twelve entries are determined by 1,365 directions. Set one coordinate to 1 and apply the preceding binomial grid in the remaining eleven. This gives **2,730** loads.

For the particular squared three-form interaction from R111–R115, only one coefficient remains at fixed field values. Choose normalized background rows $dt,dx,0$ in the three fields involved, with remaining rows zero. The three-form vanishes there and its linear variation is $dt\wedge dx\wedge d(\delta X)$, up to the known nonzero load factors. Only the transverse speed of the third field changes at principal order. A single exact comparison with an unaffected mode in that direction, under a regular positive launch, forces the coefficient to vanish if the speeds agree. The [worked example](../Physical/Precision.md) quantifies a failure of equality.

## 4. What the test costs

A finite degree bound excludes the full nonlinear determinant law at the outset. A truncated approximation to that law can split the cone by less than any particular measurement error on a sufficiently small neighborhood. At a finite list of backgrounds $X_s$, a polynomial correction proportional to $`\prod_s \|X-X_s\|^4`$ has zero Hessian on every sample, yet can change the principal symbol away from them. Here the squared norm is any positive coordinate quadratic used to build an example. No unknown-degree polynomial class is settled by one fixed list. The [stability theorem](../Six/Stability.md) treats a different prior based on smoothness and independent calibration.
