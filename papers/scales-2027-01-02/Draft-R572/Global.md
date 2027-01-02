# One rising direction per independent vertex scale

**R572 · Proposed index theorem for flat periodic Regge calculus.** Written proof for independent review. The small reference matrices have an exact rational check. The optional Fourier polynomial has a separate integer certificate. [Lean](Index.lean) covers selected algebraic implications. Physical interpretation and choice of contour are separate questions.

## Statement

Take a locally finite face-to-face triangulation of $\mathbb R^d$ by straight positive-volume simplices, periodic under a full-rank translation lattice $\Lambda$ with finite quotient. Take $d=3$ or $4$. In dimension four assume strict unweighted Delaunay, meaning that every other site lies strictly outside each simplex circumsphere. Count $N$ vertex and $E$ unoriented edge orbits. Retain individual lifted edges, including distinct edges between the same vertex orbits and edges to translated copies of a vertex.

For a hinge $h$ of codimension two let $A_h$ be its Euclidean measure and $\epsilon_h=2\pi-\sum_{\sigma\supset h}\theta^\sigma_h$ its deficit with interior angles. Consider

$$
I=\sum_h A_h\epsilon_h,\qquad K=D^2_s I,\qquad s_{ij}=|p_i-p_j|^2 .
$$

Evaluate at the flat embedding. All edge lengths vary independently subject only to local simplex inequalities, open here. The Euclidean Schläfli cancellation in [Grid §2](Grid.md) gives $K=\sum_h dA_h\otimes d\epsilon_h$. In particular the operator is symmetric and local. Denote its Hermitian matrix in a translation character $\chi$ by $K(\chi)$.

**Claim.** Write $g=d(N-1)+d(d+1)/2$. The inertia in the indicated order is

| Character | Positive | Negative | Null |
|---|---:|---:|---:|
| Trivial | $N-1$ | $E-g-N+1$ | $g$ |
| Nontrivial | $N$ | $E-(d+1)N$ | $dN$ |

Periodic dimensions apply over the reals. Character dimensions are complex. The null space consists exactly of vertex displacements and, at the trivial character, constant strains of the period cell. The strains are real shape or size moduli. Calling all these directions pure gauge would require further justification. Lengths instead of squared lengths give the same inertia by congruence since the action is stationary here. Reversing the sign of the action swaps positive and negative.

In the strict Delaunay case in either dimension the scale map $x_{ij}=s_{ij}(u_i+u_j)$ exhibits a maximal positive subspace after removing its constant mode at zero. Its induced form is the [dual weighted graph energy](Conformal.md). This gives an explicit decomposition even on an irregular web.

## 1. What must be proved globally

[Three](Three.md) proves the 3D assertion separately. Its first section works in both dimensions. Vanishing of every individual deficit derivative is equivalent, on the cover, to an infinitesimal motion of the vertices. The translation equations give exactly the null counts above for that derivative. In 3D a hinge is already an edge. In 4D many triangle responses can contribute to a single edge equation.

[Four §§1–5](Four.md) rules out hidden cancellations in 4D under the stated hypotheses. At each vertex the fourth derivative of the volume polynomial of its Voronoi cell, contracted against the edge variations, gives a matrix whose off-diagonals are the individual deficit variations divided by triangle areas. The edge equations make this contraction primitive in the sense of the Hodge–Riemann relations. Its quadratic form is then nonnegative. An exact sum over the torus vanishes, forcing each matrix to vanish. For a unitary character take the Hermitian pairing, conjugating the variation multiplying the matrix in that sum. The factors have opposite phases, so the products are periodic. Local signs follow by taking real and imaginary parts. Thus the null count holds for **every** character. This also explains why the problem at a change of neighbours is to control a limiting local form.

Consequently a continuous path through one strict 4D chamber preserves the periodic inertia, since the matrix is continuous with fixed nullity. On a fixed strict mesh the positive index at nontrivial characters is a single number $p$ by connectedness of the punctured four-torus. Write $p_0$ for the periodic index.

## 2. Reference mesh with a short arithmetic check

Use the integer lattice in generators with Gram matrix $I-\mathbf1\mathbf1^\top/5$. Triangulate every unit cube by successive coordinate increments in each order. To see strict Delaunay, write $t_1,\ldots,t_4$ in a chosen order and append $t_5=0$. Then

```math
 |p(t)|^2=\frac15\sum_{i<j}(t_i-t_j)^2 .
```

Replace each square by its argument. This affine function agrees at all five vertices of the chain and lies strictly below the squared norm at every other integer point. Indeed $n(n-1)\ge0$ for integers, with equality only at 0 and 1. The chain is precisely the equality set.

The kernel result reduces the index calculation to two small matrices at period one. Use the normalized matrix $Q$ and local derivative formulas in [Grid §§2–4](Grid.md), ordered by binary edge weight. Write $J_m$ for the all-ones matrix, $\mathbf1_m$ for the column of ones. The following computations can be repeated with [grid.py](grid.py).

* At zero phase, singleton and pair entries determine a uniform strain by polarization. Delete them to take a complement to the kernel. The remaining triple block is $-6I-2J_4$, coupled by $6\mathbf1_4$ to the full edge of diagonal $-12$. Its Schur complement is $-12/7$. All five signs are negative.
* With every generator phase $-1$, delete the singleton entries, which determine the displacement. The triple block $2J_4-10I$ decouples and is negative. The pair block $2J_6-10I+2L$, where $L$ permutes each pair with its complementary pair, is negative on sum-zero vectors and has eigenvalue 4 on constants. It couples by $4\mathbf1_6$ to the full edge with diagonal $-12$. The two-dimensional constant and full-edge block has negative determinant. There is exactly one positive sign.

This gives $p_0=0,\ p=1$ at period one. Every finite quotient of index $q$ therefore has $q-1$ positive signs by Fourier decomposition. The longer Laurent determinant identity in [Grid](Grid.md) is an independent way to verify the nonzero-frequency step and compute the magnitude. It is unnecessary for the continuation argument.

## 3. Crossing one wall

Suppose one isolated empty sphere contains six sites with every five affinely independent. Work in a large period so all six labels and the edges of the replacement remain distinct. The lower convex hull of $(p,|p|^2)$ projects to the Delaunay complex since a supporting affine graph is exactly an empty-sphere inequality. The six sites are extreme by strict convexity of their sphere. Their signed affine cofactors $\lambda_a$ have either three signs of each kind or four of one and two of the other. Put $v_{ij}=\lambda_i\lambda_j$, $D=\sum_a\lambda_a |p_a|^2$. A positive $D$ selects the resolution omitting each positive index in turn. In the convention of [Four §6](Four.md), padding a missing edge by zero,

```math
 K_+-K_-=-\frac{D}{8\prod_a\lambda_a}\,v v^\top .
```

Here the comparison is at **the same positions**, continuing both flat triangulations briefly even where one fails the empty-sphere condition. Use the ordinary fixed combinatorial type to evaluate each side. Outside the replaced ball the contributions agree.

**Three against three.** The edge set agrees and so do the matrices at the wall. All Voronoi facets survive. [Four §5](Four.md) gives exact nullity there. No sign can cross zero.

**Two against four.** Choose four positive cofactors. The two-simplex resolution has no edge between the two negative sites. All its actual edges retain Voronoi facets at the wall, so its matrix on its own edge space has exact flat nullity there. Continue this smaller triangulation a short distance across the wall. It stays embedded since the circuit signs are unchanged. All flat nulls persist geometrically, and its nonzero eigenvalues stay away from zero locally. Its index is unchanged. On the four-simplex side $D>0$ and the product of cofactors is positive. The new internal edge occurs nowhere in the exterior. Its coefficient in $v$ is nonzero. Replacing that coordinate by $v^\top x$ is invertible while leaving every old coordinate fixed. In these coordinates the new form adds exactly one **negative** square. The positive count is preserved in both directions. Padding with a zero at the wall itself would give an extra null, which is why the smaller edge space matters.

## 4. Why a path of these moves suffices

This step handles arbitrary period shape, small periods and accidental repeated degeneracies. Connect the target to the reference with periods $(N,1,1,1)$ in its generator coordinates. Choose oriented period bases and move between them in $\mathrm{GL}^+(4,\mathbb R)$. In fractional coordinates the ordered configurations of $N$ distinct points on the four-torus are path connected. For example move one point at a time via distinct temporary positions, avoiding finitely many occupied points. The intermediate configurations need only be distinct.

Along a compact piecewise smooth path, separation has a positive minimum and the covering radius has a finite upper bound strictly below some $R$. The shortest nonzero period length has a uniform positive lower bound by the smallest singular value of the period matrix. For **any sufficiently large integer** $m$, pass to the lattice $m\Lambda$ along the path, so its shortest vector exceeds $30R$. The lifted configurations have $Nm^4$ labels. Take a small tube preserving these strict bounds and permit all lifted labels to vary independently inside it. The endpoints are fixed, with strict collars since strict Delaunay is open.

Here are details justifying generic crossings in the tube.

1. Only finitely many lists of candidate sites need be checked up to translation. Each relevant empty sphere has radius at most $R$. After anchoring a site, the others are within $2R$. Bounded representatives and bounded inverse period matrices give finitely many shifts. The shortest-period bound ensures distinct labels within a circuit and unique lifts relative to any shared site. A lower-dimensional nonsimplicial Delaunay face lies in a full-dimensional Delaunay cell with more than five vertices. It therefore suffices to consider full cells.
2. Six sites spanning four-space on one sphere impose a smooth hypersurface condition locally. Solve for the center and radius using five independent sites and vary the sixth radially. A dependent five-subset imposes at least one more condition. In center, positive radius and six unit-direction parameters, affine dependence is a nontrivial analytic determinant condition of codimension at least one. Seven or more sites on a sphere spanning four-space impose at least two independent radial conditions.
3. Two distinct good six-site events have different label sets, since fixing one shared lift pins all others in the cluster. Each has a private vertex at which its defining equation has nonzero derivative, so the equations are independent. Events involving the same six labels and the same relative shifts are translations of one event.
4. These finite conditions are semialgebraic in local coordinates. A small generic perturbation of the path relative to its strict collars misses the strata of codimension at least two and is transverse to the smooth hypersurfaces. Equivalently perturb the interior vertices of a sufficiently fine polygonal path in the tube. For each open segment the evaluation map at interior times is a submersion in a free endpoint, so almost every choice avoids the higher-codimension sets and meets the hypersurfaces transversely. Choose joints away from these events. The lifted sphere determinants on each linear segment in position and period coordinates are polynomials, so there are finitely many crossings. Only empty spheres change the lower hull.

The large period makes translated replacement balls disjoint, with no identified circuit edge and no other copy of the new edge counted in the exterior. This establishes the path required in §3. It does not require that the small-period Delaunay chambers be joined by single flips with that same small period.

## 5. Recovering the original period twice

The positive index upstairs equals the reference value $Nm^4-1$. The deck translations at the target split this matrix into the character blocks of $\Lambda/m\Lambda$. Hence

$$
 p_0+(m^4-1)p=Nm^4-1 .
$$

Use this equation for two different sufficiently large $m$. Subtraction forces $p=N$, then $p_0=N-1$. Alternatively, [the scale identity](Conformal.md) bounds each nontrivial block below by $N$ and the periodic one by $N-1$. The sum exhausts these bounds, giving equality block by block. This second argument only needs one sufficiently large cover for the periodic count. Nullity and subtraction give the negative counts. This finishes the proposed proof.

## What this settles

Within this model the number of rising directions and a choice of coordinates spanning them are fixed. Neither a regular lattice nor a short-wavelength cutoff is needed in the sign argument beyond the stated triangulated model. The positive index is preserved under the indicated generic changes of neighbours. The complete determinant generally changes. [Contour and observations](Contour.md) gives a conditional finite Gaussian prescription and derives the scale response it predicts. Physical signature, a choice of measure, the action, a curved background and a derivation of the geometry from observers remain additional problems.
