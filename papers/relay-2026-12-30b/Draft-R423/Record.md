# Which question can one bit answer?

**Daniel John Murray · Bounded Observer R423 · 30 December 2026 · Written result and Lean lemmas**

[Guide](README.md) · [Physical implementation](Flow.md) · [Logic](Rank.lean) · [Lean output](Rank-log.txt)

Imagine a counter at a gate. Particles go right and left. They cannot pass one another. A visitor only sees a single light. Could it answer “are at least five particles on the far side?” Yes. Paint the fifth particle from the right. Each time the painted particle crosses, flip the light. A return crossing undoes the flip.

The useful distinction for both computation and physics is **when the question is chosen**. A one-bit answer can be exact while losing almost all the details one would need for a different question.

## One question chosen before launch

Assume the particles initially lie on the near side. Let $k$ be the current number on the far side and $0,\ldots,N$ the reachable counts. Fix any binary function $f$ of this count. Set the flag initially to $f(0)$. Mark precisely the ranks

```math
 W_f=\{r:1\le r\le N,\ f(r-1)\ne f(r)\}.
```

Call the rightmost particle rank one and keep every rank fixed. When $k$ increases by one the crossing particle has rank $k+1$. When $k$ decreases by one the crossing particle has rank $k$. These rules implement the desired flag at every step. A noncrossing hop changes nothing. Since each hop works on basis states the same isometry as in [Flow](Flow.md) works on their superpositions with any number of marks of the same color. Reading the flag measures the selected predicate and can disturb coherence between its two values.

Conversely, if each particle has a fixed mark, the flag is changed only by such flips and all counts are reachable from zero, every boundary must be crossed. The initial value and each mark up to rank $N$ are forced. Exactly $|W_f|$ marks among these ranks are needed. For a threshold this cost is one. For parity it is $N$. This necessity is for this architecture. Other hardware might, for example, flip on every crossing without any tags.

[Rank.lean](Rank.lean) checks the forward and backward steps and the equivalence for all reachable counts using zero-based tag indices. The physical order and quantum isometry arguments are on paper.

## A question chosen after launch

Suppose the visitor receives only a record and may ask any member of a known family $\mathcal F$ later. Count the distinct answer lists

```math
 m=\left|\{(f(k))_{f\in\mathcal F}:0\le k\le N\}\right|.
```

Exactly $m$ distinguishable record values suffice and are necessary for error-free answers on each count. Necessity follows because merging two different lists gives a future question on which the two inputs disagree. Sufficiency follows by storing the list's index. The two logical implications are also in [Rank.lean](Rank.lean).

To implement a binary index $c(k)$ physically, use $\lceil\log_2 m\rceil$ bits. Give rank $r$ the color $c(r-1)\mathbin{\mathrm{xor}}c(r)$, initialize at $c(0)$, and apply that color as an XOR mask on crossing in either direction. This can increase local dimension and interaction size. Only the single-bit construction inherits the resource counts of Flow. All thresholds together distinguish all counts and hence need $N+1$ messages. This argument concerns a stand-alone exact record. An observer allowed another look at the particles has additional information.

## How to use this in computing

Take a stored summary and a list of queries the program promises to answer. Search for two inputs with the same summary and different required answers. One such pair proves insufficiency irrespective of computing speed. Conversely, prove that the required answer is constant on each class of inputs that give the same summary. Then the answer factors through the record. The same test applies when the missing distinction is an ordering convention or a reset boundary.

The physical example supplies something extra. It shows exactly where to put the information that makes the summary sufficient. Most of the count remains in the particle positions. The chosen question is encoded in the preparation and the answer is accessible at the link. Nothing here implies that a storage defect is evidence for a new physical law.
