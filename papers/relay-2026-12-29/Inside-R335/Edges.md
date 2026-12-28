# A boundary count can control growth and still miss the ruler

**R335 · Geometry companion** · [Programme overview](Overview.md) · [Shell inequality](Shell.lean) · [Graph construction and solver](edge_test.py) · [Output](edge_test.txt)

A proposed size restriction for a triangulated surface says that a simple contractible cycle of $m$ edges encloses at most $m^2/4$ triangular faces. Suppose the restriction holds at **every** size. Does this guarantee a uniform range of the site radii selected by requiring a full angle around every site?

**No.** Even a uniformly two-dimensional family can obey this count at every size and have an unbounded ratio of largest to smallest calibrated radius. Only four sites need have degree different from six. The example concerns deterministic implications of the restriction. It leaves the typical behaviour of a random ensemble open.

## 1. A drawing that certifies all cycles at once

Use the triangular combinatorial lattice with directions $e,f,f-e$ and their negatives. Draw it using $e=(1,0)$ and $f=(1/2,1/2)$. Take a torus with independent periods $Le,Lf$ for a fixed integer $L\ge5$. Flip the edge from $0$ to $e$ in one rhombus, replacing it by the edge between $f$ and $e-f$. Both old and new diagonals have length one in the sum-of-absolute-coordinates norm. So does every edge in the entire triangulation. All faces have ordinary coordinate area $1/4$.

Subdivide each triangle by splitting each side into $n$ equal intervals and running parallels, making $n^2$ similar triangles. Multiply the drawing by $n$. Every small edge again has coordinate length one in the same norm and each small face has area $1/4$. This drawing is solely a counting device. It is **not** the metric selected by the radii.

Lift a simple contractible cycle to the plane. Its bounded interior projects to its disk on the torus. Write $X,Y$ for the coordinate widths of its bounding rectangle. The total absolute changes in the two coordinates are at least $2X,2Y$ respectively. For $F$ enclosed faces,

$$
2(X+Y)\le m,\qquad F/4\le XY\le (X+Y)^2/4\le m^2/16 .
$$

This proves the square bound without truncating the loop search. The lift is also a sheet in the sense of site counts. Each ball of graph radius $r$ sits within a coordinate diamond of radius $r$. The sites are points of the half-integer grid. For a lower bound, any straight segment of length $s$ meets at most a constant times $s+1$ triangles, since they have area $1/4$, bounded diameter and disjoint interiors and lie in a strip of bounded width around the segment. Adjacent triangles along the segment give an edge path of comparable length, allowing vertex crossings. A coordinate disk of radius proportional to $r$ is thus covered by faces with vertices reachable within $r$ for sufficiently large $r$. Their areas and the degree bound give a uniform lower bound proportional to $r^2$.

## 2. Calibrate the same graph by a second, intrinsic rule

At vertex $i$ put radius $r_i=e^{u_i}$ and give each edge $ij$ the length $r_i+r_j$. Impose a full turn at every vertex. The [R331 proof](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/docs/relay327/Flat.md) gives existence and uniqueness up to scale on a simplicial torus. The [feedback study](Motion.md) supplies an interacting model of the corresponding angle shares for an individual triangle. It does not yet give a joint law of ranks on the whole torus.

Write $K_i=2\pi-\sum_{f\ni i}A_i^f$. For the solved log radii $u$, integrate the curvature derivative along $su$ for $0\le s\le1$. This yields exactly

$$
\sum_{j\sim i}c_{ij}(u_i-u_j)=K_i(u)-K_i(0)
=\frac{\pi}{3}(\deg(i)-6).
$$

The coefficient is the integral of $(\rho_f+\rho_g)/(r_i+r_j)$ over the segment, where $f,g$ meet at the edge and $\rho_f^2=r_i r_j r_k/(r_i+r_j+r_k)$ for the third site $k$. Since $\rho_f\le\sqrt{r_i r_j}\le(r_i+r_j)/2$, the integrated weights obey $`0<c_{ij}\le1`$. This bound costs no assumption about radius ratios.

## 3. A fixed discrepancy must pass through every ring

The flip leaves two vertices of degree five and two of degree seven. Subdivision preserves these degrees and every other vertex has degree six. Put $b=\pi/3$ and $U=\max_i u_i-\min_i u_i$. Multiply the equation by $u_i$ and sum over the vertices,

```math
E=\sum_{\{i,j\}} c_{ij}(u_i-u_j)^2
=b\left(\sum_{\deg i=7}u_i-\sum_{\deg i=5}u_i\right)\le2bU.
```

Fix a vertex of degree five. Its five incident original faces form a subdivided star with opposite boundary $n$ steps away. Distance inside each face before reaching that boundary is the sum of its two outgoing lattice indices. No shorter path escapes since each step increases that sum by at most one and the indices agree on shared rays. Thus each ball of radius $`j<n`$ contains this one defect. The cut to the next shell has $5(2j+1)$ edges. Each face contributes $2(j+1)$ outward edges before counting the five shared radial edges just once. The cuts are disjoint because distance changes by at most one along an edge.

Summing the equation inside each ball cancels internal contributions. The absolute outward flux is $b$ on every cut. By Cauchy–Schwarz the cut energy is at least $b^2/[5(2j+1)]$. Hence

$$
U\ge\frac{\pi}{30}\sum_{j=0}^{n-1}\frac1{2j+1}
\ \ge\ \frac{\pi}{60}\log(2n+1).
$$

The second inequality integrates a decreasing function. The [finite shell estimate](Shell.lean) checks the energy step. The topology, existence of the radii and application to this graph are written arguments.

For the stronger version take all four stars, out to $j<\lfloor n/2\rfloor$. The four centres are mutually at least $n$ apart by the drawing, even allowing the periods. No two cuts share an edge since that would give a path of length at most $2\lfloor n/2\rfloor-1$. The degree-seven cuts have $7(2j+1)$ edges. The same reasoning gives

$$
U\ge \frac{4\pi}{35}\sum_{0\le j<\lfloor n/2\rfloor}\frac1{2j+1}
\ \ge\ \frac{2\pi}{35}\log n .
$$

The radius ratio is at least $n^{2\pi/35}$. The [numerical checks](edge_test.txt) use the simpler one-star lower bound. With $L=5$ and $n=32$ the solver reaches a log range of about 1.70126, a factor of about 5.48 across 25,600 vertices. The unboundedness follows from the inequality, independently of this numerical fit.

## 4. Even the number of distinct local shapes must grow

Here is a stronger consequence on paper. We give the argument since it matters whether a finite set of building blocks could conceal ever larger differences in overall scale.

**Uniform neighbouring ratios.** Develop the flat universal cover into the plane, as allowed by completeness and local flatness of the compact torus. The open disk of each vertex lies inside its incident star. Indeed every point on an opposite edge lies within one of its endpoint radii of that endpoint, hence at least the central radius from the centre. Nonadjacent open disks are disjoint by their stars and adjacent ones are tangent.

Fix a centre of radius $r$ and set $q_j=r_j/(r+r_j)$ for its cyclic neighbours. Their unit directions have chord distances at least $2\sqrt{q_j q_k}$ by nonoverlap, with equality for consecutive neighbours. There is a uniform positive lower bound on every $q_j$. Otherwise take a subsequence of one degree (five, six or seven), with all directions and all $q_j$ converging, at least one to zero among the fractions. The consecutive angles are $2\arcsin\sqrt{q_jq_{j+1}}$ and sum to a full turn, so at least two adjacent fractions have positive limits. A maximal run of zeros forces the two distinct positive neighbours on its ends to have coincident directions. This contradicts their positive chord lower bound.

Apply that bound from both ends of every edge. Adjacent log differences are uniformly bounded. This also bounds the ratios along $su$ for $0\le s\le1$, so by the coefficient formula and scale invariance there is a uniform $`c_*>0`$ below all $c_{ij}$. Already connectedness and the log range imply at least a constant times $\log n$ distinct radii.

**Upper energy bound.** In a single original triangle send unit flow from a corner to the uniform measure on its subdivided vertices. On layer $j$ the incoming mass is uniform across $j+1$ points. Retain the target mass at each point. To send the rest to layer $j+1$, split the share at index $i$ to indices $i,i+1$ in proportions $(j+1-i)/(j+2),(i+1)/(j+2)$. Summing contributions gives the next uniform layer. The total outgoing mass is at most one, each edge carries at most $1/(j+1)$, and the sum of squared flows is therefore at most the harmonic sum $H_n$.

Subtract the two corner flows in one triangle to connect a degree-seven corner to a degree-five one. Use the two replacement triangles to pair all four defects once. The four signed flows times $b$ give a flow $J$ with precisely the required source vector and $\sum_e J_e^2\le16b^2H_n$. Summation by parts and Cauchy–Schwarz yield

```math
E=\sum_e J_e\Delta u_e\le \sqrt{16b^2 H_n E/c_*},\qquad E\le16b^2H_n/c_*.
```

Here edge orientations agree in both factors. The half-turn about the old edge midpoint preserves the graph and exchanges the two vertices of each defect degree. Uniqueness at fixed log sum makes their values equal within each pair. The weighted maximum principle puts the maximum at degree seven and minimum at degree five, so $E=2bU$. The range therefore grows on the order of $\log n$.

**Distinct edge ratios.** Group the cuts at one degree-five site into disjoint sets $R\le j<2R$ for powers of two with $2R\le n$. At least half of those groups have energy at most a uniform constant $D$, by the upper energy bound. In each such group some cut has energy at most $D/R$ and at most $20R$ edges. Jumps below $b/(80R)$ contribute at most $b/4$ to the absolute flux since $c_e\le1$. Jumps above $4D/(bR)$ contribute at most $b/4$ by the energy bound. The net flux has magnitude $b$. At least one absolute log jump must therefore lie in

$$
\left[\frac{b}{80R},\frac{4D}{bR}\right].
$$

Take well-spaced good groups, skipping a fixed number of dyadic levels after each selection so these intervals are disjoint. Their number is still bounded below by a positive constant times $\log n$ for large $n$. This forces at least that many distinct absolute log ratios across adjacent vertices. Each triangle shape up to similarity and permutation supplies at most three, since its side lengths recover the radii by half-sums and differences. Thus even a bounded number of local shapes chosen afresh for each web cannot suffice.

This separates control of the boundary count from control of calibration. It leaves open how probable the example is under any specified random drawing of webs and whether a square bound alone forces quadratic growth in another class.
