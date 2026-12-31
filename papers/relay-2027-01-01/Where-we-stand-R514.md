# Which rules can the observer check without knowing the answer?

**Bounded Observer R514 · 31 December 2026 · Local review edition**

[Try the experiment](R514-reuse.html) · [Read the paper](Draft-R514/Records.md) · [Formal proof](Draft-R514/Inside.lean) · [Scope](Draft-R514/Kernels.md) · [Replay receipt](R514-replay.txt)

Imagine handing someone two samples to compare. They report a result and give you one sample back. You suspect the comparison changes what they hand back. Asking them to repeat the original result cannot settle that suspicion. Keep an independent copy and compare it with what they return.

In our simulated experiment the original test gives plus **75%** of the time with or without a hidden quarter turn. A later comparison against one reference stays at **87.5%**. Change the reference and the hidden turn drops the probability to **62.5%**. The first reference missed a change that the second one could see.

## Why this matters

The outside reader asked whether the programme can establish the conditions for shared scientific facts from the position of someone inside the experiment. R510 used two powerful mathematical assumptions. It demanded an inner product that remained positive on every signed direction. It also constrained what comparing identical records could leave behind.

R514 replaces those requirements by sufficient tests that concern actual preparations.

1. Two independent copies of a preparation give a positive mean sign.
2. Comparing two samples from the same randomly chosen source does at least as well on average as comparing samples from different sources.
3. The average product of two signs on three records agrees when the order of grouping changes.
4. Compare two records, ignore the sign and compare the survivor with a fresh copy of one of the inputs. The score must agree with a control that returns a randomly selected input. Vary the preparations and which one is repeated.

The last test requires just one selected reference per setting. The proof shows how to recover the answer for every other reference by varying the inputs. One of the counterexamples passes **every** identical-input check but fails when the sources differ.

## What follows and what remains

One Lean theorem, **Inside514.Device.recordLaw**, derives the average return, a positive geometry of record differences, the Jordan identity, nonnegative comparison means and a distinguished neutral reference with the lowest possible self-score. It assumes a finite space of observable distinctions, stable independent preparations and reusable comparisons with the specified rules. It does not assume spatial distances or a Hilbert-space model for the physical system. The auxiliary norm in Lean supplies ordinary finite-dimensional topology.

A second [written argument](Draft-R514/Frame.md) asks what happens if every pair of two-level systems has the specified quantum controls in one shared comparison space. Under those additional conditions the whole set of many-qubit states and reversible gates follows on the controlled span. We retained an [alternative with every unitary control](Draft-R514/Controls.md) that fails to supply all those states when the comparison condition is removed.

There are 50 checked targets in this edition. They include adapted lemmas, the failed shortcut, and supporting steps in the many-site argument. The many-site theorem as a whole still needs formal and external review. All calculations are synthetic.

**Next scientific question.** Which physical processes allow the observer to keep the rule stable while the apparatus itself evolves? Reconstructing allowed states and gates does not select their actual time dependence. A route to fundamental dynamics needs to explain that choice or show which choices no internal experiment can distinguish.
