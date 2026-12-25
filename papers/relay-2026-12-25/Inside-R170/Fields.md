# From clocks and gravity to a list of allowed matter energies

**R170 · Joint scalar and gauge fields** · [Guide](README.md) · [Core theorem](Flow.md) · [Spatial test](Compatible.md) · [Mixed example](Mixed.md)

## 1. What enters from gravity

The earlier [clock and metric model](https://github.com/thantiklermcirony/bounded-observer/blob/d6339a17acb6340407608318b5cdc2bb75fcf060/papers/records-2026-12-22/read/Common-Cone/Data.md) starts with canonical fields, a smooth positive spatial metric in three dimensions, its momentum, a scalar clock, rods, a spatial generator and a restricted local scalar constraint. It requires appropriate open sets of solved data, freedom in local derivatives, consistency of the scalar bracket on the constraint surface and a nonzero divergence response. The [separation calculation](https://github.com/thantiklermcirony/bounded-observer/blob/d6339a17acb6340407608318b5cdc2bb75fcf060/papers/records-2026-12-22/read/Common-Cone/Separation.md) gives on the positive branch, after translation of momenta and lapse rescaling, a local representative

```math
 C_{\rm can}/\sqrt{\det h}=
 \gamma^{-1}\big(\mathrm{tr}\,X^2-\tfrac12(\mathrm{tr}\,X)^2\big)-\gamma R+H,
 \qquad j(\nabla H)=j(x).
```

Here $X$ is translated gravitational momentum per volume, $R$ the spatial scalar curvature, and $H$ the joint matter energy in that representative. The metric and sign choice supply the normalization of the flux identity. The constant $\gamma$ still needs calibration. In the scalar case [Tilted](Tilted.md) supplies a sufficient operational route to the consistency premise on the **intersection** of the regular patches, with a responsive probe and two independently controlled clocks. That argument assumes no further constraints. With gauge fields retain the additional Gauss and bracket premises of [§6](https://github.com/thantiklermcirony/bounded-observer/blob/d6339a17acb6340407608318b5cdc2bb75fcf060/papers/records-2026-12-22/read/Common-Cone/Separation.md). No experiment merely renaming the same time record supplies them.

The earlier result is local. Here require a $C^2$ continuation of the normalized matter energy and the flux identity to arbitrary finite loads at fixed undifferentiated fields, even where a chosen clock may cease to work. Assume invariance under proper spatial rotations at those fixed fields. Impose the paid stability comparison in [Flow](Flow.md) on each active slice. These are new restrictions. A single patch of clock data cannot supply this continuation.

## 2. The variables a wave can vary

Work at a point in an oriented orthonormal frame for the given metric. This is a local choice of units, consistent with curved space. Write $q_A$ for scalar momentum densities per volume, $k_i^A$ for scalar gradients, $V_i=(D_i,B_i)$ for the electric displacements and magnetic fields of all gauge species, and

```math
 J=\begin{pmatrix}0&I\\-I&0\end{pmatrix},\qquad
 j_i=q_A k_i^A+\tfrac12\epsilon_{ijk}V_j^T J V_k.
```

Sum repeated labels. For a unit direction $n$, the active variables are $q,k_n,D_\perp,B_\perp$. Freeze the remaining entries. Momentum along $n$ depends only on the active coordinates $x$, with $j_n=x^TK_n x/2$. The scalar block exchanges $q,k_n$. The gauge block sends $(D,B)$ to $(B\times n,n\times D)$ on the transverse plane. This gives a symmetric involution. Directional flux on each active slice is exactly the identity in [Flow](Flow.md).

In the first derivative canonical equations the leading scalar variations have $\dot k_n=\partial_n H_q$ and $\dot q=\partial_n H_{k_n}$. The gauge pair has $\dot D=-\nabla\times H_B$ and $\dot B=\nabla\times H_D$ at this order. Gradient compatibility, Gauss and Bianchi remove the other variations for a plane wave. Thus the principal matrix is $A=K_nP_n$, with $P_n$ the active Hessian. A sign convention for the direction of a traveling profile may reverse both speeds. Lower order terms can change dispersion at finite wavelength.

By [Flow](Flow.md), $P_n>0$, $P_nK_nP_n=K_n$ and each restriction of $H$ is exactly a constant plus a homogeneous quadratic in **all** its active variables. This replaces the polarization premise of the earlier [joint classification](https://github.com/thantiklermcirony/bounded-observer/blob/d6339a17acb6340407608318b5cdc2bb75fcf060/papers/records-2026-12-22/read/Common-Cone/Together.md) under the present stronger domain and energy conditions.

## 3. A short classification using the exact quadratic restrictions

Here is an independent derivation within this domain. It avoids continuing a fifth derivative equation. Only three coordinate axes will be needed for the degree counts.

Partition the variables into groups $(q,k_1,V_2)$, $(k_2,V_3)$, $(k_3,V_1)$. Each group lies in one active set. Interpolate quadratics in each group in turn. Values at zero, individual positive and negative basis points and sums of two distinct basis points suffice per group. Consequently $H$ is a polynomial of total degree at most six at fixed field labels. For a monomial let $a$ count its $q$ entries, $b_i$ its $k_i$ entries, $d_i$ its $V_i$ entries and $d=\sum_i d_i$. **Each** monomial with nonzero coefficient obeys

```math
 a+b_i+d-d_i\in\{0,2\}\qquad(i=1,2,3). \tag{1}
```

This uses the absence of linear terms on a complete active slice even at nonzero passive data. Independence of the passive monomials prevents cancellations in (1).

The vacuum has no linear term. The quadratic part has no mixed scalar and gauge terms by (1) and rotations. Its momentum block $M$ and each repeated gauge block $S$ are positive. The active identity gives gradient block $M^{-1}$ and $SJS=J$. Use $q=M^{-1/2}\bar q$, $k=M^{1/2}\bar k$, $V=S^{-1/2}\bar V$. These preserve $j$ and the flux identity since $S^{1/2}J=JS^{-1/2}$ by spectral calculus. Drop bars. The quadratic term is now half the ordinary squared norm.

**Terms involving scalar momenta.** If $a=2$, (1) permits only the vacuum $q$ quadratic. If $a=1$, every count must be two and summing gives $\sum b_i+2d=3$. For $d=1$ the sole gradient and vector have the same spatial index. For $d=0$ each spatial gradient occurs once. Rotation invariance makes the respective coefficient tensors proportional in spatial indices to the dot product and oriented volume form. Thus

$$
 H=\tfrac12 |q|^2+q_A\big(k_i^B R_{AB}^T V_i+b_A(k)\big)+U(k,V),
$$

where $b_A$ is a linear combination of triple products. In the degree-three flux equation the $q_A q_B V_i$ coefficient requires $R_{AB}=-R_{BA}$. Indeed the only such term comes from multiplying $q$ by the gradient derivative of the cubic. Define $L_{AB}=J R_{AB}$ and $\Omega_i=\epsilon_{ijk} L_{AB} k_j^A k_k^B/2$.

**Eliminate the cubic.** At fixed $k$ integrate $\dot V_i=\Omega_i$ and $\dot q_A=k_i^B R_{AB}^T V_i$ for one unit. The directional derivative of the gauge momentum is $k_i^A k_j^B V_j^T J L_{AB}$, cancelling the scalar contribution. The resulting transformation sends

$$
 V_i\mapsto V_i+\Omega_i,\qquad
 q_A\mapsto q_A+k_i^B R_{AB}^T(V_i+\tfrac12\Omega_i).
$$

It maps passive data to passive data and acts by an invertible linear map $T$ on the active variables at fixed passive data. For example in direction one, $\Omega_1$ is passive and the other two $\Omega$ entries each involve $k_1$ linearly. Since $T^TK_nT=K_n$, also $TK_nT^T=K_n$. Composition with the inverse transformation preserves flux, positivity and the quadratic restriction. In the new variables the mixed $q k V$ terms have disappeared by completing the square. The remaining linear coefficient of $q$ is a triple product, now denoted $\tilde b_A$.

**Eliminate the triple product.** The $q_A q_B$ coefficient of the transformed flux equation forces $\partial_{k_i^B}\tilde b_A$ to be skew in $A,B$ for every $i$. The three gradient labels already alternate, so all four field labels alternate. Hence

$$
 \tilde b_A=\tfrac1{3!}\mathcal B_{ABCD}\epsilon_{ijk}k_i^B k_j^C k_k^D
$$

with $\mathcal B$ an alternating four-form. The shift $q\mapsto q+\tilde b$ preserves the momentum since $k_i^A\tilde b_A=0$ by alternation in four spatial vectors with only three directions available. It too is linear on each active slice.

**What remains.** In the resulting energy $|q|^2/2+\widehat U(k,V)$, compare terms linear in $q$ in the flux law. They give $\widehat U_{k_i}=k_i$. The residual function of $V$ alone has degree at most three by summing (1). A cubic would give a Hessian affine in $V$ on each active plane. Positivity for both signs at every scale forces its linear part to vanish. Any two vector slots are transverse to some common coordinate axis, so the entire cubic Hessian vanishes. This also covers a purely gauge model. The residual quadratic was fixed at the vacuum.

We have therefore obtained exactly

```math
 \boxed{H=H_0+\tfrac12\big(|q'|^2+\sum_i|k_i|^2+\sum_i|V'_i|^2\big),\qquad
 V'_i=V_i+\Omega_i,\quad
 q'_A=q_A+k_i^B R_{AB}^T(V_i+\tfrac12\Omega_i)+\tilde b_A(k).}
```

Conversely, the two transformations preserve the active identities and positivity, so every member passes the comparison with zero cost. These are pointwise transformations of an energy. Their use does not assert a canonical transformation of potentials. [Mixed](Mixed.md) gives a surviving interaction and a finite test for absence of these terms.

## 4. What this settles downstream

In the scalar case the regular Legendre equations in momentum and longitudinal gradient are similar to the equations in velocity and gradient. Writing the velocity Hessian as $M_t$, the symmetric mixed Hessian as $W$ and the negative spatial Hessian as $S(n)$, the unit-direction velocity system has block rows $(-2M_t^{-1}W,M_t^{-1}S(n))$ and $(I,0)$. Squaring it forces $W=0$ and $S(n)=M_t$. This supplies the equality in R169's scalar stiffness test in this calibrated representative.

An independent Hermitian quantum sector still needs its own bridge. For example let $X,Z$ denote Pauli matrices. The traceless family $p I\otimes Z +m I\otimes X+b Z\otimes I$ has unit absolute principal speeds. Its square contains $2b Z\otimes(pZ+mX)$, including a nonscalar momentum-dependent term for $b\ne0$. Even this centered model does not give the common squared shift in that convention. R169's spectral conditions retain real content.

Neither the matter coefficients as functions of undifferentiated fields, the potential $H_0$, the gauge group, quantum statistics, nor the universal validity of the hypotheses have been selected. This classification is an analytic argument. Only the [specified core](Checks.md) has been formalized.
