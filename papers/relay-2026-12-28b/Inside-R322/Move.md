# What moves when the number of places stays fixed?

**Daniel John Murray · Bounded Observer · R322 · Mathematical example for review**

[Guide](README.md) · [Clock test](Alias.md) · [Integer and spectral checks](move.py) · [Results](move.txt)

**Yes, one vertex can move in a closed cubical three-manifold while every global cell count stays fixed.** A single move exchanges four cubes for four. The total edge deficit is unchanged, but the photon spectrum, its highest frequency and its half-sum all change. A second pair of examples keeps even the entire histogram of edge deficits fixed. It still changes the half-sum.

## 1. Precisely what is being compared

The physical array here is a closed three-dimensional complex of unit cubes. A fourth coordinate only specifies the gluings. Start with ordinary unit four-cubes on the integer grid. Keep the three-cubes belonging to exactly one four-cube, with all their faces. All examples below are cubical three-spheres. The array is the boundary alone. No oscillators, volumes or costs in a four-dimensional interior enter the comparison.

Let $(V,E,F,C)$ count vertices, edges, squares and three-cubes. Write $q_e$ for the number of incident cubes at an edge. Its circular link has equally many vertices and edges, so $q_e$ also counts incident squares. There are two cubes at each square and the Euler characteristic is zero. Thus

$$
 F=3C,\qquad E=V+2C,\qquad
 \sum_e(4-q_e)=4E-12C=4(V-C).
$$

The deficit angle at an edge is $(\pi/2)(4-q_e)$. Unit edge lengths make its integrated sum an exact count.

Use the free, noncompact Maxwell field with a unit coefficient on each squared edge momentum and each squared face curl. With signed edge-to-square incidence $K$ and $A=K^\top K$, the physical frequencies are $\sqrt{\lambda}$ for the positive eigenvalues $\lambda$ of $A$. Indeed the equations on the nonzero sector give $\ddot p=-A p$. Exact gradients and harmonic one-forms have zero curl. For any connected closed three-manifold in this convention,

```math
 \mathrm{rank}\, K=E-(V-1)-b_1=2C+1-b_1
```

with real Betti number $b_1$. The extra subtraction matters on a general topology. In the examples $(b_0,b_1,b_2,b_3)=(1,0,0,1)$. The ground-energy convention tested is $Z=\frac12\sum_{\lambda>0}\sqrt{\lambda}$ with $\hbar=1$. Other local kinetic weights or geometry-dependent subtractions are different models.

There is a small exact spectral witness. Each square contains 12 ordered pairs of distinct edges. In these grid subcomplexes two distinct edges are in at most one common square. Consequently

```math
 \mathrm{tr}\, A=4F,\qquad
 \mathrm{tr}\, A^2=\sum_e q_e^2+12F .
```

In particular the second trace can change at fixed total deficit. The zero eigenvalues do not contribute. A cubical isomorphism could only permute and reorient the incidence bases, so different traces also prove nonisomorphism.

## 2. One move, no change in any global count

Start on the boundary of $[0,2]^4$ subdivided at the integers. Remove the four-cube $[1,2]^4$ from the auxiliary filling. On the physical array this replaces the four outer facets of just that four-cube with its four inner facets. In coordinates $y\in[0,1]^4$ local to the corner, the two patches are

```math
 \{\max_i y_i=1\},\qquad \{\min_i y_i=0\}.
```

Each is a closed three-ball, since radial projection from the origin sends the first homeomorphically to the standard three-simplex by $y\mapsto y/\sum_i y_i$, and reflection gives the other. Their common boundary is precisely the mixed set with both a zero and a one. The rest of the original array meets either patch just on that interface. Replacing one ball with the other fixing the interface preserves the three-sphere. The intrinsic cubical metrics on the patches need not agree relative to the interface.

Each side has the same internal cells relative to the common boundary, one vertex, four edges, six squares and four cubes. The old vertex $(2,2,2,2)$ disappears and $(1,1,1,1)$ becomes a boundary vertex. This is a literal displacement of one counted vertex. It does not assign an independently conserved mass to that vertex.

The four disappearing and four appearing edges have valence three. Among interface edges, one coordinate varies and the other three include both zeros and ones. Before the move all 24 have valence four. Each loses as many incident cubes as there are fixed ones and gains as many as there are fixed zeros. Twelve become threefold and twelve become fivefold. In the deficit count the two groups gain and lose 12 respectively. In the second trace they contribute a net increase

$$
 12(3^2+5^2-2\cdot4^2)=24 .
$$

Both arrays have $(V,E,F,C)=(80,208,192,64)$ and 129 positive modes.

| Array | Counts of $q=3,4,5$ | $`\mathrm{tr}\,A^2`$ | Highest frequency | Half-sum $Z$ |
|---|---|---:|---:|---:|
| Original | 64, 144, 0 | 5184 | 3.2498543 | 154.4325913 |
| Corner removed | 76, 120, 12 | 5208 | 3.2602248 | 154.3092885 |

The displayed spectral decimals are approximate. The [replay](move.txt) gives outward enclosures. The move has support in one unit four-cube. It also works at a corner of any larger integer box with all sides at least two, with the same trace difference.

## 3. A local addition with nonzero surplus

There is a smaller way to see the role of the surroundings. Attach a new four-cube meeting the old filling exactly in one facet. The boundary exchanges one three-cube for seven. The old facet and the other seven facets are both balls with the same cubical two-sphere boundary. The latter ball is the opposite three-cube with a collar on its boundary. This preserves the topology.

The increments are $(8,20,18,6)$ and $\Delta(V-C)=2$. The twelve edges of the attaching facet each gain one incident cube. The twenty new edges all have valence three. In particular the change of the second trace depends on the old sum of the twelve valences. For two choices of attaching facet on the same starting array the difference in the changes is twice the difference of those local sums.

Start with the four-cubes at lower corners $(0,0,0,0)$ and $(1,0,0,0)$. Attach at $(2,0,0,0)$ for a straight row or $(1,1,0,0)$ for a turn. In the turn the extra intersection with the first cube is a square already contained in the attaching facet. Four attaching edges have one more neighbour than in the straight case. Thus the second trace changes from 1536 to 1544 at fixed $(32,72,60,20)$ and 41 modes. The half-sum changes from about 48.987784 to 48.959373.

One may undo a protrusion here and add one elsewhere. That moves a net surplus of **two** between patches. The individual operations change the counts, so a strictly count-preserving update would have to pair them or use a reservoir. The four-for-four replacement above needs neither.

## 4. Even the valence histogram misses something

Take the boundary of $[0,3]\times[0,2]^3$ with unit subdivisions. Remove two corner four-cubes from its filling. The left cube starts at the origin and the right one at $(2,\epsilon_1,\epsilon_2,\epsilon_3)$ with $j$ leading ones followed by zeros in the last three coordinates. These patches lie respectively in $[0,1]$ and $[2,3]$ of the first coordinate, so their closed supports are disjoint. To switch the right placement, undo its move then apply the new right move. Each step preserves all counts and leaves the left patch alone.

In all four cases the counts are $(106,282,264,88)$, the histogram is $(96,162,24)$ at valences $(3,4,5)$ and there are 177 positive frequencies. All four have $`\mathrm{tr}\,A^2=7224`$ and $`\mathrm{tr}\,A^3=54192`$.

| $j$ | $`\mathrm{tr}\,A^4`$ | $`\mathrm{tr}\,A^5`$ | $`\mathrm{tr}\,A^6`$ | Half-sum $Z$ |
|---:|---:|---:|---:|---:|
| 0 | 434460 | 3662196 | 32097492 | 211.665381 |
| 1 | 434416 | 3660796 | 32069634 | 211.667270 |
| 2 | 434400 | 3660276 | 32059128 | 211.667751 |
| 3 | 434400 | 3660276 | 32059080 | 211.667860 |

Thus the last two arrays agree in the first five positive spectral power sums of $A$ and disagree at the sixth. No sum of an identical function of each edge's own valence can account for their half-sum difference. The placements of the two congruent patches relative to one another matter.

## 5. How the numerical enclosures are checked

The [script](move.py) constructs all incidences from the unit grid, checks that consecutive differentials compose to zero and verifies primal and dual connectivity. Integer matrix multiplication gives the trace witnesses directly. There is also a certificate for the half-sums and highest frequencies. A floating eigensolver only suggests integer matrices $R,Y$ with $Y$ diagonal and sorted, at scale $S=2^{46}$. Put $X=R/S$, $D=Y/S$ and let $n$ be the number of edges. Using $n$ times the maximum absolute entry as an operator-norm bound, compute

$$
 \epsilon=\frac{n\max|R^\top R-S^2 I|}{S^2}<1,\qquad
 \rho=\frac{n\max|S A R-RY|}{S^2}.
$$

The orthogonal polar factor $U$ of $X$ satisfies $`\|X-U\|\le\epsilon`$ by the singular-value bounds. The code verifies $`\|A\|,\|D\|\le20`$. Thus

```math
 \|A-UDU^\top\|\le\rho+40\epsilon .
```

Min-max encloses each ordered eigenvalue about the corresponding diagonal entry of $D$. The first $V-1$ vanish by gradient connectivity. The rest have strictly positive certified lower bounds, independently confirming the photon rank. Taking integer square roots of the enclosing numerators and rounding outwards gives the reported intervals. The large products use integer limbs and Python integers. The fixed-width products are checked against their size bounds.

## 6. What this settles

The signed integrated deficit and the number of physical photon modes are genuine counting identities under their stated hypotheses. Neither identity fixes the photon energy. The examples also leave the total number of scalar sites fixed. A subtraction depending only on the global counts cancels between the paired arrays.

This tests finite, discrete rearrangements. It does not contradict a first-order envelope argument about a smooth optimum, predict the sign of a continuum weak-curvature coefficient or supply a physical evolution that performs the replacements for free. If a closed dynamics is to implement these moves while keeping total energy, it has to identify where the change in photon ground energy goes. Equating matter content to the vertex surplus alone does not answer that question.
