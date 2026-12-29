# One energy comparison can test a common response

**R372 supplement · Daniel John Murray · 29 December 2026 · Written theorem for independent review**

[Main paper](Matter.pdf) · [Guide](README.md) · [Finite examples](quench.txt) · [Exact ranks](still.txt)

The main paper compares relative clock rates or a spanning set of equilibrium readings. In a narrower class **one scalar mean change suffices**. An observer needs a repeatable preparation and measurements of the same energy before and after a pulse. There is no need for coherence between different total particle counts. Estimating a mean can require many repetitions.

## 1. The experiment

Take a finite connected simple graph on $n\ge5$ sites with no triangles. A site is empty or occupied. Let $Q=\sum_i n_i$. Choose one count $2\le k\le n-2$. Write $`\sigma_i^+=|1\rangle\langle0|_i`$ and $\sigma_i^-=(\sigma_i^+)^\dagger$. Assume

$$
H=V+\sum_{i\sim j} t_{ij}\sigma_i^+\sigma_j^-,
\qquad
B=D+\sum_{i\sim j}s_{ij}\sigma_i^+\sigma_j^- .
$$

Both orientations appear once, $t_{ji}=\overline{t_{ij}}$, $s_{ji}=\overline{s_{ij}}$, and every $t_{ij}\ne0$. The $s_{ij}$ may vanish. Each diagonal $V,D$ is a constant plus site energies and pair energies on edges. Hopping is independent of occupations elsewhere. Terms act on tensor factors. Fermionic string signs require a separate treatment.

Prepare the canonical state $\rho=e^{-\beta H}/Z$ **restricted to count $k$** with $0<\beta<\infty$. Apply $H_x=H-xB$ for time $\tau>0$ at $x\ne0$, then return to $H$. Measure the mean change

```math
U=e^{-i\tau H_x},\qquad W=\mathrm{Tr}\, H(U\rho U^\dagger-\rho).
```

Use $\hbar=1$. Measure on independent ensembles or measure the initial energy without disturbing the ensemble. Account for the control energy separately. Assume $`\tau\,\mathrm{diam}(H_x|_k)\le\pi`$ using a prior upper bound on spectral width.

**Theorem.** Exclude two cases.

1. A star or a complete bipartite graph with one side of size two.
2. A cycle with equal hopping magnitudes and with $V$ constant on the tested count.

Then the following are equivalent.

* $W=0$.
* $[H,B]=0$ on the tested sector.
* For real constants $\gamma,c,\mu$, the full operators satisfy

$$
\boxed{B=\gamma H+cI+\mu Q.}
$$

The last condition clearly suffices. Every interaction energy, including binding, then contributes with the same factor as hopping, even in other charge sectors. The factor can be zero or negative. The test sets neither its value nor its sign. It tests the uniform direction only. The individual spatial couplings still require local evidence.

## 2. From no absorbed work to commutation

Restrict to the tested sector. In an energy eigenbasis let $E_i$ be the levels and $p_i$ the individual state probabilities. The proof needs only populations strictly decreasing with energy, equal within a degeneracy. Choose $\lambda>0$ such that

```math
p_i-p_j\ge\lambda(E_j-E_i)\quad\text{whenever }E_i<E_j .
```

For the Gibbs state $\lambda=\beta\min_i p_i$ works by the mean value theorem. A pure ground state generally fails this hypothesis.

The matrix $P_{ij}=|U_{ij}|^2$ has unit row and column sums. Order the energies increasingly. The sequence $a_i=p_i+\lambda E_i$ is nonincreasing. For every $m$, the sum of the first $m$ entries of $Pa$ is at most the sum of the first $m$ entries of $a$. Indeed its weights on the entries of $a$ lie in $[0,1]$ with sum $m$. Summation by parts therefore gives $E^T(Pa-a)\ge0$. Consequently

```math
W\ge\lambda E^T(I-P)E
=\frac{\lambda}{2}\sum_{ij}(E_i-E_j)^2|U_{ij}|^2
=\frac{\lambda}{2}\|[H,U]\|_{\rm HS}^2.
```

In the eigenbasis of $H_x$ with levels $z_i$, the commutator with $U$ multiplies each entry of $H$ by a difference of phases. For $\tau |z_i-z_j|\le\pi$ that difference has magnitude at least $2\tau |z_i-z_j|/\pi$. Thus

```math
\boxed{W\ \ge\ \frac{2\lambda \tau^2 x^2}{\pi^2}\|[H,B]\|_{\rm HS}^2.}
```

For the exact implication, injectivity of the phase map on the distinct levels is enough. Alternatively, zero work at **two positive durations with irrational ratio** forces every entry of $H$ between distinct $H_x$ levels to vanish. Two distinct levels cannot have equal phases at both durations. Approximate times do not give a uniform noise bound in an unbounded spectrum.

**A false pass at a long wait.** Take $x=1$, $B=H-n_1$. At $\tau=2\pi$ the pulse unitary is identity, although $[H,B]\ne0$ for an incident live edge at nontrivial filling.

**A local version.** The initial slope of $O=i[H,B]$ under $H_x$ is $`x\mathrm{Tr}\,\rho[B,[H,B]]`$. The trace equals

```math
\sum_{ij}(p_i-p_j)(E_j-E_i)|B_{ij}|^2\ \ge\ \lambda\|[H,B]\|_{\rm HS}^2 .
```

All commutators in $O$ involve at most three sites since disjoint terms commute. If the slope vanishes on a spanning list of such local observables, the same conclusion follows even if $B$ is unknown. This requires more readouts but avoids an exact final measurement time.

## 3. From commutation to a common rate for hopping

Consider a particle moving from $l$ to $i$ via an intermediate neighbour $j$. Take $i,l$ at graph distance two. On occupation strings with $l$ occupied and $i$ vacant the corresponding entry of $[H,B]$ is

$$
\sum_{j\sim i,\ j\sim l}(1-2n_j)(t_{ij}s_{jl}-s_{ij}t_{jl}).
$$

The two orders of hopping differ by whether the intermediate site is empty or occupied. Disjoint hops commute. No diagonal term contributes because $i,l$ are not linked.

The remaining $n-2$ sites can realize every string with $k-1$ occupations. At least one site is outside the common neighbourhood. Otherwise every remaining site touches both ends and no two remaining sites can touch, since triangles are forbidden. This would give the excluded complete bipartite graph with two hubs. Swap the occupation of any common neighbour with the outside site. There are enough particles and holes. Vanishing before and after forces the coefficient for that neighbour to vanish. Thus the oriented ratios satisfy

$$
r_{ij}=s_{ij}/t_{ij}=r_{jl},\qquad r_{ji}=\overline{r_{ij}}
$$

for each path of two edges without reversal. All such endpoints are nonadjacent by the triangle assumption.

At a vertex of degree at least three, using three distinct neighbours forces the incoming and outgoing ratios there all equal and real. Indeed any two outgoing ratios equal the incoming one from a third neighbour. Conjugation then fixes that value. Connectivity propagates this real number throughout the graph.

A connected graph of maximum degree two is a path or a cycle. Orient the edges consistently. The ratios along this orientation are all $\gamma+ib$. The diagonal of $[H,B]$ then equals

$$
-2ib\sum_{(i,j)\ {\rm oriented}} |t_{ij}|^2(n_i-n_j).
$$

A linear form vanishing on every string at one nontrivial count has equal coefficients by swapping any two bits. Here the divergence coefficients sum to zero, so all must vanish if $b\ne0$. A path has a nonzero endpoint coefficient. A cycle requires equal magnitudes.

For a hop between configurations $x,y$ along one edge, the commutator of the hopping parts has no such entry since a common intermediate neighbour would make a triangle. Thus

```math
D(y)-D(x)=r_{ij}\,[V(y)-V(x)]
```

with the orientation chosen for that matrix entry. If $b\ne0$, both differences must vanish by reality. Edge exchanges connect every configuration at fixed count, because edge transpositions on a connected graph generate all site permutations. Thus $V$ is constant on this count. This proves the claimed exclusion. Conversely on such a cycle the purely imaginary oriented ratio gives a genuine additional Hermitian current operator commuting on the sector. It is independent of $H,I,Q$.

We have proved that in the stated class all hopping ratios are one real $\gamma$, and that $D-\gamma V$ is scalar on count $k$.

## 4. Which diagonal terms can still hide?

Write the last diagonal as $`C+\sum_i h_i n_i+\sum_{i<j}J_{ij}n_i n_j`$ with $J_{ij}=0$ on nonedges. For distinct $i,j,p,q$, fix $k-2$ occupations off these four sites and compare the four pairs $ip,jq,iq,jp$. Taking alternating differences yields

$$
J_{ip}+J_{jq}=J_{iq}+J_{jp}.
$$

It follows that $J_{ij}=u_i+u_j$. For detail, choose two anchors 1 and 2. The difference $J_{1i}-J_{2i}$ is the same for all other $i$. Choose $u_1,u_2$ with that difference and sum $J_{12}$. Define $u_i=J_{1i}-u_1$. The four-site identity with both anchors then gives every remaining pair. Subtract

$$
(Q-kI)\sum_i u_i n_i .
$$

It has those pair coefficients and vanishes on the tested count. The remainder is linear plus constant. Single swaps force all its linear coefficients equal.

On the complement graph, $u_i=-u_j$ along every edge. An odd cycle forces zero throughout its component. Each bipartite component, including an isolated vertex, allows one independent alternating value. A connected bipartite complement on at least five vertices has an independent triple, impossible because that would be a triangle in the original graph. If the complement is disconnected, every cross-component edge belongs to the original graph. The triangle restriction permits only two components and forbids edges inside either in the original graph. Thus the graph is complete bipartite, and the complement is two cliques. A clique is bipartite precisely at size one or two.

This proves the theorem. It also gives the full extra diagonal freedom on either excluded graph. A nonzero alternating assignment produces an actual additional direction, since if all the pair sums were zero over all pairs of sites the assignment would be zero.

## 5. Two hubs can move at different rates

For a star, comparing two leaves through the hub gives the common real ratio. For the complete bipartite graph with hubs $u,v$ and $m=n-2\ge3$ leaves, pick two leaves and use a third as the outside site. The argument of Section 3 gives a common real ratio $a_u$ at one hub and $a_v$ at the other. The hub-to-hub entry now requires

$$
(a_v-a_u)\sum_{j\ \rm leaf}(1-2n_j)t_{uj}t_{jv}=0
$$

on all leaf strings of weight $k-1$. For unequal ratios, swaps of two leaves force all products $t_{uj}t_{jv}$ equal. Their common value is nonzero. Hence $m=2(k-1)$, or $k=n/2$.

There is also a diagonal condition. Along the edges at $u$, $D-a_uV$ is unchanged. The star of $u$ and all leaves connects all configurations for each fixed $n_v$. Thus this difference has the form $c_u+b_v n_v$ on the sector. The other hub gives $D-a_vV=c_v+b_u n_u$. Subtract and use unequal ratios to conclude that on this count

$$
V=v_0+v_u n_u+v_v n_v,\qquad
D=d_0+a_u v_u n_u+a_v v_v n_v .
$$

The second formula follows by comparing each live hop separately. These conditions and the equal products at half filling suffice. They annul the hub-to-hub, leaf-to-leaf, single-hop and diagonal entries, which exhaust the commutator. The freedom to extend the diagonal off the tested count is as in Section 4.

This is a failure of the one-mean test even **within** a fixed count. On six sites at count three with unit hoppings and zero diagonal, the hopping at one hub alone passes. It fails at counts two and four. The [integer checks](still.py) include this case along with paths, branched graphs, rings carrying complex phases, stars and two complete bipartite networks.

## 6. What finite resolution would buy

Let $\sigma$ be the least positive singular value of $`B\mapsto[H,B]|_k`$ from real coefficient vectors in a fixed Hermitian basis of this graph model to the Hilbert–Schmidt norm. Let $\mathcal N$ be its kernel. The domain norm here is Euclidean on a chosen list of coefficients. There is no distance assigned to physical space. For a valid upper confidence limit $W_{\rm up}\ge W$,

$$
\mathrm{dist}(B,\mathcal N)
\le\frac{\pi}{\sigma|x|\tau}\sqrt{\frac{W_{\rm up}}{2\lambda}} .
$$

With energy readings in an interval of width $R$ and $N$ independent repeats in each of two ensembles, add $R\sqrt{\log(2/\delta)/N}$ to the measured mean difference for a conservative upper bound with error probability at most $\delta$. This follows from the bounded-variable inequality applied to the weighted difference. Calibration and preparation errors cost extra. For small $\lambda$ or $\sigma$ the result may be uninformative. A finite null result cannot establish exact zero.

The family assumes a known $H$, graph, charge, support class, strict ordering of populations, coherent unitary pulse and return to the original energy standard. A freely evolving isolated system need not have any of these controls. A lawful field theory must also explain the origin and backreaction of the field and the apparatus which changes it. This theorem does not deduce that all accessible fields pass the test.

### Context and reproducibility

Passivity and quench inference have a literature. See [Pusz and Woronowicz on passivity](https://doi.org/10.1007/BF01614224), [Li, Zou and Hsieh on Hamiltonian tomography via a quantum quench](https://arxiv.org/abs/1912.09492) and [Bairey, Arad and Lindner on local Hamiltonian learning](https://arxiv.org/abs/1807.04564). Our question is which additional generators survive an energy comparison on one fixed count for every allowed input Hamiltonian of the specified class, including the explicit exceptions. We make no claim of priority.

See [the spectral Lean check](Still.md), [exact ranks](still.txt) and [pulse calculation](quench.py). The graph classification, application of the spectral bound and physical interpretation are written arguments.
