# Can the observer tell what the instrument did?

**Daniel John Murray · The Bounded Observer · R310 · 28 December 2026 · Research in progress**

[Try the clock](index.html) · [The four-flight test](Words.md) · [What can be copied](Copy.md) · [Reproduction guide](Checks.md)

A device reports a direction and hands its carrier on to the next station. How could someone inside the experiment tell whether the device kept the carrier intact or simply made a convincing replacement?

There are two answers. For some short journeys four ordinary memory labels can copy every recorded sign. Let the reader choose a new direction after the first two answers, and those four labels no longer suffice. In a calibrated quantum device with four persistent dimensions, there is a stronger result. **The complete probabilities of a finite list of journeys, each at most four steps long, can identify the state change itself**, up to a common change of frame. The proof uses exact probabilities. A laboratory would need many repetitions and a separate analysis of errors.

## The test that changed the question

A sign is a binary result such as left or right. The same direction can be used twice or the observer can turn and come back. A question about the next direction may be withheld until the earlier answers have left the device.

| What is available | What follows in the stated experiment |
|---|---|
| Two readings on one axis or a three-step return around a turn | A classical device with four labels and an external slot clock can match the full original sign distributions for both R309 example laws. |
| Two different axes, then a free choice among all three | For the common example with straight correlation −1/2, every four-label classical device misses at least one word by 1/96 in total variation. The result counts every accessible persistent seed and forbids feeding the transcript back. |
| Three steps, even with all settings | Different four-state quantum instruments can still agree. |
| Up to four steps, using 42 settings | For the target family away from its endpoint angles, the conditional quantum operations are determined if the three binary effects are calibrated, the device starts uniformly mixed, retains only the four-state spin and uses the same operations on each call. |
| Unlimited steps at either endpoint | A device that replaces the spin can agree forever. Even at interior angles certain initial states remain indistinguishable. |

[Classical constructions, lower bounds and a finite-sample design](Copy.md) · [Quantum proof and explicit three-step rival](Words.md)

## From memory to motion

There is a second route. It asks for more control of preparation and less information about every possible sign word. It builds on the [R300 memory result](https://github.com/thantiklermcirony/bounded-observer/blob/065563740ce7f47e6f6043f13812611d0a21fc14/docs/relay252/Inside-R300/Aim.md).

1. [Randomize where the reader starts.](Origin.md) The optimal memory score and a common array with independent origins force each operation to project onto the reported sign and then undergo one common channel. The device can still be uneven and noisy. [Eight supporting Lean results](Origin.lean)
2. [Ask the same memory question after a delay.](Rigidity.md) Retaining the optimum can still hide a complete loss of coherence between two sectors. Under the extra turn equalities this loss is impossible. A single rotation follows and even the three straight correlations must agree on the short-step branch. [Ten supporting Lean results](Instrument.lean)
3. [Check that the wave itself comes back.](Waves.md) A device that records position can pass every spin test while destroying spatial coherence. One uniform-wave interference check closes this particular loophole. On a specified three-counter array the leading long-wave evolution then agrees with a common free Dirac generator even for uneven microscopic couplings. Higher-order differences survive.
4. [Use a finite clock to read the rate.](Clock.md) Two choices of rotation can look identical after one fixed wait. A weighted choice of waits gives a strictly decreasing mean across the calibrated interval. Its limiting value can determine the mass parameter in chosen units. That value still has to come from data.

## Where the argument ends

These are conditional results about models. The two routes share a calibrated physical carrier. They do not derive its dimension, the existence of three independent counters, the source of private choices, the absence of other memory or the reason for saturation in nature. A four-flight identification of the spin does not prove propagation of an unobserved wave. Each assumption has its own job.

The 18 Lean statements cover finite origin identities and projection estimates. The channel identification and propagation arguments remain paper proofs. All numerical examples are synthetic. The next physical challenge is to explain why the required control, calibration and repeated independent preparations are possible at their actual cost, then test the equalities against independent data.
