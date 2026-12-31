# What can we learn from the record that comes back?

**Daniel John Murray · Bounded Observer · R509–R514 · 31 December 2026 · Local research edition**

[Try a hidden change](R514-reuse.html) · [Start at R509](R509-R513-Start.md) · [Read the new result](Where-we-stand-R514.md) · [Check the proof](Draft-R514/Inside.lean)

Imagine two observers who agree on every reading they have compared. Can they use the records again and still agree? That question puts the apparatus inside the explanation. It also gives a way to catch a change in what the apparatus hands back.

In a simulated two-level example, two devices both give a plus sign 75% of the time. Both give 87.5% on the next test against one reference. Against a different reference one stays at 87.5% and the other drops to 62.5%. [The calculation and its limits](Draft-R514/Scores.md) specify the two alternatives. A real experiment would need to control preparation, timing and readout errors.

## Reading route

| Question | Where to look |
|---|---|
| Could the first verdict miss a change in the returned system? | [R509](Where-we-stand-R509.md) |
| What algebra and common reference follow if the comparison already supplies a positive geometry? | [R510](Where-we-stand-R510.md) |
| Could a comparison expose something outside the existing list of probes? | [R511](Where-we-stand-R511.md) |
| When does reversible interaction single out complex quantum states? What can a random stop tell us? | [R512](Where-we-stand-R512.md) |
| When do all pair descriptions fit in a shared model? | [R513](Where-we-stand-R513.md) and [counterexamples](How-long-can-agreement-last.md) |
| Can the apparatus itself supply the geometry required by R510? | [R514 main theorem](Draft-R514/Records.md) |
| If a comparison changes the reference convention, can we undo it? | [Recovery](Draft-R514/Recovery.md) |
| Which two-site controls and comparisons suffice to recover the states of many qubits? | [Controls](Draft-R514/Controls.md) and [states](Draft-R514/Frame.md) |

## What changed at R514

One machine-checked theorem replaces two abstract premises of R510 with sufficient tests on preparable records. It obtains an inner product on differences, the average return, the Jordan identity, nonnegative overlaps and a distinguished common reference. The reuse test is stronger than the earlier condition on which alternatives remain excluded. The gain is that the observer can ask the question in terms of sign probabilities. Each setting has at most three input slots. The required preparations can have long histories, and the statements concern exact probabilities on the full specified family.

The [published One Law](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/THE_ONE_LAW.md) and this route ask related questions with different assumptions. Classical examples pass the comparison tests too. The many-site argument needs additional physical controls. It is a written proof for review with several steps checked by machine.

## Six questions about the foundations

* **Space.** The sign theorem assumes no spatial coordinates. It obtains geometry on records. The geometry of physical space is a further problem.
* **Time.** Preparing, returning and reusing a record gives an order. Only specified motion experiments assume a clock or continuous dynamics.
* **Identity.** The model assumes repeatable preparation procedures and comparison outcomes. It identifies differences that no allowed continuation could reveal.
* **Agreement.** Different observers still need a stable common way to run the tests. The proof establishes consequences of that arrangement. It leaves its physical origin open.
* **Dimension.** The theorem assumes a finite real space of operational distinctions. A finite observer need not know its dimension or bound all future distinctions.
* **Specific world.** Even recovering possible states and gates leaves the actual Hamiltonian, particle content, gravity, cosmic history and origin of observers and experience unresolved.

For verification use the instructions in each draft. [R514 proof scope](Draft-R514/Kernels.md) and [its replay receipt](R514-replay.txt) distinguish the machine proofs from the written arguments and synthetic checks. The archive preserves the earlier editions, including their open questions as they stood then. AI tools assisted in derivation, writing and checking. Independent review is welcome.
