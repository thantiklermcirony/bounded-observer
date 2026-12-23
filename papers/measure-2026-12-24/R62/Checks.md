# R62 verification and scope

[Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Earlier edition](../R61/Checks.md)

Use unmodified files and assertions enabled. In the extracted Inside-Surface directory run the following commands.

```text
python -B verify.py
python -B verify.py --lean --display
python -B Baseline/verify.py --lean --display
```

The first checks every file hash and local link, verifies the pin for the R61 edition and compares six Python calculations with their transcripts. The second includes Node and the seven new Lean files. The last repeats the R61 checks. Installed dependencies are separate. No network is needed during verification.

The recorded environment uses Python 3.12.14, NumPy 2.3.5, SymPy 1.14.0, mpmath 1.3.0 and Node 24.22.1. Earlier editions also use python-flint 0.9.0. Use Lean 4.37.0-rc2 on PATH and compiled Mathlib at commit `6ab08a033f29692d52a38863426c26b85ddbd89e` on LEAN_PATH. Numerical transcript comparison is exact after trimming. Differences in package versions or floating-point evaluation may affect rounding.

| Argument | Evidence |
|---|---|
| Inverse and incoming data | [Wave moments](Launch/results.txt) · [7 Lean statements](Launch/Launch.lean) |
| Three directions | [Coordinate and frame tests](Median/results.txt) · [8 Lean statements](Median/Median.lean) · [4 on exact interval feasibility](Median/Interval.lean) |
| General pairing | [Spectral calculations](Pairs/results.txt) · [Stability proof](Pairs/Checks.md) · [10 Lean statements](Pairs/Pairs.lean) |
| Four directions | [Curvature tests](Rival/results.txt) · [7 Lean statements](Rival/Rival.lean) · [Rank test](Rank/results.txt) · [6 Lean statements](Rank/Rank.lean) |
| Finite observations | [Rational enclosures](Meter/results.txt) · [7 Lean statements](Meter/Meter.lean) |
| Exhibit | [Offline exhibit](Demo/index.html) · [Tests](Demo/test.js) · [Results](Demo/results.txt) |

Lean checks 49 selected statements, with warnings treated as errors. Printed names and axiom dependencies are compared against the original logs. The dependencies are propext, Classical.choice and Quot.sound. The geometric, analytic and spectral proofs also use written arguments. The calculations check identities, inequalities and selected finite examples. They do not numerically evolve an entire Einstein spacetime, establish priority, or show that nature realizes the model.
