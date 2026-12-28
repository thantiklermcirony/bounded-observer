# How much of a reversible world remains connected?

**Daniel John Murray · Bounded Observer · R341 · A counting result for a specified ensemble**

[Guide](README.md) · [Arithmetic in Lean](Share.lean) · [Checks](webs.py) · [Results](webs.txt)

In a parallel investigation of this programme, a reversible model allows units to enter or leave a triangulated sphere. The question is whether large connected surfaces become extremely rare once **every** ring must have enough capacity for what it encloses. A single sparse family of allowed surfaces suffices for a lower bound. A second construction gives exponentially many surfaces at each sufficiently large size.

## 1. What is counted

There are $T$ units in total. A connected simple triangulation of the sphere uses $n$ vertices. Each remaining unit sits at one of those vertices with no limit on how many can sit together. A ring is a simple edge cycle of length $l$. Require that the **smaller** of the two numbers of triangular faces it bounds be at most $k l^2$. Loose units are excluded from that test. Let $Z_n$ count the allowed webs of size $n$ with one of the following conventions, fixed throughout.

* Weight each unlabelled web by one and count placements at its distinct sites before quotienting those placements.
* Weight each web by the reciprocal of its automorphism group size and count the same placements. Equivalently use reciprocal stabilizer sizes for the decorated objects.

Use zero weight below four vertices. The total weight at $n$ is $\binom{T-1}{n-1}Z_n$ by weak compositions. This measure is an input. It need not be the outcome of any particular growth dynamics. A reversible Markov chain can have several closed classes. Stationary counting alone implies no mixing theorem.

**Result.** At $k\ge3/8$, for every $T\ge4{,}320{,}004$ in this ensemble,

$$
\Pr(8n\le T)\le(199/200)^T .
$$

The constants are conservative. This rules out collapse to vanishing occupancy in the specified distribution. It does not identify a limiting fraction or prove that typical webs resemble smooth two-dimensional space.

## 2. A spherical example at the borderline

Use a triangular lattice on integer pairs with steps $\pm(1,0),\pm(0,1),\pm(1,-1)$. Measure path length in the norm $(|x|+|y|+|x+y|)/2$ on the covering plane. This auxiliary drawing is for proving a combinatorial inequality. No physical metric is inferred.

Take the torus with periods $(4s,-2s),(2s,2s)$ for integer $s\ge 4$. Its shortest nonzero period has length $4s$. Indeed after division by $2s$ the periods are the integer pairs whose two coordinates agree modulo three. None of the six unit steps belongs, and $(1,1)$ does. Now quotient by $v\mapsto-v$. The four half-periods are fixed vertices. The quotient is a sphere. Away from these points the covering has two sheets. A neighborhood of each fixed vertex becomes a disk with three incident triangles. Counting cells gives Euler characteristic two on this connected orientable closed surface.

For detail, the determinant is $12s^2$. The torus has that many vertices and twice as many faces. No edge is reversed or collapsed by the half-turn because each period is even in both coordinates and a single step is not. Two distinct neighbors of a vertex can be identified only if their unit steps have even sum in both coordinates. This requires opposite steps, in which case the vertex is fixed. Hence the quotient has no parallel edges or loops. Local links are cycles of length six or three, and the four degree-three vertices are the only defects. The result has $12s^2$ triangular faces and $6s^2+2$ vertices. Any automorphism has at most four choices of the image of one defect and six permutations of its neighbors, after which continuing across faces determines the map. Thus its order is at most 24.

A ring with $l\ge4s$ has at most $6s^2\le3l^2/8$ faces on its smaller side. For $l<4s$ the smaller side has at most **$l^2/3$**. Here is the argument.

Perturb a ring infinitesimally to avoid branch points, with length and areas converging to their original values. It cannot separate the branch points two against two. Otherwise each side would lift to an annulus, by cutting the disk along a slit joining its two branch points and gluing two copies crosswise. Each of the two common boundary curves is nonseparating on the torus since the other still joins the annuli. Such a curve lifts to a path with nonzero period, impossible below $4s$.

A side containing zero branch points lifts to two disks of identical area and perimeter. A side containing one lifts to one disk with twice the area and perimeter. In either case a lifted disk lifts again into the plane. There, a disk of perimeter $L$ has area at most $L^2/6$ measured in triangular faces. To see this, let $a,b,c$ be the widths in $x,y,x+y$. Total variation gives $a+b+c\le L$, and they satisfy the triangle inequalities. Intersect an $a$ by $b$ rectangle with a strip of width $c$ in the third coordinate. The largest intersection centers the strip because diagonal section lengths rise to a plateau and then decrease symmetrically. Removing two corner triangles leaves coordinate area $ab-(a+b-c)^2/4\le(a+b+c)^2/12$, and each lattice face has coordinate area $1/2$. This proves the planar bound. Substituting $L=l$ or $2l$ and halving the latter area proves the short-ring claim. The argument survives the perturbation limit. The bounded side is strictly the smaller one since $l^2/3<6s^2$.

## 3. Why one size is enough

A standard rooted type III triangulation count gives an upper bound on the number of simple unlabelled spheres by choosing an outer face and orienting a root edge. With $j=n-3$, the count is $2(4j+1)!/((j+1)!(3j+2)!)$ by [Angel and Schramm, Theorem 2.1, triangular boundary](https://arxiv.org/pdf/math/0207153#page=12). The factor multiplying $\binom{4j}{j}$ is at most one. Evaluating $(1+1/3)^{4j}$ bounds that binomial by $(256/27)^j$. Thus $Z_n\le10^n$. The construction gives $Z_{6s^2+2}\ge1/24$.

Select $s$ so that $6s^2+2$ lies just below or at $T/2$. This one size contributes at least a central binomial coefficient on $T-O(\sqrt T)$ positions divided by 24. Its exponential rate per total unit approaches two. Conversely weighting the binomial expansion by $10^{-j}$ for $j=n-1$ bounds the total contribution of $8n\le T$ by $(1.9569)^T$. The [formal arithmetic](Share.lean) chooses $s=\lfloor\sqrt{(T-4)/12}\rfloor$, includes the loss from rounding, and proves the displayed probability bound under the two count bounds and nonnegativity. The geometric construction and the identification of the counting measure are on paper.

## 4. Exponentially many allowed webs at every large size

For any fixed $k>3/8$ we can also fill the gaps between the sparse sizes. Mark faces far apart and replace each selected face by three triangles meeting at a new interior vertex. Each choice costs one vertex and two extra faces.

On a base sphere choose vertices at least 300 steps apart and at least 300 steps from any defect, greedily until maximal. Since degrees are at most six, the number in a fixed-radius ball has a uniform finite bound. Thus at least $c s^2$ choices remain for some absolute $c>0$ at all sufficiently large $s$. Mark one incident face at each chosen vertex. Assign it a connected patch of 128 faces containing that face, grown across edges. Every vertex of the patch is at most 128 steps from the chosen vertex, so these patches are disjoint. Subdivide any $r$ marked faces subject to $r\le(16k-6)s^2$.

First check rings using only original edges.

* If $l\ge4s$ then half the total area is $6s^2+r\le kl^2$.
* If $64\le l<4s$, the original small disk of area $A$ contains at most $A/128+l$ marks. Every partially included patch must cross a boundary edge, and the patches are disjoint. The new area on that side is at most $(65/64)l^2/3+2l\le(71/192)l^2<3l^2/8$.
* If $l<64$, the lifted disk has diameter at most half its perimeter in the ambient lattice norm. The diameter is attained on the boundary, where the shorter arc gives the bound. Thus the projected vertices are within $l$ steps of one another, since lattice distances of integer pairs equal this norm and shortest paths project. This remains true by taking limits for vertices on the boundary. There is at most one mark. If it is present, the disk is far from any defect so the stronger planar estimate $A\le l^2/6$ applies. Adding two faces is safe for $l\ge4$. At $l=3$ integrality gives $A\le1$ and the new count is three.

Any simple ring through a new center uses two sides of a small triangle there. Shortcut them by the original edge. A three-cycle through a center bounds one face. Otherwise the shortcuts leave a simple old ring of length $a\ge3$, since a reduction to two vertices would require adjacent selected faces. Each shortcut changes a filling by at most one new triangle. Equivalently, add those triangles modulo two to a smaller filling of the old ring. Thus the new smaller area is at most $ka^2+(l-a)\le kl^2$.

The four original defects have only degree-six neighbors. The new degree-three vertices have only degree-seven neighbors. They can be recognized and removed. At most 24 marked subsets give any one unlabelled result. Fix $0<\alpha<\min(c/2,16k-6)$ and for target size $N$ choose

$$
s=\left\lfloor\sqrt{(N-2)/(6+\alpha)}\right\rfloor,\qquad
r=N-2-6s^2=\alpha s^2+O(s).
$$

Eventually $r$ is below half the number of marks and obeys the long-ring constraint. Choosing $r$ marks in at least $2r$ positions gives at least $2^r/24$ different webs. Consequently there exists $B>1$ such that at least $B^N$ unlabelled webs qualify for every sufficiently large $N$. All intermediate subsets also qualify. This connects that family through its own base when insertion and removal are available. It does not connect all admissible spheres.

## Why this belongs with the reader problem

Probability and reachability are different questions. A size missing between allowed sizes disconnects any dynamics limited to single-vertex changes. Likewise a missing link in the [record graph](Reach.md) can rule out transitions, even if both alternatives carry large statistical weight. Here the lattice and a two-dimensional topology are construction choices. Nothing in this example forces a sphere, an area rule, a stationary law or a spacetime dimension from observer boundedness.
