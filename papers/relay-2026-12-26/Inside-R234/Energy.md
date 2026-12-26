# Can a scalar energy reading suffice?

**Daniel John Murray · The Bounded Observer · R234 · Analytical draft for review**

[Guide](README.md) · [Exact checks](energy.py) · [Report](energy.txt)

Imagine that spatial geometry and its instantaneous rate of change tell an observer the material energy density. Nobody gives the observer a geometric formula for momentum. Can they infer one anyway?

**Yes under a stronger preparation condition.** Allow the stresses inside a spatial slice to vary as spatial profiles while its geometry and rate stay fixed. In four spacetime dimensions, a common smooth scalar energy rule then forces a common momentum rule if either of the following conditions holds.

* The stress profiles can vary at fixed material momentum.
* The material stress tensor is conserved. In this case different preparations may have different momenta.

Together with repeated access to nearby slices, the resulting equation on each connected family is

$$
 T_{ab}=a G_{ab}+b g_{ab},\qquad a\ne0 .
$$

The constants are undetermined. No Einstein reference histories or gravitational field equation are inputs to this derivation. In the conservation version, even the momentum used in the conservation law is initially just the physical component of the given matter tensor.

**The price of the deduction.** The R233 argument used six independent pressure differences at one point and took a geometric readout for both energy and momentum as an assumption. Here we ask for controllable spatial derivatives of the six pressures. This is more demanding than those six differences alone. Section 7 explains why it is consistent in one coupled model. Whether the weaker pointwise preparation of R233 suffices with only an energy rule is open here.

## 1 · Assumptions and a finite preparation budget

Use local Gaussian coordinates and signature $+---$. Put

$$
 g=d\tau^2-h_{ij}dx^i dx^j,\quad K=\dot h/2,\quad A=\dot K,\quad Z=\dot A,\quad y=(h,K).
$$

The spatial metric $h$ is positive. Dots are coordinate time derivatives of the displayed components. Lowercase $i,j,k$ range from 1 to 3. With $n=\partial_\tau$ write

$$
 \rho=T(n,n),\quad J_i=T(n,\partial_i),\quad S_{ij}=T(\partial_i,\partial_j)
$$

for the projections of a smooth symmetric tensor whose material interpretation is fixed across preparations. Use the metric connection. A spatial jet of order $N$ means the values and all spatial derivatives through order $N$ at one point.

1. Allow spatial relabelling and all small local changes of spacelike slice. All the assumptions apply again on every nearby slice of each admitted history.
2. Assume $\rho=H[y]$ by one natural smooth local rule. For the finite version let it extend smoothly to nearby spatial inputs and depend on derivatives of order at most $r$, where we round $r$ up to at least 3. This is a bound on the **energy readout**, not on an evolution equation. We need its smoothness only locally. We impose no such rule for $J$ or $S$.
3. At each admitted spatial germ $y$ and point, let the attainable order $N=20r$ jets of the six $S_{ij}$ have nonempty interior while $y$ is fixed on a neighborhood. The neighborhood may depend on the preparation. Use either **fixed momentum**, meaning one such open set can be obtained holding a single function $J$ fixed on the neighborhood, or **conservation**, meaning $\nabla^a T_{ab}=0$ in all histories. For conservation, $J$ is free.

The pressure condition refers to actual coupled histories. Merely writing down alternative gas velocities does not establish it. It is a statement about admissible preparations, not access to an infinite number of bits by an apparatus. It is sufficient for the opening conclusion. The factor 20 is convenient and no minimality is claimed.

One can instead use arbitrary finite pressure profiles at every order and a regular smooth germ operator. In the smooth setting, a regular morphism of the sheaves of spatial sections sends smooth finite-parameter families to smooth families. For such an extension the [Peetre–Slovák theorem, Navarro and Sancho, lemma 2.6 and theorem 4.1](https://arxiv.org/pdf/1411.7499) gives a smooth finite-order representation near each infinite jet. Apply the finite argument locally. The analytic example below uses a finite-order readout directly, without importing this smooth theorem into the analytic category.

## 2 · The six acceleration fields already determine spatial stress

First we need a bound on how much data can be stored in the stress profiles. At fixed spatial data $y$ we will recover $S$ from a finite number of spatial derivatives of the six functions $A$. At first sight a freely variable extra time derivative $Z$ could spoil this argument.

Use graphs $\tau=tq(x)$, pulling data back by the spatial coordinates. Denote the velocity of the graph data at $t=0$ by $X_q$. With the spatial Hessian and covariant derivative for $h$,

```math
 X_q=(2qK,\mathrm{Hess}_h q+qA),\qquad
 DH[X_q]=q\dot\rho+2J_i D^i q. \tag{1}
```

At the marked point choose $q=0$ and let $\xi_i=\partial_i q$. Use an orthonormal spatial frame at the point to identify $\xi$ with its dual vector. At this point the tilted energy is exactly

$$
 H(t)=\frac{\rho+2tJ\cdot\xi+t^2 S(\xi,\xi)}{1-t^2|\xi|^2} .
$$

Consequently $H''(0)=2S(\xi,\xi)+2\rho|\xi|^2$ and $H'''(0)=12|\xi|^2 J\cdot\xi$.

The second derivative of the graph data as spatial fields is

$$
 y''(0)=(2q^2 A-2dq\otimes dq,\ q^2 Z+R_2(y,q)).
$$

To check the second component, for a graph of height $f$ evaluate the original spatial coefficients at $\tau=f(x)$. The induced metric is $h(f)-df\otimes df$ and the normal rate is

```math
 \frac{K_{ij}(f)+\partial_i\partial_j f-\Gamma^k_{ij}(f) f_k
 -f^k(K_{ik}(f)f_j+K_{jk}(f)f_i)}{\sqrt{1-|df|_{h(f)}^2}} .
```

Here $\Gamma$ is the spatial connection differentiating at fixed Gaussian time. In degree two in $t$ the only time derivative beyond $K$ and its spatial derivatives is the displayed $q^2 Z$ term. This follows by replacing $f$ by $tq$ and expanding the expression.

At every nearby Gaussian time, $q^2$ and its gradient vanish at the point. Thus $DH[X_{q^2}]=0$ there by (1). Differentiating this identity in Gaussian time gives

```math
 0=D^2H[X_1,X_{q^2}]
 +DH[2q^2 A,\ (D_h\mathrm{Hess}_h q^2)[2K]+q^2 Z].
```

Subtract this equality from $H''(0)=D^2H[X_q,X_q]+DH[y''(0)]$. The unknown $Z$ cancels, including **every spatial derivative** of that term. Polarization now expresses all six components of $S$ by a smooth function of $y$ and its spatial derivatives and at most the order $r$ spatial jet of $A$. The dependence on $A$ is polynomial of degree at most two. In particular an order $N$ jet of $S$ is determined by an order $N+r$ jet of $A$ at fixed $y$.

## 3 · How pressure freedom eliminates hidden constraints

Write $D_m=\binom{m+3}{3}$ for the number of scalar spatial Taylor coefficients through order $m$. Suppose at fixed $y$ all admitted $A$ satisfy even one scalar differential identity of order $m\le r$ affine in the derivatives of order $m$, with some nonzero leading coefficient determined by $y$ alone. Lower terms may be nonlinear smooth functions of the lower derivatives of $A$. Then the possible pressure jets have empty interior.

To prove this, take every spatial derivative of the identity through order $N$ at a point of nonzero symbol. At each derivative order $l$ the leading rows are independent. The rows are the products of the original nonzero vector of homogeneous symbol polynomials by the degree $l$ monomials. A linear relation would multiply a nonzero component by a polynomial to give zero. The ranks add because successively higher orders introduce successively higher derivatives of $A$. The result is $D_N$ independent equations. For $m=0$ the hypothesis means an affine relation on $A$ itself.

The solutions for the acceleration jets thus lie in a smooth submanifold of dimension at most $6D_{N+r}-D_N$. Equivalently solve for the leading variables successively by full row rank. Its image in pressure jets under section 2 cannot have interior in dimension $6D_N$ since

$$
 \frac{D_{N+r}}{D_N}\le (1+1/20)^3<7/6 .
$$

For example, cover the parameter charts by countably many compact cubes where the smooth map is Lipschitz. A mesh of size $\delta$ in each lower-dimensional cube covers its image by balls of radius $O(\delta)$ whose total $6D_N$-volume tends to zero. The same reasoning applies when holding $J$ fixed. Every identity used below is valid as a spatial identity near the marked point. If a top coefficient were nonzero somewhere, the argument applies there. Remove the highest coefficients successively if necessary.

For $r=3$ there are 238,266 entries of a pressure jet through order 60. Even a single scalar relation of the displayed type lowers the maximum parameter count to 234,849. No independence is assumed for the acceleration data themselves.

### Differentiating identities without prescribing arbitrary geometric data

If any smooth spatial expression $\Psi(y)$ of order at most $r$ vanishes on admitted inputs, its Gaussian time derivative satisfies

$$
 D_h\Psi[2K]+D_K\Psi[A]=0 .
$$

This is linear in the spatial jet of $A$, with coefficients fixed by $y$. Section 3 forces the whole linear operator $D_K\Psi$ to vanish. It also gives $D_h\Psi[2K]=0$. These are new identities of order at most $r$ on the admitted data. Apply the first conclusion to the second identity and the second conclusion to $D_K\Psi[V]=0$ for fixed $V$. One obtains

$$
 D_KD_h\Psi[V,2K]+D_h\Psi[2V]=0,\qquad D_hD_K\Psi[2K,V]=0.
$$

Commuting the mixed derivatives proves $D_h\Psi=0$. This works for individual coordinate components and with fixed spatial test fields. At each application the expression has order at most $r$ since it involves partial derivatives on the same finite jet space and input variations of at most that order. Repetition is allowed. The conclusion is about derivatives at actual inputs. It does not assert that arbitrary perturbations are actual solutions.

## 4 · First reduction of the energy rule

Apply (1) at a point with $q=dq=0$. It gives a scalar relation affine in $A$ with linear part $D_KH[qA]$. Section 3 forces this operator to vanish for **every** such $q$. To apply the spatial argument, choose a coordinate polynomial centred at the evaluation point with specified Taylor coefficients. Use the translated polynomial at each nearby point. This gives an identity with smooth spatial coefficients which can be differentiated across the patch.

Every variation of $K$ vanishing through first order is a sum of fields $qV$ with $q=dq=0$ there. This follows by taking the polynomial terms through order $r$, because the differential only uses those terms. Hence $D_K H$ uses at most first derivatives of its input. In the **fixed momentum** version the reduction is stronger. At fixed $y,J$, equation (1) with $q=0$ and arbitrary gradient is again an affine identity in $A$ with that same linear part. Thus $D_KH$ uses only the value. Immediately the right side of

```math
 2J\cdot\xi = D_hH[2qK]+D_KH[\mathrm{Hess}_h q+qA],\qquad
 q(p)=0,\quad dq(p)=\xi, \tag{2}
```

is purely geometric because the $qA$ term drops out. This infers the same momentum rule in **all** admitted histories, even if only one subfamily at each spatial datum supplied the profile test. No conservation assumption was needed for this route.

For the **conservation** route, keep $D_KH$ of order one for now. The centred graph identity reads

```math
 D_hH[2qK]+D_KH[\mathrm{Hess}_h q]=0\quad(q=dq=0).
```

Differentiate it in $K$ along any $V$ vanishing through first order at the point. The mixed and pure second derivative terms with argument $V$ vanish by the identities just proved and the preceding differentiation argument. What remains is $D_hH[qV]=0$. Such products contain all Taylor terms of order at least four. Thus $D_hH$ has order at most three. By repeated differentiation, every higher data differential of $H$ uses at most order three in each $h$ slot and order one in each $K$ slot, on the admitted data. The coefficients that vanish on all admitted inputs have all data derivatives zero there.

## 5 · Conservation removes the remaining rate gradient

Here is the main extra step when the pressure changes are allowed to change momentum. Work in spatial coordinates normal at the marked point. Regard a symmetric spatial tensor as a column of six entries. In the following formulas a dot after a coefficient means evaluation on this six-vector, while a dot above a field denotes Gaussian time differentiation. Denote the top slots by

$$
 D_hH[L]=P^{ijk}\cdot\partial_i\partial_j\partial_k L+\text{lower terms},\qquad
 D_KH[V]=B^k\cdot\partial_k V+\text{lower terms},
$$

where $P$ is symmetric in its three derivative indices. Indices are contracted using the orthonormal frame at the event. Away from the event the corresponding expressions include inverse metric factors. Their derivatives only affect lower terms.

From (2), the second graph variation, and a Gaussian time derivative of (2), one obtains

```math
 \begin{aligned}
 \dot\rho &= B^k\cdot\partial_k A + F_0(y,A),\\
 J_i &= \tfrac12 B^i\cdot A + F_i(y),\\
 S_{ij} &= 6P^{ijk}\cdot\partial_k A+F_{ij}(y,A),\\
 \dot J_j &= 3P^{ijk}\cdot\partial_i\partial_k A
       +\tfrac12 B^j\cdot Z + L_j(y,A,\partial A).
 \end{aligned} \tag{3}
```

Here $y$ in a remainder may include spatial derivatives of $h,K$. The displayed derivative orders on $A,Z$ in the remainders are strict. The following details give the coefficients and signs.

* Equation (2) contains $\partial_i(qA)=\xi_i A$ at the point. A time derivative of the $h$ argument gives $2qA$. Applying three spatial derivatives puts exactly one on $q$ in the leading term and leaves two on $A$, giving $3P$ after division by two. Time derivatives of the coefficients use at most $\partial A$ by the slot bounds. Time differentiation of the spatial gradient or the Hessian of $q$ contributes only known spatial fields.
* In the second graph derivative, $q^2 Z$ drops out because its value and first spatial derivatives vanish. The term $2q^2 A$ in the metric variation gives $12P^{ijk}\xi_i\xi_j\cdot\partial_k A$ from three derivatives, before division by two. The quadratic term $D^2H[X_q,X_q]$ sees $A$ only through the first derivative of $qA$, which here contains no derivative of $A$.
* For $\dot\rho$ the time derivative of the data is $(2K,A)$. All derivatives $\partial A$ have therefore been displayed.

Conservation in these conventions reads

```math
 \dot\rho-D^iJ_i+\rho\,\mathrm{tr}_h K+K^{ij}S_{ij}=0,\qquad
 \dot J_j-D^iS_{ij}+(\mathrm{tr}_h K)J_j=0 .
```

Insert (3) into the first equation. It is affine in first spatial derivatives of $A$. Section 3 therefore forces

$$
 \tfrac12 B^k+6K_{ij}P^{ijk}=0 . \tag{4}
$$

The second conservation equation has an unknown $Z$. A third graph tilt handles precisely this term. In that tilt,

$$
 12P^{ijk}\xi_i\xi_j\xi_k\cdot Z = L(y,A,\partial A,\xi) . \tag{5}
$$

To see this, use a linear $q$ in the centred coordinates. The third derivative of the graph metric is $2q^3 Z$. Its third spatial derivatives supply the left side. In the third derivative of the graph rate, all terms containing $Z$ or higher time derivatives vanish through first spatial order. The graph formula in section 2 shows that these have factors $q^3$ or at least $q^2$. In the quadratic chain-rule term, the first derivative of $q^2 Z$ vanishes and at most the first derivative of $A$ survives from $q^2 A$ in the metric slot. The cubic chain-rule term only uses $X_q$. Finally the tensor formula on the left of (1) gives $H'''(0)=12|\xi|^2J\cdot\xi$. This proves (5) with no hidden $\partial^2 A$ or $Z$ in its remainder. Polarization determines every $P^{ijk}\cdot Z$ to the same order.

By (4) this determines $B^j\cdot Z$ to that order too. The second conservation equation becomes

$$
 -3 P^{ijk}\cdot\partial_i\partial_k A+\widetilde L_j(y,A,\partial A)=0 .
$$

The coefficient is $3-6$ from the last two lines of (3). If any component of $P$ survived, symmetry in $i,k$ would give a nonzero second-order symbol for some $j$. Section 3 excludes this. Hence $P=0$ and then $B=0$. The inferred momentum rule (2) now follows also in the conservation case.

This reasoning did not set $K=0$, choose a freely falling slice for the whole patch, or assume freedom to vary the third time derivative. The [code](energy.py) tests these coefficients by differentiating ordinary polynomials at the origin on the ten symmetric third derivative slots for a representative acceleration component. The same calculation applies separately to each of the six components.

## 6 · From the inferred rule to the equation

This last part reuses the curvature argument of R233, *When the geometry of a slice fixes its matter flux*, sections 3–6. The steps are included here so the dependencies can be checked without assuming the R233 conclusion.

Now $D_KH$ has order zero. Repeat the centred graph argument in section 4 using $V$ vanishing only in value. The products $qV$ span all terms of order at least three. Hence $D_hH$ has order at most two. The differentiation argument of section 3 applies to the resulting identities.

Choose an orthonormal spatial frame $e_i$ and include rotations of it as independent variables. Write $D_i=e_j\wedge e_k$ for cyclic $i,j,k$, and $C_{ij}=R(D_i,D_j)$ for the spatial block of curvature viewed as a symmetric form on bivectors. Here $`R^a{}_{bcd}=\partial_c\Gamma^a_{db}-\partial_d\Gamma^a_{cb}+\cdots`$. Gauss gives $C$ from $h$ through order two and the value of $K$, with $`G(n,n)=-\mathrm{tr}\,C`$.

The differential of the energy factors as $`DH=\Lambda\, DC`$ for a linear functional $\Lambda$ on symmetric three by three matrices. Indeed, on $\ker DC$ first remove the changes in the frame, point metric and first derivatives of $h$ by spatial coordinate changes. Their first two derivatives set the frame and connection arbitrarily. Next remove the change of $K(p)$ by a graph with $q=dq=0$ and specified Hessian. This leaves the frame, tangent plane, $H$ and $C$ unchanged at the point. Of the remaining 36 second spatial derivatives of $h$, the curvature map has rank six. The normal-coordinate metric quadratic terms realize any spatial curvature, or use the spatial principal formula

```math
 2\,\delta R^h_{ijkl}=\delta h_{il,jk}+\delta h_{jk,il}
 -\delta h_{ik,jl}-\delta h_{jl,ik}.
```

The 30-dimensional kernel consists of the cubic spatial coordinate changes. They inject since the first derivative of the Christoffel symbols recovers the third derivatives of the coordinate change. These directions also leave $H$ fixed. Higher spatial derivatives are already invisible. This proves the factorization and surjectivity of $DC$.

Choose a smooth right inverse to $DC$ using six independent quadratic metric variations. It gives a smooth extension of $\Lambda$. Differentiate the factorization using section 3. Symmetry of second derivatives implies
$(D\Lambda[V])(DC[W])=(D\Lambda[W])(DC[V])$.
Thus $D\Lambda$ annihilates $\ker DC$. Repeat with the same right inverse to obtain symmetric forms $M,L$ with
$D\Lambda[V]=M(DC[V],\cdot)$ and $DM[V]=L(DC[V],\cdot,\cdot)$.
These are all derivatives on the finite spatial jet space, with the frame varied freely.

At a fixed event boost the normal and $e_1$ by rapidity $s$ using nearby graph slices. Differentiation in $s$ gives

$$
 4H'=H'''=\Lambda(C''')+3M(C',C'')+L(C',C',C').
$$

The first equality holds for the quadratic form of any fixed $T$ on the boosted normal $\cosh(s)n+\sinh(s)e_1$. In the spatial bivectors $D_1$ stays fixed and the other two become
$\cosh(s)D_i+\sinh(s)F_i$ with $F_2=e_3\wedge n$, $F_3=n\wedge e_2$. Thus at zero $C'$ and $C'''$ depend only on the mixed curvature block, fixed by Codazzi from $y$. Only $C''$ involves the electric block $`R_{0i0j}=A_{ij}-K_{ik}K^k{}_j`$, through twice its restriction to the transverse plane in the rotated basis $F_2,F_3$. Since $H'=\Lambda(C')$, the boost identity is affine in the value of $A$. By section 3 its linear coefficient must vanish. Therefore $M(C',V)=0$ for all symmetric $V$ supported in the transverse plane.

Vary the first spatial derivatives of $K$ in this last spatial identity, holding its value fixed. Then $\delta C=0$, so $\delta M=0$. The mixed curvature $Q_{ij}=R(n\wedge e_i,D_j)$ varies through all trace-free matrices. The map in Codazzi $R_{0ijk}=D_jK_{ik}-D_kK_{ij}$ has a ten-dimensional kernel of totally symmetric three-tensors in 18 variables, and the trace vanishes by Bianchi. Here $D_j$ in the coordinate formula denotes covariant differentiation. In $C'$ the $22,23,33$ entries are $-2Q_{32},Q_{22}-Q_{33},2Q_{23}$. The other distinct entries are $0,-Q_{31},Q_{21}$. Hence $\delta C'$ can be any symmetric matrix on the transverse plane alone. Differentiation proves $M$ vanishes on pairs of such matrices. The boost axis was arbitrary. Every pair of vectors lies in a common plane, so $M(vv^\top,ww^\top)=0$ for all $v,w$. Rank-one matrices span, and $M=0$.

Thus $D\Lambda=0$. Frame invariance then gives $`\Lambda=-a\,\mathrm{tr}`$, and the differential of $b=H-\Lambda(C)$ also vanishes. These constants persist along smooth paths of admitted data and identifications of identical germs. They need not agree between disconnected sectors. The equality $T(n,n)=aG(n,n)+b$ on an open set of normals implies $T=aG+b g$ by homogeneity and polarization. Pressure freedom rules out $a=0$.

## 7 · Are these many pressure derivatives consistent?

The positive ten-stream analytic example of R233 section 7 supplies arbitrary finite pressure jets too. This section alone uses Einstein histories as an **example**. Use analytic slices and test fields in this example. For $T=G$, set $h=I,K=h$ on the initial slice. The constraints give $\rho=3,J=0$. Choose ten timelike initial velocities $(1,v)$ with

```math
 v=0,\quad \pm e_i/4,\quad (e_i+e_j)/4\quad(i<j).
```

Give these respective weights $3/16$ times $1$, $1$ on each positive axis, $3$ on each negative axis and $1$ on each pair. They sum to 3 with vanishing momentum. Their ten columns $(1,v,vv^\top)$, counting the six symmetric entries once, form an invertible matrix. A quadratic polynomial vanishing at these points has vanishing constant, then linear and diagonal quadratic, then mixed coefficients.

At a nearby slice with the same streams, the ten stress columns remain invertible and the weights positive. Solve pointwise for the weights holding $\rho,J$ fixed and prescribing a small analytic change of the stress. A polynomial Taylor change of any finite order suffices. The patch may shrink to maintain positivity. The unchanged constraints allow the same $h,K$. This also works on each newly prepared slice.

For local existence, evolve each velocity geodesically and its weight by the continuity equation. The spatial Einstein equations solve for $A$ by the invertible linear part $`X\mapsto X-h\,\mathrm{tr}_h X`$. Adjoin the spatial first derivatives of $h$ and evolve them by $2\partial_i K$. The resulting analytic system is in first-order normal form since the stream time components are positive. The [Cauchy–Kovalevskaya theorem](https://amj.math.stonybrook.edu/html-articles/Files-2015-2024/16-50/) gives local solutions. The four normal residuals satisfy a homogeneous first-order evolution system by Bianchi and conservation of each stream, and remain zero by analytic uniqueness. This illustrates consistency in the analytic version, whose energy rule has finite order. It supplies no laboratory procedure for these preparations.

## 8 · Where the inference fails if both safeguards are dropped

Allow arbitrary smooth local metrics and define a symmetric source in fixed units by

```math
 T=G+c\,Gg^{-1}G,\qquad c=1/10 .
```

This mathematical control lacks material conservation. In a spatial orthonormal frame let $t=G_{00}$, $v_i=G_{0i}$ and $W_{ij}=G_{ij}$. Then

$$
 \rho=t+c(t^2-|v|^2),\quad
 J=(I+c(tI-W))v,\quad
 S=W+c(vv^\top-W^2).
$$

Both $t$ and $v$ are geometric from Gauss and Codazzi. The scalar readout therefore exists in every frame. At fixed $h,K$ the spatial block $W$ can be prescribed freely through $A$ by the invertible linear part of section 7. Near $W=I/2$ the map $W\mapsto S$ is also locally invertible, since its derivative in a diagonal frame multiplies entry $ij$ by $1-c(W_{ii}+W_{jj})$. Restrict to the open region of invertibility. All pressure jets are locally available by pointwise inversion followed by extending $h(\tau)=h+2\tau K+\tau^2 A$. Nearby changes of slice preserve this local property.

For $h=I,\ K=(1+x^1/16)I$ on the initial patch, the origin has $t=3$, $v=(-1/8,0,0)$. Keeping $W_{22}=W_{33}=1/2$ and off-diagonal entries zero, the following two preparations in that region have different momenta.

| $W_{11}$ | $\rho$ | $J_1$ |
|---:|---:|---:|
| $1/2$ | $499/128$ | $-5/32$ |
| $1$ | $499/128$ | $-3/20$ |

For a direct conservation failure, take a flat expanding metric with scale factor $\tau^{2/3}$. Its Einstein tensor has $t=4/(3\tau^2)$, $v=W=0$. The energy divergence at $\tau=1$ is $\dot t(1+2ct)+2(t+ct^2)=-16/45$. Thus pressure freedom and a scalar rule alone do not imply the missing flux or Einstein form. Neither of the two stronger alternatives in section 1 holds for this entire class.

## 9 · What remains

The two routes trade the geometric momentum law for extra information about which stress profiles are physically possible. Conservation by itself was never claimed to supply those profiles. The scalar rule also remains a physical postulate. We have no derivation here of that postulate, the dimension, the matter content or the constants from observer limitations.

A concrete next test is to remove the high-order pressure preparation in section 1, retaining only six independent pressure differences at each admitted spatial germ. The dimension argument in section 3 would no longer apply. A successful replacement must exclude hidden constraints on the spatial derivatives of the metric acceleration, or exhibit a conserved counterexample exploiting such constraints.

The calculations in [energy.py](energy.py) check selected algebraic steps and the counterexample. The general proof is analytical and requires independent review. No experimental confirmation or Lean verification of this argument is claimed.
