# The library *FromInside*

Lean 4 (v4.37.0-rc2) with Mathlib. It stands on [the library of The One Law](../../one-law-2026-12-17/formal/README.md), *InsideKernel*, which it takes from the folder beside it.

**682 theorems in 21 files.** No gap (`sorry`), no axiom beyond Lean's standard three (`propext`, `Classical.choice`, `Quot.sound`). Many of them are small steps on the way to one that matters. [Every theorem in words](THEOREMS.md).

## Build

```sh
cd papers/from-inside-2026-12-17/formal
lake exe cache get
lake build
lake env lean Audit.lean
```

The last command lists the axioms behind every theorem. [A workflow on GitHub](../../../.github/workflows/from-inside.yml) does all this from scratch after each change, audits the list, and replays the proofs through Lean's kernel a second time.

## The files

Each stands on those above it.

| File | Theorems | What it is about | Begin with |
| --- | ---: | --- | --- |
| [`FromTheLaw`](FromInside/FromTheLaw.lean) | 90 | The law and gravity in one web of finite rooms | `gravity_in_a_lawful_web`, `the_bet_stands_free` |
| [`Closed`](FromInside/Closed.lean) | 38 | What the law leaves open, shown by lawful worlds that differ | `two_lights_are_lawful`, `nothing_anywhere_foretold_it` |
| [`Arrow`](FromInside/Arrow.lean) | 6 | The arrow of a part, read off one question | `the_arrow_shows_in_one_question` |
| [`Pairs`](FromInside/Pairs.lean) | 21 | What a mirror does to a step | `in_the_mirror_a_step_is_a_step_back` |
| [`Mirrors`](FromInside/Mirrors.lean) | 19 | A step that loses nothing is two looks in a mirror | `two_mirrors_iff_nothing_is_lost` |
| [`LightEdge`](FromInside/LightEdge.lean) | 28 | What the clock of an edge of light reads | `the_clock_reads_energy`, `gravity_by_the_clocks` |
| [`Nested`](FromInside/Nested.lean) | 20 | One edge within another, and the loop that this makes | `a_loop_iff_one_within_the_other` |
| [`Moment`](FromInside/Moment.lean) | 15 | Some ordered note lasts a while | `to_be_a_point_takes_endless_room` |
| [`MyLine`](FromInside/MyLine.lean) | 12 | What I can ask without leaving my line | `alike_on_both_sides` |
| [`Almost`](FromInside/Almost.lean) | 17 | What holds for almost everything that may happen | `near_it_all_the_same` |
| [`Meetings`](FromInside/Meetings.lean) | 18 | Things that meet, and things that only pass | `the_same_light_and_a_looker_alike_on_both_sides` |
| [`Larger`](FromInside/Larger.lean) | 26 | The same, for webs of any size | `in_almost_every_larger_web` |
| [`AnyShape`](FromInside/AnyShape.lean) | 38 | A space of any shape, and how far you are | `how_far_you_are` |
| [`OneMore`](FromInside/OneMore.lean) | 35 | One more record, for webs without a shape | `grows` |
| [`NoTick`](FromInside/NoTick.lean) | 106 | No shape and no shared tick. Before, after and between are read from who disturbs whom | `what_lies_between`, `before_is_felt` |
| [`OwnTime`](FromInside/OwnTime.lean) | 35 | How far and how long, without a place or a tick | `own_time_is_the_root` |
| [`SeeingAlike`](FromInside/SeeingAlike.lean) | 38 | Who is at rest? Nobody can tell | `bodies_see_each_other_alike` |
| [`AllRound`](FromInside/AllRound.lean) | 32 | Three ways across: light nearly alike all round, and a body that keeps its own time | `light_goes_nearly_alike`, `a_body_keeps_its_own_time` |
| [`TwoBodies`](FromInside/TwoBodies.lean) | 52 | Two that meet, and two that hold | `as_you_on_me_so_I_on_you`, `the_pair_is_one_body` |
| [`FromAfar`](FromInside/FromAfar.lean) | 32 | Two that never meet, and what goes to and fro | `the_pull_counts_the_ways` |
| [`NoOutside`](FromInside/NoOutside.lean) | 4 | Nobody stands outside, and the list of facts cannot be written | `no_list_of_facts` |

## What it does not show

Lean shows that the statement follows from its premises. It does not show that nature meets them, nor that the plain sentence beside a theorem says the same as the theorem. The limits of each part stand in [Observers in space](../OBSERVERS_IN_SPACE.md#what-is-not-shown) and in [What is left](../WHAT_IS_LEFT.md).
