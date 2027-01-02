# Can closed journeys decide whether all signals share one cone?

**Bounded Observer R589 · A conditional reconstruction from arrival order**  
[Reproduce the calculations](common.py) · [Results](common.txt) · [Earlier record threshold](../Draft-R588/Horizon.md)

Put three stations on a steadily moving platform. At one station send two signals together, one round the triangle each way. Which comes back first? For a second test use just two stations. Send a red signal out and a blue signal back. Race that against blue out and red back. Each race ends at the starting station. Even a clock with an unknown strictly increasing display can register a tie.

In the model below, **ties for every triangle of a single kind and every two-leg race between kinds, at rest and at three independent drifts in three dimensions, force one Lorentz cone**. There is no supplied spatial norm. The proof also determines precisely what the tests leave free if a direction of motion is missing. The number of platforms is finite. The exact statement uses a continuum of journeys and a regularity assumption on the possible fronts. Section 5 gives a finite, approximate alternative even for fronts with corners.

Reliable communication alone allows unequal speeds, as in [R580](../Draft-R580/Web.md). The added physical hypothesis here is reversal symmetry of closed arrival times in translating arrays. Different carriers can violate it even if every individual transmission is perfect.

## 1. What counts as a journey

Events have common additive labels $(t,x)$ with $x$ in a $d$-dimensional real vector space $V$. Assume affine inertial motion, translation invariance in space and time and the availability of parallel station trajectories. These are substantial premises. A station follows a future ray $p$ and others follow translates of it. The reference ray is $p_0=(1,0)$.

For each available signal kind $s$, take a closed convex future cone $C_s$ with compact velocity section at $t=1$, strictly positive $t$ on its nonzero vectors and every tested ray in its interior. The cone describes earliest attainable arrivals including waiting. No inner product, inversion symmetry, smoothness or equality of the sections is assumed. Convexity can follow from concatenating legs of the same kind with negligible overhead in a scaling limit. In that case the criterion for a successful record must survive the concatenations.

For station offset $x$ write

```math
 T_{s,p}(x)=\min\{a:ap+(0,x)\in C_s\},\qquad
 D_{s,p}(x)=T_{s,p}(x)-T_{s,p}(-x).
```

Durations add during a journey, with no net differential latency from relays, reflection, conversion or clock electronics. Each species must be separately selectable along a leg. This can be an ideal leading-time law under dilation of all offsets, with smaller delays divided away. For a packet channel it needs a demonstrable success threshold on the **whole** trip. For example, in the independent checkpoint protocol of R588, one needs the product of the transfer probabilities times the input contrast to meet the final contrast threshold. The mere presence of a tiny early amplitude is insufficient.

Compare a closed route against its reverse, keeping the same carrier on each geometrical edge when reversed. The time gap is the sum of $D$ over the directed legs. In particular the two comparisons are

$$
 D_{s,p}(x)+D_{s,p}(y)-D_{s,p}(x+y)=0,\qquad
 D_{s,p}(x)-D_{r,p}(x)=0.
$$

The first uses one kind round a triangle. The second uses two kinds on one out-and-back route. For the second it suffices to test a connected graph of pairs. No timing from a distant clock enters either equality. A change in the choice of representative of each offset by a linear multiple of $p$ changes individual times and cancels in both races.

## 2. Exactly how many directions are required

Assume in this section that the cones are semialgebraic, meaning membership is a finite Boolean combination of real polynomial sign conditions. This includes polyhedral cones, ellipsoidal cones, and front models described by positivity of a linear matrix in event coordinates, by principal minors. It also includes a velocity body defined by

$$
 u(x)\le\lambda_{\max}(L(u))\quad\text{for every covector }u
$$

for a finite Hermitian linear pencil $L$. Indeed the excluded velocities admit a witness $u$ with $u(x)I-L(u)$ positive definite, a projection of polynomial inequalities. This uses the [Tarski–Seidenberg theorem](https://arxiv.org/pdf/0704.2891#page=8). Whether a given measurement can actually attain such a full velocity body has to be shown in that model.

**Theorem.** Suppose both races tie for every choice of offsets at rest and at $k$ linearly independent spatial drifts. Up to one common time change $t'=t-a(x)$ with $a$ linear, there is a common direct sum $V=U\oplus W$, with $U$ the span of the drifts, and a common positive definite quadratic form $Q$ on $U$ such that

```math
 C_s=\{(t',u+w):\ t'\ge\sqrt{Q(u)+N_s(w)^2}\}.
```

Here each $N_s$ may be any norm on the untested complement $W$ with semialgebraic unit ball. Conversely every such family gives the ties at all common interior drifts in $U$. In particular

* If $k=d$, the common cone is $t'\ge0,\ t'^2\ge Q(x)$. The single spatial quadratic form emerges from the comparison.
* If $k=d-1$, every individual cone is already quadratic because a norm in one dimension is a multiple of absolute value. Different species can still have different transverse speeds.
* If $d-k\ge2$, even one species can retain a genuinely nonquadratic transverse norm. For instance $N(w)=\sum_j|w_j|$ works.
* A bounded polyhedral velocity section of dimension at least two fails the test at rest or at any one nonzero drift. Otherwise its section on the drift and one transverse direction would have to be an ellipse after the common linear time change. A linear cut through a polyhedral cone cannot do that.

Only the first conclusion supplies a universal cone for separately accessible carriers. A single cone measured with all routing options enabled can hide any number of slower channels inside it.

### Proof by reflecting the journeys

At each tested $p$, the two equalities give a common additive half-difference $a_p=D_{s,p}/2$. It is real linear by positive homogeneity and oddness. The function $T$ is a continuous gauge because $p$ is interior. Define

$$
 \phi_p(bp+(0,x))=b-a_p(x),\qquad S_p Y=2\phi_p(Y)p-Y .
$$

This linear involution preserves each cone. In fact it sends $(b,x)$ in ray-adapted coordinates to $(b-2a_p(x),-x)$, and the arrival thresholds transform exactly this way. At rest take $t'=\phi_{p_0}(t,x)$. In these coordinates $S_0(t',x)=(t',-x)$ and $C_s$ has the form $t'\ge F_s(x)$ for a norm $F_s$. Its value is the positive even part of the old travel gauge. Subadditivity follows from convexity. In particular $t'$ stays strictly positive on each nonzero future cone. This step identifies the synchronization freedom.

Drop the prime. The other rays can now be normalized to $p=(1,v)$ because rescaling $p$ and inversely rescaling $\phi_p$ leaves $S_p$ fixed. Each drift changes by a positive scalar, so independence persists. For one such $v\ne0$ and one kind put $r=F_s(v)$ and $e=v/r$. Then $`0<r<1`$. The two rays $(1,\pm e)$ are the two boundary rays in the plane through $p_0,p$. The map $S_p$ interchanges them since it reverses the quotient modulo $p$ and fixes its interior ray. Substitution gives

$$
 \phi_p(1,\pm e)=\frac1{1\pm r},\qquad
 \phi_p(1,0)=\frac1{1-r^2}.
$$

Consequently $r$ and $e$ are common to all kinds. There is a common linear functional $\ell$ with $\ell(e)=1$ and $\phi_p(t,x)=(t-r\ell(x))/(1-r^2)$.

Write $x=b e+w$, with $\ell(w)=0$. By direct multiplication $S_pS_0$ fixes $w$ and acts on the two coordinates $t+b,t-b$ by multiplication by $z_0,z_0^{-1}$ where $z_0=(1+r)/(1-r)>1$. Write $B_z$ for the same formula with arbitrary $z>0$. So far only the single transformation $B_{z_0}$ has been inferred.

**From one motion to a continuum.** For fixed $Y$, membership of $B_zY$ in $C_s$ is eventually constant as $z\to\infty$. Each defining polynomial becomes a Laurent polynomial with eventually constant sign, including the identically zero case. But membership is unchanged by $z\mapsto z_0z$. Iterating sends every positive $z$ into the constant region. Thus all $B_z$ preserve each cone. This is the only use of semialgebraicity. No continuity of a family of available observer motions was required.

On the boundary $t=F_s(be+w)$, both $t\pm b$ must be nonnegative or a transformation would make time negative. For $t>|b|$ choose $z$ so the new longitudinal coefficient vanishes. Then $F_s(w)=\sqrt{t^2-b^2}$. For $t=|b|$ take a limit of transformations sending both longitudinal time coordinates to zero. Closedness then forces $w=0$. We have proved

$$
 F_s(x+c e)^2-F_s(x)^2=2c\ell(x)+c^2 .
$$

Now use the $k$ directions $e_i$ and their functionals $\ell_i$. Taking consecutive differences in either order gives $\ell_i(e_j)=\ell_j(e_i)$. For $u=\sum_i c_i e_i$, set $B(u,x)=\sum_i c_i\ell_i(x)$. Telescoping the preceding identity gives

$$
 F_s(x+u)^2=F_s(x)^2+2B(u,x)+B(u,u).
$$

At $x=0$ this proves $Q(u)=B(u,u)$ positive definite, hence $W=\bigcap_i\ker\ell_i$ is a complement. Restriction to $x\in W$ gives the formula. Conversely for any drift $v\in U$ with $Q(v)<1$, solving $t^2=Q(u+tv)+N_s(w)^2$ for the positive arrival gives $D_{s,p}(u+w)=2B(v,u)/(1-Q(v))$, linear and common. This proves the equivalence.

[Reversal.lean](Reversal.lean) checks the last linear step in any real vector space. If the squared travel functions share their polarization along every scalar multiple of the tested directions, the identity propagates to their span. Under full span and degree-two doubling it yields equality and a linear functional in the second argument of the polarization for every first argument. Symmetry supplies bilinearity. A further lemma checks the exact mixed-entry inversion. The arrival, regularity and limiting arguments are on paper. [Axioms](Reversal-log.txt). See also [a sufficient microscopic condition](Rings.md) and [echo calibration using only order](Echo.md).

## 3. Two distinct ways the inference can fail

**Unseen direction.** Use $F_A(x,y)^2=x^2+y^2$ and $F_B(x,y)^2=x^2+4y^2$. Any drift along $x$ passes both comparisons. At drift $(0,1/4)$ with displacement $(0,1)$ the mixed returns take $4/3+4/3=8/3$ and $4+4/5=24/5$. The difference is $32/15$ even though every single-kind triangle still ties. A race between the two channels tests a different physical statement from a triangle. Conversely a square velocity section $F(x,y)=\max(|x|,|y|)$ passes every resting test with identical copies. At drift $(1/3,0)$ the triangle with legs $(1,0),(0,1),(-1,-1)$ gives a gap of $1/4$.

**A recurring shape.** Without regularity even a planar single-species section can pass at rest and one nonzero drift while remaining nonelliptic. In the section $t=1$ take

```math
 |x|\le1,\qquad |y|\le f(x)=
 \sqrt{1-x^2}\,[1+\epsilon\cos(\omega\,\mathrm{artanh}(x))].
```

Set $f(\pm1)=0$, $\omega=2\pi/\log 3$ and $\epsilon=0.02$. Concavity follows from
$`f''(x)=-[1+\epsilon(1+\omega^2)\cos(\omega\,\mathrm{artanh}(x))]/(1-x^2)^{3/2}<0`$.
The profile is even. It cannot be an ellipse because the ratio to $\sqrt{1-x^2}$ oscillates. In homogeneous coordinates the bound on $|y|$ uses $\sqrt{t^2-x^2}$ and the same periodic factor in $\mathrm{artanh}(x/t)$. The map $B_z$ leaves the square root fixed and adds $\log z$ to that argument. Thus $B_3$ and $B_9$ preserve the cone. Each $B_zS_0$ has the involution form in the proof with $r=(z-1)/(z+1)$, so the triangles tie at drifts $1/2$ and $4/5$ along $x$. At $1/3$, corresponding to factor 2, the coordinate triangle gives a gap near 0.022348. The continuum of transformations does real work.

**Another sufficient test.** One can dispense with semialgebraicity if every probed direction supplies two positive drifts whose inferred factors have irrational log ratio. The values $r$ follow from the two-leg time for offset $v$ in the synchronized rest coordinates, since $F_s(v)=r$. The functional $\ell$ for the two drifts on the same axis must coincide. To see this, for either drift the boost powers imply $F_s(x)\ge|\ell(x)|$. Any supporting linear functional $j$ of $F_s$ at $e$ gives $j(e)=1$ and $j(x)\le F_s(x)$. For $w\in\ker\ell$ we have $(F_s(w),0,w)$ on the boundary in $(t,b,w)$ coordinates. Its boosted images have $t-b=F_s(w)z_0^{-n}$. Therefore $j(w)\le t-b$ tends to zero. Applying this to $-w$ gives $j(w)=0$. Thus $j=\ell$ uniquely. The two transformations belong to the same one-parameter family, and their integer products are dense in it. Closedness supplies all $B_z$. The remaining proof goes through unchanged. Exact irrationality is a design hypothesis unless established independently.

## 4. What a finite collection of races can certify

Suppose first that individual forms $F_s(x)^2=G_s(x,x)$ have been established independently and the common rest synchronization is fixed. Let $v_1,\ldots,v_d$ be a basis of interior drifts. For two species write $\Delta_{ij}$ for the mixed time gap at drift $v_i$ and offset $v_j$. Then

$$
 |(G_s-G_r)(v_i,v_j)|\le
 \tfrac12(|\Delta_{ij}|+|\Delta_{ii}|).
$$

Indeed put $b_s(v_i,x)=G_s(v_i,x)/(1-G_s(v_i,v_i))$. The mixed gap equals twice the difference of these quantities. Divide $b_s(v_i,v_j)$ by $1+b_s(v_i,v_i)$ to recover the matrix entry. Subtraction gives the bound because $|G_r(v_i,v_j)|<1$ by Cauchy–Schwarz. The row may be very small in a nearly degenerate basis. Times here are in the stated ray parameter. The equalities work even without a rate calibration.

For **unrestricted semialgebraic** fronts, no finite list of leg times determines exact quadratic shape in dimension at least two. Start with a ball. Every tested leg hits a specific boundary point. Intersect the ball with a symmetric strip that cuts away two small opposite caps missing every such point, keeping all drifts interior. The front remains convex, symmetric and semialgebraic. Each recorded time is still earliest because the velocity set only shrank and the old endpoint is retained. The clipped section is not an ellipsoid. This argument covers adaptive tests by preserving the complete transcript. The numerical example keeps 30 triangles unchanged before targeting the removed cap.

## 5. A bound from finitely many triangles, even with corners

Assume the rest synchronization has been fixed so each $F_s$ is a norm, and times, drifts and station displacements are calibrated in common affine coordinates. There is no smoothness or semialgebraic hypothesis here. The goal is to bound distance to a shared quadratic form in the coordinates supplied. This adds calibration requirements beyond a comparison of order alone.

Choose basis labels $e_i$ with $F_s(e_i)\le1$ for all kinds, and use the coordinate size $`|x|_1=\sum_i|x_i|`$. Use a finite $\rho$-net of $`|x|_1=1`$ in that size. Choose $0<\delta<1$ and test drift $\delta e_i$ in each direction. At each drift write $D_{s,i}$ for its earlier difference. The required readings are as follows.

1. For each net point $x$, take $y=x\pm\delta e_i$ in turn. Build $y$ one coordinate at a time. Each addition of the next coordinate vector to the partial sum supplies two legs of a triangle. Close the triangle and compare the two orientations, separately for each species. Require absolute gap at most $\epsilon$ for every test. Zero legs may be omitted.
2. Compare each species against a chosen reference with mixed two-leg races at offsets $e_j$ for all $i,j$. Require the same gap bound. If only one kind is used, omit this step.

Then there exists one symmetric matrix $A$ such that for every species and every $`|x|_1=1`$,

$$
 |F_s(x)^2-x^TAx|\ \le\
 B+2\rho(1+1/(1-\delta)),\qquad
 B=\frac{\delta}{1-\delta^2}+\frac{d\epsilon}{2\delta}.
$$

For a single kind replace $d$ by $d-1$ in $B$. The error scales like $\delta+\epsilon/\delta$ at fixed dimension before discretization. Very slow motion reduces the signal from a departure from quadratic shape.

### Why the bound tolerates nonsmooth fronts

Fix one kind, write $G=F^2$, $L_i=D_i/\delta$, and set $T_\pm=T_{p_i}(\pm y)$ at $p_i=(1,\delta e_i)$. The boundary equations are $T_\pm=F(y\pm\delta T_\pm e_i)$. Hence

$$
 L_i(y)=\frac{G(y+\delta T_+e_i)-G(y-\delta T_-e_i)}
                  {\delta(T_++T_-)} .
$$

This is an exact secant slope of $G$ along a coordinate line. For $y=x-\delta e_i$, the upper endpoint is at or below $x$ on that line because $T_+\le1$ follows from $F(x)\le1$. At $y=x+\delta e_i$, the lower endpoint is at or above $x$. Since $G$ is convex, any subgradient $g$ at $x$ satisfies

$$
 L_i(x-\delta e_i)\le g_i\le L_i(x+\delta e_i).
$$

A subgradient with $g(x)=2G(x)$ is $2F(x)$ times a supporting functional of $F$ at $x$ normalized to have dual norm one. Put $M_{ij}=L_i(e_j)$. Telescoping the measured triangle bounds and using odd homogeneity gives
$|L_i(y)-\sum_j M_{ij}y_j|\le(d-1)\epsilon/\delta$.
Directly along the drift $M_{ii}=2F(e_i)^2/(1-\delta^2F(e_i)^2)$. Therefore
$`|g_i-(Mx)_i|\le 2\delta/(1-\delta^2)+(d-1)\epsilon/\delta`$.
Multiplying by the coordinates of $x$, summing and halving bounds $|G(x)-x^TMx/2|$. Replacing $M$ by the reference matrix changes each entry by at most $\epsilon/\delta$ by the mixed test. This proves the bound $B$ on the net with $A=(M_{\rm ref}+M_{\rm ref}^T)/4$.

The entries of $M$ are at most $2/(1-\delta)$ in absolute value. For $y=e_j$ use the reverse triangle inequality on the two boundary equations to get $|T_+-T_-|\le\delta F(e_i)(T_++T_-)$, together with $T_\pm\le1/(1-\delta)$. Off the net, $F$ is 1-Lipschitz in coordinate size, and the quadratic form has Lipschitz constant at most $2/(1-\delta)$ on the unit ball. These give the stated extension.

### Recovering a matrix with one resting clock

The existence bound uses unobserved one-way differences. To exhibit a matrix from round trips alone, include $e_i$ and $(e_i+e_j)/2$ in the net. For the reference species read $F$ at those offsets by halving the resting return time. Define

$$
 R_{ii}=G(e_i),\qquad R_{ij}=2G((e_i+e_j)/2)-(R_{ii}+R_{jj})/2 \quad (i\ne j).
$$

Then every entry of $R-A$ has magnitude at most $3B$, so the bound with $R$ becomes $4B+2\rho(1+1/(1-\delta))$. If the resting squared times also have absolute error at most $\eta$, add $3\eta$. Neither fitted matrix is guaranteed positive definite for large errors. Check $R$ directly. Alternatively if $F_s$ has a known lower bound on the coordinate unit sphere whose square exceeds the error, the corresponding approximation is positive definite. No measured cone is claimed here.

For $d=3$, $\delta=0.005$, $\epsilon=0.000025$ and $\rho=0.0005$, the two bounds are about **0.01451** and **0.05201** in squared-time units, assuming exact resting measurements. Such a net can be very large. If each measured gap is already uncertain, use its absolute estimate plus a simultaneous error allowance in the choice of $\epsilon$. An independent upper bound on latency, clock, propagation and sampling errors is essential. A handful of small gaps supplies no such guarantee.

## 6. A realization and the limits of its meaning

For one concrete connection to [R588](../Draft-R588/Metric.md), take an independently selectable massive staggered branch with fixed $m>0$ and positive coefficients $c_i$. In the indicated continuum scaling, its cone for one scheduled reception per leg is

$$
 t\ge F(x),\qquad F(x)^2=\sum_i x_i^2/c_i^2.
$$

Here source and receiver windows can grow sublinearly in journey size, preparation and collection are ideal within those windows, and packet centres can be aimed with a calibrated schedule. To see the **upper speed bound**, separate any displacement outside the cone by a covector $u$ with $u(x)>t\sqrt{\sum_i c_i^2u_i^2}$. The R588 exponential half-space bound suppresses the probability of arrival for every launch when the journey is scaled by $L\to\infty$, the windows cost $o(L)$ in position, and grid spacing $h$ tends to zero. The positive linear margin dominates the window widths.

For **attainment**, fix a strictly interior velocity $v$. In the continuum the positive-energy branch has this velocity at

$$
 p_i=\frac{m v_i}{c_i^2\sqrt{1-F(v)^2}} .
$$

On the staggered grid take $h=1/L$ and a normalized smooth momentum packet of width $L^{-1/2}$ near that fixed momentum in the positive band. A smooth unit eigenvector on this shrinking patch comes by projecting a fixed vector with nonzero overlap and normalizing. The mass gap and smooth trigonometric formula give uniformly bounded eigenvector derivatives and energy Hessians there. The group velocity at the centre differs from $v$ by $O(h^2)$. Applying the position derivative to the evolved Fourier packet at time $Lt$ bounds the root mean square displacement from $Ltv$ by $O(\sqrt L)$, from the initial localization derivative and $L$ times the velocity spread. The finite cell offsets are harmless. Windows of radius $L^{3/4}$ in coordinate labels therefore collect probability tending to one. Truncating the initial packet to its corresponding window also costs vanishing norm. Boxes can be taken sufficiently large separately for each finite journey by convergence of the finite-range hopping series.

For any fixed ray and travel duration strictly above the predicted intercept, the displacement to the moving target divided by this duration is strictly interior. Apply the packet construction there and approach the earliest duration from above. Thus the result describes an infimum for transmission at any fixed required contrast strictly between zero and the available input contrast. A fixed finite number of such legs with fresh encodings can preserve the criterion, by the product rule in [Horizon](../Draft-R588/Horizon.md) or a union bound for errors. This is a possibility under those control assumptions. No autonomous timing device or continuous-monitoring bound has been constructed by this argument.

The same logic accommodates two independently selectable media with different $c_i$, which can give the numerical mixed-race failure in section 3. If an internal apparatus can only choose the fastest available combination of routes, it has lost the test between those species. Equality of an outer cone alone does not fix slower bands, rest gaps, the clock-rate law inside the cone, or a boost symmetry of the interacting dynamics.

## 7. A single-clock prediction for the geometry of velocities

After the full result in section 2 there is another observable. Two stations leave the same event on distinct future interior rays $p_i,p_j$. At elapsed reading $a>0$ on its own clock, station $i$ sends a fastest signal to $j$. Station $j$ reflects immediately, and $i$ receives it at reading $b$. Let $R_{ij}=b/a$. This time we need an affine clock along the sending ray with its zero at the common event. Its rate may be unknown and different at each station. No comparison of remote clock rates is needed.

Use the Lorentz bilinear form associated to $t'^2-Q(x)$ and normalize the two vectors to Lorentz square one for calculation. Write $c_{ij}=\langle p_i,p_j\rangle\ge1$. The outgoing null displacement, up to a common scale, is $u p_j-p_i$. Its positive future root obeys $u^2-2c_{ij}u+1=0$, hence $u=c_{ij}+\sqrt{c_{ij}^2-1}$. The return leg gives the same factor, so

$$
 R_{ij}=u^2=R_{ji},\qquad
 \tfrac12\log R_{ij}=\mathrm{arcosh}(c_{ij}).
$$

This is the standard hyperbolic distance on the unit future hyperboloid, also called relative rapidity. In particular different pairs can recover a shared geometry of **velocities** from their own echo ratios. This does not predict that ordinary three-dimensional spatial slices have negative curvature. For context on rapidity space see [arXiv gr-qc/0501070](https://arxiv.org/abs/gr-qc/0501070).

**Finite falsifier.** Set $C_{ii}=1$ and $C_{ij}=(\sqrt{R_{ij}}+1/\sqrt{R_{ij}})/2$. A complete table with $R_{ij}=R_{ji}\ge1$ can come from rays in this model with at most $d$ spatial dimensions exactly when $C$ has one positive eigenvalue and at most $d$ negatives. Necessity follows from the Lorentz Gram matrix. Conversely factor the symmetric matrix by spectral decomposition with the eigenvalue signs as the metric. Every vector has square one. All have the same time orientation since the pairings are positive, and a common sign change can make it future. This realizes the table, allowing coincident rays at ratio one.

In three spatial dimensions **five stations already give a determinant test**, $\det C=0$. If each inferred entry has absolute uncertainty at most $\epsilon_C$ and there are $n$ stations, every eigenvalue shifts by at most $n\epsilon_C$ by the operator norm bound and min-max. A fifth singular value above that margin rejects dimension three under the echo assumptions. The example in the script computes return times by ray intersection for five synthetic stations. Increasing just one reciprocal pair of ratios by 2% spoils the rank test. Other sources of failure include delay, nonlinear clocks, an incorrect common start, or a missing fastest channel. Fitting a small table cannot prove the universal cone.

## 8. Evidence and context

The [script](common.py) solves moving intercepts by order bisection independently of the quadratic arrival formula. It checks 324 mixed comparisons, nonorthogonal coordinates with a common synchronization change, transverse failure, the square and repeating profile, a hidden clipped cap, and 108 finite bounds including nonsmooth examples. These are synthetic controls. The estimates in section 5 use hypothetical simultaneous tolerances. No measurements or physical verification are claimed.

For context, [Minguzzi and Macdonald](https://arxiv.org/abs/gr-qc/0211091) study synchronization under a universal closed-path speed. [Minguzzi](https://arxiv.org/abs/1009.3005) treats synchronization when triangular loops have unequal travel times. [Papadopoulos and Troyanov](https://arxiv.org/abs/0807.0335) study the symmetrization of convex gauges in Hilbert geometry. In the terminology of [Jerónimo-Castro and Montejano](https://journalofconvexanalysis.com/articles/jca17042/jca17042.pdf#page=2), the involutions in section 2 give projective centres of symmetry in the velocity section. The argument here asks which shapes can survive a shared set of such tests and what a finite timing tolerance can imply. No priority claim is made.

The physical question left open is **why real, finite, freely drifting assemblies should pass the reversal tests**. Any solution must account for their construction, acceleration history, ability to select channels, synchronization resources and transfer errors. This deduction assumes the tests, the affine event structure and a limiting rule for arrivals. It does not derive dimension, gravity or the existence of such assemblies from boundedness alone.
