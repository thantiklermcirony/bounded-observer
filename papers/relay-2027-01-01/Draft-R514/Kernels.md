# What the proof checker verifies

[Guide](README.md) · [Source](Inside.lean) · [Axiom reports](Inside-log.txt) · [Target list](comparator.json)

The [R510 source](Base510.lean) is included unchanged with its [27 reports](Base510-log.txt). The 50 targets of this study include adapted face lemmas, a failed implication retained as a counterexample and several supporting calculations. They are not 50 independent scientific discoveries.

| Namespace within Inside514 | Formal result |
|---|---|
| Candidate and faithful | The new positivity theorem on signed directions under the stated face, self, tangent, separation and triple hypotheses. Induction invokes the earlier theorem inside smaller face spaces. |
| Cut | Invariance, injectivity and the needed cross-membership condition. Includes a two-coordinate counterexample to a missing condition. |
| Device | The operational hypotheses, extension from cone triples, return polarization, removal of invisible linear subspaces, average return, and the joined theorem recordLaw. |
| Blind | A norm bound along iterations and the exact zero criterion given two scalar error bounds and a positive inner product. |
| Readings | Scalar inversion and error estimates, equality and stability from a supplied cross-overlap formula, and the individual eigenvalue sign step. |
| Frame | Vanishing from fixed-size subset sums and the disjoint rectangle reduction used on the many-site frame. |

In particular the interpretation of probabilities, the applicability of the comparison model, all laboratory error assumptions, the recovery and Poisson estimates, the embedding and control proofs, the physical construction of the cross-overlap, and the spectral lifting in the frame proof remain outside the formal theorem.

## Run the checks

Use a trusted extraction with LF text and assertions enabled.

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL --compare
~~~

The first command checks file hashes, local links, declarations and saved reports. The second also reproduces four scripts and checks exact printed output. Recorded environment was Python 3.11.9 and NumPy 2.3.3, with single-threaded numerical libraries. The third needs a working Lake project with Lean 4.37.0-rc2 and built Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Without the last flag it compiles both files with warnings treated as errors and checks the reports. Toolchains and external packages are separate.

The [comparison procedure](compare.py) uses leanexport, con-leche and con-ron in the toolchain. [Questions.in](Questions.in) contains the same definitions with temporary proof placeholders only for the challenge export. The solution imports no challenge. The comparison runs check the 50 exported theorems. A control deliberately changes the positive definiteness conclusion in recordLaw to strict negativity. Con-leche must detect the type mismatch. This checks proof and target agreement, leaving the choice of mathematical statement open to human inspection.

## Synthetic calculations

- [Repeated-input experiment](scores.py) and [output](scores.txt)
- [Correction and hidden tags](recovery.py) and [output](recovery.txt)
- [Order comparison and restricted cone](orders.py) and [output](orders.txt)
- [Frame reconstruction](frames.py) and [output](frames.txt)
