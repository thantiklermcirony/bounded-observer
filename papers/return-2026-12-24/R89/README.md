# R89 · What can a photograph of a clock leave out?

Daniel John Murray · Bounded Observer programme · 24 December 2026 · Working research

**[Try the clock](Demo/index.html)** · [Main proof](Lens/README.md) · [Proposed test](Witness/README.md) · [Reproduce](Checks.md) · [Previous study](../R88/README.md)

A dial moves from start to finish and back. The picture taken halfway out and the picture taken halfway back have the same distribution. You can invert the scale on the face of the dial perfectly and still have no idea which way the hand was going.

The observer's question is **which part of the world is still available after I take the reading?** This study gives one case where that question has an exact numerical answer.

## Start with the experiment

Two identical-looking detectors are asked to make a dial look further along. They can reject a trial, but they must say when they do. Neither receives the hidden setting. One receives only the recorded position. The other can interact with the clock before its position is measured.

* **Across the whole outward journey**, demand an exactly binomial dial of the same depth, with the ends preserved. Even full access to the quantum state gives no additional freedom in the output probabilities. A fixed device can only multiply the odds by a constant, an operation that can also be done by keeping a suitable fraction of each kind of picture.
* **For two specified preparations**, the result changes. At the same tolerance of 0.001 in total variation, the largest possible acceptance guaranteed at both inputs is **17.2902%** after counting and **32.5021%** with coherent access. These are maxima for a particular pair and success criterion. They are not measured laboratory rates.
* **A direct test** needs one event. Count an accepted zero against all launches, including failures. A fixed count-only detector must obey a mixing inequality. An exactly calibrated coherent detector violates it by 12.18 percentage points in the ideal model. [Test the inequality and inspect the proposed controls](Witness/README.md).

## Why the familiar map survives

Write $p$ for the expected fraction of the journey shown by a layer count, $z=2p-1$ and $\lambda$ for the gain in odds. On the outward leg all these descriptions are compatible.

| Question | Coordinate | What it tells the observer |
|---|---|---|
| How long has the clock run? | $t$ | Ordinary elapsed time, conditional on knowing the branch. |
| What does the dial show on average? | $z=-\cos(\pi t/T)$ | A bounded reading between $-1$ and $1$. |
| What adds when two exact filters are applied? | $`\mathrm{atanh}\,z`$ | The increment is $\tfrac12\log\lambda$. |
| How expensive is the change? | $[(1-p+\lambda p)/\max(1,\lambda)]^h$ | The greatest possible fraction kept at that point. |

For $b=(\lambda-1)/(\lambda+1)$ the forced change is $z'=(z+b)/(1+zb)$. This is the programme's original bounded addition law. The [proof](Lens/README.md) derives the change from shape and endpoint requirements. It does not start by picking this particular filter. The result also explains why seeing the law alone cannot establish curved physical space. A clerk sorting photographs can reproduce the statistics.

## Follow the chain of evidence

| Question | Result | Status |
|---|---|---|
| [Where does the history go?](Tape/README.md) | A moving reader keeps all legal pasts in place. A guard preserves the entire Fibonacci sector. | Lean logic and exhaustive finite tests |
| [What does locality cost?](Local/README.md) | A fixed binary port has a sharp $2h-1$ layer schedule under stated constraints. Feedback from a moving head changes the budget. | Written proofs and circuit tests |
| [How fast can a perfect read arrive?](Clock/README.md) | With $h$ vanishing moments, $WT\ge h\pi\hbar$. Equality fixes the occupied spectral law and, with locality, the visible clock. | Lean spectral core, written operator argument, joint simulation |
| [What if some trials can fail?](Early/README.md) | A polynomial minimax problem gives the sharp answer. At three steps the best early signal beats the fastest perfect design at the same bandwidth. | Written proof, analytical solutions through three steps and numerical checks |
| [What is fixed by changing the reading?](Lens/README.md) | Multiplying odds is forced for all times. An inverse restores the coordinate while some samples remain lost. | Written effect proof and Lean algebra |
| [Can measurement error hide an exception?](Lens/Robust.md) | Relative precision preserves the layer restriction. Arbitrarily small uniform total variation can still hide interference. | Written proof and explicit counterexample |
| [How can the access rules be separated?](Witness/README.md) | Exact two-setting optima, a raw event witness and a proposed blinded test. | Written proof, Lean inequalities and computed measurement |
| [Can the spin model run this?](Device/README.md) | One detector with a common programmed source takes 36 spins and 22,754 encounters. | Constructed example with simulation at gate boundaries |
| [Where are the physical costs?](Gates/README.md) | Four-spin ingredients, an entangling pair with transient leakage and reversible gate recipes. | Algebra, rational intervals and spin amplitudes |
| [Can the work fit in a finite room?](Box/README.md) | A static finite-room bound applies to any supplied finite list. The room expands with the task. | Written operator estimates and rational arithmetic |

## What is still open

This is a conditional reconstruction inside finite quantum mechanics. It assumes complex amplitudes, a generator, an input, locality for the layer claim and a definition of successful observation. Optimal speed and exact preservation of the family are strong extra requirements. The position law cannot select the work dynamics. Even an idle device can have the same clock history as a computer. The finite-room implementation and the fastest ideal clock are different constructions.

The most useful next challenge is to find the sharp all-times acceptance when only total variation error is controlled. A second challenge is to supply the preparation, phase reference, repeated use and hidden-choice isolation within the same dynamics. The current results neither choose the particles and constants of our universe nor explain subjective experience. No experimental test of this edition has been performed.

---

[All R78–R101 studies](../README.md) · [Run the original checks](../CHECKS.md) · [Full research archive](../../Bounded-Observer-R101.zip)

This is a reading copy. The replay archive keeps the original directory structure and checksums.
