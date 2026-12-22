# Reproduce the double reversal

[Overview](README.md) · [Paper](Inside-meter.pdf) · [Source](Paper.tex)

## What is checked

- [Buckets](Buckets.lean) computes the exact squared-overlap classifications using the listed energies, all 625 and 729 tuples, the four masses, the equal-weight checks and the two exceptional lists. The projector reduction, root-of-unity interpretation and quantum architecture are proved in writing.
- [Readout](Readout.lean) checks the per-cell inequalities, their combined scalar bound, conditional saturation, an entropy-gap implication and the first reversal. Sorting spectra, the entropy calculation and averaging over offset-dependent effects are written arguments.
- [Witnesses](Witnesses.lean) verifies the exact token counts, row sums and correct-slot sums for all eight ranks, the returned bit arrangement, the spectrum of the exceptional block with workspace and the second reversal arithmetic. The passage from token arrangements to direct-sum unitaries is given on pages 5–7.
- The general entropy theorem, tensor cancellation and finite-size obstruction are written mathematics. The catalytic sufficiency direction uses Wilming (2022). These aspects have no end-to-end Lean verification here.

## Three numerical replays

- [allocation.py](allocation.py) reconstructs the classification and solves a finite allocation problem. The permutation search is a lower-bound construction. The paper bounds all allowed unitary measurements. [Exact results](allocation.txt).
- [reversible.py](reversible.py) independently builds the sector vectors in physical bases, applies each exceptional permutation, tests restoration of the full conditional clock matrix and checks all design scores. [Results](reversible.txt).
- [workbit.py](workbit.py) tests the extra bit, the sharp weight ceilings and entropy calculations. The last two columns of the final lines are a target conditional probability and a real-valued lower bound to round up. [Results](workbit.txt).

## Reproduction

    python -B verify.py --portable
    python -B verify.py
    python -B verify.py --lean
    python -B print_paper.py

Start inside a fresh copy of the study. Portable mode checks the manifest, local references and stored reports. Normal mode repeats all three calculations. The third command also compiles the three modules into a new temporary directory, promotes warnings to errors, and checks the 18 printed reports. The allowed dependencies are propext, Classical.choice and Quot.sound. No project library is needed for the replay.

The recorded run used Python 3.12, NumPy 2.3.5, SciPy 1.17.0, leanprover/lean4:v4.37.0-rc2 and [Mathlib 6ab08a03](https://github.com/leanprover-community/mathlib4/tree/6ab08a033f29692d52a38863426c26b85ddbd89e) with its compiled dependencies on LEAN_PATH. The verifier compares numerical transcripts exactly. Differences in floating-point math across machines can change a final digit. The [typesetting script](print_paper.py) uses pdfLaTeX, pypdf and ReportLab. Its default output is outside the checked study. Keep assertions enabled.

## Theorem index

### Buckets · 6

[sizes](Buckets.lean#L55) · [weights](Buckets.lean#L56) · [specialRows](Buckets.lean#L58) · [sameWeights](Buckets.lean#L60) · [otherWeights](Buckets.lean#L62) · [allTotals](Buckets.lean#L63) · [Report](Buckets-log.txt)

### Readout · 8

[top](Readout.lean#L8) · [scarcity](Readout.lean#L10) · [low](Readout.lean#L15) · [high](Readout.lean#L20) · [upper](Readout.lean#L24) · [cap](Readout.lean#L36) · [entropyGap](Readout.lean#L40) · [firstReversal](Readout.lean#L45) · [Report](Readout-log.txt)

### Witnesses · 4

[allRanks](Witnesses.lean#L28) · [workBit](Witnesses.lean#L32) · [topSixteen](Witnesses.lean#L37) · [secondReversal](Witnesses.lean#L40) · [Report](Witnesses-log.txt)
