# Which part of the rest energy counts the links?

**R354 · A local sign, a long-wave estimate and two spheres that break the stronger claim**

[Clock comparison](../Inside-R353/Clocks.md) · [Response by mode](../Inside-R353/Modes.md) · [Certificate](energy.py) · [Output](energy.txt)

A place with more neighbours always carries more of the kinetic part of the energy in this wave model. Include the share of the energy on its links and the ordering can reverse. **On a closed triangulated sphere, a vertex with ten neighbours can hold more energy than one with eleven.** The example below survives deletion of any four vertices without disconnecting the graph.

Doubling the kinetic share gives the correct total energy. The difference between that estimate and the full local reading is a graph Laplacian applied to a single field. Its long-wave projection admits a uniform bound independent of the detailed shape of the web.

## 1. Define the reading

Use a finite connected simple graph with $n\ge2$ vertices, $m$ edges, unit weights, degree $d_i$ and Laplacian $L$. Put $P=\sqrt L$, $Q=P^+$ with the constant mode set to zero, $p_i=P_{ii}$ and $q_i=Q_{ii}$. The plus denotes the Moore–Penrose inverse. The total energy for one field in the chosen units is $\mathrm{tr}(P)/2$.

For a specific local measurement, let each positive clock rate $s_i$ multiply the kinetic term there. Assign each edge the mean rate of its endpoints. With $N=\mathrm{diag}(s)$ and $b_{ij}=e_i-e_j$ the squared frequencies are the eigenvalues of

$$
M(s)=N^{1/2}\left(\sum_{ij\in E}\frac{s_i+s_j}{2} b_{ij} b_{ij}^{\mathsf T}\right)N^{1/2}.
$$

Count each undirected edge once. Differentiate $`\mathrm{tr}\,\sqrt{M(s)}/2`$ in $s_i$ at all rates one. The null mode persists for positive rates. On each positive eigenspace the trace derivative weights the compressed perturbation by $1/(4\sqrt\lambda)$, giving $`\mathrm{tr}(Q\,\partial_i M)/4`$. Differentiating the two outside factors gives $p_i/4$. The other terms give

```math
h_i=\frac{p_i}{4}+\frac18\sum_{j\sim i}(q_i+q_j-2Q_{ij})
=\frac{p_i}{2}-\frac{(Lq)_i}{8}.
```

The last identity uses $LQ=P$. Thus $p/2$ and $h$ have the same sum. The first is twice the kinetic contribution. The second includes the actual equal split of the links under this clock convention. A different coupling can change the local reading.

## 2. What degree forces

**Theorem.** At degree $d>0$,

$$
\frac{d}{\sqrt{d+1}}\le p_i<\sqrt d .
$$

Under the spectral distribution of $L$ at site $i$, put $Y=\sqrt\lambda$. Then $\mathbb EY=p_i$, $\mathbb EY^2=d$, and $`\mathbb EY^4=(L^2)_{ii}=d^2+d`$. Cauchy–Schwarz gives the upper bound, strict because zero and positive frequencies both occur. Hölder gives $\mathbb EY^2\le(\mathbb EY)^{2/3}(\mathbb EY^4)^{1/3}$, yielding the lower bound. This uses the same moment method as [Arizmendi, Fernández Hidalgo and Juárez-Romero on vertex energy](https://arxiv.org/pdf/1805.05483#page=8). Here the frequencies come from the graph Laplacian.

Lower equality means a single positive spectral value $d+1$ seen at the site. The zero weight is $1/n$, forcing $n=d+1$. Conversely, at such a universal vertex $L e_i=n e_i-\mathbf1$, giving equality. Finally $(d+1)^2>d(d+2)$, so the intervals for successive degrees are disjoint. An isolated vertex, if allowed, contributes zero. Thus $p_i$ determines the degree exactly without knowing the embedding or the rest of the graph.

## 3. A bound on the correction without a spectral gap assumption

**Theorem.** Define the unit-network effective resistance $r_{ij}=b_{ij}^{\mathsf T}L^+b_{ij}$. Then for any two distinct vertices

$$
|q_i-q_j|\le\sqrt{r_{ij}},\qquad q^{\mathsf T}Lq\le n-1.
$$

**Proof.** For $t>0$ put $G=(L+tI)^{-1}$ and $x=G e_i$. At a negative minimum the equation would have a negative right side. At a positive maximum outside $i$ it would have a positive right side. Thus $0\le x_j\le x_i$. Write $\delta=x_i-x_j$ and $y_v=\max(x_v-x_j,0)$. On each edge, differences of $y$ have the same sign and no larger magnitude than differences of $x$. Also $0\le y\le x$. Consequently

$$
(r_{ij}^{-1}+t)\delta^2
\le y^{\mathsf T}(L+tI)y
\le y^{\mathsf T}(L+tI)x=\delta .
$$

The first step follows by applying Cauchy–Schwarz to $b_{ij}^{\mathsf T}y$ on the nonconstant subspace and using $y_i=\delta$, $y_j=0$. Interchange the two vertices. By symmetry of $G$, $G_{ii}-G_{jj}$ is the difference of two nonnegative numbers each bounded by $(r_{ij}^{-1}+t)^{-1}$.

The null-mode terms of the two diagonals cancel. Integrate the bound against $dt/(\pi\sqrt t)$ from zero to infinity, using the scalar integral for $1/\sqrt\lambda$. This proves the first claim. Sum over edges and use $\sum_{ij\in E}r_{ij}=\mathrm{tr}(L^+ L)=n-1$ for the second. On an edge $r_{ij}\le1$ by the direct bond alone.

A sharper edge bound is available with $c$ common neighbours. In the quadratic form for $y$, keep the direct bond, the on-site term at $i$, and both legs and the on-site term of each of those $c$ neighbours. Each intermediate value $z$ contributes at least

$$
(\delta-z)^2+z^2+tz^2\ \ge\ \delta^2(t+1)/(t+2).
$$

Thus the resolvent difference is bounded by $(t+2)/((t+1)(t+c+2))$. The same integral gives $|q_i-q_j|\le (1+c/\sqrt{c+2})/(c+1)$. Keeping just two common neighbours gives $2/3$ on a triangulated sphere.


## 4. What survives at long wavelengths

For a band of positive eigenvalues $B\subseteq(0,\eta]$, write $\Pi_B$ for its orthogonal projector. The spectral expansion gives

```math
64\|\Pi_B(h-p/2)\|_2^2
=\sum_{\lambda_j\in B}\lambda_j^2|\widehat q_j|^2
\le \eta q^{\mathsf T}Lq\le\eta(n-1).
```

Thus the root mean square correction over vertices is at most $\sqrt{\eta(n-1)/n}/8$ on **every** such graph. This improves the bound $\sqrt{2m\eta/n}/8$ obtained from an edge estimate of $\sqrt2$. For example, with $z=\Pi_B d$, the signs of $\langle z,h\rangle$ and $\langle z,p\rangle$ must agree if

```math
|\langle z,p\rangle|/2 > \|z\|_2\sqrt{\eta(n-1)}/8 .
```

This controls absolute error. The projected signal could shrink even faster. In particular, for a centered deficit $u$ and the [inverse-Laplacian clock comparison](../Inside-R353/Modes.md) one gets exactly

$$
\langle u,\Pi_B L^+(h-p/2)\rangle
=-\langle u,\Pi_B q\rangle/8.
$$

Its magnitude is at most $\sqrt{(n-1)\langle u,\Pi_B L^+u\rangle}/8$ by Cauchy–Schwarz with opposite square-root weights in the two factors. The inverse has cancelled the small factor of $\lambda$ in this correction. The estimate compares two readings on each fixed graph. Changing the energy inside a selection weight can also change the distribution over graphs.

## 5. Two explicit reversals on closed spheres

Build a row of rings. Join the first ring to a north pole and the last to a south pole by fans of triangles. Between consecutive rings of lengths $a,b$, start with the pair of vertices at indices $i=j=0$. Advance $i$ when $b(i+1)\le a(j+1)$ and $j$ otherwise. Add the triangle consisting of the old pair and the newly reached vertex. Use indices modulo the ring lengths for the vertices and unwrapped counters for the comparison. After $a+b$ advances the strip closes.

| Ring lengths from north to south | Vertices | Vertex connectivity | North pole | South pole |
|---|---:|---:|---|---|
| 9, 4, 12, 60, 10 | 97 | 4 | degree 9, $`1.6090<h<1.6092`$ | degree 10, $`1.5981<h<1.5983`$ |
| 10, 10, 11, 66, 66, 11 | 176 | 5 | degree 10, $`1.7145<h<1.7147`$ | degree 11, $`1.6979<h<1.6981`$ |

Both graphs have strictly larger $p$ at the south pole and strictly larger $h$ at the north pole. The equal split of link energy makes the neighbourhood matter enough to reverse the sign. These examples were sought for that property. They establish possibility and say nothing about prevalence in a physical ensemble.

The [certificate](energy.py) checks that the complex is connected, every edge belongs to two triangles, every vertex link is a cycle and the Euler characteristic is two, as required for the sphere formed by the strips and caps. To check connectivity after deletions, take an inclusion-minimal disconnecting set. Every removed vertex must touch every surviving component, since restoring just that vertex reconnects the graph. Its cyclic link must therefore contain at least two other removed vertices to break into separate arcs. The removed set induces minimum degree at least two. Three such vertices form a triangle. Four contain a four-cycle since their graph is a complete graph missing at most a matching. The script checks that all triangles are faces, tries their deletions, and on the second sphere also tries every four-cycle by enumerating opposite pairs. Deleting the neighbours of a minimum-degree vertex attains the stated bound in each case.

## 6. Why the decimal intervals are rigorous

Run `python energy.py` with NumPy. Floating-point eigenvectors supply candidate matrices only. Round the off-diagonals of the symmetric guesses to multiples of $10^{-14}$, reflecting one triangle, then set each diagonal to make the row sum exactly zero. For these rational matrices $\widetilde P,\widetilde Q$ the script checks that $\widetilde P$ has nonpositive off-diagonals, hence is positive semidefinite, and $`\|\widetilde Q\|_F\le8`$. It verifies by integer arithmetic, with $\Pi=I-\mathbf1\mathbf1^{\mathsf T}/n$,

```math
\|\widetilde P^2-L\|_F\le10^{-10},\qquad
\|\widetilde P\widetilde Q-\Pi\|_F\le10^{-10}.
```

Here $F$ denotes Frobenius norm. Both graphs have diameter $D$ with $nD\le1600$. A vector's squared range is at most $D$ times its Laplacian quadratic form by taking a shortest path between extremes. Its variance is at most one quarter the squared range by comparison with the midpoint. Thus on the centered subspace $L\ge 4I/(nD)$ and $P\ge I/20$.

Put $X=\widetilde P-P$. Take the Frobenius inner product of $\widetilde P^2-L=\widetilde P X+XP$ with $X$. The first term contributes a nonnegative quantity and the second at least $`\|X\|_F^2/20`$, since $X$ kills the constants. Hence $`\|X\|_F\le 2\cdot10^{-9}`$. Now

$$
P(\widetilde Q-Q)=(\widetilde P\widetilde Q-\Pi)-X\widetilde Q
$$

gives $`\|\widetilde Q-Q\|_F\le20(10^{-10}+8\cdot2\cdot10^{-9})=3.22\cdot10^{-7}`$. Each absolute row sum of $L$ is at most 22. The resulting error in any $h_i$ is bounded by $10^{-9}+22\cdot3.22\cdot10^{-7}/8<10^{-6}$. The [replay](energy.txt) requires the rational estimates to fall inside the displayed intervals by more than this margin.

The degree law for the kinetic reading and the failure for the full reading both concern the specified finite scalar wave model. Neither selects a clock coupling, establishes a gravitational response or determines what happens on a sequence approaching a smooth geometry.
