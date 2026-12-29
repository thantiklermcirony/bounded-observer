# What makes a hidden source visible?

**Daniel John Murray · Bounded Observer · Gravity and observation · 29 December 2026 · R371**

[Read the paper](Draft-R371/Clocks.pdf) · [Proofs and calculations](Draft-R371/README.md) · [Replay](R371-replay.txt) · [Whole programme through R370](Where-we-stand-R370.md) · [GitHub through R362](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md)

## The result in ordinary language

Imagine a row of clocks. Move some energy from one end to the other. The clocks change relative to one another. You measure every difference, with no measurement error. Can you tell how much energy moved?

**Two different transfers give the same first-order change at every clock in our example.** They differ by a factor of two. Both worlds even have the same quantum dynamics when the clocks run at their unperturbed rates. What differs is how the material responds when local rates change.

An observer near the middle can find that out. Apply a specified local pulse and check two parts of the material. One model stays quiet. The other predicts an excitation about 35.94% of the time. With the stated tolerance on the entire procedure, three or more hits in 24 trials select the second model with less than 1% error in either direction. The prediction is for a constructed pair of quantum systems. The [decision calculation](Draft-R371/shell.txt) uses exact probability bounds. No one performed these trials here.

## Why a distant measurement can work

The observers can make a second map of how the material responds to local disturbances. They combine it with the map of their clock differences. In a network with the stipulated stiffness, reciprocal energy coupling, stability and a minimum excitation energy, this lets a band of observers between the two ends estimate the transfer. They need bounds on the system to know when their answer is accurate. The main proof uses the routes along which operations can affect one another. It needs no pre-existing Euclidean axes.

On the 128-link example the static estimate was 1 when the actual load was 0.5. With a calibrated response over separations up to 24 links the calculation gave **0.499992**. In a separate check, [48 small synthetic networks](Draft-R371/irregular.txt) passed the numerical response tests. The tests imposed a stability margin. They do not establish that nature supplies it.

An important scaling consequence appears on page 9. With uniform local bounds, a uniform gap and stability, polynomially bounded resistance, and at most cubic growth in the number of sites with network distance, the weighted root-mean-square change per link in a broad distant band has a lower bound proportional to the transferred energy divided by distance squared. Under these conditions at least some of the distant clock differences must remain this large. It leaves open the precise law at any point, the spatial dimension, the value of a coupling constant and the origin of gravity itself.

## Where it breaks

A chain can be stable while a whole interval of clocks shows zero response to first order. In a family of examples, the smallest excitation energy falls as the chain gets longer. Exactly one quarter of its links can be silent while each of the others shows twice the bare drop. The [Lean argument](Draft-R371/Blind.md) checks that solution and its uniqueness, including for a quarter scattered around the chain. The material itself can still carry information in that interval.

This separates three questions that had been running together.

| Question | Answer in the stated model |
|---|---|
| Can a state be prepared that hides a source? | [Yes, at a calculable cost](Draft-R371/Price.md). When each endpoint pays half of each edge's quadratic cost, the exact condition for hiding some positive source at bounded cost to arbitrary distance is that a random walk weighted by those edges has a positive chance of escaping forever. |
| Can an ordinary current keep the cancellation going? | [A bounded charge store limits the duration](Draft-R371/Clock.md). Storing a sign instead of moving a charge changes the answer and the physical cost. |
| Would a coupled equilibrium choose such a state? | [The response tested against the source change cannot shrink](Draft-R371/Reciprocal.md) in the reciprocal minimization model. The place where that response appears can still change. |

These results revisit [the R365 obstruction](Draft-R365/Boundary.md). A global minimum of total energy did not settle what happens locally. The new ingredient is to let the quantity that weighs on the clocks also respond to those clocks, then check that response with an independent intervention.

## What a theory of everything still owes

A universal explanation would have to produce the clocks, the stiffness, the source and the rule coupling them from the underlying dynamics. Here we put a scalar field and a particular energy coupling into the model. Even a perfectly reconstructed Hamiltonian at a single uniform rate leaves open which part is coupled to a local change. We have a way to expose that difference when the relevant intervention is available.

**The next question is which parts of the response must agree for every carrier of energy.** Replace a supplied energy transfer with a physical clock transition, then a moving or bound composite. Demand that the very same dynamics build the reference clock, generate the change and allow the observer to read it. Test whether a universal coupling follows, whether it is an extra law, or whether a species-dependent rival reproduces all the earlier results.

The main distant-response proof, the general threshold and the infinite-network cost theorem remain written arguments for outside review. The 48 supporting Lean statements check specific finite results. The wider questions of matter, spacetime, cosmic history, life and experience remain open.