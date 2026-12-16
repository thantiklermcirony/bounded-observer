# Echoes: what turns cannot tell

Draft for The Bounded Observer, 15 December 2026. Marks: **[Lean]** checked by the Lean proof assistant, **[P]** proved under stated premises, **[D]** derived and awaiting review, **[H]** open bet, **[F]** proposed and ruled out.

**Added 16 December 2026.** Flat spacetime appears below as a worked case, because its answers are known. It is not put in first. What it takes for such a space to exist is in [`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 8.

## 1. Result

[`BOOSTS_COME_HOME.md`](BOOSTS_COME_HOME.md) asked whether the turns of carried records fix both speeds and tidal gravity. **They do not.** The law needs one more kind of round trip, and it comes from removing an assumption and not from adding a rule.

> **Going back is not always undoing.**

| Claim | Verdict |
| --- | --- |
| Turns alone fix speeds and curvature | Ruled out by an explicit example **[F]** |
| An *echo*, out and back along one link, measures relative speed | **[P]** |
| Rules 1 to 3 survive with echoes | **[P]** |
| Loops with echoes fix the whole web, speeds and tides included | **[D]** |
| Einstein's equation follows from this | **No.** This gives the shape of the facts, not their law |

## 2. Why turns are not enough [P]

Let each observer describe records against its own unit. A link from one observer to a neighbour is then a matrix $g$ with determinant 1. Every such matrix splits in one way into

```math
g=R\,P,
```

a turn $R$ after a pure boost $P$. Carrying a record along the link, as the last note defined it, keeps $R$ and discards $P$.

**Theorem 1.** For any web of links, there is another with the same turns on every round trip and no relative motion anywhere.

*Proof.* Replace each $g=RP$ by $R$. Carried records see no difference. $\square$

In the check, five observers in flat spacetime move at speeds up to rapidity 4.4. A second web has all of them at rest with one another, in curved space. All 300 round trips turn alike. **To a carried record, motion in flat spacetime and curvature at rest look the same.**

The last note recovered speeds from turns, but only because I had told the search that spacetime was flat.

## 3. The hidden assumption

Rule 2 in [`THE_LAW.md`](THE_LAW.md) pairs a trip $g$ with its inverse $g^{-1}$. That takes for granted that coming back undoes going out. It is true for turns. It is a claim about links in general, and nothing inside supports it.

What an observer really has is the same link, used from the other end. Call it $`g^*`$, the **echo** of $g$. Between records it is the matching map on readings, the conjugate transpose. Rule 2 becomes

```math
\sum_{i,j}\bar c_ic_j\,W(g_i^*g_j)\ge0 .
```

When every link is a turn, $`g^*=g^{-1}`$ and the old rule returns.

This fits the programme's starting point better than my version did. H1 supplies maps that change one unit into another, and H3 links them to readings. I had dropped them by allowing only reversible relays.

## 4. What an echo measures [P]

**Theorem 2.** For a link with determinant 1 on the smallest record, $`W(g^*g)=2\cosh\eta\ge2`$, where $\eta$ is the relative speed as a rapidity. Equality holds exactly when the link is a pure turn.

*Proof.* $`g^*g=P^2`$ is positive with determinant 1, so its eigenvalues are $e^{\eta}$ and $e^{-\eta}$. Their sum is at least 2, with equality only at $\eta=0$, where $P=1$. $\square$

> **Speed is how far an echo fails to come back as it left.**

It has a familiar meaning. Let a neighbour send light evenly in all directions, and compare each ray's pitch with your own clock. The average Doppler factor is $\cosh\eta$, which is half the echo value.

**The bet this uses [H].** Observers must be able to compare pace as well as direction. So the smallest record must carry a size, such as a frequency, and every observer's clock must be of the same kind. This extends S1.

## 5. The old conflict, seen again

The ceiling $|W(g)|\le W(1)$ belonged to the assumption that going back undoes going out. With echoes, rule 2 gives instead

```math
|W(g)|^2\le W(1)\,W(g^*g).
```

A boost's value of $2\cosh(\eta/2)$ now sits under its ceiling. **So there was never a conflict between bounded records and boosts, only between boosts and my version of rule 2.** In the check, values reach 28.7 and every rule still holds.

What is true is that a boost cannot be done to a record *with certainty*. Scaled to be a possible operation, it succeeds at best with chance $(1+e^{-2\eta})/2$ on a record with no information: 1 at rest, and less for any motion. That is way out 1 in the first version of `THE_CLOSED_LAW.md`: boosts are readings. Carrying a record is certain and gives turns. Comparing descriptions is a reading and gives speeds. Both notes hold, for different acts.

## 6. Closure with echoes [Lean]

**Theorem 3.** Let $W$ be defined on all words in links and their echoes, starting and ending at one observer, and obey rules 1, 2 (with echoes) and 3. Then it comes from one web of capacity-$`n`$ quantum records joined by linear maps, with echo as conjugate transpose. The web is unique up to each observer's private frame.

*Proof.* Extend $W$ linearly to sums of words, and set to zero every element $a$ with $`W(a^*a)=0`$. By rule 2 the result is an algebra with an echo operation and a positive faithful trace. Rule 3 makes it satisfy the trace identities of $n\times n$ matrices. By the theory of such algebras (Procesi), each finitely generated part is finite-dimensional, of dimension at most $n^2$, so the whole is too. A finite-dimensional algebra with a faithful positive trace of this kind is a sum of full matrix algebras. The argument of `THE_LAW.md`, $t(t-1)\cdots(t-n)=0$, then gives whole-number weights. Two representations with the same trace are unitarily equivalent. $\square$

For webs with many observers, the uniqueness half is a theorem of 2017 about [whole networks of maps](https://arxiv.org/abs/1701.08826). It extends one of Specht, from 1940, about a single map. In the check, loops of at most 6 steps predicted 200 loops of 14 steps to about twelve decimal places.

**Machine-checked.** Theorem 3 and its version for any number of observers are now proved in Lean: [`Web.lean`](formal/InsideKernel/Web.lean).

For the smallest record one condition fixes the scale of each link: determinant 1, or $W(g)^2-W(g^2)=2$.

## 7. Tides

A small loop in curved spacetime returns a description with a small turn $\theta$ and a small boost $\beta$. Loops with echoes read both:

```math
W(h^*h)-2\approx\beta^2,\qquad 4\,\big(W(h)-2\big)\approx\beta^2-\theta^2,
```

when the turn and boost are at right angles; otherwise use the real part of $W(h)$. Neither number alone is enough. Together they separate turning from tide.

**A correction to the last note.** I said observers at rest with each other feel no tide. That was loosely put. In my example two pairs were at rest and *the third pair was not*. The right statement is:

> **A tide is relative speeds that do not add up round a loop.**

Go from A to B to C, each at rest with the next, and in flat spacetime C is at rest with A. With a tide, it is not. This matches how tides are actually measured, by neighbours in free fall changing speed relative to each other.

So the *facts* of curved spacetime, its turning and its tides, now fit inside the loop law. Directions and speeds are both values of loops. Premise S2 in [`WHY_SPACETIME.md`](WHY_SPACETIME.md), *steps add*, can use translation without leaving the law. What curvature must *be*, given matter, is still the conditional argument of [`WHY_GRAVITY.md`](WHY_GRAVITY.md).

## 8. What is still open

- **The arrangement of speeds.** The contents of a web must favour some speed ([`BOOSTS_COME_HOME.md`](BOOSTS_COME_HOME.md), section 5). Echoes do not change that.
- **Why echoes nearly agree.** (**Update:** [`WHY_SPEEDS_AGREE.md`](WHY_SPEEDS_AGREE.md) shows that clocks make them sharp, and that nothing yet makes them small.) [`WHY_LOOPS_AGREE.md`](WHY_LOOPS_AGREE.md) explains small turns only. Boosts have no even starting spread, so its argument does not extend to tides as it stands. This is now the main gap between the loop law and smooth spacetime.
- **Uncertain motion.** A record that does not know its own speed needs more than two levels.
- **The area rule.** [`WHY_AREA.md`](WHY_AREA.md) assumes links that can be undone. It must be re-proved with echoes. (**Update:** done in [`AREA_WITH_ECHOES.md`](AREA_WITH_ECHOES.md), with one added premise.)

**How it loses.** An average echo below the value at rest, or a link whose speed differs when measured from its two ends. Standard relativity would fail too, so this is not a distinctive test.

## 9. Credit and checks

Specht's criterion and Procesi's theory of trace identities do the work in Theorem 3. Procesi's theory is used from general knowledge, with [a recent account](https://arxiv.org/abs/2008.02222) checked by abstract. The step from it to finite dimension need not be taken on trust any more, because Theorem 3 is now checked in Lean (`web_rules_iff_quantum`, `RecordWeb.unique`). A related point is known in loop quantum gravity, where [Samuel](https://arxiv.org/abs/gr-qc/0005095) argued that a connection made only of turns cannot be read as a spacetime field. I have not established whether the reading here is new.

[`check_echoes.py`](check_echoes.py) tests the two webs with equal turns, the echo and the Doppler average, the rules with echoes, rebuilding from short loops, turning against tide, the corrected triangle and the chance of success. The checks test examples and do not prove the theorems. Nothing here has had independent review.
