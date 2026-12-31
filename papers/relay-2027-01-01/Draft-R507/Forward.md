# How long can an irreversible preparation hide the last connection?

Over either $\mathbb R$ or $\mathbb C$, start from one nonzero vector in dimension $d\ge 2$. A letter is a fixed linear contraction $K$. On success it sends a ray $[v]$ to $[Kv]$, with zero output omitted. A word uses only forward letters from a finite alphabet. Depth $t$ includes the empty word and all successful words of length **at most** $t$. Join distinct rays when they are nonorthogonal.

**Theorem.** If the orbit ever spans the space and has connected graph, it first does so by depth
$$
H(d)=\binom d2+1 .
$$
This is exact even when the alphabet consists of just $d$ singular Kraus operators with $`\sum_i K_i^*K_i=I`$ and every outcome is available. The bound counts steps along a successful branch. It gives no lower bound on the probability of that branch.

## Upper bound

A nonempty family fails the test precisely when there is a nontrivial orthogonal splitting $V=A\oplus B$ such that every ray lies in $A$ or in $B$. For a proper span take its orthogonal complement. For a disconnected spanning family take the span of one component against the rest. Conversely, a family confined to the two sides either misses a side or has no edge across them.

Lift $v$ to $v\otimes v$ in $\mathrm{Sym}^2 V$, also over the complex field. There is **no conjugation** in this lift. For a fixed splitting,
$$
v\otimes v\in\mathrm{Sym}^2 A\oplus\mathrm{Sym}^2 B
\quad\Longleftrightarrow\quad v\in A\cup B,
$$
since projection onto $A\otimes B$ gives $v_A\otimes v_B$. Let $W_t$ span the lifted rays through depth $t$. Normalization changes only scalar factors, so
$$
W_{t+1}=W_t+\sum_K(K\otimes K)W_t .
$$
One equality freezes this sequence forever.

Suppose the first passing depth is $T$. Fix a splitting witnessing failure at $T-1$. At depth $T$ some ray must cross it, so growth was strict through that step. As $\dim W_0=1$, writing $a=\dim A$ and $b=\dim B$ gives
$$
T\le \dim W_{T-1}\le \binom{a+1}{2}+\binom{b+1}{2}
=\binom{d+1}{2}-ab\le \binom d2+1 .
$$
The same argument permits a finite search. Retain an actual ray only if its lift enlarges the span, processing words in breadth-first order and extending only retained rays. Linearity ensures that every discarded lift's children are spanned by children of retained lifts at no greater depth. Testing the retained family is sufficient, since any splitting containing it on the two sides contains every represented ray there as well.

## Construction attaining the bound

Write $n=d-1$ and use the orthonormal basis $e_0,\ldots,e_n$, starting at $e_0$. First specify raw matrices with every unlisted column zero. For $n\ge2$ take

* a seed letter sending $e_n$ to $e_1+e_2$,
* a final letter sending $e_{n-1}$ to $e_1$ and $e_n$ to $e_0$,
* one letter $F_i$ for each $`1\le i<n`$, with the following columns and the additional starting column $F_1 e_0=e_1$.

```math
F_i e_k=e_k\quad(1\le k<i),\qquad
F_i e_i=e_{i+1},\qquad
F_i e_n=
\begin{cases}
e_{i+2}& i<n-1,\\
0& i=n-1 .
\end{cases}
```

For $n=1$ use two letters sending $e_0$ to $e_1$ and $e_1$ to $e_0+e_1$, respectively. In all dimensions the nonzero columns within each raw matrix $S$ are mutually orthogonal, and every basis vector is used. Thus $`G=\sum_S S^*S`$ is positive definite diagonal. Use $K_S=S G^{-1/2}$ to obtain the claimed complete instrument. Each letter is singular. All nonzero coefficients remain positive, so tracking the indices of nonzero coordinates is exact.

In dimension two the first connection is at depth two. Otherwise each singleton $`\{j\}`$ first appears at depth $j$ for $0\le j\le n$. Before the seed can act, a singleton's index increases by at most one per step, and the word starting with $F_1$ followed by $F_1,\ldots,F_{n-1}$ achieves all these depths. The first pair $`\{1,2\}`$ appears at depth $n+1$.

Order the pairs $(r,s)$ with $`1\le r<s\le n`$ lexicographically. Until coordinate zero joins a pair, supports have size at most two. A singleton can create only the first pair. From a pair, a step preserving two coordinates can advance at most one place in the list.

* If $`s<n`$, only $F_s$ advances the pair, to $(r,s+1)$. Larger indices fix it and smaller ones kill at least one coordinate.
* If $s=n$ and $`r<n-1`$, then $F_r$ carries it to $(r+1,r+2)$. For $`r<i<n-1`$, $F_i$ sends it to $(r,i+2)$, no later than $(r,n)$. Other $F_i$ kill at least one coordinate.
* The seed always restarts the list when it succeeds. The final letter preserves two coordinates only on the last pair $(n-1,n)$, which it sends to $`\{0,1\}`$.

Hence all $\binom n2$ pairs must be visited in order before the first crossing, and the stated moves achieve consecutive visits. The first crossing occurs at depth
$$
n+1+\left(\binom n2-1\right)+1=\binom d2+1.
$$
Before it, $e_0$ is isolated from every other ray. At that depth the basis rays are all present and the two-coordinate rays link them into one component. Every other ray overlaps a basis vector, completing the proof.

The [replay](Forward.py) independently enumerates reachable supports and checks the first connected spanning depth using only Python's standard library.
