# A finite test for one energy surface across a whole patch

**Daniel John Murray · The Bounded Observer · R223 · Analytical draft for review**

[Guide](README.md) · [Numerical checks](stability.py)

Two measurements can determine a candidate energy surface **if** it is already known to be quadratic in energy and momentum. What warrants using the same candidate between laboratories? The triple experiment in R222 imposes a condition on third derivatives. Differentiating a noisy version twice to recover the exact proof could amplify arbitrarily small errors.

Here is a different test. Each laboratory measures the cost of small opposite momentum offsets. Transform that measured matrix once. Compare laboratories only in directions transverse to the line joining their settings. A fixed set of reference settings serves every laboratory, however fine the survey becomes. **If all the comparisons nearly agree, one quadratic equation fits the whole survey**, with a quantitative bound independent of the number of settings. A separate sign test distinguishes the massive continuation from two other possibilities that give equally good local agreements. There is a sharp precision limit to that distinction even for bands with finite maximum speed.

The calculations concern a single free carrier. They assume an additive momentum chart and common calibrated energy units. They make no claim that nature obeys the comparison rule. A norm in specified coordinates fixes error budgets and survey shape. The exact transverse comparison needs only the pairing between a displacement and a covector.

## 1 · The record and its connection to the interference experiment

Let $d\ge2$, $A(p)=D^2 E(p)>0$ and

$$
 B(p)=(\det A(p))^{1/(d+2)} A(p)^{-1},
 \qquad A(p)=(\det B(p))^{-1/2}B(p)^{-1}.
$$

Here $A$ acts on momentum displacements and $B$ on covectors. The determinant uses one fixed volume convention. A common linear coordinate change transforms $B$ as an inverse form times a common scalar. All the following exact zero tests are unchanged. The cost record is the even second difference of energy, divided by the squared offset, in the limit of small offsets. Section 5 gives a finite version.

For any two settings $p,p'$ compare

$$
 n^T[B(p')-B(p)]n,\qquad n\cdot(p'-p)=0. \tag{1}
$$

Why this power of the determinant? Let $\theta=\nabla\log\det A/(d+2)$ and define the symmetric cubic residual

$$
 T_{ijk}=E_{ijk}-\theta_i A_{jk}-\theta_j A_{ik}-\theta_k A_{ij}.
$$

In R222 Motion the balanced triples test exactly $T=0$. Direct differentiation **of the model** gives

$$
 D B[h]=h w^T+w h^T-(\det A)^{1/(d+2)}A^{-1}T[h]A^{-1},
 \qquad w=-B\theta . \tag{2}
$$

The scalar derivative of the determinant cancels the term proportional to $\theta\cdot h$. Both remaining $w$ terms vanish against any $n$ annihilating $h$. Thus the exact triple condition implies (1) vanishes on every straight segment in the patch. The finite comparison measures the integrated discrepancy without numerically differentiating $B$. An isolated segment can hide cancellations. The arrangement of the comparisons below is essential.

Here is also a quantitative conversion. At each $p$ use an $A$-orthonormal basis. Suppose each of the $2\binom d2+\binom d3$ angular sums of R222 Motion is bounded in absolute value by $\eta$. Then in that basis

```math
 \|T\|_F\le K_d\eta,\qquad
 K_d^2=3d(d-1)(4/9)^2+6\binom d3(8/9)^2.
```

Indeed, writing $C_{ijk}=E_{ijk}$ in this basis, subtract from the cubic $C[k,k,k]$ the polynomial $|k|^2\sum_i C_{iii} k_i$. The residual has zero pure cubes. The two angles in each coordinate plane give $|C_{ijj}-C_{iii}/3|\le4\eta/9$ for each ordered $i\ne j$ by summing the three unit rays. The plane with first axis $e_i$ and second axis $(e_j+e_k)/\sqrt2$ gives

$$
 \left|C_{iii}-\tfrac32(C_{ijj}+C_{ikk}+2C_{ijk})\right|\le4\eta/3,
$$

so $|C_{ijk}|\le8\eta/9$ for three distinct indices. Count the permutations in the squared tensor norm. The trace-free $T$ is the orthogonal projection away from the cubics $|k|^2$ times a linear functional, since contracting its last two indices gives zero. It has no larger norm.

Assume $A\le\Lambda I$ and $`\|B\|\le\beta`$ throughout a straight segment. By (2), contraction on $h,A^{-1}n,A^{-1}n$ in the $A$ norm gives

```math
 |n^T[B(p')-B(p)]n|\le
 K_d\eta\sqrt\Lambda\,\beta\,|p'-p|\,|n|^2. \tag{3}
```

This route needs the angular bound **throughout** the segment. Finite fringe contrast alone is insufficient without the remainder, packet and apparatus tolerances of R222. For example, let $D$ be one angular sum, $\delta$ the momentum scale, $T_f$ the flight duration and $g$ the retained fraction of the target cubic. Suppose a measured contrast $V$ differs from

```math
 \left|\int_1^2\exp(iT_f\delta^3 gD\,u^3/3)\,du\right|
```

by at most $e$ including all model and measurement errors. Integration by parts gives an upper bound $2/(T_f\delta^3|gD|)$ for the integral magnitude when $gD\ne0$, using the endpoint values and total variation of $u^{-2}$. Thus $V>e$ and a certified $|g|\ge g_0>0$ give $|D|\le2/[T_f\delta^3 g_0(V-e)]$. Take the largest such bound over the angular settings for $\eta$. In the centred recoil model of R222, two equal recoils retain $g=3/4$ while one symmetric recoil gives $g=0$. The latter becomes completely uninformative even at perfect contrast. The independent finite test below starts with measured second differences instead.

## 2 · The survey and the stability theorem

Write $p=p_0+Rx$ on the closed cube $`|x|_\infty\le1`$, with $R>0$. Use Euclidean coordinate norm $|\cdot|$ and operator norm $`\|\cdot\|`$ for estimates. Let $M(x)$ be any symmetric matrix record on a set $X$ in the cube. Include the origin, the $2d$ signed unit axes and the $4\binom d2$ signed two-axis corners. This is $1+2d^2$ reference settings, **19 in three dimensions**. They are shared by all other settings.

For every $x\in X$ and plane $`i<j`$ take the nine anchors $a=s e_i+t e_j$ with $`s,t\in\{-1,0,1\}`$. Use the single covector

$$
 n=-(x_j-t)e_i+(x_i-s)e_j
$$

in dual coordinates. Ignore $n=0$. Let $\epsilon$ bound every measured discrepancy $|n^T[M(x)-M(a)]n|/|n|^2$. This uses at most $9\binom d2$ scalar comparisons per setting once the matrices are available. Reusing one measured matrix in many comparisons requires a simultaneous bound on its error.

Construct $P_0=M(0)$ and write $D(x)=M(x)-P_0$. Compute

$$
 b_i=\tfrac14[D_{ii}(e_i)-D_{ii}(-e_i)],\qquad
 r_i=\tfrac12[D_{ii}(e_i)+D_{ii}(-e_i)],\qquad
 \rho=\tfrac12(\min_i r_i+\max_i r_i).
$$

**Finite stability theorem.** With $P(x)=P_0+bx^T+xb^T+\rho xx^T$,

```math
 \boxed{\ \sup_{x\in X}\|M(x)-P(x)\|\le16(d+1)\epsilon.\ } \tag{4}
```

No regularity is required of $M$, even when $X$ is infinite. Conversely this polynomial passes every transverse comparison exactly, since $n\cdot x=n\cdot a$. A uniform fit within $u$ therefore implies $\epsilon\le2u$ if $\epsilon$ is taken as the maximum discrepancy. No choice of the underlying mass or drift can rescue a fit below half that discrepancy. The upper constant is conservative. On real data one should also calculate the actual maximum residual for the reconstructed $P$, which can be much smaller. Exact agreement fixes all its coefficients by the displayed axis formulas.

### Proof

Fix a pair of coordinates, writing them as 1 and 2 in this proof. All anchor calculations use the corresponding two-by-two compression. For signs $\sigma,\tau=\pm1$, the comparison to zero gives $|D_{22}(\sigma e_1)|,|D_{11}(\tau e_2)|\le\epsilon$. The two other diagonal entries at these axes are $2\sigma b_1+r_1$ and $2\tau b_2+r_2$. Compare these two axes to each other with $n=(\sigma,\tau)$. Average the signed quadratic discrepancies over both independent signs. Both off-diagonal terms cancel because each depends on only one sign before multiplication by $\sigma\tau$. This leaves $|r_1-r_2|\le4\epsilon$, including the two transverse diagonal errors. This argument applies to every pair, so $|r_i-\rho|\le2\epsilon$ for every $i$.

Put $H=M-P$. All comparisons are unchanged, $H(0)=0$ and the axial diagonal residuals have magnitude at most $2\epsilon$ along the axis and $\epsilon$ across it. At a corner $(\sigma,\tau)$, comparing along coordinate lines to its adjacent axes gives

$$
 H_{ii}(\sigma,\tau)=r_i-\rho+u_i,\qquad |u_i|\le\epsilon \quad(i=1,2).
$$

The comparison to the origin with $n=(\sigma,-\tau)$ now gives $|H_{12}(\sigma,\tau)|\le4\epsilon$. The corner operator norms are at most $7\epsilon$ by row sums.

For the axial off-diagonal entry compare $(\sigma,0)$ to $(-\sigma,\tau)$ with $n=(\sigma,2\tau)$. The quadratic discrepancy is at most $5\epsilon$. Multiply by $\tau$ and average over $\tau$. The diagonal contributions fixed across both signs disappear, leaving at most $(1+4)\epsilon$ from $u_1,u_2$ and $4\cdot4\epsilon$ from the corner off-diagonal. Thus $4|H_{12}(\sigma,0)|\le26\epsilon$. Interchanging coordinates treats the other axis. Each axial compression has norm at most $9\epsilon$.

Finally fix any $x$, including one outside this plane, and put $z=(x_1,x_2)$ and $J(a_1,a_2)=(-a_2,a_1)$. The polynomial

```math
 f(a)=[J(z-a)]^T H(x)_{\{1,2\}}[J(z-a)]
```

has magnitude bounded by $\epsilon |z|^2$ at zero, $10\epsilon |z-a|^2$ on axes and $8\epsilon |z-a|^2$ at corners. These inequalities include $n=0$ by evaluation. The coefficient of $a_1^2$ is $H_{22}(x)$ and equals $[f(e_1)+f(-e_1)-2f(0)]/2$. It is at most $[10(|z|^2+1)+|z|^2]\epsilon\le32\epsilon$ in absolute value. The same holds for $H_{11}$. The mixed coefficient is $-2H_{12}(x)$, obtained by averaging $\sigma\tau f(\sigma,\tau)$ over signs. Thus $|H_{12}(x)|\le4(|z|^2+2)\epsilon\le16\epsilon$. Taking row sums over all $d$ coordinates proves (4).

## 3 · The surface behind the polynomial

Assume $P_0>0$ and $P(x)>0$ on the cube. Write $q=Rx$, set $s_0=\sqrt{\det P_0}$ and define

$$
 A_0=P_0^{-1}/s_0,\qquad
 \ell=P_0^{-1}b/R,\qquad
 c=s_0(\rho-b^TP_0^{-1}b)/R^2.
$$

Then the single fitted dispersion, with its value and slope at the origin removed, is

$$
 Q=q^TA_0q,\quad a=1+\ell\cdot q,\quad y=\sqrt{a^2+cQ},\qquad
 F(q)=\frac{Q}{a+y},\qquad
 \boxed{2aF+cF^2=Q.} \tag{5}
$$

In particular $F(0)=0$ and $\nabla F(0)=0$. The scalar $c$ decides which continuation is possible under the global assumptions of R222 Motion.

* For $c>0$ the radical is everywhere positive. $F=(y-a)/c$ is an affine term plus a massive square root. With $W=\ell\ell^T+cA_0$, complete the square to obtain the matrix $G=W/c^2$, centre $`q_*=-W^{-1}\ell`$ and mass $m=\sqrt{1-\ell^TW^{-1}\ell}/c>0$. Restoring a measured slope $v_0$ gives drift $\alpha=v_0-\ell/c$. A lower bound on the restored global energy requires and suffices that $\alpha^TG^{-1}\alpha\le1$, by comparing the asymptotic linear terms in every direction.
* For $c=0$ one obtains $F=Q/(2a)$ locally. If $\ell=0$ it is parabolic with unbounded velocity on the full chart. Otherwise $a$ vanishes somewhere.
* For $c<0$ the radical fails on a sufficiently long line with $\ell\cdot q=0$, available in dimension at least two. Local positivity does not settle the sign.

To verify (5), set $B_0=A_0^{-1}$, $b'=B_0\ell$, $\kappa=\ell^TB_0\ell+c$ and $\mathcal P=s_0P$. Then

$$
 \mathcal P=B_0+b'q^T+qb'^T+\kappa qq^T
 =(I+q\ell^T) B_0(I+\ell q^T)+cqq^T.
$$

The determinant relative to $B_0$ is $a^2+cQ$ by the rank-one determinant formula, first for $a\ne0$ and then by continuity. Positivity on the cube makes $y>0$. For $c\le0$, $a$ remains positive by connection to zero. For $c>0$, $y>|a|$ off the origin. This justifies the denominator. Differentiation yields

$$
 u=\nabla F=(A_0q-\ell F)/y,\qquad
 y F''=A_0-\ell u^T-u\ell^T-cuu^T.
$$

Direct substitution gives $\mathcal P u=q+(b'+\kappa q)F$ and $\mathcal P(\ell+cu)=y(b'+\kappa q)$. Multiplying the last Hessian equation on the left by $\mathcal P$ now gives the identity matrix on the right. Consequently

$$
 F''(q)=(\det P(x))^{-1/2}P(x)^{-1}.
$$

This is why (4) gives **one integrable surface**, even when experimental errors in the individual matrices do not come from any common energy. Conversely, the same computation applied to the patch equation in R222 gives precisely such a polynomial $B$. There is no invisible choice of a different quadratic at each setting. The absolute energy and the affine slope still require independent records.

## 4 · From measured points to the continuum

There are two routes with different inputs. Denote the true transformed matrix by $B_x=B(p_0+Rx)$.

**Direct finite survey.** Suppose $`\|M(x)-B_x\|\le\sigma`$ simultaneously on a finite $X$ of fill distance $h$ in the dimensionless cube. This means each point has a sampled neighbour within Euclidean distance $h$. Suppose $`\|B_x-B_z\|\le\omega(|x-z|)`$ for a known nondecreasing modulus $\omega$. Put $`u_X=\max_X\|M-P\|`$, bounded by (4). Then

```math
 \sup_{\rm cube}\|B_x-P(x)\|
 \le D_B:=\sigma+u_X+\omega(h)
       +2(|b|+|\rho|\sqrt d)h. \tag{6}
```

Use a nearest sampled point and bound both polynomial differences by expanding the products. For a rectangular grid, a second bound is available if every line parallel to a coordinate axis has $`\|\partial_{x_i}^2 B_x\|\le L_i`$. Interpolate the residual $B_x-P(x)$ multilinearly from the cell corners with largest step $h_i$ in each coordinate. Nonnegative interpolation weights sum to one. One-dimensional linear interpolation incurs at most $(L_i+2|\rho|)h_i^2/8$, by applying the scalar interpolation remainder to every unit-vector contraction. Telescoping the coordinate interpolations gives

$$
 D_B=\sigma+u_X+\tfrac18\sum_i(L_i+2|\rho|)h_i^2. \tag{7}
$$

Neither estimate differentiates a noisy record. Each requires a genuine regularity bound on the underlying band. Grid refinement alone supplies no such bound.

**Uniform angular bound.** Alternatively, suppose the angular premise of (3) holds on the whole cube. Only the reference matrices need be measured, each to error $\sigma$. In (4) take $X$ to be the entire cube, using the observed matrices at the anchors and the unknown exact $B_x$ elsewhere. Then (3) proves

```math
 D_B=\sigma+16(d+1)\left[2\sigma+2R\sqrt{d\Lambda}\,\beta K_d\eta\right] \tag{8}
```

is a valid bound. The needed angular premise could itself come from finite settings plus a calibrated modulus of the underlying trace-free norm. In that case replace $K_d\eta$ by its measured upper bound plus the variation allowed between samples. This is a conditional route from the triple interference response, without taking derivatives of the errors in the cubic.

### A relative prediction for energies and velocities

Take a verified lower bound $P(x)\ge m_P I$ on the cube. For $c>0$ a simple global choice is

$$
 m_P=\lambda_{\min}(P_0-bb^T/\rho)>0
$$

by completing the outer product with $\rho>0$. For other cases the minimum sampled eigenvalue minus $2(|b|+|\rho|\sqrt d)h$ is a sufficient bound when positive. Let $\zeta=D_B/m_P<1$, $\nu=1+d/2$ and $L_-=(1+\zeta)^{-\nu}$, $L_+=(1-\zeta)^{-\nu}$. Then

$$
 L_- F''(q)\le D^2 E(p_0+q)\le L_+ F''(q).
$$

Indeed $(1-\zeta)P\le B_x\le(1+\zeta)P$. Invert the matrices and bound their determinant ratios using the eigenvalues relative to $P$. Integrate twice along straight segments. For $E_\circ(q)=E(p_0+q)-E(p_0)-\nabla E(p_0)\cdot q$ this gives

$$
 \boxed{ L_-F(q)\le E_\circ(q)\le L_+F(q). } \tag{9}
$$

The same relative bounds apply to the cost above the tangent at **any** point of the cube, replacing $F$ and $E_\circ$ by their respective tangent-subtracted differences. This predicts held-out costs with no estimate of the absolute energy. Also

```math
 |\nabla E_\circ(q)-\nabla F(q)|
 \le \max(1-L_-,L_+-1)\,m_P^{-\nu}|q|
```

by integrating the operator-norm bound. If $D_B\ge m_P$ this estimate is inconclusive. A weakly resolved matrix can give an unstable mass law.

### Which sign has actually been identified?

Put $k=\rho-b^TP_0^{-1}b$. A positive point estimate need not exclude a local non-massive solution. Suppose an exact patch polynomial fits the reference records to tolerance $t$ in operator norm. Its coefficients $`P_0^*,b^*,\rho^*`$ must obey

```math
 \|P_0-P_0^*\|\le t,\qquad |b-b^*|\le e_b=\sqrt d\,t/2,
 \qquad |\rho-\rho^*|\le2t .
```

These follow immediately from the axis formulas. If $m_0=\lambda_{\min}(P_0)>t$, the inverse difference identity and triangle inequality imply

```math
 |k-k^*|\le
 2t+\frac{e_b(2|b|+e_b)}{m_0-t}
 +\frac{|b|^2t}{m_0(m_0-t)}. \tag{10}
```

If $k$ exceeds this bound then **every** exact quadratic compatible at that tolerance has positive $c$. A negative value below the negative bound excludes all massive candidates. The interval between the two decisions is unresolved by this bound. Use $t=\sigma$ when asking about exact laws within measurement error. If one allows additional physical mismatch, add it to $t$. The sign statement is conditional on compatibility. If $u_X\le t$ the constructed polynomial itself fits within tolerance. A large $u_X$ alone does not prove rejection, while a measured chord discrepancy exceeding $2t$ does.

## 5 · How much can be checked without a smoothness budget?

**From discrete costs to matrices.** Suppose the absolute errors on each energy observation are at most $v$, and a unit-direction fourth derivative bound $L_4$ holds on the offset segments. With momentum increment $a_0$, the centred second difference divided by $a_0^2$ has error at most

$$
 z=4v/a_0^2+L_4a_0^2/12 .
$$

Use the coordinate directions and both normalized sums and differences of each pair. Half the difference of the latter costs gives the corresponding mixed entry. Hence $`\|\widehat A-A\|\le dz`$. If the line between true and fitted matrices has spectrum in $[\lambda,\Lambda]$ with $\lambda>0$, a sufficient transformed error is

$$
 \sigma=\Lambda^{d/(d+2)}\lambda^{-2}
 \left(1+\frac d{d+2}\right)dz.
$$

Differentiate the algebraic transformation $A\mapsto B$ along this matrix line. Use $`|\mathrm{tr}(A^{-1}H)|\le d\|H\|/\lambda`$ and $`\|A^{-1}HA^{-1}\|\le\|H\|/\lambda^2`$. The spectral bounds can use measured extrema widened by $dz$. This is a forward error budget. Reducing offsets indefinitely at fixed energy precision makes it worse.

**A holdout test using convexity only.** Even if no fourth derivative or variation budget is credible, reserve direct energy readings to test the candidate independently. Here is a bound for the energy itself and for the interior velocity. It does not assume accurate curvature measurements. Choose any candidate $G_0(q)=F(q)+a_1+v_1\cdot q$ from (5) with verified $P\ge m_P I>0$, so $`0<G_0''\le K I`$ with $K=m_P^{-\nu}$. Fit the two affine terms in advance. Suppose $E(p_0+q)$ is convex on the cube and differs from $G_0$ by at most $w$ at every vertex of a uniform rectangular grid, including the measurement error in $w$. Let $H_i$ be the grid steps in **momentum units** with at least two intervals on each axis and $H^2=\sum_i H_i^2$. Then everywhere on the closed cube

$$
 -3w-\tfrac98 KH^2\le E(p_0+q)-G_0(q)\le w+\tfrac18 KH^2. \tag{11}
$$

For the upper bound apply convexity using the multilinear weights of the enclosing cell. The weighted squared vertex distance is at most $H^2/4$. Taylor expansion of the known candidate controls its interpolation excess. For the lower bound choose a grid vertex $z$ by taking the closest **interior** grid coordinate in each dimension. Then $|z_i-q_i|\le H_i$ and $2z-q$ is still in the cube. Convexity gives $E(p_0+q)\ge2E(p_0+z)-E(p_0+2z-q)$. Use the vertex lower bound at $z$, the established upper bound at $2z-q$, and the second difference of the candidate bounded by $K|z-q|^2$. This proves (11), including the boundary.

Let $U=3w+9KH^2/8$. At any point containing a ball of radius $l>0$ in the patch, every subgradient $`v_*`$ of the true band satisfies

```math
 |v_*-\nabla G_0(q)|\le 2U/l+Kl/2.
```

Apply the supporting-plane inequality in both directions a distance $l$ and expand the candidate. When it fits, $l=2\sqrt{U/K}$ for $U>0$ gives $2\sqrt{UK}$. Thus one can certify energies and interior velocities without imposing unverified bounds on the derivatives of the true band. This route pays for additional energy readings, and supplies no uniform curvature guarantee.

## 6 · Two unavoidable failures

**Opposite signs, identical transverse data.** Take $p_0=0$ and $E_c(p)=|p|^2/(1+\sqrt{1+c|p|^2})$ on the patch. Its Hessian eigenvalues in radial and transverse directions are $(1+c|p|^2)^{-3/2}$ and $(1+c|p|^2)^{-1/2}$. Thus $B_c=I+cpp^T$. All transverse discrepancies are zero, including when $c=0$ or $c<0$.

For fixed $0<\gamma<1/(dR^2)$ compare $c=\pm\gamma$. Even **all** the transformed matrices on the cube with uniform operator error $\sigma\ge\gamma dR^2$ admit the common record $I$. Below this error one corner distinguishes the two alternatives by contraction in its radial direction. The threshold is exact for this binary promise with arbitrary bounded matrix errors. It is specific to these records and this error convention.

Both alternatives can belong to globally smooth strictly convex bands bounded below with bounded speed. For negative $c$ choose radii $`\sqrt d R<r_0<r_1<1/\sqrt{\gamma}`$. Keep the radial second derivative unchanged through $r_0$, use a smooth cutoff to interpolate by a convex combination to $(1+r^2)^{-3/2}$ before $r_1$, then use that tail. Integrate twice with zero initial slope and value. The second derivative is positive and integrable, the tangential eigenvalue for $r>0$ is the positive slope divided by $r$, and the original analytic form holds near zero. Only the positive branch has the global massive continuation of its own patch equation. Both constructions share some finite upper bound on speed, so the existence of such a bound cannot make that choice.

**Unseen curvature.** Even accurate direct energies, velocities, Hessians and all jets at finitely many points do not ensure a uniform curvature bound. Start from $E_1$ and select an interval of positive radii inside the cube's inscribed ball avoiding all sampled radii. Add to the radial second derivative a smooth, narrow nonnegative bump of fixed small area minus a smooth wider one of the same area, both symmetric about the same interior radius and supported in the interval. Choose the common area small enough to maintain positive second derivative under the fixed subtraction. Their zeroth and first moments cancel, so integrating twice leaves the band unchanged outside the interval. The narrower bump can be made arbitrarily tall. Convexity, smoothness, the velocity bound and every sampled jet survive. This explains why (11) is an energy and velocity certificate and why (6)–(8) require more for curvature.

## 7 · What to test

1. Choose units and patch size. Fix which energies will be held out. Obtain the reference costs and transport their uncertainty through the matrix transformation.
2. Compute the transverse discrepancies, the one fitted polynomial and its actual residual. An excess over twice the joint matrix tolerance on any chord rejects every exact candidate at that tolerance.
3. Test positivity, the sign interval (10) and the restored drift. A compatible positive branch predicts the whole energy profile above each tangent. Report either a continuum error budget such as (6) or an independent energy comparison such as (11).
4. Move or enlarge the patch and test the predicted continuation before fitting again. A new failure can reveal limited coverage, broken calibration, or a different band. No bounded survey certifies an unobserved sector or a universal spacetime.

The [calculation](stability.py) exercises exact and perturbed records, the finite error bounds, a rejection, the sharp two-sign obstruction and a convex holdout test. On a synthetic three-dimensional grid of 729 settings with transformed matrix errors bounded by $0.00002$, the largest chord discrepancy is about $0.00003487$. The reconstruction error on the recorded matrices is $0.00003266$. The sign statistic is $0.115695$ with uncertainty at most $0.00004258$ for exact fits at the original error bound. The generating polynomial qualifies, even though the direct reconstruction has a larger residual than that bound. With the known second derivative budget of the synthetic band, (7) and (9) enclose the true tangent cost between $0.96995$ and $1.03137$ times the fitted one. A separate corrupted matrix with transverse error $0.01$ rejects every exact fit at that tolerance. These are synthetic checks of the argument. No physical measurements enter.
