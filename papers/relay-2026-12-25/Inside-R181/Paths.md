# Can clocks find routes through a space they cannot see?

**Daniel John Murray · Bounded Observer · R181 · Continuous waves on a metric graph**  
[Guide](README.md) · [Clock derivation](Clocks.md) · [Calculations](paths.py) · [Recorded run](paths.txt)

Two points can be connected by a short route through a junction and by a much longer direct link. The fastest signal alone misses the direct link. Can the clocks find it?

**Yes, given enough contacts and a specified wave law.** From the matrix of point resolvents derived in [Clocks](Clocks.md), each pair determines its shortest travel time even with cycles and exactly tied routes. A second part of the asymptotic counts the fewest massive junctions along a fastest route. With every vertex observed, the matrix also recovers longer links. Under stated conditions the clocks can instead sit on outer leaves, with every junction in the cyclic core hidden.

**There is a sharp limit on that conclusion.** Two selected clocks can return identical data for a tree and for a graph with two independent cycles. Which vertices are accessible matters even with perfect data. A further physical issue arises before doing any inversion. Attaching the clock directly to a point mass rigidly joined to strings would give a divergent vacuum loading in this model. We give the clock its own mechanical contact and use a finite local spring.

## 1. A model with no ambient coordinates

Take a finite connected metric graph with at least one edge. Each edge $j$ is an interval of positive **travel time** $\ell_j$, carrying a real displacement $u_j$ and positive constant weight $Z_j$. Multiple edges and edges returning to the same vertex are allowed. The coordinate on each edge measures propagation time at unit speed. For a string with constant density $r$, tension $T$ and physical length $L$, changing to this coordinate gives $\ell=L\sqrt{r/T}$ and $Z=\sqrt{rT}$. Those two combinations leave a length-speed ambiguity. No spatial embedding or angles are specified.

Require equal endpoint values at each vertex $v$, denoted by $x_v$. A junction may carry inertia $J_v\ge0$. All strings and junctions share a positive restoring frequency $m$. At each selected vertex $a$ in a nonempty set $S$ there is also a separate unit-inertia displacement $q_a$ with restoring frequency $\eta_a>0$, connected there by a spring $\rho_a>0$. All parameters are fixed as the clocks are read. These are parameters of the **hidden** linear medium. The visible clocks couple to the mechanical coordinates $q_a$ as in [Clocks](Clocks.md).

The kinetic norm and stiffness form defining the rest operator $K$ are

```math
 \begin{aligned}
 \|U\|^2 &=\sum_j Z_j \int |u_j|^2+
             \sum_v J_v |x_v|^2+\sum_{a\in S}|q_a|^2,\\
 \mathfrak k[U]&=\sum_j Z_j \int (|u_j'|^2+m^2|u_j|^2)+
                 \sum_v J_v m^2 |x_v|^2+
                 \sum_{a\in S}\big(\eta_a^2 |q_a|^2+\rho_a |q_a-x_a|^2\big).
 \end{aligned}                                                     \tag{1}
```

The integrals use travel time along each interval. The Hilbert space is the weighted direct sum of the edge spaces and atoms of positive inertia. A massless vertex has only a trace value. Impose the endpoint constraints on the form domain of edgewise $H^1$ functions. Endpoint evaluation is continuous in that norm by integration of the derivative. The constraints are closed, and the domain is dense since narrow linear ramps can set endpoint values with arbitrarily small edge $L^2$ cost. The form is closed, has a positive frequency floor $\min(m,\min_a\eta_a)$ and gives compact resolvent by compact embedding on finitely many intervals and finite-dimensionality of the atoms.

The causal travel metric is intrinsic. In the wave equation associated with (1), multiply each velocity by the same continuous spacetime weight at a junction, its endpoint traces and its contact. The boundary work cancels by the junction equation and the spring work contributes the derivative of the local spring energy. On an interval the flux has magnitude $|Z_j\dot u_j u_j'|$ at most the energy density. A nonnegative increasing weight of distance from the initial support minus time therefore gives nonincreasing weighted energy. Take the weight zero at nonpositive arguments. This proves vanishing outside the unit-speed cone, first for regular solutions, then by energy approximation. The graph distance here is the infimum of sums of travel times along routes.

Write $e_a$ for the unit vector of $q_a$. Our input is the matrix $G(s)$ of entries $g_{ab}(s)$ from [Clocks §5](Clocks.md),

$$
 G_{ab}(s)=\langle e_a,(K+s^2)^{-1}e_b\rangle,\qquad s>0.
$$

The contact is admissible for a finite vacuum response. Indeed $e_a$ belongs to the form domain and $\langle e_a,K^{1/2}e_a\rangle^2\le\mathfrak k[e_a]=\eta_a^2+\rho_a$ by spectral Cauchy–Schwarz. The form (1) also meets the positivity hypothesis for using two contacts at a time in [Clocks](Clocks.md). Replacing real data by their componentwise absolute values preserves the constraints and cannot increase the form, since the absolute value is a contraction across each spring. For a nonnegative source the unique minimizer of the shifted form minus twice its pairing with the source is therefore nonnegative. Resolvents preserve positivity, hence so does the heat flow by the strong spectral limit $(I+tK/n)^{-n}\to e^{-tK}$. The calculation below uses the positive real orientation of all displacements. A reversal in the convention for one port changes its row and column signs. In this model the intrinsic entries are strictly positive, so even entrywise magnitudes suffice once available.

## 2. Eliminate the strings exactly

Put $\tau=\sqrt{s^2+m^2}$. For fixed endpoints $x_u,x_v$ the minimizing displacement on edge $j$ in the shifted form $`\mathfrak k+s^2\|\cdot\|^2`$ solves $u_j''=\tau^2 u_j$. It is the sum of the two endpoint values multiplied by $\sinh(\tau(\ell_j-t))/\sinh(\tau\ell_j)$ and $\sinh(\tau t)/\sinh(\tau\ell_j)$ respectively. Integrating by parts gives the contribution to the vertex matrix

```math
 Z_j\tau
 \begin{pmatrix}
 \coth(\tau\ell_j)&-\mathrm{csch}(\tau\ell_j)\\
 -\mathrm{csch}(\tau\ell_j)&\coth(\tau\ell_j)
 \end{pmatrix}.
 \tag{2}
```

Add these blocks at the incident vertices, using both ends even for a loop, and add $\mathrm{diag}(J_v\tau^2)$. Call the result $A(\tau)$. It is positive definite by the positive energy at any nonzero vertex values. Denote its Schur complement after minimizing over unobserved vertices by $H$. With every vertex selected $H=A$.

Let $D=\mathrm{diag}(\rho_a)$ and $Q=\mathrm{diag}(s^2+\eta_a^2+\rho_a)$ on $S$. After the strings and unobserved vertices have been eliminated, the remaining block matrix on $(x_S,q)$ has diagonal blocks $H+D,Q$ and off-diagonal blocks $-D$. Solving with a source on the unit contacts yields

$$
 G^{-1}=Q-D(H+D)^{-1}D,\qquad
 Y=(Q-G^{-1})^{-1}=D^{-1}H D^{-1}+D^{-1}.
 \tag{3}
$$

Every inverse exists at $s>0$. This is a static resolvent identity. The time-dependent model still has the edge waves and the local couplings in (1).

For another useful expression eliminate the contacts first. Write $h_a=\rho_a/Q_{aa}$, and let $\lambda$ be diagonal on all vertices with $\lambda_a=\rho_a(1-h_a)$ on $S$ and zero elsewhere. Then

$$
 G_{ab}=\delta_{ab}/Q_{aa}+ h_a h_b W_{ab},\qquad
 W=(A+\lambda)^{-1}.
 \tag{4}
$$

### Why the finite spring matters

Put $z_v=\sum_{j\ni v} Z_j$ counting both ends of a loop, and let $`l_*>0`$ be the smallest edge length. At large $\tau$, (2) is diagonal to exponential accuracy,

```math
 A=\mathrm{diag}(J_v\tau^2+z_v\tau)+O(\tau e^{-\tau l_*}).
 \tag{5}
```

The same estimate holds for $H$ on its selected indices because the eliminated block has inverse norm $O(1/\tau)$. This follows directly from the positive diagonal leading term and a norm-convergent geometric series for its small relative correction.

Suppose instead that the contact is removed and a clock directly samples a constrained junction of positive inertia $J_v$. The normalized atom now has resolvent $`g=J_v(A^{-1})_{vv}`$, since unit vectors in the weighted space have coordinate $1/\sqrt{J_v}$. By (5), $1-s^2g=z_v/(J_v s)+O(s^{-2})$. For any unit vector $e$ the identity

```math
 \langle e,K^{1/2}e\rangle=
 \frac2\pi\int_0^\infty
 \big(1-s^2\langle e,(K+s^2)^{-1}e\rangle\big)\,ds
```

holds also for an infinite right side by the scalar integral and nonnegative spectral summation. Thus the direct atom has a logarithmically divergent frequency moment. The spring in (1) removes this specific obstruction while remaining local. A positive point mass by itself is insufficient here.

### Recovering the port parameters when they are unknown

Under the common restoring law in (1), ideal data determine even $m,\rho_a,\eta_a,J_a,z_a$ at the observed vertices. First (3) and (5) imply that $G^{-1}-s^2I$ tends to $\mathrm{diag}(\eta_a^2+\rho_a)$. This gives $Q$ and hence $Y$. Next

```math
 Y_{aa}=\alpha_a s^2+\beta_a s+\chi_a+\delta_a/s+O(s^{-3}),\qquad
 \begin{aligned}
 \alpha_a &= J_a/\rho_a^2,\quad \beta_a=z_a/\rho_a^2,\\
 \chi_a &=m^2\alpha_a+1/\rho_a,\quad
 \delta_a=m^2\beta_a/2 .
 \end{aligned}                                                    \tag{6}
```

Read the coefficients successively by subtracting the preceding terms and rescaling. Since $\beta_a>0$, $m^2=2\delta_a/\beta_a$, then $1/\rho_a=\chi_a-m^2\alpha_a$. All selected ports must give the same $m^2$. This recovers the remaining parameters and $H=D Y D-D$. The separate calibration depends on the unit contact normalization and the absence of an independent unknown junction restoring term. The asymptotics can require high precision.

## 3. Travel times despite cycles

Let $d(a,b)$ be the minimum route length from distinct selected vertices $a$ to $b$. Then

$$
 \boxed{\displaystyle d(a,b)=-\lim_{s\to\infty}\frac{\log G_{ab}(s)}s .}
 \tag{7}
$$

All logarithms use fixed units. A fixed reference scale inside the logarithm makes no difference. No separation or irrationality of lengths is required.

**Positive walk expansion.** Split $A+\lambda=B-C$. Use the diagonal
$B_v=J_v\tau^2+\lambda_v+\sum_{j\ni v}Z_j\tau\coth(\tau\ell_j)$.
For each directed traversal of edge $j$ add $Z_j\tau\mathrm{csch}(\tau\ell_j)$ to $C$ at the corresponding row and column. A loop has two directed traversals back to the same vertex. Row sums of $B^{-1}C$ are at most $`\mathrm{sech}(\tau l_*)<1`$, by comparing each edge term to its diagonal contribution. Hence

$$
 W_{ab}=\sum_{P:a\to b}
 \frac{\prod_{j\in P}Z_j\tau\mathrm{csch}(\tau\ell_j)}
      {\prod_{v\in P} B_v} .
 \tag{8}
$$

The sum counts all walks, with every visit included in the denominator, by expanding $(I-B^{-1}C)^{-1}B^{-1}$. It converges and is positive by connectivity. Repeated bounces on an interval have already been included in its hyperbolic functions. Signs cannot cancel a shortest route.

**Finite bounds.** Suppose that $`l_*`$ is a known positive lower bound on lengths. Take upper bounds $J_+,z_+,\rho_+$ on junction masses, incident weight sums and contact stiffnesses, and positive lower bounds $Z_-,z_-$ on individual weights and incident sums. Define

```math
 B_* =J_+\tau^2+z_+\tau\coth(\tau l_*)+\rho_+,\qquad
 c=\min(1,2Z_-\tau/B_*).
```

A shortest walk of length $d$ has at most $`d/l_*`$ edges. Since $\mathrm{csch}(x)\ge 2e^{-x}$, its term alone gives $`W_{ab}\ge B_*^{-1}\exp[-(\tau-\log(c)/l_*)d]`$.

For the other direction, take $0<\xi<\tau$ with $`r=2e^{-\xi l_*}/(1-e^{-2\tau l_*})<1`$. Multiply every traversal weight in $B^{-1}C$ by $e^{(\tau-\xi)\ell_j}$. The row sums are now at most $r$ using $B_v\ge z_v\tau$. In the modified expansion every walk has gained at least $e^{(\tau-\xi)d}$. Its sum is at most $1/[z_-\tau(1-r)]$. Therefore, given positive bounds $W_-\le W_{ab}\le W_+$ from (4),

```math
 \boxed{
 \max\!\left(0,\frac{-\log(B_*W_+)}{\tau-\log(c)/l_*}\right)
 \le d\le
 \frac{-\log(z_-\tau(1-r)W_-)}{\tau-\xi}.}
 \tag{9}
```

For instance fix $`\xi=\log(4)/l_*`$ and take $\tau>\xi$. With exact data these estimates prove (7) since $\tau/s\to1$, $h_a h_b$ decays only as a power of $s$, and all additional logarithms grow at most as $\log\tau$. At fixed **absolute** error the lower signal bound $W_-$ can vanish. Larger $s$ need not give a better measurement.

### One more observable in the leading term

For each shortest path $P$ count its positive-inertia vertices, including the ends, as $r(P)$. Let $r_0$ be the smallest such count among shortest paths. Set $a_v=J_v$ if positive and $a_v=z_v$ otherwise. Then

```math
 \lim_{\tau\to\infty}e^{\tau d}\tau^{1+r_0}W_{ab}
 =\sum_{\substack{P:\ \ell(P)=d\\ r(P)=r_0}}
      \frac{\prod_{j\in P}2Z_j}{\prod_{v\in P}a_v}>0 .
 \tag{10}
```

Indeed $B_v$ is asymptotic to $a_v\tau$ or $a_v\tau^2$ according to the absence or presence of inertia. Each edge contributes a factor asymptotic to $2Z_j\tau e^{-\tau\ell_j}$. Only finitely many walks have length below any finite bound. Thus all longer walks have length at least $d+\epsilon$ for some $\epsilon>0$ and the modified expansion used in (9) suppresses their total exponentially after the rescaling. This proves (10). The power law determines $r_0$. The coefficient is a weighted sum, generally insufficient to count individual routes.

### What distances alone imply

On a tree with every leaf observed, the travel distances reconstruct the intrinsic tree up to unmarked subdivisions. Fix a root leaf $o$. Make one interval of length $d(o,a)$ for each other leaf $a$. Identify the intervals for $a,b$ along the initial length $(d(o,a)+d(o,b)-d(a,b))/2$. In any realizing tree this is exactly the common route from the root before the two paths separate, since the remaining path segments add to $d(a,b)$. The union covers every edge. This proves uniqueness in the tree class.

For any four observed vertices in a tree the largest two of the three sums of opposite pair distances agree. Prune off the four terminal segments of their minimal subtree. Each sum counts those segments once and the two larger sums also traverse the central segment twice. A segment may have zero length. A strict unique largest sum outside error intervals therefore rules out every tree. Passing this test does not exclude cycles.

## 4. Recovering links which lose the race

Suppose every vertex is selected. The matrix $A=H$ is then known by (3) and (6), including its diagonal. For distinct vertices,

$$
 -A_{uv}(\tau)/\tau=\sum_{j:u\leftrightarrow v} Z_j
                  \mathrm{csch}(\tau\ell_j).
 \tag{11}
$$

A zero function means no edge. Otherwise its exponential decay gives the shortest **direct** length between those vertices, even if that length is longer than a detour. Multiplying by the compensating exponential and taking the limit gives twice the sum of the weights at that length. Subtract their entire hyperbolic term and repeat. Since the graph is finite this identifies every distinct direct length and its total weight. Coincidences between a length and a harmonic of a shorter length create no ambiguity.

After subtracting the known contributions of ordinary edges and junction masses, the remaining diagonal divided by $\tau$ is $\sum_{\rm loops}2Z_j\tanh(\tau\ell_j/2)$ from (2). Subtract it from its limiting constant. The result $\sum_{\rm loops}4Z_j/(e^{\tau\ell_j}+1)$ gives the loop lengths and their combined weights by the same procedure.

Thus a simple graph is determined completely in travel coordinates. With loops or parallel links the exact equivalence is aggregation at equal endpoints and equal length, including for loops. Different decompositions of a total weight at equal length give exactly the same matrix by (2). Specifying one common known weight per edge would fix multiplicities as well.

### Just two shifted frequencies in a calibrated simple graph

If $m,\rho_a,\eta_a$ are independently known and the graph is simple with every vertex selected, two values of the matrix suffice. Choose $\tau>m$ and use the two real resolvent parameters corresponding to $\tau,2\tau$. For each present edge put $x=-A_{uv}(\tau)/\tau$, $y=-A_{uv}(2\tau)/(2\tau)$. Equation (11) gives

```math
 \ell=\frac1\tau\mathrm{arcosh}\,\frac{x}{2y},
 \qquad Z=x\sinh(\tau\ell).
 \tag{12}
```

Absent edges have $x=y=0$. The remaining diagonal at either value gives $J_v$ by subtraction and division by the squared shifted frequency. The two **resolvent** values here may each require many clock readings. They are not two experimental shots.

For a finite error check use the maximum absolute row-sum norm. At each frequency let $`\|\widehat G-G\|\le\epsilon`$, $`a=\|\widehat G^{-1}\|`$, $`b=\|(Q-\widehat G^{-1})^{-1}\|`$. If $a\epsilon<1$ and $b\delta<1$ with $\delta=a^2\epsilon/(1-a\epsilon)$, then

```math
 \|\widehat A-A\|\le\|D\|^2\frac{b^2\delta}{1-b\delta}.
 \tag{13}
```

Apply the geometric series bound for an inverse perturbation first to $\widehat G$ and then to $Q-\widehat G^{-1}$, and use (3). Divide each bound by the respective shifted frequency to get errors on $x,y$. A positive lower bound proves a link is present. If $y$ stays positive, (12) uses the lower $x$ with upper $y$ for the lower length bound and the opposite endpoints for the upper bound. Enforce the exact ratio constraint $x/(2y)\ge1$. To certify absence with error, one needs a lower bound on a present signal, for example from $Z\ge Z_-$ and $\ell\le L_+$.

## 5. Recovering a whole cyclic core with clocks only on leaves

Here is a sufficient sampling condition with **no direct clocks on the core vertices**. Assume that each selected vertex is a leaf joined by one edge to the unobserved core. Every core vertex must have at least one such leaf. The grouping of leaves by their targets, their edge lengths and the core itself are all unknown. Require each target $v$ either to have positive junction inertia or to satisfy $z_v\ne 2Z_a$ for every attached probe edge of weight $Z_a$. This excludes zero leading reflection in the calculation below. For equal edge weights the second condition holds at every junction of degree at least three.

From (6) read the selected inertia and the weight $Z_a=z_a$ of each leaf edge. Subtract the selected inertia terms $J_a\tau^2$ from $H$, calling the result $H_0$. Let $U$ be the hidden incidence matrix with a single 1 per row in the column of that leaf's target. Define diagonal matrices
$P_{aa}=Z_a\tau\coth(\tau\ell_a)$ and
$T_{aa}=Z_a\tau\mathrm{csch}(\tau\ell_a)$.
Let $A_c$ be the core vertex matrix with all leaf edges removed. Minimizing the full vertex form over the core gives

$$
 H_0=P-T U(A_c+U^T P U)^{-1}U^T T .
 \tag{14}
$$

**First recover the leaf lengths.** For a leaf at $v$,

```math
 H_{0,aa}/\tau-Z_a
 = e^{-2\tau\ell_a}
 \begin{cases}
 2Z_a+o(1),& J_v>0,\\
 2Z_a-4Z_a^2/z_v+o(1),& J_v=0 .
 \end{cases}
 \tag{15}
```

Indeed $`(A_c+U^T P U)^{-1}_{vv}`$ is asymptotic to $1/(J_v\tau^2)$ or $1/(z_v\tau)$ by (5) on the core block of the full graph. Insert this in (14) and use $\coth(t)-1\sim2e^{-2t}$ and $\mathrm{csch}(t)\sim2e^{-t}$. The assumed nonzero coefficient makes minus the logarithm of the absolute residual divided by $2\tau$ tend to $\ell_a$. This argument can fail at an impedance-matched continuation, such as a degree-two massless vertex on a uniform string.

**Next discover which leaves share a target.** The known matrix

$$
 B=T^{-1}(P-H_0)T^{-1}=U(A_c+U^T P U)^{-1}U^T
$$

has identical rows exactly for leaves with a common target. In fact $B_{ii}+B_{jj}-2B_{ij}$ is a positive-definite quadratic form of the difference of the two target vectors. It vanishes exactly when these vectors coincide. A single $s>0$ suffices for this grouping with exact data.

**Finally expose the core.** Keep one row and corresponding column per group. Since every core vertex is reached, the reduced matrix is $(A_c+U^TPU)^{-1}$ up to simultaneous relabelling. Invert and subtract $U^T P U$ to obtain $A_c$. This yields the whole core by §4, including its cycles and its junction masses. For the latter the leading $\tau^2$ coefficient on its diagonal is the mass. The coverage assumption is essential to this argument. An unrepresented vertex would still be eliminated in a Schur complement.

## 6. Equal observations with different numbers of cycles

Take unit lengths and weights, zero junction inertias, common $m>0$, and the same two mechanical contacts at leaves $a,b$ in both graphs. Join $a,b$ to one central vertex $o$. Attach three identical branches. In branch $j$ join $o$ to $x_j$ and join $x_j$ to two leaves $y_j,h_j$. This is a tree. Now identify $h_1,h_2,h_3$ into a single vertex $h$ and leave every edge unchanged. The resulting graph is simple with no degree-two vertices. It has 11 edges and 10 vertices, hence two independent cycles.

For any fixed values at $a,b$, the strictly positive vertex form has a unique minimizing extension in the tree. Permuting the three branches fixes the data, so the three values at the $h_j$ coincide. Identifying those vertices just imposes this equality on the allowed extensions, without changing the attained minimum. The contact matrix $H$ and thus $G$ agree for **every** $s>0$. The proof also works for arbitrary positive common lengths or weights within each permuted edge family.

This is stronger than equality of distances. The point resolvent determines the projected spectral measures by uniqueness of the transform. To see this directly, for an entry integrate $(\lambda+s^2)^{-1}$ against its finite spectral measure of $K$. Derivatives in $s^2$ at one give all positive integer moments of $(1+\lambda)^{-1}$, and the zeroth moment is known from orthonormality. Polynomial approximation on $[0,1]$ gives uniqueness, also for signed off-diagonal measures. Consequently the converse in [Clocks](Clocks.md) gives identical visible clock histories at these two contacts. The example leaves some terminals unobserved and violates the coverage hypothesis of §5.

## 7. A reproducible numerical check

Run `python paths.py` with assertions enabled. The [script](paths.py) uses only Python's standard library with 144-digit decimal working precision. It solves the full augmented vertex equations to produce synthetic port data. [The transcript](paths.txt) records the checks.

* In a four-vertex graph a direct edge of length $2.25$ loses to two routes of length $1.25$. Only one of those fastest routes has the minimum number of positive-inertia junctions. The predicted scaled coefficient in (10) is $20/7$. The bounds (9) tighten as $\tau$ grows, while $G_{03}$ falls below $10^{-152}$ at $\tau=256$. This exposes the precision cost.
* A separate high-precision fit checks (6) at one of two observed vertices. It uses $s=10^{40}$ for the leading port limit and four large finite arguments for the coefficients. Exponentials below $e^{-900}$ are dropped only in this fit. This is an asymptotic illustration.
* With all four vertices selected and calibrated, perturb each measured diagonal by $\pm10^{-10}$. At $\tau=2,4$, (13) and (12) bound the longer direct edge between $2.2477$ and $2.2523$ to outward rounding. The absent link check assumes weights at least $0.8$ and lengths at most $2.25$.
* Four leaves recover a hidden triangle, with two leaves sharing one vertex. To test the finite extraction separately from the continuum limit, this replay rounds the lengths estimated at $\tau=64,128$ to a stipulated grid of eighths. The theorem uses no grid.
* The two graphs in §6 agree to within $10^{-90}$ in row-sum norm at five sample points. The equality at every argument follows from the minimizing extensions.

These are checks of the algebra and numerical conditioning. They do not establish attainable clock precision, a universal graph law, or the physical geometry of our universe. The finite inequalities are analytic. The decimal replay does not implement rigorous rounding intervals.

## 8. Relation to prior work

Walk expansions for resolvents and heat kernels have an established literature. [Kostrykin, Potthoff and Schrader](https://arxiv.org/abs/math-ph/0701009) give walk representations under spectral-parameter-independent local scattering conditions. Our expansion (8) comes directly from positive vertex elimination at real $s$ and allows inertial junctions. [Avdonin and Edward](https://www.aimsciences.org/article/doi/10.3934/nhm.2021008) study inverse problems on metric trees with attached masses using boundary and interior data. [Avdonin](https://doi.org/10.1016/j.ifacol.2019.08.010) discusses identification on graphs with cycles using wave control and peeling methods. The calculations above state the specific assumptions and observations used here. No priority claim is intended.
