[Reading edition](../README.md) · [R308 overview](../R308.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R308/README.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R308/index.html)

# When waiting beats reading every tick

**Daniel John Murray · The Bounded Observer · R308 · 27 December 2026 UTC · Research in progress**

[Interactive comparison](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R308/index.html) · [Reproduction guide](Checks.md) · [31 supporting Lean proofs](../../../papers/relay-2026-12-28/Inside-R308/Record.lean) · [Dependency report](../../../papers/relay-2026-12-28/Inside-R308/Record-log.txt)

A quantum wave reaches a reader. The reader can touch a site on every tick. Should it? In a finite model with the same carrier, trajectory and clock, **three bursts of visits recover a Bell partner with 92.79% probability by the deadline. Visiting on every tick reaches only 62.20%.** Each visit is a physical interaction that swaps a site with a blank.

## Start with the detector

1. [What reaches a finite reader?](Receiver.md) The change in calibrated click probability fixes the best coherent recovery score in a passive fermion network with independent background. A single accumulated mode attains both optima.
2. [When to look](Timing.md) Two explicit schedules, checked integer matrix powers, an experiment and a tolerance for timing errors. A 32-site example first reaches 90% after 3,047,844,995 continuous visits. The clock was deliberately chosen near a spectral coincidence. [Exact intervals](../../../papers/relay-2026-12-28/Inside-R308/ring.txt)
3. [A clock can hide three modes](Scaling.md) Near this coincidence the continuous scan takes time proportional to the inverse square of the phase difference. With pauses the optimal time grows only as its reciprocal. The lower bound even allows adaptive operations at the scheduled contact.

## What this changes for the observer

| Question | Result under the named assumptions |
|---|---|
| [Which waves can cross a falling reader?](Inbound.md) | A direction filter removes an explicit band that travels inward in one frame while passing the falling reader in the other. |
| [Are these waves occupied?](Vacuum.md) | The ray calculation leaves that open. Equal number statistics can conceal different detector responses. |
| [Which part of the body holds the partner?](Behind.md) | Nearly perfect recovery from the whole and nearly chance recovery from a small part can coexist. |
| [Can the source tell a decoded partner was sent back?](Feedback.md) | With the original packet sealed, an irreversible nondestructive Bell reading removes the distinction from a maximally mixed replacement. An unread preparation can leave a calculable difference. |
| [How much new memory is usable?](Mix.md) | Symmetry and interaction counts bound the accessible part. An exterior exchange test separates examples with identical outgoing marginals. |
| [If each observer sees only a few pieces, whose memory counts?](Union.md) | A common remaining body pays for the union when all the claims concern the same preparation at one time. |
| [Must the answers be available simultaneously?](Tight.md) | Two old and two fresh qubits give 75% for either request and 62.5% per partner when both must be supplied together. At 90% per test both tasks have the same unrestricted leading cost of 1.372508156 fresh qubits per output. |
| [Can a group discover what every pair misses?](Crowd.md) | In three specified circuits, seven selected partners with both keeper labels never reach a 90% probability gap. Every eight guarantee at least 93.75%. A different example matches every pair exactly. [Circuit certificate](Cert.md) |

## What remains open

These studies answer different operational questions. The chain uses a specified Hamiltonian, fermion modes, controls and a clock. The population calculation requires a chosen field state. The memory estimates depend on who can use which systems. Neither a count of modes nor a count of bits establishes gravitational dynamics or the experience of crossing an actual horizon.

The work continues R307 and answers questions raised by the parallel falling-reader study. Results are mathematical deductions under stated premises, reproducible numerical checks and proposals for tests. They give no independent experimental confirmation of the full programme. The Lean file covers selected steps. The complete spectral and information-theoretic arguments are on paper.
