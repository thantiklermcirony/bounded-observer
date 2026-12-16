# Lean proofs for the One Law and the Closed Kernel

810 named theorems, or 1,110 with the smaller steps inside their proofs, for [`THE_ONE_LAW.md`](../THE_ONE_LAW.md), for its long companion [`THE_CLOSED_KERNEL.md`](../THE_CLOSED_KERNEL.md), and for `PATTERNS.md`, `LEAPS.md`, `ONE_LOOP.md` and `WHAT_A_LOOP_LEAVES.md`, using the same Lean toolchain and Mathlib version as the public `bounded-observer` repository. There are no unproved gaps.

To check, from this folder:

```powershell
lake exe cache get
```

```powershell
lake build
```

```powershell
lake env lean Audit.lean
```

The last command lists the axioms behind each theorem. Only Lean's standard ones should appear: `propext`, `Classical.choice` and `Quot.sound`.

The line `allowNonModules` in `lakefile.toml` keeps Lake from repeating one notice about style a few million times. It changes nothing about the proofs.

To read, start with `InsideKernel/Skeleton.lean`. Then `Law.lean` (the law), `Twist.lean` (the cut), `Roads.lean` (the roads and the traps) and `Outside.lean` (what a view from outside would take). For gravity read `Balls.lean` (what small loops make of a ball), `Bets.lean` (what its bets come down to, and why $2\pi$), `Stage.lean` (the way back, and an example), `Empty.lean` (what is empty gives nothing, and why doubt sits on the edge), `Everyday.lean` (why the outside looks so natural, and what speed, own time and light are), and then the end of section 13 of `InsideKernel.lean`. For minds and stones read `Asking.lean`.

## What the main ones say

| Theorem | In words |
| --- | --- |
| `one_law_iff_quantum`, `one_law_for_a_web`, `one_law_everywhere` | **The one law.** No crowd of alike travellers ever comes back with less than nothing. That holds exactly for finite quantum records: for one observer, for a web of many, and for webs without end |
| `Law.start`, `Law.share_whole` | From that law alone: no loop has a starting point, and every share is a whole number |
| `two_are_enough`, `doubt_needs_a_cut` | If staying put counts as one, the law for two travellers already settles every question. So doubt belongs to parts |
| `only_one_chance_rule`, `chance_is_a_share` | Whoever is sure of a smallest record, with chances that never fall below zero and tell no difference that no loop can tell, not even between mixtures, must reckon by Born's rule |
| `the_whole` | The law, for crowds of every size: finite quantum records, unique up to names, with no start and no arrow. Whatever its echo undoes, done again and again, is a sum of pure turns, and it comes back, as closely as you like |
| `the_cut`, `the_part`, `the_clock` | Cut a whole so that neither side rules anything out. Then both sides are equally unsure. Each gets exactly one twist. Half of it is an arrow and half is a clock, and the two sides undo each other |
| `time_is_between` | Only the difference between the clocks of the two sides shows. The whole stands still. When its sides compare, each sees the other go |
| `every_part_is_cut_from_a_whole`, `the_way_back` | Every part is one side of a whole that obeys the law and in which one smallest record is held. If the part can do everything that fits into its room, and the whole is cut in two equal sides, this whole is the only one, up to names on the other side |
| `little_turns_quarrel`, `quarrel_meter` | Two questions of equal share that nearly agree are the same question, or it matters which is asked first. One number measures that |
| `quarrel_needs_endless_ways` | Where two questions quarrel, there are endlessly many things to do |
| `boosts_need_a_cut`, `no_boost_in_a_whole` | Exact relativity inside a finite whole makes steps along a ray of light leave just what staying put leaves, if small steps leave nearly that. It belongs at a cut |
| `steps_tell_turns`, `where_is_a_name` | Say how steps differ a little from place to place. There is exactly one way to carry directions along that keeps every interval and leaves no gap at any small loop. And if every place gets another name, moved by a little, no loop notices |
| `same_echo_time`, `same_room`, `drawn_by_helpers` | How the edge of a small ball changes with what small loops leave. Among balls with the same echo time: by one number, the same for everyone. Among balls with the same room: by Einstein's table as each mover sees it, by whatever rule the balls were drawn |
| `one_price` | That the rule of drawing does not matter, and that an account can be kept by echoes, ask for the same price of room |
| `only_one_clock_for_a_ball`, `weight_of_a_ball` | Only one clock takes light to light, treats all directions alike and stands still at both ends of the echo, if its pace at the edge is given. It reads the number that the edge pays |
| `half_a_round_swaps` | Follow the clock of a finite cut for half a round. What was done on this side has become the same thing, done on the other side |
| `inward_iff_two_pi`, `clock_stretches_steps`, `why_two_pi`, `rate_is_two_pi` | Take a cut made by a clock and a mirror that shows every step along a ray of light as its opposite. Let steps turn one way only, and let what is done on this side be enough to build everything. Then steps lead inward exactly if the clock keeps the pace $2\pi$. No circle goes in |
| `there_is_such_a_cut` | One traveller on a ray of light has such a cut, with steps that add and that do something |
| `moving_is_the_clock`, `how_hot_an_edge_is` | Take such a cut, with steps that lead inward. Whoever moves sees them stretched, and the clock of the cut does just that, at one of its times. Whoever stays at the distance $x$ from an edge has a clock that at first reads $2\pi x$ for each unit of the edge's clock. Read as a temperature, that is $1/(2\pi x)$ |
| `two_clocks_differ_by_a_step` | Take two such cuts a step apart, and let steps add. Let the clock of one run forward and the clock of the other back. What is left is a step along the same ray, and at first it grows by $2\pi$ times the way between the cuts in each unit of time |
| `road_of_the_ball`, `half_a_round_inverts` | The clock of a small ball runs along the Universal Hyperbolic Law, and half a round of it turns the ball inside out |
| `empty_gives_nothing`, `no_fixed_crowd_is_enough` | Take a part that rules nothing out and whose things do not all cost the same. Then these say the same: *nothing can be won from it, with however many alike copies*, *its own clock reads what its things cost, at some pace, or stands still*, *it is in heat balance* and *it is as unsure as its cost allows*. And no fixed number of copies is enough to find out by exchanges |
| `a_whole_gives_nothing_iff`, `one_cone_for_all` | If whoever goes straight on, at any speed below that of the fastest messages, can win nothing, then nothing is cheaper than what is empty, and all messages without mass keep one speed |
| `one_pace_for_all`, `the_edge_pays` | If whoever stays at an edge can win nothing, the edge's own clock is the motion that carries them along, at some pace. It is the same pace for any two who have nothing to do with each other, if nothing can be won from both together. Weigh the inside and the edge of a ball each for itself, and let whoever stays in it win no room. Change the ball a little, at the same room. Then what the clock inside reads more, the clock of the edge reads less |
| `doubt_sits_on_the_edge`, `one_ruler_on_an_edge` | Let the doubt about a stretch be a number, never below nothing and the same for everyone who moves. Let two stretches that overlap make at least as unsure as what they have in common and what they span, taken together. Then the doubt does not depend on how long the stretch is. And take an edge with just one move along it from any place to any other. If doubt and echoes both add there, give every bounded piece a finite number and do not notice when a piece is moved, doubt counts what echoes count, up to one number |
| `little_adds`, `half_each_way_leaves_a_quarter` | If small loops leave little, what they leave adds up, near enough. If neighbours leave nearly the same, half the steps each way leave nearly a quarter |
| `small_cut_without_a_list` | Two observers each choose a direction. Only two numbers pass between them, and yet no list of answers written down beforehand gives how often they agree |
| `written_down_is_a_list`, `nobody_can_tell_the_order` | Whatever has left a mark elsewhere, each mark in a place of its own, can be asked in any order, and no loop can tell in which |
| `told_elsewhere_missing_here`, `many_marks_leave_nothing` | The better one can guess elsewhere in which way a thing was, the less of both ways together can be seen here. And if marks go on being left, each taking at least some fixed share, nothing of it remains |
| `speed_is_evidence`, `moving_clocks_go_slow`, `own_time_is_shared` | The table of a step has two weights. Its speed is the evidence that they give, read as difference over sum. Its own time is the root of their product, and it is what the two sides of a whole share, up to a factor of two |
| `light_is_sure`, `someone_goes_along_iff` | A step that goes nowhere back in time has no time of its own exactly if it is one smallest record and nothing besides. And one can go along with a thing exactly if it has time of its own |
| `a_full_turn_leaves_a_sign` | After one full turn every step is back, but a smallest record has become its own negative |
| `clocks_read_one_table` | Let the clocks of small balls read what steps cost, counted through small faces. Let costs add as steps do and grow in proportion to the face, let small changes change little, and let no small box make more than its room is worth. Then all that they read fits one symmetric table, and only one |
| `empty_iff_balance` | *Empty means as unsure as the room allows* and *the account balances* say the same |
| `two_rulers_agree_iff` | Someone inside has two rulers, a count of doubt and echoes. In a whole they agree about every region exactly if sharing adds and links are of one kind |
| `at_rest_iff` | At a place two rulers can agree, and empty balls can be as unsure as their room allows, for everyone, exactly if Einstein's equation holds there |
| `rulers_agree_iff` | The same, with a balanced account in place of empty balls |
| `gravity_from_steps`, `what_goes_in_comes_out` | *If* this is so at every place, Einstein's equation holds at every place, and what goes into a small box comes out. What else is put in is how steps differ a little, beside a world at rest with four counts to name each place. No smooth space is put in |
| `gravity_from_two_rulers` | At one place: *if* echoes and clocks fit one table each, two rulers agree and the account balances, all for everyone, then the two tables are one, up to a number. The proof does not ask what the table of echoes is made of |
| `gravity_from_the_cut` | The same with a smooth space put in first: *if* four premises about the cut hold, Einstein's equation holds |
| `one_clock_iff_strangers` | A pair and one side of it keep one clock exactly if the two sides share nothing |
| `flat_is_never_shown`, `flat_road_is_an_edge` | No finite list of checks can show that steps simply add. One check can refute it. And a flat road is the edge between those that settle and those that go round |
| `endless_room_is_never_shown` | Whatever one traveller with finitely many kinds of step leaves in endless room, on trips up to any given length, some finite record leaves as well |
| `sharing_adds_iff_edge` | In a whole, doubt sits on an edge, and can be counted there link by link, exactly if what parts share adds up. It takes no space to have an edge |
| `wall_clock_iff_balance` | The inner clock of a part keeps step with a clock on the wall exactly if the part is in heat balance |
| `law_by_counting` | The law needs no endlessly fine numbers. Lists and four marks say the same |
| `paradox_names_an_extra` | No contradiction follows from the rules alone. If one turns up, something was added, and in each world that the rules allow some part of it is false |
| `one_answer_says_nothing`, `two_say_same_or_different`, `without_a_ruler_more_or_less` | If nothing puts names on the answers, one answer says nothing, and two say only *same* or *different*. Without a ruler two readings say *less*, *as much* or *more* |
| `no_whole_of_the_law_finds_out`, `a_whole_cannot_find_out` | Let the law hold, and let each answer always do one and the same thing, which its echo undoes. Then no question tells, for rows of every length and with a fixed margin, whether two answers differed. In a finite machine whose steps can all be undone, no verdict does |
| `finder_finds`, `finder_needs`, `finder_is_one`, `finder_is_the_thing` | The smallest thing that finds out needs a state for every answer, one for the start and one for the verdict. There is only one, up to names, and what it keeps of a row is what that row is |
| `storey_needs`, `storey_is_enough`, `there_is_a_last_looker` | Compare, compare the comparisons, and so on. With two possible answers, each storey doubles the room, no more and no less. So in finite room there is a last one who looks |
| `tower_rests_on_twos`, `a_waltz_never_rests` | With two kinds of tones, some storey is never surprised exactly if the row repeats after 1, 2, 4, 8, … steps |
| `who_keeps_nothing_gathers_nowhere`, `nobody_beats_the_mean_from_everywhere`, `whoever_forgets_nothing_runs_out` | Let every move be one that can be undone. Whoever can only turn round or go on, and goes only by what is here now, finds no more than the mean from some start. So does whoever has finite room and never forgets anything. Where the mean does not feed, both run out from some start |
| `only_looking_back_gets_there`, `exchange_their_notes`, `who_does_not_look_does_not_care` | One ring of four places. Eight habits ask only whether the last helping was better, as good or worse than this one. Exactly two of them stay within a step of the best place, from every start and from the second step on. They turn round when it was better before and go on when it is better now. Two with such a habit, at the same place with the same small store and going opposite ways, can go on for ever with their own notes and run out with the other's. Who never looks at the note does not care |
| `its_edge_is_not_up_to_us`, `still_the_same_ship`, `no_edge_iff_nothing_matters` | Among finitely many marks there is one largest lot, and only one, that can be taken from any alike without making a difference |
| `balance_iff_notes_tell_both_ways`, `notes_tell_both_ways_iff_every_loop`, `in_balance_no_verdict` | Every note tells as much of tomorrow as of yesterday exactly in balance. Where every jump is possible, there is a balance exactly if no loop of three runs more one way round. In balance no verdict that stands is ever reached |
| `no_trial_shows_a_stone`, `every_row_fits_a_closed_world`, `chances_can_be_told` | However long a trial, something in there may give its first sign later. Every row of answers fits a closed world. And a chance can be told and stay true, even to someone contrary, if their own chance follows the told one without jumps |
| `nothing_is_lawful`, `worlds_side_by_side` | The law does not say why there is anything, or how many worlds there are |
| `every_road`, `same_road_iff`, `every_trajectory` | Let a step lose nothing. Then one number decides what kind of road two things take, up to size, and with more things there are only arrows, turns and steps |
| `flat_sheet` | Where exchanging twice is not nothing, count larger and larger crowds by Jones's rule, until a count is zero. If none falls below zero, the share that one exchange leaves, turned over, is 4 or more, or it is $4\cos^2(\pi/n)$ for $n=3,4,5,\dots$ |
| `three_fates` | A statement is true in all permitted worlds, false in all, or differs between them |
| `ending_unique` | What the rules settle is one definite body of statements |
| `RealWeb.quantum` | With real values and real weights, the rules still give the quantum form |
| `Joint.complex` | Hold two records together, each with non-commuting readings, so that neither disturbs the other and the whole equals its overlaps. If the first is undivided, it must contain the imaginary unit |
| `Held.joint` | If the first record is undivided, independence of the two follows and is not assumed |
| `Held.tensor_rule` | Two such undivided records form the tensor product over the complex numbers |
| `HeldAll.tensor_rule` | Any finite number of such records, two or more, form the tensor product over the complex numbers |
| `held_all_exists` | The conditions can be met for every number of records |
| `pair_joint` | Two two-level quantum records can be held like this |
| `bounded_web_iff_quantum` | The same as `web_rules_iff_quantum` below, with no capacity assumed: each observer need only be bounded somewhere |
| `capacity_whole`, `capacity_exact` | That bound makes the capacity, which is the value of staying put, a whole number, and no bound below it would do |
| `web_rules_iff_quantum` | For any number of observers, round trips obey rules 1 to 3 exactly when every link is a complex matrix between the records it joins, with the echo as conjugate transpose and the value as the trace |
| `two_rules_iff_quantum` | Rule 3 is not needed if rule 2 is asked of any number of alike travellers at once. Whole-number size follows too |
| `meter_reads_size` | One trip that can be undone, repeated, reads the size of the record |
| `overlap_table_zero` | For a record of size $n$, a table of $n^2+1$ preparations against $n^2+1$ readings has determinant zero |
| `secret_of_readings`, `secret_of_preparations` | A hidden setting known to one half only leaves that determinant at zero |
| `shared_secret_shows` | One hidden coin that both halves read can make it differ from zero |
| `secret_size` | If both halves know it and it has $m$ values, tables of size $mn^2+1$ still vanish |
| `curve_iff` | For a curve over $q$ elements, rule 2 holds exactly when every root has size $\sqrt q$. Weil's link from counts to roots is not formalised |
| `two_answers_no_direction`, `three_answers_direction` | Between two questions with two answers each, a loop through four answers shows no direction. With three answers each it can |
| `always_wrong_somewhere`, `second_look` | An observer with fewer states than the world is wrong about some world, whatever rule it judges by. Another record can tell any confused pair apart |
| `no_full_self_portrait` | No observer with finitely many states can record its own state together with anything else that varies |
| `full_is_edge` | The signed sum over all loops of a system vanishes exactly when some push is never answered |
| `no_edge_without_a_feeding_loop`, `one_rest_without_a_feeding_loop` | If every part fades by itself and no loop feeds itself, every push is answered. If also each part pushes each other part in one fixed direction, there is at most one state of rest |
| `same_answers_balance`, `order_or_memory` | For two yes-or-no questions put to one quantum record, the total chance of equal answers does not depend on the order. If its answers always survive the next question, the order cannot matter |
| `closes_iff_scale` | Steps fit one scale exactly when every triangle closes |
| `every_size_allowed` | The rules allow a world of every size |
| `one_view`, `world_corrects`, `echo_keeps`, `agreement_keeps_the_average` | When comparing leads every view to one place, and when it leads nowhere |
| `outside_is_inside`, `count_from_outside`, `edge_is_root` | A loop through a record has one polynomial, whether it is counted from outside or from inside. It stops at the size of the record, if the loop uses every part of it, and has a root at the edge |
| `least_record`, `same_table_same_record`, `same_steps_same_loops` | What is seen from outside fixes the smallest record that explains it, and every loop inside, up to names |
| `only_sign_rule`, `odds_of_the_rule` | Rule 3 has no rivals. Of all choices of signs, two give zero on every quantum record of size $n$, and they are one rule |
| `illusion_exists`, `clean_share` | If some answer always comes, a record shown more things than it has numbers must have an illusion. If none is seen, some share of the runs used something larger |
| `trace_means_memory`, `chosen_past_from_counts` | Let a fair lot choose the run before. If plain counts differ between two choices, the past acts, whatever is hidden. Two such choices also tell what would be seen after a sure 0, if what is hidden does not change how the run before ends |
| `sorting_misleads` | Picking out runs by what happened to come before can mislead. In one example the past does nothing, yet all runs after a 0 show one answer, while after a chosen 0 only half would |
| `closed_iff`, `diary_misses`, `diary_is_regions` | A memory that keeps an endless diary of its checks learns exactly which of them belong together. Of all diaries of $K$ rounds, one in $2^K$ misses a link that leads out of a given set of checks |
| `left_is_a_loop`, `kept_unless_it_goes_round` | What it cannot learn is a loop, which does no harm if every repair stays inside the regions and no region goes all the way round |
| `RecordWeb.unique` | The matrices of `web_rules_iff_quantum` are unique up to one private frame for each observer |
| `joined_eq_signedSum` | The step-by-step form of rule 3 equals the usual signed sum over all ways of joining, for any values |
| `rules_iff_quantum` | One observer's round trips obey rules 1 to 3 exactly when they are $n\times n$ quantum records, with the echo as conjugate transpose and the value as the trace |
| `QuantumWeb.unique` | Those records are unique up to the observer's private frame |
| `capacity_rule` | Any $n+1$ trips through a capacity-$`n`$ record obey rule 3 |
| `whole_number_weight` | A weight that obeys the capacity rule is a whole number |
| `moving_observers_obey_the_rules` | Everything that a web of moving observers carries home is a trip in a web that obeys rules 1 to 3, with the smallest record at every place |
| `ObserverWeb.there_and_back` | Observers of the smallest record find light cones and echoes, and what comes home obeys rules 1 to 3 |
| `ObserverWeb.line_moves` | Such webs exist with observers in relative motion |
| `einstein_of_one_account` | With a smooth space, the textbook formulas for a small ball and the $2\pi$ put in first: *if* every observer finds content paid for in edge, Einstein's equation holds |
| `the_circle` | What loops say fixes the world, up to private frames. Whatever rules 1 to 3 let them say is a world. In each of these worlds a loop whose value is not zero, set against its echo, leaves a turn and nothing else |
| `same_world_iff_same_loops`, `clock_worlds` | Two worlds are the same exactly when their loops say the same. Two clocks are the same world exactly when they turn by the same amount, one way or the other |
| `what_a_loop_leaves` | If each link multiplies by a number other than zero, what a loop leaves over is one number. Its size adds up evidence, its angle adds up turns, and one law reads both |
| `outside_view_iff` | No loop leaves anything over exactly when everything has a place on one map |
| `no_arrow_in_the_whole`, `whole_leaves_a_turn` | In a web that obeys the rules, a loop and its echo have the same size, so a closed whole can leave only a turn |
| `part_twist`, `no_start_iff_unsure` | For a part that rules nothing out, rule 1 holds up to one fixed twist. For any part, it holds as it stands only if the part is completely unsure |
| `mobius_leaves_half_a_turn` | A ring of signs that multiply to minus leaves half a turn and no arrow, and nothing after two rounds |
| `uhl_adds`, `sih_adds`, `one_stone_both_laws` | The plus law and the minus law are one law with two signs. One stone thrown straight up follows both, if the air holds it back by the square of its speed |
| `floating` | Six statements about a table and a small record. Each proves the other five |
| `finite_now` | If only $n$ numbers cross from before to after, counted by a sum of products, happenings act on them as matrices. The converse holds too |
| `WebRules.cut`, `diary_cut`, `gravity_cut` | How much crosses a cut. Between two observers of a web: at most the product of their capacities. In a diary of checks: the number of checks less the number of regions. Between all motions and the content at a place: ten numbers |
| `four_shadows`, `what_four_shadows_say` | Let a thing carry two numbers, mix them with the same weights at every step, and show only their ratio. Four readings in a row, if they keep changing, give one number. No unit and no scale can change it, nor any lens that only mixes the two once more. It says whether the step keeps some direction or only turns, unless the step mirrors |
| `one_number_iff_loops_close`, `currency_unique` | When what is handed on goes by one number: exactly when every small loop of handovers that end alike closes. The number can be added, and it is fixed up to its zero and its unit, that is, up to an additive map. The theorem assumes that every result can be reached from each side in exactly one way. It gives something that adds (a commutative group). That it lies on a line takes an order without gaps, and that is not proved here |
| `uhl_has_one_currency` | Any continuous measure that adds when steps are put together by the plus law is $\mathrm{artanh}$ in some unit |
| `worth_keeps_four`, `forecast_from_the_safe_side` | Four readings do not depend on that currency, if it is of the simplest kind. A forecast of an edge from the safe side does: if crowding lowers the worth of each one but never of the whole population, it comes too late |
| `edge_is_no_wall` | Let the rate of return to rest sink as the square root of how much is left before an edge, and the turning beyond it grow in the same way. The rate comes to a wall there. The number from four readings goes straight through |
| `near_an_edge_one_number_is_enough` | Near an edge one way back gets slow. If all the others stay quick, they are as good as over before the slow one has moved much |
| `no_return_faster_than_the_pump`, `no_fall_faster_than_the_pump` | Two bounds for a well-mixed crowd in pumped water, held back only by the light it shares. Living water broke both (`patterns/CYANO.md`), so what was read there was not such a crowd alone |
| `balance_iff_every_loop`, `steps_hide_what_loops_show`, `loops_iff_readings` | An arrow lives in loops. Steps can hide it, and some reading always shows it |

## What they do not say

- That our universe is one of these worlds. No proof can.
- Which links nature has. In `web_rules_iff_quantum` the observers and links are given.
- Anything about rule 4 in `web_rules_iff_quantum`. It uses rules 1 to 3, so classical records satisfy it too.
- That nature supplies the rest of every part. `the_way_back` says that the mathematics does.
- Anything in support of the premises about gravity. We assume that there is one light for all, that nothing can be won from what is empty, and that near enough every place is almost empty, with four counts to name the places nearby. From the work of others we take that the clock of a small ball reads what its steps cost, that its inside and its edge can be weighed each for itself, and that doubt sits on an edge which has an area. And everything in `Balls.lean` is told to first order, beside a world at rest. The names of places there say which step leads where, and nothing of how far it is.
- What a mind is. The theorems in `Asking.lean` speak of machines, walkers and notes. That a mind is what lasts by comparing is a bet, and the word is ours.
- That the theorems about gravity fit together as the paper tells it. Each of them is checked, their joints are not. `THE_ONE_LAW.md`, section 9, says which joints to look at first.
- That every cut of an endless whole has a clock like that of `inward_iff_two_pi`. This is the theorem of Tomita and Takesaki, and it is taken as part of what a cut is. Here it is proved for finite cuts (`half_a_round_swaps`) and shown in one endless example (`there_is_such_a_cut`).
- That steps can be had from clocks alone (Wiesbrock, with Araki and Zsidó). Only the other direction is here (`two_clocks_differ_by_a_step`).
- In `capacity_rule` itself, that the inner sum equals a product of traces over cycles. `side_trace` proves that, with each cycle read the other way round. `capacity_rule_is_rule_three` gives the trace form for records of any size, and `capacity_rule_two` writes it out for two-level records.

A machine check confirms the proofs. Whether the Lean statements say what the manuscript means still needs a human reader. [`REVIEWER_GUIDE.md`](../REVIEWER_GUIDE.md) says where to look.
