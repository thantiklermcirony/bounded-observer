# Why the web is alike everywhere

Draft for The Bounded Observer, 15 December 2026. Marks: **[Lean]** checked by the Lean proof assistant, **[P]** proved under stated premises, **[D]** derived and awaiting review, **[H]** open bet, **[F]** proposed and ruled out.

**Added 16 December 2026.** Working note. Some premises used here have been replaced since: see sections 2 and 9 of [`THE_ONE_LAW.md`](THE_ONE_LAW.md). Where the table at the end says *steps add*, read *small loops leave little*. Steps that add exactly are flat space put in first.

## 1. Result

[`WHO_IS_NEXT_TO_WHOM.md`](WHO_IS_NEXT_TO_WHOM.md) found that nothing explained why unseen regions follow the same laws as seen ones. The answer offered here was already in [`THE_LAW.md`](THE_LAW.md), as rule 1, *no starting point*. It had been applied to loops. Applied to the whole web, it says that no observer's place is special.

> **The laws are the same everywhere because there is no special place for them to differ from.**

| Claim | Verdict |
| --- | --- |
| Observers are fully interchangeable | Fails: then no one is near anyone **[F]** |
| No viewpoint is special | Rule 1, extended to the web **[D]** |
| So one law holds throughout, and can be learned from anywhere | **[D]**, from known theorems |
| So a patch found by searching a scrambled pool is not our world | **[D]** |
| So every region looks the same in detail | **Does not follow** |
| Which law? | **Open** |

## 2. The wrong version [F]

The strongest form of sameness would let any two observers be swapped with no change. Then every pair is linked with the same chance $p$. In an unbounded web, hearing only a bounded number $k$ forces $p=0$. **No one hears anyone [P].**

So total interchange and bounded hearing cannot both hold. Nearness has to be something that swapping observers would disturb.

## 3. The right version [D]

Rule 1 says $W(gh)=W(hg)$. If $h$ goes from observer $x$ to observer $y$ and $g$ returns, then $gh$ starts at $x$ and $hg$ starts at $y$. So the rule compares two *viewpoints*, and says they count equally.

**Theorem 1 [P].** For a finite web, average the value of a loop over starting observers with weights $p_x$. Rule 1 holds for all moves between observers exactly when the weights are equal wherever moves connect them.

*Proof.* For a move $E_{xy}$ from $y$ to $x$, $W(E_{xy}E_{yx})=p_x$ and $W(E_{yx}E_{xy})=p_y$. Rule 1 gives $p_x=p_y$. The converse is the cyclic property of the trace. $\square$

For endless webs there is no equal weighting in the ordinary sense, but the condition survives. Mathematicians call such webs *unimodular*. [Aldous and Lyons](https://arxiv.org/abs/math/0603062) study them, including the trace they carry. Extending rule 1 from loops to the whole web is a step I am adding, though it is the same words: no starting point.

**A first consequence: sent equals received [P].** Whatever passes along links, the average sent equals the average received. [`WHY_SPACE.md`](WHY_SPACE.md) said that hearing is limited and speaking is not. That is right for any one observer. But on average each is *heard by* exactly as many as it *hears*. In the check each observer hears 3, and although one is heard by 561, the average is 3.

## 4. One law throughout [D]

**Known theorem.** Every web of this kind is a mixture of *pure* ones. In a pure web, a property that does not depend on the viewpoint either holds for the whole web or fails for the whole web.

So an inside observer is in one pure web, with one set of frequencies everywhere, and does not know which. Every region it examines is evidence about all the others.

**Trust now reaches unseen places.** The earlier note had trust stopping at tested loops, because I had assumed that the relays were *known* to be independent and scrambled. An inside observer does not know that. It knows only that there is one law. In the simplest case, with nothing known about the law, order found in $M$ separate regions makes order in the next one

$$\frac{M+1}{M+2}$$

likely. This is Laplace's old rule. If the web were known to be scrambled, the chance would stay at $1/4$ forever, whatever had been seen. **The difference between those two is what makes science possible from inside.**

**A further reason for complex numbers.** The quantum form of this step is the quantum de Finetti theorem: interchangeable systems behave as copies of one unknown state. [Caves, Fuchs and Schack](https://arxiv.org/abs/quant-ph/0104088) show that it *fails* for real quantum theory. So in a real-number world, sameness would not guarantee one learnable state. This also bears on the Möbius web of `THE_LAW.md`, whose one-trip-unchanged records are real.

## 5. Found patches are not our world [D]

The earlier note could find any geometry by searching a scrambled pool, and so predicted none. Rule 1 closes that door. A patch found by searching is a special place. An observer with no special place should have a *typical* view.

What is typical in a scrambled pool? Let each observer have six links, chosen at random.

| Observers in the pool | Four-step loops per observer |
| ---: | ---: |
| 100 | 2.7 |
| 1,000 | 0.3 |
| 10,000 | 0.03 |
| 100,000 | 0.003 |
| **A 3D grid, for comparison** | **12** |

In a large pool the typical view is a tree with no short loops. There is nothing to close, and so no space at all.

> **We see short loops that close. So our web is not a scrambled pool.**

This is an observation that rules something out. The price named in the earlier note, that every geometry exists somewhere, no longer applies: existing somewhere is not enough.

## 6. What this does not give

**Sameness in detail.** One law can still produce smooth regions beside rough ones, as one climate produces calm and storm. In the check, two halves of a web agreed on average, while single regions ran from no errors to 58% errors. Rule 1 gives one law everywhere and not one landscape.

**The even sky.** The oldest light has nearly the same temperature in all directions. That is sameness of *condition*, which needs its own cause, such as inflation. Nothing here supplies it.

**Which law.** Rule 1 says there is one pure web. It does not say which. The question "why these laws?" returns to section 7 of `THE_LAW.md`: the rules fix the form of a world and not its values.

**A prediction.** The consequence is that the laws and constants do not depend on place. That is well tested and expected by nearly everyone. A confirmed change of a constant from place to place would count against this, unless it followed from a deeper law that did not change.

## 7. Where the premises stand

| Premise | Status |
| --- | --- |
| Records are bounded | Founding premise |
| Nature is what agrees where it overlaps | Definition |
| No starting point, for loops **and for the web** | Rule 1, doing both jobs. The first now follows from the one law, also for loops that change observer, if travellers may start anywhere **[Lean]** (`one_law_for_a_web`, `one_law_everywhere`). The second is still an added step (section 3) |
| The web has no largest part | Assumed |
| Loops combine with complex weights, without negative chances | Assumed, with reasons given |
| One universal smallest record carries direction. Steps add | Bets |
| Content and edge share a fixed total. Content looks thermal | Assumed here. Both now come from one bet, the first of them to first order: nothing, not even room, can be won from what is empty by anyone who moves steadily, however many alike copies they take ([`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 9) |
| **Which pure web is ours** | **Open. To be found by looking** |

"The web is alike everywhere" has left the list as a separate premise.

I think the last line is different in kind from the others. It may have no answer from inside. Two observers in different pure webs would obey the same three rules, and neither could ever compare notes with the other.

## 8. Credit and checks

Unimodular webs and their decomposition are due to Aldous, Lyons, Benjamini, Schramm and others. [Lyons and Schramm](https://arxiv.org/abs/math/9811170) prove a related result: in many symmetric webs, separate endless clusters cannot be told apart by any viewpoint-free property. References were checked by abstract. The decomposition theorem is quoted from general knowledge of the field and should be checked in the source. I have not established whether linking rule 1 to these results is new.

[`check_alike.py`](check_alike.py) tests the failure of total interchange, the balance of sent and received, Theorem 1, learning one law, loops in scrambled pools and the limit in section 6. Nothing here has had independent review.
