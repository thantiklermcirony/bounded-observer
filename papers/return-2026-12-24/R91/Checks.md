# Reproduce R91

[Overview](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Earlier verification](../R90/Checks.md)

Extract the archive to a short directory, with long-path support. From this directory run the desired level with Python assertions enabled.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --display
python -B verify.py --lean --display --browser /path/to/chromium
~~~

Portable mode verifies file hashes, the 1,495-file R90 baseline, local links, file coverage and 22 recorded Lean axiom reports. The default also runs ten calculations against saved output. The Lean flag compiles four new Lean files from source in a temporary directory with warnings fatal. Each report permits only propext, Classical.choice and Quot.sound. The display flag checks the offline model and the optional browser path adds Playwright execution. The earlier editions are pinned, with their own separate builds. The new replay checks their hashes.

| File and report | What Lean checks |
|---|---|
| [Delays](Delays/Delays.lean) · [5](Delays/Lean-log.txt) | Three-setting moment obstruction, recurrence energy and tail bound given its initial estimate. |
| [Certificate](Certificate/Certificate.lean) · [5](Certificate/Lean-log.txt) | Projection bound, weighted estimate from stated hypotheses, damping floor, one-use inequality and adaptive telescoping. |
| [Control](Control/Control.lean) · [6](Control/Lean-log.txt) | Extraction of the first link and quadratures, three matrix bracket identities, equal probabilities for conjugate amplitudes. |
| [Frame](Frame/Frame.lean) · [6](Frame/Lean-log.txt) | Quadratic response and blind blocks, phase covariance factor, all-directions inequality, relative cost and static balances. |

## Further checks

* [Delay matrices and exact polynomial enclosures](Delays/results.txt), [channel identities and sample thresholds](Certificate/results.txt), [generator ranks](Control/results.txt) and [frame responses](Frame/results.txt) supplement the written proofs. The reductions to the hypotheses checked in Lean remain in the manuscripts. The channel examples use synthetic Kraus operators.
* [Calibration](Calibration/results.txt), [reference](Reference/results.txt) and [complete design](Design/results.txt) include rational bounds. [Composition](Composition/results.txt), [matched gravitational responses](Gravity/results.txt) and [the apparatus](Inside/results.txt) test specified consequences and counterexamples. The general mathematical arguments in these six folders are written proofs.
* [Demo tests](Demo/results.txt) and [layout and browser comparisons](Demo/layout.txt) include 4,848 memory settings and 1,116 retained-pair cases against independent Python calculations. Open [the HTML](Demo/index.html) locally. It requires no network access.

The overall physical premises are not proof assistant results. No laboratory data are used. Replayed with Python 3.12.14, NumPy 2.3.5, Lean 4.37.0-rc2, mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e on LEAN_PATH, Playwright and Chromium-based Edge. Runtimes are external. The verifier compares output text, so other numerical stacks or proof tools may require review of formatting or last-place rounding.
