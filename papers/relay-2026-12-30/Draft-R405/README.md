# Where do the inputs go?

**Daniel John Murray · Bounded Observer R405 · 30 December 2026 · Local research edition**

[Five-page paper](Return.pdf) · [Interactive comparison](index.html) · [Full programme overview](../Where-we-stand-R405.md) · [Verification record](../R405-replay.txt) · [Previous study](../Draft-R404/README.md)

Two devices agree on every uninterrupted qubit experiment from the specified preparation. Feed each two fresh random qubits without resetting it. At one duration the predicted singlet rates are **100% and 25%**. The same information that a single reading appears to lose can come back two calls later. This edition explains how to distinguish these cases, what the minimum memory would have to do and what would falsify the assumed interaction.

Start with [the output test](Release.md). It can be read independently. Then read [the short-time theorem](Root.md) and [the several-port version](Ports.md) for the physical premises under which four ordinary comparison rates fix this two-output prediction. The selection of those premises by nature is open.

## Reading paths and calculations

| Question | Written result | Reproducible test |
| --- | --- | --- |
| Can identical uninterrupted channels give different joint outputs? | [Singlet law, dimension restriction and minimum memory](Release.md) | [Two outputs](release.py) · [Log](release.txt) · [Full records](exchange.py) · [Log](exchange.txt) |
| When do short records force equal interaction strengths? | [Sum of squares, equality and moving-root failure](Root.md) | [Code](root.py) · [Log](root.txt) |
| What if the equality is approximate? | [Bound under visible control](Control.md) | [Code](intervene.py) · [Log](intervene.txt) |
| How does the clock limit the inference? | [Alias at fixed scale and interpolation](Steps.md) | [Code](steps.py) · [Log](steps.txt) |
| How much signal does shared transport cost? | [Binary echo, joint bound and common generator](Ports.md) | [Code](ports.py) · [Log](ports.txt) |
| How sensitive are the sites and their average? | [Perturbation bounds and sharpness example](Near.md) | [Code](near.py) · [Log](near.txt) |
| Can the stationarity assumption be replaced? | [Random waiting, one projection and delayed failure](Pool.md) | [Code](pool.py) · [Log](pool.txt) |
| Can a finite list of durations fix a generator? | [Exact reconstruction with calibrated interference](Clocks.md) | [Code](clocks.py) · [Log](clocks.txt) |
| Can noisy measurements bound later records? | [Every accessible control sequence on one grid](Grid.md) | [Code](grid.py) · [Log](grid.txt) |
| Can a local reader see the phases around a loop? | [Phase criterion, triangle inverse and indistinguishable rivals](Cycles.md) | [Code](cycles.py) · [Log](cycles.txt) |
| Does a return statistic choose a geometry? | [Cycle joins and conflicting rankings](Joins.md) | [Code](joins.py) · [Log](joins.txt) |
| What separates uneven environments? | [Degree and edge penalties](Local.md) | [Code](local_test.py) · [Log](local_test.txt) |

Joins and Local concern the earlier [single-site geometry](../Draft-R404/Site.md). The several-port cost has a different coefficient. The exact reconstruction in Clocks uses ideal phase control, conditional filtering, a finite Hamiltonian and exact irrational time ratios. The grid estimate can be conservative. Nothing in these results requires a physical device to attain a maximum. A larger hidden memory can produce a perfect singlet and delay the inputs longer.

## Verification scope

* [Root.lean](Root.lean) and [report](Root-log.txt) cover nine statements including the orthogonality argument given the product law.
* [Frame.lean](Frame.lean) and [report](Frame-log.txt) cover eight statements including the sign choice for the three clocks, the kernel argument, the two noncommuting step identities and error accumulation.
* [Release.lean](Release.lean) and [report](Release-log.txt) cover five statements including the harmonic identity, maximum and equality angle in cosine coordinates, scalar capacity implications and the return given the shift rule.

These 22 statements support parts of the reasoning. The full operator reconstructions and the minimum-memory converse remain written proofs. Calculations use synthetic states, matrices and specified probabilities. There is no device run or independent referee report here. AI assistance was used to derive, draft and check this work. No priority claim is made.

Extract the entire archive before running [verify.py](verify.py) in this directory. Run `python -B verify.py` for hashes, report coverage and local links. Add `--numeric` to compare all 13 calculation logs and `--lean PATH` pointing to the pinned formal project with its compiled dependencies for a fresh Lean check. The script uses the R404 pin and checks the kernel sources. The replay environment used Python 3.11.9, NumPy 2.3.3, one BLAS thread, Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Exact text comparisons may depend on numerical libraries. Rebuild [the PDF source](paper_source.py) separately with ReportLab and a folder containing Cambria and Calibri. The [interactive page](index.html) runs offline.
