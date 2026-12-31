# When can we trust a shared fact?

**Daniel John Murray · Bounded Observer R543 · 1 January 2027 · Research in progress**

[Try the experiment](R543-interactions.html) · [Combined theorem](Draft-R543/README.md) · [Verification](R543-replay.txt)

Imagine three people who can recover a message together, although even the best examination of any two people's records reveals nothing about which message was sent. A day later they can still read it. A year later they still agree. **What does that tell them about the physical things carrying the message?**

There is a trap here. Parts with different energy levels can interact in just the right way to keep the answer fixed. Even perfect agreement at every delay can conceal that difference. And the pieces can change while the answer stays readable. We built [interacting counterexamples](Draft-R543/Dynamics.md), [records that move](Draft-R543/Wait.md) and a [way to expose the interaction](Draft-R543/Cross.md).

## The result that survives

Give the readers a choice of several sets of messages. Each physical register can distinguish at most $d$ alternatives perfectly. Each set contains $d$ messages. A joint read tells the readers both the set and the message. Knowing the set, no pair can learn the message. How many such sets can the device keep?

Under the [four conditions in the theorem](Draft-R543/README.md), the number of sets $k$ obeys $3k\leq 2d$. There is just one way to reach the upper fraction of two thirds. **Each register must have three levels, all three must have matching energy gaps, and the device must store two sets of three messages.** The two sets use the two cyclic orders of the levels. The proof also fixes the relative phase pattern up to changes of convention.

That is a route from what can be recorded to a restriction on what can carry the record. The number three counts internal levels. It says nothing here about the number of spatial dimensions. The values of the gaps are still free. The theorem identifies an optimum and leaves open whether a physical system has a reason to reach it.

Two steps do much of the work.

1. A [bound on unused capacity](Draft-R543/Record.md) turns reliable answers and extra checks on the same source into evidence about the underlying state. In the exact limit the state cannot be drifting while the answer stays fixed. With extra room a hidden part can change freely.
2. A [test on two repetitions](Draft-R543/Swap.md) looks for interactions by changing what the readers prepare. They compare corresponding parts of two identical inputs after independent evolution. In the ideal model, zero average failures across an interval of waits rules out interactions between the specified parts. A finite list of waits alone can miss a periodic return.

## A test someone could run

One model leaves the parts independent. Another couples them through the square of their total charge. They can give the same perfect return for every original balanced message. Change to the product preparations and delay grid in the [proposed test](Draft-R543/Swap.md) and their ideal failure rates separate to **0% and 26.5625%**.

With 60 trials we propose rejecting independent evolution at six or more failures, provided an independent calibration limits the error in each conditional failure probability to two percentage points. Under that promise the false alarm probability is at most 0.128% and the chance of missing this particular alternative is at most 0.122%. Other interactions or apparatus errors can also cause failures. No measurements have been taken. Both predictions use ordinary finite quantum mechanics.

## What one reader can pass to another

A claim can change meaning when its supporting record travels with it. In our [comparison model](Draft-R543/Confidence.md), readers can answer 37.81% of the time at 95% accuracy overall. After they disclose the energy totals behind an answer, the weakest group of answers is only 65.11% reliable. Require every disclosed group to reach 95% and the best answer rate drops to one third. That smaller set of answers can be perfectly reliable in the ideal model.

The remaining papers ask [when to decline an answer](Draft-R543/Certainty.md), [what earlier records cost](Draft-R543/Savings.md) and [how one autonomous device could preserve enough for another reader](Draft-R543/Machine.md).

## What have we assumed about the world?

| Question | What R543 establishes or still requires |
|---|---|
| Where are the records? | No coordinates, distance or spatial geometry enter the bound. We specify three distinguishable registers with a joint tensor product. This division into parts is a real assumption. |
| When are records compared? | The theorem uses continuous autonomous evolution and an interval of possible waits. Some checks can avoid reading a clock. The fixed numerical proposal requires a calibrated time scale. |
| Which records are about the same thing? | We assume repeated preparations refer to the same source and tests act on the specified parts. A source and verifier that both exchange the same two names can escape detection. |
| What does agreement buy us? | Within the protocol it constrains some properties shared by every compatible model. Agreement on the original messages alone leaves interacting and independent explanations alive. |
| Where does quantum structure enter? | We work in the finite matrix representation used by the programme. This edition does not derive the One Law, positivity or a finite dimension from agreement alone. |
| Why this world? | Maximal storage selects a family of spectra in this class. The selection criterion, independent interventions and existence of the registers still need physical justification. |

**The question to take forward is whether observers can discover which parts of the world are independently controllable from their comparison records alone.** A useful answer would either recover the same parts up to harmless relabelling, or exhibit two genuinely different divisions that pass the same checks and identify the least extra observation that separates them.

The [43 Lean statements](Draft-R543/Archive.lean) check parts of the argument. The joint theorem is a written proof. Nine calculations reproduced, including the examples where an inference fails. The [guide](Draft-R543/README.md) identifies the remaining proof obligations and how to repeat the checks. This is a local, AI-assisted edition awaiting independent review.
