# Can observers live in a world with two speeds?

**Daniel John Murray · Bounded Observer R580 · Local research edition · 2 January 2027**

[Try the delay experiment](R580-experiment.html) · [Papers, proofs and reproduction instructions](Draft-R580/README.md) · [Review the test results](R580-replay.txt) · [Earlier edition](Where-we-stand-R579.md)

**Yes, for the communication and repair tasks we tested.** We built a finite world with two stations, a travelling message, a clock and two propagation speeds. Both stations sit inside the world. They exchange the message, cope with one specified kind of permanent fault, and notice that one route takes twice as long as the other. They can keep doing this indefinitely. The rules are reversible and the records cycle.

This is a real setback for one proposed argument. We cannot get a universal speed merely by asking for a reliable internal messenger. The [working counterexample](Draft-R580/Web.md) explains how the stations manage it and which changes in the faults defeat them.

## The question that changes the answer

Imagine a relay station between two couriers. The station may receive the parcel immediately, after one tick, or after two. The receiver uses its own travel rule to work out where the parcel started. The relay has to work the same way each time. It never receives a separate note saying how late the parcel is.

In a finite quantum model, we can strip even the map away. Give the parcels labels. Ask only whether each one comes back with the right label after the receiver accounts for the elapsed time.

The surprising result is how much that small check can demand. If the receiver mixes the labels sufficiently, **perfect agreement at just three delays forces the underlying time steps to agree**, apart from a choice of internal coordinates under each label and an overall phase. Even a converter allowed to reject trials must end up accepting at the same rate for every input. On its accepted trials it must preserve the full quantum information.

[The proof](Draft-R580/Labels.md) states the mixing condition exactly. For a single state under each label, it is a connectedness check on the list of possible one-step transitions. Two dynamics with the same one-step probabilities can still fail at the next tick. [An ideal simulator](Draft-R580/onebit.txt) checked 18 input circuits. This is a statement about exact probabilities in a specified model. No finite run by itself proves the absence of errors.

## A prediction you can see

[Change the delay in the interactive experiment](R580-experiment.html). The starting site and its eight neighbours form the target. A fast walk is converted into a slower walk. The receiver tries to retrace the journey.

The optimized local converter hits the target on **94.12%** of accepted trials at a one-tick delay. At four ticks its score falls to **6.80%**. Over four equally likely positive delays, its average of **43/128** is the best any initially local converter can do for this pair of walks. Altering the number of hidden memory states cannot improve that bound. The matching-speed identity control gets every answer right.

[The integer calculation](Draft-R580/eighth.txt) proves the finite bound. [The position simulation](Draft-R580/attain.txt) constructs a converter that reaches it. The calculation allows rejections, and the example accepts 68% of randomly prepared inputs on average. [The proposed experiment](Draft-R580/Pulse.md) includes a second test that makes no assumption about the initial spatial range.

## A separate limit on an unknown qubit

Suppose we insist that an unknown quantum message arrives with its relationship to an untouched reference preserved. In a different model that conserves specified physical quantities exactly, two unequal speed rules impose a measurable cost. The [finite calculation](Draft-R580/Finite.md) gives the maximum probability of recovering the intended entangled pair.

| Available converter memory states | Best Bell fidelity in that model |
|---|---:|
| 1–3 | 0 |
| 4–9 | 1/4 |
| 10–13 | 1/3 |
| 14–29 | 1/2 |

This table is for two invariant qubits with at least two independent directions on each side. It optimizes over idealized apparatus designs. A separate derivation checked [183 coefficients](Draft-R580/weight.txt). There is no claim about the number of memory states in a real instrument or its measured fidelity.

## Where the theory now stands

R579 assumed a particular form of conservation. R580 supplies a different route based on observable agreement under changes of delay. The label theorem needs no assumed spatial metric. It still needs a quantum model, a common tick, access to calibrated preparations and readings, and the specified kind of reliable communication. The network calculation also assumes a finite translation structure and a range limit. [Recoil](Draft-R580/Recoil.md) and [handedness](Draft-R580/Sense.md) show how a wrong choice of comparison point can hide a difference.

The decisive question is now whether observers can **build the timing comparison inside their world** without inheriting the very clock or coordinate agreement that the experiment is supposed to explain. A world with calibrated couriers is not yet an explanation of the clock. The next target is a physically internal comparison with no supplied common tick and an explicit countermodel if that fails.

This edition contains written proofs, exact finite computations, selected Lean proofs and simulations. It has no physical data. The programme still lacks a derivation of all physical dynamics, matter content and interactions, dynamical spacetime, cosmological history and subjective experience.
