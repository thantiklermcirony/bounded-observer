# Why the middle reading?

**R333 · A second route to R332** · [Guide](README.md) · [Rank algebra](Median.lean) · [Axioms](Median-log.txt)

Write $W$ for the whole return weight and $a,b$ for journeys. One-traveller positivity gives a positive semidefinite real pairing $`\mathrm{Re}\,W(a^*b)`$ on formal real combinations. Quotient by the null space. The [finite matrix representation](Kernel.md) identifies the result with the real trace inner product on the represented span. This is a geometry of comparisons. Interpreting the coordinates as physical locations would be an extra hypothesis. Even subtraction of records and access to arbitrary linear probes require operational justification.

R332 assumed a common factor in the derivatives of all pairs. Here we replace it with a specified reader that preserves one comparison across overlapping observations.

## A rank theorem with no distances

One observation puts $n\ge2$ sites in strict order. Position $j$ receives a fixed nonnegative share $w_j$, with total one. The rule knows only the ranks, is informative (weights unequal) and has no preferred polarity, so $w_j=w_{n+1-j}$. Average over trials to report the shares.

Add one site and make $n$ reports by replacing each old site in turn. Use the **same ordering** restricted to each report. Require that for each old site the sum of its expected shares across surviving appearances equal its original expected share. This is the refinement premise. The old sites together get one of the $n$ available units. The newcomer must average $n-1$.

If $k$ old readings lie below the new one, its total is $k w_k+(n-k)w_{k+1}$ with absent endpoint terms omitted. Removing a lower site puts the newcomer in position $k$ and removing an upper one puts it in position $k+1$. Each noncentral weight is at most half by reversal. When neither rank is central the bound is $n/2$. A central rank exists only for odd $n$. Both coefficients then fit the bound $(n+1)/2$ when that rank is present. The maximum is therefore at most $\lceil n/2\rceil$, less than $n-1$ for $n\ge4$. Two ranks force constant halves.

For three sites put $w=(u,1-2u,u)$ with $0\le u\le1/2$. The new total is $2-3u$ inside the old range and $3u$ outside it. Expectation two forces $u=0$ and zero probability of exterior insertion. Conversely for an interior new reading, the old middle remains middle exactly once and neither old extreme becomes middle. Preservation is pointwise. Hence the unique informative rule is **award the unit to the middle of three**. For this rule the expected excess over one received by all the old sites together equals twice the probability of exterior insertion.

## From a rank to an angle

Let records be points in comparison space ordered by one common random linear functional. Require tie-free readings. For directions with full support, a point falls between the outer scores almost surely exactly when it lies in the closed convex hull of the three points. One implication is convexity. For the other, strict separation persists on an open set of directions. The new point may be on a side unless one requires nondegenerate subtriangles.

Vertex $A$ is middle exactly when the probe has opposite signs on $B-A$ and $C-A$. Thus an isotropic reader awards $A$ an expected share $\theta_A/\pi$. Even calibration only on orthogonal test pairs suffices in comparison dimension at least three by [the rotation theorem](Calibration.md). Orthogonality refers to the return pairing. Access to uniform rotations and a stationary probe law is additional structure.

## Why the sides might add

Interpret a positive reading $a$ as an independently measured tolerance radius. Suppose all shifts inside the open ball of that radius in comparison space must preserve a site's distinct label. Two such balls must be disjoint. Hence the distance $\ell(a,b)$ of their centres is at least $a+b$. This demands robustness to all those shifts.

Suppose also that the pair distance transfers between contexts, and each pair can be tested in a triple with an arbitrarily sharp reference of radius $e$ satisfying $\ell(a,e)\to a$ and $\ell(b,e)\to b$. By the triangle inequality, $\ell(a,b)\le a+b$. With reference errors at most $\delta$ the slack above $a+b$ is at most $2\delta$. Together these premises give the tangent rule. By the half-angle formula the share at $a$ is

$$
p_a=\frac2\pi\arctan\sqrt{\frac{bc}{a(a+b+c)}}.
$$

This is R332 in radius units. If changing the units of the raw reading multiplies all radii by one factor, a continuous nonconstant positive radius function is a constant times a power by the multiplicative functional equation. No particular exponent follows from rank data.

The tolerance ball and sharp reference premises do real work. [Classification](Rigid.md) and [counterexamples](Intersection.md) exhibit other geometries that preserve local reports. Intersecting balls can still supply a neutral insertion. The [founding law](Kernel.md) accepts arbitrary programmed shares.

## Can all the contexts coexist?

For $m\ge2$ sites with positive radii $a_i$ and parameter $0\le I\le1$, prescribe squared distances $D_{ij}=a_i^2+a_j^2+2Ia_ia_j$ off diagonal and zero diagonal. These distances admit a single real inner product realization of unrestricted dimension if and only if

$$
I\left[m-\frac{(\sum_i 1/a_i)^2}{\sum_i 1/a_i^2}\right]\le1+I.
$$

Indeed on $\sum z_i=0$ the quadratic form is $2I(\sum z_i a_i)^2-2(1+I)\sum(z_i a_i)^2$. Its nonpositivity is necessary by expansion and sufficient by factoring the centred matrix $-HDH/2$, where $H$ removes the mean. The squared distances recover $D$ by testing differences of coordinate vectors. Now $y_i=z_i a_i$ is perpendicular to the reciprocal radius vector. The maximum ratio $(\sum y_i)^2/\sum y_i^2$ is the squared norm of the projection of the all-ones vector onto that perpendicular subspace. This gives the criterion. [Exact examples](calibrate.txt) check the four-point test against determinants.

Every triple works. At $I=1$ three equal radii $a$ and a fourth $e$ require $e\ge(2/\sqrt3-1)a$, since any point equidistant from the first three is at least their circumradius away. The inner neutral insertion saturates this bound. More generally, a fourth reference approaching zero alongside the equal triple forces $I\le1/2$, while neutral insertion requires $I>1/2$ in this family.

**The two demands conflict.** Pairwise sharp references can be realized in separate triangles. A single arbitrarily sharp reference shared simultaneously by the three sites is impossible here. A whole-world account must explain which comparisons can actually be made together. [Two neighbouring faces](Orders.md) turn that issue into a finite test.
