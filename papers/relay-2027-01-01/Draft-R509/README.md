# R509 · How can observers check a comparison from within?

**Daniel John Murray · Bounded Observer · Research in progress · 31 December 2026**

Start with two independent preparations, a common comparison procedure, a sign and one surviving system. Compare that survivor again. What can a sequence of these records determine?

## Reading order

1. [The three-pair experiment](Experiment.md) is the quickest entry. Two operations give identical first readings on every possible input yet different second readings. [Code](transfer.py) · [Results](transfer.txt).
2. [Reconstruction](Reconstruction.md) gives the main finite test. At three or more levels, under the stated conditions, every quantum state is approachable using comparisons and mixtures alone. [Synthetic moments](readings.csv) · [Code](signals.py) · [Results](signals.txt).
3. [Motion, joint systems and the founding law](Motion.md) explains how the result fits the programme, which joint measurements it needs and why it does not yet select a Hamiltonian.
4. [Thresholds](Threshold.md) distinguishes attainable limits from affordable protocols. [Four inputs](planes.py) · [Results](planes.txt) · [Balanced inputs](threshold.py) · [Results](threshold.txt).
5. [A single score](Score.md) and [an error certificate](Robust.md) start from a different premise, a dimension-bounded quantum carrier with uncalibrated inputs and readout. The two tests have different data requirements. [Code](score.py) · [Results](score.txt).
6. [Hidden alternatives](Hidden.md) treats unlimited competing memory sizes. It proves both a positive logical identification and limits on physical identification. [Code](hidden.py) · [Results](hidden.txt).
7. [Formal scope](Kernels.md) lists every supporting Lean target and the written steps.

The underlying records and projections in these notes are mathematical objects. No claim of experimental discovery or scientific priority is made. This work was prepared with AI assistance and awaits outside review. It follows the local R507 and R508 memory and comparison notes. The [founding source](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) is public.

## Reproduce

Keep the folder intact. From Draft-R509 in a trusted copy, use Python with assertions enabled.

* `python -B verify.py` checks file hashes, local links and the recorded axiom reports.
* `python -B verify.py --numeric` repeats all six synthetic calculation transcripts. Python 3.11.9 with NumPy 2.3.3 and one BLAS thread was used. The comparison table is regenerated in memory and checked against the included CSV. It contains exact model expectations, without individual laboratory trials.
* `python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL --compare` also rebuilds the Lean proof, checks two comparison kernels and verifies rejection of the altered theorem. Use the prepared [project pin](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-31/Draft-R452/README.md) with InsideKernel.Law built, Lean 4.37.0-rc2, Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e, leanexport, con-leche and con-ron.

The archive includes its own integrity manifest. The optional formal environment and compilers are external dependencies.
