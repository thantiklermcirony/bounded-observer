# Gravity in a lawful web: what is solved, and what is not

17 December 2026. Not peer reviewed. *The paper* below is [The One Law](../one-law-2026-12-17/THE_ONE_LAW.md). The proofs: [`FromTheLaw.lean`](formal/FromInside/FromTheLaw.lean) (90 theorems), [`Closed.lean`](formal/FromInside/Closed.lean) (38) and [`LightEdge.lean`](formal/FromInside/LightEdge.lean) (28), with the three usual axioms and no gaps. [`check_lawful_gravity.py`](checks/check_lawful_gravity.py), [`check_closed.py`](checks/check_closed.py) and [`check_light_edge.py`](checks/check_light_edge.py) check the main steps with plain numbers. An AI reader whose job was to break it attacked two versions. The last changes have not been attacked.

## The gap

In the paper the law and the road to gravity never met in Lean. The law says that every room is finite. The road to gravity used a cut with endless room. And four more things were put in by hand: that an empty ball is as unsure as it can be, how the clock of a ball goes, the number 2π, and that the inside and the edge can be weighed apart.

## What is solved

1. **One web, one account.** The interval, loops, movers, edges, chances, clocks and doubt are all worked out from what round trips leave, in one web that obeys the law (`gravity_in_a_lawful_web`).
2. **No endless room.** Every room is finite. Ten who move are enough, they can be had in finite rooms, and errors stay small: at most 60 ε / (π η) (`nearly_is_enough`, `any_steps_are_lawful`).
3. **The balance is exact.** What the clock in a ball reads, and the doubt that its edge has room for, always make up the same whole (`the_edge_pays_exactly`). An empty ball cannot be packed tighter (`empty_is_fullest`), if *empty* means that nothing is known but that the ball is there.
4. **One table and kept content come out.** Neither is put in.
5. **One strength for all kinds of content**, if energy is kept and the kinds trade energy with each other (`one_rate_for_all_kinds`). This has been measured: aluminium and iron in the Moon pull alike to 4 parts in 10^14 ([Singh and others](https://arxiv.org/abs/2212.09407)).
6. **There is such a world**: finite rooms, matter at rest, and Einstein's equation (`a_lawful_world_with_gravity`). What is done in its balls was chosen to fit.

7. **What the clocks read is energy.** For an exact edge of light, moving the edge by one step costs its clock 2π for each unit of energy (`the_clock_reads_energy`). Energy means what drives the steps. Nobody puts in the 2π. So what bends light is what moves things.

## What is not solved, and cannot be from the law alone

> **The bet: echoes count links.** Count how much doubt an edge has room for, link by link. Time how large it is by echoes. The two change in step, at one rate, for everyone who moves.

This bet is exactly as strong as Einstein's equation, to first order beside rest. It restates gravity in terms of doubt and edges. It gives no reason for it. And it stands free of the law (`the_bet_stands_free`): in one and the same lawful web, with everything else kept, it can hold and it can fail. So nobody will ever prove it from the law. It is to the law what the parallel postulate is to the rest of Euclid, who is mocked elsewhere in this repository and was right about that.

Also still put in:

- One light. Four counts name a place. Small loops leave no gap.
- Edges are full. No two things share one, and together they have all the room.
- *Empty* means that nothing is known. Books usually take what is empty to be one fully known state. Ours is closer to [Chandrasekaran, Longo, Penington and Witten](https://arxiv.org/abs/2206.10780).
- All is to first order beside rest, for each mover by itself.
- What is done in a ball is chosen for each mover. Nothing says yet that all movers look at the same content.
- An exact edge of light fits in no finite room. That small edges in finite rooms come near enough to one is part of the bet.
- No prediction that differs from Einstein's comes out.

## Who was there before

The frame is Jacobson's, of [1995](https://arxiv.org/abs/gr-qc/9504004) and [2015](https://arxiv.org/abs/1505.04753). [Jensen, Sorce and Speranza](https://arxiv.org/abs/2306.01837) have a state of greatest doubt for general regions. [Cao and Carroll](https://arxiv.org/abs/1712.02803) argue for the weak-field equation from shared doubt, under a list of assumptions. The counting in point 3 is Boltzmann's and Gibbs's. That a kept source needs one strength is an old thought too. That links, each with equally much room for doubt, could carry the areas of space is the thought of [Cao, Carroll and Michalakis](https://arxiv.org/abs/1606.08444) as well, and of many before them.

## In one paragraph

> The law and gravity stand in one lawful web. Every room in it is finite. To first order beside rest, Einstein's equation holds exactly if two rulers agree: the doubt that edges have room for, and their size by echoes. The law allows this and does not require it. That is now a theorem, and not a gap.
