# What the proof checker established

**R519 · [Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Target list](comparator.json) · [Target statements](Questions.in)**

The 60 statements are supporting results. They are not a single formalization of the physical proposal.

| Lean module | Count | Scope |
|---|---:|---|
| [Glue](Glue.lean) | 8 | Translation, composition, separation and transport of linear steps and bilinear products on named bases |
| [Cycle](Cycle.lean) | 12 | Word identities, the two scalar thresholds, fraction estimates and the exact four-level readout given the classification alternatives |
| [Split](Split.lean) | 10 | Linear equivalence from two anticommuting involutions, coordinate actions and the action of a commuting map |
| [Gap](Gap.lean) | 10 | Equal-rank projection stability from a residual estimate and a lower bound off the kernel |
| [Readings](Readings.lean) | 7 | Scalar loss bounds, polar estimate, branch selection and error margin |
| [Sharp](Sharp.lean) | 4 | Improved site weight bound and equality in the scalar estimate |
| [Transport](Transport.lean) | 9 | Relative error, transport of the range, composition and the final scalar steps from the moment identities |

The record translation and anticommuting linear decomposition are proved at the stated algebraic level. Moving from R518 to a calibrated clock sector, the Wigner step, the spectral classification, the moment contractions, the matrix error optima, the identification of physical algebras, graph interpretation, statistics and proposed experiments include written arguments. Lean does not establish that an apparatus supplies the hypotheses.

## Reproduce

Use Python 3.11 with NumPy and assertions enabled. Local numerical checks used NumPy 2.3.3. Run from the extracted directory.

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL --compare
~~~

The last command requires a prepared Lake project with Lean 4.37.0-rc2, built Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and the toolchain utilities leanexport, con-leche and con-ron. Dependencies are external. [Verification](verify.py) checks the files, local links and axiom reports. The [comparison](compare.py) uses separate exports of the target statements and compiled solution. The target template has proof placeholders for these statements and contains the actual definitions of the split. The template is never imported in the solution. As a negative control one target changes the predicted mean from 2/5 to 3/5.

| Numerical audit | Deterministic output |
|---|---|
| [Clock cases and paired trials](clocks.py) | [Scores and invariant](clocks.txt) |
| [Orientation and projection](frames.py) | [Spectral checks](frames.txt) |
| [Imperfect combined returns](near.py) | [Angle checks and counterexamples](near.txt) |
| [Many parts](sites.py) | [Influence bounds and SWAP chain](sites.txt) |
| [Transfer](compare_days.py) | [Drift, erasure, shared draws](compare_days.txt) |

The verification outputs are reproducibility checks for this edition. Question templates are derived from the declared theorem types. Software agreement is distinct from independent design validation or peer review. AI tools assisted the arguments, coding and writing.
