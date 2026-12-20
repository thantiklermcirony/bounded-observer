# Area with echoes, the parallel review

**Review of 21 December 2026 by Claude, retained for comparison.** [Current correction](AreaNotice.md) · [Crossing runs](AreaRuns.md) · [Preparation and interference](AreaDepth.md) · [Algebra](AreaCorrection.lean) · [Calculations](AreaCheck.py)

These are the technical sections of the local review. Its first person refers to the parallel review team. Section 7 compares the first correction with the later amendments. The [short correction of record](../from-inside-2026-12-17/CORRECTIONS.md#area-rule-with-echoes) takes the place of the alternative editorial proposal. Line numbers in historical references refer to the versions examined. The links and filenames below have been adapted for this collection. The Lean namespace here is AreaCorrection. The numerical checks have been replayed locally. External review remains open.

Marks: **[Lean]** compiled here with the Lean proof assistant. **[P]** proved under stated premises. **[D]** derived and awaiting review. **[H]** a bet. **[F]** proposed and ruled out.

It concerns [`AREA_WITH_ECHOES.md`](../one-law-2026-12-17/AREA_WITH_ECHOES.md), which is online, and the pages that lean on it. GPT found the hole on 20 December and wrote a correction of its own: `papers/inside-2026-12-20/CORRECTION.md` in its copy of the repository. This note does not repeat that one. It checks it, says in plain words what falls and what holds, goes through our pages sentence by sentence, and adds what we found on the way. On 21 December, while we were still mending this draft, GPT took up some of it and wrote an entry into its own local copy of the release (sections 7 and 9).

## In short

The published note says that a region shares with the outside only what its edge can tell, given one premise, called L. L speaks of the **weight** of a web. A weight is the square of an amplitude, so it does not see a sign. Both proofs then split the **amplitude**, as if L had spoken of that. It had not.

So both theorems fail as published. Two webs can have the same weight for every arrangement of their links. In the one nothing is shared across the edge. In the other as much is shared as the links can hold. The numbers of the published check stand. It takes positive roots, and there the amplitude does split.

| | What | Mark |
|---|---|---|
| 1 | Theorem 1 of the note, under L as published | Fails **[F]** |
| 2 | Theorem 2 of the note, under L as published | Fails **[F]** |
| 3 | With closed loops and both sides connected: the edge is a floor for what is shared. Under L alone it is no ceiling | **[D]** |
| 4 | The same, under L, if every echo runs along one link: what the *records* of the two sides have in common is exactly the edge | **[D]** |
| 5 | The mended premise L\*: the amplitude itself, with its signs and phases, is a product of one factor for each link and one for each small loop, and of nothing else | A premise. We have no reason for it |
| 6 | Theorem 1 under L\*, with its premises said in full | **[D]** |
| 7 | Theorem 2 under L\*, counted by pieces and not by loops. It is a limit by pieces. That it grows like an area is a further step | **[D]** |
| 8 | With less than L\*, and closed loops: what is shared is at most the doubt about the edge, plus the log of the number of values that each further factor reads of the region | **[D]** |
| 9 | The algebra of the hole and of the count, for bare tables | **[Lean]** |
| 10 | GPT's correction | No mathematical error found. Some wording to mend |

We mark the mended statements **[D]** and not **[P]**. The note's own **[P]** was wrong, and nobody outside has read these proofs.

Three things in the note are soft apart from the signs. Its Theorem 2 counts loops where it has to count pieces, as the last line of its own proof does. Its number $N$ has to count the values of a piece, and not of a link. And its opening paragraph reads the edge of a Lean theorem as the edge of a web, and these are two different things.

**What does not lean on it.** The main paper never names this note or its premise. The road to gravity that stands now does not pass through it. The older theorem in `WHY_AREA.md` has another premise and is untouched. Our drafts since *The join* never use L. No Lean theorem changes.

**We have no reason for the mended premise.** The reason that the note gives for L is about chances. It says nothing about signs.

## The words

- A **web** is a set of observers joined by links. A **link** carries a value that says how its two ends stand to each other: turned, or in motion. An **arrangement** gives every link its value. In our tests the values are the six permutations of three things. Two of them stand for **turns**, also called *at rest*. They make up a group of their own, $K$. The other four stand for motion. We speak of the weight of a web as the note does, and mean the weight of one arrangement. Two webs with the same weights are two states on the same links.
- An observer's **frame** is its own way of naming directions and speeds. To turn it by one of $K$ is a **private turn**. That is a change of names and of nothing else.
- An **echo** goes out and back along one link. Here it tells only whether the link is at rest or in motion.
- The **amplitude** of an arrangement is a number that may have a sign or a phase. Its **weight** is the square of its size. **Positive roots** means that every amplitude is the positive root of its weight. The **weight of motion** is the factor that a link in motion gets, where a link at rest gets 1.
- $R$ is the region, and $C$ is what lies outside it. Each is a set of links. An **edge observer** touches links of both.
- $S(R)$ is what is **shared**: the entropy of one side of a pure state, which is the entanglement of the two. $H$ is the doubt in a list of chances. All numbers are in bits unless we say nats. Section 6 uses the word *share* in another sense, and says so.
- A **record** of a side is whatever one can work out from its links, read as they are. What two records have **in common** is how much the one lowers the doubt about the other.
- A loop is **closed** if going round it changes nothing. **Stiffness** says how strongly a loop is weighed towards closing. Two scales are in use, and each table says which.
- A **piece** of a loop is a run of its links that lie on one side, as long as it can be.

## 1. The hole in its smallest case

Take two links that meet at one observer. The one link is the region, the other is the outside. Each link is at rest or in motion, with equal chance. So there are four arrangements, and each has the weight one quarter.

Here are two tables of amplitudes with just these weights.

| All plus | The other link at rest | The other link in motion |
|---|---|---|
| **This link at rest** | +1/2 | +1/2 |
| **This link in motion** | +1/2 | +1/2 |

| One minus | The other link at rest | The other link in motion |
|---|---|---|
| **This link at rest** | +1/2 | +1/2 |
| **This link in motion** | +1/2 | -1/2 |

The squares are the same, entry by entry. The first table is a product: a factor for the row times a factor for the column. So nothing is shared. The second is no product. One whole bit is shared, and two links with two values cannot share more.

For the tables this is checked by machine **[Lean]**: they have the same squares, the first is a product and the second is not, and the second times its transpose is half the unit table (`same_weights_other_signs`, `the_turned_table_is_no_product`). The first times its transpose keeps one direction and sends the other to nothing, so its two Schmidt weights are 1 and 0 (`the_even_table_shares_nothing`). That two weights of one half make one bit is in Lean as a sum (`two_equal_weights_are_one_bit`). That a table times its transpose gives the Schmidt weights, and that these give what is shared, is the usual reading. It is not in Lean. [`AreaCheck.py`](AreaCheck.py), part `small`, finds 0.000000 and 1.000000 bits.

L is silent about the difference, and it has to be. Turn the sign of any entries of a real table, and no square changes (`weights_do_not_see_signs`) **[Lean]**.

**How the difference shows.** Not by reading the links. Read both links as they are, and the two answers have nothing in common, in the one web as in the other. Now ask the one link a turned question, *rest plus motion, or rest less motion?*, and the other link the plain one. In the second web the two answers then agree bit for bit. In the first they still have nothing in common. The check finds 0 and 1 bit. So L can be tested by counting arrangements. Whether signs tie two links shows only under a question that no single arrangement answers.

## 2. What falls

The note says, in its section 3:

> **L. The weight of a web is a product of factors, one for each small loop or echo, each depending only on that loop's own value.**
>
> By a weight I mean the square of the amplitude.

The proof of Theorem 1 says: *So for fixed $`e`$ the weight is a product of an $`R`$ part and a $`C`$ part, and the interiors vary independently.* It then writes the state with one root $\sqrt{p_e}$ for each value of the edge. That step takes the amplitude at a fixed edge for a product. L gives this for the weight only.

The proof of Theorem 2 says: *The amplitude is a function of $`R`$'s links, times one of $`C`$'s links, times a function of $`C`$'s links and $`x_1,\dots,x_s`$.* L does not say that either.

Could L have been meant of the amplitude all along? We take it at its word. The note defines a weight as the square, the reason that it gives is about chances, and it names *why should weights be local* as its price. Two things speak for the kinder reading: the proof of Theorem 2 says *amplitude*, and the check takes positive roots. So the check has tested the mended premise, and never L by itself.

### 2.1 Theorem 1 [F]

Theorem 1 says that with all loops closed, what a region shares is exactly the doubt about its edge observers: their relative frames and speeds.

**GPT's example.** Take the six permutations as link values, as the note's own check does, with its two turns. Join two rows of $n$ links at one common observer. One row is the region, the other is the outside. There is no loop at all, so every loop is closed. One observer is on the edge, so there is nothing relative to be unsure of, and Theorem 1 says that nothing is shared. Give every link the weight 1 at rest and one half in motion. There are two turns and four motions, so each link is then at rest or in motion with equal chance. Now put the sign $(-1)^{x\cdot y}$ on the amplitude, where $x\cdot y$ counts the places $i$ at which link number $i$ is in motion in both rows. No weight changes. And $n$ bits are shared.

- For bit strings and every $n$ **[Lean]**: take the table of amplitudes, which is $2^{-n}$ times the signs. Times its transpose it is $2^{-n}$ times the unit table, and all its squares are alike (`signs_can_tie_n_links`). Its rank is $2^n$ (`signs_reach_the_full_rank`). Its amplitude is a product of $n$ factors, each of which reads one link on either side, while its weight is a product of $n$ constants (`the_amplitude_is_n_factors_and_the_weight_is_constant`).
- For the six permutations: part `chains` works out the whole table for one to four links. It finds 1, 2, 3 and 4 bits, against 0 with all signs plus. The links read as they are have nothing in common in either case.
- The signed amplitude does not change when any observer turns its private frame: part `turns`, over all 36 arrangements and all 8 choices of turns, for one link a side. So the sign does not depend on anyone's private frame.

The bit is whole only where rest and motion are equally likely. With the note's own weights one signed pair shares 0.842808, 0.910795 and 0.049205 bits at weight of motion 1, 0.3 and 0.02.

The signs of this example reach far, and GPT says that this is meant so. Link number $i$ inside is tied to link number $i$ outside, and the longest such tie spans all $2n$ links. That is how $n$ bits come about. One sign on the echoes of two links that meet at the edge adds one bit at most (section 5). L forbids neither.

A sign is not the most that can be done. Take two links with all 36 weights alike, and for the phases the table whose entry in row $j$ and column $k$ is $jk$ sixths of a full circle. Then $\log_2 6=2.584963$ bits are shared with one observer on the edge. Two links with six values cannot share more.

**In the note's own web.** The hole is not only in webs made for it. Take the web of test 2 of `check_edge.py`: five observers, with its own weights. Observer 0 is inside, 1, 2 and 3 are on the edge, and 4 is outside. Link 01 joins 0 and 1, and so on. Add one sign, on the echoes of link 01 inside and link 14 outside. No weight changes, and the amplitude respects every private turn. All numbers are in bits.

| Weight of motion | The edge | Positive roots, as in the note's check | With the one sign on echoes | With a sign that sees the turn itself |
|---|---|---|---|---|
| 1 | 5.169925 | 5.169925 | 6.012733 | 5.586941 |
| 0.3 | 3.183460 | 3.183460 | 3.370714 | 4.105162 |
| 0.02 | 2.000618 | 2.000618 | 2.000619 | 3.000602 |

The second column is what `check_edge.py` prints in nats: 3.5835, 2.2066 and 1.3867. In every column the links read as they are have just the edge in common.

**Rare motion does not close the hole.**

- *Under L alone.* The last column has a sign on the same two links that tells the two turns apart. No weight changes, so L allows it. Its surplus goes to one whole bit as motion becomes rare.
- *If the amplitude has to respect private turns as well.* The sign on echoes does, and its surplus shrinks with the motion: 0.84, 0.19 and 0.0000006 bits. For one given web it has to. Turns connect all closed webs at rest, so the amplitude is the same on all of them. But this says nothing of webs that grow. At any fixed amount of motion GPT's rows share as much as one likes, if they are long enough.

A sign on links 12 and 14 adds nothing. Link 12 joins two edge observers, so both sides can read it.

**A caution about the published test.** At weight of motion 0.005 the web with the sign on echoes shares more than its edge by $5.2\times10^{-10}$ nats. `check_edge.py` passes whatever is under $10^{-9}$. So a signed web would pass it. A pass at nine places is no proof of equality.

### 2.2 Theorem 2 [F]

Theorem 2 says: if $s$ of the weighted loops have links on both sides and links take $N$ values, then $S(R)\le s\log N$.

**With no loop across.** In the two rows above no loop has links on both sides. So $s=0$, and the bound says that nothing is shared. $n$ bits are.

**GPT's triangle.** One loop across the edge, with signed links on two tails. Here the amplitude gets the factor $t$ where the loop closes. So it closes with chance $t^2/(t^2+5)$, and $t=1$ is no preference. The bound for one loop is $\log_2 6=2.5850$ bits.

| Stiffness $t$ | The loop closes with chance | The triangle alone | With one signed link on each tail | With three |
|---|---|---|---|---|
| 2 | 0.444444 | 0.6601 | 1.6601 | 3.6601 |
| 10 | 0.952381 | 2.4330 | 3.4330 | 5.4330 |
| 100 | 0.999500 | 2.5835 | 3.5835 | 5.5835 |

The triangle alone stays under the bound. The tails add their bits, however stiff the loop is.

**In the note's own web for open loops.** This is test 3 of `check_edge.py`: one loop across, limit $\log 6=1.792$ nats, which is 2.5850 bits, with rank at most 6. With positive roots we get the published numbers again: 0.000, 0.803, 1.259 and 1.267 nats. Here the stiffness is the note's own $\beta$: the weight of a loop gets the factor $e^{\beta\chi}$, where $\chi$ counts the fixed points of its value, and $\beta=0$ is no preference. The middle two columns are at weight of motion 0.3. With no weight changed:

| Stiffness $\beta$ | Signs at random, bits | The best of 64 signs on echoes | The same where motion costs nothing |
|---|---|---|---|
| 1 | 3.58 to 3.67 | 2.2238, rank 16 | 2.9784, rank 16 |
| 3 | 2.85 to 3.22 | 2.3419, rank 16 | 3.7784, rank 16 |
| 12 | 2.87 to 3.13 | 2.3434, rank 16 | 3.7940, rank 16 |

The signs on echoes respect every private turn. At weight of motion 0.3 they break the step of the proof, rank 16 where it allows 6, and stay under the limit in bits. Where motion costs nothing they break the limit too.

## 3. What L alone still gives

Two things hold for L as published, if the link values lie in a finite group, all loops are closed, both sides are connected, and every echo runs along one link, out and back (section 4). Let $e$ list how the edge observers stand to the first of them, and let $p_e$ be the chance of $e$. That each side can read $e$, and that for a given $e$ every arrangement of $R$ goes with every one of $C$, are steps 2 and 3 of Theorem 1\* in section 5. They do not use L.

**The edge is a floor [D].** Both sides can read the edge label $e$ along their own paths. So the state falls into one block for each value of $e$, and

```math
S(R)=H(e)+\sum_e p_e\,S_e ,
```

where $S_e$ is what is shared within block $e$. This holds for every pure state on such webs, with L or without. It is the boxed formula of GPT's note, and the split of Donnelly has the same shape (section 12). So $S(R)\ge H(e)$. The published equality becomes a lower limit. It is an equality exactly if every block is a product, and L does not make it one.

**The rule for records [D].** Read every link as it is. What the records of the two sides then have in common is exactly $H(e)$. Under L the weights within a block are a part for $R$ times a part for $C$. So once $e$ is known the records of the two sides are independent, and each side knows $e$. In part `closed` this holds in every case, also with signs at random: 3.1835 bits in common where 3.8951 bits are shared. In part `many` it holds for 120 webs drawn at random, and so does the formula above.

So the published Theorem 1 is true of records. It is not true of what is shared, which a turned question can bring out.

**No ceiling from the edge.** Under L alone nothing limits what is shared in terms of the edge. What is left are limits that every pure state obeys, and they do not speak of the edge. No more is shared than the doubt about either side's own records, and so no more than the smaller side can hold. The weights fix the first of these. They do not tie it to the edge. In the note's own web both can be reached, with equal weights and phases in sixths of a full circle: 7.754888 bits, which is $\log_2 216$, against an edge of 5.169925 (part `most`).

## 4. The mended premise

> **L\*. The amplitude of a web, with its signs and phases, is a product of factors: one for each link, which reads only that link's value, and one for each small loop, which reads only that loop's value. There is no other factor.**

- **It asks more than L of the signs, and less of the sizes.** The two tables of section 1 show that L does not give L\*. Nor does L\* give L as the note words it. In L the factor of a link reads its echo. In L\* it may read the whole value. Where the sizes in L\* read echoes only, square it, and L follows.
- **GPT has this form already,** as the example in section 4 of its note, with echoes for the links. We make it the premise.
- **It is enough, and more than Theorem 1 needs.** That theorem needs only that each block is a product. GPT's test of four amplitudes says just when that is so. Take the part of the table of amplitudes $\Psi(r,c)$ that belongs to one $e$, any two of its rows $r,r'$ and any two of its columns $c,c'$. The block is a product exactly if $\Psi(r,c)\Psi(r',c')=\Psi(r,c')\Psi(r',c)$ each time. We then say that the *rectangle* closes. It is enough to test the rectangles through one entry that is not nothing. L\* is a simple rule for the whole web that makes it so.
- **One for each link.** This is the *echo* of L. In `ECHOES.md` an echo goes out and back along one link. The factor of a link may read anything about that link's value, its echo included.
- **No other factor.** Any factor that reads a link of $R$ and a link of $C$ can tie them. GPT asks for echoes along one link, and says that whatever else crosses has to be checked by itself. Here is what can go wrong. The table of phases in section 2.1 is such a factor, at one observer. And it needs no sign. Take a positive factor on the echo between an observer inside and an observer outside. It runs along two links, through an edge observer. In the note's web, with all else free and a weight of one tenth where the two are in motion, 6.256036 bits are then shared against an edge of 5.169925, and even the records have 5.938198 in common (part `twolink`). So an echo along two links has to be shut out of L as well, and the rule for records in section 3 needs that too. Section 6 of the note names this danger for weights that tie the deep inside to the far outside.
- **A loop's own value.** What one reads off a loop depends on where one starts to go round. Move the start along a link, and the value changes by what that link carries, which may be a motion. So it is not enough that turns leave the factor alone. L\* leaves open where a loop is started. If a factor does not depend on the start, it reads each piece by its product alone, and a piece that several loops have in common counts once. If it does depend on the start, one counts loop by loop (section 5, point 3).
- **A small loop.** The note does not say how small a small loop is, and neither does L\*. For Theorem 1\* it does not matter. The limit of Theorem 2\* holds for loops of any length too. It can matter for the step from that limit to an area (section 5).
- **A local amplitude.** Where we say this below, we mean L\* and nothing weaker. A factor that reads two links that meet is short, and it is still not allowed.
- **The reason.** The note says of L: *If they come from records matched along each loop, they are. That is a reason and not a proof.* The clocks of `WHY_SPEEDS_AGREE.md` give the chance of a match. A chance is a weight. So that reason supports L, and it says nothing about signs. We have no reason for L\* other than that the theorems can be proved from it. It is a further premise.
- **What the note said L forbids.** *A region that had been slowly filled with partners of outside records would violate it.* That is true of L only where the partners show in the records. A sign that ties two links is a partnership that no record shows.

## 5. The two theorems, mended

### Theorem 1\* (closed loops) [D]

Take a web whose links carry values in a finite group $G$. Let all loops be closed, the large ones too: the amplitude is nothing wherever some loop is open. Then every observer $i$ has a frame $h_i$, and the link from $i$ to $j$ carries $h_ih_j^{-1}$. This closing is a premise of its own, and is not counted among the factors of L\*. Split the links into two sets $R$ and $C$, each connected. Call every observer that touches a link of both sets an edge observer. Let there be $b\ge1$ of them, numbered 1 to $b$. The whole is in a pure state, the arrangements of link values are orthonormal, and $S(R)$ is the entropy of the links of $R$ when the links of $C$ are traced out. On the closed webs let L\* hold. Then

$$S(R)=H(e),$$

where $e$ lists the relative values $e_i=h_ih_1^{-1}$ of the edge observers $i=2,\dots,b$, and $H(e)$ is the doubt about $e$ under the weights.

*Proof.*

1. The link values fix the frames up to one common factor on the right, $h_i\to h_ig$.
2. $R$ is connected and touches every edge observer. So the links of $R$ alone fix $e$: go along a path in $R$ from observer 1 to observer $i$. The same holds for $C$.
3. Fix $e$. Let $R_e$ be the arrangements of $R$'s links in which every loop within $R$ closes and which read $e$, and $C_e$ the same for $C$. Every pair from $R_e$ and $C_e$ fits together to exactly one closed web. For choose frames on each side with $h_1=1$. They agree at every edge observer, and the two sides have no other observer in common. So the closed webs with label $e$ are all the pairs in $R_e\times C_e$.
4. On closed webs every loop has the same value, so the loop factors of L\* are one constant. What is left is a product over links, and every link lies on one side. So on $R_e\times C_e$ the amplitude is a factor for $R$'s links times a factor for $C$'s links.
5. Hence $`|\Psi\rangle=\sum_e\sqrt{p_e}\,|R_e\rangle|C_e\rangle`$ with unit vectors. By step 2 they are orthogonal for different $e$, on both sides.
6. This is a Schmidt form, so $S(R)=H(p_e)$. $\square$

This is the published proof, with *amplitude* where it said *weight* in step 4. The loop factors do nothing in this theorem.

Each link belongs to one side here, and a side may be asked any question about its links. That is the note's choice, and we keep it. In gauge theories there are other ways to say what belongs to a region, and the entropy depends on the choice ([Casini, Huerta and Rosabal, 2013](https://arxiv.org/abs/1312.1183)). GPT says this too.

Part `closed` draws complex factors at random, one for each value of each link, in three webs. What is shared equals the edge each time: 3.8953 and 3.8953, 2.3002 and 2.3002, 0 and 0. Part `many` does the same for 120 webs drawn at random, with doubled links and links along the edge. A helper's own code did it for more than five thousand, over seven small groups. We ran that code again, and no web broke the theorem. It is not in this folder. In whole numbers, with factors $a+bi$: each of the 36 blocks of the note's web is a full product, and every rectangle through one entry closes exactly. That closing rectangles through one entry that is not nothing make a product is `rectangles_iff_product` **[Lean]**.

**The split into turns and speeds.** The note goes on to $S(R)=(b-1)\log|K|+H(\text{speeds on the edge})$. This is a statement about weights alone, and L\* does not give it. Let the turns $K$ be a group inside $G$. Then it is enough that no weight changes when an edge observer other than the first is turned, $h_i\to kh_i$ with $k$ in $K$. With the note's weights that is so, since an echo does not see a turn. One gets

$$H(e)=(b-1)\log|K|+H(s),$$

where $s$ lists the **sets $Ke_i$**. The word *speeds* has to mean these sets, and a bare echo can merge them. GPT saw this. We add the numbers for two other readings. All in bits, for the note's web, from part `split`:

| Weight of motion | The edge | With the sets $Ke_i$ | With the sets $e_iK$ | With the bare echo: at rest, or in motion |
|---|---|---|---|---|
| 1 | 5.169925 | 5.169925 | 5.169925 | 3.836592 |
| 0.3 | 3.183460 | 3.183460 | 3.226078 | 2.954419 |
| 0.02 | 2.000618 | 2.000618 | 2.000635 | 2.000585 |

The note's own check uses the sets $Ke_i$ (`check_edge.py`, line 46). Its sentence that the old formula $(b-1)\log|G|$ returns when motion costs nothing shuts out the bare echo, and fits both kinds of set. The row at 0.3 tells these two apart. So the formula is right as the script reads it. The words *speeds on the edge*, and the script's comment that an echo sees only at rest or moving, point to the last column, which is too small.

**What each premise is for.**

- *A group.* The note says *a finite set*. Its proof writes $h_ih_j^{-1}$.
- *Both sides connected.* A region in pieces that cannot read the edge together can share less than the edge label holds. A region of two links that do not touch shares 0 bits where the label holds 2.584963 (part `apart`). If the whole web is connected, pieces can only lower it **[D]**. Let $t$ list what each piece of $R$ can read of $e$ by itself. Under L\* the links of $R$ are in one state for each $t$, and these states are orthogonal for different $t$. So $S(R)\le H(t)$. And $t$ can be read off $e$, so $H(t)\le H(e)$. Part `pieces` shows it in two webs.
- *Every observer that touches both sides counts.* Leave one out of $e$, and $H(e)$ comes out too small.
- *No factor across.* See section 4.

### Theorem 2\* (open loops) [D]

Here no loop needs to be closed, and no side connected.

Let the amplitude have the form

```math
\Psi(r,c)=A(r)\,B(c)\,\prod_j F_j\big(\xi_j(r),c\big),
```

where $r$ and $c$ are the arrangements of the links of $R$ and of $C$, and each $\xi_j$ is a record of $R$'s links with at most $n_j$ values. Then the table $\Psi$ has rank at most $\prod_j n_j$, and

$$S(R)\le\sum_j\log n_j .$$

*Proof.* Rows with the same records are multiples of one common row. So the rank is at most the number of values of all the records together. Entropy is at most the log of the rank. $\square$

The first step is checked for bare tables over any field **[Lean]** (`the_rank_is_at_most_the_records`, `the_rank_is_at_most_n_to_the_s`). The second step is standard and not in Lean. This is section 4 of GPT's note, and it is the count by which tensor networks obey an area law (section 12).

**What it says of a web under L\*.** The factors of links read one side each. The only factors that read both sides belong to loops with links on both sides. Cut such a loop into its pieces: runs of links on one side. If the loop's factor does not depend on where the loop is started, it reads $R$'s links only through the product along each of its pieces in $R$. So

$$S(R)\le s\log N,$$

where **$s$ counts the pieces in $R$** of the loops that cross, and **$N$ is the number of values that the product along a piece can take**. A piece that several loops have in common counts once. In a group that is so also if they go through it in opposite directions, for then the one product is the inverse of the other. For links in a finite group, $N$ is at most the size of the group. The same holds with the pieces in $C$, so one may take the smaller count.

Part `mended` draws complex factors for links and loops: 1.7891 bits for one loop across, with limit 2.5850, and 3.3301 for two, with limit 5.1699.

**A limit by pieces is not yet an area.** It is one only if the pieces that cross grow no faster in number than the edge. Short loops, few at each place, are one way to have that. Long ones will do if they are sparse enough. GPT asks for this too, as control of the number and the sizes of the records. L\* does not give it, and the note takes it for granted.

GPT's repair already counts pieces and their values. What we add is that the published display fails on both counts even when every amplitude is positive, and a third point.

1. **Pieces, and not loops.** The published display counts loops. Its proof ends: *A loop crossing more often counts once for each piece.* On this point the proof is right, and the display is not. Take one loop that crosses four times, with the note's own weight for a loop and all amplitudes positive. It shares 3.856505 bits at stiffness 3 and 3.918296 at stiffness 12, where one loop would allow 2.584963. Counted by pieces the limit is 5.169925. A free link on each side that joins its two pieces changes nothing.
2. **Values of a piece, and not of a link.** Let links take two values, the swaps (0 1) and (1 2). They are no group, and a piece of two links takes three values. One loop across that closes then shares 1.251629 bits, above $\log_2 2=1$. With the four values in motion as link values it shares 2.251629, above 2 (part `count`). So *links take $`N`$ values* is enough only where a piece has no more values than a link, as in a group. This bears on section 5 of the note, where real speeds are cut into cells. Cells are not closed under products. We have not looked into what that does.
3. **Where a loop is started.** Let a loop's factor depend on where the loop starts, and let it start inside a piece of $R$. Then it reads that piece in two parts, and not by its product alone. In our example two loops have one piece of $R$ in common. Counted once, that piece allows rank 6. If both loops start inside it, the rank is 18 where only turns leave the factors alone, and 28 for factors at random (part `start`). There are three ways out. Start every loop where it crosses, between two pieces. An edge observer is not enough, for one can sit in the middle of a piece, if other links of $C$ touch it. Or ask that no factor change when its whole loop is turned or set in motion, $g\to kgk^{-1}$ for every $k$ in the group. That is the same as not to depend on the start. The note's own check does that: its weight for a loop counts fixed points. Or count loop by loop, and never once for several loops. In a finite group, with $N$ the size of the group, that count holds wherever the loops start: a loop that starts inside a piece of $R$ can be counted by its pieces in $C$, which are as many, and the rank of an entrywise product of tables is at most the product of their ranks. In the example it allows rank 36.

### Less than L\* is enough for a limit [D]

With closed loops one can let further factors in and count them. Let the premises of Theorem 1\* hold, but let the amplitude have further factors. Let factor $j$ read the links of $R$ through a record of at most $m_j$ values, and the links of $C$ as it likes. Then

$$H(e)\le S(R)\le H(e)+\sum_j\log m_j .$$

This is the count of Theorem 2\* inside each block, put into the formula of section 3. Here $H(e)$ is the doubt under the weights of the whole amplitude, the further factors included. A factor that is only a sign or a phase leaves it as it was. Any other can move it.

Part `extra` shows three cases. One sign that reads the echoes of two links has $m=2$, so it adds one bit at most. The $n$ signs of GPT's rows add $n$ bits to an edge of nothing, which is all that this allows. A sign that reads whole values can add more. Let it be minus where two links at one observer carry the same value, with all weights alike. Then 2.281036 bits are shared, and one observer is on the edge.

So a limit in terms of the edge does not need L\*. Signs may cross, if they are few at each place of the edge and each reads few values. What L\* gives is the equality.

A physicist would ask for something else in place of L\*. One way is that the state be made from the plain web of closed loops in a few short steps. That should give a limit of this kind, with signs allowed, and no equality. Another is that it be the state of lowest energy of a law that acts locally and has a gap. For that a general proof is known on a line ([Hastings, 2007](https://arxiv.org/abs/0705.2024)), and in the plane for a special class ([Anshu, Arad and Gosset, 2021](https://arxiv.org/abs/2103.02492)). We have worked out neither for webs.

## 6. The two edges

The note opens with a paragraph that was added on 16 December. It ends: *Where what parts share adds up, how unsure a part is can be counted on its edge, link by link **[Lean]** (`sharing_adds_iff_edge` ...). We read that count as the area.* `WHY_AREA.md` has the same paragraph.

The Lean theorem speaks of any measure of doubt on the parts of a finite whole of places. In it, what two parts share is the doubt of the one, plus the doubt of the other, less the doubt of both together. For the two sides of a pure whole that is twice our $S(R)$. So a signed pair counts 2 here, and half of it is the one bit of section 1. **Sharing adds** if what a part shares with two others together is what it shares with each of them, added up. Let a part and what lies outside it always be equally unsure, and let the empty part have no doubt. Then sharing adds exactly if the doubt of a part is a count over pairs of places, one inside and one outside, each pair counting half of what its two places share. The theorem knows no web, no link values, no amplitude and no L. So the hole does not touch it.

But its edge and the edge of a web are two things, and they differ in both directions (part `ring`).

- **Sharing adds, and the count is not the edge of the web.** Take the two signed rows, with each link as a place. Sharing adds exactly. The count over the cut is $n$ bits: 2.0000 for two links a side. The web has one observer on its edge, and its edge label holds nothing. This is GPT's point.
- **The web is closed and plain, and sharing does not add.** Take four observers in a ring, with links of two values, all loops closed, equal weights, all signs plus, each link a place. One link shares 1 bit with two others together, and 1 bit with each of them alone. So sharing does not add, and the theorem gives no count. A helper found the same in the note's own web.

The paragraph names its condition: *where what parts share adds up*. Two things it does not say. The closed webs of these two notes need not meet that condition when the links are the places. And where they do, the pairs that the theorem counts need not be the edge observers. That the two edges agree, for some reading of what a place is, is a further step. It is not shown.

## 7. Our check of GPT's correction

We checked the version of 20 December, and found no mathematical error in it. GPT changed it on 21 December, after it had seen an earlier state of this draft. We have read the new version too.

| In GPT's note | What we find |
|---|---|
| Section 1: the signed rows share $n$ bits with one observer on the edge | The same, by the whole table for one to four links. For bit strings and every $n$ the algebra is checked by machine **[Lean]**: the table times its transpose, its rank, and that $2^n$ equal weights make $n$ bits. The step from the table to what is shared is the usual one, and is not in Lean |
| Section 1: every private turn leaves the amplitude as it is | The same, over all 36 arrangements and 8 choices of turns |
| Section 1: the matrices $T_g$ multiply as the group, with echo 3 and 21/4 | The same, in fractions (part `relay`). Its own script tests the two echoes, and not that the matrices multiply as the group |
| Section 2: the shares of the triangle, and 5.5835 bits at stiffness 100 | The same (part `open`) |
| Section 3: the boxed formula, with equality exactly when every block is a product | Holds in every case of part `closed`. A helper proved it again. It needs both sides to read the label, as GPT says |
| Section 3: the test of four amplitudes through one occupied entry | `rectangles_iff_product`, `anchored_rectangles_give_all` **[Lean]**. If the entry that one starts from is nothing, it fails: `the_pivot_is_needed` **[Lean]** |
| Section 3: the split with the sets $Ke_i$ | The same (part `split`) |
| Section 3: the identity for the lack of purity, and the two limits on the extra entropy | Hold in 60 blocks with weights and phases at random (part `purity`). Proved again by a helper and by its second reader |
| Section 4: the rank is at most the number of values of the records | `the_rank_is_at_most_the_records` **[Lean]** |
| Section 5: equation (1) of Verstraete and others takes positive roots | A helper confirmed it from an HTML copy of the paper |
| Section 5: with each link a place, sharing adds and the cut counts $n$ | The same (part `ring`) |

Wording and reach. Points 1 and 3 are mended in the version of 21 December. The others are for GPT to take or leave.

1. **The name of the sets $Ke_i$.** The first version called them *left cosets*. Most books call $Kg$ a right coset, and now the note does so too. With the sets $e_iK$ the split is wrong from three edge observers on: 3.226078 against 3.183460.
2. **Holes.** *If supports have holes, use the minors of the full matrix including zeros.* That is right. It could say more: a block with a hole, a zero whose row and whose column are both occupied, is never a product.
3. **The example in section 4.** The bound was right, and so was its count, loop by loop. One step between them was missing. The example asks only that a loop's factor be unchanged by a turn at its base. If the base lies inside a piece of $R$, the factor does not read that piece by its product alone, and the displayed form is lost. In a finite group the bound with $|G|$ for each piece still holds, by counting that loop on the other side. The note now says this: keep both parts of a piece that the start cuts in two, or count the other side of that loop.
4. **Section 2 does not say how many observers are on the edge.** There are two.
5. **What its script covers.** GPT says it itself at the end of its note: sections 1 and 2, and one family of the identity in section 3. Not covered are the boxed formula, the two limits, section 4, that the matrices $T_g$ multiply as the group, and section 5. All of these hold as far as we tested.
6. **The upper limit in section 3 is loose,** by a factor that tends to two where the lack of purity is small. A helper found this by search. It changes nothing.

**What GPT has added since,** in its folder `papers\clock-control-2026-12-20\`.

- `AreaRuns.md` proves the limit of Theorem 2\* with a side chosen for each loop, so that no piece is cut by a start, and it counts the values that the records take together. That is more general than point 3 of section 5. It also gives exact lists of weights for five examples. In one of them a loop that crosses four times shares exactly $\log_2 9$ bits. With another stiffness it shares another amount, as in point 1 of section 5. We worked the five out with our own code, and they agree.
- `AreaNotice.md` lists the lines on our pages that lean. They are the same lines as in section 8, except that we have a few more of `AREA_WITH_ECHOES.md`.
- It took over our script and our Lean file as they stood then, and says so.

What we only read: its links, its pointers, and its entry `f-echo-probabilities` in its `registry/claims.json`. Its candidate leaves the folder of *The One Law* as it is, file for file. In its local copy of *From inside* it has changed `CORRECTIONS.md` and `WHAT_IS_LEFT.md`. That is in order: *From inside* keeps a page of corrections of its own, and was mended on 18 December too.

## 8. The pages that lean, sentence by sentence

GPT named pages first. Its version of 20 December had six of the release of 17 December, and line 39 of `WHAT_IS_LEFT.md`. Its list of 21 December has the same nine pages of that release as ours. Here are the sentences. Line numbers are those of the files as they stand online.

**`AREA_WITH_ECHOES.md`**

| Line | What we said | What holds |
|---|---|---|
| 5 | *We read that count as the area.* | The theorem stands, under the condition that the paragraph names. The webs of this note need not meet it, and its count is not the edge observers of this note (section 6) |
| 9 | *This note repairs the rule, at the cost of one new premise.* | The premise that it names is not enough. Our repair rests on L\*, which speaks of the amplitude, signs included |
| 11 | *as long as no loop is weighed by anything but itself* | As long as the amplitude, with its signs, is a product of one factor for each link and each small loop, and of nothing else |
| 16 | *With closed loops and local weights, shared information is exactly that of the edge*, **[P]** | Under L it fails **[F]**. Under L the edge is a floor, and what the records have in common is exactly the edge, if every echo runs along one link **[D]**. Under L\* it holds **[D]** |
| 17 | *Slightly open loops keep an area bound*, **[P]**, same condition | Under L it fails **[F]**. Under L\* there is a limit by pieces **[D]**. That it grows like an area is a further step |
| 18 | *Finite per edge observer* **[D]** | As for lines 72 to 78 below |
| 30, 32 | Premise L, and *By a weight I mean the square of the amplitude.* | L stays as the name of what was said. The mended proofs rest on L\*. Less would do (section 5), but L alone does not |
| 34 | *A region that had been slowly filled with partners of outside records would violate it.* | True of L only where the partners show in the records. A sign that ties two links does not show there |
| 36 | *Two theorems [P]* | Under L **[F]**. Under L\* **[D]** |
| 38 | *Links take values in a finite set.* | For Theorem 1 a finite group, since the proof uses $h_ih_j^{-1}$. Theorem 2 needs no group if one counts the values of a piece |
| 40 to 46 | Theorem 1 | Theorem 1\* above. *Speeds* are the sets $Ke_i$ |
| 48 | *So for fixed $`e`$ the weight is a product of an $`R`$ part and a $`C`$ part* | The next step needs the amplitude to be such a product. L\* gives that |
| 54 | *Turning any private frame changes no weight, so turns are evenly spread given the speeds* | Stands where each link is weighed by its echo alone, as in the note. Under L\* it is a further premise. The proof uses the turns $h_i\to kh_i$ of the edge observers other than the first |
| 56 | *If motion costs nothing, every relative value is equally likely* | Stands. The old formula then returns for what is shared under L\*, and not under L alone |
| 58 to 60 | Theorem 2: *if $`s`$ of the weighted loops have links on both sides and links take $`N`$ values* | Under L\*: $s$ counts the pieces in $R$, and $N$ the values of a piece. As worded it fails even with all amplitudes positive |
| 62 | *The amplitude is a function of $`R`$'s links, times one of $`C`$'s links* | That is so under L\*, if no loop starts inside a piece of $R$ or its factor does not depend on the start |
| 64 | *This settles the case of slightly open loops, as a bound.* | Under L it does not. Under L\* there is a limit by pieces. It is an area only if the pieces that cross grow no faster in number than the edge |
| 64 | *one straddling loop gave 0, 0.80, 1.26 and 1.27* | The numbers stand. The check takes positive roots, which is a case of L\* |
| 66 | *They do not count here because they are not shared with the outside.* | Under L\* |
| 70 | *Divide the values into cells of that size, and the theorems apply approximately.* | Not looked into again. Cells are not closed under products, and the count needs the values of a piece |
| 72 to 78 | What a region shares is at most $b-1$ times a finite amount per link. *Keeping time is what makes the edge finite here.* | Under L it fails **[F]**: with one edge observer the limit is 0, and $n$ bits can be shared. What stays finite is the doubt about the edge. Under L\* it stays **[D]**, with the cells still to be worked out |
| 80 | *Theorem 1 counts edge observers and their relative values. Neither depends on who is looking.* | Stands for what is counted. The count gives what is shared under L\*, and not under L alone |
| 90 | *if frames are that sparse* **[D]** | The sum stands. That it limits what is shared rests on Theorem 2\* |
| 94 | *Its upper limit needs only L.* | L is not enough. It rests on L\* |
| 96 | *The bound now stands without smoothness.* | Under L\* |
| 98 | *Price one: L itself.* | The price is L\*. The reason given there is about chances, and says nothing of signs |
| 108 | *showed that pure states built with local weights obey an area rule* | They take the positive roots of local weights for the amplitudes. Local weights alone do not give the rule |
| 108 | *The split into edge parts follows* Donnelly | Donnelly's split also has a part for what is shared within each block. Our Theorem 1 left it out |
| 110 | *both theorems with noncommuting relays* | The script tests them with positive roots. It never tests L without L\* |

What stands untouched in that note: section 2, where the old proof breaks **[F]**. The arithmetic of section 6. The numbers of all six tests, as numbers about positive roots or about weights.

**The other pages of the release of 17 December**

| Page, line | What we said | What holds |
|---|---|---|
| `WHY_AREA.md`, 5 | *We read that count as the area.* | As for line 5 above |
| `WHY_AREA.md`, 7 | *It needs one further premise: that each loop is weighed only by its own value.* | It needs this of the amplitude, signs included, and of links as well as of loops |
| `WHY_AREA.md`, 101 | *proves a bound when weights are local* | When the amplitude is local |
| `WHY_AREA.md`, 102 | *The theorem here does not cover them.* The note with echoes *does.* | It does under L\* |
| `WHY_AREA.md`, 103 | *the cut-off version is argued only in outline* | Stands. The outline inherits L\* |
| `ECHOES.md`, 112 | *with one added premise* | With another premise than the one named there: on the amplitude, signs included |
| `ONE_AREA.md`, 18 and 41 | *Edge information is proportional to links cut*, **[D]**, *given local weights* | Not given by the note, even with a local amplitude. What is shared is then the doubt about the edge. That this doubt adds piece by piece is a further step, and it is not shown |
| `ONE_ACCOUNT.md`, 95 | *E2: area rule*, *given local weights* | Given a local amplitude |
| `WHY_GRAVITY.md`, 40 | *Extended to moving observers and slightly open loops* | Extended under L\*. That page takes E2 as assumed (its line 60), so what it derives stands as it was |
| `THE_CLOSED_LAW.md`, 70 | *Each loop is weighed only by its own value. Proved for relays with finitely many values* | Shown on paper if the amplitude is such a product, signs included |
| `THE_CLOSED_LAW.md`, 87 | *if each loop is weighed only by its own value* | If the amplitude is, signs included |
| `THE_CLOSED_LAW.md`, 92 | *The* limit *on the edge now stands alone* | Under L\* |
| `THE_CLOSED_KERNEL.md`, 225 | L is named among the six premises of *the older way* | A mention. Read L\* for L. The same line stands in the two `.tex` copies |
| `WHY_LOOPS_AGREE.md`, 114 | *A2 uses the area rule, which is itself assumed.* | No change |

`THE_CLOSED_LAW.md` has a table of what was tried and failed. This belongs in it, but the page is dated and stays as it is. The line under *Taken back on the way* does that work (section 9). `BOOSTS_COME_HOME.md` (line 73), `WHO_IS_NEXT_TO_WHOM.md` (line 94) and `WHY_LOOPS_AGREE.md` (lines 45, 125 and 127) speak of the area rule in general and not of this note.

The count of `sharing_adds_iff_edge` is also told in `THE_ONE_LAW.md` (lines 250 and 271) and `WHY_SPACE.md` (line 5). There a link is a pair of places that share, and the edge is what the count runs over. Nothing has to be mended there. But it is not the edge of a web of relays.

**The release *From inside***

| Page, line | What we said | What holds |
|---|---|---|
| `WHAT_IS_LEFT.md`, 39 | *Does the rule of areas hold with echoes?* *Yes, with one more premise.* | Not as we showed it. See section 9 |
| `WHAT_IS_LEFT.md`, 11 and 18 | *0 left that we know of*, and *no gap that we know of and have not mended* | One gap was there, in a proof. The sentences are true again once the claim is marked **[F]** and L\* stands in the list as what it is: a premise without a reason |
| `CORRECTIONS.md`, 27 | *They found no broken theorem.* | A dated record of the reading of 18 December, and it stays. This hole was not found then |

The copy in `site/llms-full.txt` is built from the pages by `site/build_discovery.py`. It is never changed by hand.

## 9. Correction of record

See the [corrections page](../from-inside-2026-12-17/CORRECTIONS.md#area-rule-with-echoes) and the [open-point list](../from-inside-2026-12-17/WHAT_IS_LEFT.md). The original version of this review proposed its own entry.

## 10. What it does to the chain

- **The main paper.** `THE_ONE_LAW.md` names neither this note nor `WHY_AREA.md`, and it never speaks of local weights. What it says about area rests on its own Lean theorems, on its bets, and for edges that have an area on a theorem of Casini's, on paper.
- **The road to gravity that stands now.** It goes through *echoes count links*, which is taken as a bet. It does not pass through this note.
- **The older theorem in `WHY_AREA.md`.** Its premise is on the state: relabelling any private frame, by the whole group, changes nothing. That gives the equal superposition of all closed webs, and the theorem stands. If the premise were weakened to *changes no weight*, it would fail in the same way as here.
- **Our drafts since *The join*.** They work out the doubt of a web itself and never use L.
- **Lean.** No theorem changes. `sharing_adds_iff_edge` is about any measure of doubt. What changes is how we read its edge (section 6).
- **What it costs.** For webs of relays this note was the one place where the rule of areas was carried to observers in motion and to loops that do not quite close. That now rests on a premise for which we have no reason. `WHY_GRAVITY.md` and `WHY_LOOPS_AGREE.md` take the rule as assumed, so what they derive stands. But `WHY_GRAVITY.md` loses a support that it names in its line 40.

## 11. Where this is weak

- **No reason for L\*.** It is asked because the proofs go through with it. Nothing here shows that it is needed.
- **We do not say which states break the rule.** Signs that tie links across the edge are allowed by L. Whether anything in nature makes them, and how many at each place, we have not asked. Section 5 says what would be enough for a limit.
- **Lean covers tables only.** [`AreaCorrection.lean`](AreaCorrection.lean) has 20 statements about bare tables. No web, link or loop is modelled, so which factor belongs to which loop is said in words. Nothing there speaks of the entropy of a table. Its tables with signs are real, so signs stand in for phases. It was compiled on this machine against Mathlib, with no error, no `sorry` and the three usual axioms. It has not run in the workflow on GitHub, which is the checker for anything published.
- **Six permutations stand in** for turns and boosts, as in the note. They are not them.
- **The proofs are on paper.** AI helpers of ours worked each one out again, and a second helper tried to break it. Nobody outside has read them.
- **Cells are not examined.** Section 5 of the note cuts real speeds into cells. They may not go through the count of Theorem 2\*.
- **The checks test examples.** Where the script draws at random it draws a few times. A pass shows that an example fits. It proves nothing in general.
- **What others wrote** we read from abstract pages and from HTML copies, through a reader that returns summaries. We compared no full text word for word, and we opened no PDF.

## 12. Who was there before

That signs can change what is shared while every chance stays as it is: this is known for models of spins.

- [Chen, Yu, Cho, Clark and Fradkin (2015)](https://arxiv.org/abs/1509.03890) say it almost in our terms. Positive roots of local weights give an area rule. A sign at random for each arrangement leaves every chance as it is, and can raise the entropy. The chances of their own example are not local: they come from a model in which every arrangement has an energy of its own.
- [Grover and Fisher (2015)](https://arxiv.org/abs/1412.3534) and [Nakata, Turner and Murao (2012)](https://arxiv.org/abs/1111.2747) work out states of equal weights with signs or phases at random. They are entangled nearly as much as can be. Grover and Fisher also find that being positive is not enough in itself for an area rule.
- GPT's pattern of signs is a graph state in the sense of [Hein, Eisert and Briegel (2004)](https://arxiv.org/abs/quant-ph/0307130), with $n$ separate edges across the cut. That is our remark. We found no source that says it of this example.
- Besides GPT's note, the nearest form of L\* that we found is in [Aizenman and Warzel (2024)](https://arxiv.org/abs/2406.10194). They prove area bounds from two things: chances that lose their link over a distance, and a phase that splits into local parts. Their condition on the phase is GPT's test of four amplitudes in other words. That again is our reading.
- [Glasser, Sweke, Pancotti, Eisert and Cirac (2019)](https://arxiv.org/abs/1907.03741) compare networks for a table of chances with networks for an amplitude whose square it is. The sizes needed can differ without bound.
- That entropy is at most the log of the rank, with one factor for each bond cut, is how tensor networks obey an area law: see [Orus (2014)](https://arxiv.org/abs/1306.2164). Theorem 2\* is that count.
- For equal weights and two values, Theorem 1\* is the boundary rule that [Hamma, Ionicioiu and Zanardi (2004)](https://arxiv.org/abs/quant-ph/0406202) proved for Kitaev's model, as `WHY_AREA.md` says. [Castelnovo and Chamon (2007)](https://arxiv.org/abs/0707.2084) give the exact state and the entropy of a model that leads away from that one. As we remember it, their state has a positive factor for each link, which would make it a case of Theorem 1\*. We read the abstract only, and it does not say so.

Two credits in the published note have to be narrowed.

- [Verstraete, Wolf, Perez-Garcia and Cirac (2006)](https://arxiv.org/abs/quant-ph/0601075) take amplitudes that are the positive roots of local weights. So their amplitude is a product of local factors. They do not claim an area rule from the chances alone. GPT saw this.
- [Donnelly (2012)](https://arxiv.org/abs/1109.0036) splits the entropy into three parts, and not two: the doubt about the labels on the edge, a part for their sizes, and what is shared within each block. None of them is negative, so the first is a lower limit. The third is just what L does not control. His labels are representations of the group on the links that are cut, and ours are relative frames. So the split has the same shape, and not the same labels. [Van Acoleyen and others (2016)](https://arxiv.org/abs/1511.04369) and [Han (2025)](https://arxiv.org/abs/2510.26922) state the same kind of split. We have not matched Donnelly's parts to ours term by term.

We have not found the hole stated for webs of relays or of frames. That rests on about six searches and is no proof that nobody has.

## Checks

- [`AreaCheck.py`](AreaCheck.py): twenty parts, 34 lines, all pass, in about half a minute. `python AreaCheck.py` runs all of it, and a part can be named. It needs numpy. Its output is kept in [`AreaCheck.txt`](AreaCheck.txt). Every number in this note that names a part is printed there.
- [`AreaCorrection.lean`](AreaCorrection.lean): 20 statements, compiled here.
- The published `check_edge.py` still prints its six passes. They are passes for positive roots.
- Thirteen helpers read the pages and worked the claims out again. Four of them had a second helper set against them. Three more then read this draft against the pages, the proofs and GPT's note, and made 65 remarks. Nearly all led to a change. A last one read what had been rewritten, and found 13 things more. They are mended. An earlier round of eight was stopped by a usage limit before it could report. What only a helper found, and we did not run again, is marked as such above.
