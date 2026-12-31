# R452 · Can a world leave its own evidence?

Think of a bell, a listener and a second listener who hears only the first. If the two listeners agree, have they discovered how often the bell really rang?

[R451](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-30b/Where-we-stand-R451.md) supplied the ringing times. In [R452](Draft-R452/Main.md) the source and both detectors start together. One fixed interaction does the work. There is no list of future rings in the launch state. We can ask the source itself for a record at the end and compare it with both detectors.

## A trap in agreement

In one numerical example, when the source reported an early event, both detectors lit **99.46%** of the time. Yet early marks appeared in **36.51%** of runs against a target of **45.12%**. The detector setting that gave better agreement also gave a worse estimate of the early-event frequency.

| Detector parameters | Early source mark | Both lit given an early mark |
|---|---:|---:|
| 5 and 3 | 43.44% | 81.83% |
| 8 and 4 | 41.04% | 95.69% |
| 12 and 4 | 36.51% | 99.46% |

The source setting stayed at 96. These are probabilities calculated from finite matrices for one source slot and a specified time bin. The slot stores the first event only. The target is the first-arrival law at mean one by time 0.6 of a unit interval. This comparison measures the source readout, with no assumption about an unobserved true event time in the finite device. [Calculation](Draft-R452/diagnostics.txt) · [How the detectors work](Draft-R452/Witnesses.md)

## What the mathematics adds

With a fixed accuracy demand, a source that works across increasingly fast laboratories needs more memory, greater energy range and stronger interaction. We derived the growth rates from both directions. One construction attains them. A different laboratory forces them. At a mean of one arrival and one percentage point tolerance, the required private Hilbert-space dimension scales as the fourth power of the laboratory energy width for a pure launch. Requiring the source to report its own full history gives the same scaling even for a mixed launch. [Details and restrictions](Draft-R452/Main.md)

There is a further limit. Two different arrival rates can give exactly the same effective dynamics in every laboratory-only test. Their own event records differ. Within one specified family we can determine the **least** rate compatible with the data. To infer the actual rate we need more evidence. [Why](Draft-R452/Meaning.md)

All of this assumes quantum dynamics, a prepared system and a class of interactions. The energy of the launch and the cost of keeping the record available matter. Nothing here selects our universe's laws or establishes that the model occurs in nature.

[Research guide](Draft-R452/README.md) · [Formal scope](Draft-R452/Source.lean) · [Replay log](R452-replay.txt)
