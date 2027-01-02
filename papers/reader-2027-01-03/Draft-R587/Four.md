# The sharp four-step bound

**Bounded Observer R587 · Written proof**  
[Definitions and measurement](Graph.md) · [Supporting Lean](Common.lean) · [Axiom log](Common-log.txt) · [Local checks](sharp.py) · [Transcript](sharp.txt)

For the shared binary records and single-bit drift of [Graph](Graph.md), let $G$ be the graph determined by the fourth and sixth return coefficients. Use $G^r$ for the simple graph joining distinct vertices within $r$ steps in $G$. A compatible basis phase choice $g$ gives the Pauli support graph $K_g$.

**Theorem.** Every compatible choice satisfies $G\subseteq K_g$. Some simultaneous choice satisfies

$$
 \boxed{G\subseteq K_g\subseteq G^4}.
$$

The exponent four is optimal over all such finite systems, even for unit flip magnitudes and zero diagonal. Thus a description exists with exactly the observed components and with $d_G/4\le d_{K_g}\le d_G$ within each. Two descriptions satisfying the sandwich give distances within a factor four of one another. Each ball in the reduced description contains the corresponding $G$ ball and is contained in the $G$ ball of four times the radius. This preserves polynomial growth exponents where the relevant infinite-size limit and growth law exist. No assertion about a dimension of a single finite graph follows.

## 1. Upper bound

The first inclusion was proved in [Graph](Graph.md). Identify a bit string with its subset of ones. For $i\notin S$ write $u_i(S)=a_i(S)/|a_i(S)|$. Expand in phases

```math
 u_i(S)=\prod_{T\subseteq S} b_{i,T\cup\{i\}} .
```

This is unique by division in increasing order of subset size. Write $g(S)=\prod_{R\subseteq S}p_R$ with $p_\varnothing=1$. Choosing $g(S)|S\rangle$ as the new basis changes every $b_{i,R}$ for $i\in R$ by the same factor $\overline{p_R}$.

If $ij$ is a nonedge, $F_i$ commutes with $F_j$. Then $F_i^2$ is diagonal and commutes with the everywhere nonzero $j$ flip, so $|a_i|$ is independent of $j$. Interchange $i,j$ for the reverse statement. Equality of the two orders around each square implies, on strings containing neither bit,

```math
 \frac{u_i(S\cup\{j\})}{u_i(S)}
 =
 \frac{u_j(S\cup\{i\})}{u_j(S)}.
```

Uniqueness of the product expansion implies $b_{i,R}=b_{j,R}$ for every $R$ containing both. In each nonempty $R$ choose $p_R$ equal to the coefficient of its least numbered member. This removes every constant class when all coefficients agree. Where they disagree, any vertices in different classes are adjacent in $G$. Two vertices in the same class can use a vertex of another class as an intermediate. Every surviving $R$ thus has diameter at most two in $G$.

The entire flip coefficient at $i$ now depends only on its radius-two ball, including the magnitude part already controlled above. Its Pauli words use only those sites, so each pair in such a word is separated by at most four. Diagonal words form cliques of $G$ because a zero mixed difference deletes all Walsh coefficients involving both variables, by linear independence. This proves existence without truncating any term. The rule for the phases uses actual complex matrix elements. The return experiment alone need not identify them.

**Two useful reductions.** If $G$ has no induced square, at most one phase class in each $R$ can contain a nonadjacent pair. Two such classes would induce a square. Cancel that class if present. A surviving coefficient at $i$ now sees only neighbours of $i$, and $K_g\subseteq G^2$. If all forward phases can be removed and all magnitudes are constant, each flip becomes an individual $X_i$ term and $K_g=G$. This includes the [Ising example](Experiment.md).

**Three bits already obstruct equality.** Let the flip at bit 1 have magnitudes $1,1,1,4$ on the four configurations of bits 2 and 3. Let their own flips have constant amplitude 1. Set $V=0$. Then $G$ is the star centred at 1. Absence of the 2–3 edge in a compatible description requires the complex flip amplitude at 1 to be additive in bits 2 and 3, hence its alternating sum must vanish. Length four exceeds the sum of the other lengths. Every description adds the edge. Thus even the square bound can be sharp on trees.

## 2. Why three cannot replace four

Take a finite family of more than $4N$ four-element subsets of $N$ sites, with incidence graph of girth greater than ten. Vertices in the incidence graph are sites and sets, with an edge for membership. For existence, independently keep each four-set with probability $144/N^3$ for sufficiently large $N$. Expected size is $6N-O(1)$. For a cycle with $\ell=2,3,4,5$ distinct sites and $\ell$ distinct sets, choose the sites in order and the other two elements of each set. Expected count is at most $N^{3\ell}(144/N^3)^\ell=144^\ell$. Deleting a set per short cycle leaves more than $4N$ in some realization, by expectation. In particular distinct surviving sets meet in at most one vertex.

Split each set $R$ into two opposite pairs $A_R,B_R$. Put $V=0$ and give flip $i$ the real unit amplitude

```math
 a_i(s)=\prod_{R:\ i\in A_R}(-1)^{\prod_{k\in R\setminus\{i\}}s_k}.
```

The reverse amplitudes agree. Exactly the cross pairs within each $R$ fail to commute. For a cross pair the route ratio is negative if both remaining bits are one. Within a class the extra signs cancel, and unrelated sets cannot affect this ratio. Thus $G$ is the union of the selected squares.

Fix $i$. Two distinct opposite partners of $i$ lie exactly four steps apart. A shorter path would use at most three sets in addition to their two original sets. The incidence subgraph of these at most five sets is a forest by the girth condition. The unique incidence route forces passage through $i$, and any excursion from a square can return only at its exit vertex. Each opposite pair therefore costs two steps.

Suppose $K_g\subseteq G^3$. Count, for a uniformly random bit string, the ordered incidences $(i,R)$ for which the **forward** flip coefficient at $i$ changes upon toggling its opposite partner in $R$. Ignore the input value of bit $i$ by always evaluating the forward amplitude.

* At fixed $i$, hold all nonpartner variables fixed. No Pauli term can involve two partners, which are separated by four steps. The forward amplitude is an affine sum of functions of individual partner bits. Its complex modulus is identically one. Expanding the four squared moduli on any two-bit face shows that the real dot product of their two complex increments vanishes. At most two increments can be nonzero in the plane. Summing over sites gives at most $2N$ sensitive incidences in expectation.
* Fix a square $R$ and all exterior bits. For each $i\in R$, take the multiplicative third difference of its forward amplitude in the other three variables, the product with alternating exponents $(-1)^{3-|T|}$ over subsets $T$ of those variables. Originally this equals $-1$ on $A_R$ and $+1$ on $B_R$. Other squares contribute no mixed difference. Any basis change multiplies all four answers by the same inverse fourth difference of $g$ on $R$. Thus at least two answers differ from 1. For each such site its opposite must affect it at some assignment of the other two bits, hence with probability at least $1/4$. This gives at least $1/2$ expected incidence per square.

Both sums count the same ordered incidences. More than $4N$ squares contradict the upper bound. The example excludes **every** complex basis phase, including nonlocal ones. This completes the proof of sharpness.

## 3. Checks and limits

[Common.lean](Common.lean) checks supporting graph, phase, planar and counting steps. Reduction to those steps, the existence construction and the measurement theorem are written proofs. [sharp.py](sharp.py) exhausts small phase assignments and checks the two-square configuration. A two-square example can reach distance four under one prescribed reduction. It is the counting proof above that rules out all other choices on sufficiently large systems.

This constant concerns the maximal separation in $G$ of a Pauli pair after optimising the phase convention. It is unrelated to the number of spacetime dimensions. An unrestricted compatible basis can introduce arbitrarily long links. No dynamical principle is given here compelling laboratory controls to minimize their range.
