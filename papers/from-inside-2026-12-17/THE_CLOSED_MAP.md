# The map of endings

*Reworded on 18 December 2026, where sentences said more than their theorems. [What was changed](CORRECTIONS.md#found-on-18-december-2026).*

17 December 2026. Not peer reviewed. *The paper* below is [The One Law](../one-law-2026-12-17/THE_ONE_LAW.md).
Everything that is left, sorted and counted, stands in [`WHAT_IS_LEFT.md`](WHAT_IS_LEFT.md) beside this file.
An AI referee whose only job was to break it went through it twice. What it found is built in, and section 9 says what was taken back. The part on edges of light in section 2 was written after that, and the referee has not seen it.
Marks: **[Lean]** checked by machine. **[P]** proved on paper, here or by others. **[H]** a bet about nature. **[F]** failed.
A star (★) means that the theorem is new and stands in [`Closed.lean`](formal/FromInside/Closed.lean) or [`FromTheLaw.lean`](formal/FromInside/FromTheLaw.lean), or in [`Arrow.lean`](formal/FromInside/Arrow.lean), [`Pairs.lean`](formal/FromInside/Pairs.lean), [`Mirrors.lean`](formal/FromInside/Mirrors.lean), [`LightEdge.lean`](formal/FromInside/LightEdge.lean), [`Nested.lean`](formal/FromInside/Nested.lean), [`Moment.lean`](formal/FromInside/Moment.lean), [`MyLine.lean`](formal/FromInside/MyLine.lean), [`Almost.lean`](formal/FromInside/Almost.lean), [`Meetings.lean`](formal/FromInside/Meetings.lean), [`Larger.lean`](formal/FromInside/Larger.lean), [`AnyShape.lean`](formal/FromInside/AnyShape.lean), [`OneMore.lean`](formal/FromInside/OneMore.lean), [`NoTick.lean`](formal/FromInside/NoTick.lean), [`OwnTime.lean`](formal/FromInside/OwnTime.lean), [`SeeingAlike.lean`](formal/FromInside/SeeingAlike.lean), [`AllRound.lean`](formal/FromInside/AllRound.lean), [`TwoBodies.lean`](formal/FromInside/TwoBodies.lean) or [`FromAfar.lean`](formal/FromInside/FromAfar.lean), in [the library of this release](formal/README.md). The others are in [the library of the paper](../one-law-2026-12-17/formal/README.md).

## 1. How a question can end

| Ending | What it means |
| --- | --- |
| **Follows** | It comes out of the law, or out of the law and a bet that is named |
| **Added** | The question puts in something that nobody inside can have. Take it out, and the question is gone |
| **Bet** | Lawful worlds differ in it, and we say which way we think nature goes. It has a test |
| **Look** | Lawful worlds differ in it, and we do not bet. We say where to look |
| **Argued** | We have a reason but no proof, and a careful reader can say no |

So the map is **sorted**: every question that we know of has an ending. It is **not closed** in the sense that all is proved or derived. Nobody can have that: section 2 shows things that differ between lawful worlds, so no reasoning from the law can settle them.

## 2. Gravity, and the four open points

**What the bet comes to.** The paper's way to gravity rests on one sentence: two rulers agree, the one that counts doubt and the one that times echoes. In its plainest form it says this:

> **Echoes count links.**

For small balls, the change in area measured by echoes tracks the change in doubt at a fixed positive rate. Given the directions and ball data, to first order beside rest this holds exactly when the clocks read one conserved table satisfying Einstein's equation ★ `gravity_in_a_lawful_web` **[Lean]**. Enough independent movers make that table unique ★ `gravity_and_one_table` **[Lean]**. That every link has room for equally much doubt is a separate bet, E2.

*What is not enough.*

* Only to say that all links are alike. There is a lawful web of links that are all alike, and no gravity in it ★ `alike_links_and_no_gravity` **[Lean]**.
* Only to say that all pieces of an edge follow one rule, whatever is found there. Then any table at all can be read ★ `one_rule_alone_says_nothing`, `any_table_at_all` **[Lean]**. One has to add that a link notices little of what is found ★ `gravity_from_one_rule`. And where nothing is found, the rule is the bet itself ★ `pieces_are_two_rulers`. It is plainer, and not weaker.

**What it is that gravity weighs.** Small balls left one thing open: the equation held for "whatever the clocks read", and nothing said what that is. Edges of light say it ★ ([`LightEdge.lean`](formal/FromInside/LightEdge.lean), 28 theorems **[Lean]**).

1. An edge has a clock, and its steps lead inward. Move the edge by the step $a$, and its clock reads $2\pi a$ less for each unit of energy ★ `the_clock_reads_energy`. Energy means what drives the steps. Nobody puts in the $2\pi$, or that a clock reads energy.
2. Energy along a ray is never less than nothing, because light goes one way ★ `energy_is_never_less_than_nothing`.
3. Supply the clock and inward steps for each ray of light, a positive rate and a symmetric conserved energy table. Apply the bet to edges pushed along each ray. Then it holds exactly if Einstein's equation holds **for the energy**, to first order beside rest, with one constant left free ★ `gravity_by_the_clocks`. There is content of every weight for the clocks to read ★ `there_is_content_of_every_weight`.
4. If small balls keep the bet too, what their clocks read is that same energy, up to one constant times the metric ★ `balls_weigh_energy`.

So what bends light is what moves things. This is the road of [Jacobson, 1995](https://arxiv.org/abs/gr-qc/9504004), told from inside. The clock's reading is known too ([Casini, Teste and Torroba, 2017](https://arxiv.org/abs/1703.10656)). What we add is that it hangs in one web with the law. **The bet stays a bet.** It has lost an unknown, and not its need for a test. And an exact edge fits in no finite room (`no_exact_boost`), and that all this holds nearly there is part of the bet. If nine rays nearly agree, so does the table ★ `nine_rays_nearly`. How nearly is **look**.

**What it would mean if links are alike too.** Then edges grow in whole steps ★ `edges_grow_in_whole_steps` **[Lean]**. If a link has two ways to be, the step is $4\ln 2$ of the smallest areas, $7\times10^{-70}$ square metres. Einstein's equation knows no such step, so here the two differ. Bekenstein and Mukhanov said it of black holes in [1995](https://arxiv.org/abs/gr-qc/9505012). Can one see it? By our own estimate, from a formula of [Foit and Kleban](https://arxiv.org/abs/1611.07009), the way a black hole rings would show steps only if a link had about a hundred ways to be, or more ([`check_steps.py`](checks/check_steps.py)). [Others](https://arxiv.org/abs/1909.01254) come to the same answer: almost certainly not. So it is a real difference, and nobody can look yet. If links only share the rate, and are not alike, steps can be as small as one likes.
**Nobody owes a reason from the law.** The paper said that three whys were still owed. They are not, and neither is a reason for the bet above. For each there are lawful worlds in which it fails. So there is no reason in the law to be found. They are bets, and one tests them.

| Open point | Why no reason from the law exists | Its test |
| --- | --- | --- |
| Why one light for all? | One lawful web can have two sets of steps on the same places, and then there are two lights ★ `two_lights_are_lawful`. Nor does the law make ways keep what the bet says they keep ★ `keeps_can_fail` **[Lean]** | Time different messengers. Passed to 3 in $10^{15}$ |
| Why is what is empty for one empty for all? | After every way that its echo undoes it is, and that does follow ★ `empty_for_one_is_empty_for_all`. But in the worlds that we built such ways only turn one round ★ `undone_does_not_move`. For those who move it cannot hold exactly, since rooms are finite ★ `empty_changes_for_movers`, `no_exact_boost` **[Lean]**. So it can hold only nearly. *How* nearly is **look** | Look for anything fast that what is empty slows down. If cosmic rays are protons, better than 1 in $10^{23}$ |
| Why do small loops leave little, and neighbours nearly the same? | Steps can differ from place to place in any way one likes ★ `any_steps_are_lawful` **[Lean]** | **Not tested directly.** Gravity has been weighed down to 52 micrometres, in one laboratory, and that says a little about it |
| Why do two rulers agree? | In one and the same lawful web it can hold and can fail ★ `the_bet_stands_free` **[Lean]** | Weigh at other times, with other stuff. The strength changes by $(-5.0\pm9.6)\times10^{-15}$ a year ([Moon](https://arxiv.org/abs/2012.12032)), which is no change that can be seen |

One thing has been saved. If whoever moves takes all kinds along in one move, and nothing tells them that they move, then all kinds have one light ★ `one_move_one_light` **[Lean]**. So *one speed for all* and *alike for all who move* are one bet and not two.

**A motto, and not a proof.** Three of the four can be read as *nobody inside is special*: no link, no kind of light, nobody who moves. It is a good guide for guessing. In Lean they are separate premises, and nothing makes them one.

## 3. Where it resolves to what is known, and what has to be added

| Look at | With | And you get |
| --- | --- | --- |
| Round trips of one part | The law alone | Quantum theory (`one_law_iff_quantum`). Its rule for chances: `only_one_chance_rule`, with what section 2 of the paper asks of chances **[Lean]** |
| Trips whose order does not matter | The law alone | A list of plain worlds (`order_free_is_a_list`) **[Lean]** |
| What has left a mark elsewhere that always agrees with it | That asking the mark disturbs nothing here. Not the law | Facts that can be asked in any order (`written_down_is_a_list`) **[Lean]** |
| Alike travellers | The law alone | Whole numbers (`Law.share_whole`) **[Lean]**. That there are two kinds, and that one takes up room: others **[P]** |
| One side of a cut | The law alone | It can have an arrow, a clock and heat (`the_cut`, `time_is_between`, `empty_gives_nothing`) **[Lean]**. That its mirror turns a step into a step back used to be put in. It follows once steps of light lead inward, in an endless room ★ `in_the_mirror_a_step_is_a_step_back` **[Lean]** (in [`Pairs.lean`](formal/FromInside/Pairs.lean)), as Borchers showed in 1992 |
| The smallest record, carried along | Bet *One light* | Space and time with one light, and three directions ★ `turned_keeps` **[Lean]** |
| Edges of small balls | Bet *Echoes count links* | Einstein's equation, to first order beside a world at rest **[Lean]**. From there to the full equation: the way of [Jacobson, 2015](https://arxiv.org/abs/1505.04753) **[P]**, if what it supposes about matter of all kinds is so. Weak and slow, it is Newton's law **[P]** |
| Small loops in a name | Their content counts by squares, and is kept. For light: two lights cross without touching | The equations of light where there is no source ★ `forces_obey_their_law` (a name of one part). And the push on what is charged ★ `what_spills_is_what_pushes` **[Lean]**. Both are known from gravity books. For the weak and the strong force we have **no** reason of our own: there the premise says the same as the equation ★ `the_premise_is_the_law_itself` **[Lean]**. Those two, and which forces there are, are **look** |
| A part that lasts by comparing | Bet *A mind lasts by comparing* | Life, and minds **[H]** |
| Whatever mixes two things and loses nothing, near an edge | Mathematics | Tipping points and rhythms **[Lean]**. Our tests of it in living things mostly **failed [F]** |

## 4. The paradoxes

*Added* names what was slipped in. Where no theorem stands beside it, that is an argument and not a proof.

| Paradox | What was added | Ending |
| --- | --- | --- |
| Answers agree out of reach (Einstein, Podolsky, Rosen; Bell) | One list of facts | **Added** |
| The cat, alive and dead (Schrödinger) | That nothing has told on it | **Argued.** Large things are told all the time |
| Two observers, two facts (Wigner's friend) | One list of facts for both | **Added**, at a price: what happened is no longer the same for everyone |
| **Why this answer and not another?** | A record of the reason | **Added.** If a thing is as sure as can be, no record that this law allows, anywhere, goes with its next answer, given bet C ★ `nothing_anywhere_foretold_it` **[Lean]**. A mark that nobody could ever read, as in Bohm's theory, is not ruled out. It would show in no loop |
| Why one answer, and not all of them? | Someone who sees all records at once | **Argued.** No loop inside one record tells the two apart. Those who hold that all answers happen, and those who hold that one does, will both say no |
| Time stands still for the whole | One clock for all | **Added** (`no_clock_in_a_whole`), for the clock that a part has. That this clock is time is a bet **[H]** |
| Which time is the right one, the inner or the one on the wall? | That there is one | **Follows.** They differ by a way in the part itself, as long as the part is left to itself (`two_clocks_differ_by_a_way_of_ones_own`). And doubt never grows by more than the mean of what sets the inner clock's pace (`clock_bounds_the_news`) **[Lean]** |
| The twins | That everybody ages by one clock | **Added** |
| No law has an arrow, and the world has one (Loschmidt) | An arrow for the whole | **Added**, and then **look**. The mirrored account is lawful too ★ `which_way_is_forwards_is_a_name` **[Lean]**. Whether a part whose next step hangs only on where it is has an arrow can be read off one question, asked now, after one step and after two ★ `the_arrow_shows_in_one_question` **[Lean]** (in [`Arrow.lean`](formal/FromInside/Arrow.lean)). A single step of a finite whole has a direction exactly if it loses something: if it loses nothing, it is two looks in a mirror, and the same two the other way round undo it ★ `two_mirrors_iff_nothing_is_lost` **[Lean]** (in [`Mirrors.lean`](formal/FromInside/Mirrors.lean)). Why doubt was so small at one end is content |
| Maxwell's demon | Notes that cost nothing | **Follows [P].** To wipe a note is to push its doubt elsewhere. Landauer and Bennett said so |
| Mixing equal gases (Gibbs) | Names that nobody can read | **Added** |
| Everything comes back, so why does it look new? | Someone who counts the returns | **Argued.** If the whole is back, so is every note, and none says that it was away |
| Most minds should be flickers in the dark (Boltzmann) | A clock for the whole, and minds counted along it | **Argued, and disputed.** In balance no chance changes, so nothing flickers unless something out of balance looks. [Others](https://arxiv.org/abs/1405.0298) say this of an endless room, and expect flickers in a finite one, if the whole moves by a clock |
| **Is what falls into a black hole lost?** | An inside with more room than its edge can hold | **Follows**, from two bets: the rest is there, and an edge holds the doubt. The *no* is the first bet itself. What has come out is never more unsure than what is left inside allows ★ `what_came_out_is_held_by_what_is_left` **[Lean]**, after [Page](https://arxiv.org/abs/hep-th/9306083). When nothing is left, nothing is in doubt. *How* it gets out, step by step, is **look** |
| **The wall of fire at its edge** ([2012](https://arxiv.org/abs/1207.3123)) | That the inside and the early light are two separate things | **Argued, and disputed.** Two separate things cannot both answer *exactly* for a quarrel ★ `two_cannot_both_answer_for_a_quarrel` **[Lean]**. So something has to give way. We say that it is *separate*, as others do. No test is known |
| **What is infinite at a singularity?** | A space that is smooth all the way down | **Look.** Our equation is told for balls much larger than a link. Where small loops leave much, it does not speak, so it foretells no infinity there. It does not say what is there instead either, and lawful worlds differ in that |
| **Empty space should weigh enormously** | A zero for energy from outside | **Argued,** and then **look.** Clocks read only what sets a ball off from an empty one, so what is the same everywhere does not count. If the empty ball is flat, $\Lambda$ is zero. The sky says that it is not, so the empty ball that one compares with is itself bent, and how much is content. One constant stays free ★ `an_extra_is_only_a_constant`. And no edge of light reads what is the same for everyone who moves: add as much of it as you like, and no ray bends ★ `no_edge_reads_the_empty` **[Lean]**. [Padmanabhan](https://arxiv.org/abs/0705.2533) asked for that in 2007. So the weight is not cancelled. It is not read. How large the constant is, this does not say |
| Whoever knows everything could foretell themselves | Someone who sees it all | **Added.** With finite room nobody holds a full note of themselves and of anything else besides (`no_full_self_portrait`) **[Lean]** |
| If it can be foretold, am I free? | A plain yes or no, told beforehand | **Argued.** Chances can be told to the one they are about, if hearing them changes that one without jumps (`chances_can_be_told`) **[Lean]**. Whether that is freedom is a matter of the word. What I will do is **look** |
| The ship of Theseus, my notebook, the watcher of the watcher | Stuff, names, an edge at the skin, a watcher for every watcher | **Added** (section 13 of the paper) |
| Where am I in my own picture? | A view from outside, with me drawn in it | **Argued,** on theorems. I stand between two edges: what I cannot tell from myself while one note lasts, and what I do not hear of while my life lasts. With finitely many ordered notes the first cannot be a point at every moment. A common span limit below half a life gives a strictly interior moment ★ `to_be_a_point_takes_endless_room`, `the_near_edge_is_there`. Two edges make a loop that comes home exactly if one lies within the other, and once round leaves a sign ★ `a_loop_iff_one_within_the_other`, `once_round_leaves_a_sign` **[Lean]**. My own line asks all that is in that ball exactly if nothing in it is hidden from me ★ `the_last_link`: so it is in light and for an open dense set of interactions in a given web of meetings, however large (★ `my_questions_never_leave`, ★ `in_almost_every_larger_web`) and whatever the shape of the space (★ `in_almost_every_space`, ★ `for_almost_every_law`), and not for whoever is exactly alike on both sides ★ `alike_on_both_sides` **[Lean]**. If we each have every question in our balls, how far somebody else is can be read from when we begin to disturb each other (★ `how_far_you_are`). No shape and no shared tick are needed: given the order of meetings in a finite web, two looks of mine give away all that lies between them for an open dense set of interactions, and never anything else (★ `what_lies_between`). The order of strangers means nothing (★ `any_telling`), and before and after can be felt (★ `before_is_felt`) **[Lean]**. How far you are is how many meetings I have between the last look that can reach you and the first that can tell me of you (★ `two_numbers`, ★ `here_is_where_no_echo_is`), and all of it can be read from inside (★ `all_of_it_is_felt`). Own time is not the number of one's meetings **[F]**: with a tick that all share, that number would leave no twins (★ `a_tick_leaves_no_twins`), and a body's own wave does (★ `twins_do_not_refute_a_tick`) **[Lean]**. Own time is the root of those two looks (★ `Alike.own_time_is_the_root` **[Lean]**) if we part steadily and you see me as I see you. That holds for whoever counts how much happens between two looks: in a row of light exactly (★ `bodies_see_each_other_alike`), and with three ways across exactly if equally much happens in our moments (★ `alike_exactly_if_equally_much_happens`), with light alike in all directions and evenly strewn meetings put in. In an even row under one law a body's own wave keeps that count, nearly (★ `its_wave_counts_what_happens`) **[Lean]**. With three ways across, in an even web under one law, slow waves of light go nearly alike in all directions by themselves (★ `light_goes_nearly_alike`), and a body's wave keeps its own time whichever way it goes, nearly (★ `a_body_keeps_its_own_time`, ★ `two_bodies_nearly_alike`) **[Lean]**. Whoever acts on another is acted on just as strongly, all questions counted (★ `as_you_on_me_so_I_on_you`). In an even row a meeting alone can hold two bodies together (★ `lighter_than_its_parts`), and the pair then goes by the law of one body (★ `the_pair_is_one_body`) **[Lean]**. Two who never meet act on each other by what goes to and fro, and that pull has a finite expansion over walks with a known remainder (★ `the_pull_counts_the_ways`) **[Lean]**. Put in are the web (who meets whom, and why it has three ways across), how much a meeting turns, and the messenger's rule. See [`OBSERVERS_IN_SPACE.md`](OBSERVERS_IN_SPACE.md) |
| Two copies of me: which one is me? | That there is one answer | **Argued** (section 13 of the paper) |
| The stone that runs my mind | One row of states, taken for the thing | **Argued.** The parts have to push one another in the right way, and our word *thing* does not yet ask for that |
| **Why does it feel like anything?** | Something that shows in no record | **Argued.** See section 6 |

## 5. What has to be looked up

| Question | Where to look |
| --- | --- |
| Which forces, particles and families, and how heavy? | Colliders, beams of neutrinos, atoms |
| How strong is gravity beside the others? | It sets how small a link is. Only its ratio to the masses is a fact |
| How large is $\Lambda$? | The sky |
| What is most matter made of? | Detectors, and what lenses in the sky show |
| How did our part begin? (Why more matter than its opposite, why equally warm on all sides, why so little doubt) | The oldest light, and the waves of gravity before it |
| How does what fell in get out, and what is where our equation stops speaking? | Nobody has a test yet. Waves from holes that merge come nearest |

## 6. Where reasoning ends

1. **Why is there anything?** An empty world is lawful too (`nothing_is_lawful`) **[Lean]**. So this law cannot say.
2. **Is this list complete?** We cannot show it. That is our reading **[Argued]**. Cantor's theorem says that whatever things say about things of their own kind, some question is missing (`no_full_portrait`) **[Lean]**. It does not say which, or whether it matters, so it does not prove the reading.
3. **Why does it feel like anything? Argued.** Accounts with the same round trips are one account under two names (`the_whole`) **[Lean]**. All that anyone says, writes or remembers about feeling is a record, so it is on the map, and it would be the same with or without anything more. If feeling is what makes us say that we feel, it is on the map. If more is meant, it changes no record, and no theory told from records can hold it or lack it. Someone who says that they know their feeling without any record will not agree. **This does not explain feeling.**

## 7. Does the theory contain itself?

- **Whoever states it fits into it:** a part that keeps notes and compares them. Every part can be written as one side of a whole (`the_way_back`) **[Lean]**. That it is one is bet B.
- **Finding it out is allowed by it,** but for rows of every length only with steps that an echo does not undo (`no_whole_of_the_law_finds_out`) **[Lean]**. The theorem is about telling whether two answers differ.
- **It says what it cannot say:** sections 2, 5 and 6.

It contains the law, which is one line. It does not contain all facts. No finite part can encode all its own states together with an independent choice between two alternatives (`no_full_self_portrait`).

## 8. The bets, each with its test

| Bet | Run | Lost if | Stands |
| --- | --- | --- | --- |
| **A. The law**, with its finite room | Count alike travellers. Look for three-way parts. Ask a record for more than its room | Three ways at once leave more than their pairs explain, or a record tells more apart than it has room for | Passed so far. Some quantum bits need care |
| **B. The rest is there** | Keep larger and larger things in two ways | Doubt goes away and nothing holds the trace | Passed so far |
| **C. Records can be held side by side** | Two sources, real against complex | Real numbers are enough | Passed, if the sources are independent, and that is disputed |
| **D. One light, and nothing tells that one moves** | Time light in all directions, and other messengers against it. Look for a fourth direction | Two speeds, or a fourth direction | Passed: 1 in $10^{18}$, 3 in $10^{15}$, and no fourth direction down to 52 micrometres |
| **E. Echoes count links** (this is gravity) | Weigh at other times, at other places, with other stuff, at shorter range | Its strength differs, with nothing there to show for it | Passed so far. It has changed by $(-5.0\pm9.6)\times10^{-15}$ a year, which is no change that can be seen |
| **E2. And links are alike** | Look for edges that grow in whole steps | Edges grow smoothly at that size | **Nobody can look yet.** Here it differs from Einstein |
| **F. An edge holds the doubt** | Let gravity alone tie two masses into one record | It cannot tie them | **Waits.** That edges of holes grow when they merge (measured in 2025) fits, but does not test it: Einstein's equation says it too |
| **G. $\Lambda$ does not change** | Measure how the sky spread at different times | It changes, and no content does it | **Waits.** There are hints against it, and they are disputed |
| **H. A mind lasts by comparing** | The four tests in section 16 of the paper | As stated there | **Waits** |
| **I. Tipping** | The next locked test | As locked | Yeast: four of eight failed, two passed, two could not be tested. Cyanobacteria: none of six passed **[F]** |

## 9. What speaks against all this

- **No number that anyone can measure today is foretold by this theory alone.** Where it speaks, it says the same as quantum theory and Einstein. The one place where it could differ, whole steps of edges, is out of reach, and others said it first. What speaks for the theory is how little goes in, and not a new effect. This is its greatest weakness.
- The paradoxes marked *Argued* rest on a reason and not on a proof. Among them are why there is one answer and not all, and feeling.
- In Lean the small balls are places of the same web, but nothing ties a ball to the places near it. That the clocks read the energy which drives the steps is now proved for exact edges of light. That small edges in a finite room come near enough to such an edge is part of the bet. That energy is kept is put in. The equation is told to first order beside rest, for ten who move exactly as they should. A world that meets all premises exists in Lean, with content chosen to fit.
- No person from outside has read any of this, and who said what before has not been searched to the end.

**Taken back after the attacks [F].** *Links are alike, and that is gravity* (a lawful web of alike links has no gravity). *The weak and the strong force follow* (the premise was the equation itself). *Our equation's silence solves the singularity* (it does not). *A part so small is almost empty* (the proof was of something else). *Four open points were one* (they share a motto, and no more). *Every reading is bounded by its room* (only for ways that can be undone). *Where nothing spills, light obeys its law* (a wave of light was the exception, and the theorem now asks for more). *One thing, two names*, as a proof (it is a bet). *The equation holds wherever the ball is small* (the theorem said nothing about small). *The size of $`\Lambda`$ is the room there is* (others have proposed it, and nothing here shows it).
