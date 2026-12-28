# Do the angle changes survive a survey by distance?

**R354 · Exact ball counts, a sharp bound and a continuum area test**

[Surface construction](belt.py) · [Independent checks](survey.py) · [Output](survey.txt)

A surveyor can measure the volume within a given distance without choosing a path around the source. Does moving the angular defect of a triangulated sphere then produce a different macroscopic cone?

**On the cylindrical family, the answer for balls about the pole is no.** The number of vertices inside a ball can change by one even far from the endpoints of a pulse. But the normalized intrinsic area profile of the entire equilateral surface approaches the same linear function for every placement of the markers. A cone with its apex at that pole would give quadratic area growth.

There are two distinct metrics. The graph distance counts links. The intrinsic distance permits motion anywhere in the triangular faces, all with side length one. We give separate proofs. None of the bounds assumes that the surface has a distance-preserving embedding in three-dimensional space.

## 1. A graph ball can change by exactly half a path, rounded up

Start from an oriented triangulated sphere. Keep its original vertices as **tips**. Insert a hub in each original face. For each original edge $uv$, the adjacent hubs $a,b$ form the two triangles $uab,vab$. The edge $uv$ itself has been removed. Subdivide exactly one of these triangles by a new marker joined to its three corners. Call tips and hubs the old vertices. A pulse along $u\to v$ moves that marker from the $v$ triangle to the $u$ triangle.

Fix an old root $o$. Let $d$ denote distances from $o$ on the graph of old vertices. A marker's neighbours form a clique, so a shortest route to a marker has length one plus the least old distance of its neighbours. Write $g=\min(d(a),d(b))$. Since both tips touch both hubs, the marker pointing to $u$ has distance

```math
1+g-\mathbf1\{d(u)=g-1\}.
```

For a simple path $x_0,\ldots,x_k$ of original edges, move each of its $k$ markers along the pulse convention. Write $V(r)$ for the number of all vertices within graph distance $r$, and $\Delta$ for the result after the moves minus the result before. For integer $r\ge0$,

```math
\Delta V(r)=\sum_{i=0}^{k-1}\mathbf1\{g_i=r\}
\left(\mathbf1\{d(x_i)=r-1\}-\mathbf1\{d(x_{i+1})=r-1\}\right).
```

It follows that

$$
|\Delta V(r)|\le\lceil k/2\rceil,\qquad
\sum_{r\ge0}|\Delta V(r)|\le k.
$$

Indeed every nonzero term is a crossing of the tip set $d\le r-1$. All crossings along the path alternate outward and inward. The test $g_i=r$ may hide some crossings but cannot increase the number in either direction. Each moved marker affects at most one radius. Also the change is bounded by the number of switched markers on the affected one-step shell.

A version giving each vertex a third of each incident triangle's area has an exact correction. With $a_\triangle=\sqrt3/4$ and $V_A$ the sum of these assigned areas in the graph ball,

```math
\Delta V_A(r)/a_\triangle=\Delta V(r)
+\tfrac13\big(\mathbf1\{d(x_0)\le r\}-\mathbf1\{d(x_k)\le r\}\big).
```

Each marker keeps degree three. The changes of tip degree telescope and the hubs keep their degrees. This assigned area differs from the area cut out by an intrinsic distance ball.

### Sharpness

Build a sphere from a ring $L_i$ of $2w$ tips and a ring $H_j$ of $w$ tips, $w\ge3$. Join the first ring to a north pole and the second to a south pole. Close the intervening band with three triangles per $j$,

$$
(L_{2j},L_{2j+1},H_j),\quad
(L_{2j+1},L_{2j+2},H_j),\quad
(L_{2j},H_j,H_{j-1}),
$$

with indices cyclic. Split only the first triangle of every triple into three by an extra tip. Now apply the hub and marker construction.

From the north pole all $L$ tips are at distance two. The $H$ tips are at three through the hubs of the unsplit second triangles. The only distance-two band hubs are across the lower ring edges from cap hubs. Thus $L_{2j}\to H_j$ has both adjacent hubs at distance three, whereas $H_j\to L_{2j+2}$ touches a distance-two hub. The first edge contributes one and the second contributes zero at radius three. Any simple prefix of $L_0,H_0,L_2,H_1,\ldots$ attains the bound there. Reversing the pulses attains its negative. Increasing $w$ permits any length. A bounded additive change of distances can therefore mask a large count on a crowded shell.

## 2. The large-scale graph comparison is stronger

A moved marker changes its neighbour set by replacing one tip and retaining both hubs. Every removed neighbour is within one old edge of a retained one. Consequently a distance between any two named vertices changes by at most two, even if **all** markers are rearranged. Route from each marker endpoint via its chosen old neighbour, replacing that neighbour by a retained one if necessary. The intervening route uses only the old graph. Reverse the argument for the opposite inequality. Equal endpoints have distance zero.

After multiplying every link length by $h$, matching identical labels changes every pair distance by at most $2h$ and carries uniform counting measure to itself. Thus at vanishing mesh the two graphs have the same metric and uniform-measure limits whenever either limit exists. Directly, a ball of radius $R$ lies between the other arrangement's balls of radii $R-2h$ and $R+2h$, with negative radii empty. This works even for a moved root. A limiting ball count transfers at every continuity radius. It need not transfer at a jump. No length assumption on the pulse is needed here.

For the continuous triangular faces one more general bound holds. The two triangles and their marker in each changed cell make a disk of perimeter four with the same boundary before and after. For old endpoints, replace the portion of a path between entry into and last exit from each changed cell interior by a boundary route of length at most two. Distinct interiors are disjoint, and boundary routes enter none of them. Applying the argument both ways bounds the absolute intrinsic distance change by $2k$ for $k$ changed cells. The bound implies stability when $kh$ vanishes, but gives no useful small error for a pulse of macroscopic length. We treat that case on a family next.

## 3. A tube with an exact graph ball formula

Take the sphere in [the tube construction](belt.py) with rings $i=0,\ldots,n$ of width $w\ge4$ and two pole tips. In band $i$ call a hub lower when its original face has two tips in ring $i$, and upper when it has two in ring $i+1$. A cap hub belongs to an original face containing a pole.

Assign the following heights, with the north pole as root.

| Old vertex | Height |
|---|---:|
| North pole, north cap hub | $0,\ 1$ |
| Tip on ring $i$ | $3i/2+3/2$ |
| Lower and upper hub of band $i$ | $3i/2+2,\ 3i/2+5/2$ |
| South cap hub, south pole | $3n/2+2,\ 3n/2+3$ |

Graph distance is exactly the ceiling of height. Adjacent old heights differ by at most one, giving the lower bound. To attain it, reach a ring tip via a lower hub of the preceding band, or a cap hub at ring zero. Reach a lower hub via the upper hub across its horizontal edge, using the cap at the first band. An upper hub is reached via its lower-ring tip. Finish the same way across the last horizontal edge and into the south pole. The heights in each of these steps increase by one.

Take a path advancing one band per link from ring zero to ring $n$. Either of the two forward choices works in each band. For $i=2j$ the lower tip and nearer hub have the same distance $3j+2$, so the marker stays at the same radius. For $i=2j+1$ the two hubs are both at $3j+4$ while the lower tip is one step nearer. The marker enters exactly one ball. In total,

```math
\Delta V(r)=
\begin{cases}
1 & r=3j+4,\quad 0\le j<\lfloor n/2\rfloor,\\
0 & \text{otherwise}.
\end{cases}
```

The effect persists to large radii but does not grow with the circumference. This statement uses every vertex, including the moving markers.

## 4. Intrinsic balls through the full triangular faces

Let $A(R)$ denote the true area within distance $R$ of the north pole. The sphere has $12w(n+1)$ unit equilateral triangles. For **every** choice of stellar subdivisions and $t=\min(2R/3,n)$ at $R\ge0$,

$$
t-3\ \le\ \frac{A(R)}{12w a_\triangle}\ \le\ t+2 .
$$

More directly, any two choices have normalized ball areas differing by at most $4/(n+1)$, simultaneously at every radius.

**Lower bound on distance.** Keep the table but change only the two pole heights to $1/2$ and $3n/2+5/2$. Give each marker the average of its three old neighbours' heights. Interpolate affinely on each equilateral face. For heights $x,y,z$ the squared norm of the gradient is

$$
\tfrac23\big((x-y)^2+(y-z)^2+(z-x)^2\big).
$$

Every original triangle of tips and hubs has height range at most $1/2$, or has three equally spaced heights spanning one. This follows from the table separately for a horizontal edge, an edge between rings and a cap edge. In the second case the marker, when present, is at the middle height. Thus all new triangular gradients also have norm at most one. Height change bounds the length of every path, including paths that cut across faces.

**Partition into bands.** Count the cells of the $w$ horizontal edges on ring $i$ and the $2w$ edges from ring $i$ to ring $i+1$ together as band $i$ for $`0\le i<n`$. This assigns $12w$ triangles per band. The remaining $12w$ triangles come from the last horizontal ring and the two sets of pole edges.

Every point of band $i$ is at distance at least $3i/2+1/2$ by its height above the north pole. Conversely each point is in a unit triangle with an old vertex whose graph distance is at most $3i/2+7/2$. The point is within one of that vertex, so its intrinsic distance is at most $3i/2+9/2$. In units of one band area,

```math
\#\{i:3i/2+9/2\le R\}
\le A(R)/(12w a_\triangle)
\le 1+\#\{i:3i/2+1/2\le R\}.
```

Rounding gives the claimed bounds. The two counts differ by at most three, so including the unassigned band leaves at most four bands of uncertainty.

**Consequence.** At radius $R=(3n/2)z$, the normalized area tends uniformly to $\min(z,1)$ for $z\ge0$, with error at most $4/(n+1)$ independently of $w$. For fixed $`0<z<1`$, doubling the radius from $(3n/4)z$ to $(3n/2)z$ doubles area in the limit. For a flat cone of any fixed positive aperture $\alpha$, balls about its apex have area $\alpha R^2/2$ and that ratio is four. The tube comparison rules out that macroscopic profile at this pole. It does not classify other sequences of surfaces, responses around arbitrary interior points, or the full intrinsic metric limit.

The [replay](survey.py) verifies the crossing identity and assigned areas, the sharp spheres and the tube formula. For the intrinsic estimate it checks the local gradients in both possible subdivisions of every cell and the complete band bounds. It uses no numerical geodesic approximation. The continuum argument and size limit are written proofs.
