# From pointwise derivatives to actual smooth initial data

**R175 · Local existence lemma** · [Guide](README.md) · [Exact checks](data.py) · [Output](data.txt)

One could try to exclude a law by changing a second derivative at the center of a room. That argument would fail if the new derivative could never occur on data satisfying the constraints in the rest of the room. The following construction realizes every compatible choice on a sufficiently small neighborhood. It even works with smooth coefficients that are not analytic.

The useful freedom is to vary the spatial metric in different directions by different amounts. Varying just its overall scale would give an elliptic scalar equation. An anisotropic variation turns that equation into one with a well-posed local initial value problem **along a spatial coordinate**. The resulting auxiliary characteristics have no interpretation as physical light rays.

## 1. Statement

Let $h$ be a smooth positive metric in three dimensions and $u^{ij}$ a symmetric contravariant tensor. For any finite number of smooth scalar fields $\phi^A$ and scalar momenta per volume $q_A$, put $k_i^A=\partial_i\phi^A$. Use the equations
$$
 R(h)+ f(u,\phi,q,k;h)=0,\qquad
 \nabla_i u^{ij}=\tfrac12\sum_A q_A k^{Aj}.                         \tag{1}
$$
Here $f$ is smooth on its open domain with no further derivative dependence. $R$ has the convention in which a round sphere has positive curvature. Indices are raised with $h$.

A jet of order $r$ means the values of all coordinate derivatives through order $r$ at one point. Fix $r\ge2$. Prescribe the functions $\phi,q$ freely and prescribe any order-$`r`$ jets of $h,u$ with $h$ positive at the point, all arguments in the domain, and
* the scalar equation satisfied through order $r-2$,
* the divergence equations satisfied through order $r-1$.

**Lemma.** There is a smooth solution of (1) on an open neighborhood of the point with these exact jets and the prescribed scalar functions. The metric is free to change at higher orders. For analytic coefficients and prescribed analytic functions one can take an analytic solution. Section 6 gives an extension to some fully nonlinear functions of the spatial Ricci tensor.

For the one-clock comparison take $r=2$. Only the value of the scalar constraint and the values and first derivatives of the momentum constraints enter. Thus the second derivatives of $q$ and third derivatives of $\phi$ are free. The second derivatives of $u$ are free subject to nine equations at fixed lower data and fixed metric jet. Varying those derivatives does not require changing the curvature at the point.

## 2. A spatial direction along which to solve

Choose coordinates with $h=I$, $\partial h=0$ at the point, moving the target jets into these coordinates. Use $t=x^1$ and $`a,b\in\{2,3\}`$ for transverse coordinates. Let $\bar h$ be a smooth positive metric with the prescribed jet, for instance its Taylor polynomial on a small ball. Set
$$
 h=\bar h+wL,\qquad L=\mathrm{diag}(-3,1,1).
$$
We seek a correction $w$ with zero derivatives through order $r$ at the point. Away from the point the metric must remain positive, which holds locally by continuity. This ansatz selects a subset of admissible metrics for construction, with no fixed spatial tensor added to the law.

The coefficients of $\partial_i\partial_j w$ in $R(h)$ are

```math
 P^{ij}=h^{ik}h^{j\ell}L_{k\ell}-(\mathrm{tr}_h L)h^{ij}.
```

Indeed the terms of highest order in the curvature variation are $`\nabla^i\nabla^j(\delta h)_{ij}-\Delta_h\mathrm{tr}_h(\delta h)`$. At the point $P=\mathrm{diag}(-2,2,2)$. Hence on a smaller patch $P^{11}<0$ and the transverse block $P^{ab}$ is positive definite. The scalar equation becomes
$$
 P^{11} w_{tt}+2P^{1a}w_{ta}+P^{ab}w_{ab}=F(x,w,dw,u),            \tag{2}
$$
with the known $\bar h,\phi,q$ and their derivatives absorbed into the explicit dependence on $x$. There are no derivatives of $u$ in $F$.

Let $z_1=w_t$, $z_a=\partial_a w$. Use the system

```math
 w_t=z_1,\qquad
 (z_1)_t=-\frac{2P^{1a}\partial_a z_1+P^{ab}\partial_a z_b}{P^{11}}
             +\frac{F}{P^{11}},\qquad
 (z_a)_t=\partial_a z_1.                                          \tag{3}
```

The matrix $\mathrm{diag}(-P^{11},(P^{ab}))$ is positive and symmetrizes every transverse principal matrix for the three $z$ variables. The mixed column entries after weighting are $P^{ab}$, equal to the corresponding row entries. With $w=z_1=z_a=0$ on $t=0$, the definition of $z_a$ propagates because $\partial_t(z_a-\partial_a w)=0$.

## 3. The other three equations

Prescribe the three smooth functions $u^{22}-u^{11},u^{33}-u^{11},u^{23}$ with their required jets. Write $U=(u^{11},u^{12},u^{13})^T$. The divergence equations become

```math
 \partial_t U+B^2\partial_2 U+B^3\partial_3 U
      =G(x,w,z,U),\qquad
 B^2=\begin{pmatrix}0&1&0\\1&0&0\\0&0&0\end{pmatrix},\qquad
 B^3=\begin{pmatrix}0&0&1\\0&0&0\\1&0&0\end{pmatrix}.
```

All connection terms use at most $z$ and the prescribed derivatives of $\bar h$. The known scalar functions and derivatives of the three prescribed components enter $G$. There are no derivatives of $z$ in this equation. The same principal block occurs in the earlier R57 construction.

Give $U$ smooth data on $t=0$ matching its tangential jet. Together with (3) we have a quasilinear symmetric hyperbolic system after weighting the $z$ block as above and leaving the other blocks unchanged. Smooth local existence follows from the symmetric hyperbolic Cauchy theorem. See [Métivier, Theorem 3.2](https://www.math.u-bordeaux.fr/~gmetivie/NLO2008.pdf#page=23) and [the continuation estimate in §3.4](https://www.math.u-bordeaux.fr/~gmetivie/NLO2008.pdf#page=26).

For clarity, the local use of this theorem is legitimate with nonzero background values. Translate the unknowns by their values at the marked point and restrict to a small coordinate and state neighborhood. Extend the symmetric coefficient matrices by smooth cutoffs to constant matrices outside, preserving positivity of the time matrix by convexity. Cut off the source and tangential data smoothly away from the patch. Use the local theorem with two transverse dimensions and Sobolev index above two. Higher Sobolev regularity persists on a common shorter interval by the continuation estimate, since the low norm controls first spatial derivatives. Smooth data therefore give smooth solutions. Apply the theorem on both sides of the initial plane. All normal derivatives match there by the equations. By continuity, in a neighborhood of the point the solution stays in the unmodified coefficient domain. For analytic data the equations are in noncharacteristic normal form, so [Cauchy–Kowalevski](https://math.jhu.edu/~dodson/Math632_HyperbolicPDE-LectureNotes.pdf#page=11) also applies locally.

## 4. Verification of the derivatives

The proposed jets with $w=0$ through order $r$, $z=0$ through order $r-1$, and with the required $U$ satisfy the first-order system through order $r-2$. All tangential derivatives through order $r-1$ match at the mark by the initial prescription. Every other derivative of this order or lower is determined by differentiating the evolution equations. At the same total derivative order, the right side can only use terms with **fewer normal derivatives**. Induct first in total order and then in normal count. This proves the prescribed jet through order $r-1$ for all variables.

The identities $dw=z$ recover the last order for $w$. The equation for $U$ contains $z$ without its derivatives, so the order-$`(r-1)`$ compatibility of the divergence equations now recovers order $r$ of $U$ by the same induction. This proves the lemma.

Two details about $r=2$ are useful.

1. With the scalar values and momenta fixed, there always exists a metric second jet having the required $R$ in (1). At the point $\partial_1^2 h_{22}$ has coefficient $-1$ in $R$, so it suffices to adjust that one derivative. The Ricci tensor can even be chosen arbitrarily subject to its trace by taking the second jet of $e^{2v}I$ with $v=dv=0$ there. Its Ricci tensor is $-\partial^2 v-I\Delta v$ at the point, an invertible linear map of the Hessian.
2. In the chosen coordinates the first divergence equations can be met by adjusting $\partial_j u^{jj}$ separately for each $j$ with no summation. After these are fixed, prescribe
$$
 \nabla_\ell\nabla_i u^{ij}
   =\tfrac12\sum_A\big((\partial_\ell q_A)k^{Aj}
                         +q_A \nabla_\ell k^{Aj}\big).
$$
The left side contains the coordinate second derivatives and known corrections
$$
 \partial_\ell\partial_i u^{ij}
    +(\partial_\ell\Gamma^i_{ib})u^{bj}
    +(\partial_\ell\Gamma^j_{ib})u^{ib}.
$$
The nine coordinate slots $\partial_\ell\partial_j u^{jj}$ without summation each change one corresponding equation by their own amount. No two of the nine are the same slot. Thus baselines exist even in curved metrics. The antisymmetric part of second covariant derivatives of $u$ is fixed by curvature. Likewise the third covariant derivatives of a scalar need not be totally symmetric, but changing its third coordinate derivatives at fixed lower jets and fixed metric second jet gives precisely an arbitrary totally symmetric change.

## 5. Directional changes suffice

At fixed metric jet through order $r$ and fixed lower data, the order-$`r`$ variations of $u$ obey the homogeneous differentiated divergence. The scalar equation through order $r-2$ cannot see these variations. In fact **every** allowed variation is a sum of the form
$$
 n^{\otimes r}\otimes V,\qquad V=V^T,\qquad V n=0,                 \tag{4}
$$
where $n$ is a covector. This linear algebra statement also covers $r=1$.

**Proof.** Pair a linear functional on the variations with $n^{\otimes r}\otimes V$, writing the result as $\mathrm{tr}(P(n)V)$ in an orthonormal frame. The symmetric matrix $P$ has entries homogeneous of degree $r$. If the functional annihilates (4), then $P_{ii}(n)$ vanishes on $n_i=0$ by choosing $V=e_ie_i^T$. Consequently $P_{ii}=n_i v_i$ for polynomials $v_i$ of degree $r-1$. Now put $z=n_j e_i-n_i e_j$ and choose $V=zz^T$. The identity $z^T P(n)z=0$ gives
$$
 n_i n_j(n_j v_i+n_i v_j-2P_{ij})=0 .
$$
Cancel the polynomial factor to get $P(n)=(n v^T+v n^T)/2$. Thus the functional evaluates to $v(n)^T V n$ on every pure power. This is exactly a functional of the divergence contraction, since $v$ is homogeneous of degree $r-1$ and pure powers span the symmetric derivative tensors. Conversely any functional of that contraction annihilates (4). Equality of the annihilators proves the span claim.

For $r=1,2$ the free dimensions are $18-3=15$ and $36-9=27$, respectively. In either case changing these highest derivatives preserves the lower equations when all other data that enter them are fixed. For $r=1$ with a specified curvature one can subsequently assign the second derivatives using §4.

There is a useful consequence for testing a linear map $B$ on symmetric matrices at order two. If $n^T B(V)n=0$ whenever $Vn=0$, the proof gives $`P(n)=B^*(nn^T)`$ with $v(n)=Mn$ linear. Hence $B(V)=(M^TV+VM)/2$. If $B(V)-\mathrm{tr}(B(V))I/2$ is self-adjoint as an operator of $V$ in the trace pairing, this reduces to $B(V)=aV$. Indeed pairing against $I$ on both sides of self-adjointness gives $`\mathrm{sym}\,M=(\mathrm{tr}M/3)I`$. The remaining skew part contributes a trace-free commutator that is skew-adjoint. To be self-adjoint it must vanish. A skew matrix commuting with every diagonal matrix is zero.

## 6. Extension when the full Ricci tensor enters

The same result holds with the first equation of (1) replaced by
$$
 \mathcal F(Y,u,\phi,q,k;h)=0,\qquad
 Y=\mathrm{Ric}-\tfrac12 R h,
$$
provided the symmetric derivative $D=\mathcal F_Y$ in the trace pairing has **matrix rank at least two** at the point. No linearity in $Y$ is needed. This extension concerns the construction of initial data alone.

In an orthonormal frame the principal symbol of a metric change $wL$ is $n^T P n$, with

```math
 P=\tfrac12\left[DL+LD-(\mathrm{tr}D)L-(\mathrm{tr}L)D+
       \big(\mathrm{tr}D\,\mathrm{tr}L-\mathrm{tr}(DL)\big)I\right].
```

To see this, the two-derivative part of the Ricci variation evaluated on $n n^T$ is
$$
 \tfrac12\left[n(Ln)^T+(Ln)n^T-(n^T n)L-(\mathrm{tr}L)nn^T\right].
$$
Subtract half its trace times $I$ and contract with $D$. The scalar curvature case is $D=-2I$ and gives the formula in §2.

Diagonalize $D=\mathrm{diag}(a,b,c)$. If $abc\ne0$, the diagonal entries of $P$ are half the product of the matrix with rows $(0,c,b),(c,0,a),(b,a,0)$ and the vector of diagonal entries of $L$. The matrix has determinant $2abc$. Take $L$ diagonal to obtain any desired diagonal symbol. If $c=0$ and $ab\ne0$, choose $L=\mathrm{diag}(0,-2b/a,2)$ to obtain $P=\mathrm{diag}(b,a,-b)$. In both cases permuting axes and changing the sign of $L$ when needed yields $P^{11}<0$ and positive transverse block. For rank one the symbol always has a kernel, so this particular smooth construction gives no general guarantee there.

**Fully nonlinear reduction.** The implicit function theorem now solves the equation for $w_{tt}$ near the target. Use $\partial_a z_1$ for mixed derivatives and the symmetric part of $\partial_a z_b$ for the transverse block. With $Z=(w,z,U)$ the resulting first-order system is
$$
 Z_t=B(x,Z,\partial_2 Z,\partial_3 Z).
$$
At each nearby state implicit differentiation gives the **same** principal matrices as the linearization of (3) with the current symbol $P$. In particular the derivatives with respect to $\partial_a z_1,\partial_a z_b$ in the $z_1$ row are $-2P^{1a}/P^{11},-P^{ab}/P^{11}$. The weight in §3 varies smoothly with the state and its transverse derivatives.

To justify the use of a quasilinear theorem introduce $p_a$ for $\partial_a Z$ and solve

```math
 Z_t=B(x,Z,p),\qquad
 (p_a)_t=B_{x^a}+B_Z p_a+\sum_b H_b\,\partial_b p_a,\qquad
 H_b=B_{p_b}.
```

Here $B_{x^a}$ denotes explicit coordinate dependence. Give $p_a$ the initial derivatives of the prescribed trace. The weight on $Z$ can now be the identity, with the symmetrizer above on each $p_a$ block. This system is quasilinear symmetric hyperbolic. The extension to smooth coefficients outside the local domain can be made after multiplying by the symmetrizer.

For the derivative identities, let $r_a=\partial_a Z-p_a$, $c_{ab}=\partial_a p_b-\partial_b p_a$. Direct differentiation gives

```math
 (r_a)_t=B_Z r_a+\sum_b H_b c_{ab}=:D_a,\qquad
 (c_{ab})_t=-\partial_a D_b+\partial_b D_a .
```

Using $\partial_a r_b-\partial_b r_a=-c_{ab}$ and the cyclic derivative identity for $c$, the only first derivatives of defects left in the last equation are $\sum_i H_i\partial_i c_{ab}$, summed over the transverse indices. All remaining terms are linear homogeneous in the defects with smooth coefficients along the solution. The same symmetric hyperbolic uniqueness theorem therefore gives zero defects. The identities $dw=z$ follow as in §2. The induction in §4 applies without change since $P^{11}\ne0$ on the chosen implicit branch.

One can also prescribe $h$ through order $r$ and $u$ through order $r-2$ if those data already satisfy all equations they determine, with the scalar functions specified. Complete the two missing orders of $u$ successively using the momentum equation. At derivative multi-index $\alpha$, the slot $\partial^\alpha\partial_j u^{jj}$ without summation has coefficient one and occurs in exactly that component of the highest-order divergence system. The added derivatives do not enter the scalar equation through order $r-2$. For instance, this permits fourth metric derivatives together with second momentum derivatives, subject to the differentiated scalar equation through order two and momentum equation through order one.

## 7. Checks and limits

[The standard-library replay](data.py) verifies the symbol against the Christoffel calculation, tests the weighted principal matrices, computes both free dimensions and reconstructs compatible derivatives in 64 curved examples. [The transcript](data.txt) records exact arithmetic checks. They exercise the finite algebra. Existence and regularity use the written proof.

The lemma does not supply global boundary conditions, controllability of the chosen data by a physical apparatus, a running lapse, or evolution preserving the constraints. An extra material equation or a restricted class of accessible configurations can reduce the available variations. Nor does smooth local realization give analytic continuation of a law inferred only on one open set.
