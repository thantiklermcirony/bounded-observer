# What has to move for a clock to tell us anything?

**Daniel John Murray · Bounded Observer · R487 · 31 December 2026 · Local research draft**

[Explore the prediction](Draft-R487/Delay.html) · [Read the argument](Draft-R487/Main.md) · [Check the cost](Draft-R487/Resource.md) · [Reproduce it](Draft-R487/README.md)

A clock needs something to move **relative to**. In this experiment we can say exactly what difference a reader must preserve, and how a lack of it defeats the reading.

Imagine a sealed device. Send it one of two linked signals, wait a chosen number of ticks, then send the second. Check whether the pair has lost the special relationship it started with, known as the singlet. Repeat on fresh preparations.

| Delay | Probability of losing the relationship | Role |
|---|---:|---|
| No wait | 0% | Input |
| One tick | About 14.64% | Input, exactly (2 − √2)/4 |
| Two ticks | 50% | Input |
| Four ticks | 100% | Prediction |
| Eight ticks | 0% | Prediction |

**Three exact probabilities determine the answer at every whole tick.** They also force the hidden clock's possible phase advances to come in pairs separated by one eighth of a turn. This works for a finite device of unknown size, with identical reversible visits, a fixed reversible tick, a completely mixed internal start and trusted preparation and storage. The observer still has to supply the schedule. [R486](Where-we-stand-R486.md) needed a long reading and a second pair for its conclusion about the tick. Here those experiments become checks on what we inferred and what remains open.

**Two clocks can still act differently.** An ordinary cyclic counter and a rotating quantum bit give the entire curve above. They can disagree when two pairs share the same wait. At one tick, anywhere from zero to 25% disagreement between the two pairs is possible. Once that rate is measured, all the other rates in this experiment follow. [See the proof and examples](Draft-R487/Doubles.md)

**Who pays for the reading?** Suppose each visit conserves the same combined energy that drives the clock. If both signals evolve together with the device, varying the delay has no effect at all. Even keeping both signals still cannot produce the ideal table in that finite conserving model. A larger energy ladder lets the device approach it with a small initial error. [The restriction and a construction](Draft-R487/Resource.md)

**What could fail in an experiment?** In the specified test averaging over visits and their inverses, if the true three input probabilities are within 0.1 percentage point of the ideal numbers, the four-tick probability must exceed 94.47%. An incompatible reading would challenge the model or its controls. That precision alone gives no useful guarantee on how many hidden levels pair up. [Proposed test](Draft-R487/Forecast.md) · [Stronger precision needed for the internal claim](Draft-R487/Near.md)

The work is mathematical and simulated. Selected steps have Lean proofs. We still need a physical explanation of how the observer obtains its reference, holds the signals and schedules the visits. The same question stands between this result and a derivation of time or dynamics from the foundational law. [All 36 local studies](R452-R487.md)
