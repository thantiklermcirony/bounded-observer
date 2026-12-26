# What changes when the observer moves through a fixed volume?

**Daniel John Murray · The Bounded Observer · R230 · Analytical draft for review**

[Overview](README.md) · [Action conventions](Action.md) · [Line and scale tests](Twist.md) · [Conserved material weights](Motion.md)

An instrument averages the energy required by a proposed gravity equation over a smooth spacetime window. Keep the window at the same events. Change the metric and the velocities by small amounts, allowing fine spatial structure. Does this quantity have a lower bound? The answer depends on which motions the experiment allows.

## 1 · Three different assumptions about motion

Use the four-dimensional metric action and inverse metric response $E_{ab}=\mathcal E_{ab}(F)$ of [Action.md](Action.md). Take $F(R,P,G,Q)$ smooth on $\mathbb R^4$. Here $R$ is scalar curvature, $P$ the oriented Pontryagin scalar, $G$ the Euler scalar and $Q=R_{ab}R^{ab}$. On a local tube take a fixed smooth nonnegative scalar $w$ of compact support with positive integral. Define

```math
 I_w(g,U)=\int w\, E_{ab}[g]U^aU^b\,d\mathrm{vol}_g .
```

$U$ is a smooth future unit timelike velocity field. The scalar $w$ at each event stays fixed. The metric volume element varies. Assume that for every such local experiment, the signed integral stays bounded below along every sequence of smooth pairs in the specified class converging to a smooth pair in $C^2$ for the metric and $C^1$ for the velocity on the tube. Bounds may depend on the sequence. All metrics and velocities are evaluated **off shell**, without assuming an equation for the source that could produce them.

| Allowed velocities in each comparison | Exactly the functions passing the test |
| --- | --- |
| Any unit timelike field, allowing acceleration | $aR+bP+cG+d$ |
| Geodesic fields, allowing vorticity | $f(R)+bP+cG$ |
| Geodesic fields with zero vorticity | Every smooth $F(R,P,G,Q)$ |

The letters $a,b,c,d$ denote constants and $f$ is any smooth function, including a possible constant term. The terms linear in $P,G$ have no local metric response. No attractive sign or nonzero gravitational coupling is inferred. Each passing class actually gives convergence of the integrals. Each excluded law has examples of divergence with either sign.

The middle test allows the initial velocities to vary slightly. The last row is relevant for observers falling orthogonally to equal-time slices. [Motion.md](Motion.md) poses a different experiment. It fixes weights on **material labels** and the initial state of the congruence. A change of the geometry moves those weighted particles, changing the spatial density at the later reading. Section 5 explains why that distinction matters.

## 2 · Why the passing cases remain bounded

The affine law gives a second-order response, continuous under the assumed convergence. For the second row, the only terms of concern for $f(R)$ are

$$
 g_{ab}\Box f'(R)-\nabla_a\nabla_b f'(R).
$$

Integrate twice by parts and use $g(U,U)=1$. The multiplier of $f'(R)$ becomes

$$
 \Box w-\nabla_b\nabla_a(wU^aU^b).
$$

Write $\dot w=U^a\nabla_a w$ and $\theta=\nabla_a U^a$. For geodesic motion the second term before subtraction is

$$
 \ddot w + 2\theta\dot w+w(\dot\theta+\theta^2),\qquad
 \dot\theta=-(\nabla_a U^b)(\nabla_b U^a)-R_{ab}U^a U^b .
$$

The last identity follows by commuting the two covariant derivatives of $U$ and using $\nabla_U U=0$. Everything remaining is continuous under the stated convergence.

For the third row use the general metric variation of a scalar algebraic in curvature. Its derivative term is

$$
 -2\nabla^c\nabla^d H_{acdb},\qquad
 H^{abcd}=\partial F/\partial R_{abcd}
$$

with the curvature index symmetries. This follows by inserting the twice-differentiated metric variation of the curvature and integrating twice by parts. Commuting derivatives here adds only algebraic curvature terms. The key features are antisymmetry in $a,c$ and in $d,b$. For a unit geodesic field the antisymmetric part of $\nabla_a U_b$ has zero contraction with $U$ in both slots. Its spatial part is the vorticity, so zero vorticity gives $\nabla_a U_b=\nabla_b U_a$.

After integration by parts the potentially unbounded terms in the integral come from

$$
 H_{acdb}\nabla^d\nabla^c(w U^a U^b).
$$

When both derivatives fall on $U^a$, symmetry in $c,a$ kills the term. When both fall on $U^b$, commute the derivatives, paying a curvature times velocity term, and use symmetry in $d,b$. All other terms involve derivatives of $U$ of order at most one. This proof applies to any smooth action algebraic in the curvature, even beyond the four arguments. It relies on the fixed smooth weight.

## 3 · A way to violate a bound

At a given background event let $`A(p)[h]_{ab}`$ denote the principal fourth-order response to a covariant metric perturbation $h_{ij}$ with derivative indices replaced by four copies of a real covector $p$. In coordinates it is the coefficient of $\partial^4 g$ in $E$ contracted with $h\otimes p^{\otimes4}$. It depends on the background metric through order two. The action conservation identity $\nabla^a E_{ab}=0$ gives

```math
 p^a A(p)[h]_{ab}=0
```

by taking the coefficient of fifth metric derivatives. The map from $h$ to $A(p)[h]$ is symmetric under exchange of variations with the metric pairing. Indeed the fourth derivative coefficient is the Hessian of the density in second metric derivatives, with the overall sign from using covariant perturbations and the corresponding metric factors to lower the response indices.

Use a local coordinate phase $x$ with $dx=p$ at the chosen event. Fix a smooth tensor $h$ with small compact support, and set

$$
 g_n=g+n^{-5/2}\cos(nx)h .
$$

These are Lorentzian for large $n$ and converge in $C^2$. In the chart, uniformly on the compact tube,

$$
 E[g_n]= n^{3/2}\cos(nx) A(dx)[h]+O(n).
$$

Indeed the second derivative change is $O(n^{-1/2})$, the third is $O(n^{1/2})$, and the fourth has the displayed leading power. In a curvature action the fourth derivatives enter linearly with smooth coefficients through order two. Terms quadratic in third derivatives contribute at most $O(n)$.

For any fixed smooth background field $U$ the integral with $U$ held fixed and metric $g_n$ is bounded. This follows by the two integrations by parts of section 2, since $\nabla^{(n)}\nabla^{(n)}(wUU)$ involves metric derivatives only through order two. No unit normalization of this intermediate test field is required.

Suppose admissible velocities can be arranged with the uniform expansion on the support of $w$

$$
 U_n=U+n^{-5/4}\cos(nx)V+O(n^{-3/2}),\qquad g(U,V)=0 .
$$

Subtract the fixed-field integral. The cross term gives

```math
 I_w(g_n,U_n)-I_w(g_n,U)
 =2 n^{1/4}\int w\cos^2(nx) A(dx)[h]\,(U,V)\,d\mathrm{vol}_g+O(1).
```

Here $I_w(g_n,U)$ denotes only the intermediate pairing. The $O(n)$ remainder in the response costs $O(n^{-1/4})$ against the leading velocity change. The velocity error costs $O(1)$. The square of the change and the volume correction are smaller. The oscillating part of $\cos^2(nx)$ has integral $O(n^{-1})$ by one integration by parts. If the contraction is nonzero at a point where $w>0$, localize $h$ there with a nonnegative cutoff and choose its sign. This gives either sign of divergence.

### Freely varying velocities

Take any smooth unit $U$ and smooth orthogonal $V$, perturb as displayed, and normalize in $g_n$. Normalization adds $O(n^{-5/2})$ and the fields converge in $C^1$. Boundedness therefore requires $`A(p)[h]\,(u,v)=0`$ for every unit timelike $u$ and every $v$ perpendicular to it. For $p(u)\ne0$ the covector $`A(p)[h]\,(u,\cdot)`$ must be proportional to $u^\flat$, and transversality forces that multiple to vanish. Varying $u$ in this open set of directions implies $A(p)[h]=0$ for every nonzero $p$.

### Freely falling velocities

Fix any spacelike $p$ and timelike unit $u$ with $p(u)=0$. Use a short synchronous chart of the background with $U=\partial_t$, $g_{00}=1$, $g_{0i}=0$, and a spatial coordinate $x$ with $dx=p$ at the event. Such a chart follows by taking geodesic normals to a spacelike surface with normal $u$ and extending the spatial coordinates along them. The disturbed metric need not be synchronous in this chart.

Use coordinate time along nearby geodesics and the spatial coordinate velocity $b^i=U_n^i/U_n^0$. Choose initial velocities

```math
 b^i(t_0,\mathbf y)=n^{-5/4}\cos(nx(\mathbf y))\,V^i(t_0,\mathbf y),
 \qquad V^0=0 .
```

Transport $V$ at fixed spatial coordinate by the background linear equation $\partial_t V^i=-2\Gamma^i_{0j}V^j$. This invertible system allows any desired spatial $V$ at the chosen event. For the actual perturbed geodesics, writing $B=(1,b)$,

```math
 \frac{db^i}{dt}
 =-\Gamma^{(n)i}_{ab}B^aB^b+b^i\Gamma^{(n)0}_{ab}B^aB^b
 =-2\Gamma^i_{0j} b^j+O(|b|^2+n^{-3/2}).
```

The connection difference is $O(n^{-3/2})$ in uniform norm and tends to zero in $C^1$. On a fixed short time interval, integration and the linear growth estimate give $|b|=O(n^{-5/4})$ and the same bound on spatial displacement. The spatial label maps converge in $C^1$ to identity by the first variational equation for the geodesic flow, since the initial velocities tend to zero in $C^1$. Shrink the tube away from chart boundaries so the flow gives a single smooth velocity field there with no crossing.

Replacing the position in the background coefficients by its starting point costs $O(n^{-5/2})$ in the velocity equation. Replacing the starting point by the final position in the initial oscillation changes its phase by $O(n^{-1/4})$. Multiplying by $n^{-5/4}$ gives $O(n^{-3/2})$. Thus the linear solution at the final coordinate gives the required expansion for $b$, and unit normalization gives $U_n^0=1+O(n^{-5/2})$. The resulting $U_n$ converge in $C^1$. Transverse velocity variations can carry vorticity even though the limiting congruence is irrotational.

### Two explicit separations on flat backgrounds

Take the background metric to be Minkowski in coordinates $(t,x,y,z)$, with a nonnegative envelope $H$ supported after the initial slice and $`\int wH\,d^4x>0`$. In these examples the phase is the spatial coordinate $x$.

* For $F=Q$ take only $h_{02}=h_{20}=H$ and choose $U=\partial_t$, $V=\partial_y$ on the tested patch. The highest derivative in the linearized $R_{02}$ is $\partial_x^2(\delta g_{02})/2$. Applying the linearized squared Ricci response in [Action.md](Action.md) gives $`A(dx)[h]_{02}=-H/2`$. With the geodesic velocities constructed above,

```math
 I_w(g_n,U_n)=-\tfrac12 n^{1/4}\int wH\,d^4x+O(1).
```

The initial spatial velocity points along $y$ and oscillates across $x$. Its curl tends uniformly to zero while remaining nonzero in each run. Requiring exactly zero vorticity excludes this example.

* For $F=R^2$ take only $h_{00}=H$ and $`U=\cosh s\,\partial_t+\sinh s\,\partial_x`$, $`V=\sinh s\,\partial_t+\cosh s\,\partial_x`$ with fixed $s>0$. Here $`A(dx)[h]_{00}=-2H`$ by the scalar curvature calculation in [Twist §4](Twist.md), and the $x$ row vanishes by transversality. Freely varying velocities give

```math
 I_w(g_n,U_n)=-2 n^{1/4}\cosh s\,\sinh s\int wH\,d^4x+O(1).
```

The gate stays fixed in both examples. The second one uses a velocity perturbation that is prescribed through time, whereas geodesic transport across the phase fronts would change it.

## 4 · From the fourth derivative to the function

For geodesic experiments the preceding construction forces $`A(p)[h]\,(u,v)=0`$ for every timelike unit $u$ in $p^\perp$ and all spatial $v$ orthogonal to $u$. Hence on the Lorentzian three-plane $p^\perp$ every timelike direction is an eigenvector of the corresponding endomorphism. A linear map with this property is scalar, as follows by applying it to two independent future timelike vectors and their sum. With transversality this gives, writing $A=A(p)[h]$ and $p^2=g^{ab}p_a p_b$,

$$
 3p^2 A_{ab}=(g^{ij}A_{ij})(p^2 g_{ab}-p_a p_b).
$$

This polynomial identity in $p$ on the spacelike open set holds also for timelike $p$. Take $p$ to be the temporal unit covector in an oriented orthonormal frame. The fourth time derivative coefficient in the spatial equations is therefore pure trace for every input. Its symmetry under exchange of variations makes it proportional to trace times trace. In the freely accelerated case the coefficient vanishes.

For clarity, write $C_{ij}=R_{0i0j}$ for the six independent curvature entries varied by the spatial metric accelerations. Use the calculation in [Twist §5](Twist.md), where this block is called $A$. Up to a nonzero common factor the spatial fourth time derivative coefficient is

```math
 D_C^2 F=J^T F''J+F_Q D_C^2 Q,\qquad
 J=D_C(R,P,G,Q),\qquad D_C^2 Q[K,K]=2(|K|^2+(\mathrm{tr}\,K)^2).
```

Every invariant tuple has a representative with $J$ onto, constructed explicitly there. The first row is $-2\mathrm{tr}$. On a nonzero kernel vector $K$, the trace product vanishes and positivity forces $F_Q=0$. Surjectivity now forces $F''$ to have only the $RR$ entry potentially nonzero. In the accelerated case this entry also vanishes. Integration on $\mathbb R^4$ gives exactly the first two rows of the table. No Einstein histories were used.

## 5 · Which quantity is kept fixed?

A fixed weight $w$ on spacetime and a fixed weight on material labels generally describe different readings. Let $X_g(\tau,y)$ carry initial labels $y$ along geodesics parametrized by proper time. Write $`X_g^*(d\mathrm{vol}_g)=J_g\,d\tau\,d^3y`$ on a tube without crossings. Then

```math
 \int W(\tau,y)\,E(U,U)(X_g(\tau,y))\,d\tau\,d^3y
 =\int \left[(W/J_g)\circ X_g^{-1}\right] E(U,U)\,d\mathrm{vol}_g .
```

In [Motion.md](Motion.md) the same initial material state receives an early change of motion from the lapse and a later disturbance during the reading. The effective spacetime weight on the right changes with the flow. Even a small change of density can have large second spatial derivatives. The integrations by parts of section 2 then differentiate that changing weight. The cancellation for irrotational velocities alone gives no bound on those terms. This is why the material experiment can reject higher derivative laws that pass the last row here.

These are mathematical tests of regularity. They use smooth changes of ever shorter wavelength. They do not establish that a material with prescribed dynamics can source the trial geometries, that arbitrarily small structure exists, or that any particular observer can measure the inferred source.
