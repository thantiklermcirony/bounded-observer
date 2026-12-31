# What makes a fact available to two observers?

**Daniel John Murray · Bounded Observer R528 · Local research edition · 31 December 2026**  
[Four-page paper](R528-When-two-memories-must-agree.pdf) · [Try the assumptions](R528-memory.html) · [Proof guide](Draft-R528/README.md) · [Verification record](R528-replay.txt)

Imagine two laboratories that receive separate questions. Neither can talk to the other. They have to make their answers fit together. Someone watching the results wants to know whether they both kept a record of an earlier choice.

The earlier R527 analysis treated that memory as a collection of classical clues. Here it can be a quantum device. The device can use what it holds without ever translating it into an ordinary message.

## What follows anyway

In the specified experiment the best possible performance forces the earlier choice to be **perfectly readable in each local memory**. The two records can look entirely different. Their owners could independently recover the same bit without changing either prepared state. We did not designate a classical memory cell, its encoding or the procedure for reading it.

The mathematical reason fits in one paragraph. One preparation requires at least two possible questions to give opposite certain responses. The other, at its best, requires the same questions to have a different relationship. The instruments cannot use the same part of memory space to meet both exact requirements. Every way to be perfect on the first preparation is distinguishable from every way to be perfect on the second. [Proof](Draft-R528/Record.md)

## What makes the result fragile

* **The physical source matters.** We built an alternative that gives the target score without either laboratory knowing the choice. On the first branch even all nine pairs of questions admit a classical explanation. A laboratory has to establish more about its source than the observed answer table can reveal. [Counterexample](Draft-R528/Examples.md)
* **How the readers share the past matters.** When their memories are independent once the choice is fixed, a small loss of performance limits the error in direct proportion. With hidden correlations, one can multiply the score loss by 100 while multiplying the memory error by just ten. The new worst-case square-root dependence has an exact leading constant in the separable model. [Independent case](Draft-R528/Pure.md) · [Correlated case](Draft-R528/Sharp.md)
* **Access and use are distinct.** With overlapping quantum memories we found a specific strategy whose score exceeds the proven ceiling for every procedure that reads the memory into a classical message before the question and then discards the original memory. The win-rate separation is only about 0.007 percentage points. [Calculation](Draft-R528/pure.txt)

## What the shared past costs

Give three readers the same sixteen random events to remember. Ask about any event only after writing has finished. If all the required comparisons can be answered at the optimum from one common archive, every memory needs 65,536 distinguishable states, equivalent to sixteen bits. Together they must contain at least 32 bits of total correlation. Both minima can be met. The entropy also puts a lower bound on excess free energy for noninteracting stores relative to a specified thermal reference. A stream of answers that becomes inaccessible after use could require far less space. [Archive theorem](Draft-R528/Archive.md)

## Audit from first principles

| Question | Status here |
|---|---|
| Do we require a pre-existing spatial arrangement? | No background spatial coordinates. We supply the division into laboratories and restrict which actions can influence each other. |
| Is time assumed? | The source acts before the questions, and the archive is written before retrieval. No clock rate or duration enters the bound. |
| Is distinguishability assumed? | Two source alternatives are supplied. We derive perfect local distinguishability at the optimum. |
| Is a shared world assumed? | Both laboratories have a common preparation history in the model. Agreement on that bit follows. The existence of that history is an input. |
| Do we derive quantum mechanics here? | No. Finite quantum systems, joint operations and probability rules are inputs. The result holds uniformly over finite memory size. |
| Is our physical world selected? | No. The counterexample identifies exactly why answer statistics alone can fail to select even the source in this test. |

The central question now is whether an internal reader can establish the source condition through additional physical interventions. A protocol that makes its own check possible would reduce the dependence on an outside description.

## Review status

The [55,000-trial design](Draft-R528/Trial.md) is prospective. Seven calculation suites replayed. Both comparison kernels accepted all 30 formal statements, including two carried over, and the altered control was detected. The [inventory](Draft-R528/Kernels.md) specifies the parts of the argument outside Lean. AI-assisted research draft awaiting independent scientific review. No claim of experimental confirmation or a complete physical theory.
