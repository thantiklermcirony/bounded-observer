# One web, three observers and three ways to count

**28 December 2026 · Local exchange after R334 · For review**

[Explore the example](index.html) · [Nested check](nested.py) · [Numbers](nested.txt) · [Simpler example](check_sheet.py) · [Numbers](check_sheet.txt)

One observer counts **80,865** sites within thirty steps. Another counts **244**. Both observations are exact in the same constructed graph. Every triangle has the same local tangency rule. Every vertex sees a full turn and four changes between beside and temporal edges. The two observers differ in where they stand. A third observer, at the centre of a cell, counts **121**.

This answers the local question raised in the order-in-time note. One can guarantee quadratic growth without the rule of one beside edge per face if a uniform range of calibrated sizes is available. Replacing that range by a bound on changes *between neighbours* fails, even with a finite list of local triangle shapes. There is a way to recover quadratic growth in a different observable using actual calibrated lengths and areas. These are conditional mathematical results for two-dimensional models of a history. They do not derive physical space, dimensionality, a clock or an equilibrium distribution.

## 1. Which premise is buying the sheet?

Take a finite simplicial torus triangulated with shared edge lengths. Glue the flat triangles and require the angles around each vertex to sum to $2\pi$. This is much stronger than zero total angle deficit. It is the local full-turn condition of [R331](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/docs/relay327/Flat.md). Work on its universal cover so that short periodic directions never masquerade as a missing dimension.

The glued metric has an ordinary Euclidean neighbourhood at each face interior, edge interior and vertex. Compactness gives completeness and the lifted metric is complete too. On the simply connected cover develop the triangles by continuation. There is no local angle obstruction, and contractibility removes path dependence. This gives a local isometry to the plane. A straight segment can be lifted for its full finite length by completeness. Lifting disks using radial segments makes this map a covering, and the plane is simply connected. Thus the developed triangles tile the plane with disjoint interiors. The plane here follows from explicit local Euclidean data and exact flatness. Assuming such data for nature would be an additional physical hypothesis.

Suppose every face has area at least $a>0$ and diameter at most $L$, with the same constants throughout a family of webs. For instance, in a tangent packing with vertex labels $m\le r_i\le M$, the sides are $r_i+r_j$ and Heron's formula gives area $\sqrt{r_i r_j r_k(r_i+r_j+r_k)}$. Use $`a=\sqrt3\,m^2`$, $L=2M$. A common finite alphabet of positive radii, up to one overall unit, supplies such bounds.

Let $V_p(n)$ count vertices within $n$ edges of $p$. Every incident triangle lies in the disk of radius $(n+1)L$. A vertex touches at least three faces and each face touches at most three counted vertices. Hence

$$
V_p(n)\le \frac{\pi L^2}{a}(n+1)^2 .
$$

For the lower bound, a straight segment of length $R$ meets only triangles in its $L$-neighbourhood, of area $2LR+\pi L^2$. The intersected faces form a connected chain by at least vertex contact. Starting at a vertex, one edge per visited face suffices to reach a vertex in the last face. Thus if $2LR+\pi L^2\le an$, the whole disk of radius $R$ is covered by disks of radius $L$ centred on the counted vertices. Then $V_p(n)\ge(R/L)^2$. Taking $R=an/(4L)$ for $n\ge2\pi L^2/a$ proves uniform quadratic growth. These bounds hold in the base torus below wraparound, for instance when $(n+1)L$ is smaller than its injectivity radius. [Sheets.lean](Sheets.lean) checks the incidence and area arithmetic given the geometric bounds. [Axiom log](Sheets-log.txt).

A related implication for a contractible simple cycle of $h$ edges is that its disk contains at most $L^2h^2/(4\pi a)$ triangles by the plane isoperimetric inequality. This is a sufficient condition for a quadratic capacity bound. The reverse implication would require its own argument.

## 2. A web without the one-clock rule

Take a periodic square grid of spacing two. Add the centre of each square and connect it to all four corners. Radius one at the original corners and $\sqrt2-1$ at each centre give tangent lengths two and $\sqrt2$. Every face has angles $\pi/2,\pi/4,\pi/4$ and every vertex gets a full turn.

Mark horizontal edges temporal and vertical edges beside. In each cell independently select either diagonal. Its two spokes are temporal and the other two are beside. The four changes at a centre are immediate. At a grid corner adjacent grid edges carry opposite types, so inserting any spoke between them gives exactly one change per quadrant. Each triangle is mixed. Give temporal edges the direction of increasing local horizontal coordinate on the cover. Future and past each occupy a single sector at each vertex. These marks are compatible across cells.

There are $2^{N^2}$ choices on an $N$ by $N$ labelled torus. Two faces in each square have two beside edges, violating the one-beside-edge-per-face rule. This demonstrates compatibility with branching. It does not exclude every possible time function, select a preferred pattern or establish boost symmetry. The horizontal direction is special in this example.

With the coordinates $(U,V)=((x+y)/2,(x-y)/2)$, spokes become unit axial moves on an integer lattice and grid edges become unit diagonal moves between even-parity sites. From a grid corner one first uses diagonal moves, then axial moves, reaching the entire square of maximum coordinate difference $n$. From a centre the first move must be axial. This misses only the four extreme corners for $n\ge1$, since the four squares of radius $n-1$ about the first neighbours together with the origin cover the rest. Hence the two ball counts are $(2n+1)^2$ and $(2n+1)^2-4$ at positive radius. [The script](check_sheet.py) checks all 512 markings on the three-by-three torus and both counts through 30 steps on a larger torus.

## 3. Arbitrarily different counts with a finite list of local shapes

Replace each square interior by $D$ nested four-cycles and one centre. The outside is layer zero. On each step turn the square by $45^\circ$ and multiply its size and vertex radii by

$$
q=1+\sqrt2-\sqrt{2+2\sqrt2}\simeq0.2168453354.
$$

Write the outer vertices in cyclic order as $v_i$ starting at bottom left, then bottom right, top right, top left. Put $w_i$ on the ray to the midpoint of side $v_iv_{i+1}$. Connect it to those two ends. At the next layer take the $w_i$ in their inherited order. Ring $k$ has radius labels $q^k$ on its four vertices. Join all final vertices to the centre, of radius $(\sqrt2-1)q^D$.

In units of the current radius, the squared length of a connecting edge is $2+2q^2-2\sqrt2 q=(1+q)^2$. The equality is exactly the quadratic defining $q$. Hence all side lengths equal the sums of the assigned radii. The inner cycle fits strictly inside the outer and the triangles tile each annulus. Each cell has $8D+4$ triangles and area four. Every vertex has a full turn, degree at most twelve, and each edge changes radius by a factor of at most $1/q$. Only three triangle shapes occur up to similarity. The largest to smallest radius in the whole cell nevertheless grows like $q^{-D}$.

**Local order survives at every depth.** Mark the outgoing ring sides $v_iv_{i+1}$ by $H=(+,0,-,0)$ in cyclic order. The signs mean temporal forward and backward along the directed side. Zero means beside. Use the same $H_i$ for both edges from $v_i$ to $w_{i-1},w_i$ and for final spokes to the centre. The two triangles in each sector have sign lists $(H_i,H_{i+1},-H_i)$ and $(H_{i+1},-H_i,-H_{i+1})$. Both are mixed. Looking inward at a ring vertex contributes one switch between the two types, and looking outward contributes three. The temporal sectors have opposite signs, separated by beside sectors. At original corners there is one switch per cell, at the centre four in total. The time marks are combinatorial. They need not follow the drawn horizontal position of the smaller squares.

**Exact counts.** Use the unwrapped array or a sufficiently wide torus. Take $1\le n\le D$. An original corner can reach $1+2n(n+1)$ original corners. A detour into a cell cannot improve grid distance, because between distinct boundary vertices the original path uses at most two edges. There are $4(j+1)$ cells whose nearest corner is at grid distance $j$. From the original root the other corners of each such cell are at $j+1,j+1,j+2$. The distance to each is measured along grid edges.

With $h=n-j\ge1$ steps available from that nearest corner, one can reach two new vertices of the first layer in one step, three of the second in two, and all four at each depth $k\ge3$ in $k$ steps. At each descent the index can stay or decrease by one, so after $k$ descents exactly $\min(4,k+1)$ indices are available by shortest paths. One extra step fills the gaps in either early layer. Thus a cell contributes $2,7,4h$ interior vertices at $h=1,2,\ge3$ respectively. Summation yields

$$
V_{\rm grid}(n)=1+2n(n+1)+\frac{16n(n+1)(n+2)}6-12n+4 .
$$

From a vertex on an interior ring, without reaching either boundary, $V_{\rm ring}(n)=4(2n+1)$ for $n\ge3$. Moving either way along the layers reaches all four vertices after three levels. The nearby levels can also be filled within three steps. From the centre $V_{\rm centre}(n)=1+4n$. At $D=80$ the [breadth-first search](nested.py) checks every radius through 32 from the grid, layer 40 and centre. The local checks include signed links and degree exactly, angles numerically. The geometric proof above handles general depth.

| Allowed steps | Grid | Layer 40 | Centre |
|---:|---:|---:|---:|
| 4 | 317 | 36 | 17 |
| 10 | 3,625 | 84 | 41 |
| 20 | 25,245 | 164 | 81 |
| 30 | 80,865 | 244 | 121 |

These are cubic and linear regimes over arbitrarily long finite ranges as depth increases. At fixed depth and sufficiently long ranges on the cover, each repeating cell is finite and growth is again quadratic. No single fixed graph here has two different asymptotic growth exponents at fixed vertices. A uniformly sampled vertex is usually deep in a cell at large depth, so the grid-root count must not be advertised as typical.

The outside four-cycle encloses $8D+4$ triangles, violating any fixed bound of the form $F\le C h^2$ for sufficiently large $D$. The calibrated area enclosed is exactly four at every depth. This example tests what quantity an edge is being asked to hold. It is **not** a counterexample to sufficiency of a quadratic bound on the unweighted number of enclosed faces.

## 4. Recovering a common measurement from records

In the tangent model, read the three calibrated shares $p_i$ on each face. Use the positive number $b_i=\cot(\pi p_i/2)$. In a triangle the distance from a corner to either incircle contact point is the inradius times $b_i$, by the right triangle at the angle bisector. Thus adjacent corners have proposed radius ratio $b_i/b_j$. Check that the two incident faces give the same ratio on each edge and that products around closed paths are one. It suffices to check face boundaries and the two independent torus periods. Starting from any one reference value, propagate ratios along paths. The loop conditions give path independence and uniqueness up to that single unit. Sides of length $r_i+r_j$ now reproduce each face by similarity. Test the full turn at every vertex separately. These are observational demands conditional on the angle interpretation. The coefficient in R334 is not forced to be the tangent value by the three-report identity alone.

Can observers recover the growth law without a common lower radius? Let $L$ bound all side lengths and let $s>0$ bound the sine of **half** every face angle from below. Both hold uniformly in the nested example. Assign mass $m_v$ equal to one third of the sum of areas of the faces touching vertex $v$. Each area is counted exactly once in the total. Let $M_p(R)$ be the mass of vertices reached by paths of **total edge length** at most $R$.

On the universal cover, straight-line distance is at most the shortest edge-path length. Conversely replace each chord of a straight segment through a face by the two pieces of side going via their common corner. For lengths $a,b$ and corner angle $\theta$ the chord length $d$ satisfies

$$
d^2=(a-b)^2+4ab\sin^2(\theta/2)
\ \ge\ (a+b)^2\sin^2(\theta/2).
$$

The detour costs at most $d/s$. Segments along edges need no detour. At shared crossing points join consecutive pieces on that edge, cancelling any backtracking. This gives a walk on the edges between the original vertices of length at most the straight-line distance divided by $s$. The [two scalar Lean steps](Detour.lean) use the chord identity as a premise. [Log](Detour-log.txt).

Any face with a counted vertex lies in the disk of radius $R+L$. A point within distance $sR-L$ lies in a face **all** of whose vertices are within straight-line distance $sR$, hence all are counted. Therefore

$$
\pi\max(0,sR-L)^2\le M_p(R)\le\pi(R+L)^2 .
$$

The constants are independent of the smallest cell, depth and root. Using intrinsic straight distance instead of edge paths would give the same inequalities with $s=1$. These are growth bounds on area, not an assertion that fine-scale records or bits have no cost. A fine layer can hide many distinct local states while occupying little area.

**What to try on the other webs.** Keep the unweighted count. Alongside it, infer radius ratios from independent local readings where available. Check consistency before assuming it. Measure the span of accumulated log ratios, minimum angle and the area-weighted count against calibrated path lengths, stratifying roots by their resolution. If the angles were generated by first solving the flat packing equations, the calibrated result is a consistency control. It cannot establish independent physical calibration. Whether a dynamical law supplies such signals remains open.

[Local causality in triangulations](https://arxiv.org/abs/1507.04566) and [combinatorial Ricci flow](https://arxiv.org/abs/math/0211256) supply background. This note gives a sufficient geometric condition and an explicit failure of a weaker one. It makes no claim of novelty, of typicality for randomly drawn histories or of a derivation of a flat metric from causal order.

## 5. A numerical check using actual edge lengths

[Weights and shortest paths](weights.py) uses Dijkstra's algorithm on the unwrapped graph. The grid spacing is two. For each depth use a grid vertex, a vertex at half depth and a centre. The reported mass is one third of incident area as above. Every face is tangent and the smallest half-angle sine is $q/(1+q)$, attained at the large vertex of a face with radii proportional to $(1,q,q)$. Thus the area bounds apply with $L=2$ and $s=q/(1+q)$.

| Depth | Start | Sites at 24.5 length units | Mass at 6.125 | Mass at 12.25 | Mass at 24.5 |
|---:|---|---:|---:|---:|---:|
| 8 | Grid | 14,265 | 113.855601 | 418.195083 | 1669.893778 |
| 8 | Ring 4 | 13,801 | 97.804917 | 410.585250 | 1659.806434 |
| 8 | Centre | 13,801 | 97.804917 | 410.585250 | 1659.806434 |
| 80 | Grid | 135,225 | 113.855601 | 418.195083 | 1669.893778 |
| 80 | Ring 40 | 130,441 | 97.804917 | 410.585250 | 1659.806434 |
| 80 | Centre | 130,441 | 97.804917 | 410.585250 | 1659.806434 |

[Output](weights.txt). With the longest measured budget, replacing depth 8 by depth 80 multiplies the number of reachable grid-root sites by about 9.48. The six-decimal area estimate does not change. At depth 80 the largest reported mass at 24.5 is about 0.608% above the smallest. This is a **different measurement** from the 30-edge test, with different units. Agreement to six places here does not prove equality at other distances. The diagnostic uses floating-point arithmetic. Very small positive increments can round away in a long path. The inequalities above do not depend on that arithmetic.

## Replay

Run **python -B check_sheet.py** and **python -B nested.py**. Also run **python -B weights.py**. These three checks use the standard library. The interactive page uses the exact formulas above for depth 80. [Browser checks](check_view.py) use Playwright with BROWSER_PATH set to a Chromium or Edge executable. [Results](view.txt). In a Lake project with Lean 4.37.0-rc2 and Mathlib commit 6ab08a033f29692d52a38863426c26b85ddbd89e run **lake env lean -j3 -DwarningAsError=true** followed by either absolute Lean file path. The universal covering, geometry, counts and coverage arguments are on paper.
