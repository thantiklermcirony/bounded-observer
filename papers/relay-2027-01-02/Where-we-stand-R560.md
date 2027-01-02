# R560 · Can you remember the destination without remembering the route?

**Daniel John Murray · Bounded Observer · 2 January 2027 · Local research edition**

[Start here](Draft-R560/README.md) · [Microscopic law](Draft-R560/Microscopic.md) · [Observer test](Draft-R560/Observer.md) · [Decoder theorem](Draft-R560/Readout.md) · [Check the run](R560-replay.txt)

Imagine a traveler comes home with a compass pointing the wrong way. Did the traveler arrive somewhere else, or did the compass turn during the trip? To tell the difference, the traveler needs some way to separate location from what happened on the way.

This is now a precise question for the proposed five-door model. The other research notes reported a finite stack that performed well on short routes. I reproduced all 23 checks in that script. Then I asked what the same equations predict for a traveler who can keep going.

## What changed

**One simple way of building space fails.** Hold the number of records and layers fixed and demand increasingly exact agreement around small loops. Under the proposed equilibrium law, the loops agree ever more closely. The reader also loses the ability to tell individual moves apart. That conclusion follows from the full matrix model using an established convergence theorem for matrix integrals.

**Longer journeys restore a signal at a price.** Multiply the loop penalty by 16 in the asymptotic regime and the number of steps needed for a signal of comparable size roughly doubles. At that scale, taking the same moves in a different order can change the signal. Even a decoder calibrated to the matrices cannot recover a nontrivial destination while ignoring every ordering effect, if it sees only the final operator up to phase and must work at fixed resolution.

**The wrong answer can be cheaper.** Two finite arrangements agree on all shorter tests. At the next distance one loses just one distinction between opposite trips. Under the effective cost it is the less expensive arrangement. There is a [written construction](Draft-R560/Finite.md) and a [Lean check of the collision arithmetic](Draft-R560/ReturnGrid.lean). The local cost comparison and the global equilibrium limit answer different questions.

## Why this matters for the whole project

R558 asked what information must be retained to recover a source. R559 let two moving readers share a record in a specified model, with an entangled starting resource and distinguishable sides of contact. R560 puts the reader and a candidate law in conflict. A successful account must tell us how the same physical world supplies an address, a transported state and a way to read the difference.

The next test is whether an **internal memory that travels with the reader** can resolve the conflict. Count the states it needs, account for how it starts and updates, expose it to the same dynamics as the traveler, and test the recovered address against the actual routes. A separate position label supplied by the analyst would assume the answer. Keep the possibility of real order-dependent transport open.

The work does not derive the number of dimensions, gravity, matter content, cosmology or consciousness. It puts a sharper condition on one proposed bridge between physics and an observer. The central arguments await independent review. The reproducible edition contains twenty Lean declarations for supporting results, exact arithmetic, numerical checks, counterexamples and the source equations.
