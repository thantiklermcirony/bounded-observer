# R370 · How many jointly checked answers force a point?

[Lean proof](Patterns.lean) · [Axiom report](Patterns-log.txt)

A fixed yes or no is assigned to every $r$-element subset of a finite universe of size $d$. A point satisfies a yes when it lies inside the set and a no when it lies outside. Assume $1\le r$, $2r\le d$, and **at least one yes**.

| Set size | Smallest number of answers that must be checked together |
|---|---|
| $r=1$ | 2 |
| $r\ge 2$ | 3 |

These are bounds on the size of each joint check. The hypothesis quantifies over **every** such group of queries. Repeated queries are allowed so the triple condition includes pairs. The conclusion is that one unique point satisfies the entire assignment.

## The key reduction

Take a yes set $S$. Give each of its points a distinct copy outside $S$. For any $D\subseteq S$, form $E(D)$ by retaining the points of $D$ and replacing the rest of $S$ by their copies. Every $E(D)$ still has size $r$. The only cover relation needed is

```math
E(D\cup\{i\})\subseteq E(D)\cup E(\{i\}).
```

If the left side receives yes, the two right-hand sets cannot both receive no. Such a triple would have no witness. Start with $E(S)=S$ and remove one point at a time. Since $E(\varnothing)$ misses $S$, a singleton lift $`E(\{i\})`$ must receive yes. Now $S$ and this lift intersect only at $i$. Checking those two yes answers with any further query forces its answer to agree with $i$.

## Why the bounds are sharp

For $r\ge2$, answer yes when a set contains at least two of three distinguished points. Each signed constraint contains at least two of the three, so any pair admits a witness. Lean constructs three yes sets with empty joint intersection for every allowed $d,r$. For $r=1$, a single yes already specifies a point. A pair check ties all remaining answers to it. Checking singleton answers individually would allow every singleton to receive yes.

The theorem assumes deterministic assignments and at least one yes. It does not infer a physical measurement procedure or a statistical sample count.

Run `lake env lean -j3 -DwarningAsError=true /absolute/path/to/Patterns.lean` in the pinned environment.
