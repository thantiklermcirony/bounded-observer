# What if different directions leave records of different strength?

**Daniel John Murray · The Bounded Observer · R200 · Selection of the angular weight**

[Guide](README.md) · [Local collision condition](Collision.md) · [Numerical checks](weight.py) · [Transcript](weight.txt) · [Formal algebra](Weight.lean)

The collision argument might seem to require a uniform angular response in advance. Here we allow an unknown bounded angular weight. A second-order test leaves one exceptional family. The first nonzero change for that family occurs at fourth order.

## 1 · Result and hypotheses

Supply the calibrated radiation cone in three spatial dimensions, the transverse soft pattern and the identification of its velocity with the group velocity of the same species. For $|v|,|w|<1$ define

```math
 D(v,w)=\int_{S^2} W(n)|F_n(v)-F_n(w)|^2\,d\Omega,\quad
 F_n(v)=\frac{\Pi_n v}{1-n\cdot v},\qquad \Pi_n=I-nn^T .
```

Assume $W$ is a fixed, nonnegative, essentially bounded measurable function, positive on a set of positive area. It can include a fixed angular acceptance in the comparison. A gain changing from one velocity pair to the next falls outside the result. Throughout, weights are identified up to area-zero changes. The measure and projection use the geometry supplied by the radiation calibration. We do not start with a geometry for the particle energy.

Let $E$ be $C^3$ with positive definite Hessian on a connected open momentum patch, $v=\nabla E$, $|v|<1$. At each center compare pairs of nearby momenta having identical total momentum and total energy. Use $D$ on the velocities of the two members of each pair. Assume the change of $D$ between the pairs is $o(r^2)$ as their size $r$ tends to zero for all fixed splitting directions. The local quadratic comparison of [Collision](Collision.md) suffices for the next conclusion.

**Classification.** Either $W$ is constant or it takes two constant values on the opposite sides of a circle on the viewing sphere. In particular a continuous weight must be constant. In the constant case the energy is a shifted massive square root. Conversely there are nonstandard positive-curvature energy graphs giving second-order agreement for a genuine two-valued weight.

**Stronger test.** If the change of $D$ is $o(r^4)$ for all these local comparisons, only the constant case remains. Exact agreement for sufficiently small elastic pairs suffices. In these statements $r$ can be taken as the magnitude of one momentum splitting in any fixed coordinate norm. The strength of the fourth-order premise matters. An approximate fit with a fixed instrumental tolerance does not imply it.

## 2 · A differential constraint in each local rest chart

Write $G(v)$ for the positive matrix given by $`\int W(DF_n)^T DF_n\,d\Omega`$. If $H=E''(p)$, the second-order comparison says $H G H$ is a positive scalar multiple of $H$. Consequently on the inverse velocity chart

$$
 D_v p=H^{-1}=\mu(v) G(v)
$$

for a positive $C^1$ scalar. The mixed derivatives of each component of $p(v)$ must commute.

Use $[U,V]=U^0V^0-\mathbf U\cdot\mathbf V$, $U=\gamma_v(1,v)$ and $N=(1,n)$. A proper future Lorentz matrix $L$ is used as a **change of variables**. On the graph apply it to $(E,p)$ and on unit normals to $U$. The transformed graph is locally a graph since its normal is timelike. The new normal gives the transformed group velocity. The positive form $`\gamma_v\,dp^T H dp=-[dU,d(E,p)]`$ is invariant. The record metric transforms as a tensor because the full comparison transforms as follows.

Put $LN=a(1,n')$. The differential solid angle changes by $d\Omega'=a^{-2}d\Omega$. Indeed differentiate the displayed null vector and take its squared Minkowski length. Terms from $da$ vanish by nullity and orthogonality, giving $|dn'|=|dn|/a$. For a second velocity normal $V$, put $J=U/[U,N]-V/[V,N]$. The integrand without the weight is $-[J,J]$ because $[J,N]=0$. In the new chart $J'=aLJ$. Thus the weight transforms as a scalar $W'(n')=W(n)$. Compare [Oblak on the conformal action on the sphere](https://arxiv.org/abs/1508.00920). These identities use no physical boost symmetry of matter. They also show that the proportionality between the two quadratic forms, hence the mixed-derivative constraint, holds in each new chart.

Choose the chart sending a chosen $U$ to rest and use indices in it. Define

```math
 A=\int W'\,d\Omega',\quad b=\int W'n'\,d\Omega',\quad
 M=\int W'n'n'^T\,d\Omega',\quad G(0)=A I-M .
```

Suppress primes momentarily. Differentiating $F_n$ at zero gives $\partial_i F_n=\Pi_n e_i$ and $\partial_{ik}F_n=n_i\Pi_n e_k+n_k\Pi_n e_i$. Therefore

$$
 \partial_k G_{ij}-\partial_i G_{kj}=b_k\delta_{ij}-b_i\delta_{kj}.
$$

With $a_i=\partial_i\log\mu$, the curl condition is

$$
 a_kG_{ij}-a_iG_{kj}+b_k\delta_{ij}-b_i\delta_{kj}=0.
$$

Diagonalize $G$ with positive eigenvalues $\lambda_i$. Taking $i=j\ne k$ yields $\lambda_i a_k=-b_k$ for both indices other than $k$. Thus wherever $b\ne0$, the matrix $G$ has $b$ as an eigenvector and is scalar on the plane perpendicular to $b$. To see this, any nonzero $b_k$ forces the other two eigenvalues to agree. Two nonzero components force all three to agree.

## 3 · Why the only exception is a circular step

On the future unit hyperboloid consider the bounded real analytic function

```math
 A(U)=\int_{S^2}\frac{W(n)}{[U,N]^2}\,d\Omega .
```

It equals the total weight in the rest chart of $U$ by the preceding Jacobian. The normalized kernel has integral one after division by $4\pi$, by direct polar integration. Analyticity follows by locally uniform expansion of the reciprocal of the denominator away from zero, also for a bounded discontinuous weight. This is the hyperbolic Poisson integral. We give the needed facts directly.

Use the positive hyperbolic metric $-[\ ,\ ]$ on tangent spaces. Along $`(\cosh t,\sinh t\,e)`$ in a rest chart, differentiating twice gives

$$
 \nabla A=2b,\qquad \nabla^2 A=6M-2A I,\qquad \Delta A=0 .
$$

Consequently at regular points in the tested open patch the Hessian preserves the gradient direction and is scalar on its tangent level plane. If $A$ is nonconstant, analyticity gives a regular point inside that patch. Work near it. Put $\nu=\nabla A/|\nabla A|$. For level tangents $X$ one has $\nabla_X\nu=k X$ for a scalar $k$, and $\nabla_\nu\nu=0$. The latter holds since the tangential part of the Hessian acting on the gradient vanishes.

On a connected small level patch $k$ is constant. Indeed the ambient derivative of $\nu$ along a level direction is already $k X$ since $[X,\nu]=0$. Commuting the two coordinate derivatives of this ambient map gives $X(k)Y=Y(k)X$ for independent level directions. Thus $L=\nu-k U$ is a fixed ambient vector on this patch, with $[L,L]=k^2-1$.

Follow the nearby normal geodesics $`U(t)=\cosh t\,U+\sinh t\,\nu`$. They remain integral curves of the unit gradient. Tangent lengths on the parallel surfaces scale by $s(t)=\cosh t+k\sinh t$ since their derivative in a level direction is $s(t) X$. The surfaces are levels of $A$ because they are perpendicular to this unit gradient. The metric has normal coefficient one, and the area factor is $s(t)^2$. Harmonicity now says

$$
 (s(t)^2 A'(t))'=0,\qquad \xi=[L,U(t)]=-k\cosh t-\sinh t,\qquad
 \xi^2-[L,L]=s(t)^2 .
$$

For $k^2\ne1$ this integrates to $`A=C+D\,\xi/\sqrt{\xi^2-[L,L]}`$, since $(\xi/s)'=(k^2-1)/s^2$. For $k^2=1$ the primitive instead has the form $C+D/\xi^2$. The constant $D$ is nonzero on a regular patch.

These are analytic identities on open neighborhoods. They extend wherever the right sides are analytic in the connected hyperboloid. For a timelike $L$ remove its one parallel future unit point. The complement is connected and the expression is unbounded on approach to that point. For null $L$ the second expression is unbounded along a ray with $\xi\to0$. Boundedness rules out both. Therefore $L$ is spacelike and the first formula holds everywhere.

Let $U=\gamma_{\beta e}(1,\beta e)$ with $\beta\uparrow1$. Except on the circle $[L,(1,e)]=0$ the limit of $A$ is $`C+D\,\mathrm{sgn}[L,(1,e)]`$. To recover $W$ rigorously, the normalized kernel in these variables is $(1-\beta^2)/(4\pi(1-\beta e\cdot n)^2)$. It is symmetric, nonnegative, of mass one and concentrates uniformly on the diagonal. Integrating against a continuous test function and interchanging the integrals therefore gives weak convergence of $A/(4\pi)$ to $W$. Dominated convergence identifies $W$ almost everywhere with the displayed limit divided by $4\pi$. Constant $A$ likewise means constant $W$. This proves the classification. A continuous function agreeing almost everywhere with two unequal constants across a circle does not exist.

## 4 · A genuine second-order counterexample

Change chart to make $L$ spatial. A nontrivial step can then be written $`W(n)=A_0+B_0\,\mathrm{sgn}(n_3)`$, with $0<|B_0|\le A_0$. Parameterize

```math
 U=\cosh t\,Z+\sinh t\,e_3,\qquad
 Z=(\sqrt{1+|z|^2},z_1,z_2,0),\quad e_3=(0,0,0,1) .
```

Transforming $Z$ to rest leaves the hemispheres invariant. The remaining axial boost to the rest chart of $U$ moves the boundary to $`n'_3=-\tanh t`$. In that chart $G$ has one axial eigenvalue and a double transverse value. With $s=\tanh t$ these are, in units of $\pi$,

$$
 G_N=8A_0/3+4B_0(s-s^3/3),\qquad
 G_T=8A_0/3+2B_0(s+s^3/3).
$$

Integrate $2(1-x^2)$ and $1+x^2$ respectively over $`-1<x<1`$ with the two weights. Both are positive at every finite $t$. Write $q=G_N/G_T$ and define

```math
 \tau(t)=\exp\int_0^t\tanh u\,(q(u)-1)\,du,\quad
 \sigma(t)=q(t)\tau(t),\quad F(t)=\tau(t)\cosh t,\quad
 J(t)=\int_0^t\sigma(u)\cosh u\,du .
```

Consider the graph $P(U)=F(t)Z+J(t)e_3$. Since $F'=\sigma\sinh t$ and $J'=\sigma\cosh t$, one has $`dP=\sigma\,dU`$ in the axial direction and $`dP=\tau\,dU`$ in the two transverse directions. Thus $[U,dP]=0$ and $-[dU,dP]$ is positive. The spatial coordinates are $(F(t)z,J(t))$, a global chart on $\mathbb R^2$ times the image interval of $J$. In this chart the energy is $\sqrt{F(t)^2+|p_\perp|^2}$ with $t=J^{-1}(p_3)$, and $v=\nabla E$ as required.

Both the record quadratic form and the form $-[dU,dP]$ have the same axial to transverse ratio $q$. Hence the local collision condition holds. This surface cannot be an ordinary translated unit-speed mass hyperboloid because $q\ne1$ somewhere.

There is no additional freedom in this example other than a positive common scale and translation. In the variable $v$, any two solutions have $Dp_1=\lambda(v) Dp_2$ for a positive scalar. Using $p_2$ as coordinates gives $D p_1=\lambda I$. Commuting derivatives of different coordinates forces $\lambda$ constant on a connected patch. Integrating $dE_i=v\cdot dp_i$ gives the energy relation too. Thus the example determines the graph needed for every local step solution, even when only a small patch is assumed.

## 5 · Fourth order detects the step

Use the last graph, with origin and scale fixed as above. At the center $p=0$ compare two particles moving on the third axis at rapidities $a+r,a-r$. Set $J(a+r)+J(a-r)=0$ and write

$$
 \cosh y=\frac{F(a+r)+F(a-r)}{2}.
$$

The other pair moves transversely with rapidities $y,-y$ at $t=0$. Total energies and momenta now agree exactly. Put $h=B_0/A_0$ and $k=3h/4$ in this section only. Direct expansion gives

$$
 q=1+kt-k^2t^2+O(t^3),\quad
 J=t+kt^2/2+O(t^3),\quad
 F=1+t^2/2+kt^3/3+(1/24-k^2/4)t^4+O(t^5).
$$

Here $\tau=1+O(t^3)$. The equation for $a$ has nonzero derivative in $a$ at zero. Both $a$ and $\cosh y$ are even in $r$, so

$$
 a=-kr^2/2+O(r^4),\qquad y^2=r^2-5k^2r^4/4+O(r^6).
$$

For a uniform weight the normalized contrast is $f(\chi)=\chi\coth\chi-1$, where $\chi$ is relative rapidity. For the transverse pair the odd part of the weight integrates to zero. For the axial pair move to its center by the rapidity $a$. The two velocities are now $\pm\tanh r$ and the weight boundary moves to $-\tanh a$. Thus with $u=\tanh r$ the difference of the two contrasts is exactly

```math
 \frac{D_N-D_T}{8\pi A_0}=f(2r)-f(2y)
 +2h u^2\int_0^{\tanh a}\frac{1-x^2}{(1-u^2x^2)^2}\,dx .
```

Use $f(2r)=4r^2/3-16r^4/45+O(r^6)$. The first difference contributes $5k^2r^4/3$ to leading order. The integral term contributes $-hkr^4$. The net result is

$$
 \boxed{\frac{D_N-D_T}{8\pi A_0}=\frac{k^2}{3}r^4+O(r^6).}
$$

The sign is the same when the two hemisphere gains are exchanged. [Direct quadrature](weight.txt) with $A_0=1$ and $B_0=0.6$ gives 0.0674425 after dividing by $r^4$ at $r=0.015$. The limiting coefficient is 0.0675.

**Why a patch away from the origin cannot evade this test.** In the original chart take a fixed spatial center and two fixed splitting directions. Use squared splitting lengths as the two variables. Each symmetric energy sum is analytic in the respective variable near zero, with positive first derivative. Equal energy therefore gives an analytic relation between the two variables. Each contrast of opposite splittings is also even and analytic. Integrate the rational angular integrand on compact subsets of the velocity ball to see this for arbitrary bounded $W$. Thus the coefficient of the fourth-order difference is analytic in the center on the continued graph. This continued graph exists explicitly by section 4 with a fixed scale, translation and inverse change of chart. Its spatial projection is locally invertible everywhere. It is also one-to-one. In the step chart the spatial image is convex, and all graph chords are spacelike since $|\nabla E|<1$ along each segment. This property survives the change of chart. The projected domain is open and connected.

If the second and fourth coefficients vanish for all fixed directions on the tested open patch, they vanish for those directions on this whole connected graph. Their vanishing is locally uniform on the compact product of the two unit direction spheres, by positive definiteness and analytic expansion with parameters. One may therefore move the center and both directions smoothly with the splitting. In particular transform the section 5 comparisons back to that chart. The pairs still have equal totals, their common center approaches a point in the continued domain and their splitting lengths are comparable to $r$ by local invertibility. The contrast difference would be $o(r^4)$, contradicting the computed coefficient. This rules out the step even without an assumption that the original physical domain contains zero velocity.

## 6 · Limits of the inference

The result constrains an exact scalar weight on the specified transverse field pattern. Polarization-dependent matrix gains, velocity-dependent preparation, different soft laws and an incomplete set of elastic comparisons can change it. A continuous layer of very rapid gain variation can approximate the step on finite data. The use of analyticity concerns the explicit angular integrals and the uniquely continued step example. It gives no experimental error budget for the whole classification.

[The replay](weight.py) also checks a smooth anisotropic weight directly. In 50 changes of variables the weighted angular comparison agrees in the two charts. The 27 first-derivative tests check the curl calculation. The step model is checked at 61 axial settings against direct cap integrals.

For the smooth-weight numerical diagnostic in that script, choose an axis with a nonzero angular gradient $d$ at its north pole $e$. Write $\delta=1/\gamma$ for a boost along $e$. In its rest chart $b/\delta\to 2\pi d$ and $(G-8\pi W(e)I/3)/\delta\to(2\pi/3)(de^T+ed^T)$. Indeed the first variation of the transformed weight is $d\cdot n_\perp/(1+n_3)$, bounded for dominated convergence by a constant times $(1+n_3)^{-1/2}$ using the aberration formula. Integrating it gives the two limits. Thus $b\times Gb$ has a nonzero cubic coefficient. This is an independent check of the local obstruction.
