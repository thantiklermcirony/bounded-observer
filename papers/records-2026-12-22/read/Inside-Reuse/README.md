[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Reuse/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can two bounded observers share one clock?

**Daniel John Murray · The Bounded Observer · 22 December 2026 · Ongoing research**

[Try the experiment](../../collection/00-REUSE.html) · [Single combined Lean theorem](../../collection/Inside-Reuse/EveryPulse.lean#L90) · [Check the work](Checks.md) · [Earlier result](../Inside-Returns/README.md) · [Programme map](../../collection/00-EXPLORE.html)

Imagine two machines with a memory at each end of a line. They agree on everything that comes back to their starting states after one pulse. One program treats the memories independently. The other changes a single sign when both memories are occupied.

Give Alice a private bit. Bob looks only at his end. Can he recover it?

| With sizes 3 and 4, using the same decoder | First pulse | Second pulse | Pulse 34 |
|---|---:|---:|---:|
| Independent operation | 50% | 50% | 50% |
| Joint operation on the line | 50% | **99.0884%** | **1.4506%** |

By pulse 34, nearly every answer is backwards. Inverting the guess gives 98.5494%. This is a prediction of a specified reversible quantum circuit. There is time for the two memories to interact. No experimental measurements enter the table.

## The result that connects the branches

The [earlier chapter](../Inside-Returns/TwoTimes.md) gave an observer a test for when two readings fix all later returns to a chosen space of preparations. Call a device that passes the test saturated. This chapter asks whether two such observers can run side by side and keep that rule.

**They cannot do so independently on the same product preparations if both have modes that partly leave their accessible space.** This failure first appears on pulse two. If the pair does obey the joint rule, the same mathematical quantity that measures the failure determines the strength of a message between them. If it takes more than one pulse to cross the distance, the strength is fixed at every later pulse.

For the changing modes let $a,b$ denote the first amplitudes to return. For each sender input, subtract the receiver's plus outcome rate on minus preparations from its rate on plus preparations. Subtract the result for sender 0 from the result for sender 1. Call this observable contrast $D_t$ after $t$ pulses. Then

$$
D_2-4a^2bD_1=2(1-a^2)(1-b^2).
$$

If the first pulse cannot carry a message, $D_1=0$. The two-pulse success probability is exactly $1/2+(1-a^2)(1-b^2)/2$. A local apparatus must spend at least half the separation in gate layers per repeated pulse. A line of $4r+3$ links can attain the rounded-up minimum. The theorem counts links using allowed operations without assuming a Euclidean embedding. A physical distance scale and a universal speed remain unspecified.

## Follow the proof in order

| Step | What is settled here | Where to examine it |
|---|---|---|
| 1. Record | The exchange condition is equivalent to a finite matrix trace representation. Two nonzero laws supply positive dimensions. | [Starting law](../../collection/One-Proof/InsideKernel/Law.lean#L107) · [equivalence](../../collection/One-Proof/InsideKernel/Law.lean#L257) |
| 2. Calibration | In the chosen redraw model the same two modes exist on every finite nonempty sign graph. A reciprocal weighting pairs the spectra. | [Mode and mirror](Mirror.md) |
| 3. Composition | Independent reuse generally fails the joint law. Enlarging the reader and coupling the devices give different repairs. | [Proof and rivals](Composite.md) |
| 4. Communication | An endpoint probability reveals the coupling. Locality imposes a minimum number of layers. | [Experiment and derivation](Travel.md) |
| 5. Prediction | The first silent pulse and the joint rule fix the success curve for all integer times. | [Derivation](Forecast.md) · [Lean](../../collection/Inside-Reuse/EveryPulse.lean#L58) |
| 6. Accuracy | More copies or more coherent time can approach perfect transmission. There is a quantitative gap for devices that remain silent. | [Bounds and proposed test](Wait.md) |
| 7. Selection | The same reusable observer can work with four competing motions. A particular unrestricted speed optimum selects saturation for positive first matrices. | [Working counterexample](Apparatus.md) · [conditional optimization](Principle.md) |

## What the single theorem actually says

[EveryPulse.joint](../../collection/Inside-Reuse/EveryPulse.lean#L90) imports the preceding chain and packages the statements with one pair of dimension witnesses. Read the quantifiers inside the definitions. The unequal-size branch constructs examples and proves universal **implications** about experiments meeting stated hypotheses. [OnePair.realized](../../collection/Inside-Reuse/OnePair.lean#L35) exhibits the return and meter conditions for a joint device. [SignedRead.depth](../../collection/Inside-Reuse/SignedRead.lean#L94) treats the support assumptions separately. The numerical benchmark chooses 3 and 4 for illustration.

* The input already contains composition with reversal, complex coefficients, exchange of copies, multiplicative disjoint loops and a positivity requirement for every finite test. Bare finite memory does not supply all of this.
* The graph, update policy, calibration, choice to reflect jointly, availability of a local flip, local readout and rules for a layer specify the experiment. Equal dimensions fall outside this redraw branch. There is no deduction that nature chooses these sizes or controls.
* The 113 new machine-checked statements cover the algebraic and circuit implications in [the audit](Checks.md). The speed optimization, explicit routed synthesis, rational long-wait argument, preparation shortcut and statistical design include written arguments outside Lean. All reported success numbers describe ideal models.

## What this rules out for a universal law

Finite observers can keep records under multiple incompatible dynamics. The unrestricted optimum can select a joint law whose interaction cannot be completed in a common fixed number of local layers at arbitrarily large separation. These are concrete restrictions on attempts to make the programme a single physical derivation.

The next selection problem is to **minimize reuse cost with the allowed local interactions included**, allowing the observer's accessible states and duration to vary together. A candidate has to explain both independent laboratories and the onset of an interaction, and survive the eight-probability test in [the protocol](Wait.md). The present result does not select a universal Hamiltonian, the particle content or constants of nature, a gravitational or cosmological dynamics, the emergence of life or subjective experience. A proof of the finite model cannot establish that nature realizes it.
