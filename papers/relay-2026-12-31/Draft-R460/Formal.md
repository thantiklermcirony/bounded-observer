# What Lean checks

[Theory](Main.md) · [Proof file](Exchange.lean) · [Compiler report](Exchange-log.txt) · [Detector](Clock.md)

The development imports the project's existing kernel. In particular it invokes its proof of the equivalence between the positive joined-journey rule and finite complex matrices. The [verifier](verify.py) checks the pinned Lean sources and matches every printed axiom report. A replay needs the prepared formal directory described in [R452](../Draft-R452/README.md).

## The chain

1. **exclusion, ceiling, attained, quiet.** Starting with the nonnegative remainder from the alternating projection, derive the size ceiling, saturation value and the bound for a small remainder.
2. **sandwich, compress.** Conjugation by an internal transposition cancels the two signs. Equal summands of the compressed sum contribute equally.
3. **cycles.** Prove by induction on arbitrary permutations that the three equations of the conditioned port give the programme's ordered product of loop values at scale $d^k$. The code uses the existing kernel's side_stay and side_join, including the order of the noncommuting factors.
4. **recoverLaw, realize, same.** Positivity of the conditioned Gram table gives the One Law for the scaled port. Normalization fixes the size at $d$. Equal traces on the enlarged vocabulary give unitary equivalence.
5. **evaluate, strictDet, noNegativeRoot, density.** Prove the determinant test for positive semidefiniteness from the signed sums. The proof includes polynomial evaluation, exclusion of a positive root and the contradiction using an eigenvector of a Hermitian matrix.
6. **carrier, rawSign, sourceLaw.** The recovered representation carries the word marking an ordinary launch to a positive semidefinite matrix of trace one and represents the table obtained by inserting that word on every input. This result joins steps 3 through 5. Its hypotheses include the Port equations, Positive on the enlarged vocabulary, the mark's adjoint and normalization and the sign inequalities.
7. **reference, floorPurity.** Extract the ordinary trace by inserting one new word into the nonzero top joined count and summing over positions. Prove the purity floor for normalized real eigenvalue lists.
8. **momentDegree, momentEval, enoughZeros, propagate, pointerLowerBound.** For a complex matrix pencil $A+zB$ of size $d$, each entry of its $`k`$th power is a polynomial in $z$ of degree at most $k$. If for at least $d$ different parameters one entry vanishes through power $d-1$, it vanishes at every power for every parameter. This includes Cayley–Hamilton reduction. A nonzero target entry therefore forces more levels than the number of dark parameters.
9. **pilot.** The elementary probability product estimate for two independent readings when at least one factor is small.

## What remains a written argument

The code starts the reconstruction at the **conditioned port**. It does not yet prove from raw comparison data the full coset expansion, null-context argument, removal of a slot, fresh-auxiliary positivity limit, or identification of the marked table with the original one. These are proved on paper in [sections 3 to 7](Main.md). In particular the mark is an additional formal letter whose interpretation requires that limit. The code also leaves the cyclic-space argument, physical implementation, analytic step from zero amplitude to zero moments, representation-theoretic facts, probability computations and detector error analysis on paper or in separate scripts. No claim of end-to-end formalization follows from the 25 compiled declarations.
