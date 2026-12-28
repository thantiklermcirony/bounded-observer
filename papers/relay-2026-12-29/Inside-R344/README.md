# What can an observer actually tell apart?

**Daniel John Murray · Bounded Observer · R344 · Local research edition · 28 December 2026**

[Whole programme](Overview.md) · [Interactive comparison](index.html) · [Reproduce the results](Checks.md) · [Source data and limits](../Inside-R341/Sources.md)

Imagine two laboratories. In the first, the source hands over two systems prepared separately with help from a shared classical draw. The reader makes a joint quantum measurement. In the second, the source supplies the entanglement and the reader can operate separately on the two sides with classical coordination. Both laboratories give the same answer at **every** angle. Even rerouting whole banks between any number of independent copies can leave every answer unchanged.

The practical question is what an observer would have to build to tell them apart.

## Three ways in

1. **[Try changing the clock](index.html).** The upper plot stays the same for both machines. The lower plot shows a pointer that visits both banks. Switch to the 60-step cycle. Every available tick now misses the distinction for this protocol. [Why that happens](Ticks.md) and [how two visits can avoid the exact failure](Echo.md).
2. **[Try the smallest comparison](Small.md).** In four specific candidate devices, sample a spin on each side and ask whether they disagree. The predicted rates are roughly 37% and 67%. Under the stated assumptions, 140 fresh inputs suffice for a decision with error below 0.05%. A second construction defeats every two-spin input measurement. Three spins suffice for that pair. [An alternative construction](Strings.md) keeps the original active strings and masks every pair of occupation readings.
3. **[Ask what works across the whole specified model](Probe.md).** A two-state pointer can locate at least one side that must be entangled, on repeated fresh inputs. It needs to store a phase while visiting the two banks. With trusted pointer controls there is an [exact criterion on the interaction](Contact.md). Empty and occupied sites must act differently on the pointer, beyond an overall phase.

## What the evidence supports

The [starting result](../Inside-R343/Depth.md) concerns two banks of 60 two-level systems, a fixed preparation, one phase action on the signal, a binary reader invariant under common rotations, and no extra correlated channel or discarded outcomes. Require a fit to all 122 [processed measurements](../Inside-R341/Bao60.csv) within three printed uncertainty bars per row. In that model the input, the yes effect or both must be nonseparable between the banks. This retrospective tolerance has no assigned confidence level. The alternative machines here are mathematical constructions. No experimental group has been identified with either machine.

| Question | What is established |
|---|---|
| Could unlimited copies remove the ambiguity? | [A counterexample](Rewire.md) survives all definite whole-bank permutations and phase choices, including joint outcomes. |
| Could a pointer do it without counting an entire bank in one shot? | [Two sweeps with different signs](Probe.md) give the needed statistics across repeated preparations. Even an [unknown step](Ticks.md) can work in exact arithmetic. |
| What if the contact is weak or the timing repeats? | [The number of contacts](Contact.md) can diverge. [A second angle](Echo.md) escapes exact repetition. Near a bad angle precision still matters. |
| What would a noisy experiment cost? | [A calibrated design](Robust.md) uses 2.8 million fresh trials under demanding error limits. [An unknown stride on a specified full cycle](Ticks.md) raises this sufficient budget to 3.25 million. Neither is a minimum. |
| When can a local observer know a result? | [Timing and memory](Local.md) quantify the earlier [two-copy test](../Two-copies-R343/Pair.md) under specified rules for moving and erasing information. |

## What remains to be explained

The pointer, its initial state, its route, the time between visits, its controls and its final readable record are physical resources. The construction puts a price on some of them. It leaves open whether a common dynamics of the measured system and the observer can provide them. [The programme overview](Overview.md) places that gap alongside matter, gravity, cosmology, life and subjective experience.
