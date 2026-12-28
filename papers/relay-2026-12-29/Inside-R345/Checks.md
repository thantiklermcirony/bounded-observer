# Reproducing R345

[Guide](README.md) · [Programme overview](Overview.md) · [File digests](SHA256SUMS.txt) · [Replay script](verify.py)

Extract the entire archive. Keep Inside-R341 through Inside-R345, Two-copies-R343 and Input-R344 side by side. The replay pins the six reference folders byte for byte. It checks R345's files and local links, counts the printed Lean declarations, checks their reported dependencies and repeats the designated calculations. Keep assertions enabled.

| Command from Inside-R345 unless stated | Coverage |
|---|---|
| **python -B verify.py --portable** | Python 3.11 standard library. Includes five calculation reports and saved Lean reports. |
| **python -B verify.py** | Also runs full spin calculations with NumPy. Reference environment Python 3.11.9 and NumPy 2.3.3. |
| **python -B verify.py --browser PATH** | Also tests the [viewer](index.html) offline with Playwright and a Chromium executable. Set BROWSER_PYTHON to a separate Playwright-enabled Python executable if necessary. [Test](check_view.py) · [Browser report](view.txt) |
| **lake env python -B PATH/verify.py --lean** | From the [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/formal) with Mathlib and InsideKernel.Law built, replace PATH by the absolute Inside-R345 folder. Recompiles all five Lean files with warnings as errors and compares the printed dependency reports. |
| **python -B extract.py PATH_TO_PDF --check** | Optional source replay with pypdf 6.10.0 and the [exact version of the preprint](https://arxiv.org/pdf/2303.02170v2). [Extraction code](extract.py) checks the PDF digest, both time axes and the 846 values in [marks.csv](marks.csv). The source PDF is separate. |

The reference proof build uses Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. The digest of InsideKernel/Law.lean is 5839b26e87418c83733501f9d321b897ec01d612d92292de918ef786fab818aa. Use the pinned version. Numerical comparisons use tolerances in the scripts. Text reports are compared exactly after stripping outer whitespace. Last displayed digits can depend on the numerical environment.

## Which arguments are formal?

| Lean source | Statements | What was checked |
|---|---:|---|
| [Return](Return.lean) · [log](Return-log.txt) | 24 | The two discrete orbits from the four gates, the trace instance of the founding law, point projectors, the prepared return and both final bits jointly. The machine is specified. |
| [Fork](Fork.lean) · [log](Fork-log.txt) | 7 | The constructive pulse calculation, its action on the two inputs and linear extension. The lower bound on the number of pulses uses exact enumeration and a paper reduction. |
| [Price](Price.lean) · [log](Price-log.txt) | 14 | The exact continuous-time criterion, lower bound and unbounded family attaining it, starting from the two success formulas. The reduction of the Hamiltonian is on paper. |
| [Sign](Sign.lean) · [log](Sign-log.txt) | 10 | The transformed finite product and trace, diagonal events and signed recovery algebra for a test through LR. Propagator covariance, adaptive policies and the separate adjacent-pair test are argued on paper. |
| [Witness](Witness.lean) · [log](Witness-log.txt) | 9 | The determinant inequality, error consequences and rational implications of bounds on the three readings. Instrument assumptions and plotted input values enter separately. |

These 64 declarations include intermediate steps. The general graph classification, chain distance formula, stationary clock construction and classification of uniform rings are paper proofs with finite checks. No numerical sample substitutes for the universal proofs. The additional Lean mode rechecks the actual sources. The portable mode checks the consistency of the saved reports only.

## Calculation coverage

| Source | Report | Test |
|---|---|---|
| [graph.py](graph.py) | [Graph](graph.txt) | Integer propagation on cycles, path placements and four-site basis states. |
| [fork.py](fork.py) | [Fork](fork.txt) | All 9,841 words through length eight and 1,889,472 marked choices on the four-site star. |
| [Clock.py](Clock.py) | [Clock](Clock.txt) | Conditional timing, stronger measurements and a permutation clock. |
| [static.py](static.py) | [Rings](static.txt) | Generators, power basis, high-precision evolution and the asymptotic error schedule. |
| [experiment.py](experiment.py) | [Experiment](experiment.txt) | Decimal comparisons for both devices, all 282 sampled times, both inputs and neighboring points. |
| [line.py](line.py) | [Chain](line.txt) | Direct spin evolution, endpoint equality and interior exceptions. |
| [square.py](square.py) | [Square](square.txt) | Sixteen-state propagation, optimal times, opposite signs, phase references and failed fits to the printed curves. |

The [observations](Experiment.md) are retrospective measurements of corrected plot markers. They have no assigned simultaneous confidence level here. A fresh, jointly calibrated trial remains a proposal.
