[All studies](../../ORDER.md) · [Original source](../../collection/Material-Signal/Future.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Why the frozen reading survives the coupled future

[Guide](README.md) · [Einstein–matter system](Einstein.md) · [Size and sign of the record](Memory.md) · [Algebra checks](../../collection/Material-Signal/gauge.py)

This paper gives the nonlinear continuation argument for the specific winding sector. An infinite-time limit of the linearized field need not, on its own, describe the limit of nearby nonlinear solutions. The key is a gauge in which the three spatial reference fields provide a restoring term in the metric equations. All times used in this proof are gauge coordinates. The interaction itself is still timed by the material scalar $T$.

## 1. Late data and a gauge fixed by the rods

Use the notation of [Einstein](Einstein.md), $h=H/\sqrt2>0$, so $\kappa=2h^2$. First work with potential identically zero. Below we show that the actual clock stays above the support of the potential in this part of the evolution.

On a sufficiently late spacelike torus slice the reference map $X$ is close to the winding identity. Use $x^i=X^i$ as periodic spatial coordinates. This works also for nearby initial data by invertibility and degree one. Let $\tau=0$ on the new slice. Write
$$
 g_{\mu\nu}=\mathfrak a^2 q_{\mu\nu},\quad
 \mathfrak a=a_L e^{h\tau},\quad
 q=m+u,\quad m=\mathrm{diag}(-1,1,1,1),
$$
where $a_L$ is the background scale at that slice. Use $q^{ab}$ for entries of the inverse. For $\Gamma^\alpha=q^{\mu\nu}\Gamma(q)^\alpha_{\mu\nu}$ put
$$
 C^\alpha=\Gamma^\alpha-2h(q^{0\alpha}+\delta^\alpha_0).
$$
The gauge is $C=0$. The spatial components enforce $\Box_g X^i=0$. The temporal component gives $\Box_g\tau=-2h\mathfrak a^{-2}$. In fact for any scalar
$$
 \mathfrak a^2\Box_g\psi=q^{ab}\partial_a\partial_b\psi-2h\partial_\tau\psi-C^a\partial_a\psi .
$$

Choose the initial physical lapse $a_L$ and shift $\beta^i=-a_L nX^i$ to match the scalar velocities. Set the spatial metric and its first time derivative using the induced data and $\partial_\tau\gamma=-2a_L K+\mathcal L_\beta\gamma$ there. Determine the time derivatives of the remaining metric components by $C=0$. At $q=m$ the coefficients of $\partial_\tau q_{00},\partial_\tau q_{0i}$ in the respective contracted symbols are $1/2,-1,-1,-1$, an invertible system which stays invertible nearby.

For the background, initially $q=m$, the spatial derivatives in time are $`2(a'_L/a_L-h)\delta_{ij}`$, and the derivative of $q_{00}$ fixed by the gauge tends to zero with them. The nonangular fields $\psi=(T,D,A,B)$ have normalised coordinate velocities of size $O(a_L^{-2})$. Thus the late initial norms below can be made arbitrarily small by choosing a **fixed** sufficiently late background slice. After making that choice, take the launch amplitude small enough to have nearby data there by finite-time Cauchy stability. The order of these choices matters.

## 2. The cancellation in the reduced metric equation

The exact four-dimensional conformal formula is
$$
 R_{\mu\nu}(g)=R_{\mu\nu}(q)+2h\Gamma(q)^0_{\mu\nu}
 +h q_{\mu\nu}\Gamma^0+2h^2(\delta^0_\mu\delta^0_\nu-q_{\mu\nu}q^{00}).
$$
Write the ordinary coordinate Ricci tensor of $q$ as
$$
 R_{\mu\nu}(q)=-\tfrac12 q^{ab}\partial_a\partial_b q_{\mu\nu}
 +q_{\alpha(\nu}\partial_{\mu)}\Gamma^\alpha+\mathcal Q_{\mu\nu}(q,\partial q).
$$
Here parentheses average the two terms and $\mathcal Q$ is quadratic in first derivatives with smooth coefficients near $m$. This identity follows from expanding the Christoffel formula, keeping every second derivative in the two displayed principal terms. Substitute $2h(q^{0\alpha}+\delta^\alpha_0)$ for the contracted symbols in these two equations. The derivative of the inverse gives
$$
 h(q_{\alpha\nu}\partial_\mu q^{0\alpha}+q_{\alpha\mu}\partial_\nu q^{0\alpha})
 +2h\Gamma(q)^0_{\mu\nu}=-h q^{0a}\partial_a q_{\mu\nu}.
$$
The terms without derivatives combine to $2h^2(\delta^0_\mu\delta^0_\nu+q_{\mu\nu})$. The trace-reversed matter contribution of the three rods is exactly
$$
 \kappa\sum_i\partial_\mu X^i\partial_\nu X^i
 =2h^2(m_{\mu\nu}+\delta^0_\mu\delta^0_\nu).
$$
Their difference is $2h^2u_{\mu\nu}$. No residual spatially uniform metric forcing is left. On multiplying the equation by two, the reduced system becomes

```math
 \begin{aligned}
 -q^{ab}\partial_{ab}u_{\mu\nu}-2h q^{0a}\partial_a u_{\mu\nu}+4h^2u_{\mu\nu}
 &=2\kappa\sum_\psi\partial_\mu\psi\partial_\nu\psi-2\mathcal Q_{\mu\nu},\\
 -q^{ab}\partial_{ab}\psi+2h\partial_\tau\psi&=0 .
 \end{aligned}
```

In particular the metric has both damping and a positive mass term at $q=m$. The scalar constant modes have damping of velocity but no restoring force on their values. This is why one can keep a record in the matter even as inhomogeneous metric deviations decay.

**Gauge propagation.** Before imposing $C=0$ the actual Ricci residual of the reduced solution is
$$
 E_{\mu\nu}=q_{\alpha(\nu}\partial_{\mu)}C^\alpha+h q_{\mu\nu}C^0.
$$
All scalar equation residuals, including the three rods, are $-\mathfrak a^{-2} C^a\partial_a\phi$. Taking the divergence of $`E_{\mu\nu}-\tfrac12 g_{\mu\nu}\mathrm{tr}_g E`$ and using the contracted Bianchi identity therefore gives a homogeneous linear system in $C,\partial C,\partial^2 C$. The cross derivatives of the divergence of $C$ cancel in the trace reversal, leaving principal term $\tfrac12 q_{\alpha\nu}g^{ab}\partial_{ab} C^\alpha$. Initial $C$ and all tangential derivatives vanish. The four normal Einstein constraints then force the normal derivatives to vanish as well. In a frame adapted to the slice the mixed components give the spatial derivatives along the normal of the lowered gauge vector, and the normal-normal component gives its remaining component, all multiplied by nonzero factors. Uniqueness for the wave equation propagates $C=0$. In the resulting development the three fields equal the coordinates by construction and solve their full wave equations.

## 3. A closed energy estimate

For integer $s\ge5$ on the fixed torus define

```math
 Z=\|u\|_{H^{s+1}}+\|\partial_\tau u\|_{H^s}
    +\sum_{\psi}\|\partial\psi\|_{H^s}.
```

Here $\partial$ includes time, and the Sobolev norms use spatial derivatives. The scalar means themselves are excluded. Work on a bootstrap interval where $Z\le\varepsilon$ with $\varepsilon$ small. Put $a=-q^{00}$, $b^i=q^{0i}$ and $d^{ij}=q^{ij}$ in this section only. Then $a,d$ are uniformly positive, close to $1,I$, while $b$ is small. Move $2h(q^{0a}+\delta^{0a})\partial_a u$ to the right in the metric equation. Its Sobolev norm is $O(Z^2)$.

For each spatial derivative of order at most $s$ of a component let $v$ denote that derivative. It satisfies
$$
 a v_{\tau\tau}-2 b^i\partial_i v_\tau-d^{ij}\partial_{ij}v+2hv_\tau+M^2v=F,
$$
where $M=2h$ for the metric, zero for scalars. The sum of $`\|F\|_2`$ is bounded by $C Z^2$ on the bootstrap interval. In detail, the equations solved for the second time derivatives give $`\|u_{\tau\tau}\|_{H^{s-1}}+\sum\|\psi_{\tau\tau}\|_{H^{s-1}}\le C Z`$. Each commutator with a principal coefficient has terms bounded by a product of a differentiated coefficient and a second derivative with at most $s-1$ remaining spatial derivatives **in total** on those two factors. The algebra estimate in $H^{s-1}$, Leibniz and smooth inversion near $m$ bound the sum by $C Z^2$. Lower terms involving first derivatives use the same product estimate. All $\partial a,\partial b,\partial d$ in $L^\infty$ are bounded by $C Z$. Constants here and below may depend on $h$, the period and $s$, but not on the length of the bootstrap interval.

Let $\check v=v$ for metric components and $\check v=v-\langle v\rangle$ for scalar components, with the ordinary coordinate average. Use a fixed sufficiently small $\epsilon>0$ and define

```math
 \begin{aligned}
 D_v&=\int(v_\tau^2+|\nabla v|^2+M^2 v^2)\,dx ,\\
 E_v&=\tfrac12\int (a v_\tau^2+d^{ij}v_i v_j+M^2 v^2)\,dx
   +\epsilon\int(a\check v v_\tau+h\check v^2)\,dx .
 \end{aligned}
```

For scalars Poincaré gives $`\|\check v\|_2\le(16/2\pi)\|\nabla v\|_2`$, and the metric mass controls the other constant modes. Thus $E_v$ and $D_v$ are uniformly equivalent. At $a=1,b=0,d=I$ the derivative is exactly
$$
 E_v'=-2h\int v_\tau^2
  +\epsilon\int\big(\check v_\tau^2-|\nabla v|^2-M^2v^2\big)
  +\int (v_\tau+\epsilon\check v)F .
$$
This follows by integration by parts. For the cross term the two terms in $2h\check v v_\tau$ cancel, including the projection off the mean since $\int\check v=0$ in that case.

For variable coefficients use the multiplier $v_\tau+\epsilon\check v$ on the equation as written. Derivatives of $a,d$ in the energy and of $d,b$ in spatial integration give errors bounded by $C Z D_v$. For example $2\int b^i v_\tau\partial_i v_\tau=-\int(\partial_i b^i)v_\tau^2$, and its cross term is $-2\epsilon\int\partial_i(b^i\check v)v_\tau$. Replacing $\int a\check v_\tau v_\tau$ by $\int\check v_\tau^2$ costs at most $`\|a-1\|_\infty\|v_\tau\|_2^2`$. The spatial cross term differs from its flat value by the same type of estimate. This accounts also for the spatially constant velocity of a scalar. There is no term proportional to an undifferentiated scalar mean.

Choose $`\epsilon<h`$ small enough for equivalence. Sum the energies to obtain $\mathcal E\asymp Z^2$ and constants $c,C>0$ with
$$
 \mathcal E'\le-c\mathcal E+C\mathcal E^{3/2}.
$$
Taking initial energy small makes the derivative at most $-c\mathcal E/2$ for the entire bootstrap interval by continuity. Thus $Z(\tau)\le C_1 Z(0)e^{-c_1\tau}$ for fixed positive constants. The reduced equations are symmetric in their principal second-order parts, with a common uniformly hyperbolic metric. The ordinary quasilinear wave continuation criterion applies on each finite time interval. Scalar means remain bounded by integrating their exponentially decreasing velocities. There is no approach to the gauge or inverse-metric degeneracy threshold. The solution consequently continues for every $\tau\ge0$, with persistence of higher regularity for smooth initial data. The same multiplier on **one** scalar with the metric already controlled gives

```math
 \|\partial B(\tau)\|_{H^s}\le C_2 e^{-c_2\tau}\|\partial B(0)\|_{H^s}
```

in late coordinates. Indeed the scalar commutators are bounded by $`C Z\|\partial B\|_{H^s}`$ rather than requiring a source independent of $B$. This stronger estimate is needed in §5.

## 4. Returning to the actual potential and the physical spacetime

On the background choose a late slice on which $T_0>3$, with $Z(0)$ as small as desired in the new coordinates. On the whole preceding fixed interval, nearby solutions of the actual equations have nearby data. By Sobolev embedding and the decay just proved the subsequent change in $T$ at every coordinate point for the auxiliary potential-free problem is at most $C_3 Z(0)$. Choose the late slice and then the small launch amplitude to ensure $T>2.23$ throughout this auxiliary future. It therefore solves the actual equations with the original potential as well. No reactivation is possible. The time gradient of $T$ need only be timelike during switching, where it is a small perturbation of a strictly timelike gradient on a fixed interval.

The metric $q$ approaches $m$ with its first derivatives exponentially. The curves of fixed $X$ are timelike in the late region and have infinite future proper length. In fact the patch is future causally geodesically complete. For a future causal geodesic of affine parameter $r$ put $p=d\tau/dr>0$, $w=(1,dx/d\tau)$. The spatial components of $w$ are uniformly bounded by the cone estimate. The physical Christoffel symbol satisfies
$$
 \Gamma(g)^0_{\mu\nu} w^\mu w^\nu =
 h(1+|dx/d\tau|^2)+O(Z)
$$
uniformly on these velocities. The geodesic equation gives $d\log p/d\tau=-\Gamma(g)^0_{\mu\nu} w^\mu w^\nu\le-h/2$ at late times. Thus $dr/d\tau$ grows at least exponentially. No geodesic ends at an earlier finite $\tau$ since the same logarithmic derivative is bounded on compact intervals and the spatial slice is compact. The expansion supplies damping. The winding stress supplies the restoring term for the metric.

## 5. Why the late sign follows from a derivative

The scalar gradient decay and Poincaré imply $B(\tau,x)\to B_\infty$ uniformly, a spatial constant. On the fixed joining surface $B$ and its derivatives are $O(|\lambda|)$ by finite-time dependence and $B=0$ at zero amplitude. The individual energy estimate gives
$$
 \sup_x |B_\infty(\lambda)-B(\tau,x;\lambda)|
 \le C_4|\lambda|e^{-c_2\tau}.
$$
Divide by $|\lambda|$ first. For each fixed late coordinate time the limit as $\lambda\to0$ is the linearized reading on the unperturbed background. Varying the coordinate map does not change this derivative, since the background $B$ and its derivatives are zero. In the background the new time slices are homogeneous and their original conformal times go to infinity. Indeed the ratio of physical lapse to spatial scale approaches one in the late chart. Send $\tau\to\infty$ in the uniform tail estimate. We conclude
$$
 \lim_{\lambda\to0}\frac{B_\infty(\lambda)}{\lambda}
 =\lim_{\eta\to\infty}\partial_\lambda B(\eta,\cdot;0)=C_B>0 ,
$$
where the last inequality is proved in [Memory](Memory.md). There is a single $\lambda_0>0$ such that both signs survive for **all** $0<|\lambda|<\lambda_0$, including arbitrarily late times once transients have decayed. This is stronger than choosing a smaller pulse for each longer experiment. The analysis supplies no useful numerical lower bound on $\lambda_0$.

These are written PDE arguments. The algebra checks and Lean lemmas cover specified identities and implications only. A priority claim or a complete formalization of the continuation theorem has not been made.
