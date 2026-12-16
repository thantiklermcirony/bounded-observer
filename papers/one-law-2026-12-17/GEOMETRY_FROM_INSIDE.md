# Which charts overlap? Geometry from inside

Draft for The Bounded Observer, 15 December 2026. Marks: **[P]** proved under stated premises, **[D]** derived and awaiting review, **[H]** open bet.

**Added 16 December 2026.** Working note. Some premises used here have been replaced since: see sections 2 and 9 of [`THE_ONE_LAW.md`](THE_ONE_LAW.md).

## 1. Result

[`LOCAL_CHARTS.md`](LOCAL_CHARTS.md) asked whether the state of the web can decide which charts overlap.

1. **The state alone cannot [P].** No rule can read even one chart out of it.
2. **Law can [D].** Two charts are neighbours when acting in one can affect the other. From that alone, distances can be recovered with no space put in.
3. **The overlaps can then depend on the state and change with it [D].** This is geometry as part of nature, not a stage for it.
4. **This gives a testable prediction [H]:** gravity must be able to entangle two masses.

In one line: **distance is how many relays it takes for one record to matter to another.**

This is not a theory of gravity. Einstein's equations are not derived.

## 2. The state alone cannot [P]

Let the whole be a finite quantum system $`\mathrm{Herm}_N(\mathbb C)`$ with state $\omega$. Call a rule *fair* if it uses only the algebra and the state, so that relabelling both relabels its answer in the same way.

**Theorem 1.** No fair rule picks out a proper quantum chart: a copy of the $k\times k$ matrices, $`1<k<N`$, sharing the unit of the whole.

*Proof.* Choose a basis in which $\omega$ is diagonal. Every diagonal unitary $T$ leaves $\omega$ unchanged, so a fair rule must return the same chart after conjugation by $T$. A subalgebra unchanged by all diagonal unitaries is spanned by diagonal elements and by matrix units $e_{ij}$. If it contains some $e_{ij}$ with $i\ne j$, it contains $e_{ij}e_{ij}^\dagger=e_{ii}$, which has rank one. But every nonzero projection in a chart of size $`k<N`$ has rank at least $N/k>1$. So the chart contains no such $e_{ij}$. It is then diagonal and commutative, which forces $k=1$. $\square$

This closes the route I suggested earlier. The natural flow of a state (Connes and Rovelli) is built from $\omega$ alone, so here it has the same symmetry and cannot help by itself. Other structure must be supplied.

The inside meaning is fair enough: a frozen whole, with nothing acting on anything, has no places in it.

## 3. Law can [D]

H3 says that readings also act. So use action. Let $H$ generate the law, and let $A_i$ be the charts of individual observers.

**Definition.** Charts $A_i$ and $A_j$ are *linked* when $[[H,a],b]\ne0$ for some $a\in A_i$, $b\in A_j$. That means acting in one is felt directly in the other. Their *distance* is the smallest number of links in a relay joining them.

This is symmetric when the charts commute, by the Jacobi identity, and it satisfies the triangle inequality because relays can be joined end to end. It is therefore a true distance on any connected web.

**Test.** Six qubits were arranged in a hidden $2\times3$ grid with random couplings, and the whole was scrambled by a random rotation. From $H$ and the six scrambled charts, all 7 links and no false ones were found, and every distance matched the grid.

**What if the charts are not given?** Cotler, Penington and Ranard argue that a law's energy spectrum alone almost always fixes its local parts, *when such parts exist* ([arXiv:1702.06142](https://arxiv.org/abs/1702.06142)). So law can in principle supply the charts as well as their overlaps.

**What law does not explain.** A law drawn at random links everything to everything at once. It has no near and far. Space exists only for special laws, and why ours is special is open.

## 4. Overlap that changes [D]

Let a switch record decide which neighbour $A$ talks to:

$$H=P_0\otimes X_AX_B+P_1\otimes X_AX_C+\tfrac12X_{\rm switch}.$$

The law is fixed. Measure the strength of each link in the current state.

| Moment | $A$–$`B`$ | $A$–$`C`$ |
| --- | ---: | ---: |
| Start | 16.0 | 0.0 |
| Later | 7.8 | 8.2 |

Which charts are neighbours is now a fact *inside* nature, carried by a record and changing with it. If the switch is in a superposition, so is the neighbourhood. This is a toy model. It shows that dynamical overlap is consistent in this framework, not that gravity works this way.

## 5. The prediction [H]

**Premises.** (a) Nature has no permanent labels (`LOCAL_CHARTS.md`, section 4). (b) The arrangement of charts is itself a record in nature. (c) Gravity is that arrangement.

A classical gravitational field, even a changing or random one, commutes with everything. It is a permanent label. So (a) to (c) exclude it:

> **Gravity is not classical. Two masses that interact only through gravity can become entangled.**

**The size.** The premises do not give a number. Adding ordinary Newtonian gravity acting separately on each branch does. Take two masses of $10^{-14}$ kg, centred $`450\ \mu`$m apart, each in two places $`250\ \mu`$m apart, for $2.5$ s. The relative phase is $0.31$ radians and the ideal concurrence, a measure of entanglement from 0 to 1, is $0.16$. If the same geometry is recorded classically, it is zero. Real experiments must also beat noise and other forces, which these figures ignore.

**How it loses.** A clean experiment that should see this entanglement finds none. Or gravity is shown to cause the extra randomness that classical-gravity theories require ([Oppenheim](https://arxiv.org/abs/1811.03116)). Either result would break premise (a), (b) or (c), and with it this account of geometry.

**How strong is this?**

- It is **not unique**. Most approaches to quantum gravity expect the same. The experiment was proposed by [Bose and others](https://arxiv.org/abs/1707.06050) and [Marletto and Vedral](https://arxiv.org/abs/1707.06036).
- It is **not settled**. I found no completed experiment. Whether seeing entanglement would strictly rule out classical gravity is also disputed ([one critique](https://arxiv.org/abs/2511.02683)).
- It is **risky for the programme**, which is what makes it worth stating. Serious theories say the opposite.

A positive result would support quantum gravity in general. It would not confirm this framework in particular.

## 6. Where the programme now stands

| Question | Answer |
| --- | --- |
| What is nature? | The whole reached by relays between bounded records |
| Why quantum? | I1, I2 and H3 in each chart [D] |
| What is distance? | Here, the number of relays for one record to affect another [D]. In [`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 9, a length is half the time that an echo takes |
| Can geometry change? | Yes, when overlap is carried by a record [D] |
| Why is our law local? | **Open** |
| Why three dimensions, and why Einstein's equations? | **Open** in this note. Since then derived from three bets, by a way that is partly on paper ([`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 9) |
| A prediction only this framework makes? | **None yet** |

The next problem is the first open one. A natural guess is that locality is what lets bounded observers exist at all: under a law that links everything, no record stays a record long enough to be one. If that could be proved, *space would be a condition of there being observers*. That is a conjecture, not a result.

**Update, 15 December 2026.** [`WHY_SPACE.md`](WHY_SPACE.md) tests this guess. As worded it is false: some laws that link everything still keep records. A corrected version holds. Bounded records can hear only a few others clearly, so in an unbounded web some must be far away.

## 7. Credit and checks

Related work includes [Carroll and Singh](https://arxiv.org/abs/2005.12938) on finding subsystems from a law, [Cao, Carroll and Michalakis](https://arxiv.org/abs/1606.08444) on geometry from entanglement once parts are given, and [Witten](https://arxiv.org/abs/2303.02837) on replacing regions by what an observer can measure along a worldline. These and the papers above were checked by abstract only. Theorem 1 is elementary and is probably known in some form.

[`check_overlap.py`](check_overlap.py) checks the symmetry argument in an example, recovery of the hidden grid, the failure for a random law, the changing overlap and the two-mass figures. Nothing here has had independent review.
