# The One Law

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../papers/one-law-2026-12-17/formal/) · [Workflow](../.github/workflows/one-law.yml)

InsideKernel. The workflow checks its public declaration list, audits axioms and replays the library.

[Paper](../papers/one-law-2026-12-17/THE_ONE_LAW.md) · [Subsequent corrections](../papers/from-inside-2026-12-17/CORRECTIONS.md)

| Module | Purpose | Named results |
| --- | --- | ---: |
| [Audit](#audit) | Axiom report for the public declarations | 0 |
| [InsideKernel](#insidekernel) | The Closed Kernel: machine-checked statements | 62 |
| [InsideKernel.Asking](#insidekernelasking) | Without names from outside | 82 |
| [InsideKernel.Balls](#insidekernelballs) | Which balls to compare | 49 |
| [InsideKernel.Bets](#insidekernelbets) | What the bets about gravity come down to | 27 |
| [InsideKernel.Capacity](#insidekernelcapacity) | Capacity is a whole number | 6 |
| [InsideKernel.Currency](#insidekernelcurrency) | What is a sample worth? | 8 |
| [InsideKernel.Cut](#insidekernelcut) | Cut the world anywhere | 20 |
| [InsideKernel.Diary](#insidekerneldiary) | A memory that listens to its own loops | 13 |
| [InsideKernel.Empty](#insidekernelempty) | What is empty gives nothing | 26 |
| [InsideKernel.Everyday](#insidekerneleveryday) | What is written down elsewhere | 19 |
| [InsideKernel.Islands](#insidekernelislands) | Every island is a cut | 24 |
| [InsideKernel.Law](#insidekernellaw) | One law | 21 |
| [InsideKernel.Leaps](#insidekernelleaps) | Leaps: what the rules say about minds, machines and living things | 21 |
| [InsideKernel.Leftover](#insidekernelleftover) | What a loop leaves over | 37 |
| [InsideKernel.Many](#insidekernelmany) | Any number of records | 25 |
| [InsideKernel.OneLoop](#insidekerneloneloop) | One loop, two places to start | 20 |
| [InsideKernel.Outside](#insidekerneloutside) | What a view from outside would take | 18 |
| [InsideKernel.Past](#insidekernelpast) | The past, from counts alone | 5 |
| [InsideKernel.Patterns](#insidekernelpatterns) | Patterns: one set of rules, many fields | 36 |
| [InsideKernel.Reconstruction](#insidekernelreconstruction) | Reconstruction: the rules give only quantum records | 39 |
| [InsideKernel.Roads](#insidekernelroads) | Every road, and the traps | 20 |
| [InsideKernel.Shadow](#insidekernelshadow) | What every shadow keeps | 30 |
| [InsideKernel.SignedSum](#insidekernelsignedsum) | Rule 3 in its usual form | 10 |
| [InsideKernel.Skeleton](#insidekernelskeleton) | The skeleton | 32 |
| [InsideKernel.Stage](#insidekernelstage) | Both ways, and there is such a cut | 47 |
| [InsideKernel.Tensor](#insidekerneltensor) | How records combine | 9 |
| [InsideKernel.Twist](#insidekerneltwist) | The cut and the twist | 29 |
| [InsideKernel.Water](#insidekernelwater) | Water with light going in | 6 |
| [InsideKernel.Web](#insidekernelweb) | Reconstruction for a web of many observers | 48 |
| [InsideKernel.WhyComplex](#insidekernelwhycomplex) | Where complex numbers come from | 22 |

## Audit

[Open `papers/one-law-2026-12-17/formal/Audit.lean`](../papers/one-law-2026-12-17/formal/Audit.lean) · 815 lines

This source has no named theorem or lemma declarations.

## InsideKernel

[Open `papers/one-law-2026-12-17/formal/InsideKernel.lean`](../papers/one-law-2026-12-17/formal/InsideKernel.lean) · 1,248 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.not_fixes_of_two`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L68) | Two admitted worlds that disagree show that the rules do not fix the quantity. | — |
| [`InsideKernel.ending_unique`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L79) | The ending is unique. Any body of statements that claims nothing false of an admitted world (sound) and leaves out nothing the rules settle (complete) is exactly the form. | — |
| [`InsideKernel.extra_premise_removes_world`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L85) | Adding any statement that fails in some admitted world is a new premise: it removes a world. | — |
| [`InsideKernel.three_fates`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L96) | Every statement has exactly one of three fates under the rules: true in all admitted worlds (form), false in all of them (excluded), or true in some and false in others (to be found by looking). | — |
| [`InsideKernel.fates_exclusive`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L107) | The fates do not overlap, as long as the rules permit at least one world. | — |
| [`InsideKernel.no_starting_point`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L118) | Reading a loop from any entry gives the same value. | — |
| [`InsideKernel.no_special_viewpoint`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L124) | Weigh the observers of a finite web by p. The weighted loop value has no starting point, for all moves between observers, exactly when all observers count equally. | — |
| [`InsideKernel.echo_nonneg`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L141) | The echo of a trip after the trip never has a negative value. | — |
| [`InsideKernel.no_negative_chances`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L150) | Rule 2 in full: no combination of trips through a web of matrix records has a negative chance. | — |
| [`InsideKernel.whole_number_weight`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L165) | A projection of weight t that obeys the capacity rule has whole-number weight at most n. | — |
| [`InsideKernel.capacity_rule`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L172) | The capacity rule for every n: the signed sum over all ways of joining n + 1 trips vanishes. The inner sum over f is the product, over the cycles of σ, of the traces of the joined trips. | — |
| [`InsideKernel.capacity_rule_two`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L185) | The capacity rule for the smallest record (n = 2) holds for all two-by-two matrices. | — |
| [`InsideKernel.classical_parts_definite`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L195) | A classical pair in one definite joint state has definite parts: no uncertainty can come from being a part. | — |
| [`InsideKernel.twin_share_uncertain`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L205) | A definite quantum pair can have completely uncertain parts. | — |
| [`InsideKernel.master_table_bound`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L214) | If one table held all four answers, the Bell combination could not exceed 2. | — |
| [`InsideKernel.quantum_exceeds_table`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L221) | The quantum value is larger. | — |
| [`InsideKernel.real_count`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L229) | Joining a real record of capacity n ≥ 3 to a qubit never gives a record of the right size. | — |
| [`InsideKernel.quaternionic_count`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L235) | The same for a quaternionic record. | — |
| [`InsideKernel.complex_count`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L241) | A complex record always fits. | — |
| [`InsideKernel.twist_invariant`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L247) | Relabelling i ↔ -i at any observers does not change the product of signs round a closed ring: a twist is a fact about the web. | — |
| [`InsideKernel.twist_obstructs`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L257) | So a ring whose signs multiply to -1 has no shared convention for i. | — |
| [`InsideKernel.mobius_is_mirror`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L271) | Swapping i and -i is a mirror: it reverses one direction and keeps the rest. | — |
| [`InsideKernel.carried_step_is_turn`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L279) | A record carried from observer u to observer v and described by each against its own unit is only turned. Here p is a square root of u, q one of the inverse of v, and B the boost. | — |
| [`InsideKernel.echo_formula`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L287) | — | — |
| [`InsideKernel.echo_ge_two`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L296) | For the smallest record, an echo is never less than 2. | — |
| [`InsideKernel.echo_eq_two_iff`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L303) | It is exactly 2 only when the link is a pure turn: no relative motion. | — |
| [`InsideKernel.content_costs`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L327) | Capacity left after holding a record of weight w is the full capacity less the information held. | — |
| [`InsideKernel.one_account`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L332) | With no record, the cost of a content plus the room it leaves is the same for every content. | — |
| [`InsideKernel.no_largest_record`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L337) | The twin rule has no largest record: the pair is always larger. | — |
| [`InsideKernel.turnLink_unitary`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L346) | — | — |
| [`InsideKernel.turnLink_value`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L356) | — | — |
| [`InsideKernel.values_not_fixed`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L360) | No rule that admits every pure turn can fix the value of a loop. | — |
| [`InsideKernel.capacity_not_fixed`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L369) | Nor do the rules fix the capacity of a record. A world here is one record of some capacity with one closed loop that turns it. | — |
| [`InsideKernel.zero_of_seen_zero`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L386) | What every observer sees as zero is zero. | — |
| [`InsideKernel.einstein_of_one_account`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L411) | If every observer finds that content is paid for in edge, curvature and content obey Einstein's equation. E is the curvature beyond that of empty space (G\_ab + Λ g\_ab), T the content, η the edge capacity per unit area, r the… | — |
| [`InsideKernel.gravity_from_the_cut`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L445) | Gravity from the cut. A small ball is a part, so it has a clock. Whoever moves through it as u weighs its things by p u, and a little content changes these weights in the direction d u. Four premises about nature go in, and… | — |
| [`InsideKernel.gravity_from_two_rulers`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L472) | Gravity is two rulers agreeing. No space goes in here and no unit. Nobody inside has an area or a volume at hand. They have two rulers. One counts: how unsure is a part about what lies behind its edge? That is cut. The other… | — |
| [`InsideKernel.gravity_from_small_loops`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L505) | Gravity from small loops. As gravity\_from\_two\_rulers, and now the table that echoes fit is worked out. K tells what small loops leave beyond what they leave in the world at rest. A mover has the own directions L, and draws… | — |
| [`InsideKernel.rulers_can_agree`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L574) | The premises can be met. Take any table of what small loops leave, and let what is inside be what Einstein's equation asks for. Then the two rulers can agree for everyone. So gravity\_from\_small\_loops is not empty. | — |
| [`InsideKernel.rulers_agree_iff`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L617) | Both ways. At a place where small loops leave K and T tells what is inside, two rulers can agree for everyone exactly if Einstein's equation holds there. | — |
| [`InsideKernel.at_rest_iff`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L644) | Both ways, with no account put in. At a place where small loops leave K and T tells what is inside, two rulers can agree and empty balls can be as unsure as their room allows, for everyone, exactly if Einstein's equation holds… | [one-law-gravity-step](claims.md#one-law-gravity-step) |
| [`InsideKernel.clocks_read_one_table`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L702) | What the clocks read is one table. In the last theorems T was put in as a table. It need not be. Let cost a N be what a step a costs, counted through a small face N: steps add, costs grow in proportion to the face, small… | — |
| [`InsideKernel.gravity_from_steps`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L742) | From steps to gravity. Say how steps differ from place to place. Besides names for places nearby, nothing goes in that tells of space: the turns follow from the steps, because whoever is back is back (Balls.steps\_tell\_turns).… | [one-law-gravity-step](claims.md#one-law-gravity-step) |
| [`InsideKernel.ObserverWeb.trip_is_turn`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L788) | — | — |
| [`InsideKernel.ObserverWeb.there_and_back`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L804) | There and back. Out: (1) every change of observer keeps the 3+1 interval, (2) an echo is never below 2, and is 2 exactly when there is no relative motion. Back: (3) every carried record comes home as a pure turn, and the… | — |
| [`InsideKernel.ObserverWeb.line_moves`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L848) | Two of them with different pitches are in relative motion: their echo is above 2. | — |
| [`InsideKernel.gravity_cut`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L873) | Why gravity has ten equations. An observer in motion sees one number of the content at a place. Put all motions on one side and the sixteen entries of a content on the other. What crosses has size ten, no more and no less, and… | — |
| [`InsideKernel.moving_observers_obey_the_rules`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L947) | Observers in motion are a web of records. Everything that a web of moving observers carries home is a trip in a web that obeys all the rules, with the smallest record at every place. So boosts need no rules of their own. | — |
| [`InsideKernel.settled_iff`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L962) | Settled or open. The rules settle a statement exactly if it, or its denial, is part of the form. Never both. All other statements are open, and have to be asked of the world. | — |
| [`InsideKernel.turnLink_mul`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L987) | — | — |
| [`InsideKernel.rules_leave_the_values_open`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L1010) | The roof. All the rules together do not fix the value of a loop. Here is one observer with one loop and the smallest record. Every clock obeys the rules, and they disagree. What a loop gives has to be asked of the world. | — |
| [`InsideKernel.same_world_iff_same_loops`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L1039) | A world is its loops. Two webs of records are the same world exactly if every loop says the same in both. Nothing else is there to be known. | — |
| [`InsideKernel.the_circle`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L1056) | The circle. Start with nothing but places, links and echoes, and walk the loops. 1. What the loops say fixes the world, up to what nobody inside can notice. 2. Whatever the rules allow loops to say is a world. 3. In every one… | — |
| [`InsideKernel.clock_worlds`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L1070) | The roof is the basement. One observer, one loop that can be walked again and again, the smallest record. Every clock obeys all the rules, and two clocks are the same world exactly if they turn by the same amount, one way or… | — |
| [`InsideKernel.mobius_leaves_half_a_turn`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L1094) | The Möbius loop leaves half a turn. Go round a ring whose links are signs, and let the signs multiply to -1. Then no labels make all links agree, so nobody has a view of the ring from outside. What is left over has size one,… | — |
| [`InsideKernel.definite_iff_cut_one`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L1122) | Definite parts. Cut a whole that is fully known into an inside and an outside, and write it as one table ψ. The inside is as definite as the whole exactly if the cut has size one. Any larger cut leaves each side unsure,… | — |
| [`InsideKernel.twin_cut`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L1158) | The smallest whole whose parts are not definite. Its two halves together are fully known, each half alone is twinShare, an even toss, and the cut between them has size two. | — |
| [`InsideKernel.classical_cut`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L1177) | Where there is one definite whole and nothing but a list of facts, both parts are definite and the cut has size one. | — |
| [`InsideKernel.small_cut_without_a_list`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L1186) | A small cut that no list can make. Two observers each choose a direction, and how often they agree depends on the angle between. Only two numbers cross, for all directions at once. Yet no list of answers written down… | — |
| [`InsideKernel.signed_sum_spelled_out`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L1217) | Rule 3 spelled out in entries is the signed sum over trips, for any number of trips. | — |
| [`InsideKernel.capacity_rule_is_rule_three`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L1229) | So capacity\_rule is rule 3 of the web. | — |
| [`InsideKernel.joining_is_exact`](../papers/one-law-2026-12-17/formal/InsideKernel.lean#L1236) | Joining adds nothing and loses nothing. Put the smallest record beside one of size n, prepare and read each by itself. What crosses has exactly the size of one record of size 2 n. This is where complex records differ from real… | — |

## InsideKernel.Asking

[Open `papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean) · 1,454 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Reconstruction.one_answer_says_nothing`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L47) | One answer alone says nothing. If the names of the answers do not matter, then what holds of one answer holds of every other. | — |
| [`InsideKernel.Reconstruction.two_say_same_or_different`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L55) | Two answers say \*same\* or \*different\*, and no more. If the names of the answers do not matter, then whatever holds of two answers depends only on whether they are the same. So where no names come from outside, all finding out… | — |
| [`InsideKernel.Reconstruction.without_a_ruler_more_or_less`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L75) | Without a ruler, two readings say \*less\*, \*as much\* or \*more\*. If stretching the scale does not matter, as long as more stays more, then whatever holds of two readings depends only on which of them is more. | — |
| [`InsideKernel.Reconstruction.after_append`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L114) | First one row, then another. | — |
| [`InsideKernel.Reconstruction.after_bijective`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L121) | If each step can be undone, then so can a row of steps. | — |
| [`InsideKernel.Reconstruction.after_repeat`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L128) | A row said n times is n times the step that the row makes. | — |
| [`InsideKernel.Reconstruction.said_again_it_comes_back`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L136) | Said again and again, it is as if nothing had been said. In anything finite, if every step can be undone, then any row of answers, gone through often enough, leads back to where one was before. | — |
| [`InsideKernel.Reconstruction.undoable_keeps_no_verdict`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L143) | Where every step can be undone, no verdict is kept. Say that a verdict, once given, stands. If it is not there from the start, then it is never given. | — |
| [`InsideKernel.Reconstruction.a_whole_cannot_find_out`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L159) | What forgets nothing cannot find out. In anything finite, if every step can be undone, then nothing inside says for every row whether two different answers have come. | — |
| [`InsideKernel.Reconstruction.said_again_it_comes_near`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L174) | The same where not everything is settled. Let each step keep how well any two things can be told apart, and let there be only so much room. Then any row of answers, gone through often enough, leads back as near as one likes. | — |
| [`InsideKernel.Reconstruction.no_whole_finds_out`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L202) | No whole finds out, not even nearly. Let each step keep how well any two things can be told apart, and let there be only so much room. Then no question has a higher chance of \*yes\*, by a fixed amount, after every row with two… | — |
| [`InsideKernel.Reconstruction.no_whole_of_the_law_finds_out`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L224) | No whole that obeys the law finds out. Let each answer do something that can be undone: there and back again is staying put. Begin with anything, s. Let the answers come, ask any question v, and go back. Then no fixed gap in… | [one-law-finding-out](claims.md#one-law-finding-out) |
| [`InsideKernel.Reconstruction.findStep_verdict`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L268) | The verdict stands. | — |
| [`InsideKernel.Reconstruction.findStep_one`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L274) | After b the verdict comes with the first answer that is not b. | — |
| [`InsideKernel.Reconstruction.finder_finds`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L287) | Three kinds of state are enough to find out. | — |
| [`InsideKernel.Reconstruction.finder_is_the_thing`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L304) | What it keeps is the thing. Take for \*the same\* whatever no going on can tell apart: two rows are the same if every row that may still come brings the same verdict after both. Then what the smallest one keeps of a row is… | — |
| [`InsideKernel.Reconstruction.seat_injective`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L345) | None of them sit in the same place. | — |
| [`InsideKernel.Reconstruction.finder_needs`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L391) | To find out, one needs a place for every answer, one for the start and one for the verdict. With two answers that makes four things. finder\_finds says that this is enough. | — |
| [`InsideKernel.Reconstruction.finder_is_one`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L402) | And there is only one. Whatever finds out, and has no more things than it needs, is the smallest one under other names. | [one-law-finding-out](claims.md#one-law-finding-out) |
| [`InsideKernel.Reconstruction.true_of_change`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L486) | Where something changes, both answers have come. | — |
| [`InsideKernel.Reconstruction.change_of_both`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L496) | And where both have come, something changes. | — |
| [`InsideKernel.Reconstruction.first_storey_finds_out`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L514) | Storey 1 is finding out: it is surprised exactly if two different answers have come. | — |
| [`InsideKernel.Reconstruction.storey_rests_on_the_one_below`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L526) | Each storey rests on the one below. Whoever is never surprised at one storey is never surprised at any storey above it. | — |
| [`InsideKernel.Reconstruction.card_kept`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L562) | With the surprise itself, storey k has 2 ^ (k + 1) states. | — |
| [`InsideKernel.Reconstruction.tower_none`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L586) | Once surprised, always surprised. | — |
| [`InsideKernel.Reconstruction.tower_some`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L592) | One entry more. | — |
| [`InsideKernel.Reconstruction.tower_up`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L599) | A storey hears what changes in what the one below it hears. | — |
| [`InsideKernel.Reconstruction.tower_up_none`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L611) | So the upper one is surprised exactly when the lower one is surprised by the changes. | — |
| [`InsideKernel.Reconstruction.tower_tells`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L616) | It does tell whether storey k was surprised. | — |
| [`InsideKernel.Reconstruction.any_change_after`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L640) | From a first entry one can go on with any changes one likes. | — |
| [`InsideKernel.Reconstruction.any_change_before`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L650) | To a last entry one can come with any changes one likes. | — |
| [`InsideKernel.Reconstruction.all_reached`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L660) | Everything that can be kept does come up. | — |
| [`InsideKernel.Reconstruction.never_stuck`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L672) | There is always an answer that does not surprise. | — |
| [`InsideKernel.Reconstruction.never_both_unheard`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L683) | No two answers both lead back to the start. | — |
| [`InsideKernel.Reconstruction.never_crossed`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L692) | No two states differ only in what they call \*same\* and \*different\*. | — |
| [`InsideKernel.Reconstruction.tower_is_lean`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L718) | Nothing in the tower is kept in vain: what no going on can tell apart is the same. | — |
| [`InsideKernel.Reconstruction.some_surprise`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L779) | Every storey can be surprised. | — |
| [`InsideKernel.Reconstruction.storey_needs`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L793) | Every storey doubles the house. To tell whether storey k was ever surprised, a thing needs 2 ^ (k + 1) states: one more yes-or-no mark for every storey. | — |
| [`InsideKernel.Reconstruction.storey_is_enough`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L811) | And that is enough. | — |
| [`InsideKernel.Reconstruction.storey_is_the_thing`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L817) | What is kept at each storey is the thing. Two rows are the same if no going on makes storey k surprised after the one and not after the other. What the tower keeps of a row is exactly what that row is, and nothing besides. | — |
| [`InsideKernel.Reconstruction.there_is_a_last_looker`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L829) | There is a last one who looks. With m yes-or-no marks there are at most m - 1 storeys. So in anything finite there is a storey that nobody inside looks at. | — |
| [`InsideKernel.Reconstruction.storey_two_to_the`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L837) | Storey 2 ^ m compares with what was 2 ^ m steps ago. | — |
| [`InsideKernel.Reconstruction.tower_rests_on_twos`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L846) | The tower comes to rest on twos only. Some storey is never surprised exactly if the row repeats after 1, 2, 4, 8, ... steps. | — |
| [`InsideKernel.Reconstruction.a_waltz_never_rests`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L867) | In a waltz it never rests. If a row repeats after three steps and some storey is never surprised, then the row was always the same. So a waltz leaves no storey in peace. | — |
| [`InsideKernel.Reconstruction.goOn_bijective`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L904) | If what happens inside can be undone, then so can the step. | — |
| [`InsideKernel.Reconstruction.walk_bijective`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L919) | And so can the walk. | — |
| [`InsideKernel.Reconstruction.even_spread_stays`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L931) | Who forgets nothing gathers nowhere. Let many walkers start, one from every place in every state. If each step inside can be undone, then at every later time they find, all together, what they would have found by staying where… | — |
| [`InsideKernel.Reconstruction.nobody_beats_the_mean_from_everywhere`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L939) | So nobody who forgets nothing does better than the mean from everywhere. Whatever the rule and however long the walk, there is a start from which they find no more than the mean. | — |
| [`InsideKernel.Reconstruction.who_keeps_nothing_gathers_nowhere`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L955) | Who keeps nothing gathers nowhere. Someone without a compass can only turn round or go on. If all they go by is what is here now, then turning can always be undone. So there is a start from which they find no more than the mean. | — |
| [`InsideKernel.Reconstruction.whoever_forgets_nothing_runs_out`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L963) | Where the mean does not feed, whoever forgets nothing runs out. Let the mean of what there is to eat be less than what is burnt at each step. Then, however much they have in store, there is a start from which it is used up one… | — |
| [`InsideKernel.Reconstruction.arriving_is_forgetting`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L981) | To arrive from everywhere is to forget where one came from. If a walk brings everyone into a part of what there is, then some step inside cannot be undone. | — |
| [`InsideKernel.Reconstruction.exchange_shows_where_they_meet`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L997) | Exchange shows exactly where two things meet. L x m is how it goes for someone at x who has noted m. Let two such exchange their notes. What one gains the other loses, always, exactly if place and note each do their part alone… | — |
| [`InsideKernel.Reconstruction.same_or_different_must_meet`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L1009) | Same or different cannot be had by adding. Give every first answer a weight and every second answer a weight, and say \*different\* when the sum is large enough. No weights do it. So two answers that are compared have to meet. | — |
| [`InsideKernel.Reconstruction.taking_in`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L1030) | — | — |
| [`InsideKernel.Reconstruction.taking_out`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L1032) | — | — |
| [`InsideKernel.Reconstruction.not_its_own_less`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L1039) | Fewer of them are not its own either. | — |
| [`InsideKernel.Reconstruction.not_its_own_adds`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L1051) | And two lots of marks that are not its own are not its own together. | — |
| [`InsideKernel.Reconstruction.one_mark_at_a_time`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L1066) | One mark at a time is enough. To see whether many marks are its own, exchange them one by one. | — |
| [`InsideKernel.Reconstruction.its_edge_is_not_up_to_us`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L1078) | Where its edge runs is not up to us. Among all that is not its own there is a largest, and only one. What is left is its own. | — |
| [`InsideKernel.Reconstruction.no_edge_iff_nothing_matters`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L1086) | And where nothing makes a difference there is none. Nothing is its own exactly if it is the same thing whatever its marks are. Then every cut round it is ours. | — |
| [`InsideKernel.Reconstruction.still_the_same_ship`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L1095) | The ship of Theseus. Replace marks that are not its own, one after the other, by anything and as often as you like. It is still the same thing. | — |
| [`InsideKernel.Reconstruction.only_looking_back_gets_there`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L1129) | There is one way to get there: to turn when it was better before, and to go on when it is better now. \*To get there\* means: from any start, with anything kept, from the second step on one is at the best place at one of any two… | — |
| [`InsideKernel.Reconstruction.comparing_forgets`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L1156) | Comparing forgets: what was kept before is gone. | — |
| [`InsideKernel.Reconstruction.whoever_compares_gets_there`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L1163) | Whoever compares gets there. | — |
| [`InsideKernel.Reconstruction.walk_first`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L1178) | One step first, and then the rest. | — |
| [`InsideKernel.Reconstruction.goes_on_iff`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L1187) | With that much in store one goes on for ever, and with less one does not. | — |
| [`InsideKernel.Reconstruction.whoever_compares_goes_on`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L1209) | From anywhere, with anything kept, seven in store are enough for ever. | — |
| [`InsideKernel.Reconstruction.but_not_whoever_forgets_nothing`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L1213) | But whoever forgets nothing runs out in this world, however much they have in store and whatever they keep. | — |
| [`InsideKernel.Reconstruction.exchange_their_notes`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L1223) | Its own note keeps it going, and the other's ends it. Two alike stand at the same place with the same store, anything from one to six. One goes away from the best place and has kept that it was better before. The other goes… | — |
| [`InsideKernel.Reconstruction.way_and_note_meet`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L1242) | So in this world way and note do meet: the least store is no sum of one part for where they stand and where they go, and another for what they have kept. | — |
| [`InsideKernel.Reconstruction.its_note_is_its_own`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L1258) | Whoever compares has a note of its own. Take the note from an alike, and it is no longer the same thing. | — |
| [`InsideKernel.Reconstruction.same_way`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L1270) | Who turns always, or never, goes the same way whatever they have kept. | — |
| [`InsideKernel.Reconstruction.who_does_not_look_does_not_care`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L1285) | And who keeps without looking does not care. In the same world there is a stone. It keeps the last helping too, but whether it turns does not hang on that. Take the note from any alike, and it is still the same thing. So it is… | — |
| [`InsideKernel.Reconstruction.no_trial_shows_a_stone`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L1307) | No trial shows that something is a stone. However long one tries, there is a finite thing that gives no sign in any trial as short as that, and in every longer one tells exactly whether two different answers have come. | — |
| [`InsideKernel.Reconstruction.every_row_fits_a_closed_world`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L1335) | Every row fits a closed world. Whatever row of answers has come, there is a finite world, shut off and with every step undone by another, in which just this row is seen. So no row, however surprising, shows that something came… | — |
| [`InsideKernel.Reconstruction.alike_for_long`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L1354) | It can look settled for as long as you like. Ask k alike the same question. Each says \*yes\* with a chance d of its own. For every k there is a d above zero for which nearly always all of them agree. | — |
| [`InsideKernel.Reconstruction.but_not_for_ever`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L1370) | But not for ever. For every fixed doubt, the chance that all agree goes to zero as more are asked. | — |
| [`InsideKernel.Reconstruction.chances_can_be_told`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L1379) | The chances can be told, even to someone contrary. They hear how likely they are to do it, and that may change how likely it is. If that has no jumps, then there is a number that is still true after it has been told. But to… | — |
| [`InsideKernel.Reconstruction.balance_many`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L1405) | What is in balance for one step is in balance for many. | — |
| [`InsideKernel.Reconstruction.balance_iff_notes_tell_both_ways`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L1423) | In balance, a note tells as much of tomorrow as of yesterday. And only there. So whoever remembers what was, and does not know as much of what will be, is out of balance. (Known in other words: Onsager, 1931; Kolmogorov, 1936.) | — |
| [`InsideKernel.Reconstruction.notes_tell_both_ways_iff_every_loop`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L1437) | Memory has a direction exactly where something is left over round a loop. In a network that jumps by chance, with every jump possible, there are weights for which every note tells as much of what comes as of what was. That is… | — |
| [`InsideKernel.Reconstruction.in_balance_no_verdict`](../papers/one-law-2026-12-17/formal/InsideKernel/Asking.lean#L1445) | In balance nothing is ever found out. Say that a verdict, once given, stands: no step leads out of V. Then in balance no step leads into it either, from any place that is ever visited. | — |

## InsideKernel.Balls

[Open `papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean) · 827 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Balls.sg_sq`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L77) | — | — |
| [`InsideKernel.Balls.continuous_look`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L88) | — | — |
| [`InsideKernel.Balls.continuous_seen`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L92) | — | — |
| [`InsideKernel.Balls.allRound_lin`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L97) | Adding up all round keeps sums and multiples. | — |
| [`InsideKernel.Balls.continuous_pairs`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L122) | — | — |
| [`InsideKernel.Balls.allRound_pairs`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L127) | All round, only the part that treats all directions alike is left. Three looks at right angles would have told as much. | — |
| [`InsideKernel.Balls.ladder_bends`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L182) | The gap bends at every rung by what that rung leaves. | — |
| [`InsideKernel.Balls.ladder_rays`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L201) | Two rays from one place. The gap grows with the way, and the ladder changes it by k s ^ 3 / 6. | — |
| [`InsideKernel.Balls.ladder_moments`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L213) | Two moments of one clock, carried out along a ray. The gap starts as 1, and the ladder changes it by k s ^ 2 / 2. So clocks out there and the clock here do not keep step. | — |
| [`InsideKernel.Balls.echo_eq`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L244) | — | — |
| [`InsideKernel.Balls.edge_eq`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L251) | — | — |
| [`InsideKernel.Balls.room_eq`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L255) | — | — |
| [`InsideKernel.Balls.continuous_bend`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L263) | — | — |
| [`InsideKernel.Balls.continuous_echo`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L265) | — | — |
| [`InsideKernel.Balls.priced`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L270) | Charge a ball c for each unit of its room. The rule by which it was drawn enters with the weight 2 - c. | — |
| [`InsideKernel.Balls.across`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L283) | What loops leave across one's own time is twice Einstein's table, as the one at rest sees it. | — |
| [`InsideKernel.Balls.allRound_echo`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L291) | All round, the rule of echoes adds up to what loops leave with one side along one's own time. | — |
| [`InsideKernel.Balls.Own.complete`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L311) | — | — |
| [`InsideKernel.Balls.Leaves.seenBy`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L338) | — | — |
| [`InsideKernel.Balls.ric_seenBy`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L354) | Ricci's table is a table for everyone. | — |
| [`InsideKernel.Balls.all_seenBy`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L375) | The one number is the same for everyone. | — |
| [`InsideKernel.Balls.ein_seenBy`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L385) | What the mover finds at rest with themself is what anyone sees of Einstein's table along that motion. | — |
| [`InsideKernel.Balls.same_echo_time`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L399) | The same echo time tells one number. Compare balls whose echoes are back within the same time. Their edges differ by one number, and it is the same for everyone, however they move. So this comparison cannot say what anybody holds. | — |
| [`InsideKernel.Balls.same_room`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L410) | The same room tells Einstein's table. Compare balls with the same room inside. Their edges differ by Einstein's table, as the mover sees it, and it does not matter by which rule δ the balls were drawn. | — |
| [`InsideKernel.Balls.drawn_by_helpers`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L418) | Drawn by helpers. Helpers stand all along the rays. Each measures the short echo to the next, and all rays are made equally long. Then the table is Einstein's at every price, and only the number in front of it depends on the… | — |
| [`InsideKernel.Balls.priced_by_echo`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L431) | Draw the balls by echoes and charge c for each unit of room. At 0 the table is one number. At 2 it is six times Einstein's. | — |
| [`InsideKernel.Balls.table_two`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L450) | At the price 2 the table is Einstein's. | — |
| [`InsideKernel.Balls.the_rule_does_not_matter_iff`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L456) | The rule does not matter. Nobody can say by which rule a ball ought to be drawn. The answer is free of the rule exactly if a ball is charged 2 for each unit of its room. | — |
| [`InsideKernel.Balls.round_a_box`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L477) | Round a box. A box has twelve links, and from one corner to the opposite one there are six ways. Two ways next to each other differ by one face. So walk round the six faces one after the other, each time from the same corner.… | — |
| [`InsideKernel.Balls.Drift.ric_leaks`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L494) | The change of the one number is twice what leaks out of Ricci's table. | — |
| [`InsideKernel.Balls.Drift.mix_leaks`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L518) | What leaks out of a mixture of Ricci's table and the one number. | — |
| [`InsideKernel.Balls.uneven_drift`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L540) | — | — |
| [`InsideKernel.Balls.uneven_all`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L553) | — | — |
| [`InsideKernel.Balls.kept_iff`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L559) | Only one table can be kept. Mix Ricci's table with the one number in any way. What goes in comes out, in every world, exactly for Einstein's mixture. | — |
| [`InsideKernel.Balls.the_account_is_kept_iff`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L572) | The account can be kept. Draw small balls by echoes. What goes in comes out, in every world, exactly if a ball is charged 2 for each unit of its room. Balls with the same echo time are the price 0, and there the account leaks… | — |
| [`InsideKernel.Balls.one_price`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L584) | Two demands, one price. That it must not matter how a ball was drawn, and that an account can be kept by someone who has only echoes, seem to have nothing to do with each other. They ask for the same price of room. | — |
| [`InsideKernel.Balls.content_is_kept`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L592) | Content is kept. Let the edge pay for content at every place, κ to one. Then no content can come from nothing, and none can be lost. What goes into a small box comes out, because round the box every side is walked there and back. | — |
| [`InsideKernel.Balls.leaves_of_links`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L614) | What small loops leave has its two signs, whatever the turns on the links may be. | — |
| [`InsideKernel.Balls.round_of_no_gap`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L628) | Whoever is back is back. No small loop leaves a gap, only a turn. Then the turns of the three small loops that three directions span add up to nothing. | — |
| [`InsideKernel.Balls.pairs_alike`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L644) | Then what small loops leave treats its two pairs alike: the two sides, and the two directions of the turn. | — |
| [`InsideKernel.Balls.steps_tell_turns`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L651) | The steps tell the turns. Say how steps differ from place to place, in any way at all. Then there is exactly one way to carry directions along that keeps every interval and leaves no gap. So turns are no second thing beside… | — |
| [`InsideKernel.Balls.where_is_a_name`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L677) | Where a place is, is a name. Move every place by a little, ξ. Then the steps change, and no loop notices. The same turns still leave no gap. | — |
| [`InsideKernel.Balls.drift_of_links`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L686) | Drift comes for nothing. Let steps differ from place to place in any way at all, and let directions be carried so that every interval is kept and no small loop leaves a gap. Then the change of what small loops leave, from each… | — |
| [`InsideKernel.Balls.what_goes_in_comes_out`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L705) | What goes in comes out. Let the edge pay for content at every place. Then in each step what comes out of a small box on the far sides is what went in on the near ones. No premise about content is needed for this. It is what… | [one-law-gravity-step](claims.md#one-law-gravity-step) |
| [`InsideKernel.Balls.no_stars_at_another_price`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L722) | At any other price there are no stars. Let the edge pay for content at every place, with balls that are charged something else than 2 for each unit of room, and let what goes in come out. Then content, added up over its four… | — |
| [`InsideKernel.Balls.own_of_unit`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L746) | — | — |
| [`InsideKernel.Balls.exists_own`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L764) | Whoever moves slower than light has own directions, and the first of them is the motion, up to a number. | — |
| [`InsideKernel.Balls.only_one_clock_for_a_ball`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L794) | The clock of a small ball has no choice. Let it take light to light. So there is one rule f for both: what comes in at t + r moves on by f (t + r), and what goes out at t - r by f (t - r). Let it treat all directions at a… | — |
| [`InsideKernel.Balls.weight_of_a_ball`](../papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean#L819) | The same number on both sides. What lies at the distance r inside a small ball counts (1 - r ^ 2) / 2 on its clock, because there is no other clock for it (only\_one\_clock\_for\_a\_ball). Added up over the ball, one unit of… | — |

## InsideKernel.Bets

[Open `papers/one-law-2026-12-17/formal/InsideKernel/Bets.lean`](../papers/one-law-2026-12-17/formal/InsideKernel/Bets.lean) · 835 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Bets.isOpen_half`](../papers/one-law-2026-12-17/formal/InsideKernel/Bets.lean#L58) | — | — |
| [`InsideKernel.Bets.closure_half`](../papers/one-law-2026-12-17/formal/InsideKernel/Bets.lean#L60) | — | — |
| [`InsideKernel.Bets.isConnected_half`](../papers/one-law-2026-12-17/formal/InsideKernel/Bets.lean#L63) | — | — |
| [`InsideKernel.Bets.still_between_two_edges`](../papers/one-law-2026-12-17/formal/InsideKernel/Bets.lean#L70) | Nothing can change between two honest edges. Something is followed through half a round. It stays bounded, and at both edges it is a plain number, with nothing imaginary in it. Then it has not changed at all. | — |
| [`InsideKernel.Bets.Ray.together`](../papers/one-law-2026-12-17/formal/InsideKernel/Bets.lean#L146) | Small changes of the step and of the mark make a small change. | — |
| [`InsideKernel.Bets.mirror`](../papers/one-law-2026-12-17/formal/InsideKernel/Bets.lean#L164) | The other side is read backwards, and read that way its path is as smooth as it was. | — |
| [`InsideKernel.Bets.why_two_pi`](../papers/one-law-2026-12-17/formal/InsideKernel/Bets.lean#L188) | Why two pi. Something is done here and read there, with a step of light in between. Let the clock run on both sides. Then the same comes back exactly if meanwhile the step is drawn in by exp (-2 π t). Nothing about a rate was… | — |
| [`InsideKernel.Bets.clock_stretches_steps`](../papers/one-law-2026-12-17/formal/InsideKernel/Bets.lean#L283) | The clock stretches the steps. If the marks of either side are enough to build everything, the clock does the same to every step, whatever it is taken from: in a time t it draws the step in by exp (-2 π t). | — |
| [`InsideKernel.Bets.rate_is_two_pi`](../papers/one-law-2026-12-17/formal/InsideKernel/Bets.lean#L306) | The rate is two pi. Suppose that the clock of a cut stretches the steps along a ray at some steady rate. Then the rate is 2 π, or the steps do nothing at all. | [one-law-two-pi](claims.md#one-law-two-pi) |
| [`InsideKernel.Bets.moving_is_the_clock`](../papers/one-law-2026-12-17/formal/InsideKernel/Bets.lean#L348) | At a cut, moving is letting the clock run. Whoever moves sees the steps along a ray of light stretched by a factor. For every factor there is a time at which the clock of the cut does just that, to every step at once. Exact… | — |
| [`InsideKernel.Bets.two_clocks_differ_by_a_step`](../papers/one-law-2026-12-17/formal/InsideKernel/Bets.lean#L361) | Two clocks leave a step. Let steps add. Move a cut by one step a, and its clock moves along. Let the clock of the moved cut run for a time t, and the clock of the first cut run back for as long. What is left is a step, by (1 -… | — |
| [`InsideKernel.Bets.how_hot_an_edge_is`](../papers/one-law-2026-12-17/formal/InsideKernel/Bets.lean#L387) | How hot an edge is. Stay at the distance x from a cut. The inner clock takes you along both rays of light at once, out along the one by exp (2 π t) and in along the other by exp (-2 π t). What a clock that you carry reads is… | — |
| [`InsideKernel.Bets.clockOf_apply`](../papers/one-law-2026-12-17/formal/InsideKernel/Bets.lean#L439) | — | — |
| [`InsideKernel.Bets.clock_here`](../papers/one-law-2026-12-17/formal/InsideKernel/Bets.lean#L443) | It is the clock of section 5: the turning half of the twist (tick). | — |
| [`InsideKernel.Bets.clock_there`](../papers/one-law-2026-12-17/formal/InsideKernel/Bets.lean#L451) | — | — |
| [`InsideKernel.Bets.path_is_smooth`](../papers/one-law-2026-12-17/formal/InsideKernel/Bets.lean#L460) | Where each way only turns and stretches, half a round can be followed without a break. | — |
| [`InsideKernel.Bets.half_a_round_swaps`](../papers/one-law-2026-12-17/formal/InsideKernel/Bets.lean#L484) | Half a round swaps the sides. Do something on this side of a cut and follow the clock for half a round. Then it is the same thing, done on the other side. And from there the way back goes against the clock. So what Cut asks of… | — |
| [`InsideKernel.Bets.marks_apart`](../papers/one-law-2026-12-17/formal/InsideKernel/Bets.lean#L521) | What is done here and what is done there can be asked in any order. | — |
| [`InsideKernel.Bets.marks_reach_all`](../papers/one-law-2026-12-17/formal/InsideKernel/Bets.lean#L558) | The marks of either side are enough to build everything. | — |
| [`InsideKernel.Bets.road_of_the_ball`](../papers/one-law-2026-12-17/formal/InsideKernel/Bets.lean#L588) | The road is the Universal Hyperbolic Law. A small ball has only one clock (Balls.only\_one\_clock\_for\_a\_ball). Let it turn round the edge at the rate 2 π, as it has to (rate\_is\_two\_pi). Follow it along a ray of light, from the… | — |
| [`InsideKernel.Bets.half_a_round_inverts`](../papers/one-law-2026-12-17/formal/InsideKernel/Bets.lean#L599) | Half a round turns inside out. Follow the road of a ball's clock for half a round, at any steady rate. It takes the place u inside the ball to the place 1 / u outside, exactly if the rate is 2 π, or three, five, seven times… | — |
| [`InsideKernel.Bets.one_table`](../papers/one-law-2026-12-17/formal/InsideKernel/Bets.lean#L655) | One table. Let cost a N be what a step a costs, counted through a small face N. The face is told by the way it looks and by how large it is. Steps add. Small changes change little. A face twice as large counts twice. And no… | — |
| [`InsideKernel.Bets.empty_iff_balance`](../papers/one-law-2026-12-17/formal/InsideKernel/Bets.lean#L714) | Empty means: as unsure as the room allows. A small ball is weighed by p, and a little content changes the weights in the direction d. Meanwhile its edge changes by e for each unit of content, at the same room. Add up what is… | — |
| [`InsideKernel.Bets.onEdge_pair`](../papers/one-law-2026-12-17/formal/InsideKernel/Bets.lean#L744) | What two places have of each other, if a ruler sits on links: the link between them, counted from both ends. | — |
| [`InsideKernel.Bets.agree_on_every_link`](../papers/one-law-2026-12-17/formal/InsideKernel/Bets.lean#L764) | Two rulers on links. One ruler says how unsure each link makes, the other how large it is by echoes. They agree for every region, η to one, exactly if they agree on every single link. So it is enough that all links are of one… | — |
| [`InsideKernel.Bets.one_kind_of_link`](../papers/one-law-2026-12-17/formal/InsideKernel/Bets.lean#L784) | One kind of link. S A says how unsure the part A is. Let sharing add, as in sharing\_adds\_iff\_edge. The other ruler measures an edge link by link, by echoes. Then the two rulers agree for every part, η to one, exactly if any… | — |
| [`InsideKernel.Bets.two_rulers_agree_iff`](../papers/one-law-2026-12-17/formal/InsideKernel/Bets.lean#L805) | The bet on two rulers, neither more nor less. S A says how unsure the part A is. The other ruler measures the edge of A link by link, by echoes. The two agree for every part, η to one, exactly if four things hold. Where there… | — |

## InsideKernel.Capacity

[Open `papers/one-law-2026-12-17/formal/InsideKernel/Capacity.lean`](../papers/one-law-2026-12-17/formal/InsideKernel/Capacity.lean) · 103 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Reconstruction.joined_stay`](../papers/one-law-2026-12-17/formal/InsideKernel/Capacity.lean#L27) | If one trip is staying put, rule 3 at size k + 1 is W 1 - k times rule 3 at size k. | — |
| [`InsideKernel.Reconstruction.capacity_whole`](../papers/one-law-2026-12-17/formal/InsideKernel/Capacity.lean#L35) | Capacity is a whole number. | — |
| [`InsideKernel.Reconstruction.capacity_exact`](../papers/one-law-2026-12-17/formal/InsideKernel/Capacity.lean#L55) | Rule 3 fails at size m when the capacity is m, so no smaller bound would do. | — |
| [`InsideKernel.Reconstruction.BoundedWeb.capacity`](../papers/one-law-2026-12-17/formal/InsideKernel/Capacity.lean#L75) | Values that obey the rules have a whole-number capacity at every observer. | — |
| [`InsideKernel.Reconstruction.bounded_web_iff_quantum`](../papers/one-law-2026-12-17/formal/InsideKernel/Capacity.lean#L86) | Theorem 1 with no capacity assumed. Round trips obey rules 1 to 3, with each observer bounded somewhere, exactly when they are the traces of a web of finite quantum records. | — |
| [`InsideKernel.Reconstruction.capacity_unique`](../papers/one-law-2026-12-17/formal/InsideKernel/Capacity.lean#L97) | The capacities are fixed by the values. | — |

## InsideKernel.Currency

[Open `papers/one-law-2026-12-17/formal/InsideKernel/Currency.lean`](../papers/one-law-2026-12-17/formal/InsideKernel/Currency.lean) · 245 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Reconstruction.one_number_closes`](../papers/one-law-2026-12-17/formal/InsideKernel/Currency.lean#L44) | If what follows goes by one number, in whatever currency, every small loop closes. | — |
| [`InsideKernel.Reconstruction.loops_make_a_number`](../papers/one-law-2026-12-17/formal/InsideKernel/Currency.lean#L57) | Where loops close, a number is born. Suppose every result can be reached from each side in exactly one way, and every small loop closes. Then the results can be added like numbers, each side has a worth, and what follows goes… | — |
| [`InsideKernel.Reconstruction.one_number_iff_loops_close`](../papers/one-law-2026-12-17/formal/InsideKernel/Currency.lean#L93) | One number crosses if and only if every small loop closes. The left side speaks of a hidden worth. The right side speaks only of which handovers end alike. | — |
| [`InsideKernel.Reconstruction.currency_unique`](../papers/one-law-2026-12-17/formal/InsideKernel/Currency.lean#L105) | The currency is not a matter of taste. If two currencies describe the same handovers, one is the other in another unit and with another zero. | — |
| [`InsideKernel.Reconstruction.uhl_closes`](../papers/one-law-2026-12-17/formal/InsideKernel/Currency.lean#L125) | The Universal Hyperbolic Law closes. So it is plain adding in some currency, and the currency is artanh (uhl\_adds). | — |
| [`InsideKernel.Reconstruction.uhl_has_one_currency`](../papers/one-law-2026-12-17/formal/InsideKernel/Currency.lean#L145) | The Universal Hyperbolic Law has one currency. Any smooth enough measure of steps that simply adds when steps are put together by the law is artanh, in some unit. So nobody chooses the measure of evidence. The law does. | [one-law-plus](claims.md#one-law-plus) |
| [`InsideKernel.Reconstruction.worth_keeps_four`](../papers/one-law-2026-12-17/formal/InsideKernel/Currency.lean#L187) | Four readings do not ask for the currency. Let a thing at density n be worth n / (1 + n / c): alone it counts in full, crowded it counts for less. Four readings give the same number in either way of counting. | — |
| [`InsideKernel.Reconstruction.forecast_from_the_safe_side`](../papers/one-law-2026-12-17/formal/InsideKernel/Currency.lean#L213) | The safe side flatters. A population of density n is thinned s times each day, and tomorrow's density is f (w n / s), where w n is what the population is worth. At the edge E a population n just gets back what it had. Someone… | — |

## InsideKernel.Cut

[Open `papers/one-law-2026-12-17/formal/InsideKernel/Cut.lean`](../papers/one-law-2026-12-17/formal/InsideKernel/Cut.lean) · 461 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Reconstruction.Through.of_fintype`](../papers/one-law-2026-12-17/formal/InsideKernel/Cut.lean#L46) | — | — |
| [`InsideKernel.Reconstruction.Through.turn`](../papers/one-law-2026-12-17/formal/InsideKernel/Cut.lean#L53) | No side is first. Turn the table round and the same size crosses. | — |
| [`InsideKernel.Reconstruction.Through.part`](../papers/one-law-2026-12-17/formal/InsideKernel/Cut.lean#L59) | Looking at part of the world never shows more. | — |
| [`InsideKernel.Reconstruction.Through.chain`](../papers/one-law-2026-12-17/formal/InsideKernel/Cut.lean#L65) | Passing things on never adds to the record. | — |
| [`InsideKernel.Reconstruction.Through.mix`](../papers/one-law-2026-12-17/formal/InsideKernel/Cut.lean#L74) | Two worlds mixed need at most both records. | — |
| [`InsideKernel.Reconstruction.Through.join`](../papers/one-law-2026-12-17/formal/InsideKernel/Cut.lean#L84) | Two worlds side by side: the sizes multiply. | — |
| [`InsideKernel.Reconstruction.Through.more`](../papers/one-law-2026-12-17/formal/InsideKernel/Cut.lean#L96) | A larger record will do too. | — |
| [`InsideKernel.Reconstruction.loopCount_eq_loopPoly`](../papers/one-law-2026-12-17/formal/InsideKernel/Cut.lean#L111) | — | — |
| [`InsideKernel.Reconstruction.Through.illusion`](../papers/one-law-2026-12-17/formal/InsideKernel/Cut.lean#L115) | Too many columns always hold an illusion. | — |
| [`InsideKernel.Reconstruction.window_zero_of_illusion`](../papers/one-law-2026-12-17/formal/InsideKernel/Cut.lean#L137) | An illusion makes the window's determinant vanish. | — |
| [`InsideKernel.Reconstruction.foretold`](../papers/one-law-2026-12-17/formal/InsideKernel/Cut.lean#L144) | The missing entry. If every window of size n + 1 vanishes, then one good window of size n foretells every other entry of the table. | — |
| [`InsideKernel.Reconstruction.through_of_windows`](../papers/one-law-2026-12-17/formal/InsideKernel/Cut.lean#L181) | If every window of size n + 1 vanishes, a record of size n is enough. | — |
| [`InsideKernel.Reconstruction.floating`](../papers/one-law-2026-12-17/formal/InsideKernel/Cut.lean#L195) | The floating theorem. Six things that can be said about a cut. Each one is the start of all the others, so none of them is the start. | — |
| [`InsideKernel.Reconstruction.through_iff_windows`](../papers/one-law-2026-12-17/formal/InsideKernel/Cut.lean#L273) | The first two faces, ready for use. | — |
| [`InsideKernel.Reconstruction.through_iff_rank`](../papers/one-law-2026-12-17/formal/InsideKernel/Cut.lean#L278) | For a finite table, the size is what is usually called its rank. | — |
| [`InsideKernel.Reconstruction.mem_illusions`](../papers/one-law-2026-12-17/formal/InsideKernel/Cut.lean#L309) | — | — |
| [`InsideKernel.Reconstruction.seen_and_illusions`](../papers/one-law-2026-12-17/formal/InsideKernel/Cut.lean#L314) | Nothing is lost. What crosses the cut and what is an illusion on one side of it add up to everything on that side. So the size of the record can be read from what cannot be seen. | — |
| [`InsideKernel.Reconstruction.finite_now`](../papers/one-law-2026-12-17/formal/InsideKernel/Cut.lean#L372) | Now is finite, so nature is linear. Let W give a number to every history, where histories can be put one after another. Cut every history at "now", into what came before and what comes next. If only a record of finite size… | — |
| [`InsideKernel.Reconstruction.every_shadow_keeps_the_loops`](../papers/one-law-2026-12-17/formal/InsideKernel/Cut.lean#L441) | What every shadow keeps. A record moves by the same step A again and again, and we see only one number of it, read in any way at all. Whatever the reading and whatever the start, the numbers obey one and the same rule, and its… | — |
| [`InsideKernel.Reconstruction.loops_backwards`](../papers/one-law-2026-12-17/formal/InsideKernel/Cut.lean#L453) | The rule's coefficients, read backwards, are the loop count. | — |

## InsideKernel.Diary

[Open `papers/one-law-2026-12-17/formal/InsideKernel/Diary.lean`](../papers/one-law-2026-12-17/formal/InsideKernel/Diary.lean) · 234 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Reconstruction.look_eq`](../papers/one-law-2026-12-17/formal/InsideKernel/Diary.lean#L46) | Only the parts that cross the border count. | — |
| Private [`InsideKernel.Reconstruction.sum_symmDiff_two`](../papers/one-law-2026-12-17/formal/InsideKernel/Diary.lean#L55) | — | — |
| [`InsideKernel.Reconstruction.pattern_symmDiff`](../papers/one-law-2026-12-17/formal/InsideKernel/Diary.lean#L64) | Doing one round on top of another adds what the checks say. | — |
| [`InsideKernel.Reconstruction.look_symmDiff`](../papers/one-law-2026-12-17/formal/InsideKernel/Diary.lean#L69) | — | — |
| [`InsideKernel.Reconstruction.closed_iff`](../papers/one-law-2026-12-17/formal/InsideKernel/Diary.lean#L74) | A closed region is even in every round, and nothing else is. | — |
| [`InsideKernel.Reconstruction.half_of_the_rounds`](../papers/one-law-2026-12-17/formal/InsideKernel/Diary.lean#L97) | If a hurt part crosses the border, the set looks odd in exactly half of the possible rounds. | — |
| [`InsideKernel.Reconstruction.diary_misses`](../papers/one-law-2026-12-17/formal/InsideKernel/Diary.lean#L126) | How long a diary is needed. Of all diaries of K rounds, one in 2 ^ K misses the hurt part. | — |
| [`InsideKernel.Reconstruction.joined_symm`](../papers/one-law-2026-12-17/formal/InsideKernel/Diary.lean#L135) | A chain of hurt parts can be walked both ways. | — |
| [`InsideKernel.Reconstruction.ends_can_speak`](../papers/one-law-2026-12-17/formal/InsideKernel/Diary.lean#L143) | Along a chain of hurt parts the two end checks can be made to speak alone. | — |
| [`InsideKernel.Reconstruction.told_mono`](../papers/one-law-2026-12-17/formal/InsideKernel/Diary.lean#L169) | What the hurt parts of B can make the checks say, the hurt parts of C can as well, if every region of B lies inside a region of C. | — |
| [`InsideKernel.Reconstruction.diary_is_regions`](../papers/one-law-2026-12-17/formal/InsideKernel/Diary.lean#L185) | An endless diary tells exactly the regions: no more and no less. Two ways of being hurt can make the checks say the same things if and only if they join up the same checks. | — |
| [`InsideKernel.Reconstruction.left_is_a_loop`](../papers/one-law-2026-12-17/formal/InsideKernel/Diary.lean#L208) | What is left is a loop. Two explanations of the same checks differ by something that closes at every check. | — |
| [`InsideKernel.Reconstruction.kept_unless_it_goes_round`](../papers/one-law-2026-12-17/formal/InsideKernel/Diary.lean#L217) | The ignorance that is left does no harm unless a region goes all the way round. w e says whether part e crosses a line drawn once round the memory. If the line can be labelled away inside the regions (side), that is, if no… | — |

## InsideKernel.Empty

[Open `papers/one-law-2026-12-17/formal/InsideKernel/Empty.lean`](../papers/one-law-2026-12-17/formal/InsideKernel/Empty.lean) · 695 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Bets.charged_after`](../papers/one-law-2026-12-17/formal/InsideKernel/Empty.lean#L73) | What is charged after something was done: each thing is charged by the share in which it ends up at the others. | — |
| [`InsideKernel.Bets.mixing_never_wins`](../papers/one-law-2026-12-17/formal/InsideKernel/Empty.lean#L89) | Mixing never wins. If what is dearer is never heavier, no mixing makes the whole cheaper, as long as everything ends up somewhere and every place is filled as before. A mixture is made of exchanges (Birkhoff), and for… | — |
| [`InsideKernel.Bets.shares_are_fair`](../papers/one-law-2026-12-17/formal/InsideKernel/Empty.lean#L110) | What can be undone moves everything in fair shares: each thing ends up somewhere, and every place is filled as before. | — |
| [`InsideKernel.Bets.no_exchange_wins`](../papers/one-law-2026-12-17/formal/InsideKernel/Empty.lean#L128) | If nothing wins, no exchange does. | — |
| [`InsideKernel.Bets.dearer_is_rarer`](../papers/one-law-2026-12-17/formal/InsideKernel/Empty.lean#L155) | What is dearer is never heavier. If no exchange wins, a row that costs more weighs no more. Otherwise the two would change places. | — |
| [`InsideKernel.Bets.rows_in_order`](../papers/one-law-2026-12-17/formal/InsideKernel/Empty.lean#L169) | The same, told by what the own clock reads. A row of r copies at i and s copies at l is set against one at j and m. | — |
| [`InsideKernel.Bets.own_clock_is_on_the_wall`](../papers/one-law-2026-12-17/formal/InsideKernel/Empty.lean#L187) | The clock on the wall is your own. No exchange wins anything from the clock on the wall, however many alike copies are taken, and that clock does not charge the same for everything. Then what the own clock reads is what the… | — |
| [`InsideKernel.Bets.balance_is_rare`](../papers/one-law-2026-12-17/formal/InsideKernel/Empty.lean#L250) | A part in heat balance weighs a row of copies by what the row costs, and by nothing else. So what is dearer is never heavier. | — |
| [`InsideKernel.Bets.balance_gives_nothing`](../papers/one-law-2026-12-17/formal/InsideKernel/Empty.lean#L260) | In heat balance nothing wins. | — |
| [`InsideKernel.Bets.balanced_weights`](../papers/one-law-2026-12-17/formal/InsideKernel/Empty.lean#L267) | If the own clock reads what the clock on the wall charges, the part is in heat balance. | — |
| [`InsideKernel.Bets.unsure_means_balance`](../papers/one-law-2026-12-17/formal/InsideKernel/Empty.lean#L292) | Whoever is as unsure as the cost allows has only one clock: the own one is the one on the wall, at some pace and never backwards. | — |
| [`InsideKernel.Bets.empty_gives_nothing`](../papers/one-law-2026-12-17/formal/InsideKernel/Empty.lean#L360) | What is empty gives nothing. A part weighs its things by p. A clock on the wall charges c for each, and not the same for all. Then five sentences are one: 1. nothing that can be done and undone, with however many alike copies,… | [one-law-empty](claims.md#one-law-empty) |
| [`InsideKernel.Bets.nobody_wins_from_their_own_clock`](../papers/one-law-2026-12-17/formal/InsideKernel/Empty.lean#L400) | Nobody wins from their own clock. No bet goes in here. Let the clock on the wall charge what your own clock reads. Then nothing that you can do and undo wins you anything, with however many alike copies. | — |
| [`InsideKernel.Bets.a_whole_gives_nothing_iff`](../papers/one-law-2026-12-17/formal/InsideKernel/Empty.lean#L406) | A whole gives nothing exactly if steps turn one way only. Where nothing is cut off, one thing is the case and all the others are not. Then nothing can be won exactly if nothing is cheaper than what is the case. Count from… | — |
| [`InsideKernel.Bets.something_is_empty`](../papers/one-law-2026-12-17/formal/InsideKernel/Empty.lean#L430) | For one observer something is always empty. Whatever a clock on the wall charges, there is something from which nothing can be won: the cheapest there is. So the bet is not that something is empty. It is that what is empty for… | — |
| [`InsideKernel.Bets.nobody_overtakes`](../papers/one-law-2026-12-17/formal/InsideKernel/Empty.lean#L436) | Nobody overtakes a message. Here E is what things cost whoever stays, and P what a step of each costs. Whoever moves with the speed v is charged E + v P. Let what is empty give nothing to anyone who is slower than s. Then a… | — |
| [`InsideKernel.Bets.one_cone_for_all`](../papers/one-law-2026-12-17/formal/InsideKernel/Empty.lean#L461) | One cone for all. There are several kinds of messages, and those of the kind k go with the speed s k. Let what is empty give nothing to anyone who is slower than the messages of some kind. Then all kinds go with the same speed. | — |
| [`InsideKernel.Bets.one_pace_for_all`](../papers/one-law-2026-12-17/formal/InsideKernel/Empty.lean#L473) | One pace for all. Two places have nothing to do with each other, and from both together nothing can be won. Then both clocks go at the same pace. (For bodies that are warm this is the zeroth law.) | — |
| [`InsideKernel.Bets.the_edge_pays`](../papers/one-law-2026-12-17/formal/InsideKernel/Empty.lean#L494) | The edge pays. A ball has an edge, whose things weigh p, and an inside, whose things weigh q. Nothing can be won from it in room. Now change it a little in any way that keeps its room. Then what the clock inside reads more,… | — |
| [`InsideKernel.Bets.nothing_to_win_is_at_rest`](../papers/one-law-2026-12-17/formal/InsideKernel/Empty.lean#L511) | Nothing to win, so at rest. The same ball. If nothing can be won from it in room, its doubt, inside and at the edge taken together, is as large as it can be nearby. This is what the statement about gravity asks of an empty… | — |
| [`InsideKernel.Bets.no_fixed_crowd_is_enough`](../papers/one-law-2026-12-17/formal/InsideKernel/Empty.lean#L537) | No fixed number of copies is enough. Take any number you like. There is a part from which no crowd up to that size wins anything, and yet a larger crowd does. So \*however many\* cannot be left out, as in the law. | [one-law-empty](claims.md#one-law-empty) |
| [`InsideKernel.Bets.nothing_slopes`](../papers/one-law-2026-12-17/formal/InsideKernel/Empty.lean#L590) | Something is never below nothing, and at every place it is at least half of what it is a step before and a step after, for steps of any size. Then it is the same everywhere. A slope would lead it below nothing, on one side or… | — |
| [`InsideKernel.Bets.doubt_sits_on_the_edge`](../papers/one-law-2026-12-17/formal/InsideKernel/Empty.lean#L621) | Doubt sits on the edge. A stretch is told by how far it reaches along the two rays of light, a and b. S a b is how unsure it makes. Three things go in: \* doubt is never less than nothing, and it is a number (so it is finite),… | — |
| [`InsideKernel.Bets.one_ruler_on_an_edge`](../papers/one-law-2026-12-17/formal/InsideKernel/Empty.lean#L649) | One ruler on an edge. Two rulers count pieces of an edge. Each of them adds, gives a number to whatever is bounded, and does not notice if a piece is moved along the edge. Then they are one ruler, up to a number. So if doubt… | — |
| [`InsideKernel.Bets.little_adds`](../papers/one-law-2026-12-17/formal/InsideKernel/Empty.lean#L658) | Little things add. Small loops leave something that is nearly nothing, 1 + x with a small x. Walk one after the other. Then what they leave is nearly the sum, and what is missing is smaller by one order. | — |
| [`InsideKernel.Bets.half_each_way_leaves_a_quarter`](../papers/one-law-2026-12-17/formal/InsideKernel/Empty.lean#L684) | Half the steps each way leave a quarter. A loop is paved with k times k small ones. What they leave adds up to what the loop leaves, and no two of them differ by more than ε. Then each of them leaves one part in k times k, to… | — |

## InsideKernel.Everyday

[Open `papers/one-law-2026-12-17/formal/InsideKernel/Everyday.lean`](../papers/one-law-2026-12-17/formal/InsideKernel/Everyday.lean) · 432 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.written_down_is_a_list`](../papers/one-law-2026-12-17/formal/InsideKernel/Everyday.lean#L28) | What is written down elsewhere is one list. Here ψ is what is the case, fact i is a question asked here, and mark i is a question asked somewhere else that always agrees with it (told). Elsewhere means that asking there… | — |
| [`InsideKernel.known_in_two_places`](../papers/one-law-2026-12-17/formal/InsideKernel/Everyday.lean#L45) | Two facts, two places. What is known in two places does not quarrel: ask the one and then the other, or the other way round, and the same is left. | — |
| [`InsideKernel.nobody_can_tell_the_order`](../papers/one-law-2026-12-17/formal/InsideKernel/Everyday.lean#L58) | The same, asked by loops. A part is told by its table ρ. That a mark always agrees with its fact can be checked by loops alone: the difference, out and back, leaves nothing. Then no loop can tell in which order the facts were… | — |
| [`InsideKernel.told_elsewhere_missing_here`](../papers/one-law-2026-12-17/formal/InsideKernel/Everyday.lean#L81) | What can be told elsewhere is missing here. A thing may be in two ways. The rest ends up as r if it is in the one and as s if it is in the other. Elsewhere someone asks one yes-or-no question E. How much better than blind… | — |
| [`InsideKernel.many_marks_leave_nothing`](../papers/one-law-2026-12-17/formal/InsideKernel/Everyday.lean#L113) | Many weak marks leave nothing. Each mark leaves a share g k of \*both ways together\*, and none leaves more than c, which is less than one. Shares multiply. So with more and more marks nothing is left, and the thing looks as if… | — |
| [`InsideKernel.slow_ones_share_a_clock`](../papers/one-law-2026-12-17/formal/InsideKernel/Everyday.lean#L125) | Whoever is slow finds that all clocks go alike. For each unit of your time, the clock of someone who moves with the speed v falls back by no more than v², with the speed of light as one. | — |
| [`InsideKernel.det_event`](../papers/one-law-2026-12-17/formal/InsideKernel/Everyday.lean#L137) | Its determinant is the interval of 3+1 dimensional spacetime. | — |
| [`InsideKernel.interval_invariant`](../papers/one-law-2026-12-17/formal/InsideKernel/Everyday.lean#L144) | Every change of observer keeps the interval. | — |
| [`InsideKernel.weights_of_a_step`](../papers/one-law-2026-12-17/formal/InsideKernel/Everyday.lean#L149) | The two weights of a step. A step takes t and goes as far as r. Its table is a smallest record, and its two weights are t + r and t - r. | — |
| [`InsideKernel.at_rest_is_unsure`](../papers/one-law-2026-12-17/formal/InsideKernel/Everyday.lean#L165) | At rest is to be equally unsure of every direction. Exactly then the table of the step weighs all alike, and there is no arrow in it. | — |
| [`InsideKernel.speed_is_evidence`](../papers/one-law-2026-12-17/formal/InsideKernel/Everyday.lean#L185) | Speed is evidence. Take the evidence that the two weights of a step give, and read it as difference over sum (reading). That is the speed. (This reading is the Universal Hyperbolic Law. So along one line speeds add by it… | — |
| [`InsideKernel.known_and_shared`](../papers/one-law-2026-12-17/formal/InsideKernel/Everyday.lean#L201) | One line for two old facts. Two weights make one. For a thing that moves, p - q is its speed and 2√(pq) its own time for each unit of yours. For a part of a larger whole, p - q says how much is known and 2√(pq) how much is… | — |
| [`InsideKernel.moving_clocks_go_slow`](../papers/one-law-2026-12-17/formal/InsideKernel/Everyday.lean#L207) | Moving clocks go slow, because one mean is never more than the other. The plain mean of the two weights of a step is your time for it. Their other mean, the root of their product, is its own time. They are the same only at rest. | — |
| [`InsideKernel.own_time_is_shared`](../papers/one-law-2026-12-17/formal/InsideKernel/Everyday.lean#L224) | Own time is what is shared with the rest. Let ψ be a whole of two smallest records, and let the step (t, x, y, z) be what the one side can tell of it. Then the own time of the step is the size of det ψ. It is the same on both… | — |
| [`InsideKernel.table_of_two`](../papers/one-law-2026-12-17/formal/InsideKernel/Everyday.lean#L237) | The entries of a table of size two that is never below nothing. | — |
| [`InsideKernel.light_is_sure`](../papers/one-law-2026-12-17/formal/InsideKernel/Everyday.lean#L264) | Light is sure. A step that goes nowhere back in time has no time of its own exactly if its table is one smallest record and nothing besides. Then nothing about it is unsure. | — |
| [`InsideKernel.someone_goes_along_iff`](../papers/one-law-2026-12-17/formal/InsideKernel/Everyday.lean#L304) | One can go along with a thing exactly if it has time of its own. Going along means: for someone who moves in the right way, the step is at rest. So nobody goes along with light. For a table of costs, what is left is what the… | — |
| [`InsideKernel.the_straight_way_takes_longest`](../papers/one-law-2026-12-17/formal/InsideKernel/Everyday.lean#L356) | The straight way takes longest. Two steps, one after the other, have together at most as much time of their own as the one step that goes straight from where they began to where they ended. So of two twins the one who stayed… | — |
| [`InsideKernel.a_full_turn_leaves_a_sign`](../papers/one-law-2026-12-17/formal/InsideKernel/Everyday.lean#L392) | A full turn leaves a sign. Turn the smallest record by the angle θ, and the steps that it tells turn by θ too. Once round, and every step is back. But the record itself has come back as its negative, and only after two rounds… | — |

## InsideKernel.Islands

[Open `papers/one-law-2026-12-17/formal/InsideKernel/Islands.lean`](../papers/one-law-2026-12-17/formal/InsideKernel/Islands.lean) · 426 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Reconstruction.WebRules.cut`](../papers/one-law-2026-12-17/formal/InsideKernel/Islands.lean#L41) | What one observer can have of another. Every way out from x to y meets every way back. However many there are, all that crosses goes through a record of size n x \* n y. | — |
| [`InsideKernel.Reconstruction.Joint.cut`](../papers/one-law-2026-12-17/formal/InsideKernel/Islands.lean#L66) | Why complex numbers: the cut between two records has size two. Put two whole records side by side, with nothing passing between them. To someone who only reads them, nothing is shared: the table has size one (indep). To… | — |
| [`InsideKernel.Reconstruction.record_cut`](../papers/one-law-2026-12-17/formal/InsideKernel/Islands.lean#L104) | A record of size n carries n ^ 2 numbers from whoever prepares it to whoever reads it. | — |
| [`InsideKernel.Reconstruction.private_secret_cut`](../papers/one-law-2026-12-17/formal/InsideKernel/Islands.lean#L117) | A private secret never shows. If only whoever prepares knows the secret, or only whoever reads, the cut is as small as if there were no secret. This is secret\_of\_preparations and secret\_of\_readings, seen from the third face to… | — |
| [`InsideKernel.Reconstruction.shared_secret_cut`](../papers/one-law-2026-12-17/formal/InsideKernel/Islands.lean#L126) | A shared secret shows in the size. If both halves know which of the cases it is, the cut can be as many times larger as there are cases, and a larger cut does occur. | — |
| [`InsideKernel.Reconstruction.past_cut`](../papers/one-law-2026-12-17/formal/InsideKernel/Islands.lean#L145) | What is handed on from run to run. Put the circuits that can come before on one side and the circuits that can come now on the other. If the run before hands on one of finitely many things, that number is the size of the cut.… | — |
| [`InsideKernel.Reconstruction.last_answer_cut`](../papers/one-law-2026-12-17/formal/InsideKernel/Islands.lean#L153) | If all that is handed on is the last answer, the size is two. | — |
| [`InsideKernel.Reconstruction.scale_cut`](../papers/one-law-2026-12-17/formal/InsideKernel/Islands.lean#L166) | If every loop of differences closes, only two numbers cross: where you are, and that you are somewhere. | — |
| [`InsideKernel.Reconstruction.no_feeding_loop_no_edge`](../papers/one-law-2026-12-17/formal/InsideKernel/Islands.lean#L180) | No feeding loop, no edge. In a network where every part fades by itself and no loop feeds itself, the loop count is never zero at the edge: nothing can come back as it went, and nothing runs away. | — |
| [`InsideKernel.Reconstruction.agreement_is_an_edge`](../papers/one-law-2026-12-17/formal/InsideKernel/Islands.lean#L195) | What a closed group keeps for ever is an edge. A group that only listens to itself, every voice counting the same, keeps its average through any number of rounds. That is a loop in which something comes back as it went. | — |
| [`InsideKernel.Reconstruction.echo_is_an_edge`](../papers/one-law-2026-12-17/formal/InsideKernel/Islands.lean#L211) | An echo is an edge. A view that takes in a share a of the world each round sits on the edge exactly when it takes in nothing. | — |
| [`InsideKernel.Reconstruction.world_is_the_one_view`](../papers/one-law-2026-12-17/formal/InsideKernel/Islands.lean#L226) | One world, from any start. As soon as something of the world comes in every round, there is one view that stays, and every start leads to it. | — |
| [`InsideKernel.Reconstruction.poll_cut`](../papers/one-law-2026-12-17/formal/InsideKernel/Islands.lean#L246) | Ask two questions, then two more: what crosses the moment between is no more than the record. | — |
| [`InsideKernel.Reconstruction.poll_balance`](../papers/one-law-2026-12-17/formal/InsideKernel/Islands.lean#L252) | The balance of two polls, for any two questions with two answers each: people who give the same answer twice keep their total, whichever question comes first. | — |
| [`InsideKernel.Reconstruction.poll_order_or_memory`](../papers/one-law-2026-12-17/formal/InsideKernel/Islands.lean#L260) | Order or memory. If a second question never undoes the first answer, then the order of the two cannot matter. | — |
| [`InsideKernel.Reconstruction.pattern_one`](../papers/one-law-2026-12-17/formal/InsideKernel/Islands.lean#L280) | One hurt part lights up its two ends. | — |
| [`InsideKernel.Reconstruction.diary_illusion`](../papers/one-law-2026-12-17/formal/InsideKernel/Islands.lean#L286) | What a diary can never see is a region. A way of weighing the checks gives nothing in every possible round exactly if it weighs all checks of one region the same. | — |
| [`InsideKernel.Reconstruction.diary_cut`](../papers/one-law-2026-12-17/formal/InsideKernel/Islands.lean#L314) | How much a diary holds. However many rounds it keeps, a diary holds exactly as many separate facts as there are checks, less one for every region. So its size alone counts the regions. | — |
| [`InsideKernel.Reconstruction.memory_cut`](../papers/one-law-2026-12-17/formal/InsideKernel/Islands.lean#L341) | A memory is made of what its checks cannot see. Take the words that pass every check. They are the illusions of the table of checks and places. So (1) the room in the memory and the size of the checks add up to the number of… | — |
| [`InsideKernel.Reconstruction.half_is_the_edge`](../papers/one-law-2026-12-17/formal/InsideKernel/Islands.lean#L353) | Told where, or not. If two words of a memory are d places apart and none are closer, then repair that is not told where the damage is works for t places exactly if 2 t &lt; d, and repair that is told works for every t &lt; d. | — |
| [`InsideKernel.Reconstruction.judged_cut`](../papers/one-law-2026-12-17/formal/InsideKernel/Islands.lean#L374) | Whatever is judged from a record goes through it. And if the record has fewer states than the world, two different worlds are judged the same on every question. | — |
| [`InsideKernel.Reconstruction.portrait_cut`](../papers/one-law-2026-12-17/formal/InsideKernel/Islands.lean#L385) | No full self-portrait. Whoever judges a whole from a portrait kept in one of its parts goes through that part, and takes two different wholes for the same. | — |
| [`InsideKernel.Reconstruction.two_observers`](../papers/one-law-2026-12-17/formal/InsideKernel/Islands.lean#L398) | Two observers miss only what both miss. | — |
| [`InsideKernel.Reconstruction.Through.two_lots`](../papers/one-law-2026-12-17/formal/InsideKernel/Islands.lean#L409) | An illusion as two lots. If a table of chances goes through a record of size n, then among any n + 1 things there are two choices by lot, with nothing in common, that nobody on the other side can tell apart. | — |

## InsideKernel.Law

[Open `papers/one-law-2026-12-17/formal/InsideKernel/Law.lean`](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) · 477 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Reconstruction.joined_spread`](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L44) | If the signed count of one traveller more is always zero, let one traveller at a time also make the trip x, and add up the signed counts. That is the old signed count times one number: the value of x. | — |
| [`InsideKernel.Reconstruction.start_is_free_at`](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L51) | — | — |
| [`InsideKernel.Reconstruction.start_is_free`](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L81) | Rule 3 gives rule 1. No loop has a starting point. If at some size the signed count of travellers is always zero, then it does not matter where a loop is entered. | [one-law-records](claims.md#one-law-records) |
| [`InsideKernel.Reconstruction.Law.listed`](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L116) | The law, with the journeys listed by any finite set. | — |
| [`InsideKernel.Reconstruction.sign_twice`](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L128) | Comparing every exchange of places with every other, with its sign, counts each exchange once for each of them. | — |
| [`InsideKernel.Reconstruction.Law.share_whole`](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L147) | Every yes-or-no question has a whole number as its share. A yes-or-no question is a way e that is its own echo and changes nothing when it is asked again. Staying put is one of them, so what a place can hold is a whole number. | [one-law-records](claims.md#one-law-records) |
| [`InsideKernel.Reconstruction.Law.full`](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L171) | Nobody can send more travellers than a place can hold: at one more than its size, the signed count is always zero. | — |
| [`InsideKernel.Reconstruction.Law.start`](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L210) | The start is free. The law gives rule 1: no loop has a starting point. | — |
| [`InsideKernel.Reconstruction.Law.rules`](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L215) | The law gives all the rules the kernel began with. | — |
| [`InsideKernel.Reconstruction.QuantumWeb.law`](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L230) | Every finite quantum record obeys the law. | — |
| [`InsideKernel.Reconstruction.one_law_iff_quantum`](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257) | Theorem 1 with one rule. The loops of one observer obey the law exactly if they are the loops of a finite quantum record: complex matrices, joined by multiplying, with the value of a loop its trace. No size is assumed, no… | [one-law-records](claims.md#one-law-records) |
| [`InsideKernel.Reconstruction.anyStep_loop`](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L281) | — | — |
| [`InsideKernel.Reconstruction.one_law_for_a_web`](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L287) | One law for a web. Let the travellers start at any places of the web and finish at one another's places, or anywhere. The count is never below zero exactly if the web is a web of finite quantum records. That loops have no… | [one-law-records](claims.md#one-law-records) |
| [`InsideKernel.Reconstruction.one_law_everywhere`](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L321) | One law, everywhere. A web of any size, also one without end, is a web of finite quantum records exactly if the law holds in every finite part of it. | [one-law-records](claims.md#one-law-records) |
| [`InsideKernel.Reconstruction.side_swap`](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L347) | Two travellers who finish in each other's places make one loop. | — |
| [`InsideKernel.Reconstruction.Law.two`](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L361) | — | — |
| [`InsideKernel.Reconstruction.LawOfTwo.by_hand`](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L368) | Two journeys, counted by hand. In the first journey both travellers stay at home. In the second one goes out by g, the other comes back by its echo, and they finish in each other's places. Take the first s times and take the… | — |
| [`InsideKernel.Reconstruction.nothing_to_add`](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L379) | If a number can be added as often as you like, forwards or backwards, and the sum never falls below zero, it is zero. | — |
| [`InsideKernel.Reconstruction.two_are_enough`](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L394) | Two travellers are enough. Let staying put count as one, as it does for everyone who reckons with chances, and ask the law of two travellers only. Then loops just multiply. The reason: let one traveller go by g while the other… | — |
| [`InsideKernel.Reconstruction.doubt_needs_a_cut`](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L423) | Doubt needs a cut. The same in words that matter. If staying put counts as one and the law holds for two travellers, then every yes-or-no question is answered, and no loop has a starting point. So there is no doubt, no arrow… | — |
| [`InsideKernel.Reconstruction.only_a_whole_can_be_counted`](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L445) | Only a whole can be counted. What a part has of the whole is a table ρ. Read loops with it as if it were everything. Then the law holds exactly if ρ is a whole number of times the table of the whole. Otherwise some crowd of… | — |

## InsideKernel.Leaps

[Open `papers/one-law-2026-12-17/formal/InsideKernel/Leaps.lean`](../papers/one-law-2026-12-17/formal/InsideKernel/Leaps.lean) · 395 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Reconstruction.blind_spot`](../papers/one-law-2026-12-17/formal/InsideKernel/Leaps.lean#L52) | Illusions are unavoidable. If the world can be in more states than the record, two different worlds leave the same record. | — |
| [`InsideKernel.Reconstruction.always_wrong_somewhere`](../papers/one-law-2026-12-17/formal/InsideKernel/Leaps.lean#L58) | They cannot be found from inside. Whatever rule the observer uses to say which world it is in, it is wrong about some world. | — |
| [`InsideKernel.Reconstruction.second_look`](../papers/one-law-2026-12-17/formal/InsideKernel/Leaps.lean#L68) | Another route can find them. For any two worlds an observer confuses, one yes or no from somewhere else is enough to tell them apart, and the two records together then do. | — |
| [`InsideKernel.Reconstruction.no_full_self_portrait`](../papers/one-law-2026-12-17/formal/InsideKernel/Leaps.lean#L75) | No full self-portrait. An observer with finitely many states cannot hold a record of its own state together with anything else that can vary. | — |
| [`InsideKernel.Reconstruction.bottleneck_table_zero`](../papers/one-law-2026-12-17/formal/InsideKernel/Leaps.lean#L87) | The size test for any bottleneck. If every answer is worked out from d numbers, then every table of d + 1 situations against d + 1 answers has determinant zero. The eye (d = 3) and the last layer of a language model are examples. | — |
| [`InsideKernel.Reconstruction.closes_iff_scale`](../papers/one-law-2026-12-17/formal/InsideKernel/Leaps.lean#L104) | One scale, or a loop that does not close. Give every ordered pair a step. The steps come from places on a single scale exactly when every triangle adds up to zero. Where a triangle does not close, each step can be fine by… | — |
| [`InsideKernel.Reconstruction.same_answers_balance`](../papers/one-law-2026-12-17/formal/InsideKernel/Leaps.lean#L125) | The same-answer balance. A and B are yes or no questions. Asking A and then B is A B A for two yeses and (1 - A) (1 - B) (1 - A) for two noes. Their sum is the same in the other order. So the chance of two equal answers cannot… | — |
| [`InsideKernel.Reconstruction.order_or_memory`](../papers/one-law-2026-12-17/formal/InsideKernel/Leaps.lean#L137) | Order or memory. If a yes to A always survives the asking of B, then A and B can be asked in either order with the same result. So a mind whose answers depend on the order, and which still stands by what it has said, must be… | — |
| [`InsideKernel.Reconstruction.full_is_edge`](../papers/one-law-2026-12-17/formal/InsideKernel/Leaps.lean#L158) | Full and edge are the same equation. Let A say how the parts of a system push one another. The signed sum over all its loops, the sum that rule 3 sets to zero above the size of a record, is zero exactly when there is a push… | — |
| [`InsideKernel.Reconstruction.loop_disjoint`](../papers/one-law-2026-12-17/formal/InsideKernel/Leaps.lean#L169) | — | — |
| [`InsideKernel.Reconstruction.loop_neg`](../papers/one-law-2026-12-17/formal/InsideKernel/Leaps.lean#L181) | Reversing every push multiplies a loop by -1 for each part it moves. | — |
| [`InsideKernel.Reconstruction.covers_agree`](../papers/one-law-2026-12-17/formal/InsideKernel/Leaps.lean#L190) | If no loop feeds itself, every way of covering the system with separate loops counts the same way. | — |
| [`InsideKernel.Reconstruction.covers_pos`](../papers/one-law-2026-12-17/formal/InsideKernel/Leaps.lean#L209) | If every part fades by itself and no loop feeds itself, the signed sum of all loops cannot vanish. | — |
| [`InsideKernel.Reconstruction.no_edge_without_a_feeding_loop`](../papers/one-law-2026-12-17/formal/InsideKernel/Leaps.lean#L232) | No edge without a loop that feeds itself. If every part fades by itself and every loop of pushes opposes itself, then every push is answered: no direction is left where return stops. So at any edge, some loop must be feeding… | — |
| [`InsideKernel.Reconstruction.one_rest_without_a_feeding_loop`](../papers/one-law-2026-12-17/formal/InsideKernel/Leaps.lean#L245) | Two ways to settle need a loop that feeds itself. Let f x i be how fast part i changes when the system is in state x. Suppose every part fades by itself, each part pushes each other part in one fixed direction s, and no loop… | — |
| [`InsideKernel.Reconstruction.every_size_allowed`](../papers/one-law-2026-12-17/formal/InsideKernel/Leaps.lean#L325) | The rules allow a world of every size. Whatever the observers and their links, and for every whole number m, there are values that obey both rules with size m for everyone. So the rules fix the form of a world. They do not… | — |
| [`InsideKernel.Reconstruction.one_view`](../papers/one-law-2026-12-17/formal/InsideKernel/Leaps.lean#L341) | When there is only one view. If each round of comparing shrinks every difference by at least a fixed share, there is exactly one view that comparing leaves alone, and every starting view ends there. | — |
| [`InsideKernel.Reconstruction.round_iterate`](../papers/one-law-2026-12-17/formal/InsideKernel/Leaps.lean#L355) | — | — |
| [`InsideKernel.Reconstruction.world_corrects`](../papers/one-law-2026-12-17/formal/InsideKernel/Leaps.lean#L365) | If the world corrects some share of every round, every starting view ends at the world. | — |
| [`InsideKernel.Reconstruction.echo_keeps`](../papers/one-law-2026-12-17/formal/InsideKernel/Leaps.lean#L373) | If it corrects nothing, every view stays as it was, however many rounds are made. | — |
| [`InsideKernel.Reconstruction.agreement_keeps_the_average`](../papers/one-law-2026-12-17/formal/InsideKernel/Leaps.lean#L382) | Agreement is not correction. Let a group replace its views by mixtures of its own views, so that each member is listened to as much as any other. However close they come to one another, the average view never moves, so neither… | — |

## InsideKernel.Leftover

[Open `papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean) · 744 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Reconstruction.outside_view_iff`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L49) | There is a view from outside exactly if every loop closes. link x y says how x has to be changed to become y. A view from outside gives every place a spot on one common map, so that each link is the difference of two spots.… | [one-law-outside-view](claims.md#one-law-outside-view) |
| [`InsideKernel.Reconstruction.outside_is_a_choice`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L60) | And it is always a choice. Any two views from outside of the same links differ by one change, the same for every place. Nobody inside can tell which of them is meant. | — |
| [`InsideKernel.Reconstruction.one_table_one_view`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L70) | One table, one view. Let all that two sides have in common go through one record. Take any good corner of the table, n rows with n columns. Changing from one corner to another is then the difference of two spots on one map. So… | — |
| [`InsideKernel.Reconstruction.reading_ratio`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L93) | — | — |
| [`InsideKernel.Reconstruction.reading_mul`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L99) | One law. Ratios multiply. So their readings add as (a + b) / (1 + a b). | — |
| [`InsideKernel.Reconstruction.reading_exp`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L108) | Size and angle. Write a ratio as exp (2 w). It reads as tanh w, for every complex w. | — |
| [`InsideKernel.Reconstruction.reading_of_evidence`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L119) | The size of a ratio: the Universal Hyperbolic Law. | — |
| [`InsideKernel.Reconstruction.reading_of_turn`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L123) | The angle of a ratio: the law with the other sign. | — |
| [`InsideKernel.Reconstruction.asymmetry`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L127) | Difference over sum is the hyperbolic tangent of half the evidence. Evidence is the logarithm of the odds. | — |
| [`InsideKernel.Reconstruction.evidence_adds`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L142) | Evidence adds by the Universal Hyperbolic Law. Start from an even toss. One piece of evidence would lift the chance to p, another, separate one to q. Together they lift it to p q / (p q + (1 - p) (1 - q)). Measure each by its… | — |
| [`InsideKernel.Reconstruction.height_on_the_map`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L154) | The map of a record. How far the record of two numbers α, β leans to the first is the hyperbolic tangent of the logarithm of their ratio. On the round surface of all such records the lean is the height. On a sea chart of it,… | — |
| [`InsideKernel.Reconstruction.every_step_has_a_course`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L164) | Every step is a compass course. For every step of a record of two numbers there is one complex number w, so that the number from four shadows is (2 cosh w) ^ 2. Its real part is how much evidence a step brings, its other part… | — |
| [`InsideKernel.Reconstruction.part_of_the_leftover`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L184) | Whatever part of the leftover one looks at, it vanishes exactly if that part has a view from outside. Go from x to z by way of y, and set it against going there directly. φ is any lawful way of looking at only a part of what… | — |
| [`InsideKernel.Reconstruction.heading_size`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L203) | — | — |
| [`InsideKernel.Reconstruction.nothing_is_no_arrow_and_no_turn`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L209) | Nothing is left over exactly if neither an arrow nor a turn is. Places are linked by numbers other than zero. There is one view from outside for the numbers exactly if there is one landscape for their sizes and one north for… | — |
| [`InsideKernel.Reconstruction.no_arrow_iff_units`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L223) | No loop leaves an arrow exactly if every place can choose its unit so that every link is a pure turn. | — |
| [`InsideKernel.Reconstruction.what_a_loop_leaves`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L244) | What a loop leaves over is one number. Go round a loop of m links, each a number other than zero, and read what is left over as difference over sum. The reading is the hyperbolic tangent of one complex number: half the… | — |
| [`InsideKernel.Reconstruction.only_a_turn`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L256) | If no link brings evidence, only a turn is left over: the number of the law with the minus sign. | — |
| [`InsideKernel.Reconstruction.only_an_arrow`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L265) | If no link turns, only an arrow is left over: the number of the law with the plus sign. | — |
| [`InsideKernel.Reconstruction.whole_only_turns`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L282) | What can be undone only turns. Let a step of a record of two numbers be undone by its echo. Then the number from four shadows is the size of the loop value, squared, and it is never above 4. So in a closed whole nothing… | — |
| [`InsideKernel.Reconstruction.shadows_show_the_loop`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L310) | Four shadows show the loop value. In any web of the smallest records, let someone go round the same loop g again and again, where the loop is undone by its echo. Whatever lens the record is seen through, four shadows in a row… | — |
| [`InsideKernel.Reconstruction.no_arrow_in_the_whole`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L326) | The whole has no arrow. In a web that obeys the rules, a loop and its echo have values of the same size, and one is the mirror image of the other. Only a turn can tell them apart. So whoever can tell a film from its reverse by… | — |
| [`InsideKernel.Reconstruction.whole_leaves_a_turn`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L335) | In the whole, a loop leaves exactly a turn. Set the value of a loop against the value of its echo and read the ratio as difference over sum. In a web that obeys the rules the reading has no size, only an angle: it is the… | — |
| [`InsideKernel.Reconstruction.two_answers_leave_nothing`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L359) | Between two yes-or-no questions nothing is left over. Go through four answers, and then through the same answers backwards. With two answers to each question the two loops have the same value, so the film and its reverse look… | — |
| [`InsideKernel.Reconstruction.three_answers_leave_a_turn`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L365) | With three answers something can be left over, and in a closed whole it can only be a turn. | — |
| [`InsideKernel.Reconstruction.part_twist`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L390) | For a part it matters where a loop is entered, and the difference is one fixed twist. What a part has of the whole is a table ρ. The rule that no loop has a starting point holds for the part if each thing carried round is… | — |
| [`InsideKernel.Reconstruction.no_start_iff_unsure`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L397) | The first rule holds for a part only if the part is completely unsure. | — |
| [`InsideKernel.Reconstruction.twist_is_evidence`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L419) | And it matters by exactly the odds. A part has the chance p i of being at i. Go from i to j and back, and compare with going from j to i and back. Difference over sum is the hyperbolic tangent of half the evidence for i… | — |
| [`InsideKernel.Reconstruction.chances_leave_an_arrow`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L442) | In a network of chances, a loop leaves exactly an arrow. Go round a loop of m jumps, and then round it the other way. Set the chance of the one against the chance of the other and read the ratio as difference over sum. The… | — |
| [`InsideKernel.Reconstruction.balance_iff_every_loop`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L452) | No arrow, loop by loop. In a network that jumps from place to place, with every jump possible, there is a landscape that all jumps follow both ways alike, exactly if every loop of three is as likely one way round as the other. | — |
| [`InsideKernel.Reconstruction.steps_hide_what_loops_show`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L491) | Steps can hide what loops show. In these counts as much comes into every place as goes out of it, and every size of step is made as often up as down. So whoever counts steps finds no direction. Yet a loop is eight times… | — |
| [`InsideKernel.Reconstruction.mirror_iff`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L501) | A table equals its mirror image exactly if, for every v, what one step does in the direction of v is bounded by what two steps do. | — |
| [`InsideKernel.Reconstruction.balance_iff_three_readings`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L566) | Three readings tell whether there is an arrow. A network that jumps by chance has no arrow exactly if, for every number that can be read from it, the likeness after one step, squared, is at most the likeness after no step… | — |
| [`InsideKernel.Reconstruction.loops_iff_readings`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L617) | Every loop and three readings say the same. A network jumps by chance, every jump is possible, and w says how often each place is visited in the long run. No loop of three has a favourite way round exactly if, for every number… | — |
| [`InsideKernel.Reconstruction.balance_never_turns`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L648) | Without an arrow, nothing turns. Every rate of a network in balance is a plain number, without a turn. | — |
| [`InsideKernel.Reconstruction.clock_pays`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L686) | A clock has to pay, and the bill is the Universal Hyperbolic Law. A hand goes round a ring by chance, forward with rate f and back with rate b. Its slowest swing turns at the rate l.im while it fades at the rate -l.re. Turning… | — |
| [`InsideKernel.Reconstruction.edge_two_pi`](../papers/one-law-2026-12-17/formal/InsideKernel/Leftover.lean#L721) | Two pi. Take the one law with the plus sign: the number nears its ceiling at the rate 2 c. Now turn time by a quarter: the number runs off and comes back, again and again, once every π / c. The rate times the return time is 2… | — |

## InsideKernel.Many

[Open `papers/one-law-2026-12-17/formal/InsideKernel/Many.lean`](../papers/one-law-2026-12-17/formal/InsideKernel/Many.lean) · 592 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Reconstruction.together_zero`](../papers/one-law-2026-12-17/formal/InsideKernel/Many.lean#L23) | — | — |
| [`InsideKernel.Reconstruction.together_succ`](../papers/one-law-2026-12-17/formal/InsideKernel/Many.lean#L25) | — | — |
| [`InsideKernel.Reconstruction.together_comm`](../papers/one-law-2026-12-17/formal/InsideKernel/Many.lean#L28) | — | — |
| [`InsideKernel.Reconstruction.together_split`](../papers/one-law-2026-12-17/formal/InsideKernel/Many.lean#L35) | — | — |
| [`InsideKernel.Reconstruction.together_mul`](../papers/one-law-2026-12-17/formal/InsideKernel/Many.lean#L55) | — | — |
| [`InsideKernel.Reconstruction.together_star`](../papers/one-law-2026-12-17/formal/InsideKernel/Many.lean#L69) | — | — |
| [`InsideKernel.Reconstruction.value_apply`](../papers/one-law-2026-12-17/formal/InsideKernel/Many.lean#L94) | — | — |
| [`InsideKernel.Reconstruction.value_turn`](../papers/one-law-2026-12-17/formal/InsideKernel/Many.lean#L97) | — | — |
| [`InsideKernel.Reconstruction.together_value`](../papers/one-law-2026-12-17/formal/InsideKernel/Many.lean#L104) | Values of commuting parts multiply, one part at a time. | — |
| [`InsideKernel.Reconstruction.mem_rest`](../papers/one-law-2026-12-17/formal/InsideKernel/Many.lean#L135) | — | — |
| [`InsideKernel.Reconstruction.HeldAll.rest`](../papers/one-law-2026-12-17/formal/InsideKernel/Many.lean#L142) | Each record is held together with everything it does not disturb, and independently of it. | — |
| [`InsideKernel.Reconstruction.HeldAll.undivided`](../papers/one-law-2026-12-17/formal/InsideKernel/Many.lean#L166) | The whole is undivided. A reading that no record disturbs is only a number. | — |
| [`InsideKernel.Reconstruction.parts`](../papers/one-law-2026-12-17/formal/InsideKernel/Many.lean#L203) | Everything in a record is a reading plus J times a reading. | — |
| [`InsideKernel.Reconstruction.Joint.value_mul`](../papers/one-law-2026-12-17/formal/InsideKernel/Many.lean#L216) | Complex values of two records that share J multiply. | — |
| [`InsideKernel.Reconstruction.HeldAll.tensor_rule`](../papers/one-law-2026-12-17/formal/InsideKernel/Many.lean#L246) | How any number of records combine. Two or more undivided records with non-commuting readings, none disturbing another and with the whole equal to its overlaps, form the tensor product over the complex numbers. | — |
| [`InsideKernel.Reconstruction.newcomer_mul_earlier`](../papers/one-law-2026-12-17/formal/InsideKernel/Many.lean#L417) | — | — |
| [`InsideKernel.Reconstruction.earlier_mul_newcomer`](../papers/one-law-2026-12-17/formal/InsideKernel/Many.lean#L422) | — | — |
| [`InsideKernel.Reconstruction.newcomer_inj`](../papers/one-law-2026-12-17/formal/InsideKernel/Many.lean#L427) | — | — |
| [`InsideKernel.Reconstruction.earlier_inj`](../papers/one-law-2026-12-17/formal/InsideKernel/Many.lean#L433) | — | — |
| [`InsideKernel.Reconstruction.together_map`](../papers/one-law-2026-12-17/formal/InsideKernel/Many.lean#L443) | — | — |
| [`InsideKernel.Reconstruction.nonclassical_map`](../papers/one-law-2026-12-17/formal/InsideKernel/Many.lean#L448) | — | — |
| [`InsideKernel.Reconstruction.undivided_map`](../papers/one-law-2026-12-17/formal/InsideKernel/Many.lean#L456) | — | — |
| [`InsideKernel.Reconstruction.overlap_step`](../papers/one-law-2026-12-17/formal/InsideKernel/Many.lean#L465) | — | — |
| [`InsideKernel.Reconstruction.HeldAll.add_one`](../papers/one-law-2026-12-17/formal/InsideKernel/Many.lean#L486) | A new two-level record can always be held beside the earlier ones. | — |
| [`InsideKernel.Reconstruction.held_all_exists`](../papers/one-law-2026-12-17/formal/InsideKernel/Many.lean#L548) | The premises can be met by any number of records. | — |

## InsideKernel.OneLoop

[Open `papers/one-law-2026-12-17/formal/InsideKernel/OneLoop.lean`](../papers/one-law-2026-12-17/formal/InsideKernel/OneLoop.lean) · 577 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Reconstruction.sum_names`](../papers/one-law-2026-12-17/formal/InsideKernel/OneLoop.lean#L53) | Sum over all ways of naming k places among n. Only names that are all different count, and each choice of places is named in k! ways. | — |
| [`InsideKernel.Reconstruction.signedSum_eq_coeff`](../papers/one-law-2026-12-17/formal/InsideKernel/OneLoop.lean#L113) | The signed sums are the coefficients of one polynomial. Repeat one trip k times and add up every way of joining, with the signs of rule 3. The result is k! times the coefficient of z ^ k in det (1 + z A). | — |
| [`InsideKernel.Reconstruction.outside_is_inside`](../papers/one-law-2026-12-17/formal/InsideKernel/OneLoop.lean#L124) | Outside is inside. A is how a world of any size writes on a record, B is how the record answers. The loop from outside, A \* B, and the loop from inside, B \* A, have the same polynomial. | — |
| [`InsideKernel.Reconstruction.same_count`](../papers/one-law-2026-12-17/formal/InsideKernel/OneLoop.lean#L133) | Every signed sum agrees, whichever side it is taken from. | — |
| [`InsideKernel.Reconstruction.count_from_outside`](../papers/one-law-2026-12-17/formal/InsideKernel/OneLoop.lean#L140) | The count from outside stops at the size of the record. However large the world, its signed sums vanish above the size m of the record it is seen through. At m the sum is not zero if every part of the record is used. | — |
| [`InsideKernel.Reconstruction.edge_is_root`](../papers/one-law-2026-12-17/formal/InsideKernel/OneLoop.lean#L151) | The edge is a root of the same polynomial. Something comes back exactly as it went out if and only if the polynomial vanishes at -1. | — |
| [`InsideKernel.Reconstruction.edge_from_outside`](../papers/one-law-2026-12-17/formal/InsideKernel/OneLoop.lean#L163) | The edge is reached inside and outside together. | — |
| [`InsideKernel.Reconstruction.same_ignorance`](../papers/one-law-2026-12-17/formal/InsideKernel/OneLoop.lean#L170) | Ignorance is mutual. Write the whole, inside and outside together, as one table ψ. What the inside has of it and what the outside has of it have the same polynomial. So neither side can be surer of the whole than the other. | — |
| [`InsideKernel.Reconstruction.least_record`](../papers/one-law-2026-12-17/formal/InsideKernel/OneLoop.lean#L186) | A record of the size that is counted explains everything seen. | — |
| [`InsideKernel.Reconstruction.same_table_same_record`](../papers/one-law-2026-12-17/formal/InsideKernel/OneLoop.lean#L205) | What is seen fixes the record, up to names. Suppose two records of the same size explain the same table, and neither has a part that is never written or never read. Then one is the other with its parts renamed by g. | — |
| [`InsideKernel.Reconstruction.same_steps_same_loops`](../papers/one-law-2026-12-17/formal/InsideKernel/OneLoop.lean#L226) | And it fixes every loop inside. If the two records also agree on what is seen after one more step, S in one and S' in the other, then those steps are the same up to names. So every closed loop of the hidden step has the same… | — |
| [`InsideKernel.Reconstruction.side_single`](../papers/one-law-2026-12-17/formal/InsideKernel/OneLoop.lean#L262) | Trips that each go straight from one named place to another. | — |
| [`InsideKernel.Reconstruction.one_shared_name`](../papers/one-law-2026-12-17/formal/InsideKernel/OneLoop.lean#L278) | Any two of n + 1 places can be given one name while all others keep names of their own. | — |
| [`InsideKernel.Reconstruction.only_sign_rule`](../papers/one-law-2026-12-17/formal/InsideKernel/OneLoop.lean#L314) | Rule 3 has no rivals. Weigh the ways of joining n + 1 trips in any way at all. If the weighted sum vanishes for every record of size n, then the weights are the signs of rule 3, up to one overall factor. So the rule is not one… | — |
| [`InsideKernel.Reconstruction.odds_of_the_rule`](../papers/one-law-2026-12-17/formal/InsideKernel/OneLoop.lean#L389) | The odds of the rule. Give each way of joining n + 1 trips a plus or a minus. There are 2 ^ (n + 1)! choices. Two of them vanish on every record of size n: rule 3, and rule 3 with every sign turned over. | — |
| [`InsideKernel.Reconstruction.illusion_exists`](../papers/one-law-2026-12-17/formal/InsideKernel/OneLoop.lean#L430) | Every small record has illusions. Show a record more things than it has numbers. Then there are two choices by lot, with nothing in common, that the record cannot tell apart. B says what each thing leaves on the record, and… | — |
| [`InsideKernel.Reconstruction.clean_share`](../papers/one-law-2026-12-17/formal/InsideKernel/OneLoop.lean#L492) | The share that cannot be clean. Say a share 1 - ε of the runs closes on a record of d numbers, and nothing at all is assumed about the other runs. If what is seen, T, tells every pair of choices by lot apart by at least δ,… | — |
| [`InsideKernel.Reconstruction.known_places`](../papers/one-law-2026-12-17/formal/InsideKernel/OneLoop.lean#L531) | Told where. If fewer than d places are damaged, and the memory is told which, then what is left still fixes the word. | — |
| [`InsideKernel.Reconstruction.unknown_places`](../papers/one-law-2026-12-17/formal/InsideKernel/OneLoop.lean#L543) | Not told where. Then only damage to fewer than half as many places is sure to be mended. | — |
| [`InsideKernel.Reconstruction.unknown_places_fail`](../papers/one-law-2026-12-17/formal/InsideKernel/OneLoop.lean#L553) | No cleverness gets round it. Two words no more than 2 t apart can be damaged in t places each and come out the same. | — |

## InsideKernel.Outside

[Open `papers/one-law-2026-12-17/formal/InsideKernel/Outside.lean`](../papers/one-law-2026-12-17/formal/InsideKernel/Outside.lean) · 657 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Reconstruction.marks_make_numbers`](../papers/one-law-2026-12-17/formal/InsideKernel/Outside.lean#L47) | Put things on a list often enough, each with one of the four marks, and every whole number comes out, of either sign and with or without an i. | — |
| [`InsideKernel.Reconstruction.counted_near`](../papers/one-law-2026-12-17/formal/InsideKernel/Outside.lean#L73) | Round down to a fraction with N below the line. With growing N one comes as near as one likes. | — |
| [`InsideKernel.Reconstruction.law_by_counting`](../papers/one-law-2026-12-17/formal/InsideKernel/Outside.lean#L89) | Counting is enough. The law mixes journeys with any numbers. It need not. List the journeys, as often as you like, give each of them one of four marks, and ask that the total is never below zero. That is the same law. So… | — |
| [`InsideKernel.Reconstruction.oneSide_tells`](../papers/one-law-2026-12-17/formal/InsideKernel/Outside.lean#L166) | Whatever is done on this side alone, the pair and this side say the same about it. | — |
| [`InsideKernel.Reconstruction.one_clock_iff_strangers`](../papers/one-law-2026-12-17/formal/InsideKernel/Outside.lean#L177) | One clock for everyone means that nobody has anything to do with anybody. Two sides are weighed together by ρ. The pair has one twist. Suppose that it leaves this side to itself: carried round by the clock of the pair, the… | — |
| [`InsideKernel.Reconstruction.shared_comm`](../papers/one-law-2026-12-17/formal/InsideKernel/Outside.lean#L258) | — | — |
| [`InsideKernel.Reconstruction.sharing_adds_iff_edge`](../papers/one-law-2026-12-17/formal/InsideKernel/Outside.lean#L268) | Near and far come from sharing. A whole is made of some places. S A says how unsure the part A is. A cut leaves both of its sides equally unsure, and nothing at all is not unsure. Then two things say the same. First, sharing… | — |
| [`InsideKernel.Reconstruction.flat_is_never_shown`](../papers/one-law-2026-12-17/formal/InsideKernel/Outside.lean#L348) | That the world is flat can never be shown, only refuted. Steps add by one law with a sign, put k. With k = 0 what you read is what adds, and that is flat. Check any finite list of sums, as sharply as you like. There is always… | [one-law-never-shown](claims.md#one-law-never-shown) |
| [`InsideKernel.Reconstruction.flat_road_is_an_edge`](../papers/one-law-2026-12-17/formal/InsideKernel/Outside.lean#L374) | The flat road is an edge between two others. On a flat road the same step is added each time, and its number is 4. As near to it as you like there are steps whose road settles, and steps whose road goes round. | — |
| [`InsideKernel.Reconstruction.edgeNumber_at`](../papers/one-law-2026-12-17/formal/InsideKernel/Outside.lean#L415) | — | — |
| [`InsideKernel.Reconstruction.edgeNumber_before`](../papers/one-law-2026-12-17/formal/InsideKernel/Outside.lean#L417) | — | — |
| [`InsideKernel.Reconstruction.edgeNumber_beyond`](../papers/one-law-2026-12-17/formal/InsideKernel/Outside.lean#L423) | — | — |
| [`InsideKernel.Reconstruction.edge_is_no_wall`](../papers/one-law-2026-12-17/formal/InsideKernel/Outside.lean#L434) | Where the rest meets a wall, the loop does not. Let d be the distance to an edge at which a rest ends. In the textbook equation of such an edge the rate of return is √d. It has no slope at the edge, and beyond it there is… | — |
| [`InsideKernel.Reconstruction.paradox_names_an_extra`](../papers/one-law-2026-12-17/formal/InsideKernel/Outside.lean#L511) | A paradox is something that was added. The rules have worlds in them, so nothing that follows from them alone can contradict itself. Suppose that they lead to a contradiction once other statements are put beside them. Then… | — |
| [`InsideKernel.Reconstruction.nothing_is_lawful`](../papers/one-law-2026-12-17/formal/InsideKernel/Outside.lean#L532) | Nothing at all is lawful too. In an empty world staying put leaves nothing, and so does every trip. No crowd ever comes back with less. So the law does not say why there is anything. That there is something has to be found by… | — |
| [`InsideKernel.Reconstruction.worlds_side_by_side`](../papers/one-law-2026-12-17/formal/InsideKernel/Outside.lean#L536) | Worlds can lie side by side. Two lawful worlds, counted together, are lawful. So the law does not say how many there are. | — |
| [`InsideKernel.Reconstruction.endless_room_is_never_shown`](../papers/one-law-2026-12-17/formal/InsideKernel/Outside.lean#L563) | Endless room can never be shown. Take a record with room without end. Give one traveller finitely many steps, each with an echo on the list, and a place to start. Look at all trips of at most d steps. Then some finite record… | [one-law-never-shown](claims.md#one-law-never-shown) |
| [`InsideKernel.Reconstruction.wall_clock_iff_balance`](../papers/one-law-2026-12-17/formal/InsideKernel/Outside.lean#L618) | When the inner clock keeps the time of the clock on the wall. A part weighs its things by p. Its own clock turns them by the evidence between them, the clock on the wall by the difference of their paces. The two keep step, at… | — |

## InsideKernel.Past

[Open `papers/one-law-2026-12-17/formal/InsideKernel/Past.lean`](../papers/one-law-2026-12-17/formal/InsideKernel/Past.lean) · 126 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Reconstruction.no_memory_no_trace`](../papers/one-law-2026-12-17/formal/InsideKernel/Past.lean#L46) | If what the runs before ended in does not act, the counts cannot tell what the lot put before. | — |
| [`InsideKernel.Reconstruction.trace_means_memory`](../papers/one-law-2026-12-17/formal/InsideKernel/Past.lean#L59) | If the counts differ between two choices of what came before, the past acts, whatever is hidden and however long it lasts. | — |
| [`InsideKernel.Reconstruction.seen_line`](../papers/one-law-2026-12-17/formal/InsideKernel/Past.lean#L71) | What is seen is a straight line in how often the run before ended in 1, plus one leftover: how far the hidden thing moves that chance and the size of the effect together. | — |
| [`InsideKernel.Reconstruction.chosen_past_from_counts`](../papers/one-law-2026-12-17/formal/InsideKernel/Past.lean#L97) | When the hidden thing does not change how the run before ends, nothing is left over, and two choices of what came before give what would be seen after a sure 0 and after a sure 1. | — |
| [`InsideKernel.Reconstruction.sorting_misleads`](../papers/one-law-2026-12-17/formal/InsideKernel/Past.lean#L115) | Sorting misleads. Here the past does nothing at all. Yet every run that happened to follow a 0 shows one answer, while after a chosen 0 only half of them would. | — |

## InsideKernel.Patterns

[Open `papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean) · 776 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Reconstruction.signedSum_side`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L46) | — | — |
| [`InsideKernel.Reconstruction.side_stay`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L50) | If the first traveller comes back to their own place, their trip is a loop of its own. | — |
| [`InsideKernel.Reconstruction.side_join`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L66) | If the first traveller finishes where another began, the two trips join. | — |
| [`InsideKernel.Reconstruction.map_tour`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L92) | — | — |
| [`InsideKernel.Reconstruction.side_map`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L96) | — | — |
| [`InsideKernel.Reconstruction.side_one`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L102) | Travellers who all come back to their own places make separate loops. | — |
| [`InsideKernel.Reconstruction.side_trace`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L113) | For matrices, the value of several travellers is one trace over all of them together. | — |
| [`InsideKernel.Reconstruction.RecordWeb.side_web`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L173) | Converse. Every web of finite quantum records obeys rule 2 for any number of travellers. | — |
| [`InsideKernel.Reconstruction.whole_of_falling`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L205) | A number that never makes r (r - 1) ... (r - k + 1) negative is a whole number. | — |
| [`InsideKernel.Reconstruction.slope_zero`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L220) | A quantity that would go below zero if either slope were not zero. | — |
| [`InsideKernel.Reconstruction.SideWeb.pos'`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L245) | Rule 2 for travellers, with the journeys listed by any finite set. | — |
| [`InsideKernel.Reconstruction.SideWeb.stay_pos`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L257) | The value of the journeys that all stay put, taken with the sign of how places are exchanged. | — |
| [`InsideKernel.Reconstruction.SideWeb.whole`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L282) | The value of staying put is a whole number, for every observer. Nothing was assumed about size. | — |
| [`InsideKernel.Reconstruction.SideWeb.bounded`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L301) | Rule 3 follows from rule 2 asked of any number of travellers at once. | — |
| [`InsideKernel.Reconstruction.SideWeb.bounded_web`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L368) | — | — |
| [`InsideKernel.Reconstruction.two_rules_iff_quantum`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L382) | Theorem 1″. Two rules are enough. Round trips have no starting point and no combination of journeys, of any number of travellers, has a negative chance, exactly when the values are the traces of a web of finite quantum records. | — |
| [`InsideKernel.Reconstruction.joined_trace_zero_of_lt`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L398) | Rule 3 holds at every size above the capacity. | — |
| [`InsideKernel.Reconstruction.meter_last`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L412) | Repeat one trip as many times as the capacity. The signed sum is then the determinant, times the number of orders. | — |
| [`InsideKernel.Reconstruction.meter_reads_size`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L442) | One repeated trip reads the size. If the trip can be undone, the signed sum over its repeats is last different from zero at the capacity. | — |
| [`InsideKernel.Reconstruction.overlap_table_zero`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L452) | The test of size by overlaps. A record of capacity n has at most n² independent readings, so every table of n² + 1 preparations against n² + 1 readings has determinant zero. | — |
| [`InsideKernel.Reconstruction.secret_size`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L470) | How big is the secret? A hidden setting l, spread in any way, may change the preparations and the readings together. If it has m possible values, every table of m \* n² + 1 preparations against as many readings has determinant… | — |
| [`InsideKernel.Reconstruction.secret_of_readings`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L495) | A secret that only the readings know does no harm. However the hidden setting is spread, the test of size still gives zero. | — |
| [`InsideKernel.Reconstruction.secret_of_preparations`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L504) | A secret that only the preparations know does no harm either. So if the record has that size and the secret has fixed odds, a failed test of size names something that both halves read. | — |
| [`InsideKernel.Reconstruction.shared_secret_shows`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L513) | A secret that both halves read does show. One hidden coin, read by both halves of the smallest record, makes the test of size fail. | — |
| [`InsideKernel.Reconstruction.never_above_staying`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L530) | A trip that can be undone never has a value larger than that of staying put. | — |
| [`InsideKernel.Reconstruction.roots_expand`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L570) | — | — |
| [`InsideKernel.Reconstruction.circle_iff`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L588) | "No negative chances" puts every root on the circle, and nothing else does. The value of n steps is the sum of the n-th powers of the roots. Rule 2 holds for these values exactly when every root has size one. | — |
| [`InsideKernel.Reconstruction.curve_iff`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L649) | For a curve over a field of q elements, Weil showed that the count of points is q ^ n + 1 - ∑ ω ^ n, for a finite set of numbers ω. Divide the sum by √q ^ n. Rule 2 holds for these values exactly when every ω has size √q: the… | — |
| [`InsideKernel.Reconstruction.two_answers_no_direction`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L673) | Two answers show no direction. If two questions have two answers each, a loop of four answers that goes back and forth between them has the same value run backwards, whatever the size of the record. | — |
| [`InsideKernel.Reconstruction.dir_dot`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L714) | — | — |
| [`InsideKernel.Reconstruction.len_ne`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L718) | — | — |
| [`InsideKernel.Reconstruction.len_star`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L720) | — | — |
| [`InsideKernel.Reconstruction.turned_mul`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L723) | — | — |
| [`InsideKernel.Reconstruction.turned_question`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L739) | — | — |
| [`InsideKernel.Reconstruction.plain_question`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L752) | — | — |
| [`InsideKernel.Reconstruction.three_answers_direction`](../papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean#L760) | Three answers can show a direction. There are two questions with three answers each, and a loop between them, whose value changes when it is run backwards. | — |

## InsideKernel.Reconstruction

[Open `papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean) · 1,233 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Reconstruction.joined_const`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L28) | — | — |
| [`InsideKernel.Reconstruction.joined_powers`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L44) | — | — |
| [`InsideKernel.Reconstruction.Rec.flip`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L128) | — | — |
| [`InsideKernel.Reconstruction.Fits.below`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L132) | — | — |
| [`InsideKernel.Reconstruction.Account.algebraic`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L145) | Boundedness makes every element solve a polynomial. | — |
| [`InsideKernel.Reconstruction.weight`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L170) | — | — |
| [`InsideKernel.Reconstruction.Account.weight_pos`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L178) | — | — |
| [`InsideKernel.Reconstruction.aeval_eigen`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L187) | — | — |
| [`InsideKernel.Reconstruction.exists_eigen`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L200) | — | — |
| [`InsideKernel.Reconstruction.commute_aeval`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L228) | — | — |
| [`InsideKernel.Reconstruction.Account.scalar_sa`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L236) | Nothing inside a least record varies, for self-echoing elements. | — |
| [`InsideKernel.Reconstruction.Account.scalar`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L286) | Nothing inside a least record varies. | — |
| [`InsideKernel.Reconstruction.below`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L306) | — | — |
| [`InsideKernel.Reconstruction.Account.split`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L317) | Every record is a finite sum of least records that exclude one another. | — |
| [`InsideKernel.Reconstruction.Account.split_whole`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L366) | The whole is a finite sum of least records that exclude one another. | — |
| [`InsideKernel.Reconstruction.Carry.left`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L401) | — | — |
| [`InsideKernel.Reconstruction.Account.carry`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L404) | — | — |
| [`InsideKernel.Reconstruction.frame`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L448) | A yes/no matrix of trace k has k orthonormal columns that it keeps. | — |
| [`InsideKernel.Reconstruction.Account.web`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L497) | The algebra of any bounded account is one web of quantum records. | — |
| [`InsideKernel.Reconstruction.joined_lin`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L733) | — | — |
| [`InsideKernel.Reconstruction.joined_comp`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L779) | — | — |
| [`InsideKernel.Reconstruction.echo_single`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L839) | — | — |
| [`InsideKernel.Reconstruction.star_single`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L856) | — | — |
| [`InsideKernel.Reconstruction.ext_one`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L872) | — | — |
| [`InsideKernel.Reconstruction.ext_single`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L876) | — | — |
| [`InsideKernel.Reconstruction.Base.ext_cyc`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L882) | — | — |
| [`InsideKernel.Reconstruction.Base.ext_pos`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L892) | — | — |
| [`InsideKernel.Reconstruction.Base.ext_herm`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L903) | — | — |
| [`InsideKernel.Reconstruction.Base.null`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L915) | A combination whose echo value is zero changes no comparison. | — |
| [`InsideKernel.Reconstruction.Base.same_star`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L967) | — | — |
| [`InsideKernel.Reconstruction.Rules.account`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L992) | — | — |
| [`InsideKernel.Reconstruction.quantum_of_account`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L1028) | — | — |
| [`InsideKernel.Reconstruction.Rules.quantum`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L1048) | Theorem 1, forward half. Loop values that obey rules 1 to 3 are the traces of a web of capacity-n quantum records. | — |
| [`InsideKernel.Reconstruction.QuantumWeb.unique_of_account`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L1053) | Two webs with the same loop values differ only by a change of frame. | — |
| [`InsideKernel.Reconstruction.QuantumWeb.unique`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L1110) | Theorem 1, uniqueness. Two webs with the same loop values differ only by a change of private frame. | — |
| [`InsideKernel.Reconstruction.joined_trace`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L1126) | For matrices, joined is the signed sum over all permutations. The inner sum is the product, over the cycles of σ, of the traces of the joined trips. So the recursion says what rule 3 says. | — |
| [`InsideKernel.Reconstruction.joined_trace_zero`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L1191) | Rule 3 holds for every record of capacity n. | — |
| [`InsideKernel.Reconstruction.QuantumWeb.rules`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L1206) | Theorem 1, converse. Every web of capacity-n quantum records obeys rules 1 to 3. | — |
| [`InsideKernel.Reconstruction.rules_iff_quantum`](../papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean#L1223) | Theorem 1. Loop values obey rules 1 to 3 exactly when they are the traces of a web of capacity-n quantum records. | — |

## InsideKernel.Roads

[Open `papers/one-law-2026-12-17/formal/InsideKernel/Roads.lean`](../papers/one-law-2026-12-17/formal/InsideKernel/Roads.lean) · 661 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Reconstruction.same_road_iff`](../papers/one-law-2026-12-17/formal/InsideKernel/Roads.lean#L47) | The number tells everything but the direction. A road multiplies by l each time. The number of the road is l + 2 + 1 / l. Two such numbers are the same exactly if the two roads multiply alike, read forwards or backwards. At 4… | [one-law-roads](claims.md#one-law-roads) |
| [`InsideKernel.Reconstruction.twice_a_step`](../papers/one-law-2026-12-17/formal/InsideKernel/Roads.lean#L64) | Twice the same step is a mixture of the step and of staying put. | — |
| [`InsideKernel.Reconstruction.road_of_two`](../papers/one-law-2026-12-17/formal/InsideKernel/Roads.lean#L70) | The whole trajectory, if the step multiplies by two different numbers. | — |
| [`InsideKernel.Reconstruction.road_of_edge`](../papers/one-law-2026-12-17/formal/InsideKernel/Roads.lean#L81) | The whole trajectory at the edge: at a steady pace. | — |
| [`InsideKernel.Reconstruction.road_of_turn`](../papers/one-law-2026-12-17/formal/InsideKernel/Roads.lean#L91) | The whole trajectory of a turn. | — |
| [`InsideKernel.Reconstruction.every_road`](../papers/one-law-2026-12-17/formal/InsideKernel/Roads.lean#L113) | Every road. Take any step that mixes two things and loses nothing. Its number N = tr² / det decides what kind of road follows, up to size and for all times. Above 4 the road settles: it multiplies by two different numbers of… | [one-law-roads](claims.md#one-law-roads) |
| [`InsideKernel.Reconstruction.closes_after_iff`](../papers/one-law-2026-12-17/formal/InsideKernel/Roads.lean#L173) | Which roads come home. A road that turns is back where it was after m steps, up to size and sign, exactly if its number is 4 cos² (π k / m) for a whole number k. These numbers lie as close together as you like. So no… | — |
| [`InsideKernel.Reconstruction.flat_sheet`](../papers/one-law-2026-12-17/formal/InsideKernel/Roads.lean#L242) | Whole numbers on a flat sheet. Suppose that the share of a crowd is never less than nothing as long as all smaller crowds have a share. Then the number N is 4 or more, or it is 4 cos² (π / n) for a whole number n from 3 on. | — |
| [`InsideKernel.Reconstruction.every_trajectory`](../papers/one-law-2026-12-17/formal/InsideKernel/Roads.lean#L332) | Every trajectory of every finite record, for all times. Let the step g lose nothing. Where is v after k steps? The answer is a finite sum. Each piece has one number w = E + i T. Its size follows exp (k E): that is an arrow. It… | [one-law-roads](claims.md#one-law-roads) |
| [`InsideKernel.Reconstruction.order_free_is_a_list`](../papers/one-law-2026-12-17/formal/InsideKernel/Roads.lean#L405) | If order never matters, the whole is a list of plain worlds. Let the law hold, and suppose that it never matters which of two things is done first. Then there is a list of worlds. In each of them every loop has a number of its… | — |
| [`InsideKernel.Reconstruction.whole_comes_back`](../papers/one-law-2026-12-17/formal/InsideKernel/Roads.lean#L500) | A finite whole comes back. Let a whole take the same step again and again. Then it returns to where it was, as closely as you like, and after any waiting time once more. So a finite whole has no beginning, no end and no arrow. | — |
| [`InsideKernel.Reconstruction.value_comes_back`](../papers/one-law-2026-12-17/formal/InsideKernel/Roads.lean#L525) | And so does everything that a loop leaves: after any waiting time it is once more as good as if nothing had been done. | — |
| [`InsideKernel.Reconstruction.nothing_stretches`](../papers/one-law-2026-12-17/formal/InsideKernel/Roads.lean#L537) | Nothing in a finite whole can be stretched. If a step changes something by nothing but a factor, the factor is a pure turn. | — |
| [`InsideKernel.Reconstruction.nothing_drifts_apart`](../papers/one-law-2026-12-17/formal/InsideKernel/Roads.lean#L544) | Nothing in a whole drifts apart. Two histories stay exactly as alike as they were. There is no chaos in a whole. | — |
| [`InsideKernel.Reconstruction.still_of_trace`](../papers/one-law-2026-12-17/formal/InsideKernel/Roads.lean#L550) | A turn that leaves as much behind as staying put is staying put. | — |
| [`InsideKernel.Reconstruction.no_exact_boost`](../papers/one-law-2026-12-17/formal/InsideKernel/Roads.lean#L561) | Exact relativity and a finite whole do not go together. In relativity, who moves sees steps along a ray of light stretched by a factor exp s. Suppose that a finite whole could do that exactly, for all amounts s. Then no step… | — |
| [`InsideKernel.Reconstruction.no_doubling`](../papers/one-law-2026-12-17/formal/InsideKernel/Roads.lean#L579) | Even doubling makes a clock with finitely many ticks. Suppose that something in a finite whole turns one step into two. Then after finitely many steps you are back exactly. You can double on the face of a clock, but not on a line. | — |
| [`InsideKernel.Reconstruction.no_full_portrait`](../papers/one-law-2026-12-17/formal/InsideKernel/Roads.lean#L633) | No full self-portrait. Let every thing of some kind say something about things of its own kind, yes or no. Whatever they say, there is one question about them that none of them answers. (Cantor, 1891.) | — |
| [`InsideKernel.Reconstruction.portrait_iff_no_news`](../papers/one-law-2026-12-17/formal/InsideKernel/Roads.lean#L639) | To know the whole is never to be surprised. Someone is a part of the whole: what is possible is a set of pairs, of them and of the rest. They can know the whole from themselves exactly if the rest is settled by them. Then… | — |
| [`InsideKernel.Reconstruction.two_clocks_leave_a_step`](../papers/one-law-2026-12-17/formal/InsideKernel/Roads.lean#L654) | Two clocks leave a step. Stretch everything about one place, then shrink it back about another. Nothing is stretched any more, but everything has moved, and by the same amount. So two clocks of the same kind that stand at… | — |

## InsideKernel.Shadow

[Open `papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean) · 489 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Reconstruction.shadow_sub`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L53) | — | — |
| [`InsideKernel.Reconstruction.across_mulVec`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L58) | — | — |
| [`InsideKernel.Reconstruction.across_twice`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L63) | — | — |
| [`InsideKernel.Reconstruction.four_shadows`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L71) | What every shadow keeps. A record of two numbers takes the same step g again and again. We see its shadow through a lens h, and know neither the lens nor the start. Four readings in a row give the square of the trace of g over… | — |
| [`InsideKernel.Reconstruction.ceiling_iff`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L111) | Is there anything to settle on? A step has a direction that it keeps if and only if the square of its trace reaches four times its determinant. | — |
| [`InsideKernel.Reconstruction.what_four_shadows_say`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L133) | Four readings, no knowledge of the sensor, one answer. If the combination of four shadows is below 4, the step keeps no direction: whatever is being watched has nothing to settle on. If it is 4 or more, it has. | — |
| [`InsideKernel.Reconstruction.steps_put`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L153) | The law of adding steps is only the shadow of two steps made one after the other. | — |
| [`InsideKernel.Reconstruction.stepBy_trace`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L163) | — | — |
| [`InsideKernel.Reconstruction.stepBy_det`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L166) | — | — |
| [`InsideKernel.Reconstruction.sign_from_shadows`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L171) | The sign can be read off. Four readings of the same step give a number below 4 if the sign is minus, 4 if there is no sign, and above 4 if it is plus. | — |
| [`InsideKernel.Reconstruction.uhl_inside`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L196) | Two steps that stay under the ceiling stay under it together. | — |
| [`InsideKernel.Reconstruction.uhl_never`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L204) | Certainty is never reached. However many steps are made, the sum stays under the ceiling. | — |
| [`InsideKernel.Reconstruction.uhl_adds`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L211) | In the right measure, the steps simply add. | [one-law-plus](claims.md#one-law-plus) |
| [`InsideKernel.Reconstruction.sih_adds`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L238) | With the minus sign, the steps of the number are the steps of an angle. | [one-law-plus](claims.md#one-law-plus) |
| [`InsideKernel.Reconstruction.sih_runs_away`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L250) | The number runs away in a finite time. | — |
| [`InsideKernel.Reconstruction.sih_nothing_happens`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L255) | And nothing happens to the record. Behind the number tan t stand two numbers, sin t and cos t. They pass the moment of the runaway smoothly, at unit size, and one of them is simply zero there. | — |
| [`InsideKernel.Reconstruction.same_law_upside_down`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L264) | The law looks the same upside down. If a number obeys the law, so does its inverse, with the sign of the law in front. So an infinity of the number is a plain zero of another number that obeys the same law. | — |
| [`InsideKernel.Reconstruction.adding_is_growing`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L276) | Adding steps and growing are one law. If steps add as (a + b) / (1 + k a b), then the number itself grows by x' = 1 - k x², with the same sign k. So what is true of speeds, of evidence and of angles is true of everything that… | — |
| [`InsideKernel.Reconstruction.sih_law`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L291) | The minus law is the law of tan: it grows by the law because it adds by the law. | — |
| [`InsideKernel.Reconstruction.uhl_law`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L299) | The plus law is the law of tanh. | — |
| [`InsideKernel.Reconstruction.uhl_from_above`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L309) | The plus law from above. Read upside down, the number comes down to its limit instead of climbing up to it. | — |
| [`InsideKernel.Reconstruction.expansion_obeys_the_law`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L317) | An expanding universe obeys it. Take the textbook balance for a flat universe, H² = a ρ + F², with matter that thins out as space grows and a push F that stays. Then the rate of growth H obeys the plus law, with F as its limit. | — |
| [`InsideKernel.Reconstruction.one_stone_both_laws`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L336) | One stone, both laws. Throw a stone straight up through air. Count its speed downwards, in units of the speed at which the air would hold it, and time from the top of its flight. On the way up it is tan, the law with the minus… | — |
| [`InsideKernel.Reconstruction.doomsday_is_the_edge`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L378) | Growth with a doomsday sits exactly on the edge. A number that grows like A / (D - t) runs away at the day D. Four readings, any equal time apart, always give four. A little less or a little more, and there is no such day. | — |
| [`InsideKernel.Reconstruction.quarter_turn`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L409) | A quarter turn of time carries one law into the other. | — |
| [`InsideKernel.Reconstruction.sunset`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L417) | Sunset. The shadow of a stick grows without end as the sun goes down, while the sky only turns. Four readings at equal times give the square of the loop value 2 cos θ, where θ is how far the sky turns between two of them. The… | — |
| [`InsideKernel.Reconstruction.count_at`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L452) | — | — |
| [`InsideKernel.Reconstruction.answer_is_a_ratio`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L460) | Top over bottom. The answer is one finite thing divided by another, and the bottom is the loop count. | — |
| [`InsideKernel.Reconstruction.runaway_is_zero`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L468) | An infinity is a zero, read upside down. Where the loop count is not zero, the answer of a bounded record does not even jump. So it can only run away where the count is zero: where something comes back exactly as it went. | — |
| [`InsideKernel.Reconstruction.runaway_is_edge`](../papers/one-law-2026-12-17/formal/InsideKernel/Shadow.lean#L480) | And there something goes round for ever. | — |

## InsideKernel.SignedSum

[Open `papers/one-law-2026-12-17/formal/InsideKernel/SignedSum.lean`](../papers/one-law-2026-12-17/formal/InsideKernel/SignedSum.lean) · 247 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Reconstruction.tour_start`](../papers/one-law-2026-12-17/formal/InsideKernel/SignedSum.lean#L38) | Under rule 1, the value of a cycle does not depend on where it is entered. | — |
| [`InsideKernel.Reconstruction.le_steps`](../papers/one-law-2026-12-17/formal/InsideKernel/SignedSum.lean#L67) | — | — |
| [`InsideKernel.Reconstruction.steps_cover`](../papers/one-law-2026-12-17/formal/InsideKernel/SignedSum.lean#L72) | — | — |
| [`InsideKernel.Reconstruction.iterate_steps`](../papers/one-law-2026-12-17/formal/InsideKernel/SignedSum.lean#L93) | — | — |
| [`InsideKernel.Reconstruction.iterate_cases`](../papers/one-law-2026-12-17/formal/InsideKernel/SignedSum.lean#L104) | After any number of steps σ is either where e has been, or at the trip slipped in. | — |
| [`InsideKernel.Reconstruction.top_succ`](../papers/one-law-2026-12-17/formal/InsideKernel/SignedSum.lean#L111) | — | — |
| [`InsideKernel.Reconstruction.period_succ`](../papers/one-law-2026-12-17/formal/InsideKernel/SignedSum.lean#L122) | — | — |
| [`InsideKernel.Reconstruction.tour_succ`](../papers/one-law-2026-12-17/formal/InsideKernel/SignedSum.lean#L146) | — | — |
| [`InsideKernel.Reconstruction.joined_eq_signedSum`](../papers/one-law-2026-12-17/formal/InsideKernel/SignedSum.lean#L166) | The recursion is the usual signed sum, for any values and any trips. | — |
| [`InsideKernel.Reconstruction.web_rules_usual`](../papers/one-law-2026-12-17/formal/InsideKernel/SignedSum.lean#L234) | The rules for a web, with rule 3 in its usual form. | — |

## InsideKernel.Skeleton

[Open `papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean) · 888 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Reconstruction.same_thing_iff`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L54) | The matrices are the things. Two ways are the same thing if no loop can tell them apart. That is so exactly if they have the same matrix. So the matrices of a quantum record are not a picture that is brought in from outside. A… | — |
| [`InsideKernel.Reconstruction.question_matrix`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L67) | A yes-or-no question is its own echo, and asking twice is asking once. So is its matrix. | — |
| [`InsideKernel.Reconstruction.question_of_return`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L78) | If something is never below zero, and doing it again and again comes back to what it was, then doing it twice is doing it once. It is a yes-or-no question. | — |
| [`InsideKernel.Reconstruction.no_quarrel_among_few`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L105) | If only finitely many things can be told apart, then nothing quarrels. Going out, back and out again is the same as going out. And of two yes-or-no questions it never matters which one is asked first. | — |
| [`InsideKernel.Reconstruction.quarrel_needs_endless_ways`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L158) | A quarrel needs endlessly many ways. Let the law hold, so that a place has finite room. Suppose that two yes-or-no questions quarrel: it matters which one is asked first, and some loop can tell. Then there are endlessly many… | — |
| [`InsideKernel.Reconstruction.quarrel_meter`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L168) | The meter for a quarrel. Ask two yes-or-no questions one after the other, and then both once more. That never leaves more than asking both once. It leaves just as much exactly if the two get along: no loop can tell which was… | — |
| [`InsideKernel.Reconstruction.little_turns_quarrel`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L206) | Chance comes from the gentle turn. Two yes-or-no questions have the same share, and they overlap in all but less than one. Then they are one and the same question, or they quarrel. The reason is that a shared part would have… | — |
| [`InsideKernel.Reconstruction.smallest_question`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L250) | A yes-or-no question whose share is one has nothing inside it: whatever happens between asking it and asking it again is only a number. | — |
| [`InsideKernel.Reconstruction.chance_is_a_share`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L300) | What two yes-or-no questions leave together lies between nothing and what the first leaves alone. So the ratio of the two can be read as a chance. | — |
| [`InsideKernel.Reconstruction.only_one_chance_rule`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L325) | There is only one way to reckon with chances. Someone is sure of a smallest record e, and reckons with chances p. Ask three things of them. Staying put counts as one. One traveller never comes back with less than nothing. And… | [one-law-chances](claims.md#one-law-chances) |
| [`InsideKernel.Reconstruction.powers_of_a_loop`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L366) | What a loop leaves after k rounds, for all k at once: a sum of numbers to the power k, each counted a whole number of times. Steps do not show. | — |
| [`InsideKernel.Reconstruction.whole_is_a_chord`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L415) | A whole is a chord. Let the law hold, and let g be something that its echo undoes. Do it again and again. What is left after k rounds is a sum of pure turns, each counted a whole number of times: finitely many notes, and none… | — |
| [`InsideKernel.Reconstruction.boosts_need_a_cut`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L445) | Exact boosts need a cut. In relativity, who moves sees the steps along a ray of light stretched by a factor exp s, for every s. Let something do that exactly, let its echo undo it, let staying put leave a definite number, and… | — |
| [`InsideKernel.Reconstruction.no_boost_in_a_whole`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L461) | In a whole, exact boosts make steps do nothing. The same, read the other way: if the law holds for crowds of every size, and steps can be stretched exactly, then no step leaves anything but what staying put leaves. | — |
| [`InsideKernel.Reconstruction.every_reading_of_a_road`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L470) | Whatever is read along a road, at all times. Something that can be undone is done again and again, and something is read after each round. The readings are a sum of arrows, turns and steps, and of nothing else. | — |
| [`InsideKernel.Reconstruction.no_clock_in_a_whole`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L486) | A whole has no clock. If the law holds for crowds of every size, the clock stands still. | — |
| [`InsideKernel.Reconstruction.flat_sheet_comes_home`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L494) | On a flat sheet every allowed number below 4 belongs to a road that comes home. | — |
| [`InsideKernel.Reconstruction.home_from_four_readings`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L504) | Four readings tell whether a road comes home, and when. Take four readings of a thing that keeps taking the same step, through any lens. Their cross-ratio is 4 cos² (π k / m) exactly if the thing is back after m steps, up to… | — |
| [`InsideKernel.Reconstruction.every_step_has_one_course`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L517) | Every step has one course, read forwards or backwards. The course is w = (E + i T) / 2: an arrow E and a turn T. The number of the step is 4 cosh² w, and it fixes the course up to the direction in which it is read. | — |
| [`InsideKernel.Reconstruction.equally_far`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L536) | If two ways always lead equally far, one is the other, turned. | — |
| [`InsideKernel.Reconstruction.same_part_iff`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L554) | This side cannot read the names on the other side, and nothing else is hidden from it. Two wholes look the same from this side exactly if one becomes the other when the things on the other side are renamed. | — |
| [`InsideKernel.Reconstruction.every_part_has_a_rest`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L582) | Whatever a part can hold, a whole can be cut so that this side holds it. | — |
| [`InsideKernel.Reconstruction.cut_through_a_whole`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L590) | A cut through a whole. A whole of n \* m things holds one smallest record: a yes-or-no question whose share is one. It is written as a table ψ, with this side along one edge and the rest along the other. Then whatever is done… | — |
| [`InsideKernel.Reconstruction.cut_leaves_a_part`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L618) | What a cut leaves is a part. Let the law hold for crowds of every size. Hold one record, and read only the loops that start from it. Then one traveller still never comes back with less than nothing. | — |
| [`InsideKernel.Reconstruction.every_part_is_cut_from_a_whole`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L636) | Every part is cut from a whole. Let one traveller always come back with more than nothing, unless nothing was done. Then what the traveller sees, in finite room, is one side of a whole that obeys the law for crowds of every… | [one-law-rest](claims.md#one-law-rest) |
| [`InsideKernel.Reconstruction.room_is_lawful`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L651) | A room of any finite size, in which everything can be done, obeys the law. What a loop leaves is its trace. | — |
| [`InsideKernel.Reconstruction.the_whole`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L680) | The whole. M is whatever can be done from here and back, with joining, staying put and echoes. W is what each loop leaves. Let the law hold: nothing is ever less than nothing, however many alike travellers go. Then there is a… | — |
| [`InsideKernel.Reconstruction.the_cut`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L740) | The cut. A whole ψ is cut in two: this side and the other side. Both sides carry the same number n of things, and neither rules any of them out. \* What this side can tell is weighed by ψ ψᴴ. What the other can tell is weighed… | — |
| [`InsideKernel.Reconstruction.the_part`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L767) | The part. A is whatever can be done on this side of a cut: a finite part that can be added, joined and echoed. W is what each thing leaves. Of the law, only this much can be asked: one traveller goes out and comes back, and… | [one-law-part](claims.md#one-law-part) |
| [`InsideKernel.Reconstruction.the_clock`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L804) | The clock. A part weighs n things by p. The evidence for one thing against another is the logarithm of the ratio of their weights. The twist stretches each way by the exponential of the evidence. The other half of the twist… | [one-law-part](claims.md#one-law-part) |
| [`InsideKernel.Reconstruction.time_is_between`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L823) | Time is between the two sides. A whole is cut in two, and this side weighs its things by p. Let the clock of this side run for s and the clock of the other side for t. What the two sides leave together depends only on the… | [one-law-part](claims.md#one-law-part) |
| [`InsideKernel.Reconstruction.the_way_back`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L876) | The way back. A part holds ρ. That is never below zero, and staying put counts as one. Then there is a whole from which the part is cut. \* It is a room of n \* n things, and it obeys the law for crowds of every size. \* One… | [one-law-rest](claims.md#one-law-rest) |

## InsideKernel.Stage

[Open `papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean) · 843 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Bets.Mirror.seen_in_the_mirror`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L48) | Read in the mirror, and backwards, a smooth path is a smooth path. | — |
| [`InsideKernel.Bets.Mirror.meets`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L71) | What this side compares with the mirror image of itself is the same, whichever of the two one looks at in the mirror. | — |
| [`InsideKernel.Bets.Mirror.two_pi_leads_inward`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L213) | At the rate two pi, steps lead inward. Let the mirror turn every step into its opposite, and let the clock draw steps in by exp (-2 π t). Then a step forward leads this side into itself. | — |
| [`InsideKernel.Bets.Mirror.inward_iff_two_pi`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L259) | Inward and two pi say the same. A clock and a mirror are given, and steps along a ray of light that the mirror turns round. Let the marks of this side be enough to build everything. Then steps lead inward exactly if the clock… | [one-law-two-pi](claims.md#one-law-two-pi) |
| [`InsideKernel.Bets.Line.shift_apply`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L286) | — | — |
| [`InsideKernel.Bets.Line.shift_add`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L289) | — | — |
| [`InsideKernel.Bets.Line.shift_zero`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L297) | — | — |
| [`InsideKernel.Bets.Line.clock_eq`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L307) | — | — |
| [`InsideKernel.Bets.Line.star_apply`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L309) | — | — |
| [`InsideKernel.Bets.Line.flip_apply`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L331) | — | — |
| [`InsideKernel.Bets.Line.turned_norm`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L357) | — | — |
| [`InsideKernel.Bets.Line.turned_le`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L362) | — | — |
| [`InsideKernel.Bets.Line.turned_continuous`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L366) | — | — |
| [`InsideKernel.Bets.Line.turned_mem`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L370) | — | — |
| [`InsideKernel.Bets.Line.times_apply`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L377) | — | — |
| [`InsideKernel.Bets.Line.times_norm`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L383) | — | — |
| [`InsideKernel.Bets.Line.step_apply`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L394) | — | — |
| [`InsideKernel.Bets.Line.turns_norm`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L398) | — | — |
| [`InsideKernel.Bets.Line.slope_le`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L408) | How fast a turn changes with the step. | — |
| [`InsideKernel.Bets.Line.slope_mem`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L414) | — | — |
| [`InsideKernel.Bets.Line.rest_le`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L418) | What is left of a small change, once its first part is taken off, is as small as the square of the change. | — |
| [`InsideKernel.Bets.Line.turns_smooth`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L453) | — | — |
| [`InsideKernel.Bets.Line.size_is_a_sum`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L475) | — | — |
| [`InsideKernel.Bets.Line.step_steady`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L485) | Small changes of the step make small changes. | — |
| [`InsideKernel.Bets.Line.quick`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L545) | — | — |
| [`InsideKernel.Bets.Line.tame`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L555) | What dies out fast enough can be a mark. | — |
| [`InsideKernel.Bets.Line.lean_continuous`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L561) | — | — |
| [`InsideKernel.Bets.Line.lean_norm`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L563) | — | — |
| [`InsideKernel.Bets.Line.hump_le`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L569) | However steeply a hump leans, it dies out fast. | — |
| [`InsideKernel.Bets.Line.hump_le_one`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L583) | — | — |
| [`InsideKernel.Bets.Line.lean_le`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L588) | — | — |
| [`InsideKernel.Bets.Line.lean_mem`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L594) | — | — |
| [`InsideKernel.Bets.Line.lean_slope_mem`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L597) | — | — |
| [`InsideKernel.Bets.Line.hump_smooth`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L606) | — | — |
| [`InsideKernel.Bets.Line.wave_apply`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L651) | — | — |
| [`InsideKernel.Bets.Line.wave_smooth`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L658) | — | — |
| [`InsideKernel.Bets.Line.wave_moves`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L665) | — | — |
| [`InsideKernel.Bets.Line.wave_turned_round`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L674) | — | — |
| [`InsideKernel.Bets.Line.wave_is_here`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L683) | The wave is a mark of this side. | — |
| [`InsideKernel.Bets.Line.wave_is_changed`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L696) | A step changes it. | — |
| [`InsideKernel.Bets.Line.side_builds_all`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L712) | The marks of this side are enough to build everything. | — |
| [`InsideKernel.Bets.Line.steps_add`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L786) | Steps add. | — |
| [`InsideKernel.Bets.Line.mirror_turns_steps`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L797) | The mirror turns every step into its opposite. | — |
| [`InsideKernel.Bets.Line.turned_moves`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L811) | — | — |
| [`InsideKernel.Bets.Line.shift_draws_steps_in`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L818) | — | — |
| [`InsideKernel.Bets.Line.clock_draws_steps_in`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L826) | The clock draws every step in by exp (-2 π t). | — |
| [`InsideKernel.Bets.Line.there_is_such_a_cut`](../papers/one-law-2026-12-17/formal/InsideKernel/Stage.lean#L833) | There is such a cut. One traveller on a ray of light has a clock, a mirror and steps that turn one way only. Steps add, the marks of this side build everything, the steps lead inward, and they do something. So the theorems… | [one-law-two-pi](claims.md#one-law-two-pi) |

## InsideKernel.Tensor

[Open `papers/one-law-2026-12-17/formal/InsideKernel/Tensor.lean`](../papers/one-law-2026-12-17/formal/InsideKernel/Tensor.lean) · 431 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Reconstruction.Joint.unit_mem`](../papers/one-law-2026-12-17/formal/InsideKernel/Tensor.lean#L27) | An undivided record has no proper two-sided part. | — |
| [`InsideKernel.Reconstruction.Joint.comm_reading`](../papers/one-law-2026-12-17/formal/InsideKernel/Tensor.lean#L52) | — | — |
| [`InsideKernel.Reconstruction.Joint.central`](../papers/one-law-2026-12-17/formal/InsideKernel/Tensor.lean#L65) | The imaginary unit of one record commutes with the whole joint record. | — |
| [`InsideKernel.Reconstruction.Joint.multiple`](../papers/one-law-2026-12-17/formal/InsideKernel/Tensor.lean#L172) | Anything central that the echo reverses is a multiple of J. | — |
| [`InsideKernel.Reconstruction.Joint.tensor_rule`](../papers/one-law-2026-12-17/formal/InsideKernel/Tensor.lean#L183) | How records combine. Two undivided records with non-commuting readings, independent and with the whole equal to its overlaps, form the tensor product over the complex numbers. | — |
| [`InsideKernel.Reconstruction.Held.joint`](../papers/one-law-2026-12-17/formal/InsideKernel/Tensor.lean#L356) | Independence is a consequence. If the first record is undivided, the readings of two records that do not disturb each other are independent. | — |
| [`InsideKernel.Reconstruction.Held.tensor_rule`](../papers/one-law-2026-12-17/formal/InsideKernel/Tensor.lean#L396) | The tensor rule without assuming independence. | — |
| [`InsideKernel.Reconstruction.pair_undivided_right`](../papers/one-law-2026-12-17/formal/InsideKernel/Tensor.lean#L412) | — | — |
| [`InsideKernel.Reconstruction.tensor_rule_applies`](../papers/one-law-2026-12-17/formal/InsideKernel/Tensor.lean#L427) | The tensor rule applies to a pair of two-level records, so it is not empty. | — |

## InsideKernel.Twist

[Open `papers/one-law-2026-12-17/formal/InsideKernel/Twist.lean`](../papers/one-law-2026-12-17/formal/InsideKernel/Twist.lean) · 586 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Reconstruction.thing_eq_iff`](../papers/one-law-2026-12-17/formal/InsideKernel/Twist.lean#L54) | — | — |
| [`InsideKernel.Reconstruction.things_are_least`](../papers/one-law-2026-12-17/formal/InsideKernel/Twist.lean#L59) | Whatever carries all that can be told carries at least the things. Let p say what is noted about x, and let all that can be told be read off the note. Then the note fixes the thing, in exactly one way. | — |
| [`InsideKernel.Reconstruction.things_are_unique`](../papers/one-law-2026-12-17/formal/InsideKernel/Twist.lean#L67) | And if it carries nothing besides, it is the things, up to their names. | — |
| [`InsideKernel.Reconstruction.law_iff_sameness_kept`](../papers/one-law-2026-12-17/formal/InsideKernel/Twist.lean#L80) | A step is a law for things exactly if it keeps what is the same. | — |
| [`InsideKernel.Reconstruction.moving_the_cut_gives_laws`](../papers/one-law-2026-12-17/formal/InsideKernel/Twist.lean#L91) | Move the cut past a step, and the step is a law. If what a step does on this side could as well be done on the other side, then it takes things to things, in exactly one way. | — |
| [`InsideKernel.Reconstruction.table_apply`](../papers/one-law-2026-12-17/formal/InsideKernel/Twist.lean#L111) | — | — |
| [`InsideKernel.Reconstruction.cut_moves_round_iff`](../papers/one-law-2026-12-17/formal/InsideKernel/Twist.lean#L118) | The cut can be moved round exactly if before and after agree on what makes no difference. On the left: whatever stands before something can be replaced by something that stands after it. On the right: what makes no difference… | — |
| [`InsideKernel.Reconstruction.the_twist`](../papers/one-law-2026-12-17/formal/InsideKernel/Twist.lean#L158) | The twist. If nothing but nothing makes no difference, there is exactly one way to move the cut round, and it is lawful: it keeps sums, joins and staying put. It is the same for every b. | — |
| [`InsideKernel.Reconstruction.twist_keeps_the_reading`](../papers/one-law-2026-12-17/formal/InsideKernel/Twist.lean#L191) | The twist changes nothing that can be told of one thing alone. | — |
| [`InsideKernel.Reconstruction.no_twist_iff`](../papers/one-law-2026-12-17/formal/InsideKernel/Twist.lean#L197) | There is no twist exactly if loops have no starting point. | — |
| [`InsideKernel.Reconstruction.no_order_no_twist`](../papers/one-law-2026-12-17/formal/InsideKernel/Twist.lean#L206) | A clock needs an order. If it never matters which of two things comes first, there is no twist: no arrow and no clock. | — |
| [`InsideKernel.Reconstruction.one_twist_for_all`](../papers/one-law-2026-12-17/formal/InsideKernel/Twist.lean#L214) | One twist for all, up to what anyone can do themselves. Someone else weighs the same things differently, by a factor u that can be undone. Their twist is the first one, followed by a change of names that uses only things… | — |
| [`InsideKernel.Reconstruction.value_of_echo`](../papers/one-law-2026-12-17/formal/InsideKernel/Twist.lean#L231) | If going out and coming back never counts less than nothing, then an echo has the mirror image of the value. | — |
| [`InsideKernel.Reconstruction.whole_iff_echo_as_heavy`](../papers/one-law-2026-12-17/formal/InsideKernel/Twist.lean#L254) | There is no twist exactly if every way weighs as much as its echo. Go out and back, or back and out. If that never makes a difference, loops have no starting point. Nothing else is needed. | — |
| [`InsideKernel.Reconstruction.never_below`](../papers/one-law-2026-12-17/formal/InsideKernel/Twist.lean#L275) | — | — |
| [`InsideKernel.Reconstruction.sharp_before`](../papers/one-law-2026-12-17/formal/InsideKernel/Twist.lean#L282) | Whatever makes no difference before anything is nothing. | — |
| [`InsideKernel.Reconstruction.sharp_after`](../papers/one-law-2026-12-17/formal/InsideKernel/Twist.lean#L290) | Whatever makes no difference after anything is nothing. | — |
| [`InsideKernel.Reconstruction.part_is_quantum`](../papers/one-law-2026-12-17/formal/InsideKernel/Twist.lean#L300) | A part is a quantum record. Ask the law of one traveller only: going out and coming back counts more than nothing, unless nothing was done. That is enough. There are complex matrices, one for each thing that can be done, that… | — |
| [`InsideKernel.Reconstruction.twist_exists`](../papers/one-law-2026-12-17/formal/InsideKernel/Twist.lean#L369) | Every part has exactly one twist. | — |
| [`InsideKernel.Reconstruction.twist_only_stretches`](../papers/one-law-2026-12-17/formal/InsideKernel/Twist.lean#L375) | The twist never turns anything. It only stretches. If the twist changes a way by nothing but a number, then this number is the weight of the way forward over its weight backward, and so it is larger than zero. | — |
| [`InsideKernel.Reconstruction.echo_undoes_the_twist`](../papers/one-law-2026-12-17/formal/InsideKernel/Twist.lean#L393) | The echo undoes the twist. Twist and then run backwards, or run backwards and then twist the other way: the same. So a film of the arrow, run backwards, shows the arrow reversed. | — |
| [`InsideKernel.Reconstruction.twist_is_inside`](../papers/one-law-2026-12-17/formal/InsideKernel/Twist.lean#L405) | The twist is something the part could do itself. There is one thing ρ inside the part, its own echo, that can be undone, and the twist is to do ρ, then the way, then undo ρ. A finite part carries its own arrow. | — |
| [`InsideKernel.Reconstruction.undisturbed_is_mirror`](../papers/one-law-2026-12-17/formal/InsideKernel/Twist.lean#L442) | Whatever does not disturb a part is its mirror image. Let f be something that can be done outside: it makes no difference whether it is done before or after anything the part does. Then it amounts to something the part does,… | — |
| [`InsideKernel.Reconstruction.one_number_two_laws`](../papers/one-law-2026-12-17/formal/InsideKernel/Twist.lean#L456) | One number, two laws. A part weighs a way by p forward and by q back. Let E be the logarithm of p / q. The twist stretches the way by p / q. Read as difference over sum, that is tanh (E / 2): the Universal Hyperbolic Law. The… | — |
| [`InsideKernel.Reconstruction.part_has_a_clock`](../papers/one-law-2026-12-17/formal/InsideKernel/Twist.lean#L474) | A part has a clock. The turning half of the twist is a clock. Running it for s and then for t is running it for s + t. It keeps joins and echoes, and it keeps every value the part can read. The twist itself has the same… | — |
| [`InsideKernel.Reconstruction.clock_stands_iff`](../papers/one-law-2026-12-17/formal/InsideKernel/Twist.lean#L516) | A clock needs something that is known. The clock of a part stands still exactly if the part is equally sure of everything, that is, if it knows nothing. | — |
| [`InsideKernel.Reconstruction.clock_bounds_the_news`](../papers/one-law-2026-12-17/formal/InsideKernel/Twist.lean#L536) | What a part can hold is bounded by its own clock. A part weighs things by p, and its clock reads -log p. Now change how much it weighs each of them, from p to q. Its uncertainty grows by no more than the reading of its clock… | — |
| [`InsideKernel.Reconstruction.first_law_of_the_cut`](../papers/one-law-2026-12-17/formal/InsideKernel/Twist.lean#L552) | For a small change the two are equal. To first order, uncertainty grows exactly as the clock reads. (In smooth space this is the step that Jacobson's derivation of Einstein's equation starts from.) | — |
| [`InsideKernel.Reconstruction.two_clocks_cancel`](../papers/one-law-2026-12-17/formal/InsideKernel/Twist.lean#L568) | The two clocks cancel. A whole ψ is cut in two. What one side can tell is weighed by ψ ψᴴ, what the other can tell by ψᴴ ψ. Both have a twist. Twist both sides at once, each with its own table, and nothing in the whole has… | — |

## InsideKernel.Water

[Open `papers/one-law-2026-12-17/formal/InsideKernel/Water.lean`](../papers/one-law-2026-12-17/formal/InsideKernel/Water.lean) · 111 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Reconstruction.only_the_ends_count`](../papers/one-law-2026-12-17/formal/InsideKernel/Water.lean#L31) | Only the two ends count. There is one worth of light, the same at the front and at the back, and what the water gains is the worth of what goes in less the worth of what comes out. So it rests exactly where the two ends are… | — |
| [`InsideKernel.Reconstruction.flush_tells`](../papers/one-law-2026-12-17/formal/InsideKernel/Water.lean#L41) | What a flush tells. Take a little away, and the gain changes by what the last cell before the far wall earns, less the pump. So the rate at which the water returns is the pump less what that last cell earns. | — |
| [`InsideKernel.Reconstruction.no_return_faster_than_the_pump`](../papers/one-law-2026-12-17/formal/InsideKernel/Water.lean#L52) | No return is faster than the pump. A cell never earns less than nothing, so the rate of return is never more than the pump. | — |
| [`InsideKernel.Reconstruction.edge_breaks_even`](../papers/one-law-2026-12-17/formal/InsideKernel/Water.lean#L60) | The edge is where the last cell just breaks even. Turn up the light until the water has only one reading left at which it could rest, the one at which it gains most. There the rate of return is nothing, and the last cell… | — |
| [`InsideKernel.Reconstruction.no_fall_faster_than_the_pump`](../papers/one-law-2026-12-17/formal/InsideKernel/Water.lean#L67) | No fall is faster than the pump. Cells leave only through the pump, and none earns less than nothing. Then what is left after a time t is at least what the pump alone would have left. Water that clears faster than this loses… | — |
| [`InsideKernel.Reconstruction.near_an_edge_one_number_is_enough`](../papers/one-law-2026-12-17/formal/InsideKernel/Water.lean#L89) | Near an edge one number is enough. A thing that was pushed a little has many ways back, each with a pace of its own. One of them is slow. All the others are at least as quick as g. Then there is a time after which what is left… | — |

## InsideKernel.Web

[Open `papers/one-law-2026-12-17/formal/InsideKernel/Web.lean`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean) · 835 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Reconstruction.Links.echo_id`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L41) | — | — |
| [`InsideKernel.Reconstruction.RecordWeb.rules`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L77) | Converse. The round trips of any web of quantum records obey the rules. | — |
| [`InsideKernel.Reconstruction.Base.joined_value`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L91) | — | — |
| [`InsideKernel.Reconstruction.corner_ext`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L96) | Rule 3 inside a corner need only be checked on single loops. | — |
| [`InsideKernel.Reconstruction.Links.Step.one_eq`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L131) | — | — |
| [`InsideKernel.Reconstruction.Links.Step.nil_mul`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L132) | — | — |
| [`InsideKernel.Reconstruction.Links.Step.stay_mul`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L133) | — | — |
| [`InsideKernel.Reconstruction.Links.Step.mul_nil`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L134) | — | — |
| [`InsideKernel.Reconstruction.Links.Step.mul_stay`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L135) | — | — |
| [`InsideKernel.Reconstruction.Links.Step.link_mul`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L137) | — | — |
| [`InsideKernel.Reconstruction.Links.Step.link_mul_ne`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L142) | — | — |
| [`InsideKernel.Reconstruction.Links.Step.star_link`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L199) | — | — |
| [`InsideKernel.Reconstruction.Links.Step.star_nil`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L200) | — | — |
| [`InsideKernel.Reconstruction.Links.Step.star_stay`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L201) | — | — |
| [`InsideKernel.Reconstruction.total_nil`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L218) | — | — |
| [`InsideKernel.Reconstruction.total_stay`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L219) | — | — |
| [`InsideKernel.Reconstruction.total_loop`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L220) | — | — |
| [`InsideKernel.Reconstruction.total_ne`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L221) | — | — |
| [`InsideKernel.Reconstruction.part_link`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L231) | — | — |
| [`InsideKernel.Reconstruction.part_link_ne`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L232) | — | — |
| [`InsideKernel.Reconstruction.part_stay`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L234) | — | — |
| [`InsideKernel.Reconstruction.part_stay_ne`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L235) | — | — |
| [`InsideKernel.Reconstruction.pair_some`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L243) | — | — |
| [`InsideKernel.Reconstruction.pair_left`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L246) | — | — |
| [`InsideKernel.Reconstruction.pair_right`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L248) | — | — |
| [`InsideKernel.Reconstruction.total_pair`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L255) | — | — |
| [`InsideKernel.Reconstruction.total_base`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L303) | — | — |
| [`InsideKernel.Reconstruction.total_whole`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L354) | — | — |
| [`InsideKernel.Reconstruction.joined_absorb`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L364) | — | — |
| [`InsideKernel.Reconstruction.total_bounded`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L384) | — | — |
| [`InsideKernel.Reconstruction.spot_rec`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L416) | — | — |
| [`InsideKernel.Reconstruction.spot_bounded`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L420) | — | — |
| [`InsideKernel.Reconstruction.spot_fits`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L429) | — | — |
| [`InsideKernel.Reconstruction.spot_apart`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L440) | — | — |
| [`InsideKernel.Reconstruction.spot_sum`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L449) | — | — |
| [`InsideKernel.Reconstruction.total_account`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L458) | The whole web obeys one account, with the capacities added up. | — |
| [`InsideKernel.Reconstruction.frame_full`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L485) | — | — |
| [`InsideKernel.Reconstruction.WebRules.quantum_finite`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L505) | The finite web. Values that obey the rules come from a web of quantum records. | — |
| [`InsideKernel.Reconstruction.side_by_side`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L526) | The separate records of all observers, laid side by side. | — |
| [`InsideKernel.Reconstruction.RecordWeb.whole`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L559) | A whole web seen as the records of a single onlooker. Used only inside proofs. | — |
| [`InsideKernel.Reconstruction.RecordWeb.unique_finite`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L618) | Uniqueness, finite web. Two webs of records with the same round-trip values differ only by a change of private frame for each observer. | — |
| [`InsideKernel.Reconstruction.compact_glue`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L650) | If every finite part of a problem about bounded matrices can be solved, so can the whole. | — |
| [`InsideKernel.Reconstruction.entry_bound`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L673) | No entry of a matrix exceeds what its echo reports. | — |
| [`InsideKernel.Reconstruction.RecordWeb.echo_value`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L688) | — | — |
| [`InsideKernel.Reconstruction.WebRules.sub`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L705) | — | — |
| [`InsideKernel.Reconstruction.WebRules.quantum`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L719) | Theorem 1 for a web of any number of observers, forward half. | — |
| [`InsideKernel.Reconstruction.web_rules_iff_quantum`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L783) | Theorem 1 for a web of any number of observers. The values of the round trips obey rules 1 to 3 exactly when they are the traces of a web of quantum records, with capacity n x at the observer x. | — |
| [`InsideKernel.Reconstruction.RecordWeb.unique`](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L793) | Uniqueness for a web of any number of observers. Two webs of records with the same round-trip values differ only by a change of private frame for each observer. | — |

## InsideKernel.WhyComplex

[Open `papers/one-law-2026-12-17/formal/InsideKernel/WhyComplex.lean`](../papers/one-law-2026-12-17/formal/InsideKernel/WhyComplex.lean) · 579 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Reconstruction.riesz_aux`](../papers/one-law-2026-12-17/formal/InsideKernel/WhyComplex.lean#L22) | — | — |
| [`InsideKernel.Reconstruction.Joint.zero`](../papers/one-law-2026-12-17/formal/InsideKernel/WhyComplex.lean#L71) | — | — |
| [`InsideKernel.Reconstruction.Joint.flip`](../papers/one-law-2026-12-17/formal/InsideKernel/WhyComplex.lean#L74) | — | — |
| [`InsideKernel.Reconstruction.Joint.symm`](../papers/one-law-2026-12-17/formal/InsideKernel/WhyComplex.lean#L84) | — | — |
| [`InsideKernel.Reconstruction.Joint.riesz`](../papers/one-law-2026-12-17/formal/InsideKernel/WhyComplex.lean#L91) | Every linear question about a part of C is asked by some member of that part. | — |
| [`InsideKernel.Reconstruction.Joint.mark`](../papers/one-law-2026-12-17/formal/InsideKernel/WhyComplex.lean#L98) | Whatever in B changes sign under the echo, and is seen from A, leaves a mark inside A. | — |
| [`InsideKernel.Reconstruction.Joint.directed`](../papers/one-law-2026-12-17/formal/InsideKernel/WhyComplex.lean#L124) | Direction is forced. If two records with non-commuting readings can be held together so that the whole equals its overlaps, each contains something central that the echo reverses. | — |
| [`InsideKernel.Reconstruction.Joint.complex`](../papers/one-law-2026-12-17/formal/InsideKernel/WhyComplex.lean#L215) | Complex numbers. An undivided record with non-commuting readings, held together with another such record so that the whole equals its overlaps, contains the imaginary unit. | — |
| [`InsideKernel.Reconstruction.Joint.shared`](../papers/one-law-2026-12-17/formal/InsideKernel/WhyComplex.lean#L275) | One shared unit. If every joint trip is made of local ones and the pair is undivided, the two records have the same imaginary unit, up to sign. | — |
| [`InsideKernel.Reconstruction.Joint.of_matrix`](../papers/one-law-2026-12-17/formal/InsideKernel/WhyComplex.lean#L318) | For records inside any web of trips, rule 1, the echo and rule 2 hold already. Only the three conditions on holding two records together are asked. | — |
| [`InsideKernel.Reconstruction.RealWeb.bounded_web`](../papers/one-law-2026-12-17/formal/InsideKernel/WhyComplex.lean#L360) | — | — |
| [`InsideKernel.Reconstruction.RealWeb.quantum`](../papers/one-law-2026-12-17/formal/InsideKernel/WhyComplex.lean#L389) | Real numbers are enough to get the quantum form. | — |
| [`InsideKernel.Reconstruction.left_mul_right`](../papers/one-law-2026-12-17/formal/InsideKernel/WhyComplex.lean#L433) | — | — |
| [`InsideKernel.Reconstruction.right_mul_left`](../papers/one-law-2026-12-17/formal/InsideKernel/WhyComplex.lean#L437) | — | — |
| [`InsideKernel.Reconstruction.reTrace_apply`](../papers/one-law-2026-12-17/formal/InsideKernel/WhyComplex.lean#L445) | — | — |
| [`InsideKernel.Reconstruction.overlap_pair`](../papers/one-law-2026-12-17/formal/InsideKernel/WhyComplex.lean#L447) | — | — |
| [`InsideKernel.Reconstruction.pair_joint`](../papers/one-law-2026-12-17/formal/InsideKernel/WhyComplex.lean#L474) | Two two-level quantum records meet every premise of Joint. | — |
| [`InsideKernel.Reconstruction.two_readings`](../papers/one-law-2026-12-17/formal/InsideKernel/WhyComplex.lean#L519) | — | — |
| [`InsideKernel.Reconstruction.left_inj`](../papers/one-law-2026-12-17/formal/InsideKernel/WhyComplex.lean#L527) | — | — |
| [`InsideKernel.Reconstruction.right_inj`](../papers/one-law-2026-12-17/formal/InsideKernel/WhyComplex.lean#L532) | — | — |
| [`InsideKernel.Reconstruction.pair_nonclassical`](../papers/one-law-2026-12-17/formal/InsideKernel/WhyComplex.lean#L537) | — | — |
| [`InsideKernel.Reconstruction.pair_undivided`](../papers/one-law-2026-12-17/formal/InsideKernel/WhyComplex.lean#L547) | — | — |
