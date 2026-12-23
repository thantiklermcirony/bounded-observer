# Reproduce R55

[Research guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Python requirements](requirements.txt)

Use the extracted directory with assertions enabled. The verifier makes no downloads. Keep line endings intact when checking the manifest.

```text
python -B verify.py
python -B verify.py --display
python -B verify.py --display --lean
```

The third command runs the full suite. Versions used here were Python 3.12.14 with python-flint 0.9.0, Node 24.22.1, Lean 4.37.0-rc2 and Mathlib commit `6ab08a033f29692d52a38863426c26b85ddbd89e`. Put the Lean toolchain on PATH and the built Mathlib and dependency libraries on LEAN_PATH. Alternatively run individual files with `lake env lean -DwarningAsError=true path/to/File.lean` from a matching Mathlib project. Compilers and prebuilt dependencies are separate.

## Calculations

The verifier checks the file set, hashes and local link targets. It runs nine Python files with their assertions and reports transcript differences separately since number formatting may vary. Node tests [the offline display](index.html) at 141 settings and three presets using [test.js](test.js). The display is for scheduled exchanges only.

| Source | Scope | Saved output |
|---|---|---|
| [Wave](Wave/check.py) | Interval bounds and analytic tails, with 7,236,576 nonzero Fourier vectors in the retained region | [Transcript](Wave/results.txt) |
| [Local station profiles](Local/check.py) | Derivative, sign and amplitude bounds | [Transcript](Local/results.txt) |
| [Arrival](Arrival/check.py) | Windows, bandwidth obstruction, packet tails and transfer costs | [Transcript](Arrival/results.txt) |
| [Stress](Stress/check.py) | Rational identities and a numerical comparison of five readout formulas on manufactured sources | [Transcript](Stress/results.txt) |
| [Scheduled budget](budget.py) | Smoothing, field, interaction, gate and routing terms | [Transcript](budget.txt) |
| [Mobile registers](mobile.py) | Spectral overlap, conservation examples and mask estimates | [Transcript](mobile.txt) |
| [Locality](Causal/check.py) | Light cones, exchange errors and interior subwindow | [Transcript](Causal/results.txt) |
| [Contact](Contact/check.py) | Flight windows, compact spinors, order-eight correction and a low-mass obstruction | [Transcript](Contact/results.txt) |
| [Guide](Guide/check.py) | 2,916 exact matrix checks, multiplicities and error budget | [Transcript](Guide/results.txt) |

## What the 48 Lean statements certify

| Source | Count | Scope | Audit |
|---|---:|---|---|
| [Load](Load.lean) | 11 | Conservation identities, derivative comparison, bounds and transfer to a stored probability under the stated inputs | [Log](Lean-log.txt) |
| [Clock](Stress/Trace.lean) | 6 | Trace equation and energy estimate from given evolution equations | [Log](Stress/Lean-log.txt) |
| [Locality](Causal/Signal.lean) | 15 | Best uniform binary approximation, residual dependence, pulse integral and probability separation | [Log](Causal/Lean-log.txt) |
| [Contact](Contact/Contact.lean) | 10 | Flux, spinor algebra, recursion, accumulation of errors and obstruction | [Log](Contact/Lean-log.txt) |
| [Ordered guide](Guide/Ordered.lean) | 6 | Matrix conservation, momentum cutoff and final inequalities | [Log](Guide/Lean-log.txt) |

The verifier matches printed theorem names to source declarations, checks the saved compiler output and allows only `propext`, `Classical.choice` and `Quot.sound` in the axiom reports. Warnings are errors. The analytic construction of dynamics, choice of coupling, packet and field estimates, physical meaning of the local operations and numerical premises remain separate. These files do not form an end-to-end Lean derivation of the physical model. The numerical readout comparison tests an implementation. Its numerical agreement is distinct from the interval proof of the reference wave bound.
