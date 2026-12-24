# Reproduce R78

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Earlier research](../../measure-2026-12-24/R77/Checks.md)

Extract the whole Inside-Source folder under a short path. The original baseline has long nested names. From this folder run

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --display
~~~

The first command uses the Python standard library to check hashes, the 903 pinned files from R77, local link targets and compiler report inventory. The second adds twelve calculation replays. The third adds the two interactive tests in Node and a fresh compilation of all twelve R78 Lean files. It builds Record and Wall in a temporary directory and imports both into [TwoReadings](TwoReadings.lean). No downloaded proof objects from this project are required. The earlier review.py command reaches the same code. To replay the separate R77 study run **python -B Baseline/verify.py --lean --display**. Earlier baselines carry their own tests.

The recorded environment uses Python 3.12.14 with NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0 and python-flint 0.9.0, Node 24.22.1 and Lean 4.37.0-rc2 with compiled Mathlib at commit 6ab08a033f29692d52a38863426c26b85ddbd89e and its dependencies on LEAN_PATH. Runtimes and external libraries are separate. Saved reports are matched as text after line-ending and outer whitespace normalization. A version or precision mismatch may require inspection even when the underlying numbers agree. The sidecar hash tests file integrity when compared to a trusted copy.

| Source | Lean statements | What to check separately |
|---|---:|---|
| [Record](Record/Record.lean) | 25 | Group closure, full reconstruction and operational assumptions. [Noise appendix](Record/Bounds.md), [numbers](Record/bounds.txt). |
| [Wall](Wall/Wall.lean) | 28 | Deriving the moments from operators, convex hull, perturbed thresholds and numerical contacts. |
| [TwoReadings](TwoReadings.lean) | 7 | Joint theorem on contrasts. [Report](TwoReadings-log.txt). Includes the coherent scalar construction and the 0.49 versus 0.51 separation. |
| [Terminal](Terminal/Terminal.lean) | 29 | Operator realization, spectral reduction, convergence rates and exact finite certificates. |
| [Reuse](Reuse/Reuse.lean) | 21 | Channel identification and the hidden-memory model. |
| [Parity](Parity/Parity.lean) | 11 | Local effects, fixed controller and identification under the source assumptions. |
| [Frame](Frame/Frame.lean) | 28 | Construction of the cone, closed motion and interpretation of the axes. |
| [Current](Current/Current.lean) | 26 | Moving clock sectors and physical identification of a phase dial. |
| [Balance](Balance/Balance.lean) | 27 | Construction of the energy exchange models. |
| [Return](Return/Return.lean) | 15 | Physical routing and common drift. |
| [Reference](Reference/Reference.lean) | 32 | Placement of the switch relative to the unknown pickup. |
| [Cross](Cross.lean) | 5 | Identification of a common gain across instruments. |
| Total | 254 | A count of checked statements, including intermediate steps. |

The [path display](Wall/Demo/index.html) and [calibration display](Demo/index.html) read local files only. Their [path tests](Wall/Demo/checks.txt) and [calibration tests](Demo/checks.txt) include simulated controls. No laboratory measurements or independent experimental confirmations are included.
