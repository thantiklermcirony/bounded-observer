[All studies](../../ORDER.md) · [Original source](../../collection/Common-Cone/Separation.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Separating gravity from the fields that measure it

**Classical local classification for review • Bounded Observer • 21 December 2026**  
[Guide](README.md) · [Premises and data](Data.md) · [What can fail](Tilt.md) · [Scalars](Scalars.md) · [Gauge fields](Gauge.md)

## Statement

Under the [data and regularity hypotheses](Data.md), consider a connected open patch of the solved clock constraint where $t\ne0$. Write $`\epsilon=\mathrm{sgn}\,t`$. Up to a smooth nonvanishing multiplier and a canonical translation of momenta, the constraint admits the local representative

```math
 \boxed{\frac{C_{\rm can}}{\sqrt{\det h}}=
  \frac{\beta}{\gamma}Q(X')-\gamma R+\mathcal U(\phi,q',k),\qquad
  Q(X')=\mathrm{tr}(X'^2)-\tfrac12(\mathrm{tr}\,X')^2,\qquad
  \sum_\alpha\mathcal U_{q'_\alpha}\mathcal U_{k_\alpha}
       =\beta\sum_\alpha q'_\alpha k_\alpha .}
```

Here $\beta=-\epsilon=\pm1$ and $\gamma$ is a nonzero constant. The positive $\beta$ branch gives the canonical Einstein expression with an arbitrary matter energy satisfying the displayed flux identity. This includes the clock and rods in the *same* matter energy. Even on this branch the sign and magnitude of $\gamma$ require physical calibration. A constant term in the energy remains free.

The proof starts with a joint function, with no additive split, no fixed lapse factor, no prescribed kinetic polynomial and no prescribed bracket away from the constraints. Its restrictions on which fields and spatial derivatives may occur are substantial. Equivalence means local classical equivalence with lapse redefinition and with momenta and observables transformed together. It says nothing automatic about quantization or boundary observables.

## 1. Remove the undetermined normalization

Use (2) of [Data](Data.md). Put
$$
 \rho=\sqrt{|t|},\quad a=A/\rho,\quad b=B/\rho,\quad l=s/|t|.
$$
Commutativity of the cofactor product cancels the derivatives of $\rho$, giving at fixed $\phi$

```math
 C(b)\,da-C(a)\,db=\epsilon\,dX+l\,dY . \tag{1}
```

There is no $dz$ term. The pair $a,b$ need not be the partial gradients of a function. Instead, holding $\phi,z$ fixed, let $\omega=a:dX+b:dY$. Since $d_{X,Y} f=\rho\omega$,
$$
 d_{X,Y}\omega=-d_{X,Y}\log\rho\wedge\omega .
$$
This alternating form has rank at most two, so its mixed block $`b_X-a_Y^*`$ has rank at most two. This weaker fact replaces equality of mixed derivatives after normalization.

## 2. No intermediate rank and no open zero branch

Set $U=a_X,\ V=b_X$. Differentiate the $X$ part of (1) and antisymmetrize the two directions. This gives
$$
 C(b)U-C(a)V=\epsilon I_E,\qquad (Vu)\times(Uv)=(Vv)\times(Uu). \tag{2}
$$
Consequently $U$ is zero or invertible. For clarity, $V$ is injective on $\ker U$. In an intermediate case $V(\ker U)$ and $`\mathrm{im}\,U`$ are nonzero, annihilate one another under $\times$ and have dimensions adding to six. Diagonalizing $H\ne0$ shows $\dim\ker C(H)=0,2,3$ at matrix ranks $3,2,1$ respectively, as derived in [Curvature §3](../Joint-Geometry/Curvature.md). Both subspaces must therefore have dimension three and all their nonzero elements rank one. Two independent symmetric rank-one matrices have a sum of rank two. This is impossible.

If $U=0$ throughout an open product, $a$ is independent of $X$ and $V=-\epsilon C(a)^{-1}$ is invertible. Differentiate the $Y$ part of (1) in the $X$ direction $u$ and use the derivative of $C(a)V=-\epsilon I_E$ in the $Y$ direction $w$. The result is
$$
 2C(a_Y w)Vu=l_X(u)w .
$$
As a map of $u$, the left side has rank at least three unless $a_Y w=0$, whereas the right side has rank at most one. Therefore $a_Y=0$. Now $`b_X-a_Y^*=V`$ has rank six, contradicting §1. Full-rank points are dense.

## 3. The full-rank equation fixes the shape

Where $U$ is invertible, $L_0=VU^{-1}$ satisfies $(L_0 u)\times v=(L_0 v)\times u$. Set $v=I$ to get $L_0=C(I)^{-1}C(L_0 I)$. In an eigenframe of $L_0 I$, the off-diagonal basis matrices are eigenvectors with the respective omitted eigenvalues. Any two different such matrices have nonzero cross product, forcing those eigenvalues to agree. Thus $L_0=\sigma I_E$.

Since $a$ gives local coordinates in $X$, $`d_X b=\sigma\,d_X a`$ implies $d_X\sigma=0$ by commuting partials in any two of the six coordinates. Locally
$$
 b=\sigma a+Z,\qquad C(Z)U=\epsilon I_E,\qquad a=UX+B_0.
$$
Here $\sigma,Z,U,B_0$ are independent of $X$, and $U$ is self-adjoint. For any direction $h$ in $Y,z$ take the derivative at fixed $X$. Substitution into (1), using $C(Z)U_h=-C(Z_h)U$, yields

```math
 C(Z)(B_0)_h+C(Z_h)B_0-2C(Z_h)a-\sigma_h C(a)a=l\,h_Y . \tag{3}
```

The right side may depend on $X$. Project the equation modulo the fixed span of $h_Y$ before comparing powers of the freely varying $a$. The map $a\mapsto C(a)a$ has derivative $2C(I)$ at $I$ and hence spans $E$. A polynomial identity on any open ball suffices. The quadratic coefficient forces $\sigma_h=0$. The linear coefficient forces $Z_h=0$ by the rank bound from §2. Therefore $U_h=0$ as well.

Now $`(B_0)_z=0`$ and $`(B_0)_Y=(l/\epsilon)U`$. This makes $\delta=l/\epsilon$ independent of $X,z$. Commuting partials of $U^{-1}B_0$ in $Y$ makes it independent of $Y$ too. Consequently
$$
 a=U(X+\delta Y)+B_1,\qquad b=\sigma a+Z.
$$
The mixed block in §1 is $(\sigma-\delta)U$. Its rank bound gives $\delta=\sigma$. All remaining coefficients can depend only on the scalar values $\phi$.

## 4. Invert the clock solution before varying the matter

Let $W=X+\sigma Y$. Then $\omega=d_{X,Y}L$ with
$$
 L=\tfrac12 W:UW+B_1:W+Z:Y.
$$
Spatial rotations at the point act simultaneously on all spatial arguments. Since the coefficients are independent of $X,Y,z$, including all gradient directions, covariance forces $Z=c_1(\phi)I$ and $B_1=b_0(\phi)I$. This follows already from infinitesimal rotations staying inside the open patch. Since $`C(I)V=(\mathrm{tr}\,V\,I-V)/2`$, we have

```math
 U=(\epsilon/c_1)C(I)^{-1},\qquad
 L=-\frac{\epsilon}{c_1}Q(W)+b_0\mathrm{tr}\,W+c_1\mathrm{tr}\,Y,\quad c_1\ne0 .
```

The differential $d_{X,Y}L$ cannot vanish because $b-\sigma a=Z\ne0$. Use $L$ as one coordinate. Since $`d_{X,Y} f=\rho\,d_{X,Y}L`$, we have $f=\Phi(L,\phi,z)$ locally with $\Phi_L=\rho>0$. Invert $q_0+\Phi=0$ in $L$. This gives an equivalent constraint per volume
$$
 \widetilde c=L+E_0(\phi,q,k).
$$
The rescaling argument in [Data §1](Data.md) permits recomputation of the current with this representative. In particular, differentiating a coefficient in $\phi$ below means at fixed $X,Y,q,k$, before restricting the result to $L=-E_0$.

For this representative $\widetilde c_X=a,\ \widetilde c_Y=b$. The $X,Y$ coefficients are $\epsilon I_E,\epsilon\sigma I_E$ respectively. For $\partial_\alpha=\partial/\partial\phi^\alpha$ the other gravitational term is
$$
 G_\alpha=(\partial_\alpha\sigma)(\epsilon Y-C(a)a)
       -2(\partial_\alpha c_1) C(I)a+\partial_\alpha(c_1 b_0)I .
$$
The remaining equation is

```math
 \epsilon j/2+\sum_\alpha G_\alpha k_\alpha+
 \sum_\alpha (E_0)_{q_\alpha}(E_0)_{k_\alpha}=0 . \tag{4}
```

At fixed $\phi,q,k,W$, the condition $L=-E_0$ fixes only $`\mathrm{tr}\,Y`$. The trace-free part of $Y$ varies freely by compensating $X=W-\sigma Y$. Thus every trace-free symmetric matrix annihilates $\sum_\alpha(\partial_\alpha\sigma)k_\alpha$, making this vector zero. The gradients range over an open set, so all $\partial_\alpha\sigma=0$. Now vary $W$ freely, adjusting $`\mathrm{tr}\,Y`$. Invertibility of $U$ and of $C(I)$ in the term linear in $a$ gives $\sum_\alpha(\partial_\alpha c_1)k_\alpha=0$, hence $c_1$ is constant too. No analogous conclusion about $b_0$ follows.

Consequently $U$ is constant invertible on each connected component of the full-rank region. Any limit point inside the connected $t\ne0$ patch has that same invertible $U$ and a connected neighbourhood of full rank. Hence the component is relatively closed as well as open. By §2 there is such a component. This removes exceptional rank drops inside the patch. The representations involving potentials and clock inversion are local.

## 5. The surviving shift and the converse

Set $d=c_1 b_0/\epsilon$. For compact variations the functional

```math
 S=-\sigma\int w R\,d^3x+2\int w d(\phi)\,d^3x
```

generates a canonical translation by its configuration derivatives,

```math
 X'=X+\sigma Y+d I,\qquad q'_\alpha=q_\alpha+2\partial_\alpha d .
```

Indeed the metric derivative of $\int wR$ with respect to the lower metric is $-wY$ up to boundary terms. The contracted Bianchi identity and the two compensating gradients of $d$ preserve the spatial constraint. With shift-symmetric references $d$ is independent of those labels and the corresponding momenta stay unchanged.

Since $`Q(W+dI)=Q(W)-d\mathrm{tr}\,W-3d^2/2`$ and $`\mathrm{tr}\,Y=-R/2`$, multiply $\widetilde c$ by $\sqrt2$ and put

```math
 \gamma=c_1/\sqrt2,\quad \beta=-\epsilon,\qquad
 \mathcal U=\sqrt2\left[E_0(\phi,q'-2\,d_\phi,k)-\frac{3\epsilon d^2}{2c_1}\right].
```

Equation (4) is exactly the flux law in the statement, since $\partial_\alpha(c_1 b_0)=\epsilon\partial_\alpha d$. The freely adjustable trace ensures it holds on an open set of matter loads. In the translated variables the full bracket current per volume is therefore

```math
 -2\beta\mathrm{div}\,X'+\sum_\alpha\mathcal U_{q'_\alpha}\mathcal U_{k_\alpha}
   =\beta\,D/w .
```

This proves sufficiency for the local bracket test, now even off the joint surface where the identity holds. It also gives the converse construction on any regular clock branch of such a law. The original rescaled constraint need not obey the same off-surface formula. A nonconstant $d(\phi)$ illustrates why simply discarding all apparent field dependence would produce a false result.

## 6. Adding gauge fields

One can include the electric displacements $D^a$ and magnetic vectors $B^a$ of [Gauge §§1–3](Gauge.md) in the arguments $z$ of the solved clock function, without a starting split. Here $a$ is a species index. Include Gauss as a constraint and use the spatial generator modulo Gauss. Assume gauge invariance, neutral references, the canonical gauge pairs, dependence via field strengths and covariant scalar gradients as in that note, and consistency on the joint surface including Gauss. The bracket current gains $\sum_a c_{D^a}\times c_{B^a}$ and $j$ gains $\sum_a D^a\times B^a$, using vector products. In the charge route the full field preserves Gauss and the solved reference momenta are neutral.

Prescribe the gauge fields and solve Gauss **before** the divergence equation for $X$. The source uses the momenta of charged fields, none of which is the eliminated neutral clock momentum. At a point of zero connection the Gauss and magnetic Bianchi relations leave arbitrary trace-free variations of the first derivatives of each of these two vectors. The radial polynomial for the connection and the line solution for electric density are given in [Gauge §3](Gauge.md). Changes of scalar gradients allow free symmetric Hessian variations as before. For each vector, the coefficient $T_{ij\ell}$ in the derivative part of the current must annihilate every such trace-free variation over $i,\ell$. Hence $T_{ij\ell}=u_j\delta_{i\ell}$, which vanishes by symmetry in $i,j$. Thus (1) is unchanged, with zero coefficient also in all new $z$ directions.

All of §§1–5 now applies. In (4) the gauge flux and momentum have no dependence on the free gravitational variables. The translation uses gauge-invariant $d(\phi)$ and preserves Gauss. The resulting **joint** flux law is [Gauge (2)](Gauge.md), counting every scalar including the references. That note also retains an independent derivation under the earlier separate-reference hypothesis. The extra test of gauge polarizations in its §§4–6 requires its own assumptions.
