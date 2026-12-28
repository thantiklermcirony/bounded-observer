# How many moments does a record require?

**R328 · Daniel John Murray · Mathematical study for review**

[Guide](README.md) · [Lean on words and dimension](Ledger.lean) · [Lean from the One Law](Return.lean) · [Calculations](phase.txt)

For six observations, 010101 needs two phases. A display of 000001 needs six. A display of 00000111 needs eight if all eight positions must be read correctly. That last answer includes the cost of keeping the new indication visible during a reversible evolution.

## Count the shifts that lead to a contradiction

Let a finite word $w_0,\ldots,w_{L-1}$ have least period $p$. This means $p$ is the least strictly positive shift matching every overlapping letter. The shift $L$ always qualifies. The length need not be a multiple of $p$.

Use one fixed unitary $U$, a launch support $S$ of dimension $r$ and the same projective readout at each duration. For every input in $S$ the correct symbol must occur with certainty. It suffices to check this for one mixed launch with support $S$. No intermediate measurements are presumed. A different, possibly disturbing instrument at each step can change the problem.

For every $`0<d<p`$ there is a witness $i$ with $w_i\ne w_{i+d}$. Thus $U^iS$ and $U^{i+d}S$ are orthogonal. Unitarity lets us translate both by any integer. In particular, **any $p$ consecutive translates are mutually orthogonal**. If a sector $C$ contains one such run it needs dimension at least $pr$. Conversely a cycle of length $p$ carrying $r$ spectator states and a readout of the corresponding letter realizes the whole word. [Ledger.lean](Ledger.lean) proves the word and dimension statements. [Hold](Hold.md) needs less structure in the special case of a single change.

The same argument works for any spacing $d$ with any witnessed conflict. In particular a succession of two or more strictly increasing ages, each repeated a positive number of times, has least period $L$. A proper prefix cannot equal the suffix of the same length. Otherwise monotonicity and periodicity would make the whole word constant.

## Enter the programme's original law

Use [the One Law](https://github.com/thantiklermcirony/bounded-observer/blob/dc9726d12532a99372050cae0b67f54ad4112e5e/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L107) for return weights $W$. It gives a finite matrix representation and an unnormalized trace. Write $`g(x,y)=\mathrm{Re}\,W(x^*y)`$. Its real Gram sums are nonnegative. The new [formal proof](Return.lean) derives this directly from the one-traveller instance. The full exchange law supplies the matrix interpretation and integer dimensions. The remaining assumptions about the clock, record and interventions enter explicitly.

Suppose the launch is marked by a projector $B$. Let $B_i=U^i B U^{-i}$ and $b=W(B)$ in the representation. Such a reversible tick and available questions have to be supplied. Orthogonality gives $g(B_i,B_j)=0$ for the conflicting shifts. For any $n$ such positions inside $C$, the squared length of $C-\sum B_i$ is $W(C)-nb\ge0$. This is an inequality on measured loops even if the linear combination is not itself a path in the original monoid.

Divide the word into groups, for example repeated displays of age $j$ and an accurate $j$-letter prefix. Let $C_j$ be the correct joint sector. Suppose $k_j$ unitary alternatives move $C_j$ to disjoint sectors within age $j$, including the identity case. For binary prefixes it suffices to be able to change each combination of source letters while preserving the displayed record. No tensor factorization is needed if these alternatives and their disjointness are available directly. Cyclicity gives identical weights to all alternatives. Therefore

$$
\sum_j k_j W(C_j)\le W(1),\qquad
W(B)\sum_j n_j k_j\le W(1).
$$

The theorem **observed_history** checks the second implication from a time-translation invariant overlap table, conflict witnesses, containment and the weighted sector budget. **alternative_symmetry** and **mismatch_budget** show how a verified family of alternatives supplies that budget. These are input conditions, not a proof that the operations exist. Taking $k_j=2^j$ gives the unrestricted-source case of [Source](Source.md).

If $W$ itself supplies a uniform stationary ensemble, a start selected by the tag has probability at most $1/\sum n_j k_j$. If we restrict the state space to valid histories only, the apparent cost can fall. In that restriction a source flip preserving a previously correct record can leave the physical space. One cannot retain the counting argument while deleting the alternatives that justify it.

## An extra step makes a testable prediction

Suppose the sector is exactly full, $W(C)=pb$. Keep the first $p$ translates in $C$ and test whether the next one remains in $C$. If it does, the two runs $B_0,\ldots,B_{p-1}$ and $B_1,\ldots,B_p$ each fill $C$. Their common interior cancels and $B_p=B_0$. The **tag** must return with certainty. A clock can still act by an arbitrary unitary $H$ on the contents of the tag after one cycle.

In the basis obtained by transporting $S$ around the clock, $U$ shifts the phase and applies $H$ at the wrap. The occupied sector is invariant. Its restricted trace vanishes away from multiples of $p$ and at $mp$ equals $`p\,\mathrm{tr}(H^m)`$. Each eigenvalue of $H$ gives all $p$ equally spaced roots on the clock. This conclusion permits different matter dynamics $H$. A prescribed spectral minimum would add a physical criterion.

**Failed shortcut.** A cycle one position longer fits every prescribed letter on the initial window and misses the return entirely. It violates the extra-step containment. Extra space can produce the same failure. In a self-dating record the old age sector is deliberately left when a new age starts. The extra-step test is essential.

## A noisy check in loop variables

Write $R_d=g(B_0,B_d)/b$, with $b>0$. Use a uniform launch on the tag for this probability interpretation. Let $\ell_i=1-g(C,B_i)/b$ and

$$
M_k=W(C)/b-p+2\sum_{i=k}^{k+p-1}\ell_i+2\sum_{d=1}^{p-1}(p-d)R_d .
$$

Expansion identifies $M_k$ with the squared length of $C-\sum_{i=k}^{k+p-1}B_i$, divided by $b$. Subtract the two residuals. The squared length of their difference is $2b(1-R_p)$ and is at most twice the sum of their squared lengths. Hence

$$
R_p\ge1-M_0-M_1.
$$

**return_bound** in Lean proves the common-interior Gram inequality directly from the law. **timed_return** gives the exact full-sector implication. If measured symbol errors are $e_i$, every conflict gives $R_d\le(\sqrt{e_i}+\sqrt{e_{i+d}})^2$. Split the overlap of the two transported launch isometries with the projector onto the first correct symbol and its complement. One factor in each term has normalized Hilbert–Schmidt norm at most the corresponding square-root error. The other is a contraction. Apply the triangle inequality. The lower bound may be vacuous for noisy data. Use simultaneous confidence bounds and account for imperfect tag preparation.

[Code](phase.py) checks all binary words of lengths one to twelve and ternary words of lengths one to eight, followed by matrix perturbations. The proof is for reversible unprobed ticks. For prior work on memory in repeated measurement sequences see [Vieira and Budroni](https://arxiv.org/abs/2104.02467). Our additional questions concern a surviving comparison sector, its accessible alternatives and a return after one further step. No priority claim is made.
