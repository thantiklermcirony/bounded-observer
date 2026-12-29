# What can a world teach its inhabitants about itself?

**Daniel John Murray · The Bounded Observer · Programme overview through R374 · 29 December 2026**

[New paper](Draft-R374/Rates.pdf) · [Five-trial comparison](Draft-R374/Port.md) · [Guide to proofs and tests](Draft-R374/README.md) · [Verification](R374-replay.txt) · [Published programme overview through R362](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md)

## The central question

Can one law explain the matter in a clock, the space across which we compare clocks, the energy it costs to keep a record, and the person who can remember the comparison and ask where the law came from?

A theory of everything would have to let us locate ourselves inside its account of nature. It would also have to tell us what we could be mistaken about. **R374 gives a precise example of observers who can all be right about their own measurements yet unable to work out a fact about the world they share.**

Imagine a laboratory with five places for particles. You can choose how many particles go in. You can prepare them, let them interact, measure them and use what you learn to choose the next measurement. The control mechanism stays hidden. One possible device uses two independent influences. A second uses four. If each experiment keeps its particle count fixed and the controller is prepared afresh between counts, the devices can give identical records for every such experiment, however long you keep trying.

Now add an empty place outside the device, put a particle there and let it move into the device. The total stays fixed. One measurement is enough to get a strong clue. **At the chosen time the predicted transfer chances are 95.32% and 2.02%.** Under the stated controls, a majority of five launches has at most 0.343% error for this particular choice between two models. The prediction was designed using both mechanisms. Nobody has measured these numbers here.

The insight is that a physical link can preserve a comparison which separate, individually complete records leave out. Just adding up the records afterwards cannot create it. [The calculation](Draft-R374/Port.md) also gives a general reconstruction in the pair model, with a much higher demand on precision.

## When is the missing comparison needed?

Which sites **cannot** interact directly matters. For the pair model, draw lines between sites known to lack a density interaction. Count the connected pieces that can be coloured with two colours so that a line always joins different colours. An isolated site counts as one such piece.

| Number of these pieces | What is guaranteed in the model |
|---|---|
| Zero | Two particles suffice to infer the entire table of coupling comparisons. |
| One | One, two and three particles suffice. Any two fixed particle counts can miss the answer. |
| Two or more | Devices exist that agree for every particle count tested separately, yet differ in the number of independent influences. |

Every count can require many preparations and readings. The result assumes access to the specified limits of short-time probabilities. The [graph check](Draft-R374/graphs.txt) covers the underlying incidence calculations for all 33,792 labelled patterns with five or six sites. The general proof is on pages 4–6 of the paper.

For more general interactions the [rank theorem](Draft-R374/Ranks.md) computes how much the same polynomial table can conceal. Within the specified class, if each interaction touches at most p matter sites, the hidden dimension can differ by a factor of p. We can attain that bound. The [classical examples](Draft-R374/Classical.md) show why this effect alone cannot establish a quantum origin.

## One programme, from the microscopic to the observer

| Question | What the programme has earned | What remains to derive or test |
|---|---|---|
| What can be compared? | The [founding theorem](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) relates specified rules for joined and reversed journeys to a finite complex matrix description. [R348](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/relay-2026-12-29/Inside-R348/Returns.md) gives a conditional test for predictability of future comparisons. | Why the physical world supplies those operations, states and dynamics. |
| Can we learn the measuring device from inside? | [R363](Where-we-stand-R363.md) and [R364](Where-we-stand-R364.md) separate prediction from identifying its mechanism. [R365](Where-we-stand-R365.md) and [R366](Where-we-stand-R366.md) distinguish detectable distances from hidden routes. [R367](Where-we-stand-R367.md), [R368](Where-we-stand-R368.md), [R369](Where-we-stand-R369.md) and [R370](Where-we-stand-R370.md) show how controls, detectors and motion can be separated in particular finite models. | Which controls can be calibrated internally, and which assumptions about isolation are indispensable. |
| What gives matter its motion? | [R372](Where-we-stand-R372.md) finds conditions under which one energy comparison constrains both motion and binding. [R373](Where-we-stand-R373.md) tests for one hidden rate. R374 treats several rates and asks which can be distinguished. | The actual Hamiltonian, particle species, masses, interactions, constants and their common origin. |
| Can measurements determine geometry and gravity? | [R371](Where-we-stand-R371.md) shows why relative clock shifts can conceal the size of the source. R374 page 7 gives a test for a proposed assignment of local energy to sites and bonds. | Select that assignment, derive how it sources and responds to geometry, recover spacetime, gravitational dynamics and a cosmological history with independent evidence. |
| Can the observer be made of the same physics? | The [fixed clock](Draft-R374/Relay.md) and [single link](Draft-R374/Port.md) specify material comparisons with explicit preparation and timing costs. | Show how such resources arise, how a living system comes to need and maintain records, and what connects a physical record with subjective experience. |
| What would establish the physical theory? | We can now specify rival mechanisms and design a decisive test between some of them. | Independent mathematical scrutiny, realizable physical tests and agreement with the full body of relevant measurements. A synthetic result supplies none of those observations. |

## The next hard question

The extra link works because it transports a particle without secretly rotating the hidden apparatus. If it can rotate the apparatus depending on the old and new counts, the two descriptions can be made to agree again, even through the comparison. Page 13 gives the exact obstruction and a calibration bound for a fixed transfer.

**Can an observer establish from inside which physical link preserves the comparison?** The next useful result would derive that guarantee from the same interaction restrictions that govern the matter, or show that the guarantee needs a further physical premise. This is also where an inference about local energy can acquire physical content. Assigning an operator to a site is easy. Showing that independent instruments see it couple in the same way is the test.

R374 adds 26 Lean statements, seven computational reports and written proofs. The graph classification, rank extrema and physical constructions remain open to independent review. The public milestone is R362. R363–R374 are local research drafts in this review copy. The overall theory remains open.
