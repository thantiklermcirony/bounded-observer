# What the checks certify

**R489 · [Guide](README.md) · [Frozen targets](Questions.in) · [Names](comparator.json) · [Comparator](compare.py) · [Verifier](verify.py)**

Eight named Lean statements compiled with warnings as errors. Their axiom reports use subsets of propext, Classical.choice and Quot.sound.

| Module | Count | What was checked |
|---|---:|---|
| [Readout](Readout.lean) · [Report](Readout-log.txt) | 4 | The determinant support bound, coefficient bounds, the scalar optimality argument given the displayed inequalities, and the crossover polynomial. |
| [Transfer](Transfer.lean) · [Report](Transfer-log.txt) | 4 | Two product bounds, and both directions of commutator transfer for contractions and norm-bounded centered inputs in a normed ring. |

con-leche and con-ron accepted the eight exported targets. Changing the right-hand side of the crossover inequality from 25 to 24 in a temporary target file was rejected by con-leche. The temporary question stubs are never imported into the proofs.

The spectral reconstruction, symmetries, polar and Cauchy arguments, physical interpretation, applications to effects and finite-error construction remain written arguments. The code checks selected finite examples. The interactive control was tested at 5,001 settings on four screen widths. No laboratory data or independent human review is included.
