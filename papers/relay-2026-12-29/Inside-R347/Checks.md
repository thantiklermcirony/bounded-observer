# Reproducing R347

[Guide](README.md) · [Programme overview](Overview.md) · [File manifest](SHA256SUMS.txt) · [Verifier](verify.py)

Extract the complete archive. Keep Inside-R341 through Inside-R347, Two-copies-R343 and Input-R344 beside one another. This preserves the linked results and their original sources. Avoid changing byte order or line endings. The verifier pins all eight reference folders. Commands run from Inside-R347 unless otherwise stated. Run Python with assertions enabled.

| Command | Coverage |
|---|---|
| **python -B verify.py --portable** | Python 3.11 standard library. Checks file hashes, local links, stored Lean reports and the three standard-library studies. |
| **python -B verify.py** | Also replays the eight NumPy studies. Reference Python 3.11.9 and NumPy 2.3.3. |
| **python -B verify.py --browser PATH** | Adds [the offline viewer](index.html) via Playwright using a Chromium executable at PATH. BROWSER_PYTHON can specify a second Python executable. [Test](check_view.py) · [Results](view.txt) |
| **lake env python -B PATH/verify.py --lean** | From the [reference formal project](https://github.com/thantiklermcirony/bounded-observer/tree/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/formal), with Mathlib built, replace PATH by the absolute Inside-R347 directory. Recompile each source with warnings as errors and compare all dependency lines. |

The build used Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The scripts print fixed precision results. Text comparisons strip outer whitespace. Different numerical libraries can affect last-place comparisons.

## Formal coverage

The six files contain **108** theorem declarations. Each is paired with a dependency report. The allowed dependencies here are propext, Classical.choice and Quot.sound. The portable check reads stored reports. Only a Lean build checks the proofs again.

| Source and dependency output | Count | What Lean checks |
|---|---:|---|
| [Balance](Balance.lean) · [log](Balance-log.txt) | 27 | Both normalized sums on a finite matrix family imply monotonicity, persistence and a deadline for dimensions of exact-length product spans. See word_growth, word_plateau and word_deadline. |
| [Replay](Replay.lean) · [log](Replay-log.txt) | 24 | A finite block of comparisons and the weighted commutator argument. The final theorem law_finite_test starts from InsideKernel.Law and two reversible elements. |
| [Growth](Growth.lean) · [log](Growth-log.txt) | 17 | The controlled case with an identity choice, its stable span and generated algebra. |
| [Stop](Stop.lean) · [log](Stop-log.txt) | 18 | Predictive uniqueness and a linear isometry from a single Gram with a fixed initial vector under the reference letter. |
| [Bell](Bell.lean) · [log](Bell-log.txt) | 16 | Selection of two matched labels given the requisite matrix units in the two spans, transfer through local rows, negative partial transpose under positive support. |
| [Signal](Signal.lean) · [log](Signal-log.txt) | 6 | Scalar cubic and product-state inequalities given the trace reduction and unit-disk bounds. |

The algebra identification, tomography interpretation, physical resource minima, calibrated port, statistics and complete dynamical model are outside this Lean coverage. [Paper](Paper.md) sections 2 to 7 and [the apparatus](Device.md) supply the separate reasoning. There is no claim of formal or empirical completion of the whole programme.

## Calculation paths

| Source | Saved output | Test |
|---|---|---|
| [General](general.py) | [Ranks](general.txt) | Independent noiseless algebra, both shifts and product spans. Integer checks for the skew example. Exact paths for 307 pairs. |
| [Prediction](predict.py) | [Results](predict.txt) | Nine faithful devices, Gram submatrices at new lengths and complete observer states with later coherent controls. The 3,888 entries include diagonals and conjugate pairs. They are simulated comparisons, not independent observations. |
| [Trace](trace_test.py) | [Exact](trace_test.txt) | Rational block states and cycle weights, including 1,024 feasibility enumerations. |
| [Memory](identify.py) | [Costs](identify.txt) | Controlled model. The simulator supplies a sufficient length and preparation. The learner uses first-block Gram and second-block idle and single-kick overlaps. Compares full filtered density matrices. |
| [Witness](witness.py) | [Signs](witness.txt) | Three-path witness in the lab frame with a common filter chosen from the model. |
| [Reference](scattering.py) | [Forecasts](scattering.txt) | Eight restoring examples, 11,210 amplitude vectors, 32 observer states and an invalid reference control. |
| [Bound](stop.py) | [Errors](stop.txt) | Binary restoration, compressed polar simulation, nearly flat ranks and false stops. |
| [Horizon](horizon.py) | [Times](horizon.txt) | Exact two-cycle contrasts, numerical phase lists and delayed classical failure. Here the orbit dimension is local to [Horizon.md](Horizon.md), distinct from the plateau index in the main paper. |
| [Capacity](capacity.py) | [Exact](capacity.txt) | Signed orthogonality and 721,595 laboratory path-pair inner products. |
| [Device](device.py) | [Correlations](device.txt) | Evolution in the fixed occupation sector, native readouts, transfer, return, inverse filters, timing and ideal error bounds. |
| [Published figure](bethke.py) | [Comparison](bethke.txt) | Decimal checks on the [179 common plotted times](bethke.csv) with no interpolation. See [what was measured](Bethke.md). |

For the optional source audit use **python -B bethke_extract.py PATH_TO_PDF --check** with pypdf 6.10.0 and the [specific original preprint](https://arxiv.org/pdf/1906.11264v2). The [extractor](bethke_extract.py) checks its byte digest, the selected vertices and nine independent graphical cross-checks. The original PDF is not redistributed. The calculations use the supplied CSV offline.

All simulations use exact mathematical expectations evaluated with the arithmetic described in each script. Numerical thresholds are test tolerances. No independent referee or laboratory replication is claimed.
