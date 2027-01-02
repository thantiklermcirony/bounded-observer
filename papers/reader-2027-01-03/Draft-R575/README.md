# R575 · How much memory is hidden in five ticks?

**Daniel John Murray · 2 January 2027 · Local research follow-up for independent review**

[Published instrument and settings](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/returns-2027-01-02/Draft-R574/Monitor.md) · [Five-tick memory theorem](FiveMemory.md) · [Sharp histogram distance](ThreeGap.md) · [Statistical test](Tails.md) · [Lean](Three.lean)

R574 excluded a reversible passive explanation of a click record. What if the hidden mechanism is allowed to be irreversible? A fixed, time-homogeneous classical machine with at most three internal states still leaves a detectable signature in just six first-click probabilities.

## A precise boundary

The instrument starts at the port. Each tick applies identical quarter turns to two qubits and tests for a return to 00. A miss retains a prescribed fraction z of the coherence between the symmetric single excitation and the double excitation. Look only at the time of the first click in five ticks, or the fact that no click came.

| Question | Result in this model | Evidence |
|---|---|---|
| How many states copy all 32 words exactly? | Two at zero coherence. Three for positive z through 0.103387889… inclusive at the exact polynomial root. Four above it. | [Written proof](FiveMemory.md) and [rational checks](five_memory.txt) |
| At perfect coherence, how close can three states come? | Minimum total variation 0.035338123… on the first-click histogram. The unique closest histogram transfers that probability from tick four to five. The full-word optimum is strictly larger and at most 1.25 times this value. | [Proof and 5,456 cases](ThreeGap.md) · [Certificate](three_gap.txt) |
| How could a laboratory check this? | 6,700 independent trials suffice for the two specified error bounds in the ideal comparison. A four-state machine copies all five ticks exactly. | [Rule and limits](Tails.md) · [Exact bounds](tails.txt) |

The test compares the specified ideal monitor to **one fixed machine** with at most three hidden states. It allows a general initial distribution and nonnegative miss and click matrices. Exact four-state imitation prevents any five-tick experiment here from excluding classical mechanisms in general. These probabilities make no claim about the dynamics nature must select.

## Formal boundary

[Three.lean](Three.lean) proves a necessary polynomial inequality directly for the scalar sequence obtained by applying any three-by-three operator with nonnegative off-diagonal entries repeatedly between two vectors. It proves the perfectly coherent survival values violate that inequality. Take an initial row and the all-ones column for the classical application. [Five statements](Three-log.txt) were checked with warnings treated as errors. The sensor derivation, threshold, sharp optimization, finite certificate and confidence analysis remain written and computational arguments.

## Reproduce

Run `python -B verify.py --strict` in this folder using Python 3.11.9 with assertions enabled. For the compiler check run `lake env python -B /path/to/Draft-R575/verify.py --strict --lean` in a built Mathlib environment using Lean 4.37.0-rc2 and Mathlib commit `6ab08a033f29692d52a38863426c26b85ddbd89e`. The [manifest](SHA256SUMS.txt) covers all study files except itself. See [the previous study](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/returns-2027-01-02/Draft-R574/Memory.md) for the infinite-horizon question and positive-realization literature.

Prepared with AI assistance. No hardware data or outside scientific review enter the results. The [exact full-word optimum](Next.md) and a calibrated robust test for device data remain open.
