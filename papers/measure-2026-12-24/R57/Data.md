# Building initial data with just one scalar

**R57 · Local existence lemma for the [single-field test](Slice.md)**  
[Finite checks of the derivative construction](Jets/check.py) · [Outputs](Jets/results.txt) · [Reproduction](Checks.md)

The subtle point is that the energy and the three momentum equations must hold on a whole neighborhood. Matching desired numbers at its center would leave a gap. Here one field with a nonzero spatial gradient suffices. The construction proceeds along a **spatial** coordinate on the initial slice. It is separate from physical evolution.

## 1. Data and compatibility

Use smooth coefficients, a prescribed smooth positive three-metric $g$, its spatial Einstein tensor $Y$, a symmetric tensor $X^{ij}$ and a real scalar $\phi$ with momentum per volume $q$. Put $`W=|d\phi|_g^2/2`$. The equations are

```math
 F(X,Y)+h(\phi,q,W)=0,\qquad
 \nabla_i X^{ij}=q\,\nabla^j\phi/2.
```

Frame contractions in $F$ use $g$. At the origin take $q=0$, $d\phi=k\ne0$, $h_W\ne0$ and assume the energy equation there. Prescribe a smooth $q$ with arbitrary first derivative there. Specify the value, first coordinate derivatives and symmetric second coordinate derivatives of $X$ subject to the momentum equation at the point and its first derivatives,
$$
 \nabla_i X^{ij}=0,\qquad
 2\nabla_l\nabla_i X^{ij}=(\partial_l q) k^j .
$$

**Lemma.** There is a smooth solution on a neighborhood realizing all those data, with the prescribed metric and momentum function $q$. The same statement is valid for noncommuting $X$ and $Y$. No elliptic inversion over an entire slice or arbitrary evolution lapse is required.

## 2. Remove the derivative coupling

Write $`\phi_*=\phi(0)`$ and

```math
 X^{ij}=Z^{ij}+\tfrac12 q(\phi-\phi_*)g^{ij}.
```

Metric compatibility gives **exactly**

```math
 \nabla_i Z^{ij}=-\tfrac12(\phi-\phi_*)\nabla^j q.
```

The correction has zero value and first derivative at the origin. Its coordinate second derivative is $(q_l k_m+q_m k_l)g^{ij}/2$. This is entirely known. Subtract this term from the target second derivatives of $X$ to obtain the target derivatives of $Z$. They satisfy the transformed equation and its derivatives there. In particular no unknown second derivative of $\phi$ enters this conversion.

Choose normal coordinates $(s,x^2,x^3)$ at the origin with $k$ along $ds$. Write $u=(Z^{11},Z^{12},Z^{13})$. Choose freely three smooth functions $Z^{22}-Z^{11}, Z^{33}-Z^{11}, Z^{23}$ realizing their required two-derivative data. Coordinate differences here are just a way to solve the equations, without prescribing a flat physical metric. The three divergence equations become

```math
 u_s + B^2 u_2+B^3 u_3=f(s,x,u,\phi),\quad
 B^2=\begin{pmatrix}0&1&0\\1&0&0\\0&0&0\end{pmatrix},\quad
 B^3=\begin{pmatrix}0&0&1\\0&0&0\\1&0&0\end{pmatrix}.
```

All Christoffel terms, the free functions and their derivatives, and $q$ and its derivatives are in the smooth right side. In the energy equation the derivative with respect to $\partial_s\phi$ at the target is $h_W g^{1i}k_i\ne0$. Local implicit solution therefore yields
$$
 \phi_s=G(s,x,u,\phi,\partial_2\phi,\partial_3\phi).
$$
This has no first derivatives of $u$ on the right. The trace correction is useful precisely because the divergence equations now contain no derivatives of $\phi$.

## 3. Why the system has an actual smooth solution

Here are details of the reduction to a quasilinear problem, since the equation for $\phi$ may be fully nonlinear in its two transverse derivatives. Put $z=(u,\phi)$ and write the system as $z_s=B(s,x,z,\partial_a z)$, $a=2,3$. For independent variables $p_a$ replacing $\partial_a z$, the matrices $B_{p_a}$ are symmetric, with blocks $-B^a$ and $G_{\phi_a}$. Solve

```math
 z_s=B(s,x,z,p),\qquad
 (p_a)_s=B_{x^a}+B_z p_a+\sum_b B_{p_b}\,\partial_b p_a .
```

Here the subscript $x^a$ means the explicit derivative. Prescribe $p_a=\partial_a z$ initially. This is a first-order symmetric hyperbolic system with smooth coefficients, identity time matrix and block diagonal transverse matrices. Smooth local existence and uniqueness follow from the standard theorem, e.g. [Métivier, Theorem 3.2](https://www.math.u-bordeaux.fr/~gmetivie/NLO2008.pdf#page=23). One can work on a smaller patch by smoothing and extending the coefficients and Cauchy data away from the marked point, retaining symmetry, then using local uniqueness. Both signs of $s$ are allowed.

For completeness put $r_a=\partial_a z-p_a$ and $c_{ab}=\partial_a p_b-\partial_b p_a$. Direct subtraction gives
$$
 \partial_s r_a=B_z r_a+\sum_b B_{p_b}c_{ab}=:D_a,\qquad
 \partial_s c_{ab}=-\partial_a D_b+\partial_b D_a.
$$
Since $\partial_a r_b-\partial_b r_a=-c_{ab}$ and $\partial_a c_{bi}-\partial_b c_{ai}=-\partial_i c_{ab}$, the only first derivatives of defects remaining on the second right side are $\sum_i B_{p_i}\partial_i c_{ab}$. All other terms are linear homogeneous in $r,c$ with smooth coefficients along the solution. By uniqueness the zero initial defects remain zero. This proves the required original system.

## 4. Why the solution has the desired derivatives

On $s=0$ prescribe $u$ through second tangential order and $\phi$ through first tangential order as specified. Smooth polynomials locally suffice. The implicit branch gives the required $\phi_s$ at the origin. The divergence equation gives $u_s$ there. Differentiating it first tangentially determines $\partial_a u_s$, and then in $s$ determines $u_{ss}$. All these values are exactly the requested ones by compatibility. No target third derivatives have been built into the argument. This proves the lemma.

**Existence of a baseline.** At $\nabla X=0$, fixed metric derivatives can contribute to $\nabla_l\nabla_i X^{ij}$. To cancel any matrix of such contributions, adjust just the derivatives $\partial_l\partial_j X^{jj}$ for each $l,j$, without summing over $j$. These are nine independent changes of coordinate second derivatives, each entering one corresponding component with unit coefficient in normal coordinates. This supplies the baseline with $dq=0$. It avoids treating all covariant second derivatives as independent when curvature is present.

This is a local solution of the initial constraints. It says nothing by itself about global extension, access with a specific apparatus, the existence of an evolution preserving those constraints, or quantization.
