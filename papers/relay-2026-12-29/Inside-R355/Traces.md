# Can one moving source leave two different distances behind?

**R355 · Identical angular histories, distinct intrinsic area profiles**

[Previous survey](../Inside-R354/Survey.md) · [Finite checks](traces.py) · [Output](traces.txt)

One unit of source moves through a chain of triangular cells. Two runs begin with the same triangulated sphere. The source visits the **same labelled vertices at every tick**. Every vertex has the **same angular deficit in both runs at every tick**. Yet at the halfway stop, a ball about the north pole with radius half the measured pole separation contains respectively **two thirds and one half** of the whole area in the large-chain limit.

The difference comes from one extra reversible operation. After a crossing, a bit on the source determines whether to exchange two nearby connections. This can shorten the route behind the source while preserving all vertex degrees. The angular law permits both histories. It does not choose between them.

The distance here allows paths anywhere on the faces. No external length calibration enters the area ratio. All triangles are stipulated to be equilateral with the same side, taken as one. There is no prescribed embedding. The chain has an interval as its rescaled limit. Section 6 attaches a region with macroscopic area and shows how the effect reaches it. Neither example establishes a two-dimensional cone law or gravitational dynamics.

## 1. A sphere with two exits per cell

Use cells $j=0,\ldots,m-1$ and an end tube $j=m$. Each tube has seven rings $R_{j,i}$ for $i=0,\ldots,6$, each with three vertices indexed cyclically by $k$. Suppress $j$ within a cell and write $r_{ik}$ for its vertices. A band joining ordered triangles $l,h$ has the six oriented faces

$$
(l_k,l_{k+1},h_{k+1}),\qquad (l_k,h_{k+1},h_k).
$$

Join successive rings by such bands. Cap ring 6 of each tube with three faces meeting at a private pole, called $S$ in the end tube. Cap the first inlet $R_{0,0}$ at $N$ with opposite orientation. In each ordinary cell remove two faces with these cyclic orders

$$
P=(r_{11},r_{21},r_{10}),\qquad Q=(r_{50},r_{51},r_{61}).
$$

The **long** setting joins $Q$ by a band to the inlet of the next tube. It joins $P$ by another band to a private three-vertex ring with its own cap, a pocket. The **short** setting exchanges the destinations. In either setting the pocket fills one hole with a disk, and the other hole leads to the next inlet. This leaves a cylinder between inlets. The two end caps close the chain into an oriented sphere. The ordered bands match opposite boundary orientations along their seams.

A marker subdivides a face into three triangles by joining one new vertex to its corners. Each new face has unit sides. This changes the intrinsic metric inside that face. In the graph metric every marker's neighbours are pairwise linked.

Define

$$
A_j=r_{11},\quad B_j=r_{32},\quad C_j=r_{50}.
$$

Initially every cell is long. Place four markers per cell as follows.

| Shared edge | Initial opposite corner | Opposite corner after crossing |
|---|---|---|
| $r_{21},r_{22}$ | $B_j$ | $A_j$ |
| $r_{42},r_{40}$ | $C_j$ | $B_j$ |
| Columns 0 and 1 of the next inlet | $A_{j+1}$ | $C_j$ |
| Columns 0 and 1 of the pocket | $A_j$ | $A_j$ |

The last row remains fixed during the crossing. The next section describes what happens afterwards. The marker faces are distinct. The construction has $30m+23$ vertices and $60m+42$ faces for either choice of every exit.

## 2. Three hops and a local exchange

In three ticks the source follows $A_j\to B_j\to C_j\to A_{j+1}$. Each hop $u\to v$ moves the corresponding marker from the triangle facing $v$ to the one facing $u$. The degree of $u$ rises by one and that of $v$ falls by one. At every labelled vertex $x$ this gives

```math
\Delta(6-\deg x)=\Delta\mathbf1\{\text{source at }x\}.
```

The left side is the change of angular deficit in units of $\pi/3$. The three replaced faces per hop lie within two graph steps of both endpoints, before and after. The source itself travels two links.

At the fourth tick the source stays at $A_{j+1}$. With bit 1 it leaves the long connection intact. With bit 0 it exchanges the two bands. Each destination retains its own marker on the face at columns 0 and 1. The two opposite corners of these marked faces therefore exchange roles. Each of $A_j,C_j$ retains one marker contact, each band still gives two cross-links to every corner, and **every degree is unchanged**. This is why the extra pocket marker matters.

The exchange replaces 14 faces. Each of the two bands has eight faces after subdivision and retains its triangle on the destination edge and marker. The whole operation lies within seven graph steps of the stationary source on both sides of the exchange. Indeed $A_{j+1}$ touches two inlet vertices, so every corner of the onward hole is at most two away. Each corner of the other hole can be reached from one of these in at most four vertical steps in its column. One more step reaches the pocket ring or its marker. There is no exchange between distant ends of the chain.

A finite controller suffices on the declared sector. Carry the bit, phase modulo four and heading with the source. Reverse the local moves when travelling backwards. Turn at either endpoint at phase zero, using local endpoint flags. The two choices give cycles of length $8m$ each. The phase distinguishes a newly reached inlet from one where the fourth tick is complete. The inverse exists even when the fourth tick leaves every face unchanged. This is a permutation on the two cycles, with a unitary extension by linearity on their basis states. The rule assumes distinguishable local roles and the stated initial sectors. It supplies no general update rule on arbitrary triangulations.

## 3. An exact graph distance and a sharp intrinsic limit

After $j$ completed cells, bit 0 leaves a short prefix of length $j$ followed by long cells. Bit 1 leaves the whole chain long. For the metric calculation allow any prefix length $a$ from 0 to $m$. Define

$$
H_p=1+6p-4\min(p,a).
$$

All three vertices of ring $i$ in tube $p$ have graph distance $H_p+i$ from $N$. To see this, assign these levels to the vertices. Each hole has two corners at its lower level $H_p+s$ and one at $H_p+s+1$, with $s=1$ for $P$ and $s=5$ for $Q$. Every vertex of the destination ring touches two corners, at least one of them lower. Thus the destination level is $H_p+s+1$. The pocket uses the same rule. A cap pole is one above its ring, and a marker one above the minimum of its three neighbours. Every edge changes level by at most one, and decreasing paths attain the assigned distances. In particular

$$
D_G=d_G(N,S)=8+6m-4a .
$$

Write $D$ for the pole separation through the triangular faces, and $c=\sqrt3/2$ for the altitude. Affinely interpolate the graph distance on each equilateral face. Its slope has norm at most $1/c$ because adjacent integer heights differ by at most one. This gives $D\ge cD_G$.

For a matching upper bound, write $[u,v]$ for an edge midpoint and $`r'_{0k}`$ for the next inlet. The following paths consist entirely of face altitudes.

| Setting | Successive points |
|---|---|
| Short | $`r_{00},[r_{10},r_{11}],r'_{00}`$ |
| Long | $`r_{01},[r_{11},r_{12}],r_{22},[r_{32},r_{30}],r_{40},[r_{50},r_{51}],r'_{01}`$ |

Each altitude lies on an intact face from the band list, including after the marker transfers. Equal settings concatenate directly. Changing settings costs at most one inlet edge. Enter from $N$ in one step and reach $S$ from the end inlet in seven. With at most one change,

$$
0\le D-cD_G\le 8(1-c)+1.
$$

If $a/m\to\tau$ the limiting separation per cell is therefore $\sqrt3(3-2\tau)$. At the end of the outward journey the two lengths are asymptotically in the ratio $1:3$. All vertex deficits and the two pole labels still agree between the two runs.

## 4. A test using only ratios on one surface

Let $F(z)$ be the fraction of total area inside the intrinsic ball of radius $zD$ about $N$, for $0\le z\le1$. Define $h_\tau(x)=3x-2\min(x,\tau)$ on $[0,1]$. Then

$$
\lim_{m\to\infty} F(z)
=h_\tau^{-1}\bigl(z(3-2\tau)\bigr).
$$

**Proof.** Assign each band to the cell where it begins and each subdivided face to its original cell. The first $p$ cells contain $60p+O(1)$ faces. Only the marker on the next inlet can transfer two extra faces across a cut. The end caps and end tube add bounded area. All faces have equal area.

Every point in cell $p$ is at distance between $cH_p$ and $cH_p+12$ from $N$. For the lower bound use the interpolated heights. For the upper bound the altitude paths reach a chosen inlet vertex at cost at most $1+c(H_p-1)+1$. From there one can reach every ring corner by one lateral and at most six vertical steps, then a cap, a band destination or a marker in at most two further steps. Another unit covers the face interior. The end tube has the same bound. The cap at $N$ contributes only three faces.

Thus at normalized cell position $x=p/m$ the distance divided by $\sqrt3 m$ converges uniformly to $h_\tau(x)$. This strictly increasing function has slopes one and three wherever its two pieces occur. The limiting area fraction follows by counting cells up to its inverse. The same altitude paths and the bounded distances to them squeeze pairwise distances to differences of these longitudinal coordinates after rescaling. The limiting metric is an interval, and the area measure retains the densities of the two types of cell.

At $4j$ ticks with $j/m\to1/2$, the radius $D/2$ gives $F(1/2)\to2/3$ for bit 0 and $F(1/2)\to1/2$ for bit 1. This comparison works even if each surveyor chooses their own unit of distance. At the final outward stop both profiles return to the same normalized linear form, so the timing of the test matters.

## 5. A finite certificate

For each face let $L$ be its minimum graph height. Every point on that face lies between $cL$ and $cL+12$ from $N$, by the same bounds. The inequalities on $D$ imply that $2L+28\le D_G$ certifies the whole face inside the half-distance ball, and $2L>D_G+3$ certifies it outside. The slack follows from $28c>24$ and $3c>8(1-c)+1$.

At $m=32$ with 16 cells traversed, the counts already separate.

| Run | Whole faces certainly inside | Faces possibly intersected | Total faces |
|---|---:|---:|---:|
| Exchange behind the source | 1,179 | 1,329 | 1,962 |
| Keep the initial bands | 861 | 1,007 | 1,962 |

These are bounds on the actual surface area expressed in units of one face. They require no numerical geodesic fitting. Run `python -B traces.py` with assertions enabled. The script checks oriented links, Euler characteristic, all ring heights and altitude paths in all 155 local configurations for one to three cells, checks 344 local moves, and compares entire controller cycles through six cells. It evaluates the face bounds up to 512 cells.

## 6. Can the effect reach a region with macroscopic area?

The chain by itself becomes thin under distance rescaling. Modify both runs in exactly the same way before starting. Let $m$ be even. On the private cap of cell $p=m/2$ remove the face on columns 0 and 1. Subdivide every face of a regular tetrahedron of side $m$ into $m^2$ equilateral unit faces. Remove a single unit face at one corner $O$ and glue the two boundary triangles with opposite orientations, identifying $O$ with the cap pole. The result is again a sphere. The added region is passive. All moves, their bounds and equality of the two degree histories survive.

The three seam vertices already form a clique, so graph distances between earlier vertices are unchanged. The intrinsic bounds on $D$ also survive. The height interpolation uses graph distances on the larger sphere, and the altitude paths avoid the private cap. All seam points have distance $cH_p+O(1)$ from $N$, by the same height and access bounds.

Write $d_T$ for distance on the intact tetrahedron. Every remaining point $y$ of the added region satisfies

$$
d(N,y)=cH_p+d_T(O,y)+O(1)
$$

uniformly in $y$. For the lower bound use the final contact of a path with the seam. Every seam point is within one unit of $O$ on the intact tetrahedron. For the upper bound take a shortest tetrahedral path from $O$ to $y$, reach its last seam point from $N$, and use the remaining path.

At the halfway stop choose radius $3D/8$ about $N$. In the run keeping every band, the radius divided by $m$ tends to $9\sqrt3/8$, while the seam distance divided by $m$ tends to $3\sqrt3/2$. The ball misses the added region. In the exchanging run those limits become $3\sqrt3/4$ and $\sqrt3/2$. This leaves radius $\sqrt3 m/4+O(1)$ inside the tetrahedron. Up to radius $\sqrt3 m/2$ the disk at $O$ consists of three sectors of angle $\pi/3$, since reaching any edge opposite $O$ first requires a full face altitude. Thus its area is $\pi r^2/2$ for such radii. Bounded errors in radius change the area by at most $O(m)$.

The whole area is $\sqrt3 m^2+O(m)$. The limiting fractions inside the survey ball are consequently **zero** for unchanged bands and **$\pi\sqrt3/32$** for exchanged bands. The script checks the glued surface, degrees and graph distances for $m=8,32,96$. The intrinsic limit follows from the path argument.

**What remains open.** Connectivity can carry an independent geometric memory invisible to the full record of labelled angular deficits. Here one freely specified bit controls the change. A derivation from angular transport alone would have to rule out the exchange or determine its occurrence by another principle. The second family couples a thin chain to a region that retains two-dimensional area. The varying part still collapses transversely. A response in a uniformly two-dimensional limit remains open.
