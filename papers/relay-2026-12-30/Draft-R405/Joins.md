# A global average hides a local obstruction

**Daniel John Murray · Bounded Observer R405 · 30 December 2026 · Working comparison**

[Why this signal](Root.md) · [Wave experiment](../Draft-R404/Site.md) · [Checks](joins.py) · [Output](joins.txt)

In the R404 site model, short-time agreement supplies a number at each root. The loss from the optimal fourth-order coefficient is

```math
 \Delta_v=2/3-\gamma_v=\tfrac12(P^2)_{vv}
```

for a normalized scalar wave with $C^\dagger C=I-P$. This relates a correlation in a quantum experiment to the two-step return of a classical walk. What happens if the geometry is chosen to make this loss small? The following results test a possible selection rule. They do not supply a physical reason to extremize the signal.

## 1. A family with identical means

Take disjoint cycles of lengths $p,q\ge4$. Keep their edges and join every vertex of one to every vertex of the other. For each pair consisting of one edge from each cycle, add the tetrahedron spanned by their endpoints. This is the simplicial join of two circles. A point of the topological join at parameter $0\le t\le\pi/2$ maps to $`(\cos t\,x,\sin t\,y)`$ on the unit sphere in $\mathbb R^4$ for $x,y$ on the two circles. Exactly the collapsed endpoints lose a circle coordinate, giving the three-sphere. Equivalently a vertex link is the suspension of the opposite cycle. The topology stays fixed throughout this family.

Give an edge weight $n_{uv}$ equal to the number of incident tetrahedra, $s_u=\sum_v n_{uv}$ and $P_{uv}=n_{uv}/\sqrt{s_us_v}$. This is the symmetric normalization of the walk that chooses an edge proportionally to its weight. $I-P$ is the squared incidence with amplitudes $\sqrt{n_{uv}/s_u}$ and $-\sqrt{n_{uv}/s_v}$ at the two ends. Its spectrum is in $[0,2]$ by summing the squared differences. All roots satisfy the normalization used in Site.

Each internal edge on the $p$-cycle belongs to $q$ tetrahedra. On the $q$-cycle it belongs to $p$. A cross edge belongs to four. Thus $s=6q,6p$ on the two sides. Put $B=p+q$ and $R_v=2\Delta_v$. Directly
$$
 R_p=\frac1{18}+\frac4{9p},\qquad R_q=\frac1{18}+\frac4{9q},\qquad
 \frac1B\sum_v R_v=\frac1{18}+\frac8{9B}.
$$
At fixed $B$ the mean is exactly independent of the split. The maximum, at the smaller side, is minimized by the most even split. The variance under uniform sampling of vertices is
$$
 \mathrm{Var}(R)=\frac{16(p-q)^2}{81 B^2pq}.
$$
For fixed $p$ and increasing $q$ this variance goes to zero. The worst excess above the mean tends to $4/(9p)$. Thus even controlling the variance in a limit need not control every site.

The full signal is not identical. For example the two-dimensional space of vectors constant on each cycle gives eigenvalues $1,-1/3$ of $P$. Mean-zero Fourier vectors on a cycle of size $l$ give $\cos(2\pi j/l)/3$, $`1\le j<l`$. The third and some higher trace moments also have degeneracies for long cycles, but the individual root moments need not agree. The gap of $I-P$ is at least $2/3$ regardless of $B$. Locally normalized weights and a large count of vertices do not force slow long-distance propagation.

## 2. A comparison at almost the same mean degree

Set $p=6$ and let $q$ grow. The mean degree is $2+2pq/B=14-72/B$. Compare at $B=L^3$ with the degree-14 periodic sheet of [Transport](../Draft-R404/Transport.md). Its return is $2/27$ at every site. For $B>48$ the join's mean return is strictly smaller. Its worst return is $7/54$, strictly larger. Thus optimizing the mean and optimizing the least favourable site rank the two examples oppositely. The join has 36 fewer edges and a different topology. This comparison is not an equal-edge move or an equilibrium calculation. The same-mean example in section 1 keeps topology and vertex count fixed but allows edge count to vary.

## 3. What optimizing every site would require

For any connected loopless graph with positive symmetric weights and degree cap $D$, take a vertex with maximum $s_v$. Then
$$
 \max_u R_u\ \ge R_v=\sum_{w\sim v}\frac{n_{vw}^2}{s_vs_w}
 \ge\sum_{w\sim v}\frac{n_{vw}^2}{s_v^2}
 \ge\frac1{\deg v}\ge\frac1D .
$$
Equality of the maximum with $1/D$ forces every neighbour of $v$ to have the same strength, all incident weights to be equal and degree $D$. Connectedness propagates equality. Conversely all constant-weight $D$-regular graphs attain the bound. Even this much stronger principle leaves their topology open. With no degree cap except $B-1$, the unconstrained graph extremizer is the uniformly weighted complete graph.

A triangulated closed three-manifold with spherical vertex links has $s_v=6d_v-12$ for $d_v=\deg v$. The vertex link is a triangulated two-sphere with $d_v$ vertices and $2d_v-4$ faces. Each face counts three incident edges. At complete equality the tetrahedron count per edge must be $6-12/D$, an integer. For $D\ge4$ this leaves only $4,6,12$. In particular an exact value $1/14$ is impossible under this incidence rule.

For degree cap 14 a stronger lower bound follows. If the largest degree is at most 13 the previous inequality suffices. Otherwise at any degree-14 vertex the 14 positive integer weights sum to 72. Their smallest sum of squares is $12\cdot5^2+2\cdot6^2=372$, by equalizing entries differing by two or more. Thus $\max R_v\ge372/72^2=31/432$. Equality requires degree 14 everywhere and precisely two sixfold edges at every vertex, all remaining edges fivefold. The sixfold edges would form disjoint cycles. This is a necessary condition. Existence of such a triangulation has not been assumed or proved. The periodic example has sum of squares 384.

**Consequence.** Neither averaging the observable over sites nor demanding a maximum at every site identifies a three-dimensional physical world. A physical law would have to explain the available connections, their costs and the persistence of the resulting geometry. Treating observational equivalence classes as equally probable would add another assumption.
