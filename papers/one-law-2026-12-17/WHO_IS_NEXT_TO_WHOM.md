# Who is next to whom?

Draft for The Bounded Observer, 15 December 2026. Marks: **[Lean]** checked by the Lean proof assistant, **[P]** proved under stated premises, **[D]** derived and awaiting review, **[H]** open bet, **[F]** proposed and ruled out.

**Added 16 December 2026.** This note speaks of flat webs and smooth space, as if space came first. From inside the question is shorter: why do small loops leave little? That is a bet (S2 in [`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 9), and it is still open. That they leave nothing at all is something nobody could ever show, because every check has some width **[P]**. For steps told by one number a machine has checked the like: no finite list of sums, however sharply checked, can show that they simply add **[Lean]** (`flat_is_never_shown`). Some premises used here have been replaced since: see section 9 of `THE_ONE_LAW.md`.

## 1. The question and the answer

Everything about smooth space had come to rest on one premise, A1: *shared facts are found matched*. Can it be derived?

> **No, not from chance. But it need not be assumed either, once no one is told in advance who their neighbours are. To be near is to agree.**

| Route | Verdict |
| --- | --- |
| Checking makes loops agree | Fails **[F]** |
| Flat webs have more room for shared records | Fails **[F]** |
| Neighbours are *defined* by agreement | Works **[D]**, at a price |

The price is that nothing then selects *our* geometry. Section 5 states it.

## 2. Checking does not make agreement [P]

**Theorem 1.** Average over all results of any check. The expected agreement of a loop is then exactly what it was before.

*Proof.* The chances after each result, weighted by how likely that result is, add up to the chances before. This is the rule of total probability. $\square$

For one check of a scrambled loop, agreement rises to $1/3$ if the twins match and falls to $-1/9$ if they do not. The match comes one time in four, so the average stays 0.

**This corrects earlier wording.** [`IS_SPACE_STABLE.md`](IS_SPACE_STABLE.md) and [`ONE_LOOP_OR_TWO.md`](ONE_LOOP_OR_TWO.md) say that agreement "grows" and that scrambled space "cannot last". Those results describe webs *given* that checks came out matched. They do not show a scrambled web turning smooth in time. No process that does this has been found here.

**What a match does justify [P].** Someone who holds $M$ matches for a loop, and no mismatch, should expect the next with chance

$$\frac{2M+1}{2M+4}:\qquad \tfrac14,\ \tfrac12,\ 0.7,\ 0.875,\ 0.985\ \ \text{after } 0,1,3,10,100 .$$

This starts from total ignorance about the loop. Trust in one's surroundings is earned, not assumed. But it extends only to the loops tested.

## 3. Counting does not favour flatness [F]

Perhaps flat webs are simply more numerous, because more records can be carried round them unchanged. They are not. Near-flat loops hold more room each, but there are far fewer of them. Their share of the total stayed near two parts in ten thousand for 2 to 200 records. Left to numbers alone, space would not be smooth.

## 4. To be near is to agree [D]

### The hidden assumption

Every earlier argument gave each observer its neighbours first, on a grid, and then asked why neighbours agree. A grid is a view from outside. No inside observer is handed a list of who is next to whom.

[`NATURE_FROM_INSIDE.md`](NATURE_FROM_INSIDE.md) already had it right: nature is the web of records *that agree wherever they overlap*. So being neighbours is not a fact that precedes agreement. It **is** agreement. Two observers are near when loops through them leave little. ([`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 8, now says it in another way: near and far come from what is shared, where sharing adds.)

A1 is then not a law about neighbours. It is what the word means.

### There are always neighbours to find [P]

A definition could be empty. Here it is not.

**Theorem 2.** In an unbounded web with independent scrambled relays, any flat patch can be extended to one more place, to any tolerance, with certainty.

*Proof.* The newcomer must agree with a finite number of patch members within the tolerance. A stranger does so with some chance $q>0$, the same for each. Among endlessly many independent strangers, the chance that none does is $\lim(1-q)^m=0$. $\square$

In a test, a patch of 144 observers was built from a fully scrambled pool. Every link matched the patch's frame within the tolerance. It took about 151 strangers per place, where 153 were expected.

### The strangers are not heard as places

What of all those who disagree? Directions sent through scrambled strangers average to zero, with a scatter that falls as more are combined. They do not report a *different* space. They report none. From inside they are noise and not places.

**This changes an earlier verdict.** [`WHY_LOOPS_AGREE.md`](WHY_LOOPS_AGREE.md) rejected luck, because the next loop in a scrambled web almost never closes. That is right if the next observer is *given*. If the next observer is whoever agrees, the objection fails.

## 5. The price

**The pool holds every geometry.** The same argument finds flat patches, curved ones, trees and webs of other dimensions. In the check, strongly turned loops were thousands of times easier to find than flat ones. So this answers "why is there any space?" and leaves "why this one?" entirely open.

That is serious. A theory in which every arrangement exists somewhere predicts none of them. Three things could narrow it.

1. **The smallest record** fixes light cones and three directions, if S1 holds ([`WHY_SPACETIME.md`](WHY_SPACETIME.md)).
2. **Content costs capacity**, which ties curvature to matter, given the premises in [`WHY_GRAVITY.md`](WHY_GRAVITY.md).
3. **Trust extends only to loops tested.** An observer in a merely found patch has no reason to expect the next untested region to be as orderly. We do keep finding that it is.

**The third is the real test.** Distant regions, seen for the first time, follow the same laws as our own. A web of found patches does not explain that. Either independent scrambled relays are the wrong starting point, or there is a further principle that makes the web alike everywhere. I know of no such principle in this programme. **This is now the most important missing piece.**

**Update.** [`WHY_ALIKE.md`](WHY_ALIKE.md) finds the principle in rule 1 of the law. It also shows that patches found by searching a scrambled pool are not typical, so they are not our world.

## 6. Where the premises stand

| Premise | Status |
| --- | --- |
| Records are bounded | Founding premise |
| Nature is what agrees where it overlaps | **Definition.** A1 is part of it |
| The web has no largest part | Assumed |
| Loops combine with complex weights, without negative chances | Assumed, with reasons given |
| One universal smallest record carries direction | Bet |
| Steps add | Was a bet. In its place now: *near enough, every place is almost empty* |
| Content and edge share a fixed total. Content looks thermal | Assumed here. Both now come from one bet, the first of them to first order: nothing, not even room, can be won from what is empty by anyone who moves steadily, however many alike copies they take ([`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 9) |
| **The web is alike everywhere** | Assumed here. Traced to rule 1 in `WHY_ALIKE.md` |

The last line was hidden until now. The area rule uses it, and so does the gravity argument when it says "every small ball".

## 7. Credit and checks

Theorem 1 is elementary probability. Theorem 2 is the familiar fact that endless independent trials find anything possible. The worry in section 5 resembles the problem of "Boltzmann brains" in cosmology. Defining nearness by correlation also has a history, for example in work deriving space from entanglement, cited in [`GEOMETRY_FROM_INSIDE.md`](GEOMETRY_FROM_INSIDE.md). I did not search further for this note.

[`check_neighbours.py`](check_neighbours.py) tests both theorems, the trust formula, the count of room, the noise from strangers and the price. Nothing here has had independent review.
