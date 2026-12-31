# What does agreement force three observers to carry?

**Daniel John Murray · Bounded Observer R529 · 31 December 2026**  
Research in progress · Paper proofs with partial Lean verification · Proposed experiment

Suppose three people all remember three yes-or-no answers. Each answer looks fair. The answers could come from three independent coin tosses, or one coin copied three times. Checking each answer separately can never distinguish the two. Changing which answers we ask them to combine can.

This edition studies separated devices in a finite quantum model. A word is a locally recoverable string of bits. We infer how many distinct words the devices can distinguish and what it would cost to use those words in a second task. Identical data can come from preloading. The analysis does not establish a shared historical event.

## The short route

| Question | Read | Result under the stated assumptions |
|---|---|---|
| How much information can the signs establish? | [Offset](Offset.md) | A lower bound on local storage even with errors. At perfect additive agreement the responses determine the common word distribution. |
| Could ordinary shared memory explain the signs? | [Response](Two.md) and [three sites](Three.md) | Yes for the offset means alone. A second comparison tests for a quantum response and whether both readers can recover a reference sign. |
| How few active questions suffice? | [Menu](Menu.md) | At perfection, zero and the n individual bits suffice for any n-bit word. With perfect additive agreement, sorting gives the exact cost for a mean response shortfall. |
| If both scores miss, can we still count the extra storage? | [Joint](Joint.md) and [eigenvalue proof](Purity.md) | Yes. The sequential readout bounds the error caused by asking for a sign before the word. The bounds can become weak far from the optimum. |
| How could an experiment fail? | [Trial](Trial.md) and [unknown reference bias](Unknown.md) | A precommitted 5,600-attempt decision with an analysis script, synthetic checks and assumptions for repetition. |
| Which pieces have been checked? | [Proof inventory and commands](Kernels.md) and [prior work](Prior.md) | Formal statements, numerical tests and the steps still on paper. |

### Keep three answers separate

For the ideal uniform three-bit example, the minimum dimensions at reference, left reader and right reader are **8, 8, 8** for the offset responses alone. Add one perfect active comparison with a fair sign and the minima are **8, 12, 12**. Use four affinely spanning active masks with perfect scores and they are **8, 15, 15**. All three rows count local Hilbert dimensions. The 5,600-attempt design can reject a minimum dimension of four or less under its model. It cannot establish these ideal minima.

## How the comparison changed

The [R528 record](Record.md) and [archive](Archive.md) arguments set the starting point. [Six](Six.md) and [Four](Four.md) vary the partner, keeping the original score. [Inside](Inside.md) makes the source another participant. [Transfer](Transfer.md) controls disagreement on a whole sequence. [Two](Two.md) changes the response rule and needs only two readers plus the internal reference. These alternatives are preserved so that readers can see what each simplification costs.

No physical experiment or independent human review of these new results is reported. Isolation, choice of questions, repeatable preparations and finite quantum composition are inputs. Establishing a causal record across a delay requires another argument.
