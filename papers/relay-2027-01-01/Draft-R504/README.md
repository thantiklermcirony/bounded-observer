# Can an observer make its own reference?

**Daniel John Murray · Bounded Observer · R504 · 31 December 2026 · Local research draft**

[Start here](../Where-we-stand-R504.md) · [Main argument](Keeper.md) · [Real observations](Delft.md) · [Lean scope](Kernels.md) · [Full replay](../R504-replay.txt)

A perfect classical copier and a device whose action can be undone can agree on every ordinary bit history. Only one may preserve a second, incompatible distinction. This study works out what would settle the difference, how to use the surviving record to test the dynamics, and what the whole argument assumes.

## The main path

1. [Build the reference](Undo.md). Two measured errors bound what is available for a later comparison. A device with perfect classical agreement may still lose the entire signal. [Checks](undo.txt).
2. [Check the operations](Keeper.md). A local three-read experiment and an independent pair comparison lead to a complex description of the operations preserving the comparison. The result applies in a specified real algebra model. [Source](Keeper.lean) · [Checks](keeper.txt).
3. [Check the clock](Motion.md). Two random intervals suffice for a sharp uniform bound with a stationary reset. A transient reversal defeats the unguarded test. [Examples](motion.txt) · [Hard deadlines](Ring.md) · [Cutoff checks](ring.txt).
4. [Check what observers actually keep](Delft.md). A retrospective calculation on published two-qubit data measures what is lost when only the means are saved. It does not test the complete protocol. [Interval checks](cycle.txt) · [Second calculation](endpoints.txt) · [Readout sensitivity](delft.txt).

## What can go wrong when observers exchange records?

- [Which copies matter?](Fragments.md) Eight independently informative reports and eight copies of one report can have very different consequences. A single source gives three decision limits depending on who may operate together. [Checks](fragments.txt).
- [When is a returned reference fresh?](Reuse.md) A reference can return unchanged, even relative to the visible transcript, yet carry a correlation exposed by the next task. [Checks](reuse.txt).

The work builds on the local R503 reference problem and the [public programme through R500](https://github.com/thantiklermcirony/bounded-observer/blob/main/README.md). R504 runs independently of the R503 archive. Prepared with AI assistance. This is ongoing research. The component proofs, physical assumptions and observational comparisons are separately identified.

## Reproduction in a trusted working copy

Extract the archive keeping its directories together. From Draft-R504 with assertions enabled, run the following.

- `python -B verify.py` checks digests, document links and axiom reports.
- `python -B verify.py --numeric` also repeats the ten calculation and plot transcripts. Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2 were used with one BLAS thread. The exact endpoint cross-check may take a minute.
- `python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL --compare` also rebuilds the Lean source and carries out the export checks and negative control. Use a prepared checkout of the [project pin](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-31/Draft-R452/README.md) with InsideKernel.Tensor built, Lean 4.37.0-rc2, Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e, leanexport, con-leche and con-ron.
- `python -B extract.py PATH_TO_ORIGINAL_ZIP` separately compares the two supplied numerical extracts to the [4TU version 3 dataset](https://data.4tu.nl/articles/_/13600589/3). [Extraction receipt](extraction.txt). No network is needed to reproduce the analysis from the included tables.

The [Delft plot](Delft.svg) and the numerical extracts use data by Pompili et al. (2021) under CC BY 4.0. See [attribution and modifications](Delft.md#reproduction-and-licence). All other numerical examples are synthetic.
