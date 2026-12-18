# From inside

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../papers/from-inside-2026-12-17/formal/) · [Workflow](../.github/workflows/from-inside.yml)

FromInside imports InsideKernel. Its workflow checks the public list, audits axioms and replays the library.

[The forest](../papers/from-inside-2026-12-17/THE_FOREST.md) · [Open questions](../papers/from-inside-2026-12-17/WHAT_IS_LEFT.md)

| Module | Purpose | Named results |
| --- | --- | ---: |
| [Audit](#audit) | Axiom report for the public declarations | 0 |
| [FromInside](#frominside) | From inside | 0 |
| [FromInside.AllRound](#frominsideallround) | A body with three ways across | 32 |
| [FromInside.Almost](#frominsidealmost) | Almost every web hides nothing | 17 |
| [FromInside.AnyShape](#frominsideanyshape) | A space of any shape | 38 |
| [FromInside.Arrow](#frominsidearrow) | The arrow in one question | 6 |
| [FromInside.Closed](#frominsideclosed) | What was still open | 38 |
| [FromInside.FromAfar](#frominsidefromafar) | From afar | 32 |
| [FromInside.FromTheLaw](#frominsidefromthelaw) | Gravity in a lawful web | 90 |
| [FromInside.Larger](#frominsidelarger) | A ball within a larger web | 26 |
| [FromInside.LightEdge](#frominsidelightedge) | Gravity weighs what drives the steps | 28 |
| [FromInside.Meetings](#frominsidemeetings) | A web of meetings | 18 |
| [FromInside.Mirrors](#frominsidemirrors) | Every road is two mirrors | 19 |
| [FromInside.Moment](#frominsidemoment) | A moment has an edge | 15 |
| [FromInside.MyLine](#frominsidemyline) | What can be asked on my own line | 12 |
| [FromInside.Nested](#frominsidenested) | One edge within another | 20 |
| [FromInside.NoOutside](#frominsidenooutside) | No outside | 4 |
| [FromInside.NoTick](#frominsidenotick) | No tick and no shape | 106 |
| [FromInside.OneMore](#frominsideonemore) | How a web grows by one meeting | 35 |
| [FromInside.OwnTime](#frominsideowntime) | How far and how long | 35 |
| [FromInside.Pairs](#frominsidepairs) | What the other pairs say | 21 |
| [FromInside.SeeingAlike](#frominsideseeingalike) | Do you see me as I see you? | 38 |
| [FromInside.TwoBodies](#frominsidetwobodies) | How two bodies act on each other | 52 |

## Audit

[Open `papers/from-inside-2026-12-17/formal/Audit.lean`](../papers/from-inside-2026-12-17/formal/Audit.lean) · 687 lines

This source has no named theorem or lemma declarations.

## FromInside

[Open `papers/from-inside-2026-12-17/formal/FromInside.lean`](../papers/from-inside-2026-12-17/formal/FromInside.lean) · 28 lines

This source has no named theorem or lemma declarations.

## FromInside.AllRound

[Open `papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean) · 494 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.AllRound.goes_twice`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L25) | — | — |
| [`InsideKernel.AllRound.goes_nowhere`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L33) | — | — |
| [`InsideKernel.AllRound.goes_past`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L35) | — | — |
| [`InsideKernel.AllRound.a_tick_is_one_turn`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L55) | A tick is a turn by one amount, however many ways there are. | — |
| [`InsideKernel.AllRound.how_a_wave_turns`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L84) | How its wave turns. If a wave comes back as itself after a tick, turned by w, then cos w is the product of all the cosines. Nobody sees in it which of them belong to a way across, and which to the turn at rest. | — |
| [`InsideKernel.AllRound.there_is_such_a_wave`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L110) | And there is such a wave, turning the one way or the other. | — |
| [`InsideKernel.AllRound.ways_twice`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L139) | — | — |
| [`InsideKernel.AllRound.ways_apart`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L142) | — | — |
| [`InsideKernel.AllRound.no_room_for_rest`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L146) | A smallest record has no room for a turn at rest. Its three ways use up all it has: nothing but nothing goes apart from all three. So what is a smallest record and no more is always on its way, like light. | — |
| [`InsideKernel.AllRound.two_halves_have_room`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L172) | Two halves have room for it. | — |
| [`InsideKernel.AllRound.one_add_tan_sq`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L192) | — | — |
| [`InsideKernel.AllRound.cross_is_small`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L196) | A product of such factors is more than the sum, and not by much. | — |
| [`InsideKernel.AllRound.near_tan`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L214) | — | — |
| [`InsideKernel.AllRound.Gentle.cos_pos`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L250) | — | — |
| [`InsideKernel.AllRound.Gentle.cos_turn`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L253) | — | — |
| [`InsideKernel.AllRound.Gentle.tan_turn`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L260) | — | — |
| [`InsideKernel.AllRound.Gentle.left_over`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L266) | What is left over when all the single turns are taken away. | — |
| [`InsideKernel.AllRound.Gentle.turn_is`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L284) | — | — |
| [`InsideKernel.AllRound.one_turn_more`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L302) | — | — |
| [`InsideKernel.AllRound.speed_along_a_way`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L322) | The speed along a way is how the turn in a tick changes with the turn from door to door along it. | — |
| [`InsideKernel.AllRound.Gentle.speeds`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L331) | — | — |
| [`InsideKernel.AllRound.never_as_fast_as_light`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L335) | No body goes as fast as light, whichever way it goes. | — |
| [`InsideKernel.AllRound.light_goes_nearly_alike`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L341) | Light goes nearly alike in all directions, though the web has corners. What turns not at all at rest goes never faster than one door in a tick, and slower only by the square of what it turns in a tick. | [inside-light-round](claims.md#inside-light-round) |
| [`InsideKernel.AllRound.its_own_clock_goes_slow_all_round`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L351) | Its own clock goes slow as Einstein says, whichever way it goes. Along its way its wave turns by w less all that it turns from door to door. At rest it turns by m. The two differ by the factor √(1 - v ^ 2), up to twice the… | — |
| [`InsideKernel.AllRound.one_way_across`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L397) | — | — |
| [`InsideKernel.AllRound.the_turn_of_a_body`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L400) | What a body does in a tick turns its wave by just this much. | — |
| [`InsideKernel.AllRound.moment_size`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L409) | — | — |
| [`InsideKernel.AllRound.a_moment_is_a_step`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L412) | — | — |
| [`InsideKernel.AllRound.a_body_keeps_its_own_time`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L435) | A body with three ways across keeps its own time. Its wave is there. What it counts along its way is m times its own time, the root of the size of its moment, up to 2 \* T \* tan w ^ 3. And how much light lets happen between the… | [inside-own-time](claims.md#inside-own-time) |
| [`InsideKernel.AllRound.how_unlike`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L445) | How unlike two see each other. Let the units of two bodies be any moments at all. Then what is the cth moment for the one is the c \* rth for the other, where r is how much larger the one unit is than the other, in squares of… | — |
| [`InsideKernel.AllRound.two_bodies_nearly_alike`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L452) | Two bodies of one kind see each other alike, nearly. They go anyhow, with three ways across. Each takes as its unit the moment when its own wave has turned by as much as the other's has in the other's unit. Then news takes c… | — |
| [`InsideKernel.AllRound.twins_do_not_refute_a_tick`](../papers/from-inside-2026-12-17/formal/FromInside/AllRound.lean#L467) | Whoever goes comes home younger by their wave, though one tick is shared by all. Here the web is an even row, and everybody meets as many records as the wall clock shows. Along its way the wave of whoever goes turns by less in… | — |

## FromInside.Almost

[Open `papers/from-inside-2026-12-17/formal/FromInside/Almost.lean`](../papers/from-inside-2026-12-17/formal/FromInside/Almost.lean) · 290 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Almost.turn_cons`](../papers/from-inside-2026-12-17/formal/FromInside/Almost.lean#L25) | — | — |
| [`InsideKernel.Almost.asked_is_words`](../papers/from-inside-2026-12-17/formal/FromInside/Almost.lean#L67) | What can be asked is what words of questions add up to. | — |
| [`InsideKernel.Almost.names`](../papers/from-inside-2026-12-17/formal/FromInside/Almost.lean#L72) | A ball has as many numbers as it needs to name whatever is in it. | — |
| [`InsideKernel.Almost.a_number_says_so`](../papers/from-inside-2026-12-17/formal/FromInside/Almost.lean#L81) | If some words fill the ball, then as many of them as the ball has names do, and a single number says so. | — |
| [`InsideKernel.Almost.and_back`](../papers/from-inside-2026-12-17/formal/FromInside/Almost.lean#L95) | — | — |
| [`InsideKernel.Almost.turn_smooth`](../papers/from-inside-2026-12-17/formal/FromInside/Almost.lean#L112) | — | — |
| [`InsideKernel.Almost.turns_smooth`](../papers/from-inside-2026-12-17/formal/FromInside/Almost.lean#L125) | — | — |
| [`InsideKernel.Almost.word_smooth`](../papers/from-inside-2026-12-17/formal/FromInside/Almost.lean#L131) | — | — |
| [`InsideKernel.Almost.number_smooth`](../papers/from-inside-2026-12-17/formal/FromInside/Almost.lean#L136) | — | — |
| [`InsideKernel.Almost.a_road`](../papers/from-inside-2026-12-17/formal/FromInside/Almost.lean#L149) | There is a road from standing still to any turning. | — |
| [`InsideKernel.Almost.fills_iff`](../papers/from-inside-2026-12-17/formal/FromInside/Almost.lean#L184) | My questions fill the ball exactly if one of these numbers is not zero. | — |
| [`InsideKernel.Almost.near_it`](../papers/from-inside-2026-12-17/formal/FromInside/Almost.lean#L196) | Near it, all the same. If I can ask everything in the ball in one web, then so I can in every web whose links are nearly the same. | — |
| [`InsideKernel.Almost.almost_every`](../papers/from-inside-2026-12-17/formal/FromInside/Almost.lean#L208) | Almost every web. If for one choice of the links I can ask everything in the ball, then webs in which I can lie as near as you like to every choice of the links. | — |
| [`InsideKernel.Almost.ask_range`](../papers/from-inside-2026-12-17/formal/FromInside/Almost.lean#L264) | — | — |
| [`InsideKernel.Almost.ask_smooth`](../papers/from-inside-2026-12-17/formal/FromInside/Almost.lean#L280) | — | — |
| [`InsideKernel.Almost.near_it_all_the_same`](../papers/from-inside-2026-12-17/formal/FromInside/Almost.lean#L283) | Near it, all the same. If I can ask everything in one web, then so I can in every web whose links are nearly the same. | — |
| [`InsideKernel.Almost.almost_every_web`](../papers/from-inside-2026-12-17/formal/FromInside/Almost.lean#L287) | If for one choice of the links I can ask everything, then webs in which I can lie as near as you like to every choice of the links. | — |

## FromInside.AnyShape

[Open `papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean) · 735 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.AnyShape.mix_not_zero`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L34) | — | — |
| [`InsideKernel.AnyShape.mix_mem`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L41) | — | — |
| [`InsideKernel.AnyShape.phases`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L59) | There are as many phases as you like. | — |
| [`InsideKernel.AnyShape.about_the_rest`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L70) | What leaves one record alone is about the rest. | — |
| [`InsideKernel.AnyShape.two_looks_pair`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L104) | Two looks are enough. There is something that can happen between one record and all the rest, such that the one record, looked at before it and after it, gives away everything about all of them. | — |
| [`InsideKernel.AnyShape.two_looks`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L182) | The same for one record among any number of records. | — |
| [`InsideKernel.AnyShape.all_at_once`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L213) | What is almost everywhere so for each of a few questions is almost everywhere so for all of them at once. | — |
| [`InsideKernel.AnyShape.two_looks_at_any_door`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L224) | One thing for all doors. There is something that can happen at a place such that each single record there, looked at before and after, gives away everything. | — |
| [`InsideKernel.AnyShape.atPlace_site`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L318) | — | — |
| [`InsideKernel.AnyShape.has_the_place`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L330) | If some questions make up all that can be asked at a place, then whoever has them has the place. | — |
| [`InsideKernel.AnyShape.single_questions_are_all`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L334) | — | — |
| [`InsideKernel.AnyShape.here_or_elsewhere`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L343) | What happens at a place is about this place, and leaves all others alone. | — |
| [`InsideKernel.AnyShape.places_stay`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L352) | So what happens at the places does not lead out of them. | — |
| [`InsideKernel.AnyShape.only_what_happens_there`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L365) | Of all that happens in a tick, a question about one place meets only what happens there. | — |
| [`InsideKernel.AnyShape.near_mono`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L398) | — | — |
| [`InsideKernel.AnyShape.through_a_door`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L403) | — | — |
| [`InsideKernel.AnyShape.doors_twice`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L412) | — | — |
| [`InsideKernel.AnyShape.aft_fore`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L417) | — | — |
| [`InsideKernel.AnyShape.tick_undoes`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L421) | — | — |
| [`InsideKernel.AnyShape.fore_aft`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L425) | — | — |
| [`InsideKernel.AnyShape.put_smooth`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L438) | — | — |
| [`InsideKernel.AnyShape.put_range`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L453) | — | — |
| [`InsideKernel.AnyShape.one_tick_one_door`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L480) | In one tick, forth or back, whatever happens at the places, what is asked goes through one door and no further. | — |
| [`InsideKernel.AnyShape.my_questions_never_leave`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L489) | My questions never leave the ball, whatever the shape of the space and whatever happens in it. | — |
| [`InsideKernel.AnyShape.one_law_that_tells_all`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L503) | There is one law that tells all. If one and the same thing happens at each place and at each tick, and it is the right one, then I can ask on my own line all that is in the ball: in each shape, at each place, and however long… | — |
| [`InsideKernel.AnyShape.in_almost_every_space`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L553) | In almost every web, whatever the shape of the space, my own line asks the whole ball and nothing else. The webs in which it is so lie all round each of them, and as near as you like to every web. | — |
| [`InsideKernel.AnyShape.for_almost_every_law`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L559) | One law is enough. Let one and the same thing happen at each place and at each tick. For almost everything that this may be, whoever is at any place can ask on their own line all that is in the ball round them, and nothing else. | [inside-far](claims.md#inside-far) |
| [`InsideKernel.AnyShape.the_outside_is_for_others`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L578) | So only the outside is left for others, whatever the shape. | — |
| [`InsideKernel.AnyShape.the_ball_of_a_moment`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L584) | The ball of a moment. Let a note last from the tick -h to the tick h and no longer. A place belongs to the ball exactly if an echo from it, sent and heard at ticks equally far from the middle, goes out and is back within the… | — |
| [`InsideKernel.AnyShape.near_trans`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L596) | — | — |
| [`InsideKernel.AnyShape.near_split`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L602) | — | — |
| [`InsideKernel.AnyShape.near_symm`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L612) | As near as you are to me, I am to you. | — |
| [`InsideKernel.AnyShape.far_away_is_left_alone`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L623) | Who is far away leaves me alone. If the balls of our notes have no place in common, then nothing that you ask disturbs anything that I ask, whatever happens in the web. | — |
| [`InsideKernel.AnyShape.how_far_you_are`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L632) | How far you are is how long it takes until we disturb each other. Let both of us fill our balls, as it is for almost every law (for\_almost\_every\_law), and let our notes have the same middle. Mine goes h ticks to each side and… | [inside-far](claims.md#inside-far) |
| [`InsideKernel.AnyShape.it_goes_its_way`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L670) | — | — |
| [`InsideKernel.AnyShape.only_what_comes_by`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L681) | If all only pass by, I learn of what comes by, and of nothing else. | — |
| [`InsideKernel.AnyShape.few_come_by`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L699) | At each tick no more can come by than I have doors. | — |
| [`InsideKernel.AnyShape.passing_by_is_enough_only_in_a_row`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L715) | Passing by is enough only where space is as thin as a row. Within a note of 2h + 1 ticks, a row has 2h + 1 places. As soon as the ball of the note has more places than that, something in it stays hidden from me if all only… | — |

## FromInside.Arrow

[Open `papers/from-inside-2026-12-17/formal/FromInside/Arrow.lean`](../papers/from-inside-2026-12-17/formal/FromInside/Arrow.lean) · 144 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Arrow.even_pow`](../papers/from-inside-2026-12-17/formal/FromInside/Arrow.lean#L18) | — | — |
| [`InsideKernel.Arrow.kept_even`](../papers/from-inside-2026-12-17/formal/FromInside/Arrow.lean#L32) | — | — |
| [`InsideKernel.Arrow.even_mirror`](../papers/from-inside-2026-12-17/formal/FromInside/Arrow.lean#L43) | — | — |
| [`InsideKernel.Arrow.the_arrow_shows_in_one_question`](../papers/from-inside-2026-12-17/formal/FromInside/Arrow.lean#L65) | The arrow shows in one question. Every note tells as much of what comes as of what was, exactly if this holds for every answer f: what is kept of it after one step, squared, is no more than what is kept after none times what… | — |
| [`InsideKernel.Arrow.no_question_shows_it_iff_every_loop`](../papers/from-inside-2026-12-17/formal/FromInside/Arrow.lean#L79) | And round a loop. If every jump is possible: every loop of three is as likely one way round as the other, exactly if there are weights with which no question shows an arrow. | — |
| [`InsideKernel.Arrow.the_mean_does_not_matter`](../papers/from-inside-2026-12-17/formal/FromInside/Arrow.lean#L86) | It is enough to look at what varies. Let the weights stay as they are (stays) and let something always happen (sure). If no question whose mean is zero shows an arrow, none does. So one may take the mean away, and look at how… | — |

## FromInside.Closed

[Open `papers/from-inside-2026-12-17/formal/FromInside/Closed.lean`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean) · 859 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Closed.what_adds_counts`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L29) | What adds, and is never less than nothing, counts. | — |
| [`InsideKernel.Closed.allRound_le`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L66) | What is little in every direction is little all round. | — |
| [`InsideKernel.Closed.allRound_congr`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L79) | — | — |
| [`InsideKernel.Closed.why_two_rulers_agree`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L108) | Why two rulers agree. If all pieces of edges follow one rule, the doubt that the edge of a ball has room for changes as its size by echoes does. The rate is what the rule gives to a piece of size one where nothing is found.… | — |
| [`InsideKernel.Closed.gravity_from_one_rule`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L208) | Gravity from one rule. Let the pieces of all edges follow one rule, let there be ten who move as they should, and let T be what the clocks read. Then Einstein's equation holds, with the strength 1 / (4 η), where η is what the… | — |
| [`InsideKernel.Closed.look_unit`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L229) | — | — |
| [`InsideKernel.Closed.allRound_one`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L235) | — | — |
| [`InsideKernel.Closed.one_rule_can_hold`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L243) | One rule can hold. Take any steps at all and any rate. There is a lawful web with these steps and with enough who move, in which all pieces of edges follow one rule with this rate. | — |
| [`InsideKernel.Closed.one_rule_alone_says_nothing`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L298) | The one rule alone says nothing. Take any steps and any rate, and let the doubt of the edges change in any way one likes. It is made of pieces that follow one rule, if what is found may be anything. | — |
| [`InsideKernel.Closed.any_table_at_all`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L375) | So any table at all can be read, whatever the steps are. The weight of gravity\_from\_one\_rule lies on its bound M. | — |
| [`InsideKernel.Closed.pieces_are_two_rulers`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L385) | Where nothing is found, the rule is the bet, piece by piece. Then \*made of pieces that follow one rule\* and \*two rulers agree\* are the same sentence, once balls keep their room and the edge of an empty ball has room for η on… | — |
| [`InsideKernel.Closed.alike_links_make_the_rulers_agree`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L408) | Alike links make the rulers agree. Two things can be read off a link: how much doubt it has room for, and how large it is by echoes. If links are alike, no reading tells one from another. Both readings add along an edge. Then,… | — |
| [`InsideKernel.Closed.only_links_alike_in_this_do`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L418) | And only alike links do. If the one ruler is a fixed multiple of the other on every edge, then every link gives as much doubt for its size as any other. | — |
| [`InsideKernel.Closed.alike_links_and_no_gravity`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L423) | That links are alike is not enough. Here is a lawful web with enough who move and with all links alike: each has two ways to be, and an edge of n links has 2 ^ n. And the two rulers agree at no rate. So the bet under gravity… | [inside-gravity](claims.md#inside-gravity) |
| [`InsideKernel.Closed.edges_grow_in_whole_steps`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L447) | Edges grow in whole steps, if links are alike, with k ways to be each, and echoes count them. Then two edges are equally large, or they differ by at least log 2 / η. With η = 1 / 4, as gravity has it, that is 4 log 2 of the… | — |
| [`InsideKernel.Closed.a_finite_room_has_a_largest_edge`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L457) | A finite room has a largest edge. If nobody can be more unsure than the room allows, no edge where nothing is found can be larger than this. | — |
| [`InsideKernel.Closed.empty_for_one_is_empty_for_all`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L473) | What is empty looks the same after every way that can be undone. The account of round trips is itself the state in which nothing is known. This does not reach those who move at a speed: in finite rooms no way that moves can be… | — |
| [`InsideKernel.Closed.no_way_leaves_more_than_there_and_back`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L478) | What is left by a way is bounded by what is left by going it and coming back, and by the room. | — |
| [`InsideKernel.Closed.what_can_be_undone_leaves_no_more_than_staying`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L498) | What can be undone never leaves more than staying put. So for such ways nothing is endless. (For ways that cannot be undone there is no such bound.) | — |
| [`InsideKernel.Closed.which_way_is_forwards_is_a_name`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L505) | The mirrored account is lawful too. Call every trip by the name of its echo. No crowd notices. So which way round is called \*forwards\* is a name. | — |
| [`InsideKernel.Closed.alike_for_all_is_nothing_known`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L517) | What looks alike to all who can go is what nobody knows anything about. There is only one such account of a room. | — |
| [`InsideKernel.Closed.nearly_every_small_place_is_almost_empty`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L552) | Nearly every small place is almost empty. A whole is cut into a small part with room d and a rest with room r. Take a crowd of ways in which the whole can be, in which no way to look at two copies counts more than another… | — |
| [`InsideKernel.Closed.what_came_out_is_held_by_what_is_left`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L601) | What has come out can be no more unsure than what is left inside allows. A whole is cut into what has come out, with room r, and what is left inside, with room b. Nothing else belongs to it (ψ is all there is). Then the doubt… | — |
| [`InsideKernel.Closed.whoever_is_sure_is_alone`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L643) | Whoever is sure is alone. A pair is weighed by ρ. If one side is as sure as can be (one single way v), then the two sides share nothing at all. | — |
| [`InsideKernel.Closed.nothing_anywhere_foretold_it`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L689) | Nothing anywhere foretold it. Let a thing be as sure as can be of one way. Ask it any question q, and let anyone anywhere look at any mark e. The two have nothing to do with each other. So there is no record in any world of… | [inside-not-foretold](claims.md#inside-not-foretold) |
| [`InsideKernel.Closed.two_cannot_both_answer_for_a_quarrel`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L696) | Two cannot both answer for a quarrel. At b there are two questions that quarrel: in the one order they leave the opposite of what they leave in the other. The inside answers for both (a), and so does the light that came out… | — |
| [`InsideKernel.Closed.two_clocks_differ_by_a_way_of_ones_own`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L708) | Two clocks differ by a way of one's own. u carries things round by the inner clock of a part, s by the clock on the wall. Whether or not the part is in balance, the one is the other followed by a way c t in the part itself.… | — |
| [`InsideKernel.Closed.what_spills_is_what_pushes`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L728) | What spills is what pushes. Round a box, loops in a name close (box). Then what their content loses is what they push on their source. | — |
| [`InsideKernel.Closed.that_nothing_spills_is_not_enough`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L753) | That nothing spills is not enough. Here is a wave of light: it leaves nothing in some directions (det = 0), its loops close, nothing spills, and yet something flows. | — |
| [`InsideKernel.Closed.forces_obey_their_law`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L766) | Forces obey their law. A name has several parts (κ; one for light, three for the weak force, eight for the strong one). What small loops leave in the part k is F k, and how that changes from place to place is G k. Round a box… | — |
| [`InsideKernel.Closed.the_premise_is_the_law_itself`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L788) | What that premise is worth. For light, an even extra can be laid over, because two lights cross without touching. For a name with several parts nothing like that is known from elsewhere, and there the two premises say the same… | — |
| [`InsideKernel.Closed.one_move_one_light`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L800) | One move, one light. Two kinds of messages have each its own light, with the squares α and β of their speeds. Someone moves, and takes both kinds along in one and the same move Λ: for each kind the pair counts stay as they… | — |
| [`InsideKernel.Closed.nothing_known_gives_nothing`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L813) | Where nothing is known, nothing can be won, whatever things cost. | — |
| [`InsideKernel.Closed.any_two_sets_of_steps`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L824) | One lawful web, the same places, and any two sets of steps on them. | — |
| [`InsideKernel.Closed.two_lights_are_lawful`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L830) | One light stands free. In one lawful web there can be two sets of steps on the same places: for the one, time runs a little faster against space than for the other. So there are two lights. | [inside-no-reason](claims.md#inside-no-reason) |
| [`InsideKernel.Closed.keeps_can_fail`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L834) | And the law does not make ways keep what the bet says they keep. In the same web there is a way that another way undoes, and that changes what light and time have in common for all. | — |
| [`InsideKernel.Closed.undone_does_not_move`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L845) | What can be undone does not move. In the worlds of any\_steps\_are\_lawful, whoever goes a way that its echo undoes stays at rest. They may turn round, and that is all. | — |
| [`InsideKernel.Closed.empty_changes_for_movers`](../papers/from-inside-2026-12-17/formal/FromInside/Closed.lean#L855) | And for those who do move, what is empty does not look the same in a finite room: staying put leaves 2 t instead of 2. | [inside-no-reason](claims.md#inside-no-reason) |

## FromInside.FromAfar

[Open `papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean) · 358 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.FromAfar.you_have_not_disturbed_me_yet`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L23) | One passing goes one way. Something meets me, and then you. What you ask before cannot be told from what I ask after: you have not disturbed me yet. | — |
| [`InsideKernel.FromAfar.not_yet`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L31) | The same for what I ask of myself and what you ask of yourself. | — |
| [`InsideKernel.FromAfar.both_ways`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L59) | — | — |
| [`InsideKernel.FromAfar.undone_alike`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L62) | — | — |
| [`InsideKernel.FromAfar.the_least_it_can_cost`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L69) | The least cost. Nothing that the messenger may do costs less, and what G makes of the bodies costs just that. | — |
| [`InsideKernel.FromAfar.the_pull_is_mutual`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L78) | As I draw you, so you draw me. | [inside-afar](claims.md#inside-afar) |
| [`InsideKernel.FromAfar.what_they_save`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L81) | Together they cost less than apart, by just the pull. | — |
| [`InsideKernel.FromAfar.opposites_push`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L85) | If the one pushes against the other, the pull is a push. | — |
| [`InsideKernel.FromAfar.the_pull_counts_the_ways`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L89) | The pull counts the ways. Up to any number of steps it is the ways from place to place, each step for 1 / d, and what is still under way. | [inside-afar](claims.md#inside-afar) |
| [`InsideKernel.FromAfar.nothing_lies_below`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L103) | Where nothing pushes down, nothing lies below. | — |
| [`InsideKernel.FromAfar.alike_draw_each_other`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L116) | Alike bodies draw each other, wherever they are. It is never a push. | — |
| [`InsideKernel.FromAfar.all_of_the_pull`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L123) | From anywhere, all pulls together are no more than 1 / (d - r). | — |
| [`InsideKernel.FromAfar.steps_at_most`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L134) | — | — |
| [`InsideKernel.FromAfar.the_farther_the_less`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L146) | The farther, the less. If no way from me to you has fewer than N steps, the pull is smaller than (r / d) ^ N / (d - r). Far is counted in steps, and in nothing else. | — |
| [`InsideKernel.FromAfar.what_holds_a_large_one`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L161) | What holds a large one together. Any number of alike bodies: all of them together cost less than each for itself, by the pull of every one on every other. | — |
| [`InsideKernel.FromAfar.one_more_holds_better`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L169) | One more body never loosens it. | — |
| [`InsideKernel.FromAfar.the_pull_is_what_is_left_over`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L176) | The pull is what is left over when the echoes of two pushes are told together. | — |
| [`InsideKernel.FromAfar.no_pull_below_nothing`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L179) | — | — |
| [`InsideKernel.FromAfar.sums_of_powers`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L183) | — | — |
| [`InsideKernel.FromAfar.what_a_messenger_keeps`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L209) | What a messenger keeps of pushes obeys the law. List any pushes. Push by one, take back by another, and note what comes home. No mixture of these is ever less than nothing. | — |
| [`InsideKernel.FromAfar.a_messenger_is_part_of_a_lawful_whole`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L235) | So it is one side of a whole that obeys the law for crowds of every size. | — |
| [`InsideKernel.FromAfar.the_same_through_every_edge`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L247) | What goes out is the same through every edge. Take any part of the web. What its places give out is what crosses its edge, link by link, and nothing else. | [inside-afar](claims.md#inside-afar) |
| [`InsideKernel.FromAfar.a_whole_gives_nothing_out`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L259) | A whole has no edge, so all that its places give out makes nothing. | — |
| [`InsideKernel.FromAfar.what_does_not_fade`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L263) | If nothing holds the messenger down but its links, it does not fade, and what pushes it goes out. | — |
| [`InsideKernel.FromAfar.pull_times_links`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L269) | Why the pull grows weak. If it is alike on all links of an edge, then pull times links is what is inside. Twice as many links, half the pull on each. With three ways across, the links of an edge go by the square of how far it is. | — |
| [`InsideKernel.FromAfar.no_way_so_short`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L279) | — | — |
| [`InsideKernel.FromAfar.the_pull_goes_by_how_far_you_are`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L296) | The pull goes by how far you are, and by the same \*far\* as before: the one that can be read from when we begin to disturb each other. | [inside-afar](claims.md#inside-afar) |
| [`InsideKernel.FromAfar.the_doubles_are_alike`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L306) | The seven other kinds of slow waves are bodies of the same kind. Turn the way from door to door by half a round along some of the ways. If they are even in number, the wave turns just as before, and if odd, it turns back by as… | — |
| [`InsideKernel.FromAfar.the_doubles_go_as_fast`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L315) | They go as fast, on or back. | — |
| [`InsideKernel.FromAfar.just_enough`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L322) | When a pair on its way has a turn. Exactly if the meeting turns enough for its way. | — |
| [`InsideKernel.FromAfar.nearly_round_is_enough`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L330) | Nearly round is round enough. Two who parted go their steady ways a and b. The one sends news at T. If light went exactly alike in all directions, it would come at t. It goes at some speed s between 1 - ε and 1 the way it has… | — |
| [`InsideKernel.FromAfar.news_comes_nearly_when_it_should`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L350) | News between two bodies in the web with three ways across: light goes there at its own speed, which is nearly the same all round, and so it comes nearly when it should. | — |

## FromInside.FromTheLaw

[Open `papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean) · 1,544 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.FromTheLaw.both_sum`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L40) | — | — |
| [`InsideKernel.FromTheLaw.both_real`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L47) | What two leave is a plain number if both ways are their own echo. | — |
| [`InsideKernel.FromTheLaw.frame_tells_all`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L54) | Four directions tell everything. In a smallest record, four ways that two travellers tell apart as the interval does are enough to tell every way. | — |
| [`InsideKernel.FromTheLaw.carry_keeps`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L90) | Who goes out and back as a pair keeps the interval. If two alike travellers who both go out over G and back leave as much as two who stay, then carrying anything over G keeps what two leave. | — |
| [`InsideKernel.FromTheLaw.pair_is_a_crowd`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L117) | It is the signed count of section 2, for a crowd of two. | — |
| [`InsideKernel.FromTheLaw.pair_eq`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L123) | — | — |
| [`InsideKernel.FromTheLaw.act_carry`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L140) | — | — |
| [`InsideKernel.FromTheLaw.size_two`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L143) | — | — |
| [`InsideKernel.FromTheLaw.told_by_frame`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L149) | Told against four plain directions, a carried way is the sum of what is told. | — |
| [`InsideKernel.FromTheLaw.turned_comp`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L173) | Turns join. Going one way and then another turns directions by the one and then by the other. | — |
| [`InsideKernel.FromTheLaw.turned_id`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L181) | — | — |
| [`InsideKernel.FromTheLaw.turned_keeps`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L186) | Turns keep the interval, if a pair that goes out and back leaves what a pair leaves that stays. | — |
| [`InsideKernel.FromTheLaw.joined_turns_add`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L281) | Turns that are joined add up, to first order beside rest. | — |
| [`InsideKernel.FromTheLaw.loops_from_links`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L301) | What small loops leave is made of turns on the links, and both are read from one lawful account. | — |
| [`InsideKernel.FromTheLaw.turns_keep`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L347) | Ways that keep the interval turn one direction towards another by as much as the other away from the one. | — |
| [`InsideKernel.FromTheLaw.no_gap`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L365) | Whoever is back is back, told by the turns and the steps. | — |
| [`InsideKernel.FromTheLaw.nothing_known_is_most_unsure`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L388) | As unsure as one can be. Let ways i count the ways that the rest can be, if I hold i. Reckon with any chances q. My own doubt and the doubt of the rest, taken together, are never more than the doubt of someone who knows… | — |
| [`InsideKernel.FromTheLaw.the_rest_is_a_whole`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L421) | Once a question is answered, what gets along with it is a whole of its own. Let e be a yes-or-no question, and take any family of ways that get along with it. Told together with the \*yes\*, they leave what a whole leaves: the… | — |
| [`InsideKernel.FromTheLaw.ten_are_enough`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L470) | Ten are enough, and what they see may err. A table is told by what ten movers see of it. If what each of the ten sees is off by no more than ε, no entry of the table is off by more than 8 ε. | — |
| [`InsideKernel.FromTheLaw.ten_there_are`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L522) | There are ten who move like that, each with own directions. | — |
| [`InsideKernel.FromTheLaw.content_is_kept_by_the_law`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L535) | What goes in comes out, in every lawful web in which the edge pays. It need not be put in that content is kept. | — |
| [`InsideKernel.FromTheLaw.ein_alike`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L542) | Einstein's table of what small loops leave is told alike both ways. | — |
| [`InsideKernel.FromTheLaw.trace_is_rank`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L556) | The trace of a table that is its own square is its rank. | — |
| [`InsideKernel.FromTheLaw.the_edge_holds_the_doubt`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L565) | No more doubt than the edge can hold. Let a question e about a ball with its surroundings be told over an edge: out over b to the place z, and back over a. Then what e leaves is no more than the room of the edge. So the ways… | — |
| [`InsideKernel.FromTheLaw.a_full_edge`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L576) | A full edge. If going back from the edge and out again is as good as staying there, the edge is full: the rest has exactly as many ways as the edge has room. | — |
| [`InsideKernel.FromTheLaw.motion_is_own`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L657) | — | — |
| [`InsideKernel.FromTheLaw.things_are_all`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L668) | Asked of everything at once, the things are all there is, whatever is done in the ball. This is where the law does its work. | — |
| [`InsideKernel.FromTheLaw.left_is_never_less`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L702) | What a way and its echo leave, with or without a question between them, is never less than nothing. | — |
| [`InsideKernel.FromTheLaw.still_pos`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L708) | — | — |
| [`InsideKernel.FromTheLaw.chance_nonneg`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L712) | — | — |
| [`InsideKernel.FromTheLaw.chance_sum`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L719) | — | — |
| [`InsideKernel.FromTheLaw.ways_pos`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L731) | — | — |
| [`InsideKernel.FromTheLaw.ways_sum`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L737) | — | — |
| [`InsideKernel.FromTheLaw.whole_pos`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L740) | — | — |
| [`InsideKernel.FromTheLaw.chance_at_rest`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L745) | In an empty ball the chance of a thing is the room of its edge, as a share of all the room there is. | — |
| [`InsideKernel.FromTheLaw.the_edge_pays_exactly`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L751) | What the clock inside reads, and the doubt that the edge has room for, always make up the same whole. Whatever is done in the ball, little or much. This is exact. | — |
| [`InsideKernel.FromTheLaw.empty_is_fullest`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L760) | An empty ball cannot be packed tighter. Whatever is done in it, little or much: the doubt about what is inside, and the doubt that the edge has room for, are together never more than in the empty ball. Here \*empty\* means that… | — |
| [`InsideKernel.FromTheLaw.reads_turns`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L795) | — | — |
| [`InsideKernel.FromTheLaw.doubt_turns`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L798) | — | — |
| [`InsideKernel.FromTheLaw.seen_smul`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L802) | — | — |
| [`InsideKernel.FromTheLaw.leaves_is_leaves`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L806) | — | — |
| [`InsideKernel.FromTheLaw.clocks_read_one_table`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L812) | With enough who move there is at most one table that the clocks read. | — |
| [`InsideKernel.FromTheLaw.gravity_in_a_lawful_web`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L840) | Gravity in a lawful web. One web, and one account W of what its round trips leave. It obeys the law in every finite part, so every place has finite room. Steps, loops, movers, balls, edges and the content that is brought in… | [inside-gravity](claims.md#inside-gravity) |
| [`InsideKernel.FromTheLaw.gravity_for_a_known_table`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L867) | The same, for a table that is known already. Let someone know by other means which table T the clocks read. If the two rulers agree, and there are enough who move, Einstein's equation holds for this very T. | — |
| [`InsideKernel.FromTheLaw.gravity_and_one_table`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L874) | With enough who move, the table is one and only one. | — |
| [`InsideKernel.FromTheLaw.undone_brings_nothing`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L885) | What can be undone brings in no content. Let what is done in the ball be undone by its echo. Then no chance has changed. The ball was told with all its surroundings, so to move something from there into it changes nothing… | — |
| [`InsideKernel.FromTheLaw.undone_is_empty`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L896) | So if all that is done can be undone, and the two rulers agree, Einstein's table is empty everywhere. | — |
| [`InsideKernel.FromTheLaw.nearly_is_enough`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L906) | Nearly is enough. Take ten who move, at one place. Suppose that for each of them the two rulers agree up to an error ε, and the clock reads the table T up to an error ε, in a ball as wide as one. Then no entry of Einstein's… | — |
| [`InsideKernel.FromTheLaw.counting_links`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L954) | What the bet says, if edges are made of links. Let the edge over which the rest tells of the thing i be made of n i links, each with room for k. Then the bet says no more than this: counted by links, and timed by echoes, the… | — |
| [`InsideKernel.FromTheLaw.same_everywhere`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L977) | What does not change from any place to the next is the same everywhere. | — |
| [`InsideKernel.FromTheLaw.an_extra_is_only_a_constant`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1002) | An extra that is the same for everyone can only be the constant. Suppose that the clocks in small balls do not read the energy E alone, but E and something more, X, that is the same for everyone who moves. If energy is kept,… | — |
| [`InsideKernel.FromTheLaw.loops_never_spill`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1033) | Einstein's table never spills. This is not put in: it is how small loops are made. | — |
| [`InsideKernel.FromTheLaw.one_rate_for_all_kinds`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1041) | One rate for all kinds. Let there be many kinds of content, and suppose that each enters Einstein's equation with a strength κ s of its own. Suppose that energy is kept on the whole. If two kinds ever trade energy with each… | — |
| [`InsideKernel.FromTheLaw.one_rate_at_all_places`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1062) | One rate at neighbouring places, where the content has push in every direction. Let the strength differ from place to place, and suppose that energy is kept. Where the table of the content around a place is not degenerate, the… | — |
| [`InsideKernel.FromTheLaw.rooms_are_lawful`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1105) | — | — |
| [`InsideKernel.FromTheLaw.four_echo`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1117) | — | — |
| [`InsideKernel.FromTheLaw.four_interval`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1120) | — | — |
| [`InsideKernel.FromTheLaw.little_trace`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1128) | — | — |
| [`InsideKernel.FromTheLaw.little_star`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1130) | — | — |
| [`InsideKernel.FromTheLaw.little_turns`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1136) | — | — |
| [`InsideKernel.FromTheLaw.exp_det`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1144) | A change without trace keeps the area: its exponential has determinant one. | — |
| [`InsideKernel.FromTheLaw.carried`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1170) | How a carried way changes beside rest. | — |
| [`InsideKernel.FromTheLaw.next_inj`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1193) | Places that are next to each other are told apart by their step. | — |
| [`InsideKernel.FromTheLaw.next_not_back`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1199) | — | — |
| [`InsideKernel.FromTheLaw.between_flip`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1208) | — | — |
| [`InsideKernel.FromTheLaw.between_next`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1211) | — | — |
| [`InsideKernel.FromTheLaw.between_trace`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1215) | — | — |
| [`InsideKernel.FromTheLaw.exp_back`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1229) | — | — |
| [`InsideKernel.FromTheLaw.way_undone`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1232) | — | — |
| [`InsideKernel.FromTheLaw.way_area`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1236) | — | — |
| [`InsideKernel.FromTheLaw.way_rest`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1239) | — | — |
| [`InsideKernel.FromTheLaw.extra_echo`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1241) | — | — |
| [`InsideKernel.FromTheLaw.extra_told`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1246) | — | — |
| [`InsideKernel.FromTheLaw.both_add`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1253) | — | — |
| [`InsideKernel.FromTheLaw.step_smooth`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1257) | — | — |
| [`InsideKernel.FromTheLaw.far_smooth`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1267) | — | — |
| [`InsideKernel.FromTheLaw.turn_smooth`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1275) | — | — |
| [`InsideKernel.FromTheLaw.area_kept`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1281) | — | — |
| [`InsideKernel.FromTheLaw.both_self`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1325) | — | — |
| [`InsideKernel.FromTheLaw.goOf_det`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1329) | — | — |
| [`InsideKernel.FromTheLaw.goOf_square`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1335) | — | — |
| [`InsideKernel.FromTheLaw.any_steps_are_lawful`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1358) | Any steps at all. Say how steps shall differ from place to place, beside rest, in any way whatever. There is a lawful web of finite rooms with ways that tell exactly these steps. And in it there are enough who move: a smallest… | [inside-no-reason](claims.md#inside-no-reason) |
| [`InsideKernel.FromTheLaw.doneOf_echo`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1381) | — | — |
| [`InsideKernel.FromTheLaw.outOf_thing`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1385) | — | — |
| [`InsideKernel.FromTheLaw.fill_doubt`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1432) | How much the doubt changes there that the edge has room for. | — |
| [`InsideKernel.FromTheLaw.the_law_does_not_decide`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1466) | The law leaves the bet open. Take these rooms with any steps in them. Something can be done in the balls so that the two rulers agree, at any rate η one likes. And something else can be done in them so that they do not. The… | — |
| [`InsideKernel.FromTheLaw.deep_next`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1486) | — | — |
| [`InsideKernel.FromTheLaw.dig_next`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1489) | — | — |
| [`InsideKernel.FromTheLaw.the_bet_stands_free`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1494) | The bet stands free of the law. Take any steps at all and any rate. There is a lawful web with these steps and with enough who move, and in it the bet can hold and can fail, while everything else that is put in stays as it is.… | [inside-gravity](claims.md#inside-gravity) |
| [`InsideKernel.FromTheLaw.a_lawful_world_with_gravity`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1502) | A lawful world with matter and with gravity. One web of finite rooms. Steps, movers, full edges and what is done in the balls are all ways in it, and it obeys the law. The two rulers agree, at the rate η. There are enough who… | — |

## FromInside.Larger

[Open `papers/from-inside-2026-12-17/formal/FromInside/Larger.lean`](../papers/from-inside-2026-12-17/formal/FromInside/Larger.lean) · 434 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Larger.turn_append`](../papers/from-inside-2026-12-17/formal/FromInside/Larger.lean#L29) | — | — |
| [`InsideKernel.Larger.back_eq`](../papers/from-inside-2026-12-17/formal/FromInside/Larger.lean#L31) | — | — |
| [`InsideKernel.Larger.back_undoes`](../papers/from-inside-2026-12-17/formal/FromInside/Larger.lean#L37) | It does undo the tick. | — |
| [`InsideKernel.Larger.asks_smooth`](../papers/from-inside-2026-12-17/formal/FromInside/Larger.lean#L59) | — | — |
| [`InsideKernel.Larger.asks_range`](../papers/from-inside-2026-12-17/formal/FromInside/Larger.lean#L65) | — | — |
| [`InsideKernel.Larger.site_mul`](../papers/from-inside-2026-12-17/formal/FromInside/Larger.lean#L95) | — | — |
| [`InsideKernel.Larger.site_one`](../papers/from-inside-2026-12-17/formal/FromInside/Larger.lean#L112) | — | — |
| [`InsideKernel.Larger.site_sum`](../papers/from-inside-2026-12-17/formal/FromInside/Larger.lean#L125) | — | — |
| [`InsideKernel.Larger.site_smul`](../papers/from-inside-2026-12-17/formal/FromInside/Larger.lean#L131) | — | — |
| [`InsideKernel.Larger.site_star`](../papers/from-inside-2026-12-17/formal/FromInside/Larger.lean#L136) | — | — |
| [`InsideKernel.Larger.site_comm`](../papers/from-inside-2026-12-17/formal/FromInside/Larger.lean#L143) | Questions to different records go side by side. | — |
| [`InsideKernel.Larger.site_on`](../papers/from-inside-2026-12-17/formal/FromInside/Larger.lean#L172) | — | — |
| [`InsideKernel.Larger.on_mono`](../papers/from-inside-2026-12-17/formal/FromInside/Larger.lean#L174) | — | — |
| [`InsideKernel.Larger.a_meeting_stays`](../papers/from-inside-2026-12-17/formal/FromInside/Larger.lean#L177) | A meeting of two records that are both here, or both elsewhere, does not lead out of here. | — |
| [`InsideKernel.Larger.leave_out`](../papers/from-inside-2026-12-17/formal/FromInside/Larger.lean#L194) | If a record tells nothing, it can be left out: whatever does not disturb the record at i is about the others. | — |
| [`InsideKernel.Larger.only_the_outside_is_hidden`](../papers/from-inside-2026-12-17/formal/FromInside/Larger.lean#L273) | Only the outside is hidden. Whatever leaves every record in S alone is about the records outside S, and all of that does. | — |
| [`InsideKernel.Larger.near_half`](../papers/from-inside-2026-12-17/formal/FromInside/Larger.lean#L320) | — | — |
| [`InsideKernel.Larger.half_near`](../papers/from-inside-2026-12-17/formal/FromInside/Larger.lean#L322) | — | — |
| [`InsideKernel.Larger.near_mono`](../papers/from-inside-2026-12-17/formal/FromInside/Larger.lean#L325) | — | — |
| [`InsideKernel.Larger.a_round_stays`](../papers/from-inside-2026-12-17/formal/FromInside/Larger.lean#L328) | A round of meetings at the places does not lead out of near, and a round of meetings between them does not lead out of half. | — |
| [`InsideKernel.Larger.one_tick_one_place`](../papers/from-inside-2026-12-17/formal/FromInside/Larger.lean#L348) | In one tick, forth or back, whatever happens at the meetings, the ball grows by one place at each side and no more. | — |
| [`InsideKernel.Larger.my_questions_never_leave`](../papers/from-inside-2026-12-17/formal/FromInside/Larger.lean#L359) | My questions never leave the ball, whatever happens at the meetings. | — |
| [`InsideKernel.Larger.in_light_they_fill_the_ball`](../papers/from-inside-2026-12-17/formal/FromInside/Larger.lean#L375) | In light they fill it. | — |
| [`InsideKernel.Larger.in_almost_every_larger_web`](../papers/from-inside-2026-12-17/formal/FromInside/Larger.lean#L407) | In almost every web, however large, my own line asks the whole ball and nothing else. Whatever may happen at each meeting: the webs in which it is so lie all round each of them, and as near as you like to every web. | — |
| [`InsideKernel.Larger.the_outside_is_for_others`](../papers/from-inside-2026-12-17/formal/FromInside/Larger.lean#L413) | So only the outside is left for others. In such a web the room that I leave for others in a note is just what can be asked outside the ball. | — |
| [`InsideKernel.Larger.the_ball_of_a_moment`](../papers/from-inside-2026-12-17/formal/FromInside/Larger.lean#L419) | The ball of a moment. Let a note last from the tick -h to the tick h and no longer. A place belongs to the ball exactly if its echo, sent and heard at ticks equally far from the middle, goes out and is back within the one… | — |

## FromInside.LightEdge

[Open `papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean) · 606 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.LightEdge.reads_once`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L36) | — | — |
| [`InsideKernel.LightEdge.energy_is_never_less_than_nothing`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L42) | Energy is never less than nothing, because light goes one way: steps can be followed to one side, and there they never bring back more than went out. | — |
| [`InsideKernel.LightEdge.pace_both_ways`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L71) | The clock draws steps in, whichever way they go. | — |
| [`InsideKernel.LightEdge.first_order_adds`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L83) | Two small changes, one after the other: they add, to first order. | — |
| [`InsideKernel.LightEdge.the_clock_reads_energy`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L124) | The clock of an edge reads energy. Move the edge by the step a, and its clock reads 2 π a less for each unit of energy. The 2 π is not put in: it is the rate that inward steps give the clock (inward\_iff\_two\_pi). Nor is it put… | [inside-clock-energy](claims.md#inside-clock-energy) |
| [`InsideKernel.LightEdge.how_far_times_how_heavy`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L145) | How far, times how heavy. Content stands on the ray where the edge c would read nothing of it. Then every edge a reads 2 π times its energy, times how far it is from the edge. | — |
| [`InsideKernel.LightEdge.moved_content`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L153) | What is moved stands further on. Move content by the step c. Then the edge at a + c reads of it what the edge at a read before. | — |
| [`InsideKernel.LightEdge.moved_weighs`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L170) | Moved content weighs what it weighed. | — |
| [`InsideKernel.LightEdge.spread_along`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L179) | Spread along the ray. Take content that stands at the edge and weighs E. Lay it out evenly from the edge 0 to the edge 1. The edge at s reads of each piece ahead of it how far times how heavy. | — |
| [`InsideKernel.LightEdge.stronger_weighs`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L191) | A mark made c times as strong weighs c \* c times as much. | — |
| [`InsideKernel.LightEdge.stronger_reads`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L198) | And the clock reads c \* c times as much. | — |
| [`InsideKernel.LightEdge.Content.reads`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L226) | What the clock of the edge at s reads of content that has been moved to c. | — |
| [`InsideKernel.LightEdge.there_is_content_that_weighs`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L238) | There is content like that. One traveller on a ray of light can leave a mark that weighs more than nothing, and that the clock of the edge reads. | — |
| [`InsideKernel.LightEdge.there_is_content_of_every_weight`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L317) | There is content of every weight that is not less than nothing. So the clocks in the bet below have something to read, whatever the energy is. | — |
| [`InsideKernel.LightEdge.isLight_iff`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L351) | — | — |
| [`InsideKernel.LightEdge.between_rays_of_light`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L355) | Between rays of light lie two ladders. Someone looks along the light that goes the way of their own direction 1. Neighbouring rays lie apart in the directions 2 and 3. What the rungs of both ladders leave is what Ricci's table… | — |
| [`InsideKernel.LightEdge.between_rays_for_whoever_moves`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L367) | The same for whoever moves. L is their own frame. They look along the light that goes the way of their own direction 1. The rungs are what the small loops leave as they see them. | — |
| [`InsideKernel.LightEdge.light_tells_all_but_one`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L374) | Light tells all but one number. A table that says nothing along any ray of light is a multiple of the table of the interval. | — |
| [`InsideKernel.LightEdge.nine_rays_nearly`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L397) | Nearly is enough. Look along nine rays of light. If along each of them the table says no more than ε, it is a multiple of the table of the interval up to 3 ε. No finite room has an exact edge (no\_exact\_boost), so this is what… | — |
| [`InsideKernel.LightEdge.readsAlong_eq`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L443) | — | — |
| [`InsideKernel.LightEdge.edge_counts_iff`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L456) | Pushed along light, an edge loses what it stops reading. So the bet says that rays are drawn together by the energy that crosses them, 2 π / η to one. | — |
| [`InsideKernel.LightEdge.clock_counts_iff`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L477) | The clock itself says what the formula says. | — |
| [`InsideKernel.LightEdge.light_is_only_gathered`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L487) | Light is only gathered, never spread, if the energy along the ray is what drives the steps of something. For then it is never less than nothing, and that is so because light goes one way. So gravity draws together. | — |
| [`InsideKernel.LightEdge.own_mix`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L507) | — | — |
| [`InsideKernel.LightEdge.no_edge_reads_the_empty`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L512) | No edge of light reads what is the same for everyone. Add to the energy something that looks alike to all who move, as much as you like and as much at each place as you like. Not one edge notices, and not one ray bends. So… | — |
| [`InsideKernel.LightEdge.gravity_at_an_edge_of_light`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L532) | Gravity at an edge of light. Let E be the energy, and let it be kept. Then two things say the same, to first order beside rest: \* the echoes of every small edge, pushed along light, count what its clock reads, η to one, \*… | — |
| [`InsideKernel.LightEdge.gravity_by_the_clocks`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L584) | Gravity, read off the clocks. At every place and along every ray of light stands content, and what drives its steps is E. Then two things say the same: \* the echoes of every small edge, pushed along light, count what the… | [inside-clock-energy](claims.md#inside-clock-energy) |
| [`InsideKernel.LightEdge.balls_weigh_energy`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L590) | What the clocks in small balls read is the energy, up to one constant that is the same everywhere. gravity\_in\_a\_lawful\_web speaks of whatever table T the clocks in balls read, and does not say what it is. If edges of light… | [inside-clock-energy](claims.md#inside-clock-energy) |

## FromInside.Meetings

[Open `papers/from-inside-2026-12-17/formal/FromInside/Meetings.lean`](../papers/from-inside-2026-12-17/formal/FromInside/Meetings.lean) · 418 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Meetings.roll_mul`](../papers/from-inside-2026-12-17/formal/FromInside/Meetings.lean#L34) | — | — |
| [`InsideKernel.Meetings.mul_roll`](../papers/from-inside-2026-12-17/formal/FromInside/Meetings.lean#L37) | — | — |
| [`InsideKernel.Meetings.roll_site`](../papers/from-inside-2026-12-17/formal/FromInside/Meetings.lean#L41) | A question to one record becomes the same question to the record that came there. | — |
| [`InsideKernel.Meetings.only_the_trivial_is_hidden`](../papers/from-inside-2026-12-17/formal/FromInside/Meetings.lean#L50) | Single questions make up everything: whatever leaves each single record alone is trivial. | — |
| [`InsideKernel.Meetings.meeting_pass`](../papers/from-inside-2026-12-17/formal/FromInside/Meetings.lean#L184) | — | — |
| [`InsideKernel.Meetings.reroll_site`](../papers/from-inside-2026-12-17/formal/FromInside/Meetings.lean#L215) | — | — |
| [`InsideKernel.Meetings.each_once`](../papers/from-inside-2026-12-17/formal/FromInside/Meetings.lean#L246) | If pairs change places one after another, each of them once, then in the end just these have changed. | — |
| [`InsideKernel.Meetings.light_goes`](../papers/from-inside-2026-12-17/formal/FromInside/Meetings.lean#L266) | In light, each question moves on by one place in each tick. | — |
| [`InsideKernel.Meetings.light_to_the_right`](../papers/from-inside-2026-12-17/formal/FromInside/Meetings.lean#L296) | What goes to the right and passes me at the tick t. | — |
| [`InsideKernel.Meetings.light_to_the_left`](../papers/from-inside-2026-12-17/formal/FromInside/Meetings.lean#L302) | What goes to the left and passes me at the tick t. | — |
| [`InsideKernel.Meetings.two_records`](../papers/from-inside-2026-12-17/formal/FromInside/Meetings.lean#L308) | Whatever may be asked of two records together is made of questions to each. | — |
| [`InsideKernel.Meetings.what_happens_here_can_be_asked`](../papers/from-inside-2026-12-17/formal/FromInside/Meetings.lean#L338) | What happens here can be asked, in light. Let a note last from c to d, and let me ask at my own place at each tick 0, …, k of it. Take any meeting in the round: the echo of it goes out at the tick p and is back at the tick q.… | — |
| [`InsideKernel.Meetings.in_light_I_can_ask_everything`](../papers/from-inside-2026-12-17/formal/FromInside/Meetings.lean#L349) | In light I can ask everything. Let the note last until what went out on one side could have come round (N ticks). Then all that is in the round can be asked at my own place. | — |
| [`InsideKernel.Meetings.in_almost_every_web_of_meetings`](../papers/from-inside-2026-12-17/formal/FromInside/Meetings.lean#L358) | In almost every web of meetings I can ask everything. Whatever may happen at each meeting: the webs in which nothing in the round stays hidden from my own place are all round each of them, and as near as you like to every web. | — |
| [`InsideKernel.Meetings.light_is_alike_on_both_sides`](../papers/from-inside-2026-12-17/formal/FromInside/Meetings.lean#L367) | — | — |
| [`InsideKernel.Meetings.the_same_light_and_a_looker_alike_on_both_sides`](../papers/from-inside-2026-12-17/formal/FromInside/Meetings.lean#L384) | The same light, and a looker who is alike on both sides. They may ask at their own place whatever is the same in the mirror, as long as they like. The plain question "what comes from the left?" they can never ask, and a world… | [inside-lopsided](claims.md#inside-lopsided) |
| [`InsideKernel.Meetings.hidden_is_room_for_others`](../papers/from-inside-2026-12-17/formal/FromInside/Meetings.lean#L406) | What is hidden from me is just the room that I leave for others: the readings that none of mine disturbs (Rest). | — |
| [`InsideKernel.Meetings.nobody_else_fits_in_here`](../papers/from-inside-2026-12-17/formal/FromInside/Meetings.lean#L413) | Nobody else fits in here. Where I can ask everything, no second record has room whose readings I do not disturb, unless it has nothing to say that depends on the order of asking. | — |

## FromInside.Mirrors

[Open `papers/from-inside-2026-12-17/formal/FromInside/Mirrors.lean`](../papers/from-inside-2026-12-17/formal/FromInside/Mirrors.lean) · 522 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Mirrors.mirror_iff_no_trace`](../papers/from-inside-2026-12-17/formal/FromInside/Mirrors.lean#L21) | — | — |
| [`InsideKernel.Mirrors.every_step_is_two_mirrors`](../papers/from-inside-2026-12-17/formal/FromInside/Mirrors.lean#L37) | Every road is two mirrors. Take any step that mixes two things, loses nothing and does not turn the sheet over. It is one look in a mirror after another. | — |
| [`InsideKernel.Mirrors.two_mirrors_are_a_step`](../papers/from-inside-2026-12-17/formal/FromInside/Mirrors.lean#L52) | And two mirrors always make a step that loses nothing. The other way round they make the step back. | — |
| [`InsideKernel.Mirrors.who_leaves_a_place_turns`](../papers/from-inside-2026-12-17/formal/FromInside/Mirrors.lean#L63) | If a step leaves a place where it is, then its number is no more than four, and it is four only if the step does nothing, up to sign. | — |
| [`InsideKernel.Mirrors.mirrors_meet_iff_they_turn`](../papers/from-inside-2026-12-17/formal/FromInside/Mirrors.lean#L116) | How the mirrors stand decides the road. Two mirrors meet at a place inside exactly if together they turn (the number of the step is below four), or are one and the same, up to sign. Otherwise it is four or more. (At four they… | — |
| [`InsideKernel.Mirrors.every_lossless_step_is_two_mirrors`](../papers/from-inside-2026-12-17/formal/FromInside/Mirrors.lean#L215) | In a finite whole, too, every lossless step is two mirrors. Such a step turns each of its own directions by some phase. Read backwards, and then read backwards in another way: that is the step. So whatever runs without loss is… | — |
| [`InsideKernel.Mirrors.own_directions`](../papers/from-inside-2026-12-17/formal/FromInside/Mirrors.lean#L256) | Every lossless step has directions of its own, at right angles, and enough of them. In each it only turns a phase. (Ordinary and long known. It is here because the library lacked it.) | — |
| [`InsideKernel.Mirrors.two_mirrors_iff_nothing_is_lost`](../papers/from-inside-2026-12-17/formal/FromInside/Mirrors.lean#L323) | A step is two mirrors exactly if it loses nothing. Take any step of a finite whole. If nothing is lost, it is one look in a mirror after another, so it has no direction of its own: the same two mirrors, looked into the other… | — |
| [`InsideKernel.Mirrors.the_other_way_round_undoes_it`](../papers/from-inside-2026-12-17/formal/FromInside/Mirrors.lean#L350) | And the same two mirrors the other way round undo the step. | — |
| [`InsideKernel.Mirrors.who_turns_the_sheet_over_is_three_mirrors`](../papers/from-inside-2026-12-17/formal/FromInside/Mirrors.lean#L360) | A step that turns the sheet over (a road that hops) is three mirrors. So two or three mirrors make every road. | — |
| [`InsideKernel.Mirrors.sheets_go_together`](../papers/from-inside-2026-12-17/formal/FromInside/Mirrors.lean#L374) | How sheets go together. | — |
| [`InsideKernel.Mirrors.the_edge_moves_as_a_small_sheet`](../papers/from-inside-2026-12-17/formal/FromInside/Mirrors.lean#L390) | An edge moves as a small sheet. Let a clock, a mirror and steps of light stand at one edge, and let the steps lead inward. Then what clock and steps do together, the sheets of two by two do as well, with the same numbers, and… | — |
| [`InsideKernel.Mirrors.one_edge_never_turns`](../papers/from-inside-2026-12-17/formal/FromInside/Mirrors.lean#L412) | With one edge, nothing comes home. The number of every such motion is four or more, and it is four only if no time has passed. So with one edge one walks on, or settles. One never turns (every\_road). | — |
| [`InsideKernel.Mirrors.one_edge_is_closed`](../papers/from-inside-2026-12-17/formal/FromInside/Mirrors.lean#L426) | Nor does it help to go on and on at the same edge: what comes of it is again one motion of the clock and one step. | — |
| [`InsideKernel.Mirrors.two_edges_can_turn`](../papers/from-inside-2026-12-17/formal/FromInside/Mirrors.lean#L434) | For turning it takes a second edge. A step at one edge, and one at the edge across (the same sheet, mirrored at its diagonal). Together they turn exactly if they go against each other, and not too far. | — |
| [`InsideKernel.Mirrors.no_move_is_one`](../papers/from-inside-2026-12-17/formal/FromInside/Mirrors.lean#L448) | — | — |
| [`InsideKernel.Mirrors.what_one_edge_can_do`](../papers/from-inside-2026-12-17/formal/FromInside/Mirrors.lean#L457) | What one edge can do. Let a clock, a mirror and steps of light stand at one edge, and let the steps lead inward (so the clock runs at the rate 2 π). Take any motion made of them, and repeat it as often as you like. \* The… | — |
| [`InsideKernel.Mirrors.one_edge_never_comes_home`](../papers/from-inside-2026-12-17/formal/FromInside/Mirrors.lean#L483) | With one edge one never comes home. If a motion, repeated, is ever back where it was, up to size and sign, then it was no motion at all. (A road that turns does come home: closes\_after\_iff.) | — |
| [`InsideKernel.Mirrors.mirrors_in_a_finite_whole_come_back`](../papers/from-inside-2026-12-17/formal/FromInside/Mirrors.lean#L518) | Two mirrors in a finite whole always bring it back, as closely as you like and as late as you like (whole\_comes\_back). The sheet of one edge never comes back (one\_edge\_never\_comes\_home). The two fit together by no\_exact\_boost:… | — |

## FromInside.Moment

[Open `papers/from-inside-2026-12-17/formal/FromInside/Moment.lean`](../papers/from-inside-2026-12-17/formal/FromInside/Moment.lean) · 252 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Moment.to_be_a_point_takes_endless_room`](../papers/from-inside-2026-12-17/formal/FromInside/Moment.lean#L33) | To be a point takes endless room. Suppose that the notes of a life tell every place from me: if an echo took any time at all, then the note at its return is not the note at its start. Then there are endlessly many notes. | [inside-moment](claims.md#inside-moment) |
| [`InsideKernel.Moment.some_note_lasts`](../papers/from-inside-2026-12-17/formal/FromInside/Moment.lean#L41) | Some note lasts. In a life from a to b with room for N notes, some note is there at two times that lie at least the N-th part of the life apart. | [inside-moment](claims.md#inside-moment) |
| [`InsideKernel.Moment.moment_of_two`](../papers/from-inside-2026-12-17/formal/FromInside/Moment.lean#L73) | A note that is there at two times is a moment. | — |
| [`InsideKernel.Moment.what_one_note_hears`](../papers/from-inside-2026-12-17/formal/FromInside/Moment.lean#L83) | What one note hears. Let the notes be kept in order. While the note i lasts, from c to d, I take for \*here\* whatever went out and came back under that same note. That is the ball of the stretch from c to d: all whose echo goes… | — |
| [`InsideKernel.Moment.one_clock_for_a_stretch`](../papers/from-inside-2026-12-17/formal/FromInside/Moment.lean#L107) | A stretch of my time has one clock and no other. It takes light to light, treats all directions alike, stands still at both ends of the stretch, and turns round the edge at the rate 1. (only\_one\_clock\_for\_a\_ball, for a stretch… | — |
| [`InsideKernel.Moment.the_sheet_is_that_clock`](../papers/from-inside-2026-12-17/formal/FromInside/Moment.lean#L142) | The small sheet of Nested.lean is that clock: a place x moves as the clock of the stretch says. | — |
| [`InsideKernel.Moment.it_stands_still_at_the_edge`](../papers/from-inside-2026-12-17/formal/FromInside/Moment.lean#L149) | The clock stands still at the edge. It moves the going out and the coming back of an echo. Both stand still at three echoes only: me as the stretch begins, me as it ends, and the one that is sent at the beginning and is back… | — |
| [`InsideKernel.Moment.every_place_is_an_edge`](../papers/from-inside-2026-12-17/formal/FromInside/Moment.lean#L167) | Every place that is not me is the edge of exactly one stretch of my time. So edges are nothing besides places. Near places are the edges of short stretches, and far ones of long stretches. | — |
| [`InsideKernel.Moment.most_in_the_middle`](../papers/from-inside-2026-12-17/formal/FromInside/Moment.lean#L178) | The clock of a stretch reads most in the middle, and there it reads a quarter of the length. | — |
| [`InsideKernel.Moment.a_note_takes_time_and_energy`](../papers/from-inside-2026-12-17/formal/FromInside/Moment.lean#L184) | A note takes time and energy. A part that weighed things by p weighs them by q after the note. Let its clock be the clock of the stretch from c to d, and let it read what an edge reads: 2 π for each unit of energy, times what… | — |
| [`InsideKernel.Moment.a_moment_within_a_life`](../papers/from-inside-2026-12-17/formal/FromInside/Moment.lean#L196) | There is a moment strictly within the life. The room for notes is finite, and no note lasts half the life. Then some note begins after the life began, lasts, and ends before the life ends. | — |
| [`InsideKernel.Moment.the_near_edge_is_there`](../papers/from-inside-2026-12-17/formal/FromInside/Moment.lean#L215) | The near edge and the far edge. An observer has a life from a to b, a finite room for notes, keeps them in order, and no single note lasts half the life. Then there is a moment, from c to d, strictly within the life, and \*… | [inside-moment](claims.md#inside-moment) |
| [`InsideKernel.Moment.the_first_and_the_last_moment`](../papers/from-inside-2026-12-17/formal/FromInside/Moment.lean#L223) | The first moment and the last one are different. A moment that begins as the life begins, or ends as the life ends, shares an end with it, and then there is no loop: nobody comes home. (Unless the moment is the whole life.… | — |
| [`InsideKernel.Moment.two_notes_are_too_few`](../papers/from-inside-2026-12-17/formal/FromInside/Moment.lean#L229) | Two notes are too few. Whoever has room for two notes, and keeps them in order, has a first one and a last one. No moment of theirs lies strictly within the life. | — |
| [`InsideKernel.Moment.three_notes_are_enough`](../papers/from-inside-2026-12-17/formal/FromInside/Moment.lean#L243) | Three notes are enough: one before, one now, one after. So there are observers as the\_near\_edge\_is\_there asks for them. | — |

## FromInside.MyLine

[Open `papers/from-inside-2026-12-17/formal/FromInside/MyLine.lean`](../papers/from-inside-2026-12-17/formal/FromInside/MyLine.lean) · 223 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.MyLine.a_part_and_a_rest`](../papers/from-inside-2026-12-17/formal/FromInside/MyLine.lean#L33) | Everything is a part that can be asked, and a rest that no such question sees. | — |
| [`InsideKernel.MyLine.only_one_part`](../papers/from-inside-2026-12-17/formal/FromInside/MyLine.lean#L48) | The part is the only one. | — |
| [`InsideKernel.MyLine.can_be_asked`](../papers/from-inside-2026-12-17/formal/FromInside/MyLine.lean#L57) | What is the same under all that is hidden can be asked. (Von Neumann's double commutant, in a finite room.) | — |
| [`InsideKernel.MyLine.hidden_from_all`](../papers/from-inside-2026-12-17/formal/FromInside/MyLine.lean#L95) | What is hidden from the questions is hidden from all that can be made out of them. | — |
| [`InsideKernel.MyLine.what_I_can_ask`](../papers/from-inside-2026-12-17/formal/FromInside/MyLine.lean#L100) | What I can ask is all that is the same under what is hidden from me. | — |
| [`InsideKernel.MyLine.the_last_link`](../papers/from-inside-2026-12-17/formal/FromInside/MyLine.lean#L107) | The last link, exactly. Let all my questions lie in the ball B. Then they make up the whole ball if and only if nothing that is hidden from me touches the ball. | [inside-lopsided](claims.md#inside-lopsided) |
| [`InsideKernel.MyLine.nothing_hidden_iff`](../papers/from-inside-2026-12-17/formal/FromInside/MyLine.lean#L111) | If the ball is all there is: everything can be asked if and only if only the trivial is hidden. | — |
| [`InsideKernel.MyLine.nothing_left_out_iff_no_twins`](../papers/from-inside-2026-12-17/formal/FromInside/MyLine.lean#L119) | Twins. Everything can be asked if and only if no two different worlds answer alike to all that I can ask. | — |
| [`InsideKernel.MyLine.alike_on_both_sides`](../papers/from-inside-2026-12-17/formal/FromInside/MyLine.lean#L163) | Alike on both sides. Let a mirror leave each of my questions alone, and let the web be the same before the mirror and behind it. Then, however long the note, whatever I can ask is the same in the mirror. | [inside-lopsided](claims.md#inside-lopsided) |
| [`InsideKernel.MyLine.left_is_never_told_from_right`](../papers/from-inside-2026-12-17/formal/FromInside/MyLine.lean#L174) | So a world and its mirror image answer alike, and if the mirror does anything at all, something is left out for ever. | — |
| [`InsideKernel.MyLine.longer_asks_no_less`](../papers/from-inside-2026-12-17/formal/FromInside/MyLine.lean#L179) | A longer note asks no less. | — |
| [`InsideKernel.MyLine.waiting_helps_only_so_long`](../papers/from-inside-2026-12-17/formal/FromInside/MyLine.lean#L183) | Waiting helps only so long. In a room with card n places there is a number of ticks, at most card n ^ 2, after which no tick brings a question that could not be made before. | — |

## FromInside.Nested

[Open `papers/from-inside-2026-12-17/formal/FromInside/Nested.lean`](../papers/from-inside-2026-12-17/formal/FromInside/Nested.lean) · 335 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Nested.the_ends_stay`](../papers/from-inside-2026-12-17/formal/FromInside/Nested.lean#L29) | The ends are where the clock stands still: there it only makes larger or smaller, at the same rate, and the two go against each other. | — |
| [`InsideKernel.Nested.two_clocks_twice`](../papers/from-inside-2026-12-17/formal/FromInside/Nested.lean#L37) | One clock less the other, done twice, only makes larger or smaller. By how much is how they stand. | — |
| [`InsideKernel.Nested.stand_pos_iff`](../papers/from-inside-2026-12-17/formal/FromInside/Nested.lean#L44) | The number is above nothing exactly if one edge stands strictly within the other. | — |
| [`InsideKernel.Nested.one_way_to_follow`](../papers/from-inside-2026-12-17/formal/FromInside/Nested.lean#L57) | If G done twice only makes larger or smaller, there is one way to follow it and no other. | — |
| [`InsideKernel.Nested.both_twice`](../papers/from-inside-2026-12-17/formal/FromInside/Nested.lean#L98) | — | — |
| [`InsideKernel.Nested.on_the_loop`](../papers/from-inside-2026-12-17/formal/FromInside/Nested.lean#L107) | On the loop: how far round one is at the time t. | — |
| [`InsideKernel.Nested.once_round_leaves_a_sign`](../papers/from-inside-2026-12-17/formal/FromInside/Nested.lean#L124) | Once round leaves a sign. One edge stands strictly within the other, and both clocks run. After one round the sheet has become its own negative. So every place is home, since a place does not notice the sign. But whatever… | [inside-loop](claims.md#inside-loop) |
| [`InsideKernel.Nested.a_loop_iff_one_within_the_other`](../papers/from-inside-2026-12-17/formal/FromInside/Nested.lean#L137) | There is a loop exactly if one edge stands strictly within the other. Two edges are given, not the same, and both clocks run at once. One comes home, up to size and sign, exactly if one edge lies within the other and they… | [inside-loop](claims.md#inside-loop) |
| [`InsideKernel.Nested.on_the_loop_nobody_rests`](../papers/from-inside-2026-12-17/formal/FromInside/Nested.lean#L189) | On the loop nobody stands still. One edge stands strictly within the other. Then no place stays where it is, not the middle and not the far end either. (With one edge alone, two places stay: the\_ends\_stay.) | — |
| [`InsideKernel.Nested.inside_both_there_is_no_loop`](../papers/from-inside-2026-12-17/formal/FromInside/Nested.lean#L201) | It takes one who stands between. Someone who stands inside both edges reads both clocks forwards. Then the two together never make a loop, if one edge lies within the other: done twice they make everything larger. So the loop… | — |
| [`InsideKernel.Nested.from_the_middle_to_the_far_end`](../papers/from-inside-2026-12-17/formal/FromInside/Nested.lean#L210) | From the middle to the far end and back. The inner edge lies at distance 1 round the middle, and the outer one at distance R. Half a round leads from the middle, which is the place 0, to what is infinitely far. (Places are… | — |
| [`InsideKernel.Nested.one_edge_is_the_road_of_the_ball`](../papers/from-inside-2026-12-17/formal/FromInside/Nested.lean#L234) | One edge alone: the sheet of its clock is the road of the ball (road\_of\_the\_ball). From the middle one comes as far as tanh (π t), and never to the edge. | — |
| [`InsideKernel.Nested.only_two_kinds_of_mirror`](../papers/from-inside-2026-12-17/formal/FromInside/Nested.lean#L255) | There are only two kinds of mirror. A mirror reads everything the other way round. Let two looks bring everything back up to one and the same number. Then that number is 1 or -1: a plain mirror, or a turned one. | — |
| [`InsideKernel.Nested.a_plain_mirror_shows_someone_themselves`](../papers/from-inside-2026-12-17/formal/FromInside/Nested.lean#L273) | A plain mirror shows someone themselves. Something in it is its own mirror image. The mirror of an edge is of this kind (Mirror.twice). | — |
| [`InsideKernel.Nested.in_a_turned_mirror_nobody_meets_themselves`](../papers/from-inside-2026-12-17/formal/FromInside/Nested.lean#L282) | In a turned mirror nobody meets themselves. Whatever looks into it sees something that has nothing in common with it. | — |
| [`InsideKernel.Nested.a_look_and_half_a_turn`](../papers/from-inside-2026-12-17/formal/FromInside/Nested.lean#L288) | A look in the mirror and half a turn make the turned mirror out of the plain one, for whatever feels a full turn as a sign (a\_full\_turn\_leaves\_a\_sign). | — |
| [`InsideKernel.Nested.home_or_turned_over`](../papers/from-inside-2026-12-17/formal/FromInside/Nested.lean#L293) | Home, or turned over: there is no third. Take any way that goes along with the mirror of an edge. Let it come home after two goes, up to a number. Then that number is 1 or -1. | — |
| [`InsideKernel.Nested.what_the_mirror_of_an_edge_shows`](../papers/from-inside-2026-12-17/formal/FromInside/Nested.lean#L299) | What the mirror of an edge shows. Looked into straight, it shows someone who is their own image. Looked into after half a turn, by whatever feels a full turn as a sign, it shows nobody themselves: each meets what has nothing… | — |
| [`InsideKernel.Nested.in_the_plain_mirror_a_sheet_stays`](../papers/from-inside-2026-12-17/formal/FromInside/Nested.lean#L307) | In the plain mirror a whole sheet of places stays where it is. | — |
| [`InsideKernel.Nested.the_looker_alone_stays`](../papers/from-inside-2026-12-17/formal/FromInside/Nested.lean#L315) | The looker alone stays. In the turned mirror of the smallest record each way out from the looker becomes the opposite way, and time stays. So of all places only one is where it was: the looker's own. | — |

## FromInside.NoOutside

[Open `papers/from-inside-2026-12-17/formal/FromInside/NoOutside.lean`](../papers/from-inside-2026-12-17/formal/FromInside/NoOutside.lean) · 41 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.NoOutside.nobody_stands_outside`](../papers/from-inside-2026-12-17/formal/FromInside/NoOutside.lean#L18) | Nobody stands outside of everything. It is as obvious as it looks: whoever there is belongs to all that there is. | — |
| [`InsideKernel.NoOutside.the_box_is_there_too`](../papers/from-inside-2026-12-17/formal/FromInside/NoOutside.lean#L21) | And if all there is sits in a larger box, then the box is there too, and it was not all. | — |
| [`InsideKernel.NoOutside.no_list_of_facts`](../papers/from-inside-2026-12-17/formal/FromInside/NoOutside.lean#L24) | The list of facts cannot be written. Three people are each asked one of two questions, and each answer is yes or no. Say that a list holds all six answers beforehand. Then it cannot get all four of these counts right. | [inside-no-list](claims.md#inside-no-list) |
| [`InsideKernel.NoOutside.a_lawful_world_does_it`](../papers/from-inside-2026-12-17/formal/FromInside/NoOutside.lean#L33) | A lawful world does what no list can. Three smallest records, held together, get all four counts right, every time. | [inside-no-list](claims.md#inside-no-list) |

## FromInside.NoTick

[Open `papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean) · 1,373 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.NoTick.after_cons`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L37) | — | — |
| [`InsideKernel.NoTick.before_cons`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L38) | — | — |
| [`InsideKernel.NoTick.after_append`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L39) | — | — |
| [`InsideKernel.NoTick.before_append`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L40) | — | — |
| [`InsideKernel.NoTick.before_is`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L41) | — | — |
| [`InsideKernel.NoTick.sub_meet`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L43) | — | — |
| [`InsideKernel.NoTick.met_mono`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L45) | — | — |
| [`InsideKernel.NoTick.meet_mono`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L47) | — | — |
| [`InsideKernel.NoTick.after_mono`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L49) | — | — |
| [`InsideKernel.NoTick.sub_after`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L54) | — | — |
| [`InsideKernel.NoTick.before_mono`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L59) | — | — |
| [`InsideKernel.NoTick.sub_before`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L60) | — | — |
| [`InsideKernel.NoTick.aside_after`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L65) | — | — |
| [`InsideKernel.NoTick.nobody`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L76) | — | — |
| [`InsideKernel.NoTick.aside_stays`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L81) | — | — |
| [`InsideKernel.NoTick.aside_out`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L86) | — | — |
| [`InsideKernel.NoTick.aside_reverse`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L94) | — | — |
| [`InsideKernel.NoTick.after_one`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L97) | Whoever comes after several comes after one of them. | — |
| [`InsideKernel.NoTick.after_iff_before`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L109) | After me is whoever I am before. | — |
| [`InsideKernel.NoTick.last_new`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L134) | The last meeting at which somebody new comes in. | — |
| [`InsideKernel.NoTick.after_named`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L146) | — | — |
| [`InsideKernel.NoTick.after_same`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L157) | — | — |
| [`InsideKernel.NoTick.before_named`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L162) | — | — |
| [`InsideKernel.NoTick.before_same`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L165) | — | — |
| [`InsideKernel.NoTick.cut_open`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L179) | Every web in which everything lies between can be cut open so. | — |
| [`InsideKernel.NoTick.Last.ab`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L209) | — | — |
| [`InsideKernel.NoTick.Last.met`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L211) | — | — |
| [`InsideKernel.NoTick.Last.mem_meet`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L215) | — | — |
| [`InsideKernel.NoTick.Last.not_in`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L221) | — | — |
| [`InsideKernel.NoTick.Last.in_it`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L229) | Whoever has been met in the list is in it. | — |
| [`InsideKernel.NoTick.Last.aside1`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L236) | b is new: before, it met nobody. | — |
| [`InsideKernel.NoTick.Last.aside2`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L244) | If nothing leads from b to the last look, then b meets nobody any more. | — |
| [`InsideKernel.NoTick.aside_before`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L252) | — | — |
| [`InsideKernel.NoTick.split`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L255) | — | — |
| [`InsideKernel.NoTick.cut_at`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L265) | Where the third look can be: before the meeting l, or after it. | — |
| [`InsideKernel.NoTick.Last.drop`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L275) | If from both of them something leads to the last look, the meeting can be left out: all the others still lie between, and nobody is lost. | — |
| [`InsideKernel.NoTick.Last.leaf`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L315) | If nothing leads from the newcomer to the last look, then the rest is a web in which everything lies between, and the newcomer is not in it. | — |
| [`InsideKernel.NoTick.Last.in_both`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L358) | — | — |
| [`InsideKernel.NoTick.Last.turned1`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L365) | — | — |
| [`InsideKernel.NoTick.Last.turnedl`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L366) | — | — |
| [`InsideKernel.NoTick.Last.turned2`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L368) | — | — |
| [`InsideKernel.NoTick.Last.swap_twice`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L371) | — | — |
| [`InsideKernel.NoTick.Last.flip_after`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L373) | — | — |
| [`InsideKernel.NoTick.Last.flip_before`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L377) | — | — |
| [`InsideKernel.NoTick.Last.flip_before1`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L380) | — | — |
| [`InsideKernel.NoTick.Last.flip`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L392) | The same web, told as if the two had changed places at their meeting. | — |
| [`InsideKernel.NoTick.Last.drop_before`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L432) | — | — |
| [`InsideKernel.NoTick.Last.leaf_before`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L439) | — | — |
| [`InsideKernel.NoTick.Last.leaf_after`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L446) | — | — |
| [`InsideKernel.NoTick.Last.flip_all`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L452) | — | — |
| [`InsideKernel.NoTick.run_nil`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L476) | — | — |
| [`InsideKernel.NoTick.run_cons`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L477) | — | — |
| [`InsideKernel.NoTick.run_append`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L478) | — | — |
| [`InsideKernel.NoTick.link_same`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L480) | — | — |
| [`InsideKernel.NoTick.run_same`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L483) | — | — |
| [`InsideKernel.NoTick.elsewhere`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L496) | A meeting leaves whoever is not at it alone. | — |
| [`InsideKernel.NoTick.run_fixes`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L502) | — | — |
| [`InsideKernel.NoTick.run_stays`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L513) | Meetings of those who are all in S, or all not, do not lead out of S. | — |
| [`InsideKernel.NoTick.reroll_is`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L520) | — | — |
| [`InsideKernel.NoTick.reroll_meeting`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L522) | — | — |
| [`InsideKernel.NoTick.run_named`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L529) | — | — |
| [`InsideKernel.NoTick.reroll_twice`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L536) | — | — |
| [`InsideKernel.NoTick.on_reroll`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L541) | — | — |
| [`InsideKernel.NoTick.run_off`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L559) | — | — |
| [`InsideKernel.NoTick.run_cut`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L563) | — | — |
| [`InsideKernel.NoTick.run_drop`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L568) | A meeting at which nothing happens can be left out. | — |
| [`InsideKernel.NoTick.roll_two`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L572) | — | — |
| [`InsideKernel.NoTick.run_flip`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L577) | To change places at a meeting is to change the names from then on. | — |
| [`InsideKernel.NoTick.step_drop`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L592) | — | — |
| [`InsideKernel.NoTick.step_flip`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L602) | What is so for the web with the names changed is so for the web itself. | — |
| [`InsideKernel.NoTick.site_add`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L634) | — | — |
| [`InsideKernel.NoTick.step_leaf`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L644) | The newcomer who meets one in the web, once, and goes. | — |
| [`InsideKernel.NoTick.numbers`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L692) | If some number that runs smoothly from web to web is not zero in one web, then it is so in almost every web. | — |
| [`InsideKernel.NoTick.det_smooth`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L744) | — | — |
| [`InsideKernel.NoTick.turn_add`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L753) | — | — |
| [`InsideKernel.NoTick.turn_smul`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L759) | — | — |
| [`InsideKernel.NoTick.almost_never`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L767) | Almost never by chance. If in one web only plain numbers fit together, then it is so in almost every web with the same meetings. | — |
| [`InsideKernel.NoTick.plain_of_nobody`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L826) | — | — |
| [`InsideKernel.NoTick.there_is_one`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L833) | In every web. Let every meeting of the list lie after the first look and before the last. Then there is a choice of what happens at the meetings for which the three looks do not fit together by chance, wherever the third is. | — |
| [`InsideKernel.NoTick.on_all`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L933) | — | — |
| [`InsideKernel.NoTick.on_apart`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L936) | — | — |
| [`InsideKernel.NoTick.run_after`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L940) | What happens leads no further than to those who come after. | — |
| [`InsideKernel.NoTick.looks_inside`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L952) | My questions never leave what is in the web, whatever happens at the meetings. | — |
| [`InsideKernel.NoTick.run_back`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L957) | — | — |
| [`InsideKernel.NoTick.run_onto`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L959) | — | — |
| [`InsideKernel.NoTick.seen_hidden`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L964) | — | — |
| [`InsideKernel.NoTick.nobody_else`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L979) | If nothing but plain numbers is hidden from me here, then nothing but what is elsewhere is hidden from me at all. | — |
| [`InsideKernel.NoTick.looks_fill`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L1006) | If nothing fits together by chance, my two looks give away everything. | — |
| [`InsideKernel.NoTick.two_looks_are_enough`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L1032) | Two looks are enough. Take any web of meetings, finite but of any size and any shape, without a tick. Let each meeting lie after my first look and before my last one. Then for almost everything that may happen at the meetings,… | — |
| [`InsideKernel.NoTick.strangers_comm`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L1064) | — | — |
| [`InsideKernel.NoTick.no_order_between_strangers`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L1074) | Between strangers there is no before and after. Two meetings with no record in common can be told in either order, and nothing in the whole web tells which. | [inside-between](claims.md#inside-between) |
| [`InsideKernel.NoTick.put_off`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L1083) | So a meeting can be put off past all meetings of strangers. | — |
| [`InsideKernel.NoTick.any_telling`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L1090) | The list is only a way of telling. Tell the same meetings in any other order, and change only the order of strangers. Then everything that happens is the same. So no tick is shared by all: there is only before and after, along… | — |
| [`InsideKernel.NoTick.lying_sub`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L1142) | — | — |
| [`InsideKernel.NoTick.early_out`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L1148) | — | — |
| [`InsideKernel.NoTick.late_out`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L1160) | — | — |
| [`InsideKernel.NoTick.lying_before`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L1173) | — | — |
| [`InsideKernel.NoTick.told_so`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L1187) | Every web can be told so: first what comes too early for me, then what lies in between, then what comes too late. | — |
| [`InsideKernel.NoTick.lying_after`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L1205) | — | — |
| [`InsideKernel.NoTick.leads_on`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L1231) | — | — |
| [`InsideKernel.NoTick.lying_leads`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L1247) | — | — |
| [`InsideKernel.NoTick.lying_between`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L1265) | — | — |
| [`InsideKernel.NoTick.what_lies_between`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L1268) | My two looks give away what lies between them, and nothing else. Take any web of meetings, and let something lead from my first look, at s, to my last one, at t (as it does if both are at myself). Then whatever happens, I… | [inside-between](claims.md#inside-between) |
| [`InsideKernel.NoTick.the_rest_is_for_others`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L1304) | Then what is hidden from my two looks is just what is left for others. | — |
| [`InsideKernel.NoTick.a_way`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L1315) | — | — |
| [`InsideKernel.NoTick.before_is_felt`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L1340) | Before and after are felt, and nothing else is. Somebody asks at s at the beginning, and somebody at t at the end. If nothing leads from the one to the other, they never disturb each other, whatever happens in the web. If… | [inside-between](claims.md#inside-between) |

## FromInside.OneMore

[Open `papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean) · 467 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.OneMore.a_number_says`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L28) | A single number says whether anything is lost. | — |
| [`InsideKernel.OneMore.a_little`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L50) | If nothing is lost that would not be found again at the first small step, then a small step loses nothing. | — |
| [`InsideKernel.OneMore.pass_pass`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L94) | — | — |
| [`InsideKernel.OneMore.star_pass`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L100) | — | — |
| [`InsideKernel.OneMore.rest_rest`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L108) | — | — |
| [`InsideKernel.OneMore.star_rest`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L114) | — | — |
| [`InsideKernel.OneMore.half_is`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L128) | — | — |
| [`InsideKernel.OneMore.roll_star`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L130) | — | — |
| [`InsideKernel.OneMore.roll_roll`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L137) | — | — |
| [`InsideKernel.OneMore.half_does`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L147) | What it does in the whole room. | — |
| [`InsideKernel.OneMore.left_single`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L168) | — | — |
| [`InsideKernel.OneMore.right_single`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L173) | — | — |
| [`InsideKernel.OneMore.all_single`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L178) | — | — |
| [`InsideKernel.OneMore.site_single`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L183) | — | — |
| [`InsideKernel.OneMore.seen_is`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L195) | — | — |
| [`InsideKernel.OneMore.seen_comm`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L197) | — | — |
| [`InsideKernel.OneMore.seen_on`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L208) | It tells nothing about the record at b any more. | — |
| [`InsideKernel.OneMore.seen_through`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L215) | — | — |
| [`InsideKernel.OneMore.seen_mul_left`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L219) | — | — |
| [`InsideKernel.OneMore.seen_mul_right`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L223) | — | — |
| [`InsideKernel.OneMore.seen_one`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L227) | — | — |
| [`InsideKernel.OneMore.seen_elsewhere`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L234) | — | — |
| [`InsideKernel.OneMore.only_about_it`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L238) | If the others see only numbers, it was about the record at b and nothing else. | — |
| [`InsideKernel.OneMore.put_together`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L255) | Everything is made of what the others see and of the record at b itself. | — |
| [`InsideKernel.OneMore.both_single`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L261) | — | — |
| [`InsideKernel.OneMore.roll_is`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L284) | To change places is to hand over every value. | — |
| [`InsideKernel.OneMore.roll_moves`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L294) | — | — |
| [`InsideKernel.OneMore.roll_moves'`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L299) | — | — |
| [`InsideKernel.OneMore.seen_roll`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L302) | — | — |
| [`InsideKernel.OneMore.handed_over`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L314) | What a little change of places hands over. | — |
| [`InsideKernel.OneMore.site_inj`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L318) | — | — |
| [`InsideKernel.OneMore.plain_site`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L325) | — | — |
| [`InsideKernel.OneMore.plain_zero`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L330) | What is a plain number and has no trace is nothing. | — |
| [`InsideKernel.OneMore.alone`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L335) | — | — |
| [`InsideKernel.OneMore.grows`](../papers/from-inside-2026-12-17/formal/FromInside/OneMore.lean#L355) | A web grows by one meeting. Take a first look, a last look, and a third one in between. Say that three things fit together if what is hidden from the first look, what is hidden from the last one, and something at the third add… | — |

## FromInside.OwnTime

[Open `papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean) · 414 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.OwnTime.own_append`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L26) | — | — |
| [`InsideKernel.OwnTime.own_nil`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L28) | — | — |
| [`InsideKernel.OwnTime.own_cons`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L31) | — | — |
| [`InsideKernel.OwnTime.alone_so_far`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L35) | Whoever meets nobody stays by themselves. | — |
| [`InsideKernel.OwnTime.heard_by_meeting`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L42) | Whoever has heard of somebody else has met somebody. | — |
| [`InsideKernel.OwnTime.one_after_the_other`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L59) | Two such stretches can be told one after the other. | — |
| [`InsideKernel.OwnTime.leads_on_to`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L82) | What leads to you, and from you to them, leads to them. | — |
| [`InsideKernel.OwnTime.my_moment`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L87) | There is a place in the list for each of my moments. | — |
| [`InsideKernel.OwnTime.on_my_line`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L103) | On my own line, before and after is my own count. | — |
| [`InsideKernel.OwnTime.not_past_the_end`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L114) | — | — |
| [`InsideKernel.OwnTime.an_echo_takes_time`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L121) | Before and after never go round. If something leads from me to you and back, I have not become younger, and if you are not me, I have met others at least twice. | — |
| [`InsideKernel.OwnTime.last_sent`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L140) | — | — |
| [`InsideKernel.OwnTime.first_heard`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L143) | — | — |
| [`InsideKernel.OwnTime.sent_is`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L146) | — | — |
| [`InsideKernel.OwnTime.heard_is`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L151) | — | — |
| [`InsideKernel.OwnTime.two_numbers`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L155) | Two numbers tell me where you are. Your moment lies between two looks of mine exactly if I looked first no later than I could still reach it, and last no sooner than I could hear of it. | — |
| [`InsideKernel.OwnTime.here_is_where_no_echo_is`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L159) | I am where the echo takes no time. Everybody else is at least two meetings away, there and back. | — |
| [`InsideKernel.OwnTime.a_way_round_is_never_quicker`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L174) | A way round is never quicker. Whatever goes to you by way of somebody else does not reach you before the first news does. | — |
| [`InsideKernel.OwnTime.all_at_once`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L193) | — | — |
| [`InsideKernel.OwnTime.all_of_it_is_felt`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L204) | Everybody can find it all out. For almost everything that may happen at the meetings, my moment disturbs yours exactly if something leads from mine to yours, and that for all moments of everybody at once. So how far you are,… | — |
| [`InsideKernel.OwnTime.one_record_more`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L227) | A question about one record more is a little table of questions about the others. | — |
| [`InsideKernel.OwnTime.how_many_there_are`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L260) | How much there is to ask tells how many there are. Each record more makes it as many times larger. | — |
| [`InsideKernel.OwnTime.two_looks_count_them`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L272) | My two looks count them. For almost everything that may happen at the meetings, the size of what my two looks can be made into tells how many records meet between them. Whoever waits longer can so find out how fast that number… | — |
| [`InsideKernel.OwnTime.first_meeting`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L303) | — | — |
| [`InsideKernel.OwnTime.i_count_what_the_wall_shows`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L314) | With a shared tick, what I count is what the wall clock shows. | — |
| [`InsideKernel.OwnTime.a_tick_leaves_no_twins`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L326) | With a tick that all share, nobody comes home younger. Two who part and meet again have counted the same. | — |
| [`InsideKernel.OwnTime.twins_tell_there_is_no_tick`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L332) | So if one of them has counted more, there is no tick that all share. | — |
| [`InsideKernel.OwnTime.one_may_come_home_younger`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L338) | — | — |
| [`InsideKernel.OwnTime.Alike.one_factor`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L373) | — | — |
| [`InsideKernel.OwnTime.Alike.own_time_is_the_root`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L376) | Own time is the root of the two looks. I send at s by my count, and hear back at r. Then you counted the root of s times r when my look reached you. | [inside-own-time](claims.md#inside-own-time) |
| [`InsideKernel.OwnTime.Alike.only_one_count_is_fair`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L381) | Only one count is fair to both. Let you count c times as fast. Then my looks reach you at c \* f s, and yours reach me at f (s / c). That is one rule for both only if c is one. | — |
| [`InsideKernel.OwnTime.Alike.everybody_finds_the_same`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L395) | Everybody finds the same. Somebody between us passes on my looks and yours. What I sent at s they have at f s, and what they hear at x I hear at f x. Their two looks at you are other numbers than mine, and the product is the same. | — |
| [`InsideKernel.OwnTime.Alike.whoever_went_is_younger`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L398) | Whoever went and came back is younger. Go away steadily until my look from s reaches you, and come back the same way. You come home when I count s and f (f s) together, and you have counted twice f s. That is never more, and… | — |
| [`InsideKernel.OwnTime.Alike.in_a_web`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L404) | In a web. Let two numbers of mine say where your moment is: the last look that it can have heard of, and the first that can tell me of it. If we see each other alike, then your own count at that moment is the root of their… | — |
| [`InsideKernel.OwnTime.Alike.own_time_is_what_is_shared`](../papers/from-inside-2026-12-17/formal/FromInside/OwnTime.lean#L408) | The root of the two looks is what is shared with the rest. A step takes t and goes as far as r. So its moment is sent at t - r and heard at t + r. Let a whole of two smallest records, ψ, be such that the one side can tell this… | — |

## FromInside.Pairs

[Open `papers/from-inside-2026-12-17/formal/FromInside/Pairs.lean`](../papers/from-inside-2026-12-17/formal/FromInside/Pairs.lean) · 431 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.Pairs.met_in_the_mirror`](../papers/from-inside-2026-12-17/formal/FromInside/Pairs.lean#L23) | A step forward on this side, met from the other side, is met just as well if both are seen in the mirror and the step goes back. | — |
| [`InsideKernel.Pairs.in_the_mirror_a_step_is_a_step_back`](../papers/from-inside-2026-12-17/formal/FromInside/Pairs.lean#L123) | In the mirror, a step is a step back. A clock and a mirror are given, and steps along a ray of light that turn one way only. Let steps lead inward, and let the marks of this side be enough to build everything. Then the mirror… | — |
| [`InsideKernel.Pairs.inward_iff_pace_and_mirror`](../papers/from-inside-2026-12-17/formal/FromInside/Pairs.lean#L159) | Inward says it all. With nothing put in about the mirror: steps lead inward exactly if two things hold together. The clock draws them in by exp (-2 π t), and the mirror turns them into their opposites. (inward\_iff\_two\_pi had… | — |
| [`InsideKernel.Pairs.two_mirrors_make_a_step`](../papers/from-inside-2026-12-17/formal/FromInside/Pairs.lean#L167) | Two mirrors make a step. Look into the mirror of one cut, and then into the mirror of the same cut moved by a. What you see has been moved by 2 a, and is mirrored no more. The other way round it has been moved back. So whoever… | — |
| [`InsideKernel.Pairs.worths_multiply`](../papers/from-inside-2026-12-17/formal/FromInside/Pairs.lean#L188) | One number crosses, inside, outside and from the one to the other: numbers multiply where places come together. | — |
| [`InsideKernel.Pairs.inside_iff_positive`](../papers/from-inside-2026-12-17/formal/FromInside/Pairs.lean#L197) | Its sign says on which side of the edge one is. | — |
| [`InsideKernel.Pairs.upside_down_is_the_other_side`](../papers/from-inside-2026-12-17/formal/FromInside/Pairs.lean#L207) | Upside down is the other side. Turn a place inside out, and only the sign of its number changes. | — |
| [`InsideKernel.Pairs.its_size_is_the_time`](../papers/from-inside-2026-12-17/formal/FromInside/Pairs.lean#L218) | Its size is the time on the clock. At the time t the road is at tanh (π t) (road\_of\_the\_ball), and the number is exp (2 π t). | — |
| [`InsideKernel.Pairs.two_outsides_make_an_inside`](../papers/from-inside-2026-12-17/formal/FromInside/Pairs.lean#L232) | Two that are outside come together inside. | — |
| [`InsideKernel.Pairs.whatever_number_crosses_is_the_time`](../papers/from-inside-2026-12-17/formal/FromInside/Pairs.lean#L239) | Whatever number crosses, it is the time. Let some number of the places add where places come together, and let it change without jumps along the road. Then it is the time of the clock, in some unit. | — |
| [`InsideKernel.Pairs.times_add`](../papers/from-inside-2026-12-17/formal/FromInside/Pairs.lean#L257) | At the road of the ball, times add where places come together. | — |
| [`InsideKernel.Pairs.each_place_has_its_time`](../papers/from-inside-2026-12-17/formal/FromInside/Pairs.lean#L275) | Each place inside has its time, and only one. | — |
| [`InsideKernel.Pairs.stay_inside`](../papers/from-inside-2026-12-17/formal/FromInside/Pairs.lean#L285) | Two places inside come together inside. | — |
| [`InsideKernel.Pairs.together_at`](../papers/from-inside-2026-12-17/formal/FromInside/Pairs.lean#L296) | — | — |
| [`InsideKernel.Pairs.on_the_road_loops_close`](../papers/from-inside-2026-12-17/formal/FromInside/Pairs.lean#L299) | On the road of the ball every small loop closes. | — |
| [`InsideKernel.Pairs.the_number_of_the_road_is_the_time`](../papers/from-inside-2026-12-17/formal/FromInside/Pairs.lean#L311) | So a number is born there, and it is the time. Nothing is put in but how places come together. Loops close on the road, so the places can be added like numbers (loops\_make\_a\_number). And whichever number of this kind one… | — |
| [`InsideKernel.Pairs.the_number_grows_steadily`](../papers/from-inside-2026-12-17/formal/FromInside/Pairs.lean#L336) | The number grows steadily. Whatever obeys the plus law x' = 1 - x², inside or outside, its number grows by the same rule: twice itself. | — |
| [`InsideKernel.Pairs.from_above_only_the_sign_changes`](../papers/from-inside-2026-12-17/formal/FromInside/Pairs.lean#L345) | The law from above is the same road with the other sign. uhl\_from\_above comes down to the edge from outside. Its number is the number of the road inside, with a minus. So inside and outside are one road, read with the two… | — |
| [`InsideKernel.Pairs.a_ring_has_a_view_iff`](../papers/from-inside-2026-12-17/formal/FromInside/Pairs.lean#L359) | A ring has a view from outside exactly if nothing is left over once round. Each link says how to get from one place to the next. twist\_obstructs is one half of this, for links that only say \*same\* or \*opposite\*. It holds for… | — |
| [`InsideKernel.Pairs.a_ring_can_be_filled_in_iff`](../papers/from-inside-2026-12-17/formal/FromInside/Pairs.lean#L399) | So the links of a ring can be filled in. Say how to get from each place to every other, so that it never matters by which way one goes (outside\_view\_iff). That can be done exactly if nothing is left over once round. | — |
| [`InsideKernel.Pairs.the_twist_is_the_only_obstacle`](../papers/from-inside-2026-12-17/formal/FromInside/Pairs.lean#L410) | The twist is the only obstacle. Each link of a ring says \*same\* or \*opposite\*. twist\_obstructs: if the signs multiply to -1, there is no shared convention. And that is all that can stand in the way. | — |

## FromInside.SeeingAlike

[Open `papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean) · 585 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.SeeingAlike.a_row_can_be_told`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L29) | — | — |
| [`InsideKernel.SeeingAlike.Told.earlier`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L38) | — | — |
| [`InsideKernel.SeeingAlike.Told.later`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L46) | — | — |
| [`InsideKernel.SeeingAlike.after_meeting`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L54) | — | — |
| [`InsideKernel.SeeingAlike.before_meeting`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L59) | — | — |
| [`InsideKernel.SeeingAlike.the_row_lies_between`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L63) | All of it lies between two looks: one at the first record that goes the one way, before anything happens, and one at the last of them, when all is over. | — |
| [`InsideKernel.SeeingAlike.happenings_and_records`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L77) | How much happens is a product, and how many are there is a sum. Between the two looks there are as many meetings as the one kind times the other, and as many records as the one kind and the other together. | — |
| [`InsideKernel.SeeingAlike.Body.own_is`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L116) | — | — |
| [`InsideKernel.SeeingAlike.first_news`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L121) | — | — |
| [`InsideKernel.SeeingAlike.steady_is_alike`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L135) | — | — |
| [`InsideKernel.SeeingAlike.bodies_see_each_other_alike`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L138) | You see me as I see you. Two bodies go steadily in a row that has a rest of its own, and each counts the root of how much happens. Then one rule holds for both: what the one sends at its own count s reaches the other at its… | [inside-own-time](claims.md#inside-own-time) |
| [`InsideKernel.SeeingAlike.a_stretch_changes_nothing`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L149) | A stretch makes any body the one at rest. It lets more of the one kind go by and fewer of the other. It changes neither what comes before what, nor how much happens between two moments. | — |
| [`InsideKernel.SeeingAlike.any_body_can_be_at_rest`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L154) | — | — |
| [`InsideKernel.SeeingAlike.counting_records_finds_the_rest`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L172) | Only whoever counts the records they meet can find the rest of the web. For each unit of own time one meets at least two, and just two only at rest. It is like the glow of the sky, which tells everybody how they go through it. | — |
| [`InsideKernel.SeeingAlike.a_moving_body_is_shorter`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L184) | A body that its own echo holds together is shorter when it goes. Its far end goes the same way, p ahead by the one kind and q behind by the other. Its echo, there and back, takes q / b + p / a. Let as much happen between… | — |
| [`InsideKernel.SeeingAlike.quad_two`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L219) | — | — |
| [`InsideKernel.SeeingAlike.never_below_iff`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L228) | When a table of two is never below nothing. | — |
| [`InsideKernel.SeeingAlike.in_numbers`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L248) | Let one of the two be at rest. Then both questions are about four numbers. | — |
| [`InsideKernel.SeeingAlike.two_weights`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L268) | The two weights of a table of two, the smaller and the greater. | — |
| [`InsideKernel.SeeingAlike.one_comparison`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L282) | Whether news has come is one comparison: with the smaller weight for the one, with the greater for the other. | — |
| [`InsideKernel.SeeingAlike.in_weights`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L310) | Both questions at once, as two comparisons. The product of u and w is the determinant of Y. | — |
| [`InsideKernel.SeeingAlike.alike_three_ways`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L320) | You see me as I see you, three ways across. A moment of a body that goes steadily is a table of two, as every step is. Let the units of two bodies have the same own time. Then the kth moment of yours can have heard of my first… | — |
| [`InsideKernel.SeeingAlike.alike_only_then`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L334) | And only then. If we see each other alike, then our units have the same own time. | — |
| [`InsideKernel.SeeingAlike.in_numbers_rest`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L348) | — | — |
| [`InsideKernel.SeeingAlike.something_happens`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L355) | — | — |
| [`InsideKernel.SeeingAlike.how_much_happens_three_ways`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L376) | How much happens is the fourth power of own time. Let there be as many meetings in each equal stretch of the web. Then how much happens between the parting and the moment X goes by the own time of X alone, and not by how fast… | — |
| [`InsideKernel.SeeingAlike.alike_exactly_if_equally_much_happens`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L417) | You see me as I see you exactly if equally much happens. Two bodies go steadily, anyhow, with three ways across. Each has a unit of its own. They see each other alike exactly if as much happens in the unit of the one as in the… | — |
| [`InsideKernel.SeeingAlike.how_its_wave_turns`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L439) | How its wave turns in a tick. The wave comes back as itself, turned by w, exactly if cos w = cos m \* cos k. | — |
| [`InsideKernel.SeeingAlike.cos_turn`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L457) | — | — |
| [`InsideKernel.SeeingAlike.sin_turn_sq`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L461) | — | — |
| [`InsideKernel.SeeingAlike.sin_turn_pos`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L466) | — | — |
| [`InsideKernel.SeeingAlike.speed_is_its_speed`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L474) | The speed is how the turn in a tick changes with the turn from place to place. So a bundle of near waves goes with it. | — |
| [`InsideKernel.SeeingAlike.what_is_exact`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L484) | What is exact. Let the body go with speed v. Then sin m = √(1 - v ^ 2) \* sin w, for every m and every wave. So it never goes as fast as light. | — |
| [`InsideKernel.SeeingAlike.near_sin`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L492) | — | — |
| [`InsideKernel.SeeingAlike.near_cos`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L503) | — | — |
| [`InsideKernel.SeeingAlike.the_rest_is_small`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L509) | — | — |
| [`InsideKernel.SeeingAlike.its_own_clock_goes_slow`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L539) | Its own clock goes slow as Einstein says, the nearer the less it turns in a tick. Along its way its wave turns by w - k \* v in a tick. At rest it turns by m. The two differ by the factor √(1 - v ^ 2), up to three times the… | — |
| [`InsideKernel.SeeingAlike.its_wave_counts_what_happens`](../papers/from-inside-2026-12-17/formal/FromInside/SeeingAlike.lean#L573) | Its wave counts how much happens. Its wave turns by w in a tick, and a bundle of near waves goes with speed v. Such a body meets 1 + v of the one kind and 1 - v of the other in a tick. In T ticks its wave turns, along its own… | — |

## FromInside.TwoBodies

[Open `papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean) · 710 lines

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`InsideKernel.TwoBodies.weight_is`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L31) | — | — |
| [`InsideKernel.TwoBodies.times_mine`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L45) | — | — |
| [`InsideKernel.TwoBodies.mine_times`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L53) | — | — |
| [`InsideKernel.TwoBodies.square_apart`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L63) | — | — |
| [`InsideKernel.TwoBodies.the_gap`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L68) | — | — |
| [`InsideKernel.TwoBodies.all_my_questions`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L72) | All my questions against one thing: its weight counted twice over for each of my sides, less what of it is alike for all of them. | — |
| [`InsideKernel.TwoBodies.in_either_order`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L115) | — | — |
| [`InsideKernel.TwoBodies.weight_moved`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L119) | — | — |
| [`InsideKernel.TwoBodies.all_your_questions`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L123) | The same for your questions. | — |
| [`InsideKernel.TwoBodies.weight_kept`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L132) | — | — |
| [`InsideKernel.TwoBodies.weight_of_yours`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L138) | — | — |
| [`InsideKernel.TwoBodies.weight_of_mine`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L142) | — | — |
| [`InsideKernel.TwoBodies.yours_after`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L149) | — | — |
| [`InsideKernel.TwoBodies.mine_after`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L163) | — | — |
| [`InsideKernel.TwoBodies.left_of_yours`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L176) | — | — |
| [`InsideKernel.TwoBodies.left_of_mine`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L182) | — | — |
| [`InsideKernel.TwoBodies.either_way_round`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L189) | — | — |
| [`InsideKernel.TwoBodies.how_strongly`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L195) | How strongly I disturb you, in one number. | — |
| [`InsideKernel.TwoBodies.as_you_on_me_so_I_on_you`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L201) | As you act on me, so I on you. Whatever happens between two, the one disturbs the other exactly as strongly as the other disturbs the one, when all questions are counted. It holds for two of any sizes. | [inside-two-bodies](claims.md#inside-two-bodies) |
| [`InsideKernel.TwoBodies.weight_zero`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L208) | — | — |
| [`InsideKernel.TwoBodies.weight_nonneg`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L216) | — | — |
| [`InsideKernel.TwoBodies.not_at_all`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L219) | I do not disturb you at all exactly if nothing I ask before can be told from anything you ask afterwards. | — |
| [`InsideKernel.TwoBodies.alone_is_as_before`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L260) | The body alone is the body in a row of before. | — |
| [`InsideKernel.TwoBodies.they_act_only_where_they_meet`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L269) | Where they do not meet, each goes as if it were alone. | — |
| [`InsideKernel.TwoBodies.what_the_one_gains_the_other_loses`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L282) | What the one gains, the other loses. A meeting may change the way of each. The way of their middle it never changes. | — |
| [`InsideKernel.TwoBodies.alike_they_stay`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L305) | — | — |
| [`InsideKernel.TwoBodies.held_middle`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L318) | — | — |
| [`InsideKernel.TwoBodies.held_on`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L320) | — | — |
| [`InsideKernel.TwoBodies.held_alike`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L325) | — | — |
| [`InsideKernel.TwoBodies.held_back`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L336) | — | — |
| [`InsideKernel.TwoBodies.the_pair_comes_back`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L343) | A pair holds. If the turns L, E, G fit together, a tick gives the pair back as it was, turned by L. | — |
| [`InsideKernel.TwoBodies.the_turns_fit`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L422) | — | — |
| [`InsideKernel.TwoBodies.how_it_fades`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L445) | How fast it fades. | — |
| [`InsideKernel.TwoBodies.it_stays_near`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L471) | — | — |
| [`InsideKernel.TwoBodies.they_hold`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L481) | — | — |
| [`InsideKernel.TwoBodies.there_is_a_turn`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L508) | — | — |
| [`InsideKernel.TwoBodies.not_all_the_way`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L515) | — | — |
| [`InsideKernel.TwoBodies.lighter_than_its_parts`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L521) | Any meeting that turns at all can hold two together. And the pair at rest turns less than its two parts at rest. | [inside-two-bodies](claims.md#inside-two-bodies) |
| [`InsideKernel.TwoBodies.never_empty`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L546) | — | — |
| [`InsideKernel.TwoBodies.one_turn_for_both`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L549) | — | — |
| [`InsideKernel.TwoBodies.the_rest_is_a_rest`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L574) | — | — |
| [`InsideKernel.TwoBodies.the_pair_is_one_body`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L581) | The pair is one body. Its turn in a tick is the turn of one body with a rest of its own, by the law of one body alone, less what is the same at every tick. | [inside-two-bodies](claims.md#inside-two-bodies) |
| [`InsideKernel.TwoBodies.a_pair_on_its_way`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L616) | A pair on its way: if the meeting turns enough for its way, it holds, and goes as one body. At rest any meeting is enough. | — |
| [`InsideKernel.TwoBodies.at_rest`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L622) | — | — |
| [`InsideKernel.TwoBodies.what_it_weighs`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L624) | — | — |
| [`InsideKernel.TwoBodies.apart_they_turn_more`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L632) | Two bodies that are not held turn at least as much as both at rest, whatever their ways. So a held pair at rest has less than any two such bodies that go apart, and cannot come apart into them by itself. | — |
| [`InsideKernel.TwoBodies.one_of_each_turns_nothing`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L640) | The wave of a body can also turn back instead of on. One of each kind, with ways that make up for each other, turn nothing together. So a held pair at rest has less than two that both turn on, and more than one of each. With a… | — |
| [`InsideKernel.TwoBodies.steady_is_small`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L643) | What is the same at every tick is small. | — |
| [`InsideKernel.TwoBodies.the_pair_keeps_its_own_time`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L657) | The pair keeps its own time. Its turn along its own way is that of a body at rest, slowed as for one body, less what is the same at every tick. The pair is never as fast as light. | — |
| [`InsideKernel.TwoBodies.a_meeting_loses_nothing`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L674) | — | — |
| [`InsideKernel.TwoBodies.how_a_meeting_disturbs`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L682) | How strongly a meeting lets each disturb the other. | — |
| [`InsideKernel.TwoBodies.what_holds_them`](../papers/from-inside-2026-12-17/formal/FromInside/TwoBodies.lean#L705) | What a pair turns at rest is told by how strongly the meeting lets each disturb the other. | — |
