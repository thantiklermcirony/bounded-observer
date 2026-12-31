# Which sign patterns can interfere?

**R476 · [Guide](README.md) · [Enumeration and circuits](sectors.py) · [Transcript](sectors.txt)**

In [R475](../Draft-R475/Main.md) the outgoing wave can leave a relative phase between two sign patterns. Measuring their exchange symmetry was an extra operation. Can the same motion reveal that phase on an ordinary display? The answer depends on which paths connect the patterns and what control is available.

## 1. Motion and a conserved quantity

Give a finite connected undirected multigraph $n\ge1$ vertices. Fix some links as blank. Every other link $e$ carries a sign $(-1)^{x_e}$, $x_e\in\mathbb F_2$. There are $m$ such active links. There are $r\ge1$ labelled carriers. Any one can cross a link in either direction. Crossing an active link toggles its bit and crossing a blank leaves the bits unchanged. Multiple carriers may occupy the same site. The positions $p=(p_1,\ldots,p_r)$ and all signs specify a basis configuration. A path means a sequence of such allowed moves. Interference can give zero amplitude on a path's destination under a particular evolution.

Contract each connected component of blank links, including isolated vertices, to one vertex. Write $c$ for the number of resulting vertices and $[v]$ for the component of site $v$. Keep every active link after contraction, even a loop or a repeated link. Let $\partial$ be the binary incidence matrix of this contracted graph. Its column for a link $uv$ is $e_{[u]}+e_{[v]}$, zero for a loop. Put
$$
 b(p)=\sum_{a=1}^r e_{[p_a]},\qquad
 g(p,x)=\partial x+b(p).
$$
All sums here are modulo two. In signs, $G_j=(-1)^{g_j}$ is the product of the signs at the boundary of blank component $j$, multiplied by $-1$ if the component contains an odd number of carriers. Count a loop twice. In particular $\prod_j G_j=(-1)^r$.

**Conservation.** An active crossing adds its incidence column to both terms in $g$. A blank crossing changes neither. Thus every move preserves all $G_j$. No distances, angles or embedding enter this argument. The graph, link alphabet and motion rule are inputs.

## 2. Classification and counts

**Theorem.** Two basis configurations are connected by the allowed moves exactly when their vectors $g$ agree. There are $2^{c-1}$ such classes. Each contains

```math
 n^r\,2^{m-c+1}
```

configurations, before any spin or internal labels. For a fixed choice of positions in one class the remaining sign freedom is an affine translate of the binary cycle space $\ker\partial$.

**Proof.** Given equal charges, first move each carrier to its target vertex along any path. Conservation implies that the remaining sign discrepancy has zero boundary. Take a spanning tree on the contracted vertices. Each active edge outside the tree gives a cycle consisting of the edge and the unique tree path between its ends. A loop gives a one-edge cycle. Subtract from the discrepancy each such cycle whose distinguished edge is present. The remainder lies on a tree and has zero boundary. Removing leaves shows it vanishes.

To perform one cycle, route a carrier to a starting site, follow the contracted cycle using blank paths to join successive active links inside each component, and close the route to the starting site by blank paths. Retrace the initial approach. That approach has toggled every traversed bit twice. Only the desired cycle remains, and all labelled carriers are at their target positions. Repeating proves sufficiency.

The $m-c+1$ cycles are independent since each contains its own non-tree edge. Thus $\partial$ has rank $c-1$, and its image consists of all even-parity vectors. For every $g$ with the parity of $r$, and every position tuple, there are exactly $2^{m-c+1}$ compatible sign strings. This proves both counts.

**Boundaries of the statement.** With no active links the graph contracts to one vertex and the count gives a single class. When the contracted graph is a tree, fixing positions and charges fixes all signs. With $r=0$ the moves cease, so on a cycle the charges need not classify the isolated configurations. If the original graph is disconnected, carrier membership in each component is also fixed and signs in an empty component cannot move. Exclusion rules, restricted routes or extra registers may split the classes. A changing blank pattern requires a new analysis.

## 3. What any adaptive reader loses

On the configuration Hilbert space let $\Pi_g$ project onto configurations with charge $g$, tensoring with identity on any neutral register. Say an operation preserves the charges if each of its amplitude operators commutes with every $\Pi_g$. Examples include coherent superpositions of legal moves, internal coin rotations conditional on position, phases conditional on signs and conventional basis readouts. The full [R474 tick](../Draft-R474/Main.md) has this property. Its third transport and its inverse are legal crossings. Its fourth is diagonal on position and signs. The spin and route matrices leave both labels alone.

Define the block projection of a state by
$$
 \mathcal D(\rho)=\sum_g\Pi_g\rho\Pi_g .
$$
For a fixed transcript of an adaptive protocol, each corresponding product $K$ of amplitude operators is block diagonal, even if its factors depend on earlier results. The transcript probability is the sum of $\mathrm{tr}(K^\dagger K\rho)$ over any unreported alternatives. Each term is unchanged on replacing $\rho$ by $\mathcal D(\rho)$. The same reasoning works with a final effect commuting with all the charges. Conditioning on a positive-probability transcript cannot recover a distinction absent in every joint probability. This includes arbitrary finite stopping rules and any almost surely finite stop by summing over the finite terminal records.

Consequently no such protocol can read the relative phase between alternatives in different classes. This is a restriction on the apparatus. A new reference or a noncommuting measurement must be included in the accounting. In particular, a conservation law for motion alone places no restriction on a measurement supplied independently.

## 4. How strong must the control be for the converse?

Suppose the reader can address individual **full basis configurations**, apply arbitrary diagonal phases, mix any two configurations joined by a legal move with a two-level rotation, and finally read the basis. If there are internal labels, grant two-level mixing of these as well at each configuration. These are strong additional assumptions.

Inside any class a path of adjacent swaps brings two chosen basis states next to each other. Apply their desired two-level operation, then undo the routing. Phases and real plane rotations suffice for a complex two-level unitary by rephasing its two coordinates before and after the rotation. Successively zeroing entries below the diagonal of each column by these operations reduces any unitary to a diagonal one. Hence one can implement an arbitrary unitary in each class. In particular, any block-diagonal projective measurement can be implemented by rotating into its eigenbasis and reading basis labels.

There is also a direct algebra check. For adjacent configurations $u,v$, multiplying a nontrivial mixer on the two sides by the corresponding diagonal projectors isolates a nonzero multiple of $|u\rangle\langle v|$. Products along a path give every matrix unit within a class. No product connects distinct classes. With these controls two states give the same statistics for all protocols **if and only if** their block projections agree. Indeed a nonzero Hermitian difference in one block has an eigenvector with different outcome probabilities. This converse does not assume that the uncontrolled tick can synthesize the required rotations.

## 5. Applying the test to the returned pair

In the ring, each consecutive pair of active links $i,j$ bounds a component of sites $(i,j]$ in forward cyclic order. Then

```math
 G_{(i,j]}=(-1)^{\#\text{ carriers in }(i,j]}\,s_i s_j.
```

For just one active link the interval is the whole ring. With $m>0$ the contracted graph is one cycle, $c=m$, including the loop and parallel-edge cases. For $r=1$ each class has $2n$ configurations. This recovers the two sheets of [R474](../Draft-R474/Main.md).

In the [R475 finite examples](../Draft-R475/Finite.md), $n=2597$. The single detector has 18 active links and the adjacent pair has 35. They give 131,072 and 17,179,869,184 classes respectively, each of size 5,194 before internal labels. In the pair design the detector links are $d,d+1$ and the source is $d+3$. Exchanging $+-$ and $-+$ flips both detector signs. The charge between them is unchanged, while the two charges immediately outside the pair reverse. A wave entirely in the common incident component has the same occupation parity for both alternatives.

Hold the source and mirror fixed. Compare the two initial detector states $(|+-\rangle\pm|-+\rangle)/\sqrt2$, each with that same incident wave. Their block projections coincide, so every charge-preserving transcript has the same distribution. The same argument applies to the two corresponding relative phases on a fully restored incident component. The swap of the two detector cells crosses these sectors on the opposite-sign subspace. Its projectors in R475 therefore supply a capability outside this restricted reader. This explains why invariance under a common choice of sign basis there does not settle physical access here. Distinguishing two different sources by a fresh probe is a separate experiment.

Remove the other active links and the two detector links form a cycle after contraction. Now the two sign patterns at fixed carrier position belong to the same class. One trip around the ring changes one pattern to the other. With the explicit controls of section 4 an interference test can distinguish their symmetric and antisymmetric combinations perfectly. The [checked four-site example](sectors.txt) uses three adjacent swaps and a final balanced rotation. This change of the graph of active links is essential for the example.

## 6. Checks and context

[sectors.py](sectors.py) builds the configuration graph by actual moves on the original uncontracted sites and compares its connected components with the proposed charges. It checks all connected labelled simple graphs through four vertices with every assignment of blank and active links, then selected loops, repeated edges and contractions. It includes a zero-carrier counterexample, the R475 dimensions, a seven-level adaptive circuit and the two-link comparison. These are generated checks. The general result rests on the proof above.

The local charge has the standard form of a binary lattice gauge generator, up to a basis convention on each link. See [Schweizer et al. on matter parity and link variables](https://arxiv.org/abs/1901.07103). The loss of phase information under restricted operations is related to [Bartlett, Rudolph and Spekkens on reference frames](https://arxiv.org/abs/quant-ph/0610030). The project's earlier [moving gauge field](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/records-2026-12-22/read/Inside-Matter/Dynamic.md) used a prepared singlet, continuous group links and an engineered Hamiltonian. The present calculation concerns the sign-crossing rule, the effect of blank paths on its conserved sectors and the operations needed to read a phase. It neither imposes one privileged sector nor deduces a physical gauge group from boundedness.
