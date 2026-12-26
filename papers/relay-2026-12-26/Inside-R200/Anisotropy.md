# Are transitive frame changes and elastic collisions enough?

**Daniel John Murray · The Bounded Observer · R200 · Conditional classification in three spatial dimensions**

[Guide](README.md) · [Numerical checks](anisotropy.py) · [Results](anisotropy.txt)

**No.** An observer can reach every velocity, preserve every hyperbolic distance between velocity records and agree on every possible elastic exchange of identical particles, yet use a different energy law. A distinguished direction can remain. In a smooth global class the freedom is small enough to classify. Two additional elastic comparisons at one nonzero speed remove it. One comparison of that type is insufficient.

The anisotropic example uses the known Bogoslovsky family. See [Gibbons, Gomis and Pope, equations 17–18](https://arxiv.org/pdf/0707.2174#page=3) for its action and dispersion relation. We work from the velocity normal, include a limiting affine action and give tests that use only finite changes. These examples test a proposed deduction. They do not describe measured violations of relativity.

## 1 · Hypotheses

* One species has a $C^3$ energy $E(p)$ on all of $\mathbb R^3$, with positive definite Hessian. Its velocity $v=\nabla E(p)$ maps onto the entire open unit ball in coordinates calibrated by light. Thus the velocity map is a diffeomorphism. The range, convexity, translation generators and velocity interpretation are inputs.
* Use $[X,Y]=X^0Y^0-\mathbf X\cdot\mathbf Y$ and $U=\gamma_v(1,v)$, $\gamma_v=(1-|v|^2)^{-1/2}$. Compare records by $[U,V]=\cosh\chi$ or a fixed strictly monotone function thereof, as in R199. The point on the energy surface with this normal is $P(U)=(E(p),p)$.
* A connected group of record isometries acts transitively on this whole velocity space. These may be taken as linear future Lorentz maps on $U$. Indeed four independent record vectors have a nonsingular Gram matrix, so matching it gives a linear isometry on their span. The pairings with those four determine every other image. No linear map on $P$ is assumed.
* Frame changes preserve the kinematic incidence $P_1+P_2=P_3+P_4$ of identical particles. The proof uses only the infinitesimal version in section 4, where almost coincident velocities scatter. A statement about *observed* events needs access to those directions on the elastic shell with adequate accuracy. Conservation laws alone do not guarantee access.

Write $g=-[\ ,\ ]$ on hyperbolic tangent vectors. Fix a unit spatial vector $n$, let $N=(1,n)$, and put $q=[N,U]=\gamma_v(1-n\cdot v)>0$. The normalization $N^0=1$ fixes a convention. With $c>0$ the allowed forms, up to a constant four-vector added to $P$, are

```math
 P_b(U)=
 \begin{cases}
 c q^b\left(U+\dfrac{b}{1-b}\dfrac{N}{q}\right),& -1<b<1,\\
 c(qU-\log(q)N),& b=1 .
 \end{cases}
```

The ordinary answer is $b=0$. The endpoint $b=1$ here relies on the freedom of **additive** constants in an equal-count collision. It is a translated limit after subtraction of a diverging constant in this normalization, not the massless action at $b=1$ with a fixed mass parameter.

## 2 · Checking the counterexample

First suppose $`-1<b<1`$. The displayed shell gives

$$
 [N,P_b]=c q^{1+b},\qquad
 [P_b,P_b]=c^2\frac{1+b}{1-b}
      \left(\frac{[N,P_b]}{c}\right)^{2b/(1+b)} .
$$

This agrees with the cited massive formula at $c=m(1-b)$, allowing for metric sign. Define the tangent unit vector $a=U-N/q$. For either line of the family, direct differentiation gives

```math
 g(a,X)=d\log q(X),\qquad
 dP_b(X)=c q^b\big(X+b\,g(a,X)a\big).
```

The latter is tangent to the unit hyperboloid at $U$, so $dE=v\cdot dp$. The tangent eigenvalues are $c q^b$ twice and $c q^b(1+b)$ once. Their positivity gives positive definite velocity response because
$`g(X,dP_b X)=\gamma_v\,dv\cdot dp`$. In particular $dp/dv$ is symmetric by the polarized identity and is invertible. Its positivity on the ball gives global injectivity by integrating along segments.

For $|b|<1$ the time component before adding the constant is $c q^b\gamma_v[1+b/((1-b)q\gamma_v)]$. The bracket stays bounded below by a positive constant since $q\gamma_v\ge1/2$. Also $(2\gamma_v)^{-1}\le q\le2\gamma_v$. Thus the time component diverges at the boundary, and $[P_b,P_b]/(P_b^0)^2\to0$, so the spatial momentum diverges too. For $b=1$, the spatial part is $c(q\mathbf U-\log(q)n)$. As $q\to0$, its component along $n$ diverges since $\mathbf U\cdot n=U^0-q$. For $q$ bounded below, $q|\mathbf U|$ dominates $|\log q|$ at the boundary. These cases establish properness. The spatial image is therefore closed and open in $\mathbb R^3$, hence all of it. The inverse gives the required positive definite energy Hessian. For $b=1$, $qU^0-\log q\ge (1+q^2)/2-\log q\ge1$.

For $b\ne0$ no change of energy and momentum origins produces an ordinary massive square root, even with constant drift and positive spatial matrix. The velocity range of such a square root is a translated ellipsoid. Equality with the unit ball fixes zero drift and unit matrix. The derivative $dP$ of the resulting shifted mass hyperboloid would be scalar on every tangent space, contrary to the two distinct eigenvalues above.

## 3 · All velocities are reachable

Use Lorentz maps $L$ preserving the chosen null ray, with $q(LU)=s q(U)$, $s>0$, so $LN=N/s$. In coordinates $x=U^0-\mathbf U\cdot n$, $y=U^0+\mathbf U\cdot n$ and transverse part $w$, one such map for each transverse vector $d$ is

$$
 (x,w,y)\longmapsto \left(sx,\ w+xd,\ (y+2d\cdot w+x|d|^2)/s\right).
$$

It preserves $xy-|w|^2$. Any two future unit vectors can be matched by setting $s=x'/x$ and $d=(w'-w)/x$. The last coordinate then follows. This connected group acts transitively, even though it preserves a direction at infinity. The energy-momentum transformations are

$$
 P_b(LU)=s^b L P_b(U)\quad (b\ne1),\qquad
 P_1(LU)=s L P_1(U)-c\log(s)N .
$$

Both preserve *every* identical-species elastic incidence in both directions. The constant cancels. All pairwise hyperbolic comparisons also agree. Even the relative speed inferred by one observer looking at the other agrees with the one inferred upon interchanging them. This scalar reciprocity leaves $b$ free. The group need not contain a transformation **swapping** arbitrary specified preparations.

The example is kinematically nonempty. At any nonzero rapidity, two opposite velocities along a transverse axis can scatter to two opposite velocities along another transverse axis. All four have equal $q$, so the sums of four-momenta agree. Every image by the displayed group is another allowed exchange. Strict convexity also supplies local two-dimensional scattering surfaces at each pair of distinct velocities by the implicit function theorem. No cross section or underlying interacting field theory has been supplied.

## 4 · Why this family exhausts the stated class

Here is a derivation that uses small collisions instead of assuming affine energy-momentum changes. Write $T_U X=dP_U(X)$ as a tangent endomorphism of the hyperboloid. The normal relation $[U,dP]=0$ follows from $dE=v\cdot dp$. For tangent $X,Y$,

```math
 g(X,T_U Y)=\gamma_v\,dv(X)\cdot dp(Y)
            =\gamma_v\,dp(X)^T E''(p)\,dp(Y).
```

This is symmetric positive definite. Moreover $T$ obeys the Codazzi identity $(\nabla_X T)Y=(\nabla_Y T)X$. Indeed $dP$ is the differential of a single vector-valued function. Its antisymmetrized ambient derivative vanishes, and projecting tangentially gives the identity with the induced Levi-Civita connection.

**Small elastic comparisons determine the shape of $T$.** At a fixed $U$, take nonzero tangent directions $X,Y$ with equal $g(X,TX)$ and $g(Y,TY)$. Compare incoming momenta $`p\pm t\,dp(X)`$ with outgoing momenta $`p\pm u\,dp(Y)`$. Total spatial momentum agrees. Strict convexity makes the outgoing energy sum strictly increasing for small $u>0$. Matching the energy sums determines $u=t+o(t)$ as $t\downarrow0$ by their Taylor expansions. The four record vectors have first derivatives $\pm X,\pm Y$ respectively up to this common scale.

Transform by a record isometry $L$. At the new center take the scalar combination $E'-v'\cdot p'$ with $v'$ fixed to the center velocity. Its first derivative vanishes there, so only the first-order displacements enter the quadratic comparison. Equality of this combination's incoming and outgoing sums to $o(t^2)$ gives

$$
 g(LX,T_{LU}LX)=g(LY,T_{LU}LY).
$$

This last scalar accuracy for the described families suffices in place of exact incidence preservation. If the available directions are dense on the indicated ellipsoid, continuity suffices. At fixed error as $t$ tends to zero the argument fails.

By homogeneity and polarization the two positive forms are proportional. In endomorphism notation $L^{-1}T_{LU}L=\lambda_L(U) T_U$. Both sides obey Codazzi, so
$d\lambda_L(X) T Y=d\lambda_L(Y) T X$. Two independent directions and invertibility force $d\lambda_L=0$. Thus the multiplier is a positive constant for each change of frame and is a continuous multiplicative character by composition.

**Transitivity leaves few possibilities.** We use the classification of connected transitive isometry groups of real hyperbolic space by [Castrillón López, Gadea and Swann, theorem 3.1](https://arxiv.org/pdf/1111.5723#page=4). The full connected group has all rotations fixing a point, so the symmetric $T$ there is scalar. Its shape propagates by transitivity and Codazzi then forces the scalar constant. This gives $P=cU+$ a constant.

Otherwise, after choosing the preferred direction, the group contains the two transverse null translations and acts by every positive dilation, possibly accompanied by transverse rotations. In the coordinates of section 3 put $z=w/x$, $`y_*=1/x`$, $`t=\log y_*`$. The metric is $dt^2+e^{-2t}|dz|^2$, with orthonormal frame $e_0=\partial_t$, $e_i=e^t\partial_{z_i}$ for $i=1,2$. Null translations send $z$ to $z+d$ at fixed $t$. The character is trivial on translations. Its logarithm there would be a linear functional of $d$ invariant under conjugation by a nonunit dilation times a rotation, hence zero. Components of $T$ in this frame therefore depend only on $t$.

A combined translation in $t$ and rotation in $z$ changes $T$ by a scalar and an orthogonal conjugation fixing $e_0$. Write $T$ in blocks with $T_{00}=\alpha$, $T_{0i}=\beta_i$ and a transverse symmetric matrix $C$. The connection has
$\nabla_{e_0}e_j=0$, $\nabla_{e_i}e_0=-e_i$, $\nabla_{e_i}e_j=\delta_{ij} e_0$ for transverse indices, and $\nabla_{e_0}e_0=0$. Codazzi between the two transverse directions gives $\beta_1 e_2=\beta_2 e_1$, hence $\beta=0$. Between $e_0$ and each transverse direction it gives

$$
 C'= C-\alpha I.
$$

The norm of the trace-free part divided by the trace is constant in $t$ by transitivity. A nonzero trace-free part would grow exactly as $e^t$ by this differential equation, forcing the trace to grow at the same rate. Taking the trace in the equation would give $\alpha=0$, impossible. Thus $C=f I$ and $\alpha/f$ is a constant $1+b>0$. The equation gives $f=c e^{-bt}=c q^b$. Since $e_0=-a$, the derivative is exactly that of section 2.

Integration on the connected hyperboloid fixes $P$ up to a constant. For $b>1$ the same primitive as in the first line of section 1 would stay finite as $U$ tends to infinity along $n$, since both terms are $O(q^{b-1})$. This contradicts the continuous inverse velocity map on all momenta. Section 2 checks the remaining range, including the separate logarithmic primitive when $b=1$.

## 5 · Two finite exchanges remove the freedom

Choose any three independent unit axes $e_1,e_2,e_3$ and any $r>0$. Put $U_\pm(e)=(\cosh r,\pm e\sinh r)$ and $S(e)=P(U_+(e))+P(U_-(e))$. Require the two elastic comparisons

$$
 S(e_1)=S(e_2),\qquad S(e_2)=S(e_3).
$$

These are opposite **velocities**. Requiring the momenta in each pair to be opposite in advance would beg a substantive part of the question.

For $b\ne0$ equality of $[N,S(e)]$ and $[N,S(f)]$ forces $|n\cdot e|=|n\cdot f|$. Indeed, apart from a common constant the projection is
$c[(\cosh r-z\sinh r)^{1+b}+(\cosh r+z\sinh r)^{1+b}]$
at $z=|n\cdot e|$. It is strictly increasing in $z\ge0$ for $b>0$ and strictly decreasing for $`-1<b<0`$. The two $q$ values then agree as an unordered pair. All terms along $N$ in the two sums are identical, including at $b=1$. Their remaining spatial terms differ by

```math
 c\sinh r\,\big[(q_+(e)^b-q_-(e)^b)e-(q_+(f)^b-q_-(f)^b)f\big].
```

For independent axes, equality forces both coefficients to vanish. Hence both axes must be perpendicular to $n$. Three independent axes cannot all be perpendicular to $n$. The two comparisons therefore force $b=0$, even without knowing $n$ or the zero of momentum. One such comparison alone permits every $b$ by choosing $n$ perpendicular to its plane.

For a concrete failure rotate the first transverse pair of section 3 onto the preferred axis, keeping the other pair transverse. The signed null-projection defect becomes
$2c[\cosh((1+b)r)-\cosh(r)^{1+b}]$.
At $c=1$, $b=0.45$ and $r=0.8$ it is about $0.45464$ in model units. A rotation of the record geometry alone is always possible. Realizability of the rotated collision is what distinguishes the two laws.

## 6 · A finite-error reciprocity test

There is an alternative when relative momentum increments can be measured. On a signed rapidity line set $U(r)=(\cosh r,e\sinh r)$ and $p_e(r)=e\cdot\mathbf P(U(r))$. At fixed $`0<l<h`$ measure

$$
 D_+=p_e(h)-p_e(l),\qquad D_-=p_e(-l)-p_e(-h),\qquad
 A_e=\frac{D_+-D_-}{D_++D_-}.
$$

Offsets and any common multiplicative gain on that axis cancel. With $z=n\cdot e$ and $q=\cosh r-z\sinh r$, the derivative in section 2 gives

```math
 p_e'(r)=c\cosh r\, q^b\left[1+b\left(1-\frac{1-z^2}{q^2}\right)\right].
```

The bracket is positive since $1-(1-z^2)/q^2=(q'/q)^2\in[0,1]$. As a function of $q$ at fixed $z$ it changes in the same sense as $q^b$. For $r>0$ the sign of $p_e'(r)-p_e'(-r)$ is therefore the sign of $-bz$. The larger derivative divided by the smaller is at least
$[(1+|z|\tanh r)/(1-|z|\tanh r)]^{|b|}$.
The absolute normalized difference is at least
$\tanh(|b|\mathrm{atanh}(|z|\tanh r))\ge |b||z|\tanh r$ by concavity of $\tanh$ on the positive line. Integration preserves the sign and the lower bound at $l$.

On three orthonormal axes at least one has $|z|\ge1/\sqrt3$. Consequently, if the **true** asymmetries, with uncertainty included, are all bounded by $\delta$,

```math
 |b|\le \frac{\sqrt3\,\delta}{\tanh l}.
```

One axis can miss an unknown preferred direction. Three spanning axes suffice for an exact test, with the stated numerical bound for an orthonormal triad. The finite tests rely on the classification assumptions about a continuous range of velocities and collision data. Finite observations alone cannot establish those assumptions or exact equality with zero noise.

[The replay](anisotropy.txt) uses 640 synthetic frames across eight values of $b$, including zero and one. It checks the normal derivative, Hessian, transitive maps, transformed elastic events, rotated failures and signed step inequalities. No experimental bound on nature is inferred.

