# Reproduce R54

[Research guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Python requirements](requirements.txt)

Use the extracted directory, with Python 3.12, NumPy 2.3.5 and python-flint 0.9.0 available. Keep assertions enabled. The verifier makes no downloads.

```text
python -B verify.py
python -B verify.py --display
python -B verify.py --display --lean
```

The last command runs the entire suite. Versions here were Python 3.12.14, Node 24.22.1, Lean 4.37.0-rc2 and Mathlib commit `6ab08a033f29692d52a38863426c26b85ddbd89e`. Put the Lean toolchain on PATH and the built Mathlib and dependency library paths on LEAN_PATH. Alternatively run a Lean file from an existing matching Mathlib project with `lake env lean -DwarningAsError=true path/to/File.lean`. The archive contains the research sources and saved transcripts. The compilers, dependency builds and Python packages are separate.

## Computations

The verifier checks the file set, SHA-256 digests and local links. It runs eleven scripts plus a second, higher resolution wave calculation. Each script runs assertions. Transcript differences are reported separately since numerical formatting may vary. Keep line endings intact when checking the manifest. The three HTML files work offline. Node tests their [first receiver](test.js), [balanced receiver](Bias/test.js) and [multiple receivers](Replicas/test.js) controls and numbers. The displays have also been inspected in Chrome at desktop and narrow widths.

| Source | Scope | Saved output |
|---|---|---|
| [Hardware](hardware.py) | Timelike motion, register signs, gates and pressure | [Report](hardware.txt) |
| [Wave](Wave/check.py) | Ball enclosures over time, wave number and modes, including omitted tails. Use `--fine` for the extended sum and the signed receiver | [Default](Wave/results.txt) · [Fine](Wave/fine.txt) |
| [Wave replay](Wave/replay.py) | Independent numerical time stepping and spatial quadrature | [Report](Wave/replay.txt) |
| [Calibration](Wave/tail.py) | Alternate analytic remainder with rational bounds from the saved default run | [Report](Wave/tail.txt) |
| [Balance](Bias/check.py) | Mean cancellation, radial moments and pulse sensitivity | [Report](Bias/results.txt) |
| [Local shape](Bias/local.py) | Regularity, pointwise amplitudes and pressure | [Report](Bias/local.txt) |
| [Complete records](Replicas/check.py) | Rational bounds, small full register traces, numerical joint probabilities, majority and calibration | [Report](Replicas/results.txt) |
| [Timing](Timing/check.py) | Conformal and acoustic path budgets | [Report](Timing/results.txt) |
| [Transport](Transport/check.py) | Massive paths, deadlines and exchange | [Report](Transport/results.txt) |
| [Point limit](Point/check.py) | Analytic inequalities and numerical mode sums | [Report](Point/results.txt) |
| [Price](Price/check.py) | Strength optimization and displacement ratios | [Report](Price/results.txt) |

## Scope of the 78 Lean statements

| Source | Count | What is formalized | Compiler output |
|---|---:|---|---|
| [Assembly](Assembly.lean) | 11 | Partition algebra, travel, gate and tail implications | [Log](Lean-log.txt) |
| [Cone](Cone/Cone.lean) | 23 | Missing shares, parity and causal paths on a finite graph | [Log](Cone/Lean-log.txt) |
| [Price](Price/Price.lean) | 16 | Sequential strength optimization | [Log](Price/Lean-log.txt) |
| [Balance](Bias/Balance.lean) | 6 | Integration, spatial cancellation, reconstruction and temporal balance | [Log](Bias/Lean-log.txt) |
| [Multiple readers](Replicas/Replicas.lean) | 12 | Visibility and union bounds for supplied receiver probabilities | [Log](Replicas/Lean-log.txt) |
| [Joint moments](Replicas/Joint.lean) | 10 | Sign moments, joint probability loss and billion-reader implication | [Log](Replicas/Joint-log.txt) |

The compiler checks these statements with warnings treated as errors. The verifier compares axiom reports against the saved outputs and checks that the reported set consists of propositional extensionality, classical choice and quotient soundness. The number counts named intermediate results too. The choice of action, derivation of the quantum state, analytic estimates, majority argument, limit theorem, numerical enclosures and physical assumptions require the accompanying mathematics or code. This is a collection of partial formalizations.
