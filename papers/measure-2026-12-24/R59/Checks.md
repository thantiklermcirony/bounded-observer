# R59 reproduction and scope

[Overview](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Predecessor](../R58/Checks.md)

Run the following commands inside the extracted Inside-Read directory. The first command runs all new Python calculations and checks the manifest and local links. The second adds the offline simulation tests and the four new Lean files. The third replays the R58 package separately. R58 includes R57 under its own Baseline folder.

```text
python -B verify.py
python -B verify.py --lean --display
python -B Baseline/verify.py --lean --display
```

Use assertions, unmodified bytes and line endings. This run used Python 3.12.14, NumPy 2.3.5, python-flint 0.9.0, SymPy 1.14.0, mpmath 1.3.0, Node 24.22.1, Lean 4.37.0-rc2 and Mathlib at `6ab08a033f29692d52a38863426c26b85ddbd89e`. Put the installed compiler on PATH and compiled libraries on LEAN_PATH. The archive excludes installed dependencies. No network is required. Numerical transcript comparison is strict and can be sensitive to version or platform changes.

| Part | Evidence |
|---|---|
| [Signal](Signal/README.md) | [Exact and numerical checks](Signal/results.txt) · [8 Lean statements](Signal/Signal.lean) |
| [Cost](Cost/README.md) | [Numerical enclosures](Cost/results.txt) · [6 Lean statements](Cost/Cost.lean) |
| [Fine resolution](Limit/README.md) | [Dyadic bounds and spectral checks](Limit/results.txt) · [4 Lean statements](Limit/Limit.lean) |
| [Recoil](Recoil/README.md) | [Interval calculations](Recoil/results.txt) · [4 Lean statements](Recoil/Edge.lean) |
| [Interactive display](Demo/README.md) | [Code tests](Demo/test.js) · [Results](Demo/results.txt) · [Open the display](Demo/index.html) |

Lean checks the listed intermediate implications, with warnings as errors. The verifier compares the printed theorem names and axiom dependencies with the archived logs. The permitted dependencies are propext, Classical.choice and Quot.sound. The field evolution, estimation of quantum observables, operator limits, resources and their physical interpretations also rely on written arguments. The verifier does not decide their physical validity or establish priority.

The exhibit solves the classical mean equations. Its desktop and narrow mobile layouts were inspected in local Chromium. The probabilities in the footer are asymptotic consequences of the written analysis. No simulation samples the infinite-dimensional quantum state or the limit of all possible detectors.
