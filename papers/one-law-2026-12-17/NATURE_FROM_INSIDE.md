# Nature from inside

Draft for The Bounded Observer, 15 December 2026. Marks follow the programme: **[P]** proved or standard under stated premises, **[D]** derived and awaiting review, **[H]** open bet.

**Start with [`THE_ONE_LAW.md`](THE_ONE_LAW.md)**, the main paper. [`THE_CLOSED_KERNEL.md`](THE_CLOSED_KERNEL.md) is its long companion, and [`THE_CLOSED_LAW.md`](THE_CLOSED_LAW.md) is an earlier summary, including what failed. Later notes go beyond parts of sections 4 and 6 here.

**Shortest form, 15 December 2026:** [`THE_LAW.md`](THE_LAW.md) restates this definition as one law about closed loops. [`CAUSAL_ATLAS.md`](CAUSAL_ATLAS.md) replaces directedness by an exact test for when charts can merge.

## 1. The definition

Suppose everything that observes is bounded, and every observer is part of what is observed. There is then no place from which nature could be seen whole. The usual picture, a complete world "out there" that each observer samples, describes a view nobody has.

So define nature using only what such a universe contains:

> **Nature is the whole web of bounded records that agree wherever they overlap.**

It is an atlas with no master map behind it. The charts are the records. The law is the way the charts fit together.

Four flat assumptions are dropped:

| Flat assumption | From inside |
| --- | --- |
| There is an outside view | There are only records and their overlaps |
| Time runs behind everything | Time is a correlation between a clock and the rest |
| Law is written somewhere and then acts | Law is a pattern within the web |
| Local pictures add up to one global picture | Local agreement need not give a global picture |

## 2. Why this closes

**Closure on directed webs [P].** Take finite quantum records in which any two fit inside some larger possible finite record. Give each region $A$ a state $\rho_A$, with $`\rho_A=\mathrm{Tr}_{B\setminus A}\rho_B`$ whenever $A\subset B$. This family determines exactly one state $\omega$ of the whole, and every such state arises this way.

*Proof.* Set $`\omega(X)=\mathrm{Tr}\,\rho_AX`$ for $X$ in region $A$. Compatibility makes this independent of the region used. It is positive, normalized and bounded by $\lVert X\rVert$, so it extends uniquely by continuity to the completed algebra. Restriction gives the converse. $\square$

Nothing readable is left over once all the records are given. In the language of capstone Theorem 2, the fibre over the complete web is a single point.

**Where directedness matters [P].** "Directed" means that any two charts fit inside a larger one. Without it, exact agreement on overlaps guarantees neither that a whole exists nor that it is unique.

- *No whole.* Give each pair among three qubits the record $|\Phi^+\rangle\langle\Phi^+|$. All single-qubit overlaps agree at $I/2$. But for any three-qubit state the three pairwise fidelities sum to at most $2$, and these records need $3$.
- *More than one whole.* $|{\rm GHZ}\rangle\langle{\rm GHZ}|$ and $\tfrac12(|000\rangle\langle000|+|111\rangle\langle111|)$ give identical records on every pair, yet differ by $1$ on $X\otimes X\otimes X$.

So if some charts can never share a larger chart, they need not assemble into one state $\omega$. Extended Wigner's friend scenarios (section 5) may be of this kind.

**The law is inside [D].** My earlier note listed the dynamics, initial state and clock as separate additions. From inside, one static state can carry all three. Take

$$|\Psi\rangle=\frac1{\sqrt N}\sum_{t=0}^{N-1}|t\rangle_{\rm clock}\otimes(U^t\otimes I)|\Phi\rangle,$$

with $N\ge2$ and $|\Phi\rangle$ a maximally entangled pair of system and reference. A constraint $K$ annihilates $|\Psi\rangle$, so the whole does not evolve. The part correlated with clock reading $1$ is $(U\otimes I)|\Phi\rangle$, which determines $U$ up to phase. An inside observer finds time and a law in a whole that has neither running behind it.

*Caveat.* The bare vector $|\Psi\rangle$ carries no dynamics. The law $U$ belongs to the vector together with a split into clock, system and reference, and the known pair $|\Phi\rangle$ at $t=0$. The constraint $K$ also contains the step rule. So the law is inside the web of charts, not inside a vector considered without them. What selects the split is open.

**No part holds the whole state [P].** Let $A$ be a part with a nontrivial remainder $B$. For any record $\rho_A$, every choice of $\sigma_B$ gives a compatible whole $\rho_A\otimes\sigma_B$. The web is complete, but no observer possesses it.

**Whether a part can hold the whole law is open [H].** The result above concerns the state, not the law. In the clock model a finite record of $t=0$ and $t=1$ is enough to recover $U$. A compact law for nature might therefore be knowable from inside, even though its full state is not.

Together: **nature is closed as a directed web and open to every observer within it.** No inside record can contain nature's complete state. This does not show that a complete *law* is out of reach. An earlier draft said the framework predicts that every theory must stay incomplete; that was too strong and is withdrawn.

## 3. Does our universe look like this?

The definition would be empty if an outside view could always be added back. Whether it can is testable.

Two observers each choose one of two readings. This gives four joint records, which agree exactly wherever they overlap. If one hidden master table held all the answers, a certain combination $S$ of the records could not exceed $2$.

| Universe | Overlaps agree? | Largest $S$ |
| --- | --- | --- |
| Bounded records with a master table | Yes | $2$ |
| Quantum records | Yes | $2\sqrt2\approx2.83$ |
| Other consistent bounded records | Yes | $4$ |

The table compares fixed sets of records that agree on overlaps without signalling. It says nothing about dynamics or about how charts come to overlap.

Bell experiments find $S>2$. Given locality and free choice of readings, **our records agree locally and cannot all be read from one master table.** This is the strongest evidence for the inside view. It is evidence for quantum theory generally, and does not single out this framework.

The table also shows where the closure stops writing itself. All three universes are bounded and consistent. Boundedness permits nature to have no master map, but does not force it, and does not explain why the value is $2\sqrt2$ rather than $2$ or $4$. H1–H3 and complex composition supply that. The deepest open question is therefore:

> **Why those premises? What about being an inside observer makes records complex and quantum, rather than classical or super-quantum?**

[`WHY_QUANTUM.md`](WHY_QUANTUM.md) takes this up. It derives the quantum form from four inside-observer principles, chiefly that nature contains no ignorance it could not itself resolve. Boundedness alone does not imply those principles, so the question moves to whether they hold.

## 4. What more it explains

| Puzzle | Reading from inside | Status |
| --- | --- | --- |
| Why is there uncertainty if the whole is definite? | A part of a pure entangled whole is itself mixed | [P] |
| Why does time seem to flow? | Records correlate with clocks inside a static whole | [P] in the model, [H] for nature |
| Why do we share one world? | Many records hold copies of the same facts and agree on them | [H], with standard models behind it |
| Why can no one know everything? | No part can record the state of the whole | [P] for the state; whether the law is knowable is open |
| What is a horizon? | The edge of one observer's chart, which another chart can cross | Standard relativity |
| What is a singularity? | A place where an observer's record ends, not an object seen there | [H], the inside form of SIH |

The last row needs care. A horizon disappears in better coordinates. A curvature singularity does not, so calling it a chart edge does not remove it. General relativity already defines singularities by paths that end. SIH must say what the neighbouring records show there.

**Why it matters.** Measurement, time, shared reality and the limits of knowledge usually get separate explanations. Here they are read through one change: removing the outside view. The gain is fewer assumptions, not yet a new number.

## 5. How it could be wrong

"Not proved wrong" counts for something only when a test could have gone the other way. A framework that can wrap around any result explains none of them. These results would hurt this one:

1. **Overlapping records disagree.** One observer's choice of reading changes a distant observer's statistics, which would be usable for signalling.
2. **A master table is recovered.** An experiment finds hidden values that predict individual quantum outcomes.
3. **Facts become absolute at some size.** Systems above some scale stop showing interference for a reason beyond ordinary environmental effects, as objective-collapse theories propose.

The third is the live bet. If observers are ordinary parts of nature, a large enough isolated observer should still show interference to another observer, and the two may not share one absolute list of events. Extended "Wigner's friend" experiments address this. The bet is shared with other relational views of quantum theory.

## 6. What is borrowed and what remains

Close relatives include Rovelli's relational quantum mechanics, [Page and Wootters](https://doi.org/10.1103/PhysRevD.27.2885) on time from correlations, Wheeler's participatory universe, Zurek on shared records, [Breuer](https://cambridge.org/core/journals/philosophy-of-science/article/abs/impossibility-of-accurate-state-selfmeasurements/80B368D210379DA587D41603B551B95D) on the impossibility of complete self-measurement, and [Abramsky and Brandenburger](https://arxiv.org/abs/1102.0264) on local records without a global section. Those without a link are named from memory. Section 17 of [`THE_ONE_LAW.md`](THE_ONE_LAW.md) has the full list of credits. The contribution to claim is the synthesis around bounded records, not the separate parts.

Still missing:

- a reason the four principles in `WHY_QUANTUM.md` hold, since boundedness alone does not imply them ([`THE_ONE_LAW.md`](THE_ONE_LAW.md) now puts one law in their place, with two bets beside it, and that law is a bet too);
- dynamical spacetime, since the closure theorem covers finite quantum records ([`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 9, reaches Einstein's equation from three bets, by a way that is partly on paper);
- the observed values in our web, which are measured and not derived;
- a prediction that differs from standard physics. The one proposed in [`PREDICTION.md`](PREDICTION.md) was downgraded, because it needs a stronger premise than the inside view supports. `GEOMETRY_FROM_INSIDE.md` gives a testable one, that gravity can entangle masses, but most quantum-gravity approaches share it.

The closure theorem also assumes that any two records fit in some larger *possible* record. That is a trace of the outside view, and `WHY_QUANTUM.md` makes a closely related one in I3. [`LOCAL_CHARTS.md`](LOCAL_CHARTS.md) removes it by fixing the whole through relays between overlapping charts. [`GEOMETRY_FROM_INSIDE.md`](GEOMETRY_FROM_INSIDE.md) then shows that the law, not the state alone, can determine which charts overlap. [`WHY_SPACE.md`](WHY_SPACE.md) shows that bounded records force some others to be far away. Counted by relays, the web leans toward hyperbolic rather than flat growth. [`WHY_SPACETIME.md`](WHY_SPACETIME.md) takes up why space is smooth and three-dimensional.

## 7. Checks

[`check_inside.py`](check_inside.py) confirms the static state, recovery of the law from it, the values $2$, $2\sqrt2$ and $4$ with matching overlaps, and both failures without directedness. The proofs have not been independently reviewed.
