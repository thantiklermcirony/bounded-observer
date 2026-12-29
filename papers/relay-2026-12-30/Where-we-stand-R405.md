# What can the observer infer when every input seems to disappear?

**Daniel John Murray · Bounded Observer programme through R405 · 30 December 2026 · Local research overview**

[Read the paper](Draft-R405/Return.pdf) · [Try the comparison](Draft-R405/index.html) · [Proofs and tests](Draft-R405/README.md) · [Verification](R405-replay.txt) · [Prior overview](Where-we-stand-R404.md) · [Public overview through R362](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md)

## The question behind the work

If we live inside the system we are trying to understand, our clocks, instruments, actions and memories must be made of the same physical stuff as everything else. A description that leaves the observer outside can still calculate a reading accurately. The harder question is which descriptions remain possible when we account for what had to happen inside the world to make that reading.

R405 closes one small version of that question in both directions. Given a specified type of quantum interaction, a sequence of four familiar measurements predicts a different experiment. Working backwards from a perfect result, even without knowing the Hamiltonian, there is a minimum amount of memory and a specific future behavior at that minimum. We also have a larger device that gives exactly the same first answer and a different future. These are mathematical results under explicit assumptions. No physical trial is being reported.

## The simplest way to see it

Imagine a box that takes a qubit in and gives one out. At the chosen duration, no matter how the input was prepared, its output is completely mixed. That is stronger than saying that one measurement gives a random answer. Even keeping a partner entangled with the input cannot recover the connection from this output.

Two very different boxes reproduce this behavior. They agree even if we vary the duration and do any experiment with a single uninterrupted passage, starting each time with the same preparation. Inside the first box a random rotation is chosen and kept. The second contains a pair of memory slots in a particular entangled state. Now send in two independent, completely mixed qubits, one after the other, without resetting the box. Store the first output safely while the second passes through.

| What we examine | Random rotation | Equal-coupling device at the special duration |
| --- | --- | --- |
| First outgoing qubit | Completely mixed | Completely mixed |
| Second outgoing qubit | Completely mixed | Completely mixed |
| Probability of the two outputs forming a singlet | 25% | 100% |
| Where the inputs went | Rotated into the outputs | Stored in the two slots |
| What the next two calls release in the example | The new inputs, rotated | The first two inputs |

An observer who records averages on the outputs separately misses the difference. A single comparison across outputs reveals it. In the second box the apparent loss has an exact physical account. The device gave away a resource already present in its memory and stored what came in. There is no creation of a pure pair from randomness alone.

### The reverse inference

Suppose the two successive outputs really do form a perfect singlet on a maximally mixed two-qubit input. Assume the same reversible device acts twice with no uncounted environment. The input has four independent directions, multiplied by the rank of the initial memory. The output singlet has only one. Reversibility requires the remaining directions to survive in memory.

The [minimum-memory proof](Draft-R405/Release.md) goes beyond counting. At exactly four hidden dimensions, consistency between the first and second use forces the device to move the inputs along two slots. The third and fourth outputs must carry the original inputs up to one fixed rotation. A device with three slots can wait longer. Imperfect observations give inequalities on memory capacity. They do not automatically give an exact shift.

### How the assumption became testable

[The previous study](Draft-R404/Site.md) used a specific interaction at one site. This time we began with an arbitrary constant finite Hamiltonian and asked when the interaction follows from something measurable.

1. [Short records](Draft-R405/Root.md) give a maximum at fixed initial departure rate. Its deficit is a sum of squared errors. Exact equality forces equal coupling to the independent traceless directions of the visible system. If the hidden starting space is stationary under its free motion, this fixes an entire rotation. A qubit has three such directions because of its operator algebra. Using them to count spatial dimensions would be unjustified.
2. [Several starting states](Draft-R405/Ports.md) give a different maximum at specified transfer. At equality and with stationary launches, one positive matrix describes a shared wave equation. The proposed geometry can then be tested by [looking at phases around loops](Draft-R405/Cycles.md). One complete three-port arrival table at a sufficiently short known time fixes the normalized matrix up to rephasing and conjugation under the stated model. The fact that a wave equation is possible does not select which matrix the world uses.
3. [A two-output prediction](Draft-R405/Release.md) eliminates that unknown matrix from one comparison. Write $a(t)$ for agreement with an isolated reference after one uninterrupted pulse. For the shared qubit model, the singlet rate on two fresh mixed inputs is
$$
 p_-(t)=\frac14+\frac49\left[\frac54-a(t/2)-a(t)+a(3t/2)-\frac14a(2t)\right].
$$
The prediction survives a mixture of different frequencies. The rotation rival reproduces the four calibrations yet can violate this relation. That is precisely what makes an intervention worth doing.

## What failed and why it matters

* **One site cannot simply be repeated everywhere.** The earlier single-site model treats other sites as hidden vector labels. Letting each site be a starting state with the same agreement criterion changes the mathematics. At a return weight of one half, the old formula gives a short-time coefficient of 5/12. The shared upper bound is zero for that stipulated transfer. [The incompatibility](Draft-R405/Ports.md) rules out identifying those two arrangements.
* **Keeping a clock inside the experiment matters.** Two generators can agree on an entire [sampling grid](Draft-R405/Steps.md), including arbitrary controls, and disagree between ticks. Three choices of duration and their doubles can support an [ideal reconstruction](Draft-R405/Clocks.md) if the timing ratios, interference and zeros are exact. Finite precision at unbounded energy is different. For accessible interventions on one clock grid, [the error bound](Draft-R405/Grid.md) instead controls whole records given calibrated errors.
* **A stationary launch cannot be silently assumed.** A maximal early result may later give the opposite of the extrapolated answer. [Pooling launches after a random wait](Draft-R405/Pool.md) tests the entire accessible hidden orbit in an exact finite model. Its sensitivity can become very small at a distant defect.
* **Identical local records can accompany different networks.** [Two connected examples](Draft-R405/Cycles.md) agree for every visible-only history with classical port selection. The same resolved arrival probability is approximately 0.01369 in one and 0.000546 in the other. The observer needs access to the right comparison.

## What this changes for the full programme

| Branch | What is supported | What still has to be explained |
| --- | --- | --- |
| Observer and formal foundation | The [finite representation work](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal) gives precise results under explicit composition and representation hypotheses. R405 reconstructs an interaction in a specified quantum setting. | What physical principles identify subsystems and select the allowed comparisons, time law and preparations? |
| Quantum records | R404 witnesses a hidden connection. R405 predicts a different intervention and derives a delayed return at minimum memory. | Which mechanisms make the needed equality or a controlled approximation hold outside a purpose-built device? |
| Matter, forces and constants | There are [restrictions on motion](Draft-R388/Motion.md) and examples of [conserved charge](Draft-R404/Charge.md). | Actual particle content, masses, scales and interactions have not been selected. |
| Spacetime and gravity | [Local reconstruction](Draft-R390/Permanent.md), [transport obstructions](Draft-R404/Transport.md) and the shared-wave calculation separate different levels of geometric inference. | Why should different matter and clocks share a geometry, why this dimension and causal structure, and how does energy change the geometry? |
| Cosmology | Earlier work identifies limits on recovering global histories from finite records. | A dynamics and boundary or selection rule must support independent astronomical predictions. |
| Life and adaptation | [Repair](Draft-R398/Repair.md) and [preparation costs](Draft-R400/Main.md) identify cases where survival or repeated operation needs information. | Under which material conditions do systems maintaining their own records arise? A task needing memory cannot establish that life is inevitable. |
| Human experience | The accessible records and the observer's interventions can be included explicitly in a physical experiment. The [IDA research branch](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/ida) separates measured signals and reports. | No mathematical account here establishes felt experience, a theory of emotional meaning or a therapeutic claim. |

A theory of everything would need a common account of these conditions and their compatibility. The new model is valuable partly because we can now see precisely where its explanatory power comes from. Finite records by themselves do not force the interaction. A measurable equality and a preparation condition do substantial work. Existing quantum mechanics permits both the model and the rival. A successful comparison distinguishes them inside quantum mechanics.

## What to do next

**Immediate empirical route.** On an independently chosen device, prepare and calibrate the inputs, storage and readout. Preselect the duration, estimate the four calibration rates separately and set aside a two-output run. Compare its singlet frequency with the predicted interval. Separately test the third and fourth returns with reference partners. A singlet above the separable bound, a correct four-reading prediction and a verified return are three different findings. Building the target cycle from two swaps is a useful control but would put the answer into the device.

**Immediate mathematical route.** The exact converse at minimum memory should have a quantitative counterpart. How close must the return be to one common rotation if the pair is nearly perfect? Can a larger memory imitate it for a long interval? More fundamentally, a repeatable source must restore its ability to emit another pair. Trace where the old inputs go and what the preparation costs, without admitting an unlimited external eraser. That turns a single experiment back into the original question about an observer that remains physically capable of continuing.

## Verification and publication boundary

[The research guide](Draft-R405/README.md) lists 13 reproducible numerical checks and three Lean files with 22 supporting statements. [The replay record](R405-replay.txt) gives the toolchain and coverage. The full operator proofs are written mathematics. All numerical examples are synthetic. AI cross-checks do not constitute external peer review. The [repository](https://github.com/thantiklermcirony/bounded-observer) and [profile](https://github.com/thantiklermcirony) carry the public edition through R362. This cumulative local review copy includes the later research through R405. Neither a theorem count nor the run number gives a defensible percentage of physical closure.
