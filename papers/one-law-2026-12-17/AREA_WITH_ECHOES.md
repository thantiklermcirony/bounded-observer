# The area rule with echoes

Draft for The Bounded Observer, 15 December 2026. Marks: **[Lean]** checked by the Lean proof assistant, **[P]** proved under stated premises, **[D]** derived and awaiting review, **[H]** open bet, **[F]** proposed and ruled out.

**Added 16 December 2026.** This note speaks of a region and its area, as if a space were there already. From inside it is the other way round. Take a whole made of finitely many places, in which every part is as unsure as the rest. Where what parts share adds up, how unsure a part is can be counted on its edge, link by link **[Lean]** (`sharing_adds_iff_edge`; [`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 8). We read that count as the area.

## 1. Result

[`WHY_AREA.md`](WHY_AREA.md) proved that a region's shared records sit on its edge, for links that can be undone and loops that close exactly. [`ECHOES.md`](ECHOES.md) showed that observers in relative motion need more. This note repairs the rule, at the cost of one new premise.

> **A region shares with the rest only what its edge can tell, as long as no loop is weighed by anything but itself.**

| Claim | Verdict |
| --- | --- |
| The old proof covers relative motion | Fails **[F]** |
| With closed loops and local weights, shared information is exactly that of the edge | **[P]**, for links with finitely many values |
| Slightly open loops keep an area *bound* | **[P]**, same condition. This was listed as a gap |
| Real speeds, at finite precision and with clocks | Finite per edge observer **[D]** |
| The same amount per unit area everywhere | Needs the web to be alike everywhere |
| Content and edge share one fixed total | **Not shown here.** To first order it now follows from a bet: an empty ball is as unsure as its room allows ([`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 9) |

## 2. Where the old proof breaks

It said: relabelling private frames connects every arrangement of closed loops, so only one state treats them all alike.

A private frame can be *turned* at will. It cannot be set moving, because relative speed is a fact that echoes reveal. So relabelling does not connect webs whose speeds differ. In a small test it left five separate classes where the old proof needs one. The state is then not unique. It may weigh different speeds differently, and those weights could in principle tie the inside to the outside.

## 3. The new premise: local weights

**L. The weight of a web is a product of factors, one for each small loop or echo, each depending only on that loop's own value.**

By a weight I mean the square of the amplitude. The clocks of [`WHY_SPEEDS_AGREE.md`](WHY_SPEEDS_AGREE.md) give just such a form: each matched tick multiplies the weight by a factor for its own link.

L is not the failed claim in section 2 of `WHY_AREA.md`. That was about limits on flow over time, which do not stop a region filling up. L is a condition on the state itself. A region that had been slowly filled with partners of outside records would violate it.

## 4. Two theorems [P]

Links take values in a finite set. Region $R$ and the rest $C$ are each connected, and share $b$ edge observers. The whole is pure.

**Theorem 1 (closed loops).** Under L, with all loops closed, the shared entropy equals the entropy of the edge:

$$S(R)=H(\text{relative frames and speeds of the } b \text{ edge observers}).$$

It splits into two parts, where $|K|$ is the number of turns:

$$S(R)=(b-1)\log|K|+H(\text{speeds on the edge}).$$

*Proof.* Closed loops mean that each observer $i$ has an $h_i$ and each link is $h_ih_j^{-1}$. Let $e$ be the relative values $h_ih_1^{-1}$ of the edge observers. Every link lies on one side. So for fixed $e$ the weight is a product of an $R$ part and a $C$ part, and the interiors vary independently:

```math
|\Psi\rangle=\sum_e\sqrt{p_e}\,|R_e\rangle|C_e\rangle .
```

Either side can read $e$ by following paths, so different $e$ give orthogonal states. This is a Schmidt decomposition and $S=H(p_e)$. Turning any private frame changes no weight, so turns are evenly spread given the speeds, which gives the first term. $\square$

If motion costs nothing, every relative value is equally likely and the old formula $(b-1)\log|G|$ returns.

**Theorem 2 (open loops).** Under L, if $s$ of the weighted loops have links on both sides and links take $N$ values, then

$$S(R)\le s\log N .$$

*Proof.* Cut each straddling loop into its pieces on the two sides. Suppose for simplicity that it crosses twice, so there is one piece $x_l$ in $R$. The amplitude is a function of $R$'s links, times one of $C$'s links, times a function of $C$'s links and $x_1,\dots,x_s$. As a matrix from $R$ to $C$ it has rank at most $N^s$, the number of values of $(x_1,\dots,x_s)$. Entropy is at most the log of the rank. A loop crossing more often counts once for each piece. $\square$

Straddling loops lie along the edge, so $s$ grows with area. This settles the case of slightly open loops, as a bound. In the test, one straddling loop gave 0, 0.80, 1.26 and 1.27 as loops were made stiffer, always under $\log6=1.79$ and tending to the closed-loop value.

**Interiors may hold plenty.** Open loops inside can carry many records of their own. They do not count here because they are not shared with the outside.

## 5. Real speeds [D]

Turns and speeds take endlessly many values, so an exact count is infinite. A bounded observer reads them only to finite precision. Divide the values into cells of that size, and the theorems apply approximately.

**Then each link adds a finite amount, if there is a clock.** For fixed cells, the speed information per link was 12.1, 8.9 and 5.8 for 1, 10 and 100 matched ticks. Without a clock it had no limit: 19, 31 and 55 as the top rapidity went from 6 to 12 to 24. The edge has at most $b-1$ such independent links, so

$$S(R)\le(b-1)\times(\text{a finite amount per link}).$$

In a test with blocks of a three-dimensional grid and speeds along one line, going from width 3 to 6 multiplied the information by 6.0. The edge count predicts 6.0 and the volume 8.0.

> **In this model even a single edge observer would carry endless information without clocks. Keeping time is what makes the edge finite here.**

**Moving observers agree on it.** Theorem 1 counts edge observers and their relative values. Neither depends on who is looking.

## 6. Does this clash with checking every size?

`WHY_LOOPS_AGREE.md` needs frames of *every* size to be checked, not only small ones. Large loops are also weights, and many could straddle an edge.

Suppose each block of size $\ell$ has one frame. An edge of area $A$ then cuts about $A/\ell^2$ of them. Adding up sizes $\ell=1,2,4,\dots$ gives

$$A\left(1+\tfrac14+\tfrac1{16}+\cdots\right)=\tfrac43A,$$

still an area. Larger frames are read more finely, which adds a factor growing only like $\log\ell$, and the sum stays finite. So the two fit together **if frames are that sparse [D]**. If every observer carried its own frame of every size, the rule would fail. The test shows the danger: weights tying the deep inside directly to the far outside shared information that grew with the number of deep observers.

## 7. What this does to the chain

**Gained.** The area rule no longer needs exact closure, or links that can be undone. Its upper limit needs only L.

**The circle is looser.** Smoothness used the area rule, and the area rule used smoothness. The *bound* now stands without smoothness. Only the *amount* still depends on it, because scrambled loops leave the edge almost empty.

**Price one: L itself.** Why should weights be local? If they come from records matched along each loop, they are. That is a reason and not a proof.

**Price two: the amount per area is not universal.** It depends on how sharply speeds are known. [`WHY_GRAVITY.md`](WHY_GRAVITY.md) needs it fixed, since $G=1/4\eta$. One law everywhere ([`WHY_ALIKE.md`](WHY_ALIKE.md)) gives one typical value. But if contents change how sharply neighbouring speeds are known, $G$ could shift slightly with them. I have not worked out whether it does **[H]**. [`ONE_ACCOUNT.md`](ONE_ACCOUNT.md) offers another reading: if area *is* edge information, the shift is curvature and not a change in $G$. [`ONE_AREA.md`](ONE_AREA.md) supports this and corrects how the shift comes about.

**Not touched here.** That content and edge share one fixed total, which is the step from this rule to Einstein's equation. See [`ONE_ACCOUNT.md`](ONE_ACCOUNT.md).

**How it loses.** Evidence that a region in its lowest state shares information in proportion to its volume. Or a strength of gravity that varies from place to place in matter-free space, which would count against one amount everywhere.

## 8. Credit and checks

The main idea is known. [Verstraete, Wolf, Perez-Garcia and Cirac](https://arxiv.org/abs/quant-ph/0601075) showed that pure states built with local weights obey an area rule, even when correlations are long-ranged. Theorems 1 and 2 apply that to relays. The split into edge parts follows [Donnelly](https://arxiv.org/abs/1109.0036). Both were checked by abstract. I have not established whether the role of clocks in keeping the edge finite has been stated before.

[`check_edge.py`](check_edge.py) tests the failure of the old proof, both theorems with noncommuting relays, the grid with real speeds, the failure with long-range weights, and the information per link. Its six permutations stand in for turns and boosts, and are not them. Section 6 is an argument on paper. Nothing here has had independent review.
