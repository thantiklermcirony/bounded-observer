# Why content and edge share one total

Draft for The Bounded Observer, 15 December 2026. Marks: **[Lean]** checked by the Lean proof assistant, **[P]** proved under stated premises, **[D]** derived and awaiting review, **[H]** open bet, **[F]** proposed and ruled out.

**Added 16 December 2026.** This note still takes a formula for the ball from fields on smooth spacetime. It is no longer needed. [`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 9, reaches Einstein's equation from what an inside observer has in hand: a count of doubt, echoes and a clock. This is told to first order, beside a world at rest, and without $\Lambda$. The last step is checked by machine **[Lean]** (`gravity_from_steps`). It asks three things, at every place and for everyone who moves. The count and the echoes agree about the edge of a small ball. What its clock reads fits one table. And an empty ball is as unsure as its room allows. The way there from three bets is partly on paper. The same section answers a question left open below, *why equal volume?* Only then it does not matter how a ball was drawn, and only then an account can be kept by echoes **[Lean]** (`the_rule_does_not_matter_iff`, `the_account_is_kept_iff`). The rate $2\pi$, which E3 below takes from fields on smooth spacetime, comes out there as well. That is for a cut on one ray of light with a mirror, as in Theorem 16, if steps along the ray turn one way only and lead inward **[Lean]** (`inward_iff_two_pi`). And the account no longer has to be put in. At the same room, add up the doubt inside a small ball and the doubt at its edge. The sum is at a peak exactly if, to first order, content adds to the one what it takes from the other **[Lean]** (`empty_iff_balance`). That empty balls are at such a peak is part of a bet.

## 1. Result

[`WHY_GRAVITY.md`](WHY_GRAVITY.md) assumed that a region's content and its edge share one fixed total, so that more of one means less of the other. It listed this apart from the premise that content looks thermal. The two turn out to be one.

> **Content costs edge because no outside clock keeps a separate account.**

| Claim | Verdict |
| --- | --- |
| In a chart with no record, cost plus room is the same for every content | **[P]** |
| So the fixed total is a separate premise from thermal content | No. Given rule 1, each gives the other **[P]**, for a large edge |
| Closed loops alone supply it | Fails: the simplest web has no gravity **[F]** |
| It follows from there being no outside clock | **[D]**, if that holds region by region **[H]** |
| Area measured by steps is the same as information on the edge | Assumed here. Reduced to the equivalence principle in [`ONE_AREA.md`](ONE_AREA.md) |

## 2. The total is fixed by having no record [P]

**Theorem 1.** In a chart of capacity $n$ with no record, let content $i$ have chance $p_i$ and cost $K_i=-\log p_i$. Let $R_i$ be the number of alternatives left for everything else. Then for every content

$$K_i+\log R_i=\log n .$$

*Proof.* With no record the expectation is $W/n$ (rule 1). So $p_i=W(P_i)/n=R_i/n$. $\square$

It is the theorem of section 2 of `WHY_GRAVITY.md`, read the other way. **A fixed total is what having no preference looks like.** With a preferred state it fails: in the check the sum varied by 2.4.

But the theorem can hold emptily. If every content leaves the same room, every $K_i$ is the same and content costs nothing extra. So the real question is why contents should leave *different* amounts of room.

## 3. The simplest web has no gravity [F]

Take the closed-loop web of [`WHY_AREA.md`](WHY_AREA.md) and put a charge inside a region. The edge must match it, as the field lines from a charge must cross any surface around it. I had hoped this matching would use up room.

It does not. With relays that permute three things and five edge links, the edge has 1296 arrangements with no charge, 1296 with one kind and 2592 with the other. The larger number only reflects that this charge has two states, with 1296 for each. No content lowers it.

> **Bounded records, closed loops and an area rule are together not enough for gravity.**

`WHY_AREA.md` suspected as much. Something must make content and edge draw on the same account.

## 4. No outside clock [D]

[`NATURE_FROM_INSIDE.md`](NATURE_FROM_INSIDE.md) holds that the whole does not evolve, because there is no clock outside it. Time is a comparison between parts. In quantum terms, whatever drives the clocks of all the parts must add up to one fixed value:

$$Q_{\rm content}+Q_{\rm edge}=\text{constant}.$$

This is a shared account. If content takes more, the edge has less.

**Theorem 2 [P].** Let the edge have $e^{s(Q)}$ alternatives at account value $Q$, and let the joint total be fixed at $E$ with no further record. Then content with value $q$ is found with chance proportional to

```math
e^{\,s(E-q)}\approx e^{\,s(E)-\beta q},\qquad\beta=s'(E).
```

*Proof.* Theorem 1 gives $p\propto R=e^{s(E-q)}$. Expand for $q$ small compared with $E$. $\square$

So a shared account makes content look **thermal**, with the edge as its heat bath. This is ordinary statistical mechanics. [Popescu, Short and Winter](https://arxiv.org/abs/quant-ph/0511225) showed that it needs no ignorance: almost any *pure* whole under a fixed total gives its small parts this form. That fits I1 exactly.

In the check, the departure from thermal fell from 2.7 to 0.002 as the edge grew from 100 to 100,000 cells.

**The two premises are therefore one.** Going forward, a shared account gives thermal content. Going back, thermal content with no record gives room falling as $e^{-K}$, which is the fixed total. The old premises E2 (second half) and E3 (first half) can be replaced by

> **O. No outside clock, region by region.** The clock rates of a region's content and of its edge add up to a fixed value.

## 5. How strong is premise O?

**For nature as a whole** it is close to the definition. Nothing is outside to keep time.

**For a region** it is a further claim **[H]**. The rest of nature could serve as a clock for it. What supports O is that content and its surroundings are only ever compared *across the edge*, so the edge must register any difference. That is a reason and not a proof.

**It is close to gravity already.** In general relativity, O is one of Einstein's own constraint equations, read at the edge. [Chandrasekaran, Longo, Penington and Witten](https://arxiv.org/abs/2206.10780) impose it to find a state of greatest entropy in de Sitter space, and [Jensen, Sorce and Speranza](https://arxiv.org/abs/2306.01837) do so for general regions. So I have not derived gravity from something unrelated to it. What has been gained is that the premise can be *stated from inside*, with no mention of geometry: **there is no outside clock**.

## 6. What this does to the strength of gravity

[`AREA_WITH_ECHOES.md`](AREA_WITH_ECHOES.md) worried that contents might change the information per edge observer, and so change $G$. Here is another reading.

Compare the same set of observers with different contents. The number on the edge does not change. Content must then lower the information that *each* one carries. If **area is edge information**, that change is not a change in $G$. It is the shrinking of area, which is what curvature means in step (1). $G$ then only converts units.

This removes the worry at a price, which is the premise now doing the most work:

> **A. One area [H].** The area found by adding up steps and echoes equals the information on the edge, in fixed units.

If A failed, gravity's strength would vary with contents. That is tightly tested, and no variation is known.

**Equal volume.** Jacobson's argument compares regions at equal volume, for reasons that are hard to see from inside. Here that could mean *the same observers*. Counting observers as volume is the idea behind causal set theory. I have not shown that the two agree **[H]**.

**Tested.** [`ONE_AREA.md`](ONE_AREA.md) shows that in a web alike in every place and direction, counting the links an edge cuts does measure its area. What is left of A is weaker: contents must not change how links are spread among the steps, which is the equivalence principle. On that reading the paragraph above is the wrong way round. Each link carries the same, and *fewer are cut*.

## 7. The gravity argument, restated

| Was | Now |
| --- | --- |
| E2: area rule | [`WHY_AREA.md`](WHY_AREA.md) and `AREA_WITH_ECHOES.md`, given local weights |
| E2: shared fixed total, and E3: content looks thermal | **O**, no outside clock for each region |
| E3: the ball formula and its rate, $2\pi$ | Still taken from fields on smooth spacetime |
| E4: every small ball, every motion, equal volume | Still assumed |
| Not stated | **A**, steps and edge information measure the same area. Now **A′**, in [`ONE_AREA.md`](ONE_AREA.md) |

**Net count.** Two premises became one, and one that had been hidden is now written down. The argument is clearer. It is not much shorter.

**Where it bends.** The thermal form holds while content is small compared with the edge. Beyond that costs stop adding. In the check, two contents together cost 15% more than separately for a small edge, and 0.15% more for one a hundred times larger. The amount depends on the toy edge chosen, so this is not yet a prediction about strong gravity.

**How it loses.** Content that leaves no trace at all on a region's edge: something with energy that does not gravitate. Standard gravity would fail too.

## 8. Credit and checks

Theorem 2 is the textbook step from a fixed total to a thermal part. The static whole goes back to Page and Wootters. References were checked by abstract. I have not established whether anyone has said before that Jacobson's two premises are one, seen from inside. The last paper above comes close to it.

[`check_total.py`](check_total.py) tests Theorem 1, the web without gravity, the approach to thermal form, the count of cost and room, separate accounts and how costs add. The edges with energy cells are toys. Nothing here has had independent review.
