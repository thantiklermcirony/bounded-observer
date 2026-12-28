# How to replay R335

[Study guide](README.md) · [Scope of the programme](Overview.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Use a fresh extraction. Run commands from the folder containing this page, with Python assertions enabled.

* **python -B verify.py --portable** checks the manifest, internal links, formula delimiters and saved Lean axiom reports. This mode runs no simulations or compiler.
* **python -B verify.py** also repeats all seven numerical reports. The replay used Python 3.11.9 with NumPy 2.3.3 and SciPy 1.16.2. Only the mesh solver requires these two packages. The individual scripts can be run directly. Exact textual comparison of solver residuals may be sensitive to platform and library versions.
* **python -B verify.py --browser PATH** additionally runs [the offline browser test](check_motion.py). Substitute the path to an installed Chromium or Edge executable. Requires Playwright Python. The optional BROWSER_PYTHON environment variable may point to a different interpreter with Playwright available.
* **lake env python -B PATH/verify.py --lean** from the pinned Mathlib project also invokes Lean on every proof file. Set PATH here to the extracted folder, using an absolute filename. The checked environment used Lean 4.37.0-rc2 and Mathlib commit 6ab08a033f29692d52a38863426c26b85ddbd89e. Individual files also run with **lake env lean -j3 -DwarningAsError=true** followed by the absolute filename.

The manifest detects accidental changes. It is not a signature of authorship.

## Formal scope

The 11 files contain 68 supporting statements, including six copied from R334. Each saved log lists the dependencies of every theorem. Only the usual propositional extensionality, classical choice and quotient soundness are permitted by the check. The scripts do not translate the papers into Lean.

| File | Count | What it verifies | Axiom report |
|---|---:|---|---|
| [Local](Local.lean) | 6 | R334 order and finite-mixture inequalities | [Log](Local-log.txt) |
| [Cycle](Cycle.lean) | 4 | Weighted vector inequality | [Log](Cycle-log.txt) |
| [Bounds](Bounds.lean) | 7 | Tie corrections and scalar consequences under the weighted bound | [Log](Bounds-log.txt) |
| [Anchor](Anchor.lean) | 8 | Common order, vector estimates and stronger ceiling given the structural relations | [Log](Anchor-log.txt) |
| [BellPair](BellPair.lean) | 7 | Parity, angle identities, score and advantage for the stated rule | [Log](BellPair-log.txt) |
| [Seven](Seven.lean) | 2 | Sum of squares and incompatible moment constraints | [Log](Seven-log.txt) |
| [Blocks](Blocks.lean) | 5 | Finite tree of vector averages and sibling distance | [Log](Blocks-log.txt) |
| [Feedback](Feedback.lean) | 7 | Disk transformation, chord identity and logarithmic bound | [Log](Feedback-log.txt) |
| [Transient](Transient.lean) | 12 | Scalar update, contraction factor and positive derivative | [Log](Transient-log.txt) |
| [Phase](Phase.lean) | 4 | Planar phase consistency with a common coefficient | [Log](Phase-log.txt) |
| [Shell](Shell.lean) | 6 | Energy lower bound from disjoint cuts under explicit hypotheses | [Log](Shell-log.txt) |

**Written proofs remain essential.** In particular, the physical measurement reduction, continuous-outcome arguments, sufficiency constructions, joint use of the block estimates, information supplement, interpretation of the phase signals, convergence proof, endpoint reasoning and graph geometry are not fully formalized. A passed check cannot establish a physical law or experimental result.

## Independent routes to the numbers

| Replay | Evidence |
|---|---|
| [witness.py](witness.py) · [output](witness.txt) | All weak order patterns, finite interval tests, conservative binomial tails using [R334 routines](angles.py) |
| [seven.py](seven.py) · [output](seven.txt) | Rational pair marginals of the explicit seven-label construction |
| [bell_pair.py](bell_pair.py) · [output](bell_pair.txt) | Parity reduction, 85 rational mixtures across all 48 ranks and finite angle intervals |
| [blocks.py](blocks.py) · [output](blocks.txt) | Asymmetric scale bounds, discrete quantile checks, 48 trees with 5,200 splits |
| [feedback.py](feedback.py) · [output](feedback.txt) | Floating-point complex feedback, direct order intervals, negative control and swapped dials |
| [ticks.py](ticks.py) · [output](ticks.txt) | Separate rational scalar recursion with outward rounding for the deadline theorem |
| [edge_test.py](edge_test.py) · [output](edge_test.txt) | Six mesh sizes with integer graph checks and a floating-point Newton solver |
| [check_motion.py](check_motion.py) · [output](motion.txt) | Offline figure, 55 numerical states, deadline comparisons and seven viewport sizes |

The interactive view stops ordinary playback at a gap below $10^{-10}$, whereas the Python convergence study uses $10^{-11}$. This explains different stopping times. The four specific deadline buttons apply the exact requested number of updates. All numerical examples here are synthetic.
