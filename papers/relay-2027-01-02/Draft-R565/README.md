# R565 · Which records fill the room, and which records can travel?

**Bounded Observer · Local research edition · 2 January 2027**  
[Overview](../Where-we-stand-R565.md) · [Six-page paper](paper/Uniformity.pdf) · [Third reader audit](Referee.md) · [Replay](../R565-replay.txt) · [Manifest](SHA256SUMS.txt)

## The central result

In the [R564 five-door model](../Draft-R564/Places.md) the full sign question is now resolved by a written argument with finite integer certificates and a Lean proof of the recurrence step. The **averaged** determinant favors uniform coverage of the four relative phases. A particular frequency actually has the opposite sign for one fixed layer angle. Averaging is essential to the proof.

The [paper](paper/Uniformity.pdf) takes the explicit scalar polynomial as its starting point. The [matrix reduction](../Draft-R564/Sign.md) and [large-penalty argument](../Draft-R564/Places.md) are separate written arguments. For the score in that limit the number of locations is bounded below the layer-growth threshold of one eighth. At or above one eighth and below one quarter, every sequence of maximizing lists approaches uniformity. The most distant point from a list member has distance of order $q^{-1/4}$. The limit takes the penalty large at each fixed size first. These are asymptotic statements about a model given four relative phases by design. No physical dimension, law of layer growth or simultaneous convergence rate has been inferred.

The [operational consequence](Geometry.md) connects this distribution to a measurement without knowing the labels. A return probability approaches $0.354001647/t^2$ for increasing $t$ below the $\sqrt q$ scale, then becomes of order $1/q$. It requires a protected reference and independent uniform outward and inward choices. The [fixed-angle counterexample](Slice.md) shows why frequency grids alone were inconclusive.

## Results prompted by the other reader

| Question | Answer under the specified assumptions |
| --- | --- |
| [What do the original 32 and subsequent 16 checks establish?](Referee.md) | All ran successfully. Their conclusions have different mathematical scopes. |
| [How does the choice of register change memory protection?](Charge.md) | Direct sums and tensor products have different erasure limits. Testing only the basis can miss the dominant error. |
| [How many spin halves protect against losing two known sites?](Threshold.md) | Eight are necessary and sufficient within collective singlets. The [explicit code](Eight.md) leaks phase on every triple and has no local singlet block. |
| [Does shape matching select a manifold?](Shapes.md) | A unique maximally entangled pair is forced for equal spins with this exact matching rule. A singular vertex survives every face-pair test. |
| [Can a signal travel?](Transfer.md) | Ground-state data alone leave this undecided. A sharp receiver bound and two dynamics distinguish the possibilities. |
| [Can lengths be stationary when curvature is nonzero?](Curvature.md) | A cluster of four 4-simplices with four interior hinges gives an exact example within classical length Regge calculus. |

These branches share a question about what a reader can distinguish. A physical map from the original five-door labels to the tensor code or to spacetime remains open. The separate constructions do not give a single physical dynamics.

## Reproduce the checks

Keep the sibling R560–R564 drafts from the review archive. From this directory run with assertions enabled. For the last command use the matching Mathlib project as working directory. Reference setup was Python 3.11.9, NumPy 2.3.3, Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e.

~~~text
python -B verify.py --exact
python -B verify.py --strict
lake env python -B /absolute/path/to/Draft-R565/verify.py --strict --lean
~~~

The first command uses the standard library and checks the eight exact scripts. The second adds four scripts with numerical outputs. Omit the strict flag to allow last-digit differences in these four. The verifier checks file hashes, reruns the calculations, compares their transcripts, and cross-checks all 75 integer coefficients by digest. The [private input ledger](Rechecks.txt) records the separate external reruns. Their private sources are outside the archive and are not invoked by this verifier.

| Calculation | Source and saved results |
| --- | --- |
| Backward orbit sums and paired expansion | [certificate.py](certificate.py) · [results](certificate.txt) |
| Independent forward orbit masses | [forward.py](forward.py) · [results](forward.txt) |
| Raw convolution and interpolation | [paired.py](paired.py) · [results](paired.txt) |
| Chebyshev enclosures | [fixed_slice.py](fixed_slice.py) · [results](fixed_slice.txt) |
| Infinite recurrence given finite inputs | [Stride.lean](Stride.lean) · [axiom report](Stride-log.txt) |
| Scalar readout and exchange bounds | [Readout.lean](Readout.lean) · [axiom report](Readout-log.txt) |

Lean checks the displayed algebraic subarguments. The analytic estimates, quantum constructions and geometric arguments are written proofs for independent review. For the [paper source](paper/Uniformity.tex), the [figure script](paper/figure.py) needs ReportLab 4 and the supplied interval transcript. To rebuild in a scratch copy, run the figure script then run pdfLaTeX twice in its directory. The verifier checks the supplied PDF hashes without regenerating them. No manuscript has been submitted or published in this step.
