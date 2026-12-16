# The closed law

**The manuscript:** [`THE_CLOSED_KERNEL.md`](THE_CLOSED_KERNEL.md) sets this out as one paper, with the argument for why the theory ends where it does. [`PROGRAMME_MAP.md`](PROGRAMME_MAP.md) places every other paper. [`formal/`](formal/README.md) holds the Lean proofs. This page remains the fuller working record.

**One statement of the bounded-observer account of nature**

Draft for The Bounded Observer, 15 December 2026. Nothing here has had independent review.

**Added 16 December 2026.** Rules 1 to 3 below have turned out to be one law **[Lean]**. And two of the bets put a space in first: *steps add*, and a smooth spacetime with a formula for the ball. Both have been replaced, the first by *near enough, every place is almost empty*, the second by *nothing, not even room, can be won from what is empty by anyone who moves steadily, however many alike copies they take*, which has the form of the law ([`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 9).

Marks: **[Lean]** checked by the Lean proof assistant. **[P]** proved under stated premises. **[D]** derived, awaiting review. **[H]** a bet. Each line names the note that holds the argument.

---

## 1. The statement

> **Nature is the whole web of bounded records that agree wherever they overlap.**

No one stands outside it. An observer can only go out, return and compare. So everything that can be known is a value carried by a closed loop, and the law says what those values can be.

> 1. **No starting point.** A loop has the same value wherever it is entered, and no observer's place is special.
> 2. **No negative chances.** Loops can be combined with complex weights, and no combination has a chance below zero.
> 3. **Bounded.** A record of capacity $n$ cannot tell $n+1$ things fully apart.
> 4. **No outside ignorance.** Every record has a twin within nature that holds whatever it lacks.

In symbols, for loops $g,h$ with value $W$:

```math
W(gh)=W(hg),\qquad \sum_{i,j}\bar c_ic_jW(g_i^{*}g_j)\ge0,\qquad \sum_{\pi\in S_{n+1}}\mathrm{sgn}(\pi)\prod_{\text{cycles}}W=0 .
```

Here $`g^*`$ is the *echo* of $g$: the same links used from the other end. Going back is not always undoing. When it is, $`g^*=g^{-1}`$ ([`ECHOES.md`](ECHOES.md)).

The fourth rule concerns pairs of records: every state of a record is its share of a pure joint state with a twin.

**Why four.** [`THE_LAW.md`](THE_LAW.md) gave three. Those three also allow a wholly classical world. The twin rule excludes it. It was already in the programme as I1, and it was missing from the short form.

## 2. The three laws asked for

**A law of nature.** What is real is what survives the round trip.

**A law of us.** An observer is a record that loops pass through. Given the record $P$ I now hold, the chance of finding $Q$ is $W(PQ)/W(P)$. I put no further "state of the world" behind this. That is a reading and not a theorem.

**A law of the universe as we can ever know it.** The four rules fix the *form* of any knowable world. They do not fix *which* world. That is found by looking, and an observer in one such world could never compare notes with an observer in another.

## 3. What follows

### From the rules

| Result | Grade | Note |
| --- | --- | --- |
| Records are quantum, and capacities are whole numbers | [Lean] | [`THE_LAW.md`](THE_LAW.md) |
| A separate route to complex quantum records, from I1 to I4 | [D] | [`WHY_QUANTUM.md`](WHY_QUANTUM.md) |
| Chances follow Born's rule, under the premises named in [`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 2 | [Lean] | [`THE_LAW.md`](THE_LAW.md) |
| Any finite number of records in a joint chart, two or more, combine by the quantum tensor rule, if none disturbs another, each is undivided and has readings that do not commute, and the whole equals its overlaps. That records can be held together like this is a bet | [Lean], given the bet | [`THE_CLOSED_KERNEL.md`](THE_CLOSED_KERNEL.md), section 4.2 |
| The same from states and readings, with two added premises | [D] | [`COMPOSITES.md`](COMPOSITES.md) |
| A loop may exchange $i$ and $-i$: the Möbius loop | [D] | [`COMPOSITES.md`](COMPOSITES.md) |
| Separate charts can merge exactly when they never promise more than one joint chart could pay | [P] | [`CAUSAL_ATLAS.md`](CAUSAL_ATLAS.md) |
| In an unbounded web, some records are many relays away | [P] | [`WHY_SPACE.md`](WHY_SPACE.md) |
| Holding a record uses up exactly the capacity equal to its information | [P] | [`WHY_GRAVITY.md`](WHY_GRAVITY.md) |
| One law holds throughout the web, and can be learned from any place in it | [D] | [`WHY_ALIKE.md`](WHY_ALIKE.md) |

### With bets added

| Result | The bet | Note |
| --- | --- | --- |
| Light cones, and three dimensions of space | One universal smallest record carries direction between all observers | [`WHY_SPACETIME.md`](WHY_SPACETIME.md) |
| Places and distances | Steps add | [`WHY_SPACETIME.md`](WHY_SPACETIME.md) |
| Curvature has sharp values above the Planck length, for turns and tides | Frames of every size are shared facts once contents are allowed for, made of many records on an edge, with clocks | [`WHY_LOOPS_AGREE.md`](WHY_LOOPS_AGREE.md), [`WHY_SPEEDS_AGREE.md`](WHY_SPEEDS_AGREE.md) |
| What is not content sits on a region's edge | Each loop is weighed only by its own value. Proved for relays with finitely many values | [`WHY_AREA.md`](WHY_AREA.md), [`AREA_WITH_ECHOES.md`](AREA_WITH_ECHOES.md) |
| Curvature is the share of capacity in use. A constant energy of empty space cannot be told from the constant $\Lambda$ | The same bets as Einstein's equation, next line | [`WHY_CURVATURE_IS_SMALL.md`](WHY_CURVATURE_IS_SMALL.md) |
| Einstein's equation | In these notes: no outside clock, region by region. Contents do not change how links are spread among the steps, which is the equivalence principle. Smooth spacetime, with Jacobson's ball formula. Three sentences now stand in their place: one light for all, what is empty gives nothing, and near enough every place is almost empty, with four counts to name the places nearby. They give it to first order, partly on paper ([`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 9) | [`WHY_GRAVITY.md`](WHY_GRAVITY.md), [`ONE_ACCOUNT.md`](ONE_ACCOUNT.md), [`ONE_AREA.md`](ONE_AREA.md) |

## 4. Where it does not yet close

### Boosts and tides: the facts now fit, their smallness is not explained

The first version of this page reported a conflict between boosts and rule 2. It came from two mistakes of mine, now corrected.

- A record *carried* to moving observers and home again is only turned ([`BOOSTS_COME_HOME.md`](BOOSTS_COME_HOME.md)).
- Turns alone cannot tell motion from curvature. Speeds and tides appear in *echoes*, out and back along a link. Rule 2 had assumed that going back undoes going out. Without that assumption, boosts obey it ([`ECHOES.md`](ECHOES.md)).

So turning, speed and tidal curvature are all values of loops. What remains:

1. **Why curvature is small.** Records with a clock make turns and tides *sharp*. They do not make them *small* ([`WHY_SPEEDS_AGREE.md`](WHY_SPEEDS_AGREE.md)). Contents set the curvature if spacetime is smooth, and it is smooth if curvature is small. That circle is self-consistent but not closed. [`WHY_CURVATURE_IS_SMALL.md`](WHY_CURVATURE_IS_SMALL.md) narrows it: what is left is why contents are thin, what the largest capacity is, and why the beginning was free of strong tides.
2. **The contents favour a speed.** No web with finitely many observers in each region can treat all speeds alike. Whether that could leak into the laws is open.
3. **The area rule** now covers echoes and slightly open loops, if each loop is weighed only by its own value ([`AREA_WITH_ECHOES.md`](AREA_WITH_ECHOES.md)). The amount per unit area depends on how sharply speeds are known. Whether contents could change it, and with it the strength of gravity, is left open there. Most of the answer now follows from the bet that what is empty gives nothing: the amount is the same everywhere, as nearly as what is empty looks alike to all who move ([`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 9).

### Other open conflicts

- **A largest horizon.** The twin rule, as it stands on this page, needs a larger system for every system. A finite cosmic horizon denies this for any single observer. [`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 6, asks less: whatever a part does not know is held by a rest, and no record could say more about the two together, so they need no further twin.
- **A partly circular pair.** Smooth loops fill the edge with records, and records on the edge make loops sharp. The *limit* on the edge now stands alone ([`AREA_WITH_ECHOES.md`](AREA_WITH_ECHOES.md)). The *amount* on it does not.
- **Larger loops.** Checking only the smallest loops does not keep large ones in agreement ([`IS_SPACE_STABLE.md`](IS_SPACE_STABLE.md)).

### Not explained

Why records can be held together without disturbing each other. The values of forces, masses and constants. Why the arrow of time points as it does. Why one outcome happens and not another. The evenness of the early universe. The kinds of matter.

## 5. What was tried and failed

These matter as much as what stood.

| Claim | Why it failed |
| --- | --- |
| Boundedness alone gives quantum theory | Classical bounded worlds are consistent |
| A new force must accompany fermions | It assumed an outside view of disconnected regions |
| The state alone decides what is near | Every fair rule is blind to it |
| Observers require a local law | Records can last, deaf, under a law that links everything |
| Boundedness alone gives an area rule | A region can be filled slowly through a small door |
| Any web has one area | On a regular grid, the links cut depend on which way a surface faces |
| Closed loops and an area rule give gravity | In the simplest such web, content leaves the edge as much room as before |
| Smooth and scrambled webs are like ice and water | True for two-valued relays, not for turns |
| Checking makes loops agree, so space forms by itself | On average, checking changes nothing |
| Our space is a lucky patch of a scrambled web | Typical views there contain no short loops |
| Bounded records contradict exact relativity | It assumed that going back always undoes going out. In a finite whole they do clash, for another reason ([`BOOSTS_COME_HOME.md`](BOOSTS_COME_HOME.md), section 7) |
| Matching frames explains why space is nearly flat | It explains sharp values and not small ones. Read literally it would forbid the Earth's gravity |
| Turns alone reveal speed and gravity | Motion in flat spacetime and curvature at rest can turn records alike |

## 6. Predictions

Neither is unique to this programme. For the bets that stand now, see [`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 16.

1. **Gravity can entangle two masses.** It loses if a clean experiment that should see this finds none. ([`GEOMETRY_FROM_INSIDE.md`](GEOMETRY_FROM_INSIDE.md))
2. **Interferometers will find no length fluctuation of the $\sqrt{\ell_PL}$ kind.** It loses if such a signal is confirmed. ([`WHY_LOOPS_AGREE.md`](WHY_LOOPS_AGREE.md))

**There is no prediction that only this framework makes.** In tested situations it agrees with quantum theory by construction. For gravity it reaches Einstein's equation to first order, under the bets named in section 3. An earlier version hoped for such a prediction from a failure of relativity. That hope rested on a mistake and is withdrawn.

## 7. What is known, and what is offered

Most of the parts are known. They come from quantum reconstructions, lattice gauge theory, quantum gravity and probability, and each note gives credit. Most references were checked only by abstract or search summary.

What this programme offers is the *reading*: that these separate results are what nature must look like to observers who are inside it and bounded. I have not established that the reading is new. Its value now is as an organising idea with its weak points exposed, and not as a confirmed theory.

**So the profile README's sentence should stand for now:** the programme does not yet establish a complete theory of nature. What can be added is this. It now states exactly what its closed form is, which bets it rests on and where it does not yet close.

## 8. For a reviewer

Read in this order. An error in an early item undermines those after it.

1. `THE_LAW.md`, Theorem 1. Do the three rules give exactly webs of finite quantum records? This is now machine-checked for any number of observers: `web_rules_iff_quantum` in `formal/InsideKernel/Web.lean`. Please check that the statement means what it should.
2. `WHY_QUANTUM.md`, Steps 2 and 3.
3. `COMPOSITES.md`, Steps B and D.
4. `ECHOES.md`, Theorem 3, which generalizes item 1 and should be checked with it. Then `BOOSTS_COME_HOME.md`, sections 3 and 5.
5. `WHY_ALIKE.md`, section 4. Is the step from loops to whole webs sound?
6. `ONE_ACCOUNT.md`, sections 4 to 6, with `WHY_GRAVITY.md`, Step 1. Is "no outside clock" justified for a region? Then `ONE_AREA.md`, section 5. Is what remains really the equivalence principle?

Every `check_*.py` file runs alone and prints PASS or FAIL. The checks test examples and formulas. **They do not prove the theorems.** [`check_closed.py`](check_closed.py) covers the two points new to this page: that three rules allow a classical world, and that a boost would break rule 2 if going back had to undo going out.

The first, outside view of the question is in [`COMPLETION.md`](COMPLETION.md). The definition is developed in [`NATURE_FROM_INSIDE.md`](NATURE_FROM_INSIDE.md), and the steps between in [`LOCAL_CHARTS.md`](LOCAL_CHARTS.md), [`ONE_LOOP_OR_TWO.md`](ONE_LOOP_OR_TWO.md) and [`WHO_IS_NEXT_TO_WHOM.md`](WHO_IS_NEXT_TO_WHOM.md).
