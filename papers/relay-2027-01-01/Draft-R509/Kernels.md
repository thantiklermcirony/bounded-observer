# R509 proof ledger

[Guide](README.md) · [Lean source](Inside.lean) · [Axiom reports](Inside-log.txt) · [Questions](Questions.in) · [Comparison](compare.py)

The 28 statements below support specific deductions. The central formal result, **Inside509.treeTest**, lifts agreement on the specified basis, pair and triple readings to agreement on every finite tree over the basis. Its parameters include a linear equivalence between the two spaces, separate bilinear products, and separation by the second pairing. The proof uses no claim about the experimental accuracy of those inputs.

| Lean declarations | What is checked |
|---|---|
| certifyBasis, observable | Under a dimension cap the separating coefficient condition gives a basis. A pairing positive on the diagonal away from zero separates records. |
| pairExtend, readExtend, branchExtend, treeTest | Basis agreement for pairings, weights and products extends to arbitrary inputs, then all finite trees by induction. The tree alphabet can include both branches. |
| coneSplit, raySquare | Extreme splitting gives the scalar-square identity. A Hermitian matrix satisfying that identity with positive coefficient factors as an adjoint times a matrix. |
| escape, positiveLimit | A negative eigenvalue cannot persist indefinitely under the specified recurrence, purity interval and magnitude bound. |
| ratio, sharpen, rayApproach | Geometric bound and convergence to zero of an eigenvalue ratio under the stated iterative assumptions. |
| plane, twoPlanes, qubitLimit, qubitScale | Projector difference square, equality in the two-plane scalar bound, and two inequalities for the qubit exceptional case. |
| matrixLaw, recordLaw, transition | The trace of the full matrix monoid and the trace of a supplied multiplicative action respecting reversal satisfy the founding law. Transfer readings determine a linear operation in matched coordinates. |
| symmetryPenalty, scoreBound | Diagonal summation and the scalar upper bound with equality constraints for the score proof. |
| forkGap, fromSigns, threshold, cubic, feedback, improveNoise | Diagonal gap, extraction from sign probabilities, threshold equivalence, cubic witness, update difference and preliminary noise reduction. |

The source imports InsideKernel.Law and Mathlib.LinearAlgebra.Trace. The comparison uses independently compiled target declarations, with challenge proofs left open only in the temporary question file. There are no open declarations in the solution. The negative control changes the final equality of treeTest to inequality and checks that the altered statement is rejected. The reported dependencies come from propext, Classical.choice and Quot.sound.

## Written proofs and calculations

The identification of the effective state cone, the open family of rays and their geometric construction, the classification of Jordan algebras, the physical interpretation of a dimension cap, all hidden alternatives, the composite proof, complete positivity, the measurement design and its error guarantees remain written arguments or applications of previous results. Lean does not derive the physical assumptions or verify the entire research claim. The numerical replays include synthetic exact and floating-point examples. Agreement between two kernel checkers supplies a check of the formal declarations. No outside human referee or new experiment is represented by this count.
