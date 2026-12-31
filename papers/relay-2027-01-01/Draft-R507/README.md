# R507 · How can an observer check its own memory?

**Bounded Observer · Daniel John Murray · 31 December 2026 · Ongoing research**

An observer sees only the records it can prepare and compare. When does agreement on those records force a conclusion about every other way the same memory could be used?

## Reading order

1. [Measuring the memory from inside](Occupied.md) gives the two-number test and a hidden-level example. [Code](Occupied.py) · [Transcript](Occupied.txt).
2. [The main paper](Mixed.md) proves the exact criterion for mixed inputs and gives the smallest possible number. [Code](Mixed.py) · [Transcript](Mixed.txt).
3. [From loops to measurements](Access.md) identifies what comes from the founding law, the controls still required and the experiment with three sign means. [Code](Swap.py) · [Transcript](Swap.txt).
4. [Pure-state criterion](Complex.md) identifies the ambiguity left by a real description inside a complex system and gives exact minima with different calibration information.
5. [Search depths](Depth.md) and [the irreversible case](Forward.md) derive four sharp worst-case bounds on forward preparations. [Matrix checks](Reach.py) · [Results](Reach.txt) · [Exact supports](Forward.py) · [Results](Forward.txt).
6. [Imperfect tests](Errors.md) gives a uniform guarantee on joint states with a larger calibrated test set and sufficient memory. [Code](Bounds.py) · [Transcript](Bounds.txt).
7. [Proof ledger](Kernels.md) lists the 27 formal statements and the written steps.

The programme aims to account for the observer within the world described. Here the carrier model, accessible interventions, physical laws shared across trials and comparison rules are explicit conditions. The [founding project](https://github.com/thantiklermcirony/bounded-observer) supplies a mathematical representation. This work is a conditional operational result. Prepared with AI assistance. No priority, external endorsement or experimental confirmation is claimed.

## Reproduction

Keep this folder intact. In a trusted working copy with Python assertions enabled, run in Draft-R507.

* `python -B verify.py` checks hashes, local links and the recorded axiom reports.
* `python -B verify.py --numeric` also repeats six synthetic transcripts. The checked environment uses Python 3.11.9 and NumPy 2.3.3. Mixed, Occupied and Forward use the standard library only.
* `python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL --compare` also recompiles Word.lean and checks both kernel comparisons including the altered target. Use the prepared [project pin](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-31/Draft-R452/README.md) with InsideKernel.Law built, Lean 4.37.0-rc2, Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e, leanexport, con-leche and con-ron.

The search lengths, resource costs and statistical examples concern different operations. A number of tests or preparation steps does not count copies, failed attempts, storage or repeated trials.
