# Both marks are there. Is the answer?

**Daniel John Murray · Bounded Observer R141 · 25 December 2026 · Research in progress**

[Interactive experiment](index.html) · [Check the results](Checks.md) · [Prior work through R140](https://github.com/thantiklermcirony/bounded-observer/blob/main/docs/signal/README.md)

A source sends one mark to each of two observers. Matching signs mean yes, opposite signs mean no. A blank means the observer has to pass. The source takes the energy of the carriers back. How much of the original answer survives when the observers each choose their own moment to look?

**Every simultaneous snapshot can agree between instruments that disagree about the past.** We give three finite devices that agree on the complete joint distribution of their two files at every common time. Even perfect knowledge of those distributions fails to predict how a mark someone kept yesterday will compare with a mark read today.

| Entrance, two links per arm, 512 path steps | Two marks to compare | Answer correct given both |
|---|---:|---:|
| One input mode | 97.1942% | 50% |
| Two matching modes | 97.0996% | 100% |
| Two modes with a shift of 0.37 | 97.1254% | 50% |

Here the couplings are flat, the first time and the delay are independently uniform over intervals starting at zero, both widths tend to infinity at fixed size, and the readers discard the times. These are model calculations. The match or mismatch of **opposite-parity energies** determines whether the answer survives this averaging in our family. The first inspection excites a part of the dynamics that a snapshot never sees. The identical twins preserve a label through all later delays. A nonzero splitting of any size ultimately destroys its usefulness in this experiment, although a small shift can be invisible for a very long time.

## Follow the argument

1. [Local mechanism](Carrier/README.md). A single time-independent Hamiltonian launches, writes, returns and recombines on a graph. It needs an input excitation, an initial control, blank files and a destination for recovered energy. No pulse instructs the device to write.
2. [Why the delayed comparison fails](Delay/README.md). A three-term determinant recurrence rules out a common energy after the hidden input is shifted. [Eight Lean results](Delay/RelayGap.lean) check recurrence implications and scalar identities.
3. [When a clock can be omitted](Limits/README.md). Both designs reach arbitrarily high availability as storage grows. An exact count includes a correction at the shortest possible length. A shaped chain offers a different guarantee for two readings in a finite time window.
4. [What even every history misses](Comparison/README.md). Ideal timing data expose the magnitude of the hidden shift. Its direction remains unknowable to these readers, including those who adapt their next look to what they saw before. A separate reference would suffice.
5. [A laboratory challenge](Evidence/README.md). In a published six-qubit transfer, a common timing error with uniform loss cannot reproduce both endpoint estimates from the plot under ideal preparation and readout. That comparison tests only the transport profile.

## What this changes for the programme

R139 supplied a cursor. R140 coupled a pump to counters and found a special reading time. Here the carriers themselves enable the next local transition. Under the stated conditions the files can answer without sharing a clock reading. The benefit costs modes, a preserved label and accurately matched dynamics. An exact circuit can still blank out at particular times. The limit does not certify reliability for adversarial times or a noisy environment.

The experiment still assumes that someone can inspect a file, keep a result, transport it, and compare it later. That is the next piece of physics to account for inside the device. A fair next test gives the reader a finite memory, requires it to trigger locally, and includes its own effect on propagation. The model uses quantum mechanics as an input. It selects neither a unique microscopic dynamics nor a theory of everything.
