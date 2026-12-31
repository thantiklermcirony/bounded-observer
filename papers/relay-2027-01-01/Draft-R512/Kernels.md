# What the proof tools check

[Guide](README.md) · [R510 source](Base510.lean) · [New source](Inside.lean) · [New axiom reports](Inside-log.txt) · [Replay program](verify.py)

## Boundary of the formal work

[Base510.lean](Base510.lean) is the original R510 source with its [27 reports](Base510-log.txt), including the Jordan identity, face descent, idempotent positivity and uniqueness of the neutral record under the stated hypotheses. Its last square-selection result has separate premises. The new file imports this source. The following 15 results are in namespace Inside512.

| Names | Exact role |
|---|---|
| unitInFace, supportAvailable, squareAvailable | Membership of a face unit in the operational cone, existence of an available idempotent acting as unit on an input, and membership of its square. |
| Clock.resolventGap, Clock.resolventZeroIff | Gap decomposition and exact zero criterion given the resolvent identity, projection properties and, for the equivalence, dissipativity in finite dimension. |
| Bound.earlyProbe, uniformBound, uniformRate, survivalRatio, medianBound | The uniform-interval trigonometric inequality, its normalized form and the scalar consequences of the survival bound. |
| Interaction.oneSided, balanced | Algebraic elimination of a one-sided component from the supplied Peirce, skewness and curvature hypotheses, and the last scalar implication from the two corner inequalities. |
| Moments.vanishes, flatTriple, residual | Weighted sum of squares, zero variance and the scalar projection residual given a finite moment table. |

The classification of Jordan algebras, spectral steps, rank-three preparation result, derivation of the control Lie algebra, comparison embeddings, operational interpretation, clock integrals, direct-sum construction and statistical designs remain written arguments. A successful replay proves none of these additional steps by itself. The examples are synthetic calculations.

## How to check

Work in a trusted extraction with LF text files and assertions enabled. The digest check covers the contents of this directory except the manifest itself. The outer review archive has a separate manifest and digest. Start with the first two commands.

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL --compare
~~~

The first checks file integrity, links, named declarations and saved reports. The second also runs the five calculations and compares their printed results exactly. The recorded environment used Python 3.11.9, NumPy 2.3.3 and single-threaded linear algebra. Floating-point formatting may vary across platforms. The third requires a working Lake project at the specified directory with Lean 4.37.0-rc2 and built Mathlib at revision 6ab08a033f29692d52a38863426c26b85ddbd89e. External toolchains and dependencies are separate. Omitting the final flag still compiles both sources with warnings treated as errors.

[compare.py](compare.py) uses leanexport, con-leche and con-ron from that toolchain. [Questions.in](Questions.in) has statement placeholders only, filled temporarily for the challenge export. Neither proof source imports the challenge. The answer export imports the compiled solution. Both comparison tools check the 15 named targets in [comparator.json](comparator.json). A deliberate reversal of the square membership conclusion must be detected by con-leche. The axiom reports include the standard Lean foundations propext, Classical.choice and Quot.sound. There is no claim of independent human review or of an independently designed formal specification.
