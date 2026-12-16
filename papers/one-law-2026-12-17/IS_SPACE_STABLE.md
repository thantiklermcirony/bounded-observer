# Is smooth space stable?

Draft for The Bounded Observer, 15 December 2026. Marks: **[Lean]** checked by the Lean proof assistant, **[P]** proved under stated premises, **[D]** derived and awaiting review, **[S]** seen in simulation, **[H]** open bet, **[F]** proposed and ruled out.

**Added 16 December 2026.** This note asks whether smooth space is stable, as if space came first. From inside the question is shorter: why do small loops leave little? That is a bet (S2 in [`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 9), and it is still open. That they leave nothing at all is something nobody could ever show, because every check has some width **[P]**. For steps told by one number a machine has checked the like: no finite list of sums, however sharply checked, can show that they simply add **[Lean]** (`flat_is_never_shown`).

**Read with care.** Here "grows", "heals" and "cannot last" describe webs *given* that checks come out matched. They do not describe a process in time. [`WHO_IS_NEXT_TO_WHOM.md`](WHO_IS_NEXT_TO_WHOM.md) proves that checking alone never improves agreement on average.

## 1. Result

An earlier version of [`WHY_AREA.md`](WHY_AREA.md) compared smooth and scrambled webs to ice and water, and suggested that smooth space maintains itself. This note tests both ideas.

> **If agreement supplies the records that make agreement, scrambled space cannot last. The smallest trace of agreement grows.**

| Question | Answer |
| --- | --- |
| Are there two sharply separate conditions? | For two-valued relays, yes **[S]**. For real turns, no **[S]** |
| Is checking only the smallest loops enough? | No. Larger loops drift out of agreement **[S]** |
| Does smoothness support itself? | Yes, above a threshold, if usable records grow with agreement **[D, S]** |
| Is that "if" established? | Given I1, yes: [`ONE_LOOP_OR_TWO.md`](ONE_LOOP_OR_TWO.md) **[D]** |

## 2. The model

Relays sit on the links of a four-dimensional grid. Suppose all that is known is how well the smallest loops agree on average. The least-assuming chances for the web are then

```math
p\ \propto\ \exp\Big(\beta\sum_{\text{small loops}}\tfrac1n\mathrm{Re}\,W\Big),
```

where $\beta$ is the strength of agreement. This is Wilson's lattice gauge theory, reached here by a different road. One sweep of the simulation is not a moment of physical time. It is a way of sampling webs.

## 3. Fixed strength [S]

**Two-valued relays.** Webs started scrambled and started smooth were compared.

| Strength | From scrambled | From smooth |
| ---: | ---: | ---: |
| 0.38 | 0.39 | 0.40 |
| **0.44** | **0.49** | **0.91** |
| 0.50 | 0.97 | 0.97 |

At 0.44 the web remembers how it began. These are two conditions with a sharp melting point, like ice and water. The transition near 0.44 is long known.

**Real turns.** For relays that turn a two-level record, both starts gave the same result at every strength tried, rising steadily from 0.24 to 0.70. **The ice and water picture is wrong for real turns in this model [F].** This also matches known results.

**Larger loops drift.** Even where small loops agree well, larger ones lose agreement in proportion to their area. The loss per unit of area falls with strength, from 0.60 to 0.31 to 0.15, but stayed above zero. Physicists know this as confinement, and evidence indicates that it persists at every strength in four dimensions.

This matters. If nature checked only the smallest loops of turns, there would be no shared directions across large distances. The premise in [`WHY_LOOPS_AGREE.md`](WHY_LOOPS_AGREE.md) that frames of *every size* must find themselves is therefore doing essential work. It is also where gravity must differ from this kind of gauge theory.

## 4. Strength that feeds on agreement

### By hand [D]

Let $a$ be the agreement of a loop, measured as how far it beats a coin toss: 0 for scrambled and 1 for perfect. For a loop checked by $M$ records, the weights in `WHY_LOOPS_AGREE.md` give exactly

$$a=\frac{M}{M+2}.\qquad\textbf{[P]}$$

Now suppose an edge has $N$ records, and the share that can be used for checking equals the agreement itself, $M=Na$ **[H]**. Then $M=NM/(M+2)$, with solutions

$$M=0\qquad\text{or}\qquad M=N-2 .$$

Near $M=0$, each round multiplies a small $M$ by $N/2$.

- **$N<2$:** agreement dies away. Only scrambled webs last.
- **$N>2$:** the scrambled state is unstable. Any trace of agreement grows until $a=1-2/N$.

**Correction.** `ONE_LOOP_OR_TWO.md` replaces the guess $M=Na$ by a direct calculation. The threshold is then three records and not two. The rest of this section stands as the first estimate.

**The threshold here is two records.** An edge with more than two freezes into agreement. With the cell size in `WHY_AREA.md`, that is a patch a few Planck areas across. Everything larger would be smooth.

And a trace of agreement is always present. Theorem 1 of `WHY_LOOPS_AGREE.md` says that an unbounded web of bounded records cannot be perfectly scrambled. Put together:

> **Bounded records cannot be perfectly scrambled, and imperfect scrambling does not last.**

### By simulation [S]

The strength was set to $N$ times the average agreement of the web's own small loops.

| Test | Result |
| --- | --- |
| $N=3$, started smooth | Melts to 0.00 |
| $N=6$, started scrambled | Freezes to 0.85 |
| The $N=6$ web with 40% of links scrambled | Drops to 0.12, then heals to 0.84 |

The threshold lies between 3 and 6 here. It differs from 2 because strength is defined differently and neighbouring loops share links. The pattern is the same.

## 5. How much this explains

It turns "why is space smooth?" into "why do usable records grow with agreement?" That is progress if the second has an answer, and a restatement if not.

**The reason offered [H].** A record can check a loop only if its own direction means something to its neighbours. In a scrambled region no direction does. So unusable records are exactly those without agreement.

**Where it could fail.** If checking needs *two* agreeing records at once, the share is $a^2$. The scrambled state is then stable against small traces, and for $N>8$ both conditions can last. Space would need a push to become smooth. `ONE_LOOP_OR_TWO.md` settles the choice using I1: a check uses two records but one loop, so the share is $a$.

**Other limits.**

- In the simulation every part of the web felt the same average. Real feedback would be local.
- Grids of 4 and 6 sites per side are small.
- Only turns were studied. Boosts are not bounded and could behave differently.
- The grid supplies four dimensions and a neighbourhood for each observer. Neither was derived here.
- This is a web of relays. Matter and the bending of its own grid are absent.

## 6. A picture of the beginning [H]

If this holds and checks come out matched, a web with enough records per edge (three, by the corrected estimate) is not scrambled, and with many it is smooth. So one can picture a universe that begins without space and then sets, as a liquid freezes. But no process that does this has been found here ([`WHO_IS_NEXT_TO_WHOM.md`](WHO_IS_NEXT_TO_WHOM.md)). Similar ideas, in which space condenses from something without geometry, exist under the name geometrogenesis. With real turns the freezing in this model need not be sudden. Nothing here says whether or when it happened, or what trace it would leave, so this is a picture and not a prediction.

## 7. Credit and checks

The lattice results are standard and due to Creutz and others. [One paper](https://arxiv.org/abs/hep-lat/0512010) gives the two-valued melting point near 0.44, and [another](https://ddd.uab.cat/pub/artpub/1985/115000/phyrevlet_a1985m1v54n3p167.pdf) notes the absence of a transition for turns in four dimensions. Both were checked through search summaries. Whether the feedback argument in section 4 is new has not been established.

[`check_stability.py`](check_stability.py) tests the exact formula, the feedback solutions and every simulation above. Nothing here has had independent review.
