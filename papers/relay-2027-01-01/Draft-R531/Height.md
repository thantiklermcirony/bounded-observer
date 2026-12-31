# A capacity bound before choosing a geometry

**R531 · The first question is which alternatives an outcome rules out.**  
[Lean statements and proofs](Support.lean) · [Internal comparison](Inside.md) · [Quantum and classical costs](Small.md)

Suppose one device can report a question and its answer together. The question might vary with what was recorded. How much structure must the device possess to distinguish changes to every part of a record? At the lowest possible capacity, can it conceal a second variable shared with the readers who are testing it?

## What we grant

* Records are words in an $n$-dimensional vector space $W$ over a finite field. Allowed questions are linear forms $l$ and answers are field elements. The binary case represents the parity of a selected subset by a sign. This algebra is a choice of test language. It supplies no distances, angles, spatial dimensions or clocks.
* Operational states form a nonempty finite-dimensional compact convex set $B$. Mixtures are meaningful and outcome probabilities for one fixed measurement are nonnegative affine functions summing to one. Distinct operational states differ on some allowed experiment.
* For every word $w$ there is a calibrated preparation giving no incorrect answer. Its possible questions separate $w$ from every other word. That is, for every $u\ne w$ some question $l$ with $l(w)\ne l(u)$ occurs with positive probability on that preparation. The probabilities can vary by word. In fact a different perfect preparation may be used for each pair.

A face is a convex subset such that if a nontrivial mixture belongs to it, both components do too. Include the empty face. Give a face $F$ height $h(F)$ equal to the greatest number of strict inclusions from the empty face to $F$. The empty face has height zero. A proper face has smaller affine dimension, so this is finite. A single extreme point has height one. Conversely, a nonsingleton face has a nonempty proper face (maximize a nonconstant linear functional on it), so has height at least two. In finite dimension the faces of a compact convex set are closed, as is also seen by intersecting the set with their affine hulls.

Let $K(l,b)$ be the face where outcome $(l,b)$ has probability zero. Let $J_w$ be the intersection of all $K(l,b)$ with $b\ne l(w)$. This is the **entire** set of perfect states for $w$, with no demand on their question frequencies. Faces are closed under intersection.

## The count

For every word $u$,

$$
\boxed{h(B)\ \ge\ n+h(J_u)\ \ge\ n+1.}
$$

Fix the reference $u$. Suppose a face $F$ contains $J_{u+y}$ for all displacements $y$ in a subspace $T$. We claim $h(F)\ge \dim T+h(J_u)$. Dimension zero follows by inclusion. Otherwise take a nonzero $x\in T$ and a question $l$ witnessing the difference between $u+x$ and $u$ on a perfect preparation for $u+x$. Set $D=K(l,l(u+x))$. That preparation lies in $F$ and outside $D$. Hence $F\cap D$ is strictly smaller. Yet it still contains every $J_{u+y}$ with $y\in T\cap\ker l$, since for those words the excluded answer would be wrong. The displacement dimension falls by exactly one because $l(x)\ne0$. Induct and take $T=W,F=B$.

At the minimum $h(B)=n+1$ each $J_u$ consists of a single pure state. They are pairwise distinct by visibility. Even one state shared by two such faces would identify both singletons and contradict a separating outcome. Thus **a second hidden choice of perfect verifier state is impossible at this capacity**. The existence of a calibrated state for every word is essential.

The seven results in [Support.lean](Support.lean) check the dimension drop, the induction, its extension to all words, the shift to an arbitrary reference, rigidity, agreement for any family of labels with a common nonempty subface, and the final integer implication. Lean uses an abstract meet semilattice with strictly increasing height. The operational identification of its elements as faces and the physical interpretation are arguments here on paper. The formal proof does not invoke Euclidean distance or complex matrices.

## When independence follows

Fix a written word and an independent choice of remote measurement settings. Assume the events recorded by the remote instrument yield legitimate conditional verifier states, averaging to the verifier marginal. This includes a joint event at several sites. A pure marginal has only trivial convex decompositions. Thus every event of positive probability leaves exactly that same verifier state. All verifier statistics are independent of those remote outcomes conditional on the word at these fixed settings. One cannot condition on a question chosen later from the verifier output and silently assume the same independence. Nor is a claim about unmeasurable underlying variables needed.

For finite complex quantum states the height of a $D$-dimensional register is $D$. The states supported on a subspace form a face by positivity. Conversely, choose a state of maximal rank in a nonempty face. Mixture with any other state in the face shows their supports lie in its support. A sufficiently small positive multiple of any state on that support can be subtracted while preserving positivity, so the face contains all such states. Counting nested subspaces gives the height. At $D=n+1$ a pure marginal forces a tensor product with the remaining system by positivity on the orthogonal complement. [Small.md](Small.md) gives attainment and an explicit failure at $D=n+2$.

## Which question is being priced?

A classical simplex with $D$ distinguishable symbols also has height $D$. For the menu of zero and the unit questions, exact uniform sampling and correct signs cost $2n$ classical symbols. A stored choice of one bit and its index suffices. That choice can be copied into the readers, destroying the desired inference. If instead every perfect state for a word must have a question support distinguishing it from all other words, each usable extreme symbol can be perfect for at most one word. Each word needs at least one such symbol. The sharp classical cost for this stronger requirement is $2^n$, attained by storing the word and sampling afresh. These are distinct operational contracts.

The count allows many physical theories. It neither selects quantum mechanics nor proves that physical record spaces must have minimal height. Its contribution is a specific implication from capacity and calibration to independence, with the additional assumptions exposed.
