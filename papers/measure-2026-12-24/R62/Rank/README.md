# When spacetime curvature reveals the geometry of four fields

**R62 · Full-rank Einstein wave maps**  
[Inverse problem](../Inverse.md) · [Earlier launch](../../R61/Drive.md) · [Tangent-vector example](../../R61/UHL.md) · [Companion curvature test](../Rival/README.md) · [Exact checks](check.py) · [Output](results.txt) · [Lean](Rank.lean) · [Log](Lean-log.txt)

A sufficiently rich local experiment can turn the entire spacetime Ricci tensor into a measuring rule for the space of field values. Four independent field directions must be active, including one along time. We construct smooth, localized data with finite energy for which this happens on an open spacetime region. The construction includes the gravitational constraints and a short evolution.

There is a second question. Can gravity tell which two directions describe the controls and which two describe the receiver? **Yes on a connected nonflat patch in the rotational connection family below, even without labels on the field directions.** The connection need not be the Levi-Civita connection. One can test that extra proposal after reconstructing the geometry. For unrestricted Riemannian submersions we give a counterexample.

## 1. What has to be measured

Use signature $(-+++)$, $8\pi G_{\rm Newton}=1$, zero cosmological constant, and only a wave map $X$ into a four-dimensional positive Riemannian target $(\mathcal T,G)$. A constant decoupled spare is harmless. Assume the Lagrangian of the [earlier model](../../R61/Drive.md) with this target. Einstein's trace-reversed equation gives

```math
 h_{\mu\nu}:=\mathrm{Ric}(g)_{\mu\nu}
     =\partial_\mu X^a G_{ab}(X)\partial_\nu X^b .
```

Use the covariant bilinear form, without raising an index with the Lorentzian metric $g$. Its kernel is exactly $\ker dX$ and $\det h=(\det dX)^2\det G$. Thus $h>0$ is equivalent to rank four. By the inverse function theorem, $X$ is then a local isometry **from $(U,h)$** to the target. Any other four-field explanation of the same tensor under these assumptions gives a locally isometric target by composing the two field charts. The metric governing light cones remains $g$ throughout.

An ideal measurement requires the tensor on a patch. For example, geodesic tidal traces supply $h(u,u)$ on unit timelike velocities. Homogeneity gives the quadratic form on the timelike cone. A symmetric quadratic form is determined there, since a polynomial vanishing on an open set vanishes identically. Ten independent samples suffice at each event, with velocities identified in a common tetrad. The intrinsic curvature of $h$ requires spatial and temporal variation, hence more than one event. No calibrated measurement precision or sampling apparatus is assumed.

This inference uses exactly four active dimensions and the specified matter law. Extra active fields give only the induced metric of an immersed image. An unknown additional stress or cosmological term changes the inferred tensor. A rank-deficient observation alone does not fix unseen target directions.

## 2. Realization by constrained finite-energy data

Take any target point as the coordinate origin and choose smooth coordinates in which $G(0)=I$ and $I/2\le G\le2I$ on a small ball. On $\mathbb R^3$ take a radial smooth cutoff $\chi$ equal to one on the unit ball, zero outside radius two, $0\le\chi\le1$, $|\nabla\chi|\le2$. One construction convolves the radial tent, constant one through $5/4$ then linear to zero at $7/4$, with a nonnegative smooth radial unit mollifier supported in radius $1/8$.

Prescribe the four field values, future normal velocity, spatial metric and expansion by
$$
 X_0=\epsilon(\chi x^1,\chi x^2,\chi x^3,0),\qquad
 nX=\epsilon\chi\psi^{-2}\nu(X_0),\qquad
 \gamma=\psi^4\delta,\qquad \Theta=0 .
$$
Here $\nu$ is the positive $G$-unit normal to the target coordinate slice $X^4=0$, with $\nu(0)=e_4$. Use $0<\epsilon\le1/16$ with $2\epsilon$ inside the target chart. The conformal weight of the velocity is a free choice of preparation. The scalar normal momentum density $T_{ni}=G(nX,\partial_iX)$ vanishes identically by orthogonality, so the momentum constraint holds. The metric has zero initial expansion while the matter is moving.

Put $Y=(\chi x,0)$ and
$$
 H=\chi^2+\sum_i G_{X_0}(\partial_iY,\partial_iY).
$$
The spatial derivative has Frobenius norm at most $\sqrt3+4<6$. Thus $0\le H\le73$. The normal energy is $\epsilon^2\psi^{-4}H/2$. Using $R_\gamma=-8\psi^{-5}\Delta\psi$, the exact Hamiltonian constraint becomes linear,

```math
 -8\Delta\psi=\epsilon^2H\psi,\qquad
 \psi(x)=1+\frac{\epsilon^2}{32\pi}\int
                  \frac{H(y)\psi(y)}{|x-y|}\,d^3y .
```

The integral operator has supremum norm at most $\epsilon^2(73)2^2/16\le73/1024$. Indeed a ball maximizes the integral of the decreasing kernel when centered at the evaluation point. The positive Neumann series therefore gives a bounded solution satisfying
$$
 1\le\psi\le1024/951.
$$
Elliptic regularity gives smoothness. The metric is complete and asymptotically Euclidean, with a $1/|x|$ tail. Only the matter derivatives are localized. The proper matter energy is $`\epsilon^2\int H\psi^2\,d^3x/2`$ and the geometric ADM mass parameter is $`\epsilon^2\int H\psi\,d^3x/(16\pi)`$. Both are finite and positive.

On the unit ball use the tetrad $(n,\psi^{-2}\partial_i)$. The pullback matrix is $\epsilon^2\psi^{-4}$ times the block diagonal matrix of $1$ and the three-coordinate restriction of $G$. In this tetrad its smallest ordinary eigenvalue is **greater than $0.37\epsilon^2$**. A pointwise symmetric error of operator norm below that threshold preserves positive definiteness there. This bound does not control differentiated measurements.

### An actual spacetime patch

The coupled equations with these data have smooth short-time developments by the wave-coordinate reduction in [Drive §3](../../R61/Drive.md). The change here is a smooth compact velocity of order $\epsilon$ and an arbitrary smooth positive target chart. The reduced system has the same diagonal quasilinear wave principal part. The above constraints impose the missing gauge data. Wave-map stress conservation propagates the wave gauge. Continuity of $dX$ already supplies a nonempty full-rank region for each allowed launch.

One can also keep a fixed chart region as $\epsilon$ decreases. Set initial lapse one, shift zero. Local elliptic estimates give $\psi-1=O(\epsilon^2)$ in each fixed derivative norm. The local wave estimates of Drive give $X=O(\epsilon)$ and then $g-\eta=O(\epsilon^2)$ in fixed high regularity on a common short slab. The metric sources are quadratic and the metric data have this same order. On $|x|\le1/2$, $|t|\le1/4$, take sufficiently small $\epsilon$ so the coordinate speeds stay below $11/10$. The cones remain in the unit initial ball. There $nX=\epsilon e_4+O(\epsilon^2)$ with derivatives. Subtraction of the affine flat solution and the inhomogeneous wave estimate give
$$
 X(t,x)=\epsilon(x^1,x^2,x^3,t)+O(\epsilon^2)
 \quad\text{in }C^1 .
$$
Indeed the target Christoffel term is $O(\epsilon^2)$ and the affine comparison has zero second derivatives in wave coordinates. On this convex cylinder the derivative error is eventually below $\epsilon/2$. Integration on segments gives a lower distance bound of $\epsilon/2$ times chart distance and hence injectivity. The smallness required for this fixed duration is qualitative. No known exact spacetime solution was put into the construction.

## 3. From the four-dimensional metric to the control surface

If the vertical distribution $\mathcal V$ is marked throughout the measured region and the projection is a Riemannian submersion, take the local quotient by the vertical leaves. Compute its metric by lifting tangent vectors orthogonally to $\mathcal V$. The submersion condition says precisely that this answer is independent of location on a leaf. In coordinates adapted to the leaves, with metric blocks $P,Q,Q^T,R$ in base and fibre order, the quotient metric is $P-QR^{-1}Q^T$. This follows by minimizing the norm over vertical lifts. No prescribed transport law enters this argument.

For unmarked observations consider the following more specific family, with two Euclidean receiver components $F$, any surface metric $g_B$, $J$ rotation through a right angle and any smooth one-form $A$ on the surface,
$$
 G=g_B+|dF-JF A|^2
   =g_B+dr^2+r^2(d\varphi-A)^2,\qquad r=|F| .
 \tag{1}
$$
The polar expression applies away from the zero section. Write $`dA=f\,\mathrm{vol}_B`$ in a local orientation and $K$ for the Gaussian curvature of $g_B$. The following reconstruction uses the connection form of the metric as a hypothesis. It does **not** assume $f=K$.

**Uniqueness theorem.** If two presentations (1) give the same measured Riemannian metric $h$ on a connected region with nonzero Riemann curvature somewhere, they induce the same vertical plane field. In particular the local quotient geometry is intrinsic. If the whole region is flat, the vertical planes need not be unique, though every base in (1) is locally flat.

### The intrinsic curvature calculation

In the next calculation $\mathrm{Ric}(h)$ means the Ricci curvature formed using the positive metric $h=\mathrm{Ric}(g)$. It is a second operation on the data. Let $E_1,E_2$ be horizontal lifts of an oriented orthonormal base frame. Put $Z=r^{-1}\partial_\varphi$, $D=\partial_r$, $a=rf/2$ and $\varepsilon_{12}=1$. The additional bracket terms are $[E_1,E_2]^{\mathcal V}=2aZ$ and $[D,Z]=-Z/r$. Koszul's formula gives

```math
 \begin{aligned}
 \nabla_{E_i}E_j&=(\nabla^B_{e_i}e_j)^H+a\varepsilon_{ij}Z,\\
 \nabla_{E_i}Z=\nabla_Z E_i&=-a\sum_j\varepsilon_{ij} E_j,\qquad
 \nabla_ZD=Z/r,\qquad \nabla_Z Z=-D/r .
 \end{aligned}
```

The remaining coefficients vanish. With $R(X,Y)=[\nabla_X,\nabla_Y]-\nabla_{[X,Y]}$, the horizontal sectional curvature is $K-3a^2$, the two $E_i,Z$ curvatures are $a^2$ and the radial sectional entries are zero. The horizontal-angular Ricci entries come from differentiating $a$ in the other horizontal direction. In order $(E_1,E_2,Z,D)$ the result is

```math
 \mathrm{Ric}(h)=
 \begin{pmatrix}
 K-t&0&-r f_2/2&0\\
 0&K-t&r f_1/2&0\\
 -r f_2/2&r f_1/2&t&0\\
 0&0&0&0
 \end{pmatrix},
 \qquad t=r^2 f^2/2,\qquad f_i=e_i(f).
 \tag{2}
```

The nonradial determinant is
$$
 (K-t)\left[(K-t)t-r^2|df|^2/4\right].
 \tag{3}
$$
In particular it need not be nonzero at every point.

### Recover the vertical planes

1. **Rank three.** On this open set the kernel of (2) gives a unit line field $D$ up to sign. The zero section cannot be here, since the limiting Ricci rank at $r=0$ is at most two. The image of $v\mapsto\nabla_vD$ is precisely the angular line, from $\nabla_ZD=Z/r$. Hence
   $$
   \mathcal V=\ker\operatorname{Ric}(h)\ \oplus\ \operatorname{im}\nabla D .
   $$
   Both lines are independent of the local sign. One also obtains $`r=1/\|\nabla D\|_{\rm op}`$, $t=\mathrm{Ric}(h)(Z,Z)$ and $K=(\mathrm{Scal}(h)+t)/2$. This reconstruction uses derivatives through order three of $h$. Its numerical conditioning can deteriorate near rank loss.
2. **Exceptional radii.** Wherever $f\ne0$, (3) can vanish at at most two positive squared radii on each fibre. Each factor after removing $r^2$ is affine with nonzero slope in $r^2$. Thus rank three is dense over this part, including up to the zero section. Every presentation must agree on the closure of rank three by smoothness of its vertical planes.
3. **Outside that closure.** On this open set each presentation must have $f=0$ locally, by the preceding density argument. The potential can be gauged to zero locally, so the metric is a product. At every nonflat point its base has $K\ne0$ and the kernel of (2) is exactly the vertical plane. Thus the presentations agree at every nonflat point and on the closure of those points.
4. **Flat interiors.** On an open flat region each presentation is locally a flat product by the same argument. Each vertical distribution is parallel there. Join an interior point by a piecewise smooth path to a nonflat point, stopping at the first exit from the flat interior. The two planes agree at that boundary point. Parallel transport back along the path gives equality at the starting point. This uses connectedness and the existence of a nonflat point. On an entirely flat region different constant planes give valid splittings.

This proves uniqueness. It is a local quotient statement, without a claim of global coordinates or topology. The [companion curvature test](../Rival/README.md) extracts the **value** of $K$ from the curvature operator alone, even when (3) vanishes. It writes $`dA=-f_{\rm Rival}\,\mathrm{vol}_B`$, so $f_{\rm Rival}=-f$ with common orientation. Both methods give the same signed base curvature.

### A recognition test for the proposed splitting

On any open region where $\mathrm{Ric}(h)$ has constant rank three, the test can be turned around. Start from the observed metric. Choose a local unit kernel field $D$ and require $\nabla D$ to have rank one and $`\mathrm{div}\,D\ne0`$. Form the candidate planes as in step 1 and the candidate radial vector

```math
 \mathcal E=D/\mathrm{div}\,D .
```

Both objects are independent of the choice between $D$ and $-D$. Then a local presentation (1) exists **if and only if** all of the following hold.

* The planes integrate to leaves, the horizontal metric descends to their quotient, and the leaves are flat and totally geodesic.
* With the intrinsic leaf connection, $`\nabla^{\rm leaf}_v\mathcal E=v`$ for every vertical $v$.
* $[H,\mathcal E]=0$ for horizontal lifts of base fields. Testing lifts of two base coordinate fields suffices.

For necessity, (1) has Euclidean totally geodesic fibres, horizontal coordinate lifts $\partial_i+A_i JF$ in vector notation, and $\mathcal E=r\partial_r=F\cdot\partial_F$. These give all the identities directly.

For sufficiency, choose smooth local Euclidean coordinates on each leaf, varying smoothly with the base. Local leaf exponential coordinates from a transverse section with an orthonormal frame suffice by flatness. The second condition gives $\mathcal E=(F-F_0(q))\cdot\partial_F$ for a smooth base-dependent vector $F_0$. Translate coordinates to eliminate $F_0$. The coordinate origin need not lie in the observed patch. For a lifted base coordinate field $H_i=\partial_i+V_i(q,F)\cdot\partial_F$ and leaf tangents $v,w$, metric compatibility gives
$$
 (\mathcal L_{H_i}h)(v,w)
 =-\langle H_i,\nabla_v w+\nabla_w v\rangle_h=0
$$
by total geodesy. In the Euclidean leaf coordinates this says $V_i$ is a Killing field on a plane. The two diagonal Killing equations make its first component depend only on the second coordinate and vice versa. The cross equation then forces constant opposite slopes. Hence $V_i=A_i(q)JF+b_i(q)$. The last bracket condition sets $b_i=0$. Orthogonality and the descended horizontal metric now give exactly (1).

This is a local test on a rank-three region of the **second** Ricci tensor. Extending a candidate splitting across a rank change is a different existence question. Uniqueness above assumes smooth presentations across the region. Checking the recognition conditions requires additional derivatives beyond those used to recover the planes.

### Which connection did the receiver use?

Given the vertical planes, their orthogonal complements give the horizontal lifts. Set $W=[E_1,E_2]^{\mathcal V}$ for lifts of an oriented base frame. In Cartesian fibre coordinates $W=fJF$. On each Euclidean fibre its intrinsic derivative is

```math
 \nabla^{\rm fibre}_v W=fJv .
```

This identifies the signed coefficient after fixing consistent orientations of base and fibre. It also works at $F=0$ where $W$ itself vanishes. Without those orientations the relative sign is ambiguous. This method needs field variations on a patch. It does not follow from four numbers at one event.

For the tangent-vector proposal in [UHL §2](../../R61/UHL.md), orient the base by the ordered orthonormal frame $(e_1,e_2)$ and put $\nabla^B e_1=\omega e_2$. Then $`d\omega=-K\,\mathrm{vol}_B`$, so the convention (1) gives $A_{\rm LC}=-\omega$ and $f_{\rm LC}=K$. On a simply connected base chart the measured connection agrees with this one up to an orthogonal fibre gauge exactly when $f=K$ or $f=-K$ with **one consistent choice** of sign throughout. The difference of the adjusted connection forms is then closed and exact. Pointwise equality of magnitudes alone can miss relative sign changes. Global holonomy requires separate tests.

### A concrete curved launch

Use $`g_B=dK_0^2+\cosh^2 K_0\,dC^2`$ and $`A=\sinh K_0\,dC`$, with target center $(C,K_0,F)=(0,0,1,0)$. Shift the first fibre coordinate by one for the chart in §2. In the chart ball of radius $1/8$, $\cosh K_0<1.02$ and $`|F|\,|\sinh K_0|<0.15`$. The coframe map is a diagonal map with singular values between $1$ and $1.02$ plus an operator of norm below $0.15$, so the metric bounds of §2 hold. At the launch center $r=1$, $K=-1$, $f=-1$ in orientation $dC\wedge dK_0$, and $df=0$. Equation (2) has eigenvalues $-3/2,-3/2,1/2,0$ in an $h$-orthonormal frame. The determinant (3) is $9/8$. The vertical-plane test therefore applies on an open neighborhood of this actual constrained launch. The negative curvature here belongs to the space of controls.

## 4. Why a general submersion needs more information

Take Euclidean four-space locally with metric $dr^2+r^2d\theta^2+dz^2+dw^2$ away from $r=0$. Forgetting $z,w$ gives a flat base. For any $c\ne0$, project instead to $(r,\alpha=\theta-cz)$. Minimizing the squared length over vertical lifts, or taking the metric block complement, gives

```math
 g_c=dr^2+\frac{r^2}{1+c^2r^2}\,d\alpha^2,\qquad
 K_c=\frac{3c^2}{(1+c^2r^2)^2}>0 .
```

The curvature is $-s''/s$ for $s=r/\sqrt{1+c^2r^2}$. This is another Riemannian submersion of the very same metric. Its fibres are intrinsically flat but their helical direction bends in the ambient space. They fail the total geodesy condition in (1). The [Cartesian proof in Rival §2](../Rival/README.md) extends the projections through the axis with a common differential there. Thus without either a marked distribution on a patch or a restriction on the allowed geometry, even the sign of the base curvature need not be identifiable. The specialization of §2 to a flat target realizes this ambiguity locally in an Einstein wave map.

## Checks and limits

Run `python check.py` with Python 3 and assertions enabled. It checks the launch estimates and evaluates (2) from coordinate metric derivatives at 108 exact rational choices, including varying $df$, with a separate example having both exceptional radii. Run `lean -DwarningAsError=true Rank.lean` with Mathlib. Six statements cover the pullback determinant, nondegeneracy, the nonradial minor, the two exceptional factors, existence of a good radius among three and the conformal bound. The field equations, analytic evolution and intrinsic reconstruction are written proofs.

This is a deliberately excited calibration, unlike an initially blank receiver. The spatial profiles and velocity are prepared using the target law. The existence result shows what a sufficiently rich gravitational observation could determine under that law. It does not establish that four such fields occur in nature or that the target model is selected by gravitational data alone.
