[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R124/Shape/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# When do observations justify Euclidean coordinates?

[Why squared distance emerges](Merge.md) · [Finite summaries](Capacity.md) · [When entropy replaces it](Split.md) · [Sharp cost limit](Cap.md)

**Daniel John Murray · Bounded Observer R124 · Research draft · 25 December 2026**

[Overview](../README.md) · [How the quantum test works](../Move/README.md) · [Finite error theorem](Error.md) · [Concrete examples](Examples.md) · [Formal steps](../../../../papers/records-2026-12-25/Inside-R124/Shape/Shape.lean)

Start with labels and a table of calibrated costs. No positions, coordinates, dimension, symmetry of the table or triangle inequality are required. The question is whether comparison of small groups of observations justifies putting **all** those labels into one space with ordinary squared distances.

The answer below is conditional and testable in its own operational setting. If a quadratic rule holds for every weighting of at most four distinct labels, pair measurements throughout the system *must* have a common real Hilbert representation. Moreover the represented labels are dense in a convex set. A finite list of isolated points cannot satisfy the exact condition unless all represent the same point. There is a quantitative version for imperfect measurements.

This does not show that actual spacetime obeys that rule. The same setup gives explicit, distinguishable failures. We are identifying the condition under which a Euclidean calculation makes sense.

## 1. What is being observed?

Let $X$ be the possible record labels. Write $c(x,z)\ge0$ for the finite cost of finding output $z$ when the record began at $x$, with $c(x,x)=0$. A cost is an agreed scalar in common units. The linear aggregation of expected costs is an assumption. There is no presumption that $c(x,z)=c(z,x)$ or that it is the square of anything geometric.

For any finitely supported probability distribution $\mu$ define
$$
 V(\mu)=\inf_{z\in X}\sum_x\mu(x)c(x,z).
$$
This is the least cost of a common output. It can be measured by optimizing an apparatus, subject to the assumptions of [the recovery theorem](../Move/README.md). In that experiment a coherent signal has several paths with record labels. Perfect recovery of every Fourier phase symbol forces the **same final record distribution** on every calibration path. A controlled move to one common label and a Fourier reading attain the optimization whenever its minimum exists. Additional hardware restrictions can raise the cost. We first take the ideal-control infimum. One can also study $V$ directly as a classical decision cost.

Build a symmetric pair table and a proposed prediction for larger groups,
$$
 D(x,y)=4V((\delta_x+\delta_y)/2),\qquad
 F(\mu)=\tfrac12\sum_{x,y}\mu(x)\mu(y)D(x,y).
$$
The factor four is the unique normalization making the proposed rule agree for equal pairs. At this stage $D$ is a number assigned to a pair. It is not assumed to be a distance. Pair experiments with equal weights alone can never test this rule.

**Four-label condition.** $V(\mu)=F(\mu)$ for every rational distribution supported on at most four labels. Multiplicities of paths implement rational calibration weights. Four labels can require many paths. This is a family of tests, not four measurements. The statement extends to all real weights on those supports. Indeed $V$ is finite, concave and upper semicontinuous as the infimum of linear functions. On the relative interior of each face it is continuous, and every boundary point lies in the relative interior of a smaller face.

## 2. The theorem

Under the four-label condition there are a real Hilbert space $H$ and a map $f:X\to H$ such that

```math
 D(x,y)=\|f(x)-f(y)\|^2,\qquad c(x,z)\ge D(x,z).
```

Identifying points of zero pair separation gives a metric space whose completion is a convex subset of $H$. In particular **every finite configuration**, with no restriction on size, admits a common finite-dimensional Euclidean representation. Its minimum affine dimension is the rank of the centered Gram matrix. The theorem imposes no universal dimension and does not assert that a time direction has positive signature.

If in addition $c=D$, then the four-label condition forces $V=F$ for every finite group. For general calibrated costs the pair geometry is still forced, but the last implication fails. The [five-label example](Examples.md) makes this failure exact.

### Step A. Small groups have Hilbert geometry

For any signed finitely supported row $u$ of sum zero put $Q(u)=-\tfrac12\sum_{x,y}u(x)u(y)D(x,y)$. For probabilities $\mu,\nu$,
$$
 \tfrac14Q(\mu-\nu)=F((\mu+\nu)/2)-\tfrac12(F(\mu)+F(\nu)).
$$
Since $V$ is concave this quantity is nonnegative if the combined support has at most four labels. Every zero-sum row is a multiple of such a difference on its support, by normalizing its positive and negative parts. Therefore $Q$ is positive semidefinite on each such small set.

For clarity, the standard negative-type construction here is elementary. Use the symmetric bilinear form obtained by polarization of $Q$ on the zero-sum rows. Its null vectors pair to zero with everything by the quadratic inequality in one real variable. Quotient by them. For any base label $o$ in the set take $f(x)=[\delta_x-\delta_o]$. The squared norm of $f(x)-f(y)$ is exactly $D(x,y)$. In particular $\sqrt D$ obeys the triangle inequality on all triples. This is the familiar Hilbert embedding criterion associated with [Schoenberg](https://pages.stat.wisc.edu/~wahba/stat860public/pdf1/schoenberg.1938.pdf). The next step explains why small-set positivity suffices in this problem.

### Step B. The costs supply nearly exact midpoints

Use weights $t,1-t$ at $x,z$, with $`0<t<1`$. Choosing output $z$ and the two-label identity gives
$$
 t c(x,z)\ge V(t\delta_x+(1-t)\delta_z)=t(1-t)D(x,z).
$$
Let $t$ decrease to zero. Thus each directional cost dominates $D$.

Fix $x,y$. For any $\eta>0$ choose a single label $m$ satisfying
$$
 \tfrac12[c(x,m)+c(y,m)]\le D(x,y)/4+\eta .
$$
For **each** test point $z$ embed $x,y,m,z$ by Step A. Write the images by their labels just within this calculation. The parallelogram identity gives

```math
 \left\|m-\tfrac{x+y}2\right\|^2
 =\tfrac12[D(x,m)+D(y,m)]-D(x,y)/4\le\eta.
```

The same choice of label $m$ works against every $z$ even when the separate four-point embeddings use unrelated coordinates. In particular
$$
 \left|\sqrt{D(m,z)}-
 \sqrt{[D(x,z)+D(y,z)]/2-D(x,y)/4}\right|\le\sqrt\eta . \tag{1}
$$

### Step C. Pass to a common space

Work in the metric quotient of $\sqrt D$. Choices with errors $\eta,\eta'$ are at distance at most $\sqrt\eta+\sqrt{\eta'}$ by embedding $x,y,m,m'$ together. Thus they converge in the completion to a point $b$ satisfying
$$
 d(b,z)^2=\tfrac12[d(x,z)^2+d(y,z)^2]-d(x,y)^2/4. \tag{2}
$$
By continuity this holds for every $z$ in the completion. It also holds for pairs of completed points. To see this, approximate them by $x_n,y_n$ and let $b_n$ be their exact midpoint limits. Apply (2) first to $d(b_n,b_m)^2$, then to each $d(b_m,x_n)^2,d(b_m,y_n)^2$. Continuity of the original endpoint distances makes the double limit zero. The resulting midpoint is unique by evaluating (2) at any other midpoint.

For a uniform list of $2^k$ labels, repetitions allowed, the mean of $d(x,z)^2$ over the list equals $d(b_\mu,z)^2+L_\mu$ for some point and constant independent of $z$. Induct by bisecting the list and using (2) on the two previous means. Averaging once more over the same list shows $L_\mu=F(\mu)$. Averaging instead over another dyadic list $\nu$ gives
$$
 \sum_{x,y}\mu(x)\nu(y)D(x,y)=F(\mu)+F(\nu)+d(b_\mu,b_\nu)^2 .
$$
This proves $Q(\mu-\nu)\ge0$ on **arbitrarily large** finite supports by approximation of their weights. The construction of Step A can now be made once over all finite rows and completed. The image closure contains the midpoint of each pair by Step B, hence every segment by dyadic subdivision. This proves the theorem. The argument is related to midpoint characterizations of Hilbert geometry. We do not claim priority for a general embedding criterion.

## 3. Exactly what is missing if the costs are directional?

In the common embedding put $\bar f=\sum_x\mu(x)f(x)$. Direct expansion gives

```math
 V(\mu)-F(\mu)=
 \inf_{z\in X}\left[\|f(z)-\bar f\|^2+
 \sum_x\mu(x)(c(x,z)-D(x,z))\right]. \tag{3}
```

Both terms are nonnegative. Identity for a new group requires outputs approaching its centroid while every positive-weight cost overhead tends to zero. If $c=D$ this holds by convexity of the closure. For general costs the sign of the excess is fixed, not its magnitude. In particular, after the four-label condition passes globally, a **negative** discrepancy at any larger group would contradict the assumptions or the earlier tests.

## 4. The physical interpretation

A squared Hilbert description is a consequence here of a particular compatibility among measurements. It is also what makes averaging many records obey a rule computed solely from pairs. This property can be investigated without assuming a view of the whole space at the outset.

Boundedness did not supply that compatibility. The apparatus, the scalar cost, the choice of accessible output labels and the permitted controls matter. A failed rule can result from missing outputs, a cost overhead, non-Hilbert geometry or incomplete optimization. A successful rule for a task says nothing by itself about gravity, the number of spatial directions, the sign of spacetime intervals, or the existence of a unique physical law.

[Finite experimental tolerances](Error.md) · [Examples and countermodels](Examples.md) · [Lean dependencies](../../../../papers/records-2026-12-25/Inside-R124/Shape/Shape-log.txt)
