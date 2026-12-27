[Reading edition](../README.md) · [R299 overview](../R299.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R299/README.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R299/index.html)

# R299 · Can the device remember what it measured?

Daniel John Murray · Bounded Observer · 27 December 2026 UTC · Research in progress

[Interactive comparison](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R299/index.html) · [Main proof](Record.md) · [Lean](../../../papers/relay-2026-12-28/Inside-R299/Record.lean) · [Dependency report](../../../papers/relay-2026-12-28/Inside-R299/Record-log.txt) · [Replay](Checks.md)

**A sealed device with four internal states can remove interference from four successive qubits exactly as if it were fresh each time. Give it four random bits instead. Even the best reader of its internal state alone has only a 1 in 16 chance of recovering all four.** That is the score of a blind guess.

## What changes with one fewer bit?

With the same memory and three inputs, the best chance rises to **1 in 4**. Accept a change of up to 25 percentage points in the probability of any outside event and it rises to **3 in 8**. That better record has an observable cost. A simple comparison of two independent outputs has a mean sign of at least $5/32$ instead of $1/8$ under the ideal channel. [Explore the three settings](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R299/index.html).

The device acts reversibly on its memory and the signal, with no replacement of its private memory. The test of dephasing allows the outside laboratory to keep outputs and adapt future inputs. A separate test uses independent uniform basis letters. Success requires a correct guess of the whole string from the final private memory and a correct return of every basis letter. A reader with the output tape would face a different problem.

## What is proved?

| Question | Answer under the specified access |
|---|---|
| [What can be kept inside?](Record.md) | An exact tradeoff for memory dimensions that are powers of the signal dimension. With independent basis letters and perfect returns, output entropy splits into local information and information available through joint correlations. |
| [How small can the memory be?](Mixed.md) | A common fixed gate achieves the square-root cost for even lengths. Rounding that cost up can fail. Three qubit calls require four states. |
| [What if we only read one population?](Sectors.md) | A three-state device can imitate a reset for four ticks. It must disagree by the fifth. A 48-state construction passes 63 times before a complete return. |
| [What if we only read survival?](Escape.md) | In a passive loss model, matching the full channel through $N$ ticks costs $N$ empty modes. For sufficiently weak loss the survival probabilities alone require just $\lceil N/2\rceil$. |

R298 showed that hidden motion can fool a test of emission probabilities. Here even a perfect test of the entire external channel leaves open what the device itself can read. The distinction matters whenever a loss of interference is used as evidence that an observer made a record.

The [23 Lean statements](Checks.md) cover selected inequalities and identities. The experiment is a proposed test under explicit preparations. The source of fresh signals, the direction of time and the selection of the interaction in nature remain open.
