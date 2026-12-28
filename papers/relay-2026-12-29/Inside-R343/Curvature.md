# Can a ring limit force the sign of a curvature measurement?

**Bounded Observer · R343 · An exact finite counterexample**

A sphere with a fixed limit on how much each ring can enclose can give **more** missing edges near an occupied triangle than near an average triangle. At one small size the full ensemble has positive mean bias, with no individual picture giving a negative bias. It reverses the sign seen in a larger simulation. This is a result about sampling a finite triangulation. It does not demonstrate a gravitational attraction.

[Exact enumeration](curvature.py) · [Short replay](curvature.txt) · [Extended replay](curvature-extra.txt)

## Define the measurement

Take a simple triangulation of a sphere with $n$ vertices and $m=2n-4$ triangular faces. In the web terminology the vertices are blocks, edges are doors and faces are corners. Put $l=T-n$ indistinguishable loose blocks in the faces, allowing repetition. A face with $a$ loose blocks weighs $1+2a$. Thus the total weight is $2T-4$. A picture is legal if every simple cycle of length $j$ has at least one side of weight at most $kj^2$.

The local score at face $f$ is

```math
d_r(f)=\sum_{v:\,\mathrm{dist}(v,f)\le r}(6-\deg v).
```

Distance is the fewest edges to any of the three vertices of $f$. Each vertex counts once. A degree below six contributes positively. The score on the entire sphere is 12, by Euler's relation and double counting edge ends. For a picture with $l>0$ and occupancies $a_f$, compare

$$
B_r=\frac{1}{l}\sum_f a_f d_r(f)-\frac{1}{m}\sum_f d_r(f).
$$

Each comparison uses the same web on both sides. The reference includes all its faces, even those on which the rule prevents a loose block from sitting.

## The finite sign reversal

**At $T=12$ and $k=1/2$, every allowed occupied face has $d_2=12$ and no face has $d_2>12$.** The exhaustive calculation therefore gives $B_2\ge0$ picture by picture. Some pictures give $B_2>0$. Every probability measure that gives positive mass to at least one such picture has a strictly positive mean. No mixing assumption or claim about what an updating algorithm reaches is needed for this implication.

There are 203 underlying unlabelled triangulations allowing a placement with at least one loose block. Four give strictly positive radius-two bias. The remaining 199 give zero. The sign here is a finite coverage effect. Almost every ball of radius two already covers the whole sphere.

To give an exact numerical mean, take one representative per unlabelled sphere $G$ and give each legal occupancy vector on its distinct faces weight $1/|\mathrm{Aut}(G)|$, including reflections. This is equivalent to giving each decorated isomorphism class inverse stabilizer weight by orbit counting. Counting oriented maps with their orientation-preserving stabilizers would multiply both numerator and denominator by two. Condition on at least one loose block. Draw the picture by this measure, then tag a uniformly random loose block in it. This convention gives each sampled picture the same number of comparisons. It differs from treating every decorated isomorphism class as equally likely.

| Total $T$ | $k$ | Radius zero | Radius one | Radius two |
|---:|---:|---:|---:|---:|
| 7 | 1/2 | −1/6 | 0 | 0 |
| 8 | 1/2 | −51/365 | −18/365 | 0 |
| 10 | 1/2 | −3165/17759 | +690/17759 | 0 |
| 12 | 1/2 | −711925/3078432 | +1964255/12313728 | **+25/36648** |
| 13 | 1/2 | −56846/350511 | +2071381/28040880 | +185/66764 |
| 13 | 1 | −3740089/72802665 | +27120437/509618655 | +276662/72802665 |

At $T=12$ the total conditioned weight is $6108/5$ before normalization. The weighted radius-two bias sum is $5/6$. Pooling all loose blocks across pictures instead multiplies each picture's weight by $l$. With this change, using the same web for each reference, the radius-two mean is **+5/12512**. The two extended radius-two results also stay positive under this change.

## Two short witnesses

In [the script](curvature.py) the arrays A and B give the complete face lists. Face indices start at zero. Both examples use $k=1/2$ and one loose block. For both, cycles of length five or more are harmless by the total weight. The program checks every triangle and quadrilateral, including cycles with chords.

**A. The sign can even reverse at radius zero on a fixed web.** The ten-vertex sphere has sixteen faces. The only exclusions come from two separating triangles with vertex sets {1, 2, 5} and {2, 5, 6}. They each enclose three faces. A loose block on one of those faces makes the enclosed weight five, above the cap of 4.5. The six excluded faces have combined score 14. The full score sum is 40. The ten eligible faces therefore have mean 26/10 against 40/16. The difference is **+1/10**. The effect comes from the degrees of all three vertices of a face. Focusing on the lowest degree alone gives a misleading sign.

**B. The radius-two sign is visible by hand.** The eleven-vertex sphere has eighteen faces. The two four-cycles (1, 4, 10, 5) and (1, 4, 10, 8) each enclose eight faces on one side and ten on the other. Placing a block on the smaller side would give ten on both sides, above the cap of eight. Their two forbidden sides are disjoint. The only extra triangle exclusion is already contained in them. The legal faces are 11 and 16. Both see the whole sphere within two steps. All reference faces except face 3 also see it. Face 3 misses vertex 9, which contributes three. Hence the mean difference is $12-213/18=1/6$. Even here the radius-zero difference is negative, at $-23/18$.

## Why the enumeration covers the model

1. **Generate every sphere.** Begin with the tetrahedron and split vertices. A sphere with more than four vertices has a vertex of degree $d\le5$ since the average degree is below six. Its neighbours form a cyclic link. Extra edges between nonconsecutive neighbours are noncrossing chords in the complementary disk, at most $d-3$ of them. Since $`2(d-3)<d`$, one neighbour meets no such chord. Its edge to the chosen vertex has exactly the two incident third vertices as common neighbours. Contracting it merges only the two pairs of edges from the incident triangles and gives another simple triangulated sphere. The only possible double face from this local move would be the boundary of a tetrahedron already filling the sphere. Reversing the contraction partitions a cyclic link into two nonempty arcs between distinct endpoints. The script tries every such split at every vertex. No ring filter is applied during generation.
2. **Remove relabellings.** Choose an ordered triangle and discover the rest by traversing edges in queue order. Record the two opposite labels at each edge, assigning the next unused label to a new vertex. At least one opposite label is already known. The resulting record reconstructs the triangles because the queue order uses only these labels. Minimizing over roots with the least ordered degree triple gives an invariant code. An automorphism fixing an ordered triangle fixes every neighbour across every successive edge. Thus the multiplicity of the minimum code counts the full automorphism group.
3. **Apply every relevant ring.** The smaller side has weight at most $T-2$. Only lengths with $`kj^2<T-2`$ could violate the rule. Cutting each cycle's edges in the dual graph gives its two sides. For each admissible size, enumerate all occupancy multisets. When a single face with two loose blocks already violates its own triangular boundary, use distinct faces only. This shortcut requires the opposite side to exceed the cap too. In particular the tetrahedron can carry an arbitrarily large pile on one face under the half rule because its other three faces can remain empty.
4. **Compare exactly.** All weights, means and signs use integer or rational arithmetic. At $T=12$ the script separately asserts the pointwise score bound for every face and equality wherever any legal placement visits. This is a computational proof on finite sets, with an argument for coverage. It has not been formalized in Lean.

Run **python -B curvature.py** with assertions enabled for both fixed witnesses and totals through 12 in the table. Use **python -B curvature.py --extra** to add the two rows for 13. Only the Python standard library is needed.

## What remains open

The search was exploratory. The witnesses disprove a universal negative sign at all sizes under this ring rule. The exact small-size average does not determine its large-size limit. A simulation checking only short rings in large webs can admit configurations excluded by the full rule. A future large-size sign claim needs control of that cutoff, the actual sampling law and the probability of seeing almost the whole sphere. The specific geometric bias computed here can arise from allowed placements alone, without a force or a dynamical model of moving light.
