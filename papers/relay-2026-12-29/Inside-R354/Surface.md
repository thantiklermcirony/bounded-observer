# A local change of triangles that carries a source

**R354 · Construction, conservation and two readings of a distant boundary**

[Moving wave](Motion.md) · [What a local reader can certify](Test.md) · [Direct triangles](belt.py) · [Output](belt.txt) · [Metric tests](Survey.md)

Can a rule for exchanging records move an angular defect from one place to another, without setting a new value of the angle by hand? Here is a finite example. The source is a conserved excitation. Identifying that excitation with the energy of all matter would be a further claim.

## 1. A family of genuine surfaces

Start with any finite oriented closed connected triangulated surface that is a simplicial complex. There are no prescribed coordinates. For each original face insert a hub and join it to the three corners. For every old edge $uv$, its two faces have different hubs $a,b$. The two triangles meeting along $uv$ form a four-sided patch. Replace $uv$ by $ab$. The patches have disjoint interiors. The hubs were never directly joined, and two distinct original faces share at most one edge. Thus no repeated edge occurs.

The patch now consists of two triangles, one at each tip $u,v$, with common edge $ab$. Insert one marker $w$ in **one** of these triangles and replace that triangle by its three subdivisions. The marker is always joined to $a,b$ and to exactly one tip, called its address. The two allowed settings at this location are

```math
\{uab,vaw,vwb,bwa\},\qquad
\{vab,uaw,uwb,bwa\}.
```

Here a triple denotes an unordered face. Exchanging settings replaces the single edge $wv$ by $wu$ or conversely, and changes the corresponding faces. In either case the patch is a disk with unchanged boundary. The operation is local even on a large surface. This specifies discrete alternatives, without choosing an interpolation of triangle shapes during a quantum transition.

If the original counts are $V,E,F$, the new counts are $V+E+F,6E,4E$. An original vertex of degree $d$ now has degree $d$ plus the number of markers pointing to it. Every hub has degree nine and every marker degree three. The Euler characteristic is unchanged.

**Where geometry enters.** Supply equilateral triangles of side one, glued along their edges. Six triangle angles make a full turn. The intrinsic angular deficit at any vertex is $\pi m/3$ with $m=6-\deg$. These length and angle choices are extra structure. The degree count itself needs only adjacency. The sum of $m$ is six times the Euler characteristic, since each edge contributes two to the degrees. In a sphere it is twelve.

## 2. One exchange with two consequences

Allow $k$ copies of the surface on matching addresses, with the same original sites and separate markers. A source at $u$ can move to $v$ if it exchanges addresses with one marker pointing at $v$ in one copy. The reverse move is allowed as well. One positive contribution and one negative contribution then appear in the angular deficits of that copy, with no change elsewhere. Let $N_x$ indicate source position. For every original site $x$,

$$
\Delta\sum_{\ell=1}^k m_{\ell x}=\Delta N_x .
$$

This is a consequence of exchanging the two addresses. No temperature, probability of acceptance or preference for a geometry is required. The same counting works with several conserved tokens when one moves per exchange. The total change of the deficits remains zero on each copy.

For a physical interpretation, suppose a marker at an address and a source there each carry one unit of the same positive local load. A move using just these two endpoints and one marker must send the marker the other way if this load is locally fixed. This is a strong local conservation premise. Ordinary conservation of a global total would also allow the marker to travel in the same direction, reversing the sign, or to stay fixed, producing zero response. Motion alone does not choose the sign. For kinetic energy on related graphs see the separate [energy test](Energy.md).

**Every time, including coherent motion.** In the joint configuration basis take any Hermitian generator $H$ whose off-diagonal entries make only allowed moves. Diagonal terms can be arbitrary. For any region of original sites $S$, let $M_\ell(S)$ sum the deficits in copy $\ell$ and $N(S)$ count the source. The diagonal matrix

$$
G_S=\sum_\ell M_\ell(S)-N(S)
$$

commutes with $H$ entry by entry, hence with $U(t)=\exp(-itH)$. In particular its full measurement distribution is conserved. If the initial density matrix and $H$ are also symmetric under permutations acting transitively on the copies, the changes have equal expectations in every copy. Thus

$$
\Delta\langle M_\ell(S)\rangle=\Delta\langle N(S)\rangle/k.
$$

[Balance.lean](Balance.lean) proves the matrix statement and the symmetry argument, including the finite region formula. It starts from the allowed exchanges. The surface realizing the degree formula is constructed here. [Witness.lean](Witness.lean) provides a converse test from the record law for one measured evolution. Neither proof assumes that nature supplies these particular exchanges.

An observer reading just one copy need not see a fractional change on any run. In [one exact wave](Motion.md) that copy registers a full unit or none. The average above and a single observation differ.

## 3. A distant loop that can be read without counting the interior

Make a sphere of $L+1$ horizontal rings of $W\ge4$ sites. Join successive rings by vertical edges and one equally oriented diagonal in each quadrilateral. Cap each end with a fan from a new pole. These words describe incidences, without requiring an embedding. Apply Section 1. Initially make each marker on a link crossing from a lower numbered ring to a higher one point to the higher ring. Move the source along a single column from ring zero to ring $L$.

Cut after any ring $`j<L`$, taking the end containing ring zero as the interior. Include all original sites on that side, the corresponding pole, and each hub with a majority of its original corners inside. Include a marker if both its tips are inside and exclude it if neither is. For the $2W$ cells with one tip on each side make two surveys. The first excludes all their markers, the second includes all of them. In each survey the rule is held fixed before and after a pulse.

The inside and outside vertex sets are both connected. On either side the horizontal links can be replaced by paths through majority hubs. All adjacent rings on that side are linked the same way. The pole attaches through the end hubs. Every marker that needs to attach to either side has a hub there. Thicken the two induced subcomplexes up to the midpoint of crossing edges, connecting the midpoints by segments inside mixed triangles. This produces two connected pieces on a sphere with a single common simple closed curve. If there were more boundary components the pieces could not both be connected. The loop lies in the band of the cut and can be arbitrarily far from both endpoints.

Compare an unchanged copy with one whose marker at this cut moved from $v$ to $u$ on a forward step. In either survey, the total interior deficit changes by $-1$ in units of $\pi/3$. Hubs and markers have fixed degree. The source left the region. All interior transfers cancel and the one crossing changes the count. The sign is positive if the end containing the destination is called the interior and the circuit is oriented accordingly.

**Read a direction.** Unfold neighboring triangles across their common edge and carry a direction parallel to itself in this unfolding. A positive circuit of one vertex of degree $d$ returns the direction turned by $(6-d)\pi/3$ modulo $2\pi$. Tile the region by such circuits. Opposite internal paths cancel, and planar rotations commute. This proves the same formula for the boundary with the sum of the interior deficits. For a direct independent computation, number the directed edges of every oriented face $0,1,2$. When crossing edge $i$ to its opposite $j$ in the next face, add $2(j-i)+3$ sixth-turns in the two local frames. A circuit therefore measures the change without querying the source or any interior vertex. This uses the standard geometry of angle deficits, as in [Regge](https://doi.org/10.1007/BF02733251). A comparison before and after requires a frame and a way to follow the specified loop. It cannot count a whole multiple of six from the turn alone.

## 4. A trap for a length measurement

In the belt there are $2W$ mixed original faces, each contributing one crossing between a tip and a hub. Their $2W$ crossing seed edges each give one hub-to-hub crossing and one marker-to-hub crossing. This makes $6W$ before counting marker-to-tip links. In the survey excluding the boundary markers a final link crosses exactly when that marker points inside. In the survey including them it crosses exactly when it points outside.

| Reading | Initial | After one marker crosses inward |
|---|---:|---:|
| Crossing links with boundary markers outside | $6W$ | $6W+1$ |
| Crossing links with boundary markers inside | $8W$ | $8W-1$ |
| Change in the turn, either rule | 0 | $-\pi/3$ |

A midpoint segment has intrinsic length $1/2$. Each cut edge meets two mixed triangles and each mixed triangle has two cut edges. Thus these are also exact perimeter comparisons after multiplying by $1/2$. Both perimeters have relative changes tending to zero for growing $W$. All distances **in graph steps** among the original sites and hubs remain exactly fixed. A shortest path through a marker could be shortened because its three neighbors already form a clique. No claim about all continuous geodesics follows from this observation. [Metric balls](Survey.md) gives a separate test.

The turn persists through a string of changed cells. A loop that surrounds both ends sees zero net change. This geometry has a measurable angular response at large separation, yet it need not reproduce the distance law of a spatial cone. Simply choosing the perimeter convention that shrinks would hide a failure of the stronger hypothesis.

[Direct replay](belt.txt) follows oriented triangles and counts boundary segments separately. It also checks all subsets of moved column markers in three smaller spheres, including disconnected sets of moves. The largest test uses 3,998 vertices. The motion and its cost in time are treated in [Motion](Motion.md).
