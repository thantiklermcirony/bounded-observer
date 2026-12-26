# Finite observers can test the Einstein form without differentiating their readings

**Daniel John Murray · The Bounded Observer · R234 · Conditional analysis for review**

[Guide](README.md) · [Exact comparison certificates](stability.py) · [Saved output](stability.txt)

Two experimenters pass through an event at opposite speeds. Average the energies they measure. That average has a simple dependence on speed even when no one knows the pressure. With specially matched geometries, different pairs of experimenters have to agree on the same readings. These agreements put a numerical limit on how far the stress can depart from the Einstein form.

This is a finite alternative to the moving-observer part of R233. It needs **only energy readings** together with spatial geometry. There are no derivatives of an unknown response function and no momentum meter. The trade is demanding. Certain curvature records must be available, matched in multiple ways, and their estimated energies must agree within a stated tolerance. Section 6 constructs possible records with positive, freely falling matter. Neither their availability in nature nor the ability to prepare and measure them follows from boundedness.

## 1 · What the test certifies

Use four-dimensional Lorentzian geometry, signature $+---$, and a fixed definition of the symmetric material stress $T$ including instruments. Normalize curvature and stress by fixed positive units. A future unit normal $n$ measures $\rho=T(n,n)$. In a spatial orthonormal frame write

```math
 D=-\big(R(B_i,B_j)\big)_{ij},\qquad
 (B_1,B_2,B_3)=(e_2\wedge e_3,e_3\wedge e_1,e_1\wedge e_2).
```

Here $R(u\wedge v,w\wedge z)=R_{abcd}u^av^bw^cz^d$ with $`R^a{}_{bcd}=\partial_c\Gamma^a_{db}-\partial_d\Gamma^a_{cb}+\cdots`$. Then $`G(n,n)=\mathrm{tr}\,D`$ by contraction. This is an identity in curvature, independent of a field equation. The minus sign changes the sign of the block called $C$ in R233. Gauss makes $D$ available in principle from spatial geometry and its normal rate. Section 5 explains the resolution needed for one version of such a record.

**Finite comparison theorem.** Choose any finite list of target observers. Give each a nominal label consisting of the three eigenvalues of $D$, each in $[1.1,1.2]$. Add the comparison observers specified in sections 2 and 3. Require the following.

1. Every label agrees with the actual eigenvalues to within $\delta$ per entry after ordering. The additional labels may reach $[1,1.3]$. The labels and rapidities of the comparisons are chosen to implement the indicated arithmetic, without looking at their energy readings.
2. Readings at each comparison event are projections of the **same** tensor there onto the specified moving normals. Distinct events can have different tensors.
3. Assign one number $f$ to each unordered nominal label in the finite list. Every true energy at that label is within $\epsilon$ of the assigned number. This is a consistency test. For measured energies known within $\sigma$, take the midpoint of the largest and smallest observed values per label. If the greatest within-label spread is $d$, the hypothesis holds with $\epsilon=\sigma+d/2$. All errors including targeting the intended normals must be covered.

There are two common constants $a,b$, computed from the two fixed reference labels in section 3, such that at every target

$$
 \left|T(n,n)-aG(n,n)-b\right|\le
 \mathcal E=\frac{169}{3}\epsilon+3|a|\delta . \tag{1}
$$

No assumption of small higher derivatives of $f$ enters the estimate. The two reference readings must differ to give a nonzero $a$. With the additional target directions of section 4, this gives **componentwise bounds on the full tensor** $T-aG-bg$.

The interval and constants are one explicit choice. In particular a constant offset in the material energy can always trade against $b$. The bound applies to the tested events and orientations. If the same requirements hold throughout an entire interval of labels with common $f$, the estimate holds throughout. Observing a finite grid does not imply that extension.

## 2 · The comparison events

For a boost in the $n,e_1$ plane use $`n_\pm=\sqrt{1+z}\,n\pm\sqrt z\,e_1`$ where $z\ge0$ and ordinary speed squared is $z/(1+z)$. Tensor bilinearity alone gives

$$
 \overline\rho(z)=\frac{T(n_+,n_+)+T(n_-,n_-)}2
                 =\rho+z(\rho+S_{11}),\qquad S_{11}=T(e_1,e_1).
$$

The unknown momentum cancels exactly. If a chord of nominal labels $P\to Q$ is measured at parameters $\theta\in[0,1]$, this means one event with both moving normals at $`z=\theta z_*`$, the same label $(1-\theta)P+\theta Q$ for both, and endpoint readings at $\theta=0,1$. One reading suffices at zero. We allow any common $`z_*>0`$ per event. Assign coordinates **before** sorting labels. The energies are compared after sorting. At every sampled parameter the chord residual satisfies

$$
 \left|f((1-\theta)P+\theta Q)-(1-\theta)f(P)-\theta f(Q)\right|
 \le \eta,\qquad \eta=2\epsilon . \tag{2}
$$

This follows by inserting the three even averages and using their exact linear relation. Pressure uncertainty does not amplify (2), since the unknown slope cancels. Uncertainty in the rapidity or in whether rays probe the same event must still be priced.

Set $h=1/10$, $L=1+h$. Represent target labels as $(L+hu,L+hv,L+hw)$ for $u,v,w\in[0,1]$. Write $F(u,v,w)$ for the assigned value. For a fixed first coordinate $x\in[0,1]$, define an oblique grid with

$$
 P_x(s,t)=(L+hx,\ 1+h(2s+t),\ 1+h(s+2t)),
 \qquad g_x(s,t)=f(P_x(s,t)),\qquad 0\le s,t\le1.
$$

A target $F(x,v,w)$ lies in this grid at

$$
 s=(1+2v-w)/3,\qquad t=(1+2w-v)/3.
$$

Both nonconstant entries grow on each chord below. That choice lets positive kinetic matter supply the comparisons. No negative-pressure directions are required.

For any list of requested pairs $(v,w)$ on this grid, use the following events.

* The bottom and top edges in $s$ at $t=0,1$. Sample the endpoints, the midpoint and all requested $s$ values.
* The diagonal $(s,t)=(q,q)$. Sample $q=0,1/3,1/2,1$.
* A vertical chord in $t$ at $s=1/2$, with its midpoint, and one at each requested $s$ with its requested $t$ values. Include endpoints.

For the target $(u,v,w)$ use the grid $x=u$ with requests $(v,w),(0,0),(1,0)$, and the grid $x=0$ with requests $(u,0),(u,1)$. This requires at most **13 comparison events and 143 energy projections** per target normal, before sharing common records. The numbers are sufficient counts. The sample at $1/3$ will improve the estimate.

## 3 · Eliminate the unknown responses

On a fixed grid abbreviate the corner values by $A=g(0,0)$, $B=g(1,0)=g(0,1)$, $C=g(1,1)$. The middle two labels differ by a permutation. Apply (2) first to the vertical and then to its two edge values. Thus at each requested point and at the centre,

```math
 \begin{aligned}
 g(s,t)&=(1-s)(1-t)A + mB + stC + E_x(s,t),\\
 m&=s+t-2st,\qquad |E_x(s,t)|\le 2\eta .
 \end{aligned} \tag{3}
```

At the centre, (2) also bounds the difference from $(A+C)/2$ by $\eta$. Since $m=1/2$ there, this bounds $R_x=B-(A+C)/2$ by $6\eta$. Define the affine response

$$
 L_x(q)= A+(C-A)(2+q)/6 .
$$

Here $A,B,C$ depend on the grid $x$. Equation (3) becomes

$$
 F(x,v,w)=L_x(v+w)+m(v,w)R_x+E_x(s,t). \tag{4}
$$

For the special point $(v,w)=(0,0)$ the diagonal sample at $1/3$ gives the sharper $F(x,0,0)=L_x(0)+d_x$, with $|d_x|\le\eta$. At $(1,0)$ the exact corner gives $F(x,1,0)=L_x(1)+R_x$.

Write $q=v+w$. By permutation symmetry of the **labels**, $F(u,0,0)=F(0,u,0)$ and $F(u,1,0)=F(0,u,1)$. Interpolate or extrapolate $L_u(q)$ from $L_u(0)$ and $L_u(1)$ using these identities and (4) on grid zero. The error in $F(u,v,w)-L_0(u+q)$ is exactly

$$
 E_u+(1-q)(E_{0a}-d_u)+qE_{0b}
 +(m(v,w)-q)R_u + [(1-q)m(u,0)+q m(u,1)]R_0 , \tag{5}
$$

where the three $E$ values are the residuals in (3) for the requested pairs $(v,w),(u,0),(u,1)$ on their respective grids. The first three terms together cost at most $9\eta$, since $0\le q\le2$.

The remaining two coefficients have absolute value at most $14/9$. Indeed

$$
 m(v,w)-q=\tfrac49(1-q)^2-2vw .
$$

It is at most $4/9$. Its lower bound from $vw\le q^2/4$ is minimized at $q=2$, giving $-14/9$. Also $m(u,0)=(4+u+4u^2)/9$ and $m(u,1)=m(1-u,0)$ are both in $[4/9,1]$. Their extrapolation with weights $(1-q,q)$ lies in $[-1/9,14/9]$.

Thus (5) costs at most $(9+2\cdot6\cdot14/9)\eta=83\eta/3$. For the two anchor values $A,C$ **on grid zero**, set

$$
 a=(C-A)/(6h),\qquad b=A-a(3+h).
$$

Then $L_0(u+v+w)=a[3L+h(u+v+w)]+b$. Passing from the label value to the true energy adds $\epsilon$. Replacing the nominal trace with $G(n,n)$ adds at most $3|a|\delta$. This proves (1).

The [certificate generator](stability.py) expands (5) for each of 729 rational targets into a signed sum of actually sampled chord errors. It checks every intermediate label cancels exactly, including labels related by permutation. The greatest sum of absolute coefficients on this mesh is $209/8$, below the analytic ceiling $83/3$. The mesh checks the construction. The proof gives the continuous parameter bound.

## 4 · Reconstruct stress by finite motions

Write $Q=T-aG-bg$ at one target event. In addition to the normal $n$, test the two signs of speed $v_0\in(0,1)$ along each of the following nine unit directions.

```math
 e_i,\quad (e_i+e_j)/\sqrt2,\quad(e_i-e_j)/\sqrt2,\qquad i<j .
```

This gives 19 targets, each requiring its own admissible label and the section 2 comparisons. Apply (1) on this joint list with the same anchors. Subtract opposite readings to extract $Q_{0i}$. Average them to obtain $(Q_{00}+v_0^2 Q_{ii})/(1-v_0^2)$ on each axis. Subtract the two diagonal-direction averages for $i,j$ to isolate $2v_0^2Q_{ij}/(1-v_0^2)$. Hence

```math
 \begin{aligned}
 |Q_{00}|&\le\mathcal E,&
 |Q_{0i}|&\le\frac{1-v_0^2}{2v_0}\mathcal E,\\
 |Q_{ii}|&\le\frac{2-v_0^2}{v_0^2}\mathcal E,&
 |Q_{ij}|&\le\frac{1-v_0^2}{v_0^2}\mathcal E\quad(i\ne j).
 \end{aligned}
```

At $v_0=0.1$, $\epsilon=\delta=10^{-6}$ and $|a|=1$, the bounds round upwards to 0.00005934, 0.0002937, 0.011808 and 0.005874 in those component groups. The spatial diagonal is the hardest part in this design. Slower observers lose resolution quadratically.

## 5 · When is a repeated label a repeated spatial record?

The spread test in section 1 is directly a check on readings. An alternative sufficient condition uses only **finite spatial input** to a presumed energy estimator.

For each tested normal choose a spacelike slice with its first normal rate $K$ zero **at the event**. Such a slice can be obtained by spacetime exponentiation of the tangent plane locally. In the spatial metric $h_{ij}$ choose geodesic normal coordinates aligned with the ordered eigenframe of $D$. Here $h_{ij}$ is unrelated to the grid step $h$. The Gauss identity with $K=0$ identifies the intrinsic sectional curvatures of the three principal planes with the entries of the diagonalized $D$. In particular, for distinct $i,j,k$,

$$
 h_{ii}(r e_j)=1-\lambda_k r^2/3+R_{ij},\qquad |R_{ij}|\le M r^3 .
$$

This is the normal-coordinate quadratic term. The transverse Jacobi field along a unit radial geodesic has initial value zero and derivative $e_i$. In a parallel frame the geodesic variation equation gives its transverse component $r-\lambda_k r^3/6+O(r^4)$. Squaring its length after dividing by $r$ gives the stated formula. The bound $M$ on the remainder for the chosen radius must be supplied or verified. For the hypersurface identities see [Gourgoulhon, chapters 2 and 3](https://arxiv.org/abs/gr-qc/0703035), with signature adjusted.

Suppose an energy estimator has worst-case error at most $\epsilon$ from three cyclic readings of these metric components, allowing arbitrary independent input errors of magnitude up to $\alpha$. If

$$
 Mr^3+\delta r^2/3\le\alpha ,
$$

the input boxes for every occurrence of the same nominal label contain the same three numbers $`1-\lambda^{\mathrm{nom}}_k r^2/3`$. Apply the estimator to that common input. Its output supplies the $f$ of section 1. No derivative of the estimator is required. Additional inputs would have to overlap as well. For example a resolved gradient of $K$ may separate scenes that these readings cannot distinguish.

The resolution condition is consistent in an Einstein sector. Estimating the trace by summing $3(1-h_{ii})/r^2$ on the three cyclic samples costs at most $9(\alpha/r^2+Mr)$ in trace error. One can let $\alpha$ scale as $r^3$ when $\delta$ scales as $r$. For fixed metric noise shrinking $r$ indefinitely is counterproductive. This argument grants the slice, frame alignment, local ruler calibration and error guarantee. It does not prove that any bounded observer has those capabilities or that three such readings must suffice in nature.

## 6 · Can the comparison records occur with positive matter?

Yes in a local analytic Einstein example. This section checks consistency of the required records. The inference in sections 1–4 did not assume Einstein dynamics.

Take the curvature at the start of one chord with $D=\mathrm{diag}(\lambda_1,\lambda_2,\lambda_3)$, mixed block $R(n\wedge e_i,B_j)=0$ and electric block $R(n\wedge e_i,n\wedge e_j)=\mathrm{diag}(A_1,A_2,A_3)$. Under the boost of section 2 the new $D$ stays diagonal with entries

$$
 \lambda_1,\qquad \lambda_2+z(\lambda_2-A_3),\qquad
 \lambda_3+z(\lambda_3-A_2).
$$

This follows by transforming the bivectors. Thus both signs produce identical labels. In units $G=T$ the energy is $\rho=\sum\lambda_i$, the momentum vanishes, and the pressures are $p_i=A_i-\sum A_j-\lambda_i$ by direct contraction.

Let $\Delta_2,\Delta_3$ be the desired changes from start to end. Both are positive, their ratio is $1,2$ or $1/2$, and their sum is at most $0.6$. Set

```math
 z_*=\frac{\Delta_2+\Delta_3}{1.1\rho},\qquad
 A_3=\lambda_2-\Delta_2/z_*,\quad A_2=\lambda_3-\Delta_3/z_* .
```

This gives $p_1=\rho/10$. Choose $A_1$ to make $p_2+p_3=3\rho/5$. Since $\rho\ge3.1$ and $|\lambda_3-\lambda_2|\le0.1$,

$$
 |p_2-p_3|\le 0.2+1.1\rho/3<3\rho/5 .
$$

All pressures are positive, their sum is $0.7\rho$ and the largest boost speed is below $0.4$. The start and all requested intermediate labels are attained without a limiting boost.

For matter take three opposite pairs of freely falling massive streams at speed squared $4/5$ in the frame of the slice. Give each member of pair $i$ weight $p_i/[2(4/5)]$ in energy units, and take a resting stream of weight $\rho/8$. This gives exactly the required stress and positive weights.

For local initial data take $K=0$ on a patch. Give the positive three-metric its normal-coordinate quadratic term with the three prescribed sectional curvatures and diagonal curvature block at the centre. A polynomial with that term is analytic and positive on a sufficiently small patch. The mixed block vanishes initially by Codazzi. The initial normal energy in the Einstein constraint is positive at the centre and hence nearby. In an analytic orthonormal frame multiply all weights by the ratio of the local constraint energy to its central value. This meets both normal constraints throughout the patch, retaining zero momentum. At the centre the spatial Einstein equations determine the three $A_i$ just chosen and zero off-diagonal electric terms.

For completeness, in Gaussian time the spatial Einstein equations solve for the time derivative of $K$ by the invertible principal map $`X\mapsto X-h\,\mathrm{tr}_h X`$ on symmetric spatial matrices. For each stream with affine tangent $p$ and density $d$, solve $\nabla_p p=0$ for the time derivative of velocity, then $\nabla_a(dp^a)=0$ for that of the weight. Time components stay positive locally. Adjoining spatial metric derivatives yields an analytic first-order system in normal form. Local analytic existence follows by Cauchy–Kovalevskaya, as recalled in [Garay, introduction](https://amj.math.stonybrook.edu/html-articles/Files-2015-2024/16-50/). Conservation and Bianchi give a homogeneous first-order system for the four normal residuals when spatial residuals vanish, with identity principal time matrix for the raised residuals. Analytic uniqueness preserves the constraints. These are local histories. The argument gives no laboratory procedure to generate one history from another.

The 19 target directions can also coexist in the central cube. At an event take $D=1.15I$, zero mixed block and isotropic pressure $0.1\rho$. At speed $0.1$ each boost increases the two transverse eigenvalues by $(1.1\rho/2)/99$, keeping them below $1.2$. This can use the same opposite streams with an adjusted positive resting fraction.

## 7 · Two limits that survive every arithmetic check

**Arbitrarily large hidden second derivatives.** Replace a trace-linear energy estimator by

```math
 f_N(D)=a\,\mathrm{tr} D+b+\epsilon\cos(N(\mathrm{tr}D-c)).
```

Even on a continuum of exact Einstein data it stays within $\epsilon$ as a value. At $\mathrm{tr}D=c$ its second derivative in a unit rank-one direction has magnitude $\epsilon N^2$. No uniform Hessian estimate follows from fixed value tolerance alone. The finite comparison controls the **value** of the stress response. This perturbation is an example of estimator ambiguity, with no assertion that the modified estimator is a covariant field equation.

**A real loss of information.** In the R233 quadratic metric example two different histories have identical initial spatial metric and rate, but energies 3 and $7/2$. No estimator of that spatial record can achieve worst-case error below $1/4$ across both histories. More generally a pair of readings at the same label differing by $\Delta$ forces $\epsilon\ge|\Delta|/2$. Nothing here shows that the spread is small for every possible matter model. The spread, ability to make the comparisons and calibration of the finite records are physical hypotheses to investigate.

[Run the standard-library checks](stability.py) · [Inspect the exact results](stability.txt)
