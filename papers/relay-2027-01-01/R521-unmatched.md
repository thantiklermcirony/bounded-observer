# A shared distinction with no shared dictionary

**R521 · Companion note · Written proof**  
[Programme overview](Where-we-stand-R521.md) · [Matched totals](Draft-R521/Totals.md) · [Separate recovery](Draft-R521/Shared.md) · [Enumeration](R521-unmatched.py) · [Results](R521-unmatched.txt)

Alice and Ben each have extensive records, divided into local runs. Nobody knows which runs belonged together. What can they ever infer from two separate archives?

Use the stable finite-setting premise of the [main theorem](Draft-R521/README.md). Supply only the two marginal distributions of local types. These can be learned from separate local run laws under a finite cap. Exclude additional information such as timestamps, correlated run indices or joint fluctuations of two matched batches. We assume every pairing of local types is physically allowed. In particular, their product outcome law is admissible for any chosen pairing.

## A test anyone can follow

Each archive has two equally frequent local types. There are at most two hidden joint settings. Every possible world pairs the two types on one side one-to-one with those on the other. There must be a nonconstant fact that both could recover if they knew the dictionary. But **both dictionaries** are consistent with the archives. Whenever Alice says red, Ben might always say up, or always say down.

Even raising the budget to three settings cannot remove the shared distinction. A two-by-two table with margins $(1/2,1/2)$ on both sides must have equal diagonal entries and equal off-diagonal entries. Its number of positive cells is two or four. Three is impossible. With four settings a connected table is possible and no common distinction is forced.

Change the right frequencies to $1/2+\delta$ and $1/2-\delta$ for $0<\delta<1/2$. Three entries now suffice and no disconnected table works. A tiny perturbation can destroy a conclusion based on exact equality.

## The full range

Let the local types have positive weights $a_1,\ldots,a_A$ and $b_1,\ldots,b_B$, each list totaling one. Write $V=A+B$. Every compatible model supplies a nonnegative table with these row and column sums. A positive cell costs at least one joint setting and one suffices under the stated freedom. Repeated settings with identical paired marginals have no effect on this graph. The component count $c$ gives the richest common label **if the pairing law were known**.

* $C$ is the largest number of groups into which both lists can be partitioned, matching groups of equal total weight. Each group must be nonempty on both sides.
* $N$ is the smallest positive integer making all weights integral after multiplication. Use infinity if none exists. For rational inputs reduce integer counts by their common divisor first.

**Theorem.** Every component count $1\le c\le C$ is possible. Its least number of joint settings is

```math
\boxed{e(c)=V-c+\mathbf{1}\{N<V-c\}.}
```

With cap $m$ retain exactly the counts satisfying $e(c)\le m$. If none remain the premises are inconsistent. A connected explanation first becomes possible at $V-1$ settings, or at $V$ if $`N<V-1`$. A nonconstant common label is forced when some count is feasible but a connected explanation is impossible.

## Proof

Every component matches equal masses, hence $c\le C$. A graph with $c$ components needs at least $V-c$ edges. At equality it is a forest. If $N$ is finite, deleting a leaf shows its sole edge has mass an integer multiple of $1/N$. Subtracting that mass from the neighboring vertex and continuing gives the same for every edge. There can be at most $N$ such edges. Thus $`N<V-c`$ requires at least one extra edge.

Start with a maximum balanced partition. Within each pair of groups a coupling exists, for example their product divided by their common mass. Remove cycles by increasing and decreasing successive edge masses alternately around an even cycle until an edge vanishes. This preserves every vertex sum. No group can split since that would yield a larger balanced partition. We have a forest with $C$ components.

While there are more components than requested, take two edges in different components with unequal masses $u,v$ if possible. Decrease both by $\min(u,v)$ and create two cross edges by exchanging their right endpoints, each of mass $\min(u,v)$. Exactly one old edge disappears. The endpoints of the lost edge remain connected through the surviving edge. Thus the components merge and the edge count increases by one.

If no unequal cross-component pair exists, all edges have equal mass. In a forest with $E$ such edges the weights have denominator dividing $E$, while leaf removal gives $E\le N$. So $`N=E<V-c`$. Use half of the common mass in the exchange, keeping both old edges. This merges two components at a cost of two more edges. It creates a cycle of four half-unit edges, in units of $1/N$. For each subsequent merge choose a cycle edge and a unit edge in an untouched component. The unequal exchange replaces the half-unit edge by three half-unit edges along the longer cycle. This completes the construction with exactly one extra edge. The lower bound proves optimality.

When the extra edge is necessary even the shortest possible cycle at optimal cost is determined. Put $E_f=V-c+1$. The construction above gives cycle length $2(E_f-N)$. In any optimum with this cost there is a single cycle. Leaf pruning shows every off-cycle edge has at least one unit. The two cycle edges incident at each cycle vertex sum to at least one unit since the residual margin is integral. For cycle length $L$ this gives $N\ge E_f-L/2$, proving sharpness.

The forest method is classical in transportation theory. See [De Loera and Kim, Section 2](https://arxiv.org/abs/1307.0124). The counting argument here is self-contained. No priority claim is made.

## What a reader can actually name

Different feasible tables can implement different dictionaries. To find the labels both people could name correctly **with a single rule valid across every feasible table**, take the union of their support graphs. Include an edge if any table within the cap can realize it. Count components of that union. Necessity follows by propagating identical answers along every possible edge. Sufficiency follows by mapping each identifiable local type to its component in the union. This is the [common-function proof](Draft-R521/Shared.md) with the order of the quantifiers made explicit.

For two equally frequent types and cap two the union is connected. Every feasible world carries a bit and the archives alone cannot translate that bit. One correctly matched pair of **known types** fixes the dictionary. More generally, if both readers have $n$ equally frequent distinct types with cap $n$, every permutation is possible. After $`k<n`$ distinct type matches exactly $(n-k)!$ permutations remain. So $n-1$ distinct matches are necessary and sufficient for full translation. A single raw noisy trial need not identify either type. At the opposite extreme, when all $n$ frequencies are distinct and shared by the two lists, the same tight cap forces matching by frequency without any matched run.

This is an exact benchmark. A count in a finite archive is not a known probability or a justified value of $N$. Never substitute the experimental sample size for the common denominator. The claims also depend on an externally justified capacity bound and on the absence of forbidden physical pairings. The model does not explain where those constraints came from.
