# Reproduce R89

[Overview](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Earlier verification](../R88/Checks.md)

Extract to a short path. Use a Python interpreter with assertions enabled. From the extracted root run any appropriate level.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --display
python -B verify.py --lean --display --browser /path/to/chromium
~~~

The portable option checks hashes, the pinned 1,397-file R88 tree, local link targets, coverage of the new Lean and Python sources and 31 saved axiom reports. The default also replays ten Python calculations. The display option adds independent numerical checks of the interactive model. The browser argument enables local Playwright checks of the actual controls and layout. The Lean flag compiles the three original modules Tactics, Law and Einstein, two R88 dependencies Horizon and Sharp and all six new files in a clean temporary directory. Warnings are errors. The new files are scanned for proof shortcuts and their printed axioms are restricted to propext, Classical.choice and Quot.sound.

| Checked material | Exact scope |
|---|---|
| [Speed](Speed/Speed.lean) · [6 reports](Speed/Lean-log.txt) | Width and grid from real sine and cosine moment equations. |
| [Equality](Equality/Equality.lean) · [3 reports](Equality/Lean-log.txt) | Finite differences, signed uniqueness and normalization. |
| [Rigidity](Rigidity/Rigidity.lean) · [2 reports](Rigidity/Lean-log.txt) | Pooling and binomial weights at saturation. |
| [Lens](Lens/Lens.lean) · [6 reports](Lens/Lean-log.txt) | Endpoint algebra, roots, original bounded law and acceptance. |
| [Tape](Tape/Tape.lean) · [8 reports](Tape/Lean-log.txt) | Logical actions, legal neighbors and exact attainable records. |
| [Witness](Witness/Witness.lean) · [6 reports](Witness/Lean-log.txt) | Scalar acceptance bounds, calibrated inequality and sign of the separation. |
| [Tape](Tape/results.txt) and [Local](Local/results.txt) | Program reversals, storage, gate classes and propagation examples. |
| [Clock](Clock/results.txt) and [Early](Early/results.txt) | Exact finite moments, complex joint propagation and checks against extremal paths. |
| [Gates](Gates/results.txt) and [Box](Box/results.txt) | Angular structure, logical columns, finite-room constants and resources. |
| [Relative errors](Lens/robust.txt) | Exact rational envelope examples and a total variation counterexample. |
| [Witness](Witness/results.txt) and [protocol](Witness/protocol.txt) | Rational filters, a two-state isometry, dephasing and prospective test. |
| [Device](Device/results.txt) | Logical gate simulation, port expansion and error budget for a second detector. |
| [Display](Demo/results.txt) and [layout](Demo/layout.txt) | Numerical recursion, labels, controls, 1,440 JavaScript comparisons and four browser widths. |

The finite-dimensional spectral reduction, minimax approximation, endpoint arguments for general effects, analytic wall estimates and experimental design contain written mathematics beyond the Lean files. No wave equation or full 36-spin system has been numerically integrated. Script output reports calculations on known inputs. The proposed experiment has no human or laboratory results.

Versions used include Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Lean 4.37.0-rc2 and mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e on LEAN_PATH. Browser checks use Playwright with Chromium-based Edge. Runtimes are external. Console reports are compared as text, so differences across numerical stacks require inspection. The verifier does not rerun every inherited experiment. The earlier studies include their own replay instructions and licensing information.
