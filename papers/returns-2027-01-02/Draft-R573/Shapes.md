# How much can angle records distinguish?

**R573 · A finite Fisher volume and two ways to refine a simplex.** This is a written mathematical argument for specified observations. The main result concerns independent intrinsic edge lengths on a fixed finite complex. The last sections give instruments whose normalized laws are consistent under particular refinements.

[Exact examples](shapes.py) · [Transcript](shapes.txt)

## 1. The observation model

Take a nonempty finite list of labelled Euclidean $d$-simplices, $d\ge2$, with $E$ independent squared edge variables $q_e$. Every local edge uses one variable, and every variable occurs. Shared variables have the same value. This allows face gluings, repeated labels from periodic quotients and more general length identifications. A simplex is admissible exactly when its edge Gram matrix is positive definite. Require this for every simplex. The resulting cone $\mathcal Q$ is open and convex, since the Gram matrices are linear in $q$. It contains the equilateral assignment.

Join two simplices whenever they use a common length variable. First assume this graph is connected. Let $M$ count all simplex dihedral angles, one for each unordered pair of local facets, including all occurrences of a shared hinge. Set

```math
\Sigma=\{x\in\mathcal Q:\textstyle\sum_e x_e=1\},
\qquad m=E-1,\qquad W(q)=\sum_\sigma \mathrm{Vol}_d(\sigma).
```

Write $x=q/\sum_e q_e$. Since $W(tq)=t^{d/2}W(q)$, the variables $(x,W)$ give global coordinates, with $q=(W/W(x))^{2/d}x$. The domain is $\Sigma\times(0,\infty)$. These are piecewise Euclidean metrics. No global flatness, embedding constraint, Delaunay inequality or zero deficit is imposed.

For every individual interior dihedral angle $\theta_a$ observe a Bernoulli variable of probability $(1-\cos\theta_a)/2$. Independently observe one scale coin of probability $W/(W+W_0)$, with known $W_0>0$. All trials are conditionally independent given the metric. The angle observations are labelled and calibrated. A summed deficit, a single unidentified draw from the list, or correlated observations would give a different experiment.

**Theorem.** The joint probabilities identify every $q_e$. The Fisher metric has full rank throughout the cone and equals

$$
 ds_F^2=\sum_a d\theta_a^2+d\phi^2,\qquad
 \phi=2\arctan\sqrt{W/W_0}\in(0,\pi).
$$

The total Fisher volume $Z$ obeys

$$
 0< Z=\pi Z_{\rm shape}
 \le \pi {M\choose m}\big[2(d-1)\pi\big]^m .
$$

In particular it can be normalized without removing thin simplices. With $m=0$ use unit mass for the one shape. The length of the scale interval follows from the Bernoulli information $dp^2/[p(1-p)]=d(2\arcsin\sqrt p)^2$. Independence adds the individual information matrices. The remaining assertions are proved below.

## 2. All shapes from the facet normals

In one simplex choose vertex 0 as origin. Write $G$ for the Gram matrix of the other $d$ vertices, so $G_{ij}=(q_{0i}+q_{0j}-q_{ij})/2$ with $q_{ii}=0$. The gradients of barycentric coordinates $1,\dots,d$ are the dual basis, with Gram $G^{-1}$. The remaining gradient is their negative sum. If $B$ is the $d$ by $d+1$ matrix with first column minus the vector of ones followed by the identity, the full gradient Gram is

$$
 g=B^\top G^{-1}B .
$$

The normalized Gram $A$ has diagonal one and $A_{ij}=-\cos\theta_{ij}$ off the diagonal. Indeed the angle between inward unit normals is supplementary to the interior dihedral. Its kernel is spanned by the strictly positive vector $r_i=\sqrt{g_{ii}}$, since the gradients sum to zero and any $d$ are independent.

From $A$ one recovers $r$ up to scale by fixing $r_0=1$ and solving the invertible principal system for the remaining entries. Undo the normalization by forming $\mathrm{diag}(r)A\mathrm{diag}(r)$. Inverting its principal block $1,\dots,d$ recovers $G$ up to a common positive factor. This gives all local squared edge ratios smoothly. Along a spanning tree of the simplex overlap graph use one shared edge to match the factors at each step. Finally normalize the sum of the distinct squared lengths to one. For data in the image this is a smooth inverse, so the angle map is an embedding of rank $m$. The scale coin then determines $q$.

**One angle per simplex may even be omitted.** Suppose $A,A'$ agree except for one symmetric pair $i,j$. For their positive null vectors $r,r'$ we have $r^\top(A'-A)r'=0$. The coefficient of the possible difference is $`r_i r'_j+r_j r'_i>0`$. Thus they agree everywhere. Recovery is smooth locally since the derivative of the determinant in that pair is $`2\,\mathrm{adj}(A)_{ij}\ne0`$, using rank $d$ and the positive null vector. The same observation follows from the Euclidean angle comparison in [Au, Luo and Stong, §1, M4](https://arxiv.org/abs/math/0606350).

If the overlap graph has $c$ components, the same argument gives exactly $c$ independent squared-length scales before measuring volume. Fixing one total volume leaves $c-1$ relative scales free. Merely sharing a vertex does not set a relative scale. One volume coin per component restores the product result. If $W_0$ is an unknown nuisance scale, the transformation $(q,W_0)\mapsto(tq,t^{d/2}W_0)$ preserves all probabilities. The counts concern labelled intrinsic lengths. Rigid position and the choice of mirror image carry no information in these observations.

## 3. How many branches can an angle projection have?

Use $m$ independent coordinates on $\Sigma$ by eliminating one $x_e$ linearly. For a subset $I$ of $m$ angles let $\theta_I$ be the corresponding square map. A preimage is regular if its Jacobian determinant is nonzero.

**Branch bound.** Every prescribed $m$-tuple of angles in $(0,\pi)^m$ has at most $[2(d-1)]^m$ regular preimages. Critical preimages may be nonisolated.

For each prescribed angle $t$ in its own simplex set $P=B^\top\mathrm{adj}(G)B$. Its entries are polynomials of degree at most $d-1$, with $P_{ii}>0$ on the domain. An angle solution satisfies

$$
 P_{ij}^2-\cos^2(t)P_{ii}P_{jj}=0
$$

when $\cos t\ne0$. At the solution the differential of this equation is $`-2P_{ii}P_{jj}\cos t\sin t\,d\theta_{ij}`$. When $\cos t=0$ use $P_{ij}=0$ itself. Its differential there is $`\sqrt{P_{ii}P_{jj}}\,d\theta_{ij}`$. Thus each regular preimage is a nonsingular common zero of $m$ real polynomials of degree at most $D=2(d-1)$. Squaring can introduce other solutions without invalidating the upper bound.

Here is an elementary root bound including the case of exceptional components. Choose any finite set of distinct nonsingular common zeros of $f_1,\dots,f_m$ of degree at most $D$. Perturb to $f_i+\epsilon x_i^D$. All the chosen roots persist separately for small real $\epsilon$ by the implicit function theorem. For each degree $k$ up to $m(D-1)+1$, call a monomial bad if divisible by some $x_i^D$. For every bad monomial $u$ of degree $k$ choose one such $i$ and form the relation

$$
 (u/x_i^D) f_i+\epsilon u=0
$$

in the quotient polynomial algebra of the perturbed system. On the bad degree-$`k`$ terms the coefficient matrix is $\epsilon I$ plus a fixed matrix. Avoiding finitely many $\epsilon$ makes all these blocks invertible. Bad terms reduce to good terms of the same degree and lower degrees. At the top degree every term is bad, so multiplying these reductions also reduces any higher degree. Hence the quotient is spanned by the $D^m$ monomials with all exponents below $D$. Evaluation at any finite set of distinct real roots is onto the space of lists of values by polynomial interpolation, and factors through this quotient. The chosen set has at most $D^m$ members. The bound applies to every finite choice, proving the claim.

## 4. Integration without a quality cutoff

Write $J=D_x\theta$. By Cauchy–Binet,

```math
 Z_{\rm shape}
 =\int_\Sigma \sqrt{\det(J^\top J)}\,dx
 =\int_\Sigma \sqrt{\sum_{|I|=m}\det(J_I)^2}\,dx
 \le\sum_{|I|=m}\int_\Sigma|\det(J_I)|\,dx .
```

For each projection the critical set contributes zero to its own integral. Cover the regular set by countably many open pieces on which the map is invertible. Make them disjoint by subtracting the preceding pieces. Change variables on each piece and sum. Every target point occurs at most $D^m$ times by §3 and the target cube has volume $\pi^m$. This proves the stated finite bound. Full rank supplies positivity on every nonempty open set. For broader bounds from projection multiplicities see [Loi and Phien, Bounds of Hausdorff measures of tame sets](https://arxiv.org/abs/1204.5744).

This controls an integral even where some derivatives grow without bound. For instance let $a(x)$ be the minimum simplex Gram determinant on the normalized shape. It is positive at every admissible point. Finiteness implies the mass of $a(x)<\eta$ tends to zero as $\eta$ decreases to zero. Degenerate simplices are excluded by definition. There is no uniform lower bound on quality, no assertion of finite moments for arbitrary singular observables, and no bound uniform in the number of simplices. An open nonempty subfamily inherits a positive finite volume. A lower-dimensional constrained model, such as an exact flatness locus, needs its own induced measure.

**Calibration matters.** For differentiable readouts with continuously differentiable Fisher coordinates $\psi_a(\theta)=2\arcsin\sqrt{p_a(\theta)}$ of finite total variation $`L_a=\int_0^\pi|\psi'_a|`$, the same change of variables gives the bound $D^m\sum_{|I|=m}\prod_{a\in I}L_a$ on shape volume. Nonvanishing derivatives and injective coordinate calibrations suffice to retain full rank and identifiability. Each monotone calibration has $L_a\le\pi$. Repeating a channel independently $k$ times multiplies its Fisher coordinate by $\sqrt k$. The numerical mass and its normalized distribution can depend on the design.

Bounded probabilities alone do not suffice. Add to a triangle's ordinary channels a coin $p=(1+\tfrac12\sin(1/\alpha))/2$ at angle $\alpha$. Its Fisher coordinate has derivative in absolute value at least $|\cos(1/\alpha)|/(2\alpha^2)$. Pair it with the ordinary angle $\beta$ on $0<\alpha<\pi/4$ and $\pi/4<\beta<\pi/2$. This single Jacobian minor already has infinite integral. The finite-variation condition addresses a real obstruction.

## 5. Two exact shape calculations

For a single triangle the three angles are positive with sum $\pi$. In coordinates $(\alpha,\beta)$ the area element in angle space is $`\sqrt3\,d\alpha\,d\beta`$. For a tree of $F$ triangles, each attached by one existing edge with a fresh vertex, the shape image is the product of the $F$ angle triangles. Any local shapes can be matched by rescaling on the shared edge. Consequently the full instrument has

```math
 Z=\pi(\sqrt3\,\pi^2/2)^F,\qquad
 \Pr(\min_a\theta_a\ge\eta)=(1-3\eta/\pi)^{2F},
 \quad 0\le\eta\le\pi/3 .
```

The probability follows by translating each angle by $\eta$ and scaling each two-dimensional region. The expected minimum angle is $\pi/[3(2F+1)]$. This gives an exact example of deteriorating typical quality along a family even though every individual normalization is finite.

For a tetrahedron omit one angle, say the angle of normals 0 and 1. Its **five-channel** shape volume is exactly $\pi^5/30$. To see this, work with the angles between unit normals, a reflection of each interior-angle coordinate. Let $\beta$ be the angle of normals 2 and 3. For either of normals 0 and 1, the two angles $\alpha,\gamma$ to normals 2 and 3 must satisfy

$$
 |\alpha-\gamma|<\beta,\qquad \beta<\alpha+\gamma<2\pi-\beta .
$$

Indeed the normalized dot product of the components perpendicular to the new normal must have absolute value below one, equivalently $\cos(\alpha+\gamma)<\cos\beta<\cos(\alpha-\gamma)$. In coordinates $\alpha+\gamma,\alpha-\gamma$ the domain is a rectangle and its area in $\alpha,\gamma$ is $2\beta(\pi-\beta)$. The two triples can be chosen independently. Their unspecified relative sign across the plane of normals 2 and 3 must be opposite to allow a positive dependence. This fixes the missing dot product.

The unique dependence now has the first two coefficients of the same sign. Except on sets of measure zero the last two coefficients are nonzero. For example, fixing normals 0, 2 and 3, vanishing of either coefficient confines normal 1 to a great circle, whose angle-coordinate image has area zero. Flipping either of normals 2 and 3 reflects the incident measured angles and preserves volume on the total feasible domain, including $\beta$ as a variable. These two independent flips interchange the four possible relative sign patterns. Exactly one pattern yields a strictly positive dependence. It produces a simplex by §2, since the rescaled normals sum to zero and the last three form a basis dual to an edge basis. The volume is therefore

```math
 \tfrac14\int_0^\pi [2\beta(\pi-\beta)]^2\,d\beta=\pi^5/30 .
```

For all six channels the six absolute maximal minors have this same integral, by relabelling. Comparing the Euclidean and sum norms of their vector bounds the full tetrahedral shape volume between $`\sqrt6\,\pi^5/30`$ and $\pi^5/5$.

## 6. Adding a simplex on a facet

There is a consistent **reduced instrument** for an ordered stack. Start with any root simplex and a full-rank identifying angle instrument there. Attach each new simplex along one existing facet with a fresh apex and $d$ new edge variables, with no other constraints. Observe just the $d$ new interior angles between the base facet and the side facets. Keep the previous angle records once and use a single total volume coin.

In the base facet let $h_i$ be the altitude of vertex $i$ above its opposite face. Let $\lambda_i$ be the affine barycentric coordinates of the perpendicular foot of the apex and $H>0$ its height. The foot can be outside the base. In a normal section the signed distance of the foot from that face is $h_i\lambda_i$, hence

$$
 \cot\theta_i=h_i\lambda_i/H,\qquad
 H^{-1}=\sum_i \cot\theta_i/h_i .
$$

Conversely these equations recover the foot and height for every angle vector with positive sum on the right. The new shape coordinates thus range exactly over that half of $(0,\pi)^d$. Reflection $\theta_i\mapsto\pi-\theta_i$ for all $i$ interchanges the two signs. The separating surface has zero volume since the sum is strictly decreasing in every angle. The fiber has Lebesgue volume $\pi^d/2$ for every base shape.

In the old shape coordinates and the new angle coordinates the angle metric is block diagonal with an identity block. The varying domain of the new coordinates matters, but its volume is constant. Each attachment multiplies the reduced shape mass by $\pi^d/2$. Under normalization, forgetting the newest apex preserves the previous **shape** distribution exactly. In dimension three a five-angle root and $F-1$ attachments therefore give reduced shape volume $(\pi^5/30)(\pi^3/2)^{F-1}$. Including the discarded independent channels adds positive semidefinite terms to the information and yields at least this volume. Consistency of the full instrument under forgetting is a separate question.

The total volume changes upon attachment. A law using the enlarged total volume coin need not preserve the old absolute lengths on forgetting. Further gluings that identify new edges or close a cycle impose compatibility constraints. The product-fiber calculation then no longer follows. A uniform choice of gluing order or of which angles to use is additional information.

## 7. An observed point inside an existing simplex

An intrinsic subdivision gives a stronger consistency statement for a different observation. Retain each old angle channel once. Split one simplex with vertices $v_0,\dots,v_d$ by an interior point $P$, joining it to the facets. The child opposite $i$ has volume fraction $\lambda_i$, the corresponding barycentric coordinate of $P$. These fractions sum to one and determine $P$ in the parent. The old angles can be computed from the unchanged boundary lengths, or by adding the two child sectors along each original hinge. Total volume stays unchanged.

Add one categorical observation of which child contains a point sampled uniformly by parent volume. It has probabilities $\lambda_i$. This channel can be implemented as one sequential selection with conditional probabilities, stopping upon selection. Treating all the conditional trials as always observed would count a different experiment. On $\lambda_i>0$, $\sum\lambda_i=1$, the information is

$$
 \sum_i d\lambda_i^2/\lambda_i .
$$

In the first $d$ free coordinates its determinant is $1/\prod_i\lambda_i$ by the rank-one determinant formula. Its volume is the multivariate beta integral

```math
 B_d=\int \prod_i\lambda_i^{-1/2}\,d\lambda_1\cdots d\lambda_d
   =\frac{\pi^{(d+1)/2}}{\Gamma((d+1)/2)} .
```

Equivalently $2\sqrt{\lambda_i}$ are Euclidean coordinates on the positive orthant of the radius-two sphere. The new observation depends only on the relative point coordinate. Hence the joint Fisher volume is the product of the old volume and this factor. After normalization, forgetting the point preserves the **entire old law**, including scale. The conditional point law is Dirichlet with all parameters $1/2$. Uniform location describes the probe used to obtain a categorical reading. The derived law of the inserted point is different.

This prescription is consistent along a specified refinement tree. A single categorical instrument on all final leaves can give a different answer. Split one child again. In the hierarchical law its parent group has mean fraction $1/(d+1)$. In a single symmetric Dirichlet law on the $2d+1$ final leaves, the same group's mean is $(d+1)/(2d+1)$. Thus this argument does not select a history-independent instrument.

## 8. An independent length for every new edge

For an unrestricted intrinsic $1\to d+1$ replacement there are $d+1$ new squared lengths $r_i$. An ordinary interior point supplies only $d$ parameters. The missing variable can be isolated on the sector where the old boundary lengths still define a nondegenerate parent simplex.

Write uniquely

$$
 r_i=|P-v_i|^2+z .
$$

Subtracting the equation for vertex 0 determines $P$ by an invertible linear system. Then $z$ is fixed. Let $\lambda_i$ be the affine barycentric coordinates of $P$, now allowed to be negative. Let $h_i$ be the altitudes of the old simplex and $V$ its volume. In the child over the facet opposite $i$, the foot of its new vertex is the projection of $P$ onto that facet, since all squared-distance differences agree. Its squared height is exactly $H_i^2=h_i^2\lambda_i^2+z$. Thus the complete set of child nondegeneracy conditions is

$$
 z>-\min_i h_i^2\lambda_i^2 .
$$

The interior-point model of §7 is precisely $z=0$ and all $\lambda_i>0$. It is a lower-dimensional slice of this larger problem.

One possible **additional calibration** uses the categorical probabilities and height coin

$$
 p_i=\frac{\exp\lambda_i}{\sum_j\exp\lambda_j},
 \qquad T=\frac{(\prod_i H_i^2)^{1/(d+1)}}{V^{2/d}},
 \qquad p_T=\frac{T}{1+T}.
$$

The categorical map identifies the whole affine hyperplane $\sum\lambda_i=1$ smoothly with the open probability simplex, by taking logs and fixing their common additive constant. At every fixed $\lambda$, $T$ rises smoothly from zero to infinity, since its logarithmic derivative in $z$ is the average of $1/H_i^2$. These coordinates are dimensionless and equivariant under vertex permutations. They are computable from lengths.

Keep the old angle and **old scale** channels once, then use these two independent new readings. In the coordinates $(q_{\rm old},p,p_T)$ the information is a direct product on a product domain. The Fisher volume gains exactly $\pi B_d$. Forgetting the new variables therefore preserves the whole old normalized law on this sector. This is an existence construction for a specified experiment. It requires access to the virtual old simplex and its coarse volume. It gives no such identity for the full refined angle list with a new total-volume coin. It also excludes refined metrics for which the old simplex would cease to exist. There is no proof here that a physical observer has these channels.

## 9. What the finite checks cover

Run `python -B shapes.py` with assertions enabled. The script checks Fisher ranks in exact arithmetic, including right angles, omitted channels and shapes sharing only a vertex. It also verifies the rational factors in §5 and the height and volume formulas in a sample refinement. It does not certify the general geometric proof.
