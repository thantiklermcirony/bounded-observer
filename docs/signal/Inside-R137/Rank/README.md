[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R137/Rank/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Which reactions force the ratios?

**Daniel John Murray · R137 · Finite classification**

[Full search](../../../../papers/signal-2026-12-25/Inside-R137/Rank/all_shapes.py) · [Counts](../../../../papers/signal-2026-12-25/Inside-R137/Rank/all_shapes.txt) · [Pairing search and matrix routines](../../../../papers/signal-2026-12-25/Inside-R137/Rank/check.py) · [Replay](../../../../papers/signal-2026-12-25/Inside-R137/Rank/check.txt) · [Mechanics](../Law/README.md)

## What is being classified

A row $D\leftrightarrow F+G$ permits a reversible one-to-two reaction. Every additive record $q$ must obey $q_D=q_F+q_G$. A record can be an instrument reading, an inferred conserved quantity or simply a solution of the equations. The physical reading must be independently justified. A missing participant changes the equations.

A label's **profile** is its list of values across a basis of all solutions. Two identical profiles mean that no additive record on this roster tells those states apart. They can still have distinct internal labels. For the following classification we exclude such pairs. Changing basis preserves equality of profiles.

Assume the following local structure.

1. Seven labels occur. Four appear only as daughters in this set. The other three each appear as a parent. Each row has two different daughters. Count distinct rows without ordering the daughters.
2. At least one additive scalar is strictly positive on all seven labels. The profiles of all seven are distinct.
3. The reaction list admits an involution, a permutation whose square is the identity. It exchanges two parents, leaves the third fixed and swaps the four daughter-only labels in two pairs. This is a symmetry of which transformations are possible. No spatial geometry, frequency, particle mass or equality of the measured energies is specified.
4. At least five distinct rows occur in this closed list of participants.

**Result.** Up to relabelling there are exactly two possibilities, each with five rows. In the table a plus denotes two daughters.

| Reaction | Upper centre | Lower centre |
|---|---|---|
| First outer parent | $A=x+y$ | $A=x+y$ |
| Second outer parent | $C=z+w$ | $C=z+w$ |
| Central parent | $B=z+y$ | $B=x+w$ |
| Alternative I | $B=A+x$ | $A=B+w$ |
| Alternative II | $B=C+w$ | $C=B+x$ |

In both, reflection exchanges $A,C$ and the pairs $x,w$ and $y,z$. In real coordinates provided by the profiles of $x,w$, every possible solution has

$$
x=(1,0),\quad w=(0,1),\quad z=(2,0),\quad y=(0,2),\quad
A=(1,2),\quad C=(2,1).
$$

The central profile is $(2,2)$ or $(1,1)$. These assignments satisfy all five equations. In either network the equations force all other numbers once the two free readings on $x,w$ are given. In particular no additive offset for a parent survives on this closed list. The two directions and their ratios can be **recovered** by solving the rows. They were not used as search filters.

## Proof

Average a positive solution with its reflected copy. It stays positive and gives equal values to reflected partners. Each parent therefore sits strictly above each of its daughters in this auxiliary ordering. The exchanged parents $A,C$ cannot be daughters of each other. Also, distinct pairs for one parent cannot share one child. Subtraction would equate the profiles of the two remaining children.

**If $B$ is above the exchanged parents**, those parents can decay only into the four leaves. If one has two decays they use all four leaves once, and reflection gives the same for the other. The sum of all leaves is then both $2A$ and $2C$ for every record, contradicting separation. Thus there is only one decay for each. Five or more rows require three pairs for $B$, using all six other states. If the daughters of $A$ were a reflected pair then $C$ would have the same profile. Hence their two sets of daughters are disjoint.

Write $A=x+y,C=z+w$. Now pair the six lower labels.

* Pairing $A,C$ together would give $B=A+C$ and also $2B=A+C$ from the two remaining pairs. Positivity fails.
* Pairing both with children of $A$ leaves $z+w=C$ as another account for $B$, even though $B$ is above $C$. The other case is the same after exchange.
* Pairing each with a child of the other, for instance $A+z=C+x$, gives $y=w$. These children are inseparable.
* Each must therefore pair with one of its own children. Relabel those children $x,w$. This gives the upper centre.

**Otherwise**, $B$ can have at most two pairs of leaves. Each exchanged parent has at most two disjoint pairs from five available labels, and each must have exactly two to reach five rows. If they used just leaves they would again have the same profile. Thus each uses $B$ in one pair and two leaves in the other. This also excludes the case of equal auxiliary height.

Write $A=B+w$, $C=B+x$, with $x,w$ reflected. The other pair for $A$ cannot contain $w$ by separation. It cannot be the two other leaves paired together since reflection would give $C$ that same pair. Hence $A=x+y$, $C=w+z$ with $y,z$ reflected. Under the averaged positive reading $B$ has the same value as $y,z$. Its only possible pair is therefore $x+w$. This gives the lower centre in the table.

## Independent enumeration

The program enumerates topologically ordered parents, with leaves first. Within each parent it considers disjoint pairs. It checks involutions, separates all profiles by rational row reduction and tests strict positivity by elimination of linear inequalities. No tolerance enters. It then compares the survivors with the two full relabelling orbits.

| Distinct rows | Labelled candidates after disjointness and participation | Admissible | Upper | Lower |
|---:|---:|---:|---:|---:|
| 4 | 3,114 | 96 | — | — |
| 5 | 6,435 | 48 | 24 | 24 |
| 6 | 3,825 | 0 | 0 | 0 |
| 7 | 675 | 0 | 0 | 0 |

Multiple orderings count the same physical pattern more than once. These counts supply a check of the proof. They are not odds for any universe. The smaller [pairing search](../../../../papers/signal-2026-12-25/Inside-R137/Rank/check.txt) fixes disjoint primary decays and considers all 455 choices of three distinct binary channels for the top parent, including overlapping pairs. Exactly four survive positivity and separation. They are the four label versions of the upper case. Allowing identical daughters gives 56 survivors out of 1,330 in that search.

**Breaking the reflection input.** Let the symmetry fix $x,w$ and exchange $y,z$. Take $A=x+y,C=x+z,B=x+w=y+C=z+A$. This leaves three additive degrees of freedom. With equal readings 2 on $y,z$, the ratio $B/A$ can be $5/3$ or $9/7$. Five rows do not suffice without the stated structure.

Using the kernel of a collision matrix to identify extra invariants is established practice. See [discrete velocity models and conservation laws](https://www.aimsciences.org/article/doi/10.3934/krm.2010.3.35). Our specific roster proof is given here in full. Its priority has not been established. The classification is a written argument with exhaustive checks. The [Lean source](../../../../papers/signal-2026-12-25/Inside-R137/Law/Law.lean) covers the local algebra and its consequences.
