# How fast can a record appear?

**Bounded Observer · Daniel John Murray · R172 · Main physics programme · Ongoing research**

[Try the experiment](index.html) · [Mathematical paper](Record.md) · [Combined Lean theorem](Arrival.lean) · [Verification](Checks.md)

Imagine a machine with a blank indicator. At least six changes have to occur before it can show “done”. Give it a fixed range of energies. How quickly could the indicator be certain to turn on?

Within finite, autonomous quantum mechanics there is an exact answer. If the least number of changes is $d$ and the occupied energy range is $W$, a certain record needs at least $T=\pi\hbar d/W$. **When a device reaches this limit, its entire completion curve is fixed.** For six changes, one in 64 runs succeeds halfway. At 90% of the interval the probability is about 86.19%. At twice the interval the indicator is blank again.

This is a statement about undisturbed evolution with a single reading per run. The units of distance are allowed transitions. The calculation assumes no background spatial geometry. It does assume the quantum state space, a fixed generator, precise forbidden transitions and a specified record.

## What this resolves

The programme is asking which parts of physics an observer can recover by demanding that the clocks, signals and records all operate under one physical law. R171 obtained a common wave speed in a class with calibrated energy flow, access to specified loads and a reversible three-copy operation. Its quantum controller included a collective coupling. This edition asks whether the exchange can be local and how much its success would actually teach us.

| Question | Result and where to check it |
| --- | --- |
| Does an optimal record force any dynamics? | [Yes, on the states reached from the launch.](Record.md) The energies, spectral weights and intermediate distance probabilities are fixed. A seven-state path and a 64-state cube can give the same readings. |
| Does this survive experimental error? | [Quantitative bounds](Tolerance.md) allow imperfect arrival and bandwidth mismatch. They retain exact restrictions on shortcuts. |
| Can a finite device do the exchange while the signal moves? | [A single marker](Loop.md) does it with local interactions for an on-site product symmetry. With the specified launch and return energy account that symmetry is necessary. Removing the correction at one moving boundary spoils the transfer. |
| Is there another implementation? | [Independent clocks](Separate.md) and local edge records also work, including with interacting spins. The paper bounds the edge information required under independent commuting flips. |
| Can interactions survive a precise exchange? | [Classical packets](Packet.md) with finite gradients can approximate the exchange in an interacting quartic model before clock drift accumulates. A competing derivative law has an error floor. |
| Does that establish the quantum interaction? | [A quantum counterexample](Resolution.md) passes a weak-signal test while missing a finite interaction energy density. Rare two-particle outcomes can matter more than the average wave amplitude. |

The continuum and oscillator studies use different models. Their scales cannot be combined into a laboratory prediction without deriving the relation between them. The results include mathematical proofs, simulations and proposed tests. No new physical observations enter this edition.

## The next question for the main programme

An exchange clock can work equally well for two species with different free propagation rates. Its success cannot supply the independent energy-flow calibration used to infer a common wave speed. The decisive experiment would measure the signal **and the changes in the body that emits, absorbs and compares it**, without programming the unknown law into that body.

A useful mathematical target is to derive or falsify a common calibration from recoil, energy and momentum records of one interacting apparatus. Require a closed accounting of work, finite resolution and all channels that can carry the missing energy. Demand an example with unequal speeds subject to precisely those same records before declaring uniqueness. Any proposed observer principle that cannot distinguish such an example leaves the physical law underdetermined.

Neither optimal timing nor a specific exchange symmetry follows from boundedness alone. Selection of actual matter, universal dynamics, gravity and the emergence of observers remain open. [The verification map](Checks.md) lists exactly what Lean checks and what is still a written argument.
