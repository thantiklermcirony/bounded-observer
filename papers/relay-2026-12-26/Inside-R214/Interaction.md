# Can the same records identify the interaction itself?

**Daniel John Murray · The Bounded Observer · R214 · 26 December 2026 · Analytical draft for review**

[Guide](README.md) · [Finite observation theorem](Finite.md) · [Algebra of hidden coordinates](Gauge.lean)

A visible field can sometimes reveal two different propagation laws, the assignment of the laws to the fields and an unknown interaction. There are exact failures. In particular, a linear pair can exchange its propagation laws without leaving a trace in the available field. Nonlinear coupling can remove that ambiguity.

We compare models by the records they allow. No second measuring field is available. We keep translation labels, a time convention and a calibrated scalar reading. An open family of allowed records is stronger information than one observation. [The companion argument](Finite.md) gives a sufficient number of sites in one solution for a specified finite class of potentials.

## 1 · Assumptions and claim

In four spacetime labels write $P=A:D^2$ and $Q=B:D^2$ for constant symmetric principal matrices, both normalized to time coefficient one, with negative definite spatial blocks. Neither spatial block is given in advance. For two real fields put

$$
 Pu=-F(u,v),\qquad Qv=-G(u,v),\qquad F=V_u,\quad G=V_v .
$$

The field $u$ is observed. A record at one event consists of its value and **all** derivatives through fourth order. These are called its four-jet. Use smooth potentials and a neighborhood with $F_v\ne0$. A second model uses the same form and calibration with another potential and hidden field. Work initially on one regular branch in each. Compare open pieces of their attainable visible four-jets, where openness means relative to the first model's attainable surface.

**Local classification.** If the two surfaces agree on such a piece, after possibly shrinking it the following hold.

1. The unordered pair of normalized matrices is the same. In particular whether both fields use the same geometry is fixed.
2. If the matrices differ, they can be interchanged only when both potentials are at most quadratic on the relevant neighborhoods. Outside that exception their assignment is fixed.
3. For fixed assignment the two hidden variables are related by $z=pv+qu+r$, with $p\ne0$ constant and $q=0$ if $A\ne B$. Except for a common-geometry family with commuting potential Hessians, only a sign and a choice of origin in the hidden variable remain. The potential then agrees up to the same coordinate change and an additive constant.

This is an inverse result within a class of dynamics. The number of fields, constant kinetic operators, a single potential with reciprocal mixed derivatives and normalization of the kinetic terms are supplied. If extra uncoupled fields are allowed, a visible record cannot count them.

## 2 · Reading the two geometries

Put $w=-Pu$ and invert $F(u,v)=w$ locally as $v=J(u,w)$. Since $J_w\ne0$, the remaining equation is equivalent to

$$
 Qw+\frac{J_u}{J_w}Qu+
 \frac{J_{uu} B(du,du)+2J_{uw} B(du,dw)+J_{ww} B(dw,dw)+G(u,J)}{J_w}=0 . \tag{1}
$$

Here $B(a,b)$ contracts covectors. This identity also holds for each compatible collection of derivatives at a single event. Conversely, from the visible four-jet, $J$ supplies the hidden two-jet. Equation (1) enforces the second equation. Prescribing the spatial derivatives and the derivatives with one time index as Cauchy data realizes the jet, as in [Kernel §2](Kernel.md). Solving in increasing number of time indices recovers the remaining derivatives uniquely. Smooth compact data suffice locally. Thus through third order the visible derivatives vary freely in an open set. For each such choice, fourth derivatives fill an open subset of an affine hyperplane. There are 70 visible entries and one constraint.

The normal to that hyperplane is the symmetric product of $A$ and $B$. In polynomial notation the normal, up to sign, is

$$
 \mathcal P(\xi)=(\xi^T A\xi)(\xi^T B\xi).
$$

Both models have coefficient one for $\xi_0^4$ after fixing the sign. Coincidence of the hyperplanes forces equality of these polynomials. Each factor is irreducible over the reals. A product of two linear forms has symmetric matrix rank at most two, whereas each principal matrix has rank four. Unique factorization and the time normalizations identify the unordered pair.

In particular **one common cone is equivalent to the fourth-order normal being a square**. This conclusion requires a visible record rich enough to identify that normal. A single value of the fourth derivative does not provide it. No spatial length matrix has entered the argument.

## 3 · When can the factors exchange places?

Suppose $A\ne B$ and the rival has visible operator $Q$ and hidden operator $P$. Write $z_0=-Qu$ for its analogue of $w$. Fixing derivatives through second order, vary $dw$ and $dz_0$ independently using the symmetric third derivatives. The transpose of that linear map sends a pair of linear forms $l,m$ to

$$
 l(\xi)(\xi^TA\xi)+m(\xi)(\xi^TB\xi).
$$

Coprime degree-two factors force $l=m=0$. Also $w,z_0$ vary independently by varying second derivatives.

The leading term $Qw=Pz_0=-PQu$ agrees for both models. The remaining terms of (1) must agree for all these independent variations. Varying $dw$ first forces $J_{ww}=0$ by the quadratic coefficient, then $J_{uw}=0$ by the linear coefficient and freedom of $du$. The rival has the same restriction. Thus on a small connected rectangle

$$
 F=c v+f(u),\qquad G=c u+g(v),\qquad c\ne0 ,
$$

and correspondingly for the rival with tildes. Reciprocity gave the second formula. Substitution reduces (1) to

```math
 -PQu+ f'(u)z_0 - f''(u)B(du,du)
 + c^2u+c\,g((w-f(u))/c)=0 . \tag{2}
```

The rival interchanges $w,z_0$ and $A,B$. Comparing the quadratic dependence on $du$ gives $f'' B=\tilde f'' A$, hence both second derivatives vanish. Differentiating in $w$ and $z_0$ gives $g'=\tilde f'$ and $\tilde g'=f'$, both constant. This proves the quadratic exception.

**An actual ambiguity.** For $F=a u+c v+e$, $G=c u+b v+d$, the visible equation is

$$
 [(P+a)(Q+b)-c^2]u=cd-be .
$$

Exchange $(P,a)$ with $(Q,b)$ and take $\tilde c=\pm c$, $\tilde c\tilde d-a\tilde e=cd-be$. The new hidden field is $-(Qu+b u+\tilde e)/\tilde c$. The full visible histories coincide. Even a positive definite quadratic part, $a,b>0$ and $ab>c^2$, permits this. Comparing the coefficients in (2) shows these conditions are necessary in a swap.

## 4 · What remains if the assignment is fixed?

Both models now use the same visible contraction $w$. The inverse for the second model gives its hidden variable as $z=h(u,v)$ with $h_v\ne0$. On compatible four-jets this relation holds through its second derivatives. Its equation implies

$$
 -\widetilde G(u,h)= h_u Qu-h_v G
 + h_{uu}B(du,du)+2h_{uv}B(du,dv)+h_{vv}B(dv,dv).
$$

At fixed values and visible Hessian, the first derivatives of both fields vary freely, since the hidden gradient is recovered from the free third derivatives and $F_v\ne0$. Thus the Hessian of $h$ vanishes. Write $z=pv+qu+r$. If $A\ne B$, one can vary $Qu$ independently of $Pu$ and this forces $q=0$. In either remaining case the force identities are

$$
 \widetilde F(u,z)=F(u,v),\qquad
 \widetilde G(u,z)=pG(u,v)+qF(u,v),\qquad v=(z-qu-r)/p .
$$

Differentiate the first in $z$ and the second in $u$ holding $z$ fixed. Their equality is precisely

$$
 pq(F_u-G_v)+(p^2-q^2-1)F_v=0 . \tag{3}
$$

This condition also suffices. The transformed forces integrate to a potential on a small rectangle by equality of the mixed derivatives, and the invertible affine substitution maps solutions both ways. For polynomial forces the identity extends globally and a polynomial potential follows by integration. At $q=0$ one needs $p=\pm1$. For this case $\widetilde V(u,z)=V(u,(z-r)/p)+\text{constant}$.

## 5 · The exception has physical structure

For $q\ne0$ we need the common kinetic form and a constant ratio $(F_u-G_v)/F_v$ wherever coupling is regular. The latter condition means that all the symmetric two-by-two potential Hessians commute. Indeed their commutators vanish exactly when the pairs $(F_u-G_v,F_v)$ at any two values are proportional. Conversely, for a fixed ratio $k$ one can choose a small nonzero $q$ and solve $p^2+kqp-q^2=1$ for $p$ near one. [Gauge.lean](Gauge.lean) checks the reciprocity and rigidity algebra.

A single real orthogonal change in **field values** diagonalizes all these Hessians. Diagonalize one with $F_v\ne0$, whose eigenvalues are distinct. Commutation then preserves each eigenline. With the kinetic forms equal this change also leaves the joint kinetic term diagonal. Vanishing mixed second derivative in the new variables means the potential is locally the sum of two one-variable functions. The apparent coupling can be removed in those variables. For example $V=(u+v)^4+(u-v)^4$ allows $p=5/4,\ q=3/4$ since $F_u=G_v$. In the rotated coordinates it consists of two independent nonlinear fields.

For the R213 potential $V=\lambda u^2v^2/2$, the pair is $(\lambda(v^2-u^2),2\lambda uv)$. Its determinant at $(1,1)$ and $(1,2)$ is $-6\lambda^2$. It cannot lie in a single line on any open set by polynomial continuation. A swap also fails by §3. Hence in this example an open family of visible records fixes the labeled matrices and potential even among arbitrary smooth regular two-field alternatives on the tested branch, up to hidden sign, hidden origin and an additive constant. This is a statement about the laws. A particular measurement still need not fix the hidden state globally.

The additive constant is invisible to the flat field equations used here. Its status in a theory with gravitational response to the energy density cannot be inferred from this calculation.
