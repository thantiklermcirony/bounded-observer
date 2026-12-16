# The Closed Kernel: a candidate theory of everything, in form, from the position of a bounded observer

**Daniel John Murray** · The Bounded Observer · Working paper, 17 December 2026

## Abstract

Physics is usually written as if seen from outside. No one has ever been there. This paper removes the outside view and keeps only what a bounded observer inside nature has: records, and round trips that let records be compared. Nature is then defined as the whole web of bounded records that agree wherever they overlap, and four rules say which webs are possible. Three of the four turn out to be one law: *nothing is ever less than nothing, however many alike travellers go*. From the rules come quantum records and whole-number capacities. With named further premises come Born's rule, $3+1$ light cones, changes of observer, curvature and, to first order, Einstein's equation. The path then returns to its start: whatever travels through such a world comes home as a record that obeys the rules it left with.

We show where a theory of this kind must end. Given its rules, every statement about the world is true in all permitted worlds, false in all, or true in some and false in others. The first kind is the theory. The second is excluded. The third can be settled only by looking, or by adding a new premise. So the theory closes in *form* and stays open in *content*. The proof is mostly plain logic, and machine-checked.

This is a candidate and not a confirmed theory. The key reconstruction theorem, that the rules give quantum records and nothing else, is machine-checked for any number of observers. Whether its formal statement says what we mean awaits independent review. Several steps to gravity rest on premises that are stated but not proved. The theory does not give the kinds of matter or the constants, and none of its predictions is made by it alone.

## 1. How to read this paper

Each claim carries a mark.

| Mark | Meaning |
| --- | --- |
| **[Lean]** | Checked by the Lean proof assistant, with no gaps |
| **[P]** | Proved on paper under stated premises, or a standard theorem |
| **[D]** | Derived on paper, awaiting independent review |
| **[H]** | A premise about nature: a bet |

A proof, by machine or by hand, shows that a conclusion follows from its premises. It cannot show that nature meets them. That is why no statement about our own universe is marked [Lean].

## 2. One deletion

The usual picture has a complete world, with observers who each sample part of it. That picture is drawn from a place no one can occupy. We delete it and ask what is left.

> **Nature is the whole web of bounded records that agree wherever they overlap.**

Nothing that worked is lost by this. One map, one clock, one ruler and one list of facts come back where they hold, each as a special case in which something inside is exactly nothing **[Lean]** (`THE_ONE_LAW.md`, section 8). Why the outside looks so natural all the same is told there too. It is how the inside looks to whoever is slow, stays near, and asks only what many have noted.

An observer can go out, return and compare. So what can be known is a value $W(g)$ for each closed loop $g$. If a trip is made from its other end, we call it the *echo* $`g^*`$. Going back is not always undoing.

**Four rules** say what the values can be.

1. **No starting point.** A loop has the same value wherever it is entered, and no observer's place is special: $W(gh)=W(hg)$.
2. **No negative chances.** $`\sum_{i,j}\bar c_ic_jW(g_i^{*}g_j)\ge0`$ for all complex weights $c_i$.
3. **Bounded.** No record can tell endlessly many things fully apart. For each observer there is some number of loops at which the signed sum over all ways of joining them is zero.
4. **No outside ignorance.** Every record has a twin within nature that holds whatever it lacks.

The rules are premises. Rule 2 is written with complex weights for convenience. Section 4.1 shows how far real ones go. Rule 4 is a claim about nature that a classical world would violate. Boundedness alone gives neither.

The first three rules are one law, as section 4.1 shows. We keep them apart here because they are easier to read one at a time. `THE_ONE_LAW.md` starts from the one law and is the main paper.

## 3. The loop

This is the whole argument in one table. It starts with an observer, goes out through physics and comes back.

| Step | Statement | How it is known |
| ---: | --- | --- |
| 1 | An observer holds bounded records and can only go out, return and compare | Definition |
| 2 | Round trips obey the four rules, three of which are one law | Premise **[H]** |
| 3 | So records are quantum, with whole-number capacities, and chances follow Born's rule | **[Lean]**, for any number of observers. For Born's rule, with what section 4.1 asks of chances |
| 4 | The smallest record that tells two things apart has the shape of the $3+1$ light cone | **[Lean]** |
| 5 | That record carries direction between all observers (S1). What is empty gives nothing. And near enough, every place is almost empty (S2) | Premises **[H]** |
| 6 | Every change of observer keeps the interval, if it changes no scale | **[Lean]** |
| 7 | An echo measures relative speed: never below 2, and 2 only at rest | **[Lean]** |
| 8 | Curvature has sharp values above the smallest scale | **[D]**, with a premise (`WHY_SPEEDS_AGREE.md`) |
| 9 | Content costs capacity. In a whole, doubt is counted on the edge, link by link, if what parts share adds up | **[Lean]** |
| 10 | With the premises of step 5 the clock of every edge has one pace, doubt sits on the edge, an empty ball is as unsure as its room allows, and Einstein's equation holds to first order | The last step is checked by machine **[Lean]**. The way to it from the premises of step 5 is partly on paper, and section 4.4 names the joints |
| 11 | A record carried through any such web returns as a pure turn, and round trips obey rules 1 to 3 | **[Lean]** |
| 1 | So an observer is back where this table began | |

Steps 4, 6, 7 and 11 are joined in one machine-checked theorem, `there_and_back`. It starts with observers who hold the smallest record and are joined by changes of observer. It shows what they find on the way out, and that what comes home obeys rules 1 to 3. Each link keeps the interval and carries one observer's own unit of time to the other's. That is a premise, and it is why only a turn comes home. Otherwise the links are free, so the theorem covers webs that are curved as well as flat. A second theorem, `line_moves`, shows that it applies to observers in real relative motion and is not true only of an empty case.

**What this loop is and is not.** It is a closed chain of reasoning in which every link is marked: checked by machine, proved on paper, worked out by us, or a premise. It is *not* a machine-checked proof of physics from nothing. Step 3 uses rules 1 to 3, which are premises. Steps 5, 8 and 9 carry premises about nature, and step 10 leans on those of step 5. That its links fit together as told has been checked by hand only. Rule 4 is not part of the theorem for step 11.

**A shorter circle [Lean].** The theorem `the_circle` needs no premise about space. Start with places, links and echoes, and walk the loops. What they say fixes the world, up to private names. Whatever rules 1 to 3 let them say is a world. In each of these worlds a loop whose value is not zero, set against its echo, leaves a turn and nothing else. So the rules list every world and never say which one is ours. The last question, *which world is this?*, is the first one again: go round, come back and look. `WHAT_A_LOOP_LEAVES.md` tells this in full.

## 4. The forward path

### 4.1 Records are quantum

**Theorem 1 [Lean].** Take any number of observers, even endlessly many, and the links between them. The values $W$ of their round trips obey rules 1 to 3 if and only if each observer $x$ has a whole number $n_x$, and each link from $x$ to $y$ is an $n_y\times n_x$ complex matrix, with staying put as the unit matrix, joined links multiplied, the echo as conjugate transpose and $W$ as the trace. The numbers $n_x$ are fixed by the values. The matrices are unique up to one private frame for each observer.

**Capacity is not put in.** Rule 3 says only that each observer is bounded somewhere. Let one of $k+1$ trips be staying put. Then the signed sum is $W(1)-k$ times the sum for the other $k$. So the bound steps down until it meets $W(1)$, and $W(1)$ must be a whole number $n$ **[Lean]**. The sum is zero at $n+1$ trips and not at $n$ **[Lean]**. Capacity is exactly how many things can be told apart.

Rule 3 is asked of each observer separately. No bound is placed on the whole web, so nature may be endless while every record in it is finite.

**Theorem 1″, two rules are enough [Lean].** Ask rule 2 of any number of travellers at once, who may finish in one another's places. Then rule 3 follows, and so does the whole number $W(1)$. Rule 1 and this form of rule 2 hold exactly when the links are complex matrices, as in Theorem 1.

*Why.* Let $k$ travellers stay put, with a minus sign for each exchange of places. Rule 2 then says $n(n-1)\cdots(n-k+1)\ge0$, with $n=W(1)$. For every $k$ at once, that forces $n$ to be a whole number. At $k=n+1$ the product is zero, and then every signed sum of that size must be zero too.

*The price.* The travellers must be alike, exchanging places twice must be the same as not exchanging them, separate loops must multiply, and staying put must have a value. The second holds wherever two travellers can pass each other freely. It can fail on a thin sheet, where sizes that are not whole numbers are allowed. So rule 3 can be read as a bound, or as the statement that travellers are alike. The method is known from particle statistics and graph theory [13, 14].

**One law is enough [Lean]** (`one_law_iff_quantum`, `one_law_for_a_web`, `one_law_everywhere`). Rule 1 need not be asked either. Ask only rule 2, of crowds of every size. Travellers may start anywhere, and trips that do not close count as nothing. In a web without end, ask it of every finite part. Then every record is bounded, no loop has a starting point, and the links are complex matrices. So rules 1 to 3 are one law:

> **Nothing is ever less than nothing, however many alike travellers go.**

*Why.* Take the last size at which the signed sum is not always zero. There, let one traveller at a time also make the trip $g$, and add up the results. That comes to the old sum times one number, $W(g)$. Numbers do not mind in which order they are multiplied, and so $W(gh)=W(hg)$.

*Sketch.* Rule 2 turns loops into operators on a space built from $W$ itself. Rule 1 gives them a trace. Put one projection of weight $t$ in every place of rule 3, and it becomes

$$t(t-1)(t-2)\cdots(t-n)=0 .$$

So every part of a record has a whole-number weight too. Rule 3 also makes every combination of trips solve a polynomial, so it can be split into least records that split no further. These carry into one another, and the carries are the entries of the matrices. The trace then fixes them. For many observers, all links are first gathered into one algebra in which each observer holds a corner. Endlessly many are reached through their finite parts, since each entry of each matrix is bounded by the value of an echo. The machine-checked proof is in `Reconstruction.lean`, `Web.lean` and `Capacity.lean`, in `formal/InsideKernel/`.

> **Weights come in whole units, in quanta, because no bounded record can be fractionally present.**

Classical records satisfy rules 1 to 3. Rule 4 excludes a purely classical world: a definite classical pair has definite parts **[Lean]**, so classical uncertainty must come from outside. A definite quantum pair can have fully uncertain parts **[Lean]**. Much of rule 4 is mathematics: every part is one side of a larger whole. That whole is the only one, up to names on the other side, if the part can do everything that fits into its room and the whole is cut in two equal sides **[Lean]** (`every_part_is_cut_from_a_whole`, `the_way_back`). What is left of the rule is the bet that nature supplies such a whole.

**Where complex numbers come from.** Suppose an observer has only real numbers: real values, real weights, and an echo with the same value as its trip. Rules 1 to 3 then still give the quantum form **[Lean]**. But the records could be of real, complex or quaternionic type. What decides is whether records can be held together.

**Theorem 1′ [Lean].** Hold two records together, using real values only. Suppose that

- neither disturbs the other: a trip in one and a trip in the other can be joined in either order,
- the whole equals its overlaps: every joint reading is a combination of pairs of local ones,
- each has readings that do not commute, and no reading splits the first into separate sectors.

Then the first contains an element $J$ that commutes with everything in it, with $J^2=-1$ and echo $`J^{*}=-J`$. It is unique up to sign, and everything in the record is a reading plus $J$ times a reading.

*Why.* Let $k$ and $l$ be changed in sign by the echo, one in each record. Their joint $kl$ is unchanged by it, so it is a joint reading. If the first record carried no mark of direction, $kl$ would be unrelated to every pair of local readings, and the whole would exceed its overlaps. So it must carry one, and the mark commutes with everything in that record. Its square is a negative number.

> **$i$ is the mark of which way round a trip was made.**

The echo reverses it, which is complex conjugation. Its sign is not fixed, and that is the freedom behind the Möbius loop of section 4.2. If the pair is undivided and made only of local trips, both records have the same $J$ up to sign **[Lean]**. The conditions can be met: two two-level quantum records meet them **[Lean]**.

Independence of the two records is not assumed. If the first is undivided and the other does not disturb it, their readings are independent **[Lean]**.

This does not remove every assumption. It trades complex weights for two records that can be held together without disturbing each other, and for the paper's own definition, that nature is its overlaps. The link between complex numbers and wholes fixed by local readings is known in other forms, as in Barnum and Wilce. Renou and others showed that real and complex quantum theory predict different results for independent sources [12]. So nature can be asked, if the sources can be shown to be independent, which is disputed (`THE_ONE_LAW.md`, section 16).

**A second route [D].** Four related principles about states and readings give complex quantum records without assuming complex weights (`WHY_QUANTUM.md`). Real and quaternionic records fail because the whole would not equal its overlaps. The arithmetic of that count is **[Lean]**, for records of capacity three or more joined to a yes/no record, which on this route has four independent readings.

**Chance.** Given the record $P$ an observer now holds, the chance of $Q$ is

$$p(Q\mid P)=\frac{W(PQ)}{W(P)} .$$

This is Born's rule, with everything in $P$ weighed alike. Now let someone be sure of a record $P$ of weight 1. In their chances, let staying put count as one, and let no mixture of trips, set against its echo, come out below zero. And where no loop can tell a difference, not even between mixtures, let their chances tell none either. Then they reckon like this and in no other way **[Lean]** (`only_one_chance_rule`). We put no further state of the world behind it. That is a reading and not a theorem. An observer is a record that loops pass through. What more it takes to be a mind is asked in `THE_ONE_LAW.md`, section 13.

### 4.2 Many observers

**Theorem 2 [Lean].** Hold any finite number of records together, two or more. Suppose that none disturbs another, that each is undivided and has readings that do not commute, and that every joint reading is a combination of local ones, one from each record. Then they combine by the quantum tensor rule, and in no other way:

- they share one $i$,
- every joint trip is a combination of local trips, one from each record,
- local values multiply, as complex numbers,
- there is no relation beyond those the local records force.

The whole is again undivided, so it is a record of the same kind. The conditions can be met for every number of records **[Lean]**.

Nothing is assumed about independence, about which joint states are allowed, or about what remains when some records are left out. Entanglement is not added either. It is what the tensor product already contains.

*Why.* Compare each record with everything it does not disturb. Seen from that record, all the rest is a central mark, so it can only be a multiple of $1$ or of $i$. That makes the values multiply. Once they do, the overlaps fix everything else.

The theorem needs a joint chart, a place where all the records can be held. An older argument, from states and readings, reaches the same rule with two further premises **[D]** (`COMPOSITES.md`). Separate charts can merge exactly when they never promise more than one joint chart could pay **[P]**.

Two observers can also disagree about which root of $-1$ is called $i$. Round a ring, the product of those disagreements does not depend on labels, and if it is $-1$ no shared convention exists **[Lean]**. This is a Möbius loop: one trip reverses, two restore. Whether nature has any is open.

A further step extends rule 1 from single loops to the whole web: no viewpoint counts more than another. Then whoever is inside is in one web that is no mixture of others. One law holds throughout it and can be learned from any place in it **[D]** (`WHY_ALIKE.md`).

### 4.3 Space, time and motion

The smallest record has two alternatives. Write it as

```math
X=\begin{pmatrix}t+z&x-iy\\x+iy&t-z\end{pmatrix},\qquad \det X=t^2-x^2-y^2-z^2 .
```

Its cone of possible records has the shape of the light cone of $3+1$ spacetime, and every change of observer $X\mapsto gXg^\dagger$ with $\det g=1$ keeps the interval **[Lean]**. This match is old, going back to Weyl and Penrose. What makes it *our* space is a premise:

> **S1 [H].** One universal kind of smallest record carries direction, and a clock rate, between all observers.

> **S2 [H].** Near enough, every place is almost empty. Small loops leave little, and neighbours leave nearly the same. And four counts can name the places nearby.

Then, near enough, what small loops leave adds up, and a loop with half the steps each way leaves a quarter **[Lean]** (`little_adds`, `half_each_way_leaves_a_quarter`). Near any place steps almost add, and one may speak of a smooth space **[P]**. Only where small loops leave nothing at all do steps add exactly. That space is flat, and its places and distances can be rebuilt from loops **[P]**. But no finite list of checks can confirm that one lives there, because every check has some width **[P]**. For steps told by one number a machine has checked the like **[Lean]** (`flat_is_never_shown`). An earlier version of this paper took S2 to say that steps add. That was flat space put in first, and it would have left nothing for gravity to be. Exchanging $i$ and $-i$ becomes a mirror **[Lean]**.

A link between observers splits into a turn and a boost. Carry a record along it, and let each end tell it against its own unit of time. Then only the turn is left **[Lean]** (`carried_step_is_turn`). The boost appears in the echo:

```math
W(g^*g)=2\cosh w\ \ge2,
```

where $w$ is nothing at rest and grows with the speed **[P]**. The echo is never below 2, and 2 exactly at rest **[Lean]**. *Speed is how far an echo fails to come back as it left. A tide is relative speeds that do not add up round a loop.*

**What moves.** The table of a step is a smallest record, so one can ask how unsure it is. A step that takes the time $t$ and goes as far as $r$ has two weights, $t+r$ and $t-r$. Speed is the evidence for the one against the other, read as difference over sum. Own time is the root of their product, so it is what is left open. Light is sure: one of its weights is nothing. So it has no time of its own, and nobody can go along with it **[Lean]** (`speed_is_evidence`, `own_time_is_shared`, `light_is_sure`, `someone_goes_along_iff`). *Whoever has time of their own is a part*, if rule 4 holds for a step too **[H]**.

### 4.4 Gravity

By rule 3, an observer holding record $P$ can tell apart only $W(P)$ further things, so

$$\log W(P)=\log n-I(P).$$

Capacity lost equals information held **[Lean]**. And an edge needs no space. Take a whole, so that both sides of every cut are equally unsure. Where what its parts share adds up, how unsure a part is can be counted on its edge, link by link **[Lean]** (`sharing_adds_iff_edge`).

**Two rulers.** Every cut gives each of its sides a clock, though it may stand still. Change what a side holds by a little, and to first order its doubt grows by as much as the reading of its clock does **[Lean]** (`first_law_of_the_cut`). Nobody inside has a yardstick. They have two rulers. One is a count: how unsure is a part about what lies behind its edge? The other is an echo: a length is half the time that it takes. A *ball* is a small region that someone draws round themselves, by any rule they like, and its *room* is a count of how many much smaller balls, all with the same short echo time, fill it. The rest follows Jacobson's path.

**What is empty gives nothing.** How could anyone inside find out that a place is empty? By trying to win something there: do with things whatever can be undone, and see whether they have become cheaper. So this is the premise: *nothing, not even room, can be won from what is empty by anyone who moves steadily, however many alike copies they take* **[H]**. *Steadily* means one of three things: floating freely, so that no push is felt; feeling one even push that never turns; or staying in a small ball. Going round in circles does not count.

The premise has the form of the law. Take a part that rules nothing out, and let its things not all cost the same. Then three sentences say the same. Nothing can be won from it. Its own clock, if it goes at all, reads what its things cost, at some pace and never backwards. And the part is as unsure as that cost allows **[Lean]** (`empty_gives_nothing`).

Whoever floats freely has nothing cut off, and learns that steps turn one way only and that all messages without mass keep one speed **[Lean]** (`a_whole_gives_nothing_iff`, `one_cone_for_all`). Two more things go in there: someone can move at every speed below that of the fastest message, and what a thing costs whoever moves is reckoned as Landau did (`THE_ONE_LAW.md`, section 9). Whoever feels one even push stays at an edge, and learns that the edge's own clock is the motion which carries them along, at some pace. The pace is the same for any two who stay there and have nothing to do with each other, if nothing can be won from both together **[Lean]** (`one_pace_for_all`). Whoever stays in a ball tries to win room, and learns that an empty ball cannot be packed any tighter. Now weigh its inside and its edge each for itself, and bring in a little content at the same room. Then, to first order, what content adds to the doubt inside it takes from the doubt at the edge **[Lean]** (`nothing_to_win_is_at_rest`, `empty_iff_balance`).

And let what is empty look alike to all who move. If the doubt about a stretch of it is a finite number, and obeys the rule of overlap that [Lieb and Ruskai](https://doi.org/10.1063/1.1666274) proved for every quantum record **[P]**, it does not depend on how long the stretch is. It sits at the two ends **[Lean]** (`doubt_sits_on_the_edge`). With a finest grain it may still grow (`THE_ONE_LAW.md`, section 9). For edges that have an area, [a theorem of Casini's](https://arxiv.org/abs/hep-th/0312238) says the same **[P]**.

**From steps to turns.** Let steps differ a little from place to place, in any way at all, and reckon to first order. Then there is exactly one way to carry directions along that keeps every interval and leaves no gap at any small loop. So the steps fix every turn, and with it what every small loop leaves **[Lean]** (`steps_tell_turns`). Between two neighbours who go the same way lies a ladder of such loops, and the gap between them bends at every rung by what that rung leaves **[Lean]** (`ladder_bends`). What small loops change at the edge of a small ball is made of such ladders, added up in all directions. The ball itself, as it is where loops leave nothing, comes with the interval, and so with S1. Compare balls with the same echo time, and everyone finds one and the same number, though what one finds inside depends on how one moves. Compare balls with the same room, and everyone finds Einstein's table as they see it, by whatever rule the balls were drawn **[Lean]** (`same_echo_time`, `same_room`).

**Half way round the loop.** At a finite cut, carry a thing half way round the loop, and it has arrived on the other side **[Lean]** (`half_a_round_swaps`). A step of light that leads inward for this side leads outward for the other. So half way round it has to become its own opposite. And steps turn one way only, because nothing can be won from what is empty. That leaves the clock of the cut exactly one pace, $2\pi$ to one **[Lean]** (`inward_iff_two_pi`). `THE_ONE_LAW.md`, Theorem 16, lists what goes in. Many books get this number by walking round a circle that nobody inside has ever seen. [Davidson](https://arxiv.org/abs/funct-an/9505002) did without one in 1995, and none goes in here. With the number comes the warmth of every edge (`how_hot_an_edge_is`), and moving is letting the clock of a cut run (`moving_is_the_clock`) **[Lean]**.

Now let the clock of a small ball read what its steps cost, counted through small faces. Let costs add as steps do and grow in proportion to the face, let small changes change little, and let no small box make more than its room is worth. Then one table $T$ holds all that these clocks read **[Lean]** (`clocks_read_one_table`). Of six premises that an earlier version had, three are left:

| Premise **[H]** | In plain words | What became of the older ones |
| --- | --- | --- |
| **One light** (S1) | One kind of smallest record carries direction, and a clock rate, between all observers | That all messages without mass keep one speed now follows from the next one |
| **What is empty gives nothing** | Nothing, not even room, can be won from it by anyone who moves steadily, however many alike copies they take | *Inward* and *Empty* are this sentence, put to whoever goes along an edge and to whoever stays in a ball. *Links* follows nearly: if finite doubt adds along an edge that is the same all along, it counts what echoes count, $\eta$ to one (`one_ruler_on_an_edge`). The two rulers agree about every region of a whole exactly if sharing adds and links are of one kind (`two_rulers_agree_iff`) |
| **Near enough, every place is almost empty** (S2) | Small loops leave little, and neighbours leave nearly the same. And four counts can name the places nearby | *No gap* is no premise, since there is always exactly one way without one. *Every place* is part of this sentence |

**The joints.** At some points this way is not checked by machine. Casini's theorem is on paper. Weighing the inside of a ball and its edge each for itself is taken over from Jacobson. Which clock a small ball has, and that it reads what its steps cost, has been worked out for light. For some other kinds of content the second seems to fail. And the cut with the pace $2\pi$ has endless room, while rule 3 makes every room finite. On trips up to any given length a finite room can leave the same, but nobody has yet carried that nearness through to Einstein's equation (`THE_ONE_LAW.md`, sections 9 and 16).

**Gravity theorem [Lean], conditional** (`at_rest_iff`, `gravity_from_steps`). Compare balls with the same room. At a place, let $K$ tell what small loops leave and $T$ what the clocks of small balls read, as above. Two rulers can agree there, and empty balls can be as unsure as their room allows, for everyone who moves, exactly if

```math
K_{bd}-\tfrac12\,K\,g_{bd}=8\pi G\,T_{bd},\qquad G=\frac1{4\eta}.
```

Here $K_{bd}$ is the table of small loops with one pair of places added up, $K$ is what is left when everything is added up, and $g$ is the table of the interval. And let this be so at every place. Then what goes into a small box comes out. The two-way statement about empty balls is Jacobson's, of 2015 [2].

> **Gravity is the price of content. What you hold, you pay for at the edge.**

**No space was put in first.** The tables have four rows because four numbers tell a step, which is S1. In the proofs four counts name a place. They say which step leads where, that two steps in either order end at one place, and nothing of how far it is. That places nearby can be named like this at all is part of S2. How large the balls are cancels, and no formula for what loops change in them is taken from a book. Everything is told to first order, beside a world at rest. That is no flat space behind ours. It is the case in which loops leave nothing, and by S2 we are never far from it. What even an empty world may leave is not counted. That is the constant $\Lambda$. We put in that it is the same at every place and for everyone, and its size is content. An earlier version of this section compared balls with the same echo time, and there it was wrong. `THE_ONE_LAW.md`, section 9, tells that story, and says why the same room is the right comparison and why nothing comes from nothing.

Ordinary content attracts because a larger edge can hide more, so that $\eta$ is above zero. Gravity is weak because an edge holds a great deal. What is empty may be charged for. If the charge is the same at every place and for everyone who moves, nobody can tell it from $\Lambda$, and only the two together can be looked up **[D]**.

**The older way.** Our first version reached the same equation through a smooth space. It had six premises, named A1′, L, O, A′, B and E4, and one of them was a formula for what a ball of given size costs. Some papers of this folder still speak of it, above all `ONE_AREA.md`. The last step of that way is machine-checked: if the formulas for a small ball are given, and the account balances for everyone who moves, the equation follows **[Lean]** (`einstein_of_one_account`, `gravity_from_the_cut`). But it put a space in first, and nothing above needs one.

## 5. Where the theory ends, and why there

### 5.1 The argument

Let the rules permit a collection of worlds. Take any statement about the world.

**Theorem 3 [Lean].** Exactly one of three things holds: the statement is true in every permitted world, false in every one, or true in some and false in others. (The collection is not empty.)

| Fate | What it is | Who settles it |
| --- | --- | --- |
| True in all | **Form** | The rules, without looking |
| False in all | Excluded | The rules, without looking |
| True in some, false in others | **Content** | Looking, or a new premise |

**Theorem 4, the ending is unique [Lean].** A body of statements that claims nothing false of any permitted world, and leaves out nothing the rules settle, is exactly the form. There is one such body and no other.

**Theorem 5, more means a new premise [Lean].** Adding any statement that is not form removes at least one permitted world. It is then a new hypothesis and needs its own test.

**Theorem 6, content exists [Lean].** Some values are not fixed. A loop may carry any turn, so worlds that all obey the rules disagree about its value. For a single clock there are as many worlds as there are amounts of turning (`clock_worlds`). The rules do not fix a record's capacity either.

Theorems 3 to 5 are plain logic and hold for any rules. Theorem 6 is about ours. So the ending is not a choice of style. Given its rules, a theory of this kind *must* close in form, *cannot* close in content, and has nothing between the two except further premises. This is the capstone's completion criterion applied to the programme itself: a law fixes exactly what is constant across all its permitted worlds.

### 5.2 Why it does not end another way

| Proposed ending | What it needs | Why it fails from inside |
| --- | --- | --- |
| One equation that gives every number | The rules permit one world only | They permit many (Theorem 6). Choosing one is a new premise |
| One complete list of all facts | An observer who holds it | No part fixes the state of the whole **[P]**. One table of all answers gives a Bell value of at most 2 **[Lean]**. Experiments find more |
| The likeliest world | A fair weighing of separate worlds | Weighing them needs a place outside them |
| A chain of axioms with nothing left to look up | No content | Content exists (Theorem 6) |
| No ending at all | Form that changes as facts arrive | The form is fixed once the rules are. Only content grows |

The fourth row is not Gödel's theorem. It is simpler: some things are facts and not consequences.

### 5.3 What this says about our own claims

The test applies to us as well, and it corrects an easy overstatement. **Space and gravity are not part of the kernel.** A web whose records are joined by turns of capacity three obeys the rules and has no light cone common to all. A scrambled web obeys them and has no near or far. So the three premises of section 4.4 are true in some permitted worlds and false in others **[D]**. By Theorem 5 they are new premises.

| Layer | What is in it | Status |
| --- | --- | --- |
| **Form** | Bounded quantum records, whole-number capacity, one form of law throughout, no complete inside view | Fixed by the rules |
| **Structure** | Born's rule, $3+1$ spacetime, two rulers that agree, Einstein's equation to first order | Fixed by the rules *and* named premises |
| **Content** | Values of constants and masses, kinds of matter, the largest capacity, the beginning | Found by looking |

### 5.4 Is this how it finishes?

At this level, before the laboratory, yes, with one condition and one warning.

- **The condition** is that Theorem 1 says what we take it to say. It is what makes the form quantum. A machine has checked the proof. A human must still check that the statement means what this paper claims.
- **The warning** is that the ending is relative to the rules. A theory cannot prove its own premises. It can only lose them, if some record is found that breaks one.

From here the theory can change in three ways only. A premise in the middle layer is replaced by a weaker one. A rule is broken by observation. Or content is measured. None of these is the work of finding a deeper equation of the same kind.

## 6. What it does with less

| Subject | Usual starting points | Here |
| --- | --- | --- |
| Quantum theory | Complex Hilbert space, observables, Born's rule, the update rule, unitary change, tensor products | Rule 4, and one law, whose wording already contains complex mixtures, echoes and alike travellers. For Born's rule, what section 4.1 asks of chances. For composites, records that can be held together, with the whole equal to its overlaps |
| Special relativity | Four dimensions, the signature, Lorentz symmetry, flat space, energy that is never negative | S1, and that nothing can be won from what is empty. Besides, someone can move at every speed below that of the fastest message, and reckons costs as Landau did (section 4.4) |
| General relativity | Smooth space, metric, equivalence principle, field equation | The same, and that near enough every place is almost empty, with four counts to name the places nearby (S2). Besides, the inside of a small ball and its edge can be weighed each for itself, its clock runs as that of light does and reads what its steps cost, and the one constant left over, $\Lambda$, is the same at every place (section 4.4) |
| Law everywhere the same | Assumed | Its form follows from the one law. Its numbers are the same too **[D]**, if no viewpoint in the whole web counts more than another (section 4.2) |

**A fair count.** For quantum theory the right column is hardly shorter, though matrices and Born's rule come out and do not go in. For space and gravity three sentences are left, with what the table adds to them and the joints that section 4.4 names. Each of them asks much, so we do not lean on the count. The gain is of another kind. Someone inside can try each of the three. No space, no formula for a ball and no $2\pi$ is put in first. Four numbers for a step and names for the places nearby do go in. The strength and sign of gravity get a meaning. And separate subjects rest on one idea, that there is no outside.

**What it does not do.** It does not replace the Standard Model, chemistry or cosmology. It does not derive which forces or particles exist. Where quantum theory has been tested, this account says the same, by construction. For gravity it reaches Einstein's equation to first order, under three bets and partly on paper.

## 7. Paradoxes, and the reason they cancel

It is easy to claim too much here, so we fix the test first.

> **A paradox is cancelled only if its contradiction needs something no inside observer can have:** two records that can never be held together, or a quantity that changes no record. If it can still be stated from inside, it stands.

There is a reason to expect such a thing. The law has worlds in it, so no contradiction can follow from it. If one turns up, something was added, and in every lawful world at least one of the things added is false **[Lean]** (`paradox_names_an_extra`).

| Puzzle | What it needs from outside | Verdict |
| --- | --- | --- |
| Particles out of each other's reach seem to share answers fixed in advance | One table of all answers, including unasked ones | **Cancelled.** No such table fits the experiments, unless a choice can act where it cannot reach, or the table already knows what will be asked. This is Bell's theorem |
| Time seems to stop for the universe as a whole | A clock outside the universe | **Cancelled** in a model: time lies between the two sides of a cut **[Lean]** (`time_is_between`). For nature **[H]** |
| A demon who knows everything could predict itself | A part that holds the whole | **Cancelled [Lean].** Whatever things say about their own kind, one question about it is answered by none of them (`no_full_portrait`). And whoever could read the whole off themselves could never hear news (`portrait_iff_no_news`) |
| Boosts seem to exceed what bounded records allow | That going back always undoes going out | **Cancelled [Lean]** (`there_and_back`, `moving_observers_obey_the_rules`) |
| Wigner's friend: two observers hold conflicting facts | One chart with both facts | **Cancelled, at a price.** Events are no longer absolute |
| Empty space has vast energy and little gravity | An absolute zero of energy | **Half.** The constant alone is not a fact, since nobody can tell it from $\Lambda$ (section 4.4). The small value of both together is unexplained |
| Why time has a direction | An arrow in the whole | **Half.** A closed whole has none **[Lean]**. Whoever sees only a part can find one **[Lean]**. Why ours points as it does is unexplained |
| The constants look finely tuned | A view of all possible worlds | **Moved.** They become content, to be measured |
| Why one outcome happens | Nothing | **Stands** |
| Is information lost in black holes? | Doubt that belongs to nothing | **Half.** Rule 4 says that nothing is lost, and that is a bet. How it comes out is open |
| What is infinite at a singularity | A space that is smooth all the way down | **Half.** Every place has finite room, so we expect that nothing is. But no theorem here is about a singularity, and what is there instead is open |

The first five share one cause, the outside view, and one deletion removes them all. The fourth was a puzzle inside this programme and not a famous one. The one that stands, and the four halves, show that the method is not a way of making every problem vanish. Other views of quantum theory, especially relational ones, cancel some of the same puzzles.

## 8. How it can lose

| Test | It loses if |
| --- | --- |
| Records | A record of independently measured capacity $n$ tells more than $n$ things apart, or an unsettled quantum outcome proves predictable |
| Rule 4 | Information is lost beyond any environment that could hold it, as in fundamental collapse |
| What is empty | Somebody who moves steadily wins something from it. For instance, two kinds of messages without mass go at two speeds, or something fast is slowed down by what is empty |
| The clock of an edge | Cut a cold thing at rest in thought. At the distance $x$ from the cut, the clock of the part passes anything but $2\pi x$ in each unit of its time, the fastest message counted as 1 |
| Gravity between two masses | A clean experiment that should see gravity entangle them finds that it does not |
| Interferometers | A length fluctuation of the $\sqrt{\ell_PL}$ kind is confirmed |
| Alikeness | A constant of nature varies from place to place, with no deeper fixed law |
| Finite room | Two observers out of each other's reach do better in a test than finite rooms side by side can. Such tests exist, but none is small enough to run yet |

Most of these would also defeat standard physics. **No prediction here is made by this theory alone.** `THE_ONE_LAW.md`, section 16, lists the main bets of this account, each with what would lose it.

### Must it predict something new?

No. There are two ways to improve on a theory. One is to predict what it does not. The other is to remove something it never needed and show that the rest still follows. In 1905 Einstein's account of moving bodies predicted what Lorentz's already did. It removed the frame at absolute rest, and effects that had needed explaining became what one should expect.

This paper makes a move of the second kind. It removes the outside view. Quantum theory then describes what round trips can tell a bounded observer. Space as a container is a picture drawn from outside. The puzzles begin when the first is read as a description of the second.

All of this stands on a bet, but so does the usual picture. It bets that a space, a time and a list of facts were there first, and nobody inside can check that. The bet was placed so long ago that it no longer looks like one. So the question is not *bet or no bet*. It is how many, what they explain, and whether they can be lost.

That choice has a price. No experiment can favour this account over another that predicts the same. It has to be judged in other ways:

- **Is it correct?** Theorem 1 is machine-checked. The steps marked [D] are not.
- **Does it need less?** For quantum theory, hardly. For space and gravity there are fewer sentences, but each asks much (section 6).
- **Does it explain more?** It gives one reason for several puzzles, and it leaves others standing (section 7).

It can still lose, as the table above shows. And it stays incomplete where it rests on premises: records that can be held together without disturbing each other, rule 4 itself, and everything named in sections 4.3 and 4.4. Removing one of those would count for more than a new number.

### The same rules in other fields

Rules 2 and 3 are in daily use in fields that rarely cite one another: counting points on curves, colouring graphs, reading crystals, quark mixing, radio images. `PATTERNS.md` runs one meter on them, and `LEAPS.md` carries the same checks to eyes, minds, an AI and living networks. `ONE_LOOP.md` gives one identity that we read behind most of them: a loop counted from outside equals the same loop counted from inside **[Lean]**. `WHAT_A_LOOP_LEAVES.md` then asks what a loop can leave over **[Lean]**, and tries the answer on a sundial, yeast, populations, the expanding universe and music. It also says when what crosses a cut is one number, and shows that no ruler is needed to tell **[Lean]** (`one_number_iff_loops_close`).

The search also reached an open puzzle. Qubits on several quantum computers fail the size test, and no cause had been found. By rules 1 to 3, if a qubit has only its two levels, the reason cannot be a hidden record with fixed odds that only one half of a run reads **[Lean]**. Something that both halves share can be. On one machine, IQM Garnet, the simplest candidate predicts the large failures without being shown them **[D]**: each pulse leaves a little of itself in the next. On IBM's Torino the raw runs show a different one **[D]**: a hidden switch sends a few runs in a hundred wrong from start to finish. It predicts, without being shown them, how the failures change on all five failing qubits. The qubit's own last answers help to set that switch, though the test takes every run to start fresh. By our estimate they write 30% to 67% of the failure **[D]**. On two other IBM machines our own blind test found no such switch, so it is a fact about Torino. The rest is open. These are findings about machines. Ordinary quantum theory says the same, so it does not favour this account.

### The laboratory door: the rescue window

The programme has one claim that does not wait for new physics. In a cell under oxidative stress, three return rates, measured while the cell can still recover, should give the time left for rescue:

$$t=\frac{2}{r_m}\left[\arctan\frac{r_i}{r_m}+\arctan\frac{r_R}{r_m}\right],$$

with nothing fitted. That one may go beyond an edge for a while and still come back, by how far and for how long, was shown by Ritchie, Karabacak and Sieber [23], and for equal states before and after the formula is the border found by Enache and others [24]. What the programme adds is that three return rates are all one has to measure, and that the two states may differ. The mathematics is machine-checked in the programme's public library. The biology is untested in living cells, and the manuscript is under review at a journal. A look back of the programme at published yeast data, in November 2026, was mixed: the shape held, the timing did not.

A first try was on public data, yeast at the edge of collapse. Of our eight locked predictions four failed and two passed. Two could not be tested, the formula among them, because that experiment stops at the edge. The number that four readings would give, here fitted to many pairs of days, came down to about 4 there, as the law asks of any such tipping point. But the prediction we had locked about it failed, and our forecast of the edge from the safe side came out half as high again as the truth (`patterns/YEAST.md`). A second try, on cyanobacteria under ever stronger light, passed none of its six locked predictions (`patterns/CYANO.md`). We had taken the light that comes through the water for the size of the crowd in it, and something else in the water moves faster. A law that knows nothing but an edge came close in both vessels, but only after the fact, and the record ends before either fall is complete.

**What success would and would not show.** It would show that a bounded system's distance from its edge can be read from inside, by how it returns. That is the programme's central practice, and it would be a real result. It would *not* confirm the quantum or gravitational kernel. The formula comes from how systems behave near a tipping point, and it would hold whether or not the four rules describe nature. The two share a law but not their premises. Take the tangent of $r_m t/2$ and the formula says that two return rates, in units of the third, add by the minus sign. That is the law of the turn, which is also the one-number core of the Singularity Inversion Hypothesis **[Lean]** (`sih_adds`). Before the edge the same law has the plus sign, and there it is the Universal Hyperbolic Law (`WHAT_A_LOOP_LEAVES.md`, section 3).

## 9. The machine-checked part

The folder `formal/` contains 810 named theorems in Lean 4 with Mathlib, or 1,110 with the smaller steps inside their proofs. There are no gaps, and the audit finds only the standard axioms of Lean.

| Covered | Main theorems |
| --- | --- |
| Where the theory ends | `three_fates`, `fates_exclusive`, `ending_unique`, `extra_premise_removes_world`, `values_not_fixed`, `capacity_not_fixed` |
| The rules give quantum records, and only those | `bounded_web_iff_quantum`, `web_rules_iff_quantum`, `RecordWeb.unique`. For one observer: `rules_iff_quantum`, `QuantumWeb.unique` |
| Two rules are enough | `two_rules_iff_quantum`, `SideWeb.whole`, `SideWeb.bounded` |
| One law is enough | `one_law_iff_quantum`, `one_law_for_a_web`, `one_law_everywhere`, `start_is_free`. If staying put counts as one, the law for two travellers already says that loops just multiply: `two_are_enough` |
| The skeleton | `the_whole`, `the_cut`, `the_part`, `the_clock`, `time_is_between`, `the_way_back` |
| Where chance comes from | `little_turns_quarrel`, `quarrel_meter`, `quarrel_needs_endless_ways`, `only_one_chance_rule` |
| Every road | `every_road`, `every_trajectory`, `closes_after_iff`, `flat_sheet` |
| What a view from outside would take | `outside_view_iff`, `one_clock_iff_strangers`, `flat_is_never_shown`, `endless_room_is_never_shown`, `order_free_is_a_list`, `sharing_adds_iff_edge`, `law_by_counting`, `paradox_names_an_extra` |
| Why the outside looks so natural | `written_down_is_a_list`, `nobody_can_tell_the_order`, `told_elsewhere_missing_here`, `many_marks_leave_nothing`, `slow_ones_share_a_clock` |
| The clock on the wall | `wall_clock_iff_balance` |
| What the law leaves open | `nothing_is_lawful`, `worlds_side_by_side` |
| Who can find anything out | `no_whole_of_the_law_finds_out`, `finder_is_one`, `storey_needs`, `there_is_a_last_looker` |
| Whose notes are they | `only_looking_back_gets_there`, `exchange_their_notes`, `who_does_not_look_does_not_care`, `its_edge_is_not_up_to_us` |
| Yesterday and tomorrow | `balance_iff_notes_tell_both_ways`, `notes_tell_both_ways_iff_every_loop` |
| Living water | `no_return_faster_than_the_pump`, `no_fall_faster_than_the_pump`, `near_an_edge_one_number_is_enough` |
| The size test, and what a failure means | `meter_reads_size`, `overlap_table_zero`, `secret_of_readings`, `secret_of_preparations`, `shared_secret_shows`, `secret_size` |
| Links to other fields | `curve_iff`, `two_answers_no_direction`, `three_answers_direction` |
| What a bounded observer cannot do alone | `always_wrong_somewhere`, `no_full_self_portrait`, `echo_keeps`, `world_corrects` |
| Full and edge | `full_is_edge`, `one_rest_without_a_feeding_loop` |
| One loop, from outside and from inside | `outside_is_inside`, `count_from_outside`, `edge_is_root`, `same_steps_same_loops` |
| Rule 3 has no rivals | `only_sign_rule`, `odds_of_the_rule` |
| What a memory can learn from its own checks | `diary_is_regions`, `kept_unless_it_goes_round` |
| When one number crosses, and in which currency | `one_number_iff_loops_close`, `currency_unique`, `uhl_has_one_currency` |
| Form and not content | `every_size_allowed` |
| Webs of quantum records obey rules 1 to 3 | `no_starting_point`, `no_special_viewpoint`, `no_negative_chances`, `capacity_rule` |
| Whole-number capacity and weights | `capacity_whole`, `capacity_exact`, `capacity_unique`, `whole_number_weight` |
| Classical parts and quantum twins | `classical_parts_definite`, `twin_share_uncertain` |
| No master table: finitely many lists of answers, written down beforehand and mixed in any way, cannot give the agreement $\cos(x-y)$ for all $x$ and $y$. That a quantum pair gives it is textbook **[P]** | `master_table_bound`, `quantum_exceeds_table`, `small_cut_without_a_list` |
| Why complex numbers | `RealWeb.quantum`, `Joint.complex`, `Joint.shared`, `pair_joint`. The count: `real_count`, `quaternionic_count` |
| How records combine | `Held.joint`, `HeldAll.tensor_rule`, `HeldAll.undivided`, `held_all_exists`. For two: `Held.tensor_rule` |
| The Möbius loop | `twist_invariant`, `twist_obstructs`, `mobius_is_mirror` |
| Light cone, boosts and echoes | `det_event`, `interval_invariant`, `carried_step_is_turn`, `echo_eq_two_iff` |
| What moves | `speed_is_evidence`, `moving_clocks_go_slow`, `own_time_is_shared`, `light_is_sure`, `someone_goes_along_iff`, `the_straight_way_takes_longest`, `a_full_turn_leaves_a_sign` |
| Content and account | `content_costs`, `one_account` |
| What is empty gives nothing | `empty_gives_nothing`, `a_whole_gives_nothing_iff`, `one_cone_for_all`, `one_pace_for_all`, `nothing_to_win_is_at_rest`, `no_fixed_crowd_is_enough` |
| Why doubt sits on the edge | `doubt_sits_on_the_edge`, `one_ruler_on_an_edge` |
| What small loops leave adds up, near enough | `little_adds`, `half_each_way_leaves_a_quarter` |
| From steps to turns | `steps_tell_turns`, `where_is_a_name`, `pairs_alike` |
| What small loops make of a ball | `ladder_bends`, `same_echo_time`, `same_room`, `one_price`, `only_one_clock_for_a_ball` |
| Half way round the loop | `half_a_round_swaps`, `inward_iff_two_pi`, `there_is_such_a_cut`, `how_hot_an_edge_is`, `moving_is_the_clock`, `two_clocks_differ_by_a_step` |
| What the premises about gravity come down to | `two_rulers_agree_iff`, `clocks_read_one_table`, `empty_iff_balance` |
| Gravity, if its premises hold | `gravity_from_steps`, `at_rest_iff`, `what_goes_in_comes_out`. With an account in place of empty balls: `rulers_agree_iff`. With the table left open: `gravity_from_two_rulers`. The older way: `einstein_of_one_account`, `gravity_from_the_cut` |
| The loop | `there_and_back`, `line_moves` |
| The shorter circle | `the_circle`, `same_world_iff_same_loops`, `clock_worlds` |
| What a loop can leave over | `what_a_loop_leaves`, `outside_view_iff`, `no_arrow_in_the_whole`, `whole_leaves_a_turn`, `part_twist`, `no_start_iff_unsure` |
| One law with two signs | `reading_mul`, `uhl_adds`, `sih_adds`, `one_stone_both_laws`, `runaway_is_zero` |
| Six statements that are one, and a finite "now" | `floating`, `finite_now`, `WebRules.cut` |
| What to measure | `four_shadows`, `balance_iff_every_loop`, `steps_hide_what_loops_show`, `loops_iff_readings` |

**One detail for a reader.** In the main theorems, rule 3 is written step by step: the first trip either closes alone or joins one of the others. The theorem `joined_eq_signedSum` proves that this equals the signed sum over all ways of joining, for any values at all. `web_rules_usual` states the rules with that sum.

**Not covered:** rule 4 as part of Theorem 1, the second route to complex records in full, composites with no joint chart, merging of charts, sharp curvature, the area rule, the step in section 4.2 from no special viewpoint to one law throughout the web, that the links of section 4.4 fit together as told there, and the source of its premises. Python checks test examples of these. They do not prove them.

## 10. What is missing

- Independent review of any of this, starting with whether the Lean statement of Theorem 1 says what is meant.
- A reason, from loops alone, for the three premises of section 4.4. Why is there one light for all? Why is what is empty for one empty for all? And why is every place, near enough, almost empty? A smooth space is what the last one looks like. It is not derived.
- A conflict between rule 4, which always needs a larger system, and a largest cosmic horizon. `THE_ONE_LAW.md`, section 6, asks less: a record and its twin together need no further one.
- Motion whose speed is itself uncertain.
- A reason why records can be held together without disturbing each other. Complex numbers and the tensor rule both rest on it.
- The constants, the kinds of matter, the early universe, why the arrow of time points as it does, single outcomes, and why anything is felt.

A list of ideas that were tried and failed is in `THE_CLOSED_LAW.md`.

## 11. Place in the programme

The capstone and its eight companion papers assumed homogeneity, self-duality and a link between readings and generators, and it stated that its closure was operational and not a derivation of physics. This manuscript does not change those papers. It offers reasons for several of their premises and uses the capstone's completion criterion to say where the programme ends. `THE_ONE_LAW.md` gives the same theory from its shortest statement, with the map of every road that leads on from it, what a view from outside would take, and what is left to run. `PROGRAMME_MAP.md` places every paper.

## Credit

Nearly every component is known. The trace identities are due to Frobenius, Procesi and Razmyslov. Related reconstructions of quantum theory are by Hardy; Chiribella, D'Ariano and Perinotti; and Barnum, Wilce and others. Relational views are due to Rovelli, and timeless ones to Page and Wootters. Asking which assumption buys which piece of the usual picture is an old way to work. Ehlers, Pirani and Schild did it for the geometry of spacetime in 1972, and Rovelli has a table of this kind for time alone. Space from two-level records was studied by von Weizsäcker, and by Müller and Masanes. Webs without special viewpoints are due to Aldous and Lyons.

Gravity from horizon capacity is due to Jacobson. So is the statement, of 2015, that small empty balls are as unsure as their room allows, for everyone, exactly where Einstein's equation holds. Bueno, Min, Speranza and Visser carried it to other theories of gravity, to first order. A relative of it, for balls on the edge of a curved world, is in Faulkner and others, and a version for empty space, checked by machine, is reported by Kaplanski. That half a round of the twist swaps the two sides is Tomita's and Takesaki's, and that a step leads inward exactly if it arrives half way round as its own mirror image is in Longo and Witten. That the clock of an edge has only one pace is in Borchers, and the way back is in Wiesbrock. Davidson showed that of three things any two give the third, if a mirror turns every step into its opposite: steps turn one way only, they lead inward, and the clock keeps this pace. That inward steps which turn one way only force the pace was checked by machine in Davis's library hilbert6 and by Basa, both in 2026. That only what is in heat balance, or is the cheapest there is, gives nothing, however many copies one takes, is due to Pusz and Woronowicz and to Lenard, and that what is empty gives nothing to anyone who moves steadily is Kuckert's thought. That finite doubt sits on the edge, if it is the same for everyone who moves, is Casini's. That the mass of a thing fits the measure of sharing was seen by Chin and Lee, and we only read it for clocks.

The working notes cite these and others, and `THE_ONE_LAW.md`, section 17, has a table of them. In December 2026 the linked sources were looked up, by page, abstract or register. The author still has to read the ones this paper leans on, and some attributions without a link rest on general knowledge. What is offered here is the reading that joins them and the argument about where it ends. We have not established that either is new.

Prepared with assistance from Claude and other AI systems. The author is responsible for final review.

## References

1. Jacobson T. Thermodynamics of spacetime: the Einstein equation of state. *Phys Rev Lett* 1995;75:1260. [gr-qc/9504004](https://arxiv.org/abs/gr-qc/9504004)
2. Jacobson T. Entanglement equilibrium and the Einstein equation. 2015. [1505.04753](https://arxiv.org/abs/1505.04753)
3. Chiribella G, D'Ariano GM, Perinotti P. Informational derivation of quantum theory. [1011.6451](https://arxiv.org/abs/1011.6451)
4. Barnum H, Wilce A. Local tomography and the Jordan structure of quantum theory. [1202.4513](https://arxiv.org/abs/1202.4513)
5. Barnum H, Gaebler CP, Wilce A. Ensemble steering, weak self-duality, and the structure of probabilistic theories. [0912.5532](https://arxiv.org/abs/0912.5532)
6. Müller MP, Masanes L. Three-dimensionality of space and the quantum bit. [1206.0630](https://arxiv.org/abs/1206.0630)
7. Aldous D, Lyons R. Processes on unimodular random networks. [math/0603062](https://arxiv.org/abs/math/0603062)
8. Popescu S, Short AJ, Winter A. Entanglement and the foundations of statistical mechanics. [quant-ph/0511225](https://arxiv.org/abs/quant-ph/0511225)
9. Chandrasekaran V, Longo R, Penington G, Witten E. An algebra of observables for de Sitter space. [2206.10780](https://arxiv.org/abs/2206.10780)
10. Bong KW, and others. A strong no-go theorem on the Wigner's friend paradox. [1907.05607](https://arxiv.org/abs/1907.05607)
11. Murray DJ. *The Bounded Observer*, capstone and companion papers 1 to 8, October 2026. SSRN, received and not peer reviewed.
12. Renou MO, and others. Quantum theory based on real numbers can be experimentally falsified. *Nature* 2021. [2101.10873](https://arxiv.org/abs/2101.10873)
13. Freedman M, Lovász L, Schrijver A. Reflection positivity, rank connectivity, and homomorphism of graphs. *J Amer Math Soc* 2007;20:37. [math/0404468](https://arxiv.org/abs/math/0404468)
14. Doplicher S, Haag R, Roberts JE. Local observables and particle statistics. *Commun Math Phys* 1971;23:199 and 1974;35:49.
15. Borchers HJ. The CPT-theorem in two-dimensional theories of local observables. *Commun Math Phys* 1992;143:315.
16. Wiesbrock HW. A comment on a recent work of Borchers. *Lett Math Phys* 1992. [10.1007/BF00398312](https://doi.org/10.1007/BF00398312)
17. Araki H, Zsidó L. Extension of the structure theorem of Borchers and its application to half-sided modular inclusions. [math/0412061](https://arxiv.org/abs/math/0412061)
18. Pusz W, Woronowicz SL. Passive states and KMS states for general quantum systems. *Commun Math Phys* 1978;58:273. [10.1007/BF01614224](https://link.springer.com/doi/10.1007/BF01614224)
19. Lenard A. Thermodynamical proof of the Gibbs formula for elementary quantum systems. *J Stat Phys* 1978;19:575.
20. Kuckert B. Covariant thermodynamics of quantum systems: passivity, semipassivity, and the Unruh effect. [hep-th/0107236](https://arxiv.org/abs/hep-th/0107236)
21. Casini H. Geometric entropy, area, and strong subadditivity. [hep-th/0312238](https://arxiv.org/abs/hep-th/0312238)
22. Chin S, Lee S. Momentum bispinor, two-qubit entanglement and twistor space. 2014. [1407.2492](https://arxiv.org/abs/1407.2492)
23. Ritchie P, Karabacak Ö, Sieber J. Inverse-square law between time and amplitude for crossing tipping thresholds. *Proc R Soc A* 2019;475:20180504. [10.1098/rspa.2018.0504](https://doi.org/10.1098/rspa.2018.0504)
24. Enache E, Kozak O, Wunderling N, Vollmer J. Constraining safe and unsafe overshoots in saddle-node bifurcations. *Chaos* 2025;35:013157. [10.1063/5.0197940](https://doi.org/10.1063/5.0197940)
25. Bueno P, Min VS, Speranza AJ, Visser MR. Entanglement equilibrium for higher order gravity. 2016. [1612.04374](https://arxiv.org/abs/1612.04374)
26. Faulkner T, and others. Gravitation from entanglement in holographic CFTs. 2013. [1312.7856](https://arxiv.org/abs/1312.7856)
27. Kaplanski P. Formalization in Lean 4 / Mathlib, QIQT-H. 2026. Web page, not peer reviewed. [qiqt.org/formalization](https://qiqt.org/formalization/)
28. Davidson DR. Endomorphism semigroups and lightlike translations. 1995. [funct-an/9505002](https://arxiv.org/abs/funct-an/9505002)
29. Longo R, Witten E. An algebraic construction of boundary quantum field theory. 2010. [1004.0616](https://arxiv.org/abs/1004.0616)
30. Davis KJ. *hilbert6*, a library in Lean 4. 2026. [Borchers.lean](https://github.com/hilbert6/hilbert6/blob/main/Hilbert6/AQFT/Borchers.lean)
31. Basa B. *Formal.ModularReconstruction*, in Lean 4. 2026. [Borchers.lean](https://github.com/borab96/Formal.ModularReconstruction/blob/main/formal/HalfSidedModularReconstruction/StandardSubspace/Borchers.lean)
32. Linnemann N, Read J. Constructive axiomatics in spacetime physics part I: walkthrough to the Ehlers-Pirani-Schild axiomatisation. 2021. [2112.14063](https://arxiv.org/abs/2112.14063)
33. Rovelli C. The layers that build up the notion of time. 2021. [2105.00540](https://arxiv.org/abs/2105.00540)
34. Lieb EH, Ruskai MB. Proof of the strong subadditivity of quantum-mechanical entropy. *J Math Phys* 1973;14:1938. [10.1063/1.1666274](https://doi.org/10.1063/1.1666274)
