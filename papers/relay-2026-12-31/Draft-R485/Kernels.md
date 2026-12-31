# Nine questions checked separately from the proofs

**Daniel John Murray · R485 · Local verification record · 31 December 2026**

[Questions](Questions.in) · [Target list](comparator.json) · [Comparison script](compare.py) · [Previous test](../Draft-R484/Kernels.md) · [Replay instructions](README.md)

The [anonymous mathematics project](../Draft-R483/Langlands.md) separated a file of questions from a much larger library containing the attempted answers. Following [Sutherland's verification exercise](https://math.mit.edu/~drew/gln/), we made two local exports. Our specification is retrospective. It was prepared from the statements we proved. Its purpose is to allow a reader to check what was proved without relying on the descriptions in this paper.

| Selected statement | Scope of the formal result |
|---|---|
| [LawSign485.criterion](LawSign.lean) | Under the exchange law, one finite representation simultaneously identifies all reversible pairs whose reverse-order overlap attains the identity value in real part. They are precisely the commuting pairs in that representation. |
| [Alarm485.noLeak](Alarm.lean) | In a finite sum of nonnegative products, zero forces the first factor to vanish wherever the second is positive. |
| [Alarm485.purity](Alarm.lean) | A strictly positively weighted average of numbers at most one can attain one only if all attain one. |
| [Defect485.sandwich](Defect.lean) | The two sums of squared differences used in the stability argument have equal cyclic trace given the three normalization identities. |
| [Span485.propagate](Span.lean) | A nonzero initial vector, a bound on the reached dimension at the next length and a zero output through the given length force zero output for every word. |
| [Span485.compare](Span.lean) | Two linear representations agree at every length if they agree through one less than their combined dimension, under the stated initial condition. |
| [Mirror485.shorter](Mirror.lean) | With the specified adjoint and bilinear form assumptions, agreement through twice the dimension bound of the first representation suffices. |
| [Pairing485.identify](Pairing.lean) | Vanishing weighted squared distance of real arrays with positive weights forces entrywise equality. |
| [Pairing485.allLengths](Pairing.lean) | Given the coverage of short outputs by the tables and the dimension bound, zero weighted distance implies agreement at every length. |

**Run results.** Lean compiled all 28 theorem statements with warnings as errors. The reports use subsets of propext, Classical.choice and Quot.sound. For each of the nine selected targets the solution reported exactly those three. Both con-leche and con-ron accepted all nine in verified comparison mode.

**Negative control.** Increasing the admissible combined dimension by one only in the question for Span485.compare caused con-leche to reject the mismatch. For an elementary reason the extra dimension matters, take two one-dimensional systems with initial vector one and identity readouts. They agree on the empty word. Multiplication by two in one system and by three in the other makes them disagree after one letter. The changed bound would allow testing the empty word alone.

The question template includes its own statement of the exchange premises. Proof markers are replaced by holes only in a temporary question file. The answers use the prepared library directly. No solution imports the question file. The optional check regenerates both exports and the altered control. The exports are omitted from the archive.

**Limits.** Both programs used the same local installation. The specifications and proofs share authorship. This provides a check of formal statements and dependencies, with no independent human or experimental review. The mapping to physical swap operations, the decomposition into recurrent sectors, the full three-call and equilibrium arguments, error estimates, sharp examples, storage and Bell protocols are written arguments. The proof count covers the named mathematical components.
