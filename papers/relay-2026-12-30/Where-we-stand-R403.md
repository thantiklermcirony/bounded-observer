# What can an observer learn by leaving a question unanswered?

**Daniel John Murray · Bounded Observer programme through R403 · 30 December 2026 · Local research review**

[Six-page paper](Draft-R403/Unread.pdf) · [Interactive model](Draft-R403/index.html) · [Reading guide](Draft-R403/README.md) · [Verification](R403-replay.txt) · [Previous review](Where-we-stand-R402.md) · [Public overview through R362](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md)

## One experiment, three views of the same physical system

Put two questions in a device. Each can be answered yes or no. Every four ticks the unmeasured motion comes back to where it started for the purposes of any reading. How much can the observer find out about the device?

**Ask just one question, over and over.** Even an arbitrarily long history may hide whether there is a connection between two stations. In the worked example, separate copies with no interaction can reproduce every one-station record of the connected system. Allowing the observer to choose the next wait after seeing the last answer does not help.

**Ask both questions together.** A short series of joint readings can reveal the connection between stations. In a three-station example, the changes divide into two groups. All the members of one group change and the others hold still. Which group changes can vary. The division stays the same. With six joint readings, independent devices have a chance of 3 in 1,024 of producing a consistent split of this kind, even when the split is learned from the trial. This is a comparison with those independent devices only.

Even so, each completed joint reading simplifies the record. In the two-sign example a classical machine can reproduce the entire law of full readings by remembering the pair of answers and where it is in a four-tick cycle. That is four times four, or sixteen states. This is also the smallest state count under the clock assumptions.

**Read both once, then deliberately leave one unread for a while.** The choice of when to read the first sign can change what remains for the second. Two short instructions can build up a direction of motion that never exactly repeats. The same sixteen-state device can no longer reproduce everything. In fact no fixed finite classical state count can reproduce all these ideal records. This remains true when the choices of delay are restricted to a finite grid.

These conclusions are compatible. The first observer has too few kinds of information. The second can see a relationship while erasing part of the continuing motion. The third can use the relationship and leave enough of the motion intact to detect it later. The distinction comes from the update rules for the physical instrument. There is no requirement that the result be inspected by a conscious human.

## What makes the last result testable?

In the [four-tick example](Draft-R403/Spin.md), start by recording both signs. Call them A and B. An attempt consists of four ticks. Read A in the middle and at the end, then compare its final sign with its starting sign. The first kind of attempt reads in the middle at tick two. The second kind does so at tick one. Ignore the intermediate result. If A repeats, try again. If it flips, move to the next instruction.

The mathematics says a failure leaves the predicted direction for B intact. A success reflects it. The two kinds of success in order turn it by a fixed angle whose cosine is minus one third. There is no positive integer number of these turns that brings the direction back exactly. The free motion repeats after four ticks. The controlled sequence of observations can keep changing the remaining record indefinitely. The [general derivation](Draft-R403/Partial.md) follows the two measured directions after any permitted sequence of partial readings.

A continuous classical variable storing this direction is an explicit alternative explanation. The comparison is against a machine with a limited number of internal states, arbitrary stochastic resets and no additional stream of information telling it how far along the experiment has gone. The memory of a controller counts if its contents can affect later responses. A separate recorder can tally the results for analysis. Leaking the record back to the device changes the test.

### Two finite designs and their price

| Proposed experiment | Best certified upper bound here for 16 classical states | Ideal two-qubit prediction | Specified trials and threshold |
|---|---:|---:|---|
| [Independent stopping decision](Draft-R403/Spin.md) | Less than 0.246 | 0.499139 | 640 independent trials, threshold 0.37 |
| [Answers trigger the stop](Draft-R403/Stop.md) | At most 0.1944 | 0.423015 | 900 independent trials, threshold 0.30 |

The scores are weighted averages of sign products. The two rows use different weights and stopping rules. The numbers are expected scores under the stated models. They are not probabilities of the framework being true. The bounded-sample inequalities give less than 0.8% and 0.7% respectively for either specified one-sided decision error, under the ideal conditions. No physical trials were run.

The second experiment needs no separate stopping coin. Sixteen failures in a row on the first instruction trigger a read of B. A timeout on the second instruction scores zero. The classical rival is also allowed to decide when it stops. The proof limits how often a machine can pay out a sign correlated with the round number while preserving enough probability to reach later rounds. The deterministic maximum length protects against a device that never stops. This test is demanding. In the ideal example an average trial visits the first decision roughly 64,651 times, and the worst case permits 72,228,608 ticks. A real error analysis must include accumulated loss of coherence, false flips, detector drift and feedback mistakes.

There is a [much shorter mean design](Draft-R403/Whole.md) with at most two attempts on average. Its exact distinction relies on extremely rare long trials. It gives no reason to expect a short laboratory campaign. A separate [period-two comparison](Draft-R403/Ticks.md) gives a lower bound of 7.32 percentage points on the largest total variation error among twelve probability rows for an apparatus with at most seven states. Each of these experiments answers a different question.

## Working backwards from records to dynamics

### What two terminal sequences determine

In [Mode](Draft-R403/Mode.md) we ask what would have to be present inside the system if its terminal record were exact, even though the individual operations could be quite different from the ones we proposed. We assume a finite quantum apparatus with one common round operation. Every round may advance, stop with an answer, or fail. Hidden degrees of freedom can persist.

Count two things for each possible number of completed rounds. Count the chance of a normal stop at that number. Then subtract the chance of a negative terminal sign product from the chance of a positive one there, keeping the same denominator of all trials. Suppose the first sequence decays geometrically and the second follows the same decay multiplied by a nonrepeating cosine with fixed contrast and phase.

The observed pattern forces a rotating two-level algebra in a normalized continuation channel. The proof removes degrees of freedom that can never produce the observed stop, extracts the phase from the surviving sequence, and finds an operation that multiplies one matrix entry by that phase. This is a precise sense in which a qubit appears inside a more general device. It can be distributed across the apparatus. It need not be an isolated elementary particle. If the entire system has a known dimension bound d, the first d² + 2 exact probabilities in each sequence suffice for the ideal implication. Uncertain data at the far end of a decaying sequence are a serious limitation.

**Keep the visits, too.** Two [constructed devices](Draft-R403/mode.txt) give identical terminal probabilities at every number of rounds. One has a 50% probability of completing the first round. The other has a 64.67% probability. An internal filter and a compensating terminal measurement hide this difference. The reconstruction justifies a normalized dynamics. It leaves part of the unconditioned dynamics open. Measuring how often each round is reached supplies additional information about that missing part.

### What joint readings can determine when their update is known

[Inverse](Draft-R403/Inverse.md) supplies a different route. Under common finite quantum motion and ideal joint projective updates, it uses histories in which the current pair and chosen gap fix the next pair probabilities. No assumption about distances is needed. The first nonzero contribution to the covariance of the changes measures the first order at which one question can affect the other. A positive leading term means an odd order. A negative leading term means an even order. Additional data about joint parity and the number of frequencies then recover the two-station result of [R402](Draft-R402/Route.md).

Here is where this inference fails. A hidden bit can select which of two clocks is moving. Resetting the bit after every read makes all the specified complete histories agree with the three-frequency example, although the signs have no influence on each other under the free motion. The reset preserves the visible answer but changes a hidden part of the system. The assumed measurement operation excludes that mechanism. Even in the original two qubits, a very small extra amplitude can change the inferred onset order while keeping every finite set of measured probabilities close. These failures need to travel with the theorem.

## What became of the geometry question?

[Loops](Draft-R403/Loops.md) tests the idea that the most economical links can be assembled into a large space of different interactions. A link is selected if influence becomes complete and the receiver uses only the minimum number of frequencies for its onset order. When paths of such links connect every station to every other, at most two different motions remain up to conserved sign factors. Above first order the graph of all qualifying links separates into two groups, with every opposite pair linked and no same-side pair linked.

With separate qubits for the observed signs and at most two factors in each term of the generator, the maximum number of stations in such a component is two at first order, three at second order and four at higher orders. These bounds can be attained. If hidden factors are exempted from the cost, a common hidden qubit lets the second-order case reach four. The difference tells us which resource is doing the work.

There is a second connection. In the [three-frequency family](Draft-R403/Parity.md), give each pair of stations a nonnegative weight and ask for the largest total agreement of their changes in two shifted windows. At the half step the optimum is exactly the total weight of the best split between two groups. This is the maximum cut of the specified graph. The direct calculations check 1,024 simple graphs and 100 weighted examples at five delays. This equivalence does not give a shortcut for finding a maximizing split.

Together these results constrain a proposed route to space. A single optimized question per station with full influence on every chosen link is much too restrictive to build an arbitrary large locally interacting network. A direction in the measured history of a sign also need not be a direction in physical space. A more general candidate must explain which questions can be asked at each station, how different questions there fit together, and why observers can rely on a common scale of delays.

## The whole programme

The aim is one mathematical account of a world in which observers can form, retain, exchange and correct their descriptions using the same dynamics that they are studying. A proposed account should derive the effective physics we use in the domains where it works, explain its limits and survive comparison with alternative explanations. The number of research drafts is not a measure of progress toward that standard.

| Branch | What we can currently defend | What still needs to follow |
|---|---|---|
| Foundations and quantum mechanics | The [public formal project](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal) treats a finite representation under explicit conditions. The new inverse theorems identify parts of a motion from accessible records inside finite quantum mechanics. | Establish why the world of physically realizable questions obeys those conditions. Identify the origin of the state, measurement and composition rules. |
| Time and dynamics | [Clock comparisons](Draft-R389/Time.md), [the two-clock result](Draft-R402/Route.md) and [intrinsic stopping](Draft-R403/Stop.md) distinguish a time coordinate, a physical clock and the decision to measure. | Select a common physical evolution. Derive the ability to prepare, couple and run the clock and keep its own log with finite physical resources. |
| Geometry and gravity | [Local distances](Draft-R390/Permanent.md) and [the response network](Draft-R403/Loops.md) identify specific structures that observers can infer. The [public overview](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md) explains the conditional spacetime and balance results. | Derive a common causal geometry, spatial dimension and response to matter. A finite record algebra alone does not establish a smooth limit or gravitational balance. |
| Matter and constants | [Generator classification](Draft-R388/Motion.md) and the restrictions on compatible measurements narrow particular families of models. | Select the actual particles, couplings and masses. A rotating two-level algebra does not identify the particle carrying it. |
| Cosmology | The programme distinguishes what a history can reveal from the underlying initial conditions. | Give quantitative evolution, initial or selection conditions and independent astronomical comparisons. |
| Life, memory and adaptation | The [recovery problem](Draft-R398/Repair.md) and [preparation costs](Draft-R400/Main.md) identify when a usable record makes a difference under specified tasks. | Derive how self-maintaining systems arise and how material and energy flows sustain them. A necessary record in a task does not prove that life must arise. |
| Subjective experience | These examples specify when an observer's own intervention changes the predictions that remain available. The [IDA work](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/ida) separates signals from subjective reports. | Explain how a physical self-model relates to feeling and test any intervention independently. Neither a mathematical direction nor a memory bound establishes experience. |
| Evidence | These are written proofs, selected algebraic formalizations, computational examples and proposed decision rules. The resource comparisons name alternatives that they can exclude. | Independent criticism, physical trials and predictions compared with the best available alternatives remain essential. |

## The next question worth resolving

Suppose all the information available to future responses is included in the model. Which parts of the inferred rotation then survive in the unconditioned device, without dividing away the probability of continuation? The filter example shows that terminal records alone are insufficient. A useful next step would identify an additional observation that removes exactly this ambiguity, or prove that the ambiguity survives even richer data. The physical cost of conditioning and the possibility of hiding time in the controller must enter that assessment.

For the larger programme, the test is whether this same requirement for a physically accounted observer can select a common motion across many compatible questions. The work above explains a restriction, an experimentally distinguishable memory effect and a residual freedom. It does not yet give a unique physical law.

## Verification and release

The [R403 guide](Draft-R403/README.md) lists all twelve calculation scripts, four Lean files, the scope of each proof and the proposed tests. The [replay record](R403-replay.txt) covers 22 named Lean statements. The full reconstruction, clock geometry, spectral analysis and interpretation remain written mathematics. The interactive model and six-page paper use synthetic examples. R363 through R403 are local research drafts. The [public research repository](https://github.com/thantiklermcirony/bounded-observer) and [profile](https://github.com/thantiklermcirony) are through R362.
