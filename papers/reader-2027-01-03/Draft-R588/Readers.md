# Exactly which comparisons are sufficient?

**Bounded Observer R588 · Parity version of the [identification theorem](Law.md)**  
[Lean criterion](Readers.lean) · [Axiom log](Readers-log.txt) · [Exhaustive checks](readers.py) · [Results](readers.txt)

A parity reader asks whether the number of ones in a chosen subset is odd. It does not resolve the individual answers. Write a subset as a binary vector $m$. Its output bit is $q_m(x)=m\cdot x\bmod2$. The available masks are assumed to distinguish individual strings. One convenient way to guarantee this is to include the $n$ individual readings.

**Criterion.** A family identifies every generator up to the freedoms of [Law](Law.md) if and only if, for any two nonzero changes $u,v$, there is a mask $m$ odd on **both** changes. Necessity here quantifies over all generators, including ones with separate sectors.

### Proof

If the pair signatures of $`\{a,b\}`$ and $`\{c,d\}`$ agree and $a$ differs from both $c$ and $d$, take $u=a+c$ and $v=a+d$ with addition modulo two. A mask odd on both would make $q(c)$ and $q(d)$ equal and opposite to $q(a)$. The ordinary integer sums cannot match. Thus $a=c$ or $a=d$, and separation of individual strings forces equality of the unordered pairs.

If the intersection condition fails, some nonzero $u,v$ have disjoint sets of readers responding to them. They are distinct by separation. The pairs $`\{0,u+v\}`$ and $`\{u,v\}`$ have equal signatures since there is never a double one. The abstract equivalence, including the case of repeated members of a pair, is [machine checked](Readers.lean). The physical reconstruction argument is written.

### The cost of a reader

Every target pair $`\{x,x+d\}`$ can be isolated by measuring only masks even on $d$. To see this, a third string $x+z$ in the same answer space would have $z\ne0,d$, and any mask odd on $z$ would have to be odd on $d$. No mask could be odd on both $z$ and $z+d$. Thus condition 1 in Law is strong enough to supply the actual two-string projector. One can choose $n-1$ independent even masks. Subtract the experiment adding one more mask odd on $d$ and forgetting its answer. This gives the off-diagonal filter of Law in two settings per insertion.

All singleton and all pair comparisons suffice. If changes have a bit in common, that bit works. For disjoint changes choose a bit from each and measure their parity. Conversely with only masks of size one or two, every pair mask is required for a universal guarantee, by testing changes confined to the separate singleton bits. The number of distinct pair instruments is $n(n-1)/2$.

With larger masks the number of settings in the catalogue can be linear. Start with the $n$ bit readers. The number of unordered pairs of nonempty disjoint changes is $(3^n-2^{n+1}+1)/2$. Each independent random mask misses a given pair with probability $3/4$. The union bound proves existence when the pair count times $(3/4)^k$ is below one for $k$ additional masks. For example $4n$ additional masks suffice. Conversely for each nonzero change the masks odd on it must span the whole binary space, requiring at least $n$. Averaging over nonzero changes shows that the number of distinct nonzero masks is at least $2n(1-2^{-n})$. These simple bounds are not intended as optimal. The combinatorial condition is precisely that of an intersecting binary linear code on the reader outputs. See [Borello, Schmid and Scotti](https://arxiv.org/abs/2406.04034) for the established theory. A small catalogue does not imply few schedules, short physical range or low sample cost.

| Bits | Minimum total masks for all generators | One example with binary masks written as integers |
|---:|---:|---|
| 1 | 1 | 1 |
| 2 | 3 | 1, 2, 3 |
| 3 | 6 | 1, 2, 4, 3, 5, 6 |
| 4 | 9 | 1, 2, 4, 8, 3, 5, 10, 12, 15 |

The [enumeration](readers.py) can assume singleton masks because any spanning family contains a basis which can be sent to the singleton basis by a change of binary coordinates. It checks the criterion against all 2,048 families containing the four individual readings, of which 851 work. It also checks 10,795 two-string projectors for example families through seven bits.

### What changes with connectivity

The four-corner obstruction proves necessity over arbitrary motion. With exactly two bits and only individual measurements, even the connected case fails, as [one sharp experiment](Experiment.md) shows. If the reader family splits into a direct sum on separate binary coordinate groups, the same argument works by reflecting one group's independent motion and taking connected motion in every group.

For a general colliding family, assuming a connected configuration graph may supply extra information. Even if no reader sees two particular changes together, other active coordinates can relay their comparison, as [Chain](Chain.md) demonstrates in a constrained model. The necessity proof in Law does not cover every such connected-only promise.

There is still a **uniform stability obstruction**. Connect the otherwise isolated square to every other component by an arbitrarily small perturbation of norm $\epsilon$ that leaves the diagonal unchanged, in both laws. The two diagonal slope patterns remain separated even after a scalar shift or a common reflection. For every predetermined schedule with total wait at most $T$, replacing either original law by its perturbation changes final record probabilities in total variation by at most $T\epsilon$. This follows by integrating the unitary difference, then telescoping with contractive instruments retaining their classical outputs. Thus the two connected experiments are within $2T\epsilon$ of one another. Connectivity alone gives no uniform noise margin.

The assumptions are specific to measurements of parity as a single question. A later classical exclusive OR of two fully resolved readings does not have the same action on coherence.
