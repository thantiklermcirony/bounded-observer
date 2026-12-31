# R507 proof ledger

[Reading order](README.md) · [Lean](Word.lean) · [Axiom reports](Word-log.txt) · [Frozen questions](Questions.in) · [Comparator](compare.py) · [Verification](verify.py)

**27 supporting Lean theorems.** The solution imports InsideKernel.Law and Mathlib.LinearAlgebra.Trace. The first two groups below connect explicitly to the source representation. In particular, lawToMixed invokes one_law_iff_quantum and accounts for every finite comparison tree. Forks are unnormalized in Lean. Scaling and the physical measurement model are explained in [Access](Access.md).

| Declarations in Word507 | Checked scope |
|---|---|
| faithful, reversible, sized, count, identify, arrived, disjoint, phase, lawToRecords | The loop gap and equality of actions, the unitary test, dimension, idempotent trace and rank, identification of rank-one projectors, zero branches, orthogonality, triple traces and the founding implication. |
| appending, multiplying, allWords, totals, allComparisons, lawToMixed | Finite lists of histories, product and sum expansion over all binary trees, all Gram pairings and their existence in a representation supplied by the founding law. |
| occupied | The support dimension formula when the support projector is in the span, fixes the tables and the Gram equations have a solution. |
| terminal, firstEscape, splitSize, boundedCrossing | Stabilization and the first escape bound on growing finite-dimensional subspaces, the size inequality for a nontrivial split and their combination. The application to lifted rays is on paper. |
| signedCycle, orientation | Scalar tests for an imaginary part from a scaled real part and squared modulus, and elimination of a transpose weight on a fixed non-real entry. |
| fixedParts, projectPositive | Abstract deductions from positive and negative decompositions, uniqueness at equal total mass, and positivity of a projection under explicit pairing, closure and sign assumptions. |
| swapWitness, missingSign, correction | Propagating errors from three means, an untested sign from a quadratic and the increasing correction term in the joint bound. |

The question file contains definitions and target types. The comparison runner temporarily supplies unanswered targets in a separate challenge and tests the compiled solution against them. Its negative control replaces the product of the two tree tables with their sum in lawToMixed. The solution contains no unanswered targets. Axiom reports use propext, Classical.choice and Quot.sound.

**Scope of the written work.** The spectral argument recovering the identity, complete Jordan classification for this test, support restriction, graph and phase equivalences, depth applications and sharp examples, joint-law factorization, experimental implementation and full error bound are mathematical arguments in the papers. They have not been formalized end to end. Replay tests check examples and selected identities. Kernel comparisons address software reliability. The drafts have had AI checks and still need independent human review. There is no new laboratory evidence.
