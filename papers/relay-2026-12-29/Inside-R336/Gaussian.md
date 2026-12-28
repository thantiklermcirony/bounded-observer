# One score per vertex, every triangular face correct

**R336 · Construction and finite certificates for review**

[Guide](README.md) · [Standalone check](gaussian.py) · [Results](gaussian.txt)

Give each vertex a positive radius $r_i$. On each specified triangular face ask for the angle law of the triangle with side lengths $r_i+r_j$. Can the same list of scores supply every face in one observation?

**Yes for a broad class, including the six flipped tori tested in R335.** On any finite simple graph of maximum degree at most seven, it suffices that every neighbouring radius ratio be strictly below three in both directions. The construction gives a jointly Gaussian list with no ties almost surely. It matches even the complete distribution of the three signed edge differences on each individual face under isotropic Gaussian projection. The proof does not cover every possible triangulated torus.

## A concrete generator

For an edge $ij$ put

```math
h_{ij}=\frac{(r_i-r_j)^2}{4r_i r_j}=\sinh^2\!\left(\frac{\log r_i-\log r_j}{2}\right).
```

First assume $H_i=\sum_{j\sim i}h_{ij}<1$ at every vertex. Sample one independent standard normal $G_i$ at each vertex and one $`G_{\{i,j\}}`$ at each undirected edge, all mutually independent. Use the same edge sample at both ends. Set

```math
X_i=\sqrt{2}\,r_i\left(\sqrt{1-H_i}\,G_i+
\sum_{j\sim i}\sqrt{h_{ij}}\,G_{\{i,j\}}\right).
```

The independent private terms ensure a positive definite covariance. The raw scores at nonadjacent vertices are independent. On an edge the variances are $2r_i^2,2r_j^2$ and the covariance is $(r_i-r_j)^2/2$, hence

$$
\mathbb E(X_i-X_j)^2=(r_i+r_j)^2.
$$

This is a single simultaneous construction for a calibrated graph. The coefficients use neighbouring radii. Changing one dial can change another site's response rule. This construction therefore makes no claim of isolated operation under arbitrary later setting changes.

## What agrees and what must differ

Choose a face and realize its three known lengths as a planar triangle with corners $p_i,p_j,p_k$. For $Y_v=p_v\cdot g$, where $g$ is a standard two-dimensional Gaussian, the edge differences have identical variances to those of $X$. Their covariances follow too. For example, with $d_{ij}=r_i+r_j$,

$$
\mathbb E[(X_j-X_i)(X_k-X_i)]
=\tfrac12(d_{ij}^2+d_{ik}^2-d_{jk}^2).
$$

The third edge is a linear combination of the first two. Both vectors of differences are jointly Gaussian with mean zero, so the entire face laws agree. Equivalently subtract the mean of the three readings from each reading, since those centered scores are linear combinations of differences. An arbitrary common positive scale of the edge standard deviations is obtained by multiplying all $X$ by that scale. Absolute vertex offsets are not determined by this comparison.

The direction of $g$ is uniform. The two outgoing projections have opposite signs in a fraction equal to the angle at their common vertex divided by $\pi$. This gives its middle probability. Reversing $g$ exchanges polarities, giving both strict orders with that middle equal probabilities. A uniform unit direction alone agrees at the level of ranks. Matching Gaussian differences calls for the Gaussian radial factor as well.

On any closed walk the actual increments $X_j-X_i$ sum to zero on every draw. If a different edge experiment uses a common Gaussian projection of developed displacements, a walk whose total developed displacement is a nonzero period $p$ has projected sum of variance $`\|p\|^2`$. Those two joint edge laws cannot agree around that loop. No discrepancy is visible on a single triangle. This is an obstruction to a common list for **that joint edge law**, even though its individual face marginals can all come from a common list.

## Extending the range of radii

A sufficient condition with adjustable variances uses any positive numbers $s_i$ and the signed coefficients

$$
b_{ij}=\frac{s_i^2+s_j^2-(r_i+r_j)^2}{2s_i s_j}.
$$

If there are positive $w_i$ with $\sum_{j\sim i}|b_{ij}|w_j/w_i<1$ for every $i$, allocate a fraction $|b_{ij}|w_j/w_i$ of vertex $i$'s unit variance to the shared edge noise. Multiply the edge coefficient at one end by the sign of $b_{ij}$ and fill the remaining variance with private noise. Give the final score standard deviation $s_i$. The two edge coefficients before this last rescaling have product $b_{ij}$, as required. The first generator takes $`s_i=\sqrt2\,r_i`$ and $w_i=1$.

For a bound using only maximum degree $\Delta$ and a common bound $R\ge1$ on neighbouring ratios in both directions, set

$$
D=R+1/R,\qquad s_i=r_i\sqrt{(D+6)/(D+2)},\qquad w_i=1 .
$$

Then $b_{ij}$ is affine in $r_i/r_j+r_j/r_i$. Its values at $2$ and $D$ are $-(D-2)/(D+6)$ and $(D-2)/(D+6)$. Thus $`\Delta(D-2)<D+6`$ suffices. For $\Delta\le7$ this holds whenever $R<3$. The criterion is sufficient only. Failure does not establish an impossible rank law.

One more extension allows arbitrarily small radii inside an old triangular face. Suppose the added triangular mesh develops inside that triangle, with its original three boundary vertices and edges unchanged. Give each new vertex the barycentric combination of those three Gaussian scores at its developed position. Every new edge difference has the required variance by the centered face identity. Repeat within faces as needed. Distinct developed positions have different barycentric coefficients, and interiors of different original faces have different supporting triples. Positive definiteness of the original covariance therefore prevents ties almost surely. This covers repeated insertion of a circle tangent to the three circles of a face. It allows very large local ratios beyond the degree criterion.

## Certifying the six finite examples

Use the flipped torus of R335, side $L=5$, subdivided at $n=1,2,4,8,16,32$. In the periodic triangular lattice with directions $e,f,f-e$, replace edge $[0,e]$ by $[f,e-f]$, then split each face into $n^2$ triangles by parallels. Run `python -B gaussian.py` with Python 3.11, NumPy and SciPy. The program includes the graph construction, R331 angle solver and a raw-score generator `sample_scores`. One illustrative draw per mesh uses the numerical radii. Floating point is used to **propose** integers $R_i$ by rounding scaled positive radii. The following acceptance checks concern the integers themselves.

**Curvature.** For each face put

$$
q_f=\left\lfloor\sqrt{\frac{R_iR_jR_k}{R_i+R_j+R_k}}\right\rfloor .
$$

The exact inradius is in $[q_f,q_f+1)$. Compute the Gaussian integer $A_i+\mathrm i B_i=\prod_{f\ni i}(R_i+\mathrm i q_f)$. The checks $`q_f<R_i`$ and $\deg i\le7$ put the sum of approximate half-angles in $[0,7\pi/4)$. Since $A_i<0$, that sum differs from $\pi$ by at most $|B_i/A_i|$. Replacing every $q_f$ by the true inradius costs at most $1/R_i$ per half-angle by the derivative of arctangent. The script tests

$$
2\left(\frac{|B_i|}{-A_i}+\frac{\deg i}{R_i}\right)<10^{-13}
$$

by integer cross multiplication. Thus every angle deficit $K_i$ at the proposal has absolute value below $10^{-13}$, without numerically evaluating an angle for this test.

**Distance to the true solution.** Work in mean-zero log radii, subtracting the common mean without changing angles. The [R331 stopping argument](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/docs/relay327/Flat.md) uses the derivative of the deficit vector, a weighted Laplacian. Each face at an edge contributes its inradius divided by the sum of the two endpoint radii. The script checks $8q_f\ge R_i+R_j$ on each incident edge. The two faces together give weight at least $1/4$. Connectivity and the simple-path bound on a graph with $N$ vertices give a mean-zero eigenvalue lower bound $1/[2(N-1)^2]$. Indeed bound the squared difference for each unordered vertex pair by $(N-1)$ times the total unweighted edge energy and sum over pairs.

Inside a Euclidean ball of log radius $h=1/20$, each inradius and edge length changes by at most a factor $e^h$ by monotonicity and homogeneity. The eigenvalue bound thus loses at most a factor $e^{-2h}\ge9/10$ on its lower side. The final integer test is equivalent to

```math
\sqrt{N}\,10^{-13}<\frac{9}{400(N-1)^2}.
```

The right side equals $h$ times the retained eigenvalue bound. Integrating the derivative from the proposal to the boundary makes the deficit point strictly outward there. The strictly convex angle potential has an interior minimizer in the ball, which is the unique mean-zero flat solution.

**Consequence.** The integer tests also check $R_i/R_j<5/3$ on both orientations of every edge. At the true equilibrium the ratio is below $(5/3)e^{1/10}\le50/27<2$. Thus $h_{ij}<1/8$ and every row sum is below $7/8$. The first generator already suffices. This conclusion uses the written estimates and the integer checks. The more precise ranges, edge ratios and row sums in [the output](gaussian.txt) are floating-point estimates. No conclusion for every subdivision level or arbitrary triangulation follows from these six certificates.
