# How many places does the motion require?

**Daniel John Murray · Bounded Observer R399 · 30 December 2026 · Written proof**

[Timing and assumptions](Common.md) · [One starting point](Readings.md) · [Another test and counterexamples](Threshold.md)

A cube here means that every label has an address of $m$ bits, and a direct change flips exactly one bit. This assigns no physical dimensions to those bits.

## 1. The smallest system of labels

Use the connected, uniform $m$ case of [Common](Common.md). Put $M=2^m$, let $n$ be the number of labels and use its isometries $B_x$ into the $q$-dimensional top space. The following are equivalent.

1. The number of labels is $M$.
2. The average degree is $m$.
3. At one common time with $`0<s=\sin^2(gt)<1`$, the conditional entropy of the destination given a tracially sampled starting point is $m h_2(s)$ bits, where $h_2$ is binary entropy.
4. Up to changes of basis within labels, the system has $m$ binary coordinates, equal internal dimension at each label, and
$$
 H=g\sum_{i=1}^m X_i\otimes I+I\otimes D .
$$
Here $X_i$ flips bit $i$, $D$ is an arbitrary common internal Hermitian matrix and the labels resolve the bit strings.

The numbers in 1–3 are minima. In particular **a record with only the necessary capacity forces a specific generator on the observable coordinates**, conditional on the timing and contact hypotheses. Neither minimal capacity nor minimal frequencies follows from finiteness.

Indeed $\sum_x r_x=Mq$ and $r_x\le q$ prove the first bound. At equality every $\Pi_x=I_q$. The shell with distance one has $\sum_{y\sim x}a_{yx}=m$ with $`0<a_{yx}\le1`$, giving the second bound. Equality of the average forces equality at every vertex, hence unit weights on all directed edges. For the third, insert the pair probabilities into the definition of entropy. The binomial mean distance is $ms$, so
$$
 H(Y|X=x)=m h_2(s)-\sum_{y:p_{y|x}>0} p_{y|x}\log_2 a_{yx}.
$$
Every tracial starting weight is positive. At equality all directed edges again have unit weight.

Unit weight from $x$ to $y$ means $\Pi_y$ acts as identity on the range of $\Pi_x$, by saturation of a positive contraction's trace. On both orientations the ranges coincide. By connectedness and the sum rule this common projection is identity. Identify the internal basis at each label by the now unitary $B_x$. All blocks of $K$ are identity in this gauge. Every pair has distance at most $m$, and $A$ is the ordinary adjacency matrix tensored with identity. The offset $C$ commutes with the labels and $A$, so its diagonal blocks agree across edges. It is exactly $I\otimes D$.

## 2. Why the graph is a cube

Fix a root. Put $f_j=(-i\sin\theta)^j\cos^{m-j}\theta$. At a vertex at distance $j$, let $c,a,b$ count neighbours at distances $j-1,j,j+1$ respectively. Comparing $i\partial_\theta f_j$ with the adjacency evolution gives
$$
 c f_{j-1}+a f_j+b f_{j+1}=j f_{j-1}+(m-j)f_{j+1}.
$$
Terms outside the range are absent. Independence gives $c=j,a=0,b=m-j$. This works from **each** root. In particular vertices at distance two always have exactly two common neighbours.

Give the root the empty set and its neighbours the singleton subsets of $[m]$. Suppose layers through $r\ge1$ have the incidence of subsets. A vertex $v$ in layer $r+1$ has $r+1$ predecessors. Fix one, $x$. Each of the $r$ predecessors $z$ of $x$ has distance two from $v$. Besides $x$ there is exactly one common neighbour $y$ of $z,v$. These $y$ are distinct, since a repeat gives $x,y$ at least three common neighbours including $v$. They exhaust the other predecessors of $v$.

Repeat with each predecessor in the role of $x$. Any two predecessors share a lower neighbour. In subset language, each other predecessor deletes a different element of $x$ and inserts one new element. These inserted elements must agree, because two different deletions with different insertions would intersect in only $r-2$ symbols. For $r=1$ there is just one insertion. Thus the predecessors are exactly the $r$-subsets of a single $(r+1)$-set. Conversely any two different $r$-subsets of a proposed $(r+1)$-set have their intersection as unique common lower neighbour and therefore exactly one common upper neighbour. It has to represent the proposed set. This proves existence and uniqueness through the last layer.

Finally the commuting bit flips in 4 give the product propagator, return $\cos^{2m}(gt)$, first clearance at $\pi/(2g)$ and all the equalities. Choosing a root and naming its neighbours recovers the coordinates up to the ordinary choices of origin and bit permutation.

## 3. How this relates to earlier work

Cube transfer and weighted line transfer have a long history. See [Christandl, Datta, Ekert and Landahl](https://arxiv.org/abs/quant-ph/0309131). [Coutinho](https://arxiv.org/abs/1501.04398) studies spectral extremality, strong cospectrality and conditions under which perfect transfer forces distance regularity. [Fiol and Penjić](https://arxiv.org/abs/1906.01307) relate spectral data and distance matrices. These are important comparisons for regular scalar graphs.

Here a return frequency is a difference of energies visible after a possibly high-rank compression. The original matrix may have signed or complex entries, many absolute energies and arbitrary degeneracies. There need be no unique destination. Positivity of the scalar graph after a change of basis was a conclusion under the equality tests. No claim of priority is made.
