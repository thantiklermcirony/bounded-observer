# Checking the local R83 edition

[Study guide](README.md) · [Verifier](verify.py) · [Inventory](SHA256SUMS.txt) · [R82 instructions](../R82/Checks.md)

Extract to a short path. From the folder containing this document run the appropriate command with assertions enabled.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --display
~~~

The first checks local links, the complete file manifest, the inherited R82 pin and the named axiom reports. The second adds four symbolic Python replays. The third also rebuilds four R82 dependencies and the three current Lean files with warnings treated as errors, then checks the calculator arithmetic in Node. It compares new transcripts against the saved reports. It does not re-run every prior edition or verify browser rendering. The manifest records integrity relative to this copy, without supplying an independent authenticity guarantee.

| Section | Formal checks | Additional calculations |
|---|---|---|
| [Copy](Copy/README.md) | [10 Lean reports](Copy/Lean-log.txt) | [Four-spin matrix identities](Copy/results.txt) |
| [Calibration](Calibration/README.md) | [12 Lean reports](Calibration/Lean-log.txt) | [Product controls and failed sign history](Calibration/results.txt) |
| [Fuel](Fuel/README.md) | [5 Lean reports](Fuel/Lean-log.txt) | [Reset, noise, competing phases](Fuel/results.txt) |
| [Geometry](Geometry/README.md) | Written proof | [Transport identities, 24 endpoints and 66 reduced words](Geometry/results.txt) |
| [Calculator](Demo/index.html) | [JavaScript checks](Demo/checks.txt) | 10,201 mixtures, anchors, count uncertainty and invalid entries |

The 27 new reports include supporting results. They use only the ordinary Lean axiom set as listed in each log. The formal statements start at the explicitly supplied algebraic hypotheses. In particular the conversion of spin operators to scalar probabilities is given in the derivation and exact matrix calculations. The verifier never treats a successful replay as experimental evidence.

Use Python 3.12.14 with SymPy 1.14.0 and mpmath 1.3.0, Node 24.22.1, Lean 4.37.0-rc2 and the R82 mathlib version 6ab08a033f29692d52a38863426c26b85ddbd89e including its compiled dependencies on LEAN_PATH. Dependencies are external. The 1,185 files under Baseline include the previous edition's manifest and its own earlier material.
